---
phase: 39-address-tech-debt-33-38
plan: 02
requirements: [TD-02]
key-files:
  created: [tests/test_demo3_debt_seam_and_schema.py]
  modified: [tests/suite_shards.json]
---

# Phase 39 Plan 02: Derived tests-side banned set and acquisition-output schema check

A derived banned set (`TEST_ONLY_TOPS` plus every `tests/demo3_*.py` stem) now feeds the seam sweeps,
and the Phase 37 entry's own acquisition output is validated against its closed schema.

## Commits
- bb268308dbdc5fbdcc3d2b082c9236316d8eeb9a: Task 1 (D39-01); `M tests/suite_shards.json`, `A tests/test_demo3_debt_seam_and_schema.py`
- a7f68fe77188294527b46f644e0f5abcfd711417: Task 2 (D39-02); `M tests/test_demo3_debt_seam_and_schema.py`

## Measured
- N0 = 265 (before, and after every commit and at the end before this SUMMARY).
- tests/demo3_*.py: 28 files, all tracked; stem count by `os.listdir` is 28 (floor 28).
- Summary lines: Task 1 `6 passed in 1.44s`; Task 2 `10 passed in 1.17s`; partition test
  `11 passed in 0.97s`; line-length node + consumption-record node `2 passed in 18.37s`.

## Notes
- `TEST_ONLY_TOPS` in `tests/test_demo3_seam_isolation.py` was NOT edited (byte-unchanged).
- The helper the plan names `tests_side_demo3_stems` is spelled `side_demo3_stems`, because a
  `tests_`-prefixed module function is collected by pytest as a test.

## Deviations
- [Rule 1 - Bug] The Task 1 commit omitted the final line `assert PHASE_38_STEM in reported[0]` of
  `test_the_hand_kept_list_alone_misses_a_planted_later_module` (truncated while splitting the file
  between tasks; the non-empty assertion was present). Task 2's commit restores it.
- Early in the session a test run was piped through `tail` once (before the first commit); its result was
  not used as evidence. Every recorded result above was read from a redirected output file.
