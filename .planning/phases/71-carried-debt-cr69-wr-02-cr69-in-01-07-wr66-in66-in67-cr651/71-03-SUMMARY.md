---
phase: 71-carried-debt-cr69-wr-02-cr69-in-01-07-wr66-in66-in67-cr651
plan: 03
requirements: [RDEBT-02, RDEBT-04]
key-files:
  modified:
    - src/hayes_verify/riskmvp_fetch.py
    - tests/test_riskmvp_fetch.py
---

# Phase 71 Plan 03: Fetch cleanup legs Summary

An interrupted fetch whose temp sibling cannot be removed now names it on stderr, and the generic-branch leftover, the strict `_sleep` patch and the per-case rmtree stand-in are covered by load-bearing in-memory legs.

## Commit

- C71-FETCH `2caea8aed2` -- `fix(71-03): fetch cleanup legs -- generic branch, interrupted leftover, per-case stand-in (CR69-IN-01, CR70-WR-04, CR70-IN-01, CR70-IN-07)`. Name-status: exactly two `M` (the source file and the test file).

## What changed

- CR69-IN-01: `raising=False` dropped from the `_sleep` patch in the rename-retry test.
- CR70-IN-07: `_LAST_RMTREE` removed. `_cleanup_case` returns its own rmtree stand-in as a 9th element. `_assert_cleanup_retried` takes an optional `stand_ins` list, so the load-bearing test reads the stand-in of the disarmed leg. The disarmed leg raises before returning, so the return value alone cannot reach it. This is how the plan's "reads the returned stand-in" was carried out.
- CR70-WR-04 (D71-09): `test_a_blocked_cleanup_after_an_unexpected_error_names_the_leftover`, and a third leg of `test_the_leftover_naming_is_load_bearing` (shown text `'detail: RuntimeError'`). The refusal matched the pre-registered `FETCH_FAILED` with detail `RuntimeError; leftover <partial>`, 8 rmtree calls, ruled waits, 0 renames.
- CR70-IN-01: the `except BaseException:` branch prints `leftover <temp>` to stderr when `_remove_temp` fails, then re-raises. Docstring extended. Tests: `test_an_interrupted_fetch_names_a_blocked_leftover_on_stderr` and `test_the_interrupted_leftover_print_is_load_bearing`.
- CR69-IN-02: no change, per R71-10 (`_sleep` seam kept, `grep -c "_sleep: Callable"` prints 1).

## Evidence

- RED (`71-03-red.txt`, source restored to the before-bytes with `write_bytes`, then re-applied): `blocked interrupt: got ''` AssertionError. `2 failed, 1 passed`. ImportError/NameError count 0. The unexpected-error test passed in the RED run because the generic branch already exists; its RED is the third load-bearing leg.
- `tests/test_riskmvp_fetch.py`: `47 passed`. RED lines (`RED _with_leftover AssertionError` x3, `RED interrupted_leftover AssertionError` x1): count 4.
- Readers: test_v66_run_package 9 passed; test_v67_run_package 30 passed; test_v66_gate_records 6 passed; test_demo1a_profile_boundaries 23 passed; test_lint_line_length_regression 8 passed; test_aa4_suite_credential_sweep 29 passed. No failures.
- Lint: ruff on both files, all checks passed. `_LAST_RMTREE|raising=False` count 0. No line over 100 columns.
- Dispatch check `PLANS 13, PROBLEMS 0`; self-test `SELF-TEST 70/70`.
- Porcelain count: 266 after the commit (PORC0), 267 once this SUMMARY exists.

## For plan 71-09 (collect-only counts)

| File | Before | After | Delta |
|------|--------|-------|-------|
| tests/test_riskmvp_fetch.py | 44 | 47 | +3 |

New nodes: the unexpected-error leftover test, the interrupted-fetch stderr test, the interrupted-leftover load-bearing test.

## Corrections and picks

- Research correction (planner-measured): the generic-branch leg patches `build_index` to raise RuntimeError. The research's "raising opener" yields FETCH_READ_REFUSED, not FETCH_FAILED.
- Agent pick (not a ruling): stderr as the channel for the interrupted-fetch leftover.
- Agent pick (not a ruling): the test names.
- Agent pick (not a ruling): the W8 PORC0 handling, as dispatched.
- Agent pick (not a ruling): the `stand_ins` optional parameter described above.

## Deviations

None. Plan-named outcome changes: none beyond the two named edits. No STOP. R71-E1 node was not run.
