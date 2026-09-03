"""Behavioural gates for D9-06/D9-09/D9-10 and the B.1/B.2/B.3 refusal decisions (Task 2 of plan
09-04).

The module-scoped `envelopes` fixture below calls `read_all_streams()` exactly once per test
session for this file, mirroring `tests/test_portfolio_coverage_matrix.py`'s own precedent -- every
test that only needs to read the result shares that one real-git-backed call rather than
re-driving the object store per test. `outcome`, in turn, calls
`evaluate_portfolio_certification` on the real three envelopes exactly once.

This file is not swept by `tests/test_portfolio_phase_governance.py`'s D9-05 verdict-token absence
sweep -- that sweep is scoped to `src/hayes_verify/portfolio_*.py` and `schemas/portfolio_*.json`
only -- so `test_the_measured_recorded_status_tokens_are_the_ones_the_streams_declare_today` below
may spell Ruby's and CPP3's own transcribed status tokens literally, as measured fact, without
tripping it (see `portfolio_certification_gate.py`'s own module docstring and this plan's
vocabulary_constraint).
"""

from __future__ import annotations

import copy

import pytest

import hayes_verify.portfolio_certification_gate as gate_module
from hayes_verify import stream_adapter_aa4, stream_adapter_cpp3, stream_adapter_ruby
from hayes_verify.portfolio_certification_gate import (
    CERTIFICATION_ENVELOPE_MALFORMED,
    CERTIFICATION_ENVELOPE_SCHEMA_VERSION_DRIFTED,
    CERTIFICATION_OUTCOMES,
    CERTIFICATION_REASON_CODES,
    CERTIFICATION_STREAM_BLOCKED,
    CERTIFICATION_STREAM_EVIDENCE_INCOMPLETE,
    CERTIFICATION_STREAM_UNREADABLE,
    ENVELOPE_SCHEMA_VERSION,
    MODULE_NAME_BY_STREAM,
    RECORDED_STATUS_FIELD_PATH,
    STREAM_IDS,
    evaluate_portfolio_certification,
)
from hayes_verify.stream_portfolio_reader import STREAM_IDS as READER_STREAM_IDS
from hayes_verify.stream_portfolio_reader import read_all_streams

_ADAPTER_BY_STREAM = {
    "aa4": stream_adapter_aa4,
    "ruby": stream_adapter_ruby,
    "cpp3": stream_adapter_cpp3,
}


@pytest.fixture(scope="module")
def envelopes() -> dict[str, dict]:
    aa4_envelope, ruby_envelope, cpp3_envelope = read_all_streams()
    return {"aa4": aa4_envelope, "ruby": ruby_envelope, "cpp3": cpp3_envelope}


@pytest.fixture(scope="module")
def outcome(envelopes) -> dict:
    return evaluate_portfolio_certification(
        envelopes["aa4"], envelopes["ruby"], envelopes["cpp3"]
    )


def _status_entry(*, declared_by: str, value: object) -> dict:
    return {"declared_by": declared_by, "field_path": RECORDED_STATUS_FIELD_PATH, "value": value}


def _durable_anchor() -> dict:
    return {
        "commit": "c40a4eb8cbd78d1023c51e7f59a9b447a130fd8b",
        "reachable_from_ref": True,
        "containing_refs": ["refs/tags/v1.0.1"],
        "is_ancestor_of_head": True,
        "anchoring_worktree": None,
        "anchoring_worktree_measured_utc": None,
    }


def _non_durable_anchor() -> dict:
    return {
        "commit": "01954bdfa33b9413c1c279dd82eee15bc243d0ef",
        "reachable_from_ref": False,
        "containing_refs": [],
        "is_ancestor_of_head": False,
        "anchoring_worktree": None,
        "anchoring_worktree_measured_utc": None,
    }


def test_the_certification_outcome_enum_admits_no_affirmative_value():
    """D9-06: `CERTIFICATION_OUTCOMES` is refusal-only, exactly two members, and no other
    module-level string constant coincides with a member of that set -- there is no separate
    affirmative outcome hiding as a third value under a different name."""
    assert CERTIFICATION_OUTCOMES == frozenset({"BLOCKED", "RECOMMENDATION_PREPARED"})

    module_string_constants = {
        name: value
        for name, value in vars(gate_module).items()
        if isinstance(value, str) and name.isupper() and not name.startswith("_")
    }
    coinciding = {
        name: value
        for name, value in module_string_constants.items()
        if name != "CERTIFICATION_OUTCOMES" and value in CERTIFICATION_OUTCOMES
    }
    assert coinciding == {}, (
        f"module-level constant(s) coincide with an outcome member: {coinciding}"
    )


