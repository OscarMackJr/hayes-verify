---
phase: 21-contracts-the-contracts-review-gate
audited: 2026-09-27
auditor: gsd-security-auditor (retroactive, v4.0 close ruling C4)
audit_head: 80dabe13e2
threats_total: 99
threats_closed: 99
threats_open: 0
mitigate_rows: 92
accept_rows: 7
transfer_rows: 0
blockers: 0
warnings: 2
unregistered_flags: 0
asvs_level: not declared for this phase
status: secured
row_status:
  T-21-01: closed
  T-21-02: closed
  T-21-03: closed
  T-21-04: closed
  T-21-05: closed
  T-21-06: closed
  T-21-07: closed
  T-21-08: closed
  T-21-09: closed
  T-21-10: closed
  T-21-11: closed
  T-21-12: closed
  T-21-13: closed
  T-21-14: closed
  T-21-15: closed
  T-21-16: closed
  T-21-17: closed
  T-21-18: closed (accepted)
  T-21-19: closed
  T-21-20: closed
  T-21-21: closed
  T-21-22: closed
  T-21-23: closed
  T-21-24: closed
  T-21-25: closed
  T-21-26: closed
  T-21-27: closed
  T-21-28: closed
  T-21-29: closed
  T-21-30: closed
  T-21-31: closed
  T-21-32: closed
  T-21-33: closed
  T-21-34: closed
  T-21-35: closed
  T-21-36: closed
  T-21-37: closed
  T-21-38: closed
  T-21-39: closed
  T-21-40: closed
  T-21-41: closed
  T-21-42: closed
  T-21-43: closed
  T-21-44: closed
  T-21-45: closed (accepted)
  T-21-46: closed
  T-21-47: closed
  T-21-48: closed
  T-21-49: closed
  T-21-50: closed
  T-21-51: closed
  T-21-52: closed
  T-21-53: closed
  T-21-54: closed (accepted)
  T-21-55: closed
  T-21-56: closed
  T-21-57: closed
  T-21-58: closed
  T-21-59: closed
  T-21-60: closed
  T-21-61: closed
  T-21-62: closed
  T-21-63: closed
  T-21-64: closed
  T-21-65: closed
  T-21-66: closed
  T-21-67: closed
  T-21-68: closed
  T-21-69: closed
  T-21-70: closed
  T-21-71: closed
  T-21-72: closed (accepted)
  T-21-73: closed
  T-21-74: closed
  T-21-75: closed
  T-21-76: closed
  T-21-77: closed
  T-21-78: closed
  T-21-79: closed
  T-21-80: closed (accepted)
  T-21-81: closed
  T-21-82: closed
  T-21-83: closed
  T-21-84: closed
  T-21-85: closed
  T-21-86: closed
  T-21-87: closed
  T-21-88: closed
  T-21-89: closed (accepted)
  T-21-90: closed
  T-21-91: closed
  T-21-92: closed
  T-21-93: closed
  T-21-94: closed
  T-21-95: closed
  T-21-96: closed
  T-21-97: closed
  T-21-98: closed (accepted)
  T-21-99: closed
---
# Phase 21 -- Retroactive Security Audit

Retroactive audit run under the developer's v4.0 close ruling C4 (`.planning/v4.0-CLOSE-RULINGS.md`, "Close process gaps first (Recommended)"), closing the gap recorded in `.planning/v4.0-MILESTONE-AUDIT.md` (no SECURITY.md for phase 21). No implementation file was modified. The developer's rulings in `21-CHECKPOINT-CONTRACTS-REVIEW.md` are treated as genuine and were not re-ruled.

## Method

Every table row of the LAST `<threat_model>` block of 21-01..21-11 PLAN.md (including gap-closure plans 21-09..21-11) was parsed by script: 99 rows, 99 unique IDs (per plan 9/11/9/10/8/9/8/9/8/9/9). For each `mitigate` row every `test_*` name was resolved against `git grep '^\s*def test_' HEAD -- tests` and `git ls-tree HEAD tests`. All resolved checks were executed in one targeted pytest process (`./.venv/Scripts/python.exe -m pytest -q -p no:cacheprovider <161 node ids/modules>`): **213 passed, exit 0 (207.56s)**. The named tests plant the offending input and assert the refusal, so each can fail on its threat; no additional per-row mutation control was run (disclosed). Sixteen `mitigate` rows name per-task commands with their assertions (scoped `git show --name-status`, porcelain count, `git diff --quiet -- pyproject.toml`, byte-identity verifies, `git merge-base --is-ancestor`); these satisfy CLAUDE.md's named-command clause. Of those, the pyproject leg was re-checked at HEAD: none of the 35 phase-21 commits touches `pyproject.toml` and `git diff --quiet -- pyproject.toml` exits 0; the `../ems` legs (T-21-58, T-21-64) cannot be re-run by this auditor (guard hook) and rest on the SUMMARY-recorded outputs. `accept` rows were checked for rationale and severity.

