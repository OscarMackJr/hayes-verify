---
phase: 25-deterministic-collectors-evaluators
audited: 2026-09-27
auditor: gsd-security-auditor (retroactive, v4.0 close ruling C4)
audit_head: 49f354f2a8
threats_total: 52
threats_closed: 52
threats_open: 0
mitigate_rows: 50
accept_rows: 2
transfer_rows: 0
blockers: 0
warnings: 2
unregistered_flags: 0
asvs_level: not declared for this phase
status: secured
row_status:
  T-25-01: closed
  T-25-02: closed
  T-25-03: closed
  T-25-04: closed
  T-25-05: closed
  T-25-06: closed
  T-25-07: closed
  T-25-08: closed
  T-25-09: closed
  T-25-10: closed
  T-25-11: closed
  T-25-12: closed
  T-25-13: closed
  T-25-14: closed
  T-25-15: closed
  T-25-16: closed
  T-25-17: closed
  T-25-18: closed
  T-25-19: closed
  T-25-20: closed
  T-25-21: closed
  T-25-21A: closed
  T-25-22: closed
  T-25-23: closed
  T-25-24: closed
  T-25-25: closed
  T-25-26: closed
  T-25-27: closed
  T-25-28: closed
  T-25-29: closed
  T-25-30: closed
  T-25-31: closed
  T-25-32: closed
  T-25-33: closed
  T-25-34: closed (accepted)
  T-25-35: closed
  T-25-36: closed
  T-25-37: closed
  T-25-38: closed
  T-25-39: closed
  T-25-40: closed
  T-25-41: closed
  T-25-42: closed
  T-25-43: closed
  T-25-44: closed
  T-25-45: closed
  T-25-46: closed
  T-25-47: closed
  T-25-48: closed
  T-25-49: closed
  T-25-50: closed
  T-25-51: closed (accepted)
---
# Phase 25 -- Retroactive Security Audit

Retroactive audit run under the developer's v4.0 close ruling C4 (`.planning/v4.0-CLOSE-RULINGS.md`, "Close process gaps first (Recommended)"), closing the gap recorded in `.planning/v4.0-MILESTONE-AUDIT.md` (no SECURITY.md for phase 25). No implementation file was modified.

## Method

Every table row of the LAST `<threat_model>` block of 25-01, 25-02 and 25-03 PLAN.md was parsed by script (52 rows, 52 unique IDs; row count asserted per plan: 16/19/17). For each `mitigate` row every `test_*` name in the row was resolved against `git grep '^\s*def test_' HEAD -- tests` (function names) and `git ls-tree HEAD tests` (module stems). All resolved checks were then executed in one targeted pytest process with `./.venv/Scripts/python.exe -m pytest -q -p no:cacheprovider <60 node ids/modules>`: **71 passed, exit 0 (60.01s)**. The named tests are refusal/assertion tests that plant the offending input and assert the refusal, so each can fail on its threat; no per-row mutation negative control was run beyond the tests' own planted controls (disclosed limitation). Three `mitigate` rows (T-25-15, T-25-32, T-25-45) name a command with its assertion instead of a test (`git -C ../ems rev-parse HEAD` prints the pin `62a8955dc2...`, `git -C ../ems status --porcelain | wc -l` reads 116); this satisfies CLAUDE.md's named-command clause. The repository's PreToolUse guard denies `../ems` commands to this agent, so they were not re-run; the executors' recorded results are in 25-01-SUMMARY.md:236, 25-02-SUMMARY.md:293 and 25-03-SUMMARY.md:117/298. `accept` rows were checked for rationale and severity.

## Results

52/52 closed, 0 open. 50 `mitigate` rows closed on a named check that exists at HEAD and passed; 2 `accept` rows (T-25-34, T-25-51) carry a rationale, declare no severity column, are Repudiation-class reader-interpretation risks and are not high/critical, so no developer ruling was required. SUMMARY `## Threat Flags` for all three plans read None.

## Warnings (non-blocking)

- **W-25-1** T-25-15/T-25-32/T-25-45 are per-execution invariants on the sibling `../ems` checkout; they are enforced by named commands, not by a test in the tree, and could not be re-run by this auditor (guard hook). Closed on the named command plus the recorded SUMMARY results, not on a fresh run.
- **W-25-2** The two `accept` rows have no severity column; they were classified not-high by reading the rationale, not by a declared rating.

## Open threats

- none

## Unregistered flags

none (all three SUMMARY `## Threat Flags` sections read None).

## Threat verification register

