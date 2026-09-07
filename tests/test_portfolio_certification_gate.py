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
import json
from pathlib import Path

import pytest

import hayes_verify.portfolio_certification_gate as gate_module
from hayes_verify import (
    portfolio_coverage_matrix,
    stream_adapter_aa4,
    stream_adapter_cpp3,
    stream_adapter_ruby,
)
from hayes_verify.portfolio_certification_gate import (
    CERTIFICATION_ENVELOPE_MALFORMED,
    CERTIFICATION_ENVELOPE_SCHEMA_VERSION_DRIFTED,
    CERTIFICATION_OUTCOMES,
    CERTIFICATION_REASON_CODES,
    CERTIFICATION_STREAM_BLOCKED,
    CERTIFICATION_STREAM_EVIDENCE_INCOMPLETE,
    CERTIFICATION_STREAM_UNREADABLE,
    ENVELOPE_SCHEMA_VERSION,
    IDENTITY_LABELS,
    MODULE_NAME_BY_STREAM,
    PRESENCE_STATES,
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


def _identity_covering() -> list[dict]:
    """A well-formed `identity` value: every `IDENTITY_LABELS` label covered exactly once, with
    a presence drawn from `PRESENCE_STATES` -- the shape `_identity_is_the_five_kind_covering`
    requires (D10-16)."""
    return [{"label": label, "presence": PRESENCE_STATES[0]} for label in IDENTITY_LABELS]


def _citations() -> list:
    """A well-formed `citations` value. `[]` is sufficient: both boundary predicates check only
    `isinstance(citations, list)`, never descending into individual citation entries (D10-16)."""
    return []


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
    """Re-measured, never restated (D9-09): the outcome over the three real envelopes is BLOCKED.

    Updated 2026-09-07 per
    `.planning/phases/13.1-anchor-durability/13.1-D7-02-SUPERSESSION-RECORD.md`. Before the
    developer's 2026-09-07 tag authorisation, the real portfolio carried one refusal per stream (3
    total): `aa4`/`CERTIFICATION_STREAM_BLOCKED`, `ruby`/`CERTIFICATION_STREAM_EVIDENCE_INCOMPLETE`,
    `cpp3`/`CERTIFICATION_STREAM_EVIDENCE_INCOMPLETE`. Ruby's and cpp3's evidence commits are now
    `reachable_from_ref` (two annotated tags created under that authorisation), so check 5 in
    `evaluate_portfolio_certification` (`not reachable_from_ref and not is_ancestor_of_head`) no
    longer fires for either stream, and the refusal list has genuinely shrunk from 3 to 1 --
    measured directly here, not assumed from the disclosure record. The outcome itself does not
    move (still `BLOCKED`), because aa4 is independently blocked by its own `expired` status, which
    this test now pins by its exact code rather than only by membership in the reason-code set."""
    assert outcome["outcome"] == "BLOCKED"
    assert outcome["schema_version"] == "1.0.0"
    assert outcome["outcome_kind"] == "portfolio_certification_outcome"
    assert len(outcome["refusals"]) == 1, (
        f"expected exactly 1 refusal (aa4 only; ruby/cpp3 now durable) but measured "
        f"{outcome['refusals']!r}"
    )
    assert {refusal["stream_id"] for refusal in outcome["refusals"]} == {"aa4"}
    assert outcome["refusals"][0]["code"] == CERTIFICATION_STREAM_BLOCKED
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
        "module": MODULE_NAME_BY_STREAM["aa4"],
        "read_state": "RESOLVED",
        "identity": _identity_covering(),
        "citations": _citations(),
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


# ==================================================================================================
# Plan 09-05 Task 1: one dedicated driving test per certification reason code, plus D9-09 part 3's
# three monitored-fact tests that keep the fixture-only arms honest rather than narrated.
# ==================================================================================================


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
    """Updated 2026-09-07 per
    `.planning/phases/13.1-anchor-durability/13.1-D7-02-SUPERSESSION-RECORD.md`. Before the
    developer's 2026-09-07 tag authorisation, this was D9-10's dedicated driving test for
    `CERTIFICATION_STREAM_EVIDENCE_INCOMPLETE` -- B.1's deciding test -- using the real, unmutated
    Ruby and CPP3 envelopes as live input, because both were then `reachable_from_ref` is False.
    That live input no longer exists: both commits are now durable via their own authorised
    evidence tag (`13.1-ANCHOR-DURABILITY-RECORD.md` § 2), so driving the real envelopes through
    the gate now produces **no** refusal for either stream at all -- measured explicitly below by
    `next(..., None) is None`, not by a bare absence of assertion, which is the stronger form of
    this claim, not a weaker one. `CERTIFICATION_STREAM_EVIDENCE_INCOMPLETE`'s own proof that the
    code still fires when its condition is met now lives entirely in
    `test_the_anchor_durability_branch_still_decides_both_well_formed_cases` elsewhere in this
    file, against a synthetic non-durable anchor built by `_non_durable_anchor()`, since no real
    stream is non-durable today."""
    result = evaluate_portfolio_certification(
        envelopes["aa4"], envelopes["ruby"], envelopes["cpp3"]
    )
    for stream_id in ("ruby", "cpp3"):
        refusal = next((r for r in result["refusals"] if r["stream_id"] == stream_id), None)
        assert refusal is None, (
            f"{stream_id} is now durable (13.1-ANCHOR-DURABILITY-RECORD.md § 2) and must not be "
            f"refused for evidence-incompleteness by the real gate; measured refusal={refusal!r}"
        )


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
    envelopes here, never copied from any planning document.

    Updated 2026-09-07 per
    `.planning/phases/13.1-anchor-durability/13.1-D7-02-SUPERSESSION-RECORD.md`. This docstring's
    own prior text named this exact day: "The day D7-02's exposure is repaired, this turns red and
    the change in what the incomplete leg covers is a considered one, not a silent one." That day
    arrived -- the developer's 2026-09-07 authorisation created two annotated evidence tags, ruby
    and cpp3 are now `reachable_from_ref` True (via their own dedicated tag, not via becoming part
    of mainline history -- both remain `is_ancestor_of_head` False), and this test is updated,
    considered and disclosed here, exactly as anticipated -- not silently."""
    measured = {
        stream_id: (
            envelopes[stream_id]["anchor_status"]["reachable_from_ref"],
            envelopes[stream_id]["anchor_status"]["is_ancestor_of_head"],
        )
        for stream_id in STREAM_IDS
    }
    assert measured == {
        "aa4": (True, True),
        "ruby": (True, False),
        "cpp3": (True, False),
    }, measured


# ==================================================================================================
# Plan 09-05 Task 2: D9-09's capability controls (each fixture-only arm proven capable of firing,
# and the non-refusing arm proven reachable at all) and D9-11's bidirectional disjointness, plus the
# D8-10 consumption test proving no refusal rests on another stream's authority.
# ==================================================================================================


def _permissive_refusal_skipping_the_read_state_check(envelope, expected_stream_id):
    """Deliberately permissive test-local variant of `_certification_refusal_for_stream`, built
    only to prove check 3 (the `read_state == \"BLOCKED\"` unreadable check) is what produces
    `CERTIFICATION_STREAM_UNREADABLE` -- never trusted for anything but this one measurement. The
    only behavioural difference from the real function is check 3, which this variant deliberately
    removes; that claim is enforced by
    tests/test_portfolio_envelope_boundary_agreement.py::
    test_the_envelope_boundary_permissive_mirror_differs_from_the_real_gate_only_on_the_read_state_check,
    not asserted here."""
    if not isinstance(envelope, dict):
        return CERTIFICATION_ENVELOPE_MALFORMED
    if any(key not in envelope for key in gate_module._REQUIRED_ENVELOPE_KEYS):
        return CERTIFICATION_ENVELOPE_MALFORMED
    if envelope.get("stream_id") != expected_stream_id:
        return CERTIFICATION_ENVELOPE_MALFORMED
    if envelope.get("module") != MODULE_NAME_BY_STREAM.get(expected_stream_id):
        return CERTIFICATION_ENVELOPE_MALFORMED
    # Check 1's enum guard is reproduced, not skipped: the one check this variant removes is check 3
    # below, the `read_state == "BLOCKED"` unreadable branch. Constraining the token to the enum and
    # deciding what a `BLOCKED` token means are two different checks, and only the second is the
    # permissiveness under test here.
    if envelope.get("read_state") not in gate_module.READ_STATES:
        return CERTIFICATION_ENVELOPE_MALFORMED

    if envelope.get("schema_version") != ENVELOPE_SCHEMA_VERSION:
        return CERTIFICATION_ENVELOPE_SCHEMA_VERSION_DRIFTED

    # D10-01's strict union, reproduced here because this mirror's whole purpose is that check 3
    # is the *only* difference from the real function -- Phase 10 added these two checks to the
    # real function and not, until now, to this mirror (10-REVIEW.md WR-01).
    if not gate_module._identity_is_the_five_kind_covering(envelope.get("identity")):
        return CERTIFICATION_ENVELOPE_MALFORMED
    if not isinstance(envelope.get("citations"), list):
        return CERTIFICATION_ENVELOPE_MALFORMED

    # Check 3 (unreadable) deliberately skipped here -- this is the permissiveness under test.

    stream_recorded_state = envelope.get("stream_recorded_state")
    if not isinstance(stream_recorded_state, list):
        return CERTIFICATION_ENVELOPE_MALFORMED
    status_entries = [
        entry
        for entry in stream_recorded_state
        if isinstance(entry, dict) and entry.get("field_path") == RECORDED_STATUS_FIELD_PATH
    ]
    if len(status_entries) != 1:
        return CERTIFICATION_ENVELOPE_MALFORMED
    recorded_status_value = status_entries[0].get("value")
    if recorded_status_value in gate_module.BLOCKING_RECORDED_STATUS.get(expected_stream_id, ()):
        return CERTIFICATION_STREAM_BLOCKED

    anchor_status = envelope.get("anchor_status")
    if not isinstance(anchor_status, dict):
        return CERTIFICATION_ENVELOPE_MALFORMED
    reachable_from_ref = anchor_status.get("reachable_from_ref")
    is_ancestor_of_head = anchor_status.get("is_ancestor_of_head")
    if not isinstance(reachable_from_ref, bool) or not isinstance(is_ancestor_of_head, bool):
        return CERTIFICATION_ENVELOPE_MALFORMED
    if not reachable_from_ref and not is_ancestor_of_head:
        return CERTIFICATION_STREAM_EVIDENCE_INCOMPLETE

    return None


def test_the_unreadable_arm_is_proven_capable_of_firing(envelopes):
    """D9-09 part 2, leg 1. Drives the same fixture unreadable envelope
    `::test_the_gate_refuses_an_unreadable_stream` above uses through
    `_permissive_refusal_skipping_the_read_state_check` -- a deliberately permissive test-local
    variant that skips the read-state check entirely -- and asserts that variant does **not**
    produce `CERTIFICATION_STREAM_UNREADABLE` (it falls through to the next-ordered check instead),
    while the real gate does. This measures that check 3 is what produces the refusal, rather than
    assuming it."""
    from hayes_verify.portfolio_certification_gate import _certification_refusal_for_stream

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

    real_code = _certification_refusal_for_stream(unreadable, "aa4")
    assert real_code == CERTIFICATION_STREAM_UNREADABLE

    permissive_code = _permissive_refusal_skipping_the_read_state_check(unreadable, "aa4")
    assert permissive_code != CERTIFICATION_STREAM_UNREADABLE
    assert permissive_code == CERTIFICATION_STREAM_BLOCKED, (
        f"expected the permissive variant to fall through to the next-ordered check "
        f"(the fixture's recorded status is still AA4's real blocking one), got {permissive_code!r}"
    )


def test_the_non_refusing_arm_is_reachable_at_all():
    """D9-09 part 2, leg 2. Builds three fixture envelopes, one per stream, each passing every one
    of the five ordered checks (resolved read-state, non-blocking recorded status, durable anchor,
    correct schema version and stream ids), and asserts the outcome equals
    `RECOMMENDATION_PREPARED` with an empty refusal list. Without this the two-member outcome enum
    would have one member no test ever reaches, and the gate's own vocabulary would be
    half-vacuous. This arm is unreachable on real data today -- see
    `::test_the_gate_refuses_the_real_portfolio_as_measured` above and D9-09's ruling in the gate
    module's own docstring -- which is honest, not a defect: the certification gate has not been
    asked to certify anything real here, only proven able to reach its own non-refusing arm at
    all."""
    clean_aa4 = {
        "schema_version": ENVELOPE_SCHEMA_VERSION,
        "stream_id": "aa4",
        "module": MODULE_NAME_BY_STREAM["aa4"],
        "read_state": "RESOLVED",
        "identity": _identity_covering(),
        "citations": _citations(),
        "stream_recorded_state": [_status_entry(declared_by="stream_adapter_aa4", value="active")],
        "anchor_status": _durable_anchor(),
    }
    clean_ruby = {
        "schema_version": ENVELOPE_SCHEMA_VERSION,
        "stream_id": "ruby",
        "module": MODULE_NAME_BY_STREAM["ruby"],
        "read_state": "RESOLVED",
        "identity": _identity_covering(),
        "citations": _citations(),
        "stream_recorded_state": [_status_entry(declared_by="stream_adapter_ruby", value="ACTIVE")],
        "anchor_status": _durable_anchor(),
    }
    clean_cpp3 = {
        "schema_version": ENVELOPE_SCHEMA_VERSION,
        "stream_id": "cpp3",
        "module": MODULE_NAME_BY_STREAM["cpp3"],
        "read_state": "RESOLVED",
        "identity": _identity_covering(),
        "citations": _citations(),
        "stream_recorded_state": [_status_entry(declared_by="stream_adapter_cpp3", value="ACTIVE")],
        "anchor_status": _durable_anchor(),
    }

    result = evaluate_portfolio_certification(clean_aa4, clean_ruby, clean_cpp3)
    assert result["outcome"] == "RECOMMENDATION_PREPARED"
    assert result["refusals"] == []


def test_the_certification_vocabulary_is_disjoint_from_every_streams_vocabulary():
    """D9-11, extended to a fourth vocabulary. Derives the three streams' code sets from the
    adapters' own `PRIMARY_REASON_PRECEDENCE` -- never a hand-written list -- asserts each is
    non-empty first, then asserts disjointness in both directions: the certification code set is
    disjoint from each of the three and from their union; no certification code begins with any of
    the three `PORT_` prefixes; no adapter code begins with `CERTIFICATION_`; and
    `CERTIFICATION_OUTCOMES` is disjoint from the union of all three stream vocabularies, so no
    stream code can be spelled as a certification outcome either."""
    aa4_codes = frozenset(stream_adapter_aa4.PRIMARY_REASON_PRECEDENCE)
    ruby_codes = frozenset(stream_adapter_ruby.PRIMARY_REASON_PRECEDENCE)
    cpp3_codes = frozenset(stream_adapter_cpp3.PRIMARY_REASON_PRECEDENCE)
    cert_codes = frozenset(CERTIFICATION_REASON_CODES)

    for name, codes in (
        ("aa4", aa4_codes),
        ("ruby", ruby_codes),
        ("cpp3", cpp3_codes),
        ("certification", cert_codes),
    ):
        assert codes, f"{name} code set must not be empty -- vacuous disjointness check"

    stream_union = aa4_codes | ruby_codes | cpp3_codes

    assert cert_codes.isdisjoint(aa4_codes)
    assert cert_codes.isdisjoint(ruby_codes)
    assert cert_codes.isdisjoint(cpp3_codes)
    assert cert_codes.isdisjoint(stream_union)

    assert all(not code.startswith("PORT_AA4_") for code in cert_codes)
    assert all(not code.startswith("PORT_RB_") for code in cert_codes)
    assert all(not code.startswith("PORT_CPP3_") for code in cert_codes)

    assert all(not code.startswith("CERTIFICATION_") for code in stream_union)

    assert CERTIFICATION_OUTCOMES.isdisjoint(stream_union)


def _disjointness_offenders(
    one_code_set: frozenset[str], other_code_set: frozenset[str]
) -> frozenset[str]:
    """The intersection the test above relies on being empty (`isdisjoint`), rewritten to report
    *what* collides rather than only whether it does -- so the control below can assert the
    collision was actually found, not merely that a boolean changed."""
    return one_code_set & other_code_set


def test_the_disjointness_check_fires_on_a_deliberately_colliding_code():
    """D9-11's mandatory control. The shipped three-way disjointness test this file extends
    (`tests/test_stream_portfolio_reader.py::test_the_reason_vocabularies_do_not_overlap_across_
    streams`) has never had to detect an actual overlap, so the mechanism's ability to fire is
    assumed there and must be measured here: run the same predicate over a test-local code set
    containing one deliberately colliding member and assert it reports the collision."""
    synthetic_cert_codes = frozenset(CERTIFICATION_REASON_CODES) | {"PORT_AA4_SYNTHETIC_COLLISION"}
    synthetic_adapter_codes = frozenset(stream_adapter_aa4.PRIMARY_REASON_PRECEDENCE) | {
        "PORT_AA4_SYNTHETIC_COLLISION"
    }

    offenders = _disjointness_offenders(synthetic_cert_codes, synthetic_adapter_codes)
    assert offenders == frozenset({"PORT_AA4_SYNTHETIC_COLLISION"}), (
        f"non-vacuity control failed: the deliberately planted collision was not reported, "
        f"got {offenders}"
    )

    clean_offenders = _disjointness_offenders(
        frozenset(CERTIFICATION_REASON_CODES),
        frozenset(stream_adapter_aa4.PRIMARY_REASON_PRECEDENCE),
    )
    assert clean_offenders == frozenset(), (
        f"the real, uncontaminated code sets must report no collision, got {clean_offenders}"
    )


# ==================================================================================================
# Phase 9 remediation of 09-REVIEW.md's three critical findings (CR-01, CR-02, CR-03): the
# fail-open paths the post-phase code review found in `_certification_refusal_for_stream`, each
# closed with its own driving test, and each of those tests observed RED against the unrepaired
# gate first. Dispositioned by the developer on 2026-09-03: fix all three now, as remediation.
# ==================================================================================================


def _clean_envelope(stream_id: str, *, anchor: dict | None = None) -> dict:
    """A synthetic envelope carrying exactly the fields `_certification_refusal_for_stream` reads,
    every one of them well-formed, so that a single deliberately degraded field is the only thing a
    test built on it can be measuring. Mirrors
    `::test_the_gate_accepts_a_synthetic_fully_clean_stream`'s own fixture shape, extended with the
    `module` field CR-03's binding check reads. `value="active"` is a non-member of every stream's
    own `BLOCKING_RECORDED_STATUS` tuple, so check 4 never fires on an envelope built here."""
    return {
        "schema_version": ENVELOPE_SCHEMA_VERSION,
        "stream_id": stream_id,
        "module": MODULE_NAME_BY_STREAM[stream_id],
        "read_state": "RESOLVED",
        "identity": _identity_covering(),
        "citations": _citations(),
        "stream_recorded_state": [
            _status_entry(declared_by=MODULE_NAME_BY_STREAM[stream_id], value="active")
        ],
        "anchor_status": _durable_anchor() if anchor is None else anchor,
    }


@pytest.mark.parametrize(
    ("case", "degraded_anchor"),
    [
        ("both_members_absent", {}),
        ("reachable_absent", {"is_ancestor_of_head": False}),
        ("is_ancestor_absent", {"reachable_from_ref": False}),
        ("both_members_none", {"reachable_from_ref": None, "is_ancestor_of_head": None}),
        ("both_members_int_zero", {"reachable_from_ref": 0, "is_ancestor_of_head": 0}),
        ("both_members_strings", {"reachable_from_ref": "false", "is_ancestor_of_head": "false"}),
    ],
)
def test_an_anchor_whose_durability_cannot_be_determined_is_malformed_never_durable(
    case, degraded_anchor
):
    """CR-02's driving test. `dict.get` returns `None` for an absent key and `None is False` is
    `False`, so the shipped `is False` pair read a **missing** anchor as a **durable** one --
    silencing `CERTIFICATION_STREAM_EVIDENCE_INCOMPLETE`, the only refusal code that fires on two of
    the three real streams today (the D7-02 exposure), by *deleting* two fields rather than by
    falsifying them, which is the strictly easier mutation. 09-04-PLAN.md:109-110 wrote the
    condition with subscript access, which would have raised on absence; the implementation
    correctly refused to raise but kept `is False`, converting "raises loudly" into "reports durable
    silently". Given the never-raise contract the right resolution is a third state: an anchor whose
    durability cannot be determined is a malformed envelope, never a durable anchor."""
    from hayes_verify.portfolio_certification_gate import _certification_refusal_for_stream

    envelope = _clean_envelope("aa4", anchor=degraded_anchor)
    assert _certification_refusal_for_stream(envelope, "aa4") == CERTIFICATION_ENVELOPE_MALFORMED, (
        f"an anchor whose durability cannot be determined ({case}) must be refused as malformed, "
        f"never read as durable"
    )


def test_the_anchor_durability_branch_still_decides_both_well_formed_cases():
    """CR-02's boundary control: the new determinability guard must not swallow either well-formed
    outcome. A fully durable anchor still produces no refusal at all, and the real non-durable pair
    still produces `CERTIFICATION_STREAM_EVIDENCE_INCOMPLETE` -- without this the fix above could be
    satisfied by a guard that simply refused every anchor."""
    from hayes_verify.portfolio_certification_gate import _certification_refusal_for_stream

    assert _certification_refusal_for_stream(_clean_envelope("aa4"), "aa4") is None
    assert (
        _certification_refusal_for_stream(
            _clean_envelope("aa4", anchor=_non_durable_anchor()), "aa4"
        )
        == CERTIFICATION_STREAM_EVIDENCE_INCOMPLETE
    )


@pytest.mark.parametrize(
    ("case", "read_state"),
    [
        ("case_drifted", "blocked"),
        ("unrecognised_token", "UNKNOWN"),
        ("empty_string", ""),
        ("null", None),
        ("non_string", 42),
    ],
)
def test_a_read_state_outside_the_schema_enum_is_refused_rather_than_evaluated(case, read_state):
    """CR-01's driving test. `_REQUIRED_ENVELOPE_KEYS` required `read_state` to be *present* and
    check 3 compared it to the single literal `"BLOCKED"`; nothing constrained it to the envelope
    schema's own two-member enum. Every other value -- case drift, an unrecognised token, the empty
    string, `None`, a non-string -- fell through checks 3, 4 and 5 and was evaluated exactly as if
    the stream had been read successfully. Under this module's own stated threat model (its
    docstring calls the three envelopes "untrusted data arriving from outside this module's own
    capability boundary") an unrecognised read state is precisely the input the gate must refuse.
    The sibling module already gets this right at
    `portfolio_coverage_matrix._envelope_boundary_ok`'s read_state enum check."""
    from hayes_verify.portfolio_certification_gate import _certification_refusal_for_stream

    envelope = _clean_envelope("aa4")
    envelope["read_state"] = read_state
    assert _certification_refusal_for_stream(envelope, "aa4") == CERTIFICATION_ENVELOPE_MALFORMED, (
        f"a read_state outside the schema enum ({case}) must be refused as malformed, never "
        f"evaluated as if the stream had been read successfully"
    )


def test_both_enum_members_of_read_state_still_reach_their_own_outcome():
    """CR-01's boundary control: the new enum guard must not swallow either legitimate token.
    `RESOLVED` still reaches checks 4 and 5 (producing no refusal on an otherwise clean envelope),
    and `BLOCKED` still produces `CERTIFICATION_STREAM_UNREADABLE` at check 3 -- without this the
    fix above could be satisfied by a guard that refused every read state."""
    from hayes_verify.portfolio_certification_gate import _certification_refusal_for_stream

    resolved = _clean_envelope("aa4")
    assert resolved["read_state"] == "RESOLVED"
    assert _certification_refusal_for_stream(resolved, "aa4") is None

    blocked = _clean_envelope("aa4")
    blocked["read_state"] = "BLOCKED"
    assert _certification_refusal_for_stream(blocked, "aa4") == CERTIFICATION_STREAM_UNREADABLE


def test_the_gates_read_state_enum_matches_the_matrix_and_the_envelope_schema():
    """CR-01's duplicate-then-cross-check leg, the discipline this module's own `STREAM_IDS` /
    `MODULE_NAME_BY_STREAM` / `ENVELOPE_SCHEMA_VERSION` constants already carry: the gate cannot
    import the sibling module or read a file without breaking its import closure of exactly
    `{__future__, typing}`, so `READ_STATES` is duplicated there and pinned here against both the
    sibling module's own copy and the envelope schema's own `read_state` enum -- the single source
    of truth neither copy may drift from."""
    schema = json.loads(
        (Path(__file__).resolve().parents[1] / "schemas" / "stream_portfolio_envelope.schema.json")
        .read_text(encoding="utf-8")
    )
    schema_enum = schema["properties"]["read_state"]["enum"]

    assert list(gate_module.READ_STATES) == schema_enum
    assert gate_module.READ_STATES == portfolio_coverage_matrix.READ_STATES


def test_an_envelope_declaring_one_streams_id_and_anothers_module_is_refused(envelopes):
    """CR-03's driving test, on real data: Ruby's own envelope with **only** its `stream_id`
    rewritten to `"aa4"`, evaluated in the aa4 position. The gate's only identity binding was
    `stream_id != expected_stream_id`, so this envelope -- declaring aa4's id while carrying Ruby's
    `module` -- was accepted and evaluated as AA4, and whatever refusal (or non-refusal) it produced
    was attributed to `aa4` in the outcome object. `MODULE_NAME_BY_STREAM` was declared `Final`,
    carried a nine-line comment, was imported by this file and cross-checked against every adapter's
    own `MODULE_NAME` -- and was read by no code path in the module. A `Final`-annotated,
    test-cross-checked table that enforces nothing is exactly the shape CLAUDE.md's threat-model
    rule exists to catch: it reads like a control until someone greps for its use. The sibling
    matrix refuses this identical shape at
    `portfolio_coverage_matrix._envelope_boundary_ok`'s module binding check, using the same
    table. This is also the case `tests/test_portfolio_coverage_matrix.py` intended to write and did
    not (09-REVIEW.md WR-02)."""
    from hayes_verify.portfolio_certification_gate import _certification_refusal_for_stream

    substituted = copy.deepcopy(envelopes["ruby"])
    substituted["stream_id"] = "aa4"
    assert substituted["module"] == MODULE_NAME_BY_STREAM["ruby"], (
        "vacuous control: the fixture must still carry Ruby's own module name"
    )

    assert (
        _certification_refusal_for_stream(substituted, "aa4") == CERTIFICATION_ENVELOPE_MALFORMED
    )


@pytest.mark.parametrize(
    ("case", "module_value"),
    [
        ("another_streams_module", "stream_adapter_ruby"),
        ("unrecognised_module", "stream_adapter_synthetic"),
        ("empty_string", ""),
        ("null", None),
        ("non_string", 42),
    ],
)
def test_a_module_that_is_not_the_expected_streams_own_is_refused(case, module_value):
    """CR-03, over the synthetic envelope: every `module` value other than the one
    `MODULE_NAME_BY_STREAM` names for the stream being evaluated is refused as malformed."""
    from hayes_verify.portfolio_certification_gate import _certification_refusal_for_stream

    envelope = _clean_envelope("aa4")
    envelope["module"] = module_value
    assert _certification_refusal_for_stream(envelope, "aa4") == CERTIFICATION_ENVELOPE_MALFORMED, (
        f"a module that is not aa4's own ({case}) must be refused as malformed, never evaluated "
        f"as if it were aa4's"
    )


def test_an_envelope_missing_the_module_field_entirely_is_refused():
    """CR-03's absence leg: `module` joins `_REQUIRED_ENVELOPE_KEYS`, so a wholly absent field is
    refused by the presence check rather than compared as `None`."""
    from hayes_verify.portfolio_certification_gate import _certification_refusal_for_stream

    envelope = _clean_envelope("aa4")
    del envelope["module"]
    assert _certification_refusal_for_stream(envelope, "aa4") == CERTIFICATION_ENVELOPE_MALFORMED


def test_each_streams_own_module_name_still_passes_the_binding_check(envelopes):
    """CR-03's boundary control, on real data: all three real envelopes carry the module name
    `MODULE_NAME_BY_STREAM` maps their stream to, so none of them is refused *because of* the new
    binding check -- without this the fix above could be satisfied by a check that refused every
    envelope. Asserts the measured triple by `==`, then asserts each real envelope's refusal (which
    the D9-09 ruling says every stream still produces today) is not the malformed code."""
    from hayes_verify.portfolio_certification_gate import _certification_refusal_for_stream

    measured = {stream_id: envelopes[stream_id]["module"] for stream_id in STREAM_IDS}
    assert measured == MODULE_NAME_BY_STREAM, measured

    for stream_id in STREAM_IDS:
        code = _certification_refusal_for_stream(envelopes[stream_id], stream_id)
        assert code != CERTIFICATION_ENVELOPE_MALFORMED, (
            f"{stream_id}'s real envelope must not be refused as malformed by the binding check"
        )


def test_no_certification_refusal_rests_on_another_streams_authority(envelopes):
    """The D8-10 predicate consumed at the test tier, not reimplemented -- the gate module itself
    stays pure and imports nothing (plan 09-02's A3 decision). For each refusal in the outcome over
    the three real envelopes, constructs a `Claim` whose `declared_authority_stream` is that
    refusal's own `stream_id` and whose `sourced_envelope` is that same stream's envelope, calls
    `stream_identity_authority.evaluate_claim`, and asserts `verdict.upheld` is true and
    `verdict.derived_authority_stream` equals the refusal's `stream_id`. Then constructs one
    deliberately substituted claim -- a refusal attributed to one stream but sourced from another
    stream's envelope -- and asserts `evaluate_claim` refuses it, so the check is proven able to
    fire rather than assumed."""
    from hayes_verify.stream_identity_authority import (
        CLAIM_DECLARED_AUTHORITY_DIVERGES_FROM_DERIVED,
        CLAIM_RESTS_ON_ANOTHER_STREAMS_ASSERTION,
        Claim,
        evaluate_claim,
    )

    result = evaluate_portfolio_certification(
        envelopes["aa4"], envelopes["ruby"], envelopes["cpp3"]
    )
    assert result["refusals"], "the real portfolio must refuse -- vacuous control otherwise"

    for refusal in result["refusals"]:
        stream_id = refusal["stream_id"]
        claim = Claim(
            assertion_key="synthetic_test_09_05_own_authority_claim",
            assertion_value=None,
            declared_authority_stream=stream_id,
            sourced_envelope=envelopes[stream_id],
        )
        verdict = evaluate_claim(claim)
        assert verdict.upheld is True, (
            f"a refusal's own {stream_id!r} authority claim, sourced from that same stream's own "
            f"envelope, must be upheld: {verdict}"
        )
        assert verdict.derived_authority_stream == stream_id

    # The deliberately substituted claim: attributed to "aa4" but sourced from Ruby's own envelope.
    substituted_claim = Claim(
        assertion_key="synthetic_test_09_05_substituted_authority_claim",
        assertion_value=None,
        declared_authority_stream="aa4",
        sourced_envelope=envelopes["ruby"],
    )
    substituted_verdict = evaluate_claim(substituted_claim)
    assert substituted_verdict.upheld is False
    assert substituted_verdict.reason in (
        CLAIM_DECLARED_AUTHORITY_DIVERGES_FROM_DERIVED,
        CLAIM_RESTS_ON_ANOTHER_STREAMS_ASSERTION,
    ), (
        f"a claim attributing aa4's authority to Ruby's own envelope must be refused with one of "
        f"the two substitution codes, got {substituted_verdict.reason!r}"
    )
