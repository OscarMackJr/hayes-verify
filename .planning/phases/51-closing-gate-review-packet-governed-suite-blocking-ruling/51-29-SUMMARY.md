---
phase: 51-closing-gate-review-packet-governed-suite-blocking-ruling
plan: 29
subsystem: gap-diff-review
tags: [gap-closure, code-review, developer-rulings]
requires: [51-28]
provides: [51-29-REVIEW.md round 1 (CR5129-), developer dispositions R51-114..R51-121, fix routes R51-122..R51-132]
affects: [51-36, 51-37, 51-38, 51-39, 51-40, 51-30]
key-files:
  created:
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-29-REVIEW.md
  modified:
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-RULINGS-EXECUTE.md
requirements-completed: []
duration: round 1 and its fix set, 2026-11-11
completed: 2026-11-11
---

# Phase 51 Plan 29: gap-diff review, round 1, closed by the orchestrator (R51-129) Summary

Written and committed by the orchestrator under R51-129 `Close 51-29 first`: 51-29 closes after
round 1 and its fix plans, so that `/gsd-execute-phase 51 --gaps-only` never re-dispatches it (its
Task 1 would overwrite the cited `51-29-REVIEW.md`). The rest of this plan's Task 2 loop -- the
R2 review round and the 51-28 driver re-run -- is carried by the separate gap plans 51-39 and 51-40
(R51-129), not by 51-29.

## Round 1

- Base B `c9d56ce9f4`, head H `73ea3f787c`, depth deep, 16 files on the explicit surface (R51-111:
  no ledger); report `51-29-REVIEW.md` committed at `f1efdff109`.
- Counts: `critical: 0`, warning 2, info 6, total 8 (`grep -c '^  critical: '` 1,
  `grep -cx '  critical: 0'` 1). The review says no finding makes a 51-09, 51-10 or 51-11 step fail
  after the new F.
- Findings: CR5129-W1 (memo key omits walk-path names), CR5129-W2 (rehearsal hardcodes N0 = 268),
  CR5129-I1 (`_copy_walk` shallow), CR5129-I2 (timeout token matched anywhere), CR5129-I3 (G2 `yes`
  rests on the M19-34 substitution and the excused selfkey test), CR5129-I4 (marks explained by
  suffix alone), CR5129-I5 (`--double` second build served from the memo; inherited GIT_ env),
  CR5129-I6 (surface glob `51-3[1-9]` wider than its prose).

## Developer rulings (51-RULINGS-EXECUTE.md, each committed alone)

Dispositions, asked in two calls of the orchestrator's own AskUserQuestion, committed at `6fcd53b733`:

| Ruling | Finding | Selection (verbatim) |
|--------|---------|----------------------|
| R51-114 | CR5129-W1 | "Fix before F (gap plan)" |
| R51-115 | CR5129-W2 | "Fix before F (gap plan)" |
| R51-116 | CR5129-I1 | "Fix before F (gap plan)" |
| R51-117 | CR5129-I2 | "Fix before F (gap plan)" |
| R51-118 | CR5129-I3 | "Fix before F (gap plan)" |
| R51-119 | CR5129-I4 | "Fix before F (gap plan)" |
| R51-120 | CR5129-I5 | "Fix before F (gap plan)" |
| R51-121 | CR5129-I6 | "Fix before F (gap plan)" |

Fix routes and ordering, asked before and during planning of the fix set:

| Ruling | Header | Selection (verbatim) | Commit |
|--------|--------|----------------------|--------|
| R51-122 | CR5129-W1 | "Widen key + 2 tests" | `51dcc1dbef` |
| R51-123 | CR5129-W2 | "Measure at start" | `51dcc1dbef` |
| R51-124 | CR5129-I1 | "Tuple-normalize + 2 tests" | `51dcc1dbef` |
| R51-125 | CR5129-I2 | "Prefix match + 1 test" | `51dcc1dbef` |
| R51-126 | CR5129-I3 | "Record and make 51-10 name it" | `51dcc1dbef` |
| R51-127 | CR5129-I5 | "Independent builds + env" | `51dcc1dbef` |
| R51-128 | Order | "Amend and re-wave" | `51dcc1dbef` |
| R51-129 | 51-29 order | "Close 51-29 first" | `8135a202a0` |
| R51-130 | R2 ledger | "Exclude ledger" | `8135a202a0` |
| R51-131 | Self-tests | "Within the rulings" | `341a8181f1` |
| R51-132 | 51-29 :95 | "Leave for R2" | `341a8181f1` |

Every round-1 heading id is named in the rulings file: the plan's Task 2 inline id script prints
`[]` over the 8 ids (measured before this SUMMARY).

## Fix plans (gap plans 51-36..51-38, dispatched by id)

- 51-36 (`17a7508251`, SUMMARY `578cf1f6cb`): W1, I1, I2 -- widened memo key, tuple copy, refusal-prefix
  timeout key; 5 tests; mutation kills `57 passed`, 36 mutants.
- 51-37 (`21086c21b7`, SUMMARY `709882f67b`): W2, I4, I5 -- porcelain measured at start, item-prefix
  marks, `--independent` builds `INDEPENDENT EQUAL True`, GIT_-free environment.
- 51-38 (`522dcff2de`, `62eb7c05a3`, SUMMARY `65b38c1c92`): I3 record, I6 glob `51-3[1-5]`, 51-10 :129
  names the selfkey test, 51-30 re-waved to 36 after 51-40.

## What follows (not part of this plan)

- 51-39: review round R2 on the fix-set diff to `51-29-REVIEW-R2.md` (ids `CR5129R2-`, fixed surface,
  no ledger, R51-130), then developer rulings.
- 51-40: 51-28 driver re-run 2 at the new HEAD (`(re-run 2)` HEAD line), G2 re-established.
- 51-30 (wave 36) after 51-40; then 51-09, 51-10, 51-11 by id (R51-104).

51-29 :95 still reads "any fix plan 51-31..51-39"; left for R2 to raise (R51-132).

## Deviations

51-29 is closed before its Task 2 loop reaches its own end condition (newest round `critical: 0`
and every id of every round ruled): that remainder moves to 51-39 and 51-40 under R51-129. No
review file was overwritten; `51-29-REVIEW.md` is byte-unchanged since `f1efdff109`.
