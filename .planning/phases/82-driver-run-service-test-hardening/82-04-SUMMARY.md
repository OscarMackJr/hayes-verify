---
phase: 82-driver-run-service-test-hardening
plan: 04
subsystem: driver overlap check and run-service overlap normaliser (gap closure)
tags: [CLDRV-01, CLRS-01, CLGOV-01, CR82-CR-01, CR82-CR-02, D82-03, CR72-IN-01, R82-E1, R82-E2]
requires: [82-03]
provides:
  - "output_overlap_problems refuses any output dir not spelled as a plain drive-letter path (CR82-CR-01)"
  - "test_a_prefixed_output_dir_inside_an_input_root_is_refused (main-level, fixture roots only)"
  - "_fold titlecase fallback; 27 titlecase partners overlap, U+00DF kept (CR82-CR-02)"
  - "test_every_titlecase_partner_folds_to_one_directory and test_the_titlecase_fold_is_load_bearing"
affects: [scripts/demo5_real_render.py, src/hayes_verify/run_service_entry.py]
tech-stack:
  added: []
  patterns: [RED-then-GREEN by assertion, in-memory load-bearing proof via pytest.MonkeyPatch.context]
key-files:
  created: []
  modified:
    - scripts/demo5_real_render.py
    - tests/test_demo5_real_render_driver.py
    - src/hayes_verify/run_service_entry.py
    - tests/test_v67_run_package.py
decisions:
  - "Agent picks P1-P10 of the plan applied as written; each is an agent pick (not a ruling)."
metrics:
  completed: 2026-12-10
  tasks: 3
  files_modified: 4
---

# Phase 82 Plan 04: CR82-CR-01 and CR82-CR-02 gap closure Summary

The driver's output-dir overlap check now refuses any output directory that is not spelled as a
plain drive-letter path, whether that is visible lexically or only after resolve. This covers
verbatim, device and UNC admin-share spellings. Such a directory gets the existing
`refusal: OUTPUT_DIR_OVERLAPS_INPUT` line and exit 5. The run service's `_fold` now maps a code
point whose upper case is longer than one character to its one-code-point title case. All 27
Greek titlecase partners now overlap again, and U+00DF is still kept.

## Commits

| Task | Commit | Subject |
|---|---|---|
| 1 | 7b10162d99 | fix(82-04): refuse a non-drive-letter output dir in the overlap check (CLDRV-01; CR82-CR-01, D82-03) |
| 2 | cca898e64a | fix(82-04): fold a long upper case through a one-code-point title case (CLRS-01; CR82-CR-02, CR72-IN-01) |
| 3 | (this SUMMARY, committed alone) | docs(82-04): summary |

BASE: f946713432bc5625abfd500791e60cff9f45fe8a. PORC0: 266. Plan sha256 verified:
b8c32c12d493f1273802b6872622298302c8cfe046b9ce5e9e33777f1640fda4.

## Rulings (verbatim, from 82-EXECUTION-RULINGS.md)

- **R82-E1** (CR82-CR-01, CR82-CR-02). Selection: "Gap plan in Phase 82 (Recommended)".
- **R82-E2** (CR82-WR-01..05, CR82-IN-01..05, plus K-1 and K-2). Selection: "Phase 83 table (Recommended)".

## Finding to requirement mapping

- **CR82-CR-01 -> CLDRV-01 / D82-03.** Closed by `_NOT_DRIVE_LETTER` in `output_overlap_problems`.
  Enforced by `tests/test_demo5_real_render_driver.py::test_the_output_dir_may_not_overlap_an_input_root`
  (verbatim, device, UNC, rooted, resolved-drive and junction legs) and
  `::test_a_prefixed_output_dir_inside_an_input_root_is_refused`.
- **CR82-CR-02 -> CLRS-01 / CR72-IN-01.** Closed by the titlecase fallback in `_fold`. Enforced by
  `tests/test_v67_run_package.py::test_every_titlecase_partner_folds_to_one_directory`,
  `::test_the_titlecase_fold_is_load_bearing`, and the two appended rows of
  `::test_the_overlap_normaliser_treats_win32_equivalent_spellings_as_one_directory` (27 rows).

## Agent picks (not rulings)

