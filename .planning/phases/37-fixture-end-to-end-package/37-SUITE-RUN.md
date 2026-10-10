# Phase 37 phase-close suite run

Run by the orchestrator on 2026-10-10, as three serial shards per
`.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md`, each launched as a harness background run with
output redirected to the session scratchpad and judged from the run's own final summary line. One
test process at a time. Tree: `abbba1edb9` for all three shards and the DEMO-0 pass. That commit's
code is the end of gap plan 37-10 (`89aed450cf`) plus one additive test (`14bb7dce1a`); the two
later commits add documents only.

## Pre-flight

- Process count 0; porcelain count 266 (N0); `.pytest-temp` walked, 0 dangling links.
- Collection check (run at `3e5b71bba1`, before the gap plan): whole tree 6736, shards 2125, 2068
  and 2543, `PROBLEMS 0`. It was not repeated after the gap plan, which added 13 tests to two files
  already in shard 1 and changed no shard assignment; the three results below sum to 6749.

## Results

| Shard | Files | Final summary line |
|---|---|---|
| 1 | 69 | `5 failed, 2133 passed in 5005.10s (1:23:25)` |
| 2 | 77 | `2 failed, 2065 passed, 1 skipped in 4443.30s (1:14:03)` |
| 3 | 77 | `4 failed, 2539 passed in 4518.79s (1:15:18)` |

Totals: 11 failed, 6737 passed, 1 skipped = 6749.

Against Phase 36's phase-close run (`36-SUITE-RUN.md`: 5/1980/0, 2/2065/1, 4/2539/0): shards 2 and
3 have the same counts; shard 1 has the same five failures and 153 more passed tests, which is the
Phase 37 test set (ten new `tests/test_demo3_fixture_run_*.py` files, all assigned to shard 1).

The final `tests/test_demo0_*.py` pass, standalone, at the same commit:
`2 failed, 1117 passed in 5322.00s (1:28:41)`.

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
(Recommended)". They failed in shard 3 and in the standalone DEMO-0 pass, and in every DEMO-0 pass
of this phase:

- `tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist`
- `tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected`

No other id failed. No Phase 37 test failed.

## After the run

- After shard 2 (which holds the mutation-harness test), no tracked file was modified beyond the
  seven pre-existing Wave 2D paths.
- After the DEMO-0 pass, `git diff --quiet -- src tests docs` exits 0, the porcelain count is 266
  and `.pytest-temp` holds 0 dangling links.

## Earlier runs in this phase, superseded

- **First round, before the code review.** Shard 1 at `3e5b71bba1`: `5 failed, 2120 passed in
  4859.67s`. Shard 2 at `3e5b71bba1`: `3 failed, 2064 passed, 1 skipped in 4344.65s`; the third
  failure was new and was a Phase 37 regression,
  `tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record`,
  repaired at `5436f413a3` (ledger, "Phase close -- shard 2 exposed a Phase 37 regression").
  Shard 2 again at `5436f413a3`: `2 failed, 2065 passed, 1 skipped in 4415.37s`. Shard 3 at
  `5436f413a3`: `4 failed, 2539 passed in 4440.34s`. DEMO-0 at `5436f413a3`:
  `2 failed, 1117 passed in 5653.21s`.
- **A shard 1 run at `f0bc355a63`** was stopped by the orchestrator after about twenty minutes so
  that the CR37G-W2 test could be added and all shards read at one commit. It has no summary line
  and is not a result. No process, modified file or dangling link was left.
- **DEMO-0 passes during execution**, each `2 failed, 1117 passed`, the same two ids: at
  `a7d70c6687` after the entry module (5087.20 s) and at `bf11aaf815` after the launcher
  (5113.29 s). The 37-04 executor's own run was cut off by the stream watchdog and is not a result.

## Notes

- All three shards are over the 3600 s re-sharding threshold (5005 s, 4443 s, 4519 s). Shard 1
  grew by about 23 minutes from Phase 36 because every Phase 37 test file was assigned to it.
  Re-sharding is a developer decision, open since Phase 34, and is not settled here.
- The manifest's recorded per-shard `collected` values (1985, 1443, 1567) were not edited by any
  plan and are well below what the shards now collect (2138, 2068, 2543). The partition test
  checks a floor, so nothing is red; the figures are stale and belong with the re-sharding
  decision.
- The standalone DEMO-0 pass took between 85 and 94 minutes in this phase. It cannot be waited on
  by an executor (600 s stream watchdog); the orchestrator ran every one.
