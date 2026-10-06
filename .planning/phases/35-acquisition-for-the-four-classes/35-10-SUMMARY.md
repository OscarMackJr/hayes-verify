---
phase: 35-acquisition-for-the-four-classes
plan: 10
subsystem: acquisition
tags: [gap-closure, totality, ast-pin, CR35R3-W1, CR35R3-W2, R35-G6, R35-G7]
requires: [35-09]
provides:
  - boundary copy bounded in work (memoised by identity) and inside the never-raise guard
  - the D35-05 dispatch pin with 12 planted forms; the seam docstring names its enforcing test
  - T-35-104 citation correction in the ledger
key-files:
  modified:
    - src/hayes_verify/demo2_evidence_acquisition.py
    - src/hayes_verify/demo2_supplied_artifact_seam.py
    - tests/test_demo2_evidence_acquisition.py
    - tests/test_demo2_acquisition_output.py
    - tests/test_demo2_supplied_artifact_seam.py
    - .planning/phases/35-acquisition-for-the-four-classes/35-RED-OBSERVATIONS.md
requirements: [ACQ-01, ACQ-02, ACQ-03, ACQ-04, ACQ-05]
---

# Phase 35 Plan 10: Boundary copy bounded in work; shared state pinned to the dispatch Summary

`_plain` now memoises every container by identity and runs inside `_call_seam`'s never-raise guard
(any `Exception`, `MemoryError` and `RecursionError` included, becomes
`SOURCE_FAILURE_ENVELOPE_MALFORMED`), and a three-rule AST scan (R6-R8) pins the shared `state` to
the one `_SEAM_CHECKS` dispatch.

## Commits

- `27f9f0eac5` fix(35-10): boundary copy bounded in work and inside the never-raise guard (CR35R3-W1)
- `1c7848b20e` test(35-10): the shared state reaches only the registered predicates (CR35R3-W2)

## Summary lines

- Before: nine files `447 passed in 20.87s`.
- Task 1: evidence alone `151 passed`; output alone `36 passed`; seam, evidence, chain `313 passed`;
  nine files `475 passed in 11.81s`; line-length gate `8 passed`.
- Task 2: seam alone `135 passed in 1.05s`; nine files `490 passed in 14.67s`; line-length gate
  `8 passed in 12.15s`.

## W1 count observation (`_plain` calls of the whole acquisition)

Baseline 164; `shared-dag-ignored-key` 286; `shared-dag-declared-item` 286; `shared-dag-records` 278;
`shared-dict-dag` 286; `cyclic-list-twice` 291; `cyclic-envelope` 921; `shared-dag-target` 286;
`shared-dag-profile` 286. Equal to the pre-registered figures.

## W2 observation

For the review's four forms (`globals-namespace-dispatch`, `tuple-index-dispatch`,
`module-table-dispatch`, `computed-key-helper`): `_artifact_byte_use_problems` `[]`,
`_state_and_self_reach_problems(...)[0]` `[]`, attribute intersection `set()`, new scan non-empty.
The rule matrix equals the planner's; the real source reads `([], 1)`.

## RED and disarm record (details in 35-RED-OBSERVATIONS.md)

- Task 1 test-first REDs: `_CopyWorkExceeded: 5001` on `[shared-dag-ignored-key]` and
  `[cyclic-list-twice]`, `MemoryError` on `[memory-error-service]`; non-REDs `[cyclic-envelope]` and
  `[real-seam-envelope]` passed. R10-W1a (`assert 5004 <= 5000`), R10-W1b (`MemoryError`), R-K3
  (`assert () == ('<list>',)`); module sha256 equal after each restore.
- Task 2 test-first REDs follow **R35-G7 (two stubs)**: a `([], 1)` stub fails
  `[tuple-index-dispatch]` on `assert [] != []`; a `([], 0)` stub fails
  `test_the_shared_state_reaches_only_the_registered_predicates` on `assert 0 == 1`. R10-W2a, R10-W2b,
  R10-W2c each fail their node on `assert [] != []` while the real-source test passes; test file
  sha256 equal after each restore.

## Removed-line audit (against b36682b273)

`35-09-PLAN.md` unchanged; test files: output `9 0`, evidence `269 0`, seam `338 0`; ledger append
only; seam module one hunk `@@ -20,3 +20,5 @@` inside the docstring; schema, builder, sweep and chain
file sha256 equal to B10; S5 `EXIT=0`; porcelain 265 = N0.

## T-35-104 correction

Recorded in the ledger as `## 35-10 — T-35-104 citation correction`: T-35-104 is enforced by
`test_the_fixture_sweep_fires_on_a_json_shaped_issuer_outside_a_json_file` with R-W4b; R-W4a stays
under T-35-103 only.

## Threat Flags

None.

## Deviations

- Task 2 test-first RED registration was corrected by developer ruling R35-G7 (two stubs) after the
  literal `([], 0)` stub failed `[tuple-index-dispatch]` on the precondition rather than `!= []`.
  No figure changed.
- In ruff-clean form the planted-form tuples use parenthesised string concatenation and the
  `predicate`/`_SEAM_CHECKS` checks in R7 are split across two statements (lint only; same logic).
- The disarms insert an early `return` as the first body statement rather than deleting the body.

No other stops; no denials.
