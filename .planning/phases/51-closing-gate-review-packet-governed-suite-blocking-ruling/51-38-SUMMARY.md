---
phase: 51-closing-gate-review-packet-governed-suite-blocking-ruling
plan: 38
subsystem: planning
tags: [gap-closure, cr5129, line-neutral, re-wave]
requires: ["51-37"]
provides:
  - "51-38-AMEND-CHECK.py.txt: byte-level line-neutral amendment check with SELF-TEST 6/6"
  - "CR5129-I3 ledger record (R51-118, R51-126)"
  - "51-10 :129 names the selfkey test; 51-29 :92 glob 51-3[1-5]; 51-30 re-waved (36, after 51-40)"
affects: ["51-10", "51-29", "51-30", "51-39", "51-40"]
key-files:
  created:
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-38-AMEND-CHECK.py.txt
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-38-SUMMARY.md
  modified:
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-RED-OBSERVATIONS.md
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-10-PLAN.md
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-29-PLAN.md
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-30-PLAN.md
decisions:
  - "R51-126 applied as ruled: record both unproven points, 51-10 reports the selfkey test by id; R51-113 and the clone route unchanged"
  - "R51-121 applied: 51-29 :92 globs 51-3[1-5]-PLAN.md"
  - "R51-128 applied: 51-30 wave 36, depends_on 51-40, targeted 4 failed, 2858 passed"
requirements: [HGATE-02]
completed: 2026-11-11
---

# Phase 51 Plan 38: CR5129-I3 record, I6 glob, and 51-30 re-wave Summary

The ledger now records the two points the 51-28 rehearsal did not prove. 51-10's post-commit step
runs `tests/test_v61_closing_packet.py::test_the_selfkey_outcome_also_needs_the_round_two_plants` by
id, and a failure there is a stop. 51-29's surface glob is narrowed to `51-3[1-5]`. 51-30 is re-waved
to wave 36 after 51-40, with a targeted prediction of `4 failed, 2858 passed`. All four planning
edits were byte-checked as line-neutral by the committed `51-38-AMEND-CHECK.py.txt`.

P0 `1de8ff5921f1f3d34a7e224bd85d9ca7c03987fc`, N0 268.

## Commits

| Task | Commit | Files |
|------|--------|-------|
| 1 | `522dcff2dea4ee643b4ed011540926a89989f61c` | A 51-38-AMEND-CHECK.py.txt; M 51-RED-OBSERVATIONS.md, 51-10-PLAN.md, 51-29-PLAN.md |
| 2 | `62eb7c05a382c3165019065d9bb5351f772d6a5e` | M 51-30-PLAN.md |

## Check output

- `--self-test`: `SELF-TEST 6/6`. Case 1 passes, and cases 2-6 each report False as required. Case 6 is the
  wrong-EDITS-row negative control.
- `--part 1 --base HEAD~1` (after the Task 1 commit): `AMEND CHECK 1 True [('51-10-PLAN.md', 230, [129]), ('51-29-PLAN.md', 200, [92])]`, exit 0.
- `--part 2 --base HEAD~1` (after the Task 2 commit): `AMEND CHECK 2 True [('51-30-PLAN.md', 260, [5, 6, 72, 135])]`, exit 0.
  The plan's verify (`--base HEAD~2`) is run after this SUMMARY's commit.
- Before any edit, `--part 1 --base HEAD` reported `AMEND CHECK 1 False` with unchanged files. This
  shows that the needles were found once and that the check does not pass vacuously.

## Grep acceptance

- 51-10:
  - `51-28 G2 clears after commit`: 2.
  - `test_the_selfkey_outcome_also_needs_the_round_two_plants`: 1.
- 51-29:
  - `51-3\[1-5\]-PLAN.md`: 1.
  - `51-3\[1-9\]-PLAN.md`: 0.
- Ledger:
  - `^## 51-38 -- what the 51-28 rehearsal did not prove`: 1.
  - `^\*\*51-28 rehearsal HEAD`: 1.
  - `^\*\*51-28 G2 clears after commit:\*\*`: 1.
  - In the new section, no line starts with `**`, `CLONE LIMITATION` or `REHEARSAL`. The section
    names R51-113, R51-118, R51-126 and CR5129-I3, and gives the full selfkey id.
- 51-30:
  - `sed -n 5,6p` shows `wave: 36` and `depends_on: ["51-40"]`.
  - `2858 passed`: 1.
  - `2853 passed`: 0.

## Order after this plan (R51-129)

1. 51-38's SUMMARY is committed (this file).
2. The orchestrator writes and commits `51-29-SUMMARY.md`. This is an orchestrator step outside any
   plan.
3. `/gsd-execute-phase 51 --gaps-only` runs 51-39 (wave 34), 51-40 (wave 35) and 51-30 (wave 36), in
   that order.
4. After 51-30's SUMMARY, 51-09, 51-10 and 51-11 are dispatched by id (R51-104).

## Pre-dispatch hand-off to the orchestrator (R51-129, T-51-361)

Before any `--gaps-only` run, the command
`git log -1 --format=%H -- .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-29-SUMMARY.md`
must print a commit. This is a hand-off, not an enforcing check.

## Deviations from Plan

- **Driver line citations in the ledger.** The plan's `<objective>` cites driver lines from planning:
  SUBSTITUTIONS `:98-104`, `substitute_shard_1` `:210`, `is_clone_limitation` `:309`,
  `limitation_ids` `:341` and `g2_outcome` `:475`. 51-37's driver commit `21086c21b7` shifted them.
  At P0 they are `:102`, `:212`, `:324`, `:356` and `:503`. The ledger section cites the
  SUBSTITUTIONS and `substitute_shard_1` lines as of P0, and names the other functions without line
  numbers. No edit followed from this.
- **Ledger :3747-3752.** These lines were checked before they were cited. They still hold the
  first-run text: the `**First run (R51-112), not counted:**` paragraph with the MISMATCH pre-commit
  and post-commit results, which continues to `:3754`.

There were no other deviations. Nothing in `src`, `tests`, `scripts` or `schemas` changed. 51-28's
and 51-29's frontmatter, 51-29 `:95`, 51-09 and 51-11 are untouched.

## Self-Check: PASSED

The created files exist, and both commits are on HEAD's history.
