# Phase 26 RED observations

This file is Phase 26's record of every negative control observed failing before its production
code existed or while its check was neutralised: for each task that adds one, the command, the
test runner's own summary line, and one failing assertion verbatim.

The file is append-only, mirroring `25-RED-OBSERVATIONS.md`. A later task adds a dated
`## 26-NN Task M -- <test names>` section at the end and never edits an earlier one; each commit's
`git diff --numstat HEAD~1 -- <this file>` deleted-lines column reads `0`.

## 26-02 Task 1 -- the writer's full control battery, collection RED

Date: 2026-09-23. Executor: gsd-executor for plan 26-02, HEAD `98a6ab1ab8` before the task.

`tests/test_demo1a_assessment_package_writer.py` was created importing
`hayes_verify.demo1a_assessment_package_writer` (which does not exist yet), then run against the
tree as written.

Command:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_assessment_package_writer.py

The runner's own summary line:

    1 error in 0.35s

The collection error, verbatim:

    =================================== ERRORS ====================================
    _______ ERROR collecting tests/test_demo1a_assessment_package_writer.py _______
    ImportError while importing test module 'C:\temp\standars\hayes-verify\tests\test_demo1a_assessment_package_writer.py'.
    Hint: make sure your test modules/packages have valid Python names.
    Traceback:
    C:\Users\OMack\AppData\Local\Programs\Python\Python312\Lib\importlib\__init__.py:90: in import_module
        return _bootstrap._gcd_import(name[level:], package, level)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    tests\test_demo1a_assessment_package_writer.py:27: in <module>
        from hayes_verify import demo1a_assessment_package_writer as writer
    E   ImportError: cannot import name 'demo1a_assessment_package_writer' from 'hayes_verify' (C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py)
    =========================== short test summary info ===========================
    ERROR tests/test_demo1a_assessment_package_writer.py
    !!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!

RED is attributable entirely to the writer module being absent -- no other collection or
assertion failure is present.

## 26-02 Task 2 -- GREEN: the confined atomic writer

Date: 2026-09-23. Executor: gsd-executor for plan 26-02, HEAD `53adc1ac3e` before the task.

`src/hayes_verify/demo1a_assessment_package_writer.py` was created implementing `seal_package`,
`_confined_target`, `_is_reparse_link`, `_atomic_write_bytes` and the seven named refusal codes
exactly as this plan's `<the_chosen_mechanism>` specifies, then run against the same battery.

Command:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_assessment_package_writer.py tests/test_lint_line_length_regression.py

The runner's own summary line:

    2 failed, 29 passed in 9.86s

All 23 tests in `tests/test_demo1a_assessment_package_writer.py` passed on the first real run
after the writer module was written -- no debugging iteration was needed. The 2 failures are
`tests/test_lint_line_length_regression.py::test_no_tracked_python_file_carries_an_over_length_line`
and `::test_the_gate_surface_and_the_ruff_config_reach_agree`, both pre-existing and unrelated to
this plan's files (DI-25-03, `.claude/hooks/*.py` ungated; a single-token carve-out drift in
`demo1a_reconciliation.py` and `test_demo1a_evidence_acquisition.py`, neither a Phase 26 file) --
this is the same "2 failed, 6 passed" baseline CLAUDE.md and this plan's dispatch both name,
widened here only by the 23 new tests this plan's own file adds (6 -> 29 passed, 2 -> 2 failed,
unchanged).

`./.venv/Scripts/python.exe -m ruff check src/hayes_verify/demo1a_assessment_package_writer.py
tests/test_demo1a_assessment_package_writer.py` read `All checks passed!`. Neither file carries a
carriage return. `git diff --quiet -- pyproject.toml` exits 0.

## 26-02 Task 3 -- RED at 18 before widening PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS

Date: 2026-09-23. Executor: gsd-executor for plan 26-02, HEAD `34e23da1b6` before the task.

