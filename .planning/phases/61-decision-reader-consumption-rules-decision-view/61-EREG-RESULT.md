# Phase 61 -- EREG-01 phase-end result

Written by script by the orchestrator (plan 61-05 Task 2). It rules on nothing.

## Comparison

```
./.venv/Scripts/python.exe -B ".planning/phases/59-verify-and-vendor-ems-verify-record-byte-copy-pin-record/59-EREG-COMPARE.py.txt" --baseline ".planning/phases/59-verify-and-vendor-ems-verify-record-byte-copy-pin-record/59-EREG-BASELINE-RUN.txt" --phase-end ".planning/phases/61-decision-reader-consumption-rules-decision-view/61-EREG-PHASE-END-RUN.txt" --runs A,B --uncompared C,D

UNCOMPARED C PASSED=289
UNCOMPARED D PASSED=14
RUNS A B
CHANGES 0
```

The windows of runs A and B include Modern Standby events (Kernel-Power 507 in run A; 506 and 507 in run B,
recorded in the transcript). Their outcomes equal the baseline (1089 passed and 348 passed).

## Runs C and D

- Run C: PYTEST_EXIT=0; final line `289 passed in 91.95s (0:01:31)`
- Run D: PYTEST_EXIT=0; final line `14 passed in 2.91s`

## SC4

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

The MDRT command prints one line, `M tests/suite_shards.json`; that is the R59-01 row-append exception (59-RULINGS-PLAN.md), checked by leg D7 of 59-DISPATCH-CHECK.py.txt; ROADMAP 61-SC4's 'prints nothing for existing files' holds for every other path. `git grep -l ems_v2_decision_reader -- src` lists only the module itself (Q8).

## Dispatch check

```
./.venv/Scripts/python.exe -B ".planning/phases/59-verify-and-vendor-ems-verify-record-byte-copy-pin-record/59-DISPATCH-CHECK.py.txt" --end HEAD
PLANS 36
PROBLEMS 0
```

## Findings for the developer

No outcome change against the baseline.
