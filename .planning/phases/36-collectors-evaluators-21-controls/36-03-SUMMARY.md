---
phase: 36-collectors-evaluators-21-controls
plan: 03
subsystem: testing
tags: [comparison-kinds, collectors, verify-before-use, synthetic-sweep, red-ledger]
requires:
  - phase: 36-02
    provides: comparison engine, collectors, evaluators
provides:
  - tests/test_demo3_comparison_kinds.py (8 tests)
  - tests/test_demo3_synthetic_criteria_sweep.py (3 tests)
  - tests/test_demo3_control_collectors.py (12 test functions, 32 cases)
affects: [36-04, 36-05, 36-06, 36-07, 36-09, 36-10, 36-11]
key-files:
  created:
    - tests/test_demo3_comparison_kinds.py
    - tests/test_demo3_synthetic_criteria_sweep.py
    - tests/test_demo3_control_collectors.py
  modified:
    - tests/suite_shards.json
    - tests/demo3_synthetic_criteria.py
    - tests/test_demo3_fixture_content.py
    - .planning/phases/36-collectors-evaluators-21-controls/36-RED-OBSERVATIONS.md
key-decisions:
  - "R36-E1 (202d2794c7): the sentinel-prefix test skips exactly the ARTIFACT_PRESENT expected value equal to the engine token"
metrics:
  commits: 4
  completed: 2026-10-07
---

# Phase 36 Plan 03: Comparison-kind, sweep and collector tests Summary

Three test modules prove the pure comparison engine (typed reading, bool is never an int, empty
aggregation never matches, dispatch through module globals, totality), the src sweep for synthetic
values with a planted control, and the collectors (digest verification before use, slot selection,
opaque supplied bytes, schema-field confinement, per-control extraction, totality). No src edit.

## Commits

- `9f042dcba5` test(36-03): `A` comparison_kinds, `A` synthetic_criteria_sweep, `M` suite_shards.json,
  `M` tests/demo3_synthetic_criteria.py (S4 repair), `M` tests/test_demo3_fixture_content.py (R36-E1).
- `9a5c04ffb7` docs(36-03): ledger alone, 92 added, 0 removed.
- `548c99cb6c` test(36-03): `A` test_demo3_control_collectors.py, `M` suite_shards.json.
- `154cce4574` docs(36-03): ledger alone, 38 added, 0 removed.

## The stop, R36-E1 and the two edits to 36-01 files

The first Task 1 run (`3 failed, 22 passed in 3.27s`) exposed the known defect: node ids
`test_each_kind_returns_its_verdict_on_synthetic_criteria[ARTIFACT_PRESENT-MATCH-9]` and
`[ARTIFACT_PRESENT-MISMATCH-10]`, plus `test_the_kinds_are_pure`, all `NOT_COMPARABLE` against the
criterion `{}`. Repairing the rows (S4) made the existing 36-01 test
`test_every_synthetic_string_carries_the_sentinel_prefix` fail on `['present', 'present']`, a forced
change to an existing assertion, so execution stopped (D36-17). The developer ruled R36-E1 at
`202d2794c7`; selected verbatim "Narrow the assertion (Recommended)".

Edit 1, `tests/demo3_synthetic_criteria.py`: the two ARTIFACT_PRESENT MATCH/MISMATCH rows' criterion
`{}` became `{"expected": "present"}` (the design record's own value); the two-line comment above
`KIND_CASES` was rewritten. The third row (non-scalar observation, criterion `{}`, NOT_COMPARABLE) is
unchanged: its NOT_COMPARABLE is the contract's answer for a criterion lacking `expected`.

Edit 2, `tests/test_demo3_fixture_content.py` (R36-E1), removed and added lines:

    +import hayes_verify.demo3_comparison_kinds as kinds
    -        for value in criterion.values():
    +        for key, value in criterion.items():
    +            if kind == "ARTIFACT_PRESENT" and key == "expected" and value == kinds.PRESENT:
    +                continue  # R36-E1: the engine's own fixed token, not a synthetic value

R36-E1 REDs (in the ledger): a different unprefixed value on an ARTIFACT_PRESENT row
(`['present_but_different']`) and the token `present` on a FIELD_EQUALS row (`['present']`) each still
fail that node; the unplugged node reads `1 passed in 0.27s`.

## Test runs (final summary lines)

- Task 1 files: `25 passed in 0.31s`.
- Phase 36 set after R36-E1 (fixture_content, module_surface, comparison_kinds, sweep, shard
  partition): `58 passed in 123.51s (0:02:03)`.
- `tests/test_lint_line_length_regression.py` after Task 1: `8 passed in 2.95s`; after Task 2:
  `8 passed in 2.41s`.
- `tests/test_demo3_control_collectors.py`: `32 passed in 1.73s`.
- Five Phase 36 files plus `tests/test_suite_shard_partition.py`: `90 passed in 84.57s (0:01:24)`.

AST counts: comparison_kinds 8, synthetic_criteria_sweep 3, control_collectors 12.

## REDs (node ids; full text in the ledger)

Task 1: `test_compare_dispatches_through_module_globals`, `test_the_typed_reading_of_a_recorded_expected_string_is_pinned`,
`test_aggregation_over_an_empty_collection_never_matches`, `test_every_kind_is_total_on_hostile_input`,
`test_the_synthetic_sweep_fires_on_a_planted_file`. R36-E1: the narrowed node twice. Task 2:
`test_every_collector_is_resolved_through_module_globals`,
`test_the_injected_content_is_verified_against_the_phase_35_digest` (hashlib stub),
`test_collectors_read_only_phase_35_schema_fields` (planted extra key),
`test_each_collector_extracts_its_read_fact[EMS-CTRL-010]` (changed fact). All were in-memory rebinds
through a scratch plugin; no src file was disarmed, so no backup or restore was needed.

## Deviations from Plan

- The stop and R36-E1 above (a forced change to a 36-01 assertion, ruled by the developer).
- Test-side only: the seam refuses a `bytes` subclass, so the decode-recording subclass is swapped
  into `observed_content` after acquisition; the non-JSON, non-UTF-8 supplied bytes are digest-bound
  through `build_case` with the corpus accessors patched for that call.
- Process slip: one stray empty interactive interpreter invocation (an empty heredoc) was started and
  exited immediately; it touched nothing. A scratch heredoc was not used for any file.

## Threat Flags

None. No file in this plan imports `subprocess`, `socket` or `urllib`, writes under `evidence/` or
`generated/`, or adds a network path; `git diff --quiet f7b10e0f48 HEAD -- src` exits 0.

## Known Stubs

None.

## Self-Check: PASSED

Four commits exist; each commit's name-status listed exactly its files; S5 printed `EXIT=0` and the
conftest check `0` after the last commit; the porcelain count was 266 (N0) after each commit; no test
process alive at the end. This file is written last and left untracked.
