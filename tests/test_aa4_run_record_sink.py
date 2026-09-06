"""The sink's own tests: traversal refusals with their reach control, the never-raises write
path, serializer determinism, the validator's unavailable-versus-invalid discriminator, and
D4-16's real-root-untouched assertion.

Every test that constructs a `RunRecordSink` passes an injected `tmp_path`-derived root -- never
`EVIDENCE_RUNS_DIR`. No test deletes anything.
"""

import ast
from pathlib import Path

import pytest

from hayes_verify import aa4_run_record_sink


def _valid_sealed_record() -> dict:
    return {
        "schema_version": "1.0.0",
        "record_kind": "SEALED_RUN_RECORD",
        "run_id": "AA4-RUN-VALID-20260829T000000",
        "sealed_at_utc": "2026-08-29T00:00:00+00:00",
        "execution_state": "EXECUTION_BLOCKED",
        "result_state": "UNRESOLVED",
        "aggregate_underlying_result": "FAIL",
        "primary_reason": "ORCH_AUTHORIZATION_EXPIRED",
        "reason_codes": ["ORCH_AUTHORIZATION_EXPIRED"],
        "authorization": {
            "authorization_id": "AA4-BLUTO-ONE-RUN-002",
            "window_start_utc": "2026-01-01T00:00:00+00:00",
            "window_end_utc": "2026-01-02T00:00:00+00:00",
            "consumed": False,
            "status": "expired",
            "record_kind": "AUTHORIZATION_OF_RECORD",
        },
        "underlying_results": [
            {
                "source_module": "aa4_github_app_launcher",
                "classification": "UNRESOLVED",
                "primary_reason": None,
            },
            {
                "source_module": "aa4_live_runtime",
                "classification": "UNRESOLVED",
                "primary_reason": None,
            },
            {
                "source_module": "aa4_real_evidence",
                "classification": "FAIL",
                "primary_reason": "ORCH_EVIDENCE_BLOCKED",
            },
        ],
        "gate_trail": [
            {"gate": "underlying_results", "outcome": "PASSED", "unmet_prerequisite": None},
            {
                "gate": "run_authorization",
                "outcome": "STOPPED",
                "unmet_prerequisite": "authorization_active",
            },
            {"gate": "result_aggregation", "outcome": "NOT_REACHED", "unmet_prerequisite": None},
            {"gate": "record_conformance", "outcome": "NOT_REACHED", "unmet_prerequisite": None},
            {"gate": "record_persistence", "outcome": "NOT_REACHED", "unmet_prerequisite": None},
        ],
    }


def test_sink_writes_a_record_into_its_injected_root(tmp_path):
    """The positive-reach control for the whole file."""
    sink = aa4_run_record_sink.RunRecordSink(tmp_path)
    record = {"run_id": "AA4-RUN-WRITE-20260829T000000", "b": 1, "a": 2}
    result = sink(record)

    assert result["written"] is True
    assert result["refusal"] is None
    written_path = tmp_path / "AA4-RUN-WRITE-20260829T000000.json"
    assert written_path.exists()
    assert written_path.read_bytes() == aa4_run_record_sink.serialize_record(record).encode(
        "utf-8"
    )
    assert result["relative_path"] == "AA4-RUN-WRITE-20260829T000000.json"
    assert result["record_sha256"] == aa4_run_record_sink.record_sha256(record)


@pytest.mark.parametrize(
    ("run_id", "expected_refusal"),
    [
        ("AA4-RUN-../escape", "RUN_ID_MALFORMED"),
        ("AA4-RUN-../../pyproject", "RUN_ID_MALFORMED"),
        ("AA4-RUN-a/b", "RUN_ID_MALFORMED"),
        ("AA4-RUN-a\\b", "RUN_ID_MALFORMED"),
        ("C:\\Users\\escape\\AA4-RUN-x", "RUN_ID_MALFORMED"),
        ("", "RUN_ID_MALFORMED"),
        (42, "RUN_ID_MALFORMED"),
    ],
)
def test_sink_refuses_paths_outside_its_root(tmp_path, run_id, expected_refusal):
    """T-4-19, first half: every payload is refused, and each pins the *exact* refusal it produces.

    This assertion was previously `result["refusal"] in ("RUN_ID_MALFORMED", "PATH_OUTSIDE_ROOT")`.
    A disjunction over the only two refusal codes the sink can emit is satisfied by either one, so
    it could not distinguish which guard fired -- and measurement showed all seven payloads
    short-circuit at `_run_id_is_malformed`, meaning `PATH_OUTSIDE_ROOT` was returned by no test in
    the tree and `_require_in_root` could have been deleted from `__call__` with this file still
    green. Pinned per-payload here; the second guard's own reach is proved by
    `test_sink_path_outside_root_refusal_is_reachable_and_load_bearing` below.
    """
    sink = aa4_run_record_sink.RunRecordSink(tmp_path)
    result = sink({"run_id": run_id})

    assert result["written"] is False
    assert result["refusal"] == expected_refusal
    assert result["relative_path"] is None
    assert result["record_sha256"] is None

    # Mandatory reach control: a legitimate run_id still writes -- this is not a guard that
    # refuses everything.
    legit = sink({"run_id": "AA4-RUN-LEGIT-20260829T000000"})
    assert legit["written"] is True

    # The refusal prevented a write; it did not merely label one. Nothing exists under tmp_path
    # except the one legitimate write the reach control just made.
    created = sorted(str(p.relative_to(tmp_path)) for p in tmp_path.rglob("*") if p.is_file())
    assert created == ["AA4-RUN-LEGIT-20260829T000000.json"]

    # The refusal did not escape into the real tree either.
    assert Path("pyproject.toml").is_file() is True
    assert Path("evidence").exists() is False


