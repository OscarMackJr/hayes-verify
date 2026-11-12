---
phase: 51-closing-gate-review-packet-governed-suite-blocking-ruling
plan: 28
subsystem: closing-gate-rehearsal
tags: [gap-closure, rehearsal, clones, g2]
requires: [51-34]
provides: [the post-F path rehearsed in clones in both states, the G2 measurement 51-10 cites]
affects: [51-29, 51-30, 51-10]
key-files:
  created:
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-28-REHEARSAL.py.txt
  modified:
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-RED-OBSERVATIONS.md
requirements-completed: []
duration: two rehearsal runs of about 20 min each, plus the 51-35 fix
completed: 2026-11-11
---

# Phase 51 Plan 28: the post-F path rehearsed in clones (R51-94, G2) Summary

Closed out by hand by the orchestrator (execute-phase's `close out manually` route): 51-28 has
commits and its Task 2 section is committed; it is not re-dispatched, and the rehearsal is not run a
third time.

- Task 1 (executor): the driver `51-28-REHEARSAL.py.txt`, self-test 23/23, committed alone at
  `b94182cbb826464c2045c6ed9103174379288424`.
- Task 2, first run (driver `b94182cbb8`): `REHEARSAL FAIL` (exit 1), `G2 CLEARS AFTER COMMIT no`.
  Not committed as a ledger section at the time; R51-112 (developer instruction "plan a gap plan to fix
  the driver and re-run") and R51-113 ("Named clone limitation") followed, and 51-35 fixed the driver
  (`92dde0e14348f9bd33e658ac30f9942cdc444a35`).
- Task 2, re-run (performed under 51-35 Task 2, `<CLONES>` `r51-28-clones-2`, P0 `92dde0e143`):
  `REHEARSAL OK`, exit 0, `G2 CLEARS AFTER COMMIT yes`. The ledger section
  `## 51-28 -- post-F rehearsal in clones` is committed alone at `0f37e0a205` under this plan's message,
  with `**51-28 rehearsal HEAD:**` once and `**51-28 G2 clears after commit:** yes` once, and cites the
  first run as not counted.
- Verify: `1 True ['yes']`. 51-35's `RERUN CHECK`: ten `True`.
- Results in both legs: `freeze_commit() == F' True`, `committed_ruling_problems() []`,
  `packet equals render True`, R' chain `[]`, `UNEXPLAINED 0`; G2 established that the MISMATCH
  quote-blocks sweep failure clears after the records commit.

## Deviations

1. The first run failed on two driver defects (R51-112) and was fixed by gap plan 51-35, not in this
   plan, as this plan requires.
2. Under R51-113, this plan's "0 failed" truths :16-17, :18, :19, acceptance :236 and T-51-114 are read
   for the rehearsal as "0 failed apart from the named clone limitation" (the selfkey test, which in a
   clone imports this worktree's `src`); this file is not edited. Its own `79 passed` predictions did
   not hold for that reason and are recorded as measured in the ledger section.

Ruling citations: R51-94, R51-103, R51-112, R51-113 by their own ids.

## Next

51-29 (code review of the gap diff), then 51-30 (re-freeze), by `--gaps-only`; then 51-09..51-11 by id.
