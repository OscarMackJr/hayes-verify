# Phase 38 phase-close suite run

Run by the orchestrator on 2026-10-12, as three serial shards per
`.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md`, each launched as a harness background run with
output redirected to the session scratchpad and judged from the run's own final summary line. One
test process at a time. Tree: `5043876838` for all three shards and the DEMO-0 pass. No repository
file was edited between the launch of shard 1 and the end of the DEMO-0 pass.

## Pre-flight

- Process count 0; porcelain count 267 (N0); `git diff --quiet -- pyproject.toml src schemas
  contracts .gitignore` exit 0; no `conftest.py` or `tests/__init__.py`.
- `.pytest-temp` walked: 1466 entries, 0 dangling links.
- Collection check at `1a5b234582` (the code is the same as at `5043876838`, which adds one review
  document): whole tree 6892, shards 2138, 2211 and 2543, `PROBLEMS 0`.

## Results

| Shard | Files | Final summary line |
|---|---|---|
| 1 | 69 | `5 failed, 2133 passed in 5186.14s (1:26:26)` |
| 2 | 86 | `2 failed, 2208 passed, 1 skipped in 4663.40s (1:17:43)` |
| 3 | 77 | `4 failed, 2539 passed in 4710.80s (1:18:30)` |

Totals: 11 failed, 6880 passed, 1 skipped = 6892, equal to the collected count.

Against Phase 37's phase-close run (`37-SUITE-RUN.md`: 5/2133/0, 2/2065/1, 4/2539/0): shards 1 and
3 have the same counts; shard 2 has the same two failures and 143 more passed tests, which is the
Phase 38 test set (nine new test files, all assigned to shard 2).

Phase 38 test files, PASSED lines read from the shard 2 output: `test_demo3_live_reachable_rule`
5, `test_demo3_run_request` 17, `test_demo3_run_request_draft` 10,
`test_demo3_run_request_endpoints` 14, `test_demo3_run_request_gate` 31,
`test_demo3_run_request_hygiene` 15, `test_demo3_run_request_packet` 18,
`test_demo3_run_request_ruling_builder` 26, `test_demo3_run_request_ruling_record` 7. Sum 143.
No `tests/test_demo3_*` id failed.

## The DEMO-0 pass

The final `tests/test_demo0_*.py` pass, standalone, at the same commit `5043876838`, run after
shard 3: `2 failed, 1117 passed in 5651.91s (1:34:11)`. The two failures are the S13 timeouts
listed below. Phase 37's standalone pass read `2 failed, 1117 passed`.

The same 31 files also ran inside the three shards (all 31 are in the manifest): 1117 PASSED
lines and 2 FAILED lines there too.

## Failed ids, by id

Compared by script against the eleven ids listed in `37-SUITE-RUN.md`: the two sets are equal
(nothing failed that is not listed; nothing listed passed).

The nine long-known failures, all present, none new:

- `tests/test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest`
- `tests/test_demo1a_readonly_proof.py::test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch`
- `tests/test_demo1a_readonly_proof.py::test_the_layers_hold_together_and_cover_what_they_claim`
- `tests/test_demo1a_readonly_proof.py::test_no_reflog_identity_enters_the_record`
- `tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries`
- `tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build`
- `tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module`
- `tests/test_demo1a_certification_replay.py::test_each_golden_replays_through_the_entry_point_and_reproduces`
- `tests/test_demo1a_certification_replay.py::test_main_exits_non_zero_under_a_shadowed_hayes_verify`

The two S13 timeouts, covered by the developer's ruling of 2026-10-05:

- `tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist`
- `tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected`

## Shard time

All three shards measured over 3600 seconds (5186, 4663, 4711). Re-sharding is a developer
decision. The developer's GATE-02 answer on the item CARRIED_RESHARD is in
`38-CHECKPOINT-RUN-REQUEST-GATE.md` at ruling commit `d667f67bda`; this file does not restate it.
The `seconds` and `collected` figures in `tests/suite_shards.json` were not updated from this run.

## After the run

- After each shard: process count 0, porcelain count 267,
  `git diff --quiet -- pyproject.toml src schemas contracts .gitignore` exit 0.
- After shard 2 (which holds the mutation-harness test), no tracked file was modified beyond the
  seven pre-existing Wave 2D paths.
- After the DEMO-0 pass: process count 0, porcelain count 267, `git diff --quiet -- src tests docs
  pyproject.toml .gitignore` exit 0, `.pytest-temp` holds 0 dangling links.
- HEAD was `5043876838` before shard 1 and after the DEMO-0 pass.
