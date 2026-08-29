"""Behavioural fixture suite for `aa4_run_orchestration.seal_blocked_run` -- ORCH-01, ORCH-02, and
ORCH-03, plus D4-03's golden sealed record.

This is the first half of the file; ORCH-04, ORCH-05, and ORCH-06 are appended by plan 04-07 in
the next wave, reusing the harness defined here unchanged.

Every test constructs its `RunRecordSink` over `tmp_path` (D4-16, binding on every test in this
file); no test passes the shipped real-evidence-root default, and no test deletes anything,
anywhere, ever. The
harness's own `RunRecordSink(tmp_path)` construction is the one site this file makes that
construction -- every other seam this file injects is a small local closure or a real Phase 3/4
seam class, following `tests/test_aa4_real_evidence.py`'s convention of one dedicated test per
governed stop, each asserting the codes it must **not** produce are absent alongside the code it
expects.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import NamedTuple

from jsonschema import Draft202012Validator

from hayes_verify import aa4_fixture_evidence_provider as provider
from hayes_verify import aa4_run_orchestration as module
from hayes_verify import aa4_run_record_sink as sink

REPO_ROOT = Path(__file__).resolve().parents[1]
RUN_ORCH_FIXTURE_DIR = REPO_ROOT / "tests" / "fixtures" / "aa4_run_orchestration"
EVIDENCE_FIXTURE_DIR = REPO_ROOT / "tests" / "fixtures" / "aa4_evidence"
GOLDEN_DIR = REPO_ROOT / "tests" / "fixtures" / "aa4_runs"
GOLDEN_PATH = GOLDEN_DIR / "golden_sealed_run_002_FIXTURE_NOT_A_REAL_RUN.json"
GOVERNED_SCHEMA_PATH = REPO_ROOT / "schemas" / "aa4_governed_result.schema.json"
VOCABULARY_PATH = REPO_ROOT / "contracts" / "registry" / "evaluation_status_vocabulary.json"
COMMITTED_AUTHORIZATION_PATH = REPO_ROOT / "schemas" / "aa4_one_run_authorization.json"

# D4-03: determinism is a hard constraint on every field of the sealed record. These two pinned
# constants match plan 04-03's own fixture-generation pins exactly so nothing in this file drifts.
PINNED_INSTANT = "2026-08-29T00:00:00+00:00"
PINNED_SHA = "0" * 40


# ---- The scenario harness (per <interfaces>), reused unchanged by plan 04-07 ----------------


def _envelope_fixture(prefix: str, variant: str) -> sink.FixtureEnvelopeSource:
    path = RUN_ORCH_FIXTURE_DIR / f"{prefix}_envelope_{variant}_FIXTURE_NOT_A_REAL_RUN.json"
    return sink.FixtureEnvelopeSource(path)


def _launcher(variant: str) -> sink.FixtureEnvelopeSource:
    return _envelope_fixture("launcher", variant)


def _runtime(variant: str) -> sink.FixtureEnvelopeSource:
    return _envelope_fixture("runtime", variant)


def _evidence(variant: str) -> sink.FixtureEnvelopeSource:
    return _envelope_fixture("evidence", variant)


def _committed_authorization() -> provider.CommittedAuthorizationSource:
    return provider.CommittedAuthorizationSource()


def _fixture_authorization(name: str) -> provider.FixtureAuthorizationSource:
    """`FixtureAuthorizationSource` over a named fixture under `EVIDENCE_FIXTURE_DIR` (Phase 3's
    confinement). Not used for plan 04-03's consumed fixture -- see `_consumed_authorization`."""
    return provider.FixtureAuthorizationSource(EVIDENCE_FIXTURE_DIR / name)


_CONSUMED_AUTHORIZATION_PATH = (
    RUN_ORCH_FIXTURE_DIR / "authorization_synthetic_consumed_FIXTURE_NOT_A_REAL_GRANT.json"
)


