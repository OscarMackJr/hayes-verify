# Suite durations record (Phase 33)

**A record, not a test input.** This is the per-file timing source the shard assignment in
`tests/suite_shards.json` came from (D33-10). No test reads this file.

## Source run

- Commit A (the baseline ran here): `b026b118d290f7a23d4cd0fbb0b33ca1e7c20f43`
- Command (from `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md`; outputs outside the repository):
  `./.venv/Scripts/python.exe -m pytest -q -rA --no-fold-skipped --durations=0 --junitxml=<SP>/baseline.xml -p tests.aa4_suite_netblock > <SP>/baseline.txt 2>&1`
- Result: `9 failed, 4985 passed, 1 skipped in 6982.55s (1:56:22)`
- Baseline wall seconds: 6982.55
- Per-file seconds: the sum of junit `testcase` times per file (`scripts/suite_shard_tools.py assign --junit`).
- Assignment: longest-first to the least-loaded shard, ties by path (D33-07); committed at B `a810ee0753f9d7866508d5c6963d7e703c75029c`.

## Predicted loads (as printed by `assign`)

| Shard | Files | Predicted seconds |
|-------|-------|-------------------|
| shard-1 | 59 | 2320.40 |
| shard-2 | 60 | 2320.39 |
| shard-3 | 60 | 2320.40 |

Summing the two-decimal per-file figures below gives 2320.40 / 2320.40 / 2320.42 (rounding). Largest single file: 1226.43 s. Measured shard wall seconds are in `SUITE-SHARD-RUN-RECORD.md` and the manifest.

## Per-file seconds, descending (all 179 files)

