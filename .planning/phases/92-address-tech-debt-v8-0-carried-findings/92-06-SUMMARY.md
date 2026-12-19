---
phase: 92-address-tech-debt-v8-0-carried-findings
plan: 06
subsystem: review
tags: [tech-debt, D92-03, AUD80-3, review, R86-STOP-01]
requires: ["92-05"]
provides:
  - "the one D92-03 review round over the 91-08 hunk (15f80457d7) and every Phase 92 src and test change"
affects: []
tech-stack:
  added: []
  patterns: []
key-files:
  created:
    - .planning/phases/92-address-tech-debt-v8-0-carried-findings/92-REVIEW.md
  modified: []
decisions:
  - "Critical 0, so no gap plan 92-09; WR/IN carried under R86-STOP-01 with no second round"
requirements-completed: []
---

# Phase 92 Plan 06: D92-03 review round Summary

One gsd-code-review round (AUD80-3), run by the orchestrator in the main session, scoped by explicit `--files`.

## Step 0

`C:/temp/v80-p92/plan/92-06-start.txt`: HEAD 52a40f8c9e, N0 266, PROC 0, SUM05 1, CHANGED_MATCH 1, REVIEW_ABSENT 1,
`STEP0 OK`. The CHANGED set (`git diff --name-only dfb6edff31 HEAD -- src tests`) equals the plan's Fixed values set
exactly; no file outside the plans was changed. Step 0 ran as `C:/temp/v80-p92/92-06-step0.sh`.

## Review

- **Commit:** 9238a9b46b `docs(92-06): D92-03 review round over 15f80457d7 and the Phase 92 changes (AUD80-3)`, `92-REVIEW.md` alone.
- **`reviewed:`** 2026-12-19T17:10:54Z, the real UTC instant set by the orchestrator just before the commit (the
  reviewer's placeholder was replaced in all three places; midnight count 0).
- **Depth:** standard. Diff bases: `dfb6edff31..52a40f8c9e` for Phase 92, `15f80457d7^..15f80457d7` for the 91-08 hunk.
- **`--files` verbatim:** src/hayes_verify/demo6_console.py,src/hayes_verify/demo6_console_pages.py,src/hayes_verify/demo6_console_records.py,src/hayes_verify/demo6_console_server.py,src/hayes_verify/demo6_console_views.py,tests/test_demo5_read_model.py,tests/test_demo6_console_boundary.py,tests/test_demo6_console_core.py,tests/test_demo6_console_inspection.py,tests/test_demo6_console_records.py,tests/test_demo6_console_server.py,tests/test_demo6_console_views.py,tests/test_ems_v2_output_regen.py,tests/test_run_service_crash_matrix.py
- **Counts:** critical 0, warning 2, info 5, total 7.
- **91-08 hunk:** no defect found. One `Origin: null` only counts as no Origin by list equality; `Sec-Fetch-Site`
  stays single-valued; `Referrer-Policy: no-referrer` is unchanged; a cross-site POST is refused (forged
  `Sec-Fetch-Site` impossible, `SameSite=Strict` cookie).
- No earlier REVIEW.md was touched: `git diff --quiet HEAD -- .planning/phases/91-human-journey-checkpoint-end-suite` exited 0 before the commit.

## Dispositions (D92-03)

No Critical, so no gap plan 92-09. Each Warning and Info item is **disclosed, carried under R86-STOP-01 to the v8.0
close**, with no code change and no further review round:

| Id | Summary | File |
|----|---------|------|
| CR92-WR-01 | `daemon_threads = False` with no handler `timeout`: after Ctrl-C, `server_close` waits without limit on a half-open connection (reproduced by the reviewer with a local scratch socket, `C:/temp/v80-p92/idle_join.py`) | src/hayes_verify/demo6_console_server.py |
| CR92-WR-02 | `post_69_tree` rows are compared with the original tree, not the running value, so a second ruled edit of the same path cannot be admitted (in-memory repro `C:/temp/v80-p92/chain2.py`) | tests/test_ems_v2_output_regen.py |
| CR92-IN-01 | server-side held-result mutants never stand in for `server._held_result_path` (the inspection-side test does guard it) | tests/test_demo6_console_server.py |
| CR92-IN-02 | the RCKEY-02 deletion sweep pins keys and count, not the exception class | tests/test_demo5_read_model.py |
| CR92-IN-03 | the truncation-note load-bearing test prints its RED line by hand rather than via `_red` | tests/test_demo6_console_views.py |
| CR92-IN-04 | the new `RULING_FILES` entry is two adjacent string literals | tests/test_ems_v2_output_regen.py |
| CR92-IN-05 | a browser without `Sec-Fetch-Site` cannot POST under the null-Origin rule (fails closed; undocumented) | src/hayes_verify/demo6_console_server.py |

92-08 lists these in a non-table section of `92-DISPOSITION.md`. CR92-WR-01 bears on the R92-S4 partial fix of
CR89-IN-06 and is flagged for the v8.0 close notes.

## Deviations

- The workflow's skill wrapper was entered, and the reviewer was spawned directly with the workflow's agent prompt
  shape (files, depth, review_path, diff bases). The SDK init and config steps were not run, so no tracking verb was
  used.
- The reviewer bound loopback sockets in its scratch reproduction for CR92-WR-01, outside the repository and outside
  any test. No test was run and no live run was started. Disclosed.
- The first inline Step 0 command wrote nothing, because its `&&` chain short-circuited. It was rerun as a
  Write-tool script with the same checks.

No second review round ran (R86-STOP-01).
