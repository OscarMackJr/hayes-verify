---
phase: 59-verify-and-vendor-ems-verify-record-byte-copy-pin-record
plan: 02
subsystem: records
tags: [regression-baseline, pytest-run, evidence, EREG-01, Q11]
provides: ["59-EREG-BASELINE-RUN.txt, the EREG-01 baseline transcript (EV59-B)"]
affects: [59-03, 59-05, 59-06]
key-files: {created: [59-EREG-BASELINE-RUN.txt, 59-02-SUMMARY.md], modified: []}
key-decisions: ["run B (the sweep watchlist) is an agent choice (planner), not a ruling"]
requirements-completed: []
duration: 17min
completed: 2026-11-21
---

Dispatch rule: .planning/v6.4-DISPATCH-RULE.md (orchestrator-run; no executor dispatched)

# Phase 59 Plan 02: EREG-01 baseline Summary

**Runs A and B each ran once at `4bb17d4313`, in the background, unpiped and alone. Both exited 0 with no FAILED or
ERROR node: A `1089 passed in 613.01s (0:10:13)`, B `348 passed in 334.55s (0:05:34)`. The transcript was written by
code and committed alone as EV59-B, before any v6.4 file outside `.planning/` exists.** EREG-01 is verified in Phase 61,
so `requirements-completed` is empty.

## Figures

- **PLAN_BASE (the run commit):** `4bb17d4313789856ac8ffb3ace0a8f7509944df5`. No commit landed between the first launch
  and EV59-B.
- **EV59-B:** `795b89251c533b47b0be2078ac3ad66b2fe8a535`. It adds only `59-EREG-BASELINE-RUN.txt`, and its parent is
  PLAN_BASE.
- **Run A:** the ten EREG-01 files.
  - Window (UTC): `2026-11-21T00:05:42Z` to `2026-11-21T00:15:56Z`.
  - Pre-launch process count 0; `PYTEST_EXIT=0`.
  - Final line `1089 passed in 613.01s (0:10:13)`.
  - 1089 PASSED, 0 FAILED, 0 ERROR, 0 SKIPPED.
  - Kernel-Power 506/507: `none`.
- **Run B:** the 13-file watchlist. It is an agent choice (the planner's), not a ruling.
  - Window (UTC): `2026-11-21T00:16:36Z` to `2026-11-21T00:22:12Z`. It started after run A ended.
  - Pre-launch process count 0; `PYTEST_EXIT=0`.
  - Final line `348 passed in 334.55s (0:05:34)`.
  - 348 PASSED, 0 FAILED, 0 ERROR, 0 SKIPPED.
  - Kernel-Power 506/507: `none`.
- **Pre-registered expectation:** run A about 1,030 s, expected exit 0 with 0 FAILED and 0 ERROR. Measured 613.01 s
  with exit 0. The time differs from the estimate. It is recorded as measured, not adjusted.
- **`59-DISPATCH-CHECK.py.txt --end EV59-B`**, verbatim:

  ```
  PLANS 6
  INFO D8 not yet applicable
  PROBLEMS 0
  ```
- **Task verifies:** Task 2's one-liner printed `1437`, `0` and `TASK2_OK`.

## Dirty worktree at run time

Both runs read the developer's uncommitted bytes. The result may depend on them; their effect is not assumed
harmless.

- `# worktree_diff_names: 9 CLAUDE.md examples/pilot_request.json generated/wave2d/evaluator-expansion/priority2_remaining_family_plan.json generated/wave2d/evaluator-expansion/priority2_remaining_implementation_backlog.json generated/wave2d/evaluator-expansion/priority2_remaining_summary.json scripts/Build-Wave2DPriority2RemainingBacklog.ps1 scripts/Protect-HayesVerifyDefaultBranch.ps1 scripts/build_priority2_remaining_backlog.py tests/demo3_run_request_draft.py`
- `# worktree_diff_sha256: d84eeab91bacc574086da89d0c26ea5f2bf07af9e7c552eebf88ca1a666b8e62`

Nothing was staged, stashed, reset or checked out. The porcelain, diff names and diff sha256 were the same before and
after both runs.

## Red at baseline

None. No run had a FAILED or ERROR node or a non-zero exit.

## Deviation

**The Task 1 verify ran out of order.** The orchestrator wrote the transcript (Task 2's first step) before running the
Task 1 verify one-liner.

- **What happened.** The one-liner's porcelain comparison then saw one extra untracked line,
  `?? .planning/phases/59-verify-and-vendor-ems-verify-record-byte-copy-pin-record/59-EREG-BASELINE-RUN.txt`, and exited
  1.
- **What else it showed.** All of its earlier checks had already printed or passed: both `PYTEST_EXIT=0` lines and
  final lines, the pre-launch counts of 0, and the post-run count of 0. Measured separately, the diff names were
  unchanged and the `git diff` sha256 was `d84eeab9...`. A `diff` of the porcelain against the before-snapshot showed
  only that one line.
- **How it was closed.** Once the transcript was committed (EV59-B), the Task 2 verify's porcelain `cmp` against the
  same before-snapshot passed. No run was repeated and no file was changed to make a check pass.
