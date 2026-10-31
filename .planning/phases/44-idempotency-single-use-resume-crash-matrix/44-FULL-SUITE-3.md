---
phase: 44-idempotency-single-use-resume-crash-matrix
date: 2026-10-31
frozen_commit: be19be222f247e67049af45d95b42b4e952a0d5c
run_order: shard-1,shard-2,shard-3,shard-4,shard-5,shard-6
collected: 8479
passed: 8465
failed: 13
skipped: 1
union_check: PROBLEMS 0
---

# Phase 44 — governed six-shard full suite, third run (after src gap plans 44-23 and 44-24)

This record does not replace `44-FULL-SUITE.md` (first run, `424281070e`) or `44-FULL-SUITE-2.md` (second
run, `a77cb0ded9`). It records the run that R44-106 ("the governed full suite again" after the src fix for
rows 84-85) and R44-110 require, released by the developer's ruling R44-121 ("44-24 is the last plan before
the governed full suite, which runs next after the R44-88 pre-flight"). It came after src gap plans 44-23
and 44-24, their review rounds (`44-REVIEW-GAPCLOSURE-11.md`, `44-REVIEW-GAPCLOSURE-12.md`: 0 Critical,
0 Warning) and rulings R44-106..R44-121, and before gsd-secure-phase. It followed
`.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md`, as follows:
- the R44-88 pre-flight;
- the preconditions before collection and before every shard;
- the collection check;
- six serial shards, one process at a time;
- the union check.

The orchestrator ran it as one background PowerShell chain, which stops on a failed pre-flight or on a
collection check other than `PROBLEMS 0`.

**Pre-flight (R44-88).** At the frozen commit, before any collection:
- `tests/test_run_service_crash_matrix.py::test_every_swept_src_file_matches_its_head_blob` alone gave
  `1 passed in 0.41s`;
- `git diff --quiet -- src` and `git diff --cached --quiet -- src` both exited 0 (`PREFLIGHT pytest=0
  diff=0 cached=0`).

**Freeze.** The tree stayed at `be19be222f` from the pre-flight until after shard 6, with no edit and no
commit. Every precheck, before collection, before each shard and after shard 6, read:
- porcelain 268;
- a clean `git diff --quiet -- pyproject.toml src schemas contracts .gitignore` (`EXIT=0`);
- no conftest;
- no venv python process before a launch;
- no dangling `.pytest-temp` link;
- HEAD `be19be222f`.

The run order above was fixed in the driver before launch. The driver is the second run's driver, with the
file list wrapped in an array from the start, so the one-file shard-1 splat defect recorded in
`44-FULL-SUITE-2.md` could not recur. Shard 1 collected its one file normally.

**Timings and standby.** Shards ran serially from 18:39:38Z to 22:28:21Z on 2026-10-31. The System log holds
two Modern Standby entries (Kernel-Power 506, reason "Idle Timeout") inside that window: one at 18:48:45Z
during shard 1, and one at 21:02:48Z during shard 4. Neither has a matching 507 exit before the run ended.
The shards kept progressing through both: every shard completed with its summary line, and each shard's
duration is within 15% of its second-run duration. The standby therefore bears on timing only. It does not
bear on the outcome, which is fixed by the per-test results and the union check.

The run was not a re-measurement: `measure-record` was not run, and `SUITE-MEASURE-PHASE-40.json` and
`tests/suite_shards.json` are unchanged. The 3600 s shard ceiling is a re-measurement criterion, not a pass
condition here; the longest shard took 2732.42 s.

## Collection check

`collect-check`: `whole 8479 shards [46, 1493, 1151, 1497, 1305, 2987]`, `PROBLEMS 0`.

## Shards (summary lines verbatim, read from the output files)

| Shard | Summary line | Failed ids |
|-------|--------------|------------|
| shard-1 | `46 passed in 2321.15s (0:38:41)` | — |
| shard-2 | `2 failed, 1491 passed in 2082.36s (0:34:42)` | `test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value`, `::test_a_stale_provenance_value_is_detected` |
| shard-3 | `6 failed, 1145 passed in 2297.89s (0:38:17)` | `test_demo0_terminal_determinism.py` x2, `test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest`, `test_demo1a_readonly_proof.py` x3 (reflog) |
| shard-4 | `2 failed, 1495 passed in 2225.69s (0:37:05)` | `test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries`, `test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module` |
| shard-5 | `1 failed, 1304 passed in 2048.75s (0:34:08)` | `test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build` |
| shard-6 | `2 failed, 2984 passed, 1 skipped in 2732.42s (0:45:32)` | `test_demo1a_certification_replay.py::test_each_golden_replays_through_the_entry_point_and_reproduces`, `::test_main_exits_non_zero_under_a_shadowed_hayes_verify` |

Totals: 8465 passed, 13 failed and 1 skipped, which sums to 8479. Shard time came to 13708.26 s
(3 h 48 m 28 s).

The failed ids are exactly the thirteen of `44-FULL-SUITE.md` and `44-FULL-SUITE-2.md`, the same per shard.
The skip is the known Phase 39 id
`test_demo1a_run_entrypoint.py::test_the_byte_unchanged_pin_fires_on_a_revision_where_those_files_differed`
(`ac63778db8` is a root commit for `src/hayes_verify/cli.py`).

Shards 1-5 collected the same counts as the second run. The growth from 8473 to 8479 ids is shard-6's alone
(2981 to 2987): the crash matrix grew by 3 nodes in 44-23 and by 3 in 44-24.

## Union check

`union-check`: `whole 8479 runs [46, 1493, 1151, 1497, 1305, 2987] failed 13`, `PROBLEMS 0`. This means:
- the six runs' ids equal the whole-tree collect-only, and no id appears in two runs;
- the failed set equals the thirteen `EXPECTED_FAILED_IDS`;
- there is no error id;
- the one skip is the known Phase 39 id.

The outputs are not committed, per the procedure. They are under this session's scratchpad
(`c49a8fc8-...`), in `44-full3/pass-1/`. The driver is `44full3.ps1` and the chain log is
`44-full3-driver.log`, both beside it.

## What this run does not settle

- gsd-secure-phase must run again (R44-106, R44-110). It must:
  - re-point the rows that cite the test deleted in 44-23 (SR44-07, UR44-07);
  - add the accepted-risk row R44-120 orders;
  - judge SC5 for rows 84-85 under R44-108 and R44-110.
- Phase 44 has not yet been re-verified (R44-51).
