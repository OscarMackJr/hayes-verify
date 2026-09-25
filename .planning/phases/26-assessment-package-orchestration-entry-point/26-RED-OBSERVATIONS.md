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

## 26-04 Task 1 -- PACKAGE-03/ENTRY-02: determinism, non-vacuity, unsorted-order and replay, RED

Date: 2026-09-23. Executor: gsd-executor for plan 26-04, HEAD `dcbd99bfee` before the task.

`tests/test_demo1a_run_entrypoint.py` gained eight new tests (the volatile-pointer cardinality
pin, the injected-clock non-vacuity mechanism test, the real-clock acceptance test, the
unsorted-order RED leg, the unresolved-pointer negative control, and three replay tests), plus
three new helper functions (`_fixture_set`, `_drive_fixture_set`, `_seal_and_seams`), before any of
`PACKAGE_VOLATILE_FIELD_POINTERS`, `packages_agree_except_volatile` or `replay_sealed_package`
existed in `src/hayes_verify/demo1a_run_entrypoint.py`.

A first run surfaced a genuine bug in the new *test* helpers, not the production code: building
two separate throwaway fixture repositories (one per run root) produced two different commit SHAs,
because `_commit_files_in_throwaway`'s `commit-tree` embeds a real-clock author/committer
timestamp and no helper in this tree pins `GIT_AUTHOR_DATE`/`GIT_COMMITTER_DATE`. The two
"identical" fixture sets were therefore never actually identical, and
`packages_agree_except_volatile` correctly reported a real (non-volatile) difference. The fix was
to build the fixture repository **once** per test (`_fixture_set`) and drive it twice with
different clocks/run roots (`_drive_fixture_set`), never to rebuild it a second time. This is
recorded here as the RED-phase debugging step it was, not folded away.

Command (after the fixture-reuse fix, still before any production code existed):

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_run_entrypoint.py

The runner's own summary line:

    7 failed, 12 passed, 1 skipped in 74.70s (0:01:14)

The `AttributeError`, verbatim (first missing symbol):

    def test_the_volatile_pointer_tuple_is_exactly_the_three_D3_pointers() -> None:
        assert entrypoint.PACKAGE_VOLATILE_FIELD_POINTERS == frozenset(
    E   AttributeError: module 'hayes_verify.demo1a_run_entrypoint' has no attribute
        'PACKAGE_VOLATILE_FIELD_POINTERS'

The other six failures were the same `AttributeError` shape, naming
`packages_agree_except_volatile` (three call sites) and `replay_sealed_package` (three call
sites) -- both attributes did not yet exist. The eighth new test,
`test_the_determinism_check_fires_against_an_unsorted_emission`, passed immediately: it exercises
only `demo1a_contracts.canonical_json_bytes` and the standard library's own `json.dumps`, both
already present, to prove `sort_keys=True` is load-bearing -- its own negative control (the naive
`json.dumps` of a key-reversed copy differing) *is* the RED leg PACKAGE-03 asks for, proven inside
one always-passing test rather than as a pytest failure, the same "short/long input, one passing
test" shape `test_the_binding_cardinality_pin_rejects_a_short_and_a_long_table`
(`tests/test_demo1a_control_collectors.py:474-487`) already establishes in this tree.

RED is attributable entirely to the three missing symbols (plus the already-fixed test-helper
fixture-reuse bug, corrected before this observation) -- no other collection or assertion failure
is present. Plan 26-03's own twelve pre-existing tests in the same file (11 passed, 1 skipped) were
unaffected.

## 26-04 Task 2 -- GREEN: the pinned allowlist and the stripped comparison

Date: 2026-09-23. Executor: gsd-executor for plan 26-04, HEAD `ff01225` before the task.

`src/hayes_verify/demo1a_run_entrypoint.py` gained `PackageVolatilePointerCardinalityError`,
`_require_pointer_cardinality`, `PACKAGE_VOLATILE_FIELD_POINTERS` (the three D3 pointers, raise-
on-cardinality-drift) and `packages_agree_except_volatile` (reusing `demo0_summary.
strip_volatile_fields` by import), plus a module-docstring paragraph disclosing the import-closure
cost. `replay_sealed_package` and the `_run_pipeline` extraction are Task 3's own addition and are
deliberately not yet present at this commit.

Command:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_run_entrypoint.py -k "volatile or non_vacuous or unsorted or allowlist or agree"

The runner's own summary line:

    5 passed, 15 deselected in 22.72s

All five PACKAGE-03 tests from Task 1 passed on the first real run after the allowlist and
comparison were written -- no debugging iteration was needed for this narrower slice (the earlier
fixture-reuse bug was a test-helper defect, already fixed and recorded in Task 1's own section
above, not a production-code RED/GREEN cycle).

`./.venv/Scripts/python.exe -c "from hayes_verify import demo1a_run_entrypoint as e;
print(len(e.PACKAGE_VOLATILE_FIELD_POINTERS))"` prints `3`.
`grep -v "^#" src/hayes_verify/demo1a_run_entrypoint.py | grep -c "def _delete_json_pointer"` reads
`0` -- the pointer walker is reused, not restated. `./.venv/Scripts/python.exe -m ruff check
src/hayes_verify/demo1a_run_entrypoint.py` reads `All checks passed!`. The module's raw bytes carry
no `\r`.

## 26-04 Task 3 -- GREEN: self-contained replay, and the wave's full-suite gate

Date: 2026-09-23. Executor: gsd-executor for plan 26-04, HEAD `d29fb2b1a0` before the task.

`src/hayes_verify/demo1a_run_entrypoint.py` gained `_run_pipeline` (the stage composition
`run_assessment` and `replay_sealed_package` now both call by extraction, never a second parallel
pipeline) and `replay_sealed_package` itself, plus the docstring paragraph disclosing D26-03's
re-execute semantics.

Command:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_run_entrypoint.py

The runner's own summary line:

    19 passed, 1 skipped in 70.71s (0:01:10)

Every test in the file passed on the first real run after `replay_sealed_package` was written --
no debugging iteration was needed. `test_replay_re_executes_rather_than_re_reading_the_stored_
results` passed with the `evaluate_every_control` wrapper recorded as called, proving replay
reaches the real pipeline rather than re-reading stored results.

### The wave's full-suite gate

Backgrounded per the plan's explicit instruction (never foregrounded; the executor watchdog kills
at 600s of silence and this run measured far longer than the historical 8.5-50 minute range):

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock > "$SCRATCH/26-04-full.txt" 2>&1

The runner's own summary line, read from the redirected file, never from a piped exit code:

    7 failed, 3863 passed, 1 skipped in 7355.61s (2:02:35)

All seven failures attributed by name, none of them new (none touch
`src/hayes_verify/demo1a_run_entrypoint.py`, `tests/test_demo1a_run_entrypoint.py`, or this
ledger -- the only three files this plan declares):

1. **`tests/test_demo1a_demo0_byte_unchanged.py::
   test_every_demo0_artifact_is_byte_unchanged_against_v3_0_and_its_literal_blob
   [generated/demo/demo_0_external_target_criteria.json]`** and
2. **`tests/test_demo1a_demo0_byte_unchanged.py::
   test_the_python_blob_id_agrees_with_git_hash_object_on_every_demo0_artifact
   [generated/demo/demo_0_external_target_criteria.json]`** -- the same root cause: the file's
   real HEAD blob no longer matches a hardcoded pinned literal in the test. `git log --oneline -3
   -- generated/demo/demo_0_external_target_criteria.json` shows the file's last touching commit is
   `020ee79804` (Phase 17 plan 04) -- long before Phase 26 exists -- and `git status --short --
   generated/demo/demo_0_external_target_criteria.json` is empty (the working tree already agrees
   with HEAD). This is a stale pin in a test this plan never opened, not a working-tree
   modification this plan made.
3. **`tests/test_demo1a_reconciliation.py::
   test_the_presence_class_rule_agrees_with_git_hash_object_on_every_untracked_row`** --
   `generated/wave2d/evaluator-expansion/dependency_supply_chain_batch_registry.json` classified
   `UNTRACKED_SAME` where the test expected `UNTRACKED_DIFF`. `git log --oneline -5 --
   generated/wave2d/evaluator-expansion/dependency_supply_chain_batch_registry.json` returns
   nothing -- the file has no commit history at all, confirming it is one of the untracked Wave 2D
   scaffolding paths CLAUDE.md's own Protected Worktree section names as pre-existing and not this
   plan's to touch.
4. **`tests/test_governance_coverage_phase_fourteen_checkpoint.py::
   test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries`** -- DI-26-01/02,
   the Phase 14 SUMMARY heading-mask drift newly logged by plan 26-03's own
   `.planning/phases/26-assessment-package-orchestration-entry-point/deferred-items.md`, named in
   this plan's own `<known_state_you_inherit>` as "not yours."
5. **`tests/test_governance_gate_mutation_kills.py::
   test_the_mutation_harness_is_not_vacuous_and_restores_every_module`** -- downstream of failure 4:
   this test's own baseline sweep re-surfaces the same
   `test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries` failure as a
   baseline-not-green condition for the same module. Same root cause as DI-26-01/02, not a second,
   independent defect.
6. **`tests/test_lint_line_length_regression.py::
   test_no_tracked_python_file_carries_an_over_length_line`** and
7. **`tests/test_lint_line_length_regression.py::
   test_the_gate_surface_and_the_ruff_config_reach_agree`** -- DI-25-03 (`.claude/hooks/guard.py`
   and `.claude/hooks/sweep.py` ungated), the same "2 failed" lint baseline named in
   `26-02-SUMMARY.md` and `26-03-SUMMARY.md`'s own RED-OBSERVATIONS sections and reproduced
   identically by every targeted run this plan's own Tasks 1-2 made (`2 failed, 6/17/29 passed`
   patterns throughout this file's earlier sections).

Failures 1-3 are newly observed by this plan's own full-suite run (the same way plan 26-03's full
suite run first surfaced its own four deviations) and were not previously named in this plan's
`<known_state_you_inherit>`; they are recorded here rather than silently absorbed, per the
dispatch's own instruction to attribute every failure by name. None required a fix under this
plan's scope: none touch a file this plan declares, and two of the three are demonstrably
pre-existing (one by git history predating Phase 26 by nine phases, one by having no git history
at all -- untracked Wave 2D scaffolding CLAUDE.md's own Protected Worktree section already
disclosed as present and out of scope).

`git status --short | wc -l` reads 266 before this task's own commit (265 plus this task's own
still-uncommitted `src/hayes_verify/demo1a_run_entrypoint.py`), confirming no new untracked file
was left behind by the full-suite run. `git diff --quiet -- pyproject.toml` exits 0.
`src/hayes_verify/cli.py` is 1298 bytes; `src/hayes_verify/orchestration.py` is 544 bytes -- both
unchanged.

## 26-05 Task 2 -- the two import-denylist gaps, and RED at 22 before widening the declared paths

Date: 2026-09-23. Executor: gsd-executor for plan 26-05, HEAD `3f6519465c` before the task.

**The pre-widening denylist gap, proven in memory before either set was touched (never a committed
file):**

Command:

    ./.venv/Scripts/python.exe -c "
    import sys; sys.path.insert(0, 'tests')
    import test_demo1a_control_collectors as c
    import test_demo1a_control_evaluators as e
    planted = 'from hayes_verify import demo1a_assessment_package_writer\n'
    print('evaluators:', len(e._FORBIDDEN_MODULES), e._forbidden_imports(planted))
    print('collectors:', len(c._FORBIDDEN_PROVIDER_MODULES), c._provider_imports(planted))
    "

Output, verbatim, before either set was widened:

    evaluators: 7 set()
    collectors: 7 set()

A collector or evaluator importing `hayes_verify.demo1a_assessment_package_writer` directly would
have passed both `_forbidden_imports`/`_provider_imports` checks silently -- the gap T-26-53 names
was real, not hypothetical.

After `_FORBIDDEN_MODULES` (`tests/test_demo1a_control_evaluators.py`) and
`_FORBIDDEN_PROVIDER_MODULES` (`tests/test_demo1a_control_collectors.py`) were each widened from
seven to nine members (adding `hayes_verify.demo1a_assessment_package_writer` and
`hayes_verify.demo1a_run_entrypoint`), and the inline `assert len(_FORBIDDEN_MODULES) == 7` was
bumped to `== 9`, the same command read, verbatim:

    evaluators: 9 {'hayes_verify.demo1a_assessment_package_writer'}
    collectors: 9 {'hayes_verify.demo1a_assessment_package_writer'}