| # | Seconds | Shard | File |
|---|---------|-------|------|
| 1 | 1226.43 | shard-1 | `tests/test_demo0_summary_mutation_kills.py` |
| 2 | 782.84 | shard-2 | `tests/test_demo0_summary.py` |
| 3 | 493.30 | shard-3 | `tests/test_demo0_terminal_determinism.py` |
| 4 | 488.51 | shard-3 | `tests/test_demo0_terminal_refusals.py` |
| 5 | 363.23 | shard-2 | `tests/test_demo1a_profile_ancestry.py` |
| 6 | 353.98 | shard-3 | `tests/test_demo1b_live_assessment_run.py` |
| 7 | 288.88 | shard-2 | `tests/test_demo1a_reconciliation_mutation_kills.py` |
| 8 | 259.53 | shard-1 | `tests/test_demo1b_run.py` |
| 9 | 258.13 | shard-3 | `tests/test_demo1a_checkpoint_ancestry.py` |
| 10 | 237.74 | shard-2 | `tests/test_demo1a_run_entrypoint.py` |
| 11 | 227.54 | shard-1 | `tests/test_demo1a_applicability_resolution.py` |
| 12 | 207.90 | shard-3 | `tests/test_demo1a_phase28_governance.py` |
| 13 | 202.18 | shard-2 | `tests/test_demo1a_reconciliation.py` |
| 14 | 138.33 | shard-1 | `tests/test_demo1a_evidence_acquisition.py` |
| 15 | 138.31 | shard-3 | `tests/test_demo1a_w1_diagnosis.py` |
| 16 | 98.98 | shard-1 | `tests/test_demo0_control_support_matrix.py` |
| 17 | 81.86 | shard-2 | `tests/test_demo1b_live_package_replay.py` |
| 18 | 65.01 | shard-3 | `tests/test_demo0_control_support_matrix_mutation_kills.py` |
| 19 | 64.49 | shard-1 | `tests/test_demo1a_profile_approval_gate.py` |
| 20 | 55.83 | shard-2 | `tests/test_demo0_runtime_gap_matrix.py` |
| 21 | 55.54 | shard-3 | `tests/test_demo1a_reconciliation_markdown.py` |
| 22 | 50.91 | shard-2 | `tests/test_demo1a_adoption_manifest.py` |
| 23 | 40.89 | shard-1 | `tests/test_demo0_execution_path_reconciliation.py` |
| 24 | 40.42 | shard-1 | `tests/test_demo0_authority_record.py` |
| 25 | 39.68 | shard-3 | `tests/test_stream_portfolio_reader.py` |
| 26 | 35.94 | shard-2 | `tests/test_demo1a_demo0_byte_unchanged.py` |
| 27 | 34.25 | shard-1 | `tests/test_stream_adapter_cpp3.py` |
| 28 | 31.56 | shard-2 | `tests/test_demo0_execution_path_reconciliation_mutation_kills.py` |
| 29 | 30.98 | shard-3 | `tests/test_demo0_component_reuse_matrix.py` |
| 30 | 30.16 | shard-1 | `tests/test_demo1a_capability_figures.py` |
| 31 | 28.80 | shard-2 | `tests/test_demo1a_profile_conditions.py` |
| 32 | 27.50 | shard-3 | `tests/test_demo1a_phase27_governance.py` |
| 33 | 27.35 | shard-3 | `tests/test_demo0_runtime_gap_matrix_mutation_kills.py` |
| 34 | 24.28 | shard-2 | `tests/test_demo1a_golden_package_sweep_coverage.py` |
| 35 | 22.73 | shard-1 | `tests/test_demo1a_profile_records.py` |
| 36 | 21.96 | shard-1 | `tests/test_demo1a_readonly_proof.py` |
| 37 | 21.44 | shard-2 | `tests/test_demo1b_consumption_record.py` |
| 38 | 20.82 | shard-3 | `tests/test_stream_adapter_ruby.py` |
| 39 | 19.98 | shard-2 | `tests/test_demo1a_target_resolution.py` |
| 40 | 19.85 | shard-1 | `tests/test_demo0_control_support_matrix_schema.py` |
| 41 | 19.06 | shard-3 | `tests/test_stream_mutation_proof.py` |
| 42 | 18.23 | shard-2 | `tests/test_stream_adapter_aa4.py` |
| 43 | 17.93 | shard-1 | `tests/test_demo1a_certification_gate_record.py` |
| 44 | 16.05 | shard-3 | `tests/test_demo1a_certification_replay.py` |
| 45 | 15.90 | shard-3 | `tests/test_demo1a_control_results_end_to_end.py` |
| 46 | 13.64 | shard-1 | `tests/test_demo1a_control_collectors.py` |
| 47 | 12.23 | shard-2 | `tests/test_demo1b_evidence_acquisition.py` |
| 48 | 11.59 | shard-2 | `tests/test_portfolio_purity.py` |
| 49 | 10.67 | shard-1 | `tests/test_demo0_population_gate_mutation_kills.py` |
| 50 | 10.10 | shard-3 | `tests/test_stream_identity_authority.py` |
| 51 | 9.74 | shard-2 | `tests/test_demo1a_repository_evidence_provider.py` |
| 52 | 9.51 | shard-1 | `tests/test_demo1b_acceptance_gate_record.py` |
| 53 | 8.32 | shard-3 | `tests/test_stream_git_object_provider.py` |
| 54 | 7.52 | shard-3 | `tests/test_demo1a_profile_consumption_gate.py` |
| 55 | 6.12 | shard-2 | `tests/test_portfolio_phase_governance.py` |
| 56 | 5.51 | shard-1 | `tests/test_aa4_suite_analyser.py` |
| 57 | 4.99 | shard-1 | `tests/test_demo1a_certification.py` |
| 58 | 4.83 | shard-2 | `tests/test_lint_line_length_regression.py` |
| 59 | 4.78 | shard-3 | `tests/test_portfolio_coverage_matrix.py` |
| 60 | 4.62 | shard-1 | `tests/test_demo0_git_reader.py` |
| 61 | 4.44 | shard-2 | `tests/test_portfolio_certification_gate.py` |
| 62 | 4.33 | shard-3 | `tests/test_stream_anchor_reachability_guard.py` |
| 63 | 3.95 | shard-1 | `tests/test_demo1a_reconciliation_schema.py` |
| 64 | 3.67 | shard-2 | `tests/test_aa4_git_object_provider.py` |
| 65 | 3.59 | shard-3 | `tests/test_demo1b_acceptance_packet.py` |
| 66 | 3.25 | shard-2 | `tests/test_governance_gate_mutation_kills.py` |
| 67 | 3.20 | shard-1 | `tests/test_demo1a_git_reader.py` |
| 68 | 3.14 | shard-3 | `tests/test_stream_phase_governance.py` |
| 69 | 2.76 | shard-1 | `tests/test_demo1a_phase26_governance.py` |
| 70 | 2.56 | shard-3 | `tests/test_demo0_report.py` |
| 71 | 2.56 | shard-2 | `tests/test_demo1a_profile_boundaries.py` |
| 72 | 2.53 | shard-2 | `tests/test_aa4_suite_structural_map.py` |
| 73 | 2.41 | shard-1 | `tests/test_aa4_run_record_sink.py` |
| 74 | 2.16 | shard-3 | `tests/test_demo1a_control_evaluators.py` |
| 75 | 2.13 | shard-3 | `tests/test_demo1a_phase24_governance.py` |
| 76 | 2.11 | shard-2 | `tests/test_demo1a_phase23_governance.py` |
| 77 | 2.05 | shard-1 | `tests/test_aa4_fixture_evidence_provider.py` |
| 78 | 1.91 | shard-3 | `tests/test_demo1b_live_target_contract_schema.py` |
| 79 | 1.87 | shard-1 | `tests/test_demo1a_assessment_package_schema.py` |
| 80 | 1.74 | shard-2 | `tests/test_demo1a_phase_governance.py` |
| 81 | 1.68 | shard-2 | `tests/test_governance_coverage_phase_seven_security.py` |
| 82 | 1.66 | shard-3 | `tests/test_demo1b_phase30_governance.py` |
| 83 | 1.63 | shard-1 | `tests/test_aa4_suite_coverage.py` |
| 84 | 1.59 | shard-3 | `tests/test_demo0_component_discovery.py` |
| 85 | 1.47 | shard-2 | `tests/test_demo0_component_reuse_matrix_mutation_kills.py` |
| 86 | 1.39 | shard-1 | `tests/test_demo0_source_classifier.py` |
| 87 | 1.33 | shard-1 | `tests/test_portfolio_certification_record.py` |
| 88 | 1.31 | shard-2 | `tests/test_demo1a_assessment_package_writer.py` |
| 89 | 1.29 | shard-3 | `tests/test_aa4_suite_credential_sweep.py` |
| 90 | 1.20 | shard-2 | `tests/test_demo1a_applicability_working_tree.py` |
| 91 | 1.16 | shard-1 | `tests/test_aa4_run_orchestration_purity.py` |
| 92 | 1.00 | shard-3 | `tests/test_demo0_review_dispositions.py` |
| 93 | 0.94 | shard-3 | `tests/test_demo0_external_target_criteria.py` |
| 94 | 0.92 | shard-1 | `tests/test_demo0_population_gate.py` |
| 95 | 0.90 | shard-2 | `tests/test_demo1a_profile_checkpoint_record.py` |
| 96 | 0.82 | shard-3 | `tests/test_demo1a_phase22_governance.py` |
| 97 | 0.82 | shard-2 | `tests/test_demo1b_github_transport.py` |
| 98 | 0.78 | shard-1 | `tests/test_demo1b_review_gate_record.py` |
| 99 | 0.75 | shard-3 | `tests/test_suite_shard_partition.py` |
| 100 | 0.74 | shard-1 | `tests/test_demo1a_phase21_governance.py` |
| 101 | 0.72 | shard-2 | `tests/test_d8_closure_records.py` |
| 102 | 0.71 | shard-3 | `tests/test_demo1a_result_rules.py` |
| 103 | 0.68 | shard-1 | `tests/test_demo1b_live_assessment_package_schema.py` |
| 104 | 0.62 | shard-2 | `tests/test_governance_coverage_certification_recommendation.py` |
| 105 | 0.56 | shard-2 | `tests/test_demo0_execution_path_reconciliation_schema.py` |
| 106 | 0.50 | shard-1 | `tests/test_d8_closure_interpreter_binding.py` |
| 107 | 0.48 | shard-3 | `tests/test_demo1b_retained_response_replay_provider.py` |
| 108 | 0.40 | shard-3 | `tests/test_demo1a_platform_evidence_provider.py` |
| 109 | 0.40 | shard-1 | `tests/test_governance_coverage_phase_fourteen_checkpoint.py` |
| 110 | 0.39 | shard-2 | `tests/test_demo1a_checkpoint_record.py` |
| 111 | 0.35 | shard-1 | `tests/test_portfolio_enforced_claim_gate.py` |
| 112 | 0.33 | shard-3 | `tests/test_demo0_phase_governance.py` |
| 113 | 0.32 | shard-2 | `tests/test_demo1a_target_allowlist_pins.py` |
| 114 | 0.28 | shard-2 | `tests/test_aa4_suite_lint.py` |
| 115 | 0.27 | shard-3 | `tests/test_aa4_run_orchestration.py` |
| 116 | 0.26 | shard-1 | `tests/test_aa4_live_runtime.py` |
| 117 | 0.25 | shard-2 | `tests/test_demo1a_supported_control_profile_schema.py` |
| 118 | 0.24 | shard-3 | `tests/test_aa4_real_evidence_purity.py` |
| 119 | 0.23 | shard-1 | `tests/test_aa4_suite_offline.py` |
| 120 | 0.21 | shard-3 | `tests/test_demo0_suite_baseline_survival.py` |
| 121 | 0.21 | shard-1 | `tests/test_demo1b_retained_response_writer.py` |
| 122 | 0.20 | shard-2 | `tests/test_demo0_runtime_gap_matrix_schema.py` |
| 123 | 0.20 | shard-2 | `tests/test_demo1a_target_contract_schema.py` |
| 124 | 0.19 | shard-1 | `tests/test_aa4_suite_governed_stops.py` |
| 125 | 0.17 | shard-3 | `tests/test_pilot_evaluators.py` |
| 126 | 0.16 | shard-1 | `tests/test_demo0_authority_record_schema.py` |
| 127 | 0.16 | shard-2 | `tests/test_demo0_component_reuse_matrix_schema.py` |
| 128 | 0.16 | shard-3 | `tests/test_portfolio_envelope_boundary_agreement.py` |
| 129 | 0.13 | shard-3 | `tests/test_demo0_summary_schema.py` |
| 130 | 0.12 | shard-1 | `tests/test_demo1b_contracts_hardening.py` |
| 131 | 0.11 | shard-2 | `tests/test_release_integrity_family.py` |
| 132 | 0.10 | shard-2 | `tests/test_aa4_live_runtime_purity.py` |
| 133 | 0.10 | shard-3 | `tests/test_aa4_real_evidence.py` |
| 134 | 0.10 | shard-2 | `tests/test_aa4_sealed_run_record_schema.py` |
| 135 | 0.10 | shard-3 | `tests/test_aa4_suite_checkpoint_record.py` |
| 136 | 0.10 | shard-1 | `tests/test_governance_coverage_phase_fourteen_debt_closure.py` |
| 137 | 0.09 | shard-1 | `tests/test_demo1b_live_target_resolution.py` |
| 138 | 0.09 | shard-1 | `tests/test_test_quality_family.py` |
| 139 | 0.08 | shard-2 | `tests/test_d8_closure_structural_map.py` |
| 140 | 0.08 | shard-2 | `tests/test_dependency_supply_chain_family.py` |
| 141 | 0.08 | shard-3 | `tests/test_github_workflow_ci_ctrl030_ctrl039.py` |
| 142 | 0.08 | shard-3 | `tests/test_test_quality_ctrl026_ctrl032_ctrl060.py` |
| 143 | 0.07 | shard-3 | `tests/test_demo0_terminal_gate_no_ruling.py` |
| 144 | 0.07 | shard-1 | `tests/test_demo1b_go_no_go_gate_record.py` |
| 145 | 0.07 | shard-1 | `tests/test_stream_portfolio_envelope_schema.py` |
| 146 | 0.06 | shard-2 | `tests/test_d8_closure_checkpoint_d4_15.py` |
| 147 | 0.05 | shard-3 | `tests/test_aa4_evidence_contract.py` |
| 148 | 0.05 | shard-1 | `tests/test_aa4_github_app_launcher.py` |
| 149 | 0.05 | shard-2 | `tests/test_github_workflow_ci_family.py` |
| 150 | 0.05 | shard-2 | `tests/test_repository_filesystem_family.py` |
| 151 | 0.04 | shard-3 | `tests/test_aa4_launcher_purity.py` |
| 152 | 0.04 | shard-2 | `tests/test_demo1a_w1_gate_record.py` |
| 153 | 0.04 | shard-1 | `tests/test_github_branch_policy_family.py` |
| 154 | 0.04 | shard-1 | `tests/test_github_security_monitoring_family.py` |
| 155 | 0.04 | shard-2 | `tests/test_repository_filesystem_ctrl011_ctrl017.py` |
| 156 | 0.04 | shard-3 | `tests/test_stream_adapters_purity.py` |
| 157 | 0.03 | shard-3 | `tests/test_aa4_one_run_authorization_artifact.py` |
| 158 | 0.03 | shard-1 | `tests/test_aa4_run_orchestration_checkpoint_record.py` |
| 159 | 0.03 | shard-1 | `tests/test_demo0_external_target_criteria_schema.py` |
| 160 | 0.03 | shard-3 | `tests/test_demo1b_live_repository_evidence_provider.py` |
| 161 | 0.03 | shard-3 | `tests/test_evaluator_registry.py` |
| 162 | 0.03 | shard-2 | `tests/test_portfolio_coverage_matrix_schema.py` |
| 163 | 0.02 | shard-1 | `tests/test_aa4_governed_result_schema.py` |
| 164 | 0.02 | shard-2 | `tests/test_aa4_run_orchestration_fixtures.py` |
| 165 | 0.02 | shard-3 | `tests/test_d8_closure_checkpoint_d5_13.py` |
| 166 | 0.02 | shard-1 | `tests/test_demo1a_decision_record.py` |
| 167 | 0.02 | shard-2 | `tests/test_demo1b_live_platform_evidence_provider.py` |
| 168 | 0.01 | shard-2 | `tests/test_aa4_ctrl039_target_binding_schema.py` |
| 169 | 0.01 | shard-3 | `tests/test_aa4_real_evidence_checkpoint_record.py` |
| 170 | 0.01 | shard-2 | `tests/test_contracts.py` |
| 171 | 0.01 | shard-3 | `tests/test_default_branch_discovery.py` |
| 172 | 0.01 | shard-1 | `tests/test_demo1b_contracts.py` |
| 173 | 0.01 | shard-3 | `tests/test_documentation_governance_family.py` |
| 174 | 0.01 | shard-2 | `tests/test_evaluation.py` |
| 175 | 0.01 | shard-1 | `tests/test_pilot_semantics.py` |
| 176 | 0.01 | shard-3 | `tests/test_portfolio_certification_outcome_schema.py` |
| 177 | 0.01 | shard-1 | `tests/test_repository_filesystem_registry_promotion.py` |
| 178 | 0.00 | shard-1 | `tests/test_branch_rationale_consistency.py` |
| 179 | 0.00 | shard-2 | `tests/test_github_api_invocation.py` |
