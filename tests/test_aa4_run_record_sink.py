"""The sink's own tests: traversal refusals with their reach control, the never-raises write
path, serializer determinism, the validator's unavailable-versus-invalid discriminator, and
D4-16's real-root-untouched assertion.

Every test that constructs a `RunRecordSink` passes an injected `tmp_path`-derived root -- never
`EVIDENCE_RUNS_DIR`. No test deletes anything.
"""

import ast
import hashlib
import os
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


# DI-31-SUITE-01. The real `evidence/` was absent until the developer's one authorized DEMO-1B
# run (CLAUDE.md § Scope amendment) wrote its package into this one run directory. Nothing else
# may exist under `evidence/`: not the AA4 root, not a second run directory, not a loose file.
#
# P31R5-WR-01..05, IN-01, IN-04 (31-REVIEW-5.md): the root is anchored to this file's repository,
# not the working directory; an existing root is never the same state as an absent one; a present
# root must hold the authorized package, by the digest the run printed; a symlink or junction is
# reported and never followed; and the state carries digests, so a failure prints no evidence bytes.
_REAL_EVIDENCE_ROOT = Path(__file__).resolve().parents[1] / "evidence"
_AUTHORIZED_RUN_DIRECTORY = "demo1a_runs/demo1b-riskmvp-42aa362c7698"
_AUTHORIZED_EVIDENCE_DIRECTORIES = (".", "demo1a_runs", _AUTHORIZED_RUN_DIRECTORY)
_AUTHORIZED_PACKAGE = _AUTHORIZED_RUN_DIRECTORY + "/package.json"
# The `package_sha256:` line the developer's run printed (31-06-SUMMARY.md § Task 2).
_AUTHORIZED_PACKAGE_SHA256 = "7b236e26df7a2133622d3bc790a22f87a14101793748175e33d7907994d48e7e"
# `_state_digest` of the real tree, measured after the run (31-RED-OBSERVATIONS.md, P31R5 fix).
_AUTHORIZED_EVIDENCE_STATE_SHA256 = (
    "bf72b537aab0b8733ffd8c24765dd49ef3c725a35ed2925048e13af5edde25a7"
)
_KIND_DIRECTORY = "directory"
_KIND_LINK = "link"
_KIND_OTHER = "other"


def _is_link(path: Path) -> bool:
    return path.is_symlink() or path.is_junction()


def _entry_kind(path: Path) -> str:
    """`link` for a symlink or junction (never followed), `directory`, a regular file's sha256,
    or `other`."""
    if _is_link(path):
        return _KIND_LINK
    if path.is_dir():
        return _KIND_DIRECTORY
    if path.is_file():
        return hashlib.sha256(path.read_bytes()).hexdigest()
    return _KIND_OTHER


def _evidence_tree_state(evidence_root: Path) -> tuple[tuple[str, str], ...]:
    """`()` only when `evidence_root` is absent. Otherwise the root as `"."` and every entry
    beneath it, sorted, each as its POSIX-relative path and its `_entry_kind`. A link is recorded
    and not descended into; a directory that cannot be listed raises."""
    if not _is_link(evidence_root) and not evidence_root.exists():
        return ()
    entries: list[tuple[str, str]] = [(".", _entry_kind(evidence_root))]
    pending = [evidence_root] if entries[0][1] == _KIND_DIRECTORY else []
    while pending:
        directory = pending.pop()
        for child in directory.iterdir():
            kind = _entry_kind(child)
            entries.append((child.relative_to(evidence_root).as_posix(), kind))
            if kind == _KIND_DIRECTORY:
                pending.append(child)
    return tuple(sorted(entries))


def _state_digest(state: tuple[tuple[str, str], ...]) -> str:
    lines = "".join(f"{relative}\t{kind}\n" for relative, kind in state)
    return hashlib.sha256(lines.encode("utf-8")).hexdigest()


