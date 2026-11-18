# Phase 54: the Nyquist row map over 48..51-VALIDATION.md (D54-01, R54-01..R54-07, KNYQ-01)

Written by code (`54-NYQUIST-CHECK.py.txt --map`), not by hand. It rules on nothing. Every row is read from each file's bytes at --base 16d6df9c5de7176231a848b639c36ba9ccc0facc; the evidence is read at EV 6b36fa17b013a58d628a44b2d293c8b5c1183b12, the commit that added `54-RUN-NODES.txt`. The three transcripts are: `54-RUN-NODES.txt` run_commit e1769b91c73243205c6e3a1973c652504f0a0deb; `54-GATE48-RUN.txt` run_commit e1769b91c73243205c6e3a1973c652504f0a0deb; `54-RECORD-RUNS.txt` run_commit e1769b91c73243205c6e3a1973c652504f0a0deb. A row maps only when each of its test refs has a single def at column 0 at EV, at least one PASSED node and no FAILED or ERROR node, and each of its record, git or gate legs holds. A class X row is a residual whatever the evidence. Rows 49; mapped 42; gaps 7. Reproduce with a fixed end: `./.venv/Scripts/python.exe .planning/phases/54-nyquist-validation-of-phases-48-51/54-NYQUIST-CHECK.py.txt --base 16d6df9c5de7176231a848b639c36ba9ccc0facc --end <the commit that adds this file>`.

## Rows

### 48-VALIDATION.md (8 rows, 2 gaps)

- 48:46 X -- 48-01-T1 -- src change matches the rehearsed AST figures (14 sites, handler 3, 8 exits, placement rule []); only the F1-F5/F9 nodes go red -- refs: tests/test_run_service_crash_matrix.py::test_every_seal_call_site_is_pinned_and_named; tests/test_run_service_entry_gates.py::test_the_entry_catches_exception_once_and_never_base_exception; tests/test_run_service_entry.py::test_the_exit_code_table_is_the_ruled_one; tests/test_run_service_entry_gates.py::test_no_coded_seal_sits_in_a_try_body_that_catches_exception; tests/test_run_service_entry_gates.py::test_the_coded_seal_placement_rule_is_load_bearing -- GAP: red-set: the row's exclusivity claim "only the F1-F5/F9 nodes go red" was observed once against the pre-fix 48-01 src and no test at HEAD can re-observe it; its "handler 3" reads 4 at HEAD (R48-09, R48-10); the rest of the row is settled by test_every_seal_call_site_is_pinned_and_named, test_the_entry_catches_exception_once_and_never_base_exception, test_the_exit_code_table_is_the_ruled_one, test_no_coded_seal_sits_in_a_try_body_that_catches_exception and test_the_coded_seal_placement_rule_is_load_bearing (R54-02)
- 48:47 N -- 48-01-T2 -- refs: tests/test_run_service_retained_seal.py::test_a_retained_binding_refusal_leaves_no_package_beside_its_record; tests/test_run_service_retained_seal.py::test_the_pre_publish_binding_check_is_load_bearing; tests/test_run_service_retained_seal.py::test_a_fixture_only_package_whose_corpus_differs_is_failed_before_publish; tests/test_run_service_retained_seal.py::test_a_fixture_only_binding_refusal_replays_as_stop_differs; tests/test_run_service_entry.py::test_a_failure_in_each_coded_seal_is_never_recoded_raised; tests/test_run_service_entry_gates.py::test_no_coded_seal_sits_in_a_try_body_that_catches_exception; tests/test_run_service_entry_gates.py::test_the_coded_seal_placement_rule_is_load_bearing; tests/test_run_service_command.py::test_a_failure_escaping_run_prints_one_envelope; tests/test_run_service_command.py::test_the_command_guard_is_load_bearing -- MAPS
- 48:48 N -- 48-01-T3 -- refs: tests/test_run_service_resume.py::test_a_failure_in_each_existing_run_seal_is_never_recoded_raised; tests/test_run_service_single_use.py::test_a_stale_consumed_set_journals_a_spent_authorization; tests/test_run_service_single_use.py::test_the_ledger_union_is_load_bearing; tests/test_run_service_single_use.py::test_a_ledger_refusal_in_run_answers_33_and_writes_nothing; tests/test_run_service_crash_matrix.py::test_every_seal_call_site_is_pinned_and_named; tests/test_run_service_crash_matrix.py::test_each_moved_run_opened_seal_site_is_load_bearing; tests/test_run_service_crash_matrix.py::test_a_fault_after_the_package_publish_never_seals_raised; tests/test_run_service_pins.py::test_every_pinned_file_has_its_blob_at_the_v6_opening_commit -- MAPS
- 48:49 X -- 48-02-T1 -- VERIFY pre-check added with existing codes only; site/handler/exit figures unchanged; only F6-F8 go red -- refs: tests/test_run_service_entry_gates.py::test_the_entry_catches_exception_once_and_never_base_exception; tests/test_run_service_ledger.py::test_the_shared_tail_keeps_one_exception_handler; tests/test_run_service_resume.py::test_an_uncoded_error_in_the_verify_input_check_falls_through_and_seals_failed; tests/test_run_service_crash_matrix.py::test_every_seal_call_site_is_pinned_and_named; tests/test_run_service_entry.py::test_the_exit_code_table_is_the_ruled_one; tests/test_run_service_resume.py::test_the_verify_input_binding_check_is_load_bearing -- GAP: red-set: the row's exclusivity claim "only F6-F8 go red" was observed once against the pre-fix 48-02 src and no test at HEAD can re-observe it; the rest of the row is settled by test_the_verify_input_binding_check_is_load_bearing, test_an_uncoded_error_in_the_verify_input_check_falls_through_and_seals_failed, test_the_shared_tail_keeps_one_exception_handler, test_every_seal_call_site_is_pinned_and_named, test_the_entry_catches_exception_once_and_never_base_exception and test_the_exit_code_table_is_the_ruled_one (R54-02)
- 48:50 N -- 48-02-T2 -- refs: tests/test_run_service_resume.py::test_verify_over_a_missing_fixture_directory_refuses_and_leaves_the_run_open; tests/test_run_service_resume.py::test_verify_over_a_wrong_fixture_directory_refuses_and_leaves_the_run_open; tests/test_run_service_resume.py::test_verify_over_a_different_corpus_refuses_and_leaves_the_run_open; tests/test_run_service_resume.py::test_verify_over_bound_file_drift_refuses_at_34_and_leaves_the_run_open; tests/test_run_service_resume.py::test_verify_over_a_bound_rebuild_that_differs_still_seals_failed; tests/test_run_service_resume.py::test_verify_over_unbound_applicability_records_still_seals_failed; tests/test_run_service_resume.py::test_the_verify_input_binding_check_is_load_bearing; tests/test_run_service_resume.py::test_a_durable_package_that_differs_seals_failed_and_unbound_inputs_refuse; tests/test_run_service_retained_recovery.py::test_verify_with_another_retained_set_refuses_and_leaves_the_run_open -- MAPS
- 48:51 N -- 48-02-T3 -- refs: tests/test_run_service_entry_gates.py::test_the_module_docstring_names_every_file_the_entry_reads; tests/test_run_service_entry_gates.py::test_the_read_list_gate_is_load_bearing -- MAPS
- 48:52 G -- 48-03-T1 -- refs: gate -- MAPS
- 48:53 R -- 48-03-T2 -- refs: 48-PIN-DELTA-CHECK.py.txt no-arg; 48-PIN-DELTA-CHECK.py.txt --self-test -- MAPS

