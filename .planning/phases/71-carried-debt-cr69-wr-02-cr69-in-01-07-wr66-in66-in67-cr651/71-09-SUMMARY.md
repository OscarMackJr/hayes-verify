---
phase: 71-carried-debt-cr69-wr-02-cr69-in-01-07-wr66-in66-in67-cr651
plan: 09
subsystem: shard manifest, disposition record, phase-end gate
tags: [RDEBT-01, RDEBT-02, RDEBT-03, RDEBT-04]
requires: [71-08]
provides: [re-recorded shard counts, verified disposition record]
affects: [Phase 72 governed suite]
key-files:
  modified: [tests/suite_shards.json, .planning/phases/71-carried-debt-cr69-wr-02-cr69-in-01-07-wr66-in66-in67-cr651/71-DEBT-DISPOSITION.md]
decisions: []
status: STOPPED at Task 3 (gate selection 6 red)
metrics:
  completed: 2026-12-04
  tasks: "2 of 3 complete; Task 3 stopped"
  files: 2
---

# Phase 71 Plan 09: Shard counts, disposition verification, phase-end gate Summary

**STOP.** Tasks 1 and 2 are complete and committed. Task 3's gate selection 6 is red. The red node is
`tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record`. It is not the R71-E1
node. Under the plan's STOP rules nothing more was changed. The phase-end gate is **not** green.

## Commits

| Id | Hash | Message | Name-status |
|----|------|---------|-------------|
| C71-SHARDS | f71c35e436 | chore(71-09): re-record shard counts after Phase 71 node additions (shard-3/5/6, unsharded) | `M tests/suite_shards.json` |
| C71-VERIFY | 4af94092d8 | docs(71-09): verify all 47 disposition rows | `M .../71-DEBT-DISPOSITION.md` |

The porcelain count was 266 after each commit (PORC0) and is 267 while this SUMMARY exists.

## Pre-start checks

- The plan's sha256 was `5542ee45...5793`, which matches. HEAD was 53c36148a3, which equals PLAN_BASE. The porcelain count was 266.
- The manifest at dispatch differed from blob `8405ff46` only by the inserted `tests/test_v67_gate_records.py` line
  (shard-6 had 101 files). The pre-registered counts held: unsharded 9556, shard-3 1656 (61 files), shard-5 1305
  (50 files), shard-6 3506.

## Task 1: shard counts (C71-SHARDS)

Each count is a fresh `--collect-only -q -p tests.aa4_suite_netblock` over the shard's manifest file list, run in the
background. The outputs are `SCRATCH/71-09-collect-shard-{3,5,6}.txt`.

| Shard | Old | New | Delta | SUMMARY per-file sum |
|-------|-----|-----|-------|----------------------|
| shard-3 | 1656 | 1663 | +7 | regen +6 (71-08), v61 packet +1 (71-06) = +7 |
| shard-5 | 1305 | 1310 | +5 | profile boundaries +5 (71-07) = +5 |
| shard-6 | 3506 | 3607 | +101 | v67 package +4 (71-01) +11 (71-02), applicability pin +3 (71-01), entry gates 0 (71-01, 71-06 rename), fetch +3 (71-03), v66 gate records +4 and v67 gate records +45 (71-04), ruled reds +30 (71-05), repin +1 (71-06) = +101 |
| unsharded | 9556 | 9669 | +113 | 7 + 5 + 101 |

- Every per-file count in the fresh collection equals its SUMMARY "after" figure: v67p 30, pin 50, fetch 47,
  gate 10, v67 gate 45, red 45, repin 14, entry gates 19, regen 52, v61 packet 42, boundaries 28.
- The diff is exactly four numbers. No path or `seconds` value changed. The file is LF only and stays 16560 B both
  before and after the edit.
- `tests/test_suite_shard_partition.py tests/test_suite_shard_completeness.py`: `15 passed in 17.81s`.

## Task 2: disposition verification (C71-VERIFY)

- Script: `C:\Users\OMack\AppData\Local\Temp\claude\s\221658000099\scratchpad\p71\71-09-disposition.py`. Output:
  `ROWS 47`, `PROBLEMS 0`.
- The first run reported 1 problem, a defect in my own extra WR66-09 check: F8a's test reaches
  `_tracked_module_names` through `_routing_population()`, not by a direct call. I fixed the script to follow calls
  through module-level helpers and re-ran it: `PROBLEMS 0`.
