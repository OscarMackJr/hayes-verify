---
phase: 30-live-transport-proven-offline
fixed_at: 2026-09-29T15:15:13Z
review_path: .planning/phases/30-live-transport-proven-offline/deferred-items.md
iteration: 3
findings_in_scope: 2
fixed: 2
skipped: 0
held_for_developer: 0
status: all_fixed
---

# Phase 30: Code Review Fix Report, Round 3 (DI-30-R2-01)

**Fixed at:** 2026-09-29T15:15:13Z
**Source:** the developer's two rulings in `deferred-items.md` § DI-30-R2-01, which amend
`30-REVIEW-FIX-2.md` by new commits.
**Iteration:** 3
**Base:** HEAD b2cd066afd (porcelain 265). **After the fixes:** HEAD c9894072dd, 2 commits.

**Summary:**
- Rulings in scope: 2, "No package, exit 14 (Recommended)" and "Yes, add follow-up
  (Recommended)".
- Applied: 2
- Skipped: 0
- Assertion changes: exactly one test's assertions changed,
  `test_a_raising_finish_clock_is_a_governed_stop_after_every_get`, which the first ruling
  authorises. The test file diff `b2cd066afd..HEAD` has 11 removed lines:
  - 9 in that test, covering its docstring and assertions;
  - 1 in the § 6g section comment, which described the old behaviour;
  - 1 in the run-status test's docstring, under ruling 2.

## Fixed Issues

### Ruling 1: A raising finish clock gives no package and exit 14

**Files modified:** `src/hayes_verify/demo1b_evidence_acquisition.py`, `tests/test_demo1b_live_assessment_run.py`
**Commit:** d67bf8b61a
**Status:** fixed: requires human verification (this changes the exception handling in production code)

**Applied fix:**
- In `run_live_assessment`, the finish-clock `except` now returns immediately, in the same shape
  as the malformed-finish-instant refusal. It returns:
  - `package None`, `written False` and `package_sha256 None`;
  - `exit_code EXIT_RUN_FAILED` (14);
  - `run_refusal RUN_UNCLASSIFIED_FAILURE`;
  - `stage_refusal` unchanged;
  - `retained_artifact_ids` from the `RetainingFetch`.
- Nothing is written after the GETs, and the retained responses stay on disk. The start
  instant is never substituted for the finish instant, so round 2's "finished_at_utc repeats the
  start instant" limitation is gone.
- Round 2's handling of the tally, the success tail and assembly is unchanged, so those paths
  still write their package.
- The docstring and the R2-WR-01 comment now describe the finish clock separately.
- The E1/E2 anchor line `            control_results = evaluated_results` is byte-identical, and it
  is still the only occurrence.

**Test change (authorised by the ruling):**
`test_a_raising_finish_clock_is_a_governed_stop_after_every_get` now asserts:
- exit 14 and `run_refusal == RUN_UNCLASSIFIED_FAILURE`;
- `package is None`, `written is False`, `package_sha256 is None` and no `package.json`;
- retained ids equal to the clean run's and non-empty, and each `retained_responses/RESP-*.json`
  is on disk;
- exactly two clock readings.

**Judgement calls for the developer:**
- **Where the code is recorded.** `RUN_UNCLASSIFIED_FAILURE` goes in `run_refusal`, not
  `stage_refusal`. This matches the other no-package run-level refusals: `RUN_CLOCK_INVALID` at
  finish, and the `resolve_head_commit` failure.
- **Precedence.** Exit 14 applies even if an earlier stage refused, for example on an acquisition
  refusal followed by a raising finish clock. The ruling reads "the live run returns exit 14"
  without condition, and this mirrors the malformed finish instant, which returns exit 10
  whatever came before. The earlier stage's code is kept in `stage_refusal`.

**RED, recorded before GREEN:** the test was changed first and run against the round-2 code.
The log is in `scratchpad/r3_red1.log`.
```
E       AssertionError: assert None == 'RUN_UNCLASSIFIED_FAILURE'
FAILED tests/test_demo1b_live_assessment_run.py::test_a_raising_finish_clock_is_a_governed_stop_after_every_get
1 failed, 28 deselected in 13.88s
```
The exit-code assertion already held under round 2, because that code also gave 14. The first
assertion to fail was the one on the missing no-package `run_refusal`.

**GREEN:**
```
1 passed, 28 deselected in 13.28s
```
- The run file together with `tests/test_demo1b_evidence_acquisition.py`, before the commit:
  `49 passed in 192.40s (0:03:12)`.
- **Revert mutant `G2_finish_clock_substitutes_start`.** It restores round 2's substitution, in
  memory, via `scratchpad/r3_mutrun.py`. The changed test kills it:
  `FAILED ...::test_a_raising_finish_clock_is_a_governed_stop_after_every_get` / `1 failed, 29
  deselected in 13.07s`.

### Ruling 2: Correct the docstring and isolate a tally failure after a successful evaluation

**Files modified:** `tests/test_demo1b_live_assessment_run.py`
**Commit:** c9894072dd
**Status:** fixed (a test-only change, additive)

**Applied fix:**
- **Docstring.** The docstring of `test_a_raising_run_status_tally_is_a_governed_stop_after_every_get`
  no longer says "after a complete evaluation". It now states:
  - evaluation fails first, because `evaluate_every_control` calls `run_status_of` itself;
  - the tally over the empty result set then fails again;
  - the isolated case is the new test, which it names.
