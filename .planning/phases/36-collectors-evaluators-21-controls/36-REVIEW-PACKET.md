# Phase 36 -- D36-01 Review Packet

Prepared by an agent, built by code from the frozen design record, the evaluators' own constants and the derivation. It rules on nothing. It carries no agent conclusion and says nothing about which option to choose.

- Frozen design record: `docs/demo3/PER_CONTROL_DESIGN_RECORD.json`, sha256 `275c8f5c6bc46accb520a036e7145a3381853841756a79343dcf76928d8d8d60`.
- DESIGN-03 ruling record: `docs/demo3/DESIGN_RULING_RECORD.json`.
- Checkpoint record: `.planning/phases/36-collectors-evaluators-21-controls/36-CHECKPOINT-CRITERIA-GATE.md`.
- K is the commit that freezes this material (K3, the re-freeze after the confirmation review, ruling R36-E10); its hash is recorded in 36-18-SUMMARY.md and is not stated here.

## How the questions are asked

25 independent items are asked in 7 calls of at most four, multiSelect false: 16 criterion items (D36-02) first, then 9 value and reading items (D36-03 and Open Question 3).

- Call 1: CRITERION_009, CRITERION_010, CRITERION_011, CRITERION_012.
- Call 2: CRITERION_013, CRITERION_014, CRITERION_015, CRITERION_017.
- Call 3: CRITERION_018, CRITERION_019, CRITERION_020, CRITERION_021.
- Call 4: CRITERION_022, CRITERION_039, CRITERION_042, CRITERION_079.
- Call 5: REVIEW_COUNT_010, REVIEW_COUNT_039, TAG_PATTERN_013, SAMPLE_SIZE_014.
- Call 6: LINK_MINIMUM_014, READING_013, READING_014, READING_039.
- Call 7: PATTERN_042.

The value and reading items are asked whatever the criterion answers were. Every call is asked whatever the earlier answers were; nothing is inferred for one item from another.

Each item offers its closed options and `Not ruling now`. An `Other` answer is recorded verbatim and the item stays not ruled. An admitted criterion whose value is unruled stays UNSUPPORTED under its own reason.

Not asked (D36-04), each with the reason the evaluators emit:

- EMS-CTRL-033: CTRL_033_UNSUPPORTED_BY_DESIGN_RULED
- EMS-CTRL-030: OWNER_ISSUED_RECORD_ONLY
- EMS-CTRL-052: OWNER_ISSUED_RECORD_ONLY
- EMS-CTRL-062: SHAPE_UNKNOWN
- EMS-CTRL-075: EMS_ISSUED_RECORD_ONLY

## Measured facts

- Applicability records resolved at pin 62a8955dc28d9458cd1167fad314926e057c31fc: 21.
- Records with applicability / code APPLICABILITY_UNRESOLVED / EMS_NOT_APPLICABLE_RULE_ABSENT: 21.
- Design rows proposing a criterion: 17 of 21.
- Rows whose comparison kind is ARTIFACT_PRESENT or TEXT_PATTERN_PRESENT: EMS-CTRL-011, EMS-CTRL-017, EMS-CTRL-020, EMS-CTRL-021, EMS-CTRL-033, EMS-CTRL-042, EMS-CTRL-079.

## The machinery being ruled on

Each chain is walked first match wins, in the order listed.

- Applicability chain: APPLICABILITY_RECORD_ABSENT, APPLICABILITY_RECORD_MALFORMED, APPLICABILITY_SOURCE_UNSTAMPED, EVALUATOR_NOT_INVOKED.
- Evidence-quality chain: EVIDENCE_UNSUPPORTED, EVIDENCE_TAMPERED, EVIDENCE_MISSING, EVIDENCE_CONFLICTING, EVIDENCE_MALFORMED, EVIDENCE_INSUFFICIENT.
- Criterion chain: RECORDED_REASON, CRITERIA_MALFORMED, CRITERION_NOT_ADMITTED, CRITERION_NOT_DEVELOPER_RULED, THRESHOLD_NOT_DEVELOPER_RULED, PATTERN_NOT_DEVELOPER_RULED, READING_NOT_DEVELOPER_RULED.
- Recorded reasons emitted at the criterion chain's first position: EMS-CTRL-030 OWNER_ISSUED_RECORD_ONLY, EMS-CTRL-052 OWNER_ISSUED_RECORD_ONLY, EMS-CTRL-062 SHAPE_UNKNOWN, EMS-CTRL-075 EMS_ISSUED_RECORD_ONLY, EMS-CTRL-033 CTRL_033_UNSUPPORTED_BY_DESIGN_RULED.

The tests that cover the machinery:

- `tests/test_demo3_control_evaluators.py::test_each_control_compares_or_emits_its_recorded_reason`
- `tests/test_demo3_control_evaluators.py::test_a_clean_field_mismatch_is_fail_with_its_field_expected_and_observed`
- `tests/test_demo3_control_evaluators.py::test_no_presence_only_control_emits_pass`
- `tests/test_demo3_control_evaluators.py::test_presence_alone_never_passes_without_an_admitting_ruling`
- `tests/test_demo3_control_evaluators.py::test_a_criterion_not_admitted_or_not_ruled_emits_its_reason`
- `tests/test_demo3_control_evaluators.py::test_an_unruled_value_emits_its_distinct_reason`
- `tests/test_demo3_control_evaluators.py::test_a_malformed_criteria_entry_is_refused_never_raised`
- `tests/test_demo3_control_evaluators.py::test_criterion_availability_code_agrees_with_the_full_evaluation`
- `tests/test_demo3_control_evaluators.py::test_real_ems_authority_refuses_every_control_at_applicability`
- `tests/test_demo3_control_evaluators.py::test_an_unstamped_or_unknown_stamped_record_is_refused`
- `tests/test_demo3_control_evaluators.py::test_applicability_precedes_evidence_quality_and_criterion`
- `tests/test_demo3_control_evaluators.py::test_every_result_satisfies_the_frozen_control_result_shape`
- `tests/test_demo3_control_evaluators.py::test_every_human_review_and_unsupported_result_carries_an_unresolved_condition`
- `tests/test_demo3_control_evaluators.py::test_evaluators_never_raise_on_hostile_input`
- `tests/test_demo3_control_evaluators.py::test_every_evaluator_is_resolved_through_module_globals`
- `tests/test_demo3_degraded_inputs.py::test_degraded_input_never_yields_a_positive_outcome`
- `tests/test_demo3_degraded_inputs.py::test_clean_input_can_reach_a_positive_outcome`
- `tests/test_demo3_degraded_inputs.py::test_each_control_each_kind_is_load_bearing`
- `tests/test_demo3_degraded_inputs.py::test_a_digest_mismatch_is_tampered_for_every_class`
- `tests/test_demo3_degraded_inputs.py::test_every_phase_35_status_maps_to_one_degraded_code`
- `tests/test_demo3_degraded_inputs.py::test_the_matrix_is_complete`
- `tests/test_demo3_chain_load_bearing.py::test_the_check_is_load_bearing`
- `tests/test_demo3_chain_load_bearing.py::test_every_chain_position_has_exactly_one_load_bearing_leg`
- `tests/test_demo3_chain_load_bearing.py::test_each_declared_condition_code_is_individually_reachable`
- `tests/test_demo3_chain_load_bearing.py::test_a_disarm_is_a_rebinding_never_an_import_failure`
- `tests/test_demo3_evaluator_output.py::test_a_seam_stamped_result_is_rejected_where_a_live_result_is_required`
- `tests/test_demo3_evaluator_output.py::test_every_evaluator_output_validates_against_the_fixture_variant`
- `tests/test_demo3_evaluator_output.py::test_a_positive_outcome_requires_an_applicability_stamp`
- `tests/test_demo3_evaluator_output.py::test_the_committed_schema_is_the_builders_output`
- `tests/test_demo3_evaluator_output.py::test_every_object_level_rejects_an_undeclared_key`
- `tests/test_demo3_evaluator_output.py::test_the_evaluator_output_schema_caps_are_pinned_by_measured_values`
- `tests/test_demo3_evaluator_output.py::test_no_property_name_is_a_forbidden_word`
- `tests/test_demo3_seam_isolation.py::test_no_demo3_module_closure_reaches_the_seam`
- `tests/test_demo3_seam_isolation.py::test_the_seam_walk_fires_on_planted_imports`
- `tests/test_demo3_seam_isolation.py::test_the_sweep_uses_the_launcher_analyser`
- `tests/test_demo3_seam_isolation.py::test_the_seam_walk_is_not_vacuous`
- `tests/test_demo3_seam_isolation.py::test_no_src_file_spells_a_test_only_module_name`
- `tests/test_demo3_seam_isolation.py::test_the_seam_lives_under_tests_only`
- `tests/test_demo3_seam_isolation.py::test_no_src_module_stamps_the_seam_marker`
- `tests/test_demo3_seam_isolation.py::test_every_seam_supplied_result_is_stamped`
- `tests/test_demo3_pregate_refusals.py::test_a_class_status_outside_the_contract_is_refused_for_every_control`
- `tests/test_demo3_pregate_refusals.py::test_the_collector_reports_a_class_status_outside_the_contract`
- `tests/test_demo3_pregate_refusals.py::test_the_evaluators_require_an_admitted_class_status`
- `tests/test_demo3_pregate_refusals.py::test_hostile_acquisition_output_never_yields_a_finding`
- `tests/test_demo3_pregate_refusals.py::test_control_013_never_drops_a_tag_ruleset`
- `tests/test_demo3_pregate_refusals.py::test_presence_reads_refuse_a_reply_of_the_wrong_shape`
- `tests/test_demo3_pregate_refusals.py::test_control_039_counts_only_published_shape_reviewers`
- `tests/test_demo3_pregate_refusals.py::test_content_is_bound_to_the_slot_its_phase_35_record_names`
- `tests/test_demo3_pregate_refusals.py::test_a_repeated_record_id_in_a_class_entry_is_refused`
- `tests/test_demo3_pregate_refusals.py::test_an_applicability_record_is_bound_to_its_control`
- `tests/test_demo3_pregate_refusals.py::test_an_applicability_code_or_citation_is_validated_before_it_is_echoed`
- `tests/test_demo3_pregate_refusals.py::test_a_fail_detail_always_validates_against_its_own_schema`
- `tests/test_demo3_pregate_refusals.py::test_controls_013_and_079_carry_a_digest_reference_for_the_observed_value`
- `tests/test_demo3_pregate_refusals.py::test_a_ruled_but_unparseable_body_is_reported_never_read_as_unruled`
- `tests/test_demo3_pregate_refusals.py::test_free_text_notes_cannot_displace_or_erase_a_selection`
- `tests/test_demo3_pregate_refusals.py::test_the_packet_states_reply_shapes_from_the_collectors_own_reading`
- `tests/test_demo3_pregate_refusals.py::test_the_packet_states_the_short_sample_and_unusable_include_behaviour`
- `tests/test_demo3_pregate_refusals.py::test_the_real_resolver_records_carry_only_the_admitted_keys`
- `tests/test_demo3_pregate_refusals.py::test_a_record_id_outside_the_frozen_shape_is_refused_never_cited`
- `tests/test_demo3_pregate_refusals.py::test_the_evaluators_refuse_a_bundle_citing_a_malformed_record_id`
- `tests/test_demo3_pregate_refusals.py::test_control_014_reads_and_shows_only_the_ruled_sample`
- `tests/test_demo3_pregate_refusals.py::test_every_emitted_wrapper_can_be_encoded_as_utf8`
- `tests/test_demo3_pregate_refusals.py::test_a_ruling_line_outside_its_ruling_body_is_reported`

