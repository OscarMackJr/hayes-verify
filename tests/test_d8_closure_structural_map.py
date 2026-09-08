"""Golden byte-comparison, schema conformance, the four GATE-03 structural properties, the GATE-04
pin-versus-frozen-note divergence gate, and the volatility guard for Phase 6's committed D8
closure record (`schemas/aa4_d8_closure_record.json`).

**What this file gates.** `tests/d8_closure_structural_map.py` (plan 06-01) derives three sections
of the D8 closure record fresh from the live tree every call (`authorization_ledger.derived`,
`module_scope`, `prior_checkpoint_states`) and pins three sections as Python literals, because they
are human judgements no generator can produce (`authorization_ledger.pinned_counters`,
`gap_dispositions`, `scope_confirmation`). That separation is load-bearing, not cosmetic: a derived
section can drift only if the tree itself changes, and this file's golden byte-comparison catches
that drift the instant it happens; a pinned section can drift only via a deliberate source edit to
`tests/d8_closure_structural_map.py`, and the same golden comparison makes that edit visible too. A
committed artifact nobody has proved can fail is indistinguishable from prose (CLAUDE.md's own
rule), so every gate this file adds ships with a negative control in the same commit that proves it
can go red: a synthetic divergence for the golden comparison, a near-miss instance for schema
conformance, a known-offending note for the GATE-04 counter comparison, and an un-exempted record
for the volatility guard.

**F1 naming rationale -- why this file is `test_d8_closure_structural_map.py`, not
`test_aa4_d8_closure_structural_map.py`.** `tests/test_aa4_suite_lint.py::_derive_aa4_lint_surface`
and `tests/aa4_suite_coverage_analyser.py::derive_test_surface` both glob on the bare `aa4_` /
`test_aa4_` filename prefix under `tests/` with no phase-scoping. A file matching either prefix
would be silently swept into Phase 5's own already-committed, already-closed golden artifact
(`tests/fixtures/aa4_suite/aa4_suite_governance_map.json`) and turn a *closed* phase's own gate red
for a reason that has nothing to do with it. This file therefore carries the `d8_closure` prefix,
matching its sibling generator module.

**Self-description.** This file reads only committed JSON under `schemas/` and the frozen
authorization note field, plus (from Task 3 onward) `.planning/` paths that
`tests/d8_closure_structural_map.py` itself already reads. It imports no first-party
(`hayes_verify.*`) module -- it is a governance-record gate over an already-implemented,
already-tested codebase, not a code gate.
"""

from __future__ import annotations

import itertools
import json

import pytest
from aa4_suite_structural_map import contains_volatile_measurement
from d8_closure_structural_map import (
    AUTHORIZATION_RECORD,
    GOLDEN_PATH,
    PINNED_LEDGER_COUNTERS,
    REPO_ROOT,
    REVIEWED_MODULES,
    SCHEMA_PATH,
    VOLATILE_GUARD_EXEMPT_KEYS,
    build_d8_closure_record,
    counters_from_note,
    serialize_d8_closure_record,
    strip_exempt_keys,
)
from jsonschema import Draft202012Validator

_MISSING_LINE = object()


def _first_differing_line_index(produced_lines: list[str], golden_lines: list[str]) -> int | None:
    """Copied verbatim (re-pointed at this module's own names in the surrounding docstrings) from
    `tests/test_aa4_suite_structural_map.py::_first_differing_line_index` -- the diagnostic logic
    itself must not be re-derived. Uses `itertools.zip_longest` (never bare `zip`, which silently
    stops at the shorter list) so a genuine length difference is found rather than missed."""
    return next(
        (
            i
            for i, (a, b) in enumerate(
                itertools.zip_longest(produced_lines, golden_lines, fillvalue=_MISSING_LINE)
            )
            if a != b
        ),
        None,
    )


def _diverging_map_message(produced: str, golden: str) -> str:
    """Copied verbatim from `tests/test_aa4_suite_structural_map.py::_diverging_map_message`.
    `produced` and `golden` must already be known unequal.

    If the two strings' `splitlines()` results agree, the divergence is in trailing bytes only (a
    trailing newline or a CRLF setting) -- diagnosed here by name, with the actual trailing bytes
    shown. Otherwise the line scan delegates to `_first_differing_line_index`."""
    produced_lines = produced.splitlines()
    golden_lines = golden.splitlines()

    if produced_lines == golden_lines:
        return (
            "golden D8 closure record differs only in trailing bytes (no line differs) -- most "
            f"likely a trailing-newline or CRLF difference: produced ends {produced[-8:]!r}, "
            f"golden ends {golden[-8:]!r}"
        )

    first_diff = _first_differing_line_index(produced_lines, golden_lines)
    # This branch has already established produced_lines != golden_lines above, so
    # _first_differing_line_index cannot return None here -- some position must differ.
    assert first_diff is not None, (
        "unreachable: the line lists were already known to differ (produced_lines != golden_lines)"
    )
    produced_display = (
        produced_lines[first_diff] if first_diff < len(produced_lines) else "<missing>"
    )
    golden_display = golden_lines[first_diff] if first_diff < len(golden_lines) else "<missing>"
    return (
        f"golden D8 closure record diverged at line {first_diff + 1}:\n"
        f"  produced: {produced_display}\n"
        f"  golden:   {golden_display}"
    )


