---
phase: 91-human-journey-checkpoint-end-suite
plan: 06
subsystem: v8.0 end six-shard suite (orchestrator, inline)
tags: [end-suite, RCEND-02, D86-04, D91-12, D91-16]
requires: [91-05, 91-09]
provides: [91-RUN-RECORD.md, pass-1 effective outputs classified FINDINGS 0]
affects: [91-07 node record and committed classification]
key-files:
  created:
    - .planning/phases/91-human-journey-checkpoint-end-suite/91-RUN-RECORD.md
    - .planning/phases/91-human-journey-checkpoint-end-suite/91-06-SUMMARY.md
    - .planning/phases/91-human-journey-checkpoint-end-suite/91-RUN-RULINGS.md
    - .planning/phases/91-human-journey-checkpoint-end-suite/91-05-SUMMARY.md
  modified: []
requirements-completed: []
requirements-contributed: [RCEND-02]
---

# 91-06 SUMMARY: the v8.0 end suite ran once, classified FINDINGS 0 after rulings

The orchestrator ran the plan inline in the main session. The full record is `91-RUN-RECORD.md`, written by code from
`$SR` = `C:/temp/v80-p91/run`.

## Run

- One pass at FROZEN1 641da05b57f6fc36da60c5c73034fabc717e0fa2; walked commit d3507359ea (D91-16 exit 0).
- Counted summary lines:
  - shard-1 `1194 passed in 2063.20s (0:34:23)`
  - shard-2 `4 failed, 1268 passed in 2123.83s (0:35:23)`
  - shard-3 `4 failed, 2286 passed in 1969.10s (0:32:49)`
  - shard-4 `2 failed, 2399 passed in 2443.32s (0:40:43)`
  - shard-5 `1247 passed in 1833.81s (0:30:33)`
  - shard-6 `2 failed, 2001 passed, 1 skipped in 1954.26s (0:32:34)`
- Collected 10408 (whole equals the shard sum); 13 of 13 prechecks PRECHECK_OK; every KP read `read ok events 0`;
  NOCOMMIT 0; UNION_OTHER 0; STORELEG shard-1 3; EFFECTIVE_OK.
- Pass decision: every shard under 3600 s, so D86-05 did not fire and there was no pass 2. Shard-6 seconds 1954.26
  (D91-12) are recorded; this closes CR89-IN-13 / CR90-IN-08.
- R91-P01 "Same route as R86-P2-Q2A" with no pass 2: no manifest or estimates write.

## Classification and rulings

- class-1 (CHECK91 at e1689213c8): `FINDINGS 3`. Task 2: R91-E01, R91-E02 and R91-E03 were all "Accept",
  committed alone at 605bc5027c.
- class-1-2: `FINDINGS 2`, because the reason_changed branch ignored the run rulings. The developer then ruled
  R91-E04 "Extend CHECK91, RED first", committed at a24340c2ad.
- Gap plan 91-09: plan 031df43031, CHECK91 c8816794d7 (`SELF-TEST 163/163`, four cases seen RED first),
  SUMMARY c8990047a5, review 0b7dd3130e (Critical 0).
- class-1-3 (CHECK91 at c8816794d7, the same effective outputs and rulings): `INFO NEW79 291`, `INFO GONE79 0`,
  `COUNTS PRE 9 PRE_TIMEOUT 0 PASS_OK 40 ABSENT_OK 3 KNOWN_SKIP 1 WATCH_OK 1 RULED 3 nodes 10408`, `FINDINGS 0`.

## Commits after the last shard

| Commit | Content |
|---|---|
| 605bc5027c | run rulings R91-E01..E03 |
| a24340c2ad | R91-E04 ruling record |
| 031df43031 | 91-09 plan |
| c8816794d7 | CHECK91 (new C91C) |
| c8990047a5 | 91-09 SUMMARY |
| 0b7dd3130e | 91-REVIEW-CHECK91-R2.md |
| 0855d76d30 | 91-05 SUMMARY (from `C:/temp/v80-p91/plan`, byte copy) |
| this commit | 91-RUN-RECORD.md and this SUMMARY |

## Agent picks (not rulings)

- The 91-09 plan was written by the orchestrator, not by a planner subagent. Its six cases are a pick made inside
  R91-E04's wording.
- Carrying CR91R-WR-01/02 and IN-01..05 to the v8.0 close was a pick, following the earlier Phase 91 reviews. WR-01
  cannot fire, because there was no pass 2. WR-02 changes nothing here, because the reason in the outputs is the one
  R91-E01/E02 quote.
- The keep-awake stop was recorded at this record's commit. The first commit after the stop came 468 s after it.

## Deviations and disclosures

- CHECK91 was edited after FROZEN1 under R91-E04. 91-07's CHECK91_SAME and CHECK91_GATE must use c8816794d7 and
  `SELF-TEST 163/163`, not e1689213c8 and 157/157.
- 91-07's expected `INFO NEW79` is the prediction 291, not the 269 its § Fixed values names for "no gap plan".
- No src/ or scripts/ path changed between FROZEN1 and HEAD.
