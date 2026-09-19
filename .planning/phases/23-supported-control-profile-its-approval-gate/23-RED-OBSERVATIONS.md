# Phase 23 RED observations

This file is Phase 23's record of every negative control observed failing before its production
code existed or while its check was neutralised: for each task that adds one, the command, the
test runner's own summary line, one failing assertion verbatim and, for a load-bearing leg, every
scratch-plugin run with its install line. The scratch plugins live only in the executor's session
scratchpad, never in this repository.

The file is append-only (23-01-PLAN.md override 34). A later task adds a dated
`## 23-NN Task M -- <test names>` section at the end and never edits an earlier one; each commit's
`git show --format= --numstat HEAD -- <this file>` deleted-lines column reads `0`.

## 23-01 Task 1 -- tracer items

Date: 2026-09-19. Executor: gsd-executor for plan 23-01, HEAD `37be01906e` before the task.

The eleven Task 1 items were written in `tests/test_demo1a_profile_conditions.py` before
`src/hayes_verify/demo1a_profile_conditions.py` existed, and the file was run against the tree
with the module absent.

Command:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_profile_conditions.py

The runner's own summary line:

    1 error in 0.31s

The failing collection, verbatim:

    E   ImportError: cannot import name 'demo1a_profile_conditions' from 'hayes_verify' (C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py)

**Measured against pre-registered (override 13).** The plan pre-registered `1 error` naming
`ModuleNotFoundError` for `hayes_verify.demo1a_profile_conditions`. The count matches: `1 error`,
a collection error, caused by the absent module. The exception label differs: the test file's
`from hayes_verify import demo1a_profile_conditions as conditions` form makes the runner report
`ImportError: cannot import name ...`, the error Python raises for a `from package import name`
whose submodule cannot be found. The test was not edited to make the label match. The cause was
corroborated separately, without the test runner, by importing the dotted module path:

    ./.venv/Scripts/python.exe -c "import hayes_verify.demo1a_profile_conditions"

which exited 1 with its last line:

    ModuleNotFoundError: No module named 'hayes_verify.demo1a_profile_conditions'

After the module was written, the same command over the test file together with
`tests/test_demo1a_phase_governance.py` (module pin moved 8 to 9) read:

    19 passed in 0.40s
