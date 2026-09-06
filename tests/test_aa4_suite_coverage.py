"""D5-14's suite-wide behaviour-coupled reason-code coverage gate (TEST-02, ROADMAP criterion 2).

This file **is** the gate; `tests/test_aa4_suite_governed_stops.py` is what closes it. Both
consume `tests/aa4_suite_coverage_analyser.py` (plan 05-02) rather than re-deriving any
reason-code vocabulary or entry-point allowlist here -- the vocabulary and the allowlist are that
module's own responsibility (D-16, D5-03).

**Non-vacuity (D5-14).** This gate was run against the live tree before any closing test existed
in this file's sibling and was observed failing with a real, non-empty red set of 19 codes --
recorded verbatim in
`.planning/phases/05-fixture-test-suite-static-verification/05-03-SUMMARY.md` under its "observed
failing" heading. This is the same thing that made 04-08's threat-model gate credible: a red
result against a real gap, not a synthetic control.

This module must never gain a test-suppression marker of any kind or a known-uncovered
allowlist -- either would suppress the gap this gate exists to keep visible (T-5-23), the exact
shape D5-14 rejected as "a suppression with a timer on it."
"""

from __future__ import annotations

import aa4_suite_coverage_analyser as analyser

# WR-G05's floors, chosen a little below the sizes observed post-05-15/05-16 Task 1
# (negative_only 26, named_but_not_driven 0) so ordinary movement between buckets does not trip
# them, but a collapse does. `_NAMED_BUT_NOT_DRIVEN_FLOOR` is pinned at its own observed value --
# the bucket is currently empty, so no tighter floor is measurable; T-5-197 (disposition `accept`)
# records that a future plan populating this bucket should raise the floor to match.
_NEGATIVE_ONLY_FLOOR = 20
_NAMED_BUT_NOT_DRIVEN_FLOOR = 0


def _diagnostic_buckets(report: analyser.CoverageReport) -> list[str]:
    """WR-G05's independent claim, extracted into the one named predicate the real assertion and
    its own reverse-control both call, so the two can never diverge. Reports every problem found,
    across two families of check:

    - **The two subtractions -- implied by the primary gate, kept because they are cheap and
      remain correct.** Whenever `test_all_reason_codes_are_behaviour_coupled_covered` is green,
      `covered` is the complete 75-code vocabulary, so `negative_only - covered` and
      `named_but_not_driven - covered` are empty by construction. They cannot fail independently
      of the primary gate; they are not this test's independent claim.
    - **The bucket-size floors -- the part of this test that can fail on its own.** A future edit
      that silently stops recording negated references, or stops recording positively-named-but-
      undriven ones, collapses a bucket toward zero -- invisible to the two subtractions above
      whenever the primary gate stays green, because an empty set is a subset of anything. The
      floors below make that collapse visible here instead."""
    covered = set(report.covered)
    problems: list[str] = []

    negative_only_uncovered = set(report.negative_only) - covered
    if negative_only_uncovered:
        problems.append(
            "code(s) covered only by a negative assertion, with no positive dedicated test "
            f"elsewhere: {sorted(negative_only_uncovered)}"
        )

    named_but_not_driven_uncovered = set(report.named_but_not_driven) - covered
    if named_but_not_driven_uncovered:
        problems.append(
            "code(s) named positively but never behind a drive of the owning entry point, with no "
            f"dedicated test elsewhere: {sorted(named_but_not_driven_uncovered)}"
        )

    if len(report.negative_only) < _NEGATIVE_ONLY_FLOOR:
        problems.append(
            f"negative_only has collapsed to {len(report.negative_only)} code(s), below the floor "
            f"of {_NEGATIVE_ONLY_FLOOR} -- the diagnostic bucket is derived, not decorative"
        )

    if len(report.named_but_not_driven) < _NAMED_BUT_NOT_DRIVEN_FLOOR:
        problems.append(
            f"named_but_not_driven has collapsed to {len(report.named_but_not_driven)} code(s), "
            f"below the floor of {_NAMED_BUT_NOT_DRIVEN_FLOOR} -- the diagnostic bucket is "
            "derived, not decorative"
        )

    return problems


