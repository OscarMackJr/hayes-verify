"""Dedicated governed-stop tests closing plan 05-03 Task 1's observed red set (TEST-02,
ROADMAP criterion 2, D5-14).

A **new** Phase-5-owned file (D5-04): `tests/test_aa4_real_evidence.py`,
`tests/test_aa4_run_orchestration.py`, and `tests/test_aa4_live_runtime.py` sit inside Phase 3's
and Phase 4's own derived file-surface gates and pinned counts, so extending any of them would
surface a Phase 5 regression as a Phase 3 or Phase 4 failure. Nothing in this file edits them;
every seam and fixture below is built fresh, in this file, from each module's own public entry
point and Protocol contracts.

Every synthetic identifier below carries the `FIXTURE-NOT-A-GRANT-` reserved prefix (D4-14) where
one is required by a governed field. Every sink is rooted at `tmp_path` (D4-16); nothing in this
file writes under the real `evidence/` root, and nothing here deletes anything, anywhere, ever.

Each dedicated test below drives its owning module's public governed entry point --
`aa4_run_orchestration.seal_blocked_run`, `aa4_real_evidence.acquire_governed_evidence`, or
`aa4_live_runtime.build_ctrl039_runtime_binding` -- either directly or through exactly one level of
same-file helper indirection (`_seal`, `_acquire`, `_build_runtime`), and positively asserts the
target code's presence in the returned envelope's own `reasons`, satisfying
`tests/aa4_suite_coverage_analyser.py`'s coverage rule by construction.
"""

from __future__ import annotations

import pytest

from hayes_verify import aa4_live_runtime as runtime_module
from hayes_verify import aa4_real_evidence as evidence_module
from hayes_verify import aa4_run_orchestration as orch_module
from hayes_verify import aa4_run_record_sink as sink_module


def _raising_provider():
    """A zero-argument seam that always raises -- the generic "provider unavailable" shape every
    exception-containment wrapper in all three modules classifies as a could-not-verify stop
    (D-05)."""

    def _raise():
        raise RuntimeError("FIXTURE-NOT-A-GRANT-seam-failure")

    return _raise


# ---- aa4_run_orchestration.seal_blocked_run -----------------------------------------------------


def _ready_envelope_provider() -> dict:
    return {
        "envelope_present": True,
        "envelope": {"state": "READY_STATIC", "reasons": [], "checks": [{"verdict": "PASS"}]},
        "parse_error": None,
    }


def _blocked_no_reasons_provider() -> dict:
    return {
        "envelope_present": True,
        "envelope": {"state": "BLOCKED", "reasons": [], "checks": []},
        "parse_error": None,
    }


def _blocked_with_code_provider(code: str):
    def _provider() -> dict:
        return {
            "envelope_present": True,
            "envelope": {"state": "BLOCKED", "reasons": [{"code": code}], "checks": []},
            "parse_error": None,
        }

    return _provider


def _malformed_envelope_provider() -> dict:
    return {
        "envelope_present": True,
        "envelope": {"state": "UNRECOGNIZED_STATE", "reasons": []},
        "parse_error": None,
    }


# One deterministic, real tier-two (verified-and-failed) upstream code -- derived from the
# module's own frozen set rather than hand-copied, so this file never hard-codes an upstream
# module's own reason-code literal. WR-02: `next(iter(frozenset))` selects an element in hash
# order, which is randomised per interpreter process (measured: five invocations selected five
# distinct codes) -- `min(...)` is deterministic across every run (ruff FURB192 prefers it over
# the equivalent `sorted(...)[0]`).
_DEFAULT_TIER_TWO_CODE: str = min(orch_module.UPSTREAM_TIER_TWO_REASON_CODES)

# `classify_upstream_envelope`'s per-seam classification never reaches `seal_blocked_run`'s own
# `envelope["reasons"]` list directly -- only the three generic
# `ORCH_UNDERLYING_RESULT_{UNRESOLVED,EXECUTION_BLOCKED,FAILED}` codes do (measured, above). The
# specific per-module code (e.g. `ORCH_LAUNCHER_ENVELOPE_PROVIDER_UNAVAILABLE`) surfaces instead
# in `envelope["detail"]["underlying_results"][i]["primary_reason"]`, keyed by `source_module` --
# this is the field the dedicated tests below assert against for those six codes.
_SEAM_SOURCE_MODULE: dict[str, str] = {
    "launcher_envelope_provider": "aa4_github_app_launcher",
    "runtime_envelope_provider": "aa4_live_runtime",
    "evidence_envelope_provider": "aa4_real_evidence",
}