## Results

99/99 closed, 0 open. 92 `mitigate` rows closed; 7 `accept` rows carry rationale with declared severity medium (6) or low (1) -- none high/critical, so none required a developer ruling. T-21-65's blocking human checkpoint was genuinely performed: `21-CHECKPOINT-CONTRACTS-REVIEW.md` records 20 `Option selected (verbatim)` entries from the orchestrator's own AskUserQuestion.

## Warnings (non-blocking)

- **W-21-1** T-21-13 cites `test_an_approval_citing_a_path_absent_at_its_commit_is_refused`, which 21-11 (ec28c8cdd0) removed and replaced with `test_a_reachable_commit_missing_the_cited_path_still_reports_the_older_code` plus `test_a_dangling_committed_ruling_record_is_refused`. The row's other three named tests exist and pass; the mitigation is present, the citation is stale (register not edited after execution, consistent with the DI-26-05 precedent).
- **W-21-2** Sixteen rows are per-execution invariants enforced by task acceptance commands rather than by a test in the tree; they are closed on the named command plus recorded SUMMARY output, and cannot fail again after the fact. T-21-58/T-21-64 (`../ems` read-only proof) were not re-run (guard denies `../ems`).

## Open threats

- none

## Unregistered flags

none unmapped (SUMMARY `## Threat Flags` sections were checked; only 21-11-SUMMARY.md carries a `## Threat Flags` section, reading None; the other ten SUMMARY files have no such section, so SUMMARY is not a complete surface list and the register itself was audited in full).

## Threat verification register

