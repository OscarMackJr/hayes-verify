---
phase: 90-inspection-screens
plan: 04
subsystem: demo6-console
tags: [RCVIEW-01, D90-04, CR89-IN-07, CR89-IN-08, CR89-IN-09, CR89-IN-10]
requires:
  - "90-03: core collects 28; shard-6 1918 / unsharded 10322; demo6_console noqa 7"
provides:
  - "src/hayes_verify/demo6_console.py: _OUTPUT_LINK_DETAIL, _NOT_THIS_REVIEW_DETAIL, _review_problem_for; APPROVAL_EXISTS on a lost race; the start refuses a linked approval or output file; review.json written once"
  - "tests: 4 new core tests; shard-6 1922, unsharded 10326"
affects: [90, 91]
tech-stack:
  added: []
  patterns:
    - "the stored review id is checked against the requested id in every guarded read (read, approve, start)"
key-files:
  created:
    - .planning/phases/90-inspection-screens/90-04-SUMMARY.md
  modified:
    - src/hayes_verify/demo6_console.py
    - tests/test_demo6_console_core.py
    - tests/suite_shards.json
key-decisions:
  - "Disclosures 1-5 of 90-04-PLAN.md, each an agent pick (Q8), not a ruling"
requirements-completed: []
requirements-contributed: [RCVIEW-01]
duration: about 20 min
completed: 2026-12-17
---

# Phase 90 Plan 04: Core records (CR89-IN-07..10) Summary

The console core now handles four cases it used to get wrong:
- When two approvals race, the loser gets `CONSOLE_APPROVAL_EXISTS` and the winner's file is left alone. Before this
  plan the loser got a stage error, which the server showed as a 500.
- The start refuses an approval or output file that is a link, as `read_review` already did.
- `review.json` is written once, and a failed write leaves no review directory behind.
- A review record copied into another review's directory is refused by read, approve and start.

Each fix has a named test that ran RED by assertion first.

BASE = `8fdae4ad97aac99e19884286b092b3dc00e32618`. Plan commit cc2e57f13d, plan sha256
`220a085ad75f7548db51b01787709159716c160b47ec2c810df57862ab174c5f` (confirmed before Task 1).
`grep -cx "import unicodedata" src/hayes_verify/demo6_console_records.py` printed `1`.

## Commits

| Commit | Kind | Content |
|---|---|---|
| 31d469606e | test (Task 1, RED) | `_OUTPUT_LINK_DETAIL` and `_NOT_THIS_REVIEW_DETAIL`, each marked `# 90-04 skeleton`; 4 RED core tests; shard row 1918 -> 1922, unsharded 10322 -> 10326 |
| 9bc1311929 | fix (Task 2) | `_review_problem_for` in read, approve and start; `create_review` writes through `_write_once` and removes the directory on failure; `approve_review` catches `FileExistsError`; `_start_checked` refuses a linked or non-file approval and linked output files; skeleton comments removed |
| (this commit) | docs | 90-04-SUMMARY.md |

`git show --name-status --format=`: 31d469606e lists exactly `M` of `src/hayes_verify/demo6_console.py`,
`tests/suite_shards.json` and `tests/test_demo6_console_core.py`. 9bc1311929 lists exactly
`M src/hayes_verify/demo6_console.py`.

## Decision honoured (verbatim from 90-CONTEXT.md)

- **Core records:**
  - CR89-IN-07: two concurrent approvals give APPROVAL_EXISTS, not 500;
  - CR89-IN-08: `start_run` refuses the links that `read_review` refuses;
  - CR89-IN-09: `review.json` is write-once through `_write_once`;
  - CR89-IN-10: `read_review` checks that the stored id equals the requested id.
- Each behaviour fix has a named test, RED first.

## Agent picks (Q8), not rulings

These are Disclosures 1-5 of 90-04-PLAN.md.

1. **IN-07.** This is agent pick (Q8), not a ruling. `approve_review` catches `FileExistsError` around `_write_once`
   only. `_write_once` opens exclusively outside its own `try`, so the other writer's file is never unlinked.
2. **IN-08 codes.** This is agent pick (Q8), not a ruling.
   - A linked or non-file approval is refused `CONSOLE_APPROVAL_INVALID` with the existing
     `_APPROVAL_NOT_A_FILE_DETAIL`.
   - A linked `request.json` or `authorization.json` is refused `CONSOLE_REVIEW_INVALID` with the new fixed detail
     `_OUTPUT_LINK_DETAIL = "a review output file is a link"`.
   - Plain existing output files are still overwritten. A run BLOCKED before consumption may be started again, so its
     earlier `request.json` must stay overwritable. For that reason a linked output file is refused rather than
     written exclusively.
3. **IN-09.** This is agent pick (Q8), not a ruling. After `directory.mkdir()`, a failing `_write_once` removes the
   directory (`directory.rmdir()`, `OSError` suppressed) and re-raises into the C7 arm. The result is
   `CONSOLE_STAGE_ERROR` with detail `error review: OSError`.
4. **IN-10.** This is agent pick (Q8), not a ruling. One helper, `_review_problem_for(review, review_id)`, returns
   `records.review_problem(review)`. When that is `None` and `review["review_id"] != review_id`, it returns the new
   fixed detail `_NOT_THIS_REVIEW_DETAIL = "the review record is not this review"`. `read_review`, `approve_review`
   and `_start_checked` call it in place of `records.review_problem`. Running the stored-id check in approve and start,
   not only in read, is itself an agent pick (Q8). `create_review` keeps `records.review_problem`, because it mints
   the id itself.
