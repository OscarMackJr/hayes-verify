---
phase: 36-collectors-evaluators-21-controls
plan: 12
subsystem: testing
tags: [gap-closure, PG-CR-01, PG-WR-10, evidence-quality, allow-list]
requires: [36-07]
provides: [two-layer class-status allow-list, tests/test_demo3_pregate_refusals.py]
key-files:
  modified:
    - src/hayes_verify/demo3_control_collectors.py
    - src/hayes_verify/demo3_control_evaluators.py
    - tests/demo3_degraded_matrix.py
    - tests/test_demo3_control_evaluators.py
    - tests/test_demo3_layer_hygiene.py
    - tests/suite_shards.json
    - .planning/phases/36-collectors-evaluators-21-controls/36-RED-OBSERVATIONS.md
  created:
    - tests/test_demo3_pregate_refusals.py
requirements-completed: [EVAL-01, EVAL-02]
---

# Phase 36 Plan 12: PG-CR-01 class-status allow-list Summary

A class status that is absent, not a string, or not one of the twelve Phase 35 tokens is now refused
for all 21 controls as UNSUPPORTED with exactly EVIDENCE_MALFORMED, by a collector layer and an
evaluator layer, each with its own in-memory disarm.

## Commits
- `76aea3dbad` src: `demo3_control_collectors.py`, `demo3_control_evaluators.py` (both M).
- `94d1a15041` tests: new test file (A), `tests/demo3_degraded_matrix.py`,
  `tests/test_demo3_control_evaluators.py`, `tests/test_demo3_layer_hygiene.py`,
  `tests/suite_shards.json`, the ledger (M).
- `170d50963c` ledger alone (line-length gate line, 1 added, 0 removed).

## Measured
- 168 of 168 out-of-contract cases: UNSUPPORTED / `(EVIDENCE_MALFORMED,)`, `input_problem` None. The
  Task 1 verify printed `([('UNSUPPORTED', ('EVIDENCE_MALFORMED',))], 8, 6, 13, 17)`, exit 0.
- Phase 36 set with the new file: `645 passed in 389.46s (0:06:29)` (126-case matrix, 126 follow-ons
  and 17 chain legs unchanged).
- `tests/test_demo1a_profile_boundaries.py`: `23 passed in 3.60s`. Line-length gate: `8 passed in 3.07s`
  after the src commit and `8 passed in 2.73s` after the tests commit.
- New file: `171 passed in 1.54s` (RED fix) and `171 passed in 2.25s` (later). Evaluators, layer
  hygiene, shard partition: `74 passed in 105.16s (0:01:45)`.
- ruff on all edited .py files: all checks passed.
- RED-A (four, unfixed tree) and RED-B (collector_status, evaluator_status, both_status x2,
  evaluator_009_pass, single-layer greens) are recorded verbatim in `36-RED-OBSERVATIONS.md`
  section `## 36-12 Task 1 and Task 2`. Every one matched the pre-registered row and value.
- AST test functions in the new file: 4 (`test_a_class_status_outside_the_contract_is_refused_for_every_control`,
  `test_hostile_acquisition_output_never_yields_a_finding`,
  `test_the_collector_reports_a_class_status_outside_the_contract`,
  `test_the_evaluators_require_an_admitted_class_status`).

## Deviations from Plan
None. The src commit was preceded by a pre-commit run of the Phase 36 set (the plan runs G7 after);
the result was green so no commit was red. Task 1 changed the evaluators module docstring (gate 2
sentence) and gave `_status_outside_allow_list` its own docstring as the two docstring statements.

## Known Stubs
None.

## Threat Flags
None. No new endpoint, file access, auth path or schema change. The change narrows what the evidence
chain admits.

## Self-Check: PASSED
Commits 76aea3dbad, 94d1a15041, 170d50963c exist; new test file and helper exist; S5 EXIT=0,
conftest check 0, `git diff --quiet K HEAD -- docs/demo3 <packet> tests/demo3_criteria_gate.py` EXIT=0.