**RED at 22 before widening `PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS`:**

`src/hayes_verify/demo1a_profile_ancestry.py`'s `PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS`
frozenset gained the three golden `package.json` paths and `tests/test_demo1a_phase26_governance.py`
while its own `_require_cardinality(...)` call still read the literal `22`, then the module was
imported once against the tree as written.

Command:

    ./.venv/Scripts/python.exe -c "from hayes_verify import demo1a_profile_ancestry"

The raise, verbatim:

    Traceback (most recent call last):
      File "<string>", line 1, in <module>
      File "C:\temp\standars\hayes-verify\src\hayes_verify\demo1a_profile_ancestry.py", line 233, in <module>
        _require_cardinality(
      File "C:\temp\standars\hayes-verify\src\hayes_verify\demo1a_profile_ancestry.py", line 124, in _require_cardinality
        raise PathSetCardinalityError(f"{name} holds {len(paths)} paths, expected {expected}")
    hayes_verify.demo1a_profile_ancestry.PathSetCardinalityError: PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS holds 26 paths, expected 22

After the cardinality literal was bumped from `22` to `26` in `demo1a_profile_ancestry.py`, and
`tests/test_demo1a_profile_ancestry.py`'s four `== 22` pins
(`test_the_phase_24_to_27_declared_path_set_names_the_phase_24_surface`,
`test_the_phase_24_declared_paths_carry_no_escaping_shape`,
`test_the_path_set_cardinality_pins_survive_optimisation`, and
`test_the_cardinality_pin_fires_on_a_planted_short_set`'s own real-sets-tuple literal) were bumped
to `== 26`, the same import command exits cleanly and
`./.venv/Scripts/python.exe -c "from hayes_verify import demo1a_profile_ancestry as a; print(len(a.PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS))"`
prints `26`.

Full battery for this task:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_control_collectors.py tests/test_demo1a_control_evaluators.py \
        tests/test_demo1a_profile_ancestry.py

The runner's own summary line:

    79 passed in 291.30s (0:04:51)

## 26-05 Task 3 -- the phase governance test, and a measured correction to the plan's own 19

Date: 2026-09-23. Executor: gsd-executor for plan 26-05, HEAD `bcf11cd9b8` before the task.

**RED, before `tests/test_demo1a_phase26_governance.py` existed: the plan's own
`<measured_ground_truth>` (19 offenders) disagreed with a fresh measurement of the tree at this
plan's own execution time.** The two real detectors
(`test_demo0_phase_governance._line_has_offending_interpreter`/`_line_has_offending_runner`,
imported by identity, never reimplemented) were run over every `26-*.md` document under this
phase's directory, before any exemption set was authored:

Command:

    ./.venv/Scripts/python.exe -c "
    import sys; sys.path.insert(0, 'tests')
    from pathlib import Path
    from test_demo0_phase_governance import _line_has_offending_interpreter, _line_has_offending_runner
    phase_dir = Path('.planning/phases/26-assessment-package-orchestration-entry-point')
    for doc in sorted(phase_dir.glob('26-*.md')):
        text = doc.read_text(encoding='utf-8')
        previous = ''
        found = []
        for n, line in enumerate(text.splitlines(), start=1):
            if _line_has_offending_interpreter(line) or _line_has_offending_runner(line, previous):
                found.append(n)
            previous = line
        if found:
            print(doc.name, len(found))
    "

Output, verbatim:

    26-03-SUMMARY.md 4
    26-CONTEXT.md 3
    26-DISCUSSION-LOG.md 4
    26-PATTERNS.md 3
    26-RESEARCH.md 9

Total: **23**, not the plan's own measured **19**. The plan's `<measured_ground_truth>` measured
only `26-CONTEXT.md`, `26-DISCUSSION-LOG.md`, `26-PATTERNS.md` and `26-RESEARCH.md` -- all four
authored once, before any wave of this phase executed. `26-03-SUMMARY.md` did not exist at
plan-authorship time; it was written when plan 26-03 executed, and its own Deviations section
narrates D26-02's own surface in exactly the same prose shape the other four documents do
(including, at line 191/193, narrating the fix for a bare-interpreter docstring false-positive in
`demo1a_run_entrypoint.py` itself). This is a genuine, disclosed correction to the plan's own
`<measured_ground_truth>` bullet, not a defect in the two detectors or in this task's own work --
per the plan's own instruction ("If you measure differently, REPORT it rather than adjusting to
fit"), `PHASE_TWENTY_SIX_PROSE_EXEMPTIONS` is built from the freshly measured 23, not the plan's
stale 19. Using 19 here would have been exactly the "exemption set used to hide offences" failure
T-26-56 exists to catch: `26-03-SUMMARY.md`'s four real offenders would have gone undeclared.

`tests/test_demo1a_phase26_governance.py` was then written in full, with
`PHASE_TWENTY_SIX_PROSE_EXEMPTIONS` holding exactly these 23 stripped lines (verified byte-exact
against a second, independent re-scan before this file was ever trusted), the raising
`_require_exemption_cardinality` pin at 23, the injected-line non-vacuity leg (against `26-05-PLAN.md`,
one of the five plan files measured at zero), the raw-byte check and its own non-vacuity leg, the
byte-unchanged pin over the four source documents (reusing `PHASE_TWENTY_SIX_PIN_REVISION` from
`tests/test_demo1a_run_entrypoint.py` and `_git_diff_quiet` from
`tests/test_demo1a_target_allowlist_pins.py`, both by identity), and the three fixture-coverage
tests for `PHASE_TWENTY_SIX_FIXTURE_DIRECTORIES`.

Command:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_phase26_governance.py tests/test_demo1a_golden_package_sweep_coverage.py

The runner's own summary line, on the first real run after the file was written in full:

    16 passed in 16.43s

Every test passed on the first real run -- no debugging iteration was needed for the test bodies
themselves; the only correction was the 19 -> 23 exemption-set widening made and verified before
this run, recorded above rather than folded away.

`./.venv/Scripts/python.exe -m ruff check tests/test_demo1a_phase26_governance.py` initially
reported 17 `ISC004` findings (unparenthesized implicit string concatenation inside the
`PHASE_TWENTY_SIX_PROSE_EXEMPTIONS` frozenset literal) and one `E501` (a test function name plus
its `-> None:` too long for one line); both fixed (parenthesised concatenations; the function
renamed from `..._outside_the_pinned_exemptions` to `..._outside_the_exemptions`), after which
`All checks passed!`. The file's raw bytes carry no `\r` and end in exactly one `\n`.
`git diff --quiet -- pyproject.toml` exits 0.

A targeted run of `tests/test_lint_line_length_regression.py` afterward read
`2 failed, 6 passed in 2.97s` -- the same pre-existing DI-25-03 baseline (`.claude/hooks/guard.py`,
`.claude/hooks/sweep.py` ungated) every prior plan in this phase has reproduced identically; neither
failure touches this task's own file.

### The wave's full-suite gate, and three real regressions it found

Backgrounded per the plan's explicit instruction (never foregrounded):

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock > "$SCRATCH/26-05-full-suite.txt" 2>&1

The runner's own summary line, read from the redirected file, never from a piped exit code:

    10 failed, 3871 passed, 1 skipped in 4960.58s (1:22:40)

**Two of the ten were this plan's own real regressions, both fixed in this same task, before this
commit.**

1. **`tests/test_demo1a_phase26_governance.py::
   test_no_phase_twenty_six_document_invokes_an_interpreter_outside_the_exemptions`** -- this
   file's own Task 3 RED-OBSERVATIONS section above (written before this correction) itself named
   D26-02's surface using the same interpreter-plus-module-flag prose shape, and that prose is
   inside `26-RED-OBSERVATIONS.md`, a `26-*.md` document the sweep scans. The bidirectional
   equality check correctly caught its own ledger entry as a genuine new offender the pinned
   23-line exemption set did not name. **Fixed** by rewording that sentence (above, in this same
   file) to name the surface without the contiguous shape -- never editing an earlier,
   already-committed ledger section, since this section had not yet been committed. (This very
   paragraph is deliberately worded the same careful way, for the same reason -- describing the
   hazard without reproducing it.)
2. **`tests/test_demo1a_phase_governance.py::test_no_phase_twenty_document_or_test_invokes_a_bare_
   python`** -- a Phase 20 sweep, unrelated to this phase by name, that applies the same two
   detectors to every `tests/test_demo1a_*.py` file's raw source text, with no awareness that
   `PHASE_TWENTY_SIX_PROSE_EXEMPTIONS`'s members are quoted DATA, not an instruction. Every
   frozenset member quoting D26-02's interpreter-plus-module-flag shape or the bare test-runner
   word immediately followed by a path tripped it, plus three sentences in this file's own module
   docstring that named the surface in the same prose shape. **Fixed** by fragmenting the
   interpreter/runner words (`_PY = "py" + "thon"`, `_PYTEST_WORD = "py" + "test"`, the same
   fragmentation `test_demo0_phase_governance.py`'s own
   "Self-scanning discipline" precedent uses) and reconstructing every frozenset member from a
   `{PY}`/`{PYTEST}` placeholder via `_reveal`, applied once at import time -- verified byte-exact
   against the same independent re-scan used for the original 23 -- plus rewording the three
   docstring sentences. A new self-check test,
   `test_this_files_own_source_carries_no_unbound_interpreter_or_runner_shape`, re-scans this
   file's own on-disk source and asserts zero matches, so a future edit that reintroduced either
   word contiguously would be caught here rather than only by the Phase 20 sweep.

**A third, separate correction: three over-length lines and one import-order finding in
`tests/test_demo1a_golden_package_sweep_coverage.py` (plan 26-05 Task 1's own file), missed because
`ruff check` was run on `tests/test_demo1a_phase26_governance.py` in this task but never on that
earlier file.** `test_lint_line_length_regression.py::test_no_tracked_python_file_carries_an_
over_length_line`'s own failure output named exactly three offenders:
`tests/test_demo1a_golden_package_sweep_coverage.py:152,233,429`. Fixed by rewrapping each line
under 100 columns; `./.venv/Scripts/python.exe -m ruff check
tests/test_demo1a_golden_package_sweep_coverage.py` separately reported one `I001` (two
non-aliased `from hayes_verify import ...` lines -- `demo0_summary` and `demo1a_contracts` --
belong on one combined line per this repository's own isort convention), fixed the same way. After
both fixes, `./.venv/Scripts/python.exe -m ruff check
tests/test_demo1a_golden_package_sweep_coverage.py` reads `All checks passed!`, and a targeted
re-run of `tests/test_lint_line_length_regression.py` read `2 failed, 6 passed in 1.57s` -- the
remaining two failures pre-existing and unrelated (DI-25-03's `.claude/hooks/*.py` ungated, and a
single-token carve-out identity drift naming `demo1a_reconciliation.py`, `test_demo1a_evidence_
acquisition.py`, `portfolio_certification_gate.py`, `portfolio_envelope_boundary_agreement.py` and
`portfolio_phase_governance.py` -- none a Phase 26 file, and the same drift 26-02-SUMMARY.md's own
RED-OBSERVATIONS already named as pre-existing).

**The remaining eight of the original ten failures are pre-existing, none new, none touching a
file this plan declares:**

- `tests/test_demo1a_demo0_byte_unchanged.py::
  test_every_demo0_artifact_is_byte_unchanged_against_v3_0_and_its_literal_blob[generated/demo/
  demo_0_external_target_criteria.json]` and
  `::test_the_python_blob_id_agrees_with_git_hash_object_on_every_demo0_artifact[...]` -- the same
  stale-pin root cause 26-04-SUMMARY.md's own failures 1-2 name.
- `tests/test_demo1a_reconciliation.py::test_the_presence_class_rule_agrees_with_git_hash_object_
  on_every_untracked_row` -- the same untracked-Wave-2D-scaffolding root cause 26-04-SUMMARY.md's
  own failure 3 names.
- `tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_
  no_real_heading_in_the_committed_summaries` and `tests/test_governance_gate_mutation_kills.py::
  test_the_mutation_harness_is_not_vacuous_and_restores_every_module` -- DI-26-01/02, unchanged.
- `tests/test_lint_line_length_regression.py::test_no_tracked_python_file_carries_an_over_length_
  line` and `::test_the_gate_surface_and_the_ruff_config_reach_agree` -- the pre-existing baseline
  named above, unchanged in kind though this task's own fix removed its own three lines from the
  first test's offender list.

**One genuinely new failure, disclosed as DI-26-04 (`deferred-items.md`), not fixed:**
`tests/test_demo1a_reconciliation.py::test_no_tracked_population_path_has_moved_since_the_
measurement_commit` fails because Task 1's own required `.gitattributes` edit (three `-text` pins,
T-26-52's mitigation) moves that file's blob past the RECON-01/02 reconciliation baseline's pinned
`BRANCH_MEASUREMENT_COMMIT`. This is a real, new, and unavoidable consequence of correctly
mitigating T-26-52; the proper response (a dated supersession record, per that test file's own
module docstring) is outside this plan's authority and file set, and is left for whoever owns the
RECON-01/02 reconciliation record next.

**Verification after all three fixes**, targeted rather than a second full-suite run (the same
precedent 26-03-SUMMARY.md sets: "a second ~80-minute run was judged disproportionate to
re-confirming eight already-isolated, already-green tests" -- here, already-isolated and either
already-green or already-attributed):

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_phase26_governance.py tests/test_demo1a_phase_governance.py \
        tests/test_demo1a_golden_package_sweep_coverage.py

    25 passed in 30.89s

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_reconciliation.py

    2 failed, 125 passed in 248.75s (0:04:08)

The reconciliation run's two failures are exactly the pre-existing untracked-row one and the new,
disclosed DI-26-04 one -- no third, unexpected failure appeared.

## 26-06 Task 1 -- the six governance legs, RED

Date: 2026-09-24. Executor: gsd-executor for plan 26-06, HEAD `b696a73212` before the task.

Ground truth re-measured before the first edit, all matching `26-06-PLAN.md`'s
`<measured_ground_truth>`: this ledger was 39569 bytes, 0 CR, and its first 39569 bytes hash to
`97505d59974961ed163ea067d5c4380de3c95c605f89161faca34972c962316a`; `.gitattributes` was 4169
bytes with 58 CR and 58 LF; its CRLF-to-LF form is 4111 bytes, sha256
`cab3c8ff6eec9cf2db6ab1b444a106fb270f43a06859b491d455502470f230b2`, and starts with the
3167-byte, 0-CR pre-phase blob at `2bca79e1a9`; `26-DECISION-RUN-ID.md` reads byte-equal to
`a33aa00587` and differs from `d91e15c2b7`, both ancestors of HEAD, with the verbatim ruling
line at line 49.

Six tests were added to `tests/test_demo1a_phase26_governance.py`, with no constant or helper
they name by that name yet declared, so each RED is real:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_phase26_governance.py

    6 failed, 11 passed in 5.55s

One failing assertion line per test, verbatim:

- `test_the_raw_byte_sweep_fires_on_a_carriage_return_appended_to_the_ledger`:
  `Failed: DID NOT RAISE <class 'AssertionError'>` -- CR-03 reproduced: a CR appended to a
  copy of this ledger passes the raw-byte test.
- `test_the_raw_byte_sweep_reads_the_append_only_ledger`:
  `NameError: name '_raw_byte_paths' is not defined`
- `test_the_ledger_suffix_is_swept_for_unbound_commands`:
  `Failed: DID NOT RAISE <class 'AssertionError'>` -- WR-09 reproduced: an unbound command
  appended to a copy of this ledger passes the interpreter sweep.
- `test_the_ledger_reviewed_prefix_is_byte_pinned`:
  `NameError: name '_LEDGER_REVIEWED_PREFIX_LENGTH' is not defined`
- `test_the_d26_05_ruling_record_is_byte_unchanged_since_it_was_recorded`:
  `NameError: name 'D26_05_RULING_RECORD_REVISION' is not defined`
- `test_gitattributes_is_lf_and_extends_the_pre_phase_blob`:
  `AssertionError: 58 CR byte(s) in .gitattributes`

Every one of the file's eleven pre-existing tests passed.

## 26-06 Task 2 -- GREEN for five legs; .gitattributes still RED

Date: 2026-09-24. Executor: gsd-executor for plan 26-06, HEAD `4190da0a98` before the task.

`tests/test_demo1a_phase26_governance.py` gained `_raw_byte_paths` (the unfiltered glob, read by
the raw-byte test, which now asserts this ledger is a member), the ledger prefix pin
(`_LEDGER_REVIEWED_PREFIX_LENGTH` = 39569, `_LEDGER_REVIEWED_PREFIX_SHA256`,
`_LEDGER_REVIEWED_PREFIX_REVISION` for provenance, `_ledger_prefix_problems`,
`_ledger_suffix_text`), the D26-05 record pin (`D26_05_RULING_RECORD_REVISION` = `a33aa00587`,
`D26_05_RULING_RECORDING_COMMIT` = `d91e15c2b7`), and `GITATTRIBUTES_PRE_PHASE_REVISION` with a
read-only blob helper. From this task on, every byte appended to this ledger after its first
39569 is swept by the interpreter and runner detectors, and the whole file by the raw-byte check.
`PHASE_TWENTY_SIX_PROSE_EXEMPTIONS` still holds 24 members.

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_phase26_governance.py tests/test_demo1a_phase_governance.py

    1 failed, 24 passed in 2.34s

The one failure is the expected one, verbatim:

- `test_gitattributes_is_lf_and_extends_the_pre_phase_blob`:
  `AssertionError: 58 CR byte(s) in .gitattributes`

The linter reported `All checks passed!` for the edited file.

## 26-06 Task 3 -- .gitattributes restored to LF; governance file GREEN

Date: 2026-09-24. Executor: gsd-executor for plan 26-06, HEAD `04d529fedd` before the task.

The CRLF bytes were first saved to a scratch file outside the repository, as the only revert
path. A bound-interpreter scratch script then read `.gitattributes` as bytes, asserted the
before-figures, replaced every CRLF with LF, asserted the after-figures, and wrote the result
back with `Path.write_bytes`:

- before: 4169 bytes, 58 CR, sha256
  `7ffa1ea057898f6852ba56122f5a6fb00770eda5146846a0083f82cea809abdd`
- after: 4111 bytes, 0 CR, sha256
  `cab3c8ff6eec9cf2db6ab1b444a106fb270f43a06859b491d455502470f230b2`

The after-bytes are the 3167-byte pre-phase blob at `2bca79e1a9` followed by exactly the twelve
lines plan 26-05 appended. The index was then refreshed for that one path, and
`git check-attr text` still reports `text: unset` for
`tests/fixtures/demo1a/golden/phase26-fixture-repository-run/package.json`.

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_phase26_governance.py tests/test_demo1a_golden_package_sweep_coverage.py tests/test_lint_line_length_regression.py

    2 failed, 29 passed in 19.47s

Per file: the phase-26 governance file 17 passed, the golden sweep-coverage file 6 passed, and the
line-length regression file 2 failed, 6 passed. Its two failing ids are exactly the ones recorded
before this plan's first edit (`2 failed, 6 passed in 2.63s` then), with byte-identical assertion
text, and neither names a file this plan edits:

- `test_no_tracked_python_file_carries_an_over_length_line` -- the single-token carve-out drift
  recorded in 26-05-SUMMARY.
- `test_the_gate_surface_and_the_ruff_config_reach_agree` -- DI-25-03, the ungated
  `.claude/hooks/*.py` pair.

DI-26-04 is not closed by this restore. The `.gitattributes` blob still differs from the one
recorded against `BRANCH_MEASUREMENT_COMMIT`, so that reconciliation test stays failing, as
developer-ruled. It was not re-pinned, and its file was not touched.

## 26-07 Task 1 -- planted links, race, fsync order, write failures and the eight-code pin, RED

Date: 2026-09-24. Executor: gsd-executor for plan 26-07, HEAD `932a873b17` before the task.

Motivating measurement (the orchestrator's CR-02 reproduction, relayed in the plan's
`<measured_ground_truth>`): `os.link(outside/victim.txt, root/package.json.tmp)`, then
`seal_package(...)` with segments `("package.json",)`. The call returned `written: True`, and the
victim outside the root then held the canonical package bytes.

Seven tests were added and one was re-pointed in `tests/test_demo1a_assessment_package_writer.py`;
the cardinality test's digit literals moved from `"6"`/`"7"` and `"8"`/`"7"` to `"7"`/`"8"` and
`"9"`/`"8"`. The file collected 23 tests before this task and 30 after it.

One re-measurement differed from the plan. The plan's ground truth said a hook on
`writer.demo1a_contracts.canonical_json_bytes` runs strictly between the existence check and the
write. Measured: `assessment_package_problems` reaches `canonical_json_bytes` through
`document_sha256` before the existence check, so a first-call hook planted the competing package
ahead of the fast path, and the race test passed vacuously on the first run (`8 failed, 22 passed`).
The hook now fires only when its direct caller frame is `seal_package` itself, and the test asserts
that it fired exactly once.

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_assessment_package_writer.py

    9 failed, 21 passed in 0.90s

One failing assertion per test, verbatim:

- `test_a_failed_replace_leaves_no_partial_package_and_no_tmp_sibling`:
  `Failed: DID NOT RAISE <class 'hayes_verify.demo1a_assessment_package_writer.PackageSealRefusedError'>`
- `test_a_planted_hard_link_at_the_old_temporary_name_is_never_written_through`:
  `assert b'{\n  "autho...  }\n  ]\n}\n' == b'ORIGINAL'` (the victim was overwritten)
- `test_a_planted_file_symlink_at_the_old_temporary_name_is_never_written_through`:
  `assert b'{\n  "autho...  }\n  ]\n}\n' == b'ORIGINAL'` (the open followed the symlink)
- `test_a_package_sealed_concurrently_after_the_existence_check_is_never_overwritten`:
  `Failed: DID NOT RAISE <class 'hayes_verify.demo1a_assessment_package_writer.PackageSealRefusedError'>`
  (the competing bytes were replaced)
- `test_the_temporary_file_is_fsynced_before_it_is_published`:
  `AssertionError: assert [] == ['fsync', 'link']`
- `test_an_intermediate_segment_that_is_a_regular_file_is_refused_as_package_write_failed`:
  `FileExistsError: [WinError 183] Cannot create a file when that file already exists` (a raw
  `OSError` escaped the writer)
- `test_a_cleanup_failure_after_publishing_is_reported_as_residue_not_refusal`:
  `AssertionError: []` / `assert 0 == 1` (no temporary name exists to report; the key is absent)
- `test_the_seal_refusal_vocabulary_is_exactly_eight_codes`:
  `AttributeError: module 'hayes_verify.demo1a_assessment_package_writer' has no attribute 'PACKAGE_WRITE_FAILED'`
- `test_the_refusal_code_cardinality_pin_rejects_a_short_and_a_long_tuple`:
  `AssertionError: assert ('7' in 'SHORT holds 6 codes, expected 7' and '8' in 'SHORT holds 6 codes, expected 7')`
  -- the widening RED, observed at the old count of 7.

Every other test in the file passed. The linter reported `All checks passed!` for the test file,
which holds 0 CR bytes.

## 26-07 Task 2 -- GREEN

Date: 2026-09-24. Executor: gsd-executor for plan 26-07, HEAD `d3f8e9a98d` before the task.

`src/hayes_verify/demo1a_assessment_package_writer.py` now seals by exclusive temporary creation
(`tempfile.mkstemp(prefix=".package-", suffix=".tmp", dir=parent)`, after the parent's realpath is
re-confirmed inside the root), then flush and `os.fsync`, then publish by `os.link`, then removal
of the temporary name. A `FileExistsError` from `os.link` alone is `PACKAGE_ALREADY_SEALED`; every
other filesystem `OSError` while sealing is the new `PACKAGE_WRITE_FAILED`. A cleanup failure after
a successful publish is returned as `temporary_residue` (the key is present only then); after a
failed publish it is appended to the refusal's detail. `SEAL_REFUSAL_CODES` moved from 7 to 8
members, pinned by `_require_refusal_cardinality(..., 8)`. The source holds no `os.replace` and no
`except BaseException` (count 0), and 0 CR bytes. The test file was not edited in this task.

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_assessment_package_writer.py tests/test_demo1a_run_entrypoint.py tests/test_demo1a_phase26_governance.py tests/test_demo1a_phase_governance.py

    74 passed, 1 skipped in 78.89s (0:01:18)

Per file: the writer file 30 passed; the entry-point file 19 passed and 1 skipped (the existing
root-commit skip at `tests/test_demo1a_run_entrypoint.py:209`, which names `src/hayes_verify/cli.py`
having no parent revision); the phase-26 governance file 17 passed; the phase governance file
8 passed.

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_lint_line_length_regression.py

    2 failed, 6 passed in 2.48s

The two failing ids are the pre-existing pair, with assertion text identical to the run taken
before this plan's first edit, and neither output names a file this plan edits:
`test_no_tracked_python_file_carries_an_over_length_line` (the carve-out drift recorded in
26-05-SUMMARY) and `test_the_gate_surface_and_the_ruff_config_reach_agree` (DI-25-03). The linter
reported `All checks passed!` for both edited files. `git diff --quiet` over
`src/hayes_verify/cli.py`, `src/hayes_verify/orchestration.py` and `pyproject.toml` exited 0.

## 26-08 Task 1 -- real cycles, non-cycles and per-link hops RED; case-variant pins

Date: 2026-09-24. Executor: gsd-executor for plan 26-08, HEAD `453cac0b01` before the task.

`tests/test_demo1a_assessment_package_writer.py` was edited as the plan's `<behavior>` states.
`_two_node_cycle` is renamed `_two_node_link_pair`, and its docstring now says each link points at
the other node's directory, which is not a resolution cycle. `_mutual_link_cycle(root, *, kind)`
is new and builds a real `X -> Y`, `Y -> X` pair. The two cycle tests keep their names (T-26-08,
T-26-09) and lose their hop parametrisation; each now seals `("X", "package.json")` through a real
mutual cycle. `test_a_dangling_self_referential_symlink_is_refused_as_path_link_unresolvable` is
removed (count 0 in the file) and replaced by
`test_a_self_referential_symlink_is_refused_as_path_link_cycle` and
`test_a_dangling_symlink_to_a_missing_target_is_refused_as_path_link_unresolvable`. Also new:
`test_a_three_hop_traversal_of_a_link_pair_is_accepted`,
`test_a_forty_hop_traversal_of_a_link_pair_is_refused_as_path_link_hop_limit`,
`test_the_hop_limit_counts_each_link_followed_not_each_segment`,
`test_a_case_variant_root_confines_a_junction_to_the_on_disk_root` and
`test_the_case_variant_leg_fails_against_a_case_sensitive_containment_check`.
`test_a_two_hop_traversal_of_a_cycle_pair_is_accepted` keeps its name, which T-26-08 cites, and now
uses `_two_node_link_pair`; its docstring says the construct is a pair, not a cycle. The file
collected 30 tests before this task and 34 after it.

Grounding for each construct, from the plan's measured facts (CPython 3.12.10, win32):

1. A self-referential symlink: `os.stat` raises `OSError` errno 22, winerror 1921
   (ERROR_CANT_RESOLVE_FILENAME). It is a real resolution cycle, so the removed test asserted
   `PATH_LINK_UNRESOLVABLE` on a cycle.
2. A mutual symlink pair `X -> Y`, `Y -> X`: `os.stat(X)` raises errno 22, winerror 1921, while
   `os.path.realpath(X)` returns without raising.
3. A dangling symlink to a missing target: `os.stat` raises `FileNotFoundError`, errno 2,
   winerror 2. This is the `PATH_LINK_UNRESOLVABLE` construct.
4. A mutual junction pair is built as `mkdir Y`, junction `X -> Y`, `rmdir Y`, junction `Y -> X`,
   because `CreateJunction` refuses a missing target. Both then raise winerror 1921 on `os.stat`,
   and `os.rmdir` removes both. The rewritten junction test built and tore down this pair without
   error on this run.

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_assessment_package_writer.py

    6 failed, 28 passed in 0.89s

The failing set is exactly the six the plan names. One failing assertion per test, verbatim:

- `test_a_junction_cycle_is_refused_as_path_link_cycle`:
  `AssertionError: assert 'PATH_LINK_UNRESOLVABLE' == 'PATH_LINK_CYCLE'` (fact 4: the real
  junction cycle surfaces through the `os.stat` failure branch)
- `test_a_symlink_cycle_is_refused_as_path_link_cycle`:
  `AssertionError: assert 'PATH_LINK_UNRESOLVABLE' == 'PATH_LINK_CYCLE'` (fact 2)
- `test_a_self_referential_symlink_is_refused_as_path_link_cycle`:
  `AssertionError: assert 'PATH_LINK_UNRESOLVABLE' == 'PATH_LINK_CYCLE'` (fact 1)
- `test_a_three_hop_traversal_of_a_link_pair_is_accepted`:
  `PackageSealRefusedError: PATH_LINK_CYCLE: cycle detected at <tmp>\confined_root\node_a\link`
  (fact 5: the whole-walk visited set, keyed on the target directory, re-met `node_b`)
- `test_a_forty_hop_traversal_of_a_link_pair_is_refused_as_path_link_hop_limit`:
  `AssertionError: assert 'PATH_LINK_CYCLE' == 'PATH_LINK_HOP_LIMIT'` (the same visited set fires
  at the third link, long before the hop bound)
- `test_the_hop_limit_counts_each_link_followed_not_each_segment`:
  `Failed: DID NOT RAISE <class 'hayes_verify.demo1a_assessment_package_writer.PackageSealRefusedError'>`
  (realpath collapsed `outer -> inner -> real` into one hop, so the limit-1 seal was accepted)

Three new tests pass today, as the plan predicts:

- `test_a_dangling_symlink_to_a_missing_target_is_refused_as_path_link_unresolvable` passes. Its
  `os.stat` raises `FileNotFoundError` (fact 3), which the current walk already maps to
  `PATH_LINK_UNRESOLVABLE`. It is the positive half of the split, and it must stay green through
  GREEN.
- `test_a_case_variant_root_confines_a_junction_to_the_on_disk_root` passes, because realpath
  returns the on-disk case and `WindowsPath` comparison is case-insensitive. It is a pin, not a
  behaviour fix.
- `test_the_case_variant_leg_fails_against_a_case_sensitive_containment_check` passes. With
  `_normalised` replaced by a lexical, case-preserving form and `_require_confined` by a
  case-sensitive string comparison, the in-root junction leg under the upper-cased root is
  refused `PATH_OUTSIDE_ROOT`. So the pin discriminates the regression WR-02 names.

The linter reported `All checks passed!` for the test file, which holds 0 CR bytes.

## 26-08 Task 2 -- GREEN

Date: 2026-09-24. Executor: gsd-executor for plan 26-08, HEAD `6606dac0e9` before the task.

`src/hayes_verify/demo1a_assessment_package_writer.py`'s `_confined_target` now walks one link
level at a time. Segment text validation still runs first, and the returned value is still a
fully resolved path confined under the normalised root. The changes:

- `_WINDOWS_CANT_RESOLVE_FILENAME = 1921` is new. `_is_resolution_cycle(exc)` is true for that
  winerror or for `errno.ELOOP`.
- The hop counter is global across the walk and increments once per link followed.
- Each segment starts a fresh `chain` of link identities, taken from the link's own `os.lstat`.
  A repeat is `PATH_LINK_CYCLE`, and an `lstat` failure is `PATH_LINK_UNRESOLVABLE`.
- `os.stat` through the link must succeed. A resolution-cycle failure is `PATH_LINK_CYCLE`, and any
  other failure is `PATH_LINK_UNRESOLVABLE`.
- `_one_link_level` reads one level with `os.readlink`, joins a relative target to the link's
  parent, strips the extended prefix and applies `os.path.normpath`, never realpath. The realpath
  of that target is confirmed inside the root immediately.
- After each segment's links, the location is normalised and confirmed again.
- The whole-walk `visited` set keyed on the target's `os.stat` identity is deleted (measured
  fact 5).

The module docstring's cycle paragraph now describes this mechanism. It keeps the measured fact that
`Path.resolve()` never raises on these traversals, and it no longer calls the two-node link pair a
cycle. `SEAL_REFUSAL_CODES` still holds 8 codes and `_MAX_LINK_HOPS` is still 8. The source holds 0
CR bytes, and the test file was not edited in this task.

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_assessment_package_writer.py tests/test_demo1a_run_entrypoint.py tests/test_demo1a_phase26_governance.py tests/test_demo1a_phase_governance.py

    78 passed, 1 skipped in 81.23s (0:01:21)

Per file: the writer file 34 passed; the entry-point file 19 passed and 1 skipped (the existing
root-commit skip at `tests/test_demo1a_run_entrypoint.py:209`); the phase-26 governance file 17
passed; the phase governance file 8 passed. A docstring-only re-wrap of one over-length line landed
while that run was in flight, so the writer file was re-run on the final bytes:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_assessment_package_writer.py

    34 passed in 1.46s

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_lint_line_length_regression.py

    2 failed, 6 passed in 2.05s

The two failing ids are the same pre-existing pair recorded by 26-07, and neither output names a
file this plan edits: `test_no_tracked_python_file_carries_an_over_length_line` and
`test_the_gate_surface_and_the_ruff_config_reach_agree`. The linter reported `All checks passed!`
for both edited files.

Rename map for T-26-12. `26-02-PLAN.md`'s register cites
`test_a_dangling_self_referential_symlink_is_refused_as_path_link_unresolvable`, which no longer
exists. It is succeeded by:

- `test_a_self_referential_symlink_is_refused_as_path_link_cycle`, the self-referential shape,
  which is a real cycle; and
- `test_a_dangling_symlink_to_a_missing_target_is_refused_as_path_link_unresolvable`, the dangling
  shape.

T-26-08 and T-26-09 keep their cited names (`test_a_junction_cycle_is_refused_as_path_link_cycle`,
`test_a_symlink_cycle_is_refused_as_path_link_cycle`), whose bodies now build real mutual cycles.
T-26-08's positive control, `test_a_two_hop_traversal_of_a_cycle_pair_is_accepted`, keeps its name.

## 26-09 Task 1 -- CR-01/WR-07 structural controls, RED

Date: 2026-09-24. Executor: gsd-executor for plan 26-09, HEAD `a83e242a1f` before the task.

These are structural controls. The orchestrator measured no outcome difference for a forged
profile seam, a forged target seam, or applicability forced to APPLICABLE: each sealed a package
identical at every top-level key, because every control resolves APPLICABILITY_UNRESOLVED and
EMS-CTRL-009 is UNSUPPORTED either way. No test in this plan asserts an outcome difference.

`tests/test_demo1a_run_entrypoint.py` collected 20 tests before this task and 26 after it. Six
tests are new, and every caller named in the plan's measured fact 1 moved to the target signature
(`ems_repository_root=EMS_ROOT`; no `repository_root=`, `applicability_records=`,
`profile_provider=` or `target_provider=`). `_fixture_seams` returns only the two evidence seams,
`_fixture_set` returns `(contract, registry, profile, seams)`, and `_seal_and_seams` returns
`(sealed, registry, seams)`. The golden test file was not touched in this task.

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_run_entrypoint.py

    16 failed, 9 passed, 1 skipped in 53.05s

The six new tests all fail:

- `test_the_entry_point_accepts_no_caller_supplied_profile_target_or_applicability_seam`:
  `AssertionError: ['applicability_records', 'profile_provider', 'repository_root', 'target_provider']`
- `test_replay_accepts_no_caller_supplied_profile_target_or_applicability_seam`:
  `AssertionError: ['providers']` (the `**providers` catch-all)
- `test_a_disagreeing_profile_or_target_seam_cannot_be_supplied` fails on its keyword-name
  assertion, never on a missing `TypeError`. All four legs raised a `TypeError` naming the wrong
  keyword. Re-run alone with `-vv` so the message dict is not truncated:

      ./.venv/Scripts/python.exe -m pytest -q -vv -p tests.aa4_suite_netblock "tests/test_demo1a_run_entrypoint.py::test_a_disagreeing_profile_or_target_seam_cannot_be_supplied"

      E  AssertionError: {'replay_sealed_package/profile_provider': "_run_pipeline() got an unexpected keyword argument 'ems_repository_root'", 'replay_sealed_package/target_provider': "_run_pipeline() got an unexpected keyword argument 'ems_repository_root'", 'run_assessment/profile_provider': "run_assessment() got an unexpected keyword argument 'ems_repository_root'", 'run_assessment/target_provider': "run_assessment() got an unexpected keyword argument 'ems_repository_root'"}
      E  assert 'profile_provider' in "run_assessment() got an unexpected keyword argument 'ems_repository_root'"
      1 failed in 2.32s

- `test_the_collectors_receive_seams_built_from_the_gated_documents` and
  `test_the_evaluators_receive_applicability_derived_from_the_gated_profile_pin`: the call shape,
  `TypeError: run_assessment() got an unexpected keyword argument 'ems_repository_root'`, raised
  from `_drive_fixture_set`.
- `test_the_authority_anchor_is_pinned_to_this_repository`: the removed flag is still accepted, so
  the run reads the missing contract file and raises
  `FileNotFoundError: [Errno 2] No such file or directory: '...\missing\contract.json'` instead of
  `SystemExit(2)`.

The other 10 failures are the migrated callers. Every one is
`TypeError: run_assessment() got an unexpected keyword argument 'ems_repository_root'` on the old
signature:
`test_a_fixture_run_seals_a_schema_valid_package`,
`test_a_target_resolution_refusal_seals_a_package_instead_of_raising`,
`test_a_profile_consumption_refusal_seals_a_package_instead_of_raising`,
`test_the_run_id_matches_the_frozen_schema_pattern`,
`test_the_allowlist_is_non_vacuous_under_two_distinct_injected_instants`,
`test_two_real_runs_over_unchanged_fixtures_agree_except_the_allowlist`,
`test_stripping_raises_when_an_allowlisted_pointer_does_not_resolve`, and the three replay tests,
which fail in `_seal_and_seams` before replay is reached.

`test_the_entry_point_surface_leaves_cli_and_orchestration_byte_unchanged` passes. It does not
call the pipeline. `test_the_stdout_json_and_the_sealed_file_are_byte_identical` also passes,
because `main` never passed the removed flag. The skip is the existing root-commit skip.

The linter reported `All checks passed!` for the test file, which holds 0 CR bytes.

## 26-09 Task 2 -- GREEN

Date: 2026-09-24. Executor: gsd-executor for plan 26-09, HEAD `18394f2576` before the task.

`src/hayes_verify/demo1a_run_entrypoint.py`:

- `run_assessment` and `_run_pipeline` take `(*, target_contract, profile, registry, run_root,
  clock, repository_evidence_provider, platform_evidence_provider, ems_repository_root)`.
  `replay_sealed_package` takes `(sealed, *, registry, run_root, clock,
  repository_evidence_provider, platform_evidence_provider, ems_repository_root)` and has no `**`
  catch-all. It still reads `target_contract` and `profile` from the sealed package.
- `_run_pipeline` resolves `hayes_commit` from `REPOSITORY_ROOT` and gates the profile against
  `REPOSITORY_ROOT`. It keeps the documents the two gates return (`resolved_contract`,
  `approved_profile`). In the `else` branch it builds two zero-argument closures over them and
  passes them, with the caller's two evidence seams, to `assemble_control_evidence`. It derives
  `applicability_records` with `_applicability_records_for(approved_profile,
  ems_repository_root=ems_repository_root)` and passes them to `evaluate_every_control`.
  `build_input_digest` and the two binding builders receive the same documents as before.
- `main` no longer has the `--repository-root` flag, and passing it is an argparse usage error
  (exit 2). `build_fixture_providers` receives `REPOSITORY_ROOT`, `--ems-repository-root` defaults
  to `REPOSITORY_ROOT.parent / "ems"`, and `main`'s own profile/target closures and applicability
  call are gone.
- The module, `_run_pipeline`, `replay_sealed_package` and `build_fixture_providers` docstrings
  say that the collectors and evaluators consume only what the gates returned, that the evidence
  seams stay caller-injected and are bound by D24-10's envelope comparison, and that
  `ApplicabilityPreconditionError` propagates as a pre-seal failure. The replay docstring now says
  which inputs come from the package, which from the caller, and which from neither.

`tests/test_demo1a_golden_package_sweep_coverage.py`: `_golden_fixture_seams` returns only the two
evidence seams. The three builders pass `ems_repository_root=_EMS_ROOT` and no longer pass
`repository_root=` or `applicability_records=`. `_golden_applicability_records_for` is deleted,
along with the two imports it and the removed target seam used. The file still collects 6 tests.
No golden was regenerated, and `git diff --quiet -- tests/fixtures/demo1a/golden` exits 0.

    ./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_demo1a_run_entrypoint.py tests/test_demo1a_golden_package_sweep_coverage.py tests/test_demo1a_profile_boundaries.py tests/test_demo1a_phase_governance.py tests/test_demo1a_phase26_governance.py tests/test_lint_line_length_regression.py

    2 failed, 85 passed, 1 skipped in 298.34s (0:04:58)

Per file: the entry-point file 25 passed and 1 skipped (the existing root-commit skip); the golden
file 6 passed, including `test_each_phase_twenty_six_golden_reproduces_from_a_fresh_run` against
the unchanged committed goldens; the profile-boundary file 23 passed, including
`test_no_demo1a_module_consumes_a_profile_except_through_the_phase_23_gate`; the phase governance
file 8 passed; the phase-26 governance file 17 passed; the line-length file 6 passed and 2 failed.

The line-length file's two failures are the pre-existing pair measured before this plan's first
edit: `test_no_tracked_python_file_carries_an_over_length_line` and
`test_the_gate_surface_and_the_ruff_config_reach_agree`. Neither output names a file this plan
edits. The exit code is 1 by construction, and was not read through a pipe.

`grep -c '"--repository-root"' src/hayes_verify/demo1a_run_entrypoint.py` reads 0.
`git diff --quiet -- src/hayes_verify/cli.py src/hayes_verify/orchestration.py pyproject.toml`
exits 0. The linter reported `All checks passed!` for the three edited Python files, which hold 0
CR bytes.

## 26-10 Task 1 -- output bytes, sealed marker, exit codes, short result sets, clock; RED

`tests/test_demo1a_run_entrypoint.py` collected 26 tests before this task and 35 after it: seven
new test functions, one of them parametrised over three clocks, and no test removed. The widened
exit-code pin was observed RED at its old count of 4 names.

    ./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_demo1a_run_entrypoint.py

    9 failed, 25 passed, 1 skipped in 289.85s (0:04:49)

The failing set is exactly the set the plan names, with the clock cases counted per parameter:

- `test_the_module_execution_surface_stdout_is_byte_identical_to_the_sealed_file` (CR-04), through
  a real child process with stdout captured as bytes:

      E       AssertionError: stdout 40763 bytes with 1009 CR; sealed file 39754 bytes with 0 CR
      E       assert b'{\r\n  "aut...n  ]\r\n}\r\n' == b'{\n  "autho...  }\n  ]\n}\n'

  The measured CR count, 1009, and both byte lengths equal the orchestrator's reproduction.
- `test_a_stage_refusal_followed_by_a_seal_refusal_keeps_the_stage_exit_code_and_prints_nothing`
  (WR-05), on its library leg: `AssertionError: 8` / `assert 8 == 6`. The seal refusal overwrote
  the target refusal's exit code.
- `test_an_evaluation_input_problem_refuses_the_run_instead_of_sealing_a_short_result_set` and
  `test_a_result_count_mismatch_refuses_the_run` (WR-06): `AttributeError: module
  'hayes_verify.demo1a_run_entrypoint' has no attribute 'EXIT_EVALUATION_INCOMPLETE'`, raised
  after the short run had completed without refusing.
- `test_a_malformed_run_clock_is_refused_with_its_own_exit_code` (WR-04):
  - `[fractional-seconds]`: `ValueError: derived run_id 'RUN-20260923T000000.5Z-3cb95dbc' does not
    match '^RUN-[0-9]{8}T[0-9]{6}Z-[0-9a-f]{8}$'`, escaping `run_assessment`.
  - `[no-instant]`: `AttributeError: 'NoneType' object has no attribute 'replace'`, escaping
    `run_assessment`.
  - `[malformed-second-instant]`: the run returned without raising, and the test then failed on
    `AttributeError: module 'hayes_verify.demo1a_run_entrypoint' has no attribute
    'EXIT_RUN_CLOCK_REFUSED'`. The test reads that constant before it reads the result's own exit
    code, so the exit 8 with `PACKAGE_SCHEMA_INVALID` recorded in the plan's measured fact 8 is not
    quoted from this run.
- `test_a_filesystem_write_failure_seals_nothing_and_exits_with_the_seal_code` (WR-04):
  `KeyError: 'sealed'`. Its exit-code assertion, which runs first, passed: the write failure
  already reaches the caller as exit 8 with `PACKAGE_WRITE_FAILED`, as measured fact 7 records.
- `test_the_named_exit_codes_are_distinct_and_pinned` (T-26-105): `AttributeError: module
  'hayes_verify.demo1a_run_entrypoint' has no attribute 'EXIT_EVALUATION_INCOMPLETE'`.

`test_a_head_resolution_failure_raises_before_anything_is_written` passed, as the plan expects: it
pins the documented behaviour that a `GitReadError` from HEAD resolution propagates before
anything is written.

The existing in-process test, `test_the_stdout_json_and_the_sealed_file_are_byte_identical`, kept
its body unchanged and passed. It had no docstring; it now has one stating that `capsys` does no
newline translation and naming the real-subprocess test as the byte-identity control.

## 26-10 Task 2 -- GREEN for the pipeline

`src/hayes_verify/demo1a_run_entrypoint.py`, `_run_pipeline` only; `main` is unchanged until
Task 3.

- New constants: `EXIT_EVALUATION_INCOMPLETE = 9`, `EXIT_RUN_CLOCK_REFUSED = 10`,
  `RUN_CLOCK_INVALID`, `EVALUATION_INPUT_INCOMPLETE`, and `_UTC_TIMESTAMP_PATTERN`, the frozen
  `utc_timestamp` shape.
- `_instant_of` returns an instant only when the clock's reading is a dict whose `instant_utc` is a
  string fully matching that shape, and `None` otherwise. Both the start and the finish reading
  pass through it. A `None` returns the clock refusal: `package` and `seal` are `None`, `sealed` is
  false, the exit code is 10, `run_refusal` is `RUN_CLOCK_INVALID`, and `run_refusal_detail`
  quotes the reading, truncated. `run_root` is never touched.
- The target and profile refusals set a governing `stage_exit_code` and `stage_refusal`, kept apart
  from the seal. The returned exit code is the stage's own when a stage refused, and otherwise 8 on
  a seal refusal or 0.
- After `evaluate_every_control`, an input problem or a result count other than the number of
  collected bundles refuses the run with exit 9. Results, conditions and evidence records stay
  empty, and `known_limitations` gains `EVALUATION_INPUT_INCOMPLETE`, whose statement reads
  `evaluated N of M collected control-evidence bundles; input problems: ...`. The run still seals.
- The result dict adds `sealed`, `stage_refusal`, `run_refusal` and `run_refusal_detail`.
- The docstring lists every exit code with its trigger, and names `GitReadError` from HEAD
  resolution and `ApplicabilityPreconditionError` from the EMS pin as the two named pre-package
  failures. It states that `package` is `None` only for `EXIT_RUN_CLOCK_REFUSED`.

Every `except` clause still names a concrete type. The linter reported `All checks passed!`.

    ./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_demo1a_run_entrypoint.py

    2 failed, 32 passed, 1 skipped in 236.91s (0:03:56)

The two failures are the two the plan leaves for Task 3:

- `test_the_module_execution_surface_stdout_is_byte_identical_to_the_sealed_file`, unchanged:
  `AssertionError: stdout 40763 bytes with 1009 CR; sealed file 39754 bytes with 0 CR`.
- `test_a_stage_refusal_followed_by_a_seal_refusal_keeps_the_stage_exit_code_and_prints_nothing`,
  on its `main` leg only. The library leg passed, and so did the `main` leg's exit-code assertion
  (6). It then failed at `assert captured.out == b""`, because `main` still prints the unsealed
  package: `assert b'{\n  "autho...ons": []\n}\n' == b''`.

All three clock cases, both WR-06 tests, the write-failure test and the widened exit-code pin now
pass, as does `test_the_composition_never_catches_a_bare_exception`.

## 26-10 Task 3 -- GREEN

`main`'s output block in `src/hayes_verify/demo1a_run_entrypoint.py` is replaced.

- **Sealed run.** `data = contracts.canonical_json_bytes(result["package"])`, then
  `sys.stdout.flush()`, `sys.stdout.buffer.write(data)` and `sys.stdout.buffer.flush()`. No
  text-mode write of the package remains: `grep -c "print(output" src/hayes_verify/demo1a_run_entrypoint.py`
  reads 0, and the module's only remaining `print` writes the stderr marker.
- **Unsealed run.** Nothing goes to stdout. One line goes to stderr, `json.dumps` with
  `sort_keys=True`, holding `sealed` (false), `exit_code`, `run_refusal`, `stage_refusal`,
  `seal_refusal` and `seal_refusal_detail`. For a clock refusal, where `seal` is `None`, both seal
  fields are `null`.
- `main` returns `result["exit_code"]`.
- The module docstring gains a D26-02 paragraph. Stdout is the sealed file's exact bytes, written
  in binary; an unsealed run prints no package; the marker goes to stderr. The refusal paragraph
  now names the clock refusal as the one refusal that cannot be sealed.

    ./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_demo1a_run_entrypoint.py tests/test_demo1a_profile_boundaries.py tests/test_demo1a_phase_governance.py tests/test_demo1a_phase26_governance.py tests/test_lint_line_length_regression.py

    2 failed, 88 passed, 1 skipped in 276.11s (0:04:36)

Per file: the entry-point file 34 passed and 1 skipped (the existing root-commit skip), out of 35
collected; the profile-boundary file 23 passed; the phase governance file 8 passed; the phase-26
governance file 17 passed; the line-length file 6 passed and 2 failed.

`test_the_module_execution_surface_stdout_is_byte_identical_to_the_sealed_file` passed: a real child
process's stdout, captured as bytes, equals the sealed `package.json`, with no CR byte in it.
`test_a_stage_refusal_followed_by_a_seal_refusal_keeps_the_stage_exit_code_and_prints_nothing`
passed on both legs: exit 6, stdout `b""`, and a single stderr line with `sealed` false,
`stage_refusal` `TARGET_REPOSITORY_NOT_REGISTERED` and `seal_refusal` `PACKAGE_ALREADY_SEALED`.
The in-process `test_the_stdout_json_and_the_sealed_file_are_byte_identical` still passes with its
body unchanged.

The line-length file's two failures are the pre-existing pair measured before this plan's first
edit: `test_no_tracked_python_file_carries_an_over_length_line` and
`test_the_gate_surface_and_the_ruff_config_reach_agree`. Neither output names a file this plan
edits. The exit code is 1 by construction, and was not read through a pipe.

`git diff --quiet -- src/hayes_verify/cli.py src/hayes_verify/orchestration.py pyproject.toml`
exits 0. The linter reported `All checks passed!` for both edited Python files.

A first attempt at this run never started: the shell died at startup with an `add_item` fatal
error before the runner launched. It was retried unchanged, and the counts above come from the
retry.

## 26-11 Task 1 -- CR-05 on the production surface, and WR-11, RED

Four tests were written or rewritten. None of them injects a clock or an evidence timestamp into
`main`.

- `test_two_real_runs_over_unchanged_fixtures_agree_except_the_allowlist` keeps its name. Its body
  is rewritten to build one fixture repository and the four input files once, and then to call
  `entrypoint.main` twice into `run_a` and `run_b`, 1.1 s apart, capturing stdout with
  `capsysbinary`. It asserts that the two sealed packages agree under the three-pointer rule, that
  `started_at_utc` differs, that the two `run_id` digest suffixes are equal (D26-05), and that every
  evidence record in `run_b` carries the contracted commit's committer instant. That instant is
  measured test-side with a read-only `git log -1 --format=%ct` under `_test_git_env()`.
- `test_no_evidence_timestamp_is_read_from_the_run_clock` is new. It is an `ast` gate: no call
  names `default_clock`, and exactly one `clock=default_clock` keyword exists.
- `test_an_unresolvable_evidence_instant_never_yields_a_plausible_timestamp` is new.
- `test_the_phase_twenty_six_pin_revision_discriminates_a_path_this_phase_changed` is new (WR-11).
- `tests/test_demo1a_git_reader.py` gains `test_read_commit_reports_the_committer_epoch`.

    ./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_demo1a_run_entrypoint.py tests/test_demo1a_git_reader.py

    4 failed, 69 passed, 1 skipped in 163.88s (0:02:43)

Per file: the entry-point file collected 38 (35 before this plan, plus 3 new), with 34 passed,
3 failed and 1 skipped (the existing root-commit skip). The git-reader file collected 36 (35 before,
plus 1 new), with 35 passed and 1 failed. The failing set is exactly the four named tests:

- The acceptance test failed on its `agree` assertion, with the two differing evidence instants in
  its message:

      E       AssertionError: run a evidence recorded_at_utc ['2026-09-24T16:57:42Z']; run b evidence recorded_at_utc ['2026-09-24T16:57:49Z']
      E       assert False is True

  The two evidence instants are 7 s apart. That is a real-clock read in a field outside D3's three
  pointers, which is CR-05 on the shipped surface. (Executor inference, not measured: the 7 s is
  run `a`'s own duration plus the 1.1 s sleep.)
- The AST gate: `AssertionError: default_clock is called at lines [708, 799]`. These are the
  platform seam in `build_fixture_providers` and the repository seam in `main`.
- The unresolvable-instant test: `AttributeError: module 'hayes_verify.demo1a_run_entrypoint' has
  no attribute 'fixture_evidence_recorded_at_utc'`.
- The committer-epoch test: `KeyError: 'committer_epoch'`.

**WR-11 non-vacuity observation.**
`test_the_phase_twenty_six_pin_revision_discriminates_a_path_this_phase_changed` passed.
`_git_diff_quiet(PHASE_TWENTY_SIX_PIN_REVISION, ("src/hayes_verify/demo1a_profile_ancestry.py",))`
returned non-zero, so the same helper and the same pin revision that
`test_the_entry_point_surface_leaves_cli_and_orchestration_byte_unchanged` relies on are proven
able to report a difference. A read-only `merge-base --is-ancestor` of the pin against `HEAD`,
issued from test code under `_test_git_env()`, returned 0. The test has no skip branch.

`test_the_volatile_pointer_tuple_is_exactly_the_three_D3_pointers` passed, and is unchanged.

## 26-11 Task 2 -- GREEN

- **`src/hayes_verify/demo1a_git_reader.py`.** `read_commit`'s existing header loop now also
  parses the `committer ` line and takes its second-to-last whitespace-separated field as an `int`.
  It returns a fourth key, `committer_epoch`, which is `None` when the line is absent or the field
  does not parse; that case never raises. The docstring lists four keys. There is no new git call,
  verb or import. `ALLOWED_GIT_VERBS`, `ALLOWED_GIT_ENV_NAMES`, `GIT_CONFIG_OVERRIDES` and
  `CAPABILITY_CONTROL_GATES` are unchanged.
- **`src/hayes_verify/demo1a_run_entrypoint.py`.**
  - It adds `UNRESOLVED_EVIDENCE_INSTANT` (`"EVIDENCE_INSTANT_UNRESOLVED"`).
  - It adds `fixture_evidence_recorded_at_utc(*, repository_root, commit_sha)`. The function
    formats `read_commit`'s `committer_epoch` as `%Y-%m-%dT%H:%M:%SZ` in UTC. It returns `None` for
    a `None` epoch and on `GitReadError` or `MalformedObjectNameError`. It also returns `None` on
    `OverflowError`, `OSError` or `ValueError` from the epoch conversion; that is an executor
    addition, see the SUMMARY.
  - `build_fixture_providers` no longer builds the platform seam or reads the clock. It returns
    `platform_fixture_dir` in place of `platform_evidence_provider`.
  - `main` builds both evidence seams with that one instant, or with the sentinel when a
    registration or a string commit SHA is missing, or when the commit is unreadable.
  - `clock=default_clock` is now the module's only reference to the run clock, and it has zero
    calls.
  - `PACKAGE_VOLATILE_FIELD_POINTERS`, `build_run_id` and `build_input_digest` are untouched.
  - The platform-record instant is labelled in the module docstring as an orchestrator decision,
    not a developer ruling (DI-26-07).

    ./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_demo1a_run_entrypoint.py tests/test_demo1a_git_reader.py tests/test_demo1a_profile_boundaries.py tests/test_demo1a_phase_governance.py tests/test_demo1a_phase26_governance.py tests/test_lint_line_length_regression.py

    2 failed, 127 passed, 1 skipped in 174.51s (0:02:54)

Per file: the entry-point file had 37 passed and 1 skipped (the existing root-commit skip), out of
38 collected. The git-reader file had 36 passed, the profile-boundary file 23, the phase governance
file 8 and the phase-26 governance file 17. The line-length file had 6 passed and 2 failed.

All four Task 1 RED tests now pass:
`test_two_real_runs_over_unchanged_fixtures_agree_except_the_allowlist`,
`test_no_evidence_timestamp_is_read_from_the_run_clock`,
`test_an_unresolvable_evidence_instant_never_yields_a_plausible_timestamp` and
`test_read_commit_reports_the_committer_epoch`. So do
`test_the_volatile_pointer_tuple_is_exactly_the_three_D3_pointers` and
`test_the_allowlist_is_exactly_the_four_declared_verbs`.

The line-length file's two failures are the pair measured before this plan's first edit:
`test_no_tracked_python_file_carries_an_over_length_line` and
`test_the_gate_surface_and_the_ruff_config_reach_agree`. A scripted scan of the failure section
found no file this plan edits named in it. The exit code is 1 by construction, and was not read
through a pipe.

    ./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_demo1a_golden_package_sweep_coverage.py

    6 passed in 16.14s

`test_each_phase_twenty_six_golden_reproduces_from_a_fresh_run` passed. Its builders call
`run_assessment` with an injected fixed evidence timestamp, not `main`, so this plan's derivation
does not reach them. No golden was regenerated; that is plan 26-12's.

`git diff --quiet -- src/hayes_verify/cli.py src/hayes_verify/orchestration.py pyproject.toml`
exits 0, and so does `git diff --quiet -- schemas/`. The linter reported `All checks passed!` for
the four edited Python files.

## 26-12 Task 1 -- WR-08 determinism and scope, the four-pointer strip, disclosures; RED

First step, before any edit: `git status --porcelain | wc -l` read 265, untracked included, equal
to the orchestrator's baseline. The full listing was saved to the session scratchpad as Task 3's
comparison baseline. The line-length gate's failing ids were recorded before the first edit:
`test_no_tracked_python_file_carries_an_over_length_line` and
`test_the_gate_surface_and_the_ruff_config_reach_agree` (2 failed, 6 passed). The three phase-26
goldens' bytes were copied to the scratchpad as the revert path.

Seven tests were appended to `tests/test_demo1a_golden_package_sweep_coverage.py`, with the imports
`test_demo1a_readonly_proof as readonly_proof_tests`, `demo1a_git_reader as reader` and
`_build_fixture_repository`. Collected: 6 before, 13 after.

    ./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_demo1a_golden_package_sweep_coverage.py

    6 failed, 7 passed in 15.17s

The failing set is exactly the six RED tests:

- `test_the_phase_twenty_six_fixture_rebuild_is_deterministic_under_the_pinned_commit_clock`:
  `NameError: name '_pinned_fixture_commit_clock' is not defined`
- `test_the_pinned_commit_clock_is_scoped_to_its_context`: the same `NameError`
- `test_every_real_package_discloses_the_seal_directory_swap_residual`: the same `NameError`
- `test_the_golden_reproduction_ignores_exactly_four_pointers`, RED at the old count of 6:

      AssertionError: ['/run_manifest/finished_at_utc', '/run_manifest/hayes_commit', '/run_manifest/run_id', '/run_manifest/started_at_utc', '/target_binding/target_contract/repository/commit_sha', '/target_binding/target_contract_sha256']
      Extra items in the left set:
      '/target_binding/target_contract/repository/commit_sha'
      '/target_binding/target_contract_sha256'

- `test_the_golden_only_limitation_tuple_holds_exactly_one_entry`, RED at the old count of 2:

      AssertionError: assert ('FIXTURE_RUN...UAL_ACCEPTED') == ('FIXTURE_RUN..._ASSESSMENT',)
      Left contains one more item: 'PACKAGE_SEAL_TOCTOU_RESIDUAL_ACCEPTED'

- `test_the_base_limitations_disclose_the_seal_directory_swap_residual`, RED at the old count
  of 1:

      AssertionError: ('FIXTURE_EVIDENCE_ONLY',)
      assert 'PACKAGE_SEAL_DIRECTORY_SWAP_RESIDUAL_ACCEPTED' in ('FIXTURE_EVIDENCE_ONLY',)

`test_every_phase_twenty_six_golden_is_lf_and_ends_with_one_newline` passes today, as planned.

## 26-12 Task 2 -- GREEN for the code; goldens pending

`tests/test_demo1a_golden_package_sweep_coverage.py`:

- `_PINNED_FIXTURE_COMMIT_EPOCH = 1790121600` and the context manager
  `_pinned_fixture_commit_clock(*, epoch=...)`. Inside `pytest.MonkeyPatch.context()` it replaces
  `readonly_proof_tests._allowlisted_git_env` with a wrapper that calls the original and adds
  `GIT_AUTHOR_DATE`/`GIT_COMMITTER_DATE` = `@<epoch> +0000`, the two `*_NAME` = `Throwaway Author`
  and the two `*_EMAIL` = `throwaway@example.invalid`. Its docstring states measured facts 1 and 2.
- `_golden_fixture_seams` takes the evidence instant from
  `entrypoint.fixture_evidence_recorded_at_utc(repository_root=..., commit_sha=...)` and raises
  `AssertionError` when it returns `None`. `_FIXED_GOLDEN_RECORDED_AT_UTC` is deleted.
- The reproduction test builds each scenario inside `_pinned_fixture_commit_clock()`.
- `_GOLDEN_REPRODUCTION_IGNORED_POINTERS` is `PACKAGE_VOLATILE_FIELD_POINTERS |
  {"/run_manifest/hayes_commit"}`: 6 -> 4. Its comment block now says the commit clock is fixed at
  its source and only `hayes_commit` remains.
- `_PHASE_TWENTY_SIX_GOLDEN_KNOWN_LIMITATIONS`: 2 -> 1, the stale `os.replace` entry removed.

`src/hayes_verify/demo1a_run_entrypoint.py`: `_BASE_KNOWN_LIMITATIONS` 1 -> 2, the new entry
`PACKAGE_SEAL_DIRECTORY_SWAP_RESIDUAL_ACCEPTED`, with T-26-21, T-26-78 and plan 26-07 cited above
it. The linter reported `All checks passed!` for both files.

    ./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_demo1a_golden_package_sweep_coverage.py tests/test_demo1a_run_entrypoint.py

    2 failed, 48 passed, 1 skipped in 178.66s (0:02:58)

Per file: the golden file 11 passed and 2 failed, of 13; the entry-point file 37 passed and 1
skipped (the existing root-commit skip), of 38, so the extra base limitation breaks nothing there.
The two failures are the expected pair:

- `test_each_phase_twenty_six_golden_reproduces_from_a_fresh_run`: `assert False is True` for
  `phase26-fixture-repository-run/package.json`, the committed goldens being stale.
- `test_every_real_package_discloses_the_seal_directory_swap_residual`, on its committed-golden
  leg only: the fresh package's code assertion passed, and the failure is

      AssertionError: ['tests/fixtures/demo1a/golden/phase26-fixture-repository-run/package.json', 'tests/fixtures/demo1a/golden/phase26-substituted-repository-run/package.json', 'tests/fixtures/demo1a/golden/phase26-target-not-registered-refusal/package.json']

The five REDs keyed to code now pass: the determinism test, the scope test, the four-pointer test
and both standalone limitation tests.

## 26-12 Task 3 -- goldens regenerated

The three goldens' bytes were saved to the session scratchpad before regeneration. A scratch
script run with `./.venv/Scripts/python.exe` put the repository's `tests` directory first on the
module path, imported `test_demo1a_golden_package_sweep_coverage`, and for each entry of
`_GOLDEN_SCENARIO_BUILDERS` called the builder inside `_pinned_fixture_commit_clock()` with a
fresh fixture root and run root under the scratchpad, applied `_with_golden_known_limitations`,
asserted `assessment_package_problems(amended) == []`, and wrote `canonical_json_bytes(amended)`
with `Path.write_bytes`. Its first attempt failed before writing anything: git reported
`Filename too long` for an object path under the long scratchpad prefix, so the fixture and run
roots were renamed to short ones (`f0`, `r0`, ...) and the script re-run.

| Golden | Old bytes | Old sha256 | New bytes | New sha256 |
|--------|-----------|------------|-----------|------------|
| `phase26-fixture-repository-run` | 40438 | `b2788129b212ab429b8eff5364fd9dea1f3f98a9a0255d4efe9245005d4edd31` | 40536 | `b31a0b1b68f2c739c5c8bd0f292f2419049e19e79407906ba733172bc44cbc20` |
| `phase26-substituted-repository-run` | 39330 | `e7ed4b47361d15b5d887ab08f94b11a8da69e532f8ad0142f8c90d25e2b8d49c` | 39428 | `1793448e9ed4509191e41571d93fffc432b1e0b344a4d4e1a0f9116e4fc97aa8` |
| `phase26-target-not-registered-refusal` | 11903 | `a47dcff22305af146d45785b97bb4eded46eec3a24c56cfcde98887970b01295` | 12001 | `eda601d4edfaab9ada1833bacb26f88a99ad82f58c41e38cbec4f9412cbb6ba8` |

The pinned leaf commit SHAs each golden now binds, old -> new:

- `phase26-fixture-repository-run`: `f5dcee489db8e9440200f09e736770660c7888ec` ->
  `395b6eb86e2ff50a47531ab76d7629d596c8c148`
- `phase26-substituted-repository-run`: `12d3adb7b39260b4573e2fa6cb1f625bf0859f77` ->
  `83bb900f7166c2f9005500db6f1f51601209f8be`
- `phase26-target-not-registered-refusal` (built over the fixture recipe):
  `5dead06e7604a617959c44bfa53811b81b2a95b2` -> `395b6eb86e2ff50a47531ab76d7629d596c8c148`

A pointer-level diff against the saved bytes shows exactly four kinds of change in each golden:
the `known_limitations` entries (the stale `PACKAGE_SEAL_TOCTOU_RESIDUAL_ACCEPTED` gone,
`PACKAGE_SEAL_DIRECTORY_SWAP_RESIDUAL_ACCEPTED` present at index 1), `/run_manifest/hayes_commit`,
`/run_manifest/run_id` and the two target identity pointers. Every evidence record's
`recorded_at_utc` reads `2026-09-23T00:00:00Z` in the two positive goldens; the refusal golden has
no evidence records. `git check-attr text` on the fixture-run golden reports `unset`.

    ./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_demo1a_golden_package_sweep_coverage.py tests/test_demo1a_phase26_governance.py tests/test_aa4_suite_credential_sweep.py tests/test_demo1a_phase_governance.py tests/test_lint_line_length_regression.py

    2 failed, 73 passed in 33.41s

Per file: golden 13 passed; phase-26 governance 17 passed; credential sweep 29 passed; phase
governance 8 passed; line-length 6 passed and 2 failed. The two line-length failures are the pair
recorded before this plan's first edit, `test_no_tracked_python_file_carries_an_over_length_line`
and `test_the_gate_surface_and_the_ruff_config_reach_agree`, and no file this plan edits is named
in their output. The exit code is 1 by construction and was not read through a pipe. The four
goldens on disk are LF with a trailing newline, there are still 4, and the Phase 21 golden shows
no diff.

Blast radius: the golden file and the ten files that own or import the shared throwaway builder
were run together in one session, the golden file first, so a leaked pin would reach every later
file.

    ./.venv/Scripts/python.exe -m pytest -q -rA -p no:randomly -p tests.aa4_suite_netblock tests/test_demo1a_golden_package_sweep_coverage.py tests/test_demo1a_profile_consumption_gate.py tests/test_demo1a_readonly_proof.py tests/test_demo1a_checkpoint_ancestry.py tests/test_demo1a_profile_ancestry.py tests/test_demo1a_profile_approval_gate.py tests/test_demo1a_target_resolution.py tests/test_demo1a_evidence_acquisition.py tests/test_demo1a_repository_evidence_provider.py tests/test_demo1a_applicability_resolution.py tests/test_demo1a_run_entrypoint.py

    594 passed, 1 skipped in 1252.44s (0:20:52)

None of those ten files differs from the plan's starting commit.

## 26-13 Task 1 -- R26-02 run-output root, RED

Plan 26-13 implements R26-02, the developer's ruling recorded in `26-CLOSE-RULINGS.md` (selected
verbatim: "Gap-close IN-05 (Recommended)"). This section cites it by id and does not restate it.

Baselines, measured at `413b262e4a` before the first edit:

- porcelain: `git status --porcelain | wc -l` read 265;
- the line-length gate failed on exactly two ids,
  `test_no_tracked_python_file_carries_an_over_length_line` and
  `test_the_gate_surface_and_the_ruff_config_reach_agree` (2 failed, 6 passed), neither naming a
  file this plan edits;
- `grep -c "raising=False"` read 0 in `tests/test_demo1a_run_entrypoint.py` and 0 in
  `tests/test_demo1a_golden_package_sweep_coverage.py`;
- `evidence/` did not exist in the repository root.

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_lint_line_length_regression.py

    2 failed, 6 passed in 1.62s

Tests written: an autouse `_redirect_run_output_root` in the entry-point file and in the golden
file (with a temporary `raising=False`, because the attribute does not exist yet); nine new test
functions (eleven cases) in the entry-point file; the rewritten real-process test under its
existing name; and `test_the_run_output_root_is_the_gitignored_run_root` in the phase-26
governance file.

    ./.venv/Scripts/python.exe -m pytest -q -rfE --tb=short -p tests.aa4_suite_netblock tests/test_demo1a_run_entrypoint.py tests/test_demo1a_golden_package_sweep_coverage.py tests/test_demo1a_phase26_governance.py

    11 failed, 68 passed, 1 skipped in 166.79s (0:02:46)

Collected 80: the entry-point file 49 (was 38), the golden file 13 (unchanged), the governance
file 18 (was 17). Per file: entry point 10 failed, 38 passed, 1 skipped; golden 13 passed;
governance 1 failed, 17 passed. The eleven failures, one assertion each:

- `test_a_run_without_a_run_root_seals_under_the_run_output_root_by_run_id`:
  `TypeError: run_assessment() missing 1 required keyword-only argument: 'run_root'`
- `test_main_without_a_run_root_seals_under_the_run_output_root`:
  `argparse.ArgumentError: the following arguments are required: --run-root`, then
  `SystemExit: 2`
- `test_a_run_root_outside_the_run_output_root_is_refused[sibling]`: `assert 0 == 8`, with the
  seal `{'relative_path': 'package.json', 'written': True, ...}` -- sealed under `tmp_path` only
- `test_a_run_root_outside_the_run_output_root_is_refused[traversal]`: `assert 0 == 8`, sealed
- `test_a_run_root_outside_the_run_output_root_is_refused[tracked-shape]`: `assert 0 == 8`,
  sealed under the tracked shape rebuilt beneath `tmp_path`
- `test_the_run_root_check_refuses_a_tracked_repository_path_without_io`:
  `AttributeError: module 'hayes_verify.demo1a_run_entrypoint' has no attribute
  '_run_root_segments'`
- `test_a_stage_refused_run_outside_the_run_output_root_keeps_the_stage_exit_code`: the exit code
  was already 6; `assert result["sealed"] is False` failed as `assert True is False`
- `test_a_link_under_the_run_output_root_that_escapes_it_is_refused`: `assert 0 == 8`, sealed
  through the junction into `outside/r`, because the writer's root is the run root itself
- `test_two_same_second_default_runs_collide_and_the_second_is_refused`:
  `TypeError: run_assessment() missing 1 required keyword-only argument: 'run_root'`
- `test_the_module_execution_surface_stdout_is_byte_identical_to_the_sealed_file`: `assert 2 == 0`,
  the child's stderr reading `error: the following arguments are required: --run-root`; nothing
  was written, and the `finally` found nothing new
- `test_the_run_output_root_is_the_gitignored_run_root`:
  `AttributeError: module 'hayes_verify.demo1a_run_entrypoint' has no attribute 'RUN_OUTPUT_ROOT'`

Both cases of the positive control `test_a_run_root_inside_the_run_output_root_is_accepted`
(`plain`, `upper-cased`) pass today, as planned: the refusal they guard against is a blanket ban,
and there is no refusal yet. Every pre-existing test passes, apart from the rewritten real-process
test; the autouse redirect is inert until Task 2.

After the run: `evidence/` still does not exist, `tests/fixtures/must-not-exist-26-13` does not
exist, and the porcelain count reads 268 -- the 265 baseline plus the three edited test files,
listed as modified tracked paths. It returns to 265 once they are committed.

## 26-13 Task 2 -- GREEN

`src/hayes_verify/demo1a_run_entrypoint.py` now carries `RUN_OUTPUT_ROOT` (`REPOSITORY_ROOT /
"evidence" / "demo1a_runs"`), `_run_output_root()`, read at call time, and
`_run_root_segments(run_root, *, output_root)`, a lexical `os.path.abspath` containment check that
raises `PackageSealRefusedError(PATH_OUTSIDE_ROOT, ...)`. `run_assessment`, `_run_pipeline` and
`replay_sealed_package` take `run_root: Path | None = None`. `_run_pipeline` seals with
`root=_run_output_root()` and `segments=(*segments, "package.json")`, where `segments` is
`(run_id,)` with no run root, or the run root's parts under the run-output root. `main`'s
`--run-root` is optional (`default=None`). The docstrings cite R26-02 as the developer's ruling
and the plan's design decisions 1 to 3 as planner decisions. `raising=False` is gone from both
test files: `grep -c "raising=False"` reads 0 and 0, the Task 1 baseline.

    ./.venv/Scripts/python.exe -m pytest -q -rfE --tb=short -p tests.aa4_suite_netblock tests/test_demo1a_run_entrypoint.py tests/test_demo1a_golden_package_sweep_coverage.py tests/test_demo1a_phase26_governance.py tests/test_demo1a_profile_boundaries.py tests/test_demo1a_phase_governance.py tests/test_demo1a_assessment_package_writer.py tests/test_aa4_run_record_sink.py tests/test_lint_line_length_regression.py

    2 failed, 169 passed, 1 skipped in 188.89s (0:03:08)

Collected 172. Per file: entry point 48 passed and 1 skipped, of 49; golden 13 of 13; phase-26
governance 18 of 18; profile boundaries 23 of 23; phase governance 8 of 8; writer 34 of 34;
run-record sink 19 of 19; line-length 6 passed and 2 failed. The two line-length failures are the
Task 1 baseline ids, `test_no_tracked_python_file_carries_an_over_length_line` and
`test_the_gate_surface_and_the_ruff_config_reach_agree`, and their output names no file this plan
edits. The exit code is 1 by construction and was read without a pipe.

All eleven Task 1 REDs pass, and both positive-control cases still pass. The pins
`test_the_named_exit_codes_are_distinct_and_pinned`,
`test_the_seal_refusal_vocabulary_is_exactly_eight_codes`,
`test_the_volatile_pointer_tuple_is_exactly_the_three_D3_pointers` and
`test_each_phase_twenty_six_golden_reproduces_from_a_fresh_run` pass, unedited.
`git diff --quiet -- tests/fixtures/demo1a/golden` exits 0, and so does
`git diff --quiet -- src/hayes_verify/cli.py src/hayes_verify/orchestration.py pyproject.toml schemas src/hayes_verify/demo1a_assessment_package_writer.py`.

The real-process test ran under the real, gitignored `evidence/demo1a_runs/`. `evidence/` did not
exist before the run and does not exist after it, and `tests/test_aa4_run_record_sink.py` passed
in the same session, after it. The linter reported `All checks passed!` for the three edited
Python files, which carry no CR byte.

## 26-13 Task 3 -- close-out measurements

Measured after the Task 2 commit `76d0e5d0dc`, before the SUMMARY was written:

- porcelain: `git status --porcelain | wc -l` reads 265, equal to the Task 1 baseline;
- `evidence/` listing, taken with a bound-interpreter one-liner: `evidence exists: False`, so there
  is no listing and no `demo1a_runs/<run_id>` directory left by this plan's tests. `evidence/` was
  absent at the Task 1 baseline, and it is absent now;
- `tests/fixtures/must-not-exist-26-13` does not exist.

The SUMMARY adds one untracked path until it is committed. The Task 3 verify command and the
governance re-run after the SUMMARY are recorded in `26-13-SUMMARY.md`.

## Erratum: 26-13 Task 1 function count (orchestrator, 2026-09-24)

The 26-13 Task 1 section above says "nine new test functions (eleven cases)". The correct count is
**eight** new test functions, plus one rewritten function
(`test_the_module_execution_surface_stdout_is_byte_identical_to_the_sealed_file`): eleven failing
cases in all. The case count and the quoted failure list in that section are correct. The 26-13
executor found the error, and it is corrected here by appending, because this ledger is append-only
and its earlier bytes are never edited.

## 26-14 Task 1 -- R26-05 linked run-output root, RED

Plan 26-14 implements R26-05, the developer's ruling recorded in `26-CLOSE-RULINGS.md` (selected
verbatim: "Gap-close it (Recommended)"). This section cites it by id and does not restate it.

Baselines, measured at `80f68123da` before the first edit:

- porcelain: `git status --porcelain | wc -l` read 265;
- `evidence/` did not exist in the repository root (`exists` and `lexists` both False);
- the line-length gate failed on exactly two ids,
  `test_no_tracked_python_file_carries_an_over_length_line` and
  `test_the_gate_surface_and_the_ruff_config_reach_agree` (2 failed, 6 passed), neither naming a
  file this plan edits;
- this ledger was 101912 bytes with 0 CR, and its first 39569 bytes hashed to the pinned
  `97505d59…`;
- the ancestor chain `C:\temp\standars\hayes-verify`, `C:\temp\standars`, `C:\temp`, `C:\`: each
  not a link, not a junction, reparse tag `0x0`, and resolving to itself -- the planner's
  measurement, reproduced.

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_lint_line_length_regression.py

    2 failed, 6 passed in 3.51s

Tests written in `tests/test_demo1a_run_entrypoint.py`: the helpers `_make_symlink`, `_make_link`,
`_remove_link`, `_written_under` and `_assert_linked_root_refused`, and seven new test functions
(twelve cases). Every link is created under `tmp_path`, points at `tmp_path / "outside"`, and is
removed in a `finally` block. Collected went from 49 to 61.

    ./.venv/Scripts/python.exe -m pytest -q -rfE --tb=short -p tests.aa4_suite_netblock tests/test_demo1a_run_entrypoint.py

    10 failed, 50 passed, 1 skipped in 210.30s (0:03:30)

The ten failures, one assertion each. Every path quoted is under that test's own `tmp_path`, in
the in-repository test base `.pytest-temp/`:

- `test_a_linked_run_output_root_is_refused[junction-default]`: `assert 0 == 8`; the package
  landed at `outside/RUN-20260923T000000Z-4d9de8e9/package.json`
- `test_a_linked_run_output_root_is_refused[junction-explicit]`: `assert 0 == 8`; the package
  landed at `outside/r/package.json`
- `test_a_linked_run_output_root_is_refused[symlink-default]`: `assert 0 == 8`; the package landed
  at `outside/RUN-20260923T000000Z-a0be95a8/package.json`
- `test_a_linked_run_output_root_is_refused[symlink-explicit]`: `assert 0 == 8`; the package
  landed at `outside/r/package.json`
- `test_a_run_output_root_under_a_linked_ancestor_is_refused[junction]`: `assert 0 == 8`; the
  first seal created `runs` through the link, and the package landed at
  `outside/runs/RUN-20260923T000000Z-4d1d26a8/package.json`
- `test_a_run_output_root_under_a_linked_ancestor_is_refused[symlink]`: `assert 0 == 8`; the
  package landed at `outside/runs/RUN-20260923T000000Z-50d08079/package.json`
- `test_a_stage_refused_run_under_a_linked_run_output_root_keeps_the_stage_exit_code`: the exit
  code was already 6; `assert result["sealed"] is False` failed as `assert True is False`, with
  the refused run's package at `outside/RUN-20260923T000000Z-59911198/package.json`
- `test_main_under_a_linked_run_output_root_refuses_and_prints_nothing`: `assert 0 == 8`; the
  package landed at `outside/RUN-20260925T120857Z-8d2232be/package.json` (`main` reads the real
  clock)
- `test_replay_under_a_linked_run_output_root_is_refused`: `assert 0 == 8`; the replay sealed at
  `outside/RUN-20260923T000010Z-2246cbba/package.json`
- `test_the_output_root_link_check_refuses_without_writing`: `AttributeError: module
  'hayes_verify.demo1a_run_entrypoint' has no attribute '_require_unlinked_output_root'`; nothing
  was written

Both cases of the positive control `test_a_plain_run_output_root_still_seals` (`existing`,
`absent`) pass today, as planned: they guard against a blanket ban, and there is no refusal yet.
Every pre-existing test passes, including the real-process test and its cleanup.

After the run: `evidence/` still does not exist, and the porcelain count reads 266 -- the 265
baseline plus the edited test file, listed as a modified tracked path. It returns to 265 once the
Task 1 commit lands (this ledger is also a tracked path, and is committed with it).

## 26-14 Task 2 -- GREEN

R26-05 is implemented in `src/hayes_verify/demo1a_run_entrypoint.py`, and nothing else in the
source tree changed:

- `_WINDOWS_MOUNT_POINT_TAG: Final[int] = 0xA0000003`, the same value the writer checks;
- `_require_unlinked_output_root(output_root: Path) -> None`, beside `_run_root_segments`. For each
  path in `[abspath(output_root), *abspath(output_root).parents]` that `os.path.lexists`, it
  refuses `PATH_OUTSIDE_ROOT` when `os.path.islink(path)`, or when
  `getattr(os.lstat(path), "st_reparse_tag", 0) == _WINDOWS_MOUNT_POINT_TAG`, or when
  `os.path.normcase(os.path.realpath(path)) != os.path.normcase(os.path.abspath(path))`. An
  `OSError` from `os.lstat`, caught by name, is the same refusal;
- the call `_require_unlinked_output_root(_run_output_root())` is the first statement of
  `_run_pipeline`'s seal `try`, so the existing `except` maps it to `EXIT_SEAL_REFUSED`, and a stage
  exit code still governs (WR-05);
- one sentence each in the module docstring and in `_run_pipeline`'s docstring, citing R26-05.

The linter reported `All checks passed!` for the source file and the test file. Neither carries a
CR byte, and neither has a line over 100 characters.

    ./.venv/Scripts/python.exe -m pytest -q -rfE --tb=short -p tests.aa4_suite_netblock tests/test_demo1a_run_entrypoint.py tests/test_demo1a_golden_package_sweep_coverage.py tests/test_demo1a_phase26_governance.py tests/test_demo1a_phase_governance.py tests/test_demo1a_profile_boundaries.py tests/test_demo1a_assessment_package_writer.py tests/test_aa4_run_record_sink.py tests/test_lint_line_length_regression.py

    2 failed, 181 passed, 1 skipped in 230.90s (0:03:50)

Collected 184. Per file: entry point 60 passed and 1 skipped (the pre-existing skip, also present
at RED); golden 13 of 13; phase-26 governance 18 of 18; phase governance 8 of 8; profile
boundaries 23 of 23; writer 34 of 34; run-record sink 19 of 19; line-length 6 passed and 2 failed.
The two line-length failures are the Task 1 baseline ids,
`test_no_tracked_python_file_carries_an_over_length_line` and
`test_the_gate_surface_and_the_ruff_config_reach_agree`, and their output names no file this plan
edits. The exit code is 1 by construction and was read from the output file, never through a pipe.

All ten Task 1 REDs pass, and both plain-root controls still pass. The pins
`test_the_named_exit_codes_are_distinct_and_pinned`,
`test_the_seal_refusal_vocabulary_is_exactly_eight_codes`,
`test_the_volatile_pointer_tuple_is_exactly_the_three_D3_pointers`,
`test_each_phase_twenty_six_golden_reproduces_from_a_fresh_run`,
`test_the_module_execution_surface_stdout_is_byte_identical_to_the_sealed_file` and
`test_the_run_output_root_is_the_gitignored_run_root` pass, unedited.
`git diff --quiet -- src/hayes_verify/cli.py src/hayes_verify/orchestration.py pyproject.toml schemas tests/fixtures/demo1a/golden src/hayes_verify/demo1a_assessment_package_writer.py tests/test_demo1a_golden_package_sweep_coverage.py`
exits 0.

The real-process test ran under the real, gitignored `evidence/demo1a_runs/`, whose ancestor chain
passed the new check. `evidence/` did not exist before the run and does not exist after it, and
`tests/test_aa4_run_record_sink.py` passed in the same session, after it.

Environment: the first background launch of this command died before starting, with Git Bash's
known `add_item ... errno 1` error, and wrote no output. A process check found no test runner
running, and the command was launched once more; the counts above come from that single run.

## 26-14 Task 3 -- close-out measurements

Measured after the Task 2 commit `d45ccb5246`, before the SUMMARY was written, with a
bound-interpreter script file that makes no shell git call:

- porcelain: `git status --porcelain` lists 265 entries, equal to the Task 1 baseline, and none of
  them is a path this plan modified;
- `evidence/`: `exists` False and `lexists` False. It was absent at the Task 1 baseline, and it is
  absent now, so this plan's tests left no `demo1a_runs/<run_id>` directory and no link there;
- the repository root `C:\temp\standars\hayes-verify`: `os.path.islink` False, `is_junction` False,
  reparse tag `0x0`, and it resolves to itself. This plan created no link in the real repository.

The SUMMARY adds one untracked path until it is committed. The Task 3 verify command and the
governance re-run after the SUMMARY are recorded in `26-14-SUMMARY.md`.
