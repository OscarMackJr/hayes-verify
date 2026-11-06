# Phase 50 -- the kept expected failures (D50-04, HXF-02)

Status: written by an agent (plan 50-07, Task 3). This record rules on nothing. It places each of
the 13 expected failures, all kept by the developer's rulings in `50-CHECKPOINT-XF.md`, beside
its diagnosis entry in `50-XF-DIAGNOSIS.md`, the selection line copied verbatim from the
checkpoint record, and its place in `V61_EXPECTED_FAILED_IDS` (`scripts/suite_shard_tools.py`).
It is checked by `50-XF-KEPT-CHECK.py.txt`.

## Kept ids

| # | Index | Node id | Diagnosis entry | Cluster | Ruling | Constant at HEAD |
|---|---|---|---|---|---|---|
| 1 | 0 | `tests/test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest` | `50-XF-DIAGNOSIS.md:80` | DEMO-1A certification | `50-CHECKPOINT-XF.md:26` Option selected (verbatim): "Keep as expected (Recommended)" | `scripts/suite_shard_tools.py:272-275` |
| 2 | 1 | `tests/test_demo1a_certification_replay.py::test_each_golden_replays_through_the_entry_point_and_reproduces` | `50-XF-DIAGNOSIS.md:96` | DEMO-1A certification | `50-CHECKPOINT-XF.md:26` Option selected (verbatim): "Keep as expected (Recommended)" | `scripts/suite_shard_tools.py:276-279` |
| 3 | 2 | `tests/test_demo1a_certification_replay.py::test_main_exits_non_zero_under_a_shadowed_hayes_verify` | `50-XF-DIAGNOSIS.md:109` | DEMO-1A certification | `50-CHECKPOINT-XF.md:26` Option selected (verbatim): "Keep as expected (Recommended)" | `scripts/suite_shard_tools.py:280-283` |
| 4 | 3 | `tests/test_demo1a_readonly_proof.py::test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch` | `50-XF-DIAGNOSIS.md:122` | reflog | `50-CHECKPOINT-XF.md:42` Option selected (verbatim): "Keep as expected (Recommended)" | `scripts/suite_shard_tools.py:285-288` |
| 5 | 4 | `tests/test_demo1a_readonly_proof.py::test_the_layers_hold_together_and_cover_what_they_claim` | `50-XF-DIAGNOSIS.md:137` | reflog | `50-CHECKPOINT-XF.md:42` Option selected (verbatim): "Keep as expected (Recommended)" | `scripts/suite_shard_tools.py:289-292` |
| 6 | 5 | `tests/test_demo1a_readonly_proof.py::test_no_reflog_identity_enters_the_record` | `50-XF-DIAGNOSIS.md:149` | reflog | `50-CHECKPOINT-XF.md:42` Option selected (verbatim): "Keep as expected (Recommended)" | `scripts/suite_shard_tools.py:293-296` |
| 7 | 6 | `tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build` | `50-XF-DIAGNOSIS.md:161` | reflog | `50-CHECKPOINT-XF.md:42` Option selected (verbatim): "Keep as expected (Recommended)" | `scripts/suite_shard_tools.py:297-300` |
| 8 | 7 | `tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries` | `50-XF-DIAGNOSIS.md:177` | fence-mask | `50-CHECKPOINT-XF.md:58` Option selected (verbatim): "Keep as expected" | `scripts/suite_shard_tools.py:302-305` |
| 9 | 8 | `tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module` | `50-XF-DIAGNOSIS.md:194` | fence-mask | `50-CHECKPOINT-XF.md:58` Option selected (verbatim): "Keep as expected" | `scripts/suite_shard_tools.py:306-309` |
| 10 | 9 | `tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected` | `50-XF-DIAGNOSIS.md:207` | S13 timeouts | `50-CHECKPOINT-XF.md:74` Option selected (verbatim): "Keep as expected" | `scripts/suite_shard_tools.py:311-314` |
| 11 | 10 | `tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist` | `50-XF-DIAGNOSIS.md:221` | S13 timeouts | `50-CHECKPOINT-XF.md:74` Option selected (verbatim): "Keep as expected" | `scripts/suite_shard_tools.py:315-318` |
| 12 | 11 | `tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected` | `50-XF-DIAGNOSIS.md:233` | provenance | `50-CHECKPOINT-XF.md:90` Option selected (verbatim): "Keep as expected (Recommended)" | `scripts/suite_shard_tools.py:320-323` |
| 13 | 12 | `tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value` | `50-XF-DIAGNOSIS.md:253` | provenance | `50-CHECKPOINT-XF.md:90` Option selected (verbatim): "Keep as expected (Recommended)" | `scripts/suite_shard_tools.py:324-327` |

`V61_EXPECTED_FAILED_IDS` equals `EXPECTED_FAILED_IDS` element by element and in order, because
no id was ruled fixed (`50-CHECKPOINT-XF.md:94`: "Not asked: no cluster's fix option was
selected.").

## Agent readings (agent reading, not a ruling)

- **The prior-record re-check (agent reading, not a ruling).** D50-04 names "defaults". The
  prior-record re-check in `scripts/suite_shard_tools.py` (`"the failed ids"`, which compares a
  committed historical record with `sorted(EXPECTED_FAILED_IDS)` and `len(EXPECTED_FAILED_IDS)`;
  `:835-837` at `3007882d36`) re-checks a committed historical record and is not a default, so it
  keeps reading `EXPECTED_FAILED_IDS`. R50-06 was not asked, because all 13 were kept, and its
  option text says "nothing moves". The two tuples are equal, so this reading changes no
  behaviour.
