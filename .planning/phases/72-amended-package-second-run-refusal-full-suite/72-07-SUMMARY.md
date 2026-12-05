---
phase: 72-amended-package-second-run-refusal-full-suite
plan: 07
subsystem: tests (EMS v2 output regeneration harness)
tags: [CR71-WR-07, CR71-IN-04, R72-01, R72-02, R72-10, RREG-01]
requires: [72-06]
provides:
  - "row_binding_problems(path, commit, ruling) in tests/test_ems_v2_output_regen.py"
  - "admission_chain(expected, rows, *, binding: object = row_binding_problems)"
  - "edits_table_69 TableError for a non-object question and a non-list edits/overlay"
affects: [tests/test_ems_v2_output_regen.py]
tech-stack:
  added: []
  patterns: ["in-memory disarm passed as a keyword parameter (binding=), not a module patch"]
key-files:
  created: []
  modified:
    - tests/test_ems_v2_output_regen.py
decisions:
  - "R72-01 (Fix with the replacement) and R72-02 (Fix if harness is in seam) applied as ruled"
metrics:
  completed: 2026-12-05
  tasks: 2
  files: 1
---

# Phase 72 Plan 07: CR71-WR-07 / CR71-IN-04 regen-harness debt Summary

Each ADMISSION_CHAIN row is now bound to its ruling. The commit subject must name the ruling id,
word-bounded, and the commit must change the row's path. The check runs after the candidate check,
so every earlier problem text is unchanged. `edits_table_69` now raises TableError, naming the
question, when a question is not an object or when `edits`/`overlay` is not a list.

## Commits

| Id | Hash | Name-status |
|----|------|-------------|
| C72-REGEN | aa687cf83e | `M tests/test_ems_v2_output_regen.py` (audited: exactly one line) |

PLAN_BASE 5ab702835ecf692bd61486fd3ad110fb7110cf21. Plan sha256 604186f9...d4af verified before
the start. The plan has been unchanged since PLANS_COMMIT 105107e604.

## Pre-registered facts (Step 0, `72-07-start.txt`)

All three rows match the plan:
- edc3132a4c: subject "test(65-04): ... (R65-01, DDEBT-01)". It changes only
  `tests/test_run_service_crash_matrix.py`.
- 7b4c3b05ab: subject "... (DREG-01, DDEBT-02, D65.1-02, R65.1-01, R65.1-E4)". It changes only
  `tests/test_run_service_ledger.py`.
- 2df4ee02fc: subject "... (SC3; R67-03, R67-09)". It changes six paths. ENTRY_SOURCES is one of
  them and LEDGER is not.

The harness file had 5464 lines at PLAN_BASE. The committed Phase 69 table has `edits` as a list on
Y02 and `overlay` as a list on Y10, so the planned qids were used unchanged.

## RED (measured before any implementation, `72-07-red.txt`)

`-k "row_binding or malformed_question"`: `4 failed, 52 deselected in 2.58s`.
- `test_the_admission_row_binding_is_load_bearing`: `AssertionError: assert [] == [... 'row R67-03
  commit subject does not name R67-03']`. The unrelated ruling was admitted.
- `[Y02-question]`: `AttributeError: 'list' object has no attribute 'get'` (line 2671).
- `[Y02-edits]`: `TypeError: 'int' object is not iterable` (line 2675).
- `[Y10-overlay]`: `TypeError: 'int' object is not iterable` (line 2687).

The three container cases show the CR71-IN-04 defect itself: the error escapes
`pytest.raises(TableError)`. No RED came from an ImportError or NameError. The armed assertion runs
before any call to the new name or keyword.

## Verify runs (summary lines verbatim)

| File | Command scope | Summary line |
|------|---------------|--------------|
| `72-07-regen.txt` | `tests/test_ems_v2_output_regen.py -s` | `56 passed in 225.13s (0:03:45)` |
| `72-07-sweep.txt` | consumption-record sweep + `test_lint_line_length_regression.py` | `9 passed in 29.16s` |
| `72-07-v1.txt` | crash_matrix + ledger + entry_sources | `729 passed in 247.23s (0:04:07)` |
| `72-07-v2.txt` | credential sweep + shard partition | `40 passed in 9.97s` |

- RED line: `RED row_binding AssertionError` appears once in `72-07-regen.txt`. The existing
  `RED chain_shape AssertionError` line is also present.