def _unauthorized_evidence_entries(evidence_root: Path, *, package_sha256: str) -> list[str]:
    """Empty for an absent root. For a present one: every entry that is not the root, the
    authorized run directory, its one parent, or a regular file or directory beneath the run
    directory; every link, wherever it is; anything but a directory standing where one of the
    three directories belongs; and the authorized package itself when it is missing or does not
    hash to `package_sha256`."""
    state = _evidence_tree_state(evidence_root)
    if not state:
        return []
    offenders: set[str] = set()
    for relative, kind in state:
        if relative in _AUTHORIZED_EVIDENCE_DIRECTORIES:
            if kind != _KIND_DIRECTORY:
                offenders.add(relative)
        elif not relative.startswith(_AUTHORIZED_RUN_DIRECTORY + "/") or kind in (
            _KIND_LINK,
            _KIND_OTHER,
        ):
            offenders.add(relative)
    if dict(state).get(_AUTHORIZED_PACKAGE) != package_sha256:
        offenders.add(_AUTHORIZED_PACKAGE)
    return sorted(offenders)


def _make_directory_link(target: Path, link: Path) -> None:
    """A directory junction on Windows (no privilege needed), a symlink elsewhere."""
    if os.name == "nt":
        import _winapi

        _winapi.CreateJunction(str(target), str(link))
    else:
        os.symlink(target, link, target_is_directory=True)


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
    evidence_before = _evidence_tree_state(_REAL_EVIDENCE_ROOT)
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

    # The refusal did not escape into the real tree either. This line read
    # `assert Path("evidence").exists() is False` until the one authorized run (DI-31-SUITE-01):
    # `evidence/` is absent, or holds that run's directory and nothing else, with the package the
    # run printed and the state measured after it; and it is unchanged by this test.
    assert Path("pyproject.toml").is_file() is True
    evidence_after = _evidence_tree_state(_REAL_EVIDENCE_ROOT)
    assert (
        _unauthorized_evidence_entries(
            _REAL_EVIDENCE_ROOT, package_sha256=_AUTHORIZED_PACKAGE_SHA256
        )
        == []
    )
    assert evidence_after == evidence_before
    assert evidence_after == () or _state_digest(evidence_after) == (
        _AUTHORIZED_EVIDENCE_STATE_SHA256
    )


def _control_tree(root: Path) -> tuple[Path, str]:
    """The authorized shape built under `root`, with a stand-in package; returns the run
    directory and that package's digest."""
    run_directory = root / "demo1a_runs" / "demo1b-riskmvp-42aa362c7698"
    (run_directory / "retained_responses").mkdir(parents=True)
    (run_directory / "package.json").write_bytes(b"{}")
    (run_directory / "retained_responses" / "RESP-0001.body").write_bytes(b"{}")
    return run_directory, hashlib.sha256(b"{}").hexdigest()


def test_the_real_evidence_check_reports_everything_but_the_authorized_run(tmp_path):
    """DI-31-SUITE-01's control: the predicate the test above applies to the real `evidence/`
    accepts an absent root and the one authorized run directory, and reports everything else.
    Built under `tmp_path`; nothing is written to the real tree."""
    root = tmp_path / "evidence"
    assert _evidence_tree_state(root) == ()
    assert _unauthorized_evidence_entries(root, package_sha256="unused") == []

    # P31R6-IN-03: the watched root is the parent of the sink module's own real root, so a
    # `hayes_verify` imported from another checkout fails here.
    assert aa4_run_record_sink.EVIDENCE_RUNS_DIR.parent == _REAL_EVIDENCE_ROOT

    run_directory, package_sha256 = _control_tree(root)
    assert _unauthorized_evidence_entries(root, package_sha256=package_sha256) == []
    assert [relative for relative, _kind in _evidence_tree_state(root)] == [
        ".",
        "demo1a_runs",
        "demo1a_runs/demo1b-riskmvp-42aa362c7698",
        "demo1a_runs/demo1b-riskmvp-42aa362c7698/package.json",
        "demo1a_runs/demo1b-riskmvp-42aa362c7698/retained_responses",
        "demo1a_runs/demo1b-riskmvp-42aa362c7698/retained_responses/RESP-0001.body",
    ]

    # A changed byte of the same length, in a retained response, is a changed state and digest.
    state_before = _evidence_tree_state(root)
    (run_directory / "retained_responses" / "RESP-0001.body").write_bytes(b"[]")
    assert _evidence_tree_state(root) != state_before
    assert _state_digest(_evidence_tree_state(root)) != _state_digest(state_before)
    assert _unauthorized_evidence_entries(root, package_sha256=package_sha256) == []

    # A package that does not hash to the expected digest is reported by name.
    package = "demo1a_runs/demo1b-riskmvp-42aa362c7698/package.json"
    (run_directory / "package.json").write_bytes(b"[]")
    assert _unauthorized_evidence_entries(root, package_sha256=package_sha256) == [package]
    (run_directory / "package.json").write_bytes(b"{}")

    # The AA4 root, a sibling run directory sharing the name's prefix, and a loose file.
    (root / "aa4_runs").mkdir()
    (root / "aa4_runs" / "AA4-RUN-ESCAPE.json").write_bytes(b"{}")
    (root / "demo1a_runs" / "demo1b-riskmvp-42aa362c7698-second").mkdir()
    (root / "escape.json").write_bytes(b"{}")
    assert _unauthorized_evidence_entries(root, package_sha256=package_sha256) == [
        "aa4_runs",
        "aa4_runs/AA4-RUN-ESCAPE.json",
        "demo1a_runs/demo1b-riskmvp-42aa362c7698-second",
        "escape.json",
    ]


