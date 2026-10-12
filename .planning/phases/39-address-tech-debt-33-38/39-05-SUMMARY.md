---
phase: 39-address-tech-debt-33-38
plan: 05
subsystem: testing
tags: [crlf, checkout-independence, gate-02, tests-side]
requires: [39-04]
provides: [checkout-independent GATE-02 binding]
affects: [tests/demo3_run_request_ruling_builder.py, tests/demo3_run_request_gate.py]
requirements: [TD-02]
key-files:
  created: [tests/test_demo3_debt_checkout_independence.py, .planning/phases/39-address-tech-debt-33-38/39-RED-OBSERVATIONS.md]
  modified: [tests/demo3_run_request_ruling_builder.py, tests/demo3_run_request_gate.py, tests/suite_shards.json]
---

# Phase 39 Plan 05: Checkout-independent GATE-02 binding Summary

D39-05 (CR38R3-W1): the on-disk checkpoint comparison and the two header digests now accept a
CRLF checkout and still refuse a one-byte content change.

## Commits

- RED `c386f59ed9c2b3f4a9fd5cf6d879b504855ebfed`: new test file, manifest row, ledger.
- GREEN `134b76489e46fad6947ee03c3f429ee890547be8`: both builders, two added tests, ledger.

## Results

- RED: `2 failed, 7 passed in 24.56s`, failing nodes
  `test_the_on_disk_checkpoint_comparison_is_checkout_independent` and
  `test_the_skeleton_header_digests_are_checkout_independent`, builders unedited at that run.
- GREEN: new file `11 passed in 31.66s`; ruling_record 10, ruling_builder 26, gate 31, hygiene 15,
  packet 18, draft 10, all 0 failed.
- Builder numstat: ruling_builder `9 1`, gate `2 1`. Both LF-only.
- Ruling record sha256 unchanged: `38074b89a7cd0c744d1a3cfcaa5a117b2021ca044c0ff09d08e174d836549bf0`.

## Still checkout-dependent (not changed; forced assertion change would be a developer stop)

In `tests/test_demo3_run_request_ruling_record.py`:
- `test_run_request_record_binds_to_the_ruling_commit` (blob digest vs working-tree checkpoint digest,
  and its `b"\r" not in raw` assertion on the record file)
- `test_the_record_is_judged_against_the_checkpoint_at_head` (working-tree equality)

## Deviations

None. No pre-edit run of the six Phase 38 files was made; their counts are unchanged by construction.
