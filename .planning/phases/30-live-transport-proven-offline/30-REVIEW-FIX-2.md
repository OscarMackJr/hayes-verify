---
phase: 30-live-transport-proven-offline
fixed_at: 2026-09-29T14:14:08Z
review_path: .planning/phases/30-live-transport-proven-offline/30-REVIEW-2.md
iteration: 2
findings_in_scope: 2
fixed: 2
skipped: 0
held_for_developer: 0
status: all_fixed
---

# Phase 30: Code Review Fix Report, Round 2

**Fixed at:** 2026-09-29T14:14:08Z
**Source review:** .planning/phases/30-live-transport-proven-offline/30-REVIEW-2.md
**Iteration:** 2
**Base:** HEAD 26d4aaf9c1 (porcelain 265). **After the fixes:** HEAD 493128c199, 2 commits.

**Summary:**
- Findings in scope: 2 (R2-WR-01, R2-WR-02). The three Info findings are listed at the end only.
- Fixed: 2
- Skipped: 0
- Held for the developer: 0. No existing assertion was changed. The test file diff
  `26d4aaf9c1..HEAD` has 0 removed lines.

## Fixed Issues

### R2-WR-01: Exceptions after acquisition but before the write still escape

**Files modified:** `src/hayes_verify/demo1b_evidence_acquisition.py`, `tests/test_demo1b_live_assessment_run.py`
**Commit:** fdbcd303a6
**Status:** fixed: requires human verification (this changes exception handling in production code)

**Applied fix:**
- The success tail's reads, `_evidence_records_of` and
  `_split_conditions(evaluated_results, evaluated["unresolved_conditions"])`, now run inside the
  late WR-01 catch-all. The `else:` branch only assigns the results. The E1/E2 anchor line
  `            control_results = evaluated_results` is byte-identical, and it is still the only
  occurrence.
- Three steps are each wrapped, and each routes to one nested helper, `_record_late_failure`:
  - the tally (`_per_state_counts_of` and `run_status_of`);
  - the finish `clock()`;
  - the package assembly, now a nested `_assemble_package()`.
- `_record_late_failure` does the following:
  - It sets `EXIT_RUN_FAILED` and `RUN_UNCLASSIFIED_FAILURE`, unless an earlier stage's own code
    already governs. This is the same rule as round 1's write-stage catch-all.
  - It falls back to an empty result set, using `_EMPTY_RUN_STATUS`.
  - It appends a `RUN_UNCLASSIFIED_FAILURE` limitation. The limitation names only the exception
    type, never its message.
- The package is still written wherever it can be:
  - A failed assembly is retried once over the empty result set.
  - Only if the retry also raises does the run return `written=False`, `package=None` and a
    non-zero exit, and it still does not raise.
- `_EMPTY_RUN_STATUS = demo1a_control_evaluators.run_status_of(())` is read once, at import. This
  uses the existing, allowed `run_status_of` attribute, so the governance import row is
  unchanged and no status literal was added. A monkeypatched or raising `run_status_of` therefore
  cannot stop the fallback package.
- No module was added, and no schema or fixture was touched.

**Judgement calls for the developer:**
- **A raising finish clock.** The developer's constraint requires exit 14 and a written,
  schema-valid package. The schema needs a `finished_at_utc`, so the package records the start
  instant (the last reading the run clock returned) as `finished_at_utc`. The limitation says so
  verbatim: "finished_at_utc repeats the start instant, the last instant the run clock returned".
  This departs from the reviewer's sketch, which routed the case to `EXIT_RUN_CLOCK_REFUSED` with
  no package.
- **A malformed but non-raising finish instant** is unchanged: it still gives
  `EXIT_RUN_CLOCK_REFUSED` with no package. As a result, a raising finish clock now writes a
  package, and a malformed finish instant does not.
- **Every late failure empties the results**, including the finish-clock case, where the 21
  results are themselves sound. This keeps "non-zero exit implies `control_results == []`" true
  for every governed stop.
- **Duplicate limitation codes are possible.** When the evaluator itself raises and a later
  step raises again, the package carries two `RUN_UNCLASSIFIED_FAILURE` limitations, one per
  cause. The schema admits this, and the 298-test run is green.

