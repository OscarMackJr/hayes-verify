---
phase: 72-amended-package-second-run-refusal-full-suite
plan: 05
subsystem: DEMO-1A profile boundaries test (reader-import self-check, outcome pin, routing population)
tags: [d72-08, cr71-wr-03, cr71-wr-04, cr71-wr-05, rreg-01]
requires:
  - 72-04 (29174c781c, PLAN_BASE)
provides:
  - reader_import_problems flags every dynamic-import call by callee name, attribute or alias, whatever its argument
  - decision_reader_collection_names sees import aliases
  - untracked_fallback_bypasses, a second population for uncommitted outside-glob modules, proven on stubs
affects:
  - plan 72-09 (re-records shard counts; this plan adds 1 node to tests/test_demo1a_profile_boundaries.py, 28 -> 29)
tech-stack:
  added: []
  patterns: [in-memory load-bearing legs (armed / disarmed AssertionError / restored), stubs passed as parameters]
key-files:
  created:
    - .planning/phases/72-amended-package-second-run-refusal-full-suite/72-05-SUMMARY.md
  modified:
    - tests/test_demo1a_profile_boundaries.py
decisions: []
metrics:
  completed: 2026-12-05
  tasks: 3
  files: 2
---

# Phase 72 Plan 05: Widened reader-import rule, alias-aware outcome pin, untracked-module population Summary

This plan fixes CR71-WR-03, WR-04 and WR-05 in `tests/test_demo1a_profile_boundaries.py`, and
changes no other file. Each fix has a named test and an in-memory load-bearing leg. The
real-source self-check `test_this_file_does_not_import_the_decision_reader` stays green under the
widened rule, so no STOP was raised. Both consumption sweeps and the reader-purity file are green.

## Commits

- C72-BOUND `24632234969ce6b492313ee46f96152d48cacb49`: `test(72-05): widened reader-import rule,
  alias-aware outcome pin, untracked-module population (CR71-WR-03/04/05, D72-08)`.
  Name-status: exactly `M	tests/test_demo1a_profile_boundaries.py`.

## Ruling and review items (verbatim)

D72-08: "D72-08 -- The warnings are fixed; the Info items are asked one at a time. [Selected: "Fix
warnings, ask Info per item (Recommended)"] CR71-WR-03, WR-04, WR-05 and WR-07 are fixed in Phase
72, each with a named test and a load-bearing leg. CR71-IN-01..05, IN-07 and IN-08 are put to the
developer one at a time at plan time, after research, as fix / carry / close (the D71-06..08
pattern)."

Quoted below from 71-REVIEW.md:

> **CR71-WR-03: The WR66-11 reader-import self-check misses computed and aliased dynamic imports**
> **File:** `tests/test_demo1a_profile_boundaries.py:1211-1262`
> **Issue:** `reader_import_problems` flags a dynamic import only when the callee is exactly
> `__import__`, `import_module` or `importlib.import_module`, **and** the first argument is a string
> `ast.Constant` that contains the stem. Each of these passes the check:
> - `importlib.import_module("hayes_verify.ems_v2_" + "decision_reader")` (a `BinOp`). This is the
>   very concatenation idiom the file uses to avoid a contiguous token.
> - an f-string (`JoinedStr`).
> - `import importlib as il; il.import_module(...)`.
> - `from importlib import import_module as im; im(...)`.
> - `importlib.util.spec_from_file_location(..., _MODULE_DIR / ("ems_v2_" + "decision_reader" + ".py"))`.
>
> The test docstring claims it refuses an import "statically or dynamically". Because the stem is
> deliberately never contiguous in this file, a constant-only scanner cannot see the most likely
> form of a dynamic import here.
> **Fix:** Flag any call whose resolved callee name is `import_module`, `__import__`,
> `spec_from_file_location`, `run_path` or `exec_module`, whatever its argument. Alternatively, flag
> any expression whose constant-folded string value (concatenated `Constant` parts of a `BinOp` or
> `JoinedStr`) contains the stem. Add a `"ems_v2_" + "decision_reader"` plant and an aliased-importlib
> plant to `test_the_reader_import_check_is_load_bearing`.

