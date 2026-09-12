# Phase 17 -- RED Observations

This file collects RED-first evidence for tests in this phase that assert a behavior before the
code that satisfies it exists. Sections are appended in the order the underlying work happened;
earlier sections are historical record and are not edited by later ones.

## Plan 17-01 Task 2 -- the closure walker fires on a synthetic importer (D17-05 test 1, D17-07)

**Context.** `tests/test_demo0_execution_path_reconciliation.py::
test_the_closure_walker_fires_on_a_synthetic_importer` asserts that
`assert_closure_avoids_forbidden` (built on `m.forbidden_closure_reach`) actually raises when a
synthetic `hayes_verify` tree's `orchestration.py` imports one of the three
`FORBIDDEN_CLOSURE_PREFIXES` targets (`hayes_verify.evaluator_registry`,
`hayes_verify.evaluator_families`, `hayes_verify.pilots`). Before trusting that assertion inside
pytest, `observe_closure_red(prefix)` was run directly (uncaught) for each of the three prefixes,
per the plan's own instruction, to observe the real `AssertionError` fire and name the right
module.

**RED command, run once per prefix, before the parametrized test was trusted:**

```
./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0,'tests'); import test_demo0_execution_path_reconciliation as t; t.observe_closure_red('hayes_verify.evaluator_registry')"; echo "EXIT=$?"
./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0,'tests'); import test_demo0_execution_path_reconciliation as t; t.observe_closure_red('hayes_verify.evaluator_families')"; echo "EXIT=$?"
./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0,'tests'); import test_demo0_execution_path_reconciliation as t; t.observe_closure_red('hayes_verify.pilots')"; echo "EXIT=$?"
```

**RED output, verbatim (`hayes_verify.evaluator_families`):**

```
Traceback (most recent call last):
  File "<string>", line 5, in <module>
  File "C:\temp\standars\hayes-verify\tests\test_demo0_execution_path_reconciliation.py", line 132, in observe_closure_red
    assert_closure_avoids_forbidden(closure)
  File "C:\temp\standars\hayes-verify\tests\test_demo0_execution_path_reconciliation.py", line 78, in assert_closure_avoids_forbidden
    raise AssertionError(f"closure reaches forbidden module(s): {sorted(hits)}")
AssertionError: closure reaches forbidden module(s): ['hayes_verify.evaluator_families', 'hayes_verify.evaluator_families.github_branch_policy']
EXIT=1
```

**RED output, verbatim (`hayes_verify.evaluator_registry`):**

```
Traceback (most recent call last):
  File "<string>", line 5, in <module>
  File "C:\temp\standars\hayes-verify\tests\test_demo0_execution_path_reconciliation.py", line 132, in observe_closure_red
    assert_closure_avoids_forbidden(closure)
  File "C:\temp\standars\hayes-verify\tests\test_demo0_execution_path_reconciliation.py", line 78, in assert_closure_avoids_forbidden
    raise AssertionError(f"closure reaches forbidden module(s): {sorted(hits)}")
AssertionError: closure reaches forbidden module(s): ['hayes_verify.evaluator_registry']
EXIT=1
```

**RED output, verbatim (`hayes_verify.pilots`):**

```
Traceback (most recent call last):
  File "<string>", line 5, in <module>
  File "C:\temp\standars\hayes-verify\tests\test_demo0_execution_path_reconciliation.py", line 132, in observe_closure_red
    assert_closure_avoids_forbidden(closure)
  File "C:\temp\standars\hayes-verify\tests\test_demo0_execution_path_reconciliation.py", line 78, in assert_closure_avoids_forbidden
    raise AssertionError(f"closure reaches forbidden module(s): {sorted(hits)}")
AssertionError: closure reaches forbidden module(s): ['hayes_verify.pilots', 'hayes_verify.pilots.orchestration']
EXIT=1
```

Each run's exit code is `1` (non-zero, an uncaught `AssertionError`), and each traceback's final
line names the correct offending module(s) for its prefix -- the closure check is not vacuous: it
genuinely fires when a synthetic importer reaches a forbidden prefix, rather than trivially passing
because nothing was ever wired up to test it.

**Fix applied.** No fix was needed -- this is the phase's own new module and test, not a
regression. `m.forbidden_closure_reach` and `assert_closure_avoids_forbidden` already existed as
written in Task 1 and were correct on first measurement; this RED capture is the required
non-vacuity proof for D17-05, not a bug repair.

**GREEN command, run after the RED capture above (full file, including the parametrized pytest
form of the same three cases):**

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_execution_path_reconciliation.py --basetemp=.pytest-temp-17
```

**GREEN output:** `14 passed` (see `17-01-SUMMARY.md` for the full verification run, including the
subsequent `tests/test_demo0_*.py` sweep at 388 passed).

## Plan 17-03 Task 3 -- mutation-kill harness, M17-01/M17-02/M17-04 (D17-06, D17-10, D17-12)

**Context.** `tests/test_demo0_execution_path_reconciliation_mutation_kills.py` declares nine
named mutants (M17-01..M17-09). Before trusting any killer, three representative mutants --
M17-01 (D17-06's citation-completeness check), M17-02 (D17-10's one-flag mode isolation) and
M17-04 (D17-12's first no-inert-answer question, Q1) -- were each observed RED via `observe_red`,
per the plan's own instruction.

**RED commands, run once per mutant, before `test_every_declared_mutant_is_killed_by_its_named_
control` was trusted:**

```
./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0,'tests'); import test_demo0_execution_path_reconciliation_mutation_kills as k; k.observe_red('M17-01')"; echo "EXIT=$?"
./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0,'tests'); import test_demo0_execution_path_reconciliation_mutation_kills as k; k.observe_red('M17-02')"; echo "EXIT=$?"
./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0,'tests'); import test_demo0_execution_path_reconciliation_mutation_kills as k; k.observe_red('M17-04')"; echo "EXIT=$?"
```

**RED output, verbatim (M17-01 -- `_semantic_contradictions` with its citation check dropped):**

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
  File "C:\temp\standars\hayes-verify\tests\test_demo0_execution_path_reconciliation_mutation_kills.py", line 553, in observe_red
    killer()
  File "C:\temp\standars\hayes-verify\tests\test_demo0_execution_path_reconciliation.py", line 751, in test_an_answer_without_a_citation_is_refused
    assert any(msg.startswith("answer Q1 carries no citation") for msg in problems), (
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: citation-missing contradiction not raised; problems=['published_gap differs from derive_gap_items(answers, ...)']
EXIT=1
```

