---
phase: 35-acquisition-for-the-four-classes
plan: 02
subsystem: evidence-acquisition
tags: [demo2, load-bearing, chain-legs, zero-argument-seams, provider-injection]
requires: [35-01]
provides:
  - tests/test_demo2_chain_load_bearing.py (20 legs plus 4 chain-integrity tests)
  - tests/test_demo2_seam_contracts.py (zero-argument, no-import, provider-injection tests)
key-files:
  created:
    - tests/test_demo2_chain_load_bearing.py
    - tests/test_demo2_seam_contracts.py
  modified:
    - tests/suite_shards.json
    - .planning/phases/35-acquisition-for-the-four-classes/35-RED-OBSERVATIONS.md
requirements: [ACQ-05, ACQ-01, ACQ-04]
---

# Phase 35 Plan 02: Chain load-bearing legs and seam contracts Summary

All 20 chain positions (7 seam, 3 run, 10 class) are proven load-bearing by one disarm-and-restore
leg each; the zero-argument and no-provider-import contracts carry planted controls; and the
unchanged demo1a repository and platform providers are injected as two of the six seams.

## Commits

- `6ed184bca9` test(35-02): Task 1 (leg file, shard row, ledger section).
- `f1d0c70942` test(35-02): Task 2 (seam-contract file, shard row, ledger section).

## Results (pytest final summary lines)

- `tests/test_demo2_chain_load_bearing.py`: `24 passed in 0.58s` (20 legs + 4 integrity tests).
  Together with the two 35-01 files: `137 passed in 1.55s`.
- `tests/test_demo2_seam_contracts.py`: `6 passed in 5.09s` first run; `6 passed in 4.44s` after
  the disarm restores.
- `tests/test_suite_shard_partition.py`: `11 passed in 7.37s` (Task 1), `11 passed in 0.93s` (Task 2).
- `tests/test_lint_line_length_regression.py`: `8 passed in 5.18s` (Task 1), `8 passed in 2.21s` (Task 2).
- S5 byte-stability: `EXIT=0` after both commits. Porcelain count 265 equals N0 after both commits.
  `git diff --quiet -- src; echo EXIT=$?` printed `EXIT=0` after the last restore.

## Measured follow-ons (all 20 equal the pre-registered table; none differed)

Seam (neutralised predicate, then): CLASS_NOT_SUPPLIED -> refused None, one record of class
EMS_REPOSITORY_EVIDENCE; NOT_BYTES -> DIGEST_MISMATCH; DIGEST_MALFORMED -> DIGEST_MISMATCH;
DIGEST_MISMATCH -> refused None, record digest equals the recomputed digest, not the supplied one;
PROVENANCE_INCOMPLETE, ISSUER_UNKNOWN, RECORD_FIELDS_MALFORMED -> refused None.
Run: TARGET_NOT_RESOLVED, PROFILE_UNUSABLE, MINIMUM_COUNTS_UNUSABLE -> RUN_ACCEPTED, six ACQUIRED.
Class: all ten (SOURCE_UNAVAILABLE, ARTIFACT_REFUSED, NOT_FIXTURE_MARKED, RECORD_MALFORMED,
WRONG_CLASS [stamped record kept], ID_NOT_UNIQUE, SUPPLIED_METADATA_MALFORMED,
REPOSITORY_COMMIT_MISMATCH, ACQUISITION_INCOMPLETE, EVIDENCE_MISSING) -> that class ACQUIRED, the
other five ACQUIRED before, during and after the disarm.

## RED evidence (verbatim in 35-RED-OBSERVATIONS.md)

Four out-of-test file disarms (Task 1) each failed their own status assertion; two scanner disarms
(Task 2) each failed their planted assertion. sha256 before and after every restore were equal.

## Deviations from Plan

- None in code or assertions; no `src` file changed. The orchestrator-seam chain-integrity tests
  spy every predicate of a chain via monkeypatch to compare each `checks` answer with a fresh call
  of the named predicate on the same recorded state (the plan's phrase "on the same state").
- The Task 2 `_supplied_kwargs` helper is reused from `test_demo2_supplied_artifact_seam` (an
  import, not a copy).

## Known Stubs

None.

## Threat Flags

None. Test-only plan; the new tests spawn one local `git diff --quiet` subprocess, no network.

## Self-Check: PASSED (both commits in git log; both new test files and the ledger sections present)
