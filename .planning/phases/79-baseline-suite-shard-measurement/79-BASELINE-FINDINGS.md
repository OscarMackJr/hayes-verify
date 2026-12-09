# Phase 79 baseline findings -- v7.1 baseline suite (79-03)

Agent-authored by the delegated executor of 79-03. It rules on nothing and proposes no
disposition as decided. Every list below is copied by code from the CHECK79 output
(`79-PREREG-CHECK.py.txt --classify`) and from the counted outputs of 79-02.

## Result

- pass-1: `FINDINGS 4`, `EXIT=1` (CHECK79 `--classify --compare72`).
- pass-1: `COUNTS PRE 11 PRE_TIMEOUT 0 PASS_OK 8 ABSENT_OK 3 KNOWN_SKIP 1 WATCH_OK 1 nodes 9997`.
- Pass 2 did not run (no FROZEN2).

## Fixed values

- FROZEN1 = C79-P = `4d73c2a404876dcf0973127a10f29fe8ac8df0c3`. FROZEN2: none. FL = FROZEN1.
- PLANS_COMMIT = `6020068fe5d184fa38c4355248d7e299ceaa6bd6` (plan phase 79).
- R79-01: "Rebind in memory (Recommended)"; R79-01a: "Stands as ruled (Recommended)";
  R79-02: "Accept, record it (Recommended)" (79-PLANNING-RULINGS.md).
- Digests (sha256):
  - `.planning/phases/79-baseline-suite-shard-measurement/79-PREREG.json` `43fb8e3acfa3a04ac151657526d6cc5b49e15bf9683130a9d48236fd3131f57b`
  - `.planning/phases/79-baseline-suite-shard-measurement/79-PREREG-CHECK.py.txt` `4094a874b83976035fb6a6a5e24cc696ce6ff72b0d05983088e473d62b5bcfa8`
  - `.planning/phases/79-baseline-suite-shard-measurement/79-PLANNING-RULINGS.md` `228c6114257cad9276e1893549e3fcb3bb2fe71cd6d331a4b1ac58a067710a61`
  - `.planning/phases/72-amended-package-second-run-refusal-full-suite/72-WREG-CLASSIFY.py.txt` `834ba5147231f48524dff6d7964633f2b9da3632f77bba6d098e247e0b95ac24`
  - `.planning/phases/72-amended-package-second-run-refusal-full-suite/72-WREG-FINAL.txt` `04d7250391248a92bd7ce3c6b2a540d5130c75323d850ed297eac8a04d2d0d56`
  - `tests/suite_shards.json (at FROZEN1)` `724a88ce3eca84022f84b575cc0ca9158cd25778d23239319dfd50f2ec5a678d`
  - counted output pass-1 shard-1.txt `17dc7f111b3584391047b086bd905c84850fbca7089728e92464d00c0e2906f7`
  - counted output pass-1 shard-2.txt `be153dc94d5b608601a9b0ccc49ff86e37eb1857924b192df843fa489fd4c825`
  - counted output pass-1 shard-3.txt `38c3a6a3db025c0e298880c2a58a61031a0844f9108a3609faf2453a5c2dde69`
  - counted output pass-1 shard-4.txt `13a249b886526cf164d13cce1638f0449a07a1fbfef890405a159bffa0ecee87`
  - counted output pass-1 shard-5.txt `79469cf0ddb8c1a76d4cd94d7043683a9054e42bff7ba59635c136958702aedf`
  - counted output pass-1 shard-6.txt `5e96ba9d640ae646b02b4bd9c3f71c0305e990085e535eac9167207a861a8b12`
  - CHECK79 output `79-03-class-pass-1.txt` `d7a92a58017d88a708868e65f20cf1d0a3873601b83dda82c2ead9c89f9e87f4`

## Every red

