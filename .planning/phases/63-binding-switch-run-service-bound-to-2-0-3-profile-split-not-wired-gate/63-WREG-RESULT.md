# Phase 63 -- WREG-01 phase-end result

Written by script by the orchestrator (plan 63-06 Task 3). It rules on nothing.

## Comparison

```
$ ./.venv/Scripts/python.exe -B .planning/phases/62-translation-dispatch-rule-ems-v2-run-records-builder-2-0-3-records-file/62-WREG-COMPARE.py.txt --baseline .planning/phases/62-translation-dispatch-rule-ems-v2-run-records-builder-2-0-3-records-file/62-WREG-BASELINE-RUN.txt --phase-end .planning/phases/63-binding-switch-run-service-bound-to-2-0-3-profile-split-not-wired-gate/63-WREG-PHASE-END-RUN.txt
EXIT A ['0'] -> ['1'] [EXIT]
EXIT B ['0'] -> ['1'] [EXIT]
CHANGED A tests/test_run_service_command.py::test_every_command_outcome_prints_one_json_envelope PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_command.py::test_every_bound_file_check_has_exactly_one_leg PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_command.py::test_the_command_refuses_relative_paths_with_exit_35_and_writes_nothing PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_crash_matrix.py::test_crash_matrix_rows[20-terminal.json-after] PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_crash_matrix.py::test_crash_matrix_rows[21-0007-SEALED.json-before] PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_crash_matrix.py::test_crash_matrix_rows[22-0007-SEALED.json-after] PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_crash_matrix.py::test_every_verify_seal_write_boundary_has_two_rows PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_crash_matrix.py::test_the_verify_completeness_check_fires_when_the_seal_gains_a_publish PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_crash_matrix.py::test_verify_matrix_rows[41-verify-terminal.json-before] PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_crash_matrix.py::test_verify_matrix_rows[42-verify-terminal.json-after] PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_crash_matrix.py::test_verify_matrix_rows[43-verify-0007-SEALED.json-before] PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_crash_matrix.py::test_verify_matrix_rows[44-verify-0007-SEALED.json-after] PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_crash_matrix.py::test_every_seal_write_boundary_has_two_rows PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_crash_matrix.py::test_the_seal_completeness_check_fires_when_the_seal_gains_a_publish[input] PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_crash_matrix.py::test_the_seal_completeness_check_fires_when_the_seal_gains_a_publish[resume_auth] PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_crash_matrix.py::test_the_seal_completeness_check_fires_when_the_seal_gains_a_publish[spent] PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_crash_matrix.py::test_the_seal_completeness_check_fires_when_the_seal_gains_a_publish[race] PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_crash_matrix.py::test_the_seal_completeness_check_fires_when_the_seal_gains_a_publish[finish] PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_crash_matrix.py::test_seal_matrix_rows[61-finish-0007-SEALED.json-before] PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_crash_matrix.py::test_seal_matrix_rows[62-finish-0007-SEALED.json-after] PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_crash_matrix.py::test_the_fresh_failed_completeness_check_fires_when_the_seal_gains_a_publish[assembly_changed] PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_crash_matrix.py::test_the_fresh_failed_completeness_check_fires_when_the_seal_gains_a_publish[assembly_refused] PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_crash_matrix.py::test_the_fresh_failed_completeness_check_fires_when_the_seal_gains_a_publish[bound_changed] PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_crash_matrix.py::test_the_fresh_failed_completeness_check_fires_when_the_seal_gains_a_publish[package_refused] PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_crash_matrix.py::test_the_fresh_failed_completeness_check_fires_when_the_seal_gains_a_publish[raised] PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_crash_matrix.py::test_every_extra_seal_write_boundary_has_two_rows PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_crash_matrix.py::test_the_extra_seal_completeness_check_fires_when_the_seal_gains_a_publish[verify_failed] PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_crash_matrix.py::test_the_extra_seal_completeness_check_fires_when_the_seal_gains_a_publish[resume] PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_crash_matrix.py::test_the_extra_seal_completeness_check_fires_when_the_seal_gains_a_publish[finish_blocked] PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_crash_matrix.py::test_the_extra_seal_completeness_check_fires_when_the_seal_gains_a_publish[finish_failed] PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[83-verify_failed-terminal.json-before] PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[87-resume-RSA-PHASE41-TEST-01.json-before] PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[96-resume-package.json-after] PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[97-resume-terminal.json-before] PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[98-resume-terminal.json-after] PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[99-resume-0007-SEALED.json-before] PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[100-resume-0007-SEALED.json-after] PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_crash_matrix.py::test_every_extra_seal_write_boundary_has_two_rows_with_the_tree_checked PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[83-verify_failed-terminal.json-before] PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[87-resume-RSA-PHASE41-TEST-01.json-before] PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[96-resume-package.json-after] PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[97-resume-terminal.json-before] PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[98-resume-terminal.json-after] PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[99-resume-0007-SEALED.json-before] PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[100-resume-0007-SEALED.json-after] PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[input] PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[resume_auth] PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[spent] PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[race] PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[finish] PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[assembly_changed] PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[assembly_refused] PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[bound_changed] PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[package_refused] PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[raised] PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_crash_matrix.py::test_each_moved_run_opened_seal_site_is_load_bearing[resume] PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_duplicate.py::test_a_duplicate_of_a_sealed_run_returns_the_existing_record PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_entry.py::test_a_clean_run_is_sealed_with_21_evaluated_rows PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_entry.py::test_a_sealed_builder_refusal_leaves_no_package_beside_a_failed_record PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_entry.py::test_a_second_seal_is_refused PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_entry.py::test_the_run_bound_file_check_has_one_load_bearing_leg PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_entry.py::test_the_bound_file_recheck_is_load_bearing PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_entry.py::test_the_document_bindings_check_is_load_bearing PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_entry.py::test_the_pre_run_applicability_check_is_load_bearing PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_entry_sources.py::test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate[drop_every_repository_record] PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_entry_sources.py::test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate[drop_every_platform_record] PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_entry_sources.py::test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate[drop_the_first_record] PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_entry_sources.py::test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate[every_minimum_count_99] PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_ledger.py::test_a_run_publishes_its_ledger_record_before_consumed PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_replay.py::test_a_sealed_run_replays_byte_for_byte PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_replay.py::test_replay_reports_each_planted_difference PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_replay.py::test_the_sealed_replay_bound_file_check_is_load_bearing PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_resume.py::test_a_durable_package_is_verified_by_rebuilding_and_sealed PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_resume.py::test_verify_over_a_missing_fixture_directory_refuses_and_leaves_the_run_open PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_resume.py::test_verify_over_a_wrong_fixture_directory_refuses_and_leaves_the_run_open PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_resume.py::test_verify_over_a_different_corpus_refuses_and_leaves_the_run_open PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_resume.py::test_verify_over_bound_file_drift_refuses_at_34_and_leaves_the_run_open PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_resume.py::test_no_recovery_path_writes_a_second_package_or_rewrites_a_record PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_resume.py::test_a_failure_in_each_existing_run_seal_is_never_recoded_raised[verify_sealed] PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_retained_entry.py::test_a_retained_replay_seals_over_the_materialised_manifest PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_retained_entry.py::test_the_stage_two_swap_is_load_bearing PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_retained_gaps.py::test_the_retained_alias_refusal_is_load_bearing PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_retained_gaps.py::test_the_stage_two_target_recheck_is_load_bearing PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_retained_gaps.py::test_the_rebuild_target_recheck_is_load_bearing PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_retained_gaps.py::test_verify_with_a_set_for_a_fixture_only_run_refuses_and_leaves_the_run_open PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_retained_gaps.py::test_the_rebuild_target_backstop_is_load_bearing PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_retained_gaps_two.py::test_source_names_retained_is_load_bearing PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_retained_recovery.py::test_drift_names_the_retained_set_digest PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_retained_recovery.py::test_a_retained_run_rebuilds_through_the_uncounted_seam PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_retained_recovery.py::test_verify_with_another_retained_set_refuses_and_leaves_the_run_open PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_retained_seal.py::test_an_inner_document_without_the_outer_record_is_refused PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_retained_seal.py::test_the_outer_record_check_is_load_bearing PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_retained_seal.py::test_a_package_whose_retained_binding_differs_is_failed PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_retained_seal.py::test_the_next_invocation_after_an_outer_record_refusal_is_a_failed_duplicate PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_retained_seal.py::test_a_retained_binding_refusal_leaves_no_package_beside_its_record PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_retained_seal.py::test_the_pre_publish_binding_check_is_load_bearing PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_retained_seal.py::test_a_fixture_only_binding_refusal_replays_as_stop_differs PASSED -> FAILED [CHANGED]
CHANGED A tests/test_run_service_retained_seal.py::test_a_fixture_only_seal_is_unchanged PASSED -> FAILED [CHANGED]
CHANGED B tests/test_suite_shard_partition.py::test_the_recorded_collected_counts_sum_and_clear_the_ast_floor PASSED -> FAILED [CHANGED]
CHANGED B tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs PASSED -> FAILED [CHANGED]
CHANGED B tests/test_v62_closing_packet.py::test_the_committed_packet_passes_every_sweep PASSED -> FAILED [CHANGED]
CHANGED C tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist PASSED -> FAILED [CHANGED]
CHANGED C tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected PASSED -> FAILED [CHANGED]
ADDED A tests/test_run_service_applicability_pin.py::test_the_installed_records_equal_the_staged_records_byte_for_byte PASSED [ADDED]
ADDED A tests/test_run_service_applicability_pin.py::test_the_run_service_triple_equals_the_builder_triple PASSED [ADDED]
ADDED A tests/test_run_service_applicability_pin.py::test_the_v1_negative_control_is_the_real_v1_bytes PASSED [ADDED]
ADDED A tests/test_run_service_applicability_pin.py::test_the_installed_records_are_not_the_v1_bytes PASSED [ADDED]
ADDED A tests/test_run_service_applicability_pin.py::test_the_real_v1_bytes_are_refused_by_the_sha_pin PASSED [ADDED]
ADDED A tests/test_run_service_applicability_pin.py::test_a_v1_citing_records_file_is_refused_by_the_citation_check PASSED [ADDED]
ADDED A tests/test_run_service_applicability_pin.py::test_no_src_module_reads_the_v1_negative_control PASSED [ADDED]
ADDED A tests/test_run_service_applicability_pin.py::test_the_v1_negative_control_walk_is_load_bearing PASSED [ADDED]
ADDED A tests/test_run_service_applicability_pin.py::test_the_entry_cites_only_the_applicability_triple PASSED [ADDED]
ADDED A tests/test_run_service_applicability_pin.py::test_the_citation_source_check_is_load_bearing PASSED [ADDED]
ADDED A tests/test_run_service_entry_sources.py::test_the_pin_split_record_states_the_ruled_split PASSED [ADDED]
ADDED A tests/test_run_service_entry_sources.py::test_the_pin_split_record_check_is_load_bearing PASSED [ADDED]
ADDED A tests/test_run_service_entry_sources.py::test_each_pin_is_checked_in_its_own_place PASSED [ADDED]
ADDED A tests/test_run_service_request.py::test_the_approved_profile_is_byte_unchanged PASSED [ADDED]
ADDED A tests/test_ems_v2_decision_reader_purity.py::test_no_other_test_module_names_the_decision_reader PASSED [ADDED]
ADDED A tests/test_ems_v2_decision_reader_purity.py::test_the_test_side_not_wired_walk_is_load_bearing PASSED [ADDED]
ADDED A tests/test_ems_v2_decision_reader_purity.py::test_the_reader_is_outside_every_run_service_import_closure PASSED [ADDED]
ADDED A tests/test_ems_v2_decision_reader_purity.py::test_the_closure_check_is_load_bearing PASSED [ADDED]
FINAL A '1797 passed' -> '98 failed, 1717 passed' [FINAL]
FINAL B '425 passed' -> '3 failed, 422 passed' [FINAL]
FINAL C '3 failed, 1148 passed' -> '5 failed, 1146 passed' [FINAL]
UNCOMPARED N PASSED=54
RUNS A B C
CHANGES 126
```