## Hypothetical views (computed)

DESIGN-03 ruling used:

- SEAM: ADMIT_TEST_ONLY_SEAM
- CRITERIA_SOURCE: DEVELOPER_RULED_CRITERIA
- NO_CRITERION_OUTCOME: EMIT_UNSUPPORTED_OUTCOME
- VOCABULARY: SIX_TOKEN_CONTROL_OUTCOMES
- PRESENCE_ONLY: PRESENCE_ONLY_COUNTED_AS_HUMAN_REVIEW
- EMS_ACQUISITION: SUPPLIED_DIGEST_BOUND_ARTIFACT
- CTRL_033: CTRL_033_UNSUPPORTED_BY_DESIGN

Both views are computations by the derivation over that ruling and the real applicability records, not rulings. The counts do not depend on which offered value is chosen for any value item.

Every criterion item admitted, every value item ruled:

- Fixture-evaluable: 16 of 21; reasons: CTRL_033_UNSUPPORTED_BY_DESIGN_RULED 1; EMS_ISSUED_RECORD_ONLY 1; FIXTURE_EVALUABLE_UNDER_RULING 16; OWNER_ISSUED_RECORD_ONLY 2; SHAPE_UNKNOWN 1.
- Live-reachable: 0 of 21; reasons: EMS_NOT_APPLICABLE_RULE_ABSENT 21.

No criterion item admitted, every item unruled:

- Fixture-evaluable: 0 of 21; reasons: CRITERION_NOT_DEVELOPER_RULED 16; CTRL_033_UNSUPPORTED_BY_DESIGN_RULED 1; EMS_ISSUED_RECORD_ONLY 1; OWNER_ISSUED_RECORD_ONLY 2; SHAPE_UNKNOWN 1.
- Live-reachable: 0 of 21; reasons: EMS_NOT_APPLICABLE_RULE_ABSENT 21.

## CRITERION_009

- Control: EMS-CTRL-009, Branch Protection Required.
- Proposal, quoted from the design record: Administrator enforcement is observed as enabled on the default branch.
- Comparison kind: FIELD_EQUALS.
- Read, quoted from the design record: enforce_admins.enabled
- Read description in the collectors' constants: enforce_admins.enabled
- The kind, quoted from `field_equals` in the comparison engine: MATCH iff `observed` has exactly the type and value the criterion's `expected` reads as. A boolean never equals an integer.
- Recorded expected value `true` is read as the JSON boolean true.
- Evidence slots: `S009_BRANCH_PROTECTION` (PUBLISHED_API_SHAPE).
- Verdict mapping: MATCH gives PASS with CRITERION_MATCHED; MISMATCH gives FAIL with FIELD_VALUE_MISMATCH; NOT_COMPARABLE gives UNSUPPORTED with COMPARISON_NOT_COMPARABLE.
- Value items this criterion depends on: none.
- Thresholds the design record lists as unruled: none.

What each answer changes, computed for EMS-CTRL-009:

| Answer | Criterion gate code | Fixture-evaluable | Derivation reason |
|---|---|---|---|
| Admit as proposed, every value ruled | no stop | true | FIXTURE_EVALUABLE_UNDER_RULING |
| Do not admit | CRITERION_NOT_ADMITTED | false | CRITERION_NOT_ADMITTED |
| Not ruling now | CRITERION_NOT_DEVELOPER_RULED | false | CRITERION_NOT_DEVELOPER_RULED |

## CRITERION_010

- Control: EMS-CTRL-010, Pull Request Review.
- Proposal, quoted from the design record: The review count is compared to a threshold the developer has not ruled.
- Comparison kind: FIELD_AT_LEAST.
- Read, quoted from the design record: required_pull_request_reviews.required_approving_review_count
- Read description in the collectors' constants: required_pull_request_reviews.required_approving_review_count
- The kind, quoted from `field_at_least` in the comparison engine: MATCH iff `observed >= threshold`, both genuine integers and the threshold at least 0.
- Recorded expected value: `UNRULED`.
- Evidence slots: `S010_BRANCH_PROTECTION` (PUBLISHED_API_SHAPE).
- Verdict mapping: MATCH gives PASS with CRITERION_MATCHED; MISMATCH gives FAIL with FIELD_VALUE_MISMATCH; NOT_COMPARABLE gives UNSUPPORTED with COMPARISON_NOT_COMPARABLE.
- Value items this criterion depends on: REVIEW_COUNT_010.
- Thresholds the design record lists as unruled: REVIEW_COUNT.

What each answer changes, computed for EMS-CTRL-010:

| Answer | Criterion gate code | Fixture-evaluable | Derivation reason |
|---|---|---|---|
| Admit as proposed, every value ruled | no stop | true | FIXTURE_EVALUABLE_UNDER_RULING |
| Admit as proposed, REVIEW_COUNT_010 not ruled | THRESHOLD_NOT_DEVELOPER_RULED | false | THRESHOLD_NOT_DEVELOPER_RULED |
| Do not admit | CRITERION_NOT_ADMITTED | false | CRITERION_NOT_ADMITTED |
| Not ruling now | CRITERION_NOT_DEVELOPER_RULED | false | CRITERION_NOT_DEVELOPER_RULED |

## CRITERION_011

- Control: EMS-CTRL-011, CODEOWNERS Enforcement.
- Proposal, quoted from the design record: A CODEOWNERS file is observed; presence alone is bound to that fact.
- Comparison kind: ARTIFACT_PRESENT.
- Read, quoted from the design record: CODEOWNERS blob path at the pinned SHA
- Read description in the collectors' constants: CODEOWNERS blob path at the pinned SHA
- The kind, quoted from `artifact_present` in the comparison engine: MISMATCH iff `observed` is None, False, or an empty string, bytes, list, tuple or mapping.
- Recorded expected value: `present`.
- Evidence slots: `S011_CODEOWNERS_BLOB` (REPOSITORY_BLOB_CONTENT), `S011_BRANCH_PROTECTION` (PUBLISHED_API_SHAPE).
- Verdict mapping: MATCH gives HUMAN_REVIEW_REQUIRED with PRESENCE_OBSERVED_HUMAN_REVIEW; MISMATCH gives FAIL with ARTIFACT_NOT_OBSERVED; NOT_COMPARABLE gives UNSUPPORTED with COMPARISON_NOT_COMPARABLE.
- Presence only: a match routes to human review and is never the pass outcome (PRESENCE_ONLY ruling).
- Value items this criterion depends on: none.
- Thresholds the design record lists as unruled: none.

What each answer changes, computed for EMS-CTRL-011:

| Answer | Criterion gate code | Fixture-evaluable | Derivation reason |
|---|---|---|---|
| Admit as proposed, every value ruled | no stop | true | FIXTURE_EVALUABLE_UNDER_RULING |
| Do not admit | CRITERION_NOT_ADMITTED | false | CRITERION_NOT_ADMITTED |
| Not ruling now | CRITERION_NOT_DEVELOPER_RULED | false | CRITERION_NOT_DEVELOPER_RULED |

## CRITERION_012

