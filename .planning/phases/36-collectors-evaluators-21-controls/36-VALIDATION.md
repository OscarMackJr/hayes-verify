---
phase: 36
slug: collectors-evaluators-21-controls
status: complete
nyquist_compliant: true
wave_0_complete: true
created: 2026-10-07
audited: 2026-10-08
audited_commit: 4a14da12d4
---

# Phase 36 - Validation Strategy

> Audited 2026-10-08 at 4a14da12d4. Test names below were verified by Grep against `tests/`. The audit
> READ test bodies and the four reviews; it ran no test. Pass state comes from `36-SUITE-RUN.md`.
> Every result is fixture-only (CLAUDE.md Scope: no live run). Nothing here is live evidence,
> compliance or certification.

## Test Infrastructure

| Property | Value |
|----------|-------|
| Framework | pytest 8.4.2 (venv), jsonschema 4.26.0 |
| Config | existing pytest config; `-p tests.aa4_suite_netblock` |
| Interpreter | `./.venv/Scripts/python.exe` only (T-1-28) |

## Sampling

- **Quick command (Phase 36 files):**
  `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo3_fixture_content.py tests/test_demo3_module_surface.py tests/test_demo3_comparison_kinds.py tests/test_demo3_synthetic_criteria_sweep.py tests/test_demo3_control_collectors.py tests/test_demo3_control_evaluators.py tests/test_demo3_degraded_inputs.py tests/test_demo3_chain_load_bearing.py tests/test_demo3_seam_isolation.py tests/test_demo3_evaluator_output.py tests/test_demo3_layer_hygiene.py tests/test_demo3_criteria_gate.py tests/test_demo3_pregate_refusals.py tests/test_demo3_criteria_ruling_record.py tests/test_demo3_ruled_criteria_regime.py tests/test_demo3_expected_counts_post_criteria.py tests/test_demo3_close_refusals.py`
  Background only (600 s watchdog). At 36-19 Task 6 these seventeen files read `976 passed`. Six are
  long (1-7 min each): fixture_content, control_evaluators, evaluator_output, criteria_gate,
  pregate_refusals, expected_counts_post_criteria.
- **Guard files after adding any module or test file:** `tests/test_demo1a_profile_boundaries.py`,
  `tests/test_demo3_w1_reach.py`, `tests/test_suite_shard_partition.py`,
  `tests/test_lint_line_length_regression.py`, `tests/test_demo2_layer_confinement.py`; plus
  `tests/test_demo0_*.py` after any new `src` module (Phase 15 token collision).
- **Full suite:** three serial shards per `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md`, one process
  at a time, background only, pass/fail from pytest's own summary line.
