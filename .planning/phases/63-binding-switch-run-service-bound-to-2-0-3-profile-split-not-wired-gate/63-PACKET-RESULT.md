# Phase 63 plan 04 -- R63-04 closing-packet results before and after the entry edit

Written by script by an executor (plan 63-04 Task 3). It rules on nothing.

Command (each run in the real tree, in the background, never piped):

    ./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock \
        tests/test_v6_closing_packet.py tests/test_v62_closing_packet.py

- PLAN_BASE: `2e5cf78608507f423381909ade1df921ed2056de`
- C63-4: `9478bbf5ce72a866d1b93a78a540279bc1add1d3`

| Run | Tree | pytest summary | Exit |
|-----|------|----------------|------|
| pbefore | PLAN_BASE, before any edit | 74 passed in 303.57s (0:05:03) | PYTEST_EXIT=0 |
| pafter | the uncommitted swap on PLAN_BASE | 74 passed in 302.15s (0:05:02) | PYTEST_EXIT=0 |
| pcommit | C63-4 committed | 2 failed, 72 passed in 276.93s (0:04:36) | PYTEST_EXIT=1 |

Known node (`tests/test_v62_closing_packet.py::test_the_committed_packet_passes_every_sweep`): pbefore PASSED, pafter PASSED, pcommit FAILED.

Ruled node P1 (`tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs`): pbefore PASSED, pafter PASSED, pcommit FAILED. The judge's first `--stage post` run stopped on it (`STOP_R63_04_FURTHER_PACKET_RED`). Cause: the closed packet `55-REVIEW-PACKET.md` pins `run_service_entry.py@25030a9006`, which a render from HEAD now gives as `@970ce0fdc8` (byte 2006). This is the same cause as the known node. The developer ruled it "Carry red to Ph 64 (Recommended)" through the orchestrator's own AskUserQuestion. That ruling is recorded verbatim in `.planning/phases/63-binding-switch-run-service-bound-to-2-0-3-profile-split-not-wired-gate/63-PACKET-RULINGS.md` § P1, committed alone at `31ca27df435f7a71fbbd8f681ae476ee789f143f`. The closed packet is not edited.

Judge (`--stage post`, pcommit against pbefore). A red node passes only if it is the known node or has a `## P<n>` section in 63-PACKET-RULINGS.md at HEAD selecting "Carry red to Ph 64 (Recommended)":

    PACKET_RULED_CARRIED P1 tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs FAILED
    PACKET_KNOWN FAILED (before PASSED)
    PACKET pcommit: nodes 74 red 2; pbefore nodes 74 red 0
    JUDGE_OK post

## Every node (74)

