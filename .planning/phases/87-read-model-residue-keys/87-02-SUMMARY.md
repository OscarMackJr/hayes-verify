---
phase: 87-read-model-residue-keys
plan: 02
subsystem: demo5-read-model
tags: [RCKEY-01, WR-01, gap-closure, D87-01]
requires: [87-01]
provides:
  - "tests/test_demo5_read_model.py: LAST_ROW_ACCOUNTING_KEYS, LAST_ROW_PACKAGE_CONTROL_KEYS, LAST_ROW_PLANTS, _last_row_plant, _row_zero_only"
  - "tests/test_demo5_read_model.py::test_a_key_missing_from_the_last_row_refuses_with_a_code (8 ids) and ::test_the_every_row_checks_are_load_bearing (D87-01 test-enforced)"
affects: [88, 89, 90, 91]
tech-stack:
  added: []
  patterns:
    - "per-check in-memory row-0-only mutant: fill the plant's key into rows 1..n, then call the real _records_shape_problem"
key-files:
  created:
    - .planning/phases/87-read-model-residue-keys/87-02-SUMMARY.md
  modified:
    - tests/test_demo5_read_model.py
key-decisions:
  - "a separate last-row table and test, not new MISSING_KEY_PLANTS ids; the 16 entries and both existing legs stay byte-unchanged (agent pick (Q8), not a ruling)"
  - "one mutant per check, eight in all, not one all-at-once mutant, so each kill is attributed to its own plant (agent pick (Q8), not a ruling)"
  - "insertion by the digest-checked scratch script p87_02_insert.py, not the Edit tool (agent pick (Q8), not a ruling)"
  - "the scratch textual-mutant run as corroboration of the in-memory leg (agent pick (Q8), not a ruling)"
  - "the requirements frontmatter choice: completed empty, RCKEY-01 listed on the second requirements line, 86-15 precedent (agent pick (Q8), not a ruling)"
  - "the dangling walk after the verify set, 87-01 precedent (agent pick (Q8), not a ruling)"
  - "the post run narrowed to the two frontmatter rules this SUMMARY can affect (agent pick (Q8), not a ruling)"
requirements-completed: []
requirements-contributed: [RCKEY-01]
duration: 10min
completed: 2026-12-16T16:45:00Z
---

# Phase 87 Plan 02: Last-row plants and per-check row-0-only mutant leg (WR-01) Summary

D87-01's every-row strictness is now test-enforced. Each of the eight row-level checks (accounting `control_id`,
`accounting_state`, `outcome`, `unresolved_condition`, `reason_code`; package-control `control_id`,
`evaluator_output`, `cited_records`) has a last-row plant. The plant removes the key from the last row or control
only, with row 0 intact, and must refuse `READ_RECORDS_UNREADABLE` with that plant's own fixed detail. A per-check
row-0-only mutant, swapped in memory, survives the 87-01 row-0 plant and is killed by its last-row plant: the plant
escapes as `KeyError(key)`. The change is a pure insertion of 89 lines into the test file. The source is untouched.

## Commits

| Task | Commit | Message |
|------|--------|---------|
| 1 | d4b9f6d188 | test(87-02): last-row plants and per-check row-0-only mutant leg for the eight row checks (RCKEY-01; D87-01, WR-01) |
| 2 | this commit | docs(87-02): summary |

BASE (HEAD at dispatch) = ef78b39a5199fd18deb229e8d467e947bd49fbce (`C:/temp/v80-p87/87-02-base.txt`). The plan
file's sha256 was confirmed as `f9639a48f968181956f3156da0e2d4412662999840294e310f8b46ada717a0bf` before Task 1.
`git diff --quiet d4e87368de BASE -- tests/test_demo5_read_model.py src/hayes_verify/demo5_read_model.py` exited `0`.

## What this closes

WR-01 (87-REVIEW.md): "D87-01 "required on every row" is not enforced by any test; a row-0-only mutant survives".
Every row-level plant deleted the key from index `[0]` only. A mutant such as
`if "accounting_state" not in terminal["control_accounting"][0]:` passed
`test_a_missing_run_record_key_refuses_with_a_code`, `test_the_missing_key_refusals_are_load_bearing` and
`test_the_missing_key_details_are_load_bearing` for all six row-level keys. The two pre-existing `control_id` row
checks had the same gap.

D87-01, verbatim from 87-CONTEXT.md:

- **D87-01:** The six row-level keys are required on **every row**:
  - accounting `accounting_state`, `outcome`, `unresolved_condition` and `reason_code`;
  - package-control `evaluator_output` and `cited_records`.

## Requirements choice

