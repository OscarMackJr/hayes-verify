---
phase: 60-target-classification-schema-riskmvp-eight-fact-record
plan: 09
subsystem: tests
tags: [gap-closure, WR60-02, WR60-03, R60E-01, EFACT-01, EFACT-02]
requires: [60-05]
provides: [rules S6-S8, S5 halves, per-control fields in every question and the finding]
affects: [60-06]
key-files:
  modified:
    - tests/test_ems_v2_target_questions.py
    - .planning/phases/60-target-classification-schema-riskmvp-eight-fact-record/60-QUESTION-SHEET.md
    - .planning/phases/60-target-classification-schema-riskmvp-eight-fact-record/60-FINDING-UNDEFINED-FACTS.md
---

# Phase 60 Plan 09: WR60-02 / WR60-03 gap closure Summary

Dispatch rule: .planning/v6.4-DISPATCH-RULE.md

Closes: WR60-02, WR60-03 (R60E-01)

Every generated question now quotes `classification_prerequisites` (all eight names) and `classification_unknown_treatment` (`APPLICABILITY_UNRESOLVED`) from the copy by code; every option description is scoped to the v2 resolution table; rules S6-S8 (`TREATMENT_RULES`) pin the treatment value and the resolution keys and flags; S5's two halves each have an in-memory load-bearing leg. No fact value is ruled and no text gives KNOWN_FALSE or UNKNOWN a meaning.

## EV60-H

`318730b992d49291cffa0ec3d23243db5d0c771e` (parent `ef074ab0f4ee86854c8cd9be971b824a39994404` = PLAN_BASE)

```
M	.planning/phases/60-target-classification-schema-riskmvp-eight-fact-record/60-FINDING-UNDEFINED-FACTS.md
M	.planning/phases/60-target-classification-schema-riskmvp-eight-fact-record/60-QUESTION-SHEET.md
M	tests/test_ems_v2_target_questions.py
```

## RED evidence (in memory, no ImportError)

- S6, S7, S8 legs with the three bodies returning `[]`: all three FAILED on the armed assertion `_has_tag(copy_problems(mutant, mutant_raw), tag)` (line 484).
- S5 value-form leg with `_s5_value_forms` returning `[]`: AssertionError. S5 count leg with `_s5_token_counts` returning `[]`: AssertionError.
- P4 reproduction (COPY_RULES S5 swapped for the count-only half): the EXISTING `test_the_value_forms_rule_is_load_bearing` PASSED (the WR60-03 defect); the new value-form leg FAILED.
- Scoped-options test with NO_RULE_EFFECT set back to the pre-fix string: AssertionError. Per-control quote test with `per_control_fields` returning value NOT_APPLICABLE: AssertionError. Both pass restored.
- P7 form: `test_the_questions_follow_the_unknown_treatment` sets every control's treatment to NOT_APPLICABLE; all eight questions and the sheet bytes change and S6 fires.

## Runs

- TQ + TC + shard partition: PYTEST_EXIT=0, `111 passed`, no FAILED/ERROR/SKIPPED.
- SWEEP (SWEEP_FILES + TQ + TC): PYTEST_EXIT=0, `227 passed in 55.08s`, no red node. Process counts 0.
- Tests: 18 -> 28 (ten new: the S6, S7, S8 legs, the S6-S8 table test, two S5 half legs, four WR60-02 tests); ten `_is_load_bearing` legs PASSED.
- AST gate: `AST_OK changed ['NO_RULE_EFFECT', 'NO_RULE_SUMMARY', '__doc__', '_assert_load_bearing', '_rule_s5', 'copy_problems', 'question_for', 'render_finding']`; no removed `assert` line.
- Dispatch check at EV60-H: `PLANS 19`, `PROBLEMS 0`.

## Measured lengths (characters) for plan 60-06

Equal the planner's pre-registered figures. This table supersedes 60-01's for plan 60-06 Task 1.

| Fact | header | question | option 1 / 2 / 3 description | labels |
|------|-------:|---------:|------------------------------|--------|
| production | 11 | 865 | 138 / 146 / 166 | 10 / 11 / 7 |
| internet_exposed | 11 | 758 | 90 / 90 / 90 | 10 / 11 / 7 |
| contains_customer_data | 11 | 732 | 90 / 90 / 90 | 10 / 11 / 7 |
| ai_enabled | 11 | 776 | 68 / 72 / 82 | 10 / 11 / 7 |
| owner | 11 | 876 | 90 / 90 / 90 | 10 / 11 / 7 |
| tier | 11 | 875 | 90 / 90 / 90 | 10 / 11 / 7 |
| service_criticality | 11 | 890 | 90 / 90 / 90 | 10 / 11 / 7 |
| data_classification | 11 | 890 | 90 / 90 / 90 | 10 / 11 / 7 |

## Deviations from Plan

None - plan executed as written. Notes: ruff ISC004 required parenthesising two implicit string concatenations in `render_finding`; two lines were rewrapped to stay within 100 characters; the `NAMED_FIELD` constant (used by S7) was added to the module. The porcelain count (non -uall) stays 268 and the nine developer-modified paths are untouched.
