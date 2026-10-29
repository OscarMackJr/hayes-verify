---
phase: 44-idempotency-single-use-resume-crash-matrix
date: 2026-10-28
frozen_commit: 424281070ecc9297ee9ba9d2bf26f64a354471bb
run_order: shard-1,shard-2,shard-3,shard-4,shard-5,shard-6
collected: 7881
passed: 7867
failed: 13
skipped: 1
union_check: PROBLEMS 0
---

# Phase 44 — governed six-shard full suite

Run under the developer's ruling R44-50 "Run it after any gap plan" (`44-RULINGS-REVIEW.md`,
d89924c98a): once, after gap plan 44-14 was committed (`424281070e`), and before gsd-verifier runs
for Phase 44. Followed `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md`:
- preconditions checked before every run;
- the collection check;
- six serial shards run by the orchestrator, one process at a time, in the background;
- the union check.

The tree stayed frozen at `424281070e` from the first collection until shard 6 ended: no edit, no
commit. Every precheck read porcelain 268, a clean `git diff --quiet -- pyproject.toml src schemas
contracts .gitignore`, no conftest, no venv python process, and no dangling `.pytest-temp` link.

**Invalid first launch.** The first shard-1 launch, at 18:28:22Z, came from a PowerShell driver
whose file list was splatted as characters. pytest reported `ERROR: file or directory not found: t`
and `no tests ran in 0.06s`. That is not a result. Its output was moved aside as
`invalid/shard-1.splat-bug.txt` (and `.xml`) and not counted. The driver was fixed and shard 1 was
launched again from the start at 18:29:25Z.

**Pause and resume.** The developer asked to "stop after shard one, so I can pause and resume work
from home". Shard 1 ended at 19:01:55Z, and the precheck after it was clean. No pause carrier was
written, because a committed or untracked file would have changed HEAD or the porcelain count. The
session that resumed checked HEAD `424281070e`, porcelain 268 and no venv python process. The
developer said to "keep going through shard 6", and shards 2-6 then ran serially from 21:13:44Z to
23:44:01Z. No shard was rerun to explain a result away.

**Timings.** The System log holds one Kernel-Power standby pair in the window: 506 at 19:09:48Z and
507 at 21:11:28Z. Both fall inside the pause, between shard 1's end and shard 2's start, so no shard
wall time includes standby. The run was not a re-measurement: `measure-record` was not run, and
`SUITE-MEASURE-PHASE-40.json` and `tests/suite_shards.json` are unchanged (`git diff --quiet` exit 0).
The 3600 s shard ceiling is a re-measurement criterion, not a pass condition here. The longest shard
took 1957.07 s.

## Collection check

`collect-check`: `whole 7881 shards [46, 1493, 1151, 1497, 1305, 2389]`, `PROBLEMS 0`.

## Shards (summary lines verbatim, read from the output files)

| Shard | Summary line | Failed ids |
|-------|--------------|------------|
| shard-1 | `46 passed in 1949.63s (0:32:29)` | — |
| shard-2 | `2 failed, 1491 passed in 1702.12s (0:28:22)` | `test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value`, `::test_a_stale_provenance_value_is_detected` |
| shard-3 | `6 failed, 1145 passed in 1888.39s (0:31:28)` | `test_demo0_terminal_determinism.py` ×2, `test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest`, `test_demo1a_readonly_proof.py` ×3 (reflog) |
| shard-4 | `2 failed, 1495 passed in 1679.99s (0:27:59)` | `test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries`, `test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module` |
| shard-5 | `1 failed, 1304 passed in 1623.28s (0:27:03)` | `test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build` |
| shard-6 | `2 failed, 2386 passed, 1 skipped in 1957.07s (0:32:37)` | `test_demo1a_certification_replay.py::test_each_golden_replays_through_the_entry_point_and_reproduces`, `::test_main_exits_non_zero_under_a_shadowed_hayes_verify` |

Totals: 7867 passed, 13 failed and 1 skipped, which sums to 7881. Shard time came to 10800.48 s
(3 h 00 m). Every failed id is also listed in Phase 43's record (`43-FULL-SUITE.md`). The skip is the
known Phase 39 id
`test_demo1a_run_entrypoint.py::test_the_byte_unchanged_pin_fires_on_a_revision_where_those_files_differed`
(the root commit for `src/hayes_verify/cli.py`). Shards 1-5 collected the same counts as Phase 43;
the growth from 7671 to 7881 ids is shard-6's alone (2179 to 2389).

The precheck after shard 6 passed as well: porcelain 268 and HEAD `424281070e`. `git diff --quiet --
pyproject.toml src schemas contracts .gitignore` exited 0.

## Union check

`union-check`: `whole 7881 runs [46, 1493, 1151, 1497, 1305, 2389] failed 13`, `PROBLEMS 0`, exit 0.
The six runs' ids equal the whole-tree collect-only, and no id appears in two runs. The failed set
equals the thirteen `EXPECTED_FAILED_IDS`. There is no error id, and the one skip is the known Phase
39 id.

The outputs are not committed, per the procedure. They are under the pausing session's scratchpad
(`8ecafd3a-...`), in `44-full/pass-1/`, with the invalid launch in `44-full/invalid/`.