### 49-VALIDATION.md (16 rows, 3 gaps)

- 49:48 S -- 49-01-T1 -- refs: tests/test_run_service_request.py::test_a_dot_git_target_is_refused_by_every_target_surface; tests/test_run_service_identity.py::test_fixture_run_ids_do_not_move_under_the_target_rule -- MAPS
- 49:49 N -- 49-01-T2 -- refs: tests/test_run_service_authorization.py::test_a_dot_git_scope_target_is_malformed; tests/test_run_service_authorization.py::test_a_case_variant_target_fails_the_authorization_scope_match; tests/test_run_service_request.py::test_a_case_variant_target_gets_its_own_identity; tests/test_run_service_request.py::test_the_dot_git_rule_is_load_bearing -- MAPS
- 49:50 N -- 49-01-T3 -- refs: tests/test_run_service_lifecycle.py::test_is_legal_is_false_for_non_str_states; tests/test_run_service_lifecycle.py::test_the_is_legal_type_guard_is_load_bearing; tests/test_run_service_retained_gates.py::test_a_dot_git_target_is_refused_by_all_three_schema_patterns; tests/test_run_service_retained_gates.py::test_every_schema_required_list_is_sorted -- MAPS
- 49:51 X -- 49-02-T1 -- line pins 167/200/317 unmoved; red set = F1's three -- refs: tests/test_run_service_store_gates.py::test_the_49_02_commit_kept_the_three_cited_store_lines; tests/test_run_service_store_gates.py::test_the_cited_store_line_check_is_load_bearing; tests/test_run_service_store_sealed.py::test_the_package_into_terminal_refusal_is_load_bearing -- GAP: red-set: the row's exclusivity claim "red set = F1's three" was observed once against the pre-fix 49-02 src and no test at HEAD can re-observe it; the line-pin leg is settled by the new 54-02 tests test_the_49_02_commit_kept_the_three_cited_store_lines and test_the_cited_store_line_check_is_load_bearing, and the F1 behaviour by test_the_package_into_terminal_refusal_is_load_bearing (R54-02, R54-05)
- 49:52 N -- 49-02-T2 -- refs: tests/test_run_service_store_sealed.py::test_a_package_cannot_be_published_into_a_run_with_a_terminal_record; tests/test_run_service_store_sealed.py::test_the_package_into_terminal_refusal_is_load_bearing; tests/test_run_service_resume.py::test_a_terminal_record_beside_an_unmatched_package_is_refused_not_finished; tests/test_run_service_resume.py::test_finishable_equals_the_post_append_seal_intact -- MAPS
- 49:53 N -- 49-02-T3 -- refs: tests/test_run_service_store_records.py::test_a_non_file_at_manifest_json_is_not_intact; tests/test_run_service_store_records.py::test_the_non_file_manifest_check_is_load_bearing; tests/test_run_service_store_journal.py::test_read_journal_round_trips_a_journaled_refusal -- MAPS
- 49:54 N -- 49-03-T1 -- refs: tests/test_run_service_entry_gates.py::test_the_location_gate_reports_aliased_and_dynamic_spellings; tests/test_run_service_entry_gates.py::test_the_location_site_gate_is_load_bearing -- MAPS
- 49:55 N -- 49-03-T2 -- refs: tests/test_run_service_entry.py::test_the_document_bindings_check_is_load_bearing; tests/test_run_service_replay.py::test_a_bound_file_change_that_makes_demo3_refuse_seals_changed_during_run; tests/test_run_service_entry.py::test_the_bound_file_recheck_is_load_bearing -- MAPS
- 49:56 X -- 49-04-T1 -- 14 seal codes; red set = F2-F6 -- refs: tests/test_run_service_terminal.py::test_the_code_table_is_complete_and_shaped; tests/test_run_service_terminal.py::test_seal_problems_binds_package_presence_to_terminal_state; tests/test_run_service_terminal.py::test_the_package_content_check_is_load_bearing; tests/test_run_service_terminal.py::test_the_row_condition_control_id_check_is_load_bearing -- GAP: red-set: the row's exclusivity claim "red set = F2-F6" was observed once against the pre-fix 49-04 src and no test at HEAD can re-observe it; the 14 seal codes are settled by test_the_code_table_is_complete_and_shaped and test_seal_problems_binds_package_presence_to_terminal_state, and F2-F6 by test_the_package_content_check_is_load_bearing and test_the_row_condition_control_id_check_is_load_bearing (R54-02)
- 49:57 N -- 49-04-T2 -- refs: tests/test_run_service_terminal.py::test_a_swapped_sealed_package_is_a_content_mismatch; tests/test_run_service_terminal.py::test_the_package_content_check_is_load_bearing; tests/test_run_service_terminal.py::test_the_row_condition_control_id_check_is_load_bearing; tests/test_run_service_terminal.py::test_seal_problems_binds_package_presence_to_terminal_state -- MAPS
- 49:58 N -- 49-04-T3 -- refs: tests/test_run_service_replay.py::test_replay_reports_each_planted_difference; tests/test_run_service_resume.py::test_the_finish_digest_check_is_load_bearing -- MAPS
- 49:59 S -- 49-05-T1 -- refs: tests/test_run_service_retained_gaps.py::test_a_retained_response_with_a_forged_method_is_refused; tests/test_run_service_retained_gaps_two.py::test_fixture_source_look_alikes_are_refused; tests/test_run_service_retained_gaps.py::test_a_none_retained_directory_is_a_binding_refusal; tests/test_run_service_retained_gaps_two.py::test_deeply_nested_retained_json_is_unreadable_not_a_traceback -- MAPS
- 49:60 N -- 49-05-T2 -- refs: tests/test_run_service_retained_gaps.py::test_a_retained_response_with_a_forged_method_is_refused; tests/test_run_service_retained_gaps.py::test_provenance_method_check_is_load_bearing; tests/test_run_service_retained_gaps_two.py::test_fixture_source_look_alikes_are_refused; tests/test_run_service_retained_gaps_two.py::test_every_existing_fixture_source_passes_the_allowlist; tests/test_run_service_retained_gaps_two.py::test_source_names_retained_is_load_bearing; tests/test_run_service_retained_gaps.py::test_a_none_retained_directory_is_a_binding_refusal; tests/test_run_service_retained_gaps_two.py::test_deeply_nested_retained_json_is_unreadable_not_a_traceback; tests/test_run_service_retained_gaps_two.py::test_the_recursion_error_conversion_is_load_bearing -- MAPS
- 49:61 N -- 49-05-T3 -- refs: tests/test_run_service_retained.py::test_decode_base64_accepts_a_newline_at_any_position; tests/test_run_service_retained.py::test_an_index_schema_version_must_be_the_int_one; tests/test_run_service_retained.py::test_the_index_version_type_check_is_load_bearing; tests/test_run_service_retained.py::test_the_replay_docstring_limits_the_null_binding_rule; tests/test_run_service_retained_gaps_two.py::test_a_blocked_retained_replay_is_not_guarded -- MAPS
- 49:62 X -- 49-06-T1 -- D49-12 gate passes R49-03 -- refs: 49-RECORD-CHECK.py.txt no-arg -- GAP: unrepeatable-run: the D49-12 gate includes tests/test_demo0_*.py with tests/test_demo0_terminal_determinism.py, which this phase must not run, and its input $SP/g49.txt no longer exists; only the record leg (49-RECORD-CHECK.py.txt, no argument) is re-run (R54-01)
- 49:63 R -- 49-06-T2 -- refs: 49-RECORD-CHECK.py.txt no-arg; 49-RECORD-CHECK.py.txt --self-test -- MAPS

