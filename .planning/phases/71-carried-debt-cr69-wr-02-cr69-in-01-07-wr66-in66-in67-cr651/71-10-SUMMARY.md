---
phase: 71-carried-debt-cr69-wr-02-cr69-in-01-07-wr66-in66-in67-cr651
plan: 10
subsystem: profile-boundaries test file (gap closure for 71-09 gate selection 6)
tags: [RDEBT-03, R71-E3, gap-closure]
requires: [71-09]
provides: [boundaries legs with parameterised scanners; no sys.modules handle; gate selection 6 green]
affects: [71-09 phase-end gate]
key-files:
  modified: [tests/test_demo1a_profile_boundaries.py]
decisions: []
status: complete
metrics:
  completed: 2026-12-04
  tasks: "2 of 2"
  files: 1
---

# Phase 71 Plan 10: Boundaries legs pass stub scanners (R71-E3) Summary

The boundaries file no longer binds `sys.modules`. Its three in-memory legs now pass a stub scanner as an argument
instead of patching the module. The consumption sweep's rule (l) no longer fires, and 71-09's gate selection 6 is
green.

## Commit

| Id | Hash | Message | Name-status |
|----|------|---------|-------------|
| C71-GAP | 99ef492d3d | test(71-10): the boundaries legs pass stub scanners; no sys.modules handle (R71-E3) | `M tests/test_demo1a_profile_boundaries.py` |

The porcelain count was 266 (PORC0) after the commit. It is 267 while this SUMMARY exists uncommitted.

## Pre-start checks

- The plan's sha256 was `d7c5896b...4515`, which matches. HEAD was 4efd6411df, which equals PLAN_BASE. The porcelain
  count was 266.
- Every pre-registered fact held: `import sys` :47; the comment at :61; `THIS_MODULE = sys.modules[__name__]` at :62;
  `THIS_MODULE` used at :1116, :1124, :1203 and :1296 only; `_routing_population` :549;
  `_assert_population_ignores` :1099; `_assert_reader_outcome_pin` :1167; `reader_import_problems` :1211;
  `_assert_no_reader_import` :1261. The `ems_v2_decision_reader` grep printed 3, and collect-only printed 28.
- `SCRATCH/71-10-test.before.bytes` saved the PLAN_BASE bytes (sha256 `4a010f7d...a6b5`, equal to the blob at
  4efd6411df). It was not needed, because no hand-revert happened.

## RED (before the fix)

`SCRATCH/71-10-red.txt`, node `tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record`:

```
E       AssertionError: {'test_demo1a_profile_boundaries.py': ['(l) line 62: sys.modules beside the run module']}
1 failed in 34.70s
```

It was an AssertionError, and the single problem was the one pre-registered.

## The change

- Removed `import sys`, the :61 comment and the `THIS_MODULE = sys.modules[__name__]` line.
- `_routing_population(outside_glob=_outside_glob_module_names, tracked_names=_tracked_module_names)`.
- `_assert_population_ignores(name, outside_glob=..., tracked_names=...)` passes both populations on to
  `_routing_population`.
- `_assert_reader_outcome_pin(source, literals_of=decision_reader_outcome_literals,
  collections_of=decision_reader_collection_names)`.
- `_assert_no_reader_import(source, problems_of=reader_import_problems)`.
- Each default is the real function, so every real test calls the helpers unchanged.
- In the three legs, `patch.setattr(THIS_MODULE, ...)` became a stub argument. The legs needed no
  `pytest.MonkeyPatch.context()` any more, so those contexts were dropped.
  - The routing leg uses local `planted()` and `disarmed()` functions.
  - The outcome-pin leg passes `lambda _s: ["NOT_APPLICABLE"]`.
  - The import leg passes `lambda _s: []`.
- The file has no new `sys`, `globals`, `locals`, `vars`, `importlib`, `__import__`, `exec`, `eval` or `compile`
  construct. It adds no string naming the run module and no contiguous `ems_v2_decision_reader` token. It never uses
  `as monkeypatch`.
- Test names, docstring purposes and the three RED print lines are unchanged. The diff is 48 insertions and 48
  deletions. The file is still LF-only (0 CR).

## Results (summary lines)

| Run | File | Summary line |
|-----|------|--------------|
| Boundaries file (`-s`) | `SCRATCH/71-10-t1.txt` | `28 passed in 3.61s` |
| Purity file | `SCRATCH/71-10-purity.txt` | `16 passed in 1.07s` |
| Gate selection 6 (lint line-length regression, credential sweep, consumption record) | `SCRATCH/71-10-g6.txt` | `62 passed in 46.07s` |
| `ruff check tests/test_demo1a_profile_boundaries.py` | (inline) | `All checks passed!` |
| Dispatch check | (inline) | `PROBLEMS 0` |
| Dispatch check `--self-test` | (inline) | `SELF-TEST 70/70` |

- Gate selection 6 includes `tests/test_lint_line_length_regression.py` and ran on the final committed bytes.
- The `^import sys|sys\.modules|THIS_MODULE` grep prints `0`.
- The `ems_v2_decision_reader` grep prints `3`.
- Collect-only for the boundaries file was 28 before (`SCRATCH/71-10-collect-before.txt`) and 28 after
  (`SCRATCH/71-10-collect-after.txt`). No shard count changes, so 71-09's recorded counts stand.

RED lines in `SCRATCH/71-10-t1.txt`, one each:

```
..............RED routing_population AssertionError
..RED reader_outcome_pin AssertionError
..RED reader_import AssertionError
```

## Agent picks

- Agent pick (not a ruling): the parameter names `outside_glob`, `tracked_names`, `literals_of`, `collections_of`
  and `problems_of`, each a positional-or-keyword parameter whose default is the real function.
- Agent pick (not a ruling): `_routing_population` takes the two populations as parameters, and
  `_assert_population_ignores` passes them through.
- Agent pick (not a ruling): the routing leg's stubs are nested `def`s (`planted`, `disarmed`) rather than lambdas.
- This gap plan was written by the orchestrator under R71-E3, not by the planner.

## Deviations from Plan

**1. The plan's RED grep form reads 0, not 3 (measurement only, no code change).**
- The verify one-liner `grep -c "^RED " SCRATCH/71-10-t1.txt` prints `0`. Under `-q -s`, pytest's progress dots
  share the line with each print, so the lines begin with `.` and not `RED`.
- 71-07's own outputs (`SCRATCH/71-07-t3.txt`) have the identical shape.
- `grep -c "RED .* AssertionError"` prints `3`, and the three lines are quoted above.
- This was not treated as a STOP. The acceptance it measures (three RED prints, once each) holds. Only the
  anchored pattern does not fit pytest's `-q` output.

No other deviation. No STOP condition occurred. Only the sweep node changed outcome (red to green). The boundaries
node count stayed 28. No other file was edited, and the sweep and purity files were only run.

## Threat model

- T-71-50: the sweep node is green in gate selection 6, and the `sys`/`THIS_MODULE` grep prints 0.
- T-71-51: each of the three legs printed its RED line (see Deviation 1 for the grep form).
- T-71-07: `PROBLEMS 0`, and C71-GAP's name-status is exactly one `M`.

## Self-Check: PASSED

- 99ef492d3d exists on `planning/aa4-d8-milestone`. `git show --name-status --format= 99ef492d3d` shows exactly
  `M	tests/test_demo1a_profile_boundaries.py`.
- The SCRATCH files `71-10-red.txt`, `71-10-t1.txt`, `71-10-purity.txt`, `71-10-g6.txt`,
  `71-10-collect-before.txt`, `71-10-collect-after.txt` and `71-10-test.before.bytes` exist.
