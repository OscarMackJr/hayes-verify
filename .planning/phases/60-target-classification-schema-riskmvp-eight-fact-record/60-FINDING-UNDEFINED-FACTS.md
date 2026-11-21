# Phase 60 -- D60-01 finding: four classification facts v2 does not define

Written by `render_finding` in `tests/test_ems_v2_target_questions.py` from `docs/ems_v2/ems_v2_applicability_authority_2_0_3.json` (plan 60-01). It rules on nothing.

## The v2 text (verbatim)

- `not_applicable_semantics.fields_not_usable_in_rules_statement`: "owner, tier, service_criticality and data_classification are declared classification fields that are not usable in rules in this version."
- `not_applicable_semantics.fields_not_usable_in_rules`: `owner`, `tier`, `service_criticality`, `data_classification`
- `not_applicable_semantics.field_definitions` defines only: `ai_enabled`, `contains_customer_data`, `internet_exposed`, `production`

## What it states

v2 gives `owner`, `tier`, `service_criticality` and `data_classification` the three states but no meaning, so no control's result depends on them.

## SC3: value forms

Every one of the eight `classification_vocabulary.fields` takes exactly the states of `classification_vocabulary.states` (`KNOWN_TRUE`, `KNOWN_FALSE`, `UNKNOWN`). The copy gives no fact any other value form, so no SC3 "other value form" finding arises.

## How the developer rules on it

The developer selected "Finding, then ask state (Recommended)" for D60-01 (`60-CONTEXT.md`). Each of the four facts' questions in `60-QUESTION-SHEET.md` repeats that v2 defines no meaning for it. The developer's state for each is recorded in `60-EFACT02-RULING.md`. No agent supplies, paraphrases or proposes a meaning.
