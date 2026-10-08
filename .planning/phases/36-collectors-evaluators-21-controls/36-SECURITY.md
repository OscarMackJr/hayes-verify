---
phase: 36
phase_name: collectors-evaluators-21-controls
audited_commit: 70fd0743e7 (code identical to ecb91f5a74)
threats_total: 161
threats_closed: 159
threats_open: 2
accepted: 18
status: open_threats
asvs_level: not configured (register audit per CLAUDE.md threat-model rule)
---

# Phase 36 security audit

Disposition counts parsed from the LAST `<threat_model>` block of each plan: 143 `mitigate`, 18 `accept`,
0 `transfer`. Ids T-36-01..T-36-161 are unique and contiguous; none missing.

## Per-plan row counts (asserted by script)

| Plans | Rows | Planning record | Match |
|-------|------|-----------------|-------|
| 36-01 .. 36-11 | 8,10,8,7,7,9,9,9,8,6,9 = 90 | 90 | yes |
| 36-12 .. 36-16 | 9,8,9,11,10 = 47 | 47 | yes |
| 36-17 .. 36-18 | 14,10 = 24 | 24 | yes |
| Total | 161 | 161 | yes |

## Verification depth (read first)

- Existence: every named test function (157 distinct `test_` names in the registers) was resolved by
  script against `def test_*` under `tests/`. All function names resolve. 23 names that did not resolve as
  functions are file stems (`test_demo3_pregate_refusals` and similar), and each of those files exists.
- Body reading: I read the test bodies of the rows marked `*` below plus the review-bearing rows. For the
  remaining mitigate rows I verified the named function exists and that the ledger / the three pre-gate
  reviews and the phase review corroborate it; I did not read every body line by line. No test was run
  (constraint).
- Command rows (`git diff --quiet K HEAD -- PS`): I ran the K3-to-R form myself (see Checkpoint facts).
  Other command rows rest on SUMMARY/ledger output; I did not re-execute disarm restores (sha256 equality).

## Open rows (BLOCKER class per the auditor rule: declared mitigation not fully true)

### SEC-36-01 / T-36-33 -- OPEN, Low (not reachable from collectors)
Claim: a degraded input never yields PASS or HUMAN_REVIEW_REQUIRED, enforced by
`test_degraded_input_never_yields_a_positive_outcome` (126 cases). The cases are collector-shaped.
`src/hayes_verify/demo3_control_evaluators.py:399-403` (`_problem_tokens`) returns no problems for a
non-list `problems`, and PREGATE-2 reproduced a hand-built bundle with `problems: "READ_PATH_ABSENT"`
evaluating as the clean baseline (positive outcome on 16 of 21 controls). That is a degraded input
yielding a positive, outside the 126 cases. Same residual bears on T-36-77 (kept CLOSED: its claim is
scoped to the ruled-record matrix) and T-36-93/T-36-139 (kept CLOSED: their claims are class status and
record-id shape, which hold). Closes with: treat a non-list `problems` as EVIDENCE_BUNDLE_MALFORMED and add
a matrix row with a RED. Carried as PG2-IN-04 (Info) by the review; severity here is Low because the
collectors cannot produce the shape.

### SEC-36-02 / T-36-145 -- OPEN, Low (live exposure nil: the checkpoint is already ruled at R)
Claim: a ruling written outside its ruling body is reported, not silently read as NOT_PERFORMED, enforced
by `test_a_ruling_line_outside_its_ruling_body_is_reported`. PREGATE-3 PG3-IN-01 reproduced that a misplaced
ruling line with a two-space, tab, `> `, `- `, U+FEFF, U+00A0 prefix or a lowercased label is neither read
nor reported (`tests/demo3_criteria_gate.py:1487`, `line.startswith(_RULING_LINE_PREFIXES)`): the exact
failure the row names, for those placements. Direction is fail-safe (no selection read) and the real
record is already PERFORMED and committed, so nothing ships wrong. Closes with: test the stripped line or
search for the label within the line, plus a RED row per prefix; or an `accept` with that rationale.

## Review cross-check

| Finding | Rows it bears on | Row still honestly CLOSED? |
|---------|------------------|----------------------------|
| CR36-W1 offered option + notes built clean (`tests/demo3_criteria_builder.py:76-87`) | T-36-69, T-36-72, T-36-120 | T-36-69 CLOSED with residual: its test (`test_ruled_values_follow_the_label_map_and_never_map_free_text`, read) covers Other+notes and free-text labels, not offered-option+notes; no free text is mapped onto an option, but a conditional ruling is built as unconditional. Real record: 25 notes all `none`; rebuild equality binds it. T-36-72 CLOSED (note kept in `free_text_notes_verbatim`). Untested path, Low. |
| CR36-W2 criteria schema has no cross-field coupling | T-36-69 (schema enums), T-36-72, T-36-74 | CLOSED. The per-item enums exist; the actual enforcer of coherence is the byte-rebuild in `test_criteria_record_binds_to_the_ruling_commit` (read: rebuilds from R and compares bytes, with a drifted-digest negative control). The word "schema" in T-36-69 overstates it. |
| CR36-W3 counts schema shape-only | T-36-88 | CLOSED. T-36-88's claim is a cap or enum below a real value (`test_reason_enums_are_exactly_this_records_values`, `test_the_counts_validate_against_their_closed_schema`), which holds; coherence is held by `test_the_committed_counts_equal_derive_over_the_transformed_rows` and the agreement test, not the schema. |
| CR36-W4 hygiene sweeps omit 12 files | T-36-46, T-36-71, T-36-79, T-36-137 | CLOSED, with a real gap. `tests/test_demo3_layer_hygiene.py:27-64` lists 21 files (token, bare word) and 4 (Hayes value); confirmed the 7 test and 5 docs files are absent. T-36-137 names the pregate test file (present). T-36-46 says "a Phase 36 file" and is therefore only partly enforced by the named tests; the reviewer hand-swept the 12 files (0 token, 0 value hits, 1 bare-word hit at `test_demo3_expected_counts_post_criteria.py:290`, a test-control literal). T-36-71/79 are covered by the separate record sweep. I could not re-run the sweeps; I rely on the reviewer for the 0-hit result. Not marked OPEN because T-36-46's row has no bare-word clause and no hit was found, but this is a coverage gap. |
| PG2-IN-03 slot binding depends on fixture `source` convention | T-36-107, T-36-108, T-36-115 | CLOSED. Over-refusal, not fail-open. T-36-108 body read: asserts `json.loads` never receives the re-keyed bytes and that nothing was decoded. T-36-115 is `accept` and states the convention. |
| PG2-IN-04 non-list `problems` read as none | T-36-33, T-36-77, T-36-93, T-36-139 | T-36-33 OPEN (SEC-36-01); the others CLOSED as scoped above. |
| PG3-IN-01 misplaced ruling line not at col 0 ignored | T-36-145 | OPEN (SEC-36-02). |
| PG3-IN-02 wrapper echoes caller `control_id` | T-36-111, T-36-144, T-36-149 | CLOSED. Those rows concern repository-derived strings and codes; the caller-supplied id is outside them, only registered ids pass `evaluate_every_control`, not reachable from acquisition data. |
| Other Info (CR36-I1..I4, PG2-IN-05..07, PG3-IN-03) | T-36-72 (I3), T-36-126/150/151 (accepted) | CLOSED. I3: shared parser, but R is pinned as a literal under R36-E11 and the reviewer compared all 25 selections independently. |