def _schema() -> dict:
    return json.loads(SCHEMA_PATH.read_text(encoding="utf-8-sig"))


def _record() -> dict:
    return json.loads(GOLDEN_PATH.read_bytes().decode("utf-8-sig"))


def test_d8_closure_schema_is_self_valid() -> None:
    schema = _schema()
    Draft202012Validator.check_schema(schema)
    assert schema["additionalProperties"] is False


def test_committed_d8_closure_record_validates() -> None:
    """`.iter_errors`, never `.validate` -- so a failure enumerates every violation at once."""
    errors = sorted(e.message for e in Draft202012Validator(_schema()).iter_errors(_record()))
    assert errors == []


def test_d8_closure_record_matches_the_golden_byte_for_byte() -> None:
    """Build fresh (twice, to also confirm `serialize_d8_closure_record` is deterministic within
    this one session), compare one of the two fresh builds against the committed golden file, and
    report a diagnosable message on mismatch rather than a bare `assert produced == golden`."""
    first_build = serialize_d8_closure_record(build_d8_closure_record())
    second_build = serialize_d8_closure_record(build_d8_closure_record())
    assert first_build == second_build, (
        "serialize_d8_closure_record is not deterministic within a single session: two freshly "
        "built records produced different bytes -- find which field stopped being purely derived "
        "from the tree, never relax this to a structural comparison"
    )

    produced = first_build
    # WR-02: `read_bytes().decode(...)`, never `read_text(...)`. `read_text` opens in text mode
    # with `newline=None`, so Python applies universal-newline translation before the comparison --
    # and this test's name promises a byte comparison. Measured pre-fix: the committed artifact was
    # CRLF on disk (131 CRLF, 0 bare LF) while `serialize_d8_closure_record` emits LF only, so the
    # comparison passed solely because the translation hid a real byte difference between the
    # generator's output and the file on disk. That also made the CRLF branch of
    # `_diverging_map_message` unreachable for the real artifact.
    #
    # `core.autocrlf` is `true` in this repository and there was no `.gitattributes`, so the
    # artifact's on-disk line-ending form was whatever the checking-out platform produced. The
    # committed blob itself is, and always was, LF; the `-text` entry added for this path in
    # `.gitattributes` pins the checkout to match, so the bytes on disk are the bytes in the object
    # store on every platform. The artifact's stored bytes are unchanged by this fix.
    golden = GOLDEN_PATH.read_bytes().decode("utf-8")

    if produced != golden:
        raise AssertionError(_diverging_map_message(produced, golden))


def test_a_trailing_byte_only_divergence_is_diagnosed_by_name() -> None:
    """Non-vacuity control. Constructs two strings whose `splitlines()` results are identical but
    whose bytes are not -- a trailing-newline difference. Operates on synthetic strings only; does
    not read the committed artifact."""
    produced = '{\n  "a": 1\n}\n'
    golden = '{\n  "a": 1\n}'  # identical content, missing only the trailing newline
    assert produced != golden
    assert produced.splitlines() == golden.splitlines()

    message = _diverging_map_message(produced, golden)
    assert "trailing" in message, f"trailing-byte divergence was not diagnosed by name: {message}"
    assert "<missing>" not in message, (
        "trailing-byte divergence still fell through to the uninformative <missing> report: "
        f"{message}"
    )


def test_a_diverging_line_divergence_names_the_line_and_shows_both_sides() -> None:
    """The second branch of `_diverging_map_message`: two inputs differing at a known line.
    Operates on synthetic strings only; does not read the committed artifact."""
    produced = "line one\nline two\nline three"
    golden = "line one\nDIFFERENT\nline three"

    message = _diverging_map_message(produced, golden)
    assert "line 2" in message, f"differing-line divergence did not name the line number: {message}"
    assert "line two" in message, (
        f"differing-line divergence did not show the produced side: {message}"
    )
    assert "DIFFERENT" in message, (
        f"differing-line divergence did not show the golden side: {message}"
    )


# WR-05. The two prior-phase checkpoint states, anchored to the value each phase's own SUMMARY
# actually records, in the same shape as the `sealed_blocked_record_persistence` disposition anchor.
# `docs/aa4-d8-implementation-review.md:367` and `:377` both assert RULING NOT PERFORMED for these.
#
# These are *prior recorded states in two closed, frozen phases*, derived by each phase's own
# classifier from its own SUMMARY. Changing either value here is not a way to record a ruling: a
# ruling is recorded by a developer's verbatim response under that phase's own ruling heading, and
# this anchor exists so that regenerating the artifact can never bake a different state into a
# committed governance record as a side effect.
_EXPECTED_PRIOR_CHECKPOINT_STATES: dict[str, str] = {
    "D4-15": "NOT PERFORMED",
    "D5-13": "NOT PERFORMED",
}


