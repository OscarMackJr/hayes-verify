---
phase: 41-run-request-contract-pure-lifecycle-core
date: 2026-10-18
frozen_commit: a353365f674849855d1c3046d5e6e955773c50a1
run_order: shard-1,shard-2,shard-3,shard-4,shard-5,shard-6
collected: 7350
passed: 7336
failed: 13
skipped: 1
union_check: PROBLEMS 0
---

# Phase 41 — governed six-shard full suite

Run at the developer's instruction "let's rule on the open warnings and run the full test suite"
(2026-10-18), after the WR41-01..04 rulings were applied, per
`.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md`: preconditions before every run, the collection
check, six serial shards run by the orchestrator in session (one process at a time, Bash background
mode), the union check. The tree was frozen at `a353365f67` from the first collection to the end of
shard 6 (no edit, no commit; porcelain 268 before every launch).

**Not done, by design:** `measure-record` was not run. This was a phase-close result, not a
re-measurement: `SUITE-MEASURE-PHASE-40.json` and `tests/suite_shards.json` are unchanged. The six
Phase 41 test files sit in shard-6 by estimate (D40-12) and ran there.

## Collection check

`collect-check`: `whole 7350 shards [46, 1493, 1151, 1497, 1305, 1858]`, `PROBLEMS 0`.

## Shards (summary lines verbatim, read from the output files)

| Shard | Summary line | Failed ids |
|-------|--------------|------------|
| shard-1 | `46 passed in 1974.59s (0:32:54)` | — |
| shard-2 | `2 failed, 1491 passed in 1834.03s (0:30:34)` | `test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value`, `::test_a_stale_provenance_value_is_detected` |
| shard-3 | `6 failed, 1145 passed in 2094.80s (0:34:54)` | `test_demo0_terminal_determinism.py` ×2 (timeouts), `test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest`, `test_demo1a_readonly_proof.py` ×3 |
| shard-4 | `2 failed, 1495 passed in 1994.44s (0:33:14)` | `test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries`, `test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module` |
| shard-5 | `1 failed, 1304 passed in 1869.15s (0:31:09)` | `test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build` |
| shard-6 | `2 failed, 1855 passed, 1 skipped in 1910.36s (0:31:50)` | `test_demo1a_certification_replay.py` ×2 |

Totals: 7336 passed, 13 failed, 1 skipped = 7350; 11677.37 s (3 h 14 m) of shard time. Slowest
shard 2094.80 s, under the 3600 s ceiling. After shard 4 (which holds the mutation-harness test, which
failed and was not killed) `git diff --quiet -- src` exited 0.

## Union check

`union-check`: `whole 7350 runs [46, 1493, 1151, 1497, 1305, 1858] failed 13`, `PROBLEMS 0`, exit 0 —
the six runs' ids equal the whole-tree collect-only with no id in two runs, the failed set equals the
thirteen `EXPECTED_FAILED_IDS`, no error id, and the one skip is the known Phase 39 id.

Outputs (not committed, per the procedure) are under the session scratchpad
`suite41/pass-1/`.