**Named tests.** Each probe test asserts:
- exit 14 (`EXIT_RUN_FAILED`) and `RUN_UNCLASSIFIED_FAILURE`;
- `written is True`, `package.json` on disk, and `live_assessment_package_problems == []`;
- empty results and evidence, and `NO_CONTROL_RESOLVED`;
- the cause statement;
- retained artifact ids equal to the clean run's, which proves the stop came after every GET.

The tests are:
- probe `split_keyerror`:
  `test_an_evaluation_result_without_its_conditions_is_a_governed_stop_after_every_get`
- probe `run_status_raises`: `test_a_raising_run_status_tally_is_a_governed_stop_after_every_get`
- probe `finish_clock_raises`: `test_a_raising_finish_clock_is_a_governed_stop_after_every_get`.
  It also asserts `finished_at_utc == started_at_utc` and exactly two clock readings.
- assembly, added beyond the probes: `test_a_package_assembly_failure_is_a_governed_stop`. When
  assembly fails once, the retried package is written with exit 14. When it always fails, the
  run returns exit 14 with `written False` and `package None`, writes no `package.json`, and does
  not raise.

**RED evidence.** `scratchpad/r2fix_red.py` swaps in HEAD 26d4aaf9c1's `run_live_assessment` in
memory, without writing any repository file. Against the pre-fix code, the four R2-WR-01 tests
fail, and the R2-WR-02 test passes, as expected, because it pins behaviour that was already
correct:
```
FAILED tests/test_demo1b_live_assessment_run.py::test_an_evaluation_result_without_its_conditions_is_a_governed_stop_after_every_get
FAILED tests/test_demo1b_live_assessment_run.py::test_a_raising_run_status_tally_is_a_governed_stop_after_every_get
FAILED tests/test_demo1b_live_assessment_run.py::test_a_raising_finish_clock_is_a_governed_stop_after_every_get
FAILED tests/test_demo1b_live_assessment_run.py::test_a_package_assembly_failure_is_a_governed_stop
4 failed, 1 passed in 46.41s
```
Against the fixed code, the reviewer's own `r2v_probe2.py` (unchanged) prints:
```
split_keyerror: returned exit=14 written=True
run_status_raises: returned exit=14 written=True
finish_clock_raises: returned exit=14 written=True
```

**Disclosure: what `run_status_raises` actually exercises.** `evaluate_every_control` itself
calls `run_status_of` (`demo1a_control_evaluators.py:918`). The probe's always-raising patch
therefore first fails inside evaluation, which the late catch-all already classified in round 1.
It fails again at the tally over `()`, the site that escaped before this fix. The test reproduces
the probe exactly and kills removal of the tally wrapper. However:
- Its docstring's phrase "after a complete evaluation" is inaccurate.
- Its `statement_part` check passes on the second of two `RUN_UNCLASSIFIED_FAILURE` limitations.
- No test isolates a tally failure that follows a successful evaluation, for example a patch
  that raises only on its second call.

The fix for this is additive: correct the docstring and add the isolated case. It was not made,
because the developer's constraint allows one commit per finding and forbids `--amend`. It is
recommended as a follow-up.

### R2-WR-02: The write-stage catch-all's non-zero exit is not pinned (mutant F6 survived)

**Files modified:** `tests/test_demo1b_live_assessment_run.py`
**Commit:** 493128c199
**Status:** fixed (a test-only change)

**Applied fix:** Added `test_a_write_stage_failure_exits_non_zero_and_an_earlier_stage_code_governs`,
with two cases:
- **Clean recorded run with a raising write.** `writer.write_live_package` is patched to raise
  `RuntimeError`. The test asserts `EXIT_RUN_FAILED` and `!= EXIT_OK`,
  `RUN_UNCLASSIFIED_FAILURE`, `written is False`, `package_sha256 is None` and no `package.json`.
- **An earlier stage refusal is present.** The repository GET returns 429. The test asserts that
  the stage's own `EXIT_TARGET_UNAVAILABLE` and `TARGET_RESOLUTION_UNAVAILABLE` still govern,
  with `written is False`.

**Mutant F6 is now KILLED**, re-run with the reviewer's `r2v_mutrun.py` (unchanged):
```
F6_wr01_write_catchall_exit_zero exit=1 KILLED | FAILED tests/test_demo1b_live_assessment_run.py::test_a_write_stage_failure_exits_non_zero_and_an_earlier_stage_code_governs  | 1 failed, 28 passed in 169.54s (0:02:49)
```

