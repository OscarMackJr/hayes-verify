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

import inspect
import json
from pathlib import Path
from typing import NamedTuple

import pytest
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
    # Both halves pinned exactly. This was previously a disjunction over the two codes -- which
    # left the "present" half unpinned, so a regression that stopped the run *before* it ever
    # reached the sink satisfied the assertion via the other disjunct and made the
    # `ORCH_SINK_WRITE_FAILED` negative below vacuous: it is trivially absent from a run that never
    # attempted a write. The docstring above already claims exactly which stop fires and why; the
    # assertion now says the same thing.
    assert "ORCH_SINK_PATH_REFUSED" in codes
    assert "ORCH_AUTHORIZATION_MALFORMED" not in codes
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

    assert (
        authorization["authorization_id"]
        == committed["authorization_id"]
        == "AA4-BLUTO-ONE-RUN-002"
    )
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
        produced_display = (
            produced_lines[first_diff] if first_diff < len(produced_lines) else "<missing>"
        )
        golden_display = (
            golden_lines[first_diff] if first_diff < len(golden_lines) else "<missing>"
        )
        raise AssertionError(
            f"golden fixture diverged at line {first_diff + 1}:\n"
            f"  produced: {produced_display}\n"
            f"  golden:   {golden_display}"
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


def _run_record_is_offending(record: dict) -> bool:
    """Whether one sealed run record depicts anything other than a blocked, unresolved, non-`PASS`
    run.

    Extracted from `_offending_run_records` so the real assertion and its synthetic control call the
    **identical** code path (T-4-45). Previously the control re-implemented this boolean inline, so
    inverting a condition here left the real assertion green (the committed records are clean) *and*
    the control green (it never called this function) -- a control that could not fail with the
    predicate it claimed to validate.
    """
    return (
        record.get("execution_state") != "EXECUTION_BLOCKED"
        or record.get("result_state") != "UNRESOLVED"
        or record.get("aggregate_underlying_result") == "PASS"
    )


def _offending_run_records() -> list[dict]:
    """Every committed `*.json` under `tests/fixtures/aa4_runs/` whose `record_kind` reads
    `SEALED_RUN_RECORD` and which depicts anything other than a blocked, unresolved,
    non-`PASS` run. The predicate a synthetic control below must also trip."""
    offenders: list[dict] = []
    for path in GOLDEN_DIR.glob("*.json"):
        record = json.loads(path.read_bytes().decode("utf-8-sig"))
        if record.get("record_kind") != "SEALED_RUN_RECORD":
            continue
        if _run_record_is_offending(record):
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
    # offender by the identical predicate the real assertion depends on. The control now *calls*
    # `_run_record_is_offending` rather than restating its boolean inline, so inverting a condition
    # inside that function turns this control red instead of leaving it green (T-4-45).
    # One case per condition, so no single arm can carry the control alone.
    assert (
        _run_record_is_offending(
            {
                "record_kind": "SEALED_RUN_RECORD",
                "execution_state": "EXECUTION_BLOCKED",
                "result_state": "UNRESOLVED",
                "aggregate_underlying_result": "PASS",
            }
        )
        is True
    )
    assert (
        _run_record_is_offending(
            {
                "record_kind": "SEALED_RUN_RECORD",
                "execution_state": "EXECUTION_COMPLETED",
                "result_state": "UNRESOLVED",
                "aggregate_underlying_result": "BLOCKED",
            }
        )
        is True
    )
    assert (
        _run_record_is_offending(
            {
                "record_kind": "SEALED_RUN_RECORD",
                "execution_state": "EXECUTION_BLOCKED",
                "result_state": "PASS",
                "aggregate_underlying_result": "BLOCKED",
            }
        )
        is True
    )
    # Negative arm: the compliant shape must NOT be reported, or the predicate would call
    # everything an offender and the real assertion above would be unfalsifiable.
    assert (
        _run_record_is_offending(
            {
                "record_kind": "SEALED_RUN_RECORD",
                "execution_state": "EXECUTION_BLOCKED",
                "result_state": "UNRESOLVED",
                "aggregate_underlying_result": "BLOCKED",
            }
        )
        is False
    )
    assert GOLDEN_DIR.exists()


def _golden_contract_violations(path: Path) -> list[str]:
    """The golden record's byte contract, as one predicate both the gate and its negative control
    call. N2: read **bytes** and decode, never `read_text` -- text mode applies universal-newline
    translation, which would strip CR before the CRLF arm could see it. `.gitattributes` pins this
    path `-text` so the checkout matches the LF blob on every platform."""
    text = path.read_bytes().decode("utf-8")
    violations: list[str] = []
    if "FIXTURE-NOT-A-GRANT-" in text:
        violations.append("reserved fixture prefix")
    if "\r" in text:
        violations.append("CRLF")
    if not text.endswith("\n"):
        violations.append("missing trailing newline")
    return violations


def test_no_reserved_fixture_prefix_leaked_into_the_golden_record():
    """The real one-run authorization id must appear only as itself -- never disguised, and the
    golden file must carry no reserved fixture prefix, no CRLF, and exactly one trailing
    newline."""
    assert _golden_contract_violations(GOLDEN_PATH) == []


def test_the_golden_contract_predicate_catches_each_synthetic_offender(tmp_path) -> None:
    """N2's mandatory negative control. The gate above previously read the golden with `read_text`,
    which opens in text mode with `newline=None` -- universal-newline translation stripped CR
    before `"\\r" not in text` could see it, so the CRLF arm **could not fail**. Measured pre-fix in
    a fresh worktree: the golden was CRLF on disk (67 CRLF, 0 bare LF) and the guard still passed.

    This control drives the real predicate -- never a re-implementation of it -- with one offender
    per arm, so each arm is proven capable of firing, and with the untampered golden so the
    predicate is not simply calling everything an offender."""
    real = GOLDEN_PATH.read_bytes().decode("utf-8")

    crlf_copy = tmp_path / "crlf.json"
    crlf_copy.write_bytes(real.replace("\n", "\r\n").encode("utf-8"))
    assert "CRLF" in _golden_contract_violations(crlf_copy)

    prefixed = tmp_path / "prefixed.json"
    prefixed.write_bytes(b'{"note": "FIXTURE-NOT-A-GRANT-001"}\n')
    assert "reserved fixture prefix" in _golden_contract_violations(prefixed)

    unterminated = tmp_path / "unterminated.json"
    unterminated.write_bytes(b'{"note": "x"}')
    assert "missing trailing newline" in _golden_contract_violations(unterminated)

    # Negative arm: the compliant artifact must NOT be reported, or the three assertions above
    # would be unfalsifiable.
    compliant = tmp_path / "compliant.json"
    compliant.write_bytes(real.encode("utf-8"))
    assert _golden_contract_violations(compliant) == []

    # The reason the reader changed, pinned permanently: `read_text` on the CRLF copy yields text
    # indistinguishable from the LF original, which is exactly how the pre-fix gate passed.
    assert crlf_copy.read_text(encoding="utf-8") == real
    assert crlf_copy.read_bytes().decode("utf-8") != real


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


# ================================================================================================
# Plan 04-07: ORCH-04, ORCH-05, and ORCH-06. Reuses the harness above unchanged (per the plan's
# own <interfaces> block); every new helper below is additive.
# ================================================================================================


def _reason(envelope: dict, code: str) -> dict:
    for entry in envelope["reasons"]:
        if entry["code"] == code:
            return entry
    raise AssertionError(f"reason code {code!r} not found in reasons")


def _load_envelope_payload(prefix: str, variant: str) -> dict:
    path = RUN_ORCH_FIXTURE_DIR / f"{prefix}_envelope_{variant}_FIXTURE_NOT_A_REAL_RUN.json"
    return json.loads(path.read_bytes().decode("utf-8-sig"))


def _classify(source_module: str, envelope: dict) -> module._UnderlyingOutcome:
    provider_result = {"envelope_present": True, "envelope": envelope, "parse_error": None}
    return module.classify_upstream_envelope(source_module, provider_result)


def _clean_authorization_provider() -> provider.FixtureAuthorizationSource:
    """Plan 04-03's Phase 3 sibling fixture: active, in-window through 2099, not consumed --
    the one authorization state that reports zero authorization codes at all, needed whenever a
    test must isolate a *different* gate's stop from an authorization stop."""
    return _fixture_authorization("authorization_synthetic_active_NOT_A_REAL_GRANT.json")


# ---- Task 1: ORCH-04 -- the positive control first, then the suppression matrix, the tier
# mapping, the tier-completeness proof, and the frozen required set -----------------------------


def test_aggregation_returns_pass_on_an_all_clean_input(tmp_path):
    """D4-13's positive control, and the assertion every other ORCH-04 test depends on.

    Without this assertion, "orchestration never emits an aggregate PASS" is unfalsifiable -- a
    module whose vocabulary had no PASS would satisfy every suppression test below while proving
    nothing. This is the WR-04/T-1-19 shape for a fourth time in this repository, and this test is
    the defence. Two arms: the pure function, and end to end through `seal_blocked_run` over the
    all-clean set with plan 04-03's synthetic active (though also consumed) authorization fixture
    -- the committed `AA4-BLUTO-ONE-RUN-002` record is expired and cannot exercise this arm at all.
    """
    # (a) The pure function.
    assert module.aggregate_underlying_results(("PASS", "PASS", "PASS")) == "PASS"

    # (b) End to end. Authorization consumption is irrelevant here: aggregation is derived solely
    # from the three upstream classifications (gate 1), never from the authorization outcome
    # (gate 2), so the aggregate is computed as PASS regardless of which gate 2 stop also fires.
    outcome = _seal(
        tmp_path=tmp_path,
        evidence_envelope_provider=_evidence("ready_static"),
        authorization_provider=_consumed_authorization,
    )
    pass_reason = _reason(outcome.envelope, module.ORCH_PASS_AGGREGATE_REFUSED_AT_SEALING)
    assert pass_reason["detail"]["result_aggregation"]["aggregate"] == "PASS"


_MODULE_PREFIX: dict[str, str] = {
    "aa4_github_app_launcher": "launcher",
    "aa4_live_runtime": "runtime",
    "aa4_real_evidence": "evidence",
}

_MODULE_BLOCKED_FIXTURE_VARIANT: dict[str, str] = {
    "aa4_github_app_launcher": "blocked_tier_one",
    "aa4_live_runtime": "blocked_tier_two",
    "aa4_real_evidence": "blocked_tier_two",
}

_MODULE_TIER_ONE_CODE: dict[str, str] = {
    "aa4_github_app_launcher": "LAUNCH_INSTALLATION_STATE_UNAVAILABLE",
    "aa4_live_runtime": "RUNTIME_GIT_OBJECT_PROVIDER_UNAVAILABLE",
    "aa4_real_evidence": "EVIDENCE_AUTHORIZATION_PROVIDER_UNAVAILABLE",
}

_MODULE_TIER_TWO_CODE: dict[str, str] = {
    "aa4_github_app_launcher": "LAUNCH_PERMISSION_MISMATCH",
    "aa4_live_runtime": "RUNTIME_EVIDENCE_REQUEST_METHOD_REFUSED",
    "aa4_real_evidence": "EVIDENCE_PROMOTION_MARKER_PRESENT",
}


def _non_clean_envelope(source_module: str, classification: str) -> dict:
    """One committed blocked-variant envelope for `source_module`, mutated in-test to classify as
    exactly `classification` -- the derivation is visible here, never hidden in a fixture file
    (per the plan's own instruction for the EXECUTION_BLOCKED case, extended uniformly to all
    three classifications so every case in the matrix is derived the same way)."""
    prefix = _MODULE_PREFIX[source_module]
    variant = _MODULE_BLOCKED_FIXTURE_VARIANT[source_module]
    envelope = dict(_load_envelope_payload(prefix, variant)["envelope"])
    envelope["state"] = "BLOCKED"
    if classification == "UNRESOLVED":
        envelope["reasons"] = [
            {"code": _MODULE_TIER_ONE_CODE[source_module], "message": "synthetic", "detail": {}}
        ]
    elif classification == "FAIL":
        envelope["reasons"] = [
            {"code": _MODULE_TIER_TWO_CODE[source_module], "message": "synthetic", "detail": {}}
        ]
    elif classification == "EXECUTION_BLOCKED":
        envelope["reasons"] = []
    else:  # pragma: no cover -- guards against a typo in this file's own parametrize table
        raise AssertionError(f"unsupported classification {classification!r}")
    return envelope


@pytest.mark.parametrize(
    ("source_module", "classification"),
    [
        (source_module, classification)
        for source_module in module.REQUIRED_UNDERLYING_MODULES
        for classification in ("UNRESOLVED", "EXECUTION_BLOCKED", "FAIL")
    ],
)
def test_pass_is_suppressed_when_any_underlying_result_is_not_clean(source_module, classification):
    """Nine cases: each of the three required modules crossed with each of the three non-clean
    classifications. Starting from the all-clean set, exactly one module's envelope is replaced
    with a derived variant that `classify_upstream_envelope` itself classifies as the target value
    -- proved here, not assumed -- and the aggregate over the resulting mixed set is asserted to be
    neither PASS nor anything but the flipped value, so a case that accidentally flipped two
    modules proves less than it claims."""
    envelope = _non_clean_envelope(source_module, classification)
    flipped_outcome = _classify(source_module, envelope)
    assert flipped_outcome.classification == classification

    classifications: list[str] = []
    changed_modules: list[str] = []
    for name in module.REQUIRED_UNDERLYING_MODULES:
        if name == source_module:
            classifications.append(flipped_outcome.classification)
            changed_modules.append(name)
        else:
            classifications.append("PASS")

    assert changed_modules == [source_module]
    aggregate = module.aggregate_underlying_results(tuple(classifications))
    assert aggregate != "PASS"
    assert aggregate == classification


def test_pass_aggregate_is_refused_at_sealing_under_its_own_code(tmp_path):
    """The refusal is correct for this milestone -- no authorization exists under which a PASS run
    could be sealed -- and it is a refusal rather than a downgrade, because a downgrade to
    EXECUTION_BLOCKED would make the computation invisible to a reviewer instead of visibly
    refused. A genuinely clean authorization (Phase 3's `..._active_...` sibling fixture) is used
    here, unlike arm (b) above, so that `primary_reason` resolves to the aggregate refusal itself
    rather than to a higher-precedence authorization code."""
    outcome = _seal(
        tmp_path=tmp_path,
        evidence_envelope_provider=_evidence("ready_static"),
        authorization_provider=_clean_authorization_provider(),
    )

    assert outcome.sealed_record is None
    assert outcome.envelope["primary_reason"] == module.ORCH_PASS_AGGREGATE_REFUSED_AT_SEALING
    codes = _codes(outcome.envelope)
    assert module.ORCH_UNDERLYING_RESULT_EXECUTION_BLOCKED not in codes
    assert module.ORCH_UNDERLYING_RESULT_FAILED not in codes
    assert list(tmp_path.glob("*.json")) == []
    assert _gate(outcome.envelope, "result_aggregation")["outcome"] == "STOPPED"
    assert _gate(outcome.envelope, "record_conformance")["outcome"] == "NOT_REACHED"
    assert _gate(outcome.envelope, "record_persistence")["outcome"] == "NOT_REACHED"


def test_tier_one_maps_to_unresolved_and_tier_two_maps_to_fail():
    """UNRESOLVED maps onto a distinction this codebase has enforced since Phase 1's D-11 and has
    caught three real bugs with -- 02-04, CR-01, and WR-05 -- rather than onto one invented for
    this requirement. Proved in three directions (tier-1-only, tier-2-only, mixed) against
    synthesised envelopes, then the same three directions against real committed module output."""
    synthetic_tier_one = {
        "state": "BLOCKED",
        "reasons": [
            {"code": "LAUNCH_INSTALLATION_STATE_UNAVAILABLE", "message": "synthetic", "detail": {}}
        ],
    }
    synthetic_tier_two = {
        "state": "BLOCKED",
        "reasons": [{"code": "LAUNCH_PERMISSION_MISMATCH", "message": "synthetic", "detail": {}}],
    }
    synthetic_mixed = {
        "state": "BLOCKED",
        "reasons": [
            {"code": "LAUNCH_INSTALLATION_STATE_UNAVAILABLE", "message": "synthetic", "detail": {}},
            {"code": "LAUNCH_PERMISSION_MISMATCH", "message": "synthetic", "detail": {}},
        ],
    }
    assert _classify("aa4_github_app_launcher", synthetic_tier_one).classification == "UNRESOLVED"
    assert _classify("aa4_github_app_launcher", synthetic_tier_two).classification == "FAIL"
    assert _classify("aa4_github_app_launcher", synthetic_mixed).classification == "UNRESOLVED"

    real_tier_one = _load_envelope_payload("launcher", "blocked_tier_one")["envelope"]
    real_tier_two = _load_envelope_payload("evidence", "blocked_tier_two")["envelope"]
    real_mixed = dict(real_tier_two)
    real_mixed["reasons"] = [*real_tier_two["reasons"], {
        "code": "EVIDENCE_AUTHORIZATION_PROVIDER_UNAVAILABLE",
        "message": "synthetic",
        "detail": {},
    }]

    assert _classify("aa4_github_app_launcher", real_tier_one).classification == "UNRESOLVED"
    assert _classify("aa4_real_evidence", real_tier_two).classification == "FAIL"
    assert _classify("aa4_real_evidence", real_mixed).classification == "UNRESOLVED"


def test_upstream_tier_sets_classify_every_code_each_module_declares():
    """Imports all three upstream modules, in this test file only (plan 04-05's own module never
    imports them; plan 04-08's import gate is what proves that non-import). Completeness: the
    union of the two tier sets covers each module's whole declared PRIMARY_REASON_PRECEDENCE.
    Disjointness and non-emptiness are asserted too. A code added upstream without a Phase 4
    classification fails here by name rather than being silently misclassified as tier-2 and
    turning a could-not-verify into a verified failure."""
    from hayes_verify import aa4_github_app_launcher, aa4_live_runtime, aa4_real_evidence

    upstream_modules = (aa4_github_app_launcher, aa4_live_runtime, aa4_real_evidence)
    combined = module.UPSTREAM_TIER_ONE_REASON_CODES | module.UPSTREAM_TIER_TWO_REASON_CODES

    assert module.UPSTREAM_TIER_ONE_REASON_CODES.isdisjoint(module.UPSTREAM_TIER_TWO_REASON_CODES)
    assert module.UPSTREAM_TIER_ONE_REASON_CODES
    assert module.UPSTREAM_TIER_TWO_REASON_CODES

    for upstream_module in upstream_modules:
        declared = set(upstream_module.PRIMARY_REASON_PRECEDENCE)
        uncovered = declared - combined
        assert uncovered == set(), (
            f"{upstream_module.__name__} declares codes not covered by either tier set: "
            f"{sorted(uncovered)}"
        )


def test_upstream_tier_sets_classify_no_code_no_module_declares():
    """The reverse direction of the forward leg above (V1-11, DEBT-TRIAGE row N3): every code
    Phase 4 classifies into either tier set must actually be declared by one of the three
    upstream modules' own PRIMARY_REASON_PRECEDENCE. A code removed upstream (or never declared
    in the first place) that still sits in a Phase 4 tier set fails here by name -- a stale tier
    entry that nothing else in this suite would notice, since the forward leg only ever checks
    that declared codes are covered, never that classified codes are declared. Deleting this test
    removes the only assertion that would catch a Phase 4 tier set drifting ahead of what upstream
    actually emits."""
    from hayes_verify import aa4_github_app_launcher, aa4_live_runtime, aa4_real_evidence

    upstream_modules = (aa4_github_app_launcher, aa4_live_runtime, aa4_real_evidence)
    declared_union = {
        code
        for upstream_module in upstream_modules
        for code in set(upstream_module.PRIMARY_REASON_PRECEDENCE)
    }
    combined = module.UPSTREAM_TIER_ONE_REASON_CODES | module.UPSTREAM_TIER_TWO_REASON_CODES

    assert module.UPSTREAM_TIER_ONE_REASON_CODES
    assert module.UPSTREAM_TIER_TWO_REASON_CODES
    assert declared_union

    stale = combined - declared_union
    assert stale == set(), (
        f"tier sets classify codes no upstream module declares: {sorted(stale)}"
    )

    # Mandatory non-vacuity control: a synthetic code guaranteed absent from declared_union
    # must survive the set difference, proving the assertion above discriminates rather than
    # trivially returning empty regardless of input.
    synthetic = combined | {"SYNTHETIC_CODE_DECLARED_BY_NO_MODULE"}
    assert synthetic - declared_union == {"SYNTHETIC_CODE_DECLARED_BY_NO_MODULE"}


def test_malformed_upstream_envelope_is_a_tier_one_stop():
    """Three arms per required module: a provider that raises, one that returns a non-dict, and
    one returning envelope_present: False -- each yields the seam's own tier-1 code, a
    classification of UNRESOLVED, and no tier-2 underlying code. A fourth arm: an envelope
    carrying a reason code in neither tier set yields ORCH_UPSTREAM_REASON_CODE_UNCLASSIFIED and
    classification EXECUTION_BLOCKED -- an unrecognised upstream code is a could-not-verify,
    never a guess."""

    def _raises() -> dict:
        raise RuntimeError("synthetic provider failure")

    def _returns_non_dict() -> object:
        return ["not", "a", "dict"]

    def _returns_envelope_absent() -> dict:
        return {"envelope_present": False, "envelope": None, "parse_error": "SYNTHETIC_ABSENT"}

    for source_module in module.REQUIRED_UNDERLYING_MODULES:
        provider_unavailable_code = module._SEAM_CODES[source_module][0]
        for broken_provider in (_raises, _returns_non_dict, _returns_envelope_absent):
            provider_result = module._call_upstream_envelope_provider(
                source_module, broken_provider
            )
            outcome = module.classify_upstream_envelope(source_module, provider_result)
            assert outcome.classification == "UNRESOLVED"
            assert outcome.primary_reason == provider_unavailable_code
            assert not (set(outcome.codes) & module.UPSTREAM_TIER_TWO_REASON_CODES)

    unknown_code_envelope = {
        "state": "BLOCKED",
        "reasons": [
            {
                "code": "ORCH_TEST_FIXTURE_UNKNOWN_CODE_NOT_REAL",
                "message": "synthetic",
                "detail": {},
            }
        ],
    }
    provider_result = {
        "envelope_present": True,
        "envelope": unknown_code_envelope,
        "parse_error": None,
    }
    outcome = module.classify_upstream_envelope("aa4_real_evidence", provider_result)
    assert outcome.classification == "EXECUTION_BLOCKED"
    assert outcome.primary_reason == module.ORCH_UPSTREAM_REASON_CODE_UNCLASSIFIED
    assert (
        module.ORCH_UPSTREAM_REASON_CODE_UNCLASSIFIED
        not in module.UPSTREAM_TIER_TWO_REASON_CODES
    )


def test_required_underlying_result_set_is_frozen_at_three(tmp_path):
    """D4-07. Requiredness describes the AA4 model rather than filtering it, so there is no switch
    to flip -- a per-result requiredness flag through the seam would hand whoever supplies the
    seam a lever converting an EXECUTION_BLOCKED result into a non-blocking one, which is
    precisely the hole ORCH-04 exists to close."""
    assert module.REQUIRED_UNDERLYING_MODULES == (
        "aa4_github_app_launcher",
        "aa4_live_runtime",
        "aa4_real_evidence",
    )

    signature = inspect.signature(module.seal_blocked_run)
    assert list(signature.parameters) == [
        "launcher_envelope_provider",
        "runtime_envelope_provider",
        "evidence_envelope_provider",
        "authorization_provider",
        "clock_provider",
        "provenance_provider",
        "record_validator",
        "record_sink",
    ]

    def _raising_provider() -> dict:
        raise RuntimeError("synthetic seam failure")

    outcome = _seal(
        tmp_path=tmp_path,
        launcher_envelope_provider=_raising_provider,
        runtime_envelope_provider=_raising_provider,
        evidence_envelope_provider=_raising_provider,
    )
    assert outcome.sealed_record is not None
    underlying = outcome.sealed_record["underlying_results"]
    assert len(underlying) == 3
    assert [entry["source_module"] for entry in underlying] == list(
        module.REQUIRED_UNDERLYING_MODULES
    )


# ---- Task 2: ORCH-05 -- expiry named on the committed record, already-consumed named distinctly
# on a synthetic one -----------------------------------------------------------------------------


def test_expired_committed_authorization_is_refused_by_name(tmp_path):
    """ROADMAP criterion 5's first half. ORCH_AUTHORIZATION_EXPIRED must be the envelope's
    *primary* reason -- not merely present -- which is what "names expiry as the block reason"
    requires. The committed record is consumed: false, so reporting consumption here would be a
    fabricated finding; and the record was read and parsed successfully, so absence/malformed must
    both be absent too."""
    outcome = _seal(tmp_path=tmp_path)
    codes = _codes(outcome.envelope)

    assert outcome.envelope["primary_reason"] == module.ORCH_AUTHORIZATION_EXPIRED
    auth_gate = _gate(outcome.envelope, "run_authorization")
    assert auth_gate["outcome"] == "STOPPED"
    assert auth_gate["unmet_prerequisite"] == module.ORCH_AUTHORIZATION_EXPIRED

    assert module.ORCH_AUTHORIZATION_ALREADY_CONSUMED not in codes
    assert module.ORCH_AUTHORIZATION_ABSENT not in codes
    assert module.ORCH_AUTHORIZATION_MALFORMED not in codes


def test_consumed_authorization_is_refused_distinctly_from_expired(tmp_path):
    """ROADMAP criterion 5's implied second half, and the reason plan 04-03 authored a fixture.
    The committed AA4-BLUTO-ONE-RUN-002 record is consumed: false and structurally cannot exercise
    this path, which is why a synthetic fixture under the reserved prefix exists and why proving
    consumption against the committed record would be impossible rather than merely
    inconvenient."""
    outcome = _seal(tmp_path=tmp_path, authorization_provider=_consumed_authorization)
    codes = _codes(outcome.envelope)

    assert module.ORCH_AUTHORIZATION_ALREADY_CONSUMED in codes
    assert module.ORCH_AUTHORIZATION_EXPIRED not in codes
    assert module.ORCH_AUTHORIZATION_NOT_ACTIVE not in codes


@pytest.mark.parametrize(
    ("fixture_name", "clock_instant", "expect_present", "expect_absent"),
    [
        (
            "authorization_synthetic_active_NOT_A_REAL_GRANT.json",
            PINNED_INSTANT,
            (),
            (module.ORCH_AUTHORIZATION_NOT_ACTIVE, module.ORCH_AUTHORIZATION_EXPIRED),
        ),
        (
            "authorization_synthetic_expired_NOT_A_REAL_GRANT.json",
            PINNED_INSTANT,
            (module.ORCH_AUTHORIZATION_EXPIRED,),
            (module.ORCH_AUTHORIZATION_NOT_ACTIVE,),
        ),
        (
            "authorization_synthetic_revoked_NOT_A_REAL_GRANT.json",
            PINNED_INSTANT,
            (module.ORCH_AUTHORIZATION_NOT_ACTIVE,),
            (module.ORCH_AUTHORIZATION_EXPIRED,),
        ),
        (
            "authorization_synthetic_revoked_NOT_A_REAL_GRANT.json",
            "2025-01-01T00:00:00+00:00",
            (module.ORCH_AUTHORIZATION_NOT_ACTIVE, module.ORCH_AUTHORIZATION_EXPIRED),
            (),
        ),
    ],
    ids=[
        "active_in_window",
        "active_out_of_window",
        "not_active_in_window",
        "not_active_out_of_window",
    ],
)
def test_status_and_window_are_evaluated_independently(
    tmp_path, fixture_name, clock_instant, expect_present, expect_absent
):
    """D3-06. Four cases, so neither condition can be inferred from the other: active-and-in-
    window produces neither code; active-but-out-of-window produces EXPIRED only; not-active-but-
    in-window produces NOT_ACTIVE only; not-active-and-out-of-window produces both. The fourth case
    reuses the wide-open 'revoked' fixture with a clock chosen before its own window start, rather
    than requiring a fifth fixture -- the window is wide enough (2026-2099) that any clock outside
    it also demonstrates the out-of-window arm."""
    outcome = _seal(
        tmp_path=tmp_path,
        authorization_provider=_fixture_authorization(fixture_name),
        clock_provider=sink.FixedInstantClock(clock_instant),
    )
    codes = _codes(outcome.envelope)
    for code in expect_present:
        assert code in codes
    for code in expect_absent:
        assert code not in codes


def test_timestamp_offset_form_does_not_change_the_refusal(tmp_path):
    """The Phase 3 lesson carried forward verbatim (D3-09). The clock instant is pinned digit-for-
    digit onto the committed record's own window_start_utc boundary -- not merely somewhere outside
    the window -- because ASCII date-time digits before the suffix character decide a naive string
    comparison before the suffix is ever reached: any other clock value lets this test pass under a
    broken normalizer by accident. At this exact boundary, a raw '+00:00'-suffixed clock string
    sorts below the committed 'Z'-suffixed window_start_utc string despite denoting the identical
    instant, so a naive implementation would incorrectly treat the offset-form clock as *before*
    the window (adding a spurious ORCH_AUTHORIZATION_EXPIRED) while leaving the Zulu-form clock
    unaffected -- a divergence this test's equality assertions catch."""
    committed = json.loads(COMMITTED_AUTHORIZATION_PATH.read_bytes().decode("utf-8-sig"))
    window_start_digits = committed["window_start_utc"][:-1]  # strip the trailing 'Z'

    zulu_outcome = _seal(
        tmp_path=tmp_path / "zulu",
        clock_provider=sink.FixedInstantClock(window_start_digits + "Z"),
    )
    offset_outcome = _seal(
        tmp_path=tmp_path / "offset",
        clock_provider=sink.FixedInstantClock(window_start_digits + "+00:00"),
    )

    assert _codes(zulu_outcome.envelope) == _codes(offset_outcome.envelope)
    assert zulu_outcome.envelope["primary_reason"] == offset_outcome.envelope["primary_reason"]


def _raising_clock() -> dict:
    raise RuntimeError("synthetic clock failure")


def _non_dict_clock() -> object:
    return "not-a-dict"


def _malformed_instant_clock() -> dict:
    return {"instant_utc": "not-a-timestamp"}


@pytest.mark.parametrize(
    ("clock_provider", "expected_clock_code"),
    [
        (_raising_clock, module.ORCH_CLOCK_PROVIDER_UNAVAILABLE),
        (_non_dict_clock, module.ORCH_CLOCK_PROVIDER_UNAVAILABLE),
        (_malformed_instant_clock, module.ORCH_CLOCK_MALFORMED),
    ],
    ids=["raises", "non_dict_result", "unnormalizable_instant"],
)
def test_broken_clock_never_reports_an_authorization_pass(
    tmp_path, clock_provider, expected_clock_code
):
    """A window comparison that cannot be performed must never resolve to 'unexpired'. Three arms:
    a raising clock, a non-dict result, and an instant normalize_utc_instant cannot normalize --
    each yields a tier-1 clock code, never ORCH_AUTHORIZATION_EXPIRED, and stops the
    run_authorization gate."""
    outcome = _seal(tmp_path=tmp_path, clock_provider=clock_provider)
    codes = _codes(outcome.envelope)
    assert expected_clock_code in codes
    assert module.ORCH_AUTHORIZATION_EXPIRED not in codes
    assert _gate(outcome.envelope, "run_authorization")["outcome"] == "STOPPED"


def test_clock_failure_code_survives_an_absent_authorization(tmp_path):
    """CR-03. `evaluate_run_authorization` returns early -- before it ever reaches the clock --
    when the authorization is provider-unavailable, absent, or malformed. That must never
    suppress the clock's own failure code: this is the live sibling of the bug plan 04-06 already
    fixed for the clock's *value* (`sealed_at_utc`), now for the clock's *reason codes*. With the
    authorization absent and the clock raising together, both ORCH_AUTHORIZATION_ABSENT and
    ORCH_CLOCK_PROVIDER_UNAVAILABLE must be reachable in the same envelope."""

    def _absent_authorization() -> dict:
        return {"authorization_present": False, "authorization": None, "parse_error": None}

    outcome = _seal(
        tmp_path=tmp_path,
        authorization_provider=_absent_authorization,
        clock_provider=_raising_clock,
    )
    codes = _codes(outcome.envelope)
    assert module.ORCH_AUTHORIZATION_ABSENT in codes
    assert module.ORCH_CLOCK_PROVIDER_UNAVAILABLE in codes


def _raising_provenance() -> dict:
    raise RuntimeError("synthetic provenance failure")


def _malformed_provenance() -> dict:
    """All five governed keys present, but none of them a string or null -- distinct from a
    missing-key result, which `_normalize_provenance` classifies as seam-unavailable instead."""
    return {
        "collector": 1,
        "collector_version": 2,
        "repository_commit_sha": 3,
        "collected_at_utc": 4,
        "command_or_method": 5,
    }


def test_raising_provenance_seam_names_its_own_code_and_blocks_sealing(tmp_path):
    """CR-01. `_normalize_provenance` computes ORCH_PROVENANCE_PROVIDER_UNAVAILABLE for a raising
    seam, but that code must actually reach the envelope's own reasons rather than being reduced
    to a boolean and discarded -- leaving ORCH_GATE_NOT_REACHED as the only trace of a real
    provenance-seam failure, misattributing the stop to whatever gate happens to be first in
    precedence."""
    outcome = _seal(tmp_path=tmp_path, provenance_provider=_raising_provenance)
    codes = _codes(outcome.envelope)
    assert module.ORCH_PROVENANCE_PROVIDER_UNAVAILABLE in codes
    assert outcome.sealed_record is None
    assert list(tmp_path.glob("*.json")) == []


def test_malformed_provenance_seam_refuses_to_seal(tmp_path):
    """CR-02. A provenance seam returning all five governed keys with non-string values must name
    ORCH_PROVENANCE_MALFORMED in the envelope's reasons and refuse to seal -- not seal a record
    with a silently null provenance block, a PASS record_conformance verdict, and the malformed
    finding discarded, which is a permissive outcome from malformed input."""
    outcome = _seal(tmp_path=tmp_path, provenance_provider=_malformed_provenance)
    codes = _codes(outcome.envelope)
    assert module.ORCH_PROVENANCE_MALFORMED in codes
    assert outcome.sealed_record is None
    assert list(tmp_path.glob("*.json")) == []


# ---- Task 3: ORCH-06 -- every gate stop names its gate and its unmet prerequisite, and the
# trail is always complete -----------------------------------------------------------------------


def _raising_envelope_provider() -> dict:
    raise RuntimeError("synthetic upstream failure")


def _invalid_verdict_validator(record: dict) -> dict:
    return {"validator_available": True, "valid": False, "errors": ["synthetic"]}


@pytest.mark.parametrize(
    "gate_name",
    [
        "underlying_results",
        "run_authorization",
        "result_aggregation",
        "record_conformance",
        "record_persistence",
    ],
)
def test_gate_trail_names_the_gate_and_the_unmet_prerequisite(tmp_path, gate_name):
    """One scenario per gate that can stop. A structural note this test's own expected-stopped-set
    makes explicit rather than papering over: gate 1 ("underlying_results") is PASSED only when
    all three upstream results are literally PASS, and that is exactly the one condition under
    which the aggregate is PASS and gate 3 refuses it (D4-13) -- so whenever a scenario reaches
    gate 4 or gate 5 at all, gate 1 is necessarily *also* STOPPED in that same trail. The
    run_authorization, record_conformance, and record_persistence scenarios below therefore stop
    exactly two gates (gate 1 plus the gate under test), never one in isolation; only the
    underlying_results and result_aggregation scenarios stop exactly one. Each scenario's
    `expected_stopped` set is asserted exactly, so no gate stops by surprise in either direction."""
    clean_authorization = _clean_authorization_provider()

    if gate_name == "underlying_results":
        overrides: dict[str, object] = {
            "launcher_envelope_provider": _raising_envelope_provider,
            "authorization_provider": clean_authorization,
        }
        expected_stopped = frozenset({"underlying_results"})
    elif gate_name == "run_authorization":
        overrides = {}
        expected_stopped = frozenset({"underlying_results", "run_authorization"})
    elif gate_name == "result_aggregation":
        overrides = {
            "evidence_envelope_provider": _evidence("ready_static"),
            "authorization_provider": clean_authorization,
        }
        expected_stopped = frozenset({"result_aggregation"})
    elif gate_name == "record_conformance":
        overrides = {
            "authorization_provider": clean_authorization,
            "record_validator": _invalid_verdict_validator,
        }
        expected_stopped = frozenset({"underlying_results", "record_conformance"})
    else:  # record_persistence
        probe_outcome = _seal(
            tmp_path=tmp_path / "probe", authorization_provider=clean_authorization
        )
        run_id = probe_outcome.sealed_record["run_id"]
        (tmp_path / "blocked").mkdir()
        (tmp_path / "blocked" / f"{run_id}.json").mkdir()
        overrides = {
            "authorization_provider": clean_authorization,
            # D4-16's gate greps this literal call's own source text for "tmp_path" -- the
            # sink must be constructed from a tmp_path-derived expression directly, never through
            # an intermediate variable name that would hide the substring from the grep.
            "record_sink": sink.RunRecordSink(tmp_path / "blocked"),
        }
        expected_stopped = frozenset({"underlying_results", "record_persistence"})

    outcome = _seal(tmp_path=tmp_path / "seal", **overrides)
    trail = outcome.envelope["detail"]["gate_trail"]
    stopped_gates = {entry["gate"] for entry in trail if entry["outcome"] == "STOPPED"}
    assert stopped_gates == expected_stopped

    target_entry = _gate(outcome.envelope, gate_name)
    assert target_entry["outcome"] == "STOPPED"
    unmet = target_entry["unmet_prerequisite"]
    assert isinstance(unmet, str) and unmet

    if gate_name == "underlying_results":
        # This gate's unmet_prerequisite is composed as "module:classification" -- genuinely more
        # informative than a bare ORCH_ code, and structurally distinguishable from one.
        assert ":" in unmet
        assert not unmet.startswith("ORCH_")


def test_gate_trail_is_complete_including_not_reached_gates(tmp_path):
    """D4-11 requires one entry per gate always, because a trail that lists only the gates that
    ran is least informative exactly when it matters most, and because checks[].verdict cannot
    express "never reached" -- its enum is PASS/FAIL only, and D3-04 considered and rejected
    widening it. Two arms: the all-clean PASS-refusal scenario (gates 4 and 5 NOT_REACHED), then a
    scenario stopping only gate 1 so four of the five gates PASSED -- the trail still omits
    nothing."""
    clean_authorization = _clean_authorization_provider()

    pass_refusal_outcome = _seal(
        tmp_path=tmp_path / "pass_refusal",
        evidence_envelope_provider=_evidence("ready_static"),
        authorization_provider=clean_authorization,
    )
    trail = pass_refusal_outcome.envelope["detail"]["gate_trail"]
    assert len(trail) == len(module.GATE_NAMES)
    assert [entry["gate"] for entry in trail] == list(module.GATE_NAMES)
    assert all("unmet_prerequisite" in entry for entry in trail)
    assert _gate(pass_refusal_outcome.envelope, "result_aggregation")["outcome"] == "STOPPED"
    assert _gate(pass_refusal_outcome.envelope, "record_conformance")["outcome"] == "NOT_REACHED"
    assert _gate(pass_refusal_outcome.envelope, "record_persistence")["outcome"] == "NOT_REACHED"

    happy_ish_outcome = _seal(
        tmp_path=tmp_path / "happy_ish",
        authorization_provider=clean_authorization,
        launcher_envelope_provider=_launcher("blocked_tier_one"),
    )
    happy_trail = happy_ish_outcome.envelope["detail"]["gate_trail"]
    assert len(happy_trail) == len(module.GATE_NAMES)
    assert [entry["gate"] for entry in happy_trail] == list(module.GATE_NAMES)
    outcomes_seen = [entry["outcome"] for entry in happy_trail]
    assert outcomes_seen.count("PASSED") == 4
    assert outcomes_seen.count("STOPPED") == 1


def test_not_reached_gates_are_marked_in_the_checks_array_too(tmp_path):
    """The derived-consequence code is proved never to displace a real cause as the primary
    reason. ORCH_GATE_NOT_REACHED appears on the not-reached checks -- ranked last in
    PRIMARY_REASON_PRECEDENCE deliberately (D-11) -- and primary_reason is
    ORCH_PASS_AGGREGATE_REFUSED_AT_SEALING in this scenario, never the consequence code."""
    outcome = _seal(
        tmp_path=tmp_path,
        evidence_envelope_provider=_evidence("ready_static"),
        authorization_provider=_clean_authorization_provider(),
    )
    conformance_check = _check(outcome.envelope, "record_conformance")
    persistence_check = _check(outcome.envelope, "record_persistence")
    assert module.ORCH_GATE_NOT_REACHED in conformance_check["reason_codes"]
    assert module.ORCH_GATE_NOT_REACHED in persistence_check["reason_codes"]
    assert outcome.envelope["primary_reason"] != module.ORCH_GATE_NOT_REACHED
    assert outcome.envelope["primary_reason"] == module.ORCH_PASS_AGGREGATE_REFUSED_AT_SEALING


def test_sealed_record_trail_and_envelope_trail_are_both_complete(tmp_path):
    """A record cannot describe the outcome of validating and writing itself, so the record
    carries the trail as of its own construction (gates 4 and 5 always ENTERED) and the envelope
    carries the resolved one; both satisfy ORCH-06 and neither is a summary of the other. Gates 1
    to 3 are asserted to agree between the two trails entry by entry."""
    outcome = _seal(tmp_path=tmp_path)
    record_trail = outcome.sealed_record["gate_trail"]
    envelope_trail = outcome.envelope["detail"]["gate_trail"]

    assert [entry["gate"] for entry in record_trail] == list(module.GATE_NAMES)
    assert record_trail[3]["outcome"] == "ENTERED"
    assert record_trail[4]["outcome"] == "ENTERED"

    assert [entry["gate"] for entry in envelope_trail] == list(module.GATE_NAMES)
    assert envelope_trail[3]["outcome"] in {"PASSED", "STOPPED", "NOT_REACHED"}
    assert envelope_trail[4]["outcome"] in {"PASSED", "STOPPED", "NOT_REACHED"}

    for record_entry, envelope_entry in zip(record_trail[:3], envelope_trail[:3]):
        assert record_entry == envelope_entry


def test_every_gate_name_appears_in_the_schema_enum():
    """A gate renamed in code without the schema is a named failure rather than a record that
    silently fails validation at runtime."""
    schema_path = REPO_ROOT / "schemas" / "aa4_sealed_run_record.schema.json"
    schema = json.loads(schema_path.read_bytes().decode("utf-8-sig"))
    gate_enum = schema["$defs"]["gate_trail_entry"]["properties"]["gate"]["enum"]
    assert list(module.GATE_NAMES) == gate_enum


# ================================================================================================
# Plan 14-06: W1 (V1-02) and W3/W4 (V1-04, V1-05). Both discharge a `still-true-and-actionable`
# row from `14-DEBT-TRIAGE.md` by test alone; neither touches `src/`.
# ================================================================================================


def test_every_sealed_record_passed_through_the_single_validation_site(tmp_path):
    """W1 (DEBT-TRIAGE row V1-02). The audit says Phase 4 has "~32 `_seal` paths and one
    validated." Measured directly against this tree, not against the audit's own recollection of
    it: `seal_blocked_run` is single-exit (exactly one `return`), `record` is assigned exactly
    once, and `_call_record_validator` (the sole validation seam) has exactly one call site in the
    function and exactly one in the whole module. The property this proves is therefore not "one
    of ~32 return arms is validated" -- it is "there is one record-construction site, one
    validation site, they are adjacent, and there is no second, unvalidated construction path."
    `SealedRunOutcome`'s own docstring claims `sealed_record` is `None` exactly when no record
    could be built; that claim was prose with nothing behind it until this test.
    """
    import ast

    # -- Leg 1: structural, by AST. Never a text scan -- this module's own docstrings discuss
    # `_call_record_validator` at length (this one included), and a bare `grep -c` would count
    # the prose along with the real call sites.
    source = (REPO_ROOT / "src" / "hayes_verify" / "aa4_run_orchestration.py").read_text(
        encoding="utf-8"
    )
    tree = ast.parse(source)
    func_node = next(
        node
        for node in ast.walk(tree)
        if isinstance(node, ast.FunctionDef) and node.name == "seal_blocked_run"
    )
    record_assigns = [
        target
        for assign_node in ast.walk(func_node)
        if isinstance(assign_node, ast.Assign)
        for target in assign_node.targets
        if isinstance(target, ast.Name) and target.id == "record"
    ]
    returns_in_func = [node for node in ast.walk(func_node) if isinstance(node, ast.Return)]

    def _is_record_validator_call(node: ast.AST) -> bool:
        return (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Name)
            and node.func.id == "_call_record_validator"
        )

    validator_calls_in_func = [
        node for node in ast.walk(func_node) if _is_record_validator_call(node)
    ]
    validator_calls_in_module = [
        node for node in ast.walk(tree) if _is_record_validator_call(node)
    ]

    assert len(record_assigns) == 1, (
        f"expected exactly one `record` assignment in seal_blocked_run, found "
        f"{len(record_assigns)}"
    )
    assert len(returns_in_func) == 1, (
        f"expected exactly one return statement in seal_blocked_run, found {len(returns_in_func)}"
    )
    assert len(validator_calls_in_func) == 1, (
        f"expected exactly one _call_record_validator call in seal_blocked_run, found "
        f"{len(validator_calls_in_func)}"
    )
    assert len(validator_calls_in_module) == 1, (
        f"expected exactly one _call_record_validator call in the whole module, found "
        f"{len(validator_calls_in_module)}"
    )

    # -- Leg 2: behavioural. At least three distinct paths that genuinely leave `sealed_record`
    # as `None`, driven through the file's own `_seal` harness -- re-derived against the live tree
    # rather than the plan's assumed "gate 1, gate 2, gate 3 unmet" framing. Measured: gate 1
    # unmet and gate 2 unmet do NOT, by themselves, force `sealed_record is None` -- by design
    # (ORCH-01/ORCH-03 require the record to seal *regardless* of the upstream-results and
    # authorization outcomes; already proved by this file's own
    # `test_absent_authorization_still_seals_a_complete_record` and
    # `test_required_underlying_result_set_is_frozen_at_three`, neither disturbed here). The three
    # paths that actually leave `record` as `None` are: gate 3 (result_aggregation) refusing a
    # computed PASS aggregate (ORCH-04), a clock seam that cannot deliver a usable instant, and a
    # provenance seam that fails -- named here individually rather than silently substituting the
    # plan's assumed pair.

    # Path 1 -- gate 3 (result_aggregation) unmet: the aggregate computes PASS and sealing is
    # refused under its own code.
    gate3_outcome = _seal(
        tmp_path=tmp_path / "gate3",
        evidence_envelope_provider=_evidence("ready_static"),
        authorization_provider=_clean_authorization_provider(),
    )
    assert gate3_outcome.sealed_record is None, "gate 3 (result_aggregation) unmet path"
    assert _gate(gate3_outcome.envelope, "result_aggregation")["outcome"] == "STOPPED"

    # Path 2 -- the clock seam cannot deliver a usable instant (module-level `_raising_clock`,
    # defined above for `test_broken_clock_never_reports_an_authorization_pass`).
    clock_outcome = _seal(tmp_path=tmp_path / "clock", clock_provider=_raising_clock)
    assert clock_outcome.sealed_record is None, "clock-seam-unusable path"

    # Path 3 -- the provenance seam fails (module-level `_raising_provenance`, defined above for
    # `test_raising_provenance_seam_names_its_own_code_and_blocks_sealing`).
    provenance_outcome = _seal(
        tmp_path=tmp_path / "provenance", provenance_provider=_raising_provenance
    )
    assert provenance_outcome.sealed_record is None, "provenance-seam-failure path"

    # -- Leg 3: the positive path. A record is built, and it demonstrably reached gate 4 --
    # `_call_record_validator`, the sole validation site -- rather than being an empty dict that
    # never reached validation at all.
    positive_outcome = _seal(tmp_path=tmp_path / "positive")
    assert positive_outcome.sealed_record is not None
    assert _gate(positive_outcome.envelope, "record_conformance")["outcome"] != "NOT_REACHED"
    assert positive_outcome.sealed_record["schema_version"] == module.RECORD_SCHEMA_VERSION
    assert positive_outcome.sealed_record["record_kind"] == module.RECORD_KIND