| Threat ID | Plan | Category | Disposition | Status | Evidence |
|---|---|---|---|---|---|
| T-21-01 | 21-01 | Spoofing | mitigate | closed | `test_a_target_contract_naming_a_branch_is_rejected` (tests/test_demo1a_target_contract_schema.py:97); `test_a_target_contract_naming_a_short_sha_is_rejected` (tests/test_demo1a_target_contract_schema.py:147); `test_a_target_contract_naming_a_tag_is_rejected` (tests/test_demo1a_target_contract_schema.py:138); +2 more |
| T-21-02 | 21-01 | Tampering | mitigate | closed | `test_a_forty_hex_sha_followed_by_a_newline_is_rejected` (tests/test_demo1a_target_contract_schema.py:177) |
| T-21-03 | 21-01 | Tampering | mitigate | closed | `test_a_branch_field_beside_the_sha_is_rejected` (tests/test_demo1a_target_contract_schema.py:238); `test_every_object_level_rejects_an_undeclared_key` (tests/test_demo1a_assessment_package_schema.py:448); `test_every_object_schema_declares_additional_properties_false` (tests/test_demo1a_assessment_package_schema.py:481); +1 more |
| T-21-04 | 21-01 | Repudiation | mitigate | closed | `test_every_ref_in_the_contract_schemas_resolves_through_the_registry` (tests/test_demo1a_target_contract_schema.py:357); `test_the_commit_sha_constraint_is_load_bearing` (tests/test_demo1a_target_contract_schema.py:105); `test_the_valid_target_contract_fixture_validates_with_zero_errors` (tests/test_demo1a_target_contract_schema.py:87) |
| T-21-05 | 21-01 | Tampering | mitigate | closed | `test_canonical_json_bytes_equal_the_run_record_sink_serializer` (tests/test_demo1a_target_contract_schema.py:120); `test_document_sha256_is_independent_of_key_insertion_order` (tests/test_demo1a_target_contract_schema.py:384) |
| T-21-06 | 21-01 | Tampering | mitigate | closed | `test_demo1a_reconciliation` (tests/test_demo1a_reconciliation.py); `test_no_demo1a_module_carries_a_phase_fifteen_signature_token` (tests/test_demo1a_reconciliation.py:978); `test_the_demo1a_modules_do_not_perturb_phase_fifteen_component_discovery` (tests/test_demo1a_reconciliation.py:987) |
| T-21-07 | 21-01 | Tampering | mitigate | closed | `test_demo1a_phase_governance` (tests/test_demo1a_phase_governance.py); `test_no_phase_twenty_document_or_test_invokes_a_bare_python` (tests/test_demo1a_phase_governance.py:153) |
| T-21-08 | 21-01 | Tampering | mitigate | closed | named command/automated criterion in plan task (Each task's acceptance criteria: `git show --name-status --format= HEAD` lists exactly the task's files and th...) |
| T-21-09 | 21-01 | Tampering | mitigate | closed | named command/automated criterion in plan task (`git diff --quiet -- pyproject.toml; echo "EXIT=$?"` printing `EXIT=0` in Task 1's acceptance criteria. No tas...) -- re-checked: 0/35 phase commits touch pyproject.toml |
| T-21-10 | 21-02 | Elevation of Privilege | mitigate | closed | `test_a_malformed_approval_block_is_refused` (tests/test_demo1a_profile_consumption_gate.py:249); `test_a_profile_without_an_approval_block_is_refused` (tests/test_demo1a_profile_consumption_gate.py:228); `test_a_profile_without_an_approval_block_is_schema_invalid` (tests/test_demo1a_supported_control_profile_schema.py:86); +3 more |
| T-21-11 | 21-02 | Spoofing | mitigate | closed | `test_a_fixture_approval_marker_is_never_accepted_as_developer_approval` (tests/test_demo1a_profile_consumption_gate.py:264); `test_an_approval_carrying_both_a_fixture_marker_and_a_ruling_record_is_rejected` (tests/test_demo1a_supported_control_profile_schema.py:173); `test_the_approval_kind_exclusivity_is_load_bearing` (tests/test_demo1a_supported_control_profile_schema.py:195) |
| T-21-12 | 21-02 | Spoofing | mitigate | closed | `test_a_free_text_approver_field_does_not_satisfy_the_approval_schema` (tests/test_demo1a_supported_control_profile_schema.py:112) |
| T-21-13 | 21-02 | Spoofing | mitigate | closed | `test_an_approval_citing_a_commit_absent_from_the_repository_is_refused` (tests/test_demo1a_profile_consumption_gate.py:342); `test_an_approval_citing_a_partially_ruled_record_is_refused` (tests/test_demo1a_profile_consumption_gate.py:373); `test_an_approval_citing_a_record_with_no_ruling_section_is_refused` (tests/test_demo1a_profile_consumption_gate.py:366); +1 more -- stale citation, successor test present (W-21-1) |
| T-21-14 | 21-02 | Elevation of Privilege | mitigate | closed | `test_demo1a_git_reader` (tests/test_demo1a_git_reader.py); `test_the_allowlist_is_exactly_the_four_declared_verbs` (tests/test_demo1a_git_reader.py:142); `test_the_gate_reaches_subprocess_only_through_the_git_reader` (tests/test_demo1a_profile_consumption_gate.py:676) |
| T-21-15 | 21-02 | Tampering | mitigate | closed | `test_demo1a_readonly_proof` (tests/test_demo1a_readonly_proof.py); `test_the_throwaway_git_helper_refuses_this_repository_root` (tests/test_demo1a_readonly_proof.py:775) |
| T-21-16 | 21-02 | Repudiation | mitigate | closed | `test_a_control_naming_an_undeclared_evidence_source_class_is_refused` (tests/test_demo1a_supported_control_profile_schema.py:295); `test_a_semantically_invalid_profile_is_refused` (tests/test_demo1a_profile_consumption_gate.py:303) |
| T-21-17 | 21-02 | Repudiation | mitigate | closed | `test_require_consumable_profile_raises_with_the_refusal_code` (tests/test_demo1a_profile_consumption_gate.py:484); `test_the_refusal_codes_are_the_declared_precedence_tuple` (tests/test_demo1a_profile_consumption_gate.py:466) |
| T-21-18 | 21-02 | Spoofing | accept | closed (accepted) | accept, severity medium; rationale present in 21-02-PLAN.md; not high/critical, no developer ruling required |
| T-21-19 | 21-02 | Tampering | mitigate | closed | `test_demo1a_phase_governance` (tests/test_demo1a_phase_governance.py); `test_demo1a_reconciliation` (tests/test_demo1a_reconciliation.py); `test_no_phase_twenty_document_or_test_invokes_a_bare_python` (tests/test_demo1a_phase_governance.py:153); +1 more |
| T-21-20 | 21-02 | Tampering | mitigate | closed | named command/automated criterion in plan task (Each task's `git show --name-status --format= HEAD` and porcelain-count criteria (override 14); `git diff --qu...) -- pyproject leg re-checked at HEAD |
| T-21-21 | 21-03 | Tampering | mitigate | closed | `test_a_tampered_embedded_profile_fails_its_digest_check` (tests/test_demo1a_assessment_package_schema.py:112); `test_a_tampered_embedded_target_contract_fails_its_digest_check` (tests/test_demo1a_assessment_package_schema.py:81); `test_demo1a_assessment_package_schema` (tests/test_demo1a_assessment_package_schema.py); +1 more |
| T-21-22 | 21-03 | Tampering | mitigate | closed | `test_an_embedded_copy_with_reordered_keys_still_matches_its_digest` (tests/test_demo1a_assessment_package_schema.py:139); `test_canonical_json_bytes_equal_the_run_record_sink_serializer` (tests/test_demo1a_target_contract_schema.py:120); `test_demo1a_target_contract_schema` (tests/test_demo1a_target_contract_schema.py) |
| T-21-23 | 21-03 | Spoofing | mitigate | closed | `test_a_package_whose_run_id_equals_its_target_id_is_rejected` (tests/test_demo1a_assessment_package_schema.py:185); `test_a_run_id_shaped_as_a_commit_sha_or_a_bare_timestamp_is_rejected` (tests/test_demo1a_assessment_package_schema.py:198) |
| T-21-24 | 21-03 | Spoofing | mitigate | closed | `test_an_evidence_record_without_the_fixture_source_marker_is_rejected` (tests/test_demo1a_assessment_package_schema.py:240) |
| T-21-25 | 21-03 | Repudiation | mitigate | closed | `test_a_result_citing_an_evidence_record_the_package_does_not_carry_is_refused` (tests/test_demo1a_assessment_package_schema.py:265); `test_a_target_binding_disagreeing_with_its_embedded_contract_is_refused` (tests/test_demo1a_assessment_package_schema.py:277); `test_an_authority_binding_disagreeing_with_its_embedded_profile_pin_is_refused` (tests/test_demo1a_assessment_package_schema.py:298) |
| T-21-26 | 21-03 | Tampering | mitigate | closed | `test_every_object_level_rejects_an_undeclared_key` (tests/test_demo1a_assessment_package_schema.py:448); `test_every_object_schema_declares_additional_properties_false` (tests/test_demo1a_assessment_package_schema.py:481) |
| T-21-27 | 21-03 | Tampering | mitigate | closed | `test_demo1a_reconciliation` (tests/test_demo1a_reconciliation.py); `test_no_contract_schema_id_names_result_or_evidence` (tests/test_demo1a_assessment_package_schema.py:494); `test_the_demo1a_modules_do_not_perturb_phase_fifteen_component_discovery` (tests/test_demo1a_reconciliation.py:987) |
| T-21-28 | 21-03 | Repudiation | mitigate | closed | `test_every_semantic_problem_code_is_produced_by_a_named_test` (tests/test_demo1a_assessment_package_schema.py:655); `test_the_package_semantic_problem_codes_are_the_declared_tuple` (tests/test_demo1a_assessment_package_schema.py:506) |
| T-21-29 | 21-03 | Tampering | mitigate | closed | named command/automated criterion in plan task (Each task's `git show --name-status --format= HEAD` and porcelain-count criteria (override 14); Task 2's `git ...) |
| T-21-30 | 21-04 | Tampering | mitigate | closed | `test_a_result_with_no_outcome_is_rejected` (tests/test_demo1a_result_rules.py:219); `test_an_outcome_outside_the_closed_enum_is_rejected` (tests/test_demo1a_result_rules.py:210); `test_demo1a_result_rules` (tests/test_demo1a_result_rules.py); +2 more |
| T-21-31 | 21-04 | Repudiation | mitigate | closed | `test_a_result_citing_an_evidence_record_the_package_does_not_carry_is_refused` (tests/test_demo1a_assessment_package_schema.py:265); `test_an_evaluated_fail_citing_zero_evidence_records_is_rejected` (tests/test_demo1a_result_rules.py:84); `test_an_evaluated_pass_citing_zero_evidence_records_is_rejected` (tests/test_demo1a_result_rules.py:73); +2 more |
| T-21-32 | 21-04 | Repudiation | mitigate | closed | `test_a_not_applicable_citing_no_applicability_rule_source_is_rejected` (tests/test_demo1a_result_rules.py:114); `test_the_applicability_citation_rule_is_load_bearing` (tests/test_demo1a_result_rules.py:125) |
| T-21-33 | 21-04 | Spoofing | mitigate | closed | `test_a_run_with_no_resolved_control_must_carry_the_no_resolution_status` (tests/test_demo1a_result_rules.py:351); `test_an_empty_control_result_set_is_a_no_resolution_run` (tests/test_demo1a_result_rules.py:382); `test_no_run_status_token_is_success_shaped` (tests/test_demo1a_result_rules.py:403); +3 more |
| T-21-34 | 21-04 | Tampering | mitigate | closed | `test_every_conditional_if_names_its_required_keys` (tests/test_demo1a_result_rules.py:632) |
| T-21-35 | 21-04 | Repudiation | mitigate | closed | `test_an_authority_gap_reason_on_any_other_outcome_is_rejected` (tests/test_demo1a_result_rules.py:159); `test_an_authority_gap_without_a_reason_code_is_rejected` (tests/test_demo1a_result_rules.py:143); `test_the_authority_gap_reason_rule_is_load_bearing` (tests/test_demo1a_result_rules.py:170); +1 more |
| T-21-36 | 21-04 | Spoofing | mitigate | closed | `test_a_package_carrying_an_aggregate_score_grade_or_percentage_is_rejected` (tests/test_demo1a_result_rules.py:481); `test_no_contract_schema_declares_a_score_grade_or_percentage_property` (tests/test_demo1a_result_rules.py:494); `test_the_score_property_ban_fires_on_a_planted_property` (tests/test_demo1a_result_rules.py:503); +1 more |
| T-21-37 | 21-04 | Tampering | mitigate | closed | `test_a_float_valued_count_is_refused` (tests/test_demo1a_result_rules.py:532); `test_a_negative_count_is_rejected` (tests/test_demo1a_result_rules.py:541); `test_per_state_counts_that_disagree_with_the_results_are_refused` (tests/test_demo1a_result_rules.py:523) |
| T-21-38 | 21-04 | Tampering | mitigate | closed | named command/automated criterion in plan task (Task 2's acceptance criterion: the backgrounded run over every `tests/test_demo1a_*.py`, whose own summary lin...) |
| T-21-39 | 21-04 | Tampering | mitigate | closed | named command/automated criterion in plan task (Each task's acceptance criteria: `git show --name-status --format= HEAD` lists exactly that task's files, and ...) |
| T-21-40 | 21-05 | Information Disclosure | mitigate | closed | `test_demo1a_golden_package_sweep_coverage` (tests/test_demo1a_golden_package_sweep_coverage.py); `test_every_golden_package_file_is_on_the_credential_sweep_surface` (tests/test_demo1a_golden_package_sweep_coverage.py:138); `test_the_golden_package_root_holds_exactly_the_pinned_fixture_files` (tests/test_demo1a_golden_package_sweep_coverage.py:119) |
| T-21-41 | 21-05 | Information Disclosure | mitigate | closed | `test_a_marker_planted_in_the_golden_directory_fails_the_repository_wide_sweep` (tests/test_demo1a_golden_package_sweep_coverage.py:171); `test_a_marker_under_the_ignored_run_root_is_off_the_sweep_surface` (tests/test_demo1a_golden_package_sweep_coverage.py:211) |
| T-21-42 | 21-05 | Tampering | mitigate | closed | `test_aa4_launcher_purity` (tests/test_aa4_launcher_purity.py); `test_aa4_suite_credential_sweep` (tests/test_aa4_suite_credential_sweep.py); `test_no_key_material_in_repository` (tests/test_aa4_launcher_purity.py:342) |
| T-21-43 | 21-05 | Information Disclosure | mitigate | closed | `test_aa4_suite_credential_sweep` (tests/test_aa4_suite_credential_sweep.py); `test_no_real_credential_or_key_material_in_the_repository` (tests/test_aa4_suite_credential_sweep.py:351) |
| T-21-44 | 21-05 | Repudiation | mitigate | closed | `test_aa4_suite_credential_sweep` (tests/test_aa4_suite_credential_sweep.py); `test_demo1a_golden_package_sweep_coverage` (tests/test_demo1a_golden_package_sweep_coverage.py) |
| T-21-45 | 21-05 | Tampering | accept | closed (accepted) | accept, severity medium; rationale present in 21-05-PLAN.md; not high/critical, no developer ruling required |
| T-21-46 | 21-05 | Tampering | mitigate | closed | `test_demo1a_phase21_governance` (tests/test_demo1a_phase21_governance.py); `test_every_phase_twenty_one_plan_is_reached_by_the_scanner` (tests/test_demo1a_phase21_governance.py:129); `test_no_phase_twenty_one_document_invokes_a_bare_python` (tests/test_demo1a_phase21_governance.py:110); +2 more |
| T-21-47 | 21-05 | Tampering | mitigate | closed | named command/automated criterion in plan task (Every planted file lives under `tmp_path` (inside the gitignored `.pytest-temp/`); each task's acceptance crit...) |
| T-21-48 | 21-06 | Elevation of Privilege | mitigate | closed | `test_a_new_demo1a_artifact_committed_before_the_ruling_is_reported` (tests/test_demo1a_checkpoint_ancestry.py:146); `test_a_phase_directory_commit_before_the_ruling_is_reported` (tests/test_demo1a_checkpoint_ancestry.py:66); `test_a_side_branch_commit_merged_after_the_ruling_is_reported` (tests/test_demo1a_checkpoint_ancestry.py:208); +1 more |
| T-21-49 | 21-06 | Repudiation | mitigate | closed | `test_ancestry_not_timestamps_decides_predating` (tests/test_demo1a_checkpoint_ancestry.py:250) |
| T-21-50 | 21-06 | Repudiation | mitigate | closed | `test_a_phase_twenty_one_path_committed_before_the_ruling_is_not_reported` (tests/test_demo1a_checkpoint_ancestry.py:176); `test_commits_after_the_ruling_are_not_reported` (tests/test_demo1a_checkpoint_ancestry.py:109) |
| T-21-51 | 21-06 | Tampering | mitigate | closed | `test_the_phase_twenty_paths_at_the_base_commit_are_the_pinned_measurement` (tests/test_demo1a_checkpoint_ancestry.py:415); `test_the_pinned_sets_are_the_measured_and_declared_paths` (tests/test_demo1a_checkpoint_ancestry.py:406) |
| T-21-52 | 21-06 | Elevation of Privilege | mitigate | closed | `test_demo1a_git_reader` (tests/test_demo1a_git_reader.py); `test_the_allowlist_is_exactly_the_four_declared_verbs` (tests/test_demo1a_git_reader.py:142); `test_the_ancestry_module_reaches_subprocess_only_through_the_git_reader` (tests/test_demo1a_checkpoint_ancestry.py:424) |
| T-21-53 | 21-06 | Tampering | mitigate | closed | `test_a_base_commit_that_is_not_an_ancestor_of_the_ruling_is_refused` (tests/test_demo1a_checkpoint_ancestry.py:343); `test_a_ruling_commit_that_is_not_an_ancestor_of_head_is_refused` (tests/test_demo1a_checkpoint_ancestry.py:311) |
| T-21-54 | 21-06 | Repudiation | accept | closed (accepted) | accept, severity medium; rationale present in 21-06-PLAN.md; not high/critical, no developer ruling required |
| T-21-55 | 21-06 | Tampering | mitigate | closed | `test_demo1a_readonly_proof` (tests/test_demo1a_readonly_proof.py); `test_the_throwaway_git_helper_refuses_this_repository_root` (tests/test_demo1a_readonly_proof.py:775) |
| T-21-56 | 21-06 | Tampering | mitigate | closed | `test_demo1a_phase_governance` (tests/test_demo1a_phase_governance.py); `test_demo1a_reconciliation` (tests/test_demo1a_reconciliation.py); `test_no_phase_twenty_document_or_test_invokes_a_bare_python` (tests/test_demo1a_phase_governance.py:153); +1 more |
| T-21-57 | 21-07 | Repudiation | mitigate | closed | `test_demo1a_decision_record` (tests/test_demo1a_decision_record.py); `test_every_item_lists_at_least_two_alternatives_and_exactly_one_agent_recommendation` (tests/test_demo1a_decision_record.py:207); `test_every_recommendation_names_one_of_its_listed_alternatives` (tests/test_demo1a_decision_record.py:212); +3 more |
| T-21-58 | 21-07 | Tampering | mitigate | closed | named command/automated criterion in plan task (`--no-optional-locks` on `status`; Task 1's acceptance criterion requiring `ems_status_before.txt` and `ems_st...) -- not re-run (guard denies ../ems) |
| T-21-59 | 21-07 | Spoofing | mitigate | closed | `test_the_ems_pin_item_proposes_a_full_forty_hex_commit_and_no_working_tree_state` (tests/test_demo1a_decision_record.py:318) |
| T-21-60 | 21-07 | Tampering | mitigate | closed | `test_demo1a_adoption_manifest` (tests/test_demo1a_adoption_manifest.py); `test_every_adapt_row_is_accounted_for_in_the_reuse_item` (tests/test_demo1a_decision_record.py:385); `test_no_blocked_pending_authority_row_is_proposed_for_adoption` (tests/test_demo1a_decision_record.py:369); +1 more |
| T-21-61 | 21-07 | Repudiation | mitigate | closed | `test_the_golden_location_item_cites_the_sweep_coverage_tests` (tests/test_demo1a_decision_record.py:394) |
| T-21-62 | 21-07 | Elevation of Privilege | mitigate | closed | `test_demo1a_git_reader` (tests/test_demo1a_git_reader.py); `test_the_allowlist_is_exactly_the_four_declared_verbs` (tests/test_demo1a_git_reader.py:142) |
| T-21-63 | 21-07 | Tampering | mitigate | closed | `test_demo0_phase_governance` (tests/test_demo0_phase_governance.py); `test_demo1a_decision_record` (tests/test_demo1a_decision_record.py); `test_demo1a_phase21_governance` (tests/test_demo1a_phase21_governance.py); +1 more |
| T-21-64 | 21-07 | Repudiation | mitigate | closed | named command/automated criterion in plan task (Task 1's second verify re-reads `../ems` HEAD at verify time and requires it in D1; the SUMMARY quotes the raw...) -- not re-run (guard denies ../ems) |
| T-21-65 | 21-08 | Spoofing | mitigate | closed | `test_demo1a_checkpoint_record` (tests/test_demo1a_checkpoint_record.py); `test_every_ruling_section_is_unruled_or_carries_verbatim_provenance` (tests/test_demo1a_certification_gate_record.py:589) -- checkpoint performed; 20 verbatim selections in 21-CHECKPOINT-CONTRACTS-REVIEW.md |
| T-21-66 | 21-08 | Elevation of Privilege | mitigate | closed | `test_demo1a_checkpoint_record` (tests/test_demo1a_checkpoint_record.py); `test_the_consumption_gate_reads_exactly_the_unruled_items_as_not_yet_ruled` (tests/test_demo1a_checkpoint_record.py:333) |
| T-21-67 | 21-08 | Repudiation | mitigate | closed | `test_every_judgement_item_states_the_rows_it_covers_once_ruled` (tests/test_demo1a_checkpoint_record.py:293); `test_the_consumption_gate_reads_exactly_the_unruled_items_as_not_yet_ruled` (tests/test_demo1a_checkpoint_record.py:333) |
| T-21-68 | 21-08 | Repudiation | mitigate | closed | `test_the_packet_fidelity_check_fires_on_a_dropped_or_altered_row` (tests/test_demo1a_certification_gate_record.py:2696); `test_the_review_packet_lists_every_grouped_row_exactly_once` (tests/test_demo1a_checkpoint_record.py:505); `test_the_review_packet_reproduces_every_read_in_full_row_verbatim` (tests/test_demo1a_checkpoint_record.py:492); +2 more |
| T-21-69 | 21-08 | Repudiation | mitigate | closed | `test_every_result_rule_item_quotes_observed_red_evidence` (tests/test_demo1a_checkpoint_record.py:524) |
| T-21-70 | 21-08 | Tampering | mitigate | closed | named command/automated criterion in plan task (Task 3 step 6: `git show --name-status --format= HEAD` lists only the record, and `git merge-base --is-ancesto...) |
| T-21-71 | 21-08 | Repudiation | mitigate | closed | `test_every_ruling_section_is_unruled_or_carries_verbatim_provenance` (tests/test_demo1a_certification_gate_record.py:589) |
| T-21-72 | 21-08 | Spoofing | accept | closed (accepted) | accept, severity medium; rationale present in 21-08-PLAN.md; not high/critical, no developer ruling required |
| T-21-73 | 21-08 | Tampering | mitigate | closed | `test_demo0_phase_governance` (tests/test_demo0_phase_governance.py); `test_demo1a_checkpoint_record` (tests/test_demo1a_checkpoint_record.py); `test_demo1a_phase21_governance` (tests/test_demo1a_phase21_governance.py); +1 more |
| T-21-74 | 21-09 | Spoofing | mitigate | closed | `test_demo1a_checkpoint_record` (tests/test_demo1a_checkpoint_record.py); `test_phase_twenty_uat_item_one_quotes_the_committed_ruling_record` (tests/test_demo1a_checkpoint_record.py:701); `test_the_uat_binding_fires_on_an_altered_quote` (tests/test_demo1a_checkpoint_record.py:714) |
| T-21-75 | 21-09 | Repudiation | mitigate | closed | named command/automated criterion in plan task (Task 1's second verify, which exits 1 unless item 2's section is byte-identical to the bytes saved before edit...) |
| T-21-76 | 21-09 | Elevation of Privilege | mitigate | closed | named command/automated criterion in plan task (Task 1's precondition over `demo1a_profile_consumption_gate.ruling_record_problems` at the newest and oldest c...) -- `ruling_record_problems` at src/hayes_verify/demo1a_profile_consumption_gate.py:171 |
| T-21-77 | 21-09 | Elevation of Privilege | mitigate | closed | `test_demo1a_checkpoint_ancestry` (tests/test_demo1a_checkpoint_ancestry.py); `test_no_phase_22_to_27_artifact_predates_the_contracts_ruling` (tests/test_demo1a_checkpoint_ancestry.py:474); `test_the_live_walk_reports_phase_twenty_one_work_when_it_is_not_in_the_pinned_set` (tests/test_demo1a_checkpoint_ancestry.py:488) |
| T-21-78 | 21-09 | Tampering | mitigate | closed | `test_the_pinned_ruling_commit_is_the_first_fully_ruled_version_of_the_record` (tests/test_demo1a_checkpoint_ancestry.py:446) |
| T-21-79 | 21-09 | Tampering | mitigate | closed | `test_the_pinned_phase_twenty_and_twenty_one_set_equals_the_demo1a_paths_at_the_ruling_commit` (tests/test_demo1a_checkpoint_ancestry.py:466) |
| T-21-80 | 21-09 | Repudiation | accept | closed (accepted) | accept, severity medium; rationale present in 21-09-PLAN.md; not high/critical, no developer ruling required |
| T-21-81 | 21-09 | Tampering | mitigate | closed | named command/automated criterion in plan task (Each task's acceptance criteria: `git show --name-status --format= HEAD` lists exactly that task's files, and ...) |
| T-21-82 | 21-10 | Spoofing | mitigate | closed | `test_a_trailing_newline_in_a_pattern_only_target_field_is_rejected` (tests/test_demo1a_target_contract_schema.py:613); `test_demo1a_target_contract_schema` (tests/test_demo1a_target_contract_schema.py); `test_the_trailing_newline_guard_is_load_bearing` (tests/test_demo1a_target_contract_schema.py:628) |
| T-21-83 | 21-10 | Spoofing | mitigate | closed | `test_a_trailing_newline_in_a_pattern_only_package_field_is_rejected` (tests/test_demo1a_assessment_package_schema.py:759); `test_a_trailing_newline_in_a_pattern_only_profile_field_is_rejected` (tests/test_demo1a_supported_control_profile_schema.py:546); `test_demo1a_assessment_package_schema` (tests/test_demo1a_assessment_package_schema.py); +3 more |
| T-21-84 | 21-10 | Tampering | mitigate | closed | `test_demo1a_target_contract_schema` (tests/test_demo1a_target_contract_schema.py); `test_every_pattern_bearing_string_definition_is_protected` (tests/test_demo1a_target_contract_schema.py:534); `test_the_pattern_sample_map_covers_every_pattern_bearing_definition` (tests/test_demo1a_target_contract_schema.py:520); +1 more |
| T-21-85 | 21-10 | Repudiation | mitigate | closed | `test_every_pattern_bearing_string_definition_rejects_a_trailing_newline_value` (tests/test_demo1a_target_contract_schema.py:561) |
| T-21-86 | 21-10 | Denial of Service | mitigate | closed | `test_the_control_character_guard_admits_clean_strings_and_every_non_string_instance` (tests/test_demo1a_target_contract_schema.py:583); `test_the_unmutated_profile_fixture_still_validates_with_zero_errors` (tests/test_demo1a_supported_control_profile_schema.py:571) |
| T-21-87 | 21-10 | Tampering | mitigate | closed | `test_no_contract_schema_pattern_uses_a_non_portable_anchor` (tests/test_demo1a_target_contract_schema.py:663) |
| T-21-88 | 21-10 | Tampering | mitigate | closed | named command/automated criterion in plan task (Enforcing checks: Task 1's DEMO-0 regression under override 6, and Task 2's backgrounded plan-end run over all...) |
| T-21-89 | 21-10 | Repudiation | accept | closed (accepted) | accept, severity low; rationale present in 21-10-PLAN.md; not high/critical, no developer ruling required |
| T-21-90 | 21-10 | Tampering | mitigate | closed | named command/automated criterion in plan task (Enforcing checks in each task's acceptance criteria: `git show --name-status --format= HEAD` lists exactly tha...) |
| T-21-91 | 21-11 | Spoofing | mitigate | closed | `test_a_dangling_committed_ruling_record_is_refused` (tests/test_demo1a_profile_consumption_gate.py:398); `test_demo1a_profile_consumption_gate` (tests/test_demo1a_profile_consumption_gate.py) |
| T-21-92 | 21-11 | Repudiation | mitigate | closed | `test_the_same_dangling_commit_is_consumable_once_it_is_reachable` (tests/test_demo1a_profile_consumption_gate.py:414) |
| T-21-93 | 21-11 | Elevation of Privilege | mitigate | closed | `test_the_trusted_head_parameter_has_no_default` (tests/test_demo1a_profile_consumption_gate.py:500) |
| T-21-94 | 21-11 | Repudiation | mitigate | closed | `test_every_declared_capability_control_names_a_gate_that_exists` (tests/test_demo1a_applicability_resolution.py:1290); `test_the_ancestry_wiring_check_fires_on_a_module_without_it` (tests/test_demo1a_profile_consumption_gate.py:530); `test_the_control_gate_check_fires_on_a_planted_missing_gate` (tests/test_demo1a_profile_consumption_gate.py:568); +1 more |
| T-21-95 | 21-11 | Denial of Service | mitigate | closed | `test_a_reachable_commit_missing_the_cited_path_still_reports_the_older_code` (tests/test_demo1a_profile_consumption_gate.py:317); `test_an_unresolvable_trusted_head_raises_the_precondition_error` (tests/test_demo1a_profile_consumption_gate.py:587) |
| T-21-96 | 21-11 | Elevation of Privilege | mitigate | closed | `test_demo1a_git_reader` (tests/test_demo1a_git_reader.py); `test_the_allowlist_is_exactly_the_four_declared_verbs` (tests/test_demo1a_git_reader.py:142) |
| T-21-97 | 21-11 | Tampering | mitigate | closed | `test_demo1a_checkpoint_ancestry` (tests/test_demo1a_checkpoint_ancestry.py); `test_demo1a_golden_package_sweep_coverage` (tests/test_demo1a_golden_package_sweep_coverage.py); `test_demo1a_readonly_proof` (tests/test_demo1a_readonly_proof.py); +1 more |
| T-21-98 | 21-11 | Spoofing | accept | closed (accepted) | accept, severity medium; rationale present in 21-11-PLAN.md; not high/critical, no developer ruling required |
| T-21-99 | 21-11 | Tampering | mitigate | closed | named command/automated criterion in plan task (Enforcing checks in each task's acceptance criteria: `git show --name-status --format= HEAD` lists exactly tha...) |