## Input normalisation (deviation, disclosed)

The comparison script prints through Python's text-mode stdout, so on Windows its output file ends every line in
CRLF (measured: 129 CRLF of 129 LF). The pre-registered classifier (EV63-K) splits on LF only, and its line
patterns end in `$`, so every line carried a trailing CR and fell through to `CLASS.unexplained`. On the raw
file it printed `FINDINGS 244`. No classifier, expected-set or comparison byte was changed. The classification
below is the committed classifier run on the same comparison output with the CR bytes removed (`tr -d '\r'`).
This is an orchestrator choice (agent pick), put to the developer at Task 4.

## Classification

$ ./.venv/Scripts/python.exe -B .planning/phases/63-binding-switch-run-service-bound-to-2-0-3-profile-split-not-wired-gate/63-WREG-CLASSIFY.py.txt --comparison <comparison, CR removed> --expected .planning/phases/63-binding-switch-run-service-bound-to-2-0-3-profile-split-not-wired-gate/63-WREG-EXPECTED.txt --run-n <run N output>

    CLASS DERIVED EXIT A ['0'] -> ['1'] [EXIT]
    FINDING EXIT B ['0'] -> ['1'] [EXIT] [CLASS.exit]
    CLASS CARRIED CHANGED A tests/test_run_service_command.py::test_every_command_outcome_prints_one_json_envelope PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_command.py::test_every_bound_file_check_has_exactly_one_leg PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_command.py::test_the_command_refuses_relative_paths_with_exit_35_and_writes_nothing PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_crash_matrix.py::test_crash_matrix_rows[20-terminal.json-after] PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_crash_matrix.py::test_crash_matrix_rows[21-0007-SEALED.json-before] PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_crash_matrix.py::test_crash_matrix_rows[22-0007-SEALED.json-after] PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_crash_matrix.py::test_every_verify_seal_write_boundary_has_two_rows PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_crash_matrix.py::test_the_verify_completeness_check_fires_when_the_seal_gains_a_publish PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_crash_matrix.py::test_verify_matrix_rows[41-verify-terminal.json-before] PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_crash_matrix.py::test_verify_matrix_rows[42-verify-terminal.json-after] PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_crash_matrix.py::test_verify_matrix_rows[43-verify-0007-SEALED.json-before] PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_crash_matrix.py::test_verify_matrix_rows[44-verify-0007-SEALED.json-after] PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_crash_matrix.py::test_every_seal_write_boundary_has_two_rows PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_crash_matrix.py::test_the_seal_completeness_check_fires_when_the_seal_gains_a_publish[input] PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_crash_matrix.py::test_the_seal_completeness_check_fires_when_the_seal_gains_a_publish[resume_auth] PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_crash_matrix.py::test_the_seal_completeness_check_fires_when_the_seal_gains_a_publish[spent] PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_crash_matrix.py::test_the_seal_completeness_check_fires_when_the_seal_gains_a_publish[race] PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_crash_matrix.py::test_the_seal_completeness_check_fires_when_the_seal_gains_a_publish[finish] PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_crash_matrix.py::test_seal_matrix_rows[61-finish-0007-SEALED.json-before] PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_crash_matrix.py::test_seal_matrix_rows[62-finish-0007-SEALED.json-after] PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_crash_matrix.py::test_the_fresh_failed_completeness_check_fires_when_the_seal_gains_a_publish[assembly_changed] PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_crash_matrix.py::test_the_fresh_failed_completeness_check_fires_when_the_seal_gains_a_publish[assembly_refused] PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_crash_matrix.py::test_the_fresh_failed_completeness_check_fires_when_the_seal_gains_a_publish[bound_changed] PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_crash_matrix.py::test_the_fresh_failed_completeness_check_fires_when_the_seal_gains_a_publish[package_refused] PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_crash_matrix.py::test_the_fresh_failed_completeness_check_fires_when_the_seal_gains_a_publish[raised] PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_crash_matrix.py::test_every_extra_seal_write_boundary_has_two_rows PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_crash_matrix.py::test_the_extra_seal_completeness_check_fires_when_the_seal_gains_a_publish[verify_failed] PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_crash_matrix.py::test_the_extra_seal_completeness_check_fires_when_the_seal_gains_a_publish[resume] PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_crash_matrix.py::test_the_extra_seal_completeness_check_fires_when_the_seal_gains_a_publish[finish_blocked] PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_crash_matrix.py::test_the_extra_seal_completeness_check_fires_when_the_seal_gains_a_publish[finish_failed] PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[83-verify_failed-terminal.json-before] PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[87-resume-RSA-PHASE41-TEST-01.json-before] PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[96-resume-package.json-after] PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[97-resume-terminal.json-before] PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[98-resume-terminal.json-after] PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[99-resume-0007-SEALED.json-before] PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[100-resume-0007-SEALED.json-after] PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_crash_matrix.py::test_every_extra_seal_write_boundary_has_two_rows_with_the_tree_checked PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[83-verify_failed-terminal.json-before] PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[87-resume-RSA-PHASE41-TEST-01.json-before] PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[96-resume-package.json-after] PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[97-resume-terminal.json-before] PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[98-resume-terminal.json-after] PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[99-resume-0007-SEALED.json-before] PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[100-resume-0007-SEALED.json-after] PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[input] PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[resume_auth] PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[spent] PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[race] PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[finish] PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[assembly_changed] PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[assembly_refused] PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[bound_changed] PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[package_refused] PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[raised] PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_crash_matrix.py::test_each_moved_run_opened_seal_site_is_load_bearing[resume] PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_duplicate.py::test_a_duplicate_of_a_sealed_run_returns_the_existing_record PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_entry.py::test_a_clean_run_is_sealed_with_21_evaluated_rows PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_entry.py::test_a_sealed_builder_refusal_leaves_no_package_beside_a_failed_record PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_entry.py::test_a_second_seal_is_refused PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_entry.py::test_the_run_bound_file_check_has_one_load_bearing_leg PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_entry.py::test_the_bound_file_recheck_is_load_bearing PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_entry.py::test_the_document_bindings_check_is_load_bearing PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_entry.py::test_the_pre_run_applicability_check_is_load_bearing PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_entry_sources.py::test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate[drop_every_repository_record] PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_entry_sources.py::test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate[drop_every_platform_record] PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_entry_sources.py::test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate[drop_the_first_record] PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_entry_sources.py::test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate[every_minimum_count_99] PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_ledger.py::test_a_run_publishes_its_ledger_record_before_consumed PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_replay.py::test_a_sealed_run_replays_byte_for_byte PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_replay.py::test_replay_reports_each_planted_difference PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_replay.py::test_the_sealed_replay_bound_file_check_is_load_bearing PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_resume.py::test_a_durable_package_is_verified_by_rebuilding_and_sealed PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_resume.py::test_verify_over_a_missing_fixture_directory_refuses_and_leaves_the_run_open PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_resume.py::test_verify_over_a_wrong_fixture_directory_refuses_and_leaves_the_run_open PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_resume.py::test_verify_over_a_different_corpus_refuses_and_leaves_the_run_open PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_resume.py::test_verify_over_bound_file_drift_refuses_at_34_and_leaves_the_run_open PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_resume.py::test_no_recovery_path_writes_a_second_package_or_rewrites_a_record PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_resume.py::test_a_failure_in_each_existing_run_seal_is_never_recoded_raised[verify_sealed] PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_retained_entry.py::test_a_retained_replay_seals_over_the_materialised_manifest PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_retained_entry.py::test_the_stage_two_swap_is_load_bearing PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_retained_gaps.py::test_the_retained_alias_refusal_is_load_bearing PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_retained_gaps.py::test_the_stage_two_target_recheck_is_load_bearing PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_retained_gaps.py::test_the_rebuild_target_recheck_is_load_bearing PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_retained_gaps.py::test_verify_with_a_set_for_a_fixture_only_run_refuses_and_leaves_the_run_open PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_retained_gaps.py::test_the_rebuild_target_backstop_is_load_bearing PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_retained_gaps_two.py::test_source_names_retained_is_load_bearing PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_retained_recovery.py::test_drift_names_the_retained_set_digest PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_retained_recovery.py::test_a_retained_run_rebuilds_through_the_uncounted_seam PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_retained_recovery.py::test_verify_with_another_retained_set_refuses_and_leaves_the_run_open PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_retained_seal.py::test_an_inner_document_without_the_outer_record_is_refused PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_retained_seal.py::test_the_outer_record_check_is_load_bearing PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_retained_seal.py::test_a_package_whose_retained_binding_differs_is_failed PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_retained_seal.py::test_the_next_invocation_after_an_outer_record_refusal_is_a_failed_duplicate PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_retained_seal.py::test_a_retained_binding_refusal_leaves_no_package_beside_its_record PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_retained_seal.py::test_the_pre_publish_binding_check_is_load_bearing PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_retained_seal.py::test_a_fixture_only_binding_refusal_replays_as_stop_differs PASSED -> FAILED [CHANGED]
    CLASS CARRIED CHANGED A tests/test_run_service_retained_seal.py::test_a_fixture_only_seal_is_unchanged PASSED -> FAILED [CHANGED]
    FINDING CHANGED B tests/test_suite_shard_partition.py::test_the_recorded_collected_counts_sum_and_clear_the_ast_floor PASSED -> FAILED [CHANGED] [CLASS.unexplained]
    CLASS RULED CHANGED B tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs PASSED -> FAILED [CHANGED]
    CLASS PACKET CHANGED B tests/test_v62_closing_packet.py::test_the_committed_packet_passes_every_sweep PASSED -> FAILED [CHANGED]
    FINDING CHANGED C tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist PASSED -> FAILED [CHANGED] [CLASS.unexplained]
    FINDING CHANGED C tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected PASSED -> FAILED [CHANGED] [CLASS.unexplained]
    CLASS NAMED ADDED A tests/test_run_service_applicability_pin.py::test_the_installed_records_equal_the_staged_records_byte_for_byte PASSED [ADDED]
    CLASS NAMED ADDED A tests/test_run_service_applicability_pin.py::test_the_run_service_triple_equals_the_builder_triple PASSED [ADDED]
    CLASS NAMED ADDED A tests/test_run_service_applicability_pin.py::test_the_v1_negative_control_is_the_real_v1_bytes PASSED [ADDED]
    CLASS NAMED ADDED A tests/test_run_service_applicability_pin.py::test_the_installed_records_are_not_the_v1_bytes PASSED [ADDED]
    CLASS NAMED ADDED A tests/test_run_service_applicability_pin.py::test_the_real_v1_bytes_are_refused_by_the_sha_pin PASSED [ADDED]
    CLASS NAMED ADDED A tests/test_run_service_applicability_pin.py::test_a_v1_citing_records_file_is_refused_by_the_citation_check PASSED [ADDED]
    CLASS NAMED ADDED A tests/test_run_service_applicability_pin.py::test_no_src_module_reads_the_v1_negative_control PASSED [ADDED]
    CLASS NAMED ADDED A tests/test_run_service_applicability_pin.py::test_the_v1_negative_control_walk_is_load_bearing PASSED [ADDED]
    CLASS NAMED ADDED A tests/test_run_service_applicability_pin.py::test_the_entry_cites_only_the_applicability_triple PASSED [ADDED]
    CLASS NAMED ADDED A tests/test_run_service_applicability_pin.py::test_the_citation_source_check_is_load_bearing PASSED [ADDED]
    CLASS NAMED ADDED A tests/test_run_service_entry_sources.py::test_the_pin_split_record_states_the_ruled_split PASSED [ADDED]
    CLASS NAMED ADDED A tests/test_run_service_entry_sources.py::test_the_pin_split_record_check_is_load_bearing PASSED [ADDED]
    CLASS NAMED ADDED A tests/test_run_service_entry_sources.py::test_each_pin_is_checked_in_its_own_place PASSED [ADDED]
    CLASS NAMED ADDED A tests/test_run_service_request.py::test_the_approved_profile_is_byte_unchanged PASSED [ADDED]
    CLASS NAMED ADDED A tests/test_ems_v2_decision_reader_purity.py::test_no_other_test_module_names_the_decision_reader PASSED [ADDED]
    CLASS NAMED ADDED A tests/test_ems_v2_decision_reader_purity.py::test_the_test_side_not_wired_walk_is_load_bearing PASSED [ADDED]
    CLASS NAMED ADDED A tests/test_ems_v2_decision_reader_purity.py::test_the_reader_is_outside_every_run_service_import_closure PASSED [ADDED]
    CLASS NAMED ADDED A tests/test_ems_v2_decision_reader_purity.py::test_the_closure_check_is_load_bearing PASSED [ADDED]
    CLASS DERIVED FINAL A '1797 passed' -> '98 failed, 1717 passed' [FINAL]
    FINDING FINAL B '425 passed' -> '3 failed, 422 passed' [FINAL] [CLASS.final]
    FINDING FINAL C '3 failed, 1148 passed' -> '5 failed, 1146 passed' [FINAL] [CLASS.final]
    CLASS INFO UNCOMPARED N PASSED=54
    CLASS INFO RUNS A B C
    CLASS INFO CHANGES 126