> **CR71-WR-04: `decision_reader_collection_names` ignores import aliases, unlike the routing predicate it backs**
> **File:** `tests/test_demo1a_profile_boundaries.py:1156-1164` (compare `:619-622`)
> **Issue:** The WR66-10 pin walks only `ast.Name` and `ast.Attribute`. In
> `from hayes_verify.demo1a_contracts import CONTROL_OUTCOMES as KNOWN`, every later use is `KNOWN`,
> and the import itself is an `ast.alias`, so the pin reports `[]` and the exemption stays hidden.
> The file's own routing predicate at `:619-622` checks `alias.name`/`alias.asname` for this reason.
> The new pin is therefore weaker than the sweep whose exemption it is meant to bound.
> **Fix:** Add the same alias branch:
> ```python
> elif isinstance(node, (ast.Import, ast.ImportFrom)):
>     for alias in node.names:
>         found |= {alias.name, alias.asname} & _OUTCOME_COLLECTION_NAMES
> ```
> Add an aliased-import plant to `test_the_decision_reader_outcome_pin_is_load_bearing`.

> **CR71-WR-05: WR66-09 makes the F8a routing sweep blind to an uncommitted module**
> **File:** `tests/test_demo1a_profile_boundaries.py:525-554, 1094`
> **Issue:** `_routing_population()` now filters the working-tree outside-glob list to the modules
> tracked at **HEAD**. A newly added `src/hayes_verify/*.py` that assigns an outcome without the
> fallback is now invisible to `test_the_outside_glob_routing_exemptions_are_the_measured_set` until
> it is committed. Executors run their verify set before committing, so SEC-23-01's "a tenth
> outside-glob outcome assigner is red" now fires only after the defect lands.
>
> The fix also aligns only the *names*. `_fallback_bypasses(_MODULE_DIR, outside)` still reads each
> module's *working-tree* content, so F7a (HEAD) and F8a (working tree) still measure different
> bytes for a modified tracked module. That is the remainder of WR66-09.
> **Fix:** Keep the tracked filter for the population. Also add a separate assertion that every
> untracked `*.py` in `_MODULE_DIR` is either absent or not a fallback bypass, so a new bypassing
> module is red before its commit. Alternatively, read the module contents from the HEAD blobs so
> F7a and F8a measure the same bytes, and disclose the pre-commit blind spot in the docstring.

## What changed

- **CR71-WR-03.** The callee names are in `_DYNAMIC_IMPORT_CALLEES` = {`__import__`,
  `import_module`, `spec_from_file_location`, `run_path`, `exec_module`}. Alias modules are in
  `_DYNAMIC_IMPORT_MODULES` = {`importlib`, `importlib.util`, `runpy`}. Both are string-constant
  frozensets. `reader_import_problems` first collects aliases. From `import <module> as X` it takes
  X. From `from <module> import ... as Y` it takes the bound name, where the module is one of the
  three or the imported name is a callee. A Call is one problem when its callee is a Name in the
  callee set or the alias set, or an Attribute whose `attr` is in the callee set, whatever its
  arguments. The problem text is `"<line>: dynamic import call <unparsed callee>"`. The
  Import/ImportFrom branches are unchanged. `test_the_reader_import_check_is_load_bearing` now has
  nine plants. The five new ones are a `+` name, an f-string, `import importlib as il` + `il.import_module`,
  `from importlib import import_module as im` + `im(...)`, and
  `importlib.util.spec_from_file_location`. Each new plant gives exactly one problem.
- **CR71-WR-04.** `decision_reader_collection_names` now has an Import/ImportFrom alias branch, the
  one the review gives. `test_the_decision_reader_outcome_pin_is_load_bearing` now covers the
  aliased plant `real + "\nfrom hayes_verify.demo1a_contracts import CONTROL_OUTCOMES as KNOWN\n"`.
  The scanner reports `["CONTROL_OUTCOMES"]` and the pin raises. With `collections_of=lambda _s: []`
  passed in, the pin passes. Restored, it raises again.
- **CR71-WR-05.** `untracked_fallback_bypasses(outside_glob, tracked_names, bypasses_of)` returns
  the outside-glob names that are not tracked and that `bypasses_of` reports. By default
  `bypasses_of` is `_fallback_bypasses` over `_MODULE_DIR`. The helper
  `_assert_untracked_bypass_surfaced` and the new test
  `test_an_untracked_outcome_assigning_module_is_surfaced` use stubs only: a planted
  `zz_untracked.py` name and a stub bypass reporter. No file is written, no real untracked file is
  read or asserted over, and the helper is never run over the real worktree. With a routed stub
  the result is `[]`. Disarmed with `tracked_names=lambda: frozenset(planted())`, the check raises
  AssertionError. Restored, it is green. The F8a docstring now carries the plan's disclosure
  sentence. The F8a assertion and its count of 11 are unchanged
  (`grep -c "assert len(_OUTSIDE_GLOB_ROUTING_EXEMPTIONS) == 11"` prints `1`).

## Agent picks (not rulings)