| Pass | Node | Shard | Outcome | Class | Pre-registration id |
|------|------|-------|---------|-------|---------------------|
| pass-1 | `tests/test_demo0_source_classifier.py::test_a_candidate_source_cannot_be_the_authority_that_raises_demo_eligible` | shard-6 | FAILED | PRE | R66-C01 |
| pass-1 | `tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected` | shard-2 | FAILED | PRE | R66-C02 |
| pass-1 | `tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value` | shard-2 | FAILED | PRE | R66-C03 |
| pass-1 | `tests/test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest` | shard-3 | FAILED | PRE | R66-C04 |
| pass-1 | `tests/test_demo1a_certification_replay.py::test_each_golden_replays_through_the_entry_point_and_reproduces` | shard-6 | FAILED | PRE | R66-C05 |
| pass-1 | `tests/test_demo1a_certification_replay.py::test_main_exits_non_zero_under_a_shadowed_hayes_verify` | shard-6 | FAILED | PRE | R66-C06 |
| pass-1 | `tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set` | shard-5 | FAILED | FINDING P79.expected_pass | R66-C07 (registered as expected PASSED) |
| pass-1 | `tests/test_demo1a_profile_boundaries.py::test_the_outside_glob_routing_exemptions_are_the_measured_set` | shard-5 | FAILED | FINDING P79.expected_pass | R66-C08 (registered as expected PASSED) |
| pass-1 | `tests/test_demo1a_readonly_proof.py::test_no_reflog_identity_enters_the_record` | shard-3 | FAILED | PRE | R66-C09 |
| pass-1 | `tests/test_demo1a_readonly_proof.py::test_the_layers_hold_together_and_cover_what_they_claim` | shard-3 | FAILED | PRE | R66-C10 |
| pass-1 | `tests/test_demo1a_readonly_proof.py::test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch` | shard-3 | FAILED | PRE | R66-C11 |
| pass-1 | `tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build` | shard-5 | FAILED | PRE | R66-C12 |
| pass-1 | `tests/test_run_service_retained_gates.py::test_stage_two_is_the_only_src_caller_of_the_demo3_build_on_the_retained_path` | shard-6 | FAILED | FINDING P79.red_unregistered | none |
| pass-1 | `tests/test_run_service_retained_gates.py::test_the_retained_path_gate_is_load_bearing` | shard-6 | FAILED | FINDING P79.red_unregistered | none |
| pass-1 | `tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs` | shard-3 | FAILED | PRE | R71-E1 |

Skips: `tests/test_demo1a_run_entrypoint.py::test_the_byte_unchanged_pin_fires_on_a_revision_where_those_files_differed` SKIPPED, class KNOWN_SKIP (79-PREREG.json `known_skips`).

## Store legs (OA-D7810)

- pass-1 shard-1: `PASSED tests/test_demo5_real_render.py::test_the_real_render_matches_the_pinned_sha256`
- pass-1 shard-1: `PASSED tests/test_demo5_real_render.py::test_two_real_renders_are_byte_identical_and_every_check_is_clean`
- pass-1 shard-1: `PASSED tests/test_demo5_real_render.py::test_the_inputs_are_unchanged_by_the_render`

## Baseline findings for the Phase 80 sitting

Listed for the developer. None is ruled on here, and no disposition is proposed as decided.

FINDING tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set R66-C07 expected PASSED, FAILED [P79.expected_pass]
- 72-10 history: `CHANGE tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set 72 PASSED -> 79 FAILED` (pass-1 shard-5).
- KP observation for shard-5's window: none (`read ok events 0`; no KP_EVENTS, no KP_UNREAD).

FINDING tests/test_demo1a_profile_boundaries.py::test_the_outside_glob_routing_exemptions_are_the_measured_set R66-C08 expected PASSED, FAILED [P79.expected_pass]
- 72-10 history: `CHANGE tests/test_demo1a_profile_boundaries.py::test_the_outside_glob_routing_exemptions_are_the_measured_set 72 PASSED -> 79 FAILED` (pass-1 shard-5).
- KP observation for shard-5's window: none (`read ok events 0`; no KP_EVENTS, no KP_UNREAD).

FINDING tests/test_run_service_retained_gates.py::test_stage_two_is_the_only_src_caller_of_the_demo3_build_on_the_retained_path FAILED, red in no list [P79.red_unregistered]
- 72-10 history: `CHANGE tests/test_run_service_retained_gates.py::test_stage_two_is_the_only_src_caller_of_the_demo3_build_on_the_retained_path 72 PASSED -> 79 FAILED` (pass-1 shard-6).
- KP observation for shard-6's window: none (`read ok events 0`; no KP_EVENTS, no KP_UNREAD).

FINDING tests/test_run_service_retained_gates.py::test_the_retained_path_gate_is_load_bearing FAILED, red in no list [P79.red_unregistered]
- 72-10 history: `CHANGE tests/test_run_service_retained_gates.py::test_the_retained_path_gate_is_load_bearing 72 PASSED -> 79 FAILED` (pass-1 shard-6).
- KP observation for shard-6's window: none (`read ok events 0`; no KP_EVENTS, no KP_UNREAD).

Observations without a red: KP_EVENTS none; KP_UNREAD none; STATE_RESTORED none
(79-windows.txt holds no STATE_RESTORED line; every shard window reads `read ok events 0`).

## Comparison with 72-09/72-10

CHECK79 `--compare72` over 72-WREG-FINAL.txt's counted blocks: `INFO CHANGES 292`.

### New nodes (72 ABSENT): 286