- **Measured (`36-SUITE-RUN.md`, tree cc36b0c17a, 2026-10-08):** shard 1 `5 failed, 1980 passed` 3639.91 s;
  shard 2 `2 failed, 2065 passed, 1 skipped` 4060.24 s; shard 3 `4 failed, 2539 passed` 4089.32 s.
  Total 11 failed, 6584 passed, 1 skipped. The 11 = the nine known failures (33-RESEARCH.md) plus two
  S13 timeouts (`test_demo0_terminal_determinism`, covered by the developer's 2026-10-05 ruling "Record and
  continue (Recommended)"). No Phase 36 test failed. Shards exceed the 3600 s re-sharding threshold;
  re-sharding is an open developer decision since Phase 34.

## Requirement and decision map

RED column: the ledger `36-RED-OBSERVATIONS.md` holds a RED/GREEN section per plan task (headings
`## 36-NN Task N`, plus R36-E2..E12 repairs); cited by plan, not re-run.

### EVAL-01 / SC1 (compare or recorded reason; no outcome from presence alone)

| Behaviour | Tests (file::function) | Status |
|---|---|---|
| Each of 21 controls compares or emits its recorded reason | control_evaluators::`test_each_control_compares_or_emits_its_recorded_reason`; ruled_criteria_regime::`test_each_control_follows_its_recorded_decision` | COVERED. Asserts per-control outcome/code against the table, under test criteria and under the ruled record. RED: 36-06, 36-10 Task 1 |
| Pure comparison kinds | comparison_kinds::`test_each_kind_returns_its_verdict_on_synthetic_criteria`, `test_every_kind_is_total_on_hostile_input`, `test_a_bool_is_never_an_integer`, `test_aggregation_over_an_empty_collection_never_matches`, `test_the_kinds_are_pure` | COVERED. RED: 36-03/04 |
| Collectors: 21-row binding table, extract read fact | module_surface::`test_the_binding_table_equals_the_approved_profile`, `test_the_binding_cardinality_guard_raises_on_a_short_and_a_long_table`; control_collectors::`test_each_collector_extracts_its_read_fact`, `test_content_is_selected_by_slot_id` | COVERED. RED: 36-04/05 |
| Presence alone never PASS (011,017,020,021,042,079) | control_evaluators::`test_no_presence_only_control_emits_pass`, `test_presence_alone_never_passes_without_an_admitting_ruling`; ruled_criteria_regime::`test_no_presence_only_control_emits_pass_under_the_ruled_record` | COVERED. RED: 36-06, 36-10 |
| Clean mismatch is FAIL with field/expected/observed (D36-09) | control_evaluators::`test_a_clean_field_mismatch_is_fail_with_its_field_expected_and_observed`; pregate_refusals::`test_a_fail_detail_always_validates_against_its_own_schema` | COVERED |
| Unruled / not-admitted criterion emits its reason | control_evaluators::`test_a_criterion_not_admitted_or_not_ruled_emits_its_reason`, `test_an_unruled_value_emits_its_distinct_reason`, `test_a_malformed_criteria_entry_is_refused_never_raised`, `test_criterion_availability_code_agrees_with_the_full_evaluation` | COVERED |
| Frozen result shape; unresolved condition on HRR/UNSUPPORTED | control_evaluators::`test_every_result_satisfies_the_frozen_control_result_shape`, `test_every_human_review_and_unsupported_result_carries_an_unresolved_condition`; evaluator_output::`test_every_evaluator_output_validates_against_the_fixture_variant`, `test_the_committed_schema_is_the_builders_output`, `test_every_object_level_rejects_an_undeclared_key`, `test_no_property_name_is_a_forbidden_word` | COVERED |
| Module surface: modules assign no outcome; digest-failed content never parsed | module_surface::`test_the_comparison_and_collector_modules_assign_no_outcome`, `test_the_three_modules_import_only_their_pre_registered_tops`, `test_digest_failed_content_is_never_parsed`, `test_every_emitted_outcome_is_a_chain_stop_or_the_verdict_mapping`, `test_no_phase_36_module_carries_a_bare_assert` | COVERED |
| Pre-gate refusal hardening (PG/PG2/PG3 and review warnings) | pregate_refusals (23 tests, e.g. `test_a_class_status_outside_the_contract_is_refused_for_every_control`, `test_control_013_never_drops_a_tag_ruleset`, `test_control_039_counts_only_published_shape_reviewers`, `test_control_014_reads_and_shows_only_the_ruled_sample`); close_refusals::`test_a_bundle_whose_problems_is_not_a_list_is_refused`, `test_a_ruling_line_is_reported_whatever_precedes_its_label` | COVERED. RED: 36-12..36-17, 36-19 Tasks 1-5 |
| Fixture content builder is well-formed and pre-registered | fixture_content::`test_every_constructed_acquisition_output_validates_against_the_phase_35_schema`, `test_each_construction_produces_its_pre_registered_phase_35_status`, `test_mismatch_content_is_well_formed_and_differs_only_in_the_read_fact` | COVERED. RED: 36-01/02 |

### EVAL-02 / SC2 (no degraded input yields a positive outcome; per-control disarm/restore)

| Behaviour | Tests | Status |
|---|---|---|
| 6 kinds x 21 controls, test-criteria regime | degraded_inputs::`test_degraded_input_never_yields_a_positive_outcome` | COVERED. Asserts no PASS and no HRR. RED: 36-07 Task 2 |
| Same matrix, ruled-record regime (D36-11) | ruled_criteria_regime::`test_degraded_input_never_yields_a_positive_outcome_under_the_ruled_record`, `test_the_ruled_regime_covers_the_full_matrix` | COVERED. RED: 36-10 Task 2 |
| Per-control disarm and restore (each check can fire) | degraded_inputs::`test_each_control_each_kind_is_load_bearing`; ruled_criteria_regime::`test_each_control_each_kind_is_load_bearing_under_the_ruled_record`; chain_load_bearing::`test_the_check_is_load_bearing`, `test_every_chain_position_has_exactly_one_load_bearing_leg`, `test_each_declared_condition_code_is_individually_reachable`, `test_a_disarm_is_a_rebinding_never_an_import_failure` | COVERED. The last test pins that an ImportError is not accepted as RED. |
| Clean leg reaches a positive outcome (non-vacuity) | degraded_inputs::`test_clean_input_can_reach_a_positive_outcome` | COVERED |
| Tampered = digest mismatch, every class; status mapping; matrix completeness | degraded_inputs::`test_a_digest_mismatch_is_tampered_for_every_class`, `test_every_phase_35_status_maps_to_one_degraded_code`, `test_the_matrix_is_complete` | COVERED |
| Hostile / out-of-contract inputs never raise or fabricate a finding | control_collectors::`test_collectors_never_raise_on_hostile_input`; control_evaluators::`test_evaluators_never_raise_on_hostile_input`; pregate_refusals::`test_hostile_acquisition_output_never_yields_a_finding` | COVERED |

### EVAL-03 / SC3 (test-only applicability seam unreachable from the live path)

| Behaviour | Tests | Status |
|---|---|---|
| Closure of every `src/hayes_verify/demo3_*` never reaches the seam; planted imports fire; not vacuous | seam_isolation::`test_no_demo3_module_closure_reaches_the_seam`, `test_the_seam_walk_fires_on_planted_imports`, `test_the_seam_walk_is_not_vacuous`, `test_the_sweep_uses_the_launcher_analyser` | COVERED. RED: 36-05/06 |
| D36-12 seam lives under tests/ only; no src name or marker | seam_isolation::`test_the_seam_lives_under_tests_only`, `test_no_src_file_spells_a_test_only_module_name`, `test_no_src_module_stamps_the_seam_marker` | COVERED |
| D36-13 seam values stamped; stamped result rejected where live required | seam_isolation::`test_every_seam_supplied_result_is_stamped`; evaluator_output::`test_a_seam_stamped_result_is_rejected_where_a_live_result_is_required`, `test_a_positive_outcome_requires_an_applicability_stamp`; fixture_content::`test_seam_records_are_stamped_test_only`, `test_the_ems_stamp_never_changes_a_resolver_value`; control_evaluators::`test_an_unstamped_or_unknown_stamped_record_is_refused` | COVERED |
| Real authority refuses all 21 first | control_evaluators::`test_real_ems_authority_refuses_every_control_at_applicability`; ruled_criteria_regime::`test_real_ems_authority_still_refuses_every_control_under_the_ruled_record` | COVERED |

### Phase decisions that carry behaviour

| Decision | Tests | Status |
|---|---|---|
| D36-01 ruling record, bound to R (268fca792c) | criteria_ruling_record::`test_criteria_record_binds_to_the_ruling_commit`, `test_the_criteria_record_is_judged_against_the_checkpoint_at_head`, `test_the_built_record_transcribes_the_checkpoint_verbatim`, `test_ruled_values_follow_the_label_map_and_never_map_free_text`, `test_the_criteria_builder_refuses_an_unperformed_checkpoint`, `test_notes_beside_an_offered_selection_are_refused`, `test_the_criteria_record_validates_against_its_closed_schema`, `test_the_criteria_schema_rejects_an_incoherent_item`; criteria_gate (16 tests: packet fidelity, pinned neutral questions, never auto-approvable, `test_checkpoint_state_is_not_performed_until_a_ruling_exists`); ruled_criteria_regime::`test_the_ruled_record_is_the_evaluators_criteria_input` | COVERED for binding, rebuild, label map, schema coherence. The ruling itself is a human record, not testable (see Manual-Only). RED: 36-08/09, R36-E11, 36-19 |
| D36-06 post-criteria pre-registration | expected_counts_post_criteria::`test_post_criteria_counts_bind_to_the_criteria_ruling_commit`, `test_the_committed_counts_equal_derive_over_the_transformed_rows`, `test_the_post_criteria_counts_agree_with_the_evaluators_under_the_ruled_record`, `test_the_phase_34_counts_are_byte_unchanged`, `test_each_count_and_complement_sum_to_21`, `test_the_counts_state_they_are_an_expectation_not_a_measurement`, `test_the_counts_schema_rejects_an_incoherent_record` | COVERED for the ruled record (16 and 0 of 21). Variant paths: see CR36-I2 |
| D36-07 synthetic-value confinement | synthetic_criteria_sweep::`test_no_synthetic_criterion_value_in_src`, `test_the_synthetic_sweep_fires_on_a_planted_file`, `test_the_sweep_covers_every_synthetic_value`; ruled_criteria_regime::`test_no_synthetic_criterion_value_in_the_ruled_record`, `test_the_record_sweep_fires_on_a_planted_copy`; layer_hygiene::`test_no_synthetic_criterion_value_under_docs_demo3`, `test_the_docs_sweep_fires_on_a_planted_file`; fixture_content::`test_every_synthetic_string_carries_the_sentinel_prefix` | COVERED, planted-control legs present |
| D36-08 presence-only never PASS | see EVAL-01 row 4 | COVERED |
| D36-09 clean mismatch is FAIL | see EVAL-01 row 5 | COVERED |
| D36-11 both regimes of the degraded matrix | degraded_inputs (test-criteria regime) and ruled_criteria_regime (ruled regime) rows above | COVERED |
| D36-12/13 seam under tests/, stamped | EVAL-03 rows | COVERED |
| D36-14 applicability first | control_evaluators::`test_applicability_precedes_evidence_quality_and_criterion`; chain_load_bearing::`test_every_chain_position_has_exactly_one_load_bearing_leg`; pregate_refusals::`test_an_applicability_record_is_bound_to_its_control`, `test_an_applicability_code_or_citation_is_validated_before_it_is_echoed` | COVERED. RED: 36-06, 36-12 |
| D36-16 collectors read Phase 35 output only, digest-verified | control_collectors::`test_the_injected_content_is_verified_against_the_phase_35_digest`, `test_unbound_content_is_reported`, `test_collectors_read_only_phase_35_schema_fields`, `test_the_class_status_passes_through_unchanged`, `test_one_class_absence_never_bleeds_into_another_controls_bundle`; pregate_refusals::`test_content_is_bound_to_the_slot_its_phase_35_record_names`; module_surface::`test_the_restated_phase_35_statuses_equal_the_acquisition_modules_own` | COVERED |
| Layer hygiene (no discovery token, no bare supported word, no Hayes-EMS value) | layer_hygiene::`test_no_discovery_token_in_phase_36_files`, `test_no_bare_supported_word_in_phase_36_files`, `test_no_phase_36_file_spells_a_hayes_ems_value`, `test_the_phase_36_sweeps_fire_on_planted_files` (extended to the 12 late files by CR36-W4 / 36-19 Task 5) | COVERED |
| Guard: purity, network, live-path sweeps | `tests/test_demo2_layer_confinement.py`, `tests/test_demo3_w1_reach.py`, `tests/test_suite_shard_partition.py` (existing, in the full suite) | COVERED |

### ROADMAP success criteria, summarised

| SC | Verdict |
|---|---|
| SC1 each control compares or emits recorded reason; a test fails on presence-only outcome | COVERED |
| SC2 degraded-input test, six kinds, per-control disarm/restore | COVERED |
| SC3 seam import-closure test with negative control | COVERED |

## Wave 0

Complete: all proposed modules exist as the seventeen files above, assigned in `tests/suite_shards.json`
(partition enforced by `test_suite_shard_partition`); `tests/`-only helpers exist; R36-P1/P2 rulings
recorded in `36-PLANNING-RULINGS.md`.

## Manual-Only Verifications

| Behaviour | Requirement | Why manual | Record |
|---|---|---|---|
| Per-control criteria and thresholds (D36-01) | EVAL-01 | Developer judgement; blocking `checkpoint:human-verify`, never auto-approvable | `36-CHECKPOINT-CRITERIA-GATE.md`, ruled by the developer and committed alone at R = 268fca792c965df699d1f0ba7608faec8b421757. Tests bind and transcribe it; none rules on it. |

## Gaps

**Requirement coverage gaps: none.** Every requirement, success criterion and listed decision maps to at
least one existing test with a recorded RED. No MISSING, no PARTIAL.

Carried items that are NOT coverage gaps but should stay visible:

- **Info findings carried from the reviews** (disclosed debt, none in a committed record):
  PG-IN-01..06 (`36-REVIEW-PREGATE.md`), PG2-IN-01..08 (`36-REVIEW-PREGATE-2.md`), PG3-IN-01..03
  (`36-REVIEW-PREGATE-3.md`), CR36-I1..I4 (`36-REVIEW.md`). Notable: CR36-I1 `_control_of` matches only
  `CRITERION_NNN` (latent, `open_items` empty); **CR36-I2 the post-criteria builder's variant paths
  have no committed test** (the reviewer hand-checked them; smallest closing test: build the
  post-criteria record from each variant criteria record - 009 not admitted, threshold unruled,
  reading unruled, 042 not ruled, nothing ruled - and assert equality with the evaluators' fixture/live
  counts of 15/0 and 0/0); CR36-I3 builder and test share one parser (R pinned as a literal under
  R36-E11); CR36-I4 `$` in schema patterns accepts a trailing newline (repository convention).
  PG3-IN-01 was closed by 36-19 with the residual below.
- **Accepted residual T-36-182:** misplaced ruling lines with a letter-bearing prefix (`- [x] `, `a) `,
  `Ruling: `, HTML) or an altered label are not reported; fail-safe (no selection is read). Accepted, not
  closed.
- **Security audit:** `36-SECURITY.md` re-audit at 4eaf7123bf: 182 rows, 0 open, 21 accepted. It read
  rather than ran tests and did not read every mitigate-row body.
- **Unverified question:** whether real replies carry `files.security` (control 079) and `conditions` on
  the ruleset list (control 013). Fixtures assume the shapes the design record quotes; the collectors
  refuse a differing shape (READ_PATH_ABSENT / EVIDENCE_MALFORMED), so a mismatch fails safe, but no
  real reply has been observed. Answerable only by live acquisition, which is not authorised.
- **Fixture-only:** every result is a fixture-test result. Real applicability for all 21 controls is
  unresolved (EMS_NOT_APPLICABLE_RULE_ABSENT), so the real authority refuses all 21; the 16 and 0 of 21
  are an expectation, not a measurement. Five controls are not evaluable: 030, 052, 062, 075, 033.
- **Suite baseline:** 11 failed in the phase-close run (nine known plus two ruled S13 timeouts); shards
  over the 3600 s re-sharding threshold, a developer decision.

## Validation Sign-Off

- [x] All requirements and success criteria have an automated test that fails if the behaviour breaks
- [x] Sampling continuity: every task has an automated verify (ledger)
- [x] Wave 0 covers all references
- [x] No watch-mode flags
- [ ] Feedback latency < 600 s: NOT met for the full Phase 36 set (six files take 1-7 minutes each; shards 40-70 min). Backgrounded per the watchdog rule.
- [x] `nyquist_compliant: true` set in frontmatter

**Approval:** audit complete 2026-10-08 at 4a14da12d4. Test pass state taken from `36-SUITE-RUN.md`, not re-run by the audit.
