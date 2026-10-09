# Phase 36 phase-close suite run

Run by the orchestrator on 2026-10-08, as three serial shards per
`.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md`, each launched as a harness background run with
output redirected to the session scratchpad and judged from pytest's own final summary line. One test
process at a time. Tree: `cc36b0c17a` (code identical to `4eaf7123bf`, the end of gap plan 36-19; the
later commit adds the security re-audit document only).

## Pre-flight

- Process count 0; porcelain count 266 (N0); `git diff --quiet -- pyproject.toml src schemas contracts .gitignore`
  exits 0; `.pytest-temp` walked, 0 dangling links.

## Results

| Shard | Files | Final summary line |
|---|---|---|
| 1 | 59 | `5 failed, 1980 passed in 3639.91s (1:00:39)` |
| 2 | 77 | `2 failed, 2065 passed, 1 skipped in 4060.24s (1:07:40)` |
| 3 | 77 | `4 failed, 2539 passed in 4089.32s (1:08:09)` |

Totals: 11 failed, 6584 passed, 1 skipped = 6596. Errors: 0 in each shard.

Against Phase 35's phase-close run (`35-SUITE-RUN.md`: 5/1980/0, 2/2065/1, 4/1563/0): shards 1 and 2
have the same counts; shard 3 has the same four failures and 976 more passed tests, which is the
Phase 36 test set (the seventeen `tests/test_demo3_*.py` files of this phase read `976 passed` alone
at 36-19 Task 6).

## Failed ids, by id

The nine known failures (33-RESEARCH.md § Nine known failures), all present, none new:

- `tests/test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest`
- `tests/test_demo1a_readonly_proof.py::test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch`
- `tests/test_demo1a_readonly_proof.py::test_the_layers_hold_together_and_cover_what_they_claim`
- `tests/test_demo1a_readonly_proof.py::test_no_reflog_identity_enters_the_record`
- `tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries`
- `tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build`
- `tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module`
- `tests/test_demo1a_certification_replay.py::test_each_golden_replays_through_the_entry_point_and_reproduces`
- `tests/test_demo1a_certification_replay.py::test_main_exits_non_zero_under_a_shadowed_hayes_verify`

The two S13 timeouts, covered by the developer's ruling of 2026-10-05, "Record and continue
(Recommended)":

- `tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist`
- `tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected`

No other id failed. No Phase 36 test failed.

## After the run

- After shard 2 (which holds the mutation-harness test), `git diff --quiet -- src tests` exits 0.
- After shard 3, `git diff --quiet -- src tests docs` exits 0 and the porcelain count is 266.

## Notes

- **An earlier shard 1** was run at `ecb91f5a74`, before gap plan 36-19: `5 failed, 1980 passed in
  2302.29s`, the same five ids. It was superseded when the developer ruled R36-E12 and is not part of
  this result.
- **36-11's run (3)** (every `tests/test_demo0_*.py`) was not launched on its own. ORCHESTRATOR
  DEVIATION: this suite run covers every DEMO-0 test file at a later tree that contains 36-11's, and
  stands as that evidence. All `tests/test_demo0_*.py` tests passed except the two S13 timeouts above.
- The DEMO-0 set was also run standalone by the orchestrator at 36-18 (`1119 passed in 3247.43s`, the
  two S13 tests passing in that run).
- Shards 1 and 2 are over the 3600 s re-sharding threshold in this run (3640 s, 4060 s) and shard 3 is
  at 4089 s. Re-sharding is a developer decision, open since Phase 34.
