---
phase: 75-disclosure-semantics-gate
plan: 01
subsystem: planning-records / governance tests
tags: [D5DIS-01, disclosure, evidence-origin, v6.7, shards]
requires:
  - tests/demo3_run_fixtures/clean/manifest.json
  - hayes_verify.run_service_retained.WORKFLOW_SLOTS
  - hayes_verify.demo3_control_collectors.CONTROL_SLOTS
provides:
  - dated v6.7 evidence-origin disclosure record (21 controls)
  - tests/test_demo5_disclosure_record.py (derivation, record check, v6.7 byte check, negative controls)
affects:
  - tests/suite_shards.json (shard-1)
  - tests/suite_estimates.json
tech-stack:
  added: []
  patterns: [pure *_problems functions over in-memory plants, injected git runner]
key-files:
  created:
    - .planning/phases/75-disclosure-semantics-gate/75-DISCLOSURE-v67-evidence-origin.md
    - tests/test_demo5_disclosure_record.py
  modified:
    - tests/suite_shards.json
    - tests/suite_estimates.json
decisions:
  - "R75-01a (developer): assign tests/test_v67_outcome_record.py to a shard in 75-01"
  - "R75-01b (developer): drop tests/test_v67_outcome_record.py from Phase 75 verify sets"
metrics:
  completed: 2026-12-06
  tasks: 2
  files: 4
---

# Phase 75 Plan 01: v6.7 evidence-origin disclosure Summary

This plan adds a dated record that gives the evidence origin of each of the 21 v6.7 controls: synthetic fixture 14,
target-fetched 2 (033, 042), mixed 1 (039) and supplied placeholder 4 (030, 052, 062, 075). A named test re-derives
each origin from the committed fixture manifest and the imported slot constants. It also checks that the v6.7 records
are byte-unchanged against the v6.7 close commit and against HEAD.

## Commits

- `b86df7507a1862af10048a48b7ab32ed73f05181`: `test(75-01): v6.7 evidence-origin disclosure record and its derivation test (D5DIS-01, D75-01..03, Q7, Q11; R75-01a)`.
  Name-status: `A` record, `A` test, `M` suite_shards.json, `M` suite_estimates.json, and nothing else. Porcelain
  after the commit: 266, equal to PORC0.
- This SUMMARY: `docs(75-01): summary`, committed alone.

## RED evidence (Task 1)

The test file was run in full against the absent record, before the record existed:

```
FAILED tests/test_demo5_disclosure_record.py::test_the_disclosure_record_matches_the_committed_fixture
E       FileNotFoundError: [Errno 2] No such file or directory: 'C:\\temp\\standars\\hayes-verify\\.planning\\phases\\75-disclosure-semantics-gate\\75-DISCLOSURE-v67-evidence-origin.md'
2 failed, 5 passed in 1.53s
```

The second failure was `test_the_disclosure_check_is_load_bearing`, on the same missing file. The test module itself
imported cleanly, so this is not an ImportError.

Task 1 verify (`-k "pre_registered or derivation_is or byte or in_repo"`): `exit=0`, `5 passed, 2 deselected`. The
`^def test_` count is 7, and ruff check prints `All checks passed!` with format clean.

## Verify

- Full disclosure test: `.exit` 0, `7 passed in 1.35s`.
- First verify run, the full plan set: `.exit` 1, `1 failed, 118 passed in 79.02s`. The failure was
  `test_every_test_file_is_assigned_to_exactly_one_shard`, reporting `tests/test_v67_outcome_record.py is on disk but
  unassigned`. That gap predates this plan: the Phase 74 file was never in the manifest (AUD67-2).
- Final verify run, per R75-01b, without `tests/test_v67_outcome_record.py`:
  `tests/test_demo5_disclosure_record.py tests/test_suite_shard_partition.py tests/test_suite_shard_six_tools.py tests/test_v67_consumption_record.py tests/test_demo1b_consumption_record.py tests/test_lint_line_length_regression.py`.
  `.exit` 0, **`116 passed in 70.00s (0:01:09)`**.
- Interpreter: `hayes_verify.__file__` is `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`, so the
  interpreter check exits 0.
- Record: 21 `| EMS-CTRL-` rows; `compliant` appears 0 times; the only "13" is the Q11 note's quotation.

## Pre-registered figures, reproduced

- Manifest `records[]` has 20 entries, all sourced `fixture:synthetic/`. `supplied[]` has 4 entries (EMS-CTRL-030,
  052, 062, 075), each with issuer `FIXTURE_SYNTHETIC`.
- `run_service_retained.WORKFLOW_SLOTS` is `('S033_WORKFLOW_BLOB', 'S039_WORKFLOW_BLOB', 'S042_WORKFLOW_BLOB')`.
- `demo3_control_collectors.CONTROL_SLOTS` has 21 keys. 039's slots are S039_ENVIRONMENTS and S039_WORKFLOW_BLOB.
- The derived split, by exact id sets:
  - synthetic fixture 14: 009, 010, 011, 012, 013, 014, 015, 017, 018, 019, 020, 021, 022, 079;
  - target-fetched 2: 033, 042;
  - mixed 1: 039;
  - supplied placeholder 4: 030, 052, 062, 075.

  Total 21.
