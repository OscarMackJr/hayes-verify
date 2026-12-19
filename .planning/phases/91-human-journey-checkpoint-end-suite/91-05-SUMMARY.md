---
phase: 91-human-journey-checkpoint-end-suite
plan: 05
subsystem: end-suite freeze and pre-registration
tags: [end-suite, pre-registration, freeze, manifest, RCEND-02]
requires: [91-04 CHECK91 at e1689213c8, R91-P01 at 4ad6696bdd, R91-P02 at bb774c505d]
provides: [FROZEN1 641da05b57f6fc36da60c5c73034fabc717e0fa2, 91-PREREG.json, PRECHECK_OK]
affects: [91-06 governed run]
tech-stack:
  added: []
  patterns: [record committed alone as the frozen commit (D79-04), CHECK91 seam dry run with negative controls]
key-files:
  created:
    - .planning/phases/91-human-journey-checkpoint-end-suite/91-PREREG.json
  modified:
    - tests/suite_shards.json
requirements-completed: []
requirements-contributed: [RCEND-02]
decisions:
  - "R91-P01 (developer): measure-record route 'Same route as R86-P2-Q2A'"
  - "R91-P02 (developer): 'Correct the manifest counts first' -- MANFIX 7a31b7d113 (CR91-MAN-01)"
metrics:
  completed: 2026-12-18
  tasks: 3 (Task 1 by the orchestrator; Tasks 2-3 by the executor)
  commits_by_executor: 2 (MANFIX, FROZEN1)
---

# Phase 91 Plan 05: End-suite freeze and pre-registration Summary

The Phase 91 pass-1 pre-registration (11 v7.2 reds, 38 expected passes, CHECK91 record form) is committed alone as
FROZEN1 `641da05b57f6fc36da60c5c73034fabc717e0fa2`. This came after the shard-6 manifest undercount was corrected
under R91-P02 (MANFIX `7a31b7d113478c27040059f288e5f223edfb4f78`). CHECK91 judges the record clean (`PROBLEMS 0`) and
frozen (`FREEZE_OK`), `D91_16=0`, and `scripts/suite_precheck.py <FROZEN1> 266` prints `PRECHECK_OK`. Under D86-12 the
91-06 run may start with no extra go/no-go.

This SUMMARY is held in `$SP` (agent pick (not a ruling), as the plan directs). 91-06 Part B commits it after the last
pass. Nothing was committed after FROZEN1.

## Rulings

### R91-P01 -- measure-record route (Task 1, orchestrator, 4ad6696bdd)

**Selection (verbatim):** "Same route as R86-P2-Q2A"

The record quotes it in `predictions.measure_record` (`MR_QUOTED`).

### R91-P02 -- shard-6 manifest undercount (orchestrator, bb774c505d)

**Selection (verbatim):** "Correct the manifest counts first"

The option it selected, verbatim: "A fresh executor edits tests/suite_shards.json only: shard-6 collected 1984 -> 2004
and unsharded_collected 10388 -> 10408, seconds unchanged. It confirms with the partition and shard-tools test files
and commits the edit alone, disclosed with a CR91-style ID. It then re-runs 91-05 Step 0, the collect, the build
(expecting WHOLE = UNSHARDED = 10408, NEW 291) and Tasks 2-3 to FROZEN1 and PRECHECK_OK. It also records that the
planner's figures were 20 low."

### R91-C04 -- CHECK91 self-test fixture ruling (91-04 deviation, f1ff08337c)

**Selection (verbatim):** "Re-point the five fixture lines". This is the 91-04 deviation that brought CHECK91 to
`SELF-TEST 157/157` at C91C e1689213c8. It is disclosed here because CHECK91 judges this record.

## CR91-MAN-01 -- manifest correction (MANFIX)

- **Found:** the first 91-05 executor stopped at `BUILD_NOT_OK` (WHOLE 10408, UNSHARDED 10388, HEAD 4ad6696bdd, nothing
  committed). Its run-1 outputs are kept as `$SP/91-05-*-run1.*`. Shards 1-5 matched. Shard 6 collected 2004 against
  the manifest's 1984 (`$SP/91-05-diag.txt`).
- **Cause:** the Phase 87 test commits 40a64434e8 and d4b9f6d188 added 20 nodes to `tests/test_demo5_read_model.py`
  without bumping the manifest, and every v8.0 bump since carried the shortfall forward.
- **Fix:** two values in `tests/suite_shards.json`, changed with the Edit tool. No seconds, file list or other key changed.
  ```
  @@ -4 +4 @@
  -  "unsharded_collected": 10388,
  +  "unsharded_collected": 10408,
  @@ -380 +380 @@
  -      "collected": 1984,
  +      "collected": 2004,
  ```
