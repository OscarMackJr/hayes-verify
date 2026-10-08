---
phase: 36-collectors-evaluators-21-controls
plan: 11
subsystem: testing
tags: [demo3, expected-counts, post-criteria, pre-registration, D36-06]
requires:
  - phase: 36-09
    provides: docs/demo3/CRITERIA_RULING_RECORD.json (sha256 91659faecbc2c177258b270265cc82ec19e8d63014606ed81b1a3408852822b6)
provides:
  - docs/demo3/EXPECTED_COUNTS_POST_CRITERIA.{json,schema.json,md}, built by tests/demo3_post_criteria_builder.py
  - tests/test_demo3_expected_counts_post_criteria.py (fourteen test functions)
key-files:
  created: [tests/demo3_post_criteria_builder.py, docs/demo3/EXPECTED_COUNTS_POST_CRITERIA.json, docs/demo3/EXPECTED_COUNTS_POST_CRITERIA.schema.json, docs/demo3/EXPECTED_COUNTS_POST_CRITERIA.md, tests/test_demo3_expected_counts_post_criteria.py]
  modified: [tests/suite_shards.json, .planning/phases/36-collectors-evaluators-21-controls/36-RED-OBSERVATIONS.md]
requirements-completed: [EVAL-01]
completed: 2026-10-08
---

# Phase 36 Plan 11: Post-criteria expected counts Summary

The post-criteria pre-registration is committed, built by code from the ruled-criteria record through
the unchanged `derive`, bound to R = 268fca792c965df699d1f0ba7608faec8b421757 and stated as an
expectation. `docs/demo3/EXPECTED_COUNTS.json` is byte-unchanged.

## Counts (copied from the built record)
- fixture_evaluable 16 of 21 (complement 5); live_reachable 0 of 21 (complement 21).
- Not fixture-evaluable: 030 and 052 OWNER_ISSUED_RECORD_ONLY, 062 SHAPE_UNKNOWN, 075
  EMS_ISSUED_RECORD_ONLY, 033 CTRL_033_UNSUPPORTED_BY_DESIGN_RULED. The other 16 read
  FIXTURE_EVALUABLE_UNDER_RULING. Live: all 21 EMS_NOT_APPLICABLE_RULE_ABSENT.
- Equals the orchestrator's pre-registration exactly. Verify tuple printed `(21, 21, 0, 21, True, True)`.
- Open items: none (the criteria record's `open_items` is empty).
- sha256: record 8c42d50442c146652993365d0a17957def9438c69a471d28f5202c5daaea3229; schema
  2ac43cb2971da51c98594bcfb0331d630525ed0aa801c18d61d1128080f9c009; view
  d3eec72d882db51bfc71176010743c13b72c4e3364cbfb56706941f8fe149182; `EXPECTED_COUNTS.json`
  ae2c49c034ae17392fcb02a9d50610c31afe47d4c80b5c0d858c67f52343f46e (unchanged).

## Commits
- `81aa41d725` feat Task 1: builder, record, schema, view (four files, all A)
- `e2c6593b79` fix: schema repair (builder and schema only; record and view bytes unchanged)
- `89ffdb2b8c` test Task 2: test file and shard-3 row
- `cf41f5c9a5` docs: ledger (44 added, 0 removed)

## Runs
- file + shard partition + layer hygiene: `29 passed in 287.84s`
- Run (1), sixteen Phase 36 files: `969 passed in 850.38s (0:14:10)`
- Run (2), ten-file sample: `142 passed in 544.00s (0:09:03)`; known-failure check `failed=0 parsed=0 unknown=[] errors=0` EXIT=0 after its two negative controls (EXIT=1 planted-unknown, EXIT=0 planted-known)
- Run (3), every `tests/test_demo0_*.py`: NOT RUN. It is due and will be launched by the orchestrator
  (ORCHESTRATOR DEVIATION; precedent 27-06 and 36-18). The check script and its two planted files are
  at `$SP/check_failed_ids_known.py`, `planted-known.txt`, `planted-unknown.txt`.

## REDs (all in memory, scratchpad plugin `redplug.py`; details in the ledger)
value flip -> rebuild and agreement tests fail; ruling_commit flip -> binding test fails;
`post_criteria_rows` bypass -> rebuild test fails.

## Deviations
1. Task 1 schema defect (Rule 1): the open-item `control_id` pattern was in no pinned pattern set;
   found by reading the cap gate, repaired in the builder as an enum, schema rebuilt by the builder.
2. `blob_at_commit` returns a git object id, not text, so the plan's "sha256 of its blob at HEAD"
   is realised by comparing that id with the git blob id of the pinned bytes.
3. The plan's on-disk disarm REDs were done in memory (override rule 8); run (3) is the orchestrator's.
4. `tests/test_demo3_layer_hygiene.py` has an explicit stem list that does not name this file (nor
   the 36-09 and 36-10 files); the plan pre-registers no edit, none was made, and the test passes.

## Dependency
Phase 37 must not start without this record, and must compare against both it and
`docs/demo3/EXPECTED_COUNTS.json`; its package schema must refuse a TEST_ONLY_SEAM-stamped result
(36-CONTEXT.md Deferred). T-36-89 is accepted on that basis.

## Threat Flags
None. No new network, auth, file-access or schema surface at a trust boundary.

## Known Stubs
None.

## Self-Check: PASSED
Four commits present; `git diff --quiet 54e4589635 HEAD -- src` EXIT=0; checkpoint record identical
to R; no test process alive; porcelain 266 before this untracked SUMMARY.
