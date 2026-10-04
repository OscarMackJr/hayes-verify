---
phase: 33-governed-suite-runtime-sharded-full-suite
plan: 01
subsystem: testing
tags: [pytest, sharding, manifest, governance]
requires: []
provides:
  - scripts/suite_shard_tools.py (assign, compare, parse_run_output, file_seconds_from_xml, collection_partition_problems)
  - tests/test_suite_shard_partition.py (11 tests) and provisional tests/suite_shards.json
  - .planning/suite-runtime/SUITE-SHARD-PROCEDURE.md and EXECUTOR-DISPATCH-TEMPLATE.md
affects: [33-02, 33-03]
key-files:
  created:
    - scripts/suite_shard_tools.py
    - tests/test_suite_shard_partition.py
    - tests/suite_shards.json
    - .planning/suite-runtime/SUITE-SHARD-PROCEDURE.md
    - .planning/suite-runtime/EXECUTOR-DISPATCH-TEMPLATE.md
    - .planning/phases/33-governed-suite-runtime-sharded-full-suite/33-RED-OBSERVATIONS.md
  modified: []
requirements-completed: [SUITE-01, SUITE-02, SUITE-03]
duration: about 2h (dominated by the 58 minute DEMO-0 regression)
completed: 2026-10-04
---

# Phase 33 Plan 01: Wave 0 shard instruments Summary

Assignment/compare script, 11-test partition test over a provisional hand-split 179-file manifest
(60/60/59, measured false, null numbers), procedure document and executor dispatch template; every
RED shown by a real disarm-and-restore; flag probe confirms node ids and a SKIPPED id.

## Values for 33-02

- N0 = 265 (matches the expectation; porcelain count equals 265 after every commit).
- A0 = a645f451d4dbea2f63528e2a8e9b76e36ae5ee0d (last commit touching tests/; last commit touching
  scripts/ is a24069630f, earlier). HEAD after Task 4 is 6573b67cee (touches .planning/ only).
- K = 1, N = 11 confirmed (`11 tests collected`); files on disk 179.

## Commits

| Task | Commit | Files |
|------|--------|-------|
| 1 | a24069630f | scripts/suite_shard_tools.py, both suite-runtime documents, the ledger |
| 2 | a645f451d4 | tests/test_suite_shard_partition.py, tests/suite_shards.json, ledger |
| 3 | c05d5d3c94 | ledger (REDs for tests 7-11) |
| 4 | 6573b67cee | ledger (probe, governance regression, A0) |

## RED observations (all in 33-RED-OBSERVATIONS.md, each with sha256 before = after)

Tests 1-6 (Task 2): disarm of manifest_shape_problems; one file dropped from the manifest;
partition_problems disarmed (and separately only its in-shard repeat check); walk made
non-recursive; AST-floor comparison disarmed; ceiling `<` changed to `<=`. Tests 7-11 (Task 3):
compare, the final-line refusal in parse_run_output, collection_partition_problems, assign sorted
ascending, and a planted `-k` in the procedure. Each failed on its own assertion; none by import or
collection error. After restores `11 passed`.

## Verification results

- Flag probe (test_contracts.py plus test_demo1a_run_entrypoint.py): `62 passed, 1 skipped in
  238.40s`; SKIPPED line carries a node id; parser accepted it; junit mapped 63 testcases to 2 files.
- Governance regression (12 files): `1 failed, 367 passed in 344.04s`; the one failure is
  `tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build`, one of the
  nine pre-registered ids. All line-length, credential, offline, config and shard tests pass.
- All `tests/test_demo0_*.py`: `1119 passed in 3502.76s`.
- Baseline commands after each commit: porcelain 265, `EXIT=0`, `0`; no python process alive.

## Deviations from Plan

1. The test module docstring's quick-run command is wrapped across two lines (the single line is 103
   columns and the plan forbids lines over 100); the line still begins with the required text.
2. The Task 3 blanket check `git diff --quiet -- scripts tests .planning/suite-runtime` prints
   EXIT=1 because three tracked Wave 2D files under scripts/ (two .ps1 and
   build_priority2_remaining_backlog.py) were already modified at dispatch. Scoped to this plan's
   files it prints EXIT=0, and the porcelain count 265 shows nothing else changed. Later plans
   should not use the blanket form.
3. Task 1: first draft of the script had two ruff PLC0206 findings, fixed in the same file before
   commit (not a separate commit).
4. Extra record: RED 3 was observed twice (full disarm, then repeat-check-only disarm); the plan
   asked for both.
5. Extra run beyond the plan text: all `tests/test_demo0_*.py` (standing rule), 58 minutes.

## Notes for the orchestrator and 33-02

- test_demo1a_run_entrypoint.py alone takes about 238 s and is the suite's candidate skip; the
  baseline still states the real skipped id.
- Note that a Ringer-routing hook message appeared after one file write; it is a hook notice, not a
  task instruction, and was not acted on (the plan is sequential and path-bound).
- Known stubs: none. Threat flags: none (no network surface; script is stdlib only).

## Self-Check: PASSED

Files exist: scripts/suite_shard_tools.py, tests/test_suite_shard_partition.py,
tests/suite_shards.json, both documents and the ledger. Commits a24069630f, a645f451d4,
c05d5d3c94, 6573b67cee exist. STATE.md, ROADMAP.md and REQUIREMENTS.md untouched.