- **Confirm** (`$SP/91-05-manfix-confirm.txt`): `SHARD_SUM 10408`, `UNSHARDED 10408`, `SHARD6 2004`. All six seconds
  are the same as HEAD (2062.52, 2681.43, 2129.42, 1803.02, 1803.57, 1747.43). `OTHER_KEYS_SAME True`, `CONFIRM_OK`,
  `EXIT=0`.
- **Pin check:** grep found every test file that reads the manifest. None pins 10388, 1984, or the old blob or file sha.
  `test_demo3_debt_pins.py` reads the manifest only at its historical `BASE_COMMIT`.
- **Confirming tests**, one process at a time, exit codes from `.exit` files:
  - `tests/test_suite_shard_partition.py`: `11 passed`, `EXIT=0`
  - `tests/test_suite_shard_six_tools.py`: `45 passed`, `EXIT=0`
  - `tests/test_suite_shard_six_measurement.py`: `18 passed`, `EXIT=0`
  - `tests/test_suite_shard_completeness.py`: `4 passed`, `EXIT=0`
- **Commit:** `7a31b7d113478c27040059f288e5f223edfb4f78`
  `fix(91-05): correct the shard-6 manifest count undercount carried from Phase 87 (R91-P02, CR91-MAN-01)`.
  Name-status is exactly `M	tests/suite_shards.json`, with no deletions and porcelain 266.
