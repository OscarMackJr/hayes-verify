---
phase: 53-code-debt-compare-default-seal-checks-comment-expected-failures
plan: 06
subsystem: demo0-terminal-determinism
tags: [kxf-01, timeout, measured]
requires: [53-01]
provides: [DEMO-0 summary build timeout 780, measured in phase; #10 and #11 pass]
affects: [53-07, 53-08]
key-files:
  created:
    - .planning/phases/53-code-debt-compare-default-seal-checks-comment-expected-failures/53-BUILD-TIMING.py.txt
    - .planning/phases/53-code-debt-compare-default-seal-checks-comment-expected-failures/53-TIMEOUT-MEASURE.md
  modified:
    - tests/test_demo0_terminal_determinism.py
requirements-completed: []
duration: gsd-executor, about 32 min (one timed build plus a two-node run)
completed: 2026-11-17
---

# Phase 53 Plan 06: timeout raised from a measured build (KXF-01, D53-04) Summary

Written by the orchestrator after 53-08; facts from the executor's report, re-checked by the orchestrator.

- PLAN_BASE `7767b41db1`. `889bb29c50` -- two `A` lines (timing script, 53-TIMEOUT-MEASURE.md). `7a5671a976` --
  `tests/test_demo0_terminal_determinism.py` `1 1` (`_SUMMARY_BUILD_TIMEOUT = 780`, was 180) plus the record.
- Timing: `BUILD seconds=517.50 rc=0`, T = ceil(1.5 x 517.50 / 10) x 10 = 780; generated/evidence digest equal
  before and after.
- Node run: `2 passed in 1244.12s (0:20:44)`; ruff clean; line-length gate `8 passed`; porcelain 268.
- Orchestrator re-check: both commits present, numstat `1 1` vs P0, line 33 reads 780, `src`/`schemas`/
  `generated`/`evidence` unchanged, `2 passed` line present in the saved node output.
- Disclosed: the build is the slowest sample yet (517.50 s vs 333.37 s in Phase 50); #10
  (`test_a_non_volatile_or_sibling_difference_between_builds_is_detected`, one build) took 536.05 s in the node run,
  about 69% of T. KXF-01 is completed by plan 53-08's record.
- Deviations: none.

## Threat Flags

None.
