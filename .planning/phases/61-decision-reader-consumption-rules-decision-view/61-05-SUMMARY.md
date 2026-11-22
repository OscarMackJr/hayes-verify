---
phase: 61-decision-reader-consumption-rules-decision-view
plan: 05
subsystem: ems-v2-decision-reader
tags: [phase-end, ereg-01, regression-comparison]
requirements: [EREG-01, EVIEW-01, EREAD-01]
key-files:
  created:
    - .planning/phases/61-decision-reader-consumption-rules-decision-view/61-EREG-PHASE-END-RUN.txt
    - .planning/phases/61-decision-reader-consumption-rules-decision-view/61-EREG-RESULT.md
    - .planning/phases/61-decision-reader-consumption-rules-decision-view/61-EREG-RULINGS.md
    - .planning/phases/61-decision-reader-consumption-rules-decision-view/61-EREG01-RECORD.md
  modified: []
completed: 2026-11-22
---

# Phase 61 Plan 05: phase-end EREG-01 runs, comparison, rulings record and the cross-phase EREG-01 record

Dispatch rule: .planning/v6.4-DISPATCH-RULE.md (orchestrator-run; no executor dispatched)

PLAN_BASE `8a06f5918fdfb789e77a4ddd04b4179a4d4cf8d3` (the 61-15 SUMMARY commit); P0 `3e6958c47dd1562ecaacdb0250f689d8de98d21c`.

## Review gate (Task 1)

The newest round is `61-REVIEW-R5.md`, and its frontmatter reads `  critical: 0`. `61-RULINGS-EXECUTE.md` holds 5
`## R61E-NN -- ` sections for 5 review files. Every other 61-* plan has a committed SUMMARY. Task 1 verify printed
`TASK1_OK`.

## Runs (Task 1): background, unpiped, one at a time, no basetemp option

| Run | Start (UTC) | End (UTC) | Exit file | Final line | Pre-launch pytest count | Kernel-Power in window |
|-----|-------------|-----------|-----------|------------|-------------------------|------------------------|
| A | 2026-11-22T20:51:04Z | 2026-11-22T21:07:57Z | PYTEST_EXIT=0 | `1089 passed in 1012.18s (0:16:52)` | 0 | 507 at 3:53:49 PM local (exiting Modern Standby, Input Mouse) |
| B | 2026-11-22T21:08:29Z | 2026-11-22T21:17:09Z | PYTEST_EXIT=0 | `348 passed in 519.00s (0:08:39)` | 0 | 506 at 4:13:23 PM (entering, Idle Timeout); 507 at 4:16:45 PM (exiting, Input Mouse) |
| C | 2026-11-22T21:17:25Z | 2026-11-22T21:18:58Z | PYTEST_EXIT=0 | `289 passed in 91.95s (0:01:31)` | 0 | none |
| D | 2026-11-22T21:19:16Z | 2026-11-22T21:19:19Z | PYTEST_EXIT=0 | `14 passed in 2.91s` | 0 | none |

Run A took 16:52 against the plan's estimate of about 10.5 minutes, and run B took 8:39 against about 5.5 minutes.
Modern Standby events fall inside both windows. Their outcomes equal the baseline's pre-registered 1089 and 348.

## Commits

- **EV61-E:** `ea9e1b5b0dee1ce26c0bda713af950ab3e57b5ba`. It adds `61-EREG-PHASE-END-RUN.txt` and `61-EREG-RESULT.md`.
  The Task 2 verify printed `TASK2_OK`.
- **EV61-X:** `2a3ba569eb7c8fbd5a98872613d1666fccfb6651`. It adds `61-EREG-RULINGS.md` alone. The file has no FINDING line, so it carries
  the no-question line `No outcome change against the baseline; no question was asked.`
- **EV61-W:** `9ee825e38b86dbc5805cc71dc4c46097debe5a2e`. It adds `61-EREG01-RECORD.md` alone, after EV61-X. The Task 3
  verify printed `QUOTES_OK 18` and `TASK3_OK`.

## Comparison (verbatim, 61-EREG-RESULT.md)

```
./.venv/Scripts/python.exe -B ".planning/phases/59-verify-and-vendor-ems-verify-record-byte-copy-pin-record/59-EREG-COMPARE.py.txt" --baseline ".planning/phases/59-verify-and-vendor-ems-verify-record-byte-copy-pin-record/59-EREG-BASELINE-RUN.txt" --phase-end ".planning/phases/61-decision-reader-consumption-rules-decision-view/61-EREG-PHASE-END-RUN.txt" --runs A,B --uncompared C,D

UNCOMPARED C PASSED=289
UNCOMPARED D PASSED=14
RUNS A B
CHANGES 0
```

## SC4 and not-wired (verbatim, 61-EREG-RESULT.md)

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

The single MDRT line is the R59-01 row-append exception. Every added path is a Q9 path.

## Dispatch check (verbatim)

```
./.venv/Scripts/python.exe -B ".planning/phases/59-verify-and-vendor-ems-verify-record-byte-copy-pin-record/59-DISPATCH-CHECK.py.txt" --end HEAD
PLANS 36
PROBLEMS 0
```

## Findings and rulings

`61-EREG-RESULT.md` has 0 `FINDING ` lines. There was no outcome change against the baseline, and no run C or D node
was red. No question was asked and the developer ruled on nothing in this plan. `61-EREG-RULINGS.md` records only that
no question was needed.

## EREG-01 result per phase (copied from 61-EREG01-RECORD.md)

| Phase | Final comparison | RUNS | CHANGES | Rulings record |
|-------|------------------|------|---------|----------------|
| 59 | 59-EREG-SC5-RESULT.md | RUNS A B | CHANGES 0 | .planning/phases/59-verify-and-vendor-ems-verify-record-byte-copy-pin-record/59-EREG-RULINGS.md |
| 60 | 60-EREG-RESULT.md | RUNS A B | CHANGES 0 | .planning/phases/60-target-classification-schema-riskmvp-eight-fact-record/60-EREG-RULINGS.md |
| 61 | 61-EREG-RESULT.md | RUNS A B | CHANGES 0 | .planning/phases/61-decision-reader-consumption-rules-decision-view/61-EREG-RULINGS.md |

The record also quotes `59-EREG-SC5-RESULT.md:22-23` (`RUNS A` / `CHANGES 1`). That was the A-only comparison
superseded by the A,B run at `:34-35`; the table takes the last lines, as the plan directs.

## Worktree

Task 3's pre-checkpoint snapshot (`61-05-T3-porc-pre.txt`, `61-05-T3-diff-pre.txt`) equals the plan-level
before-snapshot. The Task 3 verify compared both pairs against the after-snapshot and found them equal (porcelain 268
lines; diff sha256 unchanged).

## Disclosures

- The session paused after Task 2 (context clear) and resumed at Task 3 in a new session. The scratch directory of the
  earlier session (`.../6080bcc5-3c78-48a3-b483-57dd2a637776/scratchpad/p61`) was still present. Task 3 used its
  snapshots and verify scripts unchanged.
- Tracking (ROADMAP, STATE, REQUIREMENTS) is not written by this plan. The orchestrator writes it by hand at phase
  close-out.

## Self-Check: PASSED