### 50-VALIDATION.md (8 rows, 1 gap)

- 50:43 S -- HTST-01 -- refs: tests/test_run_service_crash_matrix.py::test_the_enumeration_label_set_fails_closed_off_win32_3_12; tests/test_run_service_crash_matrix.py::test_the_enumeration_pins_and_the_independent_tree_reader_hold -- MAPS
- 50:44 S -- HTST-02 -- refs: tests/test_run_service_crash_matrix.py::test_the_widened_frame_rules_are_load_bearing; tests/test_run_service_crash_matrix.py::test_no_other_tracked_src_module_introspects_frames; tests/test_run_service_crash_matrix.py::test_the_debugger_variant_spellings_are_sites; tests/test_run_service_crash_matrix.py::test_the_debugger_variant_rules_are_load_bearing -- MAPS
- 50:45 N -- HTST-03 -- refs: tests/test_run_service_pins.py::test_the_crlf_allowlist_is_load_bearing; tests/test_run_service_pins.py::test_the_crlf_allowlist_is_the_seven_measured_paths; tests/test_run_service_crash_matrix.py::test_no_swept_src_file_holds_a_cr_after_crlf_stripping; tests/test_run_service_crash_matrix.py::test_every_swept_src_file_matches_its_head_blob; tests/test_run_service_crash_matrix.py::test_the_head_blob_allowlist_is_load_bearing -- MAPS
- 50:46 H -- HTST-04 -- refs: table -- MAPS
- 50:47 S -- HTST-05 -- refs: tests/test_suite_shard_six_tools.py::test_no_estimate_summary_line_carries_a_clock_suffix; tests/test_suite_shard_six_tools.py::test_the_estimates_file_is_closed_and_each_seconds_matches_its_summary_line -- MAPS
- 50:48 X -- HXF-01 -- diagnosis record -- refs: 50-XF-CHECK.py.txt no-arg; 50-XF-CHECK.py.txt --self-test -- GAP: unrepeatable-run: the 13-id run (1137.64 s, including DEMO-0 terminal-determinism ids) is not re-run in this phase; only the diagnosis record leg (50-XF-CHECK.py.txt) is re-run (R54-01)
- 50:49 S -- HXF-02 -- refs: tests/test_suite_shard_six_tools.py::test_the_v61_default_reports_a_fixed_id_that_fails_again; tests/test_suite_shard_six_tools.py::test_the_v61_expected_ids_are_the_thirteen_kept_in_order -- MAPS
- 50:50 R -- HNYQ-01 -- refs: 50-NYQUIST-CHECK.py.txt no-arg; 50-NYQUIST-CHECK.py.txt --self-test; 47-DEBT-ALL-CHECK.py.txt no-arg; 47-DEBT-ALL-CHECK.py.txt --self-test; 50-CHECKPOINT-NYQ-CHECK.py.txt no-arg; 50-CHECKPOINT-NYQ-CHECK.py.txt --self-test -- MAPS

