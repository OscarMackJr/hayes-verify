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
