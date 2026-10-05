# Phase 34 — end-of-phase three-shard suite run

Run by the orchestrator on 2026-10-05 at HEAD `dd683ea6d3` (all eight plans committed), per
`.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md` and 34-VALIDATION.md ("three serial shards green
except the known failures, compared by node id"). Each run was in the background with a 7200000 ms
timeout, one at a time, and every result below is pytest's own final summary line.

## Preconditions and collection

- Before every run: process count 0; `git diff --quiet -- pyproject.toml src schemas contracts .gitignore` EXIT=0; conftest check 0.
- Porcelain: 265 (`N0`) before the collection check and shard 1. The code reviewer wrote the untracked
  `34-REVIEW.md` during shard 1, so shards 2 and 3 started at 266. That file is a planning document
  with no code. Disclosed rather than hidden.
- `collect-check`: `whole 5095 shards [1985, 1543, 1567]`, `PROBLEMS 0`. That is Phase 33's 4995 plus
  the 100 new `tests/test_demo3_*.py` tests, all in shard 2.

## Results

| Shard | Final summary line | Phase 33 at B |
|-------|--------------------|---------------|
| 1 | `5 failed, 1980 passed in 5007.33s (1:23:27)` | 5/1980/0 in 2375.44s |
| 2 | `2 failed, 1540 passed, 1 skipped in 3053.52s (0:50:53)` | 2/1440/1 in 2321.62s |
| 3 | `4 failed, 1563 passed in 2677.55s (0:44:37)` | 2/1565/0 in 2423.84s |

Totals: 11 failed, 5083 passed, 1 skipped = 5095.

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

Two further failures fall outside the nine. They are covered by the developer's ruling of 2026-10-05,
"Record and continue (Recommended)", given at the orchestrator's own AskUserQuestion after 34-08's
DEMO-0 run:

- `tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist` (354.61 s call)
- `tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected` (180.02 s call)

Both are `subprocess.TimeoutExpired` at `_SUMMARY_BUILD_TIMEOUT = 180`. Run alone, the file passes
(346.85 s and 174.80 s). Passed count check: Phase 33's 4985 + 100 new − these 2 = 5083, which equals
the measured total.

`git diff --quiet -- src tests` gave EXIT=0 after shard 2 (the mutation-harness test restored every module).

## Flag for the developer (not settled here)

Shard 1 took 5007 s and shard 2 took 3054 s. Both are well above Phase 33's ~2400 s. Shard 1 passes
the procedure's 3600 s re-sharding threshold (§ Re-sharding rule; D33-06 at 60 minutes), which is a
developer decision. Shard 1's test count did not change, and shard 2 grew by only the 100 demo3
tests, so the extra time is most likely machine load rather than suite size. That is an orchestrator inference and has not been
measured.