- Control: EMS-CTRL-012, Signed Commits.
- Proposal, quoted from the design record: Required signatures are observed as enabled on the default branch.
- Comparison kind: FIELD_EQUALS.
- Read, quoted from the design record: required_signatures.enabled
- Read description in the collectors' constants: required_signatures.enabled
- The kind, quoted from `field_equals` in the comparison engine: MATCH iff `observed` has exactly the type and value the criterion's `expected` reads as. A boolean never equals an integer.
- Recorded expected value `true` is read as the JSON boolean true.
- Evidence slots: `S012_BRANCH_PROTECTION` (PUBLISHED_API_SHAPE).
- Verdict mapping: MATCH gives PASS with CRITERION_MATCHED; MISMATCH gives FAIL with FIELD_VALUE_MISMATCH; NOT_COMPARABLE gives UNSUPPORTED with COMPARISON_NOT_COMPARABLE.
- Value items this criterion depends on: none.
- Thresholds the design record lists as unruled: none.

What each answer changes, computed for EMS-CTRL-012:

| Answer | Criterion gate code | Fixture-evaluable | Derivation reason |
|---|---|---|---|
| Admit as proposed, every value ruled | no stop | true | FIXTURE_EVALUABLE_UNDER_RULING |
| Do not admit | CRITERION_NOT_ADMITTED | false | CRITERION_NOT_ADMITTED |
| Not ruling now | CRITERION_NOT_DEVELOPER_RULED | false | CRITERION_NOT_DEVELOPER_RULED |

## CRITERION_013

- Control: EMS-CTRL-013, Protected Release Tags.
- Proposal, quoted from the design record: Ruleset tag patterns are compared to a set the developer has not ruled.
- Comparison kind: FIELD_IN_SET.
- Read, quoted from the design record: rulesets[].target and rulesets[].conditions.ref_name.include
- Read description in the collectors' constants: rulesets[].target and rulesets[].conditions.ref_name.include
- The kind, quoted from `field_in_set` in the comparison engine: MATCH iff the string `observed` is, exactly, a member of the criterion's `members`.
- Recorded expected value: `UNRULED`.
- Evidence slots: `S013_RULESETS` (PUBLISHED_API_SHAPE).
- Verdict mapping: MATCH gives PASS with CRITERION_MATCHED; MISMATCH gives FAIL with FIELD_VALUE_MISMATCH; NOT_COMPARABLE gives UNSUPPORTED with COMPARISON_NOT_COMPARABLE.
- Members are compared one by one, then aggregated; aggregation is EVERY or ANY, as ruled by the reading item. The aggregator, quoted: One verdict over many. An unknown aggregation or any member that is not MATCH or MISMATCH reads NOT_COMPARABLE; an empty collection reads MISMATCH; EVERY is MATCH iff every member is, ANY iff at least one is.
- Value items this criterion depends on: TAG_PATTERN_013, READING_013.
- Thresholds the design record lists as unruled: TAG_PATTERN.

How a reply's shape is read, computed by the collector for EMS-CTRL-013:

| Reply (JSON) | Read as |
|---|---|
| `[]` | observed fact []; with no member the aggregate is MISMATCH under EVERY and under ANY |
| `[{"target":"branch","conditions":{"ref_name":{"include":["example-entry"]}}}]` | observed fact []; with no member the aggregate is MISMATCH under EVERY and under ANY |
| `[{"target":"tag","conditions":{"ref_name":{"include":["example-entry"]}}}]` | observed fact ["example-entry"] |
| `[{"target":"tag"}]` | refused: READ_PATH_ABSENT, stopped as EVIDENCE_MALFORMED before any comparison |
| `[{"target":"tag","conditions":{"ref_name":{"include":[]}}}]` | refused: READ_PATH_ABSENT, stopped as EVIDENCE_MALFORMED before any comparison |
| `[{"target":"tag","conditions":{"ref_name":{"include":"example-entry"}}}]` | refused: READ_PATH_ABSENT, stopped as EVIDENCE_MALFORMED before any comparison |
| `[{"target":"tag","conditions":{"ref_name":{"include":[1]}}}]` | refused: READ_PATH_ABSENT, stopped as EVIDENCE_MALFORMED before any comparison |
| `[7]` | refused: READ_PATH_ABSENT, stopped as EVIDENCE_MALFORMED before any comparison |
| `{"message":"Not Found"}` | refused: READ_PATH_ABSENT, stopped as EVIDENCE_MALFORMED before any comparison |

What each answer changes, computed for EMS-CTRL-013:

| Answer | Criterion gate code | Fixture-evaluable | Derivation reason |
|---|---|---|---|
| Admit as proposed, every value ruled | no stop | true | FIXTURE_EVALUABLE_UNDER_RULING |
| Admit as proposed, TAG_PATTERN_013 not ruled | THRESHOLD_NOT_DEVELOPER_RULED | false | THRESHOLD_NOT_DEVELOPER_RULED |
| Admit as proposed, READING_013 not ruled | READING_NOT_DEVELOPER_RULED | false | READING_NOT_DEVELOPER_RULED |
| Do not admit | CRITERION_NOT_ADMITTED | false | CRITERION_NOT_ADMITTED |
| Not ruling now | CRITERION_NOT_DEVELOPER_RULED | false | CRITERION_NOT_DEVELOPER_RULED |

## CRITERION_014

- Control: EMS-CTRL-014, Mandatory Issue Linkage.
- Proposal, quoted from the design record: Linkage is compared over a sample size the developer has not ruled.
- Comparison kind: FIELD_AT_LEAST.
- Read, quoted from the design record: closingIssuesReferences.totalCount over a pull request sample
- Read description in the collectors' constants: closingIssuesReferences.totalCount over a pull request sample
- The kind, quoted from `field_at_least` in the comparison engine: MATCH iff `observed >= threshold`, both genuine integers and the threshold at least 0.
- Recorded expected value: `UNRULED`.
- Evidence slots: `S014_PULL_REQUESTS` (PUBLISHED_API_SHAPE).
- Verdict mapping: MATCH gives PASS with CRITERION_MATCHED; MISMATCH gives FAIL with FIELD_VALUE_MISMATCH; NOT_COMPARABLE gives UNSUPPORTED with COMPARISON_NOT_COMPARABLE.
- Members are compared one by one, then aggregated; aggregation is EVERY or ANY, as ruled by the reading item. The aggregator, quoted: One verdict over many. An unknown aggregation or any member that is not MATCH or MISMATCH reads NOT_COMPARABLE; an empty collection reads MISMATCH; EVERY is MATCH iff every member is, ANY iff at least one is.
- Sample: the first SAMPLE_SIZE_014 nodes in recorded order; fewer recorded is EVIDENCE_INSUFFICIENT.
- A recorded sample shorter than the ruled size, an empty one included, stops at EVIDENCE_INSUFFICIENT before any comparison, for every offered SAMPLE_SIZE_014 value (5, 10, 25); no comparison runs over an empty sample.
- Value items this criterion depends on: SAMPLE_SIZE_014, LINK_MINIMUM_014, READING_014.
- Thresholds the design record lists as unruled: SAMPLE_SIZE.

What each answer changes, computed for EMS-CTRL-014:

| Answer | Criterion gate code | Fixture-evaluable | Derivation reason |
|---|---|---|---|
| Admit as proposed, every value ruled | no stop | true | FIXTURE_EVALUABLE_UNDER_RULING |
| Admit as proposed, SAMPLE_SIZE_014 not ruled | THRESHOLD_NOT_DEVELOPER_RULED | false | THRESHOLD_NOT_DEVELOPER_RULED |
| Admit as proposed, LINK_MINIMUM_014 not ruled | THRESHOLD_NOT_DEVELOPER_RULED | false | THRESHOLD_NOT_DEVELOPER_RULED |
| Admit as proposed, READING_014 not ruled | READING_NOT_DEVELOPER_RULED | false | READING_NOT_DEVELOPER_RULED |
| Do not admit | CRITERION_NOT_ADMITTED | false | CRITERION_NOT_ADMITTED |
| Not ruling now | CRITERION_NOT_DEVELOPER_RULED | false | CRITERION_NOT_DEVELOPER_RULED |

## CRITERION_015

- Control: EMS-CTRL-015, Repository Template Compliance.
- Proposal, quoted from the design record: The repository is observed as marked a template; no wider meaning.
- Comparison kind: FIELD_EQUALS.
- Read, quoted from the design record: is_template
- Read description in the collectors' constants: is_template
- The kind, quoted from `field_equals` in the comparison engine: MATCH iff `observed` has exactly the type and value the criterion's `expected` reads as. A boolean never equals an integer.
- Recorded expected value `true` is read as the JSON boolean true.
- Evidence slots: `S015_REPOSITORY_METADATA` (PUBLISHED_API_SHAPE).
- Verdict mapping: MATCH gives PASS with CRITERION_MATCHED; MISMATCH gives FAIL with FIELD_VALUE_MISMATCH; NOT_COMPARABLE gives UNSUPPORTED with COMPARISON_NOT_COMPARABLE.
- Value items this criterion depends on: none.
- Thresholds the design record lists as unruled: none.

What each answer changes, computed for EMS-CTRL-015:

| Answer | Criterion gate code | Fixture-evaluable | Derivation reason |
|---|---|---|---|
| Admit as proposed, every value ruled | no stop | true | FIXTURE_EVALUABLE_UNDER_RULING |
| Do not admit | CRITERION_NOT_ADMITTED | false | CRITERION_NOT_ADMITTED |
| Not ruling now | CRITERION_NOT_DEVELOPER_RULED | false | CRITERION_NOT_DEVELOPER_RULED |