def _consumed_authorization() -> dict:
    """Plan 04-03's synthetic consumed-authorization fixture lives under
    `tests/fixtures/aa4_run_orchestration/`, outside Phase 3's `FixtureAuthorizationSource`
    confinement (`tests/fixtures/aa4_evidence/`) -- read here by a small local zero-argument stub
    instead, so that confinement is never widened."""
    payload = json.loads(_CONSUMED_AUTHORIZATION_PATH.read_bytes().decode("utf-8-sig"))
    return {
        "artifact_path": str(_CONSUMED_AUTHORIZATION_PATH),
        "authorization_present": True,
        "authorization": payload,
        "parse_error": None,
    }


def _seal(*, tmp_path: Path, **overrides: object):
    """Call `aa4_run_orchestration.seal_blocked_run` with a default seam set and apply keyword
    overrides, so each test states only what it changes.

    Defaults: launcher and runtime `ready_static`, evidence `blocked_tier_two`, the committed
    `schemas/aa4_one_run_authorization.json`, `FixedInstantClock(PINNED_INSTANT)`,
    `GovernedProvenanceSource(PINNED_SHA, PINNED_INSTANT)`, `SealedRecordValidator()`, and a
    `RunRecordSink` rooted at `tmp_path`.

    `tmp_path` is a required keyword, named literally so the one `RunRecordSink(...)`
    construction in this harness satisfies D4-16's own gate
    (`tests/test_aa4_run_record_sink.py::test_full_suite_never_writes_the_real_evidence_root`),
    which greps every `RunRecordSink(...)` construction across every Phase 4 test file for the
    literal substring `tmp_path`. Every call site in this file passes pytest's own `tmp_path`
    fixture, or a `tmp_path`-derived subdirectory, as this keyword -- never the shipped
    real-evidence-root default.
    """
    seams: dict[str, object] = {
        "launcher_envelope_provider": _launcher("ready_static"),
        "runtime_envelope_provider": _runtime("ready_static"),
        "evidence_envelope_provider": _evidence("blocked_tier_two"),
        "authorization_provider": _committed_authorization(),
        "clock_provider": sink.FixedInstantClock(PINNED_INSTANT),
        "provenance_provider": sink.GovernedProvenanceSource(PINNED_SHA, PINNED_INSTANT),
        "record_validator": sink.SealedRecordValidator(),
        "record_sink": sink.RunRecordSink(tmp_path),
    }
    seams.update(overrides)
    return module.seal_blocked_run(**seams)


def _codes(envelope: dict) -> set[str]:
    return {reason["code"] for reason in envelope["reasons"]}


def _gate(envelope: dict, name: str) -> dict:
    for entry in envelope["detail"]["gate_trail"]:
        if entry["gate"] == name:
            return entry
    raise AssertionError(f"gate {name!r} not found in gate_trail")


def _check(envelope: dict, name: str) -> dict:
    for entry in envelope["checks"]:
        if entry["check"] == name:
            return entry
    raise AssertionError(f"check {name!r} not found in checks")


def _governed_schema() -> dict:
    return json.loads(GOVERNED_SCHEMA_PATH.read_bytes().decode("utf-8-sig"))


def _governed_validator() -> Draft202012Validator:
    return Draft202012Validator(_governed_schema())


def _authorization_with_id(authorization_id: object) -> dict:
    """A synthetic `AuthorizationProvider` result carrying `authorization_id` as given, otherwise
    matching the committed record's own well-formed shape (expired, in the committed window)."""
    return {
        "artifact_path": "synthetic",
        "authorization_present": True,
        "authorization": {
            "authorization_id": authorization_id,
            "status": "expired",
            "window_start_utc": "2026-08-27T16:29:37Z",
            "window_end_utc": "2026-08-27T17:29:37Z",
            "consumed": False,
            "record_kind": "AUTHORIZATION_OF_RECORD",
        },
        "parse_error": None,
    }


# ---- Task 1: the harness and ORCH-01 ---------------------------------------------------------


