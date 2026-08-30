"""`tests/aa4_suite_coverage_analyser.py`'s own tests, plus the analyser-identity pin (T-5-15) and
the empirical entry-point-allowlist validation D5-03/05-RESEARCH.md Open Question 2 requires.

**The two real-case tests are the strongest controls available** -- they are statements about code
already in this tree, not about a fixture written to make the analyser pass. If either fails, the
analyser is wrong; the assertion is never adjusted to match the analyser.

**The six synthetic cases** exercise the analyser's own predicates directly against `ast.parse`d
source strings -- no fixture files are created, which keeps this file out of every prior phase's
derived file surface (D5-16) and out of Phase 5's own credential sweep surface.

**Empirical allowlist validation (05-RESEARCH.md Open Question 2), performed and recorded here.**
Every `LAUNCH_`/`RUNTIME_`/`EVIDENCE_` code `analyse_coverage()` reports uncovered was read by hand
against its owning module's test file:

- `RUNTIME_PROVENANCE_MALFORMED` -- named only inside
  `tests/test_aa4_live_runtime.py::test_primary_reason_precedence_is_frozen`, which asserts a
  precedence-tuple shape and calls no entry point at all (not even indirectly). No other reference
  exists in the file. **Genuine gap -- deferred to plan 05-03.** The allowlist is not the cause: the
  module's own test file simply never drives a scenario that reaches this code with an assertion
  naming it.
- `EVIDENCE_AUTHORIZATION_PROVIDER_UNAVAILABLE`, `EVIDENCE_FIXTURE_PROVIDER_UNAVAILABLE`,
  `EVIDENCE_PROVENANCE_MALFORMED`, `EVIDENCE_PROVENANCE_STAMP_MISSING`,
  `EVIDENCE_RECORD_NOT_CONTRACT_CONFORMANT`, `EVIDENCE_SOURCE_NOT_A_LOCAL_FIXTURE` -- every one of
  these six is referenced exactly once in `tests/test_aa4_real_evidence.py`, and that one reference
  is inside `_TIER_1_CODES`/`_TIER_2_CODES`, consumed only by
  `test_reason_vocabulary_is_internally_consistent` -- the pre-written false green this analyser
  exists to refuse. No other reference exists. **Genuine gap for all six -- deferred to plan 05-03.**
  These are six of the nine codes the naive lexical scan credited as "covered"; the behaviour-coupled
  rule correctly refuses all six.

**Update, plan 05-03.** All seven of the genuine gaps recorded above are now closed by
`tests/test_aa4_suite_governed_stops.py`; `analyse_coverage()` reports 0 uncovered. The parametrized
test below that used to pin the six `EVIDENCE_` codes as observed-uncovered
(`test_the_six_tautology_only_evidence_codes_are_reported_uncovered`) has been renamed and
inverted to pin the closed state instead, per this same plan's own Task 3.

No allowlist widening or helper-indirection change was made as a result of this validation --
`aa4_suite_coverage_analyser.py` is unchanged from Task 1. `MODULE_ENTRY_POINTS["aa4_live_runtime"]`
keeps `build_evidence_request` from the starting set (05-02-PLAN.md's `<action>`): every call to it
in `tests/test_aa4_live_runtime.py` sits inside a call to the same-file `_build` helper, which itself
calls the real entry point `build_ctrl039_runtime_binding` -- so its presence in the allowlist is
redundant with `_build`'s own one-level indirection and never over-credits a test that calls only
`build_evidence_request` with no accompanying `_build`/`build_ctrl039_runtime_binding`/
`reconstruct_frozen_target_binding` call.

Read-only against every prior-phase test file (D5-04) -- nothing in this file modifies them.
"""

from __future__ import annotations

import ast

import aa4_suite_coverage_analyser as analyser
import pytest

from hayes_verify import aa4_real_evidence as evidence_module

_SYNTHETIC_CODE = "EVIDENCE_SYNTHETIC_CODE"
_SYNTHETIC_TARGET_CODES = frozenset({_SYNTHETIC_CODE})
_SYNTHETIC_ALLOWLIST = frozenset({"acquire_governed_evidence"})

_DESCRIPTIVE_HELPERS_EXCLUDED_FROM_EVERY_ALLOWLIST: frozenset[str] = frozenset(
    {
        "describe_frozen_target_binding",
        "describe_live_environment_source",
        "build_live_environment_source",
        "describe_execution_state",
        "describe_result_state",
        "normalize_utc_instant",
    }
)


def _parse_top_level_funcs(source: str) -> dict[str, ast.FunctionDef]:
    tree = ast.parse(source)
    return {node.name: node for node in tree.body if isinstance(node, ast.FunctionDef)}