def test_all_reason_codes_are_behaviour_coupled_covered():
    """TEST-02 criterion 2's own gate. On failure, the message lists every uncovered code, sorted,
    one per line, so the red set is readable directly from pytest's own output rather than
    requiring a separate script (T-5-22)."""
    report = analyser.analyse_coverage()
    listing = "\n".join(sorted(report.uncovered))
    assert report.uncovered == (), (
        f"{len(report.uncovered)} reason code(s) are not behaviour-coupled-covered:\n{listing}"
    )


def test_the_expected_set_is_derived_from_the_modules_and_is_not_empty():
    """T-5-25's mitigation. The expected set is derived from the four modules themselves --
    `module_owned_reason_codes`, never a hand-written list -- asserted non-empty overall, non-empty
    per module, and equal to `covered | uncovered`, so the gate cannot pass by the expected set
    having silently narrowed to nothing."""
    report = analyser.analyse_coverage()

    union: frozenset[str] = frozenset()
    for module_name in analyser.MODULE_REASON_PREFIXES:
        codes = analyser.module_owned_reason_codes(module_name)
        assert codes, f"{module_name}: contributed no owned reason codes -- vacuous derivation"
        union = union | codes

    assert union, "the union of all four modules' owned codes is empty -- vacuous derivation"
    observed = set(report.covered) | set(report.uncovered)
    assert union == observed, (
        "the derived expected set disagrees with covered | uncovered -- "
        f"in union but not observed: {sorted(union - observed)}; "
        f"in observed but not union: {sorted(observed - union)}"
    )


def test_the_test_surface_derivation_is_not_empty():
    """T-5-25's second mitigation. `derive_test_surface()` must be non-empty and must contain this
    file itself, so the gate cannot pass over an empty iteration."""
    surface = analyser.derive_test_surface()
    assert surface, "test surface derivation found nothing -- vacuous derivation"
    assert any(path.name == "test_aa4_suite_coverage.py" for path in surface)


def test_no_code_is_covered_only_by_a_negative_assertion_or_an_undriven_name():
    """T-5-24's mitigation, generalised, and WR-G05's closure. Every code the analyser places in
    `negative_only` (named only under a negated comparison) or `named_but_not_driven` (named
    positively but never behind a drive of the owning module's entry point) must *also* appear in
    `covered` -- i.e. some other, genuinely dedicated test closes it elsewhere. A diagnostic bucket
    must never be, on its own, a route to a green gate: this is the
    `test_reason_vocabulary_is_internally_consistent` false-green shape, generalised to any future
    edit that reintroduces it.

    WR-G05: this assertion and `test_a_collapsed_diagnostic_bucket_is_reported_by_the_gate_
    predicate` below both call `_diagnostic_buckets` -- the two subtractions here are implied by
    the primary gate whenever it is green (see that function's own docstring); the bucket-size
    floors inside it are the part of this claim that can fail independently of its sibling.

    If this assertion cannot be made true without writing more tests, the fix belongs in
    `tests/test_aa4_suite_governed_stops.py` -- never a relaxation of this assertion."""
    report = analyser.analyse_coverage()
    problems = _diagnostic_buckets(report)
    assert not problems, "\n".join(problems)


def test_a_collapsed_diagnostic_bucket_is_reported_by_the_gate_predicate():
    """WR-G05's standing reverse-control. A synthetic `CoverageReport` whose `covered` is fully
    populated and whose diagnostic buckets are both empty passes the subtraction half of
    `_diagnostic_buckets` trivially (an empty set minus anything is still empty) -- under the
    committed subtraction-only assertion (pre-WR-G05) this synthetic report would pass cleanly with
    no problem reported at all. The floor half must catch it: `negative_only`'s floor
    (`_NEGATIVE_ONLY_FLOOR`) is tripped by an empty bucket, proving the predicate can genuinely
    fail, not just describe an intention."""
    collapsed_report = analyser.CoverageReport(
        covered={
            "FAKE_CODE_ONE": "tests/test_fake.py::test_fake",
            "FAKE_CODE_TWO": "tests/test_fake.py::test_fake",
        },
        covered_by={
            "FAKE_CODE_ONE": ("tests/test_fake.py::test_fake",),
            "FAKE_CODE_TWO": ("tests/test_fake.py::test_fake",),
        },
        uncovered=(),
        negative_only=(),
        named_but_not_driven=(),
    )
    problems = _diagnostic_buckets(collapsed_report)
    assert problems, (
        "a collapsed diagnostic bucket must be reported as a problem, not pass silently"
    )
