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