## CRITERION_017

- Control: EMS-CTRL-017, Secure Coding Standard.
- Proposal, quoted from the design record: A standard document is observed; its content adequacy is not judged.
- Comparison kind: ARTIFACT_PRESENT.
- Read, quoted from the design record: declared standard document path at the pinned SHA
- Read description in the collectors' constants: declared standard document path at the pinned SHA
- The kind, quoted from `artifact_present` in the comparison engine: MISMATCH iff `observed` is None, False, or an empty string, bytes, list, tuple or mapping.
- Recorded expected value: `present`.
- Evidence slots: `S017_STANDARD_BLOB` (REPOSITORY_BLOB_CONTENT).
- Verdict mapping: MATCH gives HUMAN_REVIEW_REQUIRED with PRESENCE_OBSERVED_HUMAN_REVIEW; MISMATCH gives FAIL with ARTIFACT_NOT_OBSERVED; NOT_COMPARABLE gives UNSUPPORTED with COMPARISON_NOT_COMPARABLE.
- Presence only: a match routes to human review and is never the pass outcome (PRESENCE_ONLY ruling).
- Value items this criterion depends on: none.
- Thresholds the design record lists as unruled: none.

What each answer changes, computed for EMS-CTRL-017:

| Answer | Criterion gate code | Fixture-evaluable | Derivation reason |
|---|---|---|---|
| Admit as proposed, every value ruled | no stop | true | FIXTURE_EVALUABLE_UNDER_RULING |
| Do not admit | CRITERION_NOT_ADMITTED | false | CRITERION_NOT_ADMITTED |
| Not ruling now | CRITERION_NOT_DEVELOPER_RULED | false | CRITERION_NOT_DEVELOPER_RULED |

## CRITERION_018

- Control: EMS-CTRL-018, Secret Scanning.
- Proposal, quoted from the design record: Secret scanning is observed as enabled; an absent block is a read error.
- Comparison kind: FIELD_EQUALS.
- Read, quoted from the design record: security_and_analysis.secret_scanning.status
- Read description in the collectors' constants: security_and_analysis.secret_scanning.status
- The kind, quoted from `field_equals` in the comparison engine: MATCH iff `observed` has exactly the type and value the criterion's `expected` reads as. A boolean never equals an integer.
- Recorded expected value `enabled` is read as the JSON string enabled.
- Evidence slots: `S018_REPOSITORY_METADATA` (PUBLISHED_API_SHAPE).
- Verdict mapping: MATCH gives PASS with CRITERION_MATCHED; MISMATCH gives FAIL with FIELD_VALUE_MISMATCH; NOT_COMPARABLE gives UNSUPPORTED with COMPARISON_NOT_COMPARABLE.
- Value items this criterion depends on: none.
- Thresholds the design record lists as unruled: none.

What each answer changes, computed for EMS-CTRL-018:

| Answer | Criterion gate code | Fixture-evaluable | Derivation reason |
|---|---|---|---|
| Admit as proposed, every value ruled | no stop | true | FIXTURE_EVALUABLE_UNDER_RULING |
| Do not admit | CRITERION_NOT_ADMITTED | false | CRITERION_NOT_ADMITTED |
| Not ruling now | CRITERION_NOT_DEVELOPER_RULED | false | CRITERION_NOT_DEVELOPER_RULED |

## CRITERION_019

- Control: EMS-CTRL-019, Dependency Vulnerability Scanning.
- Proposal, quoted from the design record: Vulnerability alerts are observed as enabled by the endpoint status.
- Comparison kind: FIELD_EQUALS.
- Read, quoted from the design record: HTTP status of the vulnerability-alerts endpoint
- Read description in the collectors' constants: HTTP status of the vulnerability-alerts endpoint
- The kind, quoted from `field_equals` in the comparison engine: MATCH iff `observed` has exactly the type and value the criterion's `expected` reads as. A boolean never equals an integer.
- Recorded expected value `204` is read as the JSON integer 204.
- Evidence slots: `S019_VULNERABILITY_ALERTS` (PUBLISHED_API_SHAPE).
- Verdict mapping: MATCH gives PASS with CRITERION_MATCHED; MISMATCH gives FAIL with FIELD_VALUE_MISMATCH; NOT_COMPARABLE gives UNSUPPORTED with COMPARISON_NOT_COMPARABLE.
- Value items this criterion depends on: none.
- Thresholds the design record lists as unruled: none.

What each answer changes, computed for EMS-CTRL-019:

| Answer | Criterion gate code | Fixture-evaluable | Derivation reason |
|---|---|---|---|
| Admit as proposed, every value ruled | no stop | true | FIXTURE_EVALUABLE_UNDER_RULING |
| Do not admit | CRITERION_NOT_ADMITTED | false | CRITERION_NOT_ADMITTED |
| Not ruling now | CRITERION_NOT_DEVELOPER_RULED | false | CRITERION_NOT_DEVELOPER_RULED |

## CRITERION_020

- Control: EMS-CTRL-020, License Compliance.
- Proposal, quoted from the design record: A license is observed as declared; compatibility is not judged.
- Comparison kind: ARTIFACT_PRESENT.
- Read, quoted from the design record: license.spdx_id
- Read description in the collectors' constants: license.spdx_id
- The kind, quoted from `artifact_present` in the comparison engine: MISMATCH iff `observed` is None, False, or an empty string, bytes, list, tuple or mapping.
- Recorded expected value: `present`.
- Evidence slots: `S020_LICENSE` (PUBLISHED_API_SHAPE).
- Verdict mapping: MATCH gives HUMAN_REVIEW_REQUIRED with PRESENCE_OBSERVED_HUMAN_REVIEW; MISMATCH gives FAIL with ARTIFACT_NOT_OBSERVED; NOT_COMPARABLE gives UNSUPPORTED with COMPARISON_NOT_COMPARABLE.
- Presence only: a match routes to human review and is never the pass outcome (PRESENCE_ONLY ruling).
- Value items this criterion depends on: none.
- Thresholds the design record lists as unruled: none.

How a reply's shape is read, computed by the collector for EMS-CTRL-020:

| Reply (JSON) | Read as |
|---|---|
| `{"license":{"spdx_id":"EXAMPLE-ID"}}` | observed fact true; MATCH gives HUMAN_REVIEW_REQUIRED with PRESENCE_OBSERVED_HUMAN_REVIEW |
| `{"license":null}` | observed fact false; MISMATCH gives FAIL with ARTIFACT_NOT_OBSERVED |
| `{"license":{"spdx_id":null}}` | observed fact false; MISMATCH gives FAIL with ARTIFACT_NOT_OBSERVED |
| `{"license":{"spdx_id":""}}` | refused: READ_PATH_ABSENT, stopped as EVIDENCE_MALFORMED before any comparison |
| `{"license":{}}` | refused: READ_PATH_ABSENT, stopped as EVIDENCE_MALFORMED before any comparison |
| `{}` | refused: READ_PATH_ABSENT, stopped as EVIDENCE_MALFORMED before any comparison |
| `{"message":"Not Found"}` | refused: READ_PATH_ABSENT, stopped as EVIDENCE_MALFORMED before any comparison |
| `[]` | refused: READ_PATH_ABSENT, stopped as EVIDENCE_MALFORMED before any comparison |
| `{"license":{"spdx_id":0}}` | refused: READ_PATH_ABSENT, stopped as EVIDENCE_MALFORMED before any comparison |

What each answer changes, computed for EMS-CTRL-020:

| Answer | Criterion gate code | Fixture-evaluable | Derivation reason |
|---|---|---|---|
| Admit as proposed, every value ruled | no stop | true | FIXTURE_EVALUABLE_UNDER_RULING |
| Do not admit | CRITERION_NOT_ADMITTED | false | CRITERION_NOT_ADMITTED |
| Not ruling now | CRITERION_NOT_DEVELOPER_RULED | false | CRITERION_NOT_DEVELOPER_RULED |

## CRITERION_021

- Control: EMS-CTRL-021, SBOM Generation.
- Proposal, quoted from the design record: A graph-derived SBOM is observed; it is not project SBOM generation.
- Comparison kind: ARTIFACT_PRESENT.
- Read, quoted from the design record: sbom.packages
- Read description in the collectors' constants: sbom.packages
- The kind, quoted from `artifact_present` in the comparison engine: MISMATCH iff `observed` is None, False, or an empty string, bytes, list, tuple or mapping.
- Recorded expected value: `present`.
- Evidence slots: `S021_SBOM` (PUBLISHED_API_SHAPE).
- Verdict mapping: MATCH gives HUMAN_REVIEW_REQUIRED with PRESENCE_OBSERVED_HUMAN_REVIEW; MISMATCH gives FAIL with ARTIFACT_NOT_OBSERVED; NOT_COMPARABLE gives UNSUPPORTED with COMPARISON_NOT_COMPARABLE.
- Presence only: a match routes to human review and is never the pass outcome (PRESENCE_ONLY ruling).
- Value items this criterion depends on: none.
- Thresholds the design record lists as unruled: none.

How a reply's shape is read, computed by the collector for EMS-CTRL-021:

