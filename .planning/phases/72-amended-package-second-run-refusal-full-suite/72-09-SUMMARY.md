---
phase: 72-amended-package-second-run-refusal-full-suite
plan: 09
subsystem: suite regression pre-registration
tags: [RREG-01, D72-11, D72-12, R72-E22, suite, classifier]
requires: [72-08, 72-REVIEW.md round closed (R-SR-S1..S4)]
provides: [C72-COUNTS, C72-X, C72-K]
affects: [72-10]
key-files:
  created:
    - .planning/phases/72-amended-package-second-run-refusal-full-suite/72-WREG-EXPECTED.txt
    - .planning/phases/72-amended-package-second-run-refusal-full-suite/72-WREG-CLASSIFY.py.txt
  modified:
    - tests/suite_shards.json
requirements: [RREG-01]
completed: 2026-12-05
---

# Phase 72 Plan 09: Suite pre-registration Summary

The Phase 72 suite comparison is pre-registered before any shard runs. The per-shard collected counts were measured once
(57/1534/1667/1498/1311/3646, 9713) and committed as a data-only manifest change. The expected set was written by script
from committed records and committed alone. The v6.6 classifier was copied with its two pins re-pointed, proven by its
self-test and rehearsed over the v6.6 final shard outputs, then committed alone.

## Dispatch values

- Plan sha256 `fa486344520cc86b43ceb493a1ca83e316da350f98e2f1359fa34d096bbcaad4`; PLANS_COMMIT 105107e604.
- PLAN_BASE `5d965f6d1f` (re-dispatch; first dispatch 95c5c40200). PORC0 266 (agent pick, not a ruling).
- LAST_CODE 86ee7ba0e5. `git log --format=%H 86ee7ba0e5..HEAD -- src tests docs schemas contracts` printed nothing at
  Step 0 (both dispatches); after this plan it prints only C72-COUNTS.
- Review record `72-REVIEW.md` at 665129393b; the round is closed by R-SR-S1..S4 (5219f1f4b5); the gap drafts 72-11/72-12
  were withdrawn unexecuted (95c5c40200). D72-11 precondition met by ruling.

## First dispatch STOP and R72-E22

The first dispatch (PLAN_BASE 95c5c40200) measured the six collections and dry-ran the prereg script before committing
C72-COUNTS. The dry run hit the plan's STOP rule "a new node no Phase 70-72 SUMMARY names": 181 new nodes, 108 named by a
Phase 70-72 SUMMARY, 73 (37 functions) named only in a Phase 70-72 PLAN. Nothing was committed; the manifest was
hand-reverted from `72-09-suite_shards.json.before.bytes`.

The developer ruled R72-E22 (72-PLAN-RULINGS.md, 5d965f6d1f): selection "Cite first PLAN (Recommended)", option text
"Fall back to the first Phase 70-72 PLAN naming the function, as v6.6 did. Expected to pass (ACCEPTED). 72-09 re-runs
from the start with that one rule added." This plan was re-run from the start under it; 72-09-PLAN.md is not edited.

## Task 1: counts (C72-COUNTS edf00be971)

| Shard | Pre-registered (5fe88b5384) | First dispatch | Re-measured (counted) | SUMMARY deltas |
|-------|-----------------------------|----------------|-----------------------|----------------|
| 1 | 57 | 57 | 57 | 0 |
| 2 | 1534 | 1534 | 1534 | 0 |
| 3 | 1663 | 1667 | 1667 | +4 (72-07 output_regen 52->56) |
| 4 | 1498 | 1498 | 1498 | 0 |
| 5 | 1310 | 1311 | 1311 | +1 (72-05 profile_boundaries 28->29) |
| 6 | 3610 | 3646 | 3646 | +36 (72-02 +17, 72-03 +7 +3, 72-04 +3 +1, 72-08 +5) |
| sum | 9672 | 9713 | 9713 | +41 |

- The re-collection's node lists are byte-identical to the first dispatch's in every shard; no collection error.
- Each measured count equals the pre-registered figure plus the plan SUMMARYs' collect deltas.
- `test_every_test_file_is_assigned_to_exactly_one_shard`: `1 passed`. Shard tests over the new manifest
  (`test_suite_shard_partition.py`, `test_suite_shard_completeness.py`): `15 passed`.
- Manifest diff: 4 `-` / 4 `+` lines (shards 1, 2 and 4 were already equal), all `collected` / `unsharded_collected`;
  `seconds` unchanged; 0 CR. Name-status `M tests/suite_shards.json`.

## Task 2: expected set (C72-X 353cda07c8)