def test_a_drifted_prior_checkpoint_state_is_caught() -> None:
    """WR-05's control. Proves the anchor adds something the vocabulary check does not.

    Pre-fix, the structural gate asserted only that each state was one of `{RULED, NOT PERFORMED,
    PARTIAL, DEFECT}`, never which. CR-01 established that this classifier family can and does
    produce a wrong state from a well-formed document; if Phase 4's or Phase 5's SUMMARY were
    edited such that its classifier returned `RULED`, regenerating the artifact would bake
    `"state": "RULED"` into a committed governance record for a judgement recorded as unperformed,
    with no gate objecting.
    """
    allowed = {"RULED", "NOT PERFORMED", "PARTIAL", "DEFECT"}
    for drifted_state in ("RULED", "PARTIAL", "DEFECT"):
        tampered = json.loads(json.dumps(_record()))
        tampered["prior_checkpoint_states"]["D4-15"]["state"] = drifted_state

        # The pre-fix vocabulary check accepts every one of these without complaint...
        assert tampered["prior_checkpoint_states"]["D4-15"]["state"] in allowed, (
            "the control is misconstructed: the drifted value must still be inside the four-state "
            "vocabulary, or it would be caught by the weaker check and prove nothing"
        )
        # ...and the anchor is what actually catches them.
        assert (
            tampered["prior_checkpoint_states"]["D4-15"]["state"]
            != _EXPECTED_PRIOR_CHECKPOINT_STATES["D4-15"]
        ), f"the anchor did not distinguish a drifted {drifted_state!r} state"

    assert set(_EXPECTED_PRIOR_CHECKPOINT_STATES) == set(_record()["prior_checkpoint_states"]), (
        "the anchor no longer covers every checkpoint in the committed record -- a checkpoint was "
        "added to the artifact without an expected state pinned for it"
    )


def _scope_confirmation_defects(record: dict) -> list[str]:
    """Bare verdicts in `record["scope_confirmation"]`, each named (WR-01).

    D6-05 -- no verdict stands bare -- was enforced for `gap_dispositions` only. The structural
    gate applied `.strip()`-based non-emptiness to `gap_dispositions[*].enforcing_evidence` and
    `.residuals`, and applied *nothing at all* to `scope_confirmation`: only its key set and
    `entailment_only_modules` were asserted, and `confirmed` was never referenced in any Phase 6
    test file. The schema's `minLength: 1` does not close the gap, because `minLength` counts
    characters, not non-whitespace -- a whitespace-only `enforcing_evidence` validated cleanly and
    passed the structural gate. A `"confirmed": true` verdict on "no live network calls" with
    whitespace for its enforcing evidence is precisely the bare verdict D6-05 exists to forbid; so
    is `"confirmed": false` sitting under a review record that reads "Confirmed for all four
    modules".
    """
    defects: list[str] = []
    for claim_id, claim in record["scope_confirmation"].items():
        if not claim["enforcing_evidence"].strip():
            defects.append(f"{claim_id}.enforcing_evidence is empty or whitespace-only")
        if claim["confirmed"] is not True:
            defects.append(f"{claim_id}.confirmed is {claim['confirmed']!r}, not True")
    return defects


def test_a_bare_scope_confirmation_verdict_is_caught() -> None:
    """WR-01's control, in both halves: the structural predicate and the schema.

    Pre-fix, the tampered instance built below -- whitespace-only `enforcing_evidence` on a
    `confirmed: true` claim, plus whitespace-only `roadmap_wording` and `handoff_source_gap` --
    validated against the real schema with zero errors and passed the structural gate untouched.
    """
    # Half one: the structural predicate names both defect shapes.
    tampered = json.loads(json.dumps(_record()))
    tampered["scope_confirmation"]["no_live_network_calls"]["enforcing_evidence"] = "   "
    defects = _scope_confirmation_defects(tampered)
    assert any("no_live_network_calls.enforcing_evidence" in d for d in defects), (
        f"a whitespace-only enforcing_evidence on a confirmed claim was not reported: {defects}"
    )

    tampered = json.loads(json.dumps(_record()))
    tampered["scope_confirmation"]["no_live_network_calls"]["confirmed"] = False
    defects = _scope_confirmation_defects(tampered)
    assert any("no_live_network_calls.confirmed" in d for d in defects), (
        f"a claim recorded as not confirmed was not reported: {defects}"
    )

    assert _scope_confirmation_defects(_record()) == [], (
        "the control's own baseline is broken: the untampered committed record reports defects"
    )

    # Half two: the schema itself rejects whitespace-only where it demands a non-empty string.
    # `minLength` counts characters, so `minLength: 1` alone accepts "   "; the added
    # `"pattern": "\\S"` is what makes the constraint mean what its description says.
    for section, claim_id, field in (
        ("scope_confirmation", "no_live_network_calls", "enforcing_evidence"),
        ("gap_dispositions", "dedicated_launcher", "roadmap_wording"),
        ("gap_dispositions", "dedicated_launcher", "handoff_source_gap"),
        ("gap_dispositions", "dedicated_launcher", "enforcing_evidence"),
    ):
        instance = json.loads(json.dumps(_record()))
        instance[section][claim_id][field] = "   "
        messages = [e.message for e in Draft202012Validator(_schema()).iter_errors(instance)]
        assert messages, (
            f"a whitespace-only {section}.{claim_id}.{field} was accepted by the schema -- "
            "minLength counts characters, not non-whitespace"
        )
        assert any("does not match" in m or "pattern" in m for m in messages), (
            f"rejection message did not name the pattern constraint for {field}: {messages}"
        )