- PLAN_BASE and LASTFIX both moved to MANFIX. The plan's own LASTFIX definition (`git log -1 --format=%H -- src tests
  scripts`) gives MANFIX.

## Planner figures that were 20 low (substituted under R91-P02)

The planner measured at `c061639a89`, before the 20 Phase-87 nodes were counted in the manifest. Each figure below
was replaced by the measured value under R91-P02. No other figure differed from the plan.

| Plan § Fixed values / Task 2 text | Planner figure | Measured and used |
|---|---|---|
| shard-6 `collected` after 91-01 | 1982 | 2004 (manifest at MANFIX; HEAD read 1984 before it, a +2 the plan allows for as "higher if a gap plan added tests"; the other +20 is R91-P02's) |
| `unsharded_collected` after 91-01 | 10386 | 10408 (HEAD read 10388 before MANFIX) |
| WHOLE at the freeze-candidate collect | 10386 | 10408 |
| NEW = WHOLE - 10117 | 269 (261 demo6 + 8 of 91-01) | 291 (the per-file split, `$SP/91-05-diag3.txt`: 20 test_demo5_read_model + 271 test_demo6_console_*) |

BASELINE 10117 and GONE 0 matched the plan unchanged.

## Task 2 -- Step 0, collect, build, dry run (re-run at MANFIX)

Step 0 (`$SP/91-05-start.txt`):
```
PLAN_BASE 7a31b7d113478c27040059f288e5f223edfb4f78
N0 266
PROC 0
STATE_CLEAN 0
SITTING 0 CLOSED 3/3
WALKED d3507359ea97dc1441c6746238a17a4e227398c3
SAME_CODE_PRE 0
C91C e1689213c81487f582d4f8c0a3ac75adcf96c33b
CHECK91_SHA256 3023411c99186a393dc5c99ce0028b203baf1cd72fb1f940cf43e54ca93ecbfd
CHECK91_GATE SELF-TEST 157/157
CHECK91_SAME 0
CHECK91_SELFTEST SELF-TEST 157/157
R91P01 **Selection (verbatim):** "Same route as R86-P2-Q2A"
LASTFIX 7a31b7d113478c27040059f288e5f223edfb4f78
NOREC 1
STORE 3
MANIFEST a75ca101e2d290ecee39ee71461c581ff62edd12ead1a7b578da52e4c411435d
UNSHARDED 10408
STEP0 OK
MANFIX 7a31b7d113478c27040059f288e5f223edfb4f78
FROZEN1 641da05b57f6fc36da60c5c73034fabc717e0fa2
```

The freeze-candidate collect-only gave `EXIT=0`, `10408 tests collected in 11.01s`.

Task 2 verify output, verbatim:
```
1
SITTING 0 CLOSED 3/3
SAME_CODE_PRE 0
CHECK91_SELFTEST SELF-TEST 157/157
R91P01 **Selection (verbatim):** "Same route as R86-P2-Q2A"
EXIT=0
WHOLE 10408
UNSHARDED 10408
BASELINE 10117
NEW 291
GONE 0
PASS 38
PARAM 8
REASONS_OK
DERIVED_OK
RED_OK
NO_RULED_REDS
KEYS_OK
MR_QUOTED
BUILD_OK
PROBLEMS 0
NEG_RED_FIRES
NEG_LEDGER_FIRES
EXIT=0
REC_PRESENT=1
266
```

Builder notes: `PASS 38` is 35 ledger TEST nodes plus 3 store legs, and expected_pass equals 86-PREREG.json's
ids/nodes. There are 10 sources. The 11 recomputed reasons are identical to run 1's. Compared with the run-1 record,
four values changed: `lastfix`, `plan_base`, the shard-6 count and the `tests/suite_shards.json` source sha.

Dry run (`$SP/91-05-dry.txt`):
- `PROBLEMS 0`
- neg-red: `PROBLEM P91.record expected_red differs from the RR + R71-E1 derivation`, `PROBLEMS 1`, `NEG_RED_FIRES`
- neg-ledger: `P91.pin` and `P91.ledger` lines, `PROBLEMS 2`, `NEG_LEDGER_FIRES`
- `EXIT=0`

## Registered reds (expected_red; reasons recomputed by CHECK91 over the v7.2 effective outputs, equal to 86-PREREG.json)

| id | shard (HEAD manifest) | node | exc_class | eline_sha256 |
|---|---|---|---|---|
| R66-C01 | shard-4 | test_demo0_source_classifier.py::test_a_candidate_source_cannot_be_the_authority_that_raises_demo_eligible | AssertionError | bbd27f2b... |
| R66-C02 | shard-6 | test_demo0_summary.py::test_a_stale_provenance_value_is_detected | AssertionError | d301f692... |
| R66-C03 | shard-6 | test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value | AssertionError | d301f692... |
| R66-C04 | shard-2 | test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest | AssertionError | 919854cc... |
| R66-C05 | shard-2 | test_demo1a_certification_replay.py::test_each_golden_replays_through_the_entry_point_and_reproduces | AssertionError | d77958b8... |
| R66-C06 | shard-2 | test_demo1a_certification_replay.py::test_main_exits_non_zero_under_a_shadowed_hayes_verify | AssertionError | d77958b8... |
| R66-C09 | shard-3 | test_demo1a_readonly_proof.py::test_no_reflog_identity_enters_the_record | AssertionError | 46d78116... |
| R66-C10 | shard-3 | test_demo1a_readonly_proof.py::test_the_layers_hold_together_and_cover_what_they_claim | assert False is True | 73b5e902... |
| R66-C11 | shard-3 | test_demo1a_readonly_proof.py::test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch | assert None is not None | 003b9205... |
| R66-C12 | shard-3 | test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build | assert b'...' == b'...' | aa062e70... |
| R71-E1 | shard-2 | test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs | AssertionError | 02853b4b... |

The ruled R86-E02/E03 nodes are not pre-registered (`NO_RULED_REDS`).

## Predictions (in the record)

```
gone79 0
new79 291
param_ids 8
whole_collected 10408
measure_record "R91-P01 \"Same route as R86-P2-Q2A\" (...91-PREREG-RULINGS.md): after the last pass only. With a D86-05 pass 2, measure-record is not called; the manifest is written from the pass-2 seconds by suite_shard_tools measured_manifest, the FROZEN1 estimates file is restored, the two are committed together and alone after the last pass (C91-M) and confirmed. With no pass 2, the manifest and the estimates file are not touched. D91-12: pass 1 records shard 6's real seconds in the run record."
union_check "union-check prints one 'failed set differs: ...' line and PROBLEMS 1 (its V61/V62 expected lists do not equal the end suite's 11 reds)"
shard_ceiling "every shard under 3600 s"
```

## Task 3 -- FROZEN1 and the post-commit checks

- The record was byte-copied by venv Python and is `cmp` equal to `$SP/91-05-PREREG.json` (sha256
  `c4bb2963bcda8a71948c013b71af36e89021dd6da8bb19447822209b36a78479`, 22509 bytes).
- Before the commit: PROC 0, STATE_CLEAN 0.
- FROZEN1 `641da05b57f6fc36da60c5c73034fabc717e0fa2`
  `docs(91-05): end-suite pre-registration, committed alone as the frozen commit (RCEND-02; D79-04, D86-12)`.

The eight post-commit results, verbatim (`$SP/91-05-post-<n>.txt`/`.exit`):
1. name-status `A	.planning/phases/91-human-journey-checkpoint-end-suite/91-PREREG.json`, `EXIT=0`
2. `--check-record`: last line `PROBLEMS 0`, `EXIT=0`
3. `--freeze FROZEN1`: `DIFF_EXIT 0` / `C83P 641da05b57f6fc36da60c5c73034fabc717e0fa2` / `ANC 1` / `NAMESTATUS` /
   `A	.planning/phases/91-human-journey-checkpoint-end-suite/91-PREREG.json` / `BLOB_EQUAL True` / `FREEZE_OK`, `EXIT=0`.
   The `C83P` label is inherited from CHECK86/CHECK83, in the CR91C-IN-04 class.
4. `git diff --quiet LASTFIX FROZEN1 -- src tests scripts`: `EXIT=0`
5. `D91_16=0` (`git diff --quiet d3507359ea FROZEN1 -- 'src/hayes_verify/demo6_console*.py'`)
6. `git diff --quiet C91C FROZEN1 -- PH/91-PREREG-CHECK.py.txt`: `EXIT=0`. Under CR91C-WR-03 this is the enforcer for
   CHECK91's bytes.
7. `STORE_OK C:/temp/v67-run/store`, `STORE_OK C:/temp/v67-run/retained-parent/retained-riskmvp-42aa362c`,
   `STORE_OK C:/temp/v70-render`
8. precheck, `EXIT=0`:
   ```
   CHECK head 641da05b57f6fc36da60c5c73034fabc717e0fa2
   CHECK venv 0
   CHECK porcelain 266
   CHECK diff 0
   CHECK conftest 0
   CHECK dangling DANGLING 0
   PRECHECK_OK
   ```

The Task 3 verify output is in `$SP/91-05-verify-task3.txt` (run after this SUMMARY was written).

## 91-04 review dispositions (91-REVIEW-CHECK91.md at 13b8f7b1cd; Critical 0)

All are carried, not fixed. None was touched by this plan, and CHECK91 is byte-identical at FROZEN1 (check 6).
- CR91C-WR-01: after R91-C04, no self-test case pins `P2_REL`, `RUN_RULINGS` or the directory of `RECORD_FILES`.
- CR91C-WR-02: `p91 freeze names the record alone` copies an expression from `run_freeze` and never runs `run_freeze`.
  `--freeze FROZEN1` printing `FREEZE_OK` (check 3) is the live evidence for this freeze.
- CR91C-WR-03: CHECK91 no longer binds its own bytes in any mode. Integrity rests on the plan-level commands
  `CHECK91_SAME 0` and the step 0 sha, and on check 6.
- CR91C-IN-01: the inherited case "the bound baseline is the v7.1 end-suite node record" is now a tautology.
- CR91C-IN-02: `p91 sub-id` adds no coverage.
- CR91C-IN-03: `RUN_HEAD_RE` still accepts R83/R86 headings in the Phase 91 run-rulings file.
- CR91C-IN-04: the header says "constants only" and leaves out R91-C04, and two docstrings still name 86 files. The
  `C83P` output label is the same class.
- CR91C-IN-05: `p91 baseline pin` hashes the working-tree file, not the committed blob.

## Agent picks

- `base79` and `reference_79` are inherited from 86-PREREG.json -- agent pick (not a ruling).
- `fixed_ledger_path` is the 86 ledger `PH86/86-FIXED-LEDGER.json` -- agent pick (not a ruling).
- The entry shapes of expected_red and expected_pass are 86-PREREG.json's -- agent pick (not a ruling).
- This SUMMARY is held in `$SP` until 91-06 Part B -- agent pick (not a ruling), as the plan directs.
- The confirming test set for MANFIX is partition + six_tools + six_measurement + completeness, taken from the files
  that read the manifest -- agent pick (not a ruling).

## Deviations from Plan

- **[R91-P02, ruled] Manifest correction before the freeze.** This is CR91-MAN-01, MANFIX 7a31b7d113 (above). The
  plan did not foresee it. The developer ruled it, and it was executed exactly as the selected option names.
- **[R91-P02] Planner figures 20 low.** They were substituted with the measured values (table above).
- **[R91-C04, ruled in 91-04] CHECK91 self-test fixtures re-pointed.** Disclosed above.
- Superseded run-1 outputs were renamed, not deleted, to `$SP/91-05-{start,selftest,sitting,collect-whole,build,dry}-run1.*`
  and `$SP/91-05-PREREG-run1.json`.

## Threat Flags

None. No new surface was added. The manifest edit changes two counts and is covered by the partition test and by
91-06's per-shard count comparison.

## Self-Check: PASSED

- FOUND: `.planning/phases/91-human-journey-checkpoint-end-suite/91-PREREG.json` (blob equal to the scratch record)
- FOUND: commit 7a31b7d113 (MANFIX), commit 641da05b57 (FROZEN1, HEAD)
- Nothing committed after FROZEN1; porcelain 266.