| Reply (JSON) | Read as |
|---|---|
| `{"sbom":{"packages":[{"name":"example"}]}}` | observed fact true; MATCH gives HUMAN_REVIEW_REQUIRED with PRESENCE_OBSERVED_HUMAN_REVIEW |
| `{"sbom":{"packages":[]}}` | observed fact false; MISMATCH gives FAIL with ARTIFACT_NOT_OBSERVED |
| `{"sbom":{"packages":null}}` | refused: READ_PATH_ABSENT, stopped as EVIDENCE_MALFORMED before any comparison |
| `{"sbom":{}}` | refused: READ_PATH_ABSENT, stopped as EVIDENCE_MALFORMED before any comparison |
| `{}` | refused: READ_PATH_ABSENT, stopped as EVIDENCE_MALFORMED before any comparison |
| `{"message":"Not Found"}` | refused: READ_PATH_ABSENT, stopped as EVIDENCE_MALFORMED before any comparison |
| `[]` | refused: READ_PATH_ABSENT, stopped as EVIDENCE_MALFORMED before any comparison |
| `{"sbom":{"packages":[null]}}` | refused: READ_PATH_ABSENT, stopped as EVIDENCE_MALFORMED before any comparison |
| `{"sbom":{"packages":5}}` | refused: READ_PATH_ABSENT, stopped as EVIDENCE_MALFORMED before any comparison |

What each answer changes, computed for EMS-CTRL-021:

| Answer | Criterion gate code | Fixture-evaluable | Derivation reason |
|---|---|---|---|
| Admit as proposed, every value ruled | no stop | true | FIXTURE_EVALUABLE_UNDER_RULING |
| Do not admit | CRITERION_NOT_ADMITTED | false | CRITERION_NOT_ADMITTED |
| Not ruling now | CRITERION_NOT_DEVELOPER_RULED | false | CRITERION_NOT_DEVELOPER_RULED |

## CRITERION_022

- Control: EMS-CTRL-022, Security Advisory Monitoring.
- Proposal, quoted from the design record: Security updates are observed as enabled; triage is not observable.
- Comparison kind: FIELD_EQUALS.
- Read, quoted from the design record: security_and_analysis.dependabot_security_updates.status
- Read description in the collectors' constants: security_and_analysis.dependabot_security_updates.status
- The kind, quoted from `field_equals` in the comparison engine: MATCH iff `observed` has exactly the type and value the criterion's `expected` reads as. A boolean never equals an integer.
- Recorded expected value `enabled` is read as the JSON string enabled.
- Evidence slots: `S022_REPOSITORY_METADATA` (PUBLISHED_API_SHAPE), `S022_VULNERABILITY_ALERTS` (PUBLISHED_API_SHAPE).
- Verdict mapping: MATCH gives PASS with CRITERION_MATCHED; MISMATCH gives FAIL with FIELD_VALUE_MISMATCH; NOT_COMPARABLE gives UNSUPPORTED with COMPARISON_NOT_COMPARABLE.
- Value items this criterion depends on: none.
- Thresholds the design record lists as unruled: none.

What each answer changes, computed for EMS-CTRL-022:

| Answer | Criterion gate code | Fixture-evaluable | Derivation reason |
|---|---|---|---|
| Admit as proposed, every value ruled | no stop | true | FIXTURE_EVALUABLE_UNDER_RULING |
| Do not admit | CRITERION_NOT_ADMITTED | false | CRITERION_NOT_ADMITTED |
| Not ruling now | CRITERION_NOT_DEVELOPER_RULED | false | CRITERION_NOT_DEVELOPER_RULED |

## CRITERION_039

- Control: EMS-CTRL-039, Release Approval Workflow.
- Proposal, quoted from the design record: Environment reviewers are compared to an unruled count.
- Comparison kind: FIELD_AT_LEAST.
- Read, quoted from the design record: environments[].protection_rules[].reviewers
- Read description in the collectors' constants: environments[].protection_rules[].reviewers
- The kind, quoted from `field_at_least` in the comparison engine: MATCH iff `observed >= threshold`, both genuine integers and the threshold at least 0.
- Recorded expected value: `UNRULED`.
- Evidence slots: `S039_ENVIRONMENTS` (PUBLISHED_API_SHAPE), `S039_WORKFLOW_BLOB` (REPOSITORY_BLOB_CONTENT).
- Verdict mapping: MATCH gives PASS with CRITERION_MATCHED; MISMATCH gives FAIL with FIELD_VALUE_MISMATCH; NOT_COMPARABLE gives UNSUPPORTED with COMPARISON_NOT_COMPARABLE.
- Members are compared one by one, then aggregated; aggregation is EVERY or ANY, as ruled by the reading item. The aggregator, quoted: One verdict over many. An unknown aggregation or any member that is not MATCH or MISMATCH reads NOT_COMPARABLE; an empty collection reads MISMATCH; EVERY is MATCH iff every member is, ANY iff at least one is.
- Value items this criterion depends on: REVIEW_COUNT_039, READING_039.
- Thresholds the design record lists as unruled: REVIEW_COUNT.

How a reply's shape is read, computed by the collector for EMS-CTRL-039:

| Reply (JSON) | Read as |
|---|---|
| `{"environments":[]}` | observed fact []; with no member the aggregate is MISMATCH under EVERY and under ANY |
| `{"environments":[{"protection_rules":[{"reviewers":[{"reviewer":{"login":"a"}},{"reviewer":{"login":"a"}}]}]}]}` | observed fact [2] |
| `{"environments":[{"protection_rules":[]}]}` | observed fact [0] |
| `{"environments":[{}]}` | observed fact [0] |
| `{"environments":[{"protection_rules":"x"}]}` | refused: READ_PATH_ABSENT, stopped as EVIDENCE_MALFORMED before any comparison |
| `{"environments":[{"protection_rules":[{"reviewers":[null]}]}]}` | refused: READ_PATH_ABSENT, stopped as EVIDENCE_MALFORMED before any comparison |
| `{"environments":[{"protection_rules":[{"reviewers":[{"id":1}]}]}]}` | refused: READ_PATH_ABSENT, stopped as EVIDENCE_MALFORMED before any comparison |
| `{"message":"Not Found"}` | refused: READ_PATH_ABSENT, stopped as EVIDENCE_MALFORMED before any comparison |

What each answer changes, computed for EMS-CTRL-039:

| Answer | Criterion gate code | Fixture-evaluable | Derivation reason |
|---|---|---|---|
| Admit as proposed, every value ruled | no stop | true | FIXTURE_EVALUABLE_UNDER_RULING |
| Admit as proposed, REVIEW_COUNT_039 not ruled | THRESHOLD_NOT_DEVELOPER_RULED | false | THRESHOLD_NOT_DEVELOPER_RULED |
| Admit as proposed, READING_039 not ruled | READING_NOT_DEVELOPER_RULED | false | READING_NOT_DEVELOPER_RULED |
| Do not admit | CRITERION_NOT_ADMITTED | false | CRITERION_NOT_ADMITTED |
| Not ruling now | CRITERION_NOT_DEVELOPER_RULED | false | CRITERION_NOT_DEVELOPER_RULED |

## CRITERION_042

- Control: EMS-CTRL-042, IaC Security Scanning.
- Proposal, quoted from the design record: A scanner name is observed in workflow text; only presence is read.
- Comparison kind: TEXT_PATTERN_PRESENT.
- Read, quoted from the design record: workflow file text at the pinned SHA
- Read description in the collectors' constants: workflow file text at the pinned SHA
- The kind, quoted from `text_pattern_present` in the comparison engine: MATCH iff any pattern of the criterion is a case-sensitive substring of `observed`.
- Recorded expected value: `infrastructure scanner name`.
- Evidence slots: `S042_WORKFLOW_BLOB` (REPOSITORY_BLOB_CONTENT).
- Verdict mapping: MATCH gives HUMAN_REVIEW_REQUIRED with PRESENCE_OBSERVED_HUMAN_REVIEW; MISMATCH gives FAIL with ARTIFACT_NOT_OBSERVED; NOT_COMPARABLE gives UNSUPPORTED with COMPARISON_NOT_COMPARABLE.
- Presence only: a match routes to human review and is never the pass outcome (PRESENCE_ONLY ruling).
- Value items this criterion depends on: PATTERN_042.
- Thresholds the design record lists as unruled: none.

What each answer changes, computed for EMS-CTRL-042:

| Answer | Criterion gate code | Fixture-evaluable | Derivation reason |
|---|---|---|---|
| Admit as proposed, every value ruled | no stop | true | FIXTURE_EVALUABLE_UNDER_RULING |
| Admit as proposed, PATTERN_042 not ruled | PATTERN_NOT_DEVELOPER_RULED | false | PATTERN_NOT_DEVELOPER_RULED |
| Do not admit | CRITERION_NOT_ADMITTED | false | CRITERION_NOT_ADMITTED |
| Not ruling now | CRITERION_NOT_DEVELOPER_RULED | false | CRITERION_NOT_DEVELOPER_RULED |

## CRITERION_079