5. **Planted links.** This is agent pick (Q8), not a ruling. The tests plant directory junctions with the test file's
   existing `_make_junction`, named like the file and created under `tempfile.TemporaryDirectory()`. They are removed
   with `os.rmdir` through `_remove_links()` in a `finally`.

Executor-level picks (Q8), not rulings:
- In `_start_checked` the approval check has the same shape as `read_review`'s: an `if exists` branch with an `else`
  branch that returns `CONSOLE_APPROVAL_MISSING`.
- The output-link check runs immediately before the two writes, after the commit read.
- `test_start_refuses_a_linked_approval_or_output_file` checks all three outside directories in one list comparison
  (`[[], [], []]`).

## Pre-registered figures as checked

| Figure | Pre-registered | Observed |
|---|---|---|
| dispatch | HEAD 8fdae4ad97, plan sha256 220a..4c5f, `import unicodedata` 1 | as pre-registered |
| porcelain N0 | 266 | 266 at dispatch, after 31d469606e and after 9bc1311929 |
| process check | 0 | 0 before every run |
| core collected before / after | 28 / 32 | 28 (`90-04-collect0.txt`, taken before any edit) / 32 (`90-04-collect.txt`) |
| shard-6 / unsharded | 1918 / 10322 -> 1922 / 10326 | `shard-6 1918 10322` before; `shard-6 1922 10326` after |
| Task 1 RED, core file | exit 1, `4 failed, 28 passed` | exit 1, `4 failed, 28 passed in 3.76s` |
| `^FAILED ` / non-assertion / forbidden grep | 4 / 0 / 0 | 4 / 0 / 0 |
| skeleton count Task 1 / Task 2 | 2 / 0 | 2 / 0 |
| Task 2 green, core file | `32 passed` | exit 0, `32 passed in 3.87s` |
| `noqa` in `demo6_console.py` | 7 before and after | 7 / 7 |
| `_write_once(` in `demo6_console.py` | 3 -> 4 | 3 / 4 |
| `_review_problem_for(` / `except FileExistsError` | 4 / 1 | 4 / 1 |
| `retained`, `consumption`, `publish_v67` in the core | 0 | 0 |
| closure pins | unchanged (no import added) | no import line changed; the boundary closure tests pass in the verify set |

## Evidence lines

- RED (`C:/temp/v80-p90/90-04-red.txt`, copied by hand to `90-04-red-evidence.txt`):
  - `FAILED tests/test_demo6_console_core.py::test_two_concurrent_approvals_give_approval_exists - AssertionError: assert 'CONSOLE_STAGE_ERROR' == 'CONSOLE_APPROVAL_EXISTS'`
  - `FAILED tests/test_demo6_console_core.py::test_start_refuses_a_linked_approval_or_output_file - AssertionError: assert 'CONSOLE_APPROVAL_MISSING' == 'CONSOLE_APPROVAL_INVALID'`
  - `FAILED tests/test_demo6_console_core.py::test_a_failed_review_write_leaves_no_review_directory - AssertionError: assert 'CONSOLE_OK' == 'CONSOLE_STAGE_ERROR'`
  - `FAILED tests/test_demo6_console_core.py::test_a_review_copied_under_another_id_is_refused - AssertionError: assert 'CONSOLE_OK' == 'CONSOLE_REVIEW_INVALID'`
- post1 (`tests/test_suite_shard_partition.py` on the RED commit): exit 0, `11 passed in 1.69s`.
- green (core file): exit 0, `32 passed in 3.87s`.
- verify set (the 14 nodes of Task 2): exit 0, `274 passed in 50.36s`. It has no `FAILED` or `ERROR` line. Its
  `RED ... AssertionError` lines come from the existing in-memory disarm tests. No figure was pre-registered for this
  total.
- walk: `DANGLING 0`.
- ruff check on both edited `.py` files: `All checks passed!`. Neither file holds a non-ASCII character or a tab, and
  `demo6_console.py` has no line over 100 columns.
- post2 (`tests/test_planning_record_frontmatter.py`) runs after this commit; its result goes to the orchestrator.

## Threat rows (90-04-PLAN.md T-90-25..31)

Each `mitigate` row names a test that exists in the tree at 9bc1311929 and passed in the green run and the verify set:
- T-90-25: `test_two_concurrent_approvals_give_approval_exists`.
- T-90-26: `test_start_refuses_a_linked_approval_or_output_file`. It checks that `main` is not called and that the
  three outside directories stay empty.
- T-90-27: `test_a_failed_review_write_leaves_no_review_directory`.
- T-90-28: `test_a_review_copied_under_another_id_is_refused`.

T-90-29 is `accept`, as planned. The figures table covers T-90-30 (non-assertion 0, forbidden grep 0) and T-90-31
(porcelain 266, exact name-status, `shard-6 1922 10326`).

## Carried

CR89-IN-05, CR89-IN-06, CR89-IN-11 and CR89G-IN-04 stay carried to the v8.0 close. CR89-IN-13 stays carried to
Phase 91.

## Deviations from Plan

None. The plan was executed as written, and no STOP was reached. `ruff format --check` (not part of the plan's
contract) reports two pre-existing formatting differences in lines this plan did not touch. They were left alone.

## Known Stubs

None. Both Task 1 skeleton comments are removed (count 0).

## Self-Check: PASSED

- Files exist: the three modified paths and this SUMMARY.
- Commits exist: 31d469606e, 9bc1311929.