def _analyse_synthetic(
    source: str, func_name: str = "test_example"
) -> tuple[set[str], set[str], bool]:
    """Return (positive, negative_only, drives) for `func_name` in `source`, computed by calling
    the analyser's own predicates directly -- never a re-implementation of them."""
    top_level_funcs = _parse_top_level_funcs(source)
    func_node = top_level_funcs[func_name]
    positive, negative_only = analyser._function_named_codes(func_node, _SYNTHETIC_TARGET_CODES)
    drives = analyser._function_drives_entry_point(
        func_node, top_level_funcs, _SYNTHETIC_ALLOWLIST
    )
    return positive, negative_only, drives


# ---- The two real-case tests -- the strongest controls, statements about code already in the tree


def test_the_tautology_test_covers_nothing():
    """`test_reason_vocabulary_is_internally_consistent` (`tests/test_aa4_real_evidence.py:938-952`)
    names 16 codes via `getattr(module, code) == code` and calls no entry point. If the analyser
    ever credits this function with covering anything, the analyser is wrong -- this assertion is
    never adjusted to match a green result."""
    report = analyser.analyse_coverage()
    assert not any(
        location.endswith("::test_reason_vocabulary_is_internally_consistent")
        for location in report.covered.values()
    )


def test_parametrize_fed_case_with_helper_indirection_is_covered():
    """`test_broken_clock_never_reports_unexpired`
    (`tests/test_aa4_real_evidence.py:296-320`) names `EVIDENCE_CLOCK_MALFORMED` as an
    `ast.Attribute` inside its `@pytest.mark.parametrize` decorator, and its body calls `_run`
    (`:131`), a same-file helper whose own body calls `module.acquire_governed_evidence`. Both of
    D5-03's conditions hold through exactly one level of indirection."""
    report = analyser.analyse_coverage()
    assert report.covered.get(evidence_module.EVIDENCE_CLOCK_MALFORMED) == (
        "tests/test_aa4_real_evidence.py::test_broken_clock_never_reports_unexpired"
    )


# ---- Six synthetic controls, exercised via ast.parse'd source strings against the analyser's own
# ---- predicates directly -- no fixture files are created (D5-16, D5-04).


def test_synthetic_docstring_only_reference_is_not_covered():
    source = '''
def test_example():
    """Mentions EVIDENCE_SYNTHETIC_CODE only in a docstring; the exact-equality matcher never
    treats a substring of a longer string as a code reference."""
    assert True
'''
    positive, negative_only, drives = _analyse_synthetic(source)
    assert positive == set()
    assert negative_only == set()
    assert not (bool(positive) and drives)


def test_synthetic_asserted_but_undriven_is_not_covered():
    """The false-green shape D5-03 exists to refuse: a code is named in an assert, but the
    function calls no entry point at all."""
    source = """
def test_example():
    assert EVIDENCE_SYNTHETIC_CODE in codes
"""
    positive, negative_only, drives = _analyse_synthetic(source)
    assert positive == {_SYNTHETIC_CODE}
    assert negative_only == set()
    assert drives is False


def test_synthetic_parametrize_with_same_file_helper_indirection_is_covered():
    """Mirrors the real `_run` shape: the code is named only in the `parametrize` decorator, and
    the test body drives the entry point through exactly one level of same-file helper."""
    source = """
import pytest


@pytest.mark.parametrize("expected_code", [EVIDENCE_SYNTHETIC_CODE])
def test_example(expected_code):
    result = _helper()
    assert expected_code in result


def _helper():
    return acquire_governed_evidence()
"""
    positive, negative_only, drives = _analyse_synthetic(source)
    assert positive == {_SYNTHETIC_CODE}
    assert negative_only == set()
    assert drives is True


def test_synthetic_asserted_and_directly_driven_is_covered():
    source = """
def test_example():
    result = acquire_governed_evidence()
    assert EVIDENCE_SYNTHETIC_CODE in result
"""
    positive, negative_only, drives = _analyse_synthetic(source)
    assert positive == {_SYNTHETIC_CODE}
    assert negative_only == set()
    assert drives is True


def test_synthetic_negative_only_reference_is_reported_but_not_covered():
    """`assert CODE not in codes` asserts a stop did *not* fire -- it cannot be the dedicated test
    for that stop (this module's docstring, and `aa4_suite_coverage_analyser.py`'s own)."""
    source = """
def test_example():
    result = acquire_governed_evidence()
    assert EVIDENCE_SYNTHETIC_CODE not in result
"""
    positive, negative_only, _drives = _analyse_synthetic(source)
    assert positive == set()
    assert negative_only == {_SYNTHETIC_CODE}