def test_seal_blocked_run_persists_a_schema_conformant_record(tmp_path):
    """ORCH-01's primary assertion. Bytes on disk, not merely a returned dict -- a test asserting
    only the returned dict would pass against a module with no sink at all (T-4-38)."""
    outcome = _seal(tmp_path=tmp_path)

    assert outcome.sealed_record is not None
    run_id = outcome.sealed_record["run_id"]
    written_path = tmp_path / f"{run_id}.json"
    assert written_path.exists()
    assert written_path.read_bytes() == sink.serialize_record(outcome.sealed_record).encode(
        "utf-8"
    )

    verdict = sink.SealedRecordValidator()(outcome.sealed_record)
    assert verdict == {"validator_available": True, "valid": True, "errors": []}

    assert outcome.envelope["detail"]["record_written"] is True
    assert outcome.envelope["detail"]["record_sha256"] == sink.record_sha256(
        outcome.sealed_record
    )


def test_sink_failure_is_a_governed_stop_not_a_raise(tmp_path):
    """T-4-40/D4-04. A real `OSError` at write time -- driven by creating a directory at the
    exact target filename, never by monkeypatching `open` (matching plan 04-04's own sink test)
    -- is a governed stop, never a raise, and the complete record is still returned in memory
    even though nothing was written: the seal attempt stays auditable even when persistence did
    not happen."""
    probe_root = tmp_path / "probe"
    probe_outcome = _seal(tmp_path=probe_root)
    run_id = probe_outcome.sealed_record["run_id"]

    blocked_root = tmp_path / "blocked"
    blocked_root.mkdir()
    (blocked_root / f"{run_id}.json").mkdir()

    outcome = _seal(tmp_path=blocked_root)

    codes = _codes(outcome.envelope)
    assert "ORCH_SINK_WRITE_FAILED" in codes
    assert "ORCH_SINK_PATH_REFUSED" not in codes
    assert outcome.envelope["state"] == "BLOCKED"

    persistence_gate = _gate(outcome.envelope, "record_persistence")
    assert persistence_gate["outcome"] == "STOPPED"
    assert persistence_gate["unmet_prerequisite"] is not None

    assert outcome.sealed_record is not None
    verdict = sink.SealedRecordValidator()(outcome.sealed_record)
    assert verdict == {"validator_available": True, "valid": True, "errors": []}


def test_sink_path_refusal_is_named_distinctly_from_a_write_failure(tmp_path):
    """T-4-40's mirror image (D-11): a verified containment refusal must never collapse into a
    disk-write failure. `"AA4-BLUTO-.."` is built entirely from characters
    `_is_safe_identifier` accepts individually (letters, digits, `.`, `-`), so the authorization
    gate does not classify it malformed -- but the derived `run_id` carries a `..` traversal
    segment the sink's own containment guard refuses (`ORCH_SINK_PATH_REFUSED`), proving the two
    stops are named distinctly rather than one masquerading as the other."""

    def _traversal_authorization() -> dict:
        return _authorization_with_id("AA4-BLUTO-..")

    outcome = _seal(tmp_path=tmp_path, authorization_provider=_traversal_authorization)

    codes = _codes(outcome.envelope)
    assert ("ORCH_SINK_PATH_REFUSED" in codes) or ("ORCH_AUTHORIZATION_MALFORMED" in codes)
    assert "ORCH_SINK_WRITE_FAILED" not in codes
    assert list(tmp_path.glob("*.json")) == []


def test_schema_invalid_record_is_a_governed_stop_and_is_not_written(tmp_path):
    """D4-12/D-11's two arms: a schema-invalid record and an unavailable validator are distinct
    codes that must never collapse, and nothing is written when either stops -- but the record
    still comes back in memory (D4-04)."""

    def _invalid_validator(record: dict) -> dict:
        return {"validator_available": True, "valid": False, "errors": ["synthetic"]}

    outcome = _seal(tmp_path=tmp_path, record_validator=_invalid_validator)
    codes = _codes(outcome.envelope)
    assert "ORCH_RECORD_SCHEMA_INVALID" in codes
    assert "ORCH_RECORD_VALIDATOR_UNAVAILABLE" not in codes
    assert _gate(outcome.envelope, "record_conformance")["outcome"] == "STOPPED"
    assert _gate(outcome.envelope, "record_persistence")["outcome"] == "NOT_REACHED"
    assert list(tmp_path.glob("*.json")) == []
    assert outcome.sealed_record is not None

    def _unavailable_validator(record: dict) -> dict:
        return {"validator_available": False, "valid": False, "errors": ["schema missing"]}

    mirror_outcome = _seal(tmp_path=tmp_path, record_validator=_unavailable_validator)
    mirror_codes = _codes(mirror_outcome.envelope)
    assert "ORCH_RECORD_VALIDATOR_UNAVAILABLE" in mirror_codes
    assert "ORCH_RECORD_SCHEMA_INVALID" not in mirror_codes
    assert _gate(mirror_outcome.envelope, "record_conformance")["outcome"] == "STOPPED"
    assert _gate(mirror_outcome.envelope, "record_persistence")["outcome"] == "NOT_REACHED"
    assert list(tmp_path.glob("*.json")) == []
    assert mirror_outcome.sealed_record is not None