| Node | pbefore | pafter | pcommit |
|------|---------|--------|---------|
| `tests/test_v6_closing_packet.py::test_every_quote_block_equals_its_source` | PASSED | PASSED | PASSED |
| `tests/test_v6_closing_packet.py::test_the_packet_opens_as_agent_prepared` | PASSED | PASSED | PASSED |
| `tests/test_v6_closing_packet.py::test_the_packet_states_the_number_sweep_limits` | PASSED | PASSED | PASSED |
| `tests/test_v6_closing_packet.py::test_the_number_sweep_limits_name_every_id_shape` | PASSED | PASSED | PASSED |
| `tests/test_v6_closing_packet.py::test_the_packet_states_the_claim_sweep_limits` | PASSED | PASSED | PASSED |
| `tests/test_v6_closing_packet.py::test_every_figure_traces_to_its_source` | PASSED | PASSED | PASSED |
| `tests/test_v6_closing_packet.py::test_a_figure_command_is_regenerated_before_it_runs` | PASSED | PASSED | PASSED |
| `tests/test_v6_closing_packet.py::test_one_figure_command_of_each_kind_reproduces_its_value` | PASSED | PASSED | PASSED |
| `tests/test_v6_closing_packet.py::test_the_whole_packet_assessment_sweep_is_load_bearing` | PASSED | PASSED | PASSED |
| `tests/test_v6_closing_packet.py::test_the_packet_carries_no_ruling_and_no_unmeasured_figure` | PASSED | PASSED | PASSED |
| `tests/test_v6_closing_packet.py::test_each_packet_sweep_is_load_bearing` | PASSED | PASSED | PASSED |
| `tests/test_v6_closing_packet.py::test_every_ruling_claim_form_is_caught` | PASSED | PASSED | PASSED |
| `tests/test_v6_closing_packet.py::test_a_non_decimal_numeral_is_swept` | PASSED | PASSED | PASSED |
| `tests/test_v6_closing_packet.py::test_a_cjk_numeral_is_swept` | PASSED | PASSED | PASSED |
| `tests/test_v6_closing_packet.py::test_every_round_four_claim_form_is_caught` | PASSED | PASSED | PASSED |
| `tests/test_v6_closing_packet.py::test_every_round_five_claim_form_is_caught` | PASSED | PASSED | PASSED |
| `tests/test_v6_closing_packet.py::test_the_number_sweep_has_no_escape_route` | PASSED | PASSED | PASSED |
| `tests/test_v6_closing_packet.py::test_the_round_two_routes_around_the_number_sweep_are_closed` | PASSED | PASSED | PASSED |
| `tests/test_v6_closing_packet.py::test_a_digit_of_any_script_is_swept` | PASSED | PASSED | PASSED |
| `tests/test_v6_closing_packet.py::test_a_node_id_names_a_test_defined_in_its_file` | PASSED | PASSED | PASSED |
| `tests/test_v6_closing_packet.py::test_a_derived_block_carries_only_a_pinned_locator` | PASSED | PASSED | PASSED |
| `tests/test_v6_closing_packet.py::test_py_and_gate_values_are_bound_to_this_repository` | PASSED | PASSED | PASSED |
| `tests/test_v6_closing_packet.py::test_py_and_gate_values_recompute_from_the_committed_blobs` | PASSED | PASSED | PASSED |
| `tests/test_v6_closing_packet.py::test_the_service_figures_are_read_at_k_alone` | PASSED | PASSED | PASSED |
| `tests/test_v6_closing_packet.py::test_service_figures_are_derived_by_code` | PASSED | PASSED | PASSED |
| `tests/test_v6_closing_packet.py::test_a_later_value_change_moves_no_independent_route` | PASSED | PASSED | PASSED |
| `tests/test_v6_closing_packet.py::test_the_k_route_is_load_bearing` | PASSED | PASSED | PASSED |
| `tests/test_v6_closing_packet.py::test_the_k_command_route_holds_under_a_non_ascii_temp_path` | PASSED | PASSED | PASSED |
| `tests/test_v6_closing_packet.py::test_each_phase_success_criterion_cites_its_tests` | PASSED | PASSED | PASSED |
| `tests/test_v6_closing_packet.py::test_the_shard_05_record_is_cited_with_its_figures` | PASSED | PASSED | PASSED |
| `tests/test_v6_closing_packet.py::test_the_forks_ruled_are_listed_for_each_phase` | PASSED | PASSED | PASSED |
| `tests/test_v6_closing_packet.py::test_the_ruled_items_are_cited_not_asked` | PASSED | PASSED | PASSED |
| `tests/test_v6_closing_packet.py::test_the_disclosures_are_quoted_not_assessed` | PASSED | PASSED | PASSED |
| `tests/test_v6_closing_packet.py::test_the_root_level_restriction_is_stated` | PASSED | PASSED | PASSED |
| `tests/test_v6_closing_packet.py::test_agent_recorded_quotes_are_swept` | PASSED | PASSED | PASSED |
| `tests/test_v6_closing_packet.py::test_agent_recorded_quotes_carry_no_figure_and_only_tracked_paths` | PASSED | PASSED | PASSED |
| `tests/test_v6_closing_packet.py::test_the_debt_section_separates_ruled_asked_and_listed` | PASSED | PASSED | PASSED |
| `tests/test_v6_closing_packet.py::test_every_item_has_its_presented_in_section` | PASSED | PASSED | PASSED |
| `tests/test_v6_closing_packet.py::test_the_questions_appear_exactly_as_pinned` | PASSED | PASSED | PASSED |
| `tests/test_v6_closing_packet.py::test_sources_are_cited_by_content_not_by_commit` | PASSED | PASSED | PASSED |
| `tests/test_v6_closing_packet.py::test_a_cited_edit_and_its_re_render_can_share_one_commit` | PASSED | PASSED | PASSED |
| `tests/test_v6_closing_packet.py::test_from_k_on_the_packet_is_evaluated_at_k_alone` | PASSED | PASSED | PASSED |
| `tests/test_v6_closing_packet.py::test_a_later_code_edit_moves_no_k_value` | PASSED | PASSED | PASSED |
| `tests/test_v6_closing_packet.py::test_a_cited_name_its_module_lacks_is_a_problem` | PASSED | PASSED | PASSED |
| `tests/test_v6_closing_packet.py::test_k_values_are_bound_to_ks_own_tree` | PASSED | PASSED | PASSED |
| `tests/test_v6_closing_packet.py::test_the_tree_of_k_holds_ks_blobs` | PASSED | PASSED | PASSED |
| `tests/test_v6_closing_packet.py::test_the_frozen_subprocesses_load_no_network_module` | PASSED | PASSED | PASSED |
| `tests/test_v6_closing_packet.py::test_the_frozen_tree_takes_a_full_commit_alone` | PASSED | PASSED | PASSED |
| `tests/test_v6_closing_packet.py::test_review_packet_is_the_renderers_output` | PASSED | PASSED | PASSED |
| `tests/test_v6_closing_packet.py::test_the_committed_packet_passes_every_sweep` | PASSED | PASSED | PASSED |
| `tests/test_v62_closing_packet.py::test_the_packet_primitives_are_imported_not_copied` | PASSED | PASSED | PASSED |
| `tests/test_v62_closing_packet.py::test_the_seal_and_exit_figures_equal_the_code_two_ways` | PASSED | PASSED | PASSED |
| `tests/test_v62_closing_packet.py::test_the_code_figure_check_is_load_bearing` | PASSED | PASSED | PASSED |
| `tests/test_v62_closing_packet.py::test_a_figure_without_a_command_is_a_problem` | PASSED | PASSED | PASSED |
| `tests/test_v62_closing_packet.py::test_a_number_outside_a_fig_line_is_a_problem` | PASSED | PASSED | PASSED |
| `tests/test_v62_closing_packet.py::test_each_packet_sweep_is_load_bearing` | PASSED | PASSED | PASSED |
| `tests/test_v62_closing_packet.py::test_the_suite_section_renders_each_state_and_fails_closed` | PASSED | PASSED | PASSED |
| `tests/test_v62_closing_packet.py::test_the_suite_figure_judge_is_load_bearing` | PASSED | PASSED | PASSED |
| `tests/test_v62_closing_packet.py::test_the_ems_section_reads_the_55_record_through_the_51_check` | PASSED | PASSED | PASSED |
| `tests/test_v62_closing_packet.py::test_the_ems_check_wrapper_reports_the_committed_55_record` | PASSED | PASSED | PASSED |
| `tests/test_v62_closing_packet.py::test_the_run_record_grammar_accepts_the_template_and_refuses_defects` | PASSED | PASSED | PASSED |
| `tests/test_v62_closing_packet.py::test_the_run_conditions_section_is_pending_until_the_suite_is_measured` | PASSED | PASSED | PASSED |
| `tests/test_v62_closing_packet.py::test_every_item_section_quotes_its_source_and_states_one_outcome_per_id` | PASSED | PASSED | PASSED |
| `tests/test_v62_closing_packet.py::test_every_quote_block_equals_its_source` | PASSED | PASSED | PASSED |
| `tests/test_v62_closing_packet.py::test_the_questions_appear_exactly_as_pinned` | PASSED | PASSED | PASSED |
| `tests/test_v62_closing_packet.py::test_the_pick_display_is_the_packets_pick_sections_verbatim` | PASSED | PASSED | PASSED |
| `tests/test_v62_closing_packet.py::test_every_carried_id_is_in_the_packet` | PASSED | PASSED | PASSED |
| `tests/test_v62_closing_packet.py::test_the_carry_guard_is_load_bearing` | PASSED | PASSED | PASSED |
| `tests/test_v62_closing_packet.py::test_the_v61_modules_differ_from_the_v62_opening_only_as_ruled` | PASSED | PASSED | PASSED |
| `tests/test_v62_closing_packet.py::test_the_sc1_line_rule_is_load_bearing` | PASSED | PASSED | PASSED |
| `tests/test_v62_closing_packet.py::test_the_packet_opens_as_agent_prepared` | PASSED | PASSED | PASSED |
| `tests/test_v62_closing_packet.py::test_the_disclosures_are_present` | PASSED | PASSED | PASSED |
| `tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs` | PASSED | PASSED | FAILED |
| `tests/test_v62_closing_packet.py::test_the_committed_packet_passes_every_sweep` | PASSED | PASSED | FAILED |

## Verdict

R63-04: the one known node is red after the edit; one further node, P1, is red and ruled carried red to Phase 64 (63-PACKET-RULINGS.md § P1, 31ca27df43); no other packet node changed.
