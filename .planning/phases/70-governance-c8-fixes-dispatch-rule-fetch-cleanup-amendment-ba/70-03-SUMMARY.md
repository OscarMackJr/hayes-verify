---
phase: 70-governance-c8-fixes-dispatch-rule-fetch-cleanup-amendment-ba
plan: 03
subsystem: riskmvp-fetch
tags: [RFIX-01, CR69-WR-01, D70-03, D70-04, fetch, cleanup, load-bearing]
requires: [70-01, 70-02]
provides:
  - "_remove_temp: cleanup of <out>.partial retried over RENAME_RETRY_WAITS_SECONDS through _sleep"
  - "_with_leftover: a still-present <out>.partial is named in the refusal detail on every refusal path"
  - "_output_problem returns (code, detail); the temp-sibling refusal names its path"
affects: [70-04 (shard delta +6 for tests/test_riskmvp_fetch.py)]
tech-stack:
  added: []
  patterns: ["planned shutil stand-in via types.SimpleNamespace(rmtree=...) with raising=True", "in-memory mutant with live seam globals (_live_mutant)"]
key-files:
  created: []
  modified:
    - src/hayes_verify/riskmvp_fetch.py
    - tests/test_riskmvp_fetch.py
decisions:
  - "D70-03 and D70-04 implemented as ruled"
  - "Agent pick (not a ruling), Open Question 4: the leftover is named on every refusal path that leaves <out>.partial"
metrics:
  completed: 2026-12-04
  tasks: 4
  files: 2
---

# Phase 70 Plan 03: Retried temp-sibling cleanup and named leftover (RFIX-01) Summary

The fetch's `finally: shutil.rmtree(temp, ignore_errors=True)` is replaced by `_remove_temp`, which
retries the cleanup of `<out>.partial` over `RENAME_RETRY_WAITS_SECONDS` through `_sleep` (8 calls,
7 waits, about 3.6 s at most); a residue the retry cannot remove is named in the refusal detail
(`leftover <path>`), and the next fetch's temp-sibling refusal names the path
(`temp sibling exists: <path>`). Refusal codes and exit values are unchanged.

## Commits

| Id | Hash | Subject | Files |
|----|------|---------|-------|
| C70-RED | 83709b3175291ba503dcfa2da6cdf582b7283050 | test(70-03): RED -- retried cleanup, named leftover, temp-sibling detail (D70-03, D70-04) | M tests/test_riskmvp_fetch.py |
| C70-FIX | 407b120522b5f83816673b159d2981ec8b0a841f | fix(70-03): retry the temp-sibling cleanup and name a leftover (RFIX-01, D70-03, D70-04) | M src/hayes_verify/riskmvp_fetch.py |
| C70-LB | 1e16b456de3811de676471531176ca113d7fa381 | test(70-03): in-memory load-bearing legs for the cleanup retry, leftover and temp-sibling detail | M tests/test_riskmvp_fetch.py |

PLAN_BASE 592a8ca60a5d216e25aeedbc18b1266ecc1a3a73. `git diff --name-only PLAN_BASE HEAD -- . ':!.planning'`
prints exactly `src/hayes_verify/riskmvp_fetch.py` and `tests/test_riskmvp_fetch.py`.

## Pre-registered facts (checked before Task 1)

- Plan sha256 `3e38ec0b3dd31c1667a78c0ec440eb71c716a825cff7efdcb502bcf9cd2c595a`: matched.
- `src/hayes_verify/riskmvp_fetch.py` at PLAN_BASE: blob `452e6ee75bfa086364e1df60f56de6e14cf31fe3`, 34204 B,
  sha256 `3fb00b51c5bb72f2ffdd302132b7f156c5eee78919abe697da4c30cb1ce26e86`: matched.
- `tests/test_riskmvp_fetch.py` at PLAN_BASE: blob `7f1aaba5f9da7d6529b85682ce12ab6ecabf5b5a`; collect-only
  `38 tests collected`: matched.

## TDD evidence (real pytest output, scratch files under SCRATCH with prefix 70-03-)

RED (no source change), four node ids, `70-03-red.txt`: `4 failed in 0.88s`. Whole file,
`70-03-red-file.txt`: `4 failed, 37 passed in 4.48s`; the
`ImportError|AttributeError|NameError|ERROR collecting|TypeError` grep printed `0`. Each failure is an
AssertionError raised by an assert in tests/test_riskmvp_fetch.py (quoted from `70-03-red-file.txt`):

- `test_an_existing_output_directory_is_refused` (tests\test_riskmvp_fetch.py:654):
  `E   AssertionError: assert ['refusal: FE...TPUT_REFUSED'] == ['refusal: FE...\set.partial']`
- `test_an_exhausted_rename_leaves_no_partial_sibling_when_a_retried_cleanup_succeeds` (via `_assert_cleanup_retried`, :1888):
  `E   AssertionError: retried cleanup: got (3, ['refusal: FETCH_FAILED', 'detail: PermissionError'], '', ['set.partial'], 8, [0.05, 0.1, 0.2, 0.4, 0.8, 1.0, 1.0], 1, ...)` /
  `E   assert (3, ['refusal....0, ...], ...) == (3, ['refusal....0, ...], ...)`
