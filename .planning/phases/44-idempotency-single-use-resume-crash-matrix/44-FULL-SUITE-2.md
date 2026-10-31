---
phase: 44-idempotency-single-use-resume-crash-matrix
date: 2026-10-31
frozen_commit: a77cb0ded909a4d178e3ea4c49955878e62b9e85
run_order: shard-1,shard-2,shard-3,shard-4,shard-5,shard-6
collected: 8473
passed: 8459
failed: 13
skipped: 1
union_check: PROBLEMS 0
---

# Phase 44 — governed six-shard full suite, second run (after gap plan 44-22)

This record does not replace `44-FULL-SUITE.md` (the first run, at `424281070e`, under R44-50). It records
the run ordered by R44-78, re-timed by R44-89 and R44-99, and released by R44-105 ("44-22 is last; run it
now (Recommended)"). R44-99 and R44-105 are orchestrator selections under the developer's delegation R44-95,
not developer rulings. The run came after gap plan 44-22 and its review round (`44-REVIEW-GAPCLOSURE-10.md`,
0 Critical, 0 Warning) and before gsd-secure-phase. It followed `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md`:
- the R44-88 pre-flight first;
- the preconditions before every collection and shard run;
- the collection check;
- six serial shards, run by the orchestrator one process at a time in the background;
- the union check.

**Pre-flight (R44-88).** At the frozen commit, before any collection:
`tests/test_run_service_crash_matrix.py::test_every_swept_src_file_matches_its_head_blob` alone gave
`1 passed in 0.44s`; `git diff --quiet -- src` and `git diff --cached --quiet -- src` both exited 0.

**Freeze.** The tree stayed at `a77cb0ded9` from the first collection until shard 6 ended: no edit, no
commit. Every precheck read porcelain 268, a clean `git diff --quiet -- pyproject.toml src schemas
contracts .gitignore` (`EXIT=0`), no conftest, no venv python process before a launch, and no dangling
`.pytest-temp` link. The run order above was written down before the first launch.

**Invalid first collection.** The first collection pass came from a PowerShell driver that, for a
one-file shard, splatted the file name as characters: shard 1's collect-only printed `ERROR: file or
directory not found: t` and `no tests collected`, and `collect-check` printed `PROBLEMS 46`. This is the
same driver defect `44-FULL-SUITE.md` records. It is not a result. The driver was fixed (the file list
wrapped in an array) and the whole collection check was rerun from the start before any shard launched.
No shard ran under the defective driver.

**Timings.** Shards ran serially from 05:46:16Z to 09:19:40Z on 2026-10-31. The System log holds no
Kernel-Power 506/507 standby event between 05:40Z and 09:25Z. The run was not a re-measurement:
`measure-record` was not run, and `SUITE-MEASURE-PHASE-40.json` and `tests/suite_shards.json` are
unchanged. The 3600 s shard ceiling is a re-measurement criterion, not a pass condition here; the
longest shard took 2558.56 s.

## Collection check

`collect-check`: `whole 8473 shards [46, 1493, 1151, 1497, 1305, 2981]`, `PROBLEMS 0`.

## Shards (summary lines verbatim, read from the output files)

| Shard | Summary line | Failed ids |
|-------|--------------|------------|
| shard-1 | `46 passed in 2170.43s (0:36:10)` | — |
| shard-2 | `2 failed, 1491 passed in 1968.52s (0:32:48)` | `test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value`, `::test_a_stale_provenance_value_is_detected` |
| shard-3 | `6 failed, 1145 passed in 2132.93s (0:35:32)` | `test_demo0_terminal_determinism.py` x2, `test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest`, `test_demo1a_readonly_proof.py` x3 (reflog) |
| shard-4 | `2 failed, 1495 passed in 2001.25s (0:33:21)` | `test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries`, `test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module` |
| shard-5 | `1 failed, 1304 passed in 1883.61s (0:31:23)` | `test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build` |
| shard-6 | `2 failed, 2978 passed, 1 skipped in 2558.56s (0:42:38)` | `test_demo1a_certification_replay.py::test_each_golden_replays_through_the_entry_point_and_reproduces`, `::test_main_exits_non_zero_under_a_shadowed_hayes_verify` |

Totals: 8459 passed, 13 failed and 1 skipped, which sums to 8473. Shard time came to 12715.30 s
(3 h 31 m 55 s). The failed ids are exactly the thirteen of `44-FULL-SUITE.md`, the same per shard. The
skip is the known Phase 39 id
`test_demo1a_run_entrypoint.py::test_the_byte_unchanged_pin_fires_on_a_revision_where_those_files_differed`
(`ac63778db8` is a root commit for `src/hayes_verify/cli.py`). Shards 1-5 collected the same counts as the
first run; the growth from 7881 to 8473 ids is shard-6's alone (2389 to 2981), which holds the crash
matrix and the other files gap plans 44-15 to 44-22 grew.

The precheck after shard 6 passed as well: porcelain 268, HEAD `a77cb0ded9`, `EXIT=0`.

## Union check

`union-check`: `whole 8473 runs [46, 1493, 1151, 1497, 1305, 2981] failed 13`, `PROBLEMS 0`. The six
runs' ids equal the whole-tree collect-only, and no id appears in two runs. The failed set equals the
thirteen `EXPECTED_FAILED_IDS`. There is no error id, and the one skip is the known Phase 39 id.

The outputs are not committed, per the procedure. They are under this session's scratchpad
(`c49a8fc8-...`), in `44-full2/pass-1/`, with the driver `44full2.ps1` and per-shard logs
`44-full2-shard-<n>.log` beside it.

## What this run does not settle

- SC5 for rows 84-85 is still not met (R44-56); a developer ruling is needed before re-verification.
- T-44-53c, T-44-55c, T-44-59c and T-44-66 are still unruled.
- gsd-secure-phase (R44-55) has not run yet.