RCKEY-01 was completed by 87-01: its SUMMARY carries `requirements-completed: [RCKEY-01, RCKEY-02]`. This plan adds
enforcement for D87-01 under RCKEY-01, so the frontmatter lists it on the second requirements line and leaves
`requirements-completed` empty. This follows the 86-15 gap-plan precedent. The plan's own `requirements: [RCKEY-01]`
is covered by that list.

## Pre-registered figures, checked

All matched. None was measured first.

| Figure | Pre-registered | Seen |
|---|---|---|
| plan sha256 | `f9639a48...0bf` | same |
| N0 (porcelain at dispatch) | 266 | 266 (`87-02-porc0.txt`) |
| test file at BASE | sha256 `35cfe732...e0d7`, blob `32b1cb27...`, 1965 lines, LF only | same; CR count 0 |
| scratch digests (block, insert, probe, textual mutants, `t/` copy) | `a1d18b41...`, `8e022138...`, `10ee6e1e...`, `10bc5ae5...`, `9b6ccdeb...` | all five same |
| read model collected at BASE | 74 | `74 tests collected in 0.31s` |
| `plain` row counts | `ROWS 21 CONTROLS 21`; row 0 `EMS-CTRL-009`, last `EMS-CTRL-079` | same (probe exit 0) |
| probe per-plant line, all 8 | `real_last=True mutant_row0=True mutant_last=False mutant_last_outcome=KeyError disarmed_last=KeyError` | 8 of 8 |
| insertion | `INSERTED 9b6ccdeb...cd20d 2054` | same; `cmp` against `$SP/t/` copy: SAME |
| test-file numstat BASE..HEAD | `89	0`, no source line | `89	0	tests/test_demo5_read_model.py`; removed-line grep `0` |
| read model after Task 1 | `83 passed` | exit 0, `83 passed in 5.30s` |
| textual mutants | `none \| 83 passed`; each plant `2 failed, 81 passed` with its two named failures | all 9 (below) |
| forbidden-construct grep | 0 | 0 |
| ruff on the test file | `All checks passed!` | same |
| verify set after Task 1 | `107 passed` | exit 0, `107 passed in 48.13s` |
| dangling walk | `DANGLING 0` | same |
| porcelain after each commit | 266 | 266 after Task 1; after the SUMMARY commit, see Self-Check |

## Evidence

Probe (`C:/temp/v80-p87/87-02-probe-exec.txt`, exit 0):

```
hayes_verify at C:\temp\standars\hayes-verify\src\hayes_verify\demo5_read_model.py
ROWS 21 CONTROLS 21
ROW0 EMS-CTRL-009 ROWLAST EMS-CTRL-079
CTRL0 EMS-CTRL-009 CTRLLAST EMS-CTRL-079
accounting_row_no_control_id: real_last=True mutant_row0=True mutant_last=False mutant_last_outcome=KeyError disarmed_last=KeyError
accounting_row_no_accounting_state: real_last=True mutant_row0=True mutant_last=False mutant_last_outcome=KeyError disarmed_last=KeyError
accounting_row_no_outcome: real_last=True mutant_row0=True mutant_last=False mutant_last_outcome=KeyError disarmed_last=KeyError
accounting_row_no_unresolved_condition: real_last=True mutant_row0=True mutant_last=False mutant_last_outcome=KeyError disarmed_last=KeyError
accounting_row_no_reason_code: real_last=True mutant_row0=True mutant_last=False mutant_last_outcome=KeyError disarmed_last=KeyError
package_control_no_control_id: real_last=True mutant_row0=True mutant_last=False mutant_last_outcome=KeyError disarmed_last=KeyError
package_control_no_evaluator_output: real_last=True mutant_row0=True mutant_last=False mutant_last_outcome=KeyError disarmed_last=KeyError
package_control_no_cited_records: real_last=True mutant_row0=True mutant_last=False mutant_last_outcome=KeyError disarmed_last=KeyError
```

Read-model run with the in-memory leg (`C:/temp/v80-p87/87-02-rm.txt`, exit 0): `83 passed in 5.30s`.

Textual mutants (`C:/temp/v80-p87/87-02-textual-mutants-exec.txt`, exit 0). Scratch only: the review's textual
row-0-only form of each check was compiled into the imported module in the scratch conftest. Nothing was written
into the repository. The nine lines, verbatim:

