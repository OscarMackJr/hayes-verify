---
phase: 43-terminal-records-the-run-entry
date: 2026-10-24
frozen_commit: f61267fc2782004022538749e9d692cbcb0a1858
run_order: shard-1,shard-2,shard-3,shard-4,shard-5,shard-6
collected: 7671
passed: 7657
failed: 13
skipped: 1
union_check: PROBLEMS 0
---

# Phase 43 — governed six-shard full suite

Run under the developer's ruling R43-32 "Run full suite first (Recommended)"
(`43-RULINGS-REVIEW.md`, f61267fc27), after verification passed 5/5 (`43-VERIFICATION.md`,
d6c04735ce). Followed `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md`:
- preconditions checked before every run;
- the collection check;
- six serial shards run by the orchestrator, one process at a time, in the background;
- the union check.

The tree stayed frozen at `f61267fc27` from the first collection until shard 6 ended: no edit, no
commit. Every precheck read porcelain 268, a clean `git diff --quiet -- pyproject.toml src schemas
contracts .gitignore`, no conftest, no venv python process, and no dangling `.pytest-temp` link.

**Cut-off and resume.** Claude Code stopped the first launch at 18:09 on 2026-10-23 because the
machine was low on memory. Shard 1 had finished; shard 2 was still running. The partial shard-2
output (1053 B) had no summary line, so it is not a result. It was moved aside as
`cutoff/shard-2.cutoff-1.txt` and not counted. The developer ruled "Resume from shard 2
(Recommended)". After every precheck passed again, shard 2 was relaunched from the start at 19:34,
and shards 2-6 ran to completion. No shard was rerun to explain a result away.

**Timings are inflated.** The System log holds 31 Kernel-Power 506/507 standby enter/exit events
during the run. Shard wall times therefore include time the machine spent in standby, which is why
they exceed Phase 42's. The run was not a re-measurement: `measure-record` was not run, and
`SUITE-MEASURE-PHASE-40.json` and `tests/suite_shards.json` are unchanged. The 3600 s shard ceiling
is a re-measurement criterion, not a pass condition here.

## Collection check

`collect-check`: `whole 7671 shards [46, 1493, 1151, 1497, 1305, 2179]`, `PROBLEMS 0`.

## Shards (summary lines verbatim, read from the output files)

| Shard | Summary line | Failed ids |
|-------|--------------|------------|
| shard-1 | `46 passed in 4823.03s (1:20:23)` | — |
| shard-2 | `2 failed, 1491 passed in 3342.03s (0:55:42)` | `test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value`, `::test_a_stale_provenance_value_is_detected` |
| shard-3 | `6 failed, 1145 passed in 3669.18s (1:01:09)` | `test_demo0_terminal_determinism.py` ×2, `test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest`, `test_demo1a_readonly_proof.py` ×3 (reflog) |
| shard-4 | `2 failed, 1495 passed in 4802.95s (1:20:02)` | `test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries`, `test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module` |
| shard-5 | `1 failed, 1304 passed in 5533.65s (1:32:13)` | `test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build` |
| shard-6 | `2 failed, 2176 passed, 1 skipped in 5260.74s (1:27:40)` | `test_demo1a_certification_replay.py::test_each_golden_replays_through_the_entry_point_and_reproduces`, `::test_main_exits_non_zero_under_a_shadowed_hayes_verify` |

Totals: 7657 passed, 13 failed and 1 skipped, which sums to 7671. Shard time came to 27431.58 s
(7 h 37 m), standby included. Every failed id is also listed in Phase 42's record
(`42-FULL-SUITE.md`). The skip is the known Phase 39 id
`test_demo1a_run_entrypoint.py::test_the_byte_unchanged_pin_fires_on_a_revision_where_those_files_differed`
(the root commit for `src/hayes_verify/cli.py`). The Phase 43 test files sit in shard-6, as estimated
(D40-12), and ran there; the growth to 2179 ids is shard-6's alone.

The precheck after shard 6 passed as well: porcelain 268 and HEAD `f61267fc27`. `git diff --quiet --
src` exited 0.

## Union check

`union-check`: `whole 7671 runs [46, 1493, 1151, 1497, 1305, 2179] failed 13`, `PROBLEMS 0`, exit 0.
The six runs' ids equal the whole-tree collect-only, and no id appears in two runs. The failed set
equals the thirteen `EXPECTED_FAILED_IDS`. There is no error id, and the one skip is the known Phase
39 id.

The outputs are not committed, per the procedure. They are under the running session's scratchpad,
in `43-full/pass-1/`, with the cut-off output in `43-full/cutoff/`.
