"""`tests/aa4_suite_coverage_analyser.py`'s own tests, plus the analyser-identity pin (T-5-15) and
the empirical entry-point-allowlist validation D5-03/05-RESEARCH.md Open Question 2 requires.

**The two real-case tests are the strongest controls available** -- they are statements about code
already in this tree, not about a fixture written to make the analyser pass. If either fails, the
analyser is wrong; the assertion is never adjusted to match the analyser.

**The synthetic cases** exercise the analyser's own predicates directly against `ast.parse`d source
strings -- no fixture files are created, which keeps this file out of every prior phase's derived
file surface (D5-16) and out of Phase 5's own credential sweep surface. (WR-G04: described rather
than counted, the same discipline applied below to the descriptive-helper exclusion set -- a count
written in prose here would go stale the next time a control is added, exactly as the prior "six"
did.)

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
  exists to refuse. No other reference exists. **Genuine gap for all six -- deferred to plan
  05-03.** These are six of the nine codes the naive lexical scan credited as "covered"; the
  behaviour-coupled rule correctly refuses all six.

**Update, plan 05-03.** All seven of the genuine gaps recorded above are now closed by
`tests/test_aa4_suite_governed_stops.py`; `analyse_coverage()` reports 0 uncovered. The parametrized
test below that used to pin the six `EVIDENCE_` codes as observed-uncovered
(`test_the_six_tautology_only_evidence_codes_are_reported_uncovered`) has been renamed and
inverted to pin the closed state instead, per this same plan's own Task 3.

The Open Question 2 validation itself prompted no allowlist widening or helper-indirection change
at the time it was performed (05-02). `MODULE_ENTRY_POINTS["aa4_live_runtime"]` keeps
`build_evidence_request` from the starting set (05-02-PLAN.md's `<action>`): every call to it in
`tests/test_aa4_live_runtime.py` sits inside a call to the same-file `_build` helper, which itself
calls the real entry point `build_ctrl039_runtime_binding` -- so its presence in the allowlist is
redundant with `_build`'s own one-level indirection and never over-credits a test that calls only
`build_evidence_request` with no accompanying `_build`/`build_ctrl039_runtime_binding`/
`reconstruct_frozen_target_binding` call.

**WR-G04 correction.** The allowlist was subsequently widened, by three guard functions, in plan
05-07's Task 2 (CR-01's closure) -- `describe_execution_state`, `describe_result_state`, and
`describe_frozen_target_binding`, each the sole producer of a governed-stop code no *public* entry
point could reach. See `MODULE_ENTRY_POINTS`'s own comment in `aa4_suite_coverage_analyser.py` for
the full record. That widening did not come from this file's Open Question 2 validation; it came
from 05-07's own triage. A prior version of this docstring claimed the analyser was "unchanged from
Task 1" without qualification, which by the time of plan 05-15 directly contradicted that comment
25 lines below -- corrected here rather than left to go stale again.

Read-only against every prior-phase test file (D5-04) -- nothing in this file modifies them.
"""

from __future__ import annotations

import ast
import json

import aa4_suite_coverage_analyser as analyser
import pytest

from hayes_verify import aa4_github_app_launcher as launcher_module
from hayes_verify import aa4_live_runtime as runtime_module
from hayes_verify import aa4_real_evidence as evidence_module
from hayes_verify import aa4_run_orchestration as orchestration_module

_SYNTHETIC_CODE = "EVIDENCE_SYNTHETIC_CODE"
_SYNTHETIC_TARGET_CODES = frozenset({_SYNTHETIC_CODE})
_SYNTHETIC_ALLOWLIST = frozenset({"acquire_governed_evidence"})

