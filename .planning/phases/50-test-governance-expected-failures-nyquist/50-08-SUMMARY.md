---
phase: 50-test-governance-expected-failures-nyquist
plan: 08
subsystem: test-governance
tags: [nyquist, r50-07, r50-12, r50-13, extra-run]
requires: [50-07]
provides: [50-EXTRA-RUN-RECORD.md, 50-08-RUN-NODES.txt, 50-EXTRA-RUN-CHECK.py.txt]
affects: [50-11]
key-files:
  created:
    - .planning/phases/50-test-governance-expected-failures-nyquist/50-EXTRA-RUN-CHECK.py.txt
    - .planning/phases/50-test-governance-expected-failures-nyquist/50-EXTRA-RUN-RECORD.md
    - .planning/phases/50-test-governance-expected-failures-nyquist/50-08-RUN-NODES.txt
  modified: []
decisions:
  - "R50-13 (developer): the two failures are judged under 'Add it as a measured home (Recommended)'; the check carries a separate --run-r50-13 mode and --run stays the registered rule"
metrics:
  completed: 2026-11-06
  run_seconds: 4797.60
---

# Phase 50 Plan 08: the R50-07 extra run Summary

One background run covered the 50 VALIDATION-named files that the gate does not cover (R50-12). It
ended `2 failed, 1460 passed in 4797.60s (1:19:57)`, where `0 failed` was registered. Both failures
are a Phase 49 defect, which the developer ruled on under R50-13. The run is recorded per file, and
its node outcomes are committed for 50-11. **The run did not pass its registered rule.** It passes
only the rule R50-13 authorizes.

## Baseline

- First dispatch: `P0` = `54805027d2`, `N0` = `268`, 0 venv python processes.
- The 50-07 last code commit is `e3bfb8a296`, which equals `git log -1 -- scripts tests src schemas`.
- S1: the interpreter check printed `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`.
- S7 held.
- Resumption under R50-13: `P0` = `eeb2c5a295`, porcelain 269 (the uncommitted check), 0
  processes.

## Run

- `./.venv/Scripts/python.exe -m pytest -q -rA --durations=25 -p tests.aa4_suite_netblock <50
  paths>`. It ran once in the background, with no timeout wrapper, and was not cut off.
- Start `2026-11-06T19:05:23Z`, end `2026-11-06T20:25:21Z`.
- Final summary line (verbatim): `2 failed, 1460 passed in 4797.60s (1:19:57)`
- Collected 1462, against the floor of 812. 4797.60 seconds. No ERROR line.
- FAILED:
  - `tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record` (`:1207`)
  - `tests/test_demo1b_consumption_record.py::test_the_binding_reach_sweep_fires_on_planted_sources` (`:1638`)
- Both flag `tests/test_run_service_retained_gaps.py:240`, which was added by `094eed0d83` (49-05,
  D49-09).
- R50-13:
  - recorded at `71cf3f6aaf`;
  - sweep edit at `eeb2c5a295`;
  - the orchestrator's green rerun printed `45 passed in 56.31s`;
  - the orchestrator's reproduction before the fix printed `2 failed, 23 passed in 38.18s`.
- The 50 files were not rerun.

## Check outputs

- `--self-test`: `SELF-TEST 11/11`, EXIT=0.
- `--print-files`: 50 paths.
- `--run`: `RUN FAIL`, `PROBLEMS 3`, EXIT=1. These are the two FAILED lines and the `2 failed` count.
- `--run-r50-13 <run> <green>`: `RUN PASS UNDER R50-13`, `PROBLEMS 0`, EXIT=0.
- No argument (record mode): `PROBLEMS 0`, EXIT=0.
- S15:
  - the check: `0 499 True`;
  - the record: `0 239 True`;
  - the node list: `0 1462 True`.
- The longest check line is 98 columns. ruff is clean.

## Commit

- `42376d6027` docs(50-08): the R50-07 run over the VALIDATION-named files outside the gate,
  recorded per file (R50-07, HNYQ-01).
- It holds exactly three `A` lines.
- Porcelain after the commit is 268.
- `git diff --quiet -- pyproject.toml src schemas contracts .gitignore`: EXIT=0.
- `git diff --quiet eeb2c5a295 HEAD -- src schemas tests scripts`: EXIT=0.

## File list (R50-12, "All 50, glob included (Recommended)")

- The 21 explicit files of addendum § C.
- The 29 files of `git ls-files 'tests/test_demo0_*.py'`, less `tests/test_demo0_summary.py` and
  `tests/test_demo0_terminal_determinism.py`.
- Both groups are listed in full in `50-EXTRA-RUN-RECORD.md` § File list.

## Deviations from Plan

1. **[Stop, template rule 14] The run failed its registered prediction.** It ended `2 failed`
   where `0 failed` was registered. The executor stopped, committed nothing, and reported. The
   developer ruled R50-13. The orchestrator committed `71cf3f6aaf` and `eeb2c5a295`, and 50-08
   resumed at Task 2.
2. **[R50-13] The check has a fourth mode, `--run-r50-13`, and four more self-test cases (r6-r9).**
   The self-test prints `SELF-TEST 11/11`, not the planned `7/7`.
   - `--run` is unchanged and still prints `RUN FAIL`.
   - The record mode accepts FAILED lines in the node list only when they are exactly the two
     R50-13 nodes. The record must then cite R50-13, both commits, the green line and the
     assertion texts.
3. **[R50-13] The plan's acceptance condition "`50-08-RUN-NODES.txt` has no FAILED line" does not
   hold.** The file has the two R50-13 FAILED lines, because it is generated from the run output
   as planned.
4. **Not done here:** R50-13's option text says the defect is "carried into Phase 49's record of
   debt". This executor edits no completed phase's file (S4), so that entry is left to the
   orchestrator.

## Self-Check: PASSED

The three created files exist, and commit `42376d6027` is in the log.