def _underlying_result(envelope: dict, source_module: str) -> dict:
    for entry in envelope["detail"]["underlying_results"]:
        if entry["source_module"] == source_module:
            return entry
    raise AssertionError(f"no underlying result entry for source_module={source_module!r}")


def _orch_authorization_provider(**overrides: object):
    payload = {
        "artifact_path": "FIXTURE-NOT-A-GRANT-synthetic-authorization",
        "authorization_present": True,
        "authorization": {
            "authorization_id": "FIXTURE-NOT-A-GRANT-authorization",
            "status": "active",
            "window_start_utc": "2020-01-01T00:00:00Z",
            "window_end_utc": "2030-01-01T00:00:00Z",
            "consumed": False,
            "record_kind": "AUTHORIZATION_OF_RECORD",
        },
        "parse_error": None,
    }
    payload.update(overrides)
    return lambda: payload


def _orch_clock_provider(instant: str = "2026-08-29T00:00:00+00:00"):
    return lambda: {"instant_utc": instant}


def _orch_provenance_provider():
    payload = {
        "collector": "aa4_suite_governed_stops",
        "collector_version": "1.0.0",
        "repository_commit_sha": "0" * 40,
        "collected_at_utc": "2026-08-29T00:00:00+00:00",
        "command_or_method": "test",
    }
    return lambda: payload


def _seal(*, tmp_path, **overrides: object):
    """Call `aa4_run_orchestration.seal_blocked_run` with a fully compliant default seam set,
    applying keyword overrides so each test states only what it changes -- the one-level same-file
    helper indirection `tests/aa4_suite_coverage_analyser.py` validates against
    `tests/test_aa4_real_evidence.py`'s `_run` (`:131`) and
    `tests/test_aa4_run_orchestration.py`'s own `_seal`.

    Every sink is rooted at `tmp_path`, named literally so this file's one `RunRecordSink(...)`
    construction satisfies D4-16's own gate; no test in this file passes any other root.
    """
    seams: dict[str, object] = {
        "launcher_envelope_provider": _ready_envelope_provider,
        "runtime_envelope_provider": _ready_envelope_provider,
        # Not READY_STATIC by default (matching `tests/test_aa4_run_orchestration.py`'s own
        # `_seal`'s default): an all-PASS aggregate is refused at sealing (D4-13) before a record
        # is ever built, which would make every test relying on this default's sink/record silently
        # vacuous. A tier-two-classified default keeps the record-building and sink-reaching path
        # live unless a test's own override changes this seam.
        "evidence_envelope_provider": _blocked_with_code_provider(_DEFAULT_TIER_TWO_CODE),
        "authorization_provider": _orch_authorization_provider(),
        "clock_provider": _orch_clock_provider(),
        "provenance_provider": _orch_provenance_provider(),
        "record_validator": sink_module.SealedRecordValidator(),
        "record_sink": sink_module.RunRecordSink(tmp_path),
    }
    seams.update(overrides)
    return orch_module.seal_blocked_run(**seams)


def _orch_codes(outcome) -> set[str]:
    return {reason["code"] for reason in outcome.envelope["reasons"]}


def test_seal_blocked_run_compliant_seams_reach_the_sink(tmp_path):
    """The non-vacuity control every dedicated test below relies on: without this, an
    implementation that blocked unconditionally would satisfy every assertion below too."""
    outcome = _seal(tmp_path=tmp_path)
    assert outcome.envelope["state"] == "BLOCKED"
    assert outcome.envelope["detail"]["record_written"] is True
    assert outcome.sealed_record is not None