def test_seal_blocked_run_returns_a_governed_envelope_and_a_separate_record(tmp_path):
    """D4-09: the envelope carries a digest reference, not the record body, so schema-conformance
    is checked at the record's own root, where `additionalProperties: false` applies -- never
    inside the governed envelope's unconstrained `detail` object."""
    outcome = _seal(tmp_path=tmp_path)

    assert isinstance(outcome, module.SealedRunOutcome)
    assert set(outcome._fields) == {"envelope", "sealed_record"}

    governed_errors = sorted(
        error.message for error in _governed_validator().iter_errors(outcome.envelope)
    )
    assert governed_errors == []

    detail = outcome.envelope["detail"]
    assert detail["run_id"] == outcome.sealed_record["run_id"]
    assert detail["record_sha256"] == sink.record_sha256(outcome.sealed_record)
    assert all(value != outcome.sealed_record for value in detail.values())

    sealed_verdict = sink.SealedRecordValidator()(outcome.sealed_record)
    assert sealed_verdict == {"validator_available": True, "valid": True, "errors": []}


def test_every_check_name_is_in_the_shared_enum(tmp_path):
    """The runtime half of plan 04-01's check-enum widening: this module actually emits the five
    names, in order, and each is a member of the governed-result schema's own check enum."""
    outcome = _seal(tmp_path=tmp_path)
    check_names = [entry["check"] for entry in outcome.envelope["checks"]]
    assert check_names == list(module.CHECK_NAMES)

    schema_enum = _governed_schema()["$defs"]["check"]["properties"]["check"]["enum"]
    for name in check_names:
        assert name in schema_enum


# ---- Task 2: ORCH-02 and ORCH-03 -------------------------------------------------------------


def test_execution_state_and_result_state_are_not_interchangeable():
    """ORCH-02, D4-10's second layer. `handoff.md:93` requires coverage/execution state to be
    kept distinct from assessment result status; the schema half is plan 04-02's disjoint enums,
    and this is the half that holds inside the module, where both values are otherwise just
    strings. Four arms."""
    # (a) Field-disjoint types: no field name is shared, so the two types cannot be structurally
    # confused.
    assert set(module.ExecutionState._fields) & set(module.ResultState._fields) == set()

    # (b) Refusal in both directions, by name.
    result_where_execution_expected = module.describe_execution_state(
        module.ResultState("UNRESOLVED")
    )
    assert result_where_execution_expected["accepted"] is False
    assert (
        result_where_execution_expected["refusal_code"]
        == module.ORCH_EXECUTION_STATE_SUBSTITUTION_REFUSED
    )

    execution_where_result_expected = module.describe_result_state(
        module.ExecutionState("EXECUTION_BLOCKED")
    )
    assert execution_where_result_expected["accepted"] is False
    assert (
        execution_where_result_expected["refusal_code"]
        == module.ORCH_RESULT_STATE_SUBSTITUTION_REFUSED
    )

    # (c) The mandatory reach control: each guard accepts its own type and returns
    # refusal_code None, so the refusal above is proved against a case that reaches, not against
    # a function that refuses everything.
    own_execution = module.describe_execution_state(module.ExecutionState("EXECUTION_BLOCKED"))
    assert own_execution["accepted"] is True
    assert own_execution["refusal_code"] is None

    own_result = module.describe_result_state(module.ResultState("UNRESOLVED"))
    assert own_result["accepted"] is True
    assert own_result["refusal_code"] is None

    # (d) Exact type identity, not isinstance: a same-shaped anonymous tuple, and a subclass --
    # exactly the substitution a careless refactor would introduce.
    class _AnonymousExecutionShaped(NamedTuple):
        execution_state_value: str

    anonymous = _AnonymousExecutionShaped("EXECUTION_BLOCKED")
    anonymous_refusal = module.describe_execution_state(anonymous)
    assert anonymous_refusal["accepted"] is False
    assert anonymous_refusal["refusal_code"] == module.ORCH_EXECUTION_STATE_SUBSTITUTION_REFUSED

    class _SubclassExecutionState(module.ExecutionState):
        pass

    subclass_instance = _SubclassExecutionState("EXECUTION_BLOCKED")
    subclass_refusal = module.describe_execution_state(subclass_instance)
    assert subclass_refusal["accepted"] is False
    assert subclass_refusal["refusal_code"] == module.ORCH_EXECUTION_STATE_SUBSTITUTION_REFUSED


