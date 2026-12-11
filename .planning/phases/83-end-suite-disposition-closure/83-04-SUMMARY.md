---
phase: 83-end-suite-disposition-closure
plan: 04
requirements: [CLEND-01, CLEND-02]
status: complete
---

# Phase 83 Plan 04: driver fixes R83-25, R83-13, R83-23, R83-14 Summary

Contributes to CLEND-01 and CLEND-02; not complete; no requirement ticked.

PLAN_BASE 1d49f58cfc652c0337f8e30baa5b90943604bfef (BASE_OK; `git diff --quiet b2f29904f7 HEAD -- src tests scripts` exit 0). N0 = 266. Plan sha256 355786050aabc1e52cbc53263f649862725140bc2ebfe3c1a2e4eb6ecc444b33.

## Commits
- C83-F3 `52fa5088b8` fix: overlap check covers every root; file output dir and failing deliver exit 5 (R83-25, R83-13)
- C83-F4 `22b1e5c3a0` fix: claim_values guarded via `_limitation_hits` (R83-23)
- C83-F5 `2db26cf0a7` fix: `_count_expectations`, guarded `check_counts` call and encode (R83-14)

Each commit: two `M` lines (scripts/demo5_real_render.py, tests/test_demo5_real_render_driver.py); porcelain 266.

## RED (assertion failures, evidence in C:/temp/v71-p83/)
- P83-25 (83-04-red-P83-25.txt): `AssertionError: assert 'output directory is not a plain drive-letter path' in []`; 1 failed.
- P83-13: `AssertionError: assert 'NotADirectoryError' == 5`; 1 failed.
- P83-23: `AssertionError: assert 'PlantedError' == 3`; 1 failed.
- P83-14: `AssertionError: assert 'KeyError' == 3`; 1 failed (preamble leg; the encode leg is in the same test and was not separately observed at RED because the test stops at the first leg).

## GREEN
Each named node `1 passed`; P83-23 re-run after P83-14 `1 passed`; detectors check EXIT=0 (2 passed); whole driver file 13 passed; ruff All checks passed!.

## Last verify set
- LV-A: EXIT=0, `838 passed, 3 deselected in 510.98s (0:08:30)`.
- LV-B (pin, last): EXIT=0, `PASSED ...test_the_real_render_matches_the_pinned_sha256`, `1 passed in 0.38s`.
- GOV_DIFF=0 (CLAUDE.md, .gitignore, tests/test_demo5_real_render.py unchanged); BANNED_ADDED 0.

## Agent picks (not rulings)
The three step names `_limitation_hits`, `_count_expectations`, `checks`/`render`/`deliver` error entries; the reused `_NOT_DRIVE_LETTER` phrase; the reused `OUTPUT_DIR_NOT_EMPTY` line.

## Deviations
- The test file was committed in two stages so each commit is green: the P83-23 and P83-14 tests were appended only at their own commits (Task 2 order preserved).
- The test class is module-level `PlantedError`, defined once (the existing local one in another test is unchanged).
- `_count_expectations` returns the `(sentence, expected)` pair; `check_counts` still loads `words` itself for `order_problems`.