- Negative control (`71-09-disposition-control.py`, mutated scratch copy): `PROBLEMS 4`. That is the three plants
  plus the expected knock-on of CR70-IN-05 naming no test.
- Only the `## Verification` section changed. The bytes before that heading are identical. No table row changed.

## Task 3: phase-end targeted gate (STOPPED)

| # | Selection | Summary line |
|---|-----------|--------------|
| 1 | test_v66_gate_records + test_v67_gate_records (RDEBT-01) | `55 passed in 0.58s` |
| 2 | test_riskmvp_fetch + test_v67_run_package (RDEBT-02/04) | `77 passed in 4.84s` |
| 3 | test_ems_v2_output_regen (whole file) | `52 passed in 208.07s (0:03:28)` |
| 4 | ruled_reds, repin, applicability_pin, entry_gates, demo1a_profile_boundaries (RDEBT-03) | `156 passed in 21.06s` |
| 5 | test_v61_closing_packet + test_ems_v2_decision_reader_purity (RDEBT-04; v61 packet re-run after 71-06's comment fix) | `58 passed in 333.39s (0:05:33)` |
| 6 | lint_line_length_regression, aa4_suite_credential_sweep, demo1b_consumption_record | **`1 failed, 61 passed in 46.39s`** |
| 7 | run_service_command, run_service_entry, run_service_crash_matrix (run read-only after the STOP, for information) | `762 passed in 264.00s (0:04:23)` |

- Dispatch check: `PLANS 13` / `PROBLEMS 0`. `--self-test`: `SELF-TEST 70/70`.
- Ruff on the 13 phase-surface `.py` files: `All checks passed!`. No `--fix` was used.
- Phase surface (`git diff --name-only a83ef42c8b HEAD -- . ':!.planning'`) has 18 paths. Each is on the Phase 71
  seam lines. The seam has 18 paths and every seam path is touched, so there is no non-seam path.

### The red node (STOP)

```
FAILED tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record
AssertionError: {'test_demo1a_profile_boundaries.py': ['(l) line 62: sys.modules beside the run module']}
```

- `tests/test_demo1a_profile_boundaries.py:62` is `THIS_MODULE = sys.modules[__name__]`. It was introduced by 71-07
  in a75b2b31d7 and is absent at a83ef42c8b.
- The consumption sweep's rule (l) (`tests/test_demo1b_consumption_record.py:713-715`, check at :815) refuses
  `sys.modules` in a source that binds the run module or carries its name in a string constant. The boundaries file
  carries `demo1b_run` in 2 places, both at a83ef42c8b and now.
- This is an existing node changing outcome. No plan names it and no ruling covers it. The fix would edit
  `tests/test_demo1a_profile_boundaries.py`, which is outside this plan's `files_modified`. I made no fix.

## Renamed nodes (for Phase 72)

- 71-04 (tests/test_v66_gate_records.py): `test_the_owner_approval_record_is_absent_or_verbatim` -> `test_the_owner_approval_record_is_present_and_verbatim`; `test_the_go_no_go_record_is_absent_or_verbatim` -> `test_the_go_no_go_record_is_present_and_verbatim`.
- 71-06 (tests/test_run_service_entry_gates.py): `test_the_entry_catches_exception_once_and_never_base_exception` -> `test_the_entry_has_five_exception_handlers_and_no_base_or_bare_handler`.

## Agent picks (not rulings)

- The `[param]` checks read the fresh shard collect-only outputs of Task 1, not a separate per-file collection.
- When a cell names no file, a test name is accepted if any of the 11 Phase 71 test files defines it.
- The extra edit checks for WR66-09, CR651-W1, CR651R3-I1, CR70-IN-01 and IN67-05 were my own choice, as was the
  carry/close "no Phase 71 code commit names the id" check and the negative control.
- Selection 7 was run after the STOP, read-only, for information.

## Deviations

- [Rule 1 - script bug] I fixed my own WR66-09 extra check (direct call -> transitive call) before Task 2's commit.
  The record was not affected.
- STOP at Task 3, gate selection 6. See above.

## Self-Check: PASSED (for what was claimed)

- f71c35e436 and 4af94092d8 exist on HEAD's history. `tests/suite_shards.json` and the record were modified as stated.
