---
phase: 51-closing-gate-review-packet-governed-suite-blocking-ruling
plan: 40
subsystem: closing-gate-rehearsal
tags: [gap-closure, rehearsal-driver, clone-limitation, g2]
requires: [51-39]
provides: [the 51-28 rehearsal re-run 2 at the CR5129-fixed HEAD, REHEARSAL OK, G2 yes as the newest G2 line]
affects: [51-30, 51-10]
key-files:
  created: []
  modified:
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-RED-OBSERVATIONS.md
requirements-completed: []
duration: about 50 min (orchestrator only; driver run in the background)
completed: 2026-11-15
---

# Phase 51 Plan 40: 51-28 rehearsal re-run 2 at the CR5129-fixed HEAD (R51-114..R51-121) Summary

## Task 1 (orchestrator): preconditions

1. P0 = `5e16004379a525b1f13d2a97023b55205b68df65`.
2. `git log -1 --format=%H -- $PH/51-39-SUMMARY.md` printed `713a3045e78e8dd9e41adc0112e1efa57351ad9f`.
3. Newest round `51-29-REVIEW-R6.md`: `grep -c '^  critical: '` 1, `grep -cx '  critical: 0'` 1.
4. 51-39 Task 2's verify: `UNRULED []` (over 42 ids).
5. No `Fix before F` of any round open: every one is closed by a fix plan run inside the 51-39 loop
   (51-39-SUMMARY § Fix plans run inside the loop); R6's three are Accept, recorded.
6. `git diff --quiet 59e1c67ca55453c97e608095c2daa1a60dde118e HEAD -- $PH/51-28-REHEARSAL.py.txt` `EXIT=0`.
7. `--self-test` printed `SELF-TEST 87/87`, exit 0.
8. Porcelain 268; S2 process count 0.
9. The `<PASS1>` directory (old session `c0366236-...\scratchpad\pass-1`) present; `<SP>\r51-28-clones-3`
   and `<SP>\r51-28-rehearsal-3.txt` absent.

The developer was told before the run not to open the worktree in an IDE or edit files until it
ended (R51-184, R51-192). The orchestrator called no gsd-sdk or `state.*` helper from the run's start
to this SUMMARY (R51-202).

## Task 2 (orchestrator): the re-run

- Driver `59e1c67ca5`, `--clones <SP>\r51-28-clones-3 --base P0`. Verdict `REHEARSAL OK`, exit 0;
  `G2 CLEARS AFTER COMMIT yes`.
- The six clone-limitation lines, each
  `tests/test_v61_closing_packet.py::test_the_selfkey_outcome_also_needs_the_round_two_plants`:
  `CLONE LIMITATION` PRE-COMMIT, POST-COMMIT and RULED in the EQUAL leg, and the same three in the
  MISMATCH leg.
- The three porcelain lines: `PORCELAIN AFTER EQUAL 268`, `PORCELAIN AFTER MISMATCH 268`,
  `PORCELAIN FINAL 268`. The first line read `HEAD <P0> base <P0> N0 268 (measured at start)`.
- `UNEXPLAINED 0` in both legs; both `hayes_verify.__file__` lines name this worktree's
  `src/hayes_verify/__init__.py`; both repo-root lines are under `r51-28-clones-3`.
- Ledger section `## 51-40 -- 51-28 rehearsal re-run 2 in clones (R51-114..R51-121)`, committed alone
  at `cc0701eacda25408c7718c2e16c87bb8f0c87986` (`git show --name-status` lists only
  `M $PH/51-RED-OBSERVATIONS.md`). The Task 2 verify printed `RERUN2 CHECK` with ten `True`, exit 0.
- After the commit: porcelain 268; `git diff --quiet P0 HEAD -- src tests scripts` `EXIT=0`
  (51-30 precondition (c) holds with R = P0); S7 holds (CLAUDE.md sha256 `0555b210...3ee2`, both
  developer paths ` M`, HEAD blob `615e609a...9cb1`, `git diff --quiet 1e84ed5e89 HEAD -- CLAUDE.md` 0).

## Prediction differences

None in any pre-registered value. Not predicted, recorded as measured: per-pass runtimes 185-221 s,
and new F', RECORD 2, records and R' commit ids in both clones (P0 differs from 51-35's). Every 51-35
count recurred (SUBSTITUTIONS 2, union-check failed 13 / PROBLEMS 0, measure-record CEILING shard-1
exit 1, pass counts 1/78, 2/77, 1/78, RULED 2/77, rehearsal_problems 25).

## Not re-run

The closed verifies of 51-28 Task 2 and 51-35 Task 2 slice the ledger from the first rehearsal
heading to the end of the file. With this second G2 line appended they would no longer print their
recorded results. They are closed, and are not re-run; their results stand in their SUMMARYs.
`<CLONES>` is kept.

## Self-Check: PASSED