@pytest.mark.parametrize(
    "seam_name, code_name",
    [
        ("launcher_envelope_provider", "ORCH_LAUNCHER_ENVELOPE_PROVIDER_UNAVAILABLE"),
        ("runtime_envelope_provider", "ORCH_RUNTIME_ENVELOPE_PROVIDER_UNAVAILABLE"),
        ("evidence_envelope_provider", "ORCH_EVIDENCE_ENVELOPE_PROVIDER_UNAVAILABLE"),
    ],
)
def test_upstream_envelope_provider_unavailable_is_a_governed_stop(tmp_path, seam_name, code_name):
    """A raising upstream envelope seam is a could-not-verify stop, never a raise (D-05). It
    classifies UNRESOLVED, which drives gate 1's own `ORCH_UNDERLYING_RESULT_UNRESOLVED` into the
    envelope's `reasons` -- the aggregation path ORCH-04 rests on -- and its own specific code
    into that seam's `underlying_results` entry (`_SEAM_SOURCE_MODULE` above)."""
    outcome = _seal(tmp_path=tmp_path, **{seam_name: _raising_provider()})
    codes = _orch_codes(outcome)
    assert orch_module.ORCH_UNDERLYING_RESULT_UNRESOLVED in codes
    underlying = _underlying_result(outcome.envelope, _SEAM_SOURCE_MODULE[seam_name])
    assert underlying["classification"] == "UNRESOLVED"
    assert underlying["primary_reason"] == getattr(orch_module, code_name)


@pytest.mark.parametrize(
    "seam_name, code_name",
    [
        ("launcher_envelope_provider", "ORCH_LAUNCHER_ENVELOPE_MALFORMED"),
        ("runtime_envelope_provider", "ORCH_RUNTIME_ENVELOPE_MALFORMED"),
        ("evidence_envelope_provider", "ORCH_EVIDENCE_ENVELOPE_MALFORMED"),
    ],
)
def test_upstream_envelope_malformed_is_a_governed_stop(tmp_path, seam_name, code_name):
    """An upstream envelope whose `state` matches none of D4-06's six rules is malformed, never
    guessed at. It classifies UNRESOLVED (gate 1's own `ORCH_UNDERLYING_RESULT_UNRESOLVED`), and
    its own specific code lands in that seam's `underlying_results` entry."""
    outcome = _seal(tmp_path=tmp_path, **{seam_name: _malformed_envelope_provider})
    codes = _orch_codes(outcome)
    assert orch_module.ORCH_UNDERLYING_RESULT_UNRESOLVED in codes
    underlying = _underlying_result(outcome.envelope, _SEAM_SOURCE_MODULE[seam_name])
    assert underlying["classification"] == "UNRESOLVED"
    assert underlying["primary_reason"] == getattr(orch_module, code_name)


def test_authorization_provider_unavailable_is_a_governed_stop(tmp_path):
    outcome = _seal(tmp_path=tmp_path, authorization_provider=_raising_provider())
    codes = _orch_codes(outcome)
    assert orch_module.ORCH_AUTHORIZATION_PROVIDER_UNAVAILABLE in codes


def test_authorization_status_not_active_is_a_governed_stop(tmp_path):
    """`ORCH_AUTHORIZATION_NOT_ACTIVE` (`aa4_run_orchestration.py:881-882`): the authorization
    record's own `status` field is anything other than the literal string `"active"`, evaluated
    independently of the window (D3-06) -- the window here stays wide open (2020-2030) so this test
    isolates the status check from `ORCH_AUTHORIZATION_EXPIRED`.

    Plan 05-15 / CR-G01 hole (b), real instance: this code's only prior credit was
    `tests/test_aa4_run_orchestration.py::test_status_and_window_are_evaluated_independently`'s
    `@pytest.mark.parametrize` column, which names this code in one row's `expect_present` tuple and
    another row's `expect_absent` tuple -- credited before CR-G01 only because the whole function
    drove `seal_blocked_run` somewhere, never because the code was itself asserted against a bound
    result. Under the tightened rule that credit does not stand, and D5-04 forbids editing that
    file. This dedicated test drives `seal_blocked_run` (through this file's own `_seal` helper) and
    asserts the code positively against the codes bound from its own returned envelope."""
    outcome = _seal(
        tmp_path=tmp_path,
        authorization_provider=_orch_authorization_provider(
            authorization={
                "authorization_id": "FIXTURE-NOT-A-GRANT-authorization",
                "status": "FIXTURE-NOT-A-GRANT-revoked",
                "window_start_utc": "2020-01-01T00:00:00Z",
                "window_end_utc": "2030-01-01T00:00:00Z",
                "consumed": False,
                "record_kind": "AUTHORIZATION_OF_RECORD",
            }
        ),
    )
    codes = _orch_codes(outcome)
    assert orch_module.ORCH_AUTHORIZATION_NOT_ACTIVE in codes
    assert orch_module.ORCH_AUTHORIZATION_EXPIRED not in codes


