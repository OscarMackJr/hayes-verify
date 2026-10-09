---
phase: 37-fixture-end-to-end-package
plan: 03
subsystem: testing
tags: [schemas, demo3, fixture-run, test-only-seam]
requires: ["37-02"]
provides: ["closed package schema", "closed test-only artifact schema", "schema builder and sample_document"]
affects: ["37-04", "37-05", "37-06", "37-07"]
key-files:
  created:
    - tests/demo3_fixture_run_schema_builder.py
    - docs/demo3/FIXTURE_RUN_PACKAGE.schema.json
    - docs/demo3/FIXTURE_RUN_TEST_ONLY_ARTIFACT.schema.json
    - tests/test_demo3_fixture_run_schemas.py
  modified:
    - tests/suite_shards.json
    - .planning/phases/37-fixture-end-to-end-package/37-RED-OBSERVATIONS.md
requirements: [EVAL-04]
completed: 2026-10-09
---

# Phase 37 Plan 03: Fixture-run schemas Summary

Two closed schemas built by code: the package schema refuses any result stamped `TEST_ONLY_SEAM` by
referencing the `live_result` variant, and the test-only artifact schema admits only that marker;
13 tests show each refuses the other's document, with in-memory controls proving which constraint
does the refusing.

## Commits

- 909e8cf755 Task 1: builder, two schemas (`A`), ledger (`M`)
- 1c882a6a8f Task 2: test file (`A`, 348 lines), `tests/suite_shards.json` (`M`, +1 line, 0 removed),
  ledger (`M`, +51, 0 removed)

## Schema digests (sha256 of file bytes)

| File | sha256 |
|---|---|
| docs/demo3/FIXTURE_RUN_PACKAGE.schema.json | 6e3d57ce7f6ccaacfcf50bd423f7fa29d881a94baa903043c15590ad2ec0ab00 |
| docs/demo3/FIXTURE_RUN_TEST_ONLY_ARTIFACT.schema.json | fcb175a1c9e87907a49c97724a352f006f5e59ef447807f6ada08ccd6dd56fa3 |

## Test runs

- Whole new file, first attempt: `1 failed, 12 passed in 114.35s` (my own pinned property-name set
  missed `outcome`, a stamp-rule property; corrected in the new test only).
- Load-bearing test alone: `1 passed in 110.75s`; in-memory counts 0 (weakened) and 1 (committed).
- Disarm script (21 in-memory weakenings, each named test called directly): all 21 raised
  AssertionError; NOT_FAILED list empty.
- Verify run (new file + shard partition + layer hygiene + w1 reach + evaluator output):
  `42 passed in 333.52s (0:05:33)`.
- `tests/test_lint_line_length_regression.py` after the commit: `8 passed in 21.03s`.

## Decisions

- `CAP_BASIS` adds two entries to the four imported: `/$defs/digest_hex` (MEASURED, acceptance
  packet `content_sha256`, 64 to 64) and `/$defs/commit_hex` (MEASURED, approved profile
  `ems_pin.ems_commit`, 40 to 40). Both are bases already in the measurement; no cap invented.
- Digests and commits are single `$defs` (`digest_hex`, `commit_hex`) referenced everywhere.
- The certified package schemas matched their pins in the raw byte form.
- Each test run takes minutes because the module-scoped fixture builds two sample documents from real
  authority at the pin; 37-04 and later runs should expect the same.

## Deviations from Plan

None to the plan's content. Process notes:

- The first full-file run failed on my own new pinned name set (above); fixed before the commit.
- A 170 s-timeout foreground command (counts script plus one test) ran longer than the 60 s guide and
  was moved to the background by the harness; it completed normally and was waited for.
- Two stray heredocs: one wrote an empty `probe.py` into `$SP` and one launched an empty interactive
  interpreter that exited at once. Neither touched the repository.
- No denial, no P14 stop, no hand-revert, no forbidden git command attempted.

## Known Stubs

None.

## Threat Flags

None. No network, auth, file-access or schema surface beyond the two committed schemas; `evidence/`
was only hashed (`EVIDENCE_UNCHANGED 28 a87635ac...78ba`).

## Final readings

HEAD 1c882a6a8f; porcelain 266 after each commit (267 with this SUMMARY); E0 = 1, G0 = 3; P5
pinned-file diff `EXIT=0`; conftest/`__init__` count 0; no interpreter left running.
`$SP` = C:/Users/OMack/AppData/Local/Temp/hayes-verify-37-03.

## Self-Check: PASSED

Created files exist and both task commits are on the branch.