FINDINGS 6

- CARRIED: 98
- DERIVED: 2
- FINDING: 6
- INFO: 3
- NAMED: 18
- PACKET: 1
- RULED: 1

## Run N

- PYTEST_EXIT=0
- final: 54 passed in 6.07s

## WREG-01 git-level

```
wreg_pinned_head_exit 0
wreg_pinned_worktree_exit 0
r63_02_untouched_exit 0
```

Run A lines for tests/test_run_service_pins.py (from the committed record):

```
PASSED tests/test_run_service_pins.py::test_the_pinned_set_is_enumerated_by_glob_and_is_not_vacuous
PASSED tests/test_run_service_pins.py::test_every_pinned_file_has_its_blob_at_the_v6_opening_commit
PASSED tests/test_run_service_pins.py::test_the_glob_set_equals_the_set_at_the_v6_opening_commit
PASSED tests/test_run_service_pins.py::test_a_planted_drift_is_reported
PASSED tests/test_run_service_pins.py::test_the_opening_commit_is_an_ancestor_of_head
PASSED tests/test_run_service_pins.py::test_the_crlf_allowlist_is_load_bearing
PASSED tests/test_run_service_pins.py::test_the_crlf_allowlist_is_the_seven_measured_paths
PASSED tests/test_run_service_pins.py::test_every_pinned_file_has_its_opening_blob_at_head
PASSED tests/test_run_service_pins.py::test_the_pin_file_holds_no_literal_blob_list_and_spawns_no_process
```