Pre-gate reviews 1-3 and the phase review list no Critical open at HEAD; their Criticals/Warnings (PG-CR-01/02,
PG-WR-01..10, PG2-WR-01..04) map to rows T-36-91..T-36-149 and each has a named test and an in-memory
RED in `36-RED-OBSERVATIONS.md` (R36-E7 and the in-memory-RED rulings applied; `1 failed` appears 153 times).

## Threat Flags (all eighteen SUMMARYs)

17 of 18 say `None`. One flag, 36-14: `input-contract`, slot ownership for repository/platform classes depends
on `source` naming one design slot; Phase 37 must meet it. Addressed: T-36-115 (accept) and PG2-IN-03. 36-06
re-states T-36-48 as accepted/carried to Phase 37, 36-15 T-36-118 as accepted. Unaddressed flags: none.
No `unregistered_flag`.

## Scope check (CLAUDE.md Scope)

- Phase 36 `src` additions since f6595dff89 are exactly three new modules (`demo3_comparison_kinds`,
  `demo3_control_collectors`, `demo3_control_evaluators`). Grep for `import|from` of subprocess, socket,
  urllib, requests, http in `src/hayes_verify/demo3_*.py`, `tests/demo3_*.py`, `tests/test_demo3_*.py`:
  no hit in src. Test-side hits: `tests/test_demo3_design_gate.py:17` `import subprocess` (a Phase 34 file,
  not changed since f6595dff89; used for a git blob read at line 302), and string literals inside
  `test_demo3_support_derivation.py:340-342` and `test_demo3_w1_request.py:250-251` (negative controls of
  network-import detectors). No network-capable import, credential use or acquisition added.
- `git diff --stat f6595dff89 HEAD -- evidence generated`: empty. Nothing written under either.
- Enforcing tests: `test_every_demo2_and_demo3_module_closure_is_network_free`,
  `test_the_three_modules_import_only_their_pre_registered_tops` (existence verified; not run).

## Human checkpoint facts (36-CHECKPOINT-CRITERIA-GATE.md; reported, not re-ruled)

- R = 268fca792c965df699d1f0ba7608faec8b421757, author oscarmackjr-twg, message "docs(36-08): record the
  developer's D36-01 criteria rulings (verbatim)"; `git show --name-status` lists exactly one path,
  `M .planning/phases/36-collectors-evaluators-21-controls/36-CHECKPOINT-CRITERIA-GATE.md`. Committed alone.
- `36-08-SUMMARY.md` Task 2 states PERFORMED by the developer on 2026-10-08, all 25 items asked by the
  orchestrator's own AskUserQuestion in the main session in the seven pinned calls, no subagent asked,
  relayed, pre-filled or recorded any answer, no option marked recommended, 0 "Other", 0 notes. Statements
  there are labelled facts versus orchestrator inference.
- I verified: `git diff --quiet K3(1e27cfa3ee) R -- src tests docs/demo3 36-REVIEW-PACKET.md` EXIT=0 (reviewed
  material unchanged K3 to R; four commits between, touching only 36-18-SUMMARY, the record, the ledger and
  PREGATE-3); and `git diff --quiet R HEAD -- 36-CHECKPOINT-CRITERIA-GATE.md` exits 0 (record unchanged after R).
  This supports T-36-56, 62, 63, 64, 125, 133, 158 (K3 hop).
- I cannot verify from the tree who typed the answers; I report the record and the commit as consistent with
  the SUMMARY's account and show no agent-authored ruling text. T-36-58/-59/-60/-61/-65 not re-ruled.

## Accepted risks (18, rationale present and still true)