```
CHANGE tests/test_demo5_citations.py::test_a_citation_outside_the_run_records_is_refused[backslash] 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_citations.py::test_a_citation_outside_the_run_records_is_refused[dotdot] 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_citations.py::test_a_citation_outside_the_run_records_is_refused[drive] 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_citations.py::test_a_citation_outside_the_run_records_is_refused[empty-path-half] 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_citations.py::test_a_citation_outside_the_run_records_is_refused[leading-slash] 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_citations.py::test_a_citation_outside_the_run_records_is_refused[other-run-id] 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_citations.py::test_a_citation_outside_the_run_records_is_refused[unknown-file] 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_citations.py::test_a_derivation_citation_parses 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_citations.py::test_a_malformed_derivation_citation_is_refused[backtick] 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_citations.py::test_a_malformed_derivation_citation_is_refused[double-star] 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_citations.py::test_a_malformed_derivation_citation_is_refused[empty-name] 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_citations.py::test_a_malformed_derivation_citation_is_refused[hash] 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_citations.py::test_a_malformed_derivation_citation_is_refused[missing-prefix] 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_citations.py::test_a_malformed_derivation_citation_is_refused[upper-case] 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_citations.py::test_a_malformed_pointer_is_refused[empty-key-absent] 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_citations.py::test_a_malformed_pointer_is_refused[leading-zero] 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_citations.py::test_a_malformed_pointer_is_refused[missing-key] 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_citations.py::test_a_malformed_pointer_is_refused[negative] 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_citations.py::test_a_malformed_pointer_is_refused[no-leading-slash] 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_citations.py::test_a_malformed_pointer_is_refused[out-of-range] 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_citations.py::test_a_malformed_pointer_is_refused[spaced] 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_citations.py::test_a_malformed_pointer_is_refused[through-scalar] 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_citations.py::test_a_rendered_claim_is_extracted_back 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_citations.py::test_a_store_citation_is_built_only_from_a_run_id_and_a_known_file 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_citations.py::test_the_claim_form_is_demo0_reports 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_citations.py::test_the_closed_set_rule_is_load_bearing 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_citations.py::test_the_pointer_walk_follows_rfc_6901 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_citations.py::test_unparseable_record_bytes_are_refused 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_disclosure_record.py::test_a_control_with_no_slots_is_refused 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_disclosure_record.py::test_each_disclosure_branch_is_load_bearing 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_disclosure_record.py::test_every_close_marker_tracked_at_the_v67_close_is_still_checked 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_disclosure_record.py::test_the_committed_fixture_derives_the_pre_registered_split 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_disclosure_record.py::test_the_derivation_inputs_are_byte_unchanged_since_v67 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_disclosure_record.py::test_the_derivation_is_load_bearing 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_disclosure_record.py::test_the_disclosure_check_is_load_bearing 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_disclosure_record.py::test_the_disclosure_record_has_no_malformed_control_row 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_disclosure_record.py::test_the_disclosure_record_matches_the_committed_fixture 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_disclosure_record.py::test_the_disclosure_test_reads_only_in_repo_inputs 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_disclosure_record.py::test_the_disclosure_tests_have_no_skip_like_leg 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_disclosure_record.py::test_the_foreign_read_sweep_covers_backslash_and_drive_roots 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_disclosure_record.py::test_the_non_synthetic_outcomes_are_pinned_to_an_in_repo_source 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_disclosure_record.py::test_the_v67_byte_check_is_load_bearing 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_disclosure_record.py::test_the_v67_records_are_byte_unchanged 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_labels.py::test_a_cited_digest_of_the_wrong_shape_is_refused 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_labels.py::test_a_control_citing_no_evidence_is_refused 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_labels.py::test_a_malformed_or_non_matching_record_gives_case_b 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_labels.py::test_a_matching_record_contradicting_the_manifest_is_refused 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_labels.py::test_a_partial_retained_set_labels_only_the_records_it_replaced 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_labels.py::test_a_record_of_another_kind_version_or_id_shape_gives_case_b 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_labels.py::test_a_retained_set_disagreement_is_refused 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_labels.py::test_each_cited_record_has_its_own_origin 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_labels.py::test_each_origin_refusal_fires 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_labels.py::test_no_label_uses_the_word_live 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_labels.py::test_no_synthetic_only_result_is_presented_as_about_the_target 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_labels.py::test_the_accepted_kind_and_version_are_the_committed_records 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_labels.py::test_the_cited_digest_shape_rule_is_load_bearing 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_labels.py::test_the_committed_v67_consumption_record_has_the_label_shape 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_labels.py::test_the_consumption_record_rules_are_load_bearing 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_labels.py::test_the_consumption_well_formedness_rule_is_load_bearing 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_labels.py::test_the_fixture_runs_reproduce_the_pre_registered_shapes 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_labels.py::test_the_measured_shape_fixture_reproduces_the_v67_origin_split 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_labels.py::test_the_per_record_origin_rule_is_load_bearing 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_labels.py::test_the_phase_75_origin_rule_contrast 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_labels.py::test_the_placeholders_agree_with_the_terminal_synthetic_controls_label 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_labels.py::test_the_record_origins_agree_with_the_control_origins 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_labels.py::test_the_run_label_has_three_cases 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_labels.py::test_the_run_label_is_load_bearing 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_labels.py::test_the_run_label_never_reads_fixture_statement 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_purity.py::test_each_demo5_module_closure_matches_its_pin[demo5_citations] 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_purity.py::test_each_demo5_module_closure_matches_its_pin[demo5_labels] 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_purity.py::test_each_demo5_module_closure_matches_its_pin[demo5_read_model] 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_purity.py::test_each_demo5_module_closure_matches_its_pin[demo5_report] 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_purity.py::test_each_demo5_module_closure_matches_its_pin[demo5_semantics] 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_purity.py::test_each_demo5_module_is_pure[demo5_citations] 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_purity.py::test_each_demo5_module_is_pure[demo5_labels] 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_purity.py::test_each_demo5_module_is_pure[demo5_read_model] 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_purity.py::test_each_demo5_module_is_pure[demo5_report] 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_purity.py::test_each_demo5_module_is_pure[demo5_semantics] 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_purity.py::test_the_closure_pin_is_load_bearing 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_purity.py::test_the_demo5_module_set_is_the_expected_one 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_purity.py::test_the_helpers_are_imported_not_copied 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_purity.py::test_the_purity_check_is_load_bearing 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_read_model.py::test_a_cited_digest_of_the_wrong_shape_is_refused_by_the_read_model 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_read_model.py::test_a_control_citing_no_evidence_is_refused_by_the_read_model 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_read_model.py::test_a_malformed_consumption_record_gives_case_b_through_the_read_model 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_read_model.py::test_a_null_control_result_is_refused_by_code 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_read_model.py::test_a_partial_retained_set_builds_with_and_without_the_set 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_read_model.py::test_a_reordered_package_does_not_reorder_the_rows 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_read_model.py::test_a_run_blocked_on_its_fixture_corpus_is_refused_not_bound 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_read_model.py::test_a_schema_failure_is_refused 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_read_model.py::test_an_extra_key_at_every_output_object_path_is_refused 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_read_model.py::test_an_unknown_token_stops_the_read_model 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_read_model.py::test_an_unruled_trailing_code_resolves_through_r043_as_ruled 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_read_model.py::test_each_binding_refusal_fires 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_read_model.py::test_each_condition_code_resolves_to_its_own_ruled_row 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_read_model.py::test_every_output_validates_against_the_results_schema 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_read_model.py::test_every_row_carries_its_evidence_origin 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_read_model.py::test_every_source_value_round_trips_verbatim 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_read_model.py::test_fixture_text_is_carried_verbatim_and_never_decides_the_label 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_read_model.py::test_no_percentage_sits_beside_an_outcome_in_the_results 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_read_model.py::test_no_results_output_spells_the_banned_word 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_read_model.py::test_rows_follow_manifest_control_ids 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_read_model.py::test_the_condition_code_rule_is_load_bearing 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_read_model.py::test_the_fixture_binding_is_load_bearing 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_read_model.py::test_the_fixture_manifest_is_bound_in_every_terminal_state 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_read_model.py::test_the_manifest_order_rule_is_load_bearing 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_read_model.py::test_the_null_control_result_rule_is_load_bearing 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_read_model.py::test_the_placeholder_cross_check_is_load_bearing 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_read_model.py::test_the_placeholders_are_cross_checked_in_every_terminal_state 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_read_model.py::test_the_placeholders_reach_the_results_and_a_disagreement_is_refused 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_read_model.py::test_the_read_model_never_spells_a_label_text 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_read_model.py::test_the_read_model_reads_no_planning_record_and_no_store 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_read_model.py::test_the_read_model_reproduces_the_pre_registered_rows 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_read_model.py::test_the_retained_set_is_optional_and_a_disagreement_is_refused 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_read_model.py::test_the_round_trip_check_is_load_bearing 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_read_model.py::test_the_rows_follow_a_reordered_manifest 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_read_model.py::test_the_run_label_reaches_the_results_in_its_three_cases 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_real_render.py::test_a_clean_result_is_written_once_as_bytes 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_real_render.py::test_a_refusal_or_a_nondeterministic_render_writes_nothing 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_real_render.py::test_each_check_fires_on_its_plant 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_real_render.py::test_the_battery_passes_every_fixture_render 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_real_render.py::test_the_detectors_are_imported_not_copied 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_real_render.py::test_the_driver_output_lines_carry_hashes_and_counts_only 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_real_render.py::test_the_driver_pins_the_real_paths_and_imports_only_the_allowlist 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_real_render.py::test_the_driver_refuses_a_shadowed_package 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_real_render.py::test_the_figure_check_is_load_bearing 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_real_render.py::test_the_inputs_are_unchanged_by_the_render 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_real_render.py::test_the_listing_is_path_sorted_and_read_only 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_real_render.py::test_the_membership_check_is_load_bearing 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_real_render.py::test_the_real_render_matches_the_pinned_sha256 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_real_render.py::test_the_record_cites_the_pinned_render 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_real_render.py::test_the_record_holds_hashes_and_counts_only 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_real_render.py::test_the_reverification_line_check_is_load_bearing 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_real_render.py::test_two_real_renders_are_byte_identical_and_every_check_is_clean 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_report.py::test_a_derivation_outside_the_registry_is_refused 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_report.py::test_a_no_category_control_has_its_own_section 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_report.py::test_a_planted_drift_is_caught 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_report.py::test_a_value_that_could_forge_a_claim_is_refused 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_report.py::test_an_empty_category_says_so 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_report.py::test_an_unfilled_display_placeholder_is_refused 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_report.py::test_every_fixture_render_has_every_section 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_report.py::test_every_printed_value_re_resolves 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_report.py::test_no_number_stands_outside_a_claim 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_report.py::test_no_refusal_or_mismatch_line_carries_the_store_root 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_report.py::test_the_category_sections_follow_the_table_order 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_report.py::test_the_limitation_sentences_are_the_ruled_ones 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_report.py::test_the_limitations_carry_the_four_ruled_statements 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_report.py::test_the_pointers_follow_the_package_order_not_the_manifest_order 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_report.py::test_the_run_header_precedes_the_summary_in_every_state 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_report.py::test_the_summary_counts_are_the_pre_registered_ones 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_report.py::test_the_support_and_applicability_dimensions_are_cited 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_report.py::test_the_value_safety_rule_is_load_bearing 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_report_hygiene.py::test_no_percentage_sits_beside_an_outcome_in_a_render 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_report_hygiene.py::test_no_render_carries_a_path_a_store_root_or_a_token 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_report_hygiene.py::test_no_render_spells_the_banned_word 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_report_hygiene.py::test_the_determinism_check_is_load_bearing 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_report_hygiene.py::test_the_redaction_detector_passes_urls_and_pointers 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_report_hygiene.py::test_the_render_does_not_depend_on_the_hash_seed 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_report_hygiene.py::test_the_report_modules_never_spell_a_label_or_read_planning 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_report_hygiene.py::test_the_report_tests_name_no_v67_run_path 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_report_hygiene.py::test_the_sweep_helpers_are_imported_not_copied 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_report_hygiene.py::test_two_independent_fixture_runs_render_identically 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_report_hygiene.py::test_two_renders_of_the_same_inputs_are_byte_identical 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_report_trace.py::test_a_not_evaluated_control_cites_no_evidence 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_report_trace.py::test_a_retained_digest_mismatch_refuses_the_render 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_report_trace.py::test_each_fetched_record_states_its_reverification 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_report_trace.py::test_every_cited_evidence_record_shows_id_digest_origin_and_source_class 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_report_trace.py::test_every_printed_value_re_resolves_with_the_evidence_rows 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_report_trace.py::test_the_record_origins_printed_are_the_pre_registered_ones 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_report_trace.py::test_the_retained_reverification_is_load_bearing 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_results_schema.py::test_an_extra_key_at_every_instance_object_path_is_refused 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_results_schema.py::test_each_conditional_rule_rejects_its_planted_instance 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_results_schema.py::test_every_object_schema_declares_additional_properties_false 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_results_schema.py::test_no_schema_property_is_score_shaped 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_results_schema.py::test_the_additional_properties_walk_is_load_bearing 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_results_schema.py::test_the_hand_built_instances_validate 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_results_schema.py::test_the_instance_extra_key_check_is_load_bearing 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_results_schema.py::test_the_percent_sweep_fires_on_planted_text 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_results_schema.py::test_the_schema_is_draft_2020_12_and_its_id_avoids_discovery_substrings 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_results_schema.py::test_the_score_property_ban_fires_on_planted_properties 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_semantics_checkpoint.py::test_a_later_answer_revokes_an_earlier_adoption 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_semantics_checkpoint.py::test_a_ruling_covers_only_the_rows_it_was_shown 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_semantics_checkpoint.py::test_a_typed_answer_equal_to_a_label_is_an_amendment 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_semantics_checkpoint.py::test_an_uncarriable_answer_is_refused_at_record_time 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_semantics_checkpoint.py::test_an_unknown_answer_type_and_a_marker_word_are_refused_before_building 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_semantics_checkpoint.py::test_each_record_rule_branch_is_load_bearing[D1-render-equality] 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_semantics_checkpoint.py::test_each_record_rule_branch_is_load_bearing[D1-render-sha] 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_semantics_checkpoint.py::test_each_record_rule_branch_is_load_bearing[D1-version] 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_semantics_checkpoint.py::test_each_record_rule_branch_is_load_bearing[H1-relay] 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_semantics_checkpoint.py::test_each_record_rule_branch_is_load_bearing[H1-unmarked] 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_semantics_checkpoint.py::test_each_record_rule_branch_is_load_bearing[N1-amendment-line] 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_semantics_checkpoint.py::test_each_record_rule_branch_is_load_bearing[Q1-heading] 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_semantics_checkpoint.py::test_each_record_rule_branch_is_load_bearing[V1-unknown-cluster] 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_semantics_checkpoint.py::test_each_record_rule_is_load_bearing[D1] 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_semantics_checkpoint.py::test_each_record_rule_is_load_bearing[G1] 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_semantics_checkpoint.py::test_each_record_rule_is_load_bearing[H1] 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_semantics_checkpoint.py::test_each_record_rule_is_load_bearing[M1] 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_semantics_checkpoint.py::test_each_record_rule_is_load_bearing[N1] 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_semantics_checkpoint.py::test_each_record_rule_is_load_bearing[O1] 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_semantics_checkpoint.py::test_each_record_rule_is_load_bearing[Q1] 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_semantics_checkpoint.py::test_each_record_rule_is_load_bearing[R1] 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_semantics_checkpoint.py::test_each_record_rule_is_load_bearing[S1] 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_semantics_checkpoint.py::test_each_record_rule_is_load_bearing[T1] 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_semantics_checkpoint.py::test_each_record_rule_is_load_bearing[U1] 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_semantics_checkpoint.py::test_each_record_rule_is_load_bearing[V1] 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_semantics_checkpoint.py::test_every_cluster_has_its_own_question_and_none_is_merged 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_semantics_checkpoint.py::test_every_draft_row_is_ruled_in_order_in_the_committed_sittings 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_semantics_checkpoint.py::test_every_draft_row_is_ruled_in_the_committed_sittings 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_semantics_checkpoint.py::test_notes_on_an_adopt_answer_are_not_an_adoption 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_semantics_checkpoint.py::test_the_closure_check_is_load_bearing 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_semantics_checkpoint.py::test_the_committed_semantics_sittings_are_well_formed 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_semantics_checkpoint.py::test_the_committed_sittings_list_matches_head 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_semantics_checkpoint.py::test_the_order_aware_closure_is_load_bearing 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_semantics_checkpoint.py::test_the_questions_and_options_never_spell_the_banned_word 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_semantics_checkpoint.py::test_the_record_free_text_is_whitelisted 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_semantics_checkpoint.py::test_the_record_rules_hold_over_answered_forms[all_adopt] 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_semantics_checkpoint.py::test_the_record_rules_hold_over_answered_forms[all_unruled] 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_semantics_checkpoint.py::test_the_record_rules_hold_over_answered_forms[alternatives] 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_semantics_checkpoint.py::test_the_record_rules_hold_over_answered_forms[notes_on_adopt] 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_semantics_checkpoint.py::test_the_record_rules_hold_over_answered_forms[partial] 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_semantics_checkpoint.py::test_the_record_rules_hold_over_answered_forms[typed_multiline] 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_semantics_checkpoint.py::test_the_two_sitting_confirmation_form_and_its_refusals 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_semantics_checkpoint.py::test_unicode_line_separators_and_c1_controls_are_refused 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_semantics_draft.py::test_each_row_axis_and_emission_follow_its_field 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_semantics_draft.py::test_every_draft_row_is_well_formed 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_semantics_draft.py::test_every_self_named_evaluator_constant_is_vocabulary_or_excluded 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_semantics_draft.py::test_every_vocabulary_value_has_exactly_one_draft_row 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_semantics_draft.py::test_no_draft_cell_breaks_the_markdown_table 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_semantics_draft.py::test_no_draft_row_names_a_value_absent_from_the_code 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_semantics_draft.py::test_the_code_and_schema_outcome_tokens_agree 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_semantics_draft.py::test_the_draft_completeness_check_is_load_bearing 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_semantics_draft.py::test_the_draft_never_spells_the_banned_word 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_semantics_draft.py::test_the_gate4_pairs_equal_the_verdict_map 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_semantics_draft.py::test_the_markdown_check_is_load_bearing 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_semantics_draft.py::test_the_markdown_rendering_equals_the_json 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_semantics_draft.py::test_the_vocabulary_enumeration_is_load_bearing 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_semantics_draft.py::test_the_vocabulary_has_the_pre_registered_sizes 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_semantics_table.py::test_an_unknown_token_is_refused_not_defaulted 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_semantics_table.py::test_every_vocabulary_value_has_exactly_one_category 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_semantics_table.py::test_no_semantics_output_spells_the_banned_word 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_semantics_table.py::test_pass_is_displayed_as_criterion_matched 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_semantics_table.py::test_the_table_equality_is_load_bearing 72 ABSENT -> 79 PASSED
CHANGE tests/test_demo5_semantics_table.py::test_the_table_equals_the_ruled_rows_of_the_committed_sittings 72 ABSENT -> 79 PASSED
CHANGE tests/test_riskmvp_fetch.py::test_a_tree_with_ci_yml_and_validate_yml_retains_the_ci_yml_blob_in_each_slot 72 ABSENT -> 79 PASSED
CHANGE tests/test_riskmvp_fetch.py::test_the_ci_yml_selection_is_load_bearing 72 ABSENT -> 79 PASSED
CHANGE tests/test_riskmvp_fetch.py::test_the_workflow_blob_path_is_the_ruled_ci_yml 72 ABSENT -> 79 PASSED
CHANGE tests/test_v67_gate_records.py::test_bind_gate_date_refuses_a_malformed_date 72 ABSENT -> 79 PASSED
CHANGE tests/test_v67_gate_records.py::test_each_committed_wording_round_is_well_formed 72 ABSENT -> 79 PASSED
CHANGE tests/test_v67_gate_records.py::test_each_rgate_refusal_case_is_reported[RGATE-01:answer_type_wrong] 72 ABSENT -> 79 PASSED
CHANGE tests/test_v67_gate_records.py::test_each_rgate_refusal_case_is_reported[RGATE-02:collides] 72 ABSENT -> 79 PASSED
CHANGE tests/test_v67_gate_records.py::test_each_rgate_refusal_case_is_reported[RGATE-02:slot_not_in_block] 72 ABSENT -> 79 PASSED
CHANGE tests/test_v67_gate_records.py::test_each_rgate_refusal_case_is_reported[RGATE-02:token_unbound] 72 ABSENT -> 79 PASSED
CHANGE tests/test_v67_gate_records.py::test_each_rgate_refusal_case_is_reported[RGATE-02:wording_block_absent] 72 ABSENT -> 79 PASSED
CHANGE tests/test_v67_gate_records.py::test_each_rgate_refusal_case_is_reported[RGATE-03:claude_changed_without_adoption] 72 ABSENT -> 79 PASSED
CHANGE tests/test_v67_gate_records.py::test_each_rgate_refusal_case_is_reported[RGATE-03:claude_not_base_plus_block] 72 ABSENT -> 79 PASSED
CHANGE tests/test_v67_gate_records.py::test_each_rgate_refusal_case_is_reported[RGATE-03:date_not_owner_date] 72 ABSENT -> 79 PASSED
CHANGE tests/test_v67_gate_records.py::test_each_rgate_refusal_case_is_reported[RGATE-03:next_record_absent] 72 ABSENT -> 79 PASSED
CHANGE tests/test_v67_gate_records.py::test_each_rgate_refusal_case_is_reported[RGATE-03:record_after_stop] 72 ABSENT -> 79 PASSED
CHANGE tests/test_v67_gate_records.py::test_each_rgate_refusal_case_is_reported[RGATE-03:run_permitted_wrong] 72 ABSENT -> 79 PASSED
CHANGE tests/test_v67_gate_records.py::test_each_rgate_rule_is_load_bearing[K1] 72 ABSENT -> 79 PASSED
CHANGE tests/test_v67_gate_records.py::test_each_rgate_rule_is_load_bearing[S1] 72 ABSENT -> 79 PASSED
CHANGE tests/test_v67_gate_records.py::test_each_rgate_rule_is_load_bearing[S2] 72 ABSENT -> 79 PASSED
CHANGE tests/test_v67_gate_records.py::test_each_rgate_rule_is_load_bearing[S3] 72 ABSENT -> 79 PASSED
CHANGE tests/test_v67_gate_records.py::test_each_rgate_rule_is_load_bearing[S4] 72 ABSENT -> 79 PASSED
CHANGE tests/test_v67_gate_records.py::test_each_rgate_rule_is_load_bearing[S5] 72 ABSENT -> 79 PASSED
CHANGE tests/test_v67_gate_records.py::test_each_rgate_rule_is_load_bearing[T1] 72 ABSENT -> 79 PASSED
CHANGE tests/test_v67_gate_records.py::test_each_rgate_rule_is_load_bearing[W1] 72 ABSENT -> 79 PASSED
CHANGE tests/test_v67_gate_records.py::test_each_rgate_rule_is_load_bearing[W2] 72 ABSENT -> 79 PASSED
CHANGE tests/test_v67_gate_records.py::test_each_rgate_rule_is_load_bearing[W3] 72 ABSENT -> 79 PASSED
CHANGE tests/test_v67_gate_records.py::test_each_rgate_rule_is_load_bearing[Y1] 72 ABSENT -> 79 PASSED
CHANGE tests/test_v67_gate_records.py::test_every_sitting_branch_is_well_formed_in_memory 72 ABSENT -> 79 PASSED
CHANGE tests/test_v67_gate_records.py::test_no_rgate_option_is_marked_recommended 72 ABSENT -> 79 PASSED
CHANGE tests/test_v67_gate_records.py::test_the_adopted_wording_is_the_proposed_template_bound 72 ABSENT -> 79 PASSED
CHANGE tests/test_v67_gate_records.py::test_the_asked_wording_question_fences_the_bound_text 72 ABSENT -> 79 PASSED
CHANGE tests/test_v67_gate_records.py::test_the_committed_sitting_fails_without_its_owner_record 72 ABSENT -> 79 PASSED
CHANGE tests/test_v67_gate_records.py::test_the_committed_v67_gate_records_hold_one_sitting 72 ABSENT -> 79 PASSED
CHANGE tests/test_v67_gate_records.py::test_the_packet_shows_the_proposed_amendment_verbatim 72 ABSENT -> 79 PASSED
CHANGE tests/test_v67_gate_records.py::test_the_proposed_amendment_collides_with_no_claude_md_pin 72 ABSENT -> 79 PASSED
CHANGE tests/test_v67_gate_records.py::test_the_template_derivation_refuses_a_changed_draft 72 ABSENT -> 79 PASSED
CHANGE tests/test_v67_outcome_record.py::test_the_outcome_check_is_load_bearing 72 ABSENT -> 79 PASSED
CHANGE tests/test_v67_outcome_record.py::test_the_outcome_record_cites_the_committed_consumption_record 72 ABSENT -> 79 PASSED
CHANGE tests/test_v67_outcome_record.py::test_the_sealed_package_matches_the_outcome_record_where_the_store_exists 72 ABSENT -> 79 PASSED
CHANGE tests/test_v67_run_package.py::test_head_claude_md_is_the_base_followed_by_the_adopted_wording 72 ABSENT -> 79 PASSED
CHANGE tests/test_v67_run_package.py::test_the_adopted_suffix_pin_is_load_bearing 72 ABSENT -> 79 PASSED
CHANGE tests/test_v67_run_package.py::test_the_appended_claude_md_pin_is_load_bearing 72 ABSENT -> 79 PASSED
CHANGE tests/test_v67_run_package.py::test_the_appended_claude_md_pin_refuses_every_plant_in_memory 72 ABSENT -> 79 PASSED
```