- `test_a_blocked_cleanup_after_an_exhausted_rename_names_the_leftover_and_the_next_fetch_names_it` (via `_assert_leftover_named_after_rename`, :1907):
  `E   AssertionError: blocked cleanup after rename: got (3, ['refusal: FETCH_FAILED', 'detail: PermissionError'], '', ['set.partial'], 8, [0.05, 0.1, 0.2, 0.4, 0.8, 1.0, 1.0], 1, ...)` /
  `E   assert (3, ['refusal....0, ...], ...) == (3, ['refusal....0, ...], ...)`
- `test_a_blocked_cleanup_after_a_read_refusal_names_the_leftover` (via `_assert_leftover_named_after_read_refusal`, :1936):
  `E   AssertionError: blocked cleanup after a read refusal: got (3, ['refusal: FETCH_FAILED', 'detail: PermissionError'], '', ['set.partial'], 0, [], 1, ...)` /
  `E   assert (3, ['refusal...], 0, [], ...) == (3, ['refusal....0, ...], ...)`

At PLAN_BASE the planned rmtree's PermissionError escaped the `finally`, so `main` printed
`FETCH_FAILED` / `PermissionError` with `set.partial` left silently -- the CR69-WR-01 defect itself.

GREEN: four node ids, `70-03-green.txt`: `4 passed in 0.87s`; whole file, `70-03-green-file.txt`:
`41 passed in 4.08s` (includes the unedited `test_the_output_rename_retries_only_a_permission_error_within_the_ruled_waits`
and `test_the_existing_output_refusal_is_load_bearing`).

Load-bearing (in memory, `-s`), `70-03-lb.txt`: `3 passed in 0.87s`, with exactly four lines:

```
RED _remove_temp AssertionError
RED _with_leftover AssertionError
RED _with_leftover AssertionError
RED _output_problem AssertionError
```

Each test runs armed (green), disarmed inside `pytest.MonkeyPatch.context() as disarm` wrapped in
`pytest.raises(AssertionError)`, asserts the original attribute is back by identity, runs restored on a
fresh directory (green), and asserts `_module_sha256()` unchanged. Module sha256 before and after the
load-bearing and final runs: `a9972d5358f04f6f748f7e9ba267325fe5af4a4a5c45b593009516388eda4255` (unchanged).
`test_the_cleanup_retry_is_load_bearing` additionally asserts `_LAST_RMTREE[-1].calls == ["set.partial"]`
and `"leftover" in str(red.value)`.

Final whole file, `70-03-final-file.txt`: `44 passed in 3.88s`. Collect-only: 38 at PLAN_BASE ->
`44 tests collected` at HEAD (+6, recorded for plan 70-04's shard delta; `tests/suite_shards.json` not edited).
Lint: `ruff check` on each edited file `All checks passed!`; `tests/test_lint_line_length_regression.py`,
`70-03-lint.txt`: `8 passed in 3.11s`. Dispatch check: `PLANS 4` / `PROBLEMS 0`.

## Source after C70-FIX

`src/hayes_verify/riskmvp_fetch.py`: blob `1eff672d53bda292facd7b07385793b1c38665f6`, 36232 B, sha256
`a9972d5358f04f6f748f7e9ba267325fe5af4a4a5c45b593009516388eda4255` (LF). The v6.6 gate packet's figure for
this module is now stale by design: C8 re-asks owner approval, and that record is not edited here.

## Plan-named edit (SC5)

`test_an_existing_output_directory_is_refused`: only its third leg's `lines` assertion changed, to
`["refusal: FETCH_OUTPUT_REFUSED", f"detail: temp sibling exists: {parent / ('set' + TEMP_SUFFIX)}"]`;
the listing assertion is unchanged. It is the only existing node whose outcome changed.

## Rulings and picks

- Ruled: D70-03 ("Retry, then name leftover (Recommended)"), D70-04 ("Yes, name it (Recommended)").
- Agent pick (not a ruling), Open Question 4 -- the developer was not asked: the leftover is named on
  every refusal path that leaves `<out>.partial`, not only after an exhausted rename; a non-refusal
  exception with a blocked cleanup becomes `FETCH_FAILED` with detail `<TypeName>; leftover <path>`.
- Agent pick (not a ruling): failing `rmtree` injected via `types.SimpleNamespace(rmtree=planned)` with
  `raising=True`; `_cleanup_case` asserts `riskmvp_fetch.shutil is _REAL_SHUTIL`,
  `riskmvp_fetch._sleep is _REAL_SLEEP` and `Path.rename is _REAL_RENAME` after its context exits (T-70-03-07).
- Agent pick (not a ruling): detail formats `rename; leftover <path>`, `<detail>; leftover <path>`,
  `leftover <path>` (empty detail), `temp sibling exists: <path>`.
- Agent pick (not a ruling): a BaseException that is not an Exception runs `_remove_temp` and propagates unchanged.
- Agent pick (not a ruling): CR69-IN-01 (`raising=False` on the existing `_sleep` patch) left to Phase 71.

## Deviations from Plan

None - plan executed exactly as written. One addition within the plan's shape: each assertion helper's
`assert` carries a message holding the full `got` repr, so the load-bearing checks on `str(red.value)` do
not depend on pytest's repr truncation.

## Self-Check: PASSED

- C70-RED 83709b3175, C70-FIX 407b120522, C70-LB 1e16b456de exist on the branch; each touches only its one file.
- `git status --porcelain | wc -l` = 266 = PORC0 after C70-LB.
