---
phase: 35-acquisition-for-the-four-classes
plan: 11
subsystem: testing
tags: [fixture-sweep, D35-08, SC2, CR35R3-W3, R35-G6, gap-closure]
requires: ["35-10"]
provides: ["list-valued EMS issuer and class declarations read by the sweep", "phase gate after round-3 closure"]
key-files:
  modified:
    - tests/test_demo2_fixture_sweep.py
    - .planning/phases/35-acquisition-for-the-four-classes/35-RED-OBSERVATIONS.md
metrics:
  completed: 2026-10-06
---

# Phase 35 Plan 11: List-valued sweep closure and phase gate Summary

The D35-08 fixture sweep now reads a list-valued EMS issuer (JSON any member, JSONL, YAML flow and
block later member) and a list-valued EMS-class declaration (JSON, YAML flow and block), with 15 new
planted controls; the phase gate after round-3 closure reads the pre-registered figures.

## Commits

- `c83139508b` test(35-11): sweep reads list-valued issuer and class declarations (CR35R3-W3)
- `fc0dc89701` test(35-11): phase gate after round-3 gap closure

## Task 1

- Added `_names_the_value` (list read member by member); replaced exactly the three authorised
  lines (`_VALUE_LEAD`, `_declares_ems_class` comparison, `_walk_json` issuer comparison).
- Test-first RED: `[json-list]` and `[yaml-flow]` of both new parametrized tests failed with
  `[] == [<expected message>]`; `[yaml-block]` of the class test passed (pre-registered). `4 failed, 1 passed`.
- GREEN: sweep file `64 passed`; nine files `505 passed`.
- Disarms R11-W3a (lead), R11-W3b (`_walk_json`), R11-W3c (`_declares_ems_class`): each failed at its
  registered node; `test_no_fixture_carries_an_ems_issued_record` passed during each; sha256 equal
  after restore (`4ebe5816912877aa83a0197cf1861dbb90f2e7eb3df3f1914c950a1d9ae8baf8`).
- Removed-line audit: exactly the three B10 lines; `--numstat` 114/3. Ruff check clean, 0 lines over 100 columns.

## Task 2 (phase gate, verbatim summary lines)

- (a) `505 passed in 10.08s`
- (b) `100 passed in 439.67s (0:07:19)`
- (c) `1 failed, 249 passed in 445.50s (0:07:25)`, id `tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build`
- (d) `2 failed, 1117 passed in 4189.28s (1:09:49)`, ids exactly S13's two (`test_demo0_terminal_determinism.py`).
- S5 `EXIT=0`; schema/builder `EXIT=0`; schema sha256 `fbd90ebe...babc`; demo2 module count 2;
  plan-pair audit: output 0, evidence 0, seam 0 removed, sweep 3 removed; seam hunk in 1-39; evidence hunks within 1-99 / 330-364.

## Deviations from Plan

None. Notes: the Task 1 text of "S5" in the first commit check was initially run with a wrong path
list (the schema/builder pair, which differs from c5d7a56df4 by design); the real S5 list was then
run and printed `EXIT=0`. `ruff format --check` flags a pre-existing wrap in the sweep file (not touched).
Run (b) took 439 s in a foreground call, under the 600 s watchdog.

## Denials and stops

None.

## Threat Flags

None. T-35-134..T-35-142 are enforced by the named tests and gates recorded above; T-35-143/144 accepted per plan.

## Self-Check: PASSED

Both commits exist in `git log`; sweep file sha256 equals its backup; porcelain 265 = N0.
