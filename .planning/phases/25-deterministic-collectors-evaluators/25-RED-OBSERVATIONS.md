# Phase 25 RED observations

This file is Phase 25's record of every negative control observed failing before its production
code existed or while its check was neutralised: for each task that adds one, the command, the
test runner's own summary line, and one failing assertion verbatim.

The file is append-only (standing constraint per D25-06 / every Phase 25 plan). A later task adds a
dated `## 25-NN Task M -- <test names>` section at the end and never edits an earlier one; each
commit's `git diff --numstat HEAD~1 -- <this file>` deleted-lines column reads `0`.

## 25-01 Task 1 -- test_the_import_set_check_fires_on_a_planted_stray_import

Date: 2026-09-22. Executor: gsd-executor for plan 25-01, HEAD `6cdda0cb1b017b6ea43dca4ccab72399d085d3af` before the task.

`test_the_import_set_check_fires_on_a_planted_stray_import` was added to
`tests/test_demo1a_control_collectors.py`, first with no `pytest.raises` wrapper around its call to
`_assert_collector_import_set`, so it asserted the planted copy (the real module source plus one
appended stray import of `hayes_verify.demo1a_git_reader`) was allowlisted -- then run against the
tree as written.

Command:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_control_collectors.py -k "test_the_import_set_check_fires_on_a_planted_stray_import"

The runner's own summary line:

    1 failed, 4 deselected in 0.12s

The failing assertion, verbatim:

    >       assert direct == COLLECTOR_EXPECTED_FIRST_PARTY_IMPORTS, sorted(direct)
    E       AssertionError: ['hayes_verify.demo1a_evidence_acquisition', 'hayes_verify.demo1a_git_reader']
    E       assert {'hayes_verif...a_git_reader'} == frozenset({'h...acquisition'})
    E
    E         Extra items in the left set:
    E         'hayes_verify.demo1a_git_reader'

After the call was wrapped in `pytest.raises(AssertionError, match="demo1a_git_reader")`, the same
command read:

    1 passed, 4 deselected in 0.10s

## 25-01 Task 1 -- test_every_shipped_demo1a_module_is_reached_by_the_scanner (15 -> 16)

Date: 2026-09-22. Executor: gsd-executor for plan 25-01, HEAD `6cdda0cb1b017b6ea43dca4ccab72399d085d3af` before the task.

`src/hayes_verify/demo1a_control_collectors.py` was created as a skeleton (imports, `MODULE_NAME`,
`SCHEMA_VERSION`, `MODE` and a partial docstring only) while
`test_every_shipped_demo1a_module_is_reached_by_the_scanner` still pinned the module count at 15
and did not yet name `demo1a_control_collectors.py` in `expected_modules`, then run against the
tree as written.

Command:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_phase_governance.py -k test_every_shipped_demo1a_module_is_reached_by_the_scanner

The runner's own summary line:

    1 failed, 7 deselected in 0.15s

The failing assertion, verbatim:

    >       assert len(module_paths) == 15, sorted(p.name for p in module_paths)
    E       AssertionError: ['demo1a_adoption_manifest.py', 'demo1a_applicability_resolution.py', 'demo1a_checkpoint_ancestry.py', 'demo1a_contracts.py', 'demo1a_control_collectors.py', 'demo1a_evidence_acquisition.py', ...]
    E       assert 16 == 15
    E        +  where 16 = len([WindowsPath('C:/temp/standars/hayes-verify/src/hayes_verify/demo1a_adoption_manifest.py'), WindowsPath('C:/temp/stand...rol_collectors.py'), WindowsPath('C:/temp/standars/hayes-verify/src/hayes_verify/demo1a_evidence_acquisition.py'), ...])