def test_sink_path_outside_root_refusal_is_reachable_and_load_bearing(tmp_path, monkeypatch):
    """T-4-19, second half: `PATH_OUTSIDE_ROOT` is reachable, and `_require_in_root` is genuinely
    load-bearing inside `__call__`.

    The register row names `_require_in_root` as a mitigation half, but no test reached it: every
    payload the parametrized case above supplies is rejected by `_run_id_is_malformed` first, so
    `PATH_OUTSIDE_ROOT` at `aa4_run_record_sink.py` was dead to the suite. Phase 4's own code review
    escalated this as WR-06 and it was deferred; the security audit measured it.

    Two arms, following this repository's precedent for a guard no public entry point reaches on its
    own (the sibling treatment of `ORCH_RESULT_STATE_SUBSTITUTION_REFUSED`): drive the guard
    directly, *and* drive it through the real entry point with only the first guard neutralised, in
    the same function that also exercises the real `__call__`.
    """
    root = tmp_path / "runs"
    root.mkdir()
    # Constructed from the `tmp_path`-bearing expression rather than the `root` alias: D4-16's
    # arm two (`test_full_suite_never_writes_the_real_evidence_root`) requires every
    # `RunRecordSink(...)` construction in the derived Phase 4 files to pass an argument whose
    # *source text* contains `tmp_path`. It caught this test on first run; complying is correct,
    # weakening that gate is not.
    sink = aa4_run_record_sink.RunRecordSink(tmp_path / "runs")

    # Arm 1 -- the guard itself refuses an escaping candidate and admits a legitimate one.
    with pytest.raises(aa4_run_record_sink.RunPathOutsideEvidenceRootError):
        aa4_run_record_sink._require_in_root(
            root / ".." / "escape.json", root, aa4_run_record_sink.RunPathOutsideEvidenceRootError
        )
    assert (
        aa4_run_record_sink._require_in_root(
            root / "inside.json", root, aa4_run_record_sink.RunPathOutsideEvidenceRootError
        )
        == (root / "inside.json").resolve()
    )

    # Arm 2 -- the guard is wired into `__call__`. With only the first guard neutralised, a run_id
    # that genuinely resolves outside the root must produce PATH_OUTSIDE_ROOT and write nothing.
    # Measured: without `_require_in_root` this same call writes `<root>/../escape.json` to disk.
    monkeypatch.setattr(aa4_run_record_sink, "_run_id_is_malformed", lambda run_id: False)
    escaping = sink({"run_id": "../escape"})

    assert escaping["written"] is False
    assert escaping["refusal"] == "PATH_OUTSIDE_ROOT"
    assert escaping["relative_path"] is None
    assert escaping["record_sha256"] is None

    # The refusal prevented the write rather than merely labelling it: nothing was created anywhere
    # under tmp_path, inside the root or beside it.
    assert [p for p in tmp_path.rglob("*") if p.is_file()] == []

    # A run_id whose traversal segments cancel back inside the root is NOT an escape, and must
    # still be written -- this guard bounds the resolved location, not the spelling.
    monkeypatch.undo()
    legit = sink({"run_id": "AA4-RUN-LEGIT-20260829T000000"})
    assert legit["written"] is True
    assert legit["refusal"] is None