def test_the_tier_two_primary_reason_rests_on_phase_threes_ordering():
    """W3 and W4 (DEBT-TRIAGE rows V1-04, V1-05) interlock, and this one test covers both because
    the audit says they must be read together. W3: "the guarantee is real but lives entirely on
    Phase 3's side; no Phase 4 test asserts it." W4: the symptom's tier-2 placement "is deliberate
    and correct, but only because W3 holds." This is the missing Phase 4 assertion.
    """
    from hayes_verify import aa4_real_evidence

    cause = "EVIDENCE_AUTHORIZATION_EXPIRED"
    second_cause = "EVIDENCE_PROMOTION_MARKER_PRESENT"
    symptom = "EVIDENCE_ACQUISITION_NOT_ATTEMPTED"

    # -- Leg 1: W4's placement. The symptom is tier-2, and never tier-1, in both directions.
    assert symptom in module.UPSTREAM_TIER_TWO_REASON_CODES, "symptom must be classified tier-2"
    assert symptom not in module.UPSTREAM_TIER_ONE_REASON_CODES, "symptom must not be tier-1"

    # -- Leg 2: Phase 3's ordering guarantee this placement depends on. The symptom sits last in
    # PRIMARY_REASON_PRECEDENCE, so it can never outrank a cause Phase 3 also emits. Two named
    # causes, spelled as literals (not derived from the tuple under test) at strictly lower
    # indices, so this does not reduce to "the last element is the last element".
    precedence = aa4_real_evidence.PRIMARY_REASON_PRECEDENCE
    assert precedence[-1] == symptom, "symptom must be the last entry in PRIMARY_REASON_PRECEDENCE"
    assert precedence.index(cause) < precedence.index(symptom)
    assert precedence.index(second_cause) < precedence.index(symptom)

    # -- Leg 3: driven, precedence-correct order -- cause reported before symptom, the order
    # Phase 3 actually emits them in. This is the Phase 4 assertion the audit says is missing.
    correct_order_envelope = {
        "state": "BLOCKED",
        "reasons": [
            {"code": cause, "message": "synthetic", "detail": {}},
            {"code": symptom, "message": "synthetic", "detail": {}},
        ],
    }
    correct_outcome = _classify("aa4_real_evidence", correct_order_envelope)
    assert correct_outcome.classification == "FAIL"
    assert correct_outcome.codes == (cause, symptom)
    assert correct_outcome.primary_reason == cause, (
        "with the cause reported first (Phase 3's real order), the cause must be primary"
    )

    # -- Leg 4: the order-sensitivity control, and the point of the whole test. With the same two
    # codes REVERSED, the tier-2 arm's bare `codes[0]` makes the symptom primary instead --
    # displacing its cause, the exact outcome `aa4_real_evidence.py:86-90` warns must never
    # happen. This is not a bug report: it is currently true and currently harmless, because
    # Phase 3 never emits this order (leg 2 pins that guarantee). If a future change makes this
    # arm precedence-aware, THIS ASSERTION WILL FAIL, and that failure is correct: the interlock
    # W3/W4 depends on will have been dissolved, and this test must be re-derived, never patched.
    reversed_order_envelope = {
        "state": "BLOCKED",
        "reasons": [
            {"code": symptom, "message": "synthetic", "detail": {}},
            {"code": cause, "message": "synthetic", "detail": {}},
        ],
    }
    reversed_outcome = _classify("aa4_real_evidence", reversed_order_envelope)
    assert reversed_outcome.classification == "FAIL"
    assert reversed_outcome.codes == (symptom, cause)
    assert reversed_outcome.primary_reason == symptom, (
        "the tier-2 arm takes codes[0] bare -- reversing the two codes must flip primary_reason "
        "too, proving the arm is order-dependent and therefore that leg 2's Phase 3 ordering "
        "guarantee is what makes leg 3 correct, not anything classify_upstream_envelope computes"
    )

    # -- Leg 5: contrast with the tier-1 arm. A tier-1 code mixed with a tier-2 code resolves to
    # the tier-1 code regardless of which comes first, because tier-1 always outranks tier-2
    # (D-11) -- proving leg 4's order-sensitivity is a real, distinguishing property of the
    # tier-2 arm, not an artefact of how this test builds envelopes.
    tier_one_code = "EVIDENCE_AUTHORIZATION_PROVIDER_UNAVAILABLE"
    forward_mixed_envelope = {
        "state": "BLOCKED",
        "reasons": [
            {"code": cause, "message": "synthetic", "detail": {}},
            {"code": tier_one_code, "message": "synthetic", "detail": {}},
        ],
    }
    reversed_mixed_envelope = {
        "state": "BLOCKED",
        "reasons": [
            {"code": tier_one_code, "message": "synthetic", "detail": {}},
            {"code": cause, "message": "synthetic", "detail": {}},
        ],
    }
    forward_mixed_outcome = _classify("aa4_real_evidence", forward_mixed_envelope)
    reversed_mixed_outcome = _classify("aa4_real_evidence", reversed_mixed_envelope)
    assert forward_mixed_outcome.classification == "UNRESOLVED"
    assert reversed_mixed_outcome.classification == "UNRESOLVED"
    assert forward_mixed_outcome.primary_reason == tier_one_code
    assert reversed_mixed_outcome.primary_reason == tier_one_code
    assert forward_mixed_outcome.primary_reason == reversed_mixed_outcome.primary_reason, (
        "the tier-1 arm uses its own precedence rule (tier-1 always outranks tier-2, D-11), so "
        "reversing the codes must not change primary_reason -- unlike leg 4's tier-2 arm"
    )
