# Phase 92 touched-shard run record (92-07, D92-12)

Written by code (`$SR/92-07-record.py`, `$SR` = `C:/temp/v80-p92/run`) from the scratch run files. The run was in
the real working tree; disk-walking tests saw the developer's untracked Wave 2D paths, which were never touched.

**Run commit FROZEN92:** 305ad58be972485c35540d53d7fc6b0bdefcaefb

**Baseline:** 91-CLASS-END.txt at FROZEN1 641da05b57f6fc36da60c5c73034fabc717e0fa2

**Touched shards:** TOUCHED 3 4 6 (TOUCHED_EXPECTED 1). Derived as the shards of
FROZEN92's `tests/suite_shards.json` holding any file of `git diff --name-only FROZEN1 FROZEN92 -- tests`
(9 files; NEW_TEST_FILES 0).

**No full six-shard suite (D92-12).** Only the touched shards ran.

- N0: 266 (porcelain before every launch, by `scripts/suite_precheck.py`)
- Gates: `GATES OK`; SUM06 1, GAP 0, PROC 0, STATE_CLEAN 0
- Run order: shard-3, shard-4, shard-6; one pass
- KP script `92-kp-strict.ps1` (byte copy of 91-kp-strict.ps1) sha256 44a099662d56057dd93bf41516a71645fc7efef5c7575f815db4905c2e9af0f5. After each shard it was read twice: `events <a> <b>` is the shard window (a) and the shard start to the moment of the read (b).
- `CLASSIFY_SHA 00d13e534e467ee84600d3a2a2a37d53f0e0913e9fae506ccbfa59569eb649cc`
- `CLASSIFY_SHA 14af04db76bb1729fd91ebe78eb229bf618bf9ad0a114fa28afefe4156af64b0 (revised after shard 3: one FINDING per node)`
- `TRIGGER shard-3 FINDING tests/test_planning_record_frontmatter.py::test_new_summaries_carry_a_requirements_completed_list; nothing launched since`
- `CLASSIFY_SHA 6410f9683e7e497be8ea78973e59df9e0054fab4011331aa5e780ab3d36aeab6 (revised after R92-E01: --accepted)`
- `RULING R92-E01 Accept; resuming with shard-4`

## Keep-awake disclosure (D79-01)

- Script `92-keepawake.ps1` (venv-Python byte copy of 91-keepawake.ps1) sha256 7428e356d3f155af8766a6169facbb9411236d5203ab2d67f2dc9afb1b788b87; it calls SetThreadExecutionState with
  flag 0x80000003 (2147483651) every 50 s, process-scoped; each log line is the time and the call's return value.
- Started as background task bvlu8qpct; first log line `2026-12-19T12:12:15.6902012-05:00 2147483648`.
- Stopped by that task id only, after the last test process: `KEEPAWAKE_STOP 1797708051 lines 155 last 2026-12-19T14:20:39.2216064-05:00 2147483651`.
- No power setting was changed (`powercfg` count 0 in the script).

## Pass

- `PASSSTART pass-92 1797700445`
- `LASTEND pass-92 1797708024`
- `NOCOMMIT pass-92 0`
- collect-whole: `EXIT=0` `10448 tests collected in 10.93s`
- collect-shard-1: `EXIT=0` `1194 tests collected in 4.92s`
- collect-shard-2: `EXIT=0` `1272 tests collected in 5.60s`
- collect-shard-3: `EXIT=0` `2292 tests collected in 5.32s`
- collect-shard-4: `EXIT=0` `2402 tests collected in 11.43s`
- collect-shard-5: `EXIT=0` `1247 tests collected in 7.82s`
- collect-shard-6: `EXIT=0` `2041 tests collected in 6.30s`
- collect-check: `EXIT=0`
- collect-check: `whole 10448 shards [1194, 1272, 2292, 2402, 1247, 2041]`
- collect-check: `PROBLEMS 0`
- prechecks: `PRECHECK_OK 10 LAUNCHES 10 PRECHECK_FAIL 0`; hand precheck `PRECHECK_OK`
- WHOLE 10448; NEW_NODES (whole collection minus FROZEN1's 10408) 40

| Output | Window | Exit | Summary line | Seconds | KP line | sha256 |
|---|---|---|---|---|---|---|
| pass-92/shard-3.txt | 12/19/2026 12:14:07 .. 12/19/2026 12:43:13 | EXIT=1 | 5 failed, 2287 passed in 1745.64s (0:29:05) | 1745.64 | read ok events 0 0 | b3f4064e69795e33c20bb777393327f2b5c12d62f61d8124d077379d962380ef |
| pass-92/shard-4.txt | 12/19/2026 13:18:55 .. 12/19/2026 13:51:28 | EXIT=1 | 1 failed, 2401 passed in 1951.85s (0:32:31) | 1951.85 | read ok events 0 0 | 21c6aa38eb5668cace678c79e8968e99a439c2f4c1280b815acead1d90ffbbf0 |
| pass-92/shard-6.txt | 12/19/2026 13:51:49 .. 12/19/2026 14:20:24 | EXIT=1 | 2 failed, 2038 passed, 1 skipped in 1713.95s (0:28:33) | 1713.95 | read ok events 0 0 | 707280cfc1edb19c332de89e04e08f840bbc4c9982a0401f31a1373f57217494 |

Every shard ran under 3600 s; every KP read is `read ok events 0 0`; every output ends in a pytest summary line.

## Classification

`$SR/92-classify.py` over the touched shards, against BASE `CLASS83` rows, with the run-time Accept ruling
R92-E01 noted (`--accepted`). Lines verbatim:

```
RULED_RUN R92-E01 tests/test_planning_record_frontmatter.py::test_new_summaries_carry_a_requirements_completed_list FAILED
PRE 5
RULED 2
SUPERSEDED R91-E03 PASSED
NEW_PASSED 40
INFO NEW_NODES 40
FINDINGS 0
```

R91-E03 superseded for tests/test_run_service_crash_matrix.py::test_no_other_tracked_src_module_reaches_entry_or_stores_its_globals: PASSED at FROZEN92 (D92-02)

R91-E01/E02 (shard-6, `tests/test_demo0_summary.py`) RULED as seen: the classification's `RULED` count above.

## Run-time rulings (92-07 Task 2)

Task 2 was triggered once and performed by the developer through the orchestrator's own AskUserQuestion:

- **R92-E01** -- shard-3 FINDING `tests/test_planning_record_frontmatter.py::test_new_summaries_carry_a_requirements_completed_list`
  FAILED (PASS_OK at FROZEN1). Cause: two `92-05-SUMMARY.md` frontmatter lines contain the word "partial", which
  the 85-07 R-SUM rule refuses. Selection (verbatim): "Accept". The red stands as an accepted residual.
  The full record is `92-RUN-RULINGS.md`, committed alone.

## Disclosures

- The console src changed after the walked commit d3507359ea (92-02, 92-05); D91-16 held to FROZEN1 only, and no
  re-walk is part of D92-12 (v8.0 close note, research OQ4).
- src readers outside the touched shards were not re-run (T-92-65, accepted under D92-12).
- The classifier was revised twice during the run, before any shard-4 or shard-6 classification: once to report
  one FINDING per node (shard 3 had counted one node twice), once to take the R92-E01 Accept. Both revisions were
  re-checked against FROZEN1's own pass-1 outputs (FINDINGS 1, the old crash node). Each sha256 is listed above.