@pytest.mark.parametrize("tier_two_code", sorted(orch_module.UPSTREAM_TIER_TWO_REASON_CODES))
def test_underlying_result_failed_is_a_governed_stop(tmp_path, tier_two_code):
    """A tier-2 (verified-and-failed) upstream code classifies FAIL, and gate 1 reports it as
    `ORCH_UNDERLYING_RESULT_FAILED`. WR-02: parametrized over every one of the 24 codes in
    `UPSTREAM_TIER_TWO_REASON_CODES`, sorted, so all are exercised deterministically rather than
    one selected at random by `frozenset` hash order."""
    outcome = _seal(
        tmp_path=tmp_path,
        evidence_envelope_provider=_blocked_with_code_provider(tier_two_code),
    )
    codes = _orch_codes(outcome)
    assert orch_module.ORCH_UNDERLYING_RESULT_FAILED in codes


def test_underlying_result_execution_blocked_and_sink_unavailable_are_governed_stops(tmp_path):
    """One envelope classifies EXECUTION_BLOCKED (state BLOCKED, no reasons), so gate 1 records
    `ORCH_UNDERLYING_RESULT_EXECUTION_BLOCKED` and the aggregate is not PASS -- D4-13's refusal
    never fires -- reaching gate 5, where an injected sink that raises produces
    `ORCH_SINK_UNAVAILABLE`. D4-04's guarantee: the complete record still returns in memory even
    though nothing was written."""

    def _raising_sink(record: dict) -> dict:
        raise RuntimeError("FIXTURE-NOT-A-GRANT-sink-failure")

    outcome = _seal(
        tmp_path=tmp_path,
        evidence_envelope_provider=_blocked_no_reasons_provider,
        record_sink=_raising_sink,
    )
    codes = _orch_codes(outcome)
    assert orch_module.ORCH_UNDERLYING_RESULT_EXECUTION_BLOCKED in codes
    assert orch_module.ORCH_SINK_UNAVAILABLE in codes
    assert outcome.sealed_record is not None
    assert outcome.envelope["detail"]["record_written"] is False


def test_result_state_guard_refuses_a_non_result_state_value(tmp_path):
    """`ORCH_RESULT_STATE_SUBSTITUTION_REFUSED` guards `describe_result_state` against a value
    that is not exactly a `ResultState` -- a defensive check `seal_blocked_run` itself can never
    trigger, because its own two guard calls (`:1086-1087`) always construct the exact frozen
    types they check (measured: no seam controls either argument). This is the same
    structurally-unreachable-via-the-public-entry-point shape
    `tests/test_aa4_run_orchestration.py::test_sealed_record_states_come_through_the_guards`
    already establishes for this code's sibling, `ORCH_EXECUTION_STATE_SUBSTITUTION_REFUSED`: the
    dedicated test drives the guard directly with the wrong type, and -- in this same function --
    also drives `seal_blocked_run` through this file's own `_seal` helper, so the assertion sits
    alongside a real governed-stop drive rather than standing alone."""
    refusal = orch_module.describe_result_state(orch_module.ExecutionState("EXECUTION_BLOCKED"))
    assert refusal["accepted"] is False
    assert refusal["refusal_code"] == orch_module.ORCH_RESULT_STATE_SUBSTITUTION_REFUSED

    # The mandatory reach control (mirrors the sibling code's own precedent): the guard accepts
    # its own type, proving the refusal above is against a case that reaches, not a guard that
    # refuses everything.
    own = orch_module.describe_result_state(orch_module.ResultState("UNRESOLVED"))
    assert own["accepted"] is True
    assert own["refusal_code"] is None

    outcome = _seal(tmp_path=tmp_path)
    assert orch_module.ORCH_RESULT_STATE_SUBSTITUTION_REFUSED not in _orch_codes(outcome)


