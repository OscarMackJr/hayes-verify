---
phase: 78-the-one-real-render
plan: 01
subsystem: demo5-report
tags: [demo5, driver, checks, shard]
requires: [D5REAL-01]
provides: [scripts/demo5_real_render.py, tests/test_demo5_real_render.py]
key-files:
  created: [scripts/demo5_real_render.py, tests/test_demo5_real_render.py]
  modified: [tests/suite_shards.json, tests/suite_estimates.json]
---

# Phase 78 Plan 01: One-render driver and committed-tree checks Summary

The driver `scripts/demo5_real_render.py` renders twice, runs a 12-check imported battery and writes one file only when the result is clean. Its 12 fixture and in-memory-plant tests pass, and no store leg exists yet.

## Commit

- `6152ebf1a8` test(78-01): one-render driver and committed-tree checks. Name-status: A driver, A test, M suite_estimates.json, M suite_shards.json, nothing else.

## Agent picks (not rulings)

- AP78-01: names `scripts/demo5_real_render.py` and `riskmvp-42aa362c-report.md` - agent pick (not a ruling).
- AP78-02: listing format, path-sorted `sha256  relpath`, LF, trailing LF - agent pick (not a ruling).
- AP78-03: the checker is never called by the driver - agent pick (not a ruling).
- AP78-04: the 12 `CHECK_NAMES` in the planned order - agent pick (not a ruling).
- AP78-05: redaction roots are store root, retained parent and repo root - agent pick (not a ruling).
- AP78-06: shard-1 slot between read_model and report - agent pick (not a ruling).

## Tests

12 passed (`12 passed in 2.40s` single-file timed run; 2.53s on the -rA run). The `PASSED` node ids:
test_the_driver_pins_the_real_paths_and_imports_only_the_allowlist, test_the_battery_passes_every_fixture_render,
test_each_check_fires_on_its_plant, test_the_membership_check_is_load_bearing,
test_the_reverification_line_check_is_load_bearing, test_the_figure_check_is_load_bearing,
test_a_refusal_or_a_nondeterministic_render_writes_nothing, test_a_clean_result_is_written_once_as_bytes,
test_the_driver_refuses_a_shadowed_package, test_the_listing_is_path_sorted_and_read_only,
test_the_driver_output_lines_carry_hashes_and_counts_only, test_the_detectors_are_imported_not_copied.

First run was not RED-recorded (the driver preceded the tests; no RED is claimed). Plant observations, in memory, retained_matching fixture (class: non-zero count): redaction 1, percentage 2, banned word 1, sections 1, category order 2, empty sections 1, header order 1, limitations 1, summary counts 1, membership 2, reverification lines 2, figures 1. Membership plants: moved 2, deleted 2, doubled 2. Re-verification plants (3 expected rows): forged 1, turned 2, set unsupplied but flagged supplied 2. All six fixture renders give 0 hits on all 12 checks.

## Node count, estimate, shard

- Collected 12. Estimates entry `{"path": "tests/test_demo5_real_render.py", "seconds": 2.4, "summary_line": "12 passed in 2.40s"}`.
- Shard-1 286 -> 298, unsharded 9942 -> 9954, seconds 2992.53 unchanged, sum check True; neighbours read_model / report.

## Verify set

Exit 0, `850 passed in 305.32s`. HEAD~1 audit of the commit lists exactly the four paths.

## Porcelain

PORC0 266; 270 before the commit; 266 after the commit and after the verify run.

## Deviations from Plan

**1. [Rule 1 - Plan bug] Output-line regex.** The plan's first form `^[a-z_]+: ...` cannot match `render_sha256:` or `consumption_sha256:` because of the digit. The test uses `^[a-z0-9_]+: ...`. The driver output is unchanged. Found in Task 2; fixed in the same commit.

**2. Helper script by heredoc.** One scratch helper (a line-edit script in the scratchpad) was written with a heredoc instead of the Write tool. It touched only the test file during Task 2 and is not committed.

## Statements

This plan read nothing under `C:/temp/v67-run`, never ran the driver as a script, never called `claim_mismatches`, and did not create `C:/temp/v70-render` (still absent). No tracking helper was called and no requirement was ticked.

## Known Stubs

None.
