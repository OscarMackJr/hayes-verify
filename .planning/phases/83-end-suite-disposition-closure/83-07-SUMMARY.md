---
phase: 83-end-suite-disposition-closure
plan: 07
requirements: [CLEND-01]
requirements_note: contributes (the end-suite run half); not complete
---

# Phase 83 Plan 07: End-suite run Summary

The orchestrator ran the v7.1 end suite at FROZEN1 aa49d2aa72acf3846bbe88cf14b7ae6961eff0d9, six governed shards
one at a time in the background with the keep-awake loop, a Kernel-Power read per window and a precheck before
every launch. Pass 1 is the end-suite result of record: every red pre-registered, `FINDINGS 0`, `EFFECTIVE_OK`.

## Pass 1 (counted; the result of record)

| Shard | Summary line | Seconds | KP |
|---|---|---|---|
| shard-1 | 349 passed in 610.81s (0:10:10) | 610.81 | read ok events 0 |
| shard-2 | 2 failed, 1532 passed in 1205.07s (0:20:05) | 1205.07 | read ok events 0 |
| shard-3 | 5 failed, 1662 passed in 3897.89s (1:04:57) | 3897.89 | read ok events 0 (NO_STALL) |
| shard-4 | 1498 passed in 1541.78s (0:25:41) | 1541.78 | read ok events 0 |
| shard-5 | 1 failed, 1311 passed in 913.03s (0:15:13) | 913.03 | read ok events 0 |
| shard-6 | 3 failed, 3686 passed, 1 skipped in 2415.97s (0:40:15) | 2415.97 | read ok events 0 |

- collect-whole 10050; collect-check `PROBLEMS 0`; union check `UNION_OTHER 0` (the predicted `failed set differs:`
  line); store legs `STORELEG shard-1 3`; `NOCOMMIT pass-1 0`.
- `--check-effective`: `EFFECTIVE_OK`. `--classify`: `COUNTS PRE 11 PRE_TIMEOUT 0 PASS_OK 58 ABSENT_OK 3 KNOWN_SKIP 1
  WATCH_OK 1 RULED 0 nodes 10050`, `FINDINGS 0`. The 11 reds are R66-C01..C06, R66-C09..C12 and R71-E1.

## Re-sharding rule, pass 2, and its revert

- Shard-3 at 3897.89 s fired the Re-sharding rule (D83-05). Ruling **R83-E01** "Apply the Re-sharding rule as written
  (Recommended)": one `assign` re-assignment committed alone as FROZEN_R 7268bfbe23fde3a4b625937489a7b30a460f15e3,
  then pass 2 of all six shards: 1605.52, 1773.71, 1732.37, 1802.46, 1788.18, 1728.20 s, all KP 0, store legs
  `STORELEG shard-5 3`, union `UNION_OTHER 0`, `NOCOMMIT pass-2 0`.
- Before pass 2 the precheck printed DANGLING 3 (links planted by
  `test_v67_consumption_record.py::test_the_close_marker_and_record_checks_see_files_and_dangling_links` in pass-1
  shard 6). Ruling **R83-E02** "Unlink the three links, then re-check (Recommended)"; ruling **R83-E03** "Same treatment
  if identical (Recommended)" for the predicted recurrence, applied once before pass-2 shard 5.
- Pass 2's classification: `FINDINGS 3` (P83.pin on tests/suite_shards.json; two unregistered reds caused by the
  re-assignment: `test_suite_shard_six_measurement.py::test_the_record_names_the_measured_commits_and_is_absent_from_them`
  and `test_suite_shard_six_tools.py::test_no_estimate_summary_line_carries_a_clock_suffix`); `--check-effective`
  PROBLEMS 6 (no registration file exists for a Part R pass). Ruling **R83-E04** "Revert the re-shard; pass 1 is the
  result (Recommended)": tests/suite_shards.json and tests/suite_estimates.json restored to FROZEN1 bytes at
  ee7942e60daf8ed28703fcb8b334e20f6018628f. src, scripts and tests at HEAD equal FROZEN1; the partition tests and both
  former reds then gave `13 passed in 26.60s`. Pass 2 is recorded verbatim in 83-RUN-RECORD.md and not counted.
- No measure-record call (D83-05). `tests/suite_shards.json` is unchanged from FROZEN1 (MANIFEST_DIFF=0).

## Commits

- 7268bfbe23 `test(83-07)`: re-assign the six shards (FROZEN_R; R83-E01).
- ee7942e60d `test(83-07)`: restore the FROZEN1 shard manifest and estimates (R83-E04).
- `docs(83-07)`: run-time rulings R83-E01..R83-E04 (83-RUN-RULINGS.md, committed alone after the last LASTEND).
- `docs(83-06)`: summary (written by the 83-06 executor, committed here per 83-07 Task 3 Part B).
- `docs(83-07)`: this summary and 83-RUN-RECORD.md.

## Deviations and disclosures

- The plan's Task 1 verify reads the last `83-07-effective-*` and `83-07-class-*` files, which are pass 2's
  (`PROBLEMS 6`, `FINDINGS 3`). By R83-E04 the classification of record is `83-07-class-1.txt` (`FINDINGS 0`) with
  `83-07-effective-1.txt` (`EFFECTIVE_OK`). `$SP/effective/` holds the pass-2 copies; the pass-1 copies' sha256 values
  are the `EFFECTIVE ... pass-1` lines and equal the pass-1 outputs, which are unchanged.
- CHECK83 (frozen in 83-06) has no ruling hook for a P83.pin finding and no registration form for a Part R pass, so a
  re-sharded pass 2 could never end `FINDINGS 0`/`EFFECTIVE_OK`. This is a gap in the 83-06/83-07 plan pair, put to the
  developer as R83-E04 rather than worked around. Agent observation (not a ruling).
- The pass-2 launch and post scripts (`83-launch2.sh`, `83-post2.sh`) are the pass-1 scripts with `P` and the frozen
  commit changed, plus a `whole` collect mode; `83-unlink-e03.py` implements R83-E03 and unlinks nothing unless every
  dangling link is one of the three ruled shapes.
- Keep-awake stopped by TaskStop; `KEEPAWAKE_STOPPED` recorded at the first commit after it, 136 s later.
- The dangling-link planting recurs on every suite run that is followed by a precheck: carried to the disposition.
  Agent pick (not a ruling): mention only.