def test_the_real_evidence_check_reports_an_incomplete_or_misshapen_root(tmp_path):
    """P31R5-WR-01, WR-02: an existing root is never the absent state, and a root without the
    authorized package is reported, as is a file where the root or a directory belongs."""
    empty_root = tmp_path / "empty"
    empty_root.mkdir()
    assert _evidence_tree_state(empty_root) == ((".", "directory"),)
    assert _evidence_tree_state(empty_root) != _evidence_tree_state(tmp_path / "absent")
    assert _unauthorized_evidence_entries(empty_root, package_sha256="x") == [_AUTHORIZED_PACKAGE]

    skeleton_root = tmp_path / "skeleton"
    (skeleton_root / "demo1a_runs").mkdir(parents=True)
    assert _unauthorized_evidence_entries(skeleton_root, package_sha256="x") == [
        _AUTHORIZED_PACKAGE
    ]

    file_root = tmp_path / "evidence_as_a_file"
    file_root.write_bytes(b"{}")
    assert _unauthorized_evidence_entries(file_root, package_sha256="x") == [
        ".",
        _AUTHORIZED_PACKAGE,
    ]

    file_parent_root = tmp_path / "file_parent"
    file_parent_root.mkdir()
    (file_parent_root / "demo1a_runs").write_bytes(b"{}")
    assert _unauthorized_evidence_entries(file_parent_root, package_sha256="x") == [
        "demo1a_runs",
        _AUTHORIZED_PACKAGE,
    ]

    file_run_root = tmp_path / "file_run"
    (file_run_root / "demo1a_runs").mkdir(parents=True)
    (file_run_root / "demo1a_runs" / "demo1b-riskmvp-42aa362c7698").write_bytes(b"{}")
    assert _unauthorized_evidence_entries(file_run_root, package_sha256="x") == [
        _AUTHORIZED_RUN_DIRECTORY,
        _AUTHORIZED_PACKAGE,
    ]


