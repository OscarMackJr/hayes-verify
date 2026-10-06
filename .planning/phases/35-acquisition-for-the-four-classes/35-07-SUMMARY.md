---
phase: 35-acquisition-for-the-four-classes
plan: 07
subsystem: testing
tags: [gap-closure, control-character-guard, ast-scan, fixture-sweep, phase-gate]
requires: [35-06]
provides: [closed contract rejects control characters and trailing newlines, no-repair stubs, supplied-metadata acceptance implies schema acceptance, artifact-byte AST scan, tightened fixture sweep, phase gate after closure]
key-files:
  created: []
  modified: [tests/demo2_schema_builder.py, docs/demo3/ACQUISITION_OUTPUT.schema.json, tests/test_demo2_acquisition_schema.py, tests/test_demo2_acquisition_output.py, tests/test_demo2_supplied_artifact_seam.py, tests/test_demo2_fixture_sweep.py, src/hayes_verify/demo2_supplied_artifact_seam.py, .planning/phases/35-acquisition-for-the-four-classes/35-RED-OBSERVATIONS.md]
requirements: [ACQ-04, ACQ-05]
metrics:
  completed: 2026-10-05
---

# Phase 35 Plan 07: Gap closure CR35-09..12 and the phase gate Summary

The closed D35-14 output contract now rejects control characters and a trailing newline in all 40
structural and code string nodes through the frozen `no_control_characters` guard, the masking
autouse fixture is gone, acceptance-implies-schema is proven over 14 supplied-metadata mutations
for all four supplied classes, the D35-05 and D35-08 scans fire on every evasion the review names,
and the phase gate reads the pre-registered figures.

## Commits

- 13de3398d9 fix(35-07): control-character guard, no-repair stubs, metadata implies schema (CR35-01,09,12)
- 15298fd275 test(35-07): artifact-byte AST scan, tightened fixture sweep (CR35-10,11)
- 36e4be7b37 test(35-07): phase gate after gap closure

## Schema measurements (pre-registered, all equal)

sha256 `fbd90ebeee8136c457bd3c3ee6a9dc47d2ac60a0037af530a347301a5714babc` (before `b72dce1d...c42083`),
76521 bytes, LF only, `grep -c` of the guard reference `43`, `"additionalProperties": false` `37`.
`schema_guard_diff.py` against `fa57181963:docs/demo3/ACQUISITION_OUTPUT.schema.json` printed
`ONLY_GUARDS_ADDED 40`.

## Results (pytest final summary lines)

| Step | Line |
|------|------|
| Task 1 schema + output files | `48 passed in 3.23s` |
| Task 1 nine demo2 files | `358 passed in 8.65s` |
| Task 2 seam + sweep files | `134 passed in 1.75s` (re-run `134 passed in 1.06s`) |
| Task 2 nine demo2 files | `385 passed in 9.25s` |
| line-length gate after commits 1 and 2 | `8 passed in 1.83s`, `8 passed in 2.23s` |
| Gate (a) nine demo2 files | `385 passed in 7.90s` |
| Gate (b) `tests/test_demo3_*.py` | `100 passed in 420.58s (0:07:00)` |
| Gate (c) governance subset | `1 failed, 249 passed in 355.62s (0:05:55)`, failed id `tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build` (pre-registered) |
| Gate (d) `tests/test_demo0_*.py` | `2 failed, 1117 passed in 3857.98s (1:04:17)` (1119 tests) |

Gate (d) failed ids, by id: `tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist`
and `...::test_a_non_volatile_or_sibling_difference_between_builds_is_detected`, both
`subprocess.TimeoutExpired`. They are exactly S13's two ids, so the failed ids are a subset of S13.
35-05 measured `1119 passed`; the two 180 s timeouts fired in this run. Recorded as measured, not
explained away.

## REDs (35-RED-OBSERVATIONS.md, `## 35-07 Task 1..3`)

Two test-first REDs against the committed contract (the `supplied_by` control-character case and
the guard-node sweep), then R-H (builder), R-I (`_slot_is_the_design_slot`), R-J
(`_value_is_structural`), R-A (a `%PDF` subscript plant; the old six-name test passes on the same
plant, which is CR35-10's gap recorded as evidence) and R-B..R-F (one sweep helper change each).
Every disarm ran with a unique mtime and `-B` (the 35-06 staleness lesson), failed on its own
assertion, and restored with sha256 before equal to after. After R-I and R-J the orchestrator
sha256 equalled the backup and `git diff --quiet -- src` printed `EXIT=0`.

## Removed-line audit

`git diff fa57181963 HEAD --numstat`: output test `219 15` (exactly the authorised fixture), schema
test `30 0`, chain `244 0`, evidence `421 1` (35-06's one authorised line), sweep `115 6` (four
hunks headed `_walk_json`, `_is_ems_class_fixture`, `fixture_sweep_problems`), seam tests `230 0`,
builder `46 30`. The ledger commits show `59 0`, `46 0` and `36 0`. The seam module differs from
35-06's end state only in the D35-05 docstring paragraph. S5 printed `EXIT=0` after every commit;
porcelain stayed 265 (= N0).

## Deviations

- Builder removed-line count is 30, not zero: wrapping the multi-line disclosure and unreadable
  nodes in `_guarded(...)` re-indents their lines. The plan's zero-removal figures concern test
  files; the builder is a Phase 35 file, and `schema_guard_diff.py` proves the emitted contract
  differs from the base by exactly the 40 guards.
- Gate (d) read `2 failed, 1117 passed` rather than 35-05's `1119 passed`; both failed ids are S13's
  and the plan's acceptance is "a subset of S13's two". No other id failed.
- Seam docstring edit is in the Task 2 commit, so that commit lists four files (the plan's own file
  list for Task 2 includes the seam module).

## Process notes

- The one inline `./.venv/Scripts/python.exe -` heredoc was used for the builder wrapping edit (a
  text transform, not a scratch file left behind); every scratch script (`write_acquisition_schema.py`,
  `schema_guard_diff.py`, `disarm.py`) and every disarm snippet was created with the Write tool.
- No guard or runtime denials, no stops, no pre-registered figure differed.

## Threat Flags

None. No new network, auth or file surface; no `src` module changed except one docstring paragraph.

## Known Stubs

None.

## Self-Check: PASSED

Commits 13de3398d9, 15298fd275 and 36e4be7b37 exist; all named files exist; ledger additions only.
