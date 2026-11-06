# Phase 50: the Nyquist row map over 40..46-VALIDATION.md (D50-13, R50-07, HNYQ-01)

Written by code (`50-NYQUIST-CHECK.py.txt --map`), not by hand. It rules on nothing. Every row and box is read from each file's bytes at BASELINE_COMMIT 8b91da181981830b4eabf397a5efb0d0221fa55f. The evidence is the two committed node lists `50-08-RUN-NODES.txt` and `50-09-RUN-NODES.txt` (R50-07). A row maps only when it has at least one reference, every reference resolves, and the nodes of each reference number at least one, all PASSED and none FAILED. Every other row is a gap that plan 50-12 puts to the developer. Rows 119; mapped 86; gaps 33; stale green 10; gaps that exist only because of the two R50-13 nodes 0. The orchestrator's later rerun of `tests/test_demo1b_consumption_record.py` (R50-13) is in neither committed node list and maps no row here.

## Rows

### 40-VALIDATION.md (24 rows, 10 gaps)

- 40:53 -- | 40-01-1 | 40-01 | 1 | SHARD-02, SHARD-03 | T-40-01..09, T- -- refs: tests/test_suite_shard_six_tools.py -- nodes 37 -- MAPS
- 40:54 -- | 40-01-2 | 40-01 | 1 | SHARD-02 | T-40-01..09 | tools tests -- refs: tests/test_suite_shard_six_tools.py; tests/test_suite_shard_partition.py -- nodes 48 -- MAPS
- 40:55 -- | 40-02-1 | 40-02 | 2 | SHARD-04 | T-40-10..17 | unruled che -- refs: tests/test_suite_shard_signed_list.py -- nodes 9 -- MAPS
- 40:56 -- | 40-02-2 | 40-02 | 2 | SHARD-04 | T-40-10..17 | D40-06 comp -- refs: tests/test_suite_shard_completeness.py -- nodes 4 -- MAPS
- 40:57 -- | 40-03-1 | 40-03 | 3 | SHARD-04 | T-40-18..24, T-40-74 | pr -- refs: none -- nodes 0 -- GAP: no test reference
- 40:58 -- | 40-03-2 | 40-03 | 3 | SHARD-04 | T-40-18..24 | blocking hu -- refs: none -- nodes 0 -- GAP: no test reference
- 40:59 -- | 40-04-1 | 40-04 | 4 | SHARD-02, SHARD-03 | T-40-25..33, T- -- refs: tests/test_suite_shard_six_tools.py -- nodes 37 -- MAPS
- 40:60 -- | 40-04-2 | 40-04 | 4 | SHARD-03 | T-40-25..33 | command-lev -- refs: tests/test_suite_shard_six_tools.py -- nodes 37 -- MAPS
- 40:61 -- | 40-04-3 | 40-04 | 4 | SHARD-04 | T-40-25..33 | real comple -- refs: tests/test_suite_shard_completeness.py -- nodes 4 -- MAPS
- 40:62 -- | 40-05-1 | 40-05 | 5 | SHARD-01, SHARD-02 | T-40-34..43 | s -- refs: tests/test_suite_shard_partition.py -- nodes 11 -- MAPS
- 40:63 -- | 40-05-2 | 40-05 | 5 | SHARD-04 | T-40-34..43 | five re-key -- refs: tests/test_suite_shard_partition.py; tests/test_demo3_debt_pins.py -- nodes 29 -- MAPS
- 40:64 -- | 40-05-3 | 40-05 | 5 | SHARD-01 | T-40-34..43 | a dropped o -- refs: tests/test_suite_shard_partition.py -- nodes 11 -- MAPS
- 40:65 -- | 40-06-1 | 40-06 | 6 | SHARD-04 | T-40-44..48 | six-shard p -- refs: none -- nodes 0 -- GAP: no test reference
- 40:66 -- | 40-06-2 | 40-06 | 6 | SHARD-04 | T-40-44..48 | dispatch te -- refs: none -- nodes 0 -- GAP: no test reference
- 40:67 -- | 40-07-1 | 40-07 | 7 | SHARD-03 | T-40-49..58, T-40-73 | fr -- refs: none -- nodes 0 -- GAP: no test reference
- 40:68 -- | 40-07-2 | 40-07 | 7 | SHARD-03 | T-40-49..58 | six serial  -- refs: none -- nodes 0 -- GAP: no test reference
- 40:69 -- | 40-08-1 | 40-08 | 9 | SHARD-03 | T-40-60, T-40-61, T-40-72 -- refs: tests/test_suite_shard_partition.py -- nodes 11 -- MAPS
- 40:70 -- | 40-08-2 | 40-08 | 9 | SHARD-03 | T-40-59..65 | record judg -- refs: tests/test_suite_shard_six_measurement.py -- nodes 18 -- MAPS
- 40:71 -- | 40-08-3 | 40-08 | 9 | SHARD-04 | T-40-66..71 | bound compl -- refs: tests/test_suite_shard_completeness_bound.py -- nodes 1 -- MAPS
- 40:72 -- | 40-09-1 | 40-09 | 8 | SHARD-03, SHARD-04 | T-40-77..93 | d -- refs: none -- nodes 0 -- GAP: no test reference
- 40:73 -- | 40-09-2 | 40-09 | 8 | SHARD-03, SHARD-04 | T-40-77..93 | b -- refs: none -- nodes 0 -- GAP: no test reference
- 40:74 -- | 40-09-3 | 40-09 | 8 | SHARD-03 | T-40-77..93 | thirteen ex -- refs: tests/test_suite_shard_six_tools.py -- nodes 37 -- MAPS
- 40:75 -- | 40-09-4 | 40-09 | 8 | SHARD-03 | T-40-77..93 | line-neutra -- refs: none -- nodes 0 -- GAP: no test reference
- 40:76 -- | 40-09-5 | 40-09 | 8 | SHARD-03 | T-40-91, T-40-93 | fifth  -- refs: none -- nodes 0 -- GAP: no test reference