- **New test,** `test_a_tally_failure_after_a_successful_evaluation_is_a_governed_stop`:
  - `evaluate_every_control` is wrapped. The real evaluator runs unpatched, and only after it
    returns is `run_status_of` monkeypatched to raise. The patch therefore fires at the run's own
    tally only.
  - The test asserts one evaluation with 21 results, the same count as the clean run, and no
    `input_problems`.
  - It asserts exactly one tally call over the evaluator's results.
  - It then asserts the late governed stop through `_assert_a_late_governed_stop`: exit 14 and
    `RUN_UNCLASSIFIED_FAILURE`, `written is True`, `package.json` on disk, and
    `live_assessment_package_problems == []`. It also asserts empty results and evidence,
    `NO_CONTROL_RESOLVED`, the tally statement, and retained ids equal to the clean run's.
  - It asserts exactly one `RUN_UNCLASSIFIED_FAILURE` limitation, zeroed `per_state_counts`, and
    a non-None `package_sha256`.

**RED, as a mutation, because the behaviour already existed:** mutant `G1_tally_wrapper_removed`
removes the tally's `try/except` in memory. Log: `scratchpad/r3_red2_G1.log`.
```
FAILED tests/test_demo1b_live_assessment_run.py::test_a_raising_run_status_tally_is_a_governed_stop_after_every_get
FAILED tests/test_demo1b_live_assessment_run.py::test_a_tally_failure_after_a_successful_evaluation_is_a_governed_stop
2 failed, 28 deselected in 19.96s
```
In both, the failure is `E       ValueError: planted run-status failure`, which escapes the run.

**GREEN**, for the two run-status tests and the finish-clock test:
```
3 passed, 27 deselected in 24.86s
```

## Final runs (one Python process at a time, `-p tests.aa4_suite_netblock`)

- The lines below are verbatim from `scratchpad/r3_final/status.log`.
- The script, `scratchpad/r3_final_runs.sh`, is round 2's `r2fix_final_runs.sh` with only the
  output directory and the comment changed.
- The process count was 0 before each launch.
```
demo1b_all exit=0 :: 299 passed in 201.16s (0:03:21)
profile_boundaries exit=0 :: 23 passed in 3.78s
certification exit=0 :: 17 passed in 6.86s
line_length exit=0 :: 8 passed in 2.36s
fmut done :: 12 KILLED, 0 SURVIVED, 0 APPLY-ERROR
r1mut done :: 65 KILLED, 1 SURVIVED, 0 APPLY-ERROR
```
- `demo1b_all` is every `tests/test_demo1b_*.py`: round 2's 298 plus the 1 new test.
- `line_length` is `tests/test_lint_line_length_regression.py`.
- The survivor among round 1's 66 mutants is P4, as disclosed:
  `P4_non_blob_entry_read exit=0 SURVIVED |  | 17 passed in 0.13s`.
- E1 is still KILLED by the earning test:
  `E1_run_rewrites_outcomes_in_place exit=1 KILLED | FAILED tests/test_demo1b_live_assessment_run.py::test_the_run_assigns_no_outcome_of_its_own  | 1 failed, 29 passed in 173.24s (0:02:53)`.

**Clean recorded run and replay** (the reviewer's `r2v_probe.py replay`, unchanged):
```
orig: exit=0 stage=None run=None written=True kl=['LIVE_PACKAGE_NOT_PROMOTED', 'PLATFORM_ALERT_FLAG_MAY_BE_ABSENT'] results=21 ev=3 status=NO_CONTROL_RESOLVED schema_errors=0
replayed: exit=0 stage=None run=None written=True kl=['LIVE_PACKAGE_NOT_PROMOTED', 'PLATFORM_ALERT_FLAG_MAY_BE_ABSENT'] results=21 ev=3 status=NO_CONTROL_RESOLVED schema_errors=0
byte-identical package: True outcomes ['UNSUPPORTED'] 21
```

**Other checks:**
- **Lint.** `ruff check` reports "All checks passed!" on the edited files only.
- **Line endings.** Both files are LF-only, with 0 CR bytes.
- **Frozen surfaces.** `git diff --name-only b2cd066afd HEAD` lists only the two edited files.
  - The demo1a frozen-bytes check prints `EXIT=0`, and so does the demo1b schema and contract
    fixture check.
  - No fixture, recorded corpus, STATE, ROADMAP or REQUIREMENTS file was touched, and no module
    was added.
  - `tests/test_demo1a_profile_boundaries.py` is unchanged, so SEC-23-01 stays at 43 and 9.
- **Porcelain.** 265 after each commit, and 266 with this uncommitted report.

## Deviations from the fixer workflow (disclosed)

- **No separate git worktree**, as in rounds 1 and 2. The porcelain counts and the venv binding
  (T-1-28) belong to the main tree. No sentinel or temp branch was created.
- **Commits** used `git add -- <paths>` and `git commit`. No `--amend` and no banned git verb was
  used, and no rollback was needed.
- **Commit atomicity.** The two rulings were applied in sequence, and each was committed before
  the next edit began, so no blob splitting was needed.
- This report is not committed.

---

_Fixed: 2026-09-29T15:15:13Z_
_Fixer: Claude (gsd-code-fixer)_
_Iteration: 3_