def test_the_gate_refuses_the_real_portfolio_as_measured(outcome, envelopes):
    """Re-measured, never restated (D9-09): the outcome over the three real envelopes is BLOCKED
    and carries exactly one refusal per stream."""
    assert outcome["outcome"] == "BLOCKED"
    assert outcome["schema_version"] == "1.0.0"
    assert outcome["outcome_kind"] == "portfolio_certification_outcome"
    assert len(outcome["refusals"]) == 3
    assert {refusal["stream_id"] for refusal in outcome["refusals"]} == set(STREAM_IDS)
    for refusal in outcome["refusals"]:
        assert refusal["code"] in CERTIFICATION_REASON_CODES


@pytest.mark.parametrize(
    "case",
    [
        "none",
        "list",
        "string",
        "missing_read_state",
        "wrong_stream_id",
        "zero_status_entries",
        "two_status_entries",
    ],
)
def test_a_malformed_envelope_is_refused_rather_than_raising(envelopes, case):
    if case == "none":
        malformed = None
    elif case == "list":
        malformed = ["not", "a", "dict"]
    elif case == "string":
        malformed = "not-a-dict-either"
    elif case == "missing_read_state":
        malformed = copy.deepcopy(envelopes["aa4"])
        del malformed["read_state"]
    elif case == "wrong_stream_id":
        # Ruby's own envelope, unmodified, placed in the aa4 argument position -- its stream_id
        # ("ruby") is not the id expected for that position ("aa4").
        malformed = copy.deepcopy(envelopes["ruby"])
    elif case == "zero_status_entries":
        malformed = copy.deepcopy(envelopes["aa4"])
        malformed["stream_recorded_state"] = [
            entry
            for entry in malformed["stream_recorded_state"]
            if entry.get("field_path") != RECORDED_STATUS_FIELD_PATH
        ]
    else:
        assert case == "two_status_entries"
        malformed = copy.deepcopy(envelopes["aa4"])
        malformed["stream_recorded_state"] = [
            *malformed["stream_recorded_state"],
            _status_entry(declared_by="synthetic", value="synthetic"),
        ]

    result = evaluate_portfolio_certification(malformed, envelopes["ruby"], envelopes["cpp3"])
    assert result["outcome"] == "BLOCKED"
    aa4_refusal = next(refusal for refusal in result["refusals"] if refusal["stream_id"] == "aa4")
    assert aa4_refusal["code"] == CERTIFICATION_ENVELOPE_MALFORMED


def test_the_gate_refuses_a_schema_version_that_has_drifted_from_1_1_0(envelopes):
    drifted = copy.deepcopy(envelopes["aa4"])
    assert drifted["schema_version"] == "1.1.0"
    drifted["schema_version"] = "1.0.9"
    result = evaluate_portfolio_certification(drifted, envelopes["ruby"], envelopes["cpp3"])
    aa4_refusal = next(refusal for refusal in result["refusals"] if refusal["stream_id"] == "aa4")
    assert aa4_refusal["code"] == CERTIFICATION_ENVELOPE_SCHEMA_VERSION_DRIFTED


