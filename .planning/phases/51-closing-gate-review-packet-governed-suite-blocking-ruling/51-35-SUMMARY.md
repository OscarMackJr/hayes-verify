---
phase: 51-closing-gate-review-packet-governed-suite-blocking-ruling
plan: 35
subsystem: closing-gate-rehearsal
tags: [gap-closure, rehearsal-driver, clone-limitation, g2]
requires: [51-34]
provides: [named clone-limitation excusal, whole -vv full-diff reading, RULES_ARMED with RULE LEGS proof, the 51-28 re-run REHEARSAL OK]
affects: [51-28, 51-29, 51-30, 51-10]
key-files:
  created: []
  modified:
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-28-REHEARSAL.py.txt
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-RED-OBSERVATIONS.md
requirements-completed: []
duration: about 45 min (executor Task 1, orchestrator Task 2)
completed: 2026-11-11
---

# Phase 51 Plan 35: the rehearsal driver fixed and 51-28 re-run (R51-112, R51-113) Summary

## Task 1 (executor): the driver

- Preconditions: `ROUTE RULING True`; the driver unchanged since `b94182cbb8`; porcelain 268; S1 this
  worktree's `src`. P0 `4138a74dbf3e0900f1f5f1c9376830e0eabfa9ee`; old driver sha256 `ee673bac...d883`;
  old self-test `SELF-TEST 23/23`.
- RED leg P (permissive stubs): `SELF-TEST 22/50`, no Traceback, the 22 pre-registered new cases FAIL.
  RED leg R (restrictive stubs): `SELF-TEST 41/50`, no Traceback, the 5 pre-registered new cases FAIL.
- Checks on the final, lint-clean driver: `RED LEGS [True, True, True, True]`;
  `RULE LEGS True 17 []`; `KEPT 23 []`; `BODY 80 []`;
  `REPLAY True [1, 1, 1, 1, 1, 1] [[], []] yes` (the first run's six outputs re-read by the fixed
  classifier); `--self-test` `SELF-TEST 50/50` (re-run by the orchestrator: 50/50);
  `ALL ARMED 17 True`; ruff `All checks passed!`; `grep -c PYTHONPATH` 0; bytes no CR, longest line 99.
- Commit `92dde0e14348f9bd33e658ac30f9942cdc444a35` (driver alone; new sha256 `88ffb689...5af8`);
  `git diff --quiet 4138a74dbf HEAD -- src tests scripts schemas` exit 0.
- Deviations (executor): two extra RED stubs (`full_diff_items`, `clean_except`) with final
  signatures, which could not change any new case; lint fixes after GREEN by Edit (values unchanged),
  every figure re-measured after; one byte-replace attempt aborted before writing; an extra
  negative-control replay (other clone root, sibling-worktree pin: nothing excused); the 27 new cases
  built in `_new_cases()` with one added line in `self_test` (BODY confirms the old body intact).

## Task 2 (orchestrator): the 51-28 re-run

- Checks: P0 `92dde0e14348f9bd33e658ac30f9942cdc444a35` with `git show --name-status` listing only the
  driver; `--self-test` `SELF-TEST 50/50`; porcelain 268; no venv Python running; the seven `<PASS1>`
  files present; `<SP>/r51-28-clones-2` absent before the run; `<RUN1>` untouched.
- Driver run in the background: `REHEARSAL OK`, exit 0; `G2 CLEARS AFTER COMMIT yes`.
- Both legs: clone HEAD P0, `core.autocrlf false`, `hayes_verify.__file__` this worktree's file,
  `freeze_commit() == F' True`, `committed_ruling_problems() []`, `packet equals render True`, R' chain
  `[]`, `rehearsal_problems count 25`, RULED `2 failed, 77 passed`, `UNEXPLAINED 0`. EQUAL
  `SUBSTITUTIONS 2`, union-check `failed 13`, `PROBLEMS 0`, measure-record `RECORD pass 1 collected
  8895`, `CEILING shard-1`. EQUAL PRE and POST `1 failed, 78 passed`; MISMATCH PRE `2 failed, 77
  passed` (the sweep test and the limitation), POST `1 failed, 78 passed` (the limitation).
- The six clone-limitation lines, one per run, each naming
  `tests/test_v61_closing_packet.py::test_the_selfkey_outcome_also_needs_the_round_two_plants`:
  EQUAL PRE-COMMIT, POST-COMMIT, RULED; MISMATCH PRE-COMMIT, POST-COMMIT, RULED.
- Ledger section `## 51-28 -- post-F rehearsal in clones` committed alone at `0f37e0a205` under 51-28's
  message; `**51-28 G2 clears after commit:** yes`. 51-28 Task 2's verify: `1 True ['yes']`.
  `RERUN CHECK [True, True, True, True, True, True, True, True, True, True]`.
  `git diff --quiet 92dde0e143 HEAD -- src tests scripts schemas` exit 0; porcelain 268.
- Prediction differences: every 51-35 re-run prediction held. 51-28's own predictions (`79 passed`
  EQUAL before and after; MISMATCH `1 failed, 78 passed` before and `79 passed` after; R' failing the
  mark test only) do not hold as written: each run has the named clone limitation in addition. They
  are superseded by R51-113 and recorded, not adjusted.
- R51-113 reading of 51-28 (no edit to 51-28-PLAN.md): truths :16-17, :18, :19, acceptance :236 and
  T-51-114 are read, for this rehearsal only, as "0 failed apart from the named clone limitation". At
  the real F the selfkey test runs in this worktree and must pass, and 51-10's R51-103 exception reads
  the newest G2 line (`yes`).
- The first run (driver `b94182cbb8`, `REHEARSAL FAIL`, `G2 CLEARS AFTER COMMIT no`) is cited in the
  section as not counted, with the two R51-112 causes. `<CLONES>` and `<RUN1>` are kept.

Ruling citations: R51-112, R51-113 by their own ids; never R51-99 for R51-100..R51-104.

## Next

51-28 closes out by hand (SUMMARY only; never re-dispatched, no third rehearsal), then
`--gaps-only` continues with 51-29 and 51-30; then 51-09, 51-10, 51-11 by id (R51-104).