- `git rev-parse 'v6.7^{commit}'` is `a52080b2b5111858245a337e41a000018cba3614`.
- Pathspec file counts: 15, 31, 35, 13, 21, 7 and 5 for the directories, and 1 for each file pathspec. Of the
  constructed pathspecs, the consumption record is tracked. Of the close markers, only the `.planning/` one is tracked,
  so only it is included.
- Both `git diff --quiet` checks exit 0. This was measured at HEAD before any edit, and again by the test.

## Shard

`lightest_shard` returned **shard-1** (2992.53 s). The room rule (AST floor at or below the recorded count) holds:
the floor is 19 before, 26 with the disclosure test and 29 with the outcome test, against 57 recorded. Both files went
into shard-1's `files` in sorted order, and nothing else in the manifest changed. Estimates entries were inserted as
text, sorted by path, so the existing `166.90` stays byte-intact:
- `tests/test_demo5_disclosure_record.py`: 1.35, "7 passed in 1.35s".
- `tests/test_v67_outcome_record.py`: 0.35, "2 passed, 1 deselected in 0.35s". This was measured with
  `-k "not where_the_store_exists"`, so the store leg did not run for the measurement.

## Developer rulings (asked by the orchestrator, 2026-12-06)

Both rulings were asked through the orchestrator's own AskUserQuestion and relayed to this executor. They are recorded
verbatim as relayed.

**R75-01a.**
- Question: "Plan 75-01 stopped before its commit. Its verify set failed on one test:
  test_every_test_file_is_assigned_to_exactly_one_shard. The cause is that the Phase 74 file
  tests/test_v67_outcome_record.py was never assigned a shard (the carried AUD67-2 gap). The plan's own new test file
  is assigned correctly. How should 75-01 proceed?"
- Options: "Assign it in 75-01" / "Commit 75-01 as is" / "Stop the phase".
- Selected: "Assign it in 75-01".

**R75-01b.**
- Question: "The plan's verify set includes tests/test_v67_outcome_record.py. That test hashes package.json,
  terminal.json and manifest.json under the local v6.7 store whenever the store exists. It is hash-only and writes
  nothing, and it already ran once. My dispatch rule said no store path is read, and Q10 grants store reads to the
  Phase 78 render. Should the remaining Phase 75 verify runs include that test?"
- Options: "Drop it from verify sets" / "Keep it, disclosed".
- Selected: "Drop it from verify sets".

## Agent picks (not rulings)

Each item below is an agent pick (not a ruling):
- the file names `75-DISCLOSURE-v67-evidence-origin.md` and `test_demo5_disclosure_record.py`;
- the slot-to-control map, taken from `demo3_control_collectors.CONTROL_SLOTS`;
- the v6.7 close commit `a52080b2b5111858245a337e41a000018cba3614` (tag `v6.7`) as the base of the byte check;
- including `.planning/v6.6-MILESTONE-START-RULINGS.md` and `src/hayes_verify/run_service_terminal.py` in the
  byte-checked set;
- the wording of `STATEMENT_SENTENCE`.

## Deviations from Plan

1. **Widened manifest edit (R75-01a).** Besides the plan's own file, `tests/test_v67_outcome_record.py` was assigned to
   shard-1 and given an estimates entry. This closes AUD67-2's unassigned file. The plan said "Change nothing else in
   the manifest"; the developer ruled the widening.
2. **Store read during the first verify run (R75-01b), disclosed.** The plan-prescribed verify set included
   `tests/test_v67_outcome_record.py`. Its test `test_the_sealed_package_matches_the_outcome_record_where_the_store_exists`
   ran, with no skip line in the output. So it hashed `package.json`, `terminal.json` and `manifest.json` under the
   developer's local v6.7 store root. The reads were hash-only and nothing was written. It is not repeated: the
   measurement run deselected that leg, and the final verify set omits the file.
3. **Verify set without the outcome test (R75-01b).** The final verify run is the plan's set minus
   `tests/test_v67_outcome_record.py`.
4. **Derivation leg for 039.** The leg that narrows 039 to its workflow slot alone also drops the `S039_ENVIRONMENTS`
   record from the in-memory manifest. Otherwise the plan's own rule, that a manifest slot mapping to no control raises
   ValueError, fires before 039 can derive as `target-fetched`.
5. **Estimates written by text insertion, not `json.dumps`.** A full re-serialization had rewritten `166.90` to
   `166.9` in an unrelated entry. The file was restored from its `.before.bytes` copy with `write_bytes`, and the
   entry was then inserted as text. `suite_shards.json` was likewise edited by text for the second file.
6. **Docstring reproduction command.** It is split over two lines with a shell `\`, to stay within 100 columns.
7. **Count change in the load-bearing test.** The count-line plant changes 14 to 15, not 13, so no file in this plan
   states 13 as the count.

Minor: the single-file disclosure run (about 1 s) ran in the foreground, not in the background.

## Threat Flags

None beyond the store read disclosed in deviation 2.

## Known Stubs

None.

## Self-Check: PASSED

- The record, the test and the two JSON edits are present in b86df7507a.
- The commit's name-status is exactly A, A, M, M.
- The final verify `.exit` is 0.