### Removed nodes (79 ABSENT): 2

```
CHANGE tests/test_v67_run_package.py::test_head_claude_md_is_the_8091_byte_base 72 PASSED -> 79 ABSENT
CHANGE tests/test_v67_run_package.py::test_the_whole_file_claude_md_pin_is_load_bearing 72 PASSED -> 79 ABSENT
```

### Outcome changes: 4

```
CHANGE tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set 72 PASSED -> 79 FAILED
CHANGE tests/test_demo1a_profile_boundaries.py::test_the_outside_glob_routing_exemptions_are_the_measured_set 72 PASSED -> 79 FAILED
CHANGE tests/test_run_service_retained_gates.py::test_stage_two_is_the_only_src_caller_of_the_demo3_build_on_the_retained_path 72 PASSED -> 79 FAILED
CHANGE tests/test_run_service_retained_gates.py::test_the_retained_path_gate_is_load_bearing 72 PASSED -> 79 FAILED
```

### Counted seconds against 72-10

| Shard | 79 pass-1 | 72-10 counted | Ratio 79/72 | 79 summary line |
|-------|-----------|---------------|-------------|-----------------|
| shard-1 | 545.67 | 569.59 | 0.958 | 303 passed in 545.67s (0:09:05) |
| shard-2 | 1037.48 | 1324.08 | 0.784 | 2 failed, 1532 passed in 1037.48s (0:17:17) |
| shard-3 | 3584.91 | 4242.12 | 0.845 | 5 failed, 1662 passed in 3584.91s (0:59:44) |
| shard-4 | 1472.22 | 2327.89 | 0.632 | 1498 passed in 1472.22s (0:24:32) |
| shard-5 | 923.44 | 1662.01 | 0.556 | 3 failed, 1308 passed in 923.44s (0:15:23) |
| shard-6 | 2663.63 | 3347.65 | 0.796 | 5 failed, 3678 passed, 1 skipped in 2663.63s (0:44:23) |

