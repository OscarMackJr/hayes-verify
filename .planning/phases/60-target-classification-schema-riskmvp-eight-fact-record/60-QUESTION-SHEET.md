# Phase 60 -- EFACT-02 question sheet (generated; rules on nothing)

Written by `render_question_sheet` in `tests/test_ems_v2_target_questions.py` from `docs/ems_v2/ems_v2_applicability_authority_2_0_3.json`. The orchestrator passes each section's strings to AskUserQuestion unchanged: one call per fact, multiSelect false, exactly these three options in this order, none marked as recommended. A free-text answer is recorded as a finding and sets no state (D60-05).

## F60-01 -- production

- header: Fact 1 of 8
- question: `production` for RiskMVP (https://github.com/oscarmackjr-twg/RiskMVP at 42aa362c76980a934fbaa470e603b48c7ef4b0b7). v2 definition (field_definitions, verbatim): "KNOWN_TRUE asserts that the target is used as, or supports, a production system, so production-data, recovery and release controls are in play." Published v2 rules that name this fact: EMS-CTRL-030 Disaster Recovery Testing, EMS-CTRL-039 Release Approval Workflow. Each option gives the result the v2 resolution table assigns. Each of the 80 v2 controls states (verbatim) `classification_prerequisites`: `production`, `internet_exposed`, `contains_customer_data`, `ai_enabled`, `owner`, `tier`, `service_criticality`, `data_classification` and `classification_unknown_treatment`: `APPLICABILITY_UNRESOLVED`; the options are derived from the v2 resolution table only. Which state is this fact for RiskMVP?
- multiSelect: false
- option 1 label: KNOWN_TRUE
- option 1 description: v2 resolution table: EMS-CTRL-030 Disaster Recovery Testing becomes APPLICABLE; EMS-CTRL-039 Release Approval Workflow becomes APPLICABLE.
- option 2 label: KNOWN_FALSE
- option 2 description: v2 resolution table: EMS-CTRL-030 Disaster Recovery Testing becomes NOT_APPLICABLE; EMS-CTRL-039 Release Approval Workflow becomes NOT_APPLICABLE.
- option 3 label: UNKNOWN
- option 3 description: v2 resolution table: EMS-CTRL-030 Disaster Recovery Testing becomes APPLICABILITY_UNRESOLVED; EMS-CTRL-039 Release Approval Workflow becomes APPLICABILITY_UNRESOLVED.

## F60-02 -- internet_exposed

- header: Fact 2 of 8
- question: `internet_exposed` for RiskMVP (https://github.com/oscarmackjr-twg/RiskMVP at 42aa362c76980a934fbaa470e603b48c7ef4b0b7). v2 definition (field_definitions, verbatim): "KNOWN_TRUE asserts that the target, or a service it provides, is reachable from the public internet." No published v2 rule names this fact, so in the v2 resolution table no control's result changes with its state. Each of the 80 v2 controls states (verbatim) `classification_prerequisites`: `production`, `internet_exposed`, `contains_customer_data`, `ai_enabled`, `owner`, `tier`, `service_criticality`, `data_classification` and `classification_unknown_treatment`: `APPLICABILITY_UNRESOLVED`; the options are derived from the v2 resolution table only. Which state is this fact for RiskMVP?
- multiSelect: false
- option 1 label: KNOWN_TRUE
- option 1 description: v2 resolution table: no control's result changes, as no published v2 rule names this fact.
- option 2 label: KNOWN_FALSE
- option 2 description: v2 resolution table: no control's result changes, as no published v2 rule names this fact.
- option 3 label: UNKNOWN
- option 3 description: v2 resolution table: no control's result changes, as no published v2 rule names this fact.

## F60-03 -- contains_customer_data

- header: Fact 3 of 8
- question: `contains_customer_data` for RiskMVP (https://github.com/oscarmackjr-twg/RiskMVP at 42aa362c76980a934fbaa470e603b48c7ef4b0b7). v2 definition (field_definitions, verbatim): "KNOWN_TRUE asserts that the target holds or processes customer data." No published v2 rule names this fact, so in the v2 resolution table no control's result changes with its state. Each of the 80 v2 controls states (verbatim) `classification_prerequisites`: `production`, `internet_exposed`, `contains_customer_data`, `ai_enabled`, `owner`, `tier`, `service_criticality`, `data_classification` and `classification_unknown_treatment`: `APPLICABILITY_UNRESOLVED`; the options are derived from the v2 resolution table only. Which state is this fact for RiskMVP?
- multiSelect: false
- option 1 label: KNOWN_TRUE
- option 1 description: v2 resolution table: no control's result changes, as no published v2 rule names this fact.
- option 2 label: KNOWN_FALSE
- option 2 description: v2 resolution table: no control's result changes, as no published v2 rule names this fact.
- option 3 label: UNKNOWN
- option 3 description: v2 resolution table: no control's result changes, as no published v2 rule names this fact.

## F60-04 -- ai_enabled

- header: Fact 4 of 8
- question: `ai_enabled` for RiskMVP (https://github.com/oscarmackjr-twg/RiskMVP at 42aa362c76980a934fbaa470e603b48c7ef4b0b7). v2 definition (field_definitions, verbatim): "KNOWN_TRUE asserts that the target includes or uses AI capabilities, so AI-specific controls apply to it." Published v2 rules that name this fact: EMS-CTRL-052 AI Attribution. Each option gives the result the v2 resolution table assigns. Each of the 80 v2 controls states (verbatim) `classification_prerequisites`: `production`, `internet_exposed`, `contains_customer_data`, `ai_enabled`, `owner`, `tier`, `service_criticality`, `data_classification` and `classification_unknown_treatment`: `APPLICABILITY_UNRESOLVED`; the options are derived from the v2 resolution table only. Which state is this fact for RiskMVP?
- multiSelect: false
- option 1 label: KNOWN_TRUE
- option 1 description: v2 resolution table: EMS-CTRL-052 AI Attribution becomes APPLICABLE.
- option 2 label: KNOWN_FALSE
- option 2 description: v2 resolution table: EMS-CTRL-052 AI Attribution becomes NOT_APPLICABLE.
- option 3 label: UNKNOWN
- option 3 description: v2 resolution table: EMS-CTRL-052 AI Attribution becomes APPLICABILITY_UNRESOLVED.

## F60-05 -- owner

- header: Fact 5 of 8
- question: `owner` for RiskMVP (https://github.com/oscarmackjr-twg/RiskMVP at 42aa362c76980a934fbaa470e603b48c7ef4b0b7). v2 defines no meaning for this field (it has no entry in field_definitions). v2 states (fields_not_usable_in_rules_statement, verbatim): "owner, tier, service_criticality and data_classification are declared classification fields that are not usable in rules in this version." No published v2 rule names this fact, so in the v2 resolution table no control's result changes with its state. Each of the 80 v2 controls states (verbatim) `classification_prerequisites`: `production`, `internet_exposed`, `contains_customer_data`, `ai_enabled`, `owner`, `tier`, `service_criticality`, `data_classification` and `classification_unknown_treatment`: `APPLICABILITY_UNRESOLVED`; the options are derived from the v2 resolution table only. Which state is this fact for RiskMVP?
- multiSelect: false
- option 1 label: KNOWN_TRUE
- option 1 description: v2 resolution table: no control's result changes, as no published v2 rule names this fact.
- option 2 label: KNOWN_FALSE
- option 2 description: v2 resolution table: no control's result changes, as no published v2 rule names this fact.
- option 3 label: UNKNOWN
- option 3 description: v2 resolution table: no control's result changes, as no published v2 rule names this fact.

## F60-06 -- tier

- header: Fact 6 of 8
- question: `tier` for RiskMVP (https://github.com/oscarmackjr-twg/RiskMVP at 42aa362c76980a934fbaa470e603b48c7ef4b0b7). v2 defines no meaning for this field (it has no entry in field_definitions). v2 states (fields_not_usable_in_rules_statement, verbatim): "owner, tier, service_criticality and data_classification are declared classification fields that are not usable in rules in this version." No published v2 rule names this fact, so in the v2 resolution table no control's result changes with its state. Each of the 80 v2 controls states (verbatim) `classification_prerequisites`: `production`, `internet_exposed`, `contains_customer_data`, `ai_enabled`, `owner`, `tier`, `service_criticality`, `data_classification` and `classification_unknown_treatment`: `APPLICABILITY_UNRESOLVED`; the options are derived from the v2 resolution table only. Which state is this fact for RiskMVP?
- multiSelect: false
- option 1 label: KNOWN_TRUE
- option 1 description: v2 resolution table: no control's result changes, as no published v2 rule names this fact.
- option 2 label: KNOWN_FALSE
- option 2 description: v2 resolution table: no control's result changes, as no published v2 rule names this fact.
- option 3 label: UNKNOWN
- option 3 description: v2 resolution table: no control's result changes, as no published v2 rule names this fact.

## F60-07 -- service_criticality

- header: Fact 7 of 8
- question: `service_criticality` for RiskMVP (https://github.com/oscarmackjr-twg/RiskMVP at 42aa362c76980a934fbaa470e603b48c7ef4b0b7). v2 defines no meaning for this field (it has no entry in field_definitions). v2 states (fields_not_usable_in_rules_statement, verbatim): "owner, tier, service_criticality and data_classification are declared classification fields that are not usable in rules in this version." No published v2 rule names this fact, so in the v2 resolution table no control's result changes with its state. Each of the 80 v2 controls states (verbatim) `classification_prerequisites`: `production`, `internet_exposed`, `contains_customer_data`, `ai_enabled`, `owner`, `tier`, `service_criticality`, `data_classification` and `classification_unknown_treatment`: `APPLICABILITY_UNRESOLVED`; the options are derived from the v2 resolution table only. Which state is this fact for RiskMVP?
- multiSelect: false
- option 1 label: KNOWN_TRUE
- option 1 description: v2 resolution table: no control's result changes, as no published v2 rule names this fact.
- option 2 label: KNOWN_FALSE
- option 2 description: v2 resolution table: no control's result changes, as no published v2 rule names this fact.
- option 3 label: UNKNOWN
- option 3 description: v2 resolution table: no control's result changes, as no published v2 rule names this fact.

## F60-08 -- data_classification

- header: Fact 8 of 8
- question: `data_classification` for RiskMVP (https://github.com/oscarmackjr-twg/RiskMVP at 42aa362c76980a934fbaa470e603b48c7ef4b0b7). v2 defines no meaning for this field (it has no entry in field_definitions). v2 states (fields_not_usable_in_rules_statement, verbatim): "owner, tier, service_criticality and data_classification are declared classification fields that are not usable in rules in this version." No published v2 rule names this fact, so in the v2 resolution table no control's result changes with its state. Each of the 80 v2 controls states (verbatim) `classification_prerequisites`: `production`, `internet_exposed`, `contains_customer_data`, `ai_enabled`, `owner`, `tier`, `service_criticality`, `data_classification` and `classification_unknown_treatment`: `APPLICABILITY_UNRESOLVED`; the options are derived from the v2 resolution table only. Which state is this fact for RiskMVP?
- multiSelect: false
- option 1 label: KNOWN_TRUE
- option 1 description: v2 resolution table: no control's result changes, as no published v2 rule names this fact.
- option 2 label: KNOWN_FALSE
- option 2 description: v2 resolution table: no control's result changes, as no published v2 rule names this fact.
- option 3 label: UNKNOWN
- option 3 description: v2 resolution table: no control's result changes, as no published v2 rule names this fact.
