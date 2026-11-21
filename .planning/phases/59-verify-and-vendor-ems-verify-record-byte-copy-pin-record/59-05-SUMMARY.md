---
phase: 59-verify-and-vendor-ems-verify-record-byte-copy-pin-record
plan: 05
subsystem: ems-v2-pin
tags: [EPIN-01, SC3, R59-01, R59-03, tests]
requires: [59-04]
provides: [tests/test_ems_v2_pin_copy.py, shard-3 row for it]
affects: [tests/suite_shards.json]
tech-stack:
  added: []
  patterns: [RULES tables with in-memory load-bearing legs, reads of the EMS clone through demo1a_git_reader only]
key-files:
  created: [tests/test_ems_v2_pin_copy.py]
  modified: [tests/suite_shards.json]
decisions:
  - "copy_problems takes an optional `recorded` blob (default RECORDED_BLOB), so the C-legs can run on synthetic facts"
metrics:
  completed: 2026-11-20
  tasks: 2
  files: 2
---

# Phase 59 Plan 05: EPIN-01 committed copy check Summary

Dispatch rule: .planning/v6.4-DISPATCH-RULE.md

This plan adds `tests/test_ems_v2_pin_copy.py`, a pytest check for four things. The vendored copy must be the EMS blob
`e8637ed0aa94f616be1edcb96edb65a4d5a6843e` at `registry/archive_assessment_applicability_authority_v2.json` at
1544dc19ba235d732c832d1651895550ed5a265d, with the clone read only through `hayes_verify.demo1a_git_reader`. The sidecar
must name that blob, and HEAD must hold it. The copy and the pin record must be added after the verify record and its
test. The pin record must declare the 2.0.3 pin and keep the v1 chain at 62a8955. The plan also adds the file's
R59-01 row to shard-3 at its sorted position. The file and the row are in one commit.

## Commits

- EV59-D `dc362449fba28f18d54a387996a07e1c504f71fb`, `test(59-05): EPIN-01 copy vs EMS blob at 1544dc19ba, sidecar,
  verify-first add order, pin record, v1 constants; R59-01 shard-3 row (EPIN-01, SC3)`. name-status:
  `M tests/suite_shards.json`, `A tests/test_ems_v2_pin_copy.py`.

## Values read (never invented)

The three blob sources agree on `e8637ed0aa94f616be1edcb96edb65a4d5a6843e`: the sidecar line, the copy record's
`ems_blob:` line and the pin record's `git_blob:` line. `ems_authority_path` is the same in the copy record and the pin
record. The verify commits come from the pin record. `git log --diff-filter=A` confirmed the first adds: 42d8dc050d
(verify record), b550b89523 (verify test) and 544f011779 (copy and pin record). PUBLICATION_SUBJECT comes from the
plan.

## RED evidence (Task 1)

The module was first written with `COPY_RULES`, `PIN_RULES` and `ORDER_RULES` all empty and no rule functions. The
`-k load_bearing` run then gave `13 failed in 0.25s` (exit 1). Each of the 13 failures was an `AssertionError` at the
armed assertion, for example `assert _has_tag(copy_problems(mutant, SYNTHETIC_BLOB), tag)` gave
`_has_tag([], 'C1')`, and likewise P1 to P5 and O1 to O3. Each leg's unmutated control (no problem) passed before the
armed assertion. None of the failures was an ImportError, a collection error or a missing file.

After the rules were added, the Task 1 verify printed `LEGS 13`, `13 passed in 0.14s` and `TASK1_OK`.

## Runs

- Pre-commit run: test file + `tests/test_ems_v2_verify_record.py` + `tests/test_suite_shard_partition.py`.
  - Run in the background, unpiped, with process count 0.
  - Result: `PYTEST_EXIT=0`, final line `44 passed in 7.78s`, with 0 FAILED, ERROR or SKIPPED lines.
  - The new file collected **21** (13 legs + 8 real-data tests), matching the plan's expected 21, and all 21 PASSED.
  - `test_every_test_file_is_assigned_to_exactly_one_shard` PASSED.
- Post-row run (POST_ROW_FILES, W7/W8): run in the background right after EV59-D, unpiped, process count 0.
  - Result: `PYTEST_EXIT=0`, final line `268 passed in 337.36s (0:05:37)`.
  - It found 0 FAILED/ERROR nodes, and the baseline has 0. The set of new red nodes is empty, so there is no
    `STOP_NEW_RED_FINDING`.
  - The count, 268, is the same as 59-03's post-row run. The new test file is not part of POST_ROW_FILES.
- SC3: `git rev-parse HEAD:docs/ems_v2/ems_v2_applicability_authority_2_0_3.json` equals the sidecar.

## Manifest row

`$SCRATCH/59-05-shard-row.py` inserted one line at sorted index 39 of shard-3's files list, which now has 53 entries.
The line sits immediately before `tests/test_ems_v2_verify_record.py`, so the sorted place is not the end of shard-3.
The script checked that shard-3 stays sorted and that the parsed manifest minus the row equals HEAD. `git diff` showed
1 insertion. `collected` and `seconds` were not touched.

## Dispatch check (`--end EV59-D`)

```
PLANS 6
PROBLEMS 0
```

## Deviations from Plan

**1. [Rule 3 - Blocking] `copy_problems(facts, recorded=RECORDED_BLOB)`.** The plan writes `copy_problems(facts)`, and
it also requires the C-legs to run on synthetic facts with no problem in the unmutated control. Rules C1, C3 and C4
compare against the recorded blob, so the synthetic control could not be problem-free against RECORDED_BLOB. I added an
optional `recorded` parameter whose default is RECORDED_BLOB. The real-data test calls `copy_problems(facts)` exactly
as the plan states. The legs pass the synthetic blob id.

**2. Chain endpoints.** The first-parent chain includes BASE as its oldest element. A path counts as added at index
i >= 1 only. All four paths are absent at BASE. I chose this reading; the plan does not state it.

## Known Stubs

None.

## Self-Check

- tests/test_ems_v2_pin_copy.py: FOUND. EV59-D dc362449fb: FOUND (`git log`).
