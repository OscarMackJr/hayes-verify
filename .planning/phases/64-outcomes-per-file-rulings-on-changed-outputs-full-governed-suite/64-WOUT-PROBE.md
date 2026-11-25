# Phase 64 -- WOUT off-tree probe record (64-04)

**Status.** Agent-written by the 64-04 executor. Every figure below was measured OFF-TREE, in the scratch
clone, and this record rules on nothing: it is input for the packet (64-05) and the developer's
checkpoint (64-06). No candidate, rewrite or probe file was written into the real tree. Off-tree reds
are never classified as outcomes without a real-tree run (64-RESEARCH.md Pitfall 7); the real-tree
runs of 64-07 and the full suite decide outcomes.

## Clone

- Made with `git clone -c core.autocrlf=false --no-hardlinks <repo root> "$SCRATCH/64-04-clone"`.
- Clone HEAD: `4fa1e2df69c9d12e1e1c45edee687e5ae7cc687e` (= PLAN_BASE `4fa1e2df69c9d12e1e1c45edee687e5ae7cc687e`): True.
- Candidate paths in the clone equal to their E63 bytes before any edit: True (15 paths).
- Wrapper line in probe A: `HAYES_VERIFY_FILE C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206\90c48cf3-93c1-445a-8963-9098809464c2\scratchpad\ph64\64-04-clone\src\hayes_verify\__init__.py`.
- Wrapper line in probe B: `HAYES_VERIFY_FILE C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206\90c48cf3-93c1-445a-8963-9098809464c2\scratchpad\ph64\64-04-clone\src\hayes_verify\__init__.py`.
- Probe A tree: every W edit of the draft applied with REGEN's `apply_edits` over the E63 bytes; W01
  and W02 written from `64-04-out`. Probe B tree: the same plus every N edit of `64-WOUT-EDITS.json`.

## Summary lines

- Probe A (all W): `11 failed, 188 passed, 2 errors in 191.11s (0:03:11)`
- Probe B (all W + all N): `3 failed, 196 passed, 2 errors in 202.07s (0:03:22)`

## Reds

Probe A, every red (12):

- `ERROR tests/test_demo3_fixture_run_goldens.py::test_committed_goldens_equal_a_fresh_run` -- FINDING: outside the expected set and not a named artifact. Its setup raises `hayes_verify.demo1a_applicability_resolution.ApplicabilityPreconditionError: ems_repository_root WindowsPath('C:/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/90c48cf3-93c1-445a-8963-9098809464c2/scratchpad/ph64/ems') is not a confirmed git toplevel`, the same no-EMS-sibling precondition as the Pitfall 7 artifact `test_verify_returns_the_set_view`; it reads no W candidate (it reproduces `docs/demo3/FIXTURE_RUN_PACKAGE.json`, which no edit touches). Off-tree only; not re-run in the real tree by this plan, and not an outcome
- `FAILED tests/test_ems_v2_output_regen.py::test_every_admitted_output_equals_a_fresh_regeneration` -- off-tree by construction (the clone holds edits but no 64-WOUT-RULINGS.md), not an outcome
- `FAILED tests/test_run_service_entry.py::test_a_clean_run_is_sealed_with_21_evaluated_rows` -- R64-02 node N01
- `FAILED tests/test_run_service_entry_sources.py::test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate[drop_every_platform_record]` -- R64-02 node N02
- `FAILED tests/test_run_service_entry_sources.py::test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate[drop_every_repository_record]` -- R64-02 node N03
- `FAILED tests/test_run_service_entry_sources.py::test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate[drop_the_first_record]` -- R64-02 node N04
- `FAILED tests/test_run_service_entry_sources.py::test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate[every_minimum_count_99]` -- R64-02 node N05
- `FAILED tests/test_run_service_replay.py::test_replay_reports_each_planted_difference` -- R64-02 node N06
- `FAILED tests/test_run_service_resume.py::test_verify_over_unbound_applicability_records_still_seals_failed` -- R64-02 node N07
- `ERROR tests/test_run_service_retained.py::test_verify_returns_the_set_view` -- clone artifact (Pitfall 7), not an outcome
- `FAILED tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs` -- P01 packet node (R63-04 / P1), expected red
- `FAILED tests/test_v62_closing_packet.py::test_the_committed_packet_passes_every_sweep` -- P01 packet node (R63-04 / P1), expected red

Probe B, every red (5):

- `ERROR tests/test_demo3_fixture_run_goldens.py::test_committed_goldens_equal_a_fresh_run` -- FINDING: outside the expected set and not a named artifact. Its setup raises `hayes_verify.demo1a_applicability_resolution.ApplicabilityPreconditionError: ems_repository_root WindowsPath('C:/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/90c48cf3-93c1-445a-8963-9098809464c2/scratchpad/ph64/ems') is not a confirmed git toplevel`, the same no-EMS-sibling precondition as the Pitfall 7 artifact `test_verify_returns_the_set_view`; it reads no W candidate (it reproduces `docs/demo3/FIXTURE_RUN_PACKAGE.json`, which no edit touches). Off-tree only; not re-run in the real tree by this plan, and not an outcome
- `FAILED tests/test_ems_v2_output_regen.py::test_every_admitted_output_equals_a_fresh_regeneration` -- off-tree by construction (the clone holds edits but no 64-WOUT-RULINGS.md), not an outcome
- `ERROR tests/test_run_service_retained.py::test_verify_returns_the_set_view` -- clone artifact (Pitfall 7), not an outcome
- `FAILED tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs` -- P01 packet node (R63-04 / P1), expected red
- `FAILED tests/test_v62_closing_packet.py::test_the_committed_packet_passes_every_sweep` -- P01 packet node (R63-04 / P1), expected red

## REGEN nodes (`tests/test_ems_v2_output_regen.py`)