- **P1, no new import in the driver.** Agent pick (not a ruling). The driver does not import
  `run_service_entry`; CR-01 is closed by a lexical-plus-resolved drive-letter rule.
- **P2, refusal line.** Agent pick (not a ruling). A non-drive-letter target gets the existing
  D82-03 line and exit 5, with no new refusal code.
- **P3, both branches kept.** Agent pick (not a ruling). An empty lexical drive is allowed, and
  then the resolved drive must be a plain `X:`. A non-empty lexical drive must itself be a plain
  `X:`.
- **P4, every root.** Agent pick (not a ruling). The per-root lines are unchanged and always run.
  The phrase is prepended to them and does not replace them.
- **P5, a separate main-level test.** Agent pick (not a ruling). It builds its own
  `_driver_case(tmp_path / "case")`.
- **P6, junction leg.** Agent pick (not a ruling). It uses `_winapi.CreateJunction` in
  `tmp_path / "junctions"`, removes the link with `rmdir` in `finally`, and asserts the link is
  gone and the directory is empty.
- **P7, row order.** Agent pick (not a ruling). The two rows are appended after U+00DF, and the
  docstring now says "the U+00DF row does not overlap".
- **P8, no new function.** Agent pick (not a ruling). `_fold` uses an inline conditional
  expression, with no nested def and no new name.
- **P9, load-bearing proofs.** Agent pick (not a ruling). CR-02 is proven in memory through
  `_assert_load_bearing` (owner=entry) in both directions. For CR-01, the resolved branch is
  proven by the patched `Path.resolve` leg, the lexical branch by the device legs, and the allow
  case by the rooted leg.
- **P10, BASE check.** Agent pick (not a ruling). `tests/test_run_service_entry.py` was run once
  at BASE, before the entry edit.
- **Implementation detail.** Agent pick (not a ruling). In the driver, the plain-drive test is an
  inline list comprehension over `[spelled.drive, target.drive]` (or `[target.drive]` when the
  lexical drive is empty). This adds no nested def, so the only new module name is
  `_NOT_DRIVE_LETTER`, matching the plan's driver-edit bound.

## Pre-registered figures: checked, all matched

- Plan line ranges: `_SHADOWED` :90, `output_overlap_problems` :445-455, `main` :484-545, imports
  :28-42 (no `run_service_entry`); `_fold` :979-981, `path_key` :984-1013, `paths_overlap`
  :1016-1023; `OVERLAP_TABLE` :577-603 (25 rows, U+00DF last), `== 25` :639,
  `_assert_load_bearing` :356, `_entry_function` :618. All matched.
- Collect counts: driver `8 tests collected`; real-render non-store
  `15/18 tests collected (3 deselected)`; v67 run package `41 tests collected`.
- CR-01 miss list at BASE: matched the six entries exactly (E line below).
- CR-02 at BASE: the population assertion passed (exactly the 27 code points), and `missed` was
  all 27 labels.

## Pin census

No byte or digest pin of any edited file was found beyond the plan's census. No pin was updated.
None of the heavy-set pin readers (regen, closing packets, applicability pin, command, crash
matrix) went red apart from the pre-registered R71-E1 node.

## RED evidence (verbatim E lines)

Task 1 (`C:/temp/v71-p82/82-04-t1-red.txt`, exit 1, `2 failed in 2.13s`; error-class grep `0`,
AssertionError grep `4`):

```
E       AssertionError: assert [(0, 'verbati...), (2, 'unc')] == []
E       AssertionError: assert 0 == 5
```

The unit node rerun with `-vv` (`C:/temp/v71-p82/82-04-t1-red-vv.txt`, exit 1) gives the full list:

```
E       AssertionError: assert [(0, 'verbatim'), (0, 'unc'), (1, 'verbatim'), (1, 'unc'), (2, 'verbatim'), (2, 'unc')] == []
```

Task 2 (`C:/temp/v71-p82/82-04-t2-red.txt`, exit 1, `3 failed in 0.68s`; error-class grep `0`,
AssertionError grep `9`):

