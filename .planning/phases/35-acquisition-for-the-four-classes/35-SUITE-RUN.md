# Phase 35 — phase-close full suite (three serial shards)

Run by the orchestrator at HEAD `b90f4db89a` (after gap plans 35-06..35-12), following
`.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md`. Each shard ran in the background with a
7200000 ms timeout, one at a time and in the order 2, 1, 3. Every result below is pytest's own
final summary line.

## Preconditions and collection

- Before every run: process count 0; porcelain 265 (`N0`);
  `git diff --quiet -- pyproject.toml src schemas contracts .gitignore` EXIT=0.
- `collect-check`: `whole 5620 shards [1985, 2068, 1567]`, `PROBLEMS 0`. This equals the
  pre-registered figure: Phase 34's 5095, plus 525 `tests/test_demo2_*.py` tests, all in shard 2.
- After shard 2, `git diff --quiet -- src tests` gave EXIT=0, so the mutation-harness test
  restored every module.

## Results

| Shard | Final summary line |
|---|---|
| 1 | `5 failed, 1980 passed in 2687.96s (0:44:47)` |
| 2 | `2 failed, 2065 passed, 1 skipped in 3119.20s (0:51:59)` |
| 3 | `4 failed, 1563 passed in 2733.14s (0:45:33)` |

Totals: 11 failed, 5608 passed, 1 skipped = 5620, equal to the collected count.

## Failed ids, by id

The nine known failures (33-RESEARCH.md § Nine known failures), all present:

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
(Recommended)" (`34-SUITE-RUN.md`):

- `tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist`
- `tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected`

No other id failed.

## Interim shard-1 readings during gap closure

Shard 1 holds no `tests/test_demo2_*.py` file. Before this final run it was run four times as an
interim regression reading under R35-G3, at `fa57181963`, `4698b03e11`, `b36682b273` and
`34eb04b463`. Each run read `5 failed, 1980 passed`, with the same five ids as above.

## Flag for the developer (not settled here)

Shard 2 took 3119 s. The procedure's 3600 s re-sharding threshold was not crossed this time.