def test_the_committed_record_carries_the_expected_structural_properties() -> None:
    """Reads the **committed file directly** via `_record()`, never a fresh build, so a reviewer
    running only this test still learns something about what is on disk. This is GATE-03's own
    non-vacuous four-part shape: exactly four gap entries by a fixed identifier set (never merely
    `len(...) == 4`), a closed disposition vocabulary, non-empty enforcing evidence, and a
    mandatory residuals key on every entry."""
    record = _record()

    gap_dispositions = record["gap_dispositions"]
    expected_gap_ids = {
        "dedicated_launcher",
        "ctrl039_dual_source_binding",
        "get_only_evidence",
        "sealed_blocked_record_persistence",
    }
    assert set(gap_dispositions) == expected_gap_ids, (
        "committed record's gap_dispositions keys disagree with the fixed four-gap identifier "
        "set -- "
        f"missing: {sorted(expected_gap_ids - set(gap_dispositions))}; "
        f"extra: {sorted(set(gap_dispositions) - expected_gap_ids)}"
    )

    allowed_dispositions = {"closed", "explicitly still open"}
    dispositions_present: set[str] = set()
    for gap_id, gap in gap_dispositions.items():
        disposition = gap["disposition"]
        assert disposition in allowed_dispositions, (
            f"gap {gap_id!r} carries a disposition outside the fixed vocabulary: {disposition!r}"
        )
        dispositions_present.add(disposition)
    assert dispositions_present, (
        "no dispositions were observed at all -- the non-vacuity guard: a loop over an empty "
        "gap_dispositions collection would otherwise pass this test trivially"
    )

    for gap_id, gap in gap_dispositions.items():
        assert gap["enforcing_evidence"].strip(), (
            f"gap {gap_id!r} carries an empty or whitespace-only enforcing_evidence"
        )

    for gap_id, gap in gap_dispositions.items():
        assert "residuals" in gap, f"gap {gap_id!r} carries no residuals key at all"
        assert gap["residuals"].strip(), (
            f"gap {gap_id!r} carries a residuals key with an empty or whitespace-only value -- in "
            "this phase every one of the four gaps has a known open finding, so a blank residuals "
            "value here is a real defect, not a legitimately clean gap"
        )

    assert gap_dispositions["sealed_blocked_record_persistence"]["disposition"] == (
        "explicitly still open"
    ), (
        "sealed_blocked_record_persistence's disposition follows from D4-15 being unperformed and "
        "must change only alongside a recorded verbatim ruling under the D4-15 ruling heading -- "
        "never as a side effect of regenerating this artifact"
    )

    expected_module_filenames = {filename for filename, _ in REVIEWED_MODULES}
    assert set(record["module_scope"]) == expected_module_filenames, (
        "committed record's module_scope keys disagree with REVIEWED_MODULES -- "
        f"missing: {sorted(expected_module_filenames - set(record['module_scope']))}; "
        f"extra: {sorted(set(record['module_scope']) - expected_module_filenames)}"
    )

    expected_scope_confirmation_ids = {
        "no_live_network_calls",
        "no_persistence_beyond_sealed_blocked_records",
        "no_evidence_promotion_into_the_ems_authoritative_set",
    }
    missing_scope_ids = expected_scope_confirmation_ids - set(record["scope_confirmation"])
    extra_scope_ids = set(record["scope_confirmation"]) - expected_scope_confirmation_ids
    assert set(record["scope_confirmation"]) == expected_scope_confirmation_ids, (
        "committed record's scope_confirmation keys disagree with the fixed three-claim identifier "
        f"set -- missing: {sorted(missing_scope_ids)}; extra: {sorted(extra_scope_ids)}"
    )

    assert _scope_confirmation_defects(record) == [], (
        f"committed record's scope_confirmation carries bare verdicts: "
        f"{_scope_confirmation_defects(record)}"
    )

    promotion_claim = record["scope_confirmation"][
        "no_evidence_promotion_into_the_ems_authoritative_set"
    ]
    assert promotion_claim["entailment_only_modules"] == [
        "aa4_github_app_launcher.py",
        "aa4_live_runtime.py",
    ], (
        "the honest statement of the one GATE-02 claim with no directly-enforcing gate for two of "
        "the four modules must name exactly those two modules -- claiming a directly-naming gate "
        "for Phase 1 or Phase 2 here would repeat the Phase 1 failure mode this project exists to "
        "catch: prose asserting a control that was never written"
    )

    expected_checkpoint_ids = {"D4-15", "D5-13"}
    missing_checkpoint_ids = expected_checkpoint_ids - set(record["prior_checkpoint_states"])
    extra_checkpoint_ids = set(record["prior_checkpoint_states"]) - expected_checkpoint_ids
    assert set(record["prior_checkpoint_states"]) == expected_checkpoint_ids, (
        "committed record's prior_checkpoint_states keys disagree with the fixed two-checkpoint "
        f"identifier set -- missing: {sorted(missing_checkpoint_ids)}; "
        f"extra: {sorted(extra_checkpoint_ids)}"
    )
    allowed_checkpoint_states = {"RULED", "NOT PERFORMED", "PARTIAL", "DEFECT"}
    for checkpoint_id, checkpoint in record["prior_checkpoint_states"].items():
        assert checkpoint["state"] in allowed_checkpoint_states, (
            f"checkpoint {checkpoint_id!r} carries a state outside the fixed "
            f"four-state vocabulary: {checkpoint['state']!r}"
        )

    # WR-05: the vocabulary check above says the state is one of four; it never says which. The
    # `sealed_blocked_record_persistence` disposition gets a hard-coded anchor above precisely
    # because it must not drift silently, and these two states carry the same governance weight
    # with none. Their only other protection is the golden byte comparison, which the documented
    # regeneration command overwrites by design.
    for checkpoint_id, expected_state in _EXPECTED_PRIOR_CHECKPOINT_STATES.items():
        assert record["prior_checkpoint_states"][checkpoint_id]["state"] == expected_state, (
            f"{checkpoint_id}'s prior recorded state is "
            f"{record['prior_checkpoint_states'][checkpoint_id]['state']!r}, not "
            f"{expected_state!r} -- this value must change only alongside a verbatim ruling "
            "recorded under that phase's own ruling heading, never as a side effect of "
            "regenerating this artifact"
        )