- Collect count: 52 before, 56 after (52 + 1 binding test + 3 parametrized container cases).
- Candidates and goldens: the harness's own `candidate_paths(committed table)` plus TERMINAL_GOLDEN
  and NEWGOLD gave 19 paths. `git diff --quiet 5ab702835e -- <path>` exits 0 for every one
  (`PATHS 19 CHANGED 0`, `72-07-candidates.txt`). `git diff --name-only 5ab702835e HEAD` lists only
  the harness.
- Acceptance greps: removed-line grep for row ids and commits = `0`. The `"--apply"|"--apply67"`
  count is 10 before and after.
- `ruff check tests/test_ems_v2_output_regen.py`: "All checks passed!". `ruff format --check`
  reports only pre-existing formatting, on lines this plan did not touch, so no format was applied.
  The added lines are ASCII with no tab, and every line is at most 100 columns.
- Dispatch check: `PLANS 25` / `PROBLEMS 0`. Self-test: `SELF-TEST 70/70`.
- Porcelain: 266 (= PORC0) after C72-REGEN, before this SUMMARY.

## What changed

- `row_binding_problems(path, commit, ruling) -> list[str]` (CR71-WR-07, R72-01). It reads
  `git log -1 --format=%s` and `git diff-tree --no-commit-id --name-only -r` through `_git`, and
  returns one problem per failing clause.
- `admission_chain(..., *, binding: object = row_binding_problems)` calls `binding` after the
  candidate check and before the parent-bytes read. On a problem it extends the list and moves to
  the next row (`continue`). Every existing call is unchanged.
- `CHAIN_PROBLEM_SHAPES` gained the two binding shapes. The plan's action said to add them if
  `chain_shape_problems` enumerates accepted shapes, and it does. A real binding failure is then
  classified instead of being reported as "takes none of the chain problem shapes".
- `test_the_admission_row_binding_is_load_bearing(capsys)` checks these cases:
  - Each real row alone gives no problem.
  - CRASH/edc/R67-03 gives exactly the subject problem when armed. Disarmed
    (`binding=lambda *_a: []`) it raises AssertionError, and the RED line is printed from
    `caught.type.__name__`. Restored, it is green again.
  - LEDGER/2df4ee02fc/R67-03 gives exactly the path problem.
  - `row_binding_problems` is `[]` for the three real rows.
  - The prefix `R65-0` of `R65-01` is not a match (T-72-47).
  - Commits and ruling ids come from `ADMISSION_CHAIN` by index.
- `edits_table_69` (CR71-IN-04, R72-02): a `type(question) is not dict` check runs first. Then
  `edits` and `overlay` each go `None -> []`, and any other non-list raises TableError
  `question 'Yxx' <name> is not a list`. The docstring has the new clause.
- `test_edits_table_69_reports_a_malformed_question_or_container_as_table_error` runs over
  `_MALFORMED_QUESTIONS_69 = (("Y02","question"), ("Y02","edits"), ("Y10","overlay"))`. It first
  asserts that the committed table parses to the same value.

## Agent picks (each an agent pick (not a ruling))

- The binding is a separate function, `row_binding_problems(path, commit, ruling)`. It is passed
  into `admission_chain` as the keyword `binding`, and the leg passes its stub as a parameter.
- It runs after the candidate check and before the parent-bytes check.
- The two problem texts are the ones the plan gives.
- The ruling-id regex is `(?<![\w.-])` + `re.escape(ruling)` + `(?![\w.-])`.
- Field value types inside entries are left as they are.
- The two `CHAIN_PROBLEM_SHAPES` additions (from the plan's action).
- The disarm leg uses `pytest.raises(...) as caught` and prints under `capsys.disabled()`, which is
  the file's existing RED-print convention.

## Deviations from Plan

None in the code. One process note: the first whole-file run left out the project's
`-p tests.aa4_suite_netblock` plugin, which is in the configured test_command. It gave
`1 failed, 55 passed in 227.74s`. The failing node was
`test_the_generator_runs_offline_through_the_run_service`, which asserts the netblock flag is
installed. The rerun with the plugin gave `56 passed`. That rerun is the recorded run, and every
later run used the plugin. No outcome of an existing node changed.

Plan-named outcome changes: none. No STOP condition occurred.

## Known Stubs

None.

## Self-Check: PASSED

- `tests/test_ems_v2_output_regen.py` contains `def row_binding_problems(` and
  `binding: object = row_binding_problems`.
- Commit aa687cf83e exists, with name-status `M tests/test_ems_v2_output_regen.py`.