### 51-VALIDATION.md (17 rows, 1 gap)

- 51:54 N -- HTST-04 -- refs: tests/test_run_service_store_gates.py::test_the_store_uses_exactly_the_pinned_namespace_shapes -- MAPS
- 51:55 N -- HTST-04 -- refs: tests/test_run_service_store_gates.py::test_every_namespace_escape_family_is_refused_by_the_allowlist -- MAPS
- 51:56 N -- HTST-04 -- refs: tests/test_run_service_store_gates.py::test_the_namespace_allowlist_is_load_bearing -- MAPS
- 51:57 R -- HTST-04 -- refs: git 51:57 -- MAPS
- 51:58 R -- HTST-04 -- refs: git 51:58 -- MAPS
- 51:59 N -- HGATE-01 -- refs: tests/test_v61_closing_packet.py::test_the_committed_packet_passes_every_sweep -- MAPS
- 51:60 R -- HGATE-01 -- refs: 51-ITEMS-CHECK.py.txt no-arg; 51-ITEMS-CHECK.py.txt --self-test -- MAPS
- 51:61 X -- HGATE-02 -- Six shards ran at one frozen commit, and the failed ids equal the 13 -- refs: tests/test_suite_shard_six_tools.py::test_the_phase_51_record_holds_six_shards_at_one_commit_and_the_thirteen; tests/test_suite_shard_six_tools.py::test_the_phase_51_record_check_is_load_bearing -- GAP: unrepeatable-run: the governed six-shard run at frozen commit F is Phase 55's and is not re-run here; its record leg maps to the new 54-02 tests test_the_phase_51_record_holds_six_shards_at_one_commit_and_the_thirteen and test_the_phase_51_record_check_is_load_bearing over SUITE-MEASURE-PHASE-51.json (R54-01, R54-05)
- 51:62 N -- HGATE-02 -- refs: tests/test_v61_closing_packet.py::test_the_suite_figures_equal_the_measurement_record -- MAPS
- 51:63 R -- HGATE-02 -- refs: 51-EMS-CHECK.py.txt no-arg; 51-EMS-CHECK.py.txt --self-test -- MAPS
- 51:64 N -- HGATE-03 -- refs: tests/test_v61_closing_gate.py::test_the_q11_questions_quote_their_source_verbatim -- MAPS
- 51:65 N -- HGATE-03 -- refs: tests/test_v61_closing_gate.py::test_the_quote_span_exemption_is_load_bearing -- MAPS
- 51:66 N -- HGATE-03 -- refs: tests/test_v61_closing_gate.py::test_the_quote_span_exempt_set_is_exactly_the_ruled_five -- MAPS
- 51:67 N -- HGATE-04 -- refs: tests/test_v61_closing_gate.py::test_the_gate_fails_unperformed_and_passes_only_on_a_relayed_answer -- MAPS
- 51:68 N -- HGATE-04 -- refs: tests/test_v61_closing_gate.py::test_the_ruling_commit_follows_the_records_commit -- MAPS
- 51:69 N -- SC4 -- refs: tests/test_v61_closing_gate.py::test_claude_md_is_unchanged_over_committed_trees; git 51:69 -- MAPS
- 51:70 N -- HGATE-04 -- refs: tests/test_v61_closing_gate.py::test_no_answer_value_starts_a_run -- MAPS

