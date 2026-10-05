---
phase: 35-acquisition-for-the-four-classes
plan: 03
subsystem: evidence-acquisition
tags: [demo2, recorded-fixtures, inert-placeholders, ems-sweep, design-03]
requires: [35-01, 35-02]
provides:
  - tests/fixtures/demo2/{service,organizational,application,ems}/ (artifact.txt and supplied.json)
  - tests/demo2_fixture_corpus.py (loaders and seam builders)
  - tests/test_demo2_recorded_fixtures.py (ingestion, tamper, provenance, disclosure, DESIGN-03)
  - tests/test_demo2_fixture_sweep.py (SC2 sweep with planted controls)
key-files:
  created:
    - tests/test_demo2_recorded_fixtures.py
    - tests/test_demo2_fixture_sweep.py
    - tests/demo2_fixture_corpus.py
  modified:
    - tests/suite_shards.json
    - .planning/phases/35-acquisition-for-the-four-classes/35-RED-OBSERVATIONS.md
requirements: [ACQ-01, ACQ-02, ACQ-03, ACQ-04]
---

# Phase 35 Plan 03: Recorded fixtures and the SC2 sweep Summary

Four inert placeholder fixtures (one per supplied class) are each ingested by the shared
`SuppliedArtifactSeam`, refused on a tampered byte or a stripped provenance field, and carry the
computed disclosure; one named sweep walks the whole fixture tree and finds no EMS-issued record.

## Commits

- `60fc55cb64` test(35-03): Task 1 (eight fixtures, corpus helper, recorded-fixture tests, shard row, ledger).
- `28f6a91a01` test(35-03): Task 2 (sweep test, shard row, ledger).

## Fixture digests (sha256 of artifact bytes, computed by script, never typed)

- service: `9362419e2348a310d360540e111a92ede9e47a7cf575c1cc6352c9faac089092`
- organizational: `d9d208e4278399ea9b24e90f00a1081b27ac5b21a852a3be5c95568e3612845d`
- application: `127c697d185c766d8284a94b0fc56c9722f5bacb65f7aac82bef261896e6497e`
- ems: `8de46fd011abf4ba35d74a4cbea3a964d24f0b0c6362c75025e13d97b634e462`

## Census (pre-registered figure reproduced)

`{"json_files": 34, "ems_class_fixture_files": 2}`, asserted by
`test_no_fixture_carries_an_ems_issued_record`; it did not differ. `git ls-files tests/fixtures/demo2`
lists 8 files.

## Results (pytest final summary lines)

- `tests/test_demo2_recorded_fixtures.py`: `44 passed in 0.21s` (after restore; `44 passed in 0.38s` first).
- `tests/test_demo2_fixture_sweep.py`: `20 passed in 0.21s`.
- `tests/test_demo3_w1_reach.py`: `5 passed in 63.88s (0:01:03)`.
- `tests/test_aa4_suite_credential_sweep.py`: `29 passed in 73.52s (0:01:13)`.
- `tests/test_suite_shard_partition.py`: `11 passed` (Task 1 and Task 2); `tests/test_lint_line_length_regression.py`: `8 passed in 3.29s`; both together after Task 2: `19 passed in 2.75s`.
- S5 byte-stability `EXIT=0` after both commits; porcelain 265 == N0 after both commits.

## RED evidence (verbatim in 35-RED-OBSERVATIONS.md)

- Task 1: appended one byte to the service artifact; the service case failed on
  `assert envelope["refused"] is None` (`SUPPLIED_ARTIFACT_DIGEST_MISMATCH`); sha256 before and after
  restore equal.
- Task 2: disarmed the `issuer` arm of the sweep; the planted-issuer test failed on its own assertion
  (`[] == ['demo2/service/supplied.json: issuer is EMS']`); sha256 before and after restore equal.

## Deviations from Plan

- Added one extra test, `test_the_fixture_directory_holds_exactly_the_eight_files`, to
  `tests/test_demo2_recorded_fixtures.py` (additive; no assertion weakened).
- Ordering: the sweep test file was held out of the tree during the Task 1 partition and line-length
  gates (it was not yet in the shard manifest), then restored for Task 2. No content change.
- No `src` file changed. No developer stop.

## Known Stubs

None. The fixtures are deliberate inert placeholders (D35-07), proving plumbing only.

## Threat Flags

None. Test-only plan; no network, no credentials, nothing under `evidence/` or `generated/`.

## Self-Check: PASSED (both commits in git log; eight fixtures, corpus helper and both test files present)