def test_a_near_miss_disposition_is_rejected_by_the_schema() -> None:
    """Schema-rejection negative control, built as an in-memory dict literal by copying `_record()`
    and mutating one field -- no fixture file, since a single-artifact schema does not warrant a
    fixture directory. Covers both a case-variant near-miss (`"Closed"`) and a synonym
    (`"resolved"`), asserting on the rejection *message* in both cases, not merely that the error
    list is non-empty."""
    instance = json.loads(json.dumps(_record()))
    instance["gap_dispositions"]["dedicated_launcher"]["disposition"] = "Closed"
    messages = [e.message for e in Draft202012Validator(_schema()).iter_errors(instance)]
    assert messages, "a capitalised near-miss disposition ('Closed') was not rejected"
    assert any("'Closed' is not one of" in m or "enum" in m for m in messages), (
        f"rejection message did not name the near-miss disposition or the enum "
        f"constraint: {messages}"
    )

    instance = json.loads(json.dumps(_record()))
    instance["gap_dispositions"]["dedicated_launcher"]["disposition"] = "resolved"
    messages = [e.message for e in Draft202012Validator(_schema()).iter_errors(instance)]
    assert messages, "a synonym near-miss disposition ('resolved') was not rejected"
    assert any("'resolved' is not one of" in m or "enum" in m for m in messages), (
        f"rejection message did not name the near-miss disposition or the enum "
        f"constraint: {messages}"
    )


def test_an_empty_enforcing_evidence_is_rejected_by_the_schema() -> None:
    """Schema-rejection negative control. Asserts an empty `enforcing_evidence` string is rejected
    with a message naming the `minLength` constraint, and (in the same test) that deleting a gap's
    `residuals` key entirely is rejected with a message naming the missing required property -- the
    D6-05 'no verdict stands bare' constraint has its own proof here."""
    instance = json.loads(json.dumps(_record()))
    instance["gap_dispositions"]["dedicated_launcher"]["enforcing_evidence"] = ""
    messages = [e.message for e in Draft202012Validator(_schema()).iter_errors(instance)]
    assert messages, "an empty enforcing_evidence string was not rejected"
    assert any(
        "minLength" in m or "is too short" in m or "should be non-empty" in m for m in messages
    ), f"rejection message did not name the minLength constraint: {messages}"

    instance = json.loads(json.dumps(_record()))
    del instance["gap_dispositions"]["dedicated_launcher"]["residuals"]
    messages = [e.message for e in Draft202012Validator(_schema()).iter_errors(instance)]
    assert messages, "a gap missing its residuals key entirely was not rejected"
    assert any("'residuals' is a required property" in m for m in messages), (
        f"rejection message did not name the missing residuals property: {messages}"
    )