## HTST-04 table (50:46)

Research substitutes, kept as additional refs of 50:46: tests/test_suite_shard_six_tools.py::test_a_skipped_id_is_collected_in_its_shard_and_partitioned; tests/test_run_service_command.py::test_the_command_reads_no_environment_variable_at_run_time; tests/test_run_service_command.py::test_a_bad_ledger_answers_33_before_an_unreadable_fixture_manifest; tests/test_run_service_retained_gates.py::test_the_transport_importer_gate_is_load_bearing; tests/test_run_service_entry.py::test_a_store_refusal_mid_run_leaves_the_run_unsealed_with_exit_33.

- CR40-09 -- refs: tests/test_suite_shard_six_tools.py::test_union_check_reports_xfail_and_xpass_ids -- MAPS
- CR40R4-08 -- refs: tests/test_suite_shard_six_tools.py::test_union_check_prints_a_duplicates_problem_only_when_the_whole_repeats_an_id -- MAPS
- CR40R4-15 -- refs: tests/test_suite_shard_six_tools.py::test_collect_check_reports_an_empty_whole -- MAPS
- CR40R5-04 -- refs: tests/test_suite_shard_six_tools.py::test_commit_ok_refuses_an_annotated_tag_and_ignores_git_dir -- MAPS
- CR40R5-06 -- refs: tests/test_suite_shard_six_tools.py::test_the_tool_docstring_says_it_launches_no_test_run -- MAPS
- CR40R7-02 -- refs: tests/test_suite_shard_six_tools.py::test_measure_record_reads_the_collect_only_file_once -- MAPS
- CR40-20 -- refs: tests/test_suite_shard_six_tools.py::test_the_junit_helpers_refuse_two_known_files_with_one_stem; tests/test_suite_shard_six_tools.py::test_merged_junit_seconds_equal_the_sum_of_the_inputs -- MAPS
- CR43-11 -- refs: tests/test_run_service_command.py::test_the_five_undriven_exits_read_no_environment_variable_at_run_time -- MAPS
- R5-IN42-02 -- refs: tests/test_run_service_store_gates.py::test_a_namespace_name_is_resolved_in_its_binding_scope; tests/test_run_service_store_gates.py::test_the_namespace_scope_rule_is_load_bearing -- MAPS
- R5-IN42-03 -- refs: tests/test_run_service_store_gates.py::test_a_namespace_name_is_resolved_in_its_binding_scope -- MAPS
- CR45R2-I1 -- refs: tests/test_run_service_retained_recovery.py::test_replay_of_a_failed_retained_run_keeps_its_bound_cause -- MAPS
- CR40R7-03 -- refs: tests/test_suite_shard_six_tools.py::test_a_non_utf8_byte_in_a_failed_tail_parses_and_in_an_id_fails_closed -- MAPS
- CR40-19 -- refs: tests/test_suite_shard_six_tools.py::test_the_eleven_expected_failed_ids_equal_the_measurement_tests_known_ids -- MAPS
- CR40R8-02 -- refs: tests/test_suite_shard_six_tools.py::test_the_measure_record_command_refuses_a_prior_record_forged_in_one_limb -- MAPS
- IN41-05 -- refs: tests/test_run_service_pins.py::test_every_pinned_file_has_its_opening_blob_at_head -- MAPS
- G50-13 -- refs: tests/test_run_service_store_gates.py::test_every_scope_escape_found_in_review_is_reported_by_rule_c -- MAPS
- G50-15 -- refs: tests/test_run_service_store_gates.py::test_every_scope_escape_found_in_review_is_reported_by_rule_c; tests/test_run_service_store_gates.py::test_a_namespace_bound_in_a_class_body_is_reported; tests/test_run_service_store_gates.py::test_the_round_five_rules_are_load_bearing; tests/test_run_service_store_gates.py::test_a_namespace_name_is_resolved_in_its_binding_scope; tests/test_run_service_store_gates.py::test_the_namespace_scope_rule_is_load_bearing -- MAPS
- G51-01 -- refs: tests/test_run_service_store_gates.py::test_the_store_uses_exactly_the_pinned_namespace_shapes; tests/test_run_service_store_gates.py::test_every_namespace_escape_family_is_refused_by_the_allowlist; tests/test_run_service_store_gates.py::test_the_namespace_allowlist_is_load_bearing -- MAPS

