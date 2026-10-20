---
phase: 42-run-store-persistent-lifecycle
date: 2026-10-19
frozen_commit: 6aba3568b48b398a16963c9a64430b88b1e72af7
run_order: shard-1,shard-2,shard-3,shard-4,shard-5,shard-6
collected: 7522
passed: 7508
failed: 13
skipped: 1
union_check: PROBLEMS 0
---

# Phase 42 — governed six-shard full suite

Run per the developer's R2 ruling Q5 "Run it after the fixes (Recommended)" (`42-RULINGS-REVIEW-2.md`,
f743bd1fe5), after the R2-R5 rulings were applied (42-04..42-07), per
`.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md`: preconditions before every run, the collection
check, six serial shards run by the orchestrator (one process at a time, Bash background mode), the
union check. The tree was frozen at `6aba3568b4` from the first collection to the end of shard 6 (no
edit, no commit; porcelain 268 before every launch).

The run was paused after shard 1 for a planned reboot (the developer's request, 2026-10-19) and
resumed from shard 2 in a new session after the same preconditions were re-checked: shard-1.txt
ended with its summary line, HEAD equalled the frozen commit, porcelain read 268, no venv pytest
process ran, and `.pytest-temp` held no dangling link. The EMS peer session was not running at
resume, so no hold request was sent; the two `test_demo0_summary` provenance failures are expected
either way.

**Not done, by design:** `measure-record` was not run. This was a phase-close result, not a
re-measurement: `SUITE-MEASURE-PHASE-40.json` and `tests/suite_shards.json` are unchanged. The
Phase 42 test files sit in shard-6 by estimate (D40-12) and ran there.

## Collection check

`collect-check`: `whole 7522 shards [46, 1493, 1151, 1497, 1305, 2030]`, `PROBLEMS 0`.

## Shards (summary lines verbatim, read from the output files)

| Shard | Summary line | Failed ids |
|-------|--------------|------------|
| shard-1 | `46 passed in 2479.30s (0:41:19)` | — |
| shard-2 | `2 failed, 1491 passed in 2929.89s (0:48:49)` | `test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value`, `::test_a_stale_provenance_value_is_detected` |
| shard-3 | `6 failed, 1145 passed in 2182.42s (0:36:22)` | `test_demo0_terminal_determinism.py` ×2 (180 s timeouts), `test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest`, `test_demo1a_readonly_proof.py` ×3 |
| shard-4 | `2 failed, 1495 passed in 1083.30s (0:18:03)` | `test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries`, `test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module` |
| shard-5 | `1 failed, 1304 passed in 976.90s (0:16:16)` | `test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build` |
| shard-6 | `2 failed, 2027 passed, 1 skipped in 1098.28s (0:18:18)` | `test_demo1a_certification_replay.py` ×2 |

Totals: 7508 passed, 13 failed, 1 skipped = 7522; 10750.09 s (2 h 59 m) of shard time. Slowest
shard 2929.89 s (shard-2), under the 3600 s ceiling. After shard 6, `git diff --quiet -- src`
exited 0.

The three `test_demo1a_readonly_proof.py` failures are the known reflog failures. Every reflog under
`.git/logs/refs/` was rewritten at 2026-10-19 03:09:07, the instant of commit 84c050d22f, which
fits a post-commit automatic `git gc` expiring reflog entries. `origin/main` still resolves to its
pinned commit; only its reflog file is empty. That is an observation, not a fix: nothing was edited.

## Union check

`union-check`: `whole 7522 runs [46, 1493, 1151, 1497, 1305, 2030] failed 13`, `PROBLEMS 0`, exit 0.
The six runs' ids equal the whole-tree collect-only with no id in two runs, and the failed set equals
the thirteen `EXPECTED_FAILED_IDS`. There is no error id, and the one skip is the known Phase 39 id.

Outputs (not committed, per the procedure) are under the pausing session's scratchpad
`p42-full/`.