## R63-02, D63-01 and SC4 untouched

`git diff --quiet f46c390cc9ff84dcc0f3632525f55a8a33dd0f8c HEAD -- docs/run_service/TERMINAL_RECORD_GOLDEN.json docs/demo3/FIXTURE_RUN_PACKAGE.json .planning/phases/23-supported-control-profile-its-approval-gate/23-CHECKPOINT-PROFILE-REVIEW.md src/hayes_verify/run_service_chain.py schemas tests/test_run_service_crash_matrix.py tests/test_run_service_entry_gates.py` -- see `r63_02_untouched_exit` above.

## Dispatch check

```
$ 63-DISPATCH-CHECK.py.txt --end HEAD
PLANS 14
PROBLEMS 0
$ 63-DISPATCH-CHECK.py.txt --end HEAD --self-test (tail)
control-A OK sha256 e3fe58a6c18a242da390521da7ae3da1278b5cb9006833ea97b97273740134c7 indexes [43, 44]
control-B OK ems_v2 rows at base 7
census-control OK
control-R63 OK
COVERAGE OK sub-rules=73 mutated=72 unreachable=1
SELF-TEST 93/93
$ git diff --name-status f46c390cc9ff84dcc0f3632525f55a8a33dd0f8c HEAD -- . ':(exclude).planning/'
A	docs/ems_v2/ems_v2_pin_split_record.md
A	docs/ems_v2/ems_v2_run_records_2_0_3.json
A	docs/ems_v2/ems_v2_run_records_v1_negative_control.json
M	docs/run_service/PINNED_APPLICABILITY_RECORDS.json
A	src/hayes_verify/ems_v2_run_records.py
M	src/hayes_verify/run_service_entry.py
M	src/hayes_verify/run_service_request.py
M	tests/suite_shards.json
M	tests/test_ems_v2_decision_reader_purity.py
A	tests/test_ems_v2_run_records.py
A	tests/test_ems_v2_run_records_purity.py
M	tests/test_run_service_applicability_pin.py
M	tests/test_run_service_command.py
M	tests/test_run_service_entry_sources.py
M	tests/test_run_service_request.py
```

