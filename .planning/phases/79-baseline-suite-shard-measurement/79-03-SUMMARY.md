---
phase: 79-baseline-suite-shard-measurement
plan: 03
subsystem: suite-runtime
tags: [baseline, classification, measurement]
requirements: [CLBASE-01, CLBASE-02]
key-files:
  created:
    - .planning/phases/79-baseline-suite-shard-measurement/79-WREG-BASELINE.txt
    - .planning/phases/79-baseline-suite-shard-measurement/79-BASELINE-FINDINGS.md
    - .planning/suite-runtime/SUITE-MEASURE-PHASE-79.json
  modified:
    - tests/suite_shards.json
completed: 2026-12-09
---

# Phase 79 Plan 03: Baseline classification and measured manifest Summary

CHECK79 sorted pass 1's 15 reds into 11 pre-registered (PRE) and 4 named baseline findings held for Phase 80.
The six measured seconds were written into `tests/suite_shards.json` by `measure-record --write-manifest`. That
call ran with V62 rebound in memory to the full 15-id failed set. The rebind's basis is R79-03, not
FAILED_SET_MATCHED. Afterwards the 14-file verify set kept every baseline outcome: `SUBSET_SAME 986`.

## Commits

- C79-R `e484fc88c1b296e6fd50b6848fbd49e4afc048d6`
  `docs(79-03): baseline node record and red classification against the pre-registration (CLBASE-01)`
  - Name-status: A 79-BASELINE-FINDINGS.md, A 79-WREG-BASELINE.txt.
  - Porcelain count after it: 266.
- R79-03 ruling `b68c8bad61`. The orchestrator committed it, not this executor: A 79-RULINGS.md.
- C79-M `56115cdeb75c2b7960226135197b6e11928d5f7a`
  `test(79-03): record the measured six-shard seconds of the v7.1 baseline (CLBASE-02, D79-04, R79-01)`
  - Name-status: A .planning/suite-runtime/SUITE-MEASURE-PHASE-79.json, M tests/suite_shards.json.
  - Porcelain count after it: 266.
  - SCRIPTS_EXIT=0.
  - The src/tests/scripts diff since FL lists only tests/suite_shards.json.

## Rulings

- R79-01 "Rebind in memory (Recommended)".
- R79-01a "Stands as ruled (Recommended)".
- R79-02 "Accept, record it (Recommended)".
- **R79-03** "Bind all 15, write (Recommended)" (79-RULINGS.md, b68c8bad61). It was asked after this plan's STOP
  `FAILED_SET_UNMATCHED 4`.
  - The bound call's failed set is pass 1's full 15 ids. `$SP/79-03-failed-r7903.py` read them by code from the
    counted outputs.
  - `$SP/79-03-failed-pass-1.json` records `basis: R79-03 ... not FAILED_SET_MATCHED`.
  - Every acceptance check that requires `FAILED_SET_MATCHED` is satisfied **only by the R79-03 citation**.
  - `79-03-failedset.py` was not edited. Its verdict stays `FAILED_SET_UNMATCHED 4`, kept as evidence.
  - Nothing about the 4 FINDING nodes is ruled.

## Task 1 (C79-R)

- PLAN_BASE 29796b4f0a, N0 266.
- FROZEN_BLOBS_EXIT=0. The six counted outputs' sha256 values equal 79-RUN-RECORD.md's.
- CHECK79 `--classify --compare72`, pass 1: `EXIT=1`, `FINDINGS 4`,
  `COUNTS PRE 11 PRE_TIMEOUT 0 PASS_OK 8 ABSENT_OK 3 KNOWN_SKIP 1 WATCH_OK 1 nodes 9997`, `INFO CHANGES 292`.
  - 286 new nodes.
  - 2 removed nodes.
  - 4 nodes went from PASSED to FAILED.
- Verify: FINDINGS_EQUAL 4 4; `# command:` 6; store-leg PASSED 3; CR 0.

## Baseline findings held for Phase 80 (verbatim, open, unruled)

```
FINDING tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set R66-C07 expected PASSED, FAILED [P79.expected_pass]
FINDING tests/test_demo1a_profile_boundaries.py::test_the_outside_glob_routing_exemptions_are_the_measured_set R66-C08 expected PASSED, FAILED [P79.expected_pass]
FINDING tests/test_run_service_retained_gates.py::test_stage_two_is_the_only_src_caller_of_the_demo3_build_on_the_retained_path FAILED, red in no list [P79.red_unregistered]
FINDING tests/test_run_service_retained_gates.py::test_the_retained_path_gate_is_load_bearing FAILED, red in no list [P79.red_unregistered]
```

All four were PASSED in 72-10. The first two are in shard-5 and the last two in shard-6.

## Task 2 (C79-M)

- **Verbatim call:** `VERBATIM_REFUSED` with EXIT=1, as pre-registered. It printed
  `REFUSED union check: 1 problems, first: failed set differs: unexpected [6 ids] absent [4 ids]` and wrote nothing.
