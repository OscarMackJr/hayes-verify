---
phase: 85-suite-precheck-code-fixes
plan: 07
subsystem: recurrence-test
tags: [CDFIX-04, R-SUM, R-INST, WR-02, IN-02]
requires: [85-06]
provides:
  - "tests/test_planning_record_frontmatter.py: R-SUM refuses any other requirements* key and any line matching the WR-02 regex on every frontmatter line, and reports plan ids in neither list as uncovered"
  - "CITED_TOKEN in T is 7-40 hex in either case, lower-cased before resolve_cited; DEBT72 untouched"
  - "five R-SUM plants and two clause (c) plants, RED by assertion at c06cee9061; T collects 11"
affects: [86]
tech-stack:
  added: []
  patterns:
    - "new R-SUM checks are separate if-statements after the existing elif chain, so every existing message is kept"
key-files:
  created:
    - .planning/phases/85-suite-precheck-code-fixes/85-07-SUMMARY.md
  modified:
    - tests/test_planning_record_frontmatter.py
key-decisions:
  - "Agent pick 4 (orchestrator, v7.2 Q8): the WR-02 regex judges every frontmatter line; R85-E1 kept that scope"
  - "R85-E2: rehearsal acceptance is the outcome-line comparison (SETS_SAME plus HEAD problems 0)"
requirements-completed: []
requirements-contributed: [CDFIX-04]
duration: 45min
completed: 2026-12-12
---

# Phase 85 Plan 07: R-SUM WR-02 and clause (c) IN-02 Summary

R-SUM now refuses dropped or half-done requirements written without the word "contribut".
Clause (c) now sees 7-40 hex citations in either case.
Both fixes went RED first under D85-01, using named in-memory plants.

## Findings fixed (D85-04)

| Finding | Fixing commit | RED commit | Named plants |
|---|---|---|---|
| WR-02 (84-REVIEW) | aa25804fe3 | c06cee9061 | `test_r_sum_is_load_bearing`: `sum-completed-empty`, `sum-partial-key`, `sum-status-not-complete`, `sum-legacy-requirements`, `sum-partial-word` |
| IN-02 (84-REVIEW) | aa25804fe3 | c06cee9061 | `test_r_inst_is_load_bearing[c]`: `cite-7-hex`, `cite-upper-hex` |

What changed in `tests/test_planning_record_frontmatter.py`:

- **WR-02, forbidden keys.** A frontmatter key that starts with `requirements` and is neither `requirements-completed`
  nor `requirements-contributed` gives `form: forbidden key line`. The existing `requirements_note`/`requirements_completed`
  branch keeps its exact message, and the new check skips those two keys so they are not reported twice.
- **WR-02, the regex.** A frontmatter line matching `(?i)not complete|partial` gives `form: partial or not-complete line`.
- **WR-02, uncovered ids.** The add-commit and plan lookup now run before the old `if not every` early return, and that
  early return is gone. A plan id that is in neither list gives `uncovered: <id> at <sha10>`.
- **WR-02, existing messages.** The fail-closed messages for "no add commit" and "no plan frontmatter" are unchanged.
- **IN-02.** `CITED_TOKEN` is `(?<![0-9A-Za-z])[0-9a-fA-F]{7,40}(?![0-9A-Za-z])`, and `rule_inst_c` lower-cases each
  token before `resolve_cited`. DEBT72's own `CITED_TOKEN` is unchanged (`DEBT72_DIFF=0`).
- **Docstring.** The module docstring describes both changes in the R-SUM and R-INST bullets.

## Pre-registered figures (all matched; `$SP/85-07-prereg.txt`)

- **T.** It collected 11 tests at dispatch and 11 after. `_sum_messages` had the shape the plan describes.
- **84-01..06 and 85-01..06 SUMMARYs at HEAD.** No frontmatter line matches the regex. The only requirements keys are
  completed and contributed. Every plan id is covered.
- **Plant plan.** The plan for `SUMMARY_PLANT_PATH` (83-06 at PINNED) lists exactly CLEND-01.
- **Short citations at HEAD.** The only new token that resolves is `a9caac1` in 84-REVIEW.md. It points to a9caac1cb3,
  committed before the file's `reviewed: 2026-12-12T17:36:46Z`, so it adds no problem.
