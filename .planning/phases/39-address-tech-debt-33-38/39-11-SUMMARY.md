---
phase: 39-address-tech-debt-33-38
plan: 11
subsystem: debt-disposition
tags: [checkpoint, disposition, consistency-test]
requires: [39-10]
provides:
  - disposition rows after the performed checkpoint, citing R39
  - test_every_accepted_row_reads_ruled_and_every_ruled_row_was_accepted
key-files:
  modified:
    - .planning/phases/39-address-tech-debt-33-38/39-DISPOSITION.md
    - tests/test_demo3_debt_checkpoint.py
metrics:
  commit: 0cc6553d00b955fd182a20f95febf7a6778c38ad
  completed: 2026-10-12
---

# Phase 39 Plan 11: Checkpoint outcome carried into the disposition rows Summary

Performed branch. 24 checkpoint-routed rows now read `ruled`, each citing the checkpoint record's
path, R39 in full and its block; 5 stay NOT YET RULED; a carried-forward section lists the 9 open
rows by id; a two-way consistency test (with seven planted cases) proves it.

## Branch and R39

- Branch: performed.
- R39 = `ac4940634d5f80a7b71095f336d69a8ca6329503` (named by the dispatch; confirmed from the tree).
  `git rev-list HEAD | grep -cx R39` printed 1; the commit has one parent
  (`3069507ff4b5ca8eaaa5c277c19de6a3379b84ec`) and `git show --name-status` lists only
  `M .planning/phases/39-address-tech-debt-33-38/39-CHECKPOINT-DEBT-ACCEPTANCE.md`; blob at R39 and
  blob at HEAD are both `46569f8b78434006376a821465ca6483f4040300`; `git diff --quiet R39 HEAD --
  <record>` exited 0; `checkpoint_problems` and `pin_problems` over the blob were both `[]`.