shard-3 against 3600 s (R72-E23): 3584.91 s, 15.09 s under the line.
72-10's counted shard-3 (the re-run) was 4242.12 s, over the line.

Uncounted outputs: none in Phase 79 (every 79-02 output is counted; no re-run).

## Keep-awake disclosure (D79-01)

Restated from 79-RUN-RECORD.md:
- Script `C:/temp/v71-p79/79-keepawake.ps1`, sha256
  `7428e356d3f155af8766a6169facbb9411236d5203ab2d67f2dc9afb1b788b87`.
- It called kernel32 `SetThreadExecutionState` with flag `0x80000003` (ES_CONTINUOUS |
  ES_SYSTEM_REQUIRED) every 50 s. The request is process-scoped. The script contains no
  `powercfg`; no power setting was changed. 64.1-04 is the precedent.
- Background task `bysfplt0k`, started 2026-12-09T11:53:43-05:00, stopped with TaskStop at
  2026-12-09T14:48:26-05:00 (epoch 1796845706), after LASTEND pass-1. Log 210 lines; last
  timestamp 2026-12-09T14:47:58.9004328-05:00, unchanged at epoch 1796845838.

## Scope

No live run, network, fetch or token was used. Every 79-02 launch carried
`-p tests.aa4_suite_netblock` (13 of 13 logged commands).
