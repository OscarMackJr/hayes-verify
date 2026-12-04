---
phase: 71-carried-debt-cr69-wr-02-cr69-in-01-07-wr66-in66-in67-cr651
plan: 07
subsystem: tests (DEMO-1A profile boundaries)
tags: [RDEBT-03, WR66-09, WR66-10, WR66-11, R71-16]
requires: [71-06]
provides:
  - "_tracked_module_names(): one HEAD-tracked population for F7a and F8a"
  - "decision reader outcome-literal pin (['NOT_APPLICABLE'], no outcome collection)"
  - "in-seam self-check refusing an import of the decision reader (R71-16)"
affects: [71-09 shard counts]
tech-stack:
  added: []
  patterns: ["in-memory legs via pytest.MonkeyPatch.context() on THIS_MODULE"]
key-files:
  created: []
  modified: [tests/test_demo1a_profile_boundaries.py]
decisions:
  - "WR66-11 fixed per R71-16 'Fix in-seam self-check (Recommended)'; purity file not edited"
metrics:
  completed: 2026-12-04
  tasks: 3
  files: 1
---

# Phase 71 Plan 07: WR66-09/10/11 in the boundaries file Summary

F7a and F8a now share one HEAD-tracked module population through `_tracked_module_names()`.
The decision reader is pinned to the single outcome literal `NOT_APPLICABLE`. The boundaries
file refuses its own import of the decision reader (R71-16). All three have in-memory plants
that prove they are load-bearing.

## Commits

| Commit | Item | Files |
|--------|------|-------|
| `a75b2b31d7` (C71-DEMO) | WR66-09, WR66-10 | `M tests/test_demo1a_profile_boundaries.py` |
| `0002a3a038` (C71-W11) | WR66-11 per R71-16 | `M tests/test_demo1a_profile_boundaries.py` |

Each commit was audited with `git show --name-status`; each changes exactly that one path.

## Pre-registered facts (re-measured at PLAN_BASE 1f8d692c2f; all held, no STOP)

- 23 nodes; the line anchors :469, :508, :517, :551, :1052, :1061 and :1142-1150 match.
- `_outside_glob_module_names()` holds 63 names in the working tree. The one untracked name
  is `evaluator_registry.py`. Filtered to tracked names, `_fallback_bypasses` equals the 11
  `_OUTSIDE_GLOB_ROUTING_EXEMPTIONS`.
- `CONTROL_OUTCOMES` is as registered. The reader's only non-docstring outcome literal is
  `'NOT_APPLICABLE'` at line 93. It names no `_OUTCOME_COLLECTION_NAMES`.
- `grep -c "ems_v2_decision_reader"` gives 3 at PLAN_BASE and 3 after C71-W11, so no new
  contiguous token was added.

## What changed

- **WR66-09.** Added `_tracked_module_names() -> frozenset[str]`. Its docstring is the one
  place that names the population. F7a calls it, and its figures and assertions are
  unchanged. F8a reads `_routing_population()`, which is
  `tuple(n for n in _outside_glob_module_names() if n in _tracked_module_names())`.
  - The new test is `test_the_routing_population_ignores_an_untracked_module`. It plants
    `zz_untracked.py` into the working-tree list in memory, and the population stays
    unchanged.
  - With `_tracked_module_names` disarmed in memory the check raises AssertionError.
    Restored, it is green again.
- **WR66-10.** Added `decision_reader_outcome_literals`, `decision_reader_collection_names`
  and `_assert_reader_outcome_pin`. The reader source is read from disk, with its name built
  as `"ems_v2_" + "decision_reader" + ".py"`.
  - New tests: `test_the_decision_reader_names_only_the_not_applicable_outcome` and
    `test_the_decision_reader_outcome_pin_is_load_bearing`.
  - Plants: a `PASS` plant gives `["NOT_APPLICABLE", "PASS"]` and a `CONTROL_OUTCOMES`
    plant gives `["CONTROL_OUTCOMES"]`. Each makes the pin raise AssertionError.
  - With the literal scanner disarmed the `PASS` plant passes. Restored, it is red again.
  - The F8a comment cites the new test.
- **WR66-11 per R71-16.** Added `reader_import_problems` and `_assert_no_reader_import`. They
  catch `Import`, `ImportFrom` (by module or by alias), `importlib.import_module`,
  `import_module` and `__import__` with a string constant naming the reader. The module name
  is built inside the function.
  - New tests: `test_this_file_does_not_import_the_decision_reader`, which reads this file's
    own source, and `test_the_reader_import_check_is_load_bearing`.
  - The load-bearing test uses four plants, and each gives exactly one problem.
  - With the scanner disarmed (`lambda _s: []`) the plants pass. Restored, they are red
    again.
  - `tests/test_ems_v2_decision_reader_purity.py` is not edited.