## Kernel-Power 506/507 per run window

- A (2026-11-23T23:46:23Z .. 2026-11-23T23:55:51Z): 2026-11-23T23:47:49Z Id=506
- B (2026-11-23T23:56:01Z .. 2026-11-24T00:05:09Z): 2026-11-23T23:56:54Z Id=507
- C (2026-11-24T00:05:17Z .. 2026-11-24T00:46:07Z): 2026-11-24T00:12:02Z Id=506 | 2026-11-24T00:20:11Z Id=507 | 2026-11-24T00:20:11Z Id=506 | 2026-11-24T00:20:28Z Id=507 | 2026-11-24T00:45:51Z Id=506
- N (2026-11-24T00:46:28Z .. 2026-11-24T00:46:35Z): none

## Findings for the developer

FINDING 1: EXIT B ['0'] -> ['1'] [EXIT] [CLASS.exit] -- pending the developer
FINDING 2: CHANGED B tests/test_suite_shard_partition.py::test_the_recorded_collected_counts_sum_and_clear_the_ast_floor PASSED -> FAILED [CHANGED] [CLASS.unexplained] -- pending the developer
FINDING 3: CHANGED C tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist PASSED -> FAILED [CHANGED] [CLASS.unexplained] -- pending the developer
FINDING 4: CHANGED C tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected PASSED -> FAILED [CHANGED] [CLASS.unexplained] -- pending the developer
FINDING 5: FINAL B '425 passed' -> '3 failed, 422 passed' [FINAL] [CLASS.final] -- pending the developer
FINDING 6: FINAL C '3 failed, 1148 passed' -> '5 failed, 1146 passed' [FINAL] [CLASS.final] -- pending the developer