`72-WREG-EXPECTED.txt` sha256 `2c4b472efa5a3333a9ecd1078a1e3c378e9c8915874001484b299dd63d0c8444` (0 CR, 45562 bytes).
Prereg ended `PREREG_OK`.

| Class | Count | Source |
|-------|-------|--------|
| PRIOR | 11 | the 10 REBASELINED rows of v6.6-RULED-REDS.json (equal to the failed set of 69-WREG-FINAL.txt) + R71-E1 |
| NAMED | 8 | 70-02-SUMMARY.md § The 8 named nodes (D70-01) |
| ACCEPTED | 181 | 108 cite a Phase 70-72 SUMMARY (including the 3 rename targets, 71-09-SUMMARY.md); 73 cite a Phase 70-72 PLAN, marked `(R72-E22)` |
| GONE | 3 | the three Phase 71 renamed-away nodes (comment lines, citing 71-04 / 71-06 SUMMARY and 71-09 § Renamed nodes) |
| BASELINED (implicit) | 9513 | |

- 11 + 8 + 181 + 9513 = 9713 = WHOLE. `# EXPECTED FINDINGS 3` names the three GONE nodes as `CLASS.baselined`.
- PLAN-cited (R72-E22) by plan: 70-01 1, 70-03 1, 70-04 9, 71-01 3, 71-02 3, 71-04 38, 72-02 13, 72-08 5.

## Task 3: classifier (C72-K 1a8c13c1fa)

`72-WREG-CLASSIFY.py.txt` sha256 `834ba5147231f48524dff6d7964633f2b9da3632f77bba6d098e247e0b95ac24`. CLASS69 is still
`8417c01ef98f800f651c06cd48bdb7c52e33fcb84f570025c3b9825a24ca2c8a` (not edited).

Diff against CLASS69, 13 `<`/`>` lines, each one of the five allowed changes:
1. Provenance: 3 added lines (the plan's sentence over two comment lines, plus `#`).
2. Usage line: `--baseline <69-WREG-FINAL.txt> --expected <72-WREG-EXPECTED.txt>`.
3. `EXPECTED_SHA256 = "2c4b472e...0c8444"` (CR-stripped sha256 of 72-WREG-EXPECTED.txt).
4. `BASELINE_SHA256 = "0d66dff1...e62282c"` (CR-stripped sha256 of 69-WREG-FINAL.txt).
5. Self-test real inputs: `72-WREG-EXPECTED.txt` and `69-run-package-.../69-WREG-FINAL.txt`.

CARRIED_SHA256 unchanged (CARRIED is empty).

- Self-test last line: `SELF-TEST 31/31` (0 FAIL, `REAL-PINS OK`, `COVERAGE OK sub-rules=20 mutated=20`, exit 0).
  `REAL-EXPECTED ... ACCEPTED=181 NAMED=8 PRIOR=11`.
- Rehearsal, over the six kept 69-11 shard outputs (sha256 equal to 69-WREG-FINAL.txt's source line) and their KP texts:
  `INFO BASELINE files 307 node-files 307 nodes 9535 lines 9535 runs shard-1=57 shard-2=1534 shard-3=1656 shard-4=1498
  shard-5=1305 shard-6=3485`. Both inputs parsed. `FINDINGS 185` (181 CLASS.absent, the new nodes; 3 CLASS.collected,
  shards 3/5/6; 1 CLASS.prior_green, R71-E1 green in v6.6); not judged, as the plan says.
- Order in `git rev-list HEAD`: C72-COUNTS, then C72-X, then C72-K. Each commit holds one path.
- Porcelain after each commit: 266, 266, 266 (equal to PORC0).

## Agent picks (not rulings)

- The baseline is 69-WREG-FINAL.txt itself: agent pick (not a ruling).
- No separate BASE65 judge: agent pick (not a ruling).
- The 64.1 NAMED lines of 69 are not carried: agent pick (not a ruling).
- The counts commit precedes the expected set: agent pick (not a ruling).
- PORC0 = 266: agent pick (not a ruling).
- Dry-running the prereg script before committing C72-COUNTS (first dispatch): agent pick (not a ruling).
- The GONE comment cites the removing plan's SUMMARY (71-04, 71-06) and 71-09 § Renamed nodes: agent pick (not a ruling).
- The rehearsal passed the C72-COUNTS figures as `--collected`: agent pick (not a ruling).

## Deviations from Plan

- The first dispatch stopped at Task 2, as recorded above. It was re-run from the start under R72-E22. No other
  deviation.

## Self-Check: PASSED

- The files exist, and commits edf00be971, 353cda07c8 and 1a8c13c1fa are in `git rev-list HEAD`.