- Rows were read by script from the blob at R39 (`accepted_rows` and each block's selection line);
  no answer was taken from the dispatch prompt or from 39-10-SUMMARY.md.
- The checkpoint record was not edited, re-ruled or re-verified.

## State tally

| | closed | ruled | NOT YET RULED |
|---|---|---|---|
| before | 11 | 12 | 33 (29 checkpoint-routed, 4 close-run) |
| after | 11 | 36 | 9 (5 checkpoint-routed, 4 close-run) |

Ruled by the blob at R39 (block selection `"Accept"`), by group: G1 TD33-04b TD33-05 TD33-06; G3
TD35-01b TD35-03 TD36-02; G4 TD35-02 TD35-05 TD35-06c TD36-03 TD37-04 TD37-06 TD37-07b TD38-06b;
G5 TD34-02b TD37-10 TD38-01b TD38-05b TD38-06a TD38-07b TD38-08 TD38-09; G6 TDMS-04b; G7 TDMS-01b.
Block G2's selection in the blob is `"Not ruling now"`; its five rows stay NOT YET RULED.

Carried forward (NOT YET RULED): TD33-01, TD33-02, TD33-04a, TDMS-01c (close-run); TD34-01, TD36-04,
TD38-10, TDMS-02, TDMS-03 (checkpoint:G2). No row was pulled out under Other; no gap plan is
written or assumed.

Tally lines in the record:
- As written: `Tally after plan 39-11: 11 closed, 36 ruled, 9 NOT YET RULED (5 routed to a checkpoint group, 4 to the close run). The tally in the preamble is the plan 39-07 figure and is not edited.`
- As rehearsed for 39-12: `Tally after plan 39-12: 15 closed, 36 ruled, 5 NOT YET RULED (5 routed to a checkpoint group, 0 to the close run).`

## Task 1 commit

`0cc6553d00b955fd182a20f95febf7a6778c38ad` (`feat(39-11)`), exactly the two files. Record
numstat: 47 added, 29 removed (the 29 checkpoint-routed rows). 0 CR bytes. Rewritten by a script
(`write_bytes`, LF only). Routes unchanged; Evidence text appended only (path, R39, block id,
selection line copied from the blob).

## Tests added to tests/test_demo3_debt_checkpoint.py (additions only)

- `test_every_accepted_row_reads_ruled_and_every_ruled_row_was_accepted`: both directions; each
  ruled row passes `ruled_row_problems`; all cite one commit; `disk_record_problems(commit,
  <on-disk bytes>) == []`; carried list equals the NOT YET RULED rows with their routes; latest
  tally line equals counted states.
- `test_a_disposition_that_disagrees_with_the_checkpoint_is_reported`, seven planted cases, each its
  own message: `declined_but_ruled` and `other_but_ruled` ("TD33-05: reads ruled but the record
  holds no Accept covering it"); `accepted_left_open` ("TD33-05: the record accepts it but it reads
  NOT YET RULED"); `missing_from_carried` ("TD34-01: reads NOT YET RULED but is missing from the
  carried-forward list"); `carried_but_accepted` ("TD33-05: is in the carried-forward list but does
  not read NOT YET RULED"); `two_commits` ("TD33-06: cites <b*40> where TD33-04b cites <a*40>");
  `disk_one_byte` ("the record on disk differs from its blob at <a*40>").
- `test_the_latest_tally_line_must_equal_the_counted_states`: only the LAST `Tally after plan` line
  is judged, so 39-12's later line does not fail it.
- Helpers: `carried_forward`, `tally_problems`, `consistency_problems`, `_planted_rows`,
  `_with_row`, `_planted_problems`, `_tally_line`, constants `CARRIED_HEADING`, `COMMIT_B`,
  `PLANTED_DISPOSITIONS`.

## Orchestrator additions (orchestrator decisions, not developer rulings)

A (CR39-C1/CR39R2-W2): done as above; same-commit and on-disk-equals-blob checks live in
`consistency_problems`. B (CR39R3-W3): tally line added in the new section, preamble untouched.
C: rehearsed in memory before the commit. The four close-run rows set to closed/check, each naming
`tests/test_demo3_debt_suite_measurement.py::test_the_measurement_record_is_current` (file does not
exist), the four ids dropped from the carried list, a second tally line added. Stubbed only:
`_module_functions` (returns a function set for that one path) and `_spelled_as_listed` (True for
that one relative path); every other path went through the real functions. Results, all `[]`:
table_shape_problems, coverage_problems, closed_pin_problems, closed_row_problems,
ruled_pin_problems, citation_route_problems, citation_pin_problems, carried_forward defects,
consistency_problems, tally_problems, carried-vs-open. The test did not need a change to read the
latest tally line beyond what it already does (it reads the last one).

## Task 2: readiness runs (each one process at a time, own summary line)

- Task 1 verify, checkpoint + records files: `137 passed in 108.28s (0:01:48)`.
- Eight Phase 39 files together: `241 passed in 158.04s (0:02:38)`.
- tests/test_suite_shard_partition.py: `11 passed in 1.58s`
- tests/test_demo3_seam_isolation.py: `13 passed in 1.84s`
- tests/test_demo3_run_request_ruling_record.py: `10 passed in 56.65s`
- tests/test_demo3_run_request_ruling_builder.py: `26 passed in 20.52s`
- tests/test_demo3_run_request_hygiene.py: `15 passed in 28.13s`
- test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record: `1 passed in 19.43s`
- test_lint_line_length_regression.py::test_no_tracked_python_file_carries_an_over_length_line: `1 passed in 0.39s` (also `1 passed in 0.29s` right after the commit)
- test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository: `1 passed in 1.11s`
- test_aa4_launcher_purity.py::test_no_key_material_in_repository: `1 passed in 0.14s`
- tests/test_demo3_fixture_run_file_hygiene.py: `10 passed in 9.64s`
- tests/test_demo2_layer_confinement.py: `13 passed in 1.13s`
- `git diff --quiet 87b5711700 HEAD -- .gitignore pyproject.toml CLAUDE.md src schemas contracts docs`: EXIT=0.
- `git diff --name-status 87b5711700 HEAD -- ':(glob).planning/phases/3[3-8]-*/**'`: exactly `A	.planning/phases/35-acquisition-for-the-four-classes/35-UAT.md`.

## Deviations

None from the plan. Dispatch addition B put the tally line in the new section as a prose line
(plan bound on removed lines kept at 29). Task 2 runs were chained in one background shell script
(each a separate pytest process, strictly sequential).

## Hand-over for the orchestrator

- Still NOT YET RULED: TD34-01, TD36-04, TD38-10, TDMS-02, TDMS-03 (G2, "Not ruling now"); close-run
  rows TD33-01, TD33-02, TD33-04a, TDMS-01c wait for plan 39-12 and the close run.
- No Other answer exists; no gap plan is needed or written.
- Plan 39-12 inputs: the four close-run rows must become closed/check naming a new test node in an
  existing function of a real file; remove their four list items from the carried-forward section and
  add a `Tally after plan 39-12:` line in the exact format above; do not touch the Cited rulings
  table, the preamble tally or the checkpoint record.
- Tracking files (STATE, ROADMAP, REQUIREMENTS) were not touched.

## Self-Check: PASSED