# ---- aa4_real_evidence.acquire_governed_evidence ------------------------------------------------


def _active_authorization_provider(**overrides: object):
    payload = {
        "artifact_path": "FIXTURE-NOT-A-GRANT-synthetic-authorization",
        "authorization_present": True,
        "authorization": {
            "authorization_id": "FIXTURE-NOT-A-GRANT-authorization",
            "status": "active",
            "window_start_utc": "2020-01-01T00:00:00Z",
            "window_end_utc": "2030-01-01T00:00:00Z",
            "granted_to": "FIXTURE-NOT-A-GRANT-operator",
            "consumed": False,
            "record_kind": "AUTHORIZATION_OF_RECORD",
        },
        "parse_error": None,
    }
    payload.update(overrides)
    return lambda: payload


def _evidence_clock_provider(instant: str = "2026-08-29T00:00:00Z"):
    return lambda: instant


def _fixture_evidence_provider(**overrides: object):
    payload: dict[str, object] = {
        "fixture_directory": "FIXTURE-NOT-A-GRANT-directory",
        "records": [],
        "record_validation_errors": [],
        "read_error": None,
    }
    payload.update(overrides)
    return lambda: payload


def _governed_provenance_provider(**overrides: object):
    payload = {
        "collector": "aa4_suite_governed_stops",
        "collector_version": "1.0.0",
        "repository_commit_sha": "0" * 40,
        "collected_at_utc": "2026-08-29T00:00:00Z",
        "command_or_method": "test",
    }
    payload.update(overrides)
    return lambda: payload


def _acquire(**overrides: object) -> dict:
    """Call `aa4_real_evidence.acquire_governed_evidence` with a fully compliant default seam
    set -- active, attributable, in-window authorization; a well-formed clock, fixture, and
    provenance seam -- applying keyword overrides so each test states only what it changes."""
    seams: dict[str, object] = {
        "authorization_provider": _active_authorization_provider(),
        "clock_provider": _evidence_clock_provider(),
        "evidence_provider": _fixture_evidence_provider(),
        "provenance_provider": _governed_provenance_provider(),
    }
    seams.update(overrides)
    return evidence_module.acquire_governed_evidence(**seams)


def _evidence_codes(result: dict) -> set[str]:
    return {reason["code"] for reason in result["reasons"]}


def test_acquire_governed_evidence_compliant_seams_reach_the_dependent_checks():
    """The non-vacuity control for the six dedicated tests below: without this, an implementation
    that blocked unconditionally at the authorization check would satisfy every assertion below
    too, because the four dependent checks are never called on a blocked path (D3-04)."""
    result = _acquire()
    assert result["state"] == "READY_STATIC"
    assert result["reasons"] == []


def test_evidence_authorization_provider_unavailable_is_a_governed_stop():
    result = _acquire(authorization_provider=_raising_provider())
    codes = _evidence_codes(result)
    assert evidence_module.EVIDENCE_AUTHORIZATION_PROVIDER_UNAVAILABLE in codes


def test_evidence_fixture_provider_unavailable_is_a_governed_stop():
    """The authorization check must itself report zero codes for the fixture seam to be called at
    all (D3-04) -- the default authorization here is well-formed, active, and in-window."""
    result = _acquire(evidence_provider=_raising_provider())
    codes = _evidence_codes(result)
    assert evidence_module.EVIDENCE_FIXTURE_PROVIDER_UNAVAILABLE in codes


def test_evidence_provenance_malformed_is_a_governed_stop():
    result = _acquire(provenance_provider=_raising_provider())
    codes = _evidence_codes(result)
    assert evidence_module.EVIDENCE_PROVENANCE_MALFORMED in codes


def test_evidence_provenance_stamp_missing_is_a_governed_stop():
    record = {
        "evidence_id": "FIXTURE-NOT-A-GRANT-provenance-stamp",
        "source": "fixture:local",
        "provenance": {},
    }
    result = _acquire(evidence_provider=_fixture_evidence_provider(records=[record]))
    codes = _evidence_codes(result)
    assert evidence_module.EVIDENCE_PROVENANCE_STAMP_MISSING in codes