def test_the_refusal_checks_run_in_the_documented_order(envelopes):
    """Constructs, once per adjacent pair, a fixture envelope satisfying two conditions at once and
    asserts the earlier-ordered code is the one reported."""
    from hayes_verify.portfolio_certification_gate import _certification_refusal_for_stream

    # 1 vs 2: wrong stream_id (malformed) AND schema_version drifted.
    envelope_1_2 = copy.deepcopy(envelopes["ruby"])
    envelope_1_2["stream_id"] = "aa4"
    envelope_1_2["schema_version"] = "1.0.9"
    assert (
        _certification_refusal_for_stream(envelope_1_2, "ruby") == CERTIFICATION_ENVELOPE_MALFORMED
    )

    # 2 vs 3: schema_version drifted AND read_state BLOCKED.
    envelope_2_3 = copy.deepcopy(envelopes["aa4"])
    envelope_2_3["schema_version"] = "1.0.9"
    envelope_2_3["read_state"] = "BLOCKED"
    assert (
        _certification_refusal_for_stream(envelope_2_3, "aa4")
        == CERTIFICATION_ENVELOPE_SCHEMA_VERSION_DRIFTED
    )

    # 3 vs 4: read_state BLOCKED AND own recorded status is a blocking value.
    envelope_3_4 = copy.deepcopy(envelopes["aa4"])
    envelope_3_4["read_state"] = "BLOCKED"
    envelope_3_4["stream_recorded_state"] = [
        entry
        for entry in envelope_3_4["stream_recorded_state"]
        if entry.get("field_path") != RECORDED_STATUS_FIELD_PATH
    ]
    envelope_3_4["stream_recorded_state"].append(
        _status_entry(declared_by="stream_adapter_aa4", value="expired")
    )
    assert _certification_refusal_for_stream(envelope_3_4, "aa4") == CERTIFICATION_STREAM_UNREADABLE

    # 4 vs 5: own recorded status blocking AND anchor not durable.
    envelope_4_5 = copy.deepcopy(envelopes["aa4"])
    envelope_4_5["stream_recorded_state"] = [
        entry
        for entry in envelope_4_5["stream_recorded_state"]
        if entry.get("field_path") != RECORDED_STATUS_FIELD_PATH
    ]
    envelope_4_5["stream_recorded_state"].append(
        _status_entry(declared_by="stream_adapter_aa4", value="expired")
    )
    envelope_4_5["anchor_status"] = _non_durable_anchor()
    assert _certification_refusal_for_stream(envelope_4_5, "aa4") == CERTIFICATION_STREAM_BLOCKED


def test_the_gate_accepts_a_synthetic_fully_clean_stream():
    """Non-vacuity control for check 5's own boundary: a synthetic envelope satisfying every check
    up through a durable anchor refuses with no code at all, proving `RECOMMENDATION_PREPARED`'s
    arm is a reachable outcome of the checks themselves (even though D9-09's ruling states it is
    fixture-only against the real, live data)."""
    from hayes_verify.portfolio_certification_gate import _certification_refusal_for_stream

    clean_envelope = {
        "schema_version": ENVELOPE_SCHEMA_VERSION,
        "stream_id": "aa4",
        "read_state": "RESOLVED",
        "stream_recorded_state": [_status_entry(declared_by="stream_adapter_aa4", value="active")],
        "anchor_status": _durable_anchor(),
    }
    assert _certification_refusal_for_stream(clean_envelope, "aa4") is None


def test_the_certification_gate_tables_match_the_adapters():
    assert STREAM_IDS == READER_STREAM_IDS
    for stream_id, module_name in MODULE_NAME_BY_STREAM.items():
        adapter = _ADAPTER_BY_STREAM[stream_id]
        assert adapter.MODULE_NAME == module_name
        assert adapter.STREAM_ID == stream_id
        assert adapter.SCHEMA_VERSION == ENVELOPE_SCHEMA_VERSION

    for stream_id, adapter in _ADAPTER_BY_STREAM.items():
        status_field_paths = [
            field_path
            for _artifact_path, field_path in adapter.RECORDED_STATE_SOURCES
            if field_path == RECORDED_STATUS_FIELD_PATH
        ]
        assert len(status_field_paths) == 1, (
            f"{stream_id}'s RECORDED_STATE_SOURCES does not name exactly one "
            f"{RECORDED_STATUS_FIELD_PATH!r} field_path: {adapter.RECORDED_STATE_SOURCES}"
        )