def test_sink_write_failure_is_returned_not_raised(tmp_path):
    """T-4-20: a real `OSError` is returned, not raised -- driven by creating a directory at the
    exact target filename, never by monkeypatching `open`."""
    run_id = "AA4-RUN-BLOCKED-20260829T000000"
    (tmp_path / "root").mkdir()
    (tmp_path / "root" / f"{run_id}.json").mkdir()

    sink = aa4_run_record_sink.RunRecordSink(tmp_path / "root")
    result = sink({"run_id": run_id})

    assert result["written"] is False
    assert result["refusal"] == "WRITE_FAILED"
    assert set(result["refusal_detail"].keys()) == {"error_type"}
    assert result["refusal_detail"]["error_type"] in ("IsADirectoryError", "PermissionError")


def test_sink_refuses_a_second_seal_of_the_same_run_id_rather_than_overwriting_it(tmp_path):
    """CR-04. A colliding `run_id` must be refused under a named refusal, never silently
    overwritten -- the first sealed record is the one permitted persistence in this milestone and
    must survive a second `__call__` under the same `run_id` untouched."""
    sink = aa4_run_record_sink.RunRecordSink(tmp_path)
    first = sink({"run_id": "AA4-RUN-COLLIDE-20260829T000000", "payload": "first"})
    assert first["written"] is True
    assert first["refusal"] is None

    second = sink({"run_id": "AA4-RUN-COLLIDE-20260829T000000", "payload": "second"})

    assert second["written"] is False
    assert second["refusal"] == "RECORD_ALREADY_SEALED"
    assert second["relative_path"] is None
    assert second["record_sha256"] is None

    on_disk = (tmp_path / "AA4-RUN-COLLIDE-20260829T000000.json").read_text(encoding="utf-8")
    assert '"payload": "first"' in on_disk
    assert '"payload": "second"' not in on_disk


def test_sink_never_raises_on_a_non_serializable_record_field(tmp_path):
    """CR-05(a). `json.dumps` raises `TypeError` on a `set` -- previously uncontained because
    `serialize_record`/`record_sha256` ran outside the sink's `try` block."""
    sink = aa4_run_record_sink.RunRecordSink(tmp_path)

    result = sink({"run_id": "AA4-RUN-BADFIELD-20260829T000000", "payload": {1, 2, 3}})

    assert result["written"] is False
    assert result["refusal"] == "RECORD_NOT_SERIALIZABLE"
    assert result["refusal_detail"] == {"error_type": "TypeError"}
    assert result["relative_path"] is None
    assert result["record_sha256"] is None
    assert list(tmp_path.rglob("*.json")) == []


def test_sink_never_raises_on_a_run_id_containing_a_nul_byte(tmp_path):
    """CR-05(b). A NUL byte in `run_id` passes `_run_id_is_malformed` (NUL is not one of the
    forbidden characters) and previously reached `Path.resolve()`, which raises `ValueError` --
    uncontained because only `RunPathOutsideEvidenceRootError` was caught at that call site."""
    sink = aa4_run_record_sink.RunRecordSink(tmp_path)

    result = sink({"run_id": "AA4-RUN-NUL\x00BYTE"})

    assert result["written"] is False
    assert result["refusal"] == "RUN_ID_MALFORMED"
    assert result["refusal_detail"]["error_type"] == "ValueError"
    assert result["relative_path"] is None
    assert result["record_sha256"] is None
    assert list(tmp_path.rglob("*.json")) == []


def test_serializer_is_deterministic_across_key_insertion_order():
    record_one = {"b": 1, "a": 2, "c": {"y": 1, "x": 2}}
    record_two = {"c": {"x": 2, "y": 1}, "a": 2, "b": 1}

    text_one = aa4_run_record_sink.serialize_record(record_one)
    text_two = aa4_run_record_sink.serialize_record(record_two)

    assert text_one == text_two
    assert aa4_run_record_sink.record_sha256(record_one) == aa4_run_record_sink.record_sha256(
        record_two
    )
    assert "\r" not in text_one


def test_validator_accepts_a_valid_sealed_record():
    """The positive-reach control for the validator: proves the three tests below are not
    passing merely because the validator rejects everything."""
    validator = aa4_run_record_sink.SealedRecordValidator()
    result = validator(_valid_sealed_record())
    assert result == {"validator_available": True, "valid": True, "errors": []}


def test_validator_rejects_a_record_missing_a_required_field():
    validator = aa4_run_record_sink.SealedRecordValidator()
    missing_field = _valid_sealed_record()
    del missing_field["run_id"]

    result = validator(missing_field)

    assert result["validator_available"] is True
    assert result["valid"] is False
    assert any("is a required property" in message for message in result["errors"])


