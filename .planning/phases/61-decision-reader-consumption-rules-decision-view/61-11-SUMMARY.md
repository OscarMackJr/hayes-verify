---
phase: 61-decision-reader-consumption-rules-decision-view
plan: 11
subsystem: ems-v2-decision-reader
tags: [re-review, ruling, gap-closure-round-3]
requirements: [EREAD-01, EVIEW-01]
key-files:
  created:
    - .planning/phases/61-decision-reader-consumption-rules-decision-view/61-REVIEW-R3.md
  modified:
    - .planning/phases/61-decision-reader-consumption-rules-decision-view/61-RULINGS-EXECUTE.md
completed: 2026-11-22
---

# Phase 61 Plan 11: re-review R3 and the R61E-03 ruling

Dispatch rule: .planning/v6.4-DISPATCH-RULE.md (orchestrator-run; one reviewer subagent, read-only over REVIEW_FILES)

## Commits

- **EV61-R3:** `b6d1160990d14eb9d81b070eeb6c874ace2faa49` adds `61-REVIEW-R3.md` and nothing else. PLAN_BASE was
  `b9788285400b6030ae686226c26be629c0c0ae42`.
- **EV61-Q3:** `7c2d6f06bfaf5c3c3853c9cbaed318bb553c13d8` appends `## R61E-03 -- The third-round review findings`
  (`PREFIX_KEPT 8927 13086`). The file holds three `## R61E-NN -- ` sections.
- Round-3 gap plans 61-12 and 61-13, with 61-05 re-waved to 13, were committed at
  `f05862764792d7decbc6816c2b0529ed6bb02db8` before this SUMMARY, as the gap-close path requires.

## Counts

critical 1, warning 1, info 3, total 5 (status issues_found).

## The ruled IDs of R61E-02 (verdicts quoted from 61-REVIEW-R3.md)

- WR61R2-01: closed by EV61-I 91fb0e36ca. The huge-repeat, 600-group and patternProperties patterns are refused as
  DR15.
- WR61R2-02: closed by EV61-I 91fb0e36ca. Every extra vocabulary entry is refused by DR13; a walk over 517
  vocabularies accepts only the 6 permutations of the three results.
- WR61R2-03: closed by EV61-I 91fb0e36ca for every field of an exact `ReaderInputs`. The same forgery comes back
  through the container (CR61R3-01, WR61R3-01).
- None of the nine round-1 IDs (CR61-01..03, WR61-01..06) regressed.

## The ruling, as recorded

The orchestrator reproduced CR61R3-01 and WR61R3-01 with its own in-memory probe (`61-11-orch-repro.py`):
- a `ReaderInputs` subclass that switches to a forged copy after 3 to 5 reads is ACCEPTED, and 18
  NO_RULE_WILL_BE_PUBLISHED controls then read NOT_APPLICABLE;
- None and a plain 6-tuple raise AttributeError;
- 0 urlopen calls.

It then asked one AskUserQuestion, with multiSelect false.

**Option selected (verbatim):** "Gap-close Criticals and Warnings (Recommended)". **Free-text notes (verbatim):**
none.

Gap plans 61-12 (CR61R3-01, WR61R3-01) and 61-13 (re-review to `61-REVIEW-R4.md`, R61E-04) follow, then 61-05.

## Deviations (disclosed)

1. **Task 1 verify clause substituted.** The `STOP_FINDING_PREFIX` clause fired falsely on the reviewer's
   verdict-section heading `### WR61R2-01..03 (R61E-02)` (line 72 of 61-REVIEW-R3.md), which is not a finding. The
   orchestrator re-ran the one-liner with that clause narrowed to finding-shaped headings
   (`grep -E '^### (CR|WR|IN)61[^ ]*: '`). That counted 5 finding headings, all R3-prefixed, and printed `TASK1_OK`.
   No other clause was changed. Plan 61-13 carries the corrected form.
2. **EV61-R3 subject malformed.** The orchestrator took the subject from the plan text with grep, and the literal
   two characters `\n\nCo-Authored-By: ...` leaked into the subject line. The real trailer is also present. The
   commit was not amended. Plan 61-13 builds subjects with printf and checks the exact subject.

Gate: STOP_R3_GAP_CLOSURE -- new gap plans and a re-review to 61-REVIEW-R4.md before 61-05.