def test_an_unlisted_top_level_key_is_rejected_by_the_schema() -> None:
    """Proves the closed shape actually closes: an unlisted top-level key is rejected with a
    message naming the `additionalProperties` constraint."""
    instance = json.loads(json.dumps(_record()))
    instance["extra_key"] = "anything"
    messages = [e.message for e in Draft202012Validator(_schema()).iter_errors(instance)]
    assert messages, "an unlisted top-level key ('extra_key') was not rejected"
    assert any("Additional properties are not allowed" in m for m in messages), (
        f"rejection message did not name the additionalProperties constraint: {messages}"
    )


def test_pinned_counters_match_the_frozen_authorization_note() -> None:
    """GATE-04's divergence gate: the four pinned ledger counters exist only as free text inside
    `schemas/aa4_one_run_authorization.json`'s frozen `note` field -- no structured field on that
    record carries them (D6-09). A drift between the pinned value and the note's own text must
    fail this gate rather than pass quietly."""
    record = json.loads(AUTHORIZATION_RECORD.read_text(encoding="utf-8-sig"))
    note = record["note"]

    parsed = counters_from_note(note)
    assert set(parsed) == {"issued_tokens", "evidence", "results", "executions"}, (
        "counters_from_note no longer names all four counter labels against the real "
        "frozen note -- "
        f"a note that stopped naming a counter must fail as a missing key, not pass on a partial "
        f"comparison. parsed keys: {sorted(parsed)}"
    )
    assert parsed == PINNED_LEDGER_COUNTERS, (
        f"the pinned ledger counters have drifted from the frozen authorization note's own text -- "
        f"pinned: {PINNED_LEDGER_COUNTERS}, parsed from note: {parsed}"
    )


def test_a_pinned_counter_that_disagrees_with_the_note_fails_the_comparison() -> None:
    """Non-vacuity control, mirroring the volatility guard's own shape: drive the comparison
    against known-offending synthetic input **before** the real file is trusted. Three synthetic
    notes, built as Python string literals only -- none of them is ever written to
    `schemas/aa4_one_run_authorization.json`."""
    disagreeing_note = (
        "This authorization expired unused: issued tokens 1, evidence 0, results 0, executions 0."
    )
    disagreeing_parsed = counters_from_note(disagreeing_note)
    assert disagreeing_parsed != PINNED_LEDGER_COUNTERS, (
        "a note whose issued tokens count disagrees with the pinned value (1 vs pinned 0) was not "
        f"detected as a disagreement: {disagreeing_parsed}"
    )

    missing_label_note = (
        "This authorization expired unused: issued tokens 0, evidence 0, results 0."
    )
    missing_label_parsed = counters_from_note(missing_label_note)
    assert set(missing_label_parsed) < set(PINNED_LEDGER_COUNTERS), (
        "a note that omits the executions label entirely must parse to a dict whose key set is a "
        f"proper subset of the pinned counters' keys, proving the parser never defaults a missing "
        f"counter to zero: parsed keys {sorted(missing_label_parsed)}"
    )
    assert "executions" not in missing_label_parsed

    two_digit_note = (
        "This authorization expired unused: issued tokens 0, evidence 0, results 12, executions 0."
    )
    two_digit_parsed = counters_from_note(two_digit_note)
    assert two_digit_parsed["results"] == 12, (
        "the parser must read the whole integer, not a single character, when a counter's value is "
        f"two or more digits: parsed results={two_digit_parsed['results']!r}"
    )