- Control: EMS-CTRL-079, Repository Health Review.
- Proposal, quoted from the design record: Health files are observed; a review is a human act and is not read.
- Comparison kind: ARTIFACT_PRESENT.
- Read, quoted from the design record: files.readme and files.security
- Read description in the collectors' constants: files.readme and files.security
- The kind, quoted from `artifact_present` in the comparison engine: MISMATCH iff `observed` is None, False, or an empty string, bytes, list, tuple or mapping.
- Recorded expected value: `present`.
- Evidence slots: `S079_COMMUNITY_PROFILE` (PUBLISHED_API_SHAPE).
- Verdict mapping: MATCH gives HUMAN_REVIEW_REQUIRED with PRESENCE_OBSERVED_HUMAN_REVIEW; MISMATCH gives FAIL with ARTIFACT_NOT_OBSERVED; NOT_COMPARABLE gives UNSUPPORTED with COMPARISON_NOT_COMPARABLE.
- Presence only: a match routes to human review and is never the pass outcome (PRESENCE_ONLY ruling).
- Members are compared one by one, then aggregated; aggregation is fixed by the evaluators at EVERY. The aggregator, quoted: One verdict over many. An unknown aggregation or any member that is not MATCH or MISMATCH reads NOT_COMPARABLE; an empty collection reads MISMATCH; EVERY is MATCH iff every member is, ANY iff at least one is.
- Value items this criterion depends on: none.
- Thresholds the design record lists as unruled: none.

How a reply's shape is read, computed by the collector for EMS-CTRL-079:

| Reply (JSON) | Read as |
|---|---|
| `{"files":{"readme":{"name":"a"},"security":{"name":"b"}}}` | observed fact [true,true]; MATCH gives HUMAN_REVIEW_REQUIRED with PRESENCE_OBSERVED_HUMAN_REVIEW |
| `{"files":{"readme":{"name":"a"},"security":null}}` | observed fact [true,false]; MISMATCH gives FAIL with ARTIFACT_NOT_OBSERVED |
| `{"files":{"readme":{"name":"a"}}}` | refused: READ_PATH_ABSENT, stopped as EVIDENCE_MALFORMED before any comparison |
| `{"files":{"readme":7,"security":true}}` | refused: READ_PATH_ABSENT, stopped as EVIDENCE_MALFORMED before any comparison |
| `{}` | refused: READ_PATH_ABSENT, stopped as EVIDENCE_MALFORMED before any comparison |
| `{"message":"Not Found"}` | refused: READ_PATH_ABSENT, stopped as EVIDENCE_MALFORMED before any comparison |
| `[]` | refused: READ_PATH_ABSENT, stopped as EVIDENCE_MALFORMED before any comparison |

What each answer changes, computed for EMS-CTRL-079:

| Answer | Criterion gate code | Fixture-evaluable | Derivation reason |
|---|---|---|---|
| Admit as proposed, every value ruled | no stop | true | FIXTURE_EVALUABLE_UNDER_RULING |
| Do not admit | CRITERION_NOT_ADMITTED | false | CRITERION_NOT_ADMITTED |
| Not ruling now | CRITERION_NOT_DEVELOPER_RULED | false | CRITERION_NOT_DEVELOPER_RULED |

## REVIEW_COUNT_010

- Supplies: the value REVIEW_COUNT for EMS-CTRL-010, Pull Request Review.
- Read by the control, quoted from the design record: required_pull_request_reviews.required_approving_review_count
- The design record lists REVIEW_COUNT as unruled: yes.
- Offered options, in order: `1`, `2`, `3`, `Not ruling now`.
- Used only if CRITERION_010 is admitted.
- While unruled, with CRITERION_010 admitted, EMS-CTRL-010 emits UNSUPPORTED with THRESHOLD_NOT_DEVELOPER_RULED.
- Asked in call 5.

## REVIEW_COUNT_039

- Supplies: the value REVIEW_COUNT for EMS-CTRL-039, Release Approval Workflow.
- Read by the control, quoted from the design record: environments[].protection_rules[].reviewers
- The design record lists REVIEW_COUNT as unruled: yes.
- Offered options, in order: `1`, `2`, `3`, `Not ruling now`.
- Used only if CRITERION_039 is admitted.
- While unruled, with CRITERION_039 admitted, EMS-CTRL-039 emits UNSUPPORTED with THRESHOLD_NOT_DEVELOPER_RULED.
- Each reviewers entry is counted once, a repeated entry included. A reviewers member that is not an object carrying a reviewer object, a reviewers value that is not a list, a rule that is not an object, or a protection_rules value that is not a list is refused (READ_PATH_ABSENT, stopped as EVIDENCE_MALFORMED).
- Asked in call 5.

## TAG_PATTERN_013

- Supplies: the value TAG_PATTERN for EMS-CTRL-013, Protected Release Tags.
- Read by the control, quoted from the design record: rulesets[].target and rulesets[].conditions.ref_name.include
- The design record lists TAG_PATTERN as unruled: yes.
- Offered options, in order: `refs/tags/*`, `refs/tags/v*`, `~ALL`, `Not ruling now`.
- Used only if CRITERION_013 is admitted.
- While unruled, with CRITERION_013 admitted, EMS-CTRL-013 emits UNSUPPORTED with THRESHOLD_NOT_DEVELOPER_RULED.
- Asked in call 5.

## SAMPLE_SIZE_014

- Supplies: the value SAMPLE_SIZE for EMS-CTRL-014, Mandatory Issue Linkage.
- Read by the control, quoted from the design record: closingIssuesReferences.totalCount over a pull request sample
- The design record lists SAMPLE_SIZE as unruled: yes.
- Offered options, in order: `5`, `10`, `25`, `Not ruling now`.
- Used only if CRITERION_014 is admitted.
- While unruled, with CRITERION_014 admitted, EMS-CTRL-014 emits UNSUPPORTED with THRESHOLD_NOT_DEVELOPER_RULED.
- Asked in call 5.

## LINK_MINIMUM_014

- Supplies: the value LINK_MINIMUM for EMS-CTRL-014, Mandatory Issue Linkage.
- Read by the control, quoted from the design record: closingIssuesReferences.totalCount over a pull request sample
- The design record lists LINK_MINIMUM as unruled: no.
- Offered options, in order: `1`, `2`, `Not ruling now`.
- Used only if CRITERION_014 is admitted.
- While unruled, with CRITERION_014 admitted, EMS-CTRL-014 emits UNSUPPORTED with THRESHOLD_NOT_DEVELOPER_RULED.
- Asked in call 6.

## READING_013

- Supplies: the value AGGREGATION for EMS-CTRL-013, Protected Release Tags.
- Read by the control, quoted from the design record: rulesets[].target and rulesets[].conditions.ref_name.include
- The design record lists AGGREGATION as unruled: no.
- Offered options, in order: `Every entry`, `Any entry`, `Not ruling now`.
- Used only if CRITERION_013 is admitted.
- While unruled, with CRITERION_013 admitted, EMS-CTRL-013 emits UNSUPPORTED with READING_NOT_DEVELOPER_RULED.
- A tag-target ruleset whose include list is absent, empty, not a list, or holds a member that is not a non-empty string is refused under both options (READ_PATH_ABSENT, stopped as EVIDENCE_MALFORMED); it is never dropped.
- With no tag-target ruleset the member list is empty and the aggregate is MISMATCH under EVERY and under ANY.
- Asked in call 6.

## READING_014

- Supplies: the value AGGREGATION for EMS-CTRL-014, Mandatory Issue Linkage.
- Read by the control, quoted from the design record: closingIssuesReferences.totalCount over a pull request sample
- The design record lists AGGREGATION as unruled: no.
- Offered options, in order: `Every pull request`, `Any pull request`, `Not ruling now`.
- Used only if CRITERION_014 is admitted.
- While unruled, with CRITERION_014 admitted, EMS-CTRL-014 emits UNSUPPORTED with READING_NOT_DEVELOPER_RULED.
- A recorded sample shorter than the ruled size, an empty one included, stops at EVIDENCE_INSUFFICIENT before any comparison, for every offered SAMPLE_SIZE_014 value (5, 10, 25); no comparison runs over an empty sample.
- Asked in call 6.

## READING_039

- Supplies: the value AGGREGATION for EMS-CTRL-039, Release Approval Workflow.
- Read by the control, quoted from the design record: environments[].protection_rules[].reviewers
- The design record lists AGGREGATION as unruled: no.
- Offered options, in order: `Every environment`, `Any environment`, `Not ruling now`.
- Used only if CRITERION_039 is admitted.
- While unruled, with CRITERION_039 admitted, EMS-CTRL-039 emits UNSUPPORTED with READING_NOT_DEVELOPER_RULED.
- Asked in call 6.

## PATTERN_042

- Supplies: the value PATTERN for EMS-CTRL-042, IaC Security Scanning.
- Read by the control, quoted from the design record: workflow file text at the pinned SHA
- The design record lists PATTERN as unruled: no.
- Offered options, in order: `checkov`, `tfsec`, `trivy`, `Not ruling now`.
- Used only if CRITERION_042 is admitted.
- While unruled, with CRITERION_042 admitted, EMS-CTRL-042 emits UNSUPPORTED with PATTERN_NOT_DEVELOPER_RULED.
- Asked in call 7.

## Questions as they will be asked

### CRITERION_009

Header: CTRL-009
Ask call: 1

Question: CRITERION_009 (D36-02): Is the proposed criterion for EMS-CTRL-009 admitted? Proposal: Administrator enforcement is observed as enabled on the default branch. Comparison: FIELD_EQUALS on enforce_admins.enabled, expected true, read as the JSON boolean true. 36-REVIEW-PACKET.md § CRITERION_009 states how Hayes reads it, the evidence slots it needs and what each answer changes. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the item stays not ruled.

