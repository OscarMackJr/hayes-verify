---
phase: 34-per-control-evidence-design-w1-request-blocking-design-rulin
plan: 07
subsystem: demo3 design ruling record
tags: [DESIGN-03, ruling-record, closed-schema]
requires: [34-05, 34-06]
provides: [docs/demo3/DESIGN_RULING_RECORD.json, docs/demo3/DESIGN_RULING_RECORD.schema.json]
key-files:
  created:
    - tests/demo3_ruling_builder.py
    - docs/demo3/DESIGN_RULING_RECORD.json
    - docs/demo3/DESIGN_RULING_RECORD.schema.json
    - tests/test_demo3_design_ruling_record.py
  modified:
    - tests/suite_shards.json
    - .planning/phases/34-per-control-evidence-design-w1-request-blocking-design-rulin/34-RED-OBSERVATIONS.md
requirements: [DESIGN-03]
---

# Phase 34 Plan 07: DESIGN-03 ruling record Summary

A closed JSON ruling record built by code from the checkpoint record's blob at the ruling commit R,
bound to R by a structural test, and admitted by `validate_ruling`.

## Commits

- Task 1: 43e4dd28703c87d3417a44e5361eece21188b950 (builder, schema, record)
- Task 2: 415617982b27ed4244b985f629bb921df6d08df0 (tests, shard row, RED ledger)

## Ruling commit

R = 01bd6f1720c168d2c11f70d1167d8592062ff710. K = 6e7974d7f93c974bd10740fcc8a56af32984f4d6.
Checkpoint sha256 at R: 864d4a2ba9654befb3062ff3e47668f467b5d4007c9ee7f22b086948f3b4bedd.
Design record sha256: 275c8f5c6bc46accb520a036e7145a3381853841756a79343dcf76928d8d8d60
(equals FROZEN_DESIGN_RECORD_SHA256). Packet sha256 at K:
bde84c1d9a4d07da9f38937e4aae6c7de91fdfb3b0f154286bc7297664f5294a.
The checkpoint record was not touched; `git diff --quiet R HEAD -- <checkpoint path>` prints EXIT=0.

## Ruled forks (copied from the record's `ruling` map, built by code from the blob at R)

- SEAM: ADMIT_TEST_ONLY_SEAM
- CRITERIA_SOURCE: DEVELOPER_RULED_CRITERIA
- NO_CRITERION_OUTCOME: EMIT_UNSUPPORTED_OUTCOME
- VOCABULARY: SIX_TOKEN_CONTROL_OUTCOMES
- PRESENCE_ONLY: PRESENCE_ONLY_COUNTED_AS_HUMAN_REVIEW
- EMS_ACQUISITION: SUPPLIED_DIGEST_BOUND_ARTIFACT
- CTRL_033: CTRL_033_UNSUPPORTED_BY_DESIGN

`ruled_forks` lists all seven; `open_forks` is `[]`.

## Verification

- `tests/test_demo3_design_ruling_record.py`: 12 passed in 1.75s (first run).
- `tests/test_demo3_design_gate.py` + `tests/test_suite_shard_partition.py`: 26 passed in 62.82s
  (15 gate tests, 0 failed).
- `tests/test_lint_line_length_regression.py` (after commit): 8 passed in 2.83s.
- Three disarm REDs, each failing for its own reason and restored with matching sha256: record digest
  (binding test), label map mapping `Other` (label-map test), NOT_PERFORMED refusal (DID NOT RAISE).
  Verbatim in 34-RED-OBSERVATIONS.md section "34-07 Task 2".

## Deviations from Plan

**Disclosed substitution.** The plan's `git merge-base --is-ancestor "$K" "$R"` matches the guard
hook's banned-verb regex. As the developer ruled on 2026-10-04 ("Use rev-list"), the check was
`git rev-list R | grep -cx K`, which printed 1. The test module's `is_ancestor` calls run inside
Python through the pure-Python git reader, as the existing demo1b binding tests do.

Otherwise none; the plan was executed as written. Cap-basis pointers use the measured
ACCEPTANCE_RECORD ruling_commit / sha256_at_ruling_commit fields and NO_REAL_EXEMPLAR
CHECKPOINT_VERBATIM_TEXT for notes. No split-literal for the sweep-hook words was needed.

## Known Stubs

None.

## Threat Flags

None. No new network endpoint, auth path or file access outside the repository; the builder reads
blobs only through `hayes_verify.demo1a_git_reader`.

## Self-Check: PASSED

Files and both commits exist; porcelain count 265 = N0 after each commit; S5 diff EXIT=0; conftest
check 0; no python process left alive.
