---
phase: 61-decision-reader-consumption-rules-decision-view
plan: 09
subsystem: ems-v2-decision-reader
tags: [re-review, ruling, gap-closure-round-2]
requirements: [EREAD-01, EVIEW-01]
key-files:
  created:
    - .planning/phases/61-decision-reader-consumption-rules-decision-view/61-REVIEW-R2.md
  modified:
    - .planning/phases/61-decision-reader-consumption-rules-decision-view/61-RULINGS-EXECUTE.md
completed: 2026-11-22
---

# Phase 61 Plan 09: re-review R2 and the R61E-02 ruling

Dispatch rule: .planning/v6.4-DISPATCH-RULE.md (orchestrator-run; one reviewer subagent, read-only over REVIEW_FILES)

## Commits

- **EV61-R2:** `c3befae4394cc3da00f23dc6eee6e14d8a5ebe1d` (adds `61-REVIEW-R2.md` alone; Task 1 verify printed
  `TASK1_OK`). PLAN_BASE was `fdd4afe83bd3c7b6b81f0b366f25178f321aafb3`.
- **EV61-Q2:** `0c59acbddcb26a44cebb9f7dd98458c3842a225d` (`## R61E-02 -- The re-review findings` appended by
  `61-09-append.py`; `PREFIX_KEPT 4367 8927`; the file holds two `## R61E-NN -- ` sections).
- Round-2 gap plans 61-10 and 61-11, with 61-05 re-waved to 11, were committed at
  `77478b7f71395a3b56b9efe539bdba56d7f7586d` before this SUMMARY, as the gap-close path requires.

## Counts

critical 0, warning 3, info 4, total 7 (status issues_found).

## The nine ruled IDs (verdicts quoted from 61-REVIEW-R2.md)

- CR61-01: closed by EV61-F 8e1211d468 (DR02 condition_states pin).
- CR61-02: closed by EV61-F 8e1211d468 (R61G-01 five-row pin, DR13); relabel3 and NOT_YET_DECIDED -> APPLICABLE both
  refused.
- CR61-03: closed by EV61-G 28ef73d410 (DR15 local-only `$ref`, 0 urlopen calls).
- WR61-01: closed by EV61-F (DR07 condition_combination).
- WR61-02: closed by EV61-F (DR07 rule keys, DR14 flags, DR01 missing flag).
- WR61-03: closed by EV61-G (DR15 record shape).
- WR61-04: closed by EV61-H 9abc2bf555 for every reproduced input; new residuals filed as WR61R2-02 and WR61R2-03.
- WR61-05: closed by EV61-G (DR00 duplicate keys, NaN); residual 1e400 filed as IN61R2-02.
- WR61-06: closed by EV61-G (DR00 nesting depth).

## The ruling, as recorded

The orchestrator reproduced WR61R2-01, -02 and -03 with its own in-memory probe (`61-09-orch-repro.py`:
OverflowError raised; `result_NOT_APPLICABLE:80: 0` rendered; `result_NOT_APPLICABLE: 80` forged through a
PurePosixPath record_path; 0 urlopen calls). It then asked one AskUserQuestion, with multiSelect false.

**Option selected (verbatim):** "Gap-close all Warnings (Recommended)". **Free-text notes (verbatim):** none.

Gap plans 61-10 (WR61R2-01..03) and 61-11 (re-review to `61-REVIEW-R3.md`, R61E-03) follow, then 61-05.

Gate: STOP_R2_GAP_CLOSURE -- new gap plans and a re-review to 61-REVIEW-R3.md before 61-05.