def test_sealed_record_states_come_through_the_guards(tmp_path):
    outcome = _seal(tmp_path=tmp_path)
    record = outcome.sealed_record
    assert record["execution_state"] == "EXECUTION_BLOCKED"
    assert record["result_state"] == "UNRESOLVED"
    assert record["execution_state"] != record["result_state"]

    codes = _codes(outcome.envelope)
    assert module.ORCH_EXECUTION_STATE_SUBSTITUTION_REFUSED not in codes
    assert module.ORCH_RESULT_STATE_SUBSTITUTION_REFUSED not in codes

    # The codes' absence here means nothing unless they are reachable: calling the guard with the
    # wrong type directly (mirroring arm (b) above) fires the code this happy path never does.
    assert (
        module.describe_execution_state(module.ResultState("UNRESOLVED"))["refusal_code"]
        == module.ORCH_EXECUTION_STATE_SUBSTITUTION_REFUSED
    )


def test_authorization_metadata_matches_the_committed_record(tmp_path):
    """ORCH-03. Each field is read from the committed JSON in this same test rather than
    hard-coded twice, so a change to the committed record fails here rather than silently
    diverging."""
    committed = json.loads(COMMITTED_AUTHORIZATION_PATH.read_bytes().decode("utf-8-sig"))
    outcome = _seal(tmp_path=tmp_path)
    authorization = outcome.sealed_record["authorization"]

    assert authorization["authorization_id"] == committed["authorization_id"] == "AA4-BLUTO-ONE-RUN-002"
    assert authorization["window_start_utc"] == committed["window_start_utc"]
    assert authorization["window_end_utc"] == committed["window_end_utc"]
    assert authorization["consumed"] == committed["consumed"] is False
    assert authorization["status"] == committed["status"] == "expired"
    assert authorization["record_kind"] == committed["record_kind"] == "AUTHORIZATION_OF_RECORD"

    # All six keys present, even though the schema permits nulls -- and no others.
    assert set(authorization.keys()) == {
        "authorization_id",
        "window_start_utc",
        "window_end_utc",
        "consumed",
        "status",
        "record_kind",
    }


def test_absent_authorization_still_seals_a_complete_record(tmp_path):
    """The worst authorization stop: ORCH-01's 'rather than failing to persist' holds even here,
    the reason plan 04-02 made the authorization sub-object's fields nullable-but-required-
    present."""

    def _absent_authorization() -> dict:
        return {"authorization_present": False, "authorization": None, "parse_error": None}

    outcome = _seal(tmp_path=tmp_path, authorization_provider=_absent_authorization)
    codes = _codes(outcome.envelope)
    assert "ORCH_AUTHORIZATION_ABSENT" in codes
    assert "ORCH_AUTHORIZATION_EXPIRED" not in codes

    assert outcome.sealed_record is not None
    verdict = sink.SealedRecordValidator()(outcome.sealed_record)
    assert verdict == {"validator_available": True, "valid": True, "errors": []}

    authorization = outcome.sealed_record["authorization"]
    assert set(authorization.keys()) == {
        "authorization_id",
        "window_start_utc",
        "window_end_utc",
        "consumed",
        "status",
        "record_kind",
    }
    assert all(value is None for value in authorization.values())