def test_the_measured_recorded_status_tokens_are_the_ones_the_streams_declare(envelopes):
    """Pins the measured triple of the three streams' current transcribed `status` values by `==`.
    This test file is outside the D9-05 sweep surface, so the tokens may be written here literally
    (see this file's own module docstring)."""
    measured = {}
    for stream_id in STREAM_IDS:
        status_entry = next(
            entry
            for entry in envelopes[stream_id]["stream_recorded_state"]
            if entry.get("field_path") == RECORDED_STATUS_FIELD_PATH
        )
        measured[stream_id] = status_entry["value"]

    assert measured == {"aa4": "expired", "ruby": "CERTIFIED", "cpp3": "COMPLETE"}, measured

    # And the direct consequence this plan's design rests on: AA4's measured token is a member of
    # this gate's own BLOCKING_RECORDED_STATUS["aa4"]; Ruby's and CPP3's are not members of their
    # own (empty) tuples.
    assert measured["aa4"] in gate_module.BLOCKING_RECORDED_STATUS["aa4"]
    assert measured["ruby"] not in gate_module.BLOCKING_RECORDED_STATUS["ruby"]
    assert measured["cpp3"] not in gate_module.BLOCKING_RECORDED_STATUS["cpp3"]


def test_every_certification_reason_code_carries_its_own_name_as_its_value():
    for code in CERTIFICATION_REASON_CODES:
        assert getattr(gate_module, code) == code
    assert len(CERTIFICATION_REASON_CODES) == 5
    assert CERTIFICATION_STREAM_EVIDENCE_INCOMPLETE in CERTIFICATION_REASON_CODES


# ===================================================================================================
# Plan 09-05 Task 1: one dedicated driving test per certification reason code, plus D9-09 part 3's
# three monitored-fact tests that keep the fixture-only arms honest rather than narrated.
# ===================================================================================================


def test_the_gate_refuses_aa4_as_blocked_by_its_own_recorded_status(envelopes):
    """D9-10's dedicated driving test for `CERTIFICATION_STREAM_BLOCKED`. Live input: drives the
    real AA4 envelope (alongside the real Ruby and CPP3 envelopes) and asserts the refusal reported
    for `aa4` equals this code specifically -- not merely that the gate refused."""
    result = evaluate_portfolio_certification(
        envelopes["aa4"], envelopes["ruby"], envelopes["cpp3"]
    )
    aa4_refusal = next(refusal for refusal in result["refusals"] if refusal["stream_id"] == "aa4")
    assert aa4_refusal["code"] == CERTIFICATION_STREAM_BLOCKED


def test_the_gate_refuses_ruby_and_cpp3_as_incomplete_because_their_anchors_are_not_durable(
    envelopes,
):
    """D9-10's dedicated driving test for `CERTIFICATION_STREAM_EVIDENCE_INCOMPLETE` -- B.1's
    deciding test. Live input: drives the real Ruby and CPP3 envelopes and asserts both refusal
    codes equal this code, the D7-02 anchor exposure `STATE.md` records as reported and
    deliberately unrepaired (both pinned commits are reachable from no ref and an ancestor of
    nothing)."""
    result = evaluate_portfolio_certification(
        envelopes["aa4"], envelopes["ruby"], envelopes["cpp3"]
    )
    for stream_id in ("ruby", "cpp3"):
        refusal = next(r for r in result["refusals"] if r["stream_id"] == stream_id)
        assert refusal["code"] == CERTIFICATION_STREAM_EVIDENCE_INCOMPLETE


def test_the_gate_refuses_an_unreadable_stream(envelopes):
    """D9-10's dedicated driving test for `CERTIFICATION_STREAM_UNREADABLE`. Fixture-only today --
    see `::test_all_three_streams_read_cleanly_today` below, which is what keeps that claim a
    monitored fact rather than narrated prose. Built from a deep copy of the real AA4 envelope with
    `read_state` set to the schema's `BLOCKED` value and the envelope schema's own state-to-reason
    coupling satisfied: a non-empty `reasons` array and a string `primary_reason`
    (`schemas/stream_portfolio_envelope.schema.json`'s `allOf`/`if`/`then` block)."""
    unreadable = copy.deepcopy(envelopes["aa4"])
    unreadable["read_state"] = "BLOCKED"
    unreadable["reasons"] = [
        {
            "code": "SYNTHETIC_UNREADABLE_FIXTURE",
            "message": "synthetic fixture: stream unreadable, built for this test only",
            "detail": {},
        }
    ]
    unreadable["primary_reason"] = "SYNTHETIC_UNREADABLE_FIXTURE"
    result = evaluate_portfolio_certification(unreadable, envelopes["ruby"], envelopes["cpp3"])
    aa4_refusal = next(r for r in result["refusals"] if r["stream_id"] == "aa4")
    assert aa4_refusal["code"] == CERTIFICATION_STREAM_UNREADABLE