## HTST-04 recorded items (disclosure, outside 50:46's claim)

- CR40R4-09 -- disclosed, not mapped -- recorded: procedure stated limit
- CR40R4-10 -- disclosed, not mapped -- recorded: procedure stated limit
- CR40R4-11 -- disclosed, not mapped -- recorded: procedure stated limit; `CEILING` keeps exit 1
- CR40R4-12 -- disclosed, not mapped -- recorded: procedure stated limit
- CR40R4-13 -- disclosed, not mapped -- recorded: procedure stated limit
- CR40R4-14 -- disclosed, not mapped -- recorded: procedure stated limit
- CR40R5-03 -- disclosed, not mapped -- recorded: procedure stated limit
- CR40R4-17 -- disclosed, not mapped -- recorded: procedure sentence holding `a signed manifest edit`
- CR40-04 -- disclosed, not mapped -- recorded: limit in `gate_plan_problems`'s docstring
- CR40-05 -- disclosed, not mapped -- recorded: limit in `touched_paths`'s docstring
- CR40-06 -- disclosed, not mapped -- recorded: limit in `manifest_change`'s docstring
- CR40-14 -- disclosed, not mapped -- recorded: limit in `record_answer`'s docstring
- CR40-15 -- disclosed, not mapped -- recorded: limit in `preamble_digest`'s docstring (placement: see Agent readings)
- CR40-16 -- disclosed, not mapped -- recorded: limit in `_valid_date`'s new docstring
- CR40-17 -- disclosed, not mapped -- recorded: limit in `record_answer`'s docstring: an empty typed answer counts as asked
- CR40-18 -- disclosed, not mapped -- recorded: limit in `record_answer`'s docstring
- CR45R2-I3 -- disclosed, not mapped -- fixed in part: the docstring sentence says the `from ... import` branches are unproven; in part closed by record (the existing comment, below); residual accepted as T-50-43
- UR44-07 -- disclosed, not mapped -- recorded: this record's UR44-07 addendum (five accept, two re-pointed); parts 1-2 closed by record
- CR40R7-04 -- disclosed, not mapped -- closed by record: the review's fix is "None required. Disclose"
- CR40R5-09 -- disclosed, not mapped -- closed by record: the review rates the deviation "acceptable"

## Gaps

### 48-VALIDATION.md (2 gaps)

- 48-VALIDATION.md:46 -- red-set: the row's exclusivity claim "only the F1-F5/F9 nodes go red" was observed once against the pre-fix 48-01 src and no test at HEAD can re-observe it; its "handler 3" reads 4 at HEAD (R48-09, R48-10); the rest of the row is settled by test_every_seal_call_site_is_pinned_and_named, test_the_entry_catches_exception_once_and_never_base_exception, test_the_exit_code_table_is_the_ruled_one, test_no_coded_seal_sits_in_a_try_body_that_catches_exception and test_the_coded_seal_placement_rule_is_load_bearing (R54-02)
- 48-VALIDATION.md:49 -- red-set: the row's exclusivity claim "only F6-F8 go red" was observed once against the pre-fix 48-02 src and no test at HEAD can re-observe it; the rest of the row is settled by test_the_verify_input_binding_check_is_load_bearing, test_an_uncoded_error_in_the_verify_input_check_falls_through_and_seals_failed, test_the_shared_tail_keeps_one_exception_handler, test_every_seal_call_site_is_pinned_and_named, test_the_entry_catches_exception_once_and_never_base_exception and test_the_exit_code_table_is_the_ruled_one (R54-02)

### 49-VALIDATION.md (3 gaps)

- 49-VALIDATION.md:51 -- red-set: the row's exclusivity claim "red set = F1's three" was observed once against the pre-fix 49-02 src and no test at HEAD can re-observe it; the line-pin leg is settled by the new 54-02 tests test_the_49_02_commit_kept_the_three_cited_store_lines and test_the_cited_store_line_check_is_load_bearing, and the F1 behaviour by test_the_package_into_terminal_refusal_is_load_bearing (R54-02, R54-05)
- 49-VALIDATION.md:56 -- red-set: the row's exclusivity claim "red set = F2-F6" was observed once against the pre-fix 49-04 src and no test at HEAD can re-observe it; the 14 seal codes are settled by test_the_code_table_is_complete_and_shaped and test_seal_problems_binds_package_presence_to_terminal_state, and F2-F6 by test_the_package_content_check_is_load_bearing and test_the_row_condition_control_id_check_is_load_bearing (R54-02)
- 49-VALIDATION.md:62 -- unrepeatable-run: the D49-12 gate includes tests/test_demo0_*.py with tests/test_demo0_terminal_determinism.py, which this phase must not run, and its input $SP/g49.txt no longer exists; only the record leg (49-RECORD-CHECK.py.txt, no argument) is re-run (R54-01)

### 50-VALIDATION.md (1 gap)