**RED output, verbatim (M17-02 -- `_admits_evaluator_code` ignoring `mode`, admitting CANDIDATE
under `PUBLISHED_GAP_MODE`):**

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
  File "C:\temp\standars\hayes-verify\tests\test_demo0_execution_path_reconciliation_mutation_kills.py", line 553, in observe_red
    killer()
  File "C:\temp\standars\hayes-verify\tests\test_demo0_execution_path_reconciliation.py", line 903, in test_candidate_isolation_holds_for_the_conclusion_and_gap
    m._admits_evaluator_code(
AssertionError: CANDIDATE must never be admitted under PUBLISHED_GAP_MODE
EXIT=1
```

**RED output, verbatim (M17-04 -- `derive_gap_items` never emitting `GAP-Q1`):**

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
  File "C:\temp\standars\hayes-verify\tests\test_demo0_execution_path_reconciliation_mutation_kills.py", line 553, in observe_red
    killer()
  File "C:\temp\standars\hayes-verify\tests\test_demo0_execution_path_reconciliation_mutation_kills.py", line 204, in test_flipping_any_single_answer_changes_the_conclusion_or_gap
    assert flipped_result != live_baseline, answer["question_id"]
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: Q1
EXIT=1
```

Each run's exit code is `1` (non-zero, an uncaught `AssertionError`), and each traceback's final
line is the killer's own assertion firing against the named defect -- none is vacuous.

**Fix applied.** No fix was needed -- these are the phase's own new mutants and killers, not a
regression. Every attribute swapped (`_semantic_contradictions`, `_admits_evaluator_code`,
`derive_gap_items`) already existed as written in Task 1/Task 2 and was correct on first
measurement; these RED captures are the required non-vacuity proof for D17-06/D17-10/D17-12, not
a bug repair.

**GREEN command, run after the three RED captures above (full mutation-kill file, all nine
mutants, the reachability test, the restore-attribute test, and the ledger-match test):**

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_execution_path_reconciliation_mutation_kills.py --basetemp=.pytest-temp-17
```

**GREEN output:** `5 passed` (`test_flipping_any_single_answer_changes_the_conclusion_or_gap`,
`test_each_answer_predicate_reaches_every_value`, `test_every_declared_mutant_is_killed_by_its_
named_control`, `test_the_harness_restores_every_swapped_attribute`,
`test_the_mutation_ledger_matches_the_registry` -- see `17-03-SUMMARY.md` for the full
verification run, including the subsequent `tests/test_demo0_*.py` sweep).

## Plan 17-04 Task 2 -- the name-confinement guard fires on a planted name (D17-14)

**Context.** `tests/test_demo0_external_target_criteria.py::observe_confinement_red` calls
`build_planted_artifacts()[0]` (a copy of the committed criteria artifact with the name "Telerik"
appended to `criteria[0].evidence_needed_for_demo1`, a field outside `not_authorized_by_roadmap_
mention`'s own entries) and asserts `name_confinement_violations(...)` returns `[]`. Before
trusting `test_a_roadmap_name_anywhere_else_in_the_artifact_is_refused`, `observe_confinement_red()`
was run directly (uncaught), per the plan's own instruction, to observe the guard's real
`AssertionError` fire on the planted name.

**RED command, run once, before the pytest-collected test was trusted:**

```
./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0,'tests'); import test_demo0_external_target_criteria as t; t.observe_confinement_red()"; echo "EXIT=$?"
```

**RED output, verbatim:**

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
  File "C:\temp\standars\hayes-verify\tests\test_demo0_external_target_criteria.py", line 202, in observe_confinement_red
    assert violations == [], violations
           ^^^^^^^^^^^^^^^^
AssertionError: ["$.criteria[0].evidence_needed_for_demo1: matches the pattern for name 'Telerik': 'a recorded repository identity and ownership showing the target is not part of the EMS or Hayes development baseline Telerik'"]
EXIT=1
```

The exit code is `1` (non-zero, an uncaught `AssertionError`), and the traceback's final line names
the exact planted path (`$.criteria[0].evidence_needed_for_demo1`) and the exact name pattern
that matched (`'Telerik'`) -- the confinement check is not vacuous: it genuinely fires when a
roadmap-mentioned name is planted outside its own exclusion-list entry, rather than trivially
passing because nothing was ever wired up to test it.

**Fix applied.** No fix was needed -- this is the phase's own new module and test, not a
regression. `name_confinement_violations` already existed as written in Task 1 and was correct on
first measurement; this RED capture is the required non-vacuity proof for D17-14, not a bug
repair.

**GREEN command, run after the RED capture above (full file, all 14 tests, including the
parametrized-by-loop form of the same planted-artifact cases inside
`test_a_roadmap_name_anywhere_else_in_the_artifact_is_refused`):**

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_external_target_criteria.py --basetemp=.pytest-temp-17
```

**GREEN output:** `14 passed` (see `17-04-SUMMARY.md` for the full verification run, including the
subsequent `tests/test_demo0_*.py` sweep).