- **Negative control:** EXIT=0, `NEGATIVE_CONTROL 4/4`.
- **Failed-set match, pass 1:** `FAILED_IDS 15`, `ERROR_IDS 0`, `UNKNOWN_SKIPS 0`, `JSON_NOT_WRITTEN`,
  `FAILED_SET_UNMATCHED 4`. This was the STOP. It was resumed under R79-03.
- **R79-03 json:** `79-03-failed-r7903.py 1` gave EXIT=0, `FAILED_IDS 15`, `ERROR_IDS 0`, `UNKNOWN_SKIPS 0`,
  `WRITTEN ... failed 15 basis R79-03`.
- **Bound call:** `79-03-bound.py 1 measure-record ...` gave EXIT=0 and printed:
  - `BASIS R79-03 'Bind all 15, write (Recommended)' (79-RULINGS.md, b68c8bad61); not FAILED_SET_MATCHED (...)`
  - `BOUND_INPUTS_SAME 6`
  - `RECORD pass 1 collected 9997`
  - `MANIFEST measured`
- **Note:** the plan's Task 2 verify one-liner re-runs `79-03-failedset.py 1`. That script deletes any stale json
  first by design, so it deleted the R79-03 json after the bound call had already used it. I re-created the json the
  same way with `79-03-failed-r7903.py 1` (EXIT=0, `WRITTEN ... basis R79-03`) so the evidence survives.

## Task 3

- SECONDS_MATCH 6.
- ONLY_FIGURES.
- `MEASURED True CEILING [] SHAPE [] PARTITION []`.
- **Verify set**, 14 files in one background run with `-p tests.aa4_suite_netblock` and no base-temp override:
  - `EXIT=1`, `1 failed, 985 passed in 885.89s (0:14:45)`.
  - The only FAILED node is the R71-E1 node
    `tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs`. It was
    FAILED in the baseline too.
- **SUBSET_SAME 986** (FILES 14, NODES 986).
- Partition and six-measurement nodes: 29 PASSED, 0 FAILED or ERROR.
- COMMITS_AT_OR_BEFORE_LASTEND 0.
- Last logged command: netblock count 1, base-temp count 0.
- Porcelain count 266, SUMMARY_IN_SP, NO_SUMMARY_IN_REPO.

## Seconds (pass 1, measured) against 3600

| Shard | Seconds | Under 3600 by |
|-------|---------|---------------|
| shard-1 | 545.67 | 3054.33 |
| shard-2 | 1037.48 | 2562.52 |
| shard-3 | 3584.91 | 15.09 |
| shard-4 | 1472.22 | 2127.78 |
| shard-5 | 923.44 | 2676.56 |
| shard-6 | 2663.63 | 936.37 |

Shard-3 has 15.09 s of headroom.

## SC mapping

- SC1: the baseline run itself (79-02, 79-RUN-RECORD.md); out of this plan's scope.
- SC2: every red is PRE or a named FINDING (C79-R, FINDINGS_EQUAL 4 4).
- SC3: the 3 store legs are PASSED in 79-WREG-BASELINE.txt (count 3).
- SC4 / CLBASE-02: the measured seconds are in `tests/suite_shards.json` (C79-M).
  - SECONDS_MATCH 6 and ONLY_FIGURES hold.
  - `ceiling_problems` returns `[]`.
  - The partition and six-measurement tests pass (29/29).
  - SUBSET_SAME 986.
  - The write's basis for the failed set is R79-03.

## Agent picks (not rulings)

- The findings record was generated by a scratch script (`$SP/79-03-findings.py`, written with the Write tool), not
  typed directly. Lists are copied by code from the CHECK79 output: agent pick (not a ruling).
- The `# command:` lines expand `$(cat files-n.txt)` to the file list and keep `--junitxml`: agent pick (not a
  ruling).
- Node lines are sorted by node id, as in 72-WREG-FINAL.txt: agent pick (not a ruling).
- The measure-record calls used `--manifest $SP/manifest-pass-1.json` (from FROZEN1, byte-equal to the live file) and
  `--measured-on 2026-12-09`: agent pick (not a ruling).
- Under R79-03, the 15-id json was written by a separate script (`79-03-failed-r7903.py`) rather than by editing
  `79-03-failedset.py`: agent pick (not a ruling).
- The subset script takes the 14-file list from `$SP/79-03-verify-files.txt`, so a file that disappears from the run
  is still compared: agent pick (not a ruling).
- `79-03-failedset.py` prints FAILED_IDS, ERROR_IDS and UNKNOWN_SKIPS before the match line: agent pick (not a
  ruling).

## Self-Check: PASSED

- The commits e484fc88c1 and 56115cdeb7 exist.
- The 3 created files and the 1 modified file are present.
- The porcelain count is 266, and no venv python process is running.