After `expected_modules` gained `"demo1a_control_collectors.py"` and the pin was widened from `15`
to `16` (with the docstring's enumeration correspondingly widened), the same command read:

    1 passed, 7 deselected in 0.13s

## 25-02 Task 1 -- test_the_evaluator_import_set_check_fires_on_a_planted_stray_import

Date: 2026-09-22. Executor: gsd-executor for plan 25-02, HEAD `b16e107ac6` before the task.

`test_the_evaluator_import_set_check_fires_on_a_planted_stray_import` was added to
`tests/test_demo1a_control_evaluators.py`, first with no `pytest.raises` wrapper around its call to
`_assert_evaluator_import_set`, so it asserted the planted copy (the real module source plus one
appended stray import of `hayes_verify.demo1a_git_reader`) was allowlisted -- then run against the
tree as written.

Command:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_control_evaluators.py -k "test_the_evaluator_import_set_check_fires_on_a_planted_stray_import"

The runner's own summary line:

    1 failed, 24 deselected in 0.29s

The failing assertion, verbatim:

    >       assert direct == EVALUATOR_EXPECTED_FIRST_PARTY_IMPORTS, sorted(direct)
    E       AssertionError: ['hayes_verify.demo1a_evidence_acquisition', 'hayes_verify.demo1a_git_reader']
    E       assert {'hayes_verif...a_git_reader'} == frozenset({'h...acquisition'})
    E
    E         Extra items in the left set:
    E         'hayes_verify.demo1a_git_reader'

After the call was wrapped in `pytest.raises(AssertionError, match="demo1a_git_reader")`, the same
command read:

    1 passed, 24 deselected in 0.26s

## 25-02 Task 1 -- test_every_shipped_demo1a_module_is_reached_by_the_scanner (16 -> 17)

Date: 2026-09-22. Executor: gsd-executor for plan 25-02, HEAD `b16e107ac6` before the task.

`src/hayes_verify/demo1a_control_evaluators.py` was created (the full module, D25-01's chain still
empty pending Task 2) while `test_every_shipped_demo1a_module_is_reached_by_the_scanner` still
pinned the module count at 16 and did not yet name `demo1a_control_evaluators.py` in
`expected_modules`, then run against the tree as written.

Command:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_phase_governance.py -k test_every_shipped_demo1a_module_is_reached_by_the_scanner

The runner's own summary line:

    1 failed, 7 deselected in 0.11s

The failing assertion, verbatim:

    >       assert len(module_paths) == 16, sorted(p.name for p in module_paths)
    E       AssertionError: ['demo1a_adoption_manifest.py', 'demo1a_applicability_resolution.py', 'demo1a_checkpoint_ancestry.py', 'demo1a_contracts.py', 'demo1a_control_collectors.py', 'demo1a_control_evaluators.py', ...]
    E       assert 17 == 16

After `expected_modules` gained `"demo1a_control_evaluators.py"` and the pin was widened from `16`
to `17` (with the docstring's enumeration correspondingly widened), the same command read:

    1 passed, 7 deselected in 0.12s

## 25-02 Task 1 -- routing sweep (test_every_outcome_assigning_module_routes_absent_authority_through_the_fallback, test_the_routing_allowlist_is_the_measured_set)

Date: 2026-09-22. Executor: gsd-executor for plan 25-02, HEAD `b16e107ac6` before the task.

With `src/hayes_verify/demo1a_control_evaluators.py` on disk and `_ROUTING_ALLOWLIST` in
`tests/test_demo1a_profile_boundaries.py` not yet naming it, both tests were run against the tree
as written. (`-k "routing"` alone selects a different three tests, because the first test's own
name reads "routes", not "routing" -- both are named explicitly below.)

Command:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_profile_boundaries.py -k "test_every_outcome_assigning_module_routes_absent_authority_through_the_fallback or test_the_routing_allowlist_is_the_measured_set"

The runner's own summary line:

    2 failed, 21 deselected in 0.37s

The failing assertions, verbatim:

    >       assert _fallback_bypasses(_MODULE_DIR, names) == []
    E       AssertionError: assert ['demo1a_cont...valuators.py'] == []
    E
    E         Left contains one more item: 'demo1a_control_evaluators.py'

    >       assert set(flagged) == _ROUTING_ALLOWLIST
    E       AssertionError: assert {'demo1a_appl...onditions.py'} == frozenset({'d...nditions.py'})
    E
    E         Extra items in the left set:
    E         'demo1a_control_evaluators.py'

After `_ROUTING_ALLOWLIST` gained the `"demo1a_control_evaluators.py"` entry, the same command
read:

    2 passed, 21 deselected in 0.49s

## 25-02 Task 2 -- test_zero_records_yield_evidence_missing, test_a_declared_path_absent_yields_evidence_missing_with_the_path_in_detail

Date: 2026-09-22. Executor: gsd-executor for plan 25-02, HEAD `16f2dfb77b` before the task.

`_EVIDENCE_QUALITY_CHECKS` was temporarily emptied (its Task 1 state) while both tests, driving
`_defective_evidence_missing` and `_defective_evidence_missing_path` through
`evaluate_control_evidence`, were run against the tree as written.

Command:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_control_evaluators.py -k "test_zero_records_yield_evidence_missing or test_a_declared_path_absent_yields_evidence_missing_with_the_path_in_detail"

The runner's own summary line:

    2 failed, 23 deselected in 0.67s

The failing assertion, verbatim:

    >       assert result["control_result"]["rationale"]["condition_codes"] == [evaluators.EVIDENCE_MISSING]
    E       AssertionError: assert ['EVALUATION_...N_UNDECLARED'] == ['EVIDENCE_MISSING']
    E
    E         At index 0 diff: 'EVALUATION_CRITERION_UNDECLARED' != 'EVIDENCE_MISSING'

After `(EVIDENCE_MISSING, "_missing_evidence")` was added as the chain's sole entry, the same
command read:

    2 passed, 23 deselected in 0.21s

## 25-02 Task 2 -- test_disagreeing_records_yield_evidence_conflicting

Date: 2026-09-22. Executor: gsd-executor for plan 25-02, HEAD `16f2dfb77b` before the task.

`_EVIDENCE_QUALITY_CHECKS` carried only `(EVIDENCE_MISSING, "_missing_evidence")` while
`test_disagreeing_records_yield_evidence_conflicting`, driving `_defective_evidence_conflicting`
through `evaluate_control_evidence`, was run against the tree as written.

Command:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_control_evaluators.py -k "test_disagreeing_records_yield_evidence_conflicting"

The runner's own summary line:

    1 failed, 24 deselected in 0.24s

The failing assertion, verbatim:

    >       assert result["control_result"]["rationale"]["condition_codes"] == [
                evaluators.EVIDENCE_CONFLICTING
            ]
    E       AssertionError: assert ['EVALUATION_...N_UNDECLARED'] == ['EVIDENCE_CONFLICTING']
    E
    E         At index 0 diff: 'EVALUATION_CRITERION_UNDECLARED' != 'EVIDENCE_CONFLICTING'

After `(EVIDENCE_CONFLICTING, "_conflicting_evidence")` was appended to the chain, the same command
read:

    1 passed, 24 deselected in 0.19s

## 25-02 Task 2 -- test_records_below_the_minimum_yield_evidence_insufficient

Date: 2026-09-22. Executor: gsd-executor for plan 25-02, HEAD `16f2dfb77b` before the task.

`_EVIDENCE_QUALITY_CHECKS` carried `(EVIDENCE_MISSING, "_missing_evidence")` and
`(EVIDENCE_CONFLICTING, "_conflicting_evidence")` while
`test_records_below_the_minimum_yield_evidence_insufficient`, driving
`_defective_evidence_insufficient` through `evaluate_control_evidence`, was run against the tree
as written.

Command:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_control_evaluators.py -k "test_records_below_the_minimum_yield_evidence_insufficient"

The runner's own summary line:

    1 failed, 24 deselected in 0.25s

The failing assertion, verbatim:

    >       assert result["control_result"]["rationale"]["condition_codes"] == [
                evaluators.EVIDENCE_INSUFFICIENT
            ]
    E       AssertionError: assert ['EVALUATION_...N_UNDECLARED'] == ['EVIDENCE_INSUFFICIENT']
    E
    E         At index 0 diff: 'EVALUATION_CRITERION_UNDECLARED' != 'EVIDENCE_INSUFFICIENT'

After `(EVIDENCE_INSUFFICIENT, "_insufficient_evidence")` was appended to the chain, the same
command read (together with the non-ledger precedence test over the same fixture pair):

    2 passed, 23 deselected in 0.20s

## 25-02 Task 2 -- test_a_class_without_a_provider_yields_evidence_unsupported, test_unsupported_outranks_missing

Date: 2026-09-22. Executor: gsd-executor for plan 25-02, HEAD `16f2dfb77b` before the task.

`_EVIDENCE_QUALITY_CHECKS` carried `(EVIDENCE_MISSING, "_missing_evidence")`,
`(EVIDENCE_CONFLICTING, "_conflicting_evidence")` and `(EVIDENCE_INSUFFICIENT,
"_insufficient_evidence")` -- the chain still began at MISSING, with no UNSUPPORTED position --
while both tests, driving `_defective_evidence_unsupported` and
`_defective_precedence_unsupported_over_missing` through `evaluate_control_evidence`, were run
against the tree as written.

Command:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_control_evaluators.py -k "test_a_class_without_a_provider_yields_evidence_unsupported or test_unsupported_outranks_missing"

The runner's own summary line:

    2 failed, 23 deselected in 0.26s

The failing assertions, verbatim (both name `EVIDENCE_MISSING` where `EVIDENCE_UNSUPPORTED` was
expected, confirming the chain resolved MISSING before UNSUPPORTED existed):

    >       assert result["control_result"]["rationale"]["condition_codes"] == [
                evaluators.EVIDENCE_UNSUPPORTED
            ]
    E       AssertionError: assert ['EVIDENCE_MISSING'] == ['EVIDENCE_UNSUPPORTED']
    E
    E         At index 0 diff: 'EVIDENCE_MISSING' != 'EVIDENCE_UNSUPPORTED'

    >       assert result["control_result"]["rationale"]["condition_codes"] == [
                evaluators.EVIDENCE_UNSUPPORTED
            ]
    E       AssertionError: assert ['EVIDENCE_MISSING'] == ['EVIDENCE_UNSUPPORTED']
    E
    E         At index 0 diff: 'EVIDENCE_MISSING' != 'EVIDENCE_UNSUPPORTED'

After `(EVIDENCE_UNSUPPORTED, "_unsupported_evidence")` was inserted at the chain's head, the full
`tests/test_demo1a_control_evaluators.py` module read:

    25 passed in 3.58s

## 25-03 Task 1 -- test_an_unresolved_applicability_stops_before_the_evaluator

Date: 2026-09-22. Executor: gsd-executor for plan 25-03, HEAD `14a051c1762dd66d7a3a4ab024f99e4041ec9582` before the task.

`_is_resolved_applicable` was temporarily neutralised to `return True` unconditionally (ignoring its
`applicability` argument) -- D25-05's gate not yet existing -- while
`test_an_unresolved_applicability_stops_before_the_evaluator`, driving an
`APPLICABILITY_UNRESOLVED` record through `evaluate_control` with a call-counting stub installed
over all 21 `evaluator_ems_ctrl_*` globals, was run against the tree as written.

Command:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_control_evaluators.py -k "test_an_unresolved_applicability_stops_before_the_evaluator"

The runner's own summary line:

    1 failed, 31 deselected in 0.37s

The failing assertion, verbatim:

    >       assert tally[0] == 0
    E       assert 1 == 0

After `_is_resolved_applicable` was restored to the real gate (well-formed, `applicability ==
RESOLVER_APPLICABLE` and `code == RESOLVER_RESOLVED_APPLICABLE`), the full
`tests/test_demo1a_control_evaluators.py` module read:

    32 passed in 1.46s

## 25-03 Task 2 -- test_the_determinism_check_fires_on_an_unsorted_emission

Date: 2026-09-22. Executor: gsd-executor for plan 25-03, HEAD `7188418e1d7c218fea487566f446adc2ecb58435` before the task.

`test_the_determinism_check_fires_on_an_unsorted_emission` was first written asserting, under
`_ordered_results` monkeypatched to the identity, that the forward- and reversed-order runs'
`canonical_json_bytes` were **equal** -- the wrong direction, to observe the two byte strings
actually diverge -- then run against the tree as written (the real `_ordered_results` already
sorts `control_results` by `control_id`, from Task 1).

Command:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_control_evaluators.py -k "test_the_determinism_check_fires_on_an_unsorted_emission"

The runner's own summary line:

    1 failed, 34 deselected in 0.55s

The failing assertion, verbatim:

    >       assert contracts.canonical_json_bytes(forward_unsorted) == contracts.canonical_json_bytes(
                reversed_unsorted
            )
    E       assert b'{\n  "contr...  }\n  ]\n}\n' == b'{\n  "contr...  }\n  ]\n}\n'
    E
    E         At index 70 diff: b'\n' != b']'

After the assertion was inverted to its standing form (`!=` under the monkeypatch, `==` without
it), the full `tests/test_demo1a_control_evaluators.py` module read:

    35 passed in 2.24s

## 25-04 Task 1 -- test_an_evidence_quality_result_cites_the_record_ids_it_considered

Date: 2026-09-23. Author: orchestrator (gap closure, not a plan executor), HEAD
`ff067827e0` before the change.

Why this section exists. Phase 25's three plans all closed green, but a requirement-coverage
audit before ticking `EVALUATE-03` found its evidence-record-ID clause unproven. Every
`evidence_citations` assertion in `tests/test_demo1a_control_evaluators.py` read `== []`, and the
composed DEMO-1A run reaches none of them: all 21 controls stop at applicability before an
evaluator is invoked (D25-05), so each result carries empty citations by construction. The frozen
schema does not cover it either -- RESULT-02's `evidence_citations: {"minItems": 1}` fires only
under `if outcome in ["PASS", "FAIL"]`, and Phase 25 emits neither outcome by planner decision, so
that constraint is structurally unreachable here. The derivation at
`_build_control_result` (`sorted(set(usable_ids))`) was implemented and entirely untested.

`test_an_evidence_quality_result_cites_the_record_ids_it_considered` was added, then
`_build_control_result`'s derivation was neutralised in the already-final source
(`evidence_citations = sorted(set(usable_ids))` replaced by `evidence_citations = []`) and the
real command run against the tree in that state. This is the ledger's second sanctioned form --
observed failing while its check is neutralised -- not a pre-existence RED.

Command:

    ./.venv/Scripts/python.exe -m pytest tests/test_demo1a_control_evaluators.py -q \
        -p tests.aa4_suite_netblock \
        -k test_an_evidence_quality_result_cites_the_record_ids_it_considered

The runner's own summary line:

    1 failed, 35 deselected in 0.78s

The failing assertion, verbatim:

    >       assert control_result["evidence_citations"] == ["EV-0001", "EV-0002"]
    E       AssertionError: assert [] == ['EV-0001', 'EV-0002']
    E
    E         Right contains 2 more items, first extra item: 'EV-0001'
    E         Use -v to get more diff

The derivation was then restored -- verified byte-identical to
`git show HEAD:src/hayes_verify/demo1a_control_evaluators.py` -- and the whole module reran:

    36 passed in 9.86s

## 25-04 Task 2 -- test_repository_missing_paths_do_not_reach_other_class_bundles

Date: 2026-09-23. Author: orchestrator (gap closure of code-review finding CR-01), HEAD
`6558a36d05` before the change.

Unlike the Task 1 section above, this is a TRUE pre-existence RED: the defect was live in the
tree and the new test caught it. Nothing was neutralised.

The acquisition seam returns one repository-provider-scoped `missing_paths`.
`_class_evidence_bundle` already narrows `records` to each control's own `evidence_record_ids`,
but copied `missing_paths` into all 21 bundles verbatim.
`demo1a_control_evaluators._missing_evidence` fires on any non-empty `missing_paths`, so the two
`EMS_PLATFORM_EVIDENCE` controls -- which never touch the repository provider -- were judged
`EVIDENCE_MISSING` because of another provider's absent paths, with the rationale quoting
repository paths irrelevant to them.

Why no existing test caught it: every hand-built fixture bundle in
`tests/test_demo1a_control_evaluators.py` sets `missing_paths=()`, and the one end-to-end test that
runs all 21 real evaluators never inspects `condition_codes`. It is masked in the live DEMO-1A run
only because D25-05 stops every control at applicability before an evaluator is invoked; it would
fire as soon as applicability resolution changes in a later phase.

Command:

    ./.venv/Scripts/python.exe -m pytest tests/test_demo1a_control_collectors.py -q \
        -p tests.aa4_suite_netblock \
        -k test_repository_missing_paths_do_not_reach_other_class_bundles

The runner's own summary line:

    1 failed, 14 deselected in 2.53s

The failing assertion, verbatim:

    >           assert tuple(bundle["missing_paths"]) == (), (
                    bundle["control_id"],
                    bundle["evidence_source_class"],
                )
    E           AssertionError: ('EMS-CTRL-022', 'EMS_PLATFORM_EVIDENCE')
    E           assert ('declared/but/absent.json',) == ()
    E
    E             Left contains one more item: 'declared/but/absent.json'
    E             Use -v to get more diff

The fix narrows `missing_paths` to `_REPOSITORY_EVIDENCE_CLASS`, the same way `records` is already
narrowed. That class token is a pinned local literal (OQ1 forbids importing a vocabulary module
here), held to `acquisition.ACQUIRED_EVIDENCE_SOURCE_CLASSES` by
`test_the_repository_evidence_class_token_agrees_with_the_acquisition_seam` so it cannot drift.

After the fix, `tests/test_demo1a_control_collectors.py` read:

    16 passed in 12.12s

## 25-04 correction -- the function named in the 25-04 Task 1 section does not exist

Date: 2026-09-23. Author: orchestrator. Recorded here rather than by editing the Task 1 section,
because this ledger is append-only (D25-06) and a correction is not licence to rewrite an earlier
observation.

The `## 25-04 Task 1` section above, and the comment and docstring of
`test_an_evidence_quality_result_cites_the_record_ids_it_considered`, name the function
`_build_control_result`. **No such function exists.** The real name is `_control_result_of`
(`src/hayes_verify/demo1a_control_evaluators.py:539`). The error is mine, introduced when the
section was written; it was found by the phase-25 code review as finding IN-01.

Nothing about the observation itself changes: the derivation that was neutralised, the command,
the summary line and the failing assertion are all exactly as recorded. Only the function's name
was written wrongly. The test-side comment and docstring have been corrected in the tree; this
note stands as the correction for the ledger section, which is not edited.

## 25-04 Task 3 -- test_no_phase_twenty_five_module_carries_a_bare_assert

Date: 2026-09-23. Author: orchestrator (gap closure of code-review finding WR-01), HEAD
`7334da6986` before the change.

A true pre-existence RED, like Task 2: the defect was live and the new test caught it.

`demo1a_control_collectors.py` carried a bare `assert len(CONTROL_BINDINGS) == 21` in production
code. An `assert` statement is stripped under an optimised interpreter, so a load-bearing pin
written as one is not enforced at all -- the doctrine `demo1a_profile_ancestry._require_cardinality`
already documents as IN-06, and which the sibling `demo1a_control_evaluators.py` already follows
(zero `ast.Assert` nodes). Present-day impact is low, since CLAUDE.md pins interpreter invocation
without `-O`, but the inconsistency is real and nothing prevented it returning.

Command:

    ./.venv/Scripts/python.exe -m pytest tests/test_demo1a_control_collectors.py -q         -p tests.aa4_suite_netblock         -k test_no_phase_twenty_five_module_carries_a_bare_assert

The runner's own summary line:

    1 failed, 16 deselected in 0.59s

The failing assertion, verbatim:

    E           AssertionError: ('demo1a_control_collectors.py', [99])
    E           assert [99] == []
    E
    E             Left contains one more item: 99
    E             Use -v to get more diff

The fix replaces the assert with `_require_binding_cardinality`, raising
`ControlBindingCardinalityError`, mirroring `_require_cardinality`'s shape. It is a function
rather than an inline `if` so that rejection can be proven to fire:
`test_the_binding_cardinality_pin_rejects_a_short_and_a_long_table` drives it with a 20-entry and
a 22-entry table, mirroring the negative control `test_demo1a_profile_ancestry.py` already gives
for `PathSetCardinalityError`. A pin with no negative control is not a control.

After the fix, `tests/test_demo1a_control_collectors.py` read:

    18 passed in 12.53s

and the module measured 0 `ast.Assert` nodes.
