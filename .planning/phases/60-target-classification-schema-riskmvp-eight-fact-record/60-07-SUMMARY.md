---
phase: 60-target-classification-schema-riskmvp-eight-fact-record
plan: 07
subsystem: ems-v2-target-classification
tags: [efact-01, efact-02, sc1, sc2, record]
requires: [60-06]
provides: [docs/ems_v2/ems_v2_target_classification_riskmvp_42aa362c.json]
key-files:
  created:
    - docs/ems_v2/ems_v2_target_classification_riskmvp_42aa362c.json
requirements: [EFACT-01, EFACT-02]
completed: 2026-11-21
---

Dispatch rule: .planning/v6.4-DISPATCH-RULE.md (cited in the dispatch prompt).

# Phase 60 Plan 07: The RiskMVP eight-fact record Summary

The record was written by `write_record` (render_record) from the committed COMPLETE ruling and committed alone. No
agent typed or chose a value.

## Commits

- EV60-G `505ab3eb08b9fd1b314c0d22ae4c032b5723644d`: docs(60-07): the RiskMVP record. Name-status: `A`
  `docs/ems_v2/ems_v2_target_classification_riskmvp_42aa362c.json` only, directly on PLAN_BASE
  `ceeba9f5bcea5d1dddb261f716005a6bf3cf4771`.
- This SUMMARY is committed alone afterwards.

## Writer output

Gate: ruling last commit `docs(60-06): ...`, `state_of` COMPLETE, record absent before. Writer printed
`RECORD_WRITTEN f633fb994a66a6b0260c1d1d1bf0bcd0d51998e93599f839c4d408c5e31ae6cc`. The scripted check printed
`RECORD_OK` (no CR, `record_problems == []`, bytes equal `render_record(ruling)`, schema errors none, facts equal
`fact_states`, target and ruling path pinned).

## The record, as committed

schema_version 1.0.0; repository `https://github.com/oscarmackjr-twg/RiskMVP`; commit
`42aa362c76980a934fbaa470e603b48c7ef4b0b7`; ruling_record
`.planning/phases/60-target-classification-schema-riskmvp-eight-fact-record/60-EFACT02-RULING.md`.
Facts: production KNOWN_TRUE; internet_exposed KNOWN_TRUE; contains_customer_data KNOWN_TRUE; ai_enabled KNOWN_TRUE;
owner KNOWN_TRUE; tier KNOWN_TRUE; service_criticality KNOWN_TRUE; data_classification KNOWN_TRUE.

## Run after EV60-G

One background run, unpiped, no pcount other than 0: Phase 60 and 59 test files plus SWEEP_FILES. `PYTEST_EXIT=0`,
`349 passed in 114.89s`, no FAILED, ERROR or SKIPPED line. Nodes PASSED: target_classification 85,
target_questions 31, verify_record 52, pin_copy 55. The six named real-tree tests PASSED, including
`test_the_committed_record_matches_the_ruling`, `test_the_record_presence_matches_head` and
`test_the_committed_ruling_record_has_no_problems`. STOP_NEW_RED_FINDING does not arise.

## Checks

- Dispatch check `--end 505ab3eb08b9fd1b314c0d22ae4c032b5723644d`: `PLANS 21`, `PROBLEMS 0`.
- SC4 MDRT diff against `2237ab9d23c4115551ed270b0f9a3774a4490020` over src, schemas, tests, scripts, docs: only
  `tests/suite_shards.json` is modified (4 inserted lines, the R59 rows); every other path is added; src and scripts
  untouched.
- Porcelain count 268 (N0); `git diff --name-only` unchanged; both snapshot `cmp` pairs exit 0.

## Deviations

None.
