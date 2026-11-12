---
phase: 51-closing-gate-review-packet-governed-suite-blocking-ruling
plan: 42
subsystem: closing-gate rehearsal driver
tags: [rehearsal, porcelain, item-ids, self-test, gap-closure]
requires: ["51-41"]
provides: ["driver porcelain lines guard (R51-146)", "ITEM_IDS membership for template marks (R51-137)"]
affects: ["51-44 (reads the two driver lines below, R51-151)", "51-40 (driver pins amended by 51-44)"]
key-files:
  modified:
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-28-REHEARSAL.py.txt
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-RED-OBSERVATIONS.md
  created:
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-42-SUMMARY.md
decisions:
  - "classify keeps its signature classify(run, consts, limited=()); item_ids is derived from consts[3], as the plan's action names"
metrics:
  completed: 2026-11-12
  tasks: 2
  files: 2
---

# Phase 51 Plan 42: Rehearsal driver porcelain lines and ITEM_IDS membership Summary

The rehearsal driver now keeps the sorted `git status --porcelain` lines from start and fails a
same-count swap, its no-N0-literal case uses `(?m)^N0\b.*=\s*\d+`, and a template mark is explained
only when its prefix is a member of the clone's real `ITEM_IDS`, which the root probe now returns
(CR5129R2-I3 via R51-146, CR5129R2-I4 via R51-137, cases within R51-150).

Driver commit: 8d8c7e9992dbe5c060e24ca7b6b06f790796521c
Driver self-test: SELF-TEST 72/72

## Commits

- P0 `88f79ce26ff25e46cac40969cc6bd95b1373ae81` (51-41 tracked), N0 268.
- `8d8c7e9992dbe5c060e24ca7b6b06f790796521c` fix(51-42): rehearsal driver keeps the porcelain lines
  from start and explains template marks only behind a real ITEM_IDS member (R51-146, R51-137,
  R51-150). Name-status: `M` the driver, `M` 51-RED-OBSERVATIONS.md.
- This SUMMARY, committed alone.

## Self-test final lines

- old driver at P0: `SELF-TEST 59/59`
- Task 1 RED: `SELF-TEST 59/61` (FAIL: `swapped untracked path refused at an equal count`,
  `N0 literal pattern catches annotated and spaceless forms`; no Traceback)
- Task 1 GREEN: `SELF-TEST 66/66`
- Task 2 RED: `SELF-TEST 66/69` (FAIL: `date mark behind an id-shaped non-member unexplained`,
  `root probe returns ITEM_IDS with the templates`, `templates without item ids refused`; no
  Traceback)
- Task 2 GREEN, and the committed driver: `SELF-TEST 72/72`

KEPT: `KEPT 59 []` (old against green-1, and old against green-2); `KEPT 66 []` (green-1 against
green-2).

Probe (real root probe in this worktree, no clones, read-only): `PROBE CONSTS 4 25 SELFKEY True`.

ruff on the driver: `All checks passed!`. Driver lines: LF, ASCII, no tab, longest 99 columns.

## Porcelain

- 268 at dispatch; 269 after Task 1 (driver ` M`, the only difference from the start snapshot);
  270 before the commit (driver and ledger); 268 after the fix commit; 268 after this SUMMARY's
  commit.
- `git diff --quiet 88f79ce26f HEAD -- src tests scripts` exits 0. The commit-range form is used
  because `tests/demo3_run_request_draft.py` is a pre-existing protected ` M` that is not this
  plan's. S7 holds (CLAUDE.md sha256 and HEAD sha256 as pinned, SC4=0, both developer paths ` M`).

## Counts on the driver

`add_argument(` 4; `^N0 = ` 0; `porcelain_lines_problem(` 4; `def porcelain_now` 0;
`print(f"PORCELAIN ` 2; `list(g.ITEM_IDS)` 2; `clones\b` 32 (31 at P0, see Deviations).

## Deviations from Plan

1. **Acceptance count `clones\b` is old + 1 (32 against 31).** The plan's Task 1 acceptance asks the
   count to equal the old driver's, but the plan's own r1 case requires the argv
   `["--clones", str(ROOT.parent / "r51-42-never"), ...]`, which adds exactly one matching line. The
   case was written as the plan names it rather than obscuring the string to satisfy the grep. The
   diff over the driver removes no line containing `clones`, and the clone route, probe modes and
   `run_leg` clone call are unchanged (R51-113). Recorded in the ledger section too.
2. The KEPT check for the 66 form was run as the plan's one-liner with the expected count passed as
   an argument (59 or 66) instead of editing the literal; same logic.

No other deviation; no Q8 stop was reached; no real rehearsal was run.

## Threat Flags

None. No new surface beyond the plan's threat register.

## Self-Check: PASSED

- Driver and ledger exist and are committed at 8d8c7e9992; the ledger section heading count is 1;
  the pinned `**51-28 rehearsal HEAD` and `**51-28 G2 clears after commit:**` counts are unchanged
  (1 and 1).
