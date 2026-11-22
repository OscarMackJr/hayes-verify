# EREG-01 result for Phases 59, 60 and 61

Written by script by the orchestrator (plan 61-05 Task 3). It rules on nothing; every quoted line is copied by code with its path and line number.

## Phase 59

- .planning/phases/59-verify-and-vendor-ems-verify-record-byte-copy-pin-record/59-EREG-RESULT.md:9: UNCOMPARED C PASSED=33
- .planning/phases/59-verify-and-vendor-ems-verify-record-byte-copy-pin-record/59-EREG-RESULT.md:10: RUNS A B
- .planning/phases/59-verify-and-vendor-ems-verify-record-byte-copy-pin-record/59-EREG-RESULT.md:11: CHANGES 0
- .planning/phases/59-verify-and-vendor-ems-verify-record-byte-copy-pin-record/59-EREG-SC5-RESULT.md:22: RUNS A
- .planning/phases/59-verify-and-vendor-ems-verify-record-byte-copy-pin-record/59-EREG-SC5-RESULT.md:23: CHANGES 1
- .planning/phases/59-verify-and-vendor-ems-verify-record-byte-copy-pin-record/59-EREG-SC5-RESULT.md:34: RUNS A B
- .planning/phases/59-verify-and-vendor-ems-verify-record-byte-copy-pin-record/59-EREG-SC5-RESULT.md:35: CHANGES 0
- .planning/phases/59-verify-and-vendor-ems-verify-record-byte-copy-pin-record/59-EREG-RULINGS.md:5: No outcome change against the baseline; no question was asked.

## Phase 60

- .planning/phases/60-target-classification-schema-riskmvp-eight-fact-record/60-EREG-RESULT.md:10: UNCOMPARED C PASSED=222
- .planning/phases/60-target-classification-schema-riskmvp-eight-fact-record/60-EREG-RESULT.md:11: UNCOMPARED D PASSED=13
- .planning/phases/60-target-classification-schema-riskmvp-eight-fact-record/60-EREG-RESULT.md:12: RUNS A B
- .planning/phases/60-target-classification-schema-riskmvp-eight-fact-record/60-EREG-RESULT.md:13: CHANGES 0
- .planning/phases/60-target-classification-schema-riskmvp-eight-fact-record/60-EREG-RULINGS.md:5: No outcome change against the baseline; no question was asked.

## Phase 61

- .planning/phases/61-decision-reader-consumption-rules-decision-view/61-EREG-RESULT.md:10: UNCOMPARED C PASSED=289
- .planning/phases/61-decision-reader-consumption-rules-decision-view/61-EREG-RESULT.md:11: UNCOMPARED D PASSED=14
- .planning/phases/61-decision-reader-consumption-rules-decision-view/61-EREG-RESULT.md:12: RUNS A B
- .planning/phases/61-decision-reader-consumption-rules-decision-view/61-EREG-RESULT.md:13: CHANGES 0
- .planning/phases/61-decision-reader-consumption-rules-decision-view/61-EREG-RULINGS.md:5: No outcome change against the baseline; no question was asked.

## Result per phase

| Phase | Final comparison | RUNS | CHANGES | Rulings record |
|-------|------------------|------|---------|----------------|
| 59 | 59-EREG-SC5-RESULT.md | RUNS A B | CHANGES 0 | .planning/phases/59-verify-and-vendor-ems-verify-record-byte-copy-pin-record/59-EREG-RULINGS.md |
| 60 | 60-EREG-RESULT.md | RUNS A B | CHANGES 0 | .planning/phases/60-target-classification-schema-riskmvp-eight-fact-record/60-EREG-RULINGS.md |
| 61 | 61-EREG-RESULT.md | RUNS A B | CHANGES 0 | .planning/phases/61-decision-reader-consumption-rules-decision-view/61-EREG-RULINGS.md |

## SC4 at the phase end

Copied by code from .planning/phases/61-decision-reader-consumption-rules-decision-view/61-EREG-RESULT.md lines 26-48:

```
git diff --name-status --diff-filter=MDRT 2237ab9d23c4115551ed270b0f9a3774a4490020 HEAD -- src schemas tests scripts docs .gitignore
M	tests/suite_shards.json

git diff --name-only --diff-filter=A 2237ab9d23c4115551ed270b0f9a3774a4490020 HEAD -- src schemas tests scripts docs
docs/ems_v2/EMS_2_0_3_PIN_RECORD.md
docs/ems_v2/ems_v2_applicability_authority_2_0_3.json
docs/ems_v2/ems_v2_applicability_authority_2_0_3.json.git-blob
docs/ems_v2/ems_v2_decision_view_riskmvp_42aa362c.md
docs/ems_v2/ems_v2_target_classification_riskmvp_42aa362c.json
schemas/ems_v2_target_classification.schema.json
src/hayes_verify/ems_v2_decision_reader.py
tests/test_ems_v2_decision_reader.py
tests/test_ems_v2_decision_reader_purity.py
tests/test_ems_v2_decision_view.py
tests/test_ems_v2_pin_copy.py
tests/test_ems_v2_target_classification.py
tests/test_ems_v2_target_questions.py
tests/test_ems_v2_verify_record.py

git grep -l ems_v2_decision_reader -- src
src/hayes_verify/ems_v2_decision_reader.py
```