- 50-VALIDATION.md:48 -- unrepeatable-run: the 13-id run (1137.64 s, including DEMO-0 terminal-determinism ids) is not re-run in this phase; only the diagnosis record leg (50-XF-CHECK.py.txt) is re-run (R54-01)

### 51-VALIDATION.md (1 gap)

- 51-VALIDATION.md:61 -- unrepeatable-run: the governed six-shard run at frozen commit F is Phase 55's and is not re-run here; its record leg maps to the new 54-02 tests test_the_phase_51_record_holds_six_shards_at_one_commit_and_the_thirteen and test_the_phase_51_record_check_is_load_bearing over SUITE-MEASURE-PHASE-51.json (R54-01, R54-05)

## Flags

- 48-VALIDATION.md: line 5 at --base `nyquist_compliant: true`; line 6 at --base `wave_0_complete: false`; gaps 2; line 5 after --apply: true exactly when the file has no gap or every gap is accepted in the record; line 6 after --apply: `wave_0_complete: true` (predicate 48:6 true: 48:61 and 48:63)
- 49-VALIDATION.md: line 5 at --base `nyquist_compliant: true`; line 6 at --base `wave_0_complete: false`; gaps 3; line 5 after --apply: true exactly when the file has no gap or every gap is accepted in the record; line 6 after --apply: `wave_0_complete: true` (predicate 49:6 true: 49-PREREGISTRATION.md was added before the first 49 src commit (e4f54e6ec2, confirmed), and the 24/24 allowlist test is PASSED)
- 50-VALIDATION.md: line 5 at --base `nyquist_compliant: false`; line 6 at --base `wave_0_complete: false`; gaps 1; line 5 after --apply: true exactly when the file has no gap or every gap is accepted in the record; line 6 after --apply: `wave_0_complete: true` (predicate 50:6 true: 50:58 reads the pinned prose at --base, and the partition test is PASSED)
- 51-VALIDATION.md: line 5 at --base `nyquist_compliant: false`; line 6 at --base `wave_0_complete: false`; gaps 1; line 5 after --apply: true exactly when the file has no gap or every gap is accepted in the record; line 6 after --apply: `wave_0_complete: true` (predicate 51:6 true: all five 51 Wave 0 predicates)

## Boxes

- 48-VALIDATION.md:61 `- [ ]` -- every 48 N row resolves and the partition test is PASSED -- true
- 48-VALIDATION.md:63 `- [ ]` -- the AST-floor test is PASSED -- true
- 48-VALIDATION.md:77-81 `- [x]` -- already ticked at --base; not evaluated
- 48-VALIDATION.md:82 `- [x]` -- the nyquist box: ticked exactly when line 5 is true after --apply
- 49-VALIDATION.md:86 `- [ ]` -- every row's Automated Command cell at --base is non-empty -- true
- 49-VALIDATION.md:87 `- [ ]` -- no three consecutive rows fail to map -- true
- 49-VALIDATION.md:88 `- [ ]` -- every row whose File Exists cell holds the cross mark or W0 maps -- true
- 49-VALIDATION.md:89 `- [ ]` -- no row line holds --watch, --looponfail or ' -f ' -- true
- 49-VALIDATION.md:90 `- [ ]` -- the file at --base holds its pinned latency phrase -- true
- 49-VALIDATION.md:91 `- [ ]` -- the nyquist box: ticked exactly when line 5 is true after --apply
- 50-VALIDATION.md:74 `- [ ]` -- every row's Automated Command cell at --base is non-empty -- true
- 50-VALIDATION.md:75 `- [ ]` -- no three consecutive rows fail to map -- true
- 50-VALIDATION.md:76 `- [ ]` -- every row whose File Exists cell holds the cross mark or W0 maps -- true
- 50-VALIDATION.md:77 `- [ ]` -- no row line holds --watch, --looponfail or ' -f ' -- true
- 50-VALIDATION.md:78 `- [ ]` -- the file at --base holds its pinned latency phrase -- true
- 50-VALIDATION.md:79 `- [ ]` -- the nyquist box: ticked exactly when line 5 is true after --apply
- 51-VALIDATION.md:78 `- [ ]` -- rows 51:54-56 resolve -- true
- 51-VALIDATION.md:80 `- [ ]` -- the v61 closing gate module and test exist at EV and the test is in both shard files -- true
- 51-VALIDATION.md:82 `- [ ]` -- the v61 closing packet module and test exist at EV and the test is in both shard files -- true
- 51-VALIDATION.md:83 `- [ ]` -- the 51-ITEMS and 51-EMS no-arg runs read EXIT 0 and LAST PROBLEMS 0 -- true
- 51-VALIDATION.md:85 `- [ ]` -- pyproject.toml is unchanged from 2fba8776f0 to EV -- true
- 51-VALIDATION.md:101 `- [ ]` -- every row's Automated Command cell at --base is non-empty -- true
- 51-VALIDATION.md:102 `- [ ]` -- no three consecutive rows fail to map -- true
- 51-VALIDATION.md:103 `- [ ]` -- every row whose File Exists cell holds the cross mark or W0 maps -- true
- 51-VALIDATION.md:104 `- [ ]` -- no row line holds --watch, --looponfail or ' -f ' -- true
- 51-VALIDATION.md:105 `- [ ]` -- the file at --base holds its pinned latency phrase -- true
- 51-VALIDATION.md:106 `- [ ]` -- the nyquist box: ticked exactly when line 5 is true after --apply