**Commit atomicity.** Both findings add tests to the same file. The R2-WR-01 commit staged a
scratchpad-built blob of that file without the R2-WR-02 section (`scratchpad/r2fix_split.py`,
then `git hash-object -w` and `git update-index --cacheinfo`). The R2-WR-02 commit then staged
the working file. No hunk was reverted in the working tree, and no banned git verb was used.

## Final runs (one Python process at a time, `-p tests.aa4_suite_netblock`)

These lines are verbatim from `scratchpad/r2fix_final/status.log`, produced by
`scratchpad/r2fix_final_runs.sh`. The process count was 0 before each launch.
```
demo1b_all exit=0 :: 298 passed in 194.09s (0:03:14)
profile_boundaries exit=0 :: 23 passed in 2.26s
certification exit=0 :: 17 passed in 5.97s
line_length exit=0 :: 8 passed in 2.68s
fmut done :: 12 KILLED, 0 SURVIVED, 0 APPLY-ERROR
r1mut done :: 65 KILLED, 1 SURVIVED, 0 APPLY-ERROR
```
- `demo1b_all` is every `tests/test_demo1b_*.py`: 293 in round 1, plus the 5 new tests.
- `line_length` is `tests/test_lint_line_length_regression.py`.

**Clean run and replay.** The reviewer's `r2v_probe.py replay` was run unchanged, from the same
status log, with this excerpt:
```
orig: exit=0 stage=None run=None written=True kl=['LIVE_PACKAGE_NOT_PROMOTED', 'PLATFORM_ALERT_FLAG_MAY_BE_ABSENT'] results=21 ev=3 status=NO_CONTROL_RESOLVED schema_errors=0
replayed: exit=0 stage=None run=None written=True kl=['LIVE_PACKAGE_NOT_PROMOTED', 'PLATFORM_ALERT_FLAG_MAY_BE_ABSENT'] results=21 ev=3 status=NO_CONTROL_RESOLVED schema_errors=0
byte-identical package: True outcomes ['UNSUPPORTED'] 21
```

**The reviewer's 12 fix-mutants**, from `scratchpad/r2fix_final/fmut/summary.txt`. All are
KILLED, and F6 is shown above.
```
F1_wr04_order_reverted exit=1 KILLED | FAILED tests/test_demo1b_live_assessment_run.py::test_a_profile_refusal_is_reached_before_any_fetch  | 1 failed, 28 passed in 147.30s (0:02:27)
F2_cr01_refusal_ignored exit=1 KILLED | ... | 7 failed, 22 passed in 216.94s (0:03:36)
F3_cr01_exit_zero exit=1 KILLED | ... | 7 failed, 22 passed in 163.58s (0:02:43)
F4_wr01_resolution_catchall_removed exit=1 KILLED | FAILED tests/test_demo1b_live_assessment_run.py::test_an_unclassified_failure_is_a_governed_stop_never_a_crash  | 1 failed, 28 passed in 161.58s (0:02:41)
F5_wr01_late_catchall_removed exit=1 KILLED | FAILED tests/test_demo1b_live_assessment_run.py::test_a_raising_run_status_tally_is_a_governed_stop_after_every_get FAILED tests/test_demo1b_live_assessment_run.py::test_an_evaluation_result_without_its_conditions_is_a_governed_stop_after_every_get FAILED tests/test_demo1b_live_assessment_run.py::test_an_unclassified_failure_is_a_governed_stop_never_a_crash  | 3 failed, 26 passed in 173.16s (0:02:53)
F6_wr01_write_catchall_exit_zero exit=1 KILLED | FAILED tests/test_demo1b_live_assessment_run.py::test_a_write_stage_failure_exits_non_zero_and_an_earlier_stage_code_governs  | 1 failed, 28 passed in 169.54s (0:02:49)
F12_cr01_read_error_dropped exit=1 KILLED | ... | 6 failed, 23 passed in 163.44s (0:02:43)
F7_wr01_github_get_catch_removed exit=1 KILLED | FAILED tests/test_demo1b_github_transport.py::test_a_response_side_exception_is_a_classified_transport_failure_never_a_raise FAILED tests/test_demo1b_live_assessment_run.py::test_an_unclassified_failure_is_a_governed_stop_never_a_crash  | 2 failed, 51 passed in 169.97s (0:02:49)
F8_wr05_key_binding_removed exit=1 KILLED | FAILED tests/test_demo1b_live_target_resolution.py::test_a_registry_entry_that_is_not_its_own_keys_registration_is_a_precondition_error  | 1 failed, 14 passed in 0.14s
F9_wr03_binding_removed exit=1 KILLED | FAILED tests/test_demo1b_retained_response_replay_provider.py::test_a_retained_set_not_bound_to_its_files_or_not_contiguous_is_refused  | 1 failed, 9 passed in 1.18s
F10_wr03_contiguity_removed exit=1 KILLED | FAILED tests/test_demo1b_retained_response_replay_provider.py::test_a_retained_set_not_bound_to_its_files_or_not_contiguous_is_refused  | 1 failed, 9 passed in 0.57s
F11_wr02_reverted exit=1 KILLED | FAILED tests/test_demo1b_github_transport.py::test_read_commit_is_total_over_a_malformed_commit_or_tree_block  | 1 failed, 23 passed in 0.20s
```
In the F2, F3 and F12 lines, the `...` stands for the first three FAILED ids, which appear in
full in the summary file.