### 41-VALIDATION.md (7 rows, 0 gaps)

- 41:51 -- | SVC-05 | Certified blobs (5 globs + sealed schema + `fixtu -- refs: tests/test_run_service_pins.py -- nodes 8 -- MAPS
- 41:52 -- | LIFE-01 | Every ordered state pair classified; planted unc -- refs: tests/test_run_service_lifecycle.py -- nodes 8 -- MAPS
- 41:53 -- | SVC-05 | Lifecycle closure exactly `{__future__, typing}`; -- refs: tests/test_run_service_gates.py -- nodes 14 -- MAPS
- 41:54 -- | SVC-01 | Closed schema; each field's degenerate values ref -- refs: tests/test_run_service_request.py -- nodes 42 -- MAPS
- 41:55 -- | SVC-03 | Profile digest / control set / EMS pin mismatch c -- refs: tests/test_run_service_request.py -- nodes 42 -- MAPS
- 41:56 -- | SVC-05 | Request closure exactly `{__future__, typing, jso -- refs: tests/test_run_service_request_gates.py -- nodes 5 -- MAPS
- 41:57 -- | SVC-04 | Five distinct authorization codes; clock code out -- refs: tests/test_run_service_authorization.py -- nodes 36 -- MAPS

### 42-VALIDATION.md (6 rows, 0 gaps)

- 42:44 -- | LIFE-02 / SC1 | 42-03 T1; 42-01 T3 | `test_a_second_manife -- refs: `test_a_second_manifest_write_is_refused_and_the_first_is_unchanged`; `test_the_manifest_binds_every_ruled_input`; `test_the_manifest_builder_agrees_with_its_schema`; tests/test_run_service_store_records.py; tests/test_run_service_chain.py -- nodes 42 -- MAPS
- 42:45 -- | LIFE-03 / SC2 | 42-01 T3; 42-03 T1 | `test_verify_chain_re -- refs: `test_verify_chain_reports_each_planted_defect_with_its_own_code`; `test_the_tail_limit_of_the_chain_is_pinned`; `test_append_refuses_a_broken_log_and_a_taken_sequence`; `test_each_append_check_is_load_bearing`; `test_append_extends_the_chain_and_refuses_an_illegal_step`; tests/test_run_service_chain.py; tests/test_run_service_store_records.py -- nodes 42 -- MAPS
- 42:46 -- | LIFE-04 / SC3 | 42-02 T3; 42-02 T2 | `test_the_roots_are_r -- refs: `test_the_roots_are_required_keyword_arguments`; `test_store_root_refusals_on_every_spelling`; `test_store_root_refusals_against_the_real_repository_root`; `test_junction_relative_and_share_spellings_are_refused_against_the_real_root`; `test_a_share_spelling_of_a_protected_tree_is_refused`; `test_a_store_test_run_leaves_no_new_file_in_the_repository`; `test_the_repository_listing_reports_a_planted_file`; `test_the_link_teardown_removes_every_registered_link_and_only_the_link`; `test_the_store_offers_no_delete_and_no_overwrite`; `test_the_no_delete_gate_fires_on_planted_modules`; `test_the_no_delete_gate_passes_a_clean_synthetic_store`; tests/test_run_service_store.py; tests/test_run_service_store_gates.py -- nodes 140 -- MAPS
- 42:47 -- | LIFE-05 / SC4 | 42-03 T2 | `test_each_refusal_stage_append -- refs: `test_each_refusal_stage_appends_one_journal_entry_and_no_run`; `test_a_refusal_consumes_no_authorization`; `test_a_past_journal_entry_cannot_be_rewritten`; `test_verify_journal_reports_each_planted_defect`; tests/test_run_service_store_journal.py -- nodes 18 -- MAPS
- 42:48 -- | D42-08 / D42-13 gates | 42-01 T2; 42-02 T2 | chain: `test_ -- refs: `test_the_chain_closure_is_exactly_the_declared_set`; `test_the_chain_first_party_imports_are_exactly_the_allowlist`; `test_the_exact_set_check_fires_on_planted_impure_modules`; `test_the_chain_module_is_in_the_network_sweep`; `test_the_chain_module_reads_no_clock`; `test_the_store_closure_is_exactly_the_declared_set`; `test_the_store_first_party_imports_are_exactly_the_allowlist`; `test_the_closure_checks_fire_on_planted_modules`; `test_the_store_module_is_in_the_network_sweep`; `test_the_store_module_reads_no_clock`; `test_the_store_discovers_no_root_from_file_cwd_or_environment`; tests/test_run_service_chain_gates.py; tests/test_run_service_store_gates.py -- nodes 114 -- MAPS
- 42:49 -- | D42-09 tripwire | 42-01 T1 (54→55); 42-02 T1 (55→56) | `te -- refs: `test_the_module_scope_figures_are_the_measured_set`; tests/test_demo1a_profile_boundaries.py -- nodes 23 -- MAPS

### 43-VALIDATION.md (27 rows, 2 gaps)

- 43:47 -- | SVC-02 | exactly one `-m` command among `run_service_*` |  -- refs: tests/test_run_service_command.py::test_the_command_is_the_one_m_command_of_the_service -- nodes 1 -- MAPS
- 43:48 -- | SVC-02 | one JSON envelope, closed key set, every exit pat -- refs: tests/test_run_service_command.py::test_every_command_outcome_prints_one_json_envelope; tests/test_run_service_entry.py::test_the_envelope_carries_codes_only -- nodes 2 -- MAPS
- 43:49 -- | SVC-02 | `-h`, bad flags, unreadable `--request`/`--author -- refs: tests/test_run_service_command.py::test_the_command_refuses_bad_arguments_with_exit_35_and_writes_nothing; ::test_a_null_authorization_is_journaled_with_exit_32 -- nodes 2 -- MAPS
- 43:50 -- | SVC-02 | pinned applicability file checked before submissi -- refs: tests/test_run_service_command.py::test_the_pinned_applicability_file_is_checked_before_submission; ::test_every_pinned_file_check_has_exactly_one_leg; tests/test_run_service_applicability_pin.py -- nodes 6 -- MAPS
- 43:51 -- | SVC-02 / SC5 | closure network-free, no `subprocess` | `te -- refs: tests/test_run_service_gates.py::test_every_run_service_module_closure_is_network_free; tests/test_run_service_entry_gates.py::test_the_entry_closure_reaches_no_process_and_no_network -- nodes 2 -- MAPS
- 43:52 -- | SVC-02 / SC5 | no environment-variable read: static closur -- refs: tests/test_run_service_entry_gates.py::test_the_entry_closure_reads_no_environment_variable; ::test_the_env_read_gate_fires_on_planted_modules; tests/test_run_service_command.py::test_the_command_reads_no_environment_variable_at_run_time; ::test_the_entry_closure_holds_no_argument_parser_library -- nodes 4 -- MAPS
- 43:53 -- | SVC-02 / SC5 | `pyproject.toml` byte-unchanged | `git -C C -- refs: none -- nodes 0 -- GAP: no test reference
- 43:54 -- | SVC-02 | exit table 30-35 disjoint from every other `EXIT_ -- refs: tests/test_run_service_entry_gates.py::test_the_entry_exit_codes_are_disjoint_from_every_other_module; tests/test_run_service_entry.py::test_the_exit_code_table_is_the_ruled_one -- nodes 2 -- MAPS
- 43:55 -- | TERM-01 | write-once sealed files in the store (R43-01) |  -- refs: tests/test_run_service_store_sealed.py::test_a_sealed_file_is_written_once -- nodes 1 -- MAPS
- 43:56 -- | TERM-01 | every stop path seals exactly once; pre-run refu -- refs: tests/test_run_service_entry.py::test_every_stop_path_seals_exactly_once -- nodes 20 -- MAPS
- 43:57 -- | TERM-01 | second seal refused | `tests/test_run_service_en -- refs: tests/test_run_service_entry.py::test_a_second_seal_is_refused -- nodes 1 -- MAPS
- 43:58 -- | TERM-01 | planted path exiting without sealing is caught ( -- refs: tests/test_run_service_entry.py::test_the_sealing_check_is_load_bearing -- nodes 1 -- MAPS
- 43:59 -- | TERM-01 | uncoded exception after CONSUMED seals FAILED; b -- refs: tests/test_run_service_entry.py::test_every_stop_path_seals_exactly_once; ::test_an_exception_before_consumption_is_not_caught; ::test_a_base_exception_after_consumption_is_not_caught; ::test_a_store_refusal_while_sealing_reaches_exit_33 -- nodes 23 -- MAPS
- 43:60 -- | TERM-01 / R43-05 | terminal ⇔ final event cross-check | `t -- refs: tests/test_run_service_terminal.py::test_seal_problems_cross_checks_the_record_and_its_final_event; tests/test_run_service_replay.py::test_replay_reads_the_cross_check -- nodes 2 -- MAPS
- 43:61 -- | TERM-02 | 21 rows from the profile; 20/22/reordered reject -- refs: tests/test_run_service_terminal.py::test_the_rows_follow_the_profile_and_number_exactly_21 -- nodes 1 -- MAPS
- 43:62 -- | TERM-02 | not-evaluated state ∉ evaluator outcomes | `test -- refs: tests/test_run_service_terminal.py::test_the_accounting_states_are_outside_the_outcomes -- nodes 1 -- MAPS
- 43:63 -- | TERM-02 | schema closedness reaches the row nodes (finding -- refs: tests/test_run_service_terminal.py::test_the_closedness_helpers_see_every_row_node -- nodes 1 -- MAPS
- 43:64 -- | TERM-03 | BLOCKED vs FAILED differ by field; each has `rea -- refs: tests/test_run_service_terminal.py::test_blocked_and_failed_differ_by_a_field_and_carry_reason_and_stopped_at; tests/test_run_service_entry.py::test_stopped_at_is_derived_from_the_event_log -- nodes 2 -- MAPS
- 43:65 -- | TERM-03 | missing source: R43-02 (i) run, (ii) pure builde -- refs: tests/test_run_service_entry_sources.py::test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate; ::test_a_dropped_supplied_class_fails_with_its_demo3_cause; tests/test_run_service_terminal.py::test_a_missing_source_is_copied_untouched_from_a_stand_in_artifact -- nodes 6 -- MAPS
- 43:66 -- | TERM-03 | code table complete, not success-shaped, no coll -- refs: tests/test_run_service_terminal.py::test_the_code_table_is_complete_and_shaped; tests/test_run_service_entry_gates.py::test_every_stop_code_the_entry_seals_is_in_the_table -- nodes 2 -- MAPS
- 43:67 -- | TERM-04 | manifest binds the corpus digest (D43-02) | `tes -- refs: tests/test_run_service_store_sealed.py::test_the_manifest_binds_the_injected_fixture_corpus_digest; ::test_an_opened_run_binds_the_corpus_digest_in_its_manifest -- nodes 2 -- MAPS
- 43:68 -- | TERM-04 | replay byte for byte against `docs/demo3/FIXTURE -- refs: tests/test_run_service_replay.py -- nodes 14 -- MAPS
- 43:69 -- | TERM-04 | planted score/compliance field rejected | `tests -- refs: tests/test_run_service_terminal.py::test_a_planted_score_field_is_rejected -- nodes 1 -- MAPS
- 43:70 -- | D43-09 | AA4 sealed-record schema rejects the terminal kin -- refs: tests/test_run_service_terminal.py::test_the_aa4_sealed_record_schema_rejects_the_terminal_kind -- nodes 1 -- MAPS
- 43:71 -- | D43-15 | terminal closure pure; entry gates; tripwire 56→5 -- refs: tests/test_run_service_terminal_gates.py; tests/test_run_service_entry_gates.py; tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set -- nodes 28 -- MAPS
- 43:72 -- | D41-15 | certified set byte-unchanged | `tests/test_run_se -- refs: tests/test_run_service_pins.py -- nodes 8 -- MAPS
- 43:73 -- | discovery | no DEMO-0 reclassification | every `tests/test -- refs: tests/test_demo0_*.py -- nodes 1119 -- GAP: failing: tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected, tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value, tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected, tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist

### 44-VALIDATION.md (23 rows, 7 gaps)

- 44:53 -- | IDEM-01 | every bound field changes the identity | unit |  -- refs: tests/test_run_service_request.py::test_each_identity_member_changes_the_digest -- nodes 1 -- MAPS
- 44:54 -- | IDEM-01 | same identity across two `now`s; a planted volat -- refs: tests/test_run_service_identity.py -- nodes 6 -- MAPS
- 44:55 -- | IDEM-02 | duplicate of SEALED/BLOCKED/FAILED: existing rec -- refs: tests/test_run_service_duplicate.py -- nodes 13 -- MAPS
- 44:56 -- | IDEM-02 | duplicate of a tampered run: `STORE_LOG_NOT_INTA -- refs: tests/test_run_service_duplicate.py -k not_intact -- nodes 0 -- GAP: unresolved tests/test_run_service_duplicate.py -k not_intact
- 44:57 -- | IDEM-02 / R44-10 | `-m` exit 34 precedes the duplicate pat -- refs: tests/test_run_service_command.py -k duplicate -- nodes 1 -- MAPS
- 44:58 -- | IDEM-03 | second consumption of one id by another run id f -- refs: tests/test_run_service_ledger.py -k at_most_once -- nodes 0 -- GAP: unresolved tests/test_run_service_ledger.py -k at_most_once
- 44:59 -- | IDEM-03 / R44-06 | the ledger-race loser seals BLOCKED at  -- refs: tests/test_run_service_ledger.py -k race -- nodes 0 -- GAP: unresolved tests/test_run_service_ledger.py -k race
- 44:60 -- | IDEM-03 | malformed or mismatched ledger file refused, nev -- refs: tests/test_run_service_ledger.py -k "read_consumed_ids or link" -- nodes 0 -- GAP: unresolved tests/test_run_service_ledger.py -k "read_consumed_ids or link"
- 44:61 -- | IDEM-03 / R44-03 | expired and consumed authorizations ref -- refs: tests/test_run_service_resume.py -k authorization -- nodes 5 -- MAPS
- 44:62 -- | IDEM-04 | a FAILED run's id is in the ledger; a new author -- refs: tests/test_run_service_resume.py -k failed_then_new_request -- nodes 0 -- GAP: unresolved tests/test_run_service_resume.py -k failed_then_new_request
- 44:63 -- | IDEM-05 / R44-09 | resume appends missing R/V/A, then drif -- refs: tests/test_run_service_resume.py -k order -- nodes 0 -- GAP: unresolved tests/test_run_service_resume.py -k order
- 44:64 -- | IDEM-05 | planted drift per manifest binding seals BLOCKED -- refs: tests/test_run_service_resume.py -k drift -- nodes 2 -- MAPS
- 44:65 -- | IDEM-05 / R44-04 | resume authorization refusal: new BLOCK -- refs: tests/test_run_service_resume.py -k authorization_refused -- nodes 0 -- GAP: unresolved tests/test_run_service_resume.py -k authorization_refused
- 44:66 -- | IDEM-05 / R44-08 | after consumption (and legacy CONSUMED  -- refs: tests/test_run_service_resume.py -k after_consumption -- nodes 1 -- MAPS
- 44:67 -- | IDEM-05 | recovery decision table total; exact closure; pl -- refs: tests/test_run_service_recovery.py; tests/test_run_service_recovery_gates.py -- nodes 20 -- MAPS
- 44:68 -- | IDEM-06 / R44-07 | 24-row crash matrix: residue, next acti -- refs: tests/test_run_service_crash_matrix.py -- nodes 694 -- MAPS
- 44:69 -- | IDEM-06 | completeness: rows == 2 × publishes; a dropped r -- refs: tests/test_run_service_crash_matrix.py -k complete -- nodes 23 -- MAPS
- 44:70 -- | IDEM-06 / R44-05 | rebuild through `_rebuild_document` is  -- refs: tests/test_run_service_crash_matrix.py -k acquisition -- nodes 1 -- MAPS
- 44:71 -- | D44-17 / R44-01 | the authorized pin sites re-pointed (3 + -- refs: tests/test_run_service_entry.py; tests/test_run_service_entry_gates.py; tests/test_run_service_terminal.py; tests/test_run_service_replay.py -- nodes 95 -- MAPS
- 44:72 -- | R44-02 | `LEDGER_LIMITATION`, the schema consts and the go -- refs: tests/test_run_service_terminal.py -k known_limitations -- nodes 1 -- MAPS
- 44:73 -- | D44-18 | tripwire 59; `outside - new_since_phase_23 == 35` -- refs: tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set -- nodes 1 -- MAPS
- 44:74 -- | D44-04 | consumption record builder, closed schema, builde -- refs: tests/test_run_service_consumption.py -- nodes 9 -- MAPS
- 44:75 -- | D44-19 | exit table unchanged; code table complete and dis -- refs: tests/test_run_service_terminal.py -k code_table -- nodes 1 -- MAPS

### 45-VALIDATION.md (18 rows, 4 gaps)

- 45:45 -- | 45-01-T1 | 45-01 | 1 | LIVE-03 | T-45-03 | new pin values  -- refs: none -- nodes 0 -- GAP: no test reference
- 45:46 -- | 45-01-T2 | 45-01 | 1 | LIVE-03 | T-45-01, T-45-02 | 13th f -- refs: tests/test_run_service_chain.py; tests/test_run_service_recovery.py; tests/test_run_service_store_records.py -- nodes 55 -- MAPS
- 45:47 -- | 45-01-T3 | 45-01 | 1 | LIVE-03 | T-45-03, T-45-04 | only t -- refs: tests/test_run_service_store_sealed.py; tests/test_run_service_terminal.py; tests/test_run_service_identity.py; tests/test_run_service_ledger.py; tests/test_run_service_*.py -- nodes 1416 -- MAPS
- 45:48 -- | 45-02-T1 | 45-02 | 2 | LIVE-01, LIVE-02 | T-45-05, T-45-07 -- refs: tests/test_run_service_retained.py -- nodes 13 -- MAPS
- 45:49 -- | 45-02-T2 | 45-02 | 2 | LIVE-02 | T-45-06, T-45-09, T-45-10 -- refs: tests/test_run_service_retained_refusals.py; tests/test_run_service_retained.py -- nodes 38 -- MAPS
- 45:50 -- | 45-02-T3 | 45-02 | 2 | LIVE-02 | T-45-12, T-45-13, T-45-14 -- refs: tests/test_run_service_retained_closure.py; tests/test_demo1a_profile_boundaries.py; tests/test_run_service_gates.py; tests/test_run_service_pins.py -- nodes 50 -- MAPS
- 45:51 -- | 45-03-T1 | 45-03 | 3 | LIVE-01, LIVE-03, LIVE-04 | T-45-16 -- refs: tests/test_run_service_retained_entry.py; tests/test_run_service_command.py -- nodes 30 -- MAPS
- 45:52 -- | 45-03-T2 | 45-03 | 3 | LIVE-02 | T-45-18, T-45-22, T-45-23 -- refs: tests/test_run_service_retained_entry.py; tests/test_run_service_entry_gates.py; tests/test_run_service_ledger.py -- nodes 49 -- MAPS
- 45:53 -- | 45-04-T1 | 45-04 | 4 | LIVE-03 | T-45-24, T-45-25 | no inn -- refs: tests/test_run_service_retained_seal.py; tests/test_run_service_retained_entry.py; tests/test_run_service_terminal.py -- nodes 35 -- MAPS
- 45:54 -- | 45-04-T2 | 45-04 | 4 | LIVE-02, LIVE-03 | T-45-27, T-45-28 -- refs: tests/test_run_service_retained_recovery.py; tests/test_run_service_resume.py; tests/test_run_service_replay.py -- nodes 73 -- MAPS
- 45:55 -- | 45-04-T3 | 45-04 | 4 | LIVE-03 | T-45-26, T-45-30 | stage  -- refs: tests/test_run_service_retained_gates.py; tests/test_run_service_ledger.py; tests/test_run_service_entry_gates.py -- nodes 54 -- MAPS
- 45:56 -- | 45-05-T1 | 45-05 | 5 | LIVE-01, LIVE-04 | T-45-32, T-45-33 -- refs: tests/test_run_service_retained_gates.py -- nodes 14 -- MAPS
- 45:57 -- | 45-05-T2 | 45-05 | 5 | LIVE-04 | T-45-35, T-45-36, T-45-37 -- refs: tests/test_run_service_retained_gates.py; tests/test_run_service_command.py -- nodes 35 -- MAPS
- 45:58 -- | 45-06-T1 | 45-06 | 6 | SHARD-05 | T-45-38, T-45-39 | `--ph -- refs: tests/test_suite_shard_six_tools.py; tests/test_suite_shard_six_measurement.py -- nodes 55 -- MAPS
- 45:59 -- | 45-06-T2 | 45-06 | 6 | SHARD-05 | T-45-40, T-45-41 | phase -- refs: none -- nodes 0 -- GAP: no test reference
- 45:60 -- | 45-07-T1 | 45-07 | 7 | SHARD-05 | T-45-44, T-45-45, T-45-4 -- refs: none -- nodes 0 -- GAP: no test reference
- 45:61 -- | 45-07-T2 | 45-07 | 7 | SHARD-05 | T-45-42 | record written -- refs: none -- nodes 0 -- GAP: no test reference
- 45:62 -- | 45-07-T3 | 45-07 | 7 | SHARD-05 | T-45-42, T-45-43, T-45-4 -- refs: tests/test_suite_shard_phase45_measurement.py; tests/test_suite_shard_six_measurement.py; tests/test_suite_shard_partition.py -- nodes 38 -- MAPS

### 46-VALIDATION.md (14 rows, 10 gaps)

- 46:45 -- | SGATE-01 / SC1 | packet is the renderer's output and is la -- refs: tests/test_v6_closing_packet.py::test_review_packet_is_the_renderers_output -- nodes 1 -- MAPS
- 46:46 -- | SGATE-01 / SC1 | every figure traces to a source and a com -- refs: ::test_every_figure_traces_to_its_source -- nodes 0 -- GAP: unresolved ::test_every_figure_traces_to_its_source
- 46:47 -- | SGATE-01 / SC1 | no ruling, no unmeasured figure (planted  -- refs: ::test_the_packet_carries_no_ruling_and_no_unmeasured_figure -- nodes 0 -- GAP: unresolved ::test_the_packet_carries_no_ruling_and_no_unmeasured_figure
- 46:48 -- | SGATE-01 / SC1 | quotes equal their sources | unit | `::te -- refs: ::test_every_quote_block_equals_its_source -- nodes 0 -- GAP: unresolved ::test_every_quote_block_equals_its_source
- 46:49 -- | SGATE-01 | debt section separates ruled (cited), asked (th -- refs: ::test_the_debt_section_separates_ruled_asked_and_listed -- nodes 0 -- GAP: unresolved ::test_the_debt_section_separates_ruled_asked_and_listed
- 46:50 -- | SGATE-02 / SC2 | questions pinned, neutral, 2-4 labels, he -- refs: tests/test_v6_closing_gate.py::test_questions_are_pinned_neutral_and_within_tool_limits -- nodes 1 -- MAPS
- 46:51 -- | SGATE-02 / SC2 | `gate_problems` is non-empty on the skele -- refs: ::test_the_gate_fails_unperformed_and_passes_only_on_a_relayed_answer -- nodes 0 -- GAP: unresolved ::test_the_gate_fails_unperformed_and_passes_only_on_a_relayed_answer
- 46:52 -- | SGATE-02 | committed record is the skeleton or a ruled for -- refs: ::test_checkpoint_record_is_the_skeleton_or_a_ruled_form_of_it -- nodes 0 -- GAP: unresolved ::test_checkpoint_record_is_the_skeleton_or_a_ruled_form_of_it
- 46:53 -- | SGATE-02 | text that cannot be stored is refused at record -- refs: ::test_apply_answers_refuses_what_it_cannot_store -- nodes 0 -- GAP: unresolved ::test_apply_answers_refuses_what_it_cannot_store
- 46:54 -- | SGATE-02 | every rule is load-bearing (in-memory disarm on -- refs: -k load_bearing -- nodes 0 -- GAP: unresolved -k load_bearing
- 46:55 -- | SGATE-02 / SC3 | `git diff --quiet ba327723bc <K> -- CLAUD -- refs: ::test_claude_md_is_unchanged_over_committed_trees -- nodes 0 -- GAP: unresolved ::test_claude_md_is_unchanged_over_committed_trees
- 46:56 -- | SGATE-02 / SC3 | transport allowlist unchanged | existing  -- refs: tests/test_run_service_retained_gates.py::test_the_transport_is_byte_unchanged; tests/test_demo3_run_request_endpoints.py::test_the_transport_digest_is_bound -- nodes 2 -- MAPS
- 46:57 -- | SGATE-02 / SC3 | no answer value starts a run | unit | `:: -- refs: ::test_no_answer_value_starts_a_run -- nodes 0 -- GAP: unresolved ::test_no_answer_value_starts_a_run
- 46:58 -- | — | shard manifest assigns the new test files | existing | -- refs: tests/test_suite_shard_partition.py -- nodes 11 -- MAPS

## Gaps

### 40-VALIDATION.md (10 gaps)

- 40-VALIDATION.md:57 -- no test reference -- stale-green
- 40-VALIDATION.md:58 -- no test reference -- stale-green
- 40-VALIDATION.md:65 -- no test reference -- stale-green
- 40-VALIDATION.md:66 -- no test reference -- stale-green
- 40-VALIDATION.md:67 -- no test reference -- stale-green
- 40-VALIDATION.md:68 -- no test reference -- stale-green
- 40-VALIDATION.md:72 -- no test reference -- stale-green
- 40-VALIDATION.md:73 -- no test reference -- stale-green
- 40-VALIDATION.md:75 -- no test reference -- stale-green
- 40-VALIDATION.md:76 -- no test reference -- stale-green

### 41-VALIDATION.md (0 gaps)

- none

### 42-VALIDATION.md (0 gaps)

- none

### 43-VALIDATION.md (2 gaps)

- 43-VALIDATION.md:53 -- no test reference
- 43-VALIDATION.md:73 -- failing: tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected, tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value, tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected, tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist

### 44-VALIDATION.md (7 gaps)

- 44-VALIDATION.md:56 -- unresolved tests/test_run_service_duplicate.py -k not_intact
- 44-VALIDATION.md:58 -- unresolved tests/test_run_service_ledger.py -k at_most_once
- 44-VALIDATION.md:59 -- unresolved tests/test_run_service_ledger.py -k race
- 44-VALIDATION.md:60 -- unresolved tests/test_run_service_ledger.py -k "read_consumed_ids or link"
- 44-VALIDATION.md:62 -- unresolved tests/test_run_service_resume.py -k failed_then_new_request
- 44-VALIDATION.md:63 -- unresolved tests/test_run_service_resume.py -k order
- 44-VALIDATION.md:65 -- unresolved tests/test_run_service_resume.py -k authorization_refused

### 45-VALIDATION.md (4 gaps)

- 45-VALIDATION.md:45 -- no test reference
- 45-VALIDATION.md:59 -- no test reference
- 45-VALIDATION.md:60 -- no test reference
- 45-VALIDATION.md:61 -- no test reference

### 46-VALIDATION.md (10 gaps)

- 46-VALIDATION.md:46 -- unresolved ::test_every_figure_traces_to_its_source
- 46-VALIDATION.md:47 -- unresolved ::test_the_packet_carries_no_ruling_and_no_unmeasured_figure
- 46-VALIDATION.md:48 -- unresolved ::test_every_quote_block_equals_its_source
- 46-VALIDATION.md:49 -- unresolved ::test_the_debt_section_separates_ruled_asked_and_listed
- 46-VALIDATION.md:51 -- unresolved ::test_the_gate_fails_unperformed_and_passes_only_on_a_relayed_answer
- 46-VALIDATION.md:52 -- unresolved ::test_checkpoint_record_is_the_skeleton_or_a_ruled_form_of_it
- 46-VALIDATION.md:53 -- unresolved ::test_apply_answers_refuses_what_it_cannot_store
- 46-VALIDATION.md:54 -- unresolved -k load_bearing
- 46-VALIDATION.md:55 -- unresolved ::test_claude_md_is_unchanged_over_committed_trees
- 46-VALIDATION.md:57 -- unresolved ::test_no_answer_value_starts_a_run

## Stale green

- 40-VALIDATION.md:57
- 40-VALIDATION.md:58
- 40-VALIDATION.md:65
- 40-VALIDATION.md:66
- 40-VALIDATION.md:67
- 40-VALIDATION.md:68
- 40-VALIDATION.md:72
- 40-VALIDATION.md:73
- 40-VALIDATION.md:75
- 40-VALIDATION.md:76

## Flags

- 40-VALIDATION.md: nyquist_compliant false, wave_0_complete false; gaps 10; ledger row 4 sets the flags: no; after --apply: unchanged
- 41-VALIDATION.md: nyquist_compliant false, wave_0_complete false; gaps 0; ledger row 4 sets the flags: yes; after --apply: set true where false
- 42-VALIDATION.md: nyquist_compliant false, wave_0_complete false; gaps 0; ledger row 4 sets the flags: yes; after --apply: set true where false
- 43-VALIDATION.md: nyquist_compliant true, wave_0_complete false; gaps 2; ledger row 4 sets the flags: no; after --apply: unchanged
- 44-VALIDATION.md: nyquist_compliant false, wave_0_complete false; gaps 7; ledger row 4 sets the flags: no; after --apply: unchanged
- 45-VALIDATION.md: nyquist_compliant true, wave_0_complete false; gaps 4; ledger row 4 sets the flags: no; after --apply: unchanged
- 46-VALIDATION.md: nyquist_compliant true, wave_0_complete false; gaps 10; ledger row 4 sets the flags: no; after --apply: unchanged

## Boxes

- 40-VALIDATION.md:84 (Wave 0 Requirements) - [x] -- unchanged -- already ticked
- 40-VALIDATION.md:85 (Wave 0 Requirements) - [x] -- unchanged -- already ticked
- 40-VALIDATION.md:86 (Wave 0 Requirements) - [x] -- unchanged -- already ticked
- 40-VALIDATION.md:87 (Wave 0 Requirements) - [x] -- unchanged -- already ticked
- 40-VALIDATION.md:88 (Wave 0 Requirements) - [x] -- unchanged -- already ticked
- 40-VALIDATION.md:103 (Validation Sign-Off) - [ ] -- unchanged -- a sign-off box ledger row 3 does not name
- 40-VALIDATION.md:104 (Validation Sign-Off) - [ ] -- unchanged -- a sign-off box ledger row 3 does not name
- 40-VALIDATION.md:105 (Validation Sign-Off) - [ ] -- unchanged -- a sign-off box ledger row 3 does not name
- 40-VALIDATION.md:106 (Validation Sign-Off) - [ ] -- unchanged -- a sign-off box ledger row 3 does not name
- 40-VALIDATION.md:107 (Validation Sign-Off) - [ ] -- unchanged -- a sign-off box ledger row 3 does not name
- 40-VALIDATION.md:108 (Validation Sign-Off) - [ ] -- unchanged -- ledger row 4 does not set the flags in this file
- 41-VALIDATION.md:65 (Wave 0 Requirements) - [ ] -- unchanged -- names no test file and no test
- 41-VALIDATION.md:66 (Wave 0 Requirements) - [ ] -- unchanged -- names no test file and no test
- 41-VALIDATION.md:79 (Validation Sign-Off) - [ ] -- unchanged -- a sign-off box ledger row 3 does not name
- 41-VALIDATION.md:80 (Validation Sign-Off) - [ ] -- unchanged -- a sign-off box ledger row 3 does not name
- 41-VALIDATION.md:81 (Validation Sign-Off) - [ ] -- unchanged -- a sign-off box ledger row 3 does not name
- 41-VALIDATION.md:82 (Validation Sign-Off) - [ ] -- unchanged -- a sign-off box ledger row 3 does not name
- 41-VALIDATION.md:83 (Validation Sign-Off) - [ ] -- unchanged -- a sign-off box ledger row 3 does not name
- 41-VALIDATION.md:84 (Validation Sign-Off) - [ ] -- ticked -- ledger row 4 sets the flags in this file
- 42-VALIDATION.md:59 (Wave 0 Requirements) - [ ] -- ticked -- every named test file and test has PASSED nodes and no FAILED
- 42-VALIDATION.md:60 (Wave 0 Requirements) - [ ] -- ticked -- every named test file and test has PASSED nodes and no FAILED
- 42-VALIDATION.md:61 (Wave 0 Requirements) - [ ] -- ticked -- every named test file and test has PASSED nodes and no FAILED
- 42-VALIDATION.md:62 (Wave 0 Requirements) - [ ] -- ticked -- every named test file and test has PASSED nodes and no FAILED
- 42-VALIDATION.md:63 (Wave 0 Requirements) - [ ] -- ticked -- every named test file and test has PASSED nodes and no FAILED
- 42-VALIDATION.md:64 (Wave 0 Requirements) - [ ] -- ticked -- every named test file and test has PASSED nodes and no FAILED
- 42-VALIDATION.md:65 (Wave 0 Requirements) - [ ] -- unchanged -- names no test file and no test
- 42-VALIDATION.md:79 (Validation Sign-Off) - [ ] -- unchanged -- a sign-off box ledger row 3 does not name
- 42-VALIDATION.md:80 (Validation Sign-Off) - [ ] -- unchanged -- a sign-off box ledger row 3 does not name
- 42-VALIDATION.md:81 (Validation Sign-Off) - [ ] -- unchanged -- a sign-off box ledger row 3 does not name
- 42-VALIDATION.md:82 (Validation Sign-Off) - [ ] -- unchanged -- a sign-off box ledger row 3 does not name
- 42-VALIDATION.md:83 (Validation Sign-Off) - [ ] -- unchanged -- a sign-off box ledger row 3 does not name
- 42-VALIDATION.md:84 (Validation Sign-Off) - [ ] -- ticked -- ledger row 4 sets the flags in this file
- 43-VALIDATION.md:83 (Wave 0 Requirements) - [ ] -- ticked -- every named test file and test has PASSED nodes and no FAILED
- 43-VALIDATION.md:84 (Wave 0 Requirements) - [ ] -- ticked -- every named test file and test has PASSED nodes and no FAILED
- 43-VALIDATION.md:85 (Wave 0 Requirements) - [ ] -- ticked -- every named test file and test has PASSED nodes and no FAILED
- 43-VALIDATION.md:86 (Wave 0 Requirements) - [ ] -- ticked -- every named test file and test has PASSED nodes and no FAILED
- 43-VALIDATION.md:87 (Wave 0 Requirements) - [ ] -- ticked -- every named test file and test has PASSED nodes and no FAILED
- 43-VALIDATION.md:88 (Wave 0 Requirements) - [ ] -- ticked -- every named test file and test has PASSED nodes and no FAILED
- 43-VALIDATION.md:89 (Wave 0 Requirements) - [ ] -- unchanged -- names no test file and no test
- 43-VALIDATION.md:90 (Wave 0 Requirements) - [ ] -- unchanged -- names no test file and no test
- 43-VALIDATION.md:102 (Validation Sign-Off) - [x] -- unchanged -- already ticked
- 43-VALIDATION.md:103 (Validation Sign-Off) - [x] -- unchanged -- already ticked
- 43-VALIDATION.md:104 (Validation Sign-Off) - [ ] -- unchanged -- a sign-off box ledger row 3 does not name
- 43-VALIDATION.md:105 (Validation Sign-Off) - [x] -- unchanged -- already ticked
- 43-VALIDATION.md:106 (Validation Sign-Off) - [x] -- unchanged -- already ticked
- 43-VALIDATION.md:107 (Validation Sign-Off) - [x] -- unchanged -- already ticked
- 44-VALIDATION.md:83 (Wave 0 Requirements) - [ ] -- ticked -- every named test file and test has PASSED nodes and no FAILED
- 44-VALIDATION.md:84 (Wave 0 Requirements) - [ ] -- ticked -- every named test file and test has PASSED nodes and no FAILED
- 44-VALIDATION.md:85 (Wave 0 Requirements) - [ ] -- ticked -- every named test file and test has PASSED nodes and no FAILED
- 44-VALIDATION.md:86 (Wave 0 Requirements) - [ ] -- ticked -- every named test file and test has PASSED nodes and no FAILED
- 44-VALIDATION.md:87 (Wave 0 Requirements) - [ ] -- ticked -- every named test file and test has PASSED nodes and no FAILED
- 44-VALIDATION.md:88 (Wave 0 Requirements) - [ ] -- ticked -- every named test file and test has PASSED nodes and no FAILED
- 44-VALIDATION.md:89 (Wave 0 Requirements) - [ ] -- ticked -- every named test file and test has PASSED nodes and no FAILED
- 44-VALIDATION.md:90 (Wave 0 Requirements) - [ ] -- unchanged -- names no test file and no test
- 44-VALIDATION.md:105 (Validation Sign-Off) - [ ] -- unchanged -- a sign-off box ledger row 3 does not name
- 44-VALIDATION.md:106 (Validation Sign-Off) - [ ] -- unchanged -- a sign-off box ledger row 3 does not name
- 44-VALIDATION.md:107 (Validation Sign-Off) - [ ] -- unchanged -- a sign-off box ledger row 3 does not name
- 44-VALIDATION.md:108 (Validation Sign-Off) - [ ] -- unchanged -- a sign-off box ledger row 3 does not name
- 44-VALIDATION.md:109 (Validation Sign-Off) - [ ] -- unchanged -- a sign-off box ledger row 3 does not name
- 44-VALIDATION.md:110 (Validation Sign-Off) - [ ] -- unchanged -- ledger row 4 does not set the flags in this file
- 45-VALIDATION.md:70 (Wave 0 Requirements) - [ ] -- ticked -- every named test file and test has PASSED nodes and no FAILED
- 45-VALIDATION.md:71 (Wave 0 Requirements) - [ ] -- ticked -- every named test file and test has PASSED nodes and no FAILED
- 45-VALIDATION.md:72 (Wave 0 Requirements) - [ ] -- unchanged -- names no test file and no test
- 45-VALIDATION.md:73 (Wave 0 Requirements) - [ ] -- unchanged -- names no test file and no test
- 45-VALIDATION.md:74 (Wave 0 Requirements) - [ ] -- unchanged -- names no test file and no test
- 45-VALIDATION.md:75 (Wave 0 Requirements) - [ ] -- unchanged -- names no test file and no test
- 45-VALIDATION.md:91 (Validation Sign-Off) - [ ] -- unchanged -- a sign-off box ledger row 3 does not name
- 45-VALIDATION.md:92 (Validation Sign-Off) - [ ] -- unchanged -- a sign-off box ledger row 3 does not name
- 45-VALIDATION.md:93 (Validation Sign-Off) - [ ] -- unchanged -- a sign-off box ledger row 3 does not name
- 45-VALIDATION.md:94 (Validation Sign-Off) - [ ] -- unchanged -- a sign-off box ledger row 3 does not name
- 45-VALIDATION.md:95 (Validation Sign-Off) - [ ] -- unchanged -- a sign-off box ledger row 3 does not name
- 45-VALIDATION.md:96 (Validation Sign-Off) - [ ] -- unchanged -- ledger row 4 does not set the flags in this file
- 46-VALIDATION.md:66 (Wave 0 Requirements) - [ ] -- unchanged -- names no test file and no test
- 46-VALIDATION.md:67 (Wave 0 Requirements) - [ ] -- ticked -- every named test file and test has PASSED nodes and no FAILED
- 46-VALIDATION.md:68 (Wave 0 Requirements) - [ ] -- unchanged -- names no test file and no test
- 46-VALIDATION.md:69 (Wave 0 Requirements) - [ ] -- unchanged -- names no test file and no test
- 46-VALIDATION.md:83 (Validation Sign-Off) - [ ] -- unchanged -- a sign-off box ledger row 3 does not name
- 46-VALIDATION.md:84 (Validation Sign-Off) - [ ] -- unchanged -- a sign-off box ledger row 3 does not name
- 46-VALIDATION.md:85 (Validation Sign-Off) - [ ] -- unchanged -- a sign-off box ledger row 3 does not name
- 46-VALIDATION.md:86 (Validation Sign-Off) - [ ] -- unchanged -- a sign-off box ledger row 3 does not name
- 46-VALIDATION.md:87 (Validation Sign-Off) - [ ] -- unchanged -- a sign-off box ledger row 3 does not name
- 46-VALIDATION.md:88 (Validation Sign-Off) - [ ] -- unchanged -- ledger row 4 does not set the flags in this file