## Verification

| Run | Summary line |
|-----|--------------|
| Task 1 RED (`71-07-red1.txt`) | `1 failed` -- `AssertionError: the routing population counts zz_untracked.py` |
| Task 1 green (`71-07-t1.txt`) | `24 passed` |
| Task 2 RED (`71-07-red2.txt`, stub scanners) | `2 failed, 24 deselected` -- `AssertionError: the decision reader's outcome literals: []` |
| Task 2 green (`71-07-t2.txt`) | `26 passed` |
| Task 3 RED (`71-07-red3.txt`, stub scanner) | `1 failed, 1 passed, 26 deselected` -- `AssertionError: from hayes_verify import ems_v2_decision_reader` |
| Task 3 green (`71-07-t3.txt`) | `28 passed` |
| `tests/test_ems_v2_decision_reader_purity.py` (`71-07-purity.txt`, `71-07-purity3.txt`) | `16 passed` both times (file unedited) |
| `tests/test_lint_line_length_regression.py` (after each task) | `8 passed` |
| ruff check (touched file only) | `All checks passed!` before each commit |
| `.planning/v6.7-DISPATCH-CHECK.py.txt` | `PLANS 13`, `PROBLEMS 0`; `--self-test` `SELF-TEST 70/70` |

The RED lines, printed with `-s` in `71-07-t3.txt`:

- `RED routing_population AssertionError`
- `RED reader_outcome_pin AssertionError`
- `RED reader_import AssertionError`

Every RED was an AssertionError, never an ImportError, NameError or AttributeError. The Task
2 and Task 3 RED stages used stub scanners that returned `[]`.

The scratch files are in
`C:\Users\OMack\AppData\Local\Temp\claude\s\221658000099\scratchpad\p71\`.

## Delta for plan 71-09

- `tests/test_demo1a_profile_boundaries.py`: collect-only count before is **23**, after is
  **28** (+5).
- The five new nodes are:
  - `test_the_routing_population_ignores_an_untracked_module`
  - `test_the_decision_reader_names_only_the_not_applicable_outcome`
  - `test_the_decision_reader_outcome_pin_is_load_bearing`
  - `test_this_file_does_not_import_the_decision_reader`
  - `test_the_reader_import_check_is_load_bearing`
- No renames.

## Porcelain

PORC0 is 266. The count was 266 after C71-DEMO and 266 after C71-W11. It is 267 while this
SUMMARY is uncommitted.

## Agent picks (each "agent pick (not a ruling)")

- **Helper names:** `_tracked_module_names`, `_routing_population`, `_decision_reader_source`,
  `decision_reader_outcome_literals`, `decision_reader_collection_names`,
  `_assert_reader_outcome_pin`, `reader_import_problems`, `_assert_no_reader_import`,
  `_assert_population_ignores`, and the module handle `THIS_MODULE` (with `import sys`).
  - `_routing_population` is an extra helper. The plan put the filter inline in F8a. It is
    needed so the Task 1 test can observe F8a's own population.
  - The filter expression is the plan's, and `_tracked_module_names()` appears in it.
- **Message strings and RED print lines:** as listed above.
- **Test names:** as the plan states them, plus the helpers above.
- `_tracked_module_names` filters to `*.py` names other than `__init__.py`, as its docstring
  states. F7a's old `tracked` set held every non-tree entry. The intersections with the
  `*.py` sets are the same, and measurement found no tracked non-`.py` entry.
- The reader-import check also catches a bare `import_module(...)` call, for
  `from importlib import import_module`. This is a superset of the ruling's option text.

## Deviations from Plan

None that change an outcome.

- **Process.** The first Task 2 RED edit, applied through a bash heredoc, turned the `\n`
  escapes in the two plant strings into real newlines, and the run failed with
  `SyntaxError`. This was corrected with the Edit tool before the RED run, which was then
  re-run as a real AssertionError. No commit carried it.
- **Process.** Short selections of under 1 s were run in the foreground. The file-wide and
  purity runs in Tasks 1 and 2 were run in the background.

No STOP occurred.

- The pre-registered facts held.
- The purity file's outcome was unchanged: 16 passed.
- The self-check needed no file outside the plan.
- The guard hook denied no command I needed.
- The known red R71-E1 was not exercised, because its file was not run.

## Known Stubs

None.

## Self-Check: PASSED

- `tests/test_demo1a_profile_boundaries.py` exists and contains
  `def test_the_decision_reader_names_only_the_not_applicable_outcome(`.
- `_tracked_module_names()` appears 5 times.
- Commits `a75b2b31d7` and `0002a3a038` exist on `planning/aa4-d8-milestone`.