```
none | 83 passed in 5.01s | [] | []
accounting_row_no_control_id | 2 failed, 81 passed in 4.68s | ['test_a_key_missing_from_the_last_row_refuses_with_a_code[accounting_row_no_control_id]', 'test_the_every_row_checks_are_load_bearing'] | ['MUTANT if any("control_id" not in row for row in terminal["control_accounting"][:1]):']
accounting_row_no_accounting_state | 2 failed, 81 passed in 4.61s | ['test_a_key_missing_from_the_last_row_refuses_with_a_code[accounting_row_no_accounting_state]', 'test_the_every_row_checks_are_load_bearing'] | ['MUTANT if any("accounting_state" not in row for row in terminal["control_accounting"][:1]):']
accounting_row_no_outcome | 2 failed, 81 passed in 4.56s | ['test_a_key_missing_from_the_last_row_refuses_with_a_code[accounting_row_no_outcome]', 'test_the_every_row_checks_are_load_bearing'] | ['MUTANT if any("outcome" not in row for row in terminal["control_accounting"][:1]):']
accounting_row_no_unresolved_condition | 2 failed, 81 passed in 4.64s | ['test_a_key_missing_from_the_last_row_refuses_with_a_code[accounting_row_no_unresolved_condition]', 'test_the_every_row_checks_are_load_bearing'] | ['MUTANT if any("unresolved_condition" not in row for row in terminal["control_accounting"][:1]):']
accounting_row_no_reason_code | 2 failed, 81 passed in 4.61s | ['test_a_key_missing_from_the_last_row_refuses_with_a_code[accounting_row_no_reason_code]', 'test_the_every_row_checks_are_load_bearing'] | ['MUTANT if any("reason_code" not in row for row in terminal["control_accounting"][:1]):']
package_control_no_control_id | 2 failed, 81 passed in 4.57s | ['test_a_key_missing_from_the_last_row_refuses_with_a_code[package_control_no_control_id]', 'test_the_every_row_checks_are_load_bearing'] | ['MUTANT if package is not None and any("control_id" not in control for control in package["controls"][:1]):']
package_control_no_evaluator_output | 2 failed, 81 passed in 4.41s | ['test_a_key_missing_from_the_last_row_refuses_with_a_code[package_control_no_evaluator_output]', 'test_the_every_row_checks_are_load_bearing'] | ['MUTANT if package is not None and any("evaluator_output" not in c for c in package["controls"][:1]):']
package_control_no_cited_records | 2 failed, 81 passed in 4.55s | ['test_a_key_missing_from_the_last_row_refuses_with_a_code[package_control_no_cited_records]', 'test_the_every_row_checks_are_load_bearing'] | ['MUTANT if package is not None and any("cited_records" not in c for c in package["controls"][:1]):']
```

The verify loop printed `none` count `1` and `<plant> 1` for all eight plants.

Verify set (`C:/temp/v80-p87/87-02-set.txt`, exit 0):
`tests/test_demo5_read_model.py tests/test_demo5_purity.py tests/test_lint_line_length_regression.py`, plus the two
consumption-record sweep node ids, gave `107 passed in 48.13s`. The real-render pin grep on the output printed `0`
(not run, D78-10).

- Walk (`C:/temp/v80-p87/87-02-walk.txt`): `DANGLING 0`.
- ruff on `tests/test_demo5_read_model.py`: `All checks passed!`.
- Interpreter: `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`.
- `tests/suite_shards.json`: the shard holding `tests/test_demo5_read_model.py` now collects 9 more tests than its
  recorded count. This is disclosed and not edited; the Phase 91 end suite re-measures.

## Out of scope

- Review IN-01..IN-04 are untouched.
- No source edit: `src/hayes_verify/demo5_read_model.py` is unchanged, and no type check was added (D87-02).
- No residue beyond the 11 keys was fixed (Q4).
- The known R-VAL red `test_closed_new_phases_have_a_compliant_validation` on 87-VALIDATION.md is left for the
  by-hand phase close. It was not run here.
- STATE.md, ROADMAP.md, REQUIREMENTS.md and 87-VALIDATION.md were not edited.

## Deviations from Plan

None - plan executed exactly as written. The permission classifier did not deny the textual-mutant step.
Porcelain read 267 between the insertion and the Task 1 commit, because the test file was modified and not yet
committed. It returned to 266 after the commit. This is the expected intermediate state, not a deviation.

## Known Stubs

None.

## Self-Check

- Commit d4b9f6d188 exists. `git show --name-status --format= HEAD` printed exactly
  `M	tests/test_demo5_read_model.py`, and porcelain was `266` after it.
- The test file's sha256 at HEAD is `9b6ccdeb550e0435f9014aa04ed363747d4b8f118cf708a38d1766e4255cd20d`.
- The evidence files are in `C:/temp/v80-p87/87-02-*`.
- The SUMMARY commit, the post run and the final porcelain count are reported to the orchestrator in the handback.

## Self-Check: PASSED
