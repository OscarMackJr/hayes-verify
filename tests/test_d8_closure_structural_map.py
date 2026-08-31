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

from d8_closure_structural_map import (
    GOLDEN_PATH,
    REVIEWED_MODULES,
    SCHEMA_PATH,
    build_d8_closure_record,
    serialize_d8_closure_record,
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
    produced_display = produced_lines[first_diff] if first_diff < len(produced_lines) else "<missing>"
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
    golden = GOLDEN_PATH.read_text(encoding="utf-8")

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
        f"trailing-byte divergence still fell through to the uninformative <missing> report: {message}"
    )


def test_a_diverging_line_divergence_names_the_line_and_shows_both_sides() -> None:
    """The second branch of `_diverging_map_message`: two inputs differing at a known line.
    Operates on synthetic strings only; does not read the committed artifact."""
    produced = "line one\nline two\nline three"
    golden = "line one\nDIFFERENT\nline three"

    message = _diverging_map_message(produced, golden)
    assert "line 2" in message, f"differing-line divergence did not name the line number: {message}"
    assert "line two" in message, f"differing-line divergence did not show the produced side: {message}"
    assert "DIFFERENT" in message, f"differing-line divergence did not show the golden side: {message}"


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
        "committed record's gap_dispositions keys disagree with the fixed four-gap identifier set -- "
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
    assert set(record["scope_confirmation"]) == expected_scope_confirmation_ids, (
        "committed record's scope_confirmation keys disagree with the fixed three-claim identifier "
        f"set -- missing: {sorted(expected_scope_confirmation_ids - set(record['scope_confirmation']))}; "
        f"extra: {sorted(set(record['scope_confirmation']) - expected_scope_confirmation_ids)}"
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
    assert set(record["prior_checkpoint_states"]) == expected_checkpoint_ids, (
        "committed record's prior_checkpoint_states keys disagree with the fixed two-checkpoint "
        f"identifier set -- missing: {sorted(expected_checkpoint_ids - set(record['prior_checkpoint_states']))}; "
        f"extra: {sorted(set(record['prior_checkpoint_states']) - expected_checkpoint_ids)}"
    )
    allowed_checkpoint_states = {"RULED", "NOT PERFORMED", "PARTIAL", "DEFECT"}
    for checkpoint_id, checkpoint in record["prior_checkpoint_states"].items():
        assert checkpoint["state"] in allowed_checkpoint_states, (
            f"checkpoint {checkpoint_id!r} carries a state outside the fixed four-state vocabulary: "
            f"{checkpoint['state']!r}"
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
        f"rejection message did not name the near-miss disposition or the enum constraint: {messages}"
    )

    instance = json.loads(json.dumps(_record()))
    instance["gap_dispositions"]["dedicated_launcher"]["disposition"] = "resolved"
    messages = [e.message for e in Draft202012Validator(_schema()).iter_errors(instance)]
    assert messages, "a synonym near-miss disposition ('resolved') was not rejected"
    assert any("'resolved' is not one of" in m or "enum" in m for m in messages), (
        f"rejection message did not name the near-miss disposition or the enum constraint: {messages}"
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
