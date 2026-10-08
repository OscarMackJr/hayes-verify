---
phase: 36-collectors-evaluators-21-controls
plan: 10
subsystem: testing
tags: [demo3, evaluators, ruled-criteria, degraded-input-matrix]
requires:
  - phase: 36-09
    provides: docs/demo3/CRITERIA_RULING_RECORD.json and load_ruled_criteria
provides:
  - tests/test_demo3_ruled_criteria_regime.py (nine test functions, 279 items)
  - D36-11 second regime, 126 refusals and 126 legs under the ruled record
key-files:
  created: [tests/test_demo3_ruled_criteria_regime.py]
  modified: [tests/suite_shards.json, .planning/phases/36-collectors-evaluators-21-controls/36-RED-OBSERVATIONS.md]
requirements-completed: [EVAL-01, EVAL-02]
completed: 2026-10-08
---

# Phase 36 Plan 10: Ruled-criteria regime Summary

The ruled-criteria record's `criteria` object is now the evaluators' criteria argument in tests, and
the degraded-input matrix holds under it: all 126 cases refuse with their evidence-quality code and
none is positive. Tests only; `src` and `docs/demo3` are unchanged from 294bbdf40d.

## Commits
- `139485a19e` test(36-10): Task 1 (test file with six functions, shard-3 row)
- `3a7fc488d1` test(36-10): Task 2 (three more functions, the matrix)
- `f57e243bee` docs(36-10): ledger (57 added lines, 0 removed)

## Clean-input tally under the ruled record (copied from a run)
Input: `fixture clean_case(criteria=<record criteria>)` with seam applicability.
PASS 9 (009, 010, 012, 014, 015, 018, 019, 022, 039; CRITERION_MATCHED), HUMAN_REVIEW_REQUIRED 5
(011, 017, 020, 021, 079; PRESENCE_OBSERVED_HUMAN_REVIEW), FAIL 2 (013 FIELD_VALUE_MISMATCH, 042
ARTIFACT_NOT_OBSERVED), UNSUPPORTED 5 (030 and 052 OWNER_ISSUED_RECORD_ONLY, 033
CTRL_033_UNSUPPORTED_BY_DESIGN_RULED, 062 SHAPE_UNKNOWN, 075 EMS_ISSUED_RECORD_ONLY).
Equals the orchestrator's pre-registration exactly. No second clean input was built (the plan builds
none). 013 and 042 are FAIL because the fixture carries test-only pattern and scanner values.

## Other figures
- Real authority under the ruled record: all 21 UNSUPPORTED, `EVALUATOR_NOT_INVOKED`,
  `EMS_NOT_APPLICABLE_RULE_ABSENT`, source EMS_AUTHORITY, zero evaluator calls; seam records reach 21.
- Degraded: 21 UNSUPPORTED per kind (missing, malformed, conflicting, insufficient, unsupported,
  tampered), 0 positive. Follow-ons: CLEAN 21, CODE_CHANGED 105, all reproduce (probe and test).
  Control 014 insufficient uses the sample construction (ruled SAMPLE_SIZE is an int).
- Record sweep: raw bytes of the record against the five SYNTHETIC_ONLY_ values and the prefix: none.
  Planted copies (one per pattern) are each reported.
- Collection: 9 test functions (AST); both matrix tests 126 items; file 279 passed in 57.27s.

## Runs
- file: `279 passed in 57.27s`; shard partition `11 passed in 0.97s`
- fifteen Phase 36 files: `1 failed, 954 passed in 356.25s (0:05:56)` (see Findings)
- governance four files: `49 passed in 58.71s`

## REDs (details in 36-RED-OBSERVATIONS.md, all in memory)
- `..._follows_its_recorded_decision[EMS-CTRL-009]` with `_criterion_not_admitted` disarmed on a
  variant record: availability None vs CRITERION_NOT_ADMITTED
- `..._no_presence_only_control_emits_pass_...` with `_is_presence_only` False: five PASS
- `..._no_synthetic_criterion_value_in_the_ruled_record` on a planted record: two problems
- `..._record_sweep_fires_on_a_planted_copy` with the sweep disarmed
- `...degraded_input...[EMS-CTRL-009-tampered]` and `[EMS-CTRL-022-insufficient]` with the chain
  position removed in memory (COMPARISON_NOT_COMPARABLE; PASS)

## Deviations
- Plan's on-disk chain-position removal done in memory per override rule 8 (no sha256 to compare).
- First run of the file had one failure in my own new helper (`CRITERION_DESIGN` indexed for a
  recorded-reason control); fixed in the file before commit.

## Findings (not fixed, not mine)
`tests/test_demo3_pregate_refusals.py::test_a_ruling_line_outside_its_ruling_body_is_reported`, row
`committed_record`, pins the unruled checkpoint record as NOT_PERFORMED; since the record was ruled at
R it reads PERFORMED. Fails alone, does not import this plan's file, so the acceptance line "fifteen
files read 0 failed" is unmet through a pre-existing pregate test that needs the orchestrator or
developer (editing it is outside S4 and override rule 9).

## Threat Flags
None. No new network, auth, file-access or schema surface; the file reads only the committed record.

## Self-Check: PASSED
Commits 139485a19e, 3a7fc488d1, f57e243bee exist; `git diff --quiet 294bbdf40d HEAD -- src docs/demo3`
exit 0; checkpoint record byte-identical to R; record sha256 91659faecbc2c177258b270265cc82ec19e8d63014606ed81b1a3408852822b6.