- WR-03 by the review's first alternative (callee-name rule with alias resolution) rather than
  constant folding -- agent pick (not a ruling).
- WR-05 in research's in-memory form plus a docstring disclosure -- agent pick (not a ruling).
- Helper and test names (`_DYNAMIC_IMPORT_CALLEES`, `_DYNAMIC_IMPORT_MODULES`,
  `untracked_fallback_bypasses`, `_assert_untracked_bypass_surfaced`,
  `test_an_untracked_outcome_assigning_module_is_surfaced`) -- agent pick (not a ruling).
- The WR-05 test uses the real `_tracked_module_names()` as its tracked set, as the plan's
  behaviour says. Real outside-glob names enter the stub reporter, which reports only the plant,
  so no real untracked module is read -- agent pick (not a ruling).
- An extra RED line, `RED reader_outcome_alias <type>`, is printed from the caught exception of
  the WR-04 aliased plant -- agent pick (not a ruling).

## Evidence (summary lines verbatim, judged from the files, not piped exit codes)

Each scratch file below is under `C:/Users/OMack/AppData/Local/Temp/claude/s/108095367919/scratchpad/p72/`.

- Collect before (`72-05-collect0.txt`): `28 tests collected in 0.24s`. After: 29 (`72-05-bound.txt`).
- RED (`72-05-red1.txt`): `2 failed, 26 deselected in 0.44s`. Both failures were
  AssertionError (`assert [] == ['CONTROL_OUTCOMES']`; `assert 0 == 1` on the `+` plant).
  `grep -cE "ImportError|NameError|AttributeError"` prints `0`.
- Task 1 (`72-05-t1.txt`): `2 passed, 26 deselected in 0.75s`.
- Whole file (`72-05-bound.txt`): `29 passed in 4.29s`. RED lines:
  - `RED routing_population AssertionError`
  - `RED untracked_population AssertionError`
  - `RED reader_outcome_pin AssertionError`
  - `RED reader_outcome_alias AssertionError`
  - `RED reader_import AssertionError`
  - `grep -c "RED untracked_population AssertionError"` prints `1`.
- Sweeps (`72-05-sweeps.txt`: `test_no_test_writes_the_real_consumption_record` and
  `tests/test_ems_v2_decision_reader_purity.py`): `17 passed in 27.79s`.
- Lint: `ruff check tests/test_demo1a_profile_boundaries.py` printed `All checks passed!`, with no
  `--fix`. `tests/test_lint_line_length_regression.py` (`72-05-lint.txt`): `8 passed in 2.83s`.
- Verify 1 (`72-05-v1.txt`: boundaries, reader purity, v4.1 consumption sweep, v6.7 consumption
  sweep): `90 passed in 60.75s (0:01:00)`.
- Verify 2 (`72-05-v2.txt`: line-length regression, credential sweep): `37 passed in 5.75s`.
- Dispatch check: `PLANS 25`, `PROBLEMS 0`. Self-test: `SELF-TEST 70/70`.
- Acceptance greps on the file:
  - The `sys.modules|exec(|eval(|^import importlib|^from importlib|as monkeypatch` grep prints `0`.
  - `ems_v2_decision_reader` prints `3`, the same as at PLAN_BASE.
  - `demo1b_run` prints `2`, unchanged.
  - No line is over 100 columns.
  - No tab or non-ASCII character was added. The 3 non-ASCII lines are pre-existing.
- Porcelain: `266` (PORC0) before this SUMMARY was written.

## Plan-named outcome changes

None. Every existing node keeps its outcome. The one new node passes.

## Deviations from Plan

None. The plan was executed as written. ruff format's report lists differences that were already
in the file at PLAN_BASE, plus one wrap of a new frozenset line. ruff format is not part of the
lint contract, so no format was applied.

## Threat register

- T-72-34: `test_the_reader_import_check_is_load_bearing` (nine plants) and
  `test_this_file_does_not_import_the_decision_reader`, both green.
- T-72-35: the aliased plant in `test_the_decision_reader_outcome_pin_is_load_bearing`.
- T-72-36: `test_an_untracked_outcome_assigning_module_is_surfaced`.
- T-72-37: accepted, as the plan says. The blind spot is disclosed in the F8a docstring.
- T-72-28: `test_no_test_writes_the_real_consumption_record` is green in the Task 2 and Task 3 runs.

## Self-Check: PASSED

- `tests/test_demo1a_profile_boundaries.py` contains
  `def test_an_untracked_outcome_assigning_module_is_surfaced(`.
- C72-BOUND `24632234969ce6b492313ee46f96152d48cacb49` is at HEAD. Its name-status is a single `M`.