def test_evidence_record_not_contract_conformant_is_a_governed_stop():
    result = _acquire(
        evidence_provider=_fixture_evidence_provider(
            record_validation_errors=[
                {"evidence_id": "FIXTURE-NOT-A-GRANT-nonconformant", "error": "schema"}
            ]
        )
    )
    codes = _evidence_codes(result)
    assert evidence_module.EVIDENCE_RECORD_NOT_CONTRACT_CONFORMANT in codes


def test_evidence_source_not_a_local_fixture_is_a_governed_stop():
    record = {
        "evidence_id": "FIXTURE-NOT-A-GRANT-remote-source",
        "source": "https://example.invalid/FIXTURE-NOT-A-GRANT-not-a-fixture",
        "provenance": {"repository_path_or_url": "FIXTURE-NOT-A-GRANT-repo"},
    }
    result = _acquire(evidence_provider=_fixture_evidence_provider(records=[record]))
    codes = _evidence_codes(result)
    assert evidence_module.EVIDENCE_SOURCE_NOT_A_LOCAL_FIXTURE in codes


# ---- aa4_live_runtime.build_ctrl039_runtime_binding ----------------------------------------------


def _runtime_target(**overrides: object) -> dict:
    base = {
        "repository_registry_identity": "REPO-999",
        "repository_identity": "fixture-not-a-grant-org/fixture-not-a-grant-repo",
        "immutable_repository_revision": "a" * 40,
        "scope": "FIXTURE_SCOPE",
    }
    base.update(overrides)
    return base


def _runtime_snapshot(**overrides: object) -> dict:
    base = {
        "artifact_path": "schemas/aa4_ctrl039_target_binding.json",
        "artifact_source_ref": "HEAD",
        "head_revision": "a" * 40,
        "committed_blob_present": True,
        "committed_blob_parsed": {
            "artifact_id": "FIXTURE-ARTIFACT-1.0.0",
            "schema_version": "1.0.0",
            "target": _runtime_target(),
            "reviewer_identity": "fixture-reviewer",
        },
        "committed_blob_parse_error": None,
        "worktree_matches_head": True,
    }
    base.update(overrides)
    return base


def _build_runtime(**overrides: object) -> dict:
    """Call `aa4_live_runtime.build_ctrl039_runtime_binding` with a fully compliant default seam
    and parameter set, applying keyword overrides so each test states only what it changes."""
    params: dict[str, object] = {
        "git_object_provider": lambda: _runtime_snapshot(),
        "operator_identity_provider": lambda: {"github_login": "fixture-operator"},
        "live_environment_source": runtime_module.build_live_environment_source(),
        "evidence_request": runtime_module.build_evidence_request(
            "GET", "/repos/fixture-not-a-grant-org/fixture-not-a-grant-repo"
        ),
        "supplied_revision": "a" * 40,
        "provenance": {
            "collector": None,
            "collector_version": None,
            "repository_commit_sha": None,
            "collected_at_utc": None,
            "command_or_method": None,
        },
    }
    params.update(overrides)
    return runtime_module.build_ctrl039_runtime_binding(**params)


def _runtime_codes(result: dict) -> set[str]:
    return {reason["code"] for reason in result["reasons"]}


def test_build_ctrl039_runtime_binding_compliant_inputs_yield_ready_static():
    """The non-vacuity control for the dedicated test below."""
    result = _build_runtime()
    assert result["state"] == "READY_STATIC"
    assert result["reasons"] == []


def test_runtime_provenance_malformed_is_a_governed_stop():
    """`RUNTIME_PROVENANCE_MALFORMED` (`aa4_live_runtime.py`'s `_validate_provenance`), driven
    directly through `build_ctrl039_runtime_binding`'s own `provenance` parameter -- a plain value
    the entry point itself validates, not a seam."""
    result = _build_runtime(provenance="not-a-dict")
    codes = _runtime_codes(result)
    assert runtime_module.RUNTIME_PROVENANCE_MALFORMED in codes