def test_the_real_evidence_check_reports_a_link_and_never_follows_it(tmp_path):
    """P31R5-WR-03: a junction or symlink at the root, at either directory, or beneath the run
    directory is reported, and nothing behind it is read as part of the tree."""
    elsewhere = tmp_path / "elsewhere"
    _run_directory, package_sha256 = _control_tree(elsewhere)

    # At the root: the link hides a complete, authorized-looking tree.
    linked_root = tmp_path / "linked_root"
    _make_directory_link(elsewhere, linked_root)
    assert _evidence_tree_state(linked_root) == ((".", "link"),)
    assert _unauthorized_evidence_entries(linked_root, package_sha256=package_sha256) == [
        ".",
        _AUTHORIZED_PACKAGE,
    ]

    # At `demo1a_runs`.
    linked_parent = tmp_path / "linked_parent"
    linked_parent.mkdir()
    _make_directory_link(elsewhere / "demo1a_runs", linked_parent / "demo1a_runs")
    assert _evidence_tree_state(linked_parent) == ((".", "directory"), ("demo1a_runs", "link"))
    assert _unauthorized_evidence_entries(linked_parent, package_sha256=package_sha256) == [
        "demo1a_runs",
        _AUTHORIZED_PACKAGE,
    ]

    # At the run directory.
    linked_run = tmp_path / "linked_run"
    (linked_run / "demo1a_runs").mkdir(parents=True)
    _make_directory_link(
        elsewhere / "demo1a_runs" / "demo1b-riskmvp-42aa362c7698",
        linked_run / "demo1a_runs" / "demo1b-riskmvp-42aa362c7698",
    )
    assert _unauthorized_evidence_entries(linked_run, package_sha256=package_sha256) == [
        _AUTHORIZED_RUN_DIRECTORY,
        _AUTHORIZED_PACKAGE,
    ]

    # Beneath the run directory: the tree is otherwise authorized, and the link is the offender.
    linked_inside = tmp_path / "linked_inside"
    inside_run, inside_sha256 = _control_tree(linked_inside)
    outside = tmp_path / "outside"
    outside.mkdir()
    (outside / "hidden.json").write_bytes(b"{}")
    _make_directory_link(outside, inside_run / "more")
    assert _unauthorized_evidence_entries(linked_inside, package_sha256=inside_sha256) == [
        _AUTHORIZED_RUN_DIRECTORY + "/more"
    ]
    state_before = _evidence_tree_state(linked_inside)
    assert not any("hidden.json" in relative for relative, _kind in state_before)

    # P31R6-WR-01: a dangling link at the root is a present root, never the absent state.
    # The target is renamed away after the link is made: a junction cannot be made to a missing
    # target, and no test in this file deletes anything.
    dangling_root = tmp_path / "dangling_root"
    target = tmp_path / "target"
    target.mkdir()
    _make_directory_link(target, dangling_root)
    target.rename(tmp_path / "target_moved")
    assert not dangling_root.exists()
    assert _evidence_tree_state(dangling_root) == ((".", "link"),)
    assert _unauthorized_evidence_entries(dangling_root, package_sha256="x") == [
        ".",
        _AUTHORIZED_PACKAGE,
    ]

    # The target is renamed back, so no dangling link outlives this test. The basetemp is inside
    # the repository (`--basetemp=.pytest-temp`), and a whole-repository `os.walk` that re-raises
    # (`demo0_runtime_gap_matrix._walk_repository_files`) fails on a link whose target is gone:
    # six `tests/test_demo0_runtime_gap_matrix*.py` tests failed in the full suite and passed alone.
    (tmp_path / "target_moved").rename(target)
    assert dangling_root.exists()


def test_the_real_evidence_check_treats_a_symlink_as_a_link(tmp_path, monkeypatch):
    """P31R6-WR-01: the symlink half of `_is_link`, pinned on every platform. No symlink is made
    (that needs a privilege on Windows): `Path.is_symlink` answers true for one directory, one
    file and one absent root, which is what a directory symlink, a file symlink and a dangling
    symlink each report."""
    root = tmp_path / "evidence"
    run_directory, package_sha256 = _control_tree(root)
    (run_directory / "more").mkdir()
    (run_directory / "more" / "hidden.json").write_bytes(b"{}")
    (run_directory / "extra.json").write_bytes(b"{}")
    assert _unauthorized_evidence_entries(root, package_sha256=package_sha256) == []
    assert any("hidden.json" in relative for relative, _kind in _evidence_tree_state(root))

    absent_root = tmp_path / "absent_root"
    assert _evidence_tree_state(absent_root) == ()

    as_symlinks = {run_directory / "more", run_directory / "extra.json", absent_root}
    real_is_symlink = Path.is_symlink
    monkeypatch.setattr(
        Path, "is_symlink", lambda self: self in as_symlinks or real_is_symlink(self)
    )

    state = dict(_evidence_tree_state(root))
    assert state[_AUTHORIZED_RUN_DIRECTORY + "/more"] == "link"
    assert state[_AUTHORIZED_RUN_DIRECTORY + "/extra.json"] == "link"
    assert not any("hidden.json" in relative for relative in state)
    assert _unauthorized_evidence_entries(root, package_sha256=package_sha256) == [
        _AUTHORIZED_RUN_DIRECTORY + "/extra.json",
        _AUTHORIZED_RUN_DIRECTORY + "/more",
    ]
    assert _evidence_tree_state(absent_root) == ((".", "link"),)
    assert _unauthorized_evidence_entries(absent_root, package_sha256="x") == [
        ".",
        _AUTHORIZED_PACKAGE,
    ]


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