`test_every_admitted_output_equals_a_fresh_regeneration` is red in both probes by construction: the
clone carries the edits but no `64-WOUT-RULINGS.md`, so its admitted set is empty and every edited
candidate differs from its E63 bytes. Every other REGEN node, including
`test_the_regeneration_does_not_depend_on_the_helper_modules_edits` over the edited helper modules
(its child asserts `hayes_verify` resolves under the clone's `src`), is measured here:

| REGEN node | Probe A | Probe B |
|---|---|---|
| `test_apply_refuses_an_edit_whose_old_line_is_not_at_its_line` | PASSED | PASSED |
| `test_duplicate_site_lines_are_edited_by_position` | PASSED | PASSED |
| `test_every_admitted_output_equals_a_fresh_regeneration` | FAILED | FAILED |
| `test_main_refuses_a_directory_inside_the_repository` | PASSED | PASSED |
| `test_the_admitted_set_is_read_from_an_answered_record` | PASSED | PASSED |
| `test_the_fresh_regeneration_check_is_load_bearing` | PASSED | PASSED |
| `test_the_generator_reads_no_site_constant` | PASSED | PASSED |
| `test_the_generator_runs_offline_through_the_run_service` | PASSED | PASSED |
| `test_the_regeneration_does_not_depend_on_the_helper_modules_edits` | PASSED | PASSED |
| `test_the_site_check_accepts_any_subset_of_applied_edits` | PASSED | PASSED |
| `test_the_site_table_excludes_the_same_literal_sites` | PASSED | PASSED |
| `test_two_regenerations_are_byte_identical` | PASSED | PASSED |

## Per-node table

The 98 R63-02 carried nodes, the 7 R64-02 nodes and the 2 P01 nodes. "Cleared by" lists the questions
whose `nodes` name the node (a node cleared only by a coupled set is named under each member).

| Node | Probe A | Probe B | Cleared by |
|---|---|---|---|
| `tests/test_run_service_command.py::test_every_bound_file_check_has_exactly_one_leg` | PASSED | PASSED | W09 |
| `tests/test_run_service_command.py::test_every_command_outcome_prints_one_json_envelope` | PASSED | PASSED | W09 |
| `tests/test_run_service_command.py::test_the_command_refuses_relative_paths_with_exit_35_and_writes_nothing` | PASSED | PASSED | W09 |
| `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows[20-terminal.json-after]` | PASSED | PASSED | W07 |
| `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows[21-0007-SEALED.json-before]` | PASSED | PASSED | W07 |
| `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows[22-0007-SEALED.json-after]` | PASSED | PASSED | W07 |
| `tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[assembly_changed]` | PASSED | PASSED | W07 |
| `tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[assembly_refused]` | PASSED | PASSED | W07 |
| `tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[bound_changed]` | PASSED | PASSED | W07 |
| `tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[finish]` | PASSED | PASSED | W07 |
| `tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[input]` | PASSED | PASSED | W07 |
| `tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[package_refused]` | PASSED | PASSED | W07 |
| `tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[race]` | PASSED | PASSED | W07 |
| `tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[raised]` | PASSED | PASSED | W07 |
| `tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[resume_auth]` | PASSED | PASSED | W07 |
| `tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[spent]` | PASSED | PASSED | W07 |
| `tests/test_run_service_crash_matrix.py::test_each_moved_run_opened_seal_site_is_load_bearing[resume]` | PASSED | PASSED | W07 |
| `tests/test_run_service_crash_matrix.py::test_every_extra_seal_write_boundary_has_two_rows` | PASSED | PASSED | W07 |
| `tests/test_run_service_crash_matrix.py::test_every_extra_seal_write_boundary_has_two_rows_with_the_tree_checked` | PASSED | PASSED | W07 |
| `tests/test_run_service_crash_matrix.py::test_every_seal_write_boundary_has_two_rows` | PASSED | PASSED | W07 |
| `tests/test_run_service_crash_matrix.py::test_every_verify_seal_write_boundary_has_two_rows` | PASSED | PASSED | W07 |
| `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[100-resume-0007-SEALED.json-after]` | PASSED | PASSED | W07 |
| `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[83-verify_failed-terminal.json-before]` | PASSED | PASSED | W07 |
| `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[87-resume-RSA-PHASE41-TEST-01.json-before]` | PASSED | PASSED | W07 |
| `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[96-resume-package.json-after]` | PASSED | PASSED | W07 |
| `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[97-resume-terminal.json-before]` | PASSED | PASSED | W07 |
| `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[98-resume-terminal.json-after]` | PASSED | PASSED | W07 |
| `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[99-resume-0007-SEALED.json-before]` | PASSED | PASSED | W07 |
| `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[100-resume-0007-SEALED.json-after]` | PASSED | PASSED | W07 |
| `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[83-verify_failed-terminal.json-before]` | PASSED | PASSED | W07 |
| `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[87-resume-RSA-PHASE41-TEST-01.json-before]` | PASSED | PASSED | W07 |
| `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[96-resume-package.json-after]` | PASSED | PASSED | W07 |
| `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[97-resume-terminal.json-before]` | PASSED | PASSED | W07 |
| `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[98-resume-terminal.json-after]` | PASSED | PASSED | W07 |
| `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[99-resume-0007-SEALED.json-before]` | PASSED | PASSED | W07 |
| `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows[61-finish-0007-SEALED.json-before]` | PASSED | PASSED | W07 |
| `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows[62-finish-0007-SEALED.json-after]` | PASSED | PASSED | W07 |
| `tests/test_run_service_crash_matrix.py::test_the_extra_seal_completeness_check_fires_when_the_seal_gains_a_publish[finish_blocked]` | PASSED | PASSED | W07 |
| `tests/test_run_service_crash_matrix.py::test_the_extra_seal_completeness_check_fires_when_the_seal_gains_a_publish[finish_failed]` | PASSED | PASSED | W07 |
| `tests/test_run_service_crash_matrix.py::test_the_extra_seal_completeness_check_fires_when_the_seal_gains_a_publish[resume]` | PASSED | PASSED | W07 |
| `tests/test_run_service_crash_matrix.py::test_the_extra_seal_completeness_check_fires_when_the_seal_gains_a_publish[verify_failed]` | PASSED | PASSED | W07 |
| `tests/test_run_service_crash_matrix.py::test_the_fresh_failed_completeness_check_fires_when_the_seal_gains_a_publish[assembly_changed]` | PASSED | PASSED | W07 |
| `tests/test_run_service_crash_matrix.py::test_the_fresh_failed_completeness_check_fires_when_the_seal_gains_a_publish[assembly_refused]` | PASSED | PASSED | W07 |
| `tests/test_run_service_crash_matrix.py::test_the_fresh_failed_completeness_check_fires_when_the_seal_gains_a_publish[bound_changed]` | PASSED | PASSED | W07 |
| `tests/test_run_service_crash_matrix.py::test_the_fresh_failed_completeness_check_fires_when_the_seal_gains_a_publish[package_refused]` | PASSED | PASSED | W07 |
| `tests/test_run_service_crash_matrix.py::test_the_fresh_failed_completeness_check_fires_when_the_seal_gains_a_publish[raised]` | PASSED | PASSED | W07 |
| `tests/test_run_service_crash_matrix.py::test_the_seal_completeness_check_fires_when_the_seal_gains_a_publish[finish]` | PASSED | PASSED | W07 |
| `tests/test_run_service_crash_matrix.py::test_the_seal_completeness_check_fires_when_the_seal_gains_a_publish[input]` | PASSED | PASSED | W07 |
| `tests/test_run_service_crash_matrix.py::test_the_seal_completeness_check_fires_when_the_seal_gains_a_publish[race]` | PASSED | PASSED | W07 |
| `tests/test_run_service_crash_matrix.py::test_the_seal_completeness_check_fires_when_the_seal_gains_a_publish[resume_auth]` | PASSED | PASSED | W07 |
| `tests/test_run_service_crash_matrix.py::test_the_seal_completeness_check_fires_when_the_seal_gains_a_publish[spent]` | PASSED | PASSED | W07 |
| `tests/test_run_service_crash_matrix.py::test_the_verify_completeness_check_fires_when_the_seal_gains_a_publish` | PASSED | PASSED | W07 |
| `tests/test_run_service_crash_matrix.py::test_verify_matrix_rows[41-verify-terminal.json-before]` | PASSED | PASSED | W07 |
| `tests/test_run_service_crash_matrix.py::test_verify_matrix_rows[42-verify-terminal.json-after]` | PASSED | PASSED | W07 |
| `tests/test_run_service_crash_matrix.py::test_verify_matrix_rows[43-verify-0007-SEALED.json-before]` | PASSED | PASSED | W07 |
| `tests/test_run_service_crash_matrix.py::test_verify_matrix_rows[44-verify-0007-SEALED.json-after]` | PASSED | PASSED | W07 |
| `tests/test_run_service_duplicate.py::test_a_duplicate_of_a_sealed_run_returns_the_existing_record` | PASSED | PASSED | W12 |
| `tests/test_run_service_entry.py::test_a_clean_run_is_sealed_with_21_evaluated_rows` | FAILED | PASSED | N01 |
| `tests/test_run_service_entry.py::test_a_sealed_builder_refusal_leaves_no_package_beside_a_failed_record` | PASSED | PASSED | W01, W03 |
| `tests/test_run_service_entry.py::test_a_second_seal_is_refused` | PASSED | PASSED | W03 |
| `tests/test_run_service_entry.py::test_the_bound_file_recheck_is_load_bearing` | PASSED | PASSED | W03 |
| `tests/test_run_service_entry.py::test_the_document_bindings_check_is_load_bearing` | PASSED | PASSED | W03 |
| `tests/test_run_service_entry.py::test_the_pre_run_applicability_check_is_load_bearing` | PASSED | PASSED | W03 |
| `tests/test_run_service_entry.py::test_the_run_bound_file_check_has_one_load_bearing_leg` | PASSED | PASSED | W03 |
| `tests/test_run_service_entry_sources.py::test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate[drop_every_platform_record]` | FAILED | PASSED | N02 |
| `tests/test_run_service_entry_sources.py::test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate[drop_every_repository_record]` | FAILED | PASSED | N03 |
| `tests/test_run_service_entry_sources.py::test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate[drop_the_first_record]` | FAILED | PASSED | N04 |
| `tests/test_run_service_entry_sources.py::test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate[every_minimum_count_99]` | FAILED | PASSED | N05 |
| `tests/test_run_service_ledger.py::test_a_run_publishes_its_ledger_record_before_consumed` | PASSED | PASSED | W13 |
| `tests/test_run_service_replay.py::test_a_sealed_run_replays_byte_for_byte` | PASSED | PASSED | W01, W02, W04 |
| `tests/test_run_service_replay.py::test_replay_reports_each_planted_difference` | FAILED | PASSED | N06 |
| `tests/test_run_service_replay.py::test_the_sealed_replay_bound_file_check_is_load_bearing` | PASSED | PASSED | W04 |
| `tests/test_run_service_resume.py::test_a_durable_package_is_verified_by_rebuilding_and_sealed` | PASSED | PASSED | W01, W05 |
| `tests/test_run_service_resume.py::test_a_failure_in_each_existing_run_seal_is_never_recoded_raised[verify_sealed]` | PASSED | PASSED | W01, W05 |
| `tests/test_run_service_resume.py::test_no_recovery_path_writes_a_second_package_or_rewrites_a_record` | PASSED | PASSED | W01, W05 |
| `tests/test_run_service_resume.py::test_verify_over_a_different_corpus_refuses_and_leaves_the_run_open` | PASSED | PASSED | W01, W05 |
| `tests/test_run_service_resume.py::test_verify_over_a_missing_fixture_directory_refuses_and_leaves_the_run_open` | PASSED | PASSED | W01, W05 |
| `tests/test_run_service_resume.py::test_verify_over_a_wrong_fixture_directory_refuses_and_leaves_the_run_open` | PASSED | PASSED | W01, W05 |
| `tests/test_run_service_resume.py::test_verify_over_bound_file_drift_refuses_at_34_and_leaves_the_run_open` | PASSED | PASSED | W01, W05 |
| `tests/test_run_service_retained_entry.py::test_a_retained_replay_seals_over_the_materialised_manifest` | PASSED | PASSED | W11 |
| `tests/test_run_service_retained_entry.py::test_the_stage_two_swap_is_load_bearing` | PASSED | PASSED | W11 |
| `tests/test_run_service_retained_gaps.py::test_the_rebuild_target_backstop_is_load_bearing` | PASSED | PASSED | W06 |
| `tests/test_run_service_retained_gaps.py::test_the_rebuild_target_recheck_is_load_bearing` | PASSED | PASSED | W06 |
| `tests/test_run_service_retained_gaps.py::test_the_retained_alias_refusal_is_load_bearing` | PASSED | PASSED | W06 |
| `tests/test_run_service_retained_gaps.py::test_the_stage_two_target_recheck_is_load_bearing` | PASSED | PASSED | W06 |
| `tests/test_run_service_retained_gaps.py::test_verify_with_a_set_for_a_fixture_only_run_refuses_and_leaves_the_run_open` | PASSED | PASSED | W01, W06 |
| `tests/test_run_service_retained_gaps_two.py::test_source_names_retained_is_load_bearing` | PASSED | PASSED | W14 |
| `tests/test_run_service_retained_recovery.py::test_a_retained_run_rebuilds_through_the_uncounted_seam` | PASSED | PASSED | W10 |
| `tests/test_run_service_retained_recovery.py::test_drift_names_the_retained_set_digest` | PASSED | PASSED | W10 |
| `tests/test_run_service_retained_recovery.py::test_verify_with_another_retained_set_refuses_and_leaves_the_run_open` | PASSED | PASSED | W10 |
| `tests/test_run_service_retained_seal.py::test_a_fixture_only_binding_refusal_replays_as_stop_differs` | PASSED | PASSED | W08 |
| `tests/test_run_service_retained_seal.py::test_a_fixture_only_seal_is_unchanged` | PASSED | PASSED | W08 |
| `tests/test_run_service_retained_seal.py::test_a_package_whose_retained_binding_differs_is_failed` | PASSED | PASSED | W08 |
| `tests/test_run_service_retained_seal.py::test_a_retained_binding_refusal_leaves_no_package_beside_its_record` | PASSED | PASSED | W08 |
| `tests/test_run_service_retained_seal.py::test_an_inner_document_without_the_outer_record_is_refused` | PASSED | PASSED | W08 |
| `tests/test_run_service_retained_seal.py::test_the_next_invocation_after_an_outer_record_refusal_is_a_failed_duplicate` | PASSED | PASSED | W08 |
| `tests/test_run_service_retained_seal.py::test_the_outer_record_check_is_load_bearing` | PASSED | PASSED | W08 |
| `tests/test_run_service_retained_seal.py::test_the_pre_publish_binding_check_is_load_bearing` | PASSED | PASSED | W08 |
| `tests/test_run_service_resume.py::test_verify_over_unbound_applicability_records_still_seals_failed` | FAILED | PASSED | N07 |
| `tests/test_v62_closing_packet.py::test_the_committed_packet_passes_every_sweep` | FAILED | FAILED | P01 |
| `tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs` | FAILED | FAILED | P01 |

## R64-02: measured N outcomes and the proposed rewrites

Each rewrite is a PROPOSAL for the developer's ruling (R64-02, R64-06), not a decision. Every expected
value in a rewrite was read from the code path in the clone (scenario run, value read), never from an
assertion message. The diff sha256 is the sha256 of the UTF-8 bytes of the unified diff (difflib,
3 lines of context, `a/`/`b/` headers) of the file's E63 bytes against the E63 bytes with only that
question's edits applied: the fenced text below plus one final LF.

### N01 -- `tests/test_run_service_entry.py::test_a_clean_run_is_sealed_with_21_evaluated_rows`

- Probe A (all W, no rewrite): FAILED. Probe B (with the rewrite): PASSED.
- Measured clean run: terminal state SEALED, 21 rows, condition types ['NoneType', 'dict'], checker [].
- Measured outcome multiset: ('EVALUATED', 'HUMAN_REVIEW_REQUIRED', 'PRESENCE_OBSERVED_HUMAN_REVIEW') x6; ('EVALUATED', 'PASS', None) x10; ('EVALUATED', 'UNSUPPORTED', 'CTRL_033_UNSUPPORTED_BY_DESIGN_RULED') x1; ('EVALUATED', 'UNSUPPORTED', 'EMS_ISSUED_RECORD_ONLY') x1; ('EVALUATED', 'UNSUPPORTED', 'OWNER_ISSUED_RECORD_ONLY') x2; ('EVALUATED', 'UNSUPPORTED', 'SHAPE_UNKNOWN') x1.
- Edits: 1, at lines 577 of `tests/test_run_service_entry.py` (E63).
- Diff sha256: `bdf7a12ad43a02b04bf862ce50b73580f0fc44393782e7200bb5e13460502971` (1350 B).

```diff
--- a/tests/test_run_service_entry.py
+++ b/tests/test_run_service_entry.py
@@ -574,10 +574,22 @@
     assert state["names"] == SEALED_EVENT_NAMES
     rows = state["record"]["control_accounting"]
     assert len(rows) == 21
-    assert {
-        (row["accounting_state"], row["outcome"], row["unresolved_condition"]["condition_code"])
-        for row in rows
-    } == {("EVALUATED", "UNSUPPORTED", "EVALUATOR_NOT_INVOKED")}
+    # R64-02 (N01): with the 2.0.3 records every control reaches its evaluator; the outcome
+    # multiset below was measured from the clean run.
+    counts: dict[tuple, int] = {}
+    for row in rows:
+        condition = row["unresolved_condition"]
+        code = None if condition is None else condition["condition_code"]
+        key = (row["accounting_state"], row["outcome"], code)
+        counts[key] = counts.get(key, 0) + 1
+    assert counts == {
+        ("EVALUATED", "HUMAN_REVIEW_REQUIRED", "PRESENCE_OBSERVED_HUMAN_REVIEW"): 6,
+        ("EVALUATED", "PASS", None): 10,
+        ("EVALUATED", "UNSUPPORTED", "CTRL_033_UNSUPPORTED_BY_DESIGN_RULED"): 1,
+        ("EVALUATED", "UNSUPPORTED", "EMS_ISSUED_RECORD_ONLY"): 1,
+        ("EVALUATED", "UNSUPPORTED", "OWNER_ISSUED_RECORD_ONLY"): 2,
+        ("EVALUATED", "UNSUPPORTED", "SHAPE_UNKNOWN"): 1,
+    }, counts
     assert _checker(state) == ()
 
 
```

### N02 -- `tests/test_run_service_entry_sources.py::test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate[drop_every_platform_record]`

- Probe A (all W, no rewrite): FAILED. Probe B (with the rewrite): PASSED.
- Plant `drop_every_platform_record`: measured terminal state SEALED (exit 0), 21 rows, accounting ['EVALUATED'].
- Measured outcome multiset: ('EVALUATED', 'HUMAN_REVIEW_REQUIRED', 'PRESENCE_OBSERVED_HUMAN_REVIEW') x5; ('EVALUATED', 'PASS', None) x9; ('EVALUATED', 'UNSUPPORTED', 'CTRL_033_UNSUPPORTED_BY_DESIGN_RULED') x1; ('EVALUATED', 'UNSUPPORTED', 'EMS_ISSUED_RECORD_ONLY') x1; ('EVALUATED', 'UNSUPPORTED', 'EVIDENCE_MISSING') x2; ('EVALUATED', 'UNSUPPORTED', 'OWNER_ISSUED_RECORD_ONLY') x2; ('EVALUATED', 'UNSUPPORTED', 'SHAPE_UNKNOWN') x1.
- Rows that differ from the clean run: 2 (EMS-CTRL-022 ('PASS', None) -> ('UNSUPPORTED', 'EVIDENCE_MISSING'), EMS-CTRL-042 ('HUMAN_REVIEW_REQUIRED', 'PRESENCE_OBSERVED_HUMAN_REVIEW') -> ('UNSUPPORTED', 'EVIDENCE_MISSING')).
- Measured package sha256 `cea706bb6504c2feea7c7d9a87f16ba2d5bb6176e27ab7335887ec1fcff2ca07` (E63 PLANT_DIGESTS `0f2f19f494a2d61aebb13074d598cb5ff5b0e070c4dce5e123d9806af83b0e7e`); corpus sha256 `13105fed76cbfe944a9a4acdf44058a55ab832f97f0e83096b73e4f656eaff1d` (unchanged at E63: True).
- Design (agent reading): the four params share one test body, and 64-01 § Common requires disjoint ranges across all questions, so each rewrite is a self-contained branch inserted after a different anchor line of the body (N02 after `record = ...`, N03 after the SEALED assert, N04 after `rows = ...`, N05 after `len(rows) == 21`) plus its own PLANT_DIGESTS line. `CLEAN_DIGESTS` (:91) is left unchanged: the branch reads the committed golden directly for the negative control.
- Edits: 2, at lines 78, 213 of `tests/test_run_service_entry_sources.py` (E63).
- Diff sha256: `cc64ec1a8d580dc12c9dcb34fbfea77bfa10b4b744592864a5e18259cf6f21e9` (2693 B).

```diff
--- a/tests/test_run_service_entry_sources.py
+++ b/tests/test_run_service_entry_sources.py
@@ -75,7 +75,7 @@
         "ce099e92f38dce9c11233dd6e8ce39184f09092951768f471161a77f592dcf15",
     ),
     "drop_every_platform_record": (
-        "0f2f19f494a2d61aebb13074d598cb5ff5b0e070c4dce5e123d9806af83b0e7e",
+        "cea706bb6504c2feea7c7d9a87f16ba2d5bb6176e27ab7335887ec1fcff2ca07",
         "13105fed76cbfe944a9a4acdf44058a55ab832f97f0e83096b73e4f656eaff1d",
     ),
     "drop_the_first_record": (
@@ -211,6 +211,35 @@
     assert envelope["terminal_state"] == "SEALED", envelope
     assert entry.exit_code_of(envelope) == 0
     record = _sealed_state(store_root, repository_root, envelope["run_id"])["record"]
+    if plant == "drop_every_platform_record":
+        # R64-02 (N02): under the 2.0.3 records the gate no longer masks this plant;
+        # its rows are evaluated, and the outcomes below were measured from the run.
+        rows = record["control_accounting"]
+        counts: dict[tuple, int] = {}
+        for row in rows:
+            condition = row["unresolved_condition"]
+            code = None if condition is None else condition["condition_code"]
+            key = (row["accounting_state"], row["outcome"], code)
+            counts[key] = counts.get(key, 0) + 1
+        assert counts == {
+            ("EVALUATED", "HUMAN_REVIEW_REQUIRED", "PRESENCE_OBSERVED_HUMAN_REVIEW"): 5,
+            ("EVALUATED", "PASS", None): 9,
+            ("EVALUATED", "UNSUPPORTED", "CTRL_033_UNSUPPORTED_BY_DESIGN_RULED"): 1,
+            ("EVALUATED", "UNSUPPORTED", "EMS_ISSUED_RECORD_ONLY"): 1,
+            ("EVALUATED", "UNSUPPORTED", "EVIDENCE_MISSING"): 2,
+            ("EVALUATED", "UNSUPPORTED", "OWNER_ISSUED_RECORD_ONLY"): 2,
+            ("EVALUATED", "UNSUPPORTED", "SHAPE_UNKNOWN"): 1,
+        }, counts
+        package_bytes = _sealed_state(store_root, repository_root, envelope["run_id"])["package"]
+        corpus_sha256 = json.loads(package_bytes)["bindings"]["fixture_corpus_sha256"]
+        assert (envelope["package_sha256"], corpus_sha256) == PLANT_DIGESTS[plant], plant
+        fresh = fixture_run.load_fixture(directory)
+        assert corpus_sha256 == fixture_run.fixture_corpus_sha256(fresh)
+        # The committed clean package golden is the negative control on both digests.
+        golden = PACKAGE_GOLDEN_PATH.read_bytes()
+        assert envelope["package_sha256"] != hashlib.sha256(golden).hexdigest(), plant
+        assert corpus_sha256 != json.loads(golden)["bindings"]["fixture_corpus_sha256"]
+        return
     assert record["terminal_state"] == "SEALED"
     rows = record["control_accounting"]
     assert len(rows) == 21
```

### N03 -- `tests/test_run_service_entry_sources.py::test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate[drop_every_repository_record]`

- Probe A (all W, no rewrite): FAILED. Probe B (with the rewrite): PASSED.
- Plant `drop_every_repository_record`: measured terminal state SEALED (exit 0), 21 rows, accounting ['EVALUATED'].
- Measured outcome multiset: ('EVALUATED', 'HUMAN_REVIEW_REQUIRED', 'PRESENCE_OBSERVED_HUMAN_REVIEW') x1; ('EVALUATED', 'PASS', None) x1; ('EVALUATED', 'UNSUPPORTED', 'EMS_ISSUED_RECORD_ONLY') x1; ('EVALUATED', 'UNSUPPORTED', 'EVIDENCE_MISSING') x15; ('EVALUATED', 'UNSUPPORTED', 'OWNER_ISSUED_RECORD_ONLY') x2; ('EVALUATED', 'UNSUPPORTED', 'SHAPE_UNKNOWN') x1.
- Rows that differ from the clean run: 15 (EMS-CTRL-009 ('PASS', None) -> ('UNSUPPORTED', 'EVIDENCE_MISSING'), EMS-CTRL-010 ('PASS', None) -> ('UNSUPPORTED', 'EVIDENCE_MISSING'), EMS-CTRL-011 ('HUMAN_REVIEW_REQUIRED', 'PRESENCE_OBSERVED_HUMAN_REVIEW') -> ('UNSUPPORTED', 'EVIDENCE_MISSING'), EMS-CTRL-012 ('PASS', None) -> ('UNSUPPORTED', 'EVIDENCE_MISSING'), EMS-CTRL-013 ('PASS', None) -> ('UNSUPPORTED', 'EVIDENCE_MISSING'), EMS-CTRL-014 ('PASS', None) -> ('UNSUPPORTED', 'EVIDENCE_MISSING'), ...).
- Measured package sha256 `ea731681c62147a9d0b1ceea491203ada478057c25f533f4d801aeb0e0226d80` (E63 PLANT_DIGESTS `af33f8263b81acc0e0dc729d05d97607b70587062f5012f4fe511b90fee8a2da`); corpus sha256 `ce099e92f38dce9c11233dd6e8ce39184f09092951768f471161a77f592dcf15` (unchanged at E63: True).
- Design (agent reading): the four params share one test body, and 64-01 § Common requires disjoint ranges across all questions, so each rewrite is a self-contained branch inserted after a different anchor line of the body (N02 after `record = ...`, N03 after the SEALED assert, N04 after `rows = ...`, N05 after `len(rows) == 21`) plus its own PLANT_DIGESTS line. `CLEAN_DIGESTS` (:91) is left unchanged: the branch reads the committed golden directly for the negative control.
- Edits: 2, at lines 74, 214 of `tests/test_run_service_entry_sources.py` (E63).
- Diff sha256: `ad685f62bbad1646794361b89bf1b8033721a3de7e0bca719ddba791a91fa703` (2620 B).

```diff
--- a/tests/test_run_service_entry_sources.py
+++ b/tests/test_run_service_entry_sources.py
@@ -71,7 +71,7 @@
 # pre-registered at planning (43-08-PLAN.md), and the clean run's pair.
 PLANT_DIGESTS: Final[dict[str, tuple[str, str]]] = {
     "drop_every_repository_record": (
-        "af33f8263b81acc0e0dc729d05d97607b70587062f5012f4fe511b90fee8a2da",
+        "ea731681c62147a9d0b1ceea491203ada478057c25f533f4d801aeb0e0226d80",
         "ce099e92f38dce9c11233dd6e8ce39184f09092951768f471161a77f592dcf15",
     ),
     "drop_every_platform_record": (
@@ -212,6 +212,34 @@
     assert entry.exit_code_of(envelope) == 0
     record = _sealed_state(store_root, repository_root, envelope["run_id"])["record"]
     assert record["terminal_state"] == "SEALED"
+    if plant == "drop_every_repository_record":
+        # R64-02 (N03): under the 2.0.3 records the gate no longer masks this plant;
+        # its rows are evaluated, and the outcomes below were measured from the run.
+        rows = record["control_accounting"]
+        counts: dict[tuple, int] = {}
+        for row in rows:
+            condition = row["unresolved_condition"]
+            code = None if condition is None else condition["condition_code"]
+            key = (row["accounting_state"], row["outcome"], code)
+            counts[key] = counts.get(key, 0) + 1
+        assert counts == {
+            ("EVALUATED", "HUMAN_REVIEW_REQUIRED", "PRESENCE_OBSERVED_HUMAN_REVIEW"): 1,
+            ("EVALUATED", "PASS", None): 1,
+            ("EVALUATED", "UNSUPPORTED", "EMS_ISSUED_RECORD_ONLY"): 1,
+            ("EVALUATED", "UNSUPPORTED", "EVIDENCE_MISSING"): 15,
+            ("EVALUATED", "UNSUPPORTED", "OWNER_ISSUED_RECORD_ONLY"): 2,
+            ("EVALUATED", "UNSUPPORTED", "SHAPE_UNKNOWN"): 1,
+        }, counts
+        package_bytes = _sealed_state(store_root, repository_root, envelope["run_id"])["package"]
+        corpus_sha256 = json.loads(package_bytes)["bindings"]["fixture_corpus_sha256"]
+        assert (envelope["package_sha256"], corpus_sha256) == PLANT_DIGESTS[plant], plant
+        fresh = fixture_run.load_fixture(directory)
+        assert corpus_sha256 == fixture_run.fixture_corpus_sha256(fresh)
+        # The committed clean package golden is the negative control on both digests.
+        golden = PACKAGE_GOLDEN_PATH.read_bytes()
+        assert envelope["package_sha256"] != hashlib.sha256(golden).hexdigest(), plant
+        assert corpus_sha256 != json.loads(golden)["bindings"]["fixture_corpus_sha256"]
+        return
     rows = record["control_accounting"]
     assert len(rows) == 21
     for row in rows:
```

### N04 -- `tests/test_run_service_entry_sources.py::test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate[drop_the_first_record]`

- Probe A (all W, no rewrite): FAILED. Probe B (with the rewrite): PASSED.
- Plant `drop_the_first_record`: measured terminal state SEALED (exit 0), 21 rows, accounting ['EVALUATED'].
- Measured outcome multiset: ('EVALUATED', 'HUMAN_REVIEW_REQUIRED', 'PRESENCE_OBSERVED_HUMAN_REVIEW') x6; ('EVALUATED', 'PASS', None) x9; ('EVALUATED', 'UNSUPPORTED', 'CTRL_033_UNSUPPORTED_BY_DESIGN_RULED') x1; ('EVALUATED', 'UNSUPPORTED', 'EMS_ISSUED_RECORD_ONLY') x1; ('EVALUATED', 'UNSUPPORTED', 'EVIDENCE_MISSING') x1; ('EVALUATED', 'UNSUPPORTED', 'OWNER_ISSUED_RECORD_ONLY') x2; ('EVALUATED', 'UNSUPPORTED', 'SHAPE_UNKNOWN') x1.
- Rows that differ from the clean run: 1 (EMS-CTRL-009 ('PASS', None) -> ('UNSUPPORTED', 'EVIDENCE_MISSING')).
- Measured package sha256 `aeaa1396e191371e0f1eab01f898d1c5d1edb91e310509e775d28d47a2e03e33` (E63 PLANT_DIGESTS `95e5a54ee804226bf609deb630fa50596dd3dcfb3414f49fe1aed7552d9ab8fa`); corpus sha256 `aa1b844eac2562793bd93d62a8da8d6ecd5d0a71350c7530ba31bf73661fc5be` (unchanged at E63: True).
- Design (agent reading): the four params share one test body, and 64-01 § Common requires disjoint ranges across all questions, so each rewrite is a self-contained branch inserted after a different anchor line of the body (N02 after `record = ...`, N03 after the SEALED assert, N04 after `rows = ...`, N05 after `len(rows) == 21`) plus its own PLANT_DIGESTS line. `CLEAN_DIGESTS` (:91) is left unchanged: the branch reads the committed golden directly for the negative control.
- Edits: 2, at lines 82, 215 of `tests/test_run_service_entry_sources.py` (E63).
- Diff sha256: `cc6f7655d8fab34feea2110897a1937a972175e84b88ac7a129d71148d5d73dd` (2659 B).

```diff
--- a/tests/test_run_service_entry_sources.py
+++ b/tests/test_run_service_entry_sources.py
@@ -79,7 +79,7 @@
         "13105fed76cbfe944a9a4acdf44058a55ab832f97f0e83096b73e4f656eaff1d",
     ),
     "drop_the_first_record": (
-        "95e5a54ee804226bf609deb630fa50596dd3dcfb3414f49fe1aed7552d9ab8fa",
+        "aeaa1396e191371e0f1eab01f898d1c5d1edb91e310509e775d28d47a2e03e33",
         "aa1b844eac2562793bd93d62a8da8d6ecd5d0a71350c7530ba31bf73661fc5be",
     ),
     "every_minimum_count_99": (
@@ -213,6 +213,35 @@
     record = _sealed_state(store_root, repository_root, envelope["run_id"])["record"]
     assert record["terminal_state"] == "SEALED"
     rows = record["control_accounting"]
+    if plant == "drop_the_first_record":
+        # R64-02 (N04): under the 2.0.3 records the gate no longer masks this plant;
+        # its rows are evaluated, and the outcomes below were measured from the run.
+        rows = record["control_accounting"]
+        counts: dict[tuple, int] = {}
+        for row in rows:
+            condition = row["unresolved_condition"]
+            code = None if condition is None else condition["condition_code"]
+            key = (row["accounting_state"], row["outcome"], code)
+            counts[key] = counts.get(key, 0) + 1
+        assert counts == {
+            ("EVALUATED", "HUMAN_REVIEW_REQUIRED", "PRESENCE_OBSERVED_HUMAN_REVIEW"): 6,
+            ("EVALUATED", "PASS", None): 9,
+            ("EVALUATED", "UNSUPPORTED", "CTRL_033_UNSUPPORTED_BY_DESIGN_RULED"): 1,
+            ("EVALUATED", "UNSUPPORTED", "EMS_ISSUED_RECORD_ONLY"): 1,
+            ("EVALUATED", "UNSUPPORTED", "EVIDENCE_MISSING"): 1,
+            ("EVALUATED", "UNSUPPORTED", "OWNER_ISSUED_RECORD_ONLY"): 2,
+            ("EVALUATED", "UNSUPPORTED", "SHAPE_UNKNOWN"): 1,
+        }, counts
+        package_bytes = _sealed_state(store_root, repository_root, envelope["run_id"])["package"]
+        corpus_sha256 = json.loads(package_bytes)["bindings"]["fixture_corpus_sha256"]
+        assert (envelope["package_sha256"], corpus_sha256) == PLANT_DIGESTS[plant], plant
+        fresh = fixture_run.load_fixture(directory)
+        assert corpus_sha256 == fixture_run.fixture_corpus_sha256(fresh)
+        # The committed clean package golden is the negative control on both digests.
+        golden = PACKAGE_GOLDEN_PATH.read_bytes()
+        assert envelope["package_sha256"] != hashlib.sha256(golden).hexdigest(), plant
+        assert corpus_sha256 != json.loads(golden)["bindings"]["fixture_corpus_sha256"]
+        return
     assert len(rows) == 21
     for row in rows:
         assert row["accounting_state"] == "EVALUATED", row
```

### N05 -- `tests/test_run_service_entry_sources.py::test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate[every_minimum_count_99]`

- Probe A (all W, no rewrite): FAILED. Probe B (with the rewrite): PASSED.
- Plant `every_minimum_count_99`: measured terminal state SEALED (exit 0), 21 rows, accounting ['EVALUATED'].
- Measured outcome multiset: ('EVALUATED', 'UNSUPPORTED', 'EVIDENCE_INSUFFICIENT') x21.
- Rows that differ from the clean run: 21 (EMS-CTRL-009 ('PASS', None) -> ('UNSUPPORTED', 'EVIDENCE_INSUFFICIENT'), EMS-CTRL-010 ('PASS', None) -> ('UNSUPPORTED', 'EVIDENCE_INSUFFICIENT'), EMS-CTRL-011 ('HUMAN_REVIEW_REQUIRED', 'PRESENCE_OBSERVED_HUMAN_REVIEW') -> ('UNSUPPORTED', 'EVIDENCE_INSUFFICIENT'), EMS-CTRL-012 ('PASS', None) -> ('UNSUPPORTED', 'EVIDENCE_INSUFFICIENT'), EMS-CTRL-013 ('PASS', None) -> ('UNSUPPORTED', 'EVIDENCE_INSUFFICIENT'), EMS-CTRL-014 ('PASS', None) -> ('UNSUPPORTED', 'EVIDENCE_INSUFFICIENT'), ...).
- Measured package sha256 `f767a3a22019948675c7957bbf07663541f1b652d0d244c0e37fd918d032fbc6` (E63 PLANT_DIGESTS `483466ce8e03082f3db4ffde33fa1a6543fdf5bb2c79fa24ef55257e4ad8fe9b`); corpus sha256 `9821d6b224418802c710fa5631310ec503fdfcdbf9108d4a491403a378e95644` (unchanged at E63: True).
- Design (agent reading): the four params share one test body, and 64-01 § Common requires disjoint ranges across all questions, so each rewrite is a self-contained branch inserted after a different anchor line of the body (N02 after `record = ...`, N03 after the SEALED assert, N04 after `rows = ...`, N05 after `len(rows) == 21`) plus its own PLANT_DIGESTS line. `CLEAN_DIGESTS` (:91) is left unchanged: the branch reads the committed golden directly for the negative control.
- Edits: 2, at lines 86, 216 of `tests/test_run_service_entry_sources.py` (E63).
- Diff sha256: `0f24bc10159be8f6f42531082af84491e145243e2ea4ad77c14777aebfd9c0a5` (2169 B).

```diff
--- a/tests/test_run_service_entry_sources.py
+++ b/tests/test_run_service_entry_sources.py
@@ -83,7 +83,7 @@
         "aa1b844eac2562793bd93d62a8da8d6ecd5d0a71350c7530ba31bf73661fc5be",
     ),
     "every_minimum_count_99": (
-        "483466ce8e03082f3db4ffde33fa1a6543fdf5bb2c79fa24ef55257e4ad8fe9b",
+        "f767a3a22019948675c7957bbf07663541f1b652d0d244c0e37fd918d032fbc6",
         "9821d6b224418802c710fa5631310ec503fdfcdbf9108d4a491403a378e95644",
     ),
 }
@@ -214,6 +214,29 @@
     assert record["terminal_state"] == "SEALED"
     rows = record["control_accounting"]
     assert len(rows) == 21
+    if plant == "every_minimum_count_99":
+        # R64-02 (N05): under the 2.0.3 records the gate no longer masks this plant;
+        # its rows are evaluated, and the outcomes below were measured from the run.
+        rows = record["control_accounting"]
+        counts: dict[tuple, int] = {}
+        for row in rows:
+            condition = row["unresolved_condition"]
+            code = None if condition is None else condition["condition_code"]
+            key = (row["accounting_state"], row["outcome"], code)
+            counts[key] = counts.get(key, 0) + 1
+        assert counts == {
+            ("EVALUATED", "UNSUPPORTED", "EVIDENCE_INSUFFICIENT"): 21,
+        }, counts
+        package_bytes = _sealed_state(store_root, repository_root, envelope["run_id"])["package"]
+        corpus_sha256 = json.loads(package_bytes)["bindings"]["fixture_corpus_sha256"]
+        assert (envelope["package_sha256"], corpus_sha256) == PLANT_DIGESTS[plant], plant
+        fresh = fixture_run.load_fixture(directory)
+        assert corpus_sha256 == fixture_run.fixture_corpus_sha256(fresh)
+        # The committed clean package golden is the negative control on both digests.
+        golden = PACKAGE_GOLDEN_PATH.read_bytes()
+        assert envelope["package_sha256"] != hashlib.sha256(golden).hexdigest(), plant
+        assert corpus_sha256 != json.loads(golden)["bindings"]["fixture_corpus_sha256"]
+        return
     for row in rows:
         assert row["accounting_state"] == "EVALUATED", row
         condition = row["unresolved_condition"]
```

### N06 -- `tests/test_run_service_replay.py::test_replay_reports_each_planted_difference`

- Probe A (all W, no rewrite): FAILED. Probe B (with the rewrite): PASSED.
- Measured stored package: 21 controls; controls[0] unresolved condition `None`; dict conditions at indexes [2, 7, 10, 11, 13, 14, 16, 17, 18, 19, 20]; first dict at index 2 (EMS-CTRL-011), keys ['condition_code', 'control_id', 'detail'].
- Edits: 1, at lines 232 of `tests/test_run_service_replay.py` (E63).
- Diff sha256: `e44ff02be9761362387dc715d9f4454ac811e4cef92fa09fe3c2162b4265ad03` (870 B).

```diff
--- a/tests/test_run_service_replay.py
+++ b/tests/test_run_service_replay.py
@@ -229,9 +229,14 @@
 
     def detail_changed(**_arguments: object) -> dict:
         document = copy.deepcopy(real)
-        document["controls"][0]["evaluator_output"]["unresolved_condition"]["detail"] = (
-            "planted detail"
-        )
+        # R64-02 (N06): controls[0] now carries no unresolved condition; plant the detail
+        # into the first control whose condition is a dict (measured: index 2).
+        [condition, *_rest] = [
+            control["evaluator_output"]["unresolved_condition"]
+            for control in document["controls"]
+            if type(control["evaluator_output"]["unresolved_condition"]) is dict
+        ]
+        condition["detail"] = "planted detail"
         return document
 
     def test_only_kind(**_arguments: object) -> dict:
```

### N07 -- `tests/test_run_service_resume.py::test_verify_over_unbound_applicability_records_still_seals_failed`

- Probe A (all W, no rewrite): FAILED. Probe B (with the rewrite): PASSED.
- Measured candidate plants over `_verify_residue` + `_next` (all records unbound: `_applicability_bound` False for each): `miscited` -> SEALED None rebuilt [1]; `miscited_not_applicable` -> FAILED SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION rebuilt [1]; `one_control_missing` -> FAILED SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION rebuilt [1]; `seam_stamped` -> FAILED SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION rebuilt [1].
- FINDING for the developer: the original plant (first citation's `ems_commit` -> `'1'*40`, records unbound) now seals SEALED on the verify path, with the package equal to the golden; R48-01's FAILED outcome held at HEAD only because the v1 golden never equals the 2.0.3 rebuild. The proposal changes the plant to `one_control_missing`; whether a miscite sealing is acceptable is not decided here.
- Edits: 1, at lines 589 of `tests/test_run_service_resume.py` (E63).
- Diff sha256: `320119a5b6d52b9ef80ed378877d0277c0bcdd96d08fb877cc08f9c4776b1952` (732 B).

```diff
--- a/tests/test_run_service_resume.py
+++ b/tests/test_run_service_resume.py
@@ -586,7 +586,9 @@
     "a bound rebuild differs" and seal FAILED interrupted (library only)."""
     store_root, repository_root, run_id = _verify_residue(tmp_path)
     records = copy.deepcopy(PINNED_RECORDS)
-    records[min(records)]["applicability_rule_citations"][0]["ems_commit"] = "1" * 40
+    # R64-02 (N07): the 2.0.3 rebuild reads no citation, so a miscite alone now seals; the
+    # unbound set drops one control instead, which the rebuild sees.
+    del records[min(records)]
     rebuilt = _count(monkeypatch, "_rebuild_document")
     envelope = _next(store_root, repository_root, applicability_records=records)
     monkeypatch.undo()
```

## Attribution flags (D64-06, to be put to the developer)

None: every constant edit's cause was assigned from regen.json (`evaluators run` 2, `digest chain`
46, `R64-01 re-point` 1); the two whole files are the clean run's outputs (`evaluators run`).

## Coupling not measured here

The probes apply every W edit together. Partial acceptance was not measured: per 64-RESEARCH.md §
Coupling, accepting W02 without W01/W03/W04 turns `tests/test_run_service_replay.py::
test_the_terminal_golden_is_independently_consistent` red, and the resume and retained_gaps nodes
clear only with the package golden (W01 with the W03 re-point).

## EXPECTED_COUNTS*.json

Measured unchanged: no carried node reads them. Research's derivation (64-RESEARCH.md § Per-file map):
the only run-service readers, `tests/test_run_service_authorization.py:76` and
`tests/test_run_service_request.py:85`, are green and read `EXPECTED_COUNTS_POST_CRITERIA.json` as an
input, not as an output of the run; REGEN produces no candidate for any `EXPECTED_*` file.