def test_validator_rejects_a_record_with_an_unlisted_top_level_key():
    validator = aa4_run_record_sink.SealedRecordValidator()
    extra_key_record = _valid_sealed_record()
    extra_key_record["promotion_state"] = "PROMOTED"

    result = validator(extra_key_record)

    assert result["validator_available"] is True
    assert result["valid"] is False
    assert any(
        "Additional properties are not allowed" in message for message in result["errors"]
    )


def test_validator_reports_unavailable_when_the_schema_cannot_be_loaded(monkeypatch, tmp_path):
    """The D-11 discriminator: the schema cannot be found, so the verdict must be
    validator_available: False rather than a misleading valid: False."""
    validator = aa4_run_record_sink.SealedRecordValidator()
    monkeypatch.setattr(aa4_run_record_sink, "SCHEMA_DIR", tmp_path)

    result = validator(_valid_sealed_record())

    assert result["validator_available"] is False
    assert result["valid"] is False


def _real_evidence_root_offenders() -> list[str]:
    """Arm one's predicate: every `*.json` file under `EVIDENCE_RUNS_DIR`, or an empty list when
    the root does not exist or holds none."""
    root = aa4_run_record_sink.EVIDENCE_RUNS_DIR
    if not root.exists():
        return []
    return [str(path) for path in root.rglob("*.json")]


def _phase_four_test_files() -> list[Path]:
    """Every Phase 4 test file, derived from the tree rather than an enumeration that could omit
    one (the T-2-43 lesson)."""
    tests_dir = Path(__file__).resolve().parent
    markers = ("aa4_run_orchestration", "aa4_run_record_sink", "aa4_sealed_run_record")
    ignored_dirs = {"__pycache__", ".pytest-temp"}
    found: list[Path] = []
    for path in tests_dir.rglob("*.py"):
        if any(part in ignored_dirs for part in path.parts):
            continue
        if any(marker in path.name for marker in markers):
            found.append(path)
    return found


def _run_record_sink_constructions_without_tmp_path(source: str) -> list[str]:
    """Arm two's predicate: the source text of every `RunRecordSink(...)` call in `source` whose
    own text does not contain `tmp_path` -- reported as offenders."""
    tree = ast.parse(source)
    offenders: list[str] = []
    for node in ast.walk(tree):
        if not isinstance(node, ast.Call):
            continue
        is_sink_call = (isinstance(node.func, ast.Name) and node.func.id == "RunRecordSink") or (
            isinstance(node.func, ast.Attribute) and node.func.attr == "RunRecordSink"
        )
        if not is_sink_call:
            continue
        call_source = ast.unparse(node)
        if "tmp_path" not in call_source:
            offenders.append(call_source)
    return offenders


def test_full_suite_never_writes_the_real_evidence_root(tmp_path):
    """D4-16. Two arms plus their inline synthetic controls.

    Neither arm deletes anything. Both rejected alternatives are deliberately not taken here:
    exercising the shipped default against the real root, and cleaning up after the suite. A
    stale record left between runs is exactly what could make the golden byte comparison (D4-03,
    plan 04-06) pass for the wrong reason, and a recursive delete in a suite that runs on every
    commit is unacceptable in a worktree carrying this much unrelated user work (T-1-11).
    """
    # Arm one: the real root holds no *.json.
    offenders = _real_evidence_root_offenders()
    assert offenders == [], f"the real evidence root is not empty: {offenders}"

    # Inline synthetic control for arm one: a directory containing one *.json must be reported
    # as non-empty by the identical predicate shape.
    control_dir = tmp_path / "control_root"
    control_dir.mkdir()
    (control_dir / "AA4-RUN-CONTROL.json").write_text("{}", encoding="utf-8")
    control_offenders = [str(path) for path in control_dir.rglob("*.json")]
    assert control_offenders, "arm one's own predicate failed to detect its synthetic control"

    # Arm two: every RunRecordSink(...) construction across the derived Phase 4 test files
    # passes an argument whose source text contains tmp_path.
    phase_four_files = _phase_four_test_files()
    assert len(phase_four_files) >= 3, (
        f"expected at least three Phase 4 test files, found {len(phase_four_files)}: "
        f"{phase_four_files}"
    )
    for path in phase_four_files:
        source = path.read_text(encoding="utf-8")
        file_offenders = _run_record_sink_constructions_without_tmp_path(source)
        assert not file_offenders, f"{path} constructs a sink without tmp_path: {file_offenders}"

    # Inline synthetic control for arm two: a construction naming the real root must be reported
    # as an offender by the identical predicate.
    synthetic_offenders = _run_record_sink_constructions_without_tmp_path(
        "RunRecordSink(EVIDENCE_RUNS_DIR)"
    )
    assert synthetic_offenders == ["RunRecordSink(EVIDENCE_RUNS_DIR)"]