- `Admit as proposed`: EMS-CTRL-009's proposed criterion is admitted as the packet reads it.
- `Do not admit`: EMS-CTRL-009's proposed criterion is not admitted.
- `Not ruling now`: CRITERION_009 is recorded as NOT_RULED and listed open.

### CRITERION_010

Header: CTRL-010
Ask call: 1

Question: CRITERION_010 (D36-02): Is the proposed criterion for EMS-CTRL-010 admitted? Proposal: The review count is compared to a threshold the developer has not ruled. Comparison: FIELD_AT_LEAST on required_pull_request_reviews.required_approving_review_count, at least the value asked separately as REVIEW_COUNT_010. 36-REVIEW-PACKET.md § CRITERION_010 states how Hayes reads it, the evidence slots it needs and what each answer changes. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the item stays not ruled.

- `Admit as proposed`: EMS-CTRL-010's proposed criterion is admitted as the packet reads it.
- `Do not admit`: EMS-CTRL-010's proposed criterion is not admitted.
- `Not ruling now`: CRITERION_010 is recorded as NOT_RULED and listed open.

### CRITERION_011

Header: CTRL-011
Ask call: 1

Question: CRITERION_011 (D36-02): Is the proposed criterion for EMS-CTRL-011 admitted? Proposal: A CODEOWNERS file is observed; presence alone is bound to that fact. Comparison: ARTIFACT_PRESENT on CODEOWNERS blob path at the pinned SHA, presence only; a match routes to human review and never to PASS (PRESENCE_ONLY ruling). 36-REVIEW-PACKET.md § CRITERION_011 states how Hayes reads it, the evidence slots it needs and what each answer changes. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the item stays not ruled.

- `Admit as proposed`: EMS-CTRL-011's proposed criterion is admitted as the packet reads it.
- `Do not admit`: EMS-CTRL-011's proposed criterion is not admitted.
- `Not ruling now`: CRITERION_011 is recorded as NOT_RULED and listed open.

### CRITERION_012

Header: CTRL-012
Ask call: 1

Question: CRITERION_012 (D36-02): Is the proposed criterion for EMS-CTRL-012 admitted? Proposal: Required signatures are observed as enabled on the default branch. Comparison: FIELD_EQUALS on required_signatures.enabled, expected true, read as the JSON boolean true. 36-REVIEW-PACKET.md § CRITERION_012 states how Hayes reads it, the evidence slots it needs and what each answer changes. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the item stays not ruled.

- `Admit as proposed`: EMS-CTRL-012's proposed criterion is admitted as the packet reads it.
- `Do not admit`: EMS-CTRL-012's proposed criterion is not admitted.
- `Not ruling now`: CRITERION_012 is recorded as NOT_RULED and listed open.

### CRITERION_013

Header: CTRL-013
Ask call: 2

Question: CRITERION_013 (D36-02): Is the proposed criterion for EMS-CTRL-013 admitted? Proposal: Ruleset tag patterns are compared to a set the developer has not ruled. Comparison: FIELD_IN_SET on rulesets[].target and rulesets[].conditions.ref_name.include, in the set asked separately as TAG_PATTERN_013 and READING_013. 36-REVIEW-PACKET.md § CRITERION_013 states how Hayes reads it, the evidence slots it needs and what each answer changes. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the item stays not ruled.

- `Admit as proposed`: EMS-CTRL-013's proposed criterion is admitted as the packet reads it.
- `Do not admit`: EMS-CTRL-013's proposed criterion is not admitted.
- `Not ruling now`: CRITERION_013 is recorded as NOT_RULED and listed open.

### CRITERION_014

Header: CTRL-014
Ask call: 2

Question: CRITERION_014 (D36-02): Is the proposed criterion for EMS-CTRL-014 admitted? Proposal: Linkage is compared over a sample size the developer has not ruled. Comparison: FIELD_AT_LEAST on closingIssuesReferences.totalCount over a pull request sample, at least the value asked separately as SAMPLE_SIZE_014, LINK_MINIMUM_014 and READING_014. 36-REVIEW-PACKET.md § CRITERION_014 states how Hayes reads it, the evidence slots it needs and what each answer changes. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the item stays not ruled.

- `Admit as proposed`: EMS-CTRL-014's proposed criterion is admitted as the packet reads it.
- `Do not admit`: EMS-CTRL-014's proposed criterion is not admitted.
- `Not ruling now`: CRITERION_014 is recorded as NOT_RULED and listed open.

### CRITERION_015

Header: CTRL-015
Ask call: 2

Question: CRITERION_015 (D36-02): Is the proposed criterion for EMS-CTRL-015 admitted? Proposal: The repository is observed as marked a template; no wider meaning. Comparison: FIELD_EQUALS on is_template, expected true, read as the JSON boolean true. 36-REVIEW-PACKET.md § CRITERION_015 states how Hayes reads it, the evidence slots it needs and what each answer changes. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the item stays not ruled.

- `Admit as proposed`: EMS-CTRL-015's proposed criterion is admitted as the packet reads it.
- `Do not admit`: EMS-CTRL-015's proposed criterion is not admitted.
- `Not ruling now`: CRITERION_015 is recorded as NOT_RULED and listed open.

### CRITERION_017

Header: CTRL-017
Ask call: 2

Question: CRITERION_017 (D36-02): Is the proposed criterion for EMS-CTRL-017 admitted? Proposal: A standard document is observed; its content adequacy is not judged. Comparison: ARTIFACT_PRESENT on declared standard document path at the pinned SHA, presence only; a match routes to human review and never to PASS (PRESENCE_ONLY ruling). 36-REVIEW-PACKET.md § CRITERION_017 states how Hayes reads it, the evidence slots it needs and what each answer changes. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the item stays not ruled.

- `Admit as proposed`: EMS-CTRL-017's proposed criterion is admitted as the packet reads it.
- `Do not admit`: EMS-CTRL-017's proposed criterion is not admitted.
- `Not ruling now`: CRITERION_017 is recorded as NOT_RULED and listed open.

### CRITERION_018

Header: CTRL-018
Ask call: 3

Question: CRITERION_018 (D36-02): Is the proposed criterion for EMS-CTRL-018 admitted? Proposal: Secret scanning is observed as enabled; an absent block is a read error. Comparison: FIELD_EQUALS on security_and_analysis.secret_scanning.status, expected enabled, read as the JSON string enabled. 36-REVIEW-PACKET.md § CRITERION_018 states how Hayes reads it, the evidence slots it needs and what each answer changes. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the item stays not ruled.

- `Admit as proposed`: EMS-CTRL-018's proposed criterion is admitted as the packet reads it.
- `Do not admit`: EMS-CTRL-018's proposed criterion is not admitted.
- `Not ruling now`: CRITERION_018 is recorded as NOT_RULED and listed open.

### CRITERION_019

Header: CTRL-019
Ask call: 3

Question: CRITERION_019 (D36-02): Is the proposed criterion for EMS-CTRL-019 admitted? Proposal: Vulnerability alerts are observed as enabled by the endpoint status. Comparison: FIELD_EQUALS on HTTP status of the vulnerability-alerts endpoint, expected 204, read as the JSON integer 204. 36-REVIEW-PACKET.md § CRITERION_019 states how Hayes reads it, the evidence slots it needs and what each answer changes. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the item stays not ruled.

- `Admit as proposed`: EMS-CTRL-019's proposed criterion is admitted as the packet reads it.
- `Do not admit`: EMS-CTRL-019's proposed criterion is not admitted.
- `Not ruling now`: CRITERION_019 is recorded as NOT_RULED and listed open.

### CRITERION_020

Header: CTRL-020
Ask call: 3

Question: CRITERION_020 (D36-02): Is the proposed criterion for EMS-CTRL-020 admitted? Proposal: A license is observed as declared; compatibility is not judged. Comparison: ARTIFACT_PRESENT on license.spdx_id, presence only; a match routes to human review and never to PASS (PRESENCE_ONLY ruling). 36-REVIEW-PACKET.md § CRITERION_020 states how Hayes reads it, the evidence slots it needs and what each answer changes. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the item stays not ruled.

- `Admit as proposed`: EMS-CTRL-020's proposed criterion is admitted as the packet reads it.
- `Do not admit`: EMS-CTRL-020's proposed criterion is not admitted.
- `Not ruling now`: CRITERION_020 is recorded as NOT_RULED and listed open.

### CRITERION_021

Header: CTRL-021
Ask call: 3

Question: CRITERION_021 (D36-02): Is the proposed criterion for EMS-CTRL-021 admitted? Proposal: A graph-derived SBOM is observed; it is not project SBOM generation. Comparison: ARTIFACT_PRESENT on sbom.packages, presence only; a match routes to human review and never to PASS (PRESENCE_ONLY ruling). 36-REVIEW-PACKET.md § CRITERION_021 states how Hayes reads it, the evidence slots it needs and what each answer changes. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the item stays not ruled.

- `Admit as proposed`: EMS-CTRL-021's proposed criterion is admitted as the packet reads it.
- `Do not admit`: EMS-CTRL-021's proposed criterion is not admitted.
- `Not ruling now`: CRITERION_021 is recorded as NOT_RULED and listed open.

### CRITERION_022

Header: CTRL-022
Ask call: 4