- **Short citations at PINNED.** No new token resolves.
- **PINNED itself.** `7a31b0f` resolves uniquely to PINNED, committed 2026-12-12T09:13:10-05:00. That is later than
  82-REVIEW's `reviewed: 2026-12-10T20:02:02Z`.
- **PINNED rule results.** The sum rule flags 24 files and inst_c flags 6. 82-REVIEW and 82-VERIFICATION are clean.

## RED (Task 1, commit c06cee9061; `$SP/85-07-red.txt`)

```
2 failed, 9 passed in 18.07s
FAILED tests/test_planning_record_frontmatter.py::test_r_sum_is_load_bearing
FAILED tests/test_planning_record_frontmatter.py::test_r_inst_is_load_bearing[c]
E   AssertionError: sum plants not caught: ['sum-completed-empty', 'sum-partial-key', 'sum-status-not-complete', 'sum-legacy-requirements', 'sum-partial-word']
E   AssertionError: plants not caught: ['cite-7-hex', 'cite-upper-hex']
```

The RED run exited 1, and the raw-exception grep printed `0`.

## STOP, rulings, and rehearsal (Task 2)

The first Task 2 rehearsal stopped execution. The record is in `$SP/85-07-stop.txt`; it is kept by design under the
ruling.

- **Uncommitted fix.** With the fix applied but not committed, T gave 11 passed and HEAD gave 0 problems. The fix was
  saved to `$SP/85-07-fix.diff` and T was hand-reverted to the RED bytes.
- **Agent pick 4: a false positive at PINNED/79.** The regex matched two prose lines in the frontmatter of
  `.planning/phases/82-driver-run-service-test-hardening/82-01-SUMMARY.md` (lines 7 and 32). Both name the D82-01
  `.partial` temp file. That file was already in the PINNED sum set for another reason, so no set changed.
- **Full-output diff.** The plan's `REHEARSE_SAME` diff failed. `PINNED problem count` grew from 56 to 131. All 75 added
  lines are PINNED sum messages from the new checks:
  - forbidden `requirements:` keys;
  - lines matching the regex;
  - `uncovered:` ids.

The developer then ruled, as recorded in `85-EXECUTION-RULINGS.md` (d3215c55a7):

- **R85-E1.** The regex stays on every frontmatter line. The two 82-01 lines are an accepted known residual in a file
  that is already flagged.
- **R85-E2.** The rehearsal acceptance is the comparison of outcome lines: HEAD problems, the PINNED file set for each
  rule, judged counts and the unjudged list. Together with `HEAD problems 0`, this replaces the full-output diff. The
  growth from 56 to 131 is the intended effect of WR-02.

Under these rulings, the saved fix was re-applied unchanged. Before applying it, T at HEAD matched the c06cee9061 bytes,
and afterwards the file was byte-equal to `$SP/85-07-fix-T.py.txt`. The rehearsal was then run again.

- `$SP/85-07-rehearse-before-sets.txt` vs `-after-sets.txt`: `SETS_SAME`; `HEAD problems 0`.
- `$SP/85-07-rehearse-after.txt`: `PINNED problem count 131` (before: 56).

## GREEN and checks (commit aa25804fe3)

- `$SP/85-07-green.txt`: exit `0`, `11 passed in 25.99s`.
- ruff on T only: `All checks passed!`.
- Removed-assert count: `0`.
- `{7,40}` grep: `1`.
- `DEBT72_DIFF=0`.
- Forbidden-token grep: `0`. No non-ASCII characters and no line over 100 columns.
- Light set (`$SP/85-07-light.txt`): exit `0`, `32 passed in 124.73s (0:02:04)`.
- Interpreter: `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`.

## Deviations from Plan

1. **STOP_RECORDED.** Task 2 stopped on the agent pick 4 rehearsal. It resumed under R85-E1 and R85-E2. `$SP/85-07-stop.txt` exists,
   although the plan's verify expects it to be absent. Under the rulings this is by design.
2. **Rehearsal acceptance replaced (R85-E2).** The full-output `REHEARSE_SAME` diff was replaced by `SETS_SAME` plus
   `HEAD problems 0`. T-85-64 now rests on the set comparison.
3. **Pytest FAILED-line suffix.** This is known host behaviour, not a STOP. The FAILED lines carry no ` - AssertionError`
   suffix. The evidence is the `E   AssertionError` lines above, together with the raw-exception grep printing `0`.

No existing assert line was removed or rewritten. No Phase 84 record was edited.

## Known Stubs

None.

## Self-Check: PASSED