```
E           AssertionError: ('C:/s/\u1f80', 'C:/s/\u1f88/retained')
E           assert False is True
E       AssertionError: assert ['U+1F80', 'U+1F81', 'U+1F82', 'U+1F83', 'U+1F84', 'U+1F85', 'U+1F86', 'U+1F87', 'U+1F90', 'U+1F91', 'U+1F92', 'U+1F93', 'U+1F94', 'U+1F95', 'U+1F96', 'U+1F97', 'U+1FA0', 'U+1FA1', 'U+1FA2', 'U+1FA3', 'U+1FA4', 'U+1FA5', 'U+1FA6', 'U+1FA7', 'U+1FB3', 'U+1FC3', 'U+1FF3'] == []
E       AssertionError: assert ['U+1F80', 'U+1F81', 'U+1F82', 'U+1F83', 'U+1F84', 'U+1F85', 'U+1F86', 'U+1F87', 'U+1F90', 'U+1F91', 'U+1F92', 'U+1F93', 'U+1F94', 'U+1F95', 'U+1F96', 'U+1F97', 'U+1FA0', 'U+1FA1', 'U+1FA2', 'U+1FA3', 'U+1FA4', 'U+1FA5', 'U+1FA6', 'U+1FA7', 'U+1FB3', 'U+1FC3', 'U+1FF3'] == []
```

The first two lines are the table test, failing on the U+1F80 row. The other two are the sweep
test and the load-bearing test's first armed call.

BASE entry check (P10), before the entry edit (`C:/temp/v71-p82/82-04-base-entry.txt`): exit `0`,
`45 passed in 18.59s`.

## GREEN and gate sets

- Task 1 (`82-04-t1.txt`): exit `0`, `17 passed in 8.37s`.
- Task 1 real-render non-store (`82-04-t1-rr.txt`): exit `0`, `15 passed, 3 deselected in 3.81s`.
- Task 1 greps: `_NOT_DRIVE_LETTER` `2`; added-import `0`. ruff on both files:
  `All checks passed!`.
- Task 2 (`82-04-t2.txt`): exit `0`, `70 passed in 11.40s`. It printed
  `RED test_the_titlecase_fold_is_load_bearing (titlecase partners) AssertionError` and
  `RED test_the_titlecase_fold_is_load_bearing (U+00DF kept) AssertionError`.
- Task 2 greps: `== 27` `1`; discovery-token `0`; added import/def `0`. ruff on both files:
  `All checks passed!`.
- Light set (`82-04-light.txt`): exit `0`, `180 passed in 86.10s (0:01:26)`.
- Heavy set (`82-04-heavy.txt`): exit `1`, `1 failed, 897 passed in 901.58s (0:15:01)`. The only
  FAILED line is the pre-registered R71-E1 node:

```
FAILED tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs
```

## Governance (over committed trees and exact paths)

```
GOV_DIFF=0
WT_GOV_DIFF=0
```

Commit-path listing `git log --name-only --format= BASE..HEAD | sort -u`. Before the SUMMARY
commit it listed the four code paths. After it, the SUMMARY path is added:

```
.planning/phases/82-driver-run-service-test-hardening/82-04-SUMMARY.md
scripts/demo5_real_render.py
src/hayes_verify/run_service_entry.py
tests/test_demo5_real_render_driver.py
tests/test_v67_run_package.py
```

- `git diff --name-status --diff-filter=ADR BASE HEAD -- src scripts tests`: empty.
- Added-import grep over the driver and the entry, BASE..HEAD: `0`.
- `hayes_verify.__file__`: `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`.
- Porcelain: `266` after each commit (equal to PORC0).

## Out of scope (R82-E2)

CR82-WR-01..05, CR82-IN-01..05, K-1 and K-2 are untouched and stay on the Phase 83 table. The
one exception is CR82-IN-02's iota-subscript rows, which are the same rows as CR-02's fix. The
U+017F/U+0131 rationale, the R72-07 sentence, `WIN32_SPELLING_ROWS`, `deliver`, `check_counts`
and `render_checked` were not edited. No requirement is ticked and no tracking helper was called.

## Deviations from Plan

None. The plan was executed as written; the inline drive test above is an agent pick within the
plan's bounds. There were no STOPs.

## Self-Check: PASSED

The four modified files exist, and commits 7b10162d99 and cca898e64a are in `git log`.
