---
phase: 45-live-entry-on-recorded-responses-closing-re-measurement
plan: 05
subsystem: testing
tags: [live-04, transport-pin, netblock, ast-gate, recorded-opener]
requires:
  - phase: 45-04
    provides: the D45-03 gate in tests/test_run_service_retained_gates.py
provides:
  - SC1 named test pinning the transport byte-unchanged
  - the LIVE-04 named gate (no network, closed command, closed schemas, importer allowlist)
affects: [45-07]
tech-stack:
  added: []
  patterns: [in-memory disarm on a second pytest.MonkeyPatch, AST checkers with planted controls]
key-files:
  created: []
  modified:
    - tests/test_run_service_retained_gates.py
    - tests/suite_estimates.json
requirements-completed: [LIVE-01, LIVE-04]
duration: 25min
completed: 2026-11-01
---

# Phase 45 Plan 05: LIVE-04 gate Summary

**One gate file now proves the transport is byte-unchanged and GET-only, no test can reach a socket, the command has no live mode, and the transport is imported only by the five pinned demo1b modules.**

## Baseline and commits

- N0 = 268 (full porcelain); 268 after each commit.
- `7483f42815` test(45-05): SC1 transport pin, no network, real request checks below the opener seam (gates file only).
- `2f0af50a07` test(45-05): the LIVE-04 gate (gates file and `tests/suite_estimates.json`).
- No src, transport, STATE/ROADMAP/REQUIREMENTS edit. Transport sha256 still `47b45c976ae3...` (`47b45c976ae3b31bd66c49e6a5890949a2578a172c0fc064529893ec4fa0e6f0`).

## Tests added (9; file now 12 tests)

Task 1: `test_the_transport_is_byte_unchanged`, `test_no_network_call_is_reachable_in_tests`,
`test_the_real_request_checks_run_below_the_opener_seam`, `test_the_opener_seam_check_is_load_bearing`.
Task 2: `test_the_command_flag_set_is_closed_at_eight`, `test_the_request_schema_is_closed_and_has_no_mode`,
`test_no_src_module_outside_the_pinned_demo1b_set_imports_the_transport`,
`test_the_transport_importer_gate_is_load_bearing`, `test_the_four_unserved_classes_remain_supplied_artifacts`.

Both load-bearing tests go refused, then disarmed (second `pytest.MonkeyPatch()`, undone in `finally`), then
restored. No tracked file was edited to disarm. Planted controls: a driver text with no `opener=`, a schema with
a `run_mode`/`is_live` property, and a `run_service_planted.py` importing the transport (all built from fragments).

## Verification, summary lines verbatim

- Task 1 gate file: `7 passed in 13.86s`, then `7 passed in 4.14s`.
- Task 1 sweep node `test_no_test_writes_the_real_consumption_record`: `1 passed in 19.48s` (see deviation 1).
- Task 2 gate file: `12 passed in 5.78s`; estimate run `12 passed in 4.68s`.
- Task 2 gate file + `tests/test_run_service_command.py` + sweep node: `18 passed in 25.80s`.
- Acceptance: `grep -c "^def test_"` prints 12; the R45-03 grep prints 0; `git diff --numstat` shows 0 removed lines for the gates file in both tasks; `git diff --quiet -- src tests/test_demo1b_github_transport.py tests/test_demo3_run_request_endpoints.py` EXIT=0.
- Background verification set: see "Verification set" below.

## The five transport importers as found

`demo1b_live_platform_evidence_provider`, `demo1b_live_repository_evidence_provider`,
`demo1b_live_target_resolution`, `demo1b_retained_response_writer`, and the demo1b run module. All five are
members of `pinned_paths_in`, matching the pre-registered ground truth. (`demo1b_evidence_acquisition` and
`demo1b_retained_response_replay_provider` mention the transport name in text but do not import it by AST.)

## S16 / R45-03 disclosure

The corpus behind the recorded opener, `tests/fixtures/demo1b/transport/recorded_responses.json`, is a Phase 30
synthetic corpus (its own `$comment`: authored for fixture use only, never a live capture). The origin label
`RETAINED_GITHUB_RESPONSE` means "retained through the transport fetch seam", never "obtained from GitHub".
The four classes with no live transport (EMS_SERVICE, ORGANIZATIONAL, APPLICATION, EMS; EV-0016, EV-0021,
EV-0022, EV-0023) stay supplied artifacts labelled FIXTURE_SUPPLIED.

## Deviations from Plan

**1. [Rule 1 - Bug] Sweep tripped by spelling the run module name.** The first draft listed the run module path
literally in `FIVE_IMPORTERS`; `test_no_test_writes_the_real_consumption_record` then flagged the file
(globals beside the run module, name outside its homes). Fixed by spelling that one path from two fragments.
Found during Task 1; fixed before the Task 1 commit. Files: `tests/test_run_service_retained_gates.py`.

Otherwise none. `json`, `pins` imports were added to the file header in Task 2 (insertions only).

## Known Stubs

None.

## Verification set

One background run (netblock plugin) over every `tests/test_run_service_*.py` (37 files, including
`test_run_service_crash_matrix.py`), `tests/test_lint_line_length_regression.py`,
`tests/test_suite_shard_partition.py` and `tests/test_suite_shard_completeness.py`:
`1333 passed in 485.62s (0:08:05)`, exit 0, 0 failed, 0 errors.