**Round 1's 66 mutants.** These were run with `mutants.py` and `mutrun.py` unchanged, from
`scratchpad/r2fix_final/r1mut/summary.txt`. The result is 65 KILLED and 1 SURVIVED, and the
survivor is P4, as disclosed:
```
P4_non_blob_entry_read exit=0 SURVIVED |  | 17 passed in 0.24s
E1_run_rewrites_outcomes_in_place exit=1 KILLED | FAILED tests/test_demo1b_live_assessment_run.py::test_the_run_assigns_no_outcome_of_its_own  | 1 failed, 28 passed in 166.31s (0:02:46)
E2_run_rewrites_outcome_value_in_place exit=1 KILLED | FAILED tests/test_demo1b_live_assessment_run.py::test_a_recorded_live_run_writes_a_valid_live_package FAILED tests/test_demo1b_live_assessment_run.py::test_a_replay_of_a_retained_set_missing_its_last_artifact_is_refused  | 5 failed, 15 passed, 9 errors in 109.13s (0:01:49)
```
**E2's kill profile changed**, from 1 failed to 5 failed plus 9 errors:
- `_split_conditions` now runs before the anchor line, so E2's rewritten
  `HUMAN_REVIEW_REQUIRED` outcomes no longer re-route their conditions.
- The package therefore fails the schema, and the module-scoped `_clean_run` fixture errors.
- The earning test `test_the_run_assigns_no_outcome_of_its_own` is still among E2's failures,
  checked in `r1mut/E2_run_rewrites_outcome_value_in_place.log`.

**Other checks:**
- Lint: `ruff check` reports "All checks passed!" on the two edited files only.
- Line endings: LF-only, in the working tree and in both HEAD blobs.
- Frozen surfaces: `git diff --name-only 26d4aaf9c1 HEAD` lists only the two edited files. No
  demo1b schema or fixture, recorded corpus, demo1a file, STATE, ROADMAP or REQUIREMENTS was
  touched. `tests/test_demo1a_profile_boundaries.py` is byte-unchanged, so SEC-23-01 stays at 43
  and 9.
- Porcelain: 265 at HEAD after both commits, and 266 with this report.

## Deviations from the fixer workflow (disclosed)

- **No separate git worktree.** The fixes were made on the main tree, as in round 1. The
  developer's porcelain counts are measured on this tree. The venv binding (T-1-28) resolves this
  tree's `src`, so a `/tmp` worktree would test the wrong checkout. No sentinel or temp branch
  was created, and none is left behind.
- **Commits** used `git add -- <paths>` and `git commit`, not `gsd-sdk query commit`.
- This report is not committed.

## Info findings (out of scope for `critical_warning`, listed only)

- **R2-IN-01:** WR-07's runtime assertions depend on the environment, so only the AST half is
  load-bearing.
- **R2-IN-02:** A retention failure inside a provider is coded as provider-unavailable, and
  acquisition keeps fetching after it.
- **R2-IN-03:** P4 still survives (IN-04), as disclosed. It is re-confirmed above.

---

_Fixed: 2026-09-29T14:14:08Z_
_Fixer: Claude (gsd-code-fixer)_
_Iteration: 2_
