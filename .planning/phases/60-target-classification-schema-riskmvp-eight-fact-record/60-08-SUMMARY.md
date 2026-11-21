---
phase: 60-target-classification-schema-riskmvp-eight-fact-record
plan: 08
subsystem: regression
tags: [EREG-01, SC4, phase-end]
requires: [60-07]
provides: [60-EREG-PHASE-END-RUN.txt, 60-EREG-RESULT.md, 60-EREG-RULINGS.md]
affects: [phase 61 EREG-01 verification]
key-files:
  created:
    - .planning/phases/60-target-classification-schema-riskmvp-eight-fact-record/60-EREG-PHASE-END-RUN.txt
    - .planning/phases/60-target-classification-schema-riskmvp-eight-fact-record/60-EREG-RESULT.md
    - .planning/phases/60-target-classification-schema-riskmvp-eight-fact-record/60-EREG-RULINGS.md
  modified: []
requirements: [EREG-01]
completed: 2026-11-21
---

# Phase 60 Plan 08: Phase-end runs, comparison, SC4

Dispatch rule: .planning/v6.4-DISPATCH-RULE.md (orchestrator-run; no executor dispatched)

## Runs (RUN_COMMIT = PLAN_BASE 7cb8d0043d9f171d9fc0f9457eaeb8ec96d7d624; each run alone, in the background; process count 0 before each)

| Run | Window (UTC) | Exit | Final | Kernel-Power 506/507 |
|---|---|---|---|---|
| A | 2026-11-21T19:52:34Z .. 20:08:36Z | 0 | 1089 passed in 960.66s (0:16:00) | 506 at 3:04:58 PM local (entering Modern Standby, Idle Timeout); 507 at 3:07:14 PM (exiting, Input Mouse) |
| B | 2026-11-21T20:08:57Z .. 20:17:04Z | 0 | 348 passed in 486.49s (0:08:06) | none |
| C | 2026-11-21T20:17:18Z .. 20:18:14Z | 0 | 222 passed in 54.83s | none |
| D | 2026-11-21T20:18:14Z .. 20:18:17Z | 0 | 13 passed in 2.09s | none |

Run A ran longer than its baseline of 613 s. The standby window explains part of that. Its outcome equals the
baseline. Task 1 verify printed `TASK1_OK`.

## EV60-E

`c9736dc90854e11b315eaf46679f094b312d34fd` adds `60-EREG-PHASE-END-RUN.txt` and `60-EREG-RESULT.md`. The transcript
was written by code (SCRATCH `60-08-transcript.py`) in the 59-02 format. Its `# final` lines sit at 1101 and 1459,
the same positions as in the baseline. The result was written by script (SCRATCH `60-08-result.py`). The Task 2
verify printed `TASK2_OK`.

Comparison (`59-EREG-COMPARE.py.txt --runs A,B --uncompared C,D`), output after `tr -d '\r'`:

```
UNCOMPARED C PASSED=222
UNCOMPARED D PASSED=13
RUNS A B
CHANGES 0
```

SC4:
- `git diff --name-status --diff-filter=MDRT 2237ab9d23c4115551ed270b0f9a3774a4490020 HEAD -- src schemas tests
  scripts docs .gitignore` prints exactly `M	tests/suite_shards.json`. That is the R59-01 row-append exception.
- The added paths are listed in full in `60-EREG-RESULT.md` § SC4.
- Dispatch check `--end HEAD`: `PROBLEMS 0` (21 plans).

## EV60-X

`435288762bcd69a2dbb67c10f8124061dd97d4cd` adds `60-EREG-RULINGS.md` alone. It records "No outcome change against
the baseline; no question was asked."

## Findings

None. No outcome change against the baseline in runs A and B, and no FAILED or ERROR node in runs C or D.