T-36-08, T-36-66, T-36-98, T-36-136, T-36-161 (concurrent test processes: guard hook denies it);
T-36-17 (behaviour tests landed in 36-03..06); T-36-48 (Phase 37 schema does not exist; carried to Phase 37;
a Phase 37 precondition, so it stays an obligation); T-36-64 (cannot occur inside plan; mitigated after R,
verified unchanged); T-36-65 (transcription fidelity is the developer's own checkpoint job); T-36-89
(Phase 37 precondition); T-36-106, T-36-126, T-36-150, T-36-151 (conservative refusal / planner decisions
told to the developer); T-36-115 (source-based slot binding, `accept`); T-36-118 (R36-E9 scope, test pins
other controls unchanged); T-36-135, T-36-160 (post-plan confirmation reviews, new K required).

## All 161 rows

Legend: `*` body of the named check read by me. Evidence column = file(s) where the named function exists.
Accept rows: CLOSED (accepted). Command rows are marked cmd.

| Id | Plan | Disp | Category | Named check and where found | Status |
|----|------|------|----------|-----------------------------|--------|
| T-36-01 | 1 | mitigate | Tampering | test_every_constructed_acquisition_output_validates_against_the_phase_35_schema @ test_demo3_fixture_content.py; test_each_construction_produces_its_pre_registered_phase_35_status @ test_demo3_fixture_content.py | CLOSED |
| T-36-02 | 1 | mitigate | Tampering | test_the_clean_case_binds_every_slot_by_digest @ test_demo3_fixture_content.py | CLOSED |
| T-36-03 | 1 | mitigate | Spoofing | test_seam_records_are_stamped_test_only @ test_demo3_fixture_content.py; test_the_ems_stamp_never_changes_a_resolver_value @ test_demo3_fixture_content.py | CLOSED |
| T-36-04 | 1 | mitigate | Tampering | test_every_synthetic_string_carries_the_sentinel_prefix @ test_demo3_fixture_content.py | CLOSED |
| T-36-05 | 1 | mitigate | Elevation of Privilege | test_no_phase_36_helper_lives_under_a_swept_fixture_directory @ test_demo3_fixture_content.py; test_no_hayes_ems_value_on_the_live_path @ test_demo3_w1_reach.py ; files: test_demo3_w1_reach | CLOSED |
| T-36-06 | 1 | mitigate | Tampering | test_every_test_file_is_assigned_to_exactly_one_shard @ test_suite_shard_partition.py; test_the_recorded_collected_counts_sum_and_clear_the_ast_floor @ test_suite_shard_partition.py ; files: test_suite_shard_partition | CLOSED |
| T-36-07 | 1 | mitigate | Tampering | test_no_tracked_python_file_carries_an_over_length_line @ test_lint_line_length_regression.py ; files: test_lint_line_length_regression | CLOSED |
| T-36-08 | 1 | accept | Denial of Service | cmd: git diff --quiet / verify command (SUMMARY/ledger) | CLOSED (accepted) |
| T-36-09 | 2 | mitigate | Elevation of Privilege | test_every_emitted_outcome_is_a_chain_stop_or_the_verdict_mapping @ test_demo3_module_surface.py ; files: test_demo1a_profile_boundaries | CLOSED |
| T-36-10 | 2 | mitigate | Tampering | test_the_comparison_and_collector_modules_assign_no_outcome @ test_demo3_module_surface.py; test_the_outside_glob_routing_exemptions_are_the_measured_set @ test_demo1a_profile_boundaries.py ; files: test_demo1a_profile_boundaries | CLOSED |
| T-36-11 | 2 | mitigate | Elevation of Privilege | test_the_three_modules_import_only_their_pre_registered_tops @ test_demo3_module_surface.py; test_every_demo2_and_demo3_module_closure_is_network_free @ test_demo2_layer_confinement.py ; files: test_demo2_layer_confinement | CLOSED |
| T-36-12 | 2 | mitigate | Tampering | files: test_aa4_run_record_sink,test_demo1a_profile_boundaries,test_demo1a_run_entrypoint,test_demo1b_phase30_governance | CLOSED |
| T-36-13 | 2 | mitigate | Spoofing | test_the_restated_design_tables_equal_the_design_record @ test_demo3_module_surface.py; test_the_restated_phase_35_statuses_equal_the_acquisition_modules_own @ test_demo3_module_surface.py; test_the_restated_outcome_and_resolver_tokens_match_their_sources @... | CLOSED |
| T-36-14 | 2 | mitigate | Denial of Service | test_the_binding_cardinality_guard_raises_on_a_short_and_a_long_table @ test_demo3_module_surface.py; test_no_phase_36_module_carries_a_bare_assert @ test_demo3_module_surface.py | CLOSED |
| T-36-15 | 2 | mitigate | Spoofing | files: test_demo0_ | CLOSED |
| T-36-16 | 2 | mitigate | Tampering | files: test_demo1a_profile_boundaries | CLOSED |
| T-36-17 | 2 | accept | Tampering | cmd: git diff --quiet / verify command (SUMMARY/ledger) | CLOSED (accepted) |
| T-36-90 | 2 | mitigate | Tampering | test_digest_failed_content_is_never_parsed @ test_demo3_module_surface.py; test_the_follow_on_table_is_the_pre_registered_one @ test_demo3_fixture_content.py ; files: test_demo3_fixture_content,test_demo3_module_surface | CLOSED |
| T-36-18 | 3 | mitigate | Tampering | test_the_injected_content_is_verified_against_the_phase_35_digest @ test_demo3_control_collectors.py; test_unbound_content_is_reported @ test_demo3_control_collectors.py | CLOSED |
| T-36-19 | 3 | mitigate | Information Disclosure | test_supplied_artifact_bytes_are_hashed_but_never_parsed @ test_demo3_control_collectors.py | CLOSED |
| T-36-20 | 3 | mitigate | Tampering | test_collectors_read_only_phase_35_schema_fields @ test_demo3_control_collectors.py | CLOSED |
| T-36-21 | 3 | mitigate | Spoofing | test_the_typed_reading_of_a_recorded_expected_string_is_pinned @ test_demo3_comparison_kinds.py; test_a_bool_is_never_an_integer @ test_demo3_comparison_kinds.py | CLOSED |
| T-36-22 | 3 | mitigate | Spoofing | test_aggregation_over_an_empty_collection_never_matches @ test_demo3_comparison_kinds.py | CLOSED |
| T-36-23 | 3 | mitigate | Tampering | test_no_synthetic_criterion_value_in_src @ test_demo3_synthetic_criteria_sweep.py; test_the_synthetic_sweep_fires_on_a_planted_file @ test_demo3_synthetic_criteria_sweep.py | CLOSED |
| T-36-24 | 3 | mitigate | Denial of Service | test_every_kind_is_total_on_hostile_input @ test_demo3_comparison_kinds.py; test_collectors_never_raise_on_hostile_input @ test_demo3_control_collectors.py | CLOSED |
| T-36-25 | 3 | mitigate | Tampering | cmd: git diff --quiet / verify command (SUMMARY/ledger) | CLOSED |
| T-36-26 | 4 | mitigate | Spoofing | test_no_presence_only_control_emits_pass @ test_demo3_control_evaluators.py; test_presence_alone_never_passes_without_an_admitting_ruling @ test_demo3_control_evaluators.py | CLOSED |
| T-36-27 | 4 | mitigate | Tampering | test_an_unruled_value_emits_its_distinct_reason @ test_demo3_control_evaluators.py | CLOSED |
| T-36-28 | 4 | mitigate | Repudiation | test_a_clean_field_mismatch_is_fail_with_its_field_expected_and_observed @ test_demo3_control_evaluators.py | CLOSED |
| T-36-29 | 4 | mitigate | Elevation of Privilege | test_real_ems_authority_refuses_every_control_at_applicability @ test_demo3_control_evaluators.py; test_applicability_precedes_evidence_quality_and_criterion @ test_demo3_control_evaluators.py | CLOSED |
| T-36-30 | 4 | mitigate | Spoofing | test_an_unstamped_or_unknown_stamped_record_is_refused @ test_demo3_control_evaluators.py | CLOSED |
| T-36-31 | 4 | mitigate | Tampering | test_every_result_satisfies_the_frozen_control_result_shape @ test_demo3_control_evaluators.py; test_every_human_review_and_unsupported_result_carries_an_unresolved_condition @ test_demo3_control_evaluators.py | CLOSED |
| T-36-32 | 4 | mitigate | Tampering | test_a_malformed_criteria_entry_is_refused_never_raised @ test_demo3_control_evaluators.py; test_evaluators_never_raise_on_hostile_input @ test_demo3_control_evaluators.py | CLOSED |
| T-36-33 | 5 | mitigate | Tampering | test_degraded_input_never_yields_a_positive_outcome @ test_demo3_degraded_inputs.py | OPEN-Low (SEC-36-01) * |
| T-36-34 | 5 | mitigate | Repudiation | test_each_control_each_kind_is_load_bearing @ test_demo3_degraded_inputs.py; test_clean_input_can_reach_a_positive_outcome @ test_demo3_degraded_inputs.py | CLOSED |
| T-36-35 | 5 | mitigate | Tampering | test_a_digest_mismatch_is_tampered_for_every_class @ test_demo3_degraded_inputs.py | CLOSED |
| T-36-36 | 5 | mitigate | Repudiation | test_every_chain_position_has_exactly_one_load_bearing_leg @ test_demo2_chain_load_bearing.py,test_demo3_chain_load_bearing.py; test_each_declared_condition_code_is_individually_reachable @ test_demo3_chain_load_bearing.py ; files: test_demo3_chain_load_bea... | CLOSED |
| T-36-37 | 5 | mitigate | Spoofing | test_a_disarm_is_a_rebinding_never_an_import_failure @ test_demo3_chain_load_bearing.py; test_each_control_each_kind_is_load_bearing @ test_demo3_degraded_inputs.py | CLOSED |
| T-36-38 | 5 | mitigate | Tampering | test_every_phase_35_status_maps_to_one_degraded_code @ test_demo3_degraded_inputs.py | CLOSED |
| T-36-39 | 5 | mitigate | Tampering | cmd: git diff --quiet / verify command (SUMMARY/ledger) | CLOSED |
| T-36-40 | 6 | mitigate | Elevation of Privilege | test_no_demo3_module_closure_reaches_the_seam @ test_demo3_seam_isolation.py; test_the_seam_walk_fires_on_planted_imports @ test_demo3_seam_isolation.py | CLOSED |
| T-36-41 | 6 | mitigate | Elevation of Privilege | test_no_src_file_spells_a_test_only_module_name @ test_demo3_seam_isolation.py; test_no_demo3_module_closure_reaches_the_seam @ test_demo3_seam_isolation.py | CLOSED |
| T-36-42 | 6 | mitigate | Spoofing | test_a_seam_stamped_result_is_rejected_where_a_live_result_is_required @ test_demo3_evaluator_output.py | CLOSED |
| T-36-43 | 6 | mitigate | Spoofing | test_a_positive_outcome_requires_an_applicability_stamp @ test_demo3_evaluator_output.py | CLOSED |
| T-36-44 | 6 | mitigate | Tampering | test_no_src_module_stamps_the_seam_marker @ test_demo3_seam_isolation.py | CLOSED |
| T-36-45 | 6 | mitigate | Tampering | test_the_committed_schema_is_the_builders_output @ test_demo3_evaluator_output.py; test_every_object_level_rejects_an_undeclared_key @ test_demo1a_assessment_package_schema.py,test_demo1a_supported_control_profile_schema.py,test_demo1a_target_contract_schem... | CLOSED |
| T-36-46 | 6 | mitigate | Spoofing | test_no_discovery_token_in_phase_36_files @ test_demo3_layer_hygiene.py; test_no_phase_36_file_spells_a_hayes_ems_value @ test_demo3_layer_hygiene.py ; files: test_demo0_ | CLOSED |
| T-36-47 | 6 | mitigate | Information Disclosure | test_no_real_credential_or_key_material_in_the_repository @ test_aa4_suite_credential_sweep.py ; files: test_aa4_suite_credential_sweep | CLOSED |
| T-36-48 | 6 | accept | Tampering | cmd: git diff --quiet / verify command (SUMMARY/ledger) | CLOSED (accepted) |
| T-36-49 | 7 | mitigate | Spoofing | test_review_packet_is_the_renderers_output @ test_demo3_criteria_gate.py; test_the_packet_states_each_reading_from_the_evaluators_own_constants @ test_demo3_criteria_gate.py; test_review_packet_carries_no_agent_conclusion @ test_demo3_criteria_gate.py,test_... | CLOSED |
| T-36-50 | 7 | mitigate | Spoofing | test_questions_are_pinned_neutral_and_within_tool_limits @ test_demo3_criteria_gate.py,test_demo3_design_gate.py; test_the_value_questions_are_the_plans_verbatim_text @ test_demo3_criteria_gate.py ; files: test_demo3_criteria_gate | CLOSED |
| T-36-51 | 7 | mitigate | Tampering | test_the_packet_shows_the_questions_exactly_as_they_will_be_asked @ test_demo3_criteria_gate.py,test_demo3_design_gate.py; test_asked_item_check_fires_on_an_altered_question_or_label @ test_demo3_criteria_gate.py,test_demo3_design_gate.py ; files: test_demo... | CLOSED |
| T-36-52 | 7 | mitigate | Tampering | test_every_offered_label_maps_to_a_contract_value @ test_demo3_criteria_gate.py; test_asked_item_check_fires_on_an_unoffered_selection_or_a_bare_other @ test_demo3_criteria_gate.py,test_demo3_design_gate.py ; files: test_demo3_criteria_gate | CLOSED |
| T-36-53 | 7 | mitigate | Repudiation | test_checkpoint_state_is_not_performed_until_a_ruling_exists @ test_demo3_criteria_gate.py,test_demo3_design_gate.py ; files: test_demo3_criteria_gate | CLOSED |
| T-36-54 | 7 | mitigate | Elevation of Privilege | test_checkpoint_record_states_it_is_never_auto_approvable @ test_demo1a_w1_gate_record.py,test_demo1b_acceptance_gate_record.py,test_demo1b_go_no_go_gate_record.py,test_demo1b_review_gate_record.py,test_demo3_criteria_gate.py,test_demo3_design_gate.py ; fil... | CLOSED |
| T-36-55 | 7 | mitigate | Tampering | test_post_criteria_rows_agree_with_criterion_availability @ test_demo3_criteria_gate.py | CLOSED |
| T-36-56 | 7 | mitigate | Tampering | cmd: git diff --quiet / verify command (K3->R re-run EXIT=0) | CLOSED |
| T-36-57 | 7 | mitigate | Tampering | test_items_target_exactly_the_sixteen_controls_and_their_value_ids @ test_demo3_criteria_gate.py | CLOSED |
| T-36-58 | 8 | mitigate | Spoofing | cmd: git diff --quiet / verify command (SUMMARY/ledger) | CLOSED |
| T-36-59 | 8 | mitigate | Elevation of Privilege | test_checkpoint_record_states_it_is_never_auto_approvable @ test_demo1a_w1_gate_record.py,test_demo1b_acceptance_gate_record.py,test_demo1b_go_no_go_gate_record.py,test_demo1b_review_gate_record.py,test_demo3_criteria_gate.py,test_demo3_design_gate.py ; fil... | CLOSED |
| T-36-60 | 8 | mitigate | Repudiation | test_checkpoint_record_shape_unruled_and_ruled @ test_demo3_criteria_gate.py,test_demo3_design_gate.py ; files: test_demo3_criteria_gate | CLOSED |
| T-36-61 | 8 | mitigate | Tampering | test_asked_item_check_fires_on_an_altered_question_or_label @ test_demo3_criteria_gate.py,test_demo3_design_gate.py; test_asked_item_check_fires_on_an_unoffered_selection_or_a_bare_other @ test_demo3_criteria_gate.py,test_demo3_design_gate.py ; files: test_... | CLOSED |
| T-36-62 | 8 | mitigate | Tampering | cmd: git diff --quiet / verify command (K3->R re-run EXIT=0) | CLOSED |
| T-36-63 | 8 | mitigate | Tampering | cmd: git diff --quiet / verify command (K3->R re-run EXIT=0) | CLOSED |
| T-36-64 | 8 | accept | Repudiation | test_criteria_record_binds_to_the_ruling_commit @ test_demo3_criteria_ruling_record.py | CLOSED (accepted) |
| T-36-65 | 8 | accept | Spoofing | cmd: git diff --quiet / verify command (SUMMARY/ledger) | CLOSED (accepted) |
| T-36-66 | 8 | accept | Denial of Service | cmd: git diff --quiet / verify command (SUMMARY/ledger) | CLOSED (accepted) |
| T-36-67 | 9 | mitigate | Tampering | test_criteria_record_binds_to_the_ruling_commit @ test_demo3_criteria_ruling_record.py; test_the_criteria_record_is_judged_against_the_checkpoint_at_head @ test_demo3_criteria_ruling_record.py | CLOSED |
| T-36-68 | 9 | mitigate | Repudiation | test_criteria_record_binds_to_the_ruling_commit @ test_demo3_criteria_ruling_record.py | CLOSED |
| T-36-69 | 9 | mitigate | Spoofing | test_ruled_values_follow_the_label_map_and_never_map_free_text @ test_demo3_criteria_ruling_record.py | CLOSED * |
| T-36-70 | 9 | mitigate | Tampering | test_the_criteria_builder_refuses_an_unperformed_checkpoint @ test_demo3_criteria_ruling_record.py | CLOSED |
| T-36-71 | 9 | mitigate | Tampering | test_every_ruled_value_is_an_offered_value_of_its_item @ test_demo3_criteria_ruling_record.py | CLOSED |
| T-36-72 | 9 | mitigate | Tampering | test_the_built_record_transcribes_the_checkpoint_verbatim @ test_demo1b_acceptance_gate_record.py,test_demo3_criteria_ruling_record.py,test_demo3_design_ruling_record.py; test_the_criteria_record_validates_against_its_closed_schema @ test_demo3_criteria_rul... | CLOSED * |
| T-36-73 | 9 | mitigate | Tampering | test_the_criteria_object_is_a_well_formed_evaluator_input @ test_demo3_criteria_ruling_record.py | CLOSED |
| T-36-74 | 9 | mitigate | Tampering | test_the_record_cites_the_frozen_design_record_and_the_packet_at_k @ test_demo3_criteria_ruling_record.py; test_design_record_digest_is_pinned @ test_demo3_criteria_gate.py,test_demo3_design_gate.py ; files: test_demo3_criteria_gate,test_demo3_design_gate | CLOSED |
| T-36-75 | 10 | mitigate | Tampering | test_the_ruled_record_is_the_evaluators_criteria_input @ test_demo3_ruled_criteria_regime.py; test_each_control_follows_its_recorded_decision @ test_demo3_ruled_criteria_regime.py | CLOSED |
| T-36-76 | 10 | mitigate | Spoofing | test_no_presence_only_control_emits_pass_under_the_ruled_record @ test_demo3_ruled_criteria_regime.py | CLOSED |
| T-36-77 | 10 | mitigate | Tampering | test_degraded_input_never_yields_a_positive_outcome_under_the_ruled_record @ test_demo3_ruled_criteria_regime.py; test_each_control_each_kind_is_load_bearing_under_the_ruled_record @ test_demo3_ruled_criteria_regime.py | CLOSED |
| T-36-78 | 10 | mitigate | Elevation of Privilege | test_real_ems_authority_still_refuses_every_control_under_the_ruled_record @ test_demo3_ruled_criteria_regime.py | CLOSED |
| T-36-79 | 10 | mitigate | Tampering | test_no_synthetic_criterion_value_in_the_ruled_record @ test_demo3_ruled_criteria_regime.py; test_the_record_sweep_fires_on_a_planted_copy @ test_demo3_ruled_criteria_regime.py | CLOSED |
| T-36-80 | 10 | mitigate | Tampering | cmd: git diff --quiet / verify command (SUMMARY/ledger) | CLOSED |
| T-36-81 | 11 | mitigate | Tampering | test_post_criteria_counts_bind_to_the_criteria_ruling_commit @ test_demo3_expected_counts_post_criteria.py | CLOSED |
| T-36-82 | 11 | mitigate | Tampering | test_post_criteria_counts_require_a_committed_criteria_record @ test_demo3_expected_counts_post_criteria.py | CLOSED |
| T-36-83 | 11 | mitigate | Tampering | test_the_committed_counts_equal_derive_over_the_transformed_rows @ test_demo3_expected_counts_post_criteria.py | CLOSED |
| T-36-84 | 11 | mitigate | Tampering | test_the_post_criteria_counts_agree_with_the_evaluators_under_the_ruled_record @ test_demo3_expected_counts_post_criteria.py | CLOSED |
| T-36-85 | 11 | mitigate | Tampering | test_the_phase_34_counts_are_byte_unchanged @ test_demo3_expected_counts_post_criteria.py | CLOSED |
| T-36-86 | 11 | mitigate | Repudiation | test_the_counts_state_they_are_an_expectation_not_a_measurement @ test_demo3_expected_counts.py,test_demo3_expected_counts_post_criteria.py ; files: test_demo3_expected_counts_post_criteria | CLOSED |
| T-36-87 | 11 | mitigate | Tampering | test_live_reachable_comes_from_the_real_resolution @ test_demo3_expected_counts.py,test_demo3_expected_counts_post_criteria.py ; files: test_demo3_expected_counts_post_criteria | CLOSED |
| T-36-88 | 11 | mitigate | Tampering | test_reason_enums_are_exactly_this_records_values @ test_demo3_expected_counts.py,test_demo3_expected_counts_post_criteria.py; test_the_counts_validate_against_their_closed_schema @ test_demo3_expected_counts.py,test_demo3_expected_counts_post_criteria.py ;... | CLOSED * |
| T-36-89 | 11 | accept | Tampering | cmd: git diff --quiet / verify command (SUMMARY/ledger) | CLOSED (accepted) |
| T-36-91 | 12 | mitigate | Tampering | test_a_class_status_outside_the_contract_is_refused_for_every_control @ test_demo3_pregate_refusals.py ; files: test_demo3_pregate_refusals | CLOSED |
| T-36-92 | 12 | mitigate | Tampering | test_the_collector_reports_a_class_status_outside_the_contract @ test_demo3_pregate_refusals.py ; files: test_demo3_pregate_refusals | CLOSED |
| T-36-93 | 12 | mitigate | Elevation of Privilege | test_the_evaluators_require_an_admitted_class_status @ test_demo3_pregate_refusals.py ; files: test_demo3_pregate_refusals | CLOSED * |
| T-36-94 | 12 | mitigate | Tampering | test_hostile_acquisition_output_never_yields_a_finding @ test_demo3_pregate_refusals.py; test_evaluators_never_raise_on_hostile_input @ test_demo3_control_evaluators.py ; files: test_demo3_control_evaluators,test_demo3_pregate_refusals | CLOSED |
| T-36-95 | 12 | mitigate | Tampering | test_every_chain_position_has_exactly_one_load_bearing_leg @ test_demo2_chain_load_bearing.py,test_demo3_chain_load_bearing.py; test_the_matrix_is_complete @ test_demo3_degraded_inputs.py; test_every_phase_35_status_maps_to_one_degraded_code @ test_demo3_de... | CLOSED |
| T-36-96 | 12 | mitigate | Tampering | test_the_three_modules_import_only_their_pre_registered_tops @ test_demo3_module_surface.py ; files: test_demo1a_profile_boundaries,test_demo3_module_surface | CLOSED |
| T-36-97 | 12 | mitigate | Repudiation | cmd: git diff --quiet / verify command (SUMMARY/ledger) | CLOSED |
| T-36-137 | 12 | mitigate | Tampering | test_no_discovery_token_in_phase_36_files @ test_demo3_layer_hygiene.py; test_no_bare_supported_word_in_phase_36_files @ test_demo3_layer_hygiene.py ; files: test_demo3_layer_hygiene | CLOSED |
| T-36-98 | 12 | accept | Denial of Service | cmd: git diff --quiet / verify command (SUMMARY/ledger) | CLOSED (accepted) |
| T-36-99 | 13 | mitigate | Tampering | test_control_013_never_drops_a_tag_ruleset @ test_demo3_pregate_refusals.py ; files: test_demo3_pregate_refusals | CLOSED |
| T-36-100 | 13 | mitigate | Tampering | test_presence_reads_refuse_a_reply_of_the_wrong_shape @ test_demo3_pregate_refusals.py ; files: test_demo3_pregate_refusals | CLOSED * |
| T-36-101 | 13 | mitigate | Tampering | test_control_039_counts_only_published_shape_reviewers @ test_demo3_pregate_refusals.py ; files: test_demo3_pregate_refusals | CLOSED |
| T-36-102 | 13 | mitigate | Tampering | test_each_control_compares_or_emits_its_recorded_reason @ test_demo3_control_evaluators.py; test_no_presence_only_control_emits_pass @ test_demo3_control_evaluators.py; test_every_emitted_outcome_is_a_chain_stop_or_the_verdict_mapping @ test_demo3_module_su... | CLOSED |
| T-36-103 | 13 | mitigate | Tampering | test_each_collector_extracts_its_read_fact @ test_demo3_control_collectors.py ; files: test_demo3_control_collectors | CLOSED |
| T-36-104 | 13 | mitigate | Information Disclosure | cmd: git diff --quiet / verify command (SUMMARY/ledger) | CLOSED |
| T-36-105 | 13 | mitigate | Repudiation | cmd: git diff --quiet / verify command (SUMMARY/ledger) | CLOSED |
| T-36-106 | 13 | accept | Tampering | cmd: git diff --quiet / verify command (SUMMARY/ledger) | CLOSED (accepted) |
| T-36-107 | 14 | mitigate | Spoofing | test_content_is_bound_to_the_slot_its_phase_35_record_names @ test_demo3_pregate_refusals.py ; files: test_demo3_pregate_refusals | CLOSED |
| T-36-108 | 14 | mitigate | Tampering | test_content_is_bound_to_the_slot_its_phase_35_record_names @ test_demo3_pregate_refusals.py ; files: test_demo3_pregate_refusals | CLOSED * |
| T-36-109 | 14 | mitigate | Tampering | test_a_repeated_record_id_in_a_class_entry_is_refused @ test_demo3_pregate_refusals.py ; files: test_demo3_pregate_refusals | CLOSED |
| T-36-110 | 14 | mitigate | Spoofing | test_an_applicability_record_is_bound_to_its_control @ test_demo3_pregate_refusals.py ; files: test_demo3_pregate_refusals | CLOSED |
| T-36-111 | 14 | mitigate | Tampering | test_an_applicability_code_or_citation_is_validated_before_it_is_echoed @ test_demo3_pregate_refusals.py ; files: test_demo3_pregate_refusals | CLOSED |
| T-36-112 | 14 | mitigate | Denial of Service | test_the_real_resolver_records_carry_only_the_admitted_keys @ test_demo3_pregate_refusals.py; test_real_ems_authority_refuses_every_control_at_applicability @ test_demo3_control_evaluators.py ; files: test_demo3_control_evaluators,test_demo3_pregate_refusals | CLOSED |
| T-36-113 | 14 | mitigate | Tampering | test_the_matrix_is_complete @ test_demo3_degraded_inputs.py; test_every_chain_position_has_exactly_one_load_bearing_leg @ test_demo2_chain_load_bearing.py,test_demo3_chain_load_bearing.py ; files: test_demo3_chain_load_bearing,test_demo3_degraded_inputs | CLOSED |
| T-36-114 | 14 | mitigate | Tampering | test_constants_equal_their_names_and_code_tuples_derive_from_their_chains @ test_demo3_module_surface.py ; files: test_demo3_module_surface | CLOSED |
| T-36-115 | 14 | accept | Spoofing | cmd: git diff --quiet / verify command (SUMMARY/ledger) | CLOSED (accepted) |
| T-36-116 | 15 | mitigate | Tampering | test_a_fail_detail_always_validates_against_its_own_schema @ test_demo3_pregate_refusals.py ; files: test_demo3_pregate_refusals | CLOSED |
| T-36-117 | 15 | mitigate | Information Disclosure | test_controls_013_and_079_carry_a_digest_reference_for_the_observed_value @ test_demo3_pregate_refusals.py ; files: test_demo3_pregate_refusals | CLOSED |
| T-36-118 | 15 | accept | Information Disclosure | cmd: git diff --quiet / verify command (SUMMARY/ledger) | CLOSED (accepted) |
| T-36-119 | 15 | mitigate | Repudiation | test_a_ruled_but_unparseable_body_is_reported_never_read_as_unruled @ test_demo3_pregate_refusals.py ; files: test_demo3_pregate_refusals | CLOSED |
| T-36-120 | 15 | mitigate | Tampering | test_free_text_notes_cannot_displace_or_erase_a_selection @ test_demo3_pregate_refusals.py ; files: test_demo3_pregate_refusals | CLOSED * |
| T-36-121 | 15 | mitigate | Spoofing | test_checkpoint_state_is_not_performed_until_a_ruling_exists @ test_demo3_criteria_gate.py,test_demo3_design_gate.py; test_checkpoint_record_shape_unruled_and_ruled @ test_demo3_criteria_gate.py,test_demo3_design_gate.py ; files: test_demo3_criteria_gate | CLOSED |
| T-36-122 | 15 | mitigate | Spoofing | test_the_packet_states_reply_shapes_from_the_collectors_own_reading @ test_demo3_pregate_refusals.py; test_the_packet_states_the_short_sample_and_unusable_include_behaviour @ test_demo3_pregate_refusals.py ; files: test_demo3_pregate_refusals | CLOSED |
| T-36-123 | 15 | mitigate | Tampering | test_review_packet_is_the_renderers_output @ test_demo3_criteria_gate.py ; files: test_demo3_criteria_gate | CLOSED |
| T-36-124 | 15 | mitigate | Spoofing | test_review_packet_carries_no_agent_conclusion @ test_demo3_criteria_gate.py,test_demo3_design_gate.py; test_questions_are_pinned_neutral_and_within_tool_limits @ test_demo3_criteria_gate.py,test_demo3_design_gate.py; test_the_value_questions_are_the_plans_... | CLOSED |
| T-36-125 | 15 | mitigate | Tampering | cmd: git diff --quiet / verify command (K3->R re-run EXIT=0) | CLOSED |
| T-36-126 | 15 | accept | Spoofing | cmd: git diff --quiet / verify command (SUMMARY/ledger) | CLOSED (accepted) |
| T-36-127 | 16 | mitigate | Tampering | test_review_packet_is_the_renderers_output @ test_demo3_criteria_gate.py; test_checkpoint_record_shape_unruled_and_ruled @ test_demo3_criteria_gate.py,test_demo3_design_gate.py ; files: test_demo3_criteria_gate | CLOSED |
| T-36-128 | 16 | mitigate | Repudiation | cmd: git diff --quiet / verify command (SUMMARY/ledger) | CLOSED |
| T-36-129 | 16 | mitigate | Spoofing | cmd: git diff --quiet / verify command (SUMMARY/ledger) | CLOSED |
| T-36-130 | 16 | mitigate | Spoofing | test_review_packet_carries_no_agent_conclusion @ test_demo3_criteria_gate.py,test_demo3_design_gate.py; test_questions_are_pinned_neutral_and_within_tool_limits @ test_demo3_criteria_gate.py,test_demo3_design_gate.py ; files: test_demo3_criteria_gate | CLOSED |
| T-36-131 | 16 | mitigate | Tampering | files: test_demo3_pregate_refusals | CLOSED |
| T-36-132 | 16 | mitigate | Tampering | cmd: git diff --quiet / verify command (SUMMARY/ledger) | CLOSED |
| T-36-133 | 16 | mitigate | Tampering | cmd: git diff --quiet / verify command (K3->R re-run EXIT=0) | CLOSED |
| T-36-134 | 16 | mitigate | Tampering | cmd: git diff --quiet / verify command (SUMMARY/ledger) | CLOSED |
| T-36-135 | 16 | accept | Repudiation | cmd: git diff --quiet / verify command (SUMMARY/ledger) | CLOSED (accepted) |
| T-36-136 | 16 | accept | Denial of Service | cmd: git diff --quiet / verify command (SUMMARY/ledger) | CLOSED (accepted) |
| T-36-138 | 17 | mitigate | Tampering | test_a_record_id_outside_the_frozen_shape_is_refused_never_cited @ test_demo3_pregate_refusals.py ; files: test_demo3_pregate_refusals | CLOSED |
| T-36-139 | 17 | mitigate | Elevation of Privilege | test_the_evaluators_refuse_a_bundle_citing_a_malformed_record_id @ test_demo3_pregate_refusals.py ; files: test_demo3_pregate_refusals | CLOSED |
| T-36-140 | 17 | mitigate | Tampering | test_control_014_reads_and_shows_only_the_ruled_sample @ test_demo3_pregate_refusals.py ; files: test_demo3_pregate_refusals | CLOSED |
| T-36-141 | 17 | mitigate | Information Disclosure | test_control_014_reads_and_shows_only_the_ruled_sample @ test_demo3_pregate_refusals.py ; files: test_demo3_pregate_refusals | CLOSED |
| T-36-142 | 17 | mitigate | Tampering | test_control_014_reads_and_shows_only_the_ruled_sample @ test_demo3_pregate_refusals.py ; files: test_demo3_pregate_refusals | CLOSED |
| T-36-143 | 17 | mitigate | Tampering | files: test_demo3_chain_load_bearing,test_demo3_degraded_inputs | CLOSED |
| T-36-144 | 17 | mitigate | Denial of Service | test_every_emitted_wrapper_can_be_encoded_as_utf8 @ test_demo3_pregate_refusals.py ; files: test_demo3_pregate_refusals | CLOSED |
| T-36-145 | 17 | mitigate | Repudiation | test_a_ruling_line_outside_its_ruling_body_is_reported @ test_demo3_pregate_refusals.py ; files: test_demo3_pregate_refusals | OPEN-Low (SEC-36-02) * |
| T-36-146 | 17 | mitigate | Spoofing | test_checkpoint_state_is_not_performed_until_a_ruling_exists @ test_demo3_criteria_gate.py,test_demo3_design_gate.py; test_checkpoint_record_shape_unruled_and_ruled @ test_demo3_criteria_gate.py,test_demo3_design_gate.py ; files: test_demo3_criteria_gate | CLOSED |
| T-36-147 | 17 | mitigate | Tampering | test_review_packet_is_the_renderers_output @ test_demo3_criteria_gate.py ; files: test_demo3_criteria_gate | CLOSED |
| T-36-148 | 17 | mitigate | Tampering | files: test_demo3_control_evaluators,test_demo3_criteria_gate,test_demo3_pregate_refusals | CLOSED |
| T-36-149 | 17 | mitigate | Repudiation | test_every_emitted_wrapper_can_be_encoded_as_utf8 @ test_demo3_pregate_refusals.py ; files: test_demo3_pregate_refusals | CLOSED |
| T-36-150 | 17 | accept | Tampering | cmd: git diff --quiet / verify command (SUMMARY/ledger) | CLOSED (accepted) |
| T-36-151 | 17 | accept | Spoofing | cmd: git diff --quiet / verify command (SUMMARY/ledger) | CLOSED (accepted) |
| T-36-152 | 18 | mitigate | Tampering | test_review_packet_is_the_renderers_output @ test_demo3_criteria_gate.py; test_checkpoint_record_shape_unruled_and_ruled @ test_demo3_criteria_gate.py,test_demo3_design_gate.py ; files: test_demo3_criteria_gate | CLOSED |
| T-36-153 | 18 | mitigate | Repudiation | cmd: git diff --quiet / verify command (SUMMARY/ledger) | CLOSED |
| T-36-154 | 18 | mitigate | Spoofing | cmd: git diff --quiet / verify command (SUMMARY/ledger) | CLOSED |
| T-36-155 | 18 | mitigate | Spoofing | test_review_packet_carries_no_agent_conclusion @ test_demo3_criteria_gate.py,test_demo3_design_gate.py; test_questions_are_pinned_neutral_and_within_tool_limits @ test_demo3_criteria_gate.py,test_demo3_design_gate.py ; files: test_demo3_criteria_gate | CLOSED |
| T-36-156 | 18 | mitigate | Tampering | files: test_demo3_pregate_refusals | CLOSED |
| T-36-157 | 18 | mitigate | Tampering | cmd: git diff --quiet / verify command (SUMMARY/ledger) | CLOSED |
| T-36-158 | 18 | mitigate | Tampering | cmd: git diff --quiet / verify command (K3->R re-run EXIT=0) | CLOSED |
| T-36-159 | 18 | mitigate | Tampering | cmd: git diff --quiet / verify command (SUMMARY/ledger) | CLOSED |
| T-36-160 | 18 | accept | Repudiation | cmd: git diff --quiet / verify command (SUMMARY/ledger) | CLOSED (accepted) |
| T-36-161 | 18 | accept | Denial of Service | cmd: git diff --quiet / verify command (SUMMARY/ledger) | CLOSED (accepted) |