# Task 2 (05-07-PLAN.md CR-01 closure) removed describe_frozen_target_binding,
# describe_execution_state, and describe_result_state from this set, in the same commit that added
# them to aa4_suite_coverage_analyser.MODULE_ENTRY_POINTS -- each is the sole producer of a
# governed-stop code (RUNTIME_FROZEN_BINDING_SUBSTITUTION_REFUSED,
# ORCH_EXECUTION_STATE_SUBSTITUTION_REFUSED, ORCH_RESULT_STATE_SUBSTITUTION_REFUSED respectively)
# that no *public* governed entry point can reach, so a test driving the guard directly *is* the
# dedicated governed-stop test for that code -- see the allowlist's own comment for the empirical
# justification and the three tests that already do this.
_DESCRIPTIVE_HELPERS_EXCLUDED_FROM_EVERY_ALLOWLIST: frozenset[str] = frozenset(
    {
        "describe_live_environment_source",
        "build_live_environment_source",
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
    the analyser's own predicates directly -- never a re-implementation of them. The connectedness
    seed is assembled exactly as `analyse_coverage` itself assembles it (WR-G02: the entry-point
    bound-name set alone, with no function-parameter term), so these synthetic controls exercise the
    same code path the real gate runs, not a parallel one."""
    top_level_funcs = _parse_top_level_funcs(source)
    func_node = top_level_funcs[func_name]
    connected_names = analyser._entry_point_bound_names(
        func_node, top_level_funcs, _SYNTHETIC_ALLOWLIST
    )
    positive, negative_only = analyser._function_named_codes(
        func_node, _SYNTHETIC_TARGET_CODES, connected_names
    )
    drives = analyser._function_drives_entry_point(
        func_node, top_level_funcs, _SYNTHETIC_ALLOWLIST
    )
    return positive, negative_only, drives


# ---- The two real-case tests -- the strongest controls, statements about code already in the tree


def test_the_tautology_test_covers_nothing():
    """`test_reason_vocabulary_is_internally_consistent` (`tests/test_aa4_real_evidence.py:938-952`)
    names 16 codes via `getattr(module, code) == code` and calls no entry point. If the analyser
    ever credits this function with covering anything, the analyser is wrong -- this assertion is
    never adjusted to match a green result.

    WR-08: asserted over `report.covered_by` -- every crediting location for every code -- not
    the first-hit-only `covered` attribution, which records just one location per code in sorted
    file/function order. A tautology credited behind an alphabetically-earlier function is
    invisible to that first-hit map; CR-01 proved this is not hypothetical
    (`test_primary_reason_precedence_is_frozen` credited 15 codes while the old map showed only
    3). Checking every location closes that blind spot."""
    report = analyser.analyse_coverage()
    assert not any(
        location.endswith("::test_reason_vocabulary_is_internally_consistent")
        for locations in report.covered_by.values()
        for location in locations
    )


def test_the_launcher_tautology_credits_only_the_one_code_it_genuinely_drives():
    """CR-01's standing real-case control (not just Task 1's synthetic regression control): pins
    the exact set of codes `test_primary_reason_precedence_is_frozen` may ever appear in
    `covered_by` for. That function's frozen-tuple assert names all 15 `LAUNCH_` codes with no
    connection to any driven value; its second assert genuinely drives `build_github_app_binding`
    (through the same-file `_build` helper) and asserts the driven result's own
    `primary_reason` field -- the one legitimate credit. A future regression that re-connects the
    frozen-tuple assert to an unrelated driven value, or that loosens the connectedness rule back
    to whole-function co-residence, re-credits the other fourteen and fails here with a readable
    diff, not just via a bare count."""
    report = analyser.analyse_coverage()
    location = "tests/test_aa4_github_app_launcher.py::test_primary_reason_precedence_is_frozen"
    credited = {code for code, locations in report.covered_by.items() if location in locations}
    assert credited == {"LAUNCH_INSTALLATION_STATE_UNAVAILABLE"}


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


# ---- Synthetic controls, exercised via ast.parse'd source strings against the analyser's own
# ---- predicates directly -- no fixture files are created (D5-16, D5-04). WR-G04: described rather
# ---- than counted, so a control added here never leaves a stale number behind.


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
    assert drives is False


def test_synthetic_asserted_but_undriven_is_not_covered():
    """The false-green shape D5-03 exists to refuse: a code is named in an assert, but the
    function calls no entry point at all. Under CR-01's connectedness rule this is refused one
    layer earlier than before Task 1: with no entry-point-driving call anywhere in the function,
    no name is ever bound, so the assert's own reference to `codes` can never be connected and the
    code is never even positively named -- not merely bucketed as named-but-not-driven downstream.
    """
    source = """
def test_example():
    assert EVIDENCE_SYNTHETIC_CODE in codes
"""
    positive, negative_only, drives = _analyse_synthetic(source)
    assert positive == set()
    assert negative_only == set()
    assert drives is False


def test_synthetic_parametrize_with_same_file_helper_indirection_is_covered():
    """Mirrors the real `_run` shape: the code is named only in the `parametrize` decorator, and
    the test body drives the entry point through exactly one level of same-file helper.

    CR-G01: this is now one half of a pair -- the parametrize path previously carried only positive
    controls (the asymmetry that let CR-01 ship green); the three controls below it are the missing
    negatives on the same path."""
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


def test_synthetic_parametrize_disconnected_shape_assertion_is_not_covered():
    """CR-G01 hole (a), verbatim: a decorator names a code, the body asserts a pure shape (never
    referencing anything bound from the driving call), and separately drives the entry point. Before
    CR-G01's fix, `_function_named_codes` credited any parametrize-named code unconditionally,
    regardless of whether the decorator's own bound parameter was ever positively and connectedly
    referenced anywhere. This is the reverse of the existing
    `test_synthetic_parametrize_with_same_file_helper_indirection_is_covered` control -- same
    decorator shape, no connected reference, must not be credited."""
    source = """
import pytest


@pytest.mark.parametrize("code", [EVIDENCE_SYNTHETIC_CODE])
def test_example(code):
    assert code in PRECEDENCE_TUPLE
    acquire_governed_evidence()
"""
    positive, negative_only, drives = _analyse_synthetic(source)
    assert positive == set()
    assert negative_only == set()
    assert drives is True


def test_synthetic_parametrize_negative_only_reference_is_not_credited_as_positive():
    """CR-G01 hole (b), verbatim: a decorator names a code, the body drives the entry point, and the
    decorator's own bound parameter is referenced only as *absent*. Before CR-G01's fix, the
    decorator path never consulted polarity at all, so this negative-only reference was credited as
    positive -- simultaneously CR-01's shape and the negative-only shape this module's docstring
    says it refuses. The code must land in `negative_only`, never in `positive`.
    """
    source = """
import pytest


@pytest.mark.parametrize("absent", [EVIDENCE_SYNTHETIC_CODE])
def test_example(absent):
    result = acquire_governed_evidence()
    assert absent not in result
"""
    positive, negative_only, drives = _analyse_synthetic(source)
    assert positive == set()
    assert negative_only == {_SYNTHETIC_CODE}
    assert drives is True


def test_synthetic_tautology_with_a_trailing_bound_name_is_not_covered():
    """WR-G01's case E, the one-token defeat this control prevents: appending ` or outcome` to a
    frozen-shape assertion must not re-credit the code by widening connectedness to the whole
    `assert` expression. Connectedness is decided within the single `ast.Compare` node the code
    reference sits in -- `PRECEDENCE == (CODE,)` -- and `outcome` sits in a different `BoolOp` value
    entirely, never inside that `Compare`, so it cannot connect it."""
    source = """
def test_example():
    outcome = acquire_governed_evidence()
    assert PRECEDENCE == (EVIDENCE_SYNTHETIC_CODE,) or outcome
"""
    positive, negative_only, drives = _analyse_synthetic(source)
    assert positive == set()
    assert negative_only == set()
    assert drives is True


def test_synthetic_fixture_parameter_does_not_connect_a_shape_assertion():
    """WR-G02's control: a test taking a pytest-fixture-shaped parameter must not let that
    parameter's own name connect a pure shape assertion. Before WR-G02's fix, `_own_parameter_names`
    put every one of the function's own parameters into `connected_names`, so naming the fixture
    anywhere in the same assert was enough -- a live shape in
    `tests/test_aa4_suite_governed_stops.py`, where every `_seal`-driven test takes `tmp_path`."""
    source = """
def test_example(tmp_path):
    acquire_governed_evidence()
    assert EVIDENCE_SYNTHETIC_CODE in PRECEDENCE and tmp_path is not None
"""
    positive, negative_only, drives = _analyse_synthetic(source)
    assert positive == set()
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
    real entry point must not count. Under CR-01's connectedness rule `result` is never seeded as
    a bound name either (the same one-level-only test `_call_drives_entry_point` uses to decide
    driving also decides seeding), so the assert's reference to `result` is disconnected as well as
    undriven -- `positive` is empty, not merely bucketed as named-but-not-driven downstream."""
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
    assert positive == set()
    assert negative_only == set()
    assert drives is False


def test_synthetic_tautology_plus_unrelated_drive_is_not_covered():
    """CR-01's regression control -- the exact shape measured against the live tree at
    `tests/test_aa4_github_app_launcher.py::test_primary_reason_precedence_is_frozen`: a function
    asserts a frozen-tuple shape naming the code, and *separately* calls an entry point whose
    result that naming assert never references. If the connectedness rule is ever reverted to the
    old co-residence check, this test fails."""
    source = """
def test_example():
    assert PRECEDENCE == (EVIDENCE_SYNTHETIC_CODE,)
    result = acquire_governed_evidence()
    assert result is not None
"""
    positive, negative_only, drives = _analyse_synthetic(source)
    assert positive == set()
    assert negative_only == set()
    assert drives is True


def test_synthetic_nested_only_call_does_not_drive():
    """WR-01's control: a code asserted in the body while the only entry-point call sits inside a
    defined-but-never-invoked nested function must report `drives is False`. Before WR-01's fix,
    `_called_names` walked into the nested function's own body (via `_statements_in_function`'s
    already-collected nested-def node) and credited the drive it never performs."""
    source = """
def test_example():
    def _never_called():
        return acquire_governed_evidence()
    assert EVIDENCE_SYNTHETIC_CODE in [1]
"""
    positive, negative_only, drives = _analyse_synthetic(source)
    assert drives is False
    assert positive == set()
    assert negative_only == set()


def test_synthetic_walrus_bound_drive_is_connected():
    """WR-G03's first widened form: a driving call bound by a walrus inside the `assert`'s own test
    expression must seed the connectedness set. Under the committed (pre-widening) seed this returns
    an empty `positive` -- fails if the widening is reverted."""
    source = """
def test_example():
    assert EVIDENCE_SYNTHETIC_CODE in (result := acquire_governed_evidence())
"""
    positive, negative_only, drives = _analyse_synthetic(source)
    assert positive == {_SYNTHETIC_CODE}
    assert negative_only == set()
    assert drives is True


def test_synthetic_for_target_bound_drive_is_connected():
    """WR-G03's second widened form: a driving call's result iterated by a `for` loop must seed the
    loop target as a connected name. Under the committed (pre-widening) seed this returns an empty
    `positive` -- fails if the widening is reverted."""
    source = """
def test_example():
    for codes in acquire_governed_evidence():
        assert EVIDENCE_SYNTHETIC_CODE == codes
"""
    positive, negative_only, drives = _analyse_synthetic(source)
    assert positive == {_SYNTHETIC_CODE}
    assert negative_only == set()
    assert drives is True


def test_synthetic_with_as_bound_drive_is_connected():
    """WR-G03's third widened form: a driving call bound by `with ... as` must seed the bound name.
    Under the committed (pre-widening) seed this returns an empty `positive` -- fails if the
    widening is reverted."""
    source = """
def test_example():
    with acquire_governed_evidence() as result:
        assert EVIDENCE_SYNTHETIC_CODE in result
"""
    positive, negative_only, drives = _analyse_synthetic(source)
    assert positive == {_SYNTHETIC_CODE}
    assert negative_only == set()
    assert drives is True


def test_synthetic_comprehension_target_is_not_connected():
    """WR-G03's stated remaining bound, pinned as an executable claim rather than only a docstring
    sentence: a comprehension's own target (`ast.comprehension.target`, distinct from an
    `ast.For`/`ast.AsyncFor` statement target) is never seeded, even when the comprehension's own
    iterable drives. A future widening past what the module docstring states must fail this test
    before it can ship."""
    source = """
def test_example():
    result = [x for x in acquire_governed_evidence()]
    assert EVIDENCE_SYNTHETIC_CODE in x
"""
    positive, negative_only, drives = _analyse_synthetic(source)
    assert positive == set()
    assert negative_only == set()
    assert drives is True


def test_synthetic_transitively_bound_name_is_covered():
    """The `codes = _extract(outcome)` shape: a name transitively bound from a driving call, one
    assignment further along the local data flow than the call's own immediate result, must still
    count as connected. This is what stops a future tightening from re-breaking the genuine
    `codes = _orch_codes(outcome)` shape the shipped governed-stop tests already use."""
    source = """
def test_example():
    outcome = acquire_governed_evidence()
    codes = _extract(outcome)
    assert EVIDENCE_SYNTHETIC_CODE in codes
"""
    positive, negative_only, drives = _analyse_synthetic(source)
    assert positive == {_SYNTHETIC_CODE}
    assert negative_only == set()
    assert drives is True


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
    for coverage it does not provide. If empirical validation ever shows one of these descriptive
    helpers genuinely must be an entry point, that is a deliberate decision recorded in the same
    commit that removes it from this set (WR-G04: dropping the count from this docstring entirely,
    rather than writing a number that must be hand-maintained against `_DESCRIPTIVE_HELPERS_
    EXCLUDED_FROM_EVERY_ALLOWLIST`'s own membership every time the set changes)."""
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


# ---- V1-08 (W7): MODULE_ENTRY_POINTS totality against the same live module population ----------

# Declared independently of MODULE_ENTRY_POINTS and of the population glob below (WR-04): a set
# derived from either operand cannot detect a missing member. Population compared by module
# *stem* here (MODULE_ENTRY_POINTS is keyed without the ".py" suffix), derived from the same glob
# Task 1 uses, not from a second hand-written list. Each reason is derived from the named
# module's own docstring, from analyser.MODULE_REASON_PREFIXES's own four-module population, and
# -- for aa4_run_record_sink -- from a direct check of its own source for a module-owned
# reason-code prefix constant (there is none), not assumed.
_AA4_MODULES_WITH_NO_ENTRY_POINT_ALLOWLIST: dict[str, str] = {
    "aa4_evidence_contract": (
        "Phase 3 schema-validation loader; not one of analyser.MODULE_REASON_PREFIXES's "
        "four-module population (aa4_github_app_launcher, aa4_live_runtime, aa4_real_evidence, "
        "aa4_run_orchestration) that MODULE_ENTRY_POINTS is keyed against, and defines no "
        "module-owned governed-stop reason-code prefix of its own."
    ),
    "aa4_fixture_evidence_provider": (
        "its own docstring names it 'the single deliberately-impure Phase 3 module'; not in "
        "MODULE_REASON_PREFIXES's four-module population, and defines no module-owned "
        "governed-stop reason-code prefix of its own."
    ),
    "aa4_git_object_provider": (
        "its own docstring names it 'the single deliberately-impure Phase 2 module'; not in "
        "MODULE_REASON_PREFIXES's four-module population, and defines no module-owned "
        "governed-stop reason-code prefix of its own."
    ),
    "aa4_run_record_sink": (
        "asymmetric against Task 1's D8 review allowlist, deliberately: this module IS in "
        "REVIEWED_MODULES (tests/d8_closure_structural_map.py) because D8's import-closure "
        "review covers it, but it is a writer/serializer with no module-owned governed-stop "
        "reason-code prefix constant anywhere in its own source (confirmed by direct read) -- "
        "an entry-point allowlist exists to credit tests that drive a module's *own* reason "
        "codes, and this module produces none of its own to drive. This is not a D4-15 question; "
        "it is a statement about what MODULE_ENTRY_POINTS is for."
    ),
}


def test_every_aa4_module_has_an_entry_point_allowlist_or_is_explicitly_out_of_scope() -> None:
    """Closes V1-08 (W7; `14-DEBT-TRIAGE.md` row V1-08) for `MODULE_ENTRY_POINTS`, the sibling of
    `tests/test_d8_closure_structural_map.py::test_every_aa4_module_is_reviewed_or_explicitly_
    out_of_scope` (plan 14-04 Task 1), same shape applied to the other hand-maintained set. The
    two pre-existing gates above --
    `test_every_module_vocabulary_and_allowlist_is_non_empty` (per-key non-emptiness) and
    `test_the_entry_point_allowlist_excludes_the_descriptive_helpers` (helper exclusion) -- both
    iterate `analyser.MODULE_ENTRY_POINTS` itself and so cannot notice a module that has no key
    in it at all. This test closes that different gap: totality against the live population.

    **Equality, not a floor -- the same reasoning as Task 1's sibling test, restated for this
    set.** A ninth `aa4_*.py` module arriving with neither a `MODULE_ENTRY_POINTS` key nor an
    explicit out-of-scope entry is precisely the event W7 says must not pass silently, so both
    directions of the set difference below must be exactly empty -- never loosened into a floor.

    `_AA4_MODULES_WITH_NO_ENTRY_POINT_ALLOWLIST` has **four** entries today, one more than Task
    1's allowlist: `aa4_run_record_sink` is reviewed under D8 (`REVIEWED_MODULES`) but has no
    entry-point allowlist here, because it owns no governed-stop reason-code prefix to have one
    for. That asymmetry is stated in its own reason string above, not left for a reader to
    puzzle over by comparing the two allowlists cold, and it is not a re-framing of D4-15 -- it
    is a statement about what an entry-point allowlist is for, not about D8 review scope.
    """
    population_stems = {
        p.stem for p in (analyser.REPO_ROOT / "src" / "hayes_verify").glob("aa4_*.py")
    }
    assert population_stems, "the aa4_*.py glob over src/hayes_verify/ found nothing"

    keyed = set(analyser.MODULE_ENTRY_POINTS)
    accounted = keyed | set(_AA4_MODULES_WITH_NO_ENTRY_POINT_ALLOWLIST)

    unaccounted = population_stems - accounted
    assert not unaccounted, (
        f"module(s) with neither a MODULE_ENTRY_POINTS key nor an explicit out-of-scope entry: "
        f"{sorted(unaccounted)} -- add each as a MODULE_ENTRY_POINTS key, or to "
        "_AA4_MODULES_WITH_NO_ENTRY_POINT_ALLOWLIST with a stated reason"
    )

    # Reverse direction: a MODULE_ENTRY_POINTS key (or out-of-scope entry) with no module on disk.
    vanished = accounted - population_stems
    assert not vanished, (
        "module stem(s) named in MODULE_ENTRY_POINTS or "
        f"_AA4_MODULES_WITH_NO_ENTRY_POINT_ALLOWLIST no longer exist on disk: {sorted(vanished)}"
    )

    assert keyed.isdisjoint(_AA4_MODULES_WITH_NO_ENTRY_POINT_ALLOWLIST), (
        "a module stem cannot be both a MODULE_ENTRY_POINTS key and deliberately out of scope"
    )

    for module_stem, reason in _AA4_MODULES_WITH_NO_ENTRY_POINT_ALLOWLIST.items():
        assert len(reason.strip()) >= 20, (
            f"{module_stem}: out-of-scope reason is missing or too short to be substantive"
        )

    # Mandatory non-vacuity control (T-14-27): the difference operator above must be able to
    # return non-empty, or the totality assertions above would be proving nothing.
    assert {"aa4_synthetic_module_not_on_disk"} - population_stems, (
        "the set-difference operator itself returned empty for a stem that is not in the live "
        "population -- the totality assertion above would be vacuous"
    )


# ---- V1-03 (W2), second half: the reverse direction -- every enum value emitted somewhere ------


def test_every_governed_check_enum_value_is_emitted_by_exactly_one_module() -> None:
    """Closes W2's second half (`14-DEBT-TRIAGE.md` row V1-03), which the audit states is
    *"derived nowhere"*: the enum-to-emitted-names correspondence is derived for Phases 2/3/4 via
    each module's own `CHECK_NAMES`, and forward correspondence for Phase 1 was closed by plan
    14-05's own `tests/test_aa4_github_app_launcher.py::test_the_launcher_emits_check_names_in_
    order_and_each_is_in_the_schema_enum` -- but nothing anywhere asserted the four modules
    *between them* cover the schema's check enum. This test is that assertion.

    Measured at plan time: the enum holds 18 values, and the four modules' `CHECK_NAMES` union
    equals it exactly -- `enum - union` and `union - enum` both empty. Equality, not a floor: an
    enum value with no emitter is exactly the drift this closes.
    """
    schema = json.loads(
        (analyser.REPO_ROOT / "schemas" / "aa4_governed_result.schema.json").read_text(
            encoding="utf-8-sig"
        )
    )
    enum = schema["$defs"]["check"]["properties"]["check"]["enum"]
    assert len(enum) == len(set(enum)), "the schema's own check enum has a duplicate value"

    per_module = {
        "aa4_github_app_launcher": set(launcher_module.CHECK_NAMES),
        "aa4_live_runtime": set(runtime_module.CHECK_NAMES),
        "aa4_real_evidence": set(evidence_module.CHECK_NAMES),
        "aa4_run_orchestration": set(orchestration_module.CHECK_NAMES),
    }
    emitted: set[str] = set()
    for names in per_module.values():
        emitted |= names

    # Forward direction: an enum value no module ever emits.
    unemitted = set(enum) - emitted
    assert not unemitted, f"enum value(s) emitted by no module: {sorted(unemitted)}"

    # Reverse direction: a module emitting a name the schema does not admit.
    unschemad = emitted - set(enum)
    assert not unschemad, f"emitted name(s) absent from the schema enum: {sorted(unschemad)}"

    # Disjointness: the four modules partition the enum -- no name is claimed by two modules.
    seen: dict[str, str] = {}
    overlaps: dict[str, list[str]] = {}
    for module_name, names in per_module.items():
        for name in names:
            if name in seen:
                overlaps.setdefault(name, [seen[name]]).append(module_name)
            else:
                seen[name] = module_name
    assert not overlaps, f"check name(s) claimed by more than one module: {overlaps}"

    # Exact counts, measured at plan time: 18 enum values, contributed 4 + 4 + 5 + 5. A legitimate
    # new check means updating this number in the same commit that adds it -- equality, not a
    # floor, is deliberate: an enum value with no emitter is exactly the drift this test closes.
    assert len(enum) == 18, (
        f"schema check enum has {len(enum)} values, expected 18 -- update this test's exact "
        "count in the same commit that adds or removes a governed check"
    )
    assert len(emitted) == 18, (
        f"the four modules' CHECK_NAMES union has {len(emitted)} values, expected 18 -- update "
        "this test's exact count in the same commit that adds or removes a governed check"
    )

    # Mandatory non-vacuity control: proves the set differences above can return non-empty.
    assert {"synthetic_check_no_module_emits"} - emitted, (
        "the set-difference operator itself returned empty for a name no module emits -- the "
        "totality assertions above would be vacuous"
    )