`src/hayes_verify/demo1a_profile_ancestry.py`'s `PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS`
frozenset gained the two writer-plan paths
(`src/hayes_verify/demo1a_assessment_package_writer.py`,
`tests/test_demo1a_assessment_package_writer.py`) while its own `_require_cardinality(...)` call
still read the literal `18`, then the module was imported once against the tree as written.

Command:

    ./.venv/Scripts/python.exe -c "from hayes_verify import demo1a_profile_ancestry"

The raise, verbatim:

    Traceback (most recent call last):
      File "<string>", line 1, in <module>
      File "C:\temp\standars\hayes-verify\src\hayes_verify\demo1a_profile_ancestry.py", line 225, in <module>
        _require_cardinality(
      File "C:\temp\standars\hayes-verify\src\hayes_verify\demo1a_profile_ancestry.py", line 124, in _require_cardinality
        raise PathSetCardinalityError(f"{name} holds {len(paths)} paths, expected {expected}")
    hayes_verify.demo1a_profile_ancestry.PathSetCardinalityError: PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS holds 20 paths, expected 18

After the cardinality literal was bumped from `18` to `20` in
`demo1a_profile_ancestry.py`, and `tests/test_demo1a_profile_ancestry.py`'s two
`assert len(declared) == 18` pins were bumped to `== 20`, the same import command exits cleanly
and `tests/test_demo1a_profile_ancestry.py` plus
`tests/test_demo1a_assessment_package_writer.py` both pass.

## 26-03 Task 1 -- the entry point's composition, refusal and pin tests, collection RED

Date: 2026-09-23. Executor: gsd-executor for plan 26-03, HEAD `de2bf94cc9` before the task.

`tests/test_demo1a_run_entrypoint.py` was written in full first (composition, dual-output,
refusal-shortcut, byte-unchanged-pin and run_id tests), then `src/hayes_verify/
demo1a_run_entrypoint.py` was moved out of the tree and the file was run against the tree as
written, to observe a genuine collection RED before the module was restored and committed.

Command:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_run_entrypoint.py

The runner's own summary line:

    1 error in 0.74s

The collection error, verbatim:

    =================================== ERRORS ====================================
    ____________ ERROR collecting tests/test_demo1a_run_entrypoint.py _____________
    ImportError while importing test module 'C:\temp\standars\hayes-verify\tests\test_demo1a_run_entrypoint.py'.
    Hint: make sure your test modules/packages have valid Python names.
    Traceback:
    C:\Users\OMack\AppData\Local\Programs\Python\Python312\Lib\importlib\__init__.py:90: in import_module
        return _bootstrap._gcd_import(name[level:], package, level)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    tests\test_demo1a_run_entrypoint.py:42: in <module>
        from hayes_verify import demo1a_run_entrypoint as entrypoint
    E   ImportError: cannot import name 'demo1a_run_entrypoint' from 'hayes_verify' (C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py)
    =========================== short test summary info ===========================
    ERROR tests/test_demo1a_run_entrypoint.py
    !!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!

RED is attributable entirely to the entry-point module being absent -- no other collection or
assertion failure is present. After the module was restored, the same command read
`11 passed, 1 skipped in 28.01s` on the first real run -- the one skip is
`test_the_byte_unchanged_pin_fires_on_a_revision_where_those_files_differed`'s own explicit-reason
leg, both `cli.py` and `orchestration.py` having been introduced in this repository's root commit
and never touched since.

## 26-03 Task 2 -- GREEN: the composed entry point and its module-execution surface

Date: 2026-09-23. Executor: gsd-executor for plan 26-03, HEAD `764bfe241e` before the task.

`src/hayes_verify/demo1a_run_entrypoint.py` was created implementing `run_assessment`, `main`,
`build_run_id`, `build_input_digest`, `build_fixture_providers` and the four named exit codes,
composing `demo1a_target_resolution.require_resolved_target`, `demo1a_profile_consumption_gate.
require_consumable_profile`, `demo1a_control_collectors.assemble_control_evidence`,
`demo1a_control_evaluators.evaluate_every_control`/`run_status_of` and plan 26-02's
`demo1a_assessment_package_writer.seal_package`, then run against the same battery.

Command:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_run_entrypoint.py tests/test_lint_line_length_regression.py

The runner's own summary line:

    2 failed, 17 passed, 1 skipped in 38.09s

All 11 runnable tests in `tests/test_demo1a_run_entrypoint.py` passed (plus the one explicit-reason
skip) on the first real run after the module was written -- no debugging iteration was needed. The
2 failures are `tests/test_lint_line_length_regression.py::
test_no_tracked_python_file_carries_an_over_length_line` and
`::test_the_gate_surface_and_the_ruff_config_reach_agree`, both pre-existing and unrelated to this
plan's files (DI-25-03, `.claude/hooks/*.py` ungated) -- the same "2 failed, 6 passed" baseline
26-02-SUMMARY.md and this plan's dispatch both name, widened here only by the 12 new tests this
plan's own file adds (6 -> 17 passed, plus the 1 skip; 2 -> 2 failed, unchanged).

`./.venv/Scripts/python.exe -m ruff check src/hayes_verify/demo1a_run_entrypoint.py
tests/test_demo1a_run_entrypoint.py` initially reported one `UP017` finding (`datetime.now(
timezone.utc)` in `default_clock`); fixed by importing `UTC` directly rather than `timezone.utc`,
after which `All checks passed!`. Neither file carries a carriage return. `git diff --quiet --
pyproject.toml` exits 0. `./.venv/Scripts/python.exe -m hayes_verify.demo1a_run_entrypoint --help`
exits 0. `git diff --quiet 0e49dc43a7dc79f74b7e582b3a3f1a99187c2c9d -- src/hayes_verify/cli.py
src/hayes_verify/orchestration.py` exits 0.

## 26-03 Task 3 -- RED at 20 before widening PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS

Date: 2026-09-23. Executor: gsd-executor for plan 26-03, HEAD `06dd636c9b` before the task.

`src/hayes_verify/demo1a_profile_ancestry.py`'s `PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS`
frozenset gained the two entry-point-plan paths
(`src/hayes_verify/demo1a_run_entrypoint.py`, `tests/test_demo1a_run_entrypoint.py`) while its own
`_require_cardinality(...)` call still read the literal `20`, then the module was imported once
against the tree as written.

Command:

    ./.venv/Scripts/python.exe -c "from hayes_verify import demo1a_profile_ancestry"

The raise, verbatim:

    Traceback (most recent call last):
      File "<string>", line 1, in <module>
      File "C:\temp\standars\hayes-verify\src\hayes_verify\demo1a_profile_ancestry.py", line 227, in <module>
        _require_cardinality(
      File "C:\temp\standars\hayes-verify\src\hayes_verify\demo1a_profile_ancestry.py", line 124, in _require_cardinality
        raise PathSetCardinalityError(f"{name} holds {len(paths)} paths, expected {expected}")
    hayes_verify.demo1a_profile_ancestry.PathSetCardinalityError: PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS holds 22 paths, expected 20

After the cardinality literal was bumped from `20` to `22` in `demo1a_profile_ancestry.py`, and
`tests/test_demo1a_profile_ancestry.py`'s four `== 20` pins (the one the plan named plus the three
26-02 discovered: `test_the_phase_24_to_27_declared_path_set_names_the_phase_24_surface`,
`test_the_phase_24_declared_paths_carry_no_escaping_shape`, and both
`test_the_path_set_cardinality_pins_survive_optimisation` and
`test_the_cardinality_pin_fires_on_a_planted_short_set`'s own real-sets-tuple literal) were bumped
to `== 22`, the same import command exits cleanly.

An orchestrator-level stall interrupted this task after the RED observation above but before the
GREEN re-verification, commit and SUMMARY: the watchdog killed the executor mid-run during a
foreground `pytest` invocation over `tests/test_demo1a_profile_ancestry.py` (48 tests, historically
~341s for plan 26-02, over half the 600s silence budget) together with
`tests/test_demo1a_run_entrypoint.py`. The resuming executor re-ran the same battery with
`run_in_background: true` and polled the redirected output file rather than the foreground process;
its own summary line is recorded below.