Question: CRITERION_022 (D36-02): Is the proposed criterion for EMS-CTRL-022 admitted? Proposal: Security updates are observed as enabled; triage is not observable. Comparison: FIELD_EQUALS on security_and_analysis.dependabot_security_updates.status, expected enabled, read as the JSON string enabled. 36-REVIEW-PACKET.md § CRITERION_022 states how Hayes reads it, the evidence slots it needs and what each answer changes. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the item stays not ruled.

- `Admit as proposed`: EMS-CTRL-022's proposed criterion is admitted as the packet reads it.
- `Do not admit`: EMS-CTRL-022's proposed criterion is not admitted.
- `Not ruling now`: CRITERION_022 is recorded as NOT_RULED and listed open.

### CRITERION_039

Header: CTRL-039
Ask call: 4

Question: CRITERION_039 (D36-02): Is the proposed criterion for EMS-CTRL-039 admitted? Proposal: Environment reviewers are compared to an unruled count. Comparison: FIELD_AT_LEAST on environments[].protection_rules[].reviewers, at least the value asked separately as REVIEW_COUNT_039 and READING_039. 36-REVIEW-PACKET.md § CRITERION_039 states how Hayes reads it, the evidence slots it needs and what each answer changes. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the item stays not ruled.

- `Admit as proposed`: EMS-CTRL-039's proposed criterion is admitted as the packet reads it.
- `Do not admit`: EMS-CTRL-039's proposed criterion is not admitted.
- `Not ruling now`: CRITERION_039 is recorded as NOT_RULED and listed open.

### CRITERION_042

Header: CTRL-042
Ask call: 4

Question: CRITERION_042 (D36-02): Is the proposed criterion for EMS-CTRL-042 admitted? Proposal: A scanner name is observed in workflow text; only presence is read. Comparison: TEXT_PATTERN_PRESENT on workflow file text at the pinned SHA, presence of a literal asked separately as PATTERN_042; a match routes to human review and never to PASS (PRESENCE_ONLY ruling). 36-REVIEW-PACKET.md § CRITERION_042 states how Hayes reads it, the evidence slots it needs and what each answer changes. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the item stays not ruled.

- `Admit as proposed`: EMS-CTRL-042's proposed criterion is admitted as the packet reads it.
- `Do not admit`: EMS-CTRL-042's proposed criterion is not admitted.
- `Not ruling now`: CRITERION_042 is recorded as NOT_RULED and listed open.

### CRITERION_079

Header: CTRL-079
Ask call: 4

Question: CRITERION_079 (D36-02): Is the proposed criterion for EMS-CTRL-079 admitted? Proposal: Health files are observed; a review is a human act and is not read. Comparison: ARTIFACT_PRESENT on files.readme and files.security, presence only; a match routes to human review and never to PASS (PRESENCE_ONLY ruling). 36-REVIEW-PACKET.md § CRITERION_079 states how Hayes reads it, the evidence slots it needs and what each answer changes. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the item stays not ruled.

- `Admit as proposed`: EMS-CTRL-079's proposed criterion is admitted as the packet reads it.
- `Do not admit`: EMS-CTRL-079's proposed criterion is not admitted.
- `Not ruling now`: CRITERION_079 is recorded as NOT_RULED and listed open.

### REVIEW_COUNT_010

Header: Count 010
Ask call: 5

Question: REVIEW_COUNT_010 (D36-03): What minimum required_approving_review_count must EMS-CTRL-010's branch protection reply show? This value is used only if CRITERION_010 is admitted; while it is not ruled, EMS-CTRL-010 emits UNSUPPORTED with THRESHOLD_NOT_DEVELOPER_RULED. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the item stays not ruled.

- `1`: The minimum is 1.
- `2`: The minimum is 2.
- `3`: The minimum is 3.
- `Not ruling now`: REVIEW_COUNT_010 is recorded as NOT_RULED and listed open.

### REVIEW_COUNT_039

Header: Count 039
Ask call: 5

Question: REVIEW_COUNT_039 (D36-03): What minimum reviewer count must an environment show for EMS-CTRL-039? An environment's count is the number of reviewers entries across its protection_rules. This value is used only if CRITERION_039 is admitted; while it is not ruled, EMS-CTRL-039 emits UNSUPPORTED with THRESHOLD_NOT_DEVELOPER_RULED. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the item stays not ruled.

- `1`: The minimum is 1.
- `2`: The minimum is 2.
- `3`: The minimum is 3.
- `Not ruling now`: REVIEW_COUNT_039 is recorded as NOT_RULED and listed open.

### TAG_PATTERN_013

Header: Tag 013
Ask call: 5

Question: TAG_PATTERN_013 (D36-03): Which tag pattern must EMS-CTRL-013's tag-target rulesets name? Each conditions.ref_name.include entry of a ruleset whose target is tag is compared with the ruled pattern as an exact string; READING_013 asks how the entries combine. This value is used only if CRITERION_013 is admitted; while it is not ruled, EMS-CTRL-013 emits UNSUPPORTED with THRESHOLD_NOT_DEVELOPER_RULED. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the item stays not ruled.

- `refs/tags/*`: The ruled pattern is refs/tags/*.
- `refs/tags/v*`: The ruled pattern is refs/tags/v*.
- `~ALL`: The ruled pattern is ~ALL.
- `Not ruling now`: TAG_PATTERN_013 is recorded as NOT_RULED and listed open.

### SAMPLE_SIZE_014

Header: Sample 014
Ask call: 5

Question: SAMPLE_SIZE_014 (D36-03): How many pull requests form EMS-CTRL-014's sample? The first N pull request nodes of the recorded reply are taken in recorded order; fewer than N recorded is EVIDENCE_INSUFFICIENT. This value is used only if CRITERION_014 is admitted; while it is not ruled, EMS-CTRL-014 emits UNSUPPORTED with THRESHOLD_NOT_DEVELOPER_RULED. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the item stays not ruled.

- `5`: The sample is the first 5 pull requests.
- `10`: The sample is the first 10 pull requests.
- `25`: The sample is the first 25 pull requests.
- `Not ruling now`: SAMPLE_SIZE_014 is recorded as NOT_RULED and listed open.

### LINK_MINIMUM_014

Header: Link 014
Ask call: 6

Question: LINK_MINIMUM_014 (Open Question 3): What minimum closingIssuesReferences.totalCount must a sampled pull request show for EMS-CTRL-014? The design record lists only SAMPLE_SIZE as unruled, but the comparison also needs this value. It is used only if CRITERION_014 is admitted; while it is not ruled, EMS-CTRL-014 emits UNSUPPORTED with THRESHOLD_NOT_DEVELOPER_RULED. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the item stays not ruled.

- `1`: The minimum is 1.
- `2`: The minimum is 2.
- `Not ruling now`: LINK_MINIMUM_014 is recorded as NOT_RULED and listed open.

### READING_013

Header: Reading 013
Ask call: 6

Question: READING_013 (Open Question 3): How do the include entries of EMS-CTRL-013's tag-target rulesets combine? The design record states no rule. With no tag-target ruleset the comparison does not match under either option. Used only if CRITERION_013 is admitted; while it is not ruled, EMS-CTRL-013 emits UNSUPPORTED with READING_NOT_DEVELOPER_RULED. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the item stays not ruled.

- `Every entry`: Every include entry of every tag-target ruleset must equal the ruled pattern.
- `Any entry`: At least one include entry of a tag-target ruleset must equal the ruled pattern.
- `Not ruling now`: READING_013 is recorded as NOT_RULED and listed open.

### READING_014

Header: Reading 014
Ask call: 6

Question: READING_014 (Open Question 3): How do the sampled pull requests of EMS-CTRL-014 combine? The design record states no rule. With an empty sample the comparison does not match under either option. Used only if CRITERION_014 is admitted; while it is not ruled, EMS-CTRL-014 emits UNSUPPORTED with READING_NOT_DEVELOPER_RULED. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the item stays not ruled.

- `Every pull request`: Every sampled pull request must meet LINK_MINIMUM_014.
- `Any pull request`: At least one sampled pull request must meet LINK_MINIMUM_014.
- `Not ruling now`: READING_014 is recorded as NOT_RULED and listed open.

### READING_039

Header: Reading 039
Ask call: 6

Question: READING_039 (Open Question 3): How do the environments of EMS-CTRL-039 combine? The design record states no rule. With no environment the comparison does not match under either option. Used only if CRITERION_039 is admitted; while it is not ruled, EMS-CTRL-039 emits UNSUPPORTED with READING_NOT_DEVELOPER_RULED. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the item stays not ruled.

- `Every environment`: Every environment must meet REVIEW_COUNT_039.
- `Any environment`: At least one environment must meet REVIEW_COUNT_039.
- `Not ruling now`: READING_039 is recorded as NOT_RULED and listed open.

### PATTERN_042

Header: Pattern 042
Ask call: 7

Question: PATTERN_042 (Open Question 3): Which literal must EMS-CTRL-042's workflow text contain? The design record's expected value, infrastructure scanner name, is a description, not a literal. The ruled literal is matched as an exact, case-sensitive substring. Used only if CRITERION_042 is admitted; while it is not ruled, EMS-CTRL-042 emits UNSUPPORTED with PATTERN_NOT_DEVELOPER_RULED. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the item stays not ruled.

- `checkov`: The literal is checkov.
- `tfsec`: The literal is tfsec.
- `trivy`: The literal is trivy.
- `Not ruling now`: PATTERN_042 is recorded as NOT_RULED and listed open.