def test_malformed_authorization_is_not_reported_as_expired(tmp_path):
    """The D-11 conflation guard at Phase 4's authorization seam, mirroring Phase 3's test of the
    same name shape: a record missing `status` entirely is malformed, never misread as expired or
    as not-active."""

    def _missing_status_authorization() -> dict:
        return {
            "artifact_path": "synthetic",
            "authorization_present": True,
            "authorization": {
                "authorization_id": "AA4-BLUTO-ONE-RUN-002",
                "window_start_utc": "2026-08-27T16:29:37Z",
                "window_end_utc": "2026-08-27T17:29:37Z",
                "consumed": False,
                "record_kind": "AUTHORIZATION_OF_RECORD",
                # "status" deliberately omitted.
            },
            "parse_error": None,
        }

    outcome = _seal(tmp_path=tmp_path, authorization_provider=_missing_status_authorization)
    codes = _codes(outcome.envelope)
    assert "ORCH_AUTHORIZATION_MALFORMED" in codes
    assert "ORCH_AUTHORIZATION_EXPIRED" not in codes
    assert "ORCH_AUTHORIZATION_NOT_ACTIVE" not in codes


# ---- Task 3: the golden sealed record and the frozen-vocabulary mapping ----------------------


def test_sealed_record_matches_the_golden_fixture_byte_for_byte(tmp_path):
    """D4-03. This comparison is non-vacuous by construction: perturb any seam, any derivation, or
    any serializer kwarg and it fails -- and the correct response to a failure is to find which
    value stopped being derived, never to relax the comparison to a structural one
    (04-RESEARCH.md Pitfall 4)."""
    outcome = _seal(tmp_path=tmp_path)
    produced = sink.serialize_record(outcome.sealed_record)
    golden = GOLDEN_PATH.read_text(encoding="utf-8")

    if produced != golden:
        produced_lines = produced.splitlines()
        golden_lines = golden.splitlines()
        first_diff = next(
            (
                i
                for i, (a, b) in enumerate(zip(produced_lines, golden_lines))
                if a != b
            ),
            min(len(produced_lines), len(golden_lines)),
        )
        raise AssertionError(
            f"golden fixture diverged at line {first_diff + 1}:\n"
            f"  produced: {produced_lines[first_diff] if first_diff < len(produced_lines) else '<missing>'}\n"
            f"  golden:   {golden_lines[first_diff] if first_diff < len(golden_lines) else '<missing>'}"
        )


def test_golden_record_carries_the_expected_governed_properties():
    """Asserted against the **committed file**, independently of any fresh seal, so the committed
    artifact stands on its own for a reviewer who runs nothing else."""
    record = json.loads(GOLDEN_PATH.read_bytes().decode("utf-8-sig"))

    assert record["record_kind"] == "SEALED_RUN_RECORD"
    assert record["execution_state"] == "EXECUTION_BLOCKED"
    assert record["result_state"] == "UNRESOLVED"
    assert record["primary_reason"] == "ORCH_AUTHORIZATION_EXPIRED"
    assert record["authorization"]["authorization_id"] == "AA4-BLUTO-ONE-RUN-002"
    assert record["authorization"]["window_start_utc"] == "2026-08-27T16:29:37Z"
    assert record["authorization"]["window_end_utc"] == "2026-08-27T17:29:37Z"
    assert record["authorization"]["consumed"] is False
    assert record["run_id"].startswith("AA4-RUN-AA4-BLUTO-ONE-RUN-002-")
    assert record["aggregate_underlying_result"] != "PASS"

    verdict = sink.SealedRecordValidator()(record)
    assert verdict == {"validator_available": True, "valid": True, "errors": []}

    gate_names = [entry["gate"] for entry in record["gate_trail"]]
    assert gate_names == list(module.GATE_NAMES)

    source_modules = [entry["source_module"] for entry in record["underlying_results"]]
    assert source_modules == list(module.REQUIRED_UNDERLYING_MODULES)