def test_the_gate_refuses_a_malformed_envelope_with_its_own_code(envelopes):
    """D9-10's dedicated driving test for `CERTIFICATION_ENVELOPE_MALFORMED`, distinct from the
    four other codes -- `test_a_malformed_envelope_is_refused_rather_than_raising` above already
    proves the parametrized malformed shapes all refuse; this test names the one code they all
    share and asserts it is not any of the other four."""
    malformed = copy.deepcopy(envelopes["aa4"])
    del malformed["read_state"]
    result = evaluate_portfolio_certification(malformed, envelopes["ruby"], envelopes["cpp3"])
    aa4_refusal = next(r for r in result["refusals"] if r["stream_id"] == "aa4")
    assert aa4_refusal["code"] == CERTIFICATION_ENVELOPE_MALFORMED
    assert aa4_refusal["code"] not in (
        CERTIFICATION_ENVELOPE_SCHEMA_VERSION_DRIFTED,
        CERTIFICATION_STREAM_UNREADABLE,
        CERTIFICATION_STREAM_BLOCKED,
        CERTIFICATION_STREAM_EVIDENCE_INCOMPLETE,
    )


def test_the_gate_refuses_a_drifted_schema_version_with_its_own_code(envelopes):
    """D9-10's dedicated driving test for `CERTIFICATION_ENVELOPE_SCHEMA_VERSION_DRIFTED`, distinct
    from the four other codes."""
    drifted = copy.deepcopy(envelopes["aa4"])
    drifted["schema_version"] = "1.0.9"
    result = evaluate_portfolio_certification(drifted, envelopes["ruby"], envelopes["cpp3"])
    aa4_refusal = next(r for r in result["refusals"] if r["stream_id"] == "aa4")
    assert aa4_refusal["code"] == CERTIFICATION_ENVELOPE_SCHEMA_VERSION_DRIFTED
    assert aa4_refusal["code"] not in (
        CERTIFICATION_ENVELOPE_MALFORMED,
        CERTIFICATION_STREAM_UNREADABLE,
        CERTIFICATION_STREAM_BLOCKED,
        CERTIFICATION_STREAM_EVIDENCE_INCOMPLETE,
    )


def test_aa4s_recorded_status_is_a_blocking_one_today(envelopes):
    """D9-09 part 3, leg 1. The real AA4 envelope's single `status` recorded-state entry carries a
    value that is a member of `BLOCKING_RECORDED_STATUS["aa4"]` -- the day AA4's own record
    changes, this turns red rather than leaving stale prose behind."""
    status_entry = next(
        entry
        for entry in envelopes["aa4"]["stream_recorded_state"]
        if entry.get("field_path") == RECORDED_STATUS_FIELD_PATH
    )
    assert status_entry["value"] in gate_module.BLOCKING_RECORDED_STATUS["aa4"]


def test_all_three_streams_read_cleanly_today(envelopes):
    """D9-09 part 3, leg 2. All three real envelopes carry the resolved read-state, so *unreadable*
    genuinely has no live positive input today; the fixture arm
    (`::test_the_gate_refuses_an_unreadable_stream` above) is a true property of the records, not a
    gap in this phase's work."""
    for stream_id in STREAM_IDS:
        assert envelopes[stream_id]["read_state"] == "RESOLVED"


def test_the_measured_anchor_durability_of_the_three_streams_is_pinned(envelopes):
    """D9-09 part 3, leg 3. Pins, by `==`, the measured mapping of each stream id to its
    `(reachable_from_ref, is_ancestor_of_head)` pair -- re-measured directly from the real
    envelopes here, never copied from any planning document. The day D7-02's exposure is repaired,
    this turns red and the change in what the *incomplete* leg covers is a considered one, not a
    silent one."""
    measured = {
        stream_id: (
            envelopes[stream_id]["anchor_status"]["reachable_from_ref"],
            envelopes[stream_id]["anchor_status"]["is_ancestor_of_head"],
        )
        for stream_id in STREAM_IDS
    }
    assert measured == {
        "aa4": (True, True),
        "ruby": (False, False),
        "cpp3": (False, False),
    }, measured
