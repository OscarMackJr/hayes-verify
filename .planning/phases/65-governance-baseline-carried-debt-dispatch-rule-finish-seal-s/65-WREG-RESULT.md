# Phase 65 -- DREG-01 baseline classification (plan 65-03, D65-08 step 3)

Every node of the full run at F65 classified by the pre-registered CLASS65 (`65-WREG-CLASSIFY.py.txt`, EV65-K) against BASEF (`64.1-WREG-BASELINE-F.txt`) and EXP65 (`65-WREG-EXPECTED.txt`, EV65-E), both committed before shard 1. Written by `65-03-records.py` from the classifier output and git.

## Classification

Command (run from the repository root, unpiped, output to `65-03-class.txt`):

```
./.venv/Scripts/python.exe -B $PH65/65-WREG-CLASSIFY.py.txt --baseline $PH641/64.1-WREG-BASELINE-F.txt --expected $PH65/65-WREG-EXPECTED.txt --shards $SCRATCH/65-03-shard-{1..6}.txt --shard-kp n=$SCRATCH/65-03-kp-n.txt (once for each n = 1..6) --collected 57,1534,1627,1498,1305,3374
```

Exit: `0`. Output lines: 9416.

```
INFO BASELINE files 302 node-files 302 nodes 9387 lines 9387 runs shard-1=57 shard-2=1534 shard-3=1622 shard-4=1498 shard-5=1305 shard-6=3371
INFO SHARD shard-1 nodes 57 summary "57 passed in 526.29s (0:08:46)"
INFO KP shard-1 READ events 0
INFO COLLECTED shard-1 effective nodes 57 collected 57
INFO SHARD shard-2 nodes 1534 summary "2 failed, 1532 passed in 1234.35s (0:20:34)"
INFO KP shard-2 READ events 0
INFO COLLECTED shard-2 effective nodes 1534 collected 1534
INFO SHARD shard-3 nodes 1627 summary "7 failed, 1620 passed in 3490.48s (0:58:10)"
INFO KP shard-3 READ events 0
INFO COLLECTED shard-3 effective nodes 1627 collected 1627
INFO SHARD shard-4 nodes 1498 summary "1498 passed in 2109.19s (0:35:09)"
INFO KP shard-4 READ events 0
INFO COLLECTED shard-4 effective nodes 1498 collected 1498
INFO SHARD shard-5 nodes 1305 summary "3 failed, 1302 passed in 1532.91s (0:25:32)"
INFO KP shard-5 READ events 0
INFO COLLECTED shard-5 effective nodes 1305 collected 1305
INFO SHARD shard-6 nodes 3374 summary "3 failed, 3370 passed, 1 skipped in 3027.75s (0:50:27)"
INFO KP shard-6 READ events 0
INFO COLLECTED shard-6 effective nodes 3374 collected 3374
COUNTS CARRIED=0 KEEPOLD=0 ACCEPTED=0 NAMED=8 PRIOR=15 ASK_IF_RED=0 BASELINED=9372 NO_BASELINE_PASS=0 NO_BASELINE_RED=0 NO_BASELINE_OTHER=0
```

Classifier finding lines: none

FINDINGS 0

## PRIOR and NAMED

PRIOR (15; the F641 reds pre-registered in EXP65), from the classifier's `CLASS PRIOR` lines:

- `CLASS PRIOR tests/test_demo0_source_classifier.py::test_a_candidate_source_cannot_be_the_authority_that_raises_demo_eligible FAILED ## F641 red, shard-6`
- `CLASS PRIOR tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected FAILED ## F641 red, shard-2`
- `CLASS PRIOR tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value FAILED ## F641 red, shard-2`
- `CLASS PRIOR tests/test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest FAILED ## F641 red, shard-3`
- `CLASS PRIOR tests/test_demo1a_certification_replay.py::test_each_golden_replays_through_the_entry_point_and_reproduces FAILED ## F641 red, shard-6`
- `CLASS PRIOR tests/test_demo1a_certification_replay.py::test_main_exits_non_zero_under_a_shadowed_hayes_verify FAILED ## F641 red, shard-6`
- `CLASS PRIOR tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set FAILED ## F641 red, shard-5`
- `CLASS PRIOR tests/test_demo1a_profile_boundaries.py::test_the_outside_glob_routing_exemptions_are_the_measured_set FAILED ## F641 red, shard-5`
- `CLASS PRIOR tests/test_demo1a_readonly_proof.py::test_no_reflog_identity_enters_the_record FAILED ## F641 red, shard-3`
- `CLASS PRIOR tests/test_demo1a_readonly_proof.py::test_the_layers_hold_together_and_cover_what_they_claim FAILED ## F641 red, shard-3`
- `CLASS PRIOR tests/test_demo1a_readonly_proof.py::test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch FAILED ## F641 red, shard-3`
- `CLASS PRIOR tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build FAILED ## F641 red, shard-5`
- `CLASS PRIOR tests/test_suite_shard_partition.py::test_the_recorded_collected_counts_sum_and_clear_the_ast_floor FAILED ## F641 red, shard-3`
- `CLASS PRIOR tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs FAILED ## F641 red, shard-3`
- `CLASS PRIOR tests/test_v62_closing_packet.py::test_the_committed_packet_passes_every_sweep FAILED ## F641 red, shard-3`

NAMED (8; must be PASSED, else they are FINDINGs), from the classifier's `CLASS NAMED` lines:

- `CLASS NAMED tests/test_ems_v2_output_regen.py::test_admitted_ids_refuses_a_malformed_heading PASSED ## 64-13, after F (35d9030fea)`
- `CLASS NAMED tests/test_ems_v2_output_regen.py::test_apply_refuses_a_halting_record PASSED ## 64-13, after F (35d9030fea)`
- `CLASS NAMED tests/test_ems_v2_output_regen.py::test_main_apply_refuses_a_halting_record_before_regenerating PASSED ## 64-13, after F (35d9030fea)`
- `CLASS NAMED tests/test_ems_v2_output_regen.py::test_the_committed_record_does_not_halt_and_admits_21_ids PASSED ## 64-13, after F (35d9030fea)`
- `CLASS NAMED tests/test_ems_v2_output_regen.py::test_the_halt_reasons_name_stop_not_ruled_and_malformed_headings PASSED ## 64-13, after F (35d9030fea)`
- `CLASS NAMED tests/test_run_service_applicability_pin.py::test_resume_over_miscited_applicability_records_is_blocked_not_bound PASSED ## RESUME guard, planner proposal (64.1-RESEARCH.md M3)`
- `CLASS NAMED tests/test_run_service_applicability_pin.py::test_the_verify_applicability_binding_check_is_load_bearing PASSED ## D64.1-02`
- `CLASS NAMED tests/test_run_service_applicability_pin.py::test_verify_over_miscited_applicability_records_seals_failed_interrupted PASSED ## D64.1-02`

## Causes

None: FINDINGS 0. Kernel-Power events per shard window: shard-1 0, shard-2 0, shard-3 0, shard-4 0, shard-5 0, shard-6 0.

## Question plan

FINDINGS 0: no question
