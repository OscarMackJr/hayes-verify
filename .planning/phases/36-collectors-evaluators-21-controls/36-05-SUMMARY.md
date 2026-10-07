---
phase: 36-collectors-evaluators-21-controls
plan: 05
subsystem: testing
tags: [degraded-matrix, chain-legs, disarm-restore, red-ledger, eval-02]
requires:
  - phase: 36-04
    provides: per-control evaluator tests
provides:
  - tests/demo3_degraded_matrix.py (regime parameter, 126 pairs, 17 chain legs, status and tamper builders)
  - tests/test_demo3_degraded_inputs.py (6 test functions, 276 items)
  - tests/test_demo3_chain_load_bearing.py (4 test functions, 20 items)
affects: [36-06, 36-07, 36-09, 36-10, 36-11]
key-files:
  created:
    - tests/demo3_degraded_matrix.py
    - tests/test_demo3_degraded_inputs.py
    - tests/test_demo3_chain_load_bearing.py
  modified:
    - src/hayes_verify/demo3_control_evaluators.py
    - tests/suite_shards.json
    - .planning/phases/36-collectors-evaluators-21-controls/36-RED-OBSERVATIONS.md
key-decisions:
  - "R36-E3 (3a72e7d429): a ruled value equal to NOT_RULED reads None in _kind_criterion"
  - "R36-E4 (3a72e7d429): the RECORDED_REASON leg is driven on control 033 with a test entry"
metrics:
  commits: 4
  completed: 2026-10-07
---

# Phase 36 Plan 05: Degraded-input matrix and chain legs Summary

EVAL-02 under the test-only all-admitted regime: all 126 (control, kind) cases are UNSUPPORTED with
exactly the kind's evidence-quality code, each has its own disarm/restore leg, the 16 asked controls
reach PASS or HUMAN_REVIEW_REQUIRED on clean input, and each of the 17 chain positions of gates 1-3
has one load-bearing leg. The ruled-record regime (the second of D36-11's two runs) is 36-10's: the
helper takes the regime as a parameter (`REGIMES`) and 36-10 passes its own factory.

## Commits

- `823b041a6b` fix(36-05): `M` src/hayes_verify/demo3_control_evaluators.py alone (R36-E3).
- `6ebd91f2f4` test(36-05): `A` tests/demo3_degraded_matrix.py, `A` tests/test_demo3_degraded_inputs.py,
  `M` tests/suite_shards.json.
- `d3402d6d8f` test(36-05): `A` tests/test_demo3_chain_load_bearing.py, `M` tests/suite_shards.json.
- `acabb7568a` docs(36-05): the ledger alone, 101 added, 0 removed.

## Deviations from Plan

**Stops and resume.** (1) The first attempt stopped on a runtime denial: a read-only command I wrote
contained a bare interpreter spelling; nothing had been run or edited. The orchestrator verified the tree
and resumed. (2) The second stopped on a measured divergence (below). Both are in the transcript only.

**R36-E3 (src edit).** Measured: control 042, `PATTERN` = `NOT_RULED`, `_pattern_not_ruled` disarmed in
memory gave FAIL / `ARTIFACT_NOT_OBSERVED` where the plan pre-registers `COMPARISON_NOT_COMPARABLE`
(013 `TAG_PATTERN`: FAIL / `FIELD_VALUE_MISMATCH`, same cause; 010 and 013 `AGGREGATION` already
matched). The developer ruled "Fix the module (Recommended)" (`3a72e7d429`). One statement changed in
`_kind_criterion`:

    -    values = _ruled_values(criterion)
    +    values = {
    +        value_id: (None if isinstance(value, str) and value == NOT_RULED else value)
    +        for value_id, value in _ruled_values(criterion).items()
    +    }

sha256 before `18b23e23bb5e4a7f1287e488fa703431580a4c029a0e8178a4b0919c9b9d3b4f`, after
`3b996a485464ecb9db37a9003f33a61282042a1fcfe1ffb237121dc9450f5a4d`. RED (plan follow-on unchanged):
`test_the_check_is_load_bearing[PATTERN_NOT_DEVELOPER_RULED]` `1 failed in 0.37s`,
`('FAIL', ('ARTIFACT_NOT_OBSERVED',), 'UNSUPPORTED', ('COMPARISON_NOT_COMPARABLE',))`; GREEN `1 passed in
0.15s`. 013 `TAG_PATTERN` before FAIL / `FIELD_VALUE_MISMATCH`, after UNSUPPORTED /
`COMPARISON_NOT_COMPARABLE`. Re-runs: module surface with boundaries `35 passed in 4.13s`, ruff on the
src file clean, full Phase 36 set `450 passed in 266.97s`, line-length gate `8 passed in 4.43s`. The
DEMO-0 regression was not re-run, as ruled.

**R36-E4.** The `RECORDED_REASON` leg is driven on 033 (not 030) with a test entry for its design kind;
follow-on UNSUPPORTED / `COMPARISON_NOT_COMPARABLE`. Committed row:
`("criterion", RECORDED_REASON, "_recorded_reason", _drive_recorded_reason, _follows(*_NOT_COMPARABLE))`.

**Other.**
- `CHAIN_LEGS` and the status and tamper builders landed in the Task 1 helper commit, not Task 2: the
  R36-E3 RED needed the whole helper before the src commit. The Task 2 commit lists the test file and
  the manifest only.
- The malformed-record gate-1 driver uses a record whose citations key is present with a wrongly shaped
  citation, because a disarmed `_applicability_malformed` also disables the guard inside
  `_carried_citations` (a record without the key then raises `KeyError`). That reaches only through the
  disarm, not the real predicate.
- The `_applicability_unstamped` working-tree RED fails at the leg's declared-position check (the position
  is gone from the chain), not at the behavioural step.