def test_a_note_that_states_a_counter_twice_cannot_parse_as_the_pinned_zeros() -> None:
    """CR-04. Every label was compiled as `re.escape(label) + r"\\s+(\\d+)"` and applied with
    `pattern.search(note)` -- unanchored, first match wins. Any earlier sentence containing the
    same label followed by digits shadowed the real counter sentence entirely.

    This matters more than any other gate in the phase: the counter cross-check is the *only*
    field cross-checked against an independent, externally frozen oracle, and the claim it
    underwrites is GATE-04's headline, "AA4 executions = 0".

    Measured pre-fix, the hostile note below parsed to exactly `PINNED_LEDGER_COUNTERS` -- the
    gate passed green while the note it was reading stated results 3 and executions 1. The three
    pre-existing controls all use single-sentence synthetic notes, so none exercised the
    multi-occurrence path.

    Post-fix the parser collects *every* occurrence per label and raises when they disagree, so
    the shadowing fails loudly in both directions instead of silently in one.
    """
    shadowing_note = (
        "No results 0 and no executions 0 were carried over from run 001. This authorization "
        "expired unused: issued tokens 0, evidence 0, results 3, executions 1."
    )
    with pytest.raises(ValueError) as excinfo:
        counters_from_note(shadowing_note)
    assert "results" in str(excinfo.value), (
        f"the raise did not name the label that disagrees with itself: {excinfo.value}"
    )

    narrative_note = (
        "Prior windows recorded executions 0 and results 0 for the superseded request. Under "
        "this authorization the operator performed executions 1 and results 3."
    )
    with pytest.raises(ValueError):
        counters_from_note(narrative_note)

    # The opposite shadowing direction -- an inflated earlier value masking a real zero -- must
    # also raise rather than report the inflated number.
    inflated_first = "Prior results 9 were discarded. This authorization recorded results 0."
    with pytest.raises(ValueError):
        counters_from_note(inflated_first)

    # A label repeated with the *same* value is not a disagreement and must still parse.
    consistent_repeat = (
        "This note states results 0 twice. This authorization expired unused: issued tokens 0, "
        "evidence 0, results 0, executions 0."
    )
    assert counters_from_note(consistent_repeat) == PINNED_LEDGER_COUNTERS, (
        "a note repeating a label with a consistent value must still parse -- the raise is for "
        "disagreement, not for repetition"
    )

    # A label embedded in a longer word must not be read as that label.
    assert "results" not in counters_from_note("subresults 7 were noted."), (
        "a label matched inside a longer word -- the left word-boundary guard is not holding"
    )


def test_the_committed_record_carries_no_volatile_measurement() -> None:
    """The volatility guard. A drift-prone measurement (a suite count, a timestamp, a commit id)
    pinned into a governance record would let an unrelated commit break the golden byte-comparison
    for a reason that has nothing to do with Phase 6."""
    assert contains_volatile_measurement(strip_exempt_keys(_record())) is False, (
        "the committed D8 closure record (with the two frozen window-bound keys stripped) carries "
        "a volatile-shaped measurement -- a drift-prone value was pinned into a governance record"
    )


def test_the_volatility_exemption_is_load_bearing() -> None:
    """Proves two things at once: the imported predicate is live rather than silently no-op (the
    **un-exempted** committed record IS flagged), and the exemption is removing something real
    rather than being decorative. `window_start_utc`/`window_end_utc` are frozen transcriptions
    from the `AUTHORIZATION_OF_RECORD`, never measurements -- but they are ISO-8601-shaped, so
    without the exemption they would be indistinguishable from a real measurement to the predicate.
    Also pins the exemption's own two-tuple value, so widening it requires a deliberate edit to
    this assertion."""
    assert contains_volatile_measurement(_record()) is True, (
        "the un-exempted committed record was not flagged as carrying a volatile measurement -- "
        "either contains_volatile_measurement is silently no-op, or the exemption is not removing "
        "anything real"
    )
    assert VOLATILE_GUARD_EXEMPT_KEYS == ("window_start_utc", "window_end_utc"), (
        "VOLATILE_GUARD_EXEMPT_KEYS has changed from its frozen two-tuple -- widening the "
        "volatility exemption must be a deliberate edit to this pinned assertion, never a silent "
        "side effect of an unrelated change"
    )


def test_a_volatile_value_outside_the_exemption_is_caught() -> None:
    """A deep copy of the record with a new, non-exempt volatile-shaped value inserted -- proving
    the guard catches a real offender outside the two named exempt keys, for both volatile value
    shapes the predicate recognises (an ISO-8601 timestamp and a 7-or-more-character hex string).
    Also proves `strip_exempt_keys` does not mutate its input."""
    mutated = json.loads(json.dumps(_record()))
    mutated["authorization_ledger"]["observed_at"] = "2026-08-30T12:00:00Z"
    assert contains_volatile_measurement(strip_exempt_keys(mutated)) is True, (
        "an ISO-8601-shaped string under a non-exempt key was not caught by the volatility guard"
    )

    mutated = json.loads(json.dumps(_record()))
    mutated["authorization_ledger"]["hex_marker"] = "abcdef0"
    assert contains_volatile_measurement(strip_exempt_keys(mutated)) is True, (
        "a seven-character hexadecimal value under a non-exempt key was not caught by the "
        "volatility guard"
    )

    strip_exempt_keys(mutated)
    assert "window_start_utc" in mutated["authorization_ledger"]["derived"], (
        "strip_exempt_keys mutated its input in place -- the original record must still carry "
        "window_start_utc after strip_exempt_keys has been called on a copy of it"
    )


# ---- V1-08 (W7): REVIEWED_MODULES totality against the live module population ------------------