def test_synthetic_two_levels_of_indirection_is_not_covered():
    """The documented bound of the one-level helper-indirection rule: two levels away from the
    real entry point must not count."""
    source = """
def test_example():
    result = _helper_one()
    assert EVIDENCE_SYNTHETIC_CODE in result


def _helper_one():
    return _helper_two()


def _helper_two():
    return acquire_governed_evidence()
"""
    positive, negative_only, drives = _analyse_synthetic(source)
    assert positive == {_SYNTHETIC_CODE}
    assert negative_only == set()
    assert drives is False


# ---- Analyser-identity pin (T-5-15) -------------------------------------------------------------


def test_analyser_identity_is_pinned():
    """Guards against a future "fix" that pastes a local copy of the coverage analyser, silently
    substituting an unproved one for this file's own. Copies the shape at
    `tests/test_aa4_live_runtime_purity.py:51-59`."""
    assert analyser.analyse_coverage.__module__ == "aa4_suite_coverage_analyser"
    assert analyser.module_owned_reason_codes.__module__ == "aa4_suite_coverage_analyser"
    assert analyser.MODULE_REASON_PREFIXES == {
        "aa4_github_app_launcher": "LAUNCH_",
        "aa4_live_runtime": "RUNTIME_",
        "aa4_real_evidence": "EVIDENCE_",
        "aa4_run_orchestration": "ORCH_",
    }


# ---- Non-emptiness and allowlist-boundary gates -------------------------------------------------


def test_every_module_vocabulary_and_allowlist_is_non_empty():
    for module_name in analyser.MODULE_REASON_PREFIXES:
        assert analyser.module_owned_reason_codes(module_name), (
            f"{module_name}: derived reason-code vocabulary is empty"
        )
        assert analyser.MODULE_ENTRY_POINTS[module_name], (
            f"{module_name}: entry-point allowlist is empty"
        )


def test_the_entry_point_allowlist_excludes_the_descriptive_helpers():
    """T-5-14's executable bound: an allowlist widened to a descriptive helper would credit a test
    for coverage it does not provide. If empirical validation ever shows one of these six genuinely
    must be an entry point, that is a deliberate decision recorded in the same commit that removes
    it from this assertion -- not a silent widening."""
    for module_name, allowlist in analyser.MODULE_ENTRY_POINTS.items():
        overlap = allowlist & _DESCRIPTIVE_HELPERS_EXCLUDED_FROM_EVERY_ALLOWLIST
        assert not overlap, f"{module_name}: allowlist includes descriptive helper(s) {overlap}"


# ---- Non-vacuity: the report partitions the derived vocabulary exactly, with real gaps recorded -


def test_report_partitions_the_derived_vocabulary_with_no_overlap():
    report = analyser.analyse_coverage()
    total = sum(len(analyser.module_owned_reason_codes(m)) for m in analyser.MODULE_REASON_PREFIXES)
    assert total > 0
    assert len(report.covered) + len(report.uncovered) == total
    assert set(report.covered) & set(report.uncovered) == set()


@pytest.mark.parametrize(
    "code",
    [
        evidence_module.EVIDENCE_AUTHORIZATION_PROVIDER_UNAVAILABLE,
        evidence_module.EVIDENCE_FIXTURE_PROVIDER_UNAVAILABLE,
        evidence_module.EVIDENCE_PROVENANCE_MALFORMED,
        evidence_module.EVIDENCE_PROVENANCE_STAMP_MISSING,
        evidence_module.EVIDENCE_RECORD_NOT_CONTRACT_CONFORMANT,
        evidence_module.EVIDENCE_SOURCE_NOT_A_LOCAL_FIXTURE,
    ],
)
def test_the_six_tautology_only_evidence_codes_are_now_closed_by_plan_05_03(code):
    """At plan 05-02 time (this file's own commit), each of these six was named only inside the
    pre-written tautology test's tier tuples -- a real, observed gap, verified uncovered by this
    same parametrized test under its prior name,
    `test_the_six_tautology_only_evidence_codes_are_reported_uncovered`. Plan 05-03
    (`tests/test_aa4_suite_governed_stops.py`) closed every one of them with a dedicated test
    driving `acquire_governed_evidence`, exactly as this module's docstring said it must. This test
    now pins the closed state rather than the gap, so a future regression that silently reopens one
    of these six is caught here, not just by the suite-wide gate re-observing it as uncovered."""
    report = analyser.analyse_coverage()
    assert code in report.covered