- Process slip: one inline one-line interpreter edit of the uncommitted helper (two unused lines);
  everything after used Edit and Write only.
- The `RECORDED_REASON` leg's tuple names the position `RECORDED_REASON`; the emitted code is the control's
  own reason, so the helper maps recorded reasons to that position.

## Matrix tallies (as measured)

126 degraded cases: 21 each of EVIDENCE_MISSING, EVIDENCE_MALFORMED, EVIDENCE_CONFLICTING,
EVIDENCE_INSUFFICIENT, EVIDENCE_UNSUPPORTED, EVIDENCE_TAMPERED, every outcome UNSUPPORTED. Clean legs: 10
PASS, 6 HUMAN_REVIEW_REQUIRED, 5 UNSUPPORTED with the recorded reason. 126 legs: 105 CODE_CHANGED, 21
CLEAN. All eleven non-ACQUIRED Phase 35 statuses were produced through acquisition seams and mapped to
their pre-registered code. Tampered (four variants for each of 009, 022, 030, 052, 062, 075): all
EVIDENCE_TAMPERED.

## Test runs (final summary lines)

- `tests/test_demo3_chain_load_bearing.py`: `20 passed in 0.32s` (17 load-bearing items).
- `tests/test_demo3_degraded_inputs.py` with `tests/test_suite_shard_partition.py`: `287 passed in 5.24s`.
- Phase 36 set (eight files, `tests/test_demo3_w1_reach.py`, shard partition): `450 passed in 266.97s
  (0:04:26)`.
- `tests/test_lint_line_length_regression.py`: `8 passed in 4.43s`.
- `tests/test_demo1a_profile_boundaries.py` with `tests/test_demo3_module_surface.py`: `35 passed in 4.57s`.

AST test-function counts: degraded_inputs 6, chain_load_bearing 4.

## Threat Flags

None. The new files import no `subprocess`, `socket` or `urllib`, write nothing under `evidence/` or
`generated/`, and reach no network. The one src edit narrows what the comparison receives and adds no
surface.

## Known Stubs

None.

## Self-Check: PASSED

Four commits exist; each name-status listed exactly its files; S5 printed `EXIT=0` and the conftest check
`0` after each; the porcelain count was 266 after each commit; `git diff --quiet HEAD -- src` prints
`EXIT=0`; every disarm restore matched its backup's sha256; no test process alive. This file is written
last and left untracked.
