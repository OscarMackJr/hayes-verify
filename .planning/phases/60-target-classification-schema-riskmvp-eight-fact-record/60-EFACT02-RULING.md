# Phase 60 -- EFACT-02 ruling record: the eight classification facts of RiskMVP

## What this record is

Target: https://github.com/oscarmackjr-twg/RiskMVP at 42aa362c76980a934fbaa470e603b48c7ef4b0b7. Each value is the developer's, given one fact at a time through the orchestrator's own AskUserQuestion at the blocking checkpoint of plan 60-06 (D60-04, D60-05), which is never auto-approved and never satisfied by agent-authored text. A section that reads NOT YET ASKED and NOT YET RULED has not been performed. A partial ruling fills only the facts it names (D60-09). A free-text answer is recorded verbatim under Findings and sets no state; no agent maps it to a state. The sections are filled by record_answer in tests/test_ems_v2_target_classification.py from 60-QUESTION-SHEET.md.

## F60-01 -- production

**Fact:** `production`
**Header as asked:** Fact 1 of 8
**Question as asked:** `production` for RiskMVP (https://github.com/oscarmackjr-twg/RiskMVP at 42aa362c76980a934fbaa470e603b48c7ef4b0b7). v2 definition (field_definitions, verbatim): "KNOWN_TRUE asserts that the target is used as, or supports, a production system, so production-data, recovery and release controls are in play." Published v2 rules that name this fact: EMS-CTRL-030 Disaster Recovery Testing, EMS-CTRL-039 Release Approval Workflow. Each option gives the result the v2 resolution table assigns. Each of the 80 v2 controls states (verbatim) `classification_prerequisites`: `production`, `internet_exposed`, `contains_customer_data`, `ai_enabled`, `owner`, `tier`, `service_criticality`, `data_classification` and `classification_unknown_treatment`: `APPLICABILITY_UNRESOLVED`; the options are derived from the v2 resolution table only. Which state is this fact for RiskMVP?
**Options offered, in order:**
- `KNOWN_TRUE` -- "v2 resolution table: EMS-CTRL-030 Disaster Recovery Testing becomes APPLICABLE; EMS-CTRL-039 Release Approval Workflow becomes APPLICABLE."
- `KNOWN_FALSE` -- "v2 resolution table: EMS-CTRL-030 Disaster Recovery Testing becomes NOT_APPLICABLE; EMS-CTRL-039 Release Approval Workflow becomes NOT_APPLICABLE."
- `UNKNOWN` -- "v2 resolution table: EMS-CTRL-030 Disaster Recovery Testing becomes APPLICABILITY_UNRESOLVED; EMS-CTRL-039 Release Approval Workflow becomes APPLICABILITY_UNRESOLVED."
**Option selected (verbatim):** "KNOWN_TRUE"
**Free-text notes (verbatim):** none
**Asked:** Through the orchestrator's own AskUserQuestion in the main session, this fact alone, multiSelect false, no subagent between question and answer. Header, question and options: copied by apply_answer from the ask file, equal to question_for (rule R6). Selected label and notes: written by the orchestrator from the tool result and checked by apply_answer against the tool's answer string (rules T1-T3); typed text equal to a label reads as that label unless the tool result reports it as typed.

## F60-02 -- internet_exposed

**Fact:** `internet_exposed`
**Header as asked:** Fact 2 of 8
**Question as asked:** `internet_exposed` for RiskMVP (https://github.com/oscarmackjr-twg/RiskMVP at 42aa362c76980a934fbaa470e603b48c7ef4b0b7). v2 definition (field_definitions, verbatim): "KNOWN_TRUE asserts that the target, or a service it provides, is reachable from the public internet." No published v2 rule names this fact, so in the v2 resolution table no control's result changes with its state. Each of the 80 v2 controls states (verbatim) `classification_prerequisites`: `production`, `internet_exposed`, `contains_customer_data`, `ai_enabled`, `owner`, `tier`, `service_criticality`, `data_classification` and `classification_unknown_treatment`: `APPLICABILITY_UNRESOLVED`; the options are derived from the v2 resolution table only. Which state is this fact for RiskMVP?
**Options offered, in order:**
- `KNOWN_TRUE` -- "v2 resolution table: no control's result changes, as no published v2 rule names this fact."
- `KNOWN_FALSE` -- "v2 resolution table: no control's result changes, as no published v2 rule names this fact."
- `UNKNOWN` -- "v2 resolution table: no control's result changes, as no published v2 rule names this fact."
**Option selected (verbatim):** "KNOWN_TRUE"
**Free-text notes (verbatim):** none
**Asked:** Through the orchestrator's own AskUserQuestion in the main session, this fact alone, multiSelect false, no subagent between question and answer. Header, question and options: copied by apply_answer from the ask file, equal to question_for (rule R6). Selected label and notes: written by the orchestrator from the tool result and checked by apply_answer against the tool's answer string (rules T1-T3); typed text equal to a label reads as that label unless the tool result reports it as typed.

## F60-03 -- contains_customer_data

**Fact:** `contains_customer_data`
**Header as asked:** Fact 3 of 8
**Question as asked:** `contains_customer_data` for RiskMVP (https://github.com/oscarmackjr-twg/RiskMVP at 42aa362c76980a934fbaa470e603b48c7ef4b0b7). v2 definition (field_definitions, verbatim): "KNOWN_TRUE asserts that the target holds or processes customer data." No published v2 rule names this fact, so in the v2 resolution table no control's result changes with its state. Each of the 80 v2 controls states (verbatim) `classification_prerequisites`: `production`, `internet_exposed`, `contains_customer_data`, `ai_enabled`, `owner`, `tier`, `service_criticality`, `data_classification` and `classification_unknown_treatment`: `APPLICABILITY_UNRESOLVED`; the options are derived from the v2 resolution table only. Which state is this fact for RiskMVP?
**Options offered, in order:**
- `KNOWN_TRUE` -- "v2 resolution table: no control's result changes, as no published v2 rule names this fact."
- `KNOWN_FALSE` -- "v2 resolution table: no control's result changes, as no published v2 rule names this fact."
- `UNKNOWN` -- "v2 resolution table: no control's result changes, as no published v2 rule names this fact."
**Option selected (verbatim):** "KNOWN_TRUE"
**Free-text notes (verbatim):** none
**Asked:** Through the orchestrator's own AskUserQuestion in the main session, this fact alone, multiSelect false, no subagent between question and answer. Header, question and options: copied by apply_answer from the ask file, equal to question_for (rule R6). Selected label and notes: written by the orchestrator from the tool result and checked by apply_answer against the tool's answer string (rules T1-T3); typed text equal to a label reads as that label unless the tool result reports it as typed.

## F60-04 -- ai_enabled

**Fact:** `ai_enabled`
**Header as asked:** Fact 4 of 8
**Question as asked:** `ai_enabled` for RiskMVP (https://github.com/oscarmackjr-twg/RiskMVP at 42aa362c76980a934fbaa470e603b48c7ef4b0b7). v2 definition (field_definitions, verbatim): "KNOWN_TRUE asserts that the target includes or uses AI capabilities, so AI-specific controls apply to it." Published v2 rules that name this fact: EMS-CTRL-052 AI Attribution. Each option gives the result the v2 resolution table assigns. Each of the 80 v2 controls states (verbatim) `classification_prerequisites`: `production`, `internet_exposed`, `contains_customer_data`, `ai_enabled`, `owner`, `tier`, `service_criticality`, `data_classification` and `classification_unknown_treatment`: `APPLICABILITY_UNRESOLVED`; the options are derived from the v2 resolution table only. Which state is this fact for RiskMVP?
**Options offered, in order:**
- `KNOWN_TRUE` -- "v2 resolution table: EMS-CTRL-052 AI Attribution becomes APPLICABLE."
- `KNOWN_FALSE` -- "v2 resolution table: EMS-CTRL-052 AI Attribution becomes NOT_APPLICABLE."
- `UNKNOWN` -- "v2 resolution table: EMS-CTRL-052 AI Attribution becomes APPLICABILITY_UNRESOLVED."
**Option selected (verbatim):** "KNOWN_TRUE"
**Free-text notes (verbatim):** none
**Asked:** Through the orchestrator's own AskUserQuestion in the main session, this fact alone, multiSelect false, no subagent between question and answer. Header, question and options: copied by apply_answer from the ask file, equal to question_for (rule R6). Selected label and notes: written by the orchestrator from the tool result and checked by apply_answer against the tool's answer string (rules T1-T3); typed text equal to a label reads as that label unless the tool result reports it as typed.

## F60-05 -- owner

**Fact:** `owner`
**Header as asked:** Fact 5 of 8
**Question as asked:** `owner` for RiskMVP (https://github.com/oscarmackjr-twg/RiskMVP at 42aa362c76980a934fbaa470e603b48c7ef4b0b7). v2 defines no meaning for this field (it has no entry in field_definitions). v2 states (fields_not_usable_in_rules_statement, verbatim): "owner, tier, service_criticality and data_classification are declared classification fields that are not usable in rules in this version." No published v2 rule names this fact, so in the v2 resolution table no control's result changes with its state. Each of the 80 v2 controls states (verbatim) `classification_prerequisites`: `production`, `internet_exposed`, `contains_customer_data`, `ai_enabled`, `owner`, `tier`, `service_criticality`, `data_classification` and `classification_unknown_treatment`: `APPLICABILITY_UNRESOLVED`; the options are derived from the v2 resolution table only. Which state is this fact for RiskMVP?
**Options offered, in order:**
- `KNOWN_TRUE` -- "v2 resolution table: no control's result changes, as no published v2 rule names this fact."
- `KNOWN_FALSE` -- "v2 resolution table: no control's result changes, as no published v2 rule names this fact."
- `UNKNOWN` -- "v2 resolution table: no control's result changes, as no published v2 rule names this fact."
**Option selected (verbatim):** "KNOWN_TRUE"
**Free-text notes (verbatim):** none
**Asked:** Through the orchestrator's own AskUserQuestion in the main session, this fact alone, multiSelect false, no subagent between question and answer. Header, question and options: copied by apply_answer from the ask file, equal to question_for (rule R6). Selected label and notes: written by the orchestrator from the tool result and checked by apply_answer against the tool's answer string (rules T1-T3); typed text equal to a label reads as that label unless the tool result reports it as typed.

## F60-06 -- tier

**Fact:** `tier`
**Header as asked:** Fact 6 of 8
**Question as asked:** `tier` for RiskMVP (https://github.com/oscarmackjr-twg/RiskMVP at 42aa362c76980a934fbaa470e603b48c7ef4b0b7). v2 defines no meaning for this field (it has no entry in field_definitions). v2 states (fields_not_usable_in_rules_statement, verbatim): "owner, tier, service_criticality and data_classification are declared classification fields that are not usable in rules in this version." No published v2 rule names this fact, so in the v2 resolution table no control's result changes with its state. Each of the 80 v2 controls states (verbatim) `classification_prerequisites`: `production`, `internet_exposed`, `contains_customer_data`, `ai_enabled`, `owner`, `tier`, `service_criticality`, `data_classification` and `classification_unknown_treatment`: `APPLICABILITY_UNRESOLVED`; the options are derived from the v2 resolution table only. Which state is this fact for RiskMVP?
**Options offered, in order:**
- `KNOWN_TRUE` -- "v2 resolution table: no control's result changes, as no published v2 rule names this fact."
- `KNOWN_FALSE` -- "v2 resolution table: no control's result changes, as no published v2 rule names this fact."
- `UNKNOWN` -- "v2 resolution table: no control's result changes, as no published v2 rule names this fact."
**Option selected (verbatim):** "KNOWN_TRUE"
**Free-text notes (verbatim):** none
**Asked:** Through the orchestrator's own AskUserQuestion in the main session, this fact alone, multiSelect false, no subagent between question and answer. Header, question and options: copied by apply_answer from the ask file, equal to question_for (rule R6). Selected label and notes: written by the orchestrator from the tool result and checked by apply_answer against the tool's answer string (rules T1-T3); typed text equal to a label reads as that label unless the tool result reports it as typed.

## F60-07 -- service_criticality

**Fact:** `service_criticality`
**Header as asked:** Fact 7 of 8
**Question as asked:** `service_criticality` for RiskMVP (https://github.com/oscarmackjr-twg/RiskMVP at 42aa362c76980a934fbaa470e603b48c7ef4b0b7). v2 defines no meaning for this field (it has no entry in field_definitions). v2 states (fields_not_usable_in_rules_statement, verbatim): "owner, tier, service_criticality and data_classification are declared classification fields that are not usable in rules in this version." No published v2 rule names this fact, so in the v2 resolution table no control's result changes with its state. Each of the 80 v2 controls states (verbatim) `classification_prerequisites`: `production`, `internet_exposed`, `contains_customer_data`, `ai_enabled`, `owner`, `tier`, `service_criticality`, `data_classification` and `classification_unknown_treatment`: `APPLICABILITY_UNRESOLVED`; the options are derived from the v2 resolution table only. Which state is this fact for RiskMVP?
**Options offered, in order:**
- `KNOWN_TRUE` -- "v2 resolution table: no control's result changes, as no published v2 rule names this fact."
- `KNOWN_FALSE` -- "v2 resolution table: no control's result changes, as no published v2 rule names this fact."
- `UNKNOWN` -- "v2 resolution table: no control's result changes, as no published v2 rule names this fact."
**Option selected (verbatim):** "KNOWN_TRUE"
**Free-text notes (verbatim):** none
**Asked:** Through the orchestrator's own AskUserQuestion in the main session, this fact alone, multiSelect false, no subagent between question and answer. Header, question and options: copied by apply_answer from the ask file, equal to question_for (rule R6). Selected label and notes: written by the orchestrator from the tool result and checked by apply_answer against the tool's answer string (rules T1-T3); typed text equal to a label reads as that label unless the tool result reports it as typed.

## F60-08 -- data_classification

**Fact:** `data_classification`
**Header as asked:** Fact 8 of 8
**Question as asked:** `data_classification` for RiskMVP (https://github.com/oscarmackjr-twg/RiskMVP at 42aa362c76980a934fbaa470e603b48c7ef4b0b7). v2 defines no meaning for this field (it has no entry in field_definitions). v2 states (fields_not_usable_in_rules_statement, verbatim): "owner, tier, service_criticality and data_classification are declared classification fields that are not usable in rules in this version." No published v2 rule names this fact, so in the v2 resolution table no control's result changes with its state. Each of the 80 v2 controls states (verbatim) `classification_prerequisites`: `production`, `internet_exposed`, `contains_customer_data`, `ai_enabled`, `owner`, `tier`, `service_criticality`, `data_classification` and `classification_unknown_treatment`: `APPLICABILITY_UNRESOLVED`; the options are derived from the v2 resolution table only. Which state is this fact for RiskMVP?
**Options offered, in order:**
- `KNOWN_TRUE` -- "v2 resolution table: no control's result changes, as no published v2 rule names this fact."
- `KNOWN_FALSE` -- "v2 resolution table: no control's result changes, as no published v2 rule names this fact."
- `UNKNOWN` -- "v2 resolution table: no control's result changes, as no published v2 rule names this fact."
**Option selected (verbatim):** "KNOWN_TRUE"
**Free-text notes (verbatim):** none
**Asked:** Through the orchestrator's own AskUserQuestion in the main session, this fact alone, multiSelect false, no subagent between question and answer. Header, question and options: copied by apply_answer from the ask file, equal to question_for (rule R6). Selected label and notes: written by the orchestrator from the tool result and checked by apply_answer against the tool's answer string (rules T1-T3); typed text equal to a label reads as that label unless the tool result reports it as typed.

## Findings

none