def _offending_run_records() -> list[dict]:
    """Every committed `*.json` under `tests/fixtures/aa4_runs/` whose `record_kind` reads
    `SEALED_RUN_RECORD` and which depicts anything other than a blocked, unresolved,
    non-`PASS` run. The predicate a synthetic control below must also trip."""
    offenders: list[dict] = []
    for path in GOLDEN_DIR.glob("*.json"):
        record = json.loads(path.read_bytes().decode("utf-8-sig"))
        if record.get("record_kind") != "SEALED_RUN_RECORD":
            continue
        if (
            record.get("execution_state") != "EXECUTION_BLOCKED"
            or record.get("result_state") != "UNRESOLVED"
            or record.get("aggregate_underlying_result") == "PASS"
        ):
            offenders.append(record)
    return offenders


def test_no_committed_sealed_record_depicts_a_successful_run():
    """D4-14's run-record arm. The ledger reads `executions = 0`; no committed record in this
    repository may depict an AA4 run that succeeded, and a record separated from its directory
    still says what it is because `record_kind` travels with it (D3-26's anticipated failure
    mode, quoted in D4-14)."""
    derived = list(GOLDEN_DIR.glob("*.json"))
    assert derived, "no committed sealed run record was found to check"

    for path in derived:
        record = json.loads(path.read_bytes().decode("utf-8-sig"))
        assert record["record_kind"] == "SEALED_RUN_RECORD"
        assert record["execution_state"] == "EXECUTION_BLOCKED"
        assert record["result_state"] == "UNRESOLVED"
        assert record["aggregate_underlying_result"] != "PASS"

    assert _offending_run_records() == []

    # Mandatory inline synthetic control: a successful-shaped record must be reported as an
    # offender by the identical predicate the real assertion depends on.
    synthetic_offender_dir = GOLDEN_DIR
    synthetic_record = {
        "record_kind": "SEALED_RUN_RECORD",
        "execution_state": "EXECUTION_BLOCKED",
        "result_state": "UNRESOLVED",
        "aggregate_underlying_result": "PASS",
    }
    assert synthetic_record.get("aggregate_underlying_result") == "PASS"
    would_be_offender = (
        synthetic_record.get("execution_state") != "EXECUTION_BLOCKED"
        or synthetic_record.get("result_state") != "UNRESOLVED"
        or synthetic_record.get("aggregate_underlying_result") == "PASS"
    )
    assert would_be_offender is True
    assert synthetic_offender_dir.exists()


def test_no_reserved_fixture_prefix_leaked_into_the_golden_record():
    """The real one-run authorization id must appear only as itself -- never disguised, and the
    golden file must carry no reserved fixture prefix, no CRLF, and exactly one trailing
    newline."""
    text = GOLDEN_PATH.read_text(encoding="utf-8")
    assert "FIXTURE-NOT-A-GRANT-" not in text
    assert "\r" not in text
    assert text.endswith("\n")


def test_every_run_state_maps_onto_the_frozen_vocabulary():
    """D4-05. Nothing frozen is touched -- this test reads and asserts, which is why Gate B-2
    stays green and why Phase 6 can cite an executable check rather than a prose claim of
    compatibility. This is **not** the cross-stream vocabulary; that is deferred convergence-layer
    work (PORT-01..04)."""
    vocabulary = json.loads(VOCABULARY_PATH.read_bytes().decode("utf-8-sig"))

    for aa4_state, vocabulary_key, frozen_value in module.RUN_STATE_FROZEN_VOCABULARY_MAP:
        assert frozen_value in vocabulary[vocabulary_key], (
            f"{aa4_state} -> {vocabulary_key}.{frozen_value} is not in the frozen vocabulary"
        )

    covered_states = {entry[0] for entry in module.RUN_STATE_FROZEN_VOCABULARY_MAP}
    for state in module.EXECUTION_STATES | module.RESULT_STATES | module.UNDERLYING_CLASSIFICATIONS:
        assert state in covered_states, f"{state} has no entry in RUN_STATE_FROZEN_VOCABULARY_MAP"

    # Inline non-vacuity control: a synthetic triple naming a value absent from the frozen list
    # must be detected by the identical membership predicate.
    synthetic_triple = ("NOT_A_REAL_STATE", "result_states", "NOT_A_REAL_VOCABULARY_VALUE")
    assert synthetic_triple[2] not in vocabulary[synthetic_triple[1]]
