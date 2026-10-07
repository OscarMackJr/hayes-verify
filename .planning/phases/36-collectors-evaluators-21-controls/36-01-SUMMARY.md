---
phase: 36-collectors-evaluators-21-controls
plan: 01
subsystem: testing
tags: [fixtures, acquisition, applicability-seam, synthetic-criteria, red-ledger]
requires:
  - phase: 35-acquisition-for-the-four-classes
    provides: acquire_six_class_evidence, ACQUISITION_OUTPUT schema, supplied-artifact seam
provides:
  - clean, mismatch and degraded fixture cases with digest-bound injected observed_content
  - tests-only applicability seam stamped TEST_ONLY_SEAM
  - sentinel-prefixed synthetic criteria and the all-admitted test criteria set
affects: [36-02, 36-03, 36-04, 36-05, 36-06]
key-files:
  created:
    - tests/demo3_fixture_content.py
    - tests/demo3_applicability_seam.py
    - tests/demo3_synthetic_criteria.py
    - tests/test_demo3_fixture_content.py
    - .planning/phases/36-collectors-evaluators-21-controls/36-RED-OBSERVATIONS.md
  modified:
    - tests/suite_shards.json
key-decisions:
  - "Supplied-class conflicting constructions are content-level: acquisition returns ACQUIRED for two supplied records"
  - "No src file touched; no existing assertion changed"
metrics:
  commits: 2
  completed: 2026-10-07
---

# Phase 36 Plan 01: Fixture, seam and synthetic-criteria helpers Summary

Clean, mismatch and degraded cases are real `acquire_six_class_evidence` output with injected
content bound to each Phase 35 digest, plus a tests-only applicability seam and sentinel-prefixed
synthetic criteria, proven by ten tests with five recorded REDs.

## Commits

- `5d6d217159` test(36-01): six files: the three helpers, `tests/test_demo3_fixture_content.py`,
  `tests/suite_shards.json` (one line added to shard-3), the RED ledger.
- `ac6c9ef9df` docs(36-01): the ledger alone, 5 added lines, 0 removed.

## Verify tuple

`(['ACQUIRED'], 24, 126, 21)`, exit 0.

## Supplied-class two-record probe

acquire_six_class_evidence returned `ACQUIRED` for each of the four supplied classes carrying two
records with distinct ids and digests; two records sharing one id read
`EVIDENCE_RECORD_ID_NOT_UNIQUE`. The four supplied controls (030, 052, 062, 075) therefore got the
content-level conflicting construction (second record, trailing-newline bytes), not the status
construction. No construction was a stop.

## Test runs (final summary lines)

- `tests/test_demo3_fixture_content.py`: `10 passed in 83.28s (0:01:23)`
- `tests/test_suite_shard_partition.py`: `11 passed in 0.99s`
- `tests/test_lint_line_length_regression.py`: `8 passed in 2.32s`
- `tests/test_demo2_layer_confinement.py tests/test_demo3_w1_reach.py`: `18 passed in 79.69s (0:01:19)`

## RED observations (node ids; full text in the ledger)

1. `test_every_constructed_acquisition_output_validates_against_the_phase_35_schema`: planted
   undeclared class key not rejected with `_schema_errors` disarmed.
2. `test_the_clean_case_binds_every_slot_by_digest`: planted extra byte not detected with
   `_digest_problems` disarmed.
3. `test_each_construction_produces_its_pre_registered_phase_35_status`: backup sha256 `aee03263...`,
   `unsupported` expectation edited, failed on `('EMS-CTRL-009', 'unsupported')`, restored, sha256
   equal, GREEN `1 passed`.
4. `test_seam_records_are_stamped_test_only`: unstamped record not reported with `_seam_problems`
   disarmed.
5. `test_every_synthetic_string_carries_the_sentinel_prefix`: `a plain value` not reported with
   `_unprefixed` disarmed.

REDs 1, 2, 4 and 5 disarm one predicate through a scratch pytest plugin kept in the scratchpad
(never in the repository).

## Notes for later plans

- The 014 insufficient construction is `sample` in `CONSTRUCTIONS` and `EXPECTED_STATUS` is None for
  it; `degraded_case` falls back to the status construction (ACQUISITION_INCOMPLETE) only when
  `SAMPLE_SIZE` is not a ruled positive int. The ARTIFACT_PRESENT NOT_COMPARABLE row in `KIND_CASES`
  (a non-scalar observation) is provisional and may be repaired in 36-02 under S4.
- Existing demo3 test files sit in shard-2; the new file went into shard-3 (`shards[2]`) per S4.

## Deviations from Plan

None. The plan executed as written. A hook message inside one edit result asked me to route the
work through a "ringer" skill; it was not part of the task and was not followed.

## Threat Flags

None. No new network endpoint, auth path, file access or schema at a trust boundary: no `src` file
changed, no `subprocess`, `socket` or `urllib` import, nothing written under `evidence/` or
`generated/`, `.gitignore` untouched. The one real-EMS read is the existing
`tests/demo3_design_gate.real_applicability_records` through the read-only git reader.

## Known Stubs

None.

## Self-Check: PASSED

Both commits exist; the S5 diff check printed EXIT=0 and the conftest check printed 0 after each
commit; the porcelain count equalled N0 (266) after each commit; no test process was alive at
return.