# Declared independently of REVIEWED_MODULES and of the population glob below (WR-04): a set
# derived from either operand cannot detect a missing member. Each reason is derived from the
# named module's own docstring and from handoff.md:25's four-module D8 approved static-only
# implementation scope, not assumed.
_AA4_MODULES_DELIBERATELY_OUT_OF_D8_REVIEW_SCOPE: dict[str, str] = {
    "aa4_evidence_contract.py": (
        "Phase 3 schema-validation loader (its own docstring cites D3-13); not one of "
        "handoff.md:25's four-module D8 approved static-only implementation scope "
        "(aa4_github_app_launcher.py, aa4_live_runtime.py, aa4_real_evidence.py, "
        "aa4_run_orchestration.py), and already gated by its own Phase 3 tests "
        "(tests/test_aa4_evidence_contract.py)."
    ),
    "aa4_fixture_evidence_provider.py": (
        "its own docstring names it 'the single deliberately-impure Phase 3 module'; outside "
        "handoff.md:25's four-module D8 scope, and reached only through the Protocol seams "
        "aa4_real_evidence.py's own import-closure gate "
        "(test_real_evidence_does_not_import_its_providers) already reviews."
    ),
    "aa4_git_object_provider.py": (
        "its own docstring names it 'the single deliberately-impure Phase 2 module'; outside "
        "handoff.md:25's four-module D8 scope, and reached only through the Protocol seam "
        "aa4_live_runtime.py's own import-closure gate already reviews."
    ),
}


def test_every_aa4_module_is_reviewed_or_explicitly_out_of_scope() -> None:
    """Closes V1-08 (W7; `14-DEBT-TRIAGE.md` row V1-08). The audit's own words: "A ninth arriving
    unreviewed fails no gate." `REVIEWED_MODULES` is a hand-written 5-tuple; the pre-existing pin
    at `:368` only proves the *committed record's* `module_scope` keys equal it -- nothing
    previously asserted `REVIEWED_MODULES` itself covers the whole live `aa4_*.py` population
    under `src/hayes_verify/`. This test closes that gap with a two-sided totality assertion
    against the live population itself.

    **Equality, not a floor -- deliberately the opposite of W6's shape.** W6's own
    `test_the_tracked_surface_covers_w6s_ungated_population` uses `>= 52` because unrelated Wave
    2D work legitimately grows that surface over time. This case is the inverse: a ninth
    `aa4_*.py` module arriving unaccounted for is precisely the event W7 says must not pass
    silently, so both directions of the set difference below must be exactly empty. A future
    maintainer must not "fix" this assertion into a floor.

    `_AA4_MODULES_DELIBERATELY_OUT_OF_D8_REVIEW_SCOPE` is declared independently, as a literal
    mapping from filename to a stated reason -- never derived from `REVIEWED_MODULES` nor from
    the population glob below -- per WR-04's discipline, the same one
    `test_the_tracked_surface_covers_w6s_ungated_population`'s own `_W6_D8_BASENAMES` follows: a
    population derived from the thing it checks cannot detect a missing member.
    """
    population = {p.name for p in (REPO_ROOT / "src" / "hayes_verify").glob("aa4_*.py")}
    assert population, "the aa4_*.py glob over src/hayes_verify/ found nothing"

    reviewed = {filename for filename, _gate in REVIEWED_MODULES}
    accounted = reviewed | set(_AA4_MODULES_DELIBERATELY_OUT_OF_D8_REVIEW_SCOPE)

    unaccounted = population - accounted
    assert not unaccounted, (
        f"module(s) neither reviewed nor explicitly out of scope: {sorted(unaccounted)} -- add "
        "each to REVIEWED_MODULES with its enforcing gate, or to "
        "_AA4_MODULES_DELIBERATELY_OUT_OF_D8_REVIEW_SCOPE with a stated reason"
    )

    # Reverse direction: a module named in either set that no longer exists on disk.
    vanished = accounted - population
    assert not vanished, (
        "module(s) named in REVIEWED_MODULES or "
        f"_AA4_MODULES_DELIBERATELY_OUT_OF_D8_REVIEW_SCOPE no longer exist on disk: "
        f"{sorted(vanished)}"
    )

    assert reviewed.isdisjoint(_AA4_MODULES_DELIBERATELY_OUT_OF_D8_REVIEW_SCOPE), (
        "a module cannot be both reviewed (in REVIEWED_MODULES) and deliberately out of scope"
    )

    for filename, reason in _AA4_MODULES_DELIBERATELY_OUT_OF_D8_REVIEW_SCOPE.items():
        assert len(reason.strip()) >= 20, (
            f"{filename}: out-of-scope reason is missing or too short to be substantive"
        )

    # Mandatory non-vacuity control (T-14-27): the difference operator above must be able to
    # return non-empty, or the totality assertions above would be proving nothing.
    assert {"aa4_synthetic_module_not_on_disk.py"} - population, (
        "the set-difference operator itself returned empty for a name that is not in the live "
        "population -- the totality assertion above would be vacuous"
    )