## Evidence

- `.planning/phases/54-nyquist-validation-of-phases-48-51/54-RUN-NODES.txt`: command `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock $(cat "/c/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/aebcb55f-1d47-4d35-9d92-7672144cb4d3/scratchpad/p54/54-04-nodes.txt")`; run_commit e1769b91c73243205c6e3a1973c652504f0a0deb; date 2026-11-18
- `.planning/phases/54-nyquist-validation-of-phases-48-51/54-GATE48-RUN.txt`: command `./.venv/Scripts/python.exe -m pytest -q -rfE --tb=short -p tests.aa4_suite_netblock tests/test_run_service_*.py tests/test_v6_closing_packet.py tests/test_v6_closing_gate.py (collect-only first: ./.venv/Scripts/python.exe -m pytest -q --collect-only -p tests.aa4_suite_netblock tests/test_run_service_*.py tests/test_v6_closing_packet.py tests/test_v6_closing_gate.py)`; run_commit e1769b91c73243205c6e3a1973c652504f0a0deb; date 2026-11-18
- `.planning/phases/54-nyquist-validation-of-phases-48-51/54-RECORD-RUNS.txt`: command `./.venv/Scripts/python.exe <path> and ./.venv/Scripts/python.exe <path> --self-test for each of the nine record checks, from the repo root, driven by /c/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/aebcb55f-1d47-4d35-9d92-7672144cb4d3/scratchpad/p54/54-04-records.py`; run_commit e1769b91c73243205c6e3a1973c652504f0a0deb; date 2026-11-18
- node run: 141 PASSED nodes, 0 FAILED or ERROR nodes; final `141 passed in 141.69s (0:02:21)`; unique refs 131
- D48-08 gate: collected 1554; collect-final `1554 tests collected in 4.28s`; FAILED or ERROR lines 0; final `1554 passed in 800.19s (0:13:20)`
- `RUN .planning/phases/48-entry-seal-path/48-PIN-DELTA-CHECK.py.txt no-arg -> EXIT 0 LAST PROBLEMS 0`
- `RUN .planning/phases/48-entry-seal-path/48-PIN-DELTA-CHECK.py.txt --self-test -> EXIT 0 LAST SELF-TEST 5/5`
- `RUN .planning/phases/49-contract-store-terminal-retained-hardening/49-RECORD-CHECK.py.txt no-arg -> EXIT 0 LAST PROBLEMS 0`
- `RUN .planning/phases/49-contract-store-terminal-retained-hardening/49-RECORD-CHECK.py.txt --self-test -> EXIT 0 LAST SELF-TEST 10/10`
- `RUN .planning/phases/50-test-governance-expected-failures-nyquist/50-XF-CHECK.py.txt no-arg -> EXIT 0 LAST PROBLEMS 0`
- `RUN .planning/phases/50-test-governance-expected-failures-nyquist/50-XF-CHECK.py.txt --self-test -> EXIT 0 LAST SELF-TEST 10/10`
- `RUN .planning/phases/50-test-governance-expected-failures-nyquist/50-NYQUIST-CHECK.py.txt no-arg -> EXIT 0 LAST PROBLEMS 0`
- `RUN .planning/phases/50-test-governance-expected-failures-nyquist/50-NYQUIST-CHECK.py.txt --self-test -> EXIT 0 LAST SELF-TEST 11/11`
- `RUN .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-ALL-CHECK.py.txt no-arg -> EXIT 0 LAST PROBLEMS 0`
- `RUN .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-ALL-CHECK.py.txt --self-test -> EXIT 0 LAST SELF-TEST 5/5`
- `RUN .planning/phases/50-test-governance-expected-failures-nyquist/50-CHECKPOINT-NYQ-CHECK.py.txt no-arg -> EXIT 0 LAST PROBLEMS 0`
- `RUN .planning/phases/50-test-governance-expected-failures-nyquist/50-CHECKPOINT-NYQ-CHECK.py.txt --self-test -> EXIT 0 LAST SELF-TEST 10/10`
- `RUN .planning/phases/50-test-governance-expected-failures-nyquist/50-RECORD-CHECK.py.txt no-arg -> EXIT 0 LAST PROBLEMS 0`
- `RUN .planning/phases/50-test-governance-expected-failures-nyquist/50-RECORD-CHECK.py.txt --self-test -> EXIT 0 LAST SELF-TEST 6/6`
- `RUN .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-ITEMS-CHECK.py.txt no-arg -> EXIT 0 LAST PROBLEMS 0`
- `RUN .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-ITEMS-CHECK.py.txt --self-test -> EXIT 0 LAST SELF-TEST 22/22`
- `RUN .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-EMS-CHECK.py.txt no-arg -> EXIT 0 LAST PROBLEMS 0`
- `RUN .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-EMS-CHECK.py.txt --self-test -> EXIT 0 LAST SELF-TEST 12/12`