| Threat ID | Plan | Category | Disposition | Status | Evidence |
|---|---|---|---|---|---|
| T-25-01 | 25-01 | Elevation of Privilege | mitigate | closed | `test_the_collector_direct_first_party_imports_are_the_declared_seam` (tests/test_demo1a_control_collectors.py:146); `test_the_collector_import_closure_is_allowlisted` (tests/test_demo1a_control_collectors.py:153); `test_the_import_set_check_fires_on_a_planted_stray_import` (tests/test_demo1a_control_collectors.py:164) |
| T-25-02 | 25-01 | Tampering | mitigate | closed | `test_the_collector_does_not_import_its_providers` (tests/test_demo1a_control_collectors.py:186) |
| T-25-03 | 25-01 | Tampering | mitigate | closed | `test_aa4_launcher_purity` (tests/test_aa4_launcher_purity.py); `test_the_purity_analyser_is_the_launcher_gates_analyser` (tests/test_demo1a_control_collectors.py:193) |
| T-25-04 | 25-01 | Tampering | mitigate | closed | `test_every_bound_collector_id_has_exactly_one_collector_function` (tests/test_demo1a_control_collectors.py:230); `test_the_binding_table_equals_the_approved_profile` (tests/test_demo1a_control_collectors.py:216) |
| T-25-05 | 25-01 | Denial of Service | mitigate | closed | `test_an_unknown_control_id_is_a_governed_stop_not_a_key_error` (tests/test_demo1a_control_collectors.py:243) |
| T-25-06 | 25-01 | Tampering | mitigate | closed | `test_the_collectors_call_the_acquisition_seam_once_per_run` (tests/test_demo1a_control_collectors.py:252) |
| T-25-07 | 25-01 | Denial of Service | mitigate | closed | `test_the_collectors_never_raise_when_a_seam_raises` (tests/test_demo1a_control_collectors.py:318) |
| T-25-08 | 25-01 | Repudiation | mitigate | closed | `test_every_profiled_control_receives_its_class_records` (tests/test_demo1a_control_collectors.py:284); `test_the_collector_module_docstring_names_its_enforcing_checks` (tests/test_demo1a_control_collectors.py:357) |
| T-25-09 | 25-01 | Tampering | mitigate | closed | `test_demo1a_profile_boundaries` (tests/test_demo1a_profile_boundaries.py); `test_every_outcome_assigning_module_routes_absent_authority_through_the_fallback` (tests/test_demo1a_profile_boundaries.py:662); `test_no_demo1a_module_consumes_a_profile_except_through_the_phase_23_gate` (tests/test_demo1a_profile_boundaries.py:996); +1 more |
| T-25-10 | 25-01 | Spoofing | mitigate | closed | `test_demo1a_reconciliation` (tests/test_demo1a_reconciliation.py); `test_no_demo1a_module_carries_a_phase_fifteen_signature_token` (tests/test_demo1a_reconciliation.py:978); `test_no_phase_twenty_five_collector_file_carries_a_phase_fifteen_signature_token` (tests/test_demo1a_control_collectors.py:375); +1 more |
| T-25-11 | 25-01 | Repudiation | mitigate | closed | `test_demo1a_phase_governance` (tests/test_demo1a_phase_governance.py); `test_every_shipped_demo1a_module_is_reached_by_the_scanner` (tests/test_demo1a_phase_governance.py:199) |
| T-25-12 | 25-01 | Repudiation | mitigate | closed | `test_the_collector_module_docstring_names_its_enforcing_checks` (tests/test_demo1a_control_collectors.py:357) |
| T-25-13 | 25-01 | Tampering | mitigate | closed | `test_demo1a_phase_governance` (tests/test_demo1a_phase_governance.py); `test_no_phase_twenty_document_or_test_invokes_a_bare_python` (tests/test_demo1a_phase_governance.py:153) |
| T-25-14 | 25-01 | Information Disclosure | mitigate | closed | `test_aa4_suite_credential_sweep` (tests/test_aa4_suite_credential_sweep.py); `test_no_real_credential_or_key_material_in_the_repository` (tests/test_aa4_suite_credential_sweep.py:351) |
| T-25-15 | 25-01 | Tampering | mitigate | closed | named command/automated criterion in plan task (Task 3's acceptance commands: `git -C ../ems rev-parse HEAD` prints the pin, and `git -C ../ems status --porce...) -- not re-run (guard denies ../ems); recorded 25-01-SUMMARY.md:236 |
| T-25-16 | 25-01 | Tampering | mitigate | closed | `test_lint_line_length_regression` (tests/test_lint_line_length_regression.py); `test_no_tracked_python_file_carries_an_over_length_line` (tests/test_lint_line_length_regression.py:555) |
| T-25-17 | 25-02 | Repudiation | mitigate | closed | `test_every_evidence_quality_check_is_load_bearing` (tests/test_demo1a_control_evaluators.py:513) |
| T-25-18 | 25-02 | Tampering | mitigate | closed | `test_the_insufficient_minimum_is_pinned_and_bounded` (tests/test_demo1a_control_evaluators.py:492) |
| T-25-19 | 25-02 | Tampering | mitigate | closed | `test_conflicting_outranks_insufficient` (tests/test_demo1a_control_evaluators.py:471); `test_the_evidence_quality_codes_are_declared_in_ruled_precedence` (tests/test_demo1a_control_evaluators.py:479); `test_unsupported_outranks_missing` (tests/test_demo1a_control_evaluators.py:464) |
| T-25-20 | 25-02 | Denial of Service | mitigate | closed | `test_no_governed_outcome_raises_uncaught` (tests/test_demo1a_control_evaluators.py:581) |
| T-25-21 | 25-02 | Elevation of Privilege | mitigate | closed | `test_the_evaluator_import_closure_is_the_measured_set` (tests/test_demo1a_control_evaluators.py:119); `test_the_evaluator_import_set_check_fires_on_a_planted_stray_import` (tests/test_demo1a_control_evaluators.py:129); `test_the_evaluators_do_not_import_the_contracts_module` (tests/test_demo1a_control_evaluators.py:159) |
| T-25-21A | 25-02 | Tampering | mitigate | closed | `test_every_outcome_and_status_literal_is_a_member_of_the_contracts_vocabulary` (tests/test_demo1a_control_evaluators.py:180) |
| T-25-22 | 25-02 | Tampering | mitigate | closed | `test_the_evaluators_do_not_import_the_collectors_or_any_provider` (tests/test_demo1a_control_evaluators.py:150) |
| T-25-23 | 25-02 | Repudiation | mitigate | closed | `test_every_evidence_result_validates_against_the_frozen_control_result_schema` (tests/test_demo1a_control_evaluators.py:338) |
| T-25-24 | 25-02 | Repudiation | mitigate | closed | `test_the_summary_is_built_only_from_the_results_own_fields` (tests/test_demo1a_control_evaluators.py:984) |
| T-25-25 | 25-02 | Tampering | mitigate | closed | `test_demo1a_profile_boundaries` (tests/test_demo1a_profile_boundaries.py); `test_the_routing_allowlist_is_the_measured_set` (tests/test_demo1a_profile_boundaries.py:685); `test_the_stop_outcome_agrees_with_every_profiled_controls_declared_fallback` (tests/test_demo1a_control_evaluators.py:201) |
| T-25-26 | 25-02 | Repudiation | mitigate | closed | `test_every_declared_capability_control_names_a_gate_that_exists` (tests/test_demo1a_applicability_resolution.py:1290); `test_the_evaluator_module_docstring_names_its_enforcing_checks` (tests/test_demo1a_control_evaluators.py:1004) |
| T-25-27 | 25-02 | Repudiation | mitigate | closed | `test_demo1a_phase_governance` (tests/test_demo1a_phase_governance.py); `test_every_shipped_demo1a_module_is_reached_by_the_scanner` (tests/test_demo1a_phase_governance.py:199) |
| T-25-28 | 25-02 | Spoofing | mitigate | closed | `test_demo1a_reconciliation` (tests/test_demo1a_reconciliation.py); `test_no_demo1a_module_carries_a_phase_fifteen_signature_token` (tests/test_demo1a_reconciliation.py:978); `test_no_phase_twenty_five_evaluator_file_carries_a_phase_fifteen_signature_token` (tests/test_demo1a_control_evaluators.py:1020); +1 more |
| T-25-29 | 25-02 | Tampering | mitigate | closed | `test_no_governed_outcome_raises_uncaught` (tests/test_demo1a_control_evaluators.py:581) |
| T-25-30 | 25-02 | Tampering | mitigate | closed | `test_demo1a_phase_governance` (tests/test_demo1a_phase_governance.py); `test_no_phase_twenty_document_or_test_invokes_a_bare_python` (tests/test_demo1a_phase_governance.py:153) |
| T-25-31 | 25-02 | Information Disclosure | mitigate | closed | `test_aa4_suite_credential_sweep` (tests/test_aa4_suite_credential_sweep.py); `test_no_real_credential_or_key_material_in_the_repository` (tests/test_aa4_suite_credential_sweep.py:351) |
| T-25-32 | 25-02 | Tampering | mitigate | closed | named command/automated criterion in plan task (Task 3's acceptance commands: `git -C ../ems rev-parse HEAD` prints the pin and `git -C ../ems status --porcel...) -- not re-run (guard denies ../ems); recorded 25-02-SUMMARY.md:293 |
| T-25-33 | 25-02 | Tampering | mitigate | closed | `test_lint_line_length_regression` (tests/test_lint_line_length_regression.py); `test_no_tracked_python_file_carries_an_over_length_line` (tests/test_lint_line_length_regression.py:555) |
| T-25-34 | 25-02 | Repudiation | accept | closed (accepted) | accept, severity undeclared; rationale present in 25-02-PLAN.md; not high/critical, no developer ruling required |
| T-25-35 | 25-03 | Repudiation | mitigate | closed | `test_an_unresolved_applicability_stops_before_the_evaluator` (tests/test_demo1a_control_evaluators.py:679) |
| T-25-36 | 25-03 | Repudiation | mitigate | closed | `test_a_resolved_applicable_control_invokes_its_evaluator_exactly_once` (tests/test_demo1a_control_evaluators.py:703); `test_the_invocation_counter_is_not_vacuous` (tests/test_demo1a_control_results_end_to_end.py:131) |
| T-25-37 | 25-03 | Tampering | mitigate | closed | `test_applicability_rule_citations_are_carried_only_for_applicability_stops` (tests/test_demo1a_control_evaluators.py:715) |
| T-25-38 | 25-03 | Denial of Service | mitigate | closed | `test_a_malformed_applicability_record_is_a_governed_stop` (tests/test_demo1a_control_evaluators.py:732); `test_no_governed_outcome_raises_uncaught` (tests/test_demo1a_control_evaluators.py:581) |
| T-25-39 | 25-03 | Tampering | mitigate | closed | `test_the_applicability_tokens_match_the_resolvers_own_constants` (tests/test_demo1a_control_evaluators.py:814) |
| T-25-40 | 25-03 | Tampering | mitigate | closed | `test_the_determinism_check_fires_on_an_unsorted_emission` (tests/test_demo1a_control_evaluators.py:895); `test_two_runs_over_unchanged_fixtures_are_byte_identical` (tests/test_demo1a_control_evaluators.py:877) |
| T-25-41 | 25-03 | Repudiation | mitigate | closed | `test_every_whole_run_result_and_condition_validates_against_the_frozen_schema` (tests/test_demo1a_control_evaluators.py:920) |
| T-25-42 | 25-03 | Spoofing | mitigate | closed | `test_every_outcome_and_status_literal_is_a_member_of_the_contracts_vocabulary` (tests/test_demo1a_control_evaluators.py:180); `test_the_demo1a_run_stops_every_control_at_applicability` (tests/test_demo1a_control_results_end_to_end.py:95); `test_the_run_status_is_derived_from_resolved_outcomes` (tests/test_demo1a_control_evaluators.py:781) |
| T-25-43 | 25-03 | Repudiation | mitigate | closed | `test_every_applicability_stop_agrees_with_the_profiled_fallback` (tests/test_demo1a_control_results_end_to_end.py:163); `test_the_demo1a_run_stops_every_control_at_applicability` (tests/test_demo1a_control_results_end_to_end.py:95) |
| T-25-44 | 25-03 | Repudiation | mitigate | closed | `test_sibling_controls_of_one_class_cite_identical_evidence` (tests/test_demo1a_control_results_end_to_end.py:148) |
| T-25-45 | 25-03 | Tampering | mitigate | closed | named command/automated criterion in plan task (Tasks 1 and 3 assert `git -C ../ems rev-parse HEAD` prints `62a8955dc28d9458cd1167fad314926e057c31fc` and `git...) -- not re-run (guard denies ../ems); recorded 25-03-SUMMARY.md:117,298 |
| T-25-46 | 25-03 | Elevation of Privilege | mitigate | closed | `test_the_applicability_tokens_match_the_resolvers_own_constants` (tests/test_demo1a_control_evaluators.py:814) |
| T-25-47 | 25-03 | Spoofing | mitigate | closed | `test_demo1a_reconciliation` (tests/test_demo1a_reconciliation.py); `test_no_demo1a_module_carries_a_phase_fifteen_signature_token` (tests/test_demo1a_reconciliation.py:978); `test_the_demo1a_modules_do_not_perturb_phase_fifteen_component_discovery` (tests/test_demo1a_reconciliation.py:987) |
| T-25-48 | 25-03 | Tampering | mitigate | closed | `test_demo1a_phase_governance` (tests/test_demo1a_phase_governance.py); `test_no_phase_twenty_document_or_test_invokes_a_bare_python` (tests/test_demo1a_phase_governance.py:153) |
| T-25-49 | 25-03 | Information Disclosure | mitigate | closed | `test_aa4_suite_credential_sweep` (tests/test_aa4_suite_credential_sweep.py); `test_no_real_credential_or_key_material_in_the_repository` (tests/test_aa4_suite_credential_sweep.py:351) |
| T-25-50 | 25-03 | Tampering | mitigate | closed | `test_lint_line_length_regression` (tests/test_lint_line_length_regression.py); `test_no_tracked_python_file_carries_an_over_length_line` (tests/test_lint_line_length_regression.py:555) |
| T-25-51 | 25-03 | Repudiation | accept | closed (accepted) | accept, severity undeclared; rationale present in 25-03-PLAN.md; not high/critical, no developer ruling required |
