---
phase: 63-binding-switch-run-service-bound-to-2-0-3-profile-split-not-wired-gate
plan: 03
subsystem: ems-v2 decision reader not-wired gate (tests)
tags: [WGATE-01, D63-05, not-wired-gate, run-service-closure]
requires: [63-02]
provides: [READER_NAMERS_TESTS, not_wired_problems, reader_closure_problems, RUN_SERVICE_MODULE_GLOB]
affects: [63-04 (the binding switch lands behind this gate)]
tech-stack:
  added: []
  patterns: [exact path set checked in both directions, in-memory wrap of crash._hayes_imports to reach the real closure walker]
key-files:
  created: []
  modified: [tests/test_ems_v2_decision_reader_purity.py]
decisions:
  - "Tests half of the not-wired gate is an exact five-path list; the src half (R62-02) is byte-unchanged (95 insertions, 0 deletions)"
metrics:
  completed: 2026-11-23
  tasks: 2
  files: 1
---

# Phase 63 Plan 03: Not-wired gate narrowed to exact paths (WGATE-01, D63-05) Summary

The not-wired gate now names every file allowed to mention the reader. On the tests side, exactly five measured
paths may name `ems_v2_decision_reader`, and the gate fails in both directions: an extra path or a missing one. A
separate assertion shows the reader is outside the static import closure of `run_service_entry`. That closure holds
all eight `run_service_*` modules, so it covers each of their closures. Each check has its own load-bearing leg. The
src half (R62-02, `assert hits == [MOD, "src/hayes_verify/ems_v2_run_records.py"], hits`) is byte-unchanged.

Dispatch: this plan ran under `.planning/v6.5-DISPATCH-RULE.md`. The permitted paths were
`tests/test_ems_v2_decision_reader_purity.py` and this SUMMARY, and those are the only files touched. CHECK63
(`63-DISPATCH-CHECK.py.txt --end HEAD`, run at C63-3) printed `PLANS 14` / `PROBLEMS 0` and exited 0.

## Commits

| Commit | Hash | Files |
|--------|------|-------|
| C63-3 | 6e0797f7ae7ce7a2d624c5e65a8cf9131ab246dc | M tests/test_ems_v2_decision_reader_purity.py (parent = PLAN_BASE 4b1778e4c3) |

## What was added (pure insertion after `test_the_not_wired_walk_is_load_bearing`)

- `READER_NAMERS_TESTS`: the five measured paths, sorted: `tests/test_ems_v2_decision_reader.py`,
  `tests/test_ems_v2_decision_reader_purity.py`, `tests/test_ems_v2_decision_view.py`,
  `tests/test_ems_v2_run_records.py`, `tests/test_ems_v2_run_records_purity.py`. Also
  `RUN_SERVICE_MODULE_GLOB = "run_service_*.py"`.
- `not_wired_problems(hits, admitted)` returns `extra: <path>` and `missing: <path>`, so the set is checked exactly in
  both directions.
- `test_no_other_test_module_names_the_decision_reader` asserts no problems, `hits == list(READER_NAMERS_TESTS)` and
  `scanned >= 340`.
- `test_the_test_side_not_wired_walk_is_load_bearing` (tmp_path only) has three readings:
  - armed: `["extra: tests/test_planted.py"]` with scanned 6 (the `__pycache__` decoy is not counted);
  - restored: `[]` with scanned 5;
  - one admitted file rewritten without the token: `["missing: tests/test_ems_v2_decision_view.py"]`.
- `reader_closure_problems(closure_names)` and a small helper, `_run_service_module_names()`, which globs the eight
  modules.
- `test_the_reader_is_outside_every_run_service_import_closure` checks:
  - exactly 8 `run_service_*` modules exist, and all are in `crash._run_service_import_closure()`;
  - `reader_closure_problems == []`;
  - `tuple(sorted(closure)) == crash.RUN_SERVICE_IMPORT_CLOSURE`.
- `test_the_closure_check_is_load_bearing`:
  - the planted `_hayes_imports` list contains `MOD_NAME`;
  - inside `with pytest.MonkeyPatch.context() as patch:`, `crash._hayes_imports` is wrapped. It adds `MOD_NAME` for any
    `hayes_verify` tree whose original result holds `hayes_verify.run_service_request`. The real walker's closure then
    contains the reader, and `reader_closure_problems` returns exactly one problem;
  - after the block, the closure has no reader and the problems are `[]`. No file is written.

Every pre-registered figure matched: src hits = the reader + `ems_v2_run_records.py` (96 src files scanned); tests hits =
the five paths; `tests/` scanned 354; eight `run_service_*` modules on disk; the file collects 12 tests before and 16 after.

## Test results (pytest summary lines, exit files)

- `tests/test_ems_v2_decision_reader_purity.py`: `16 passed in 1.04s`, PYTEST_EXIT=0. The four new tests and the two
  existing not-wired tests PASSED. `ruff check` printed `All checks passed!`, numstat showed `95 0`, and the Task 1
  one-liner printed `TASK1_OK`.
- Closure set (`test_run_service_entry_gates.py`, `test_run_service_retained_closure.py`, `test_run_service_pins.py`,
  and crash-matrix `test_the_run_service_import_closure_holds_only_tracked_src` and
  `test_the_tracked_run_service_files_are_pinned`): `35 passed in 12.00s`, exit 0.
- Sweep `tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record`: `1 passed in 24.29s`, exit 0.
- `tests/test_lint_line_length_regression.py`: `8 passed in 2.71s`, exit 0.
- SC4: `git diff --quiet f46c390cc9ff84dcc0f3632525f55a8a33dd0f8c HEAD -- tests/test_run_service_crash_matrix.py
  tests/test_run_service_entry_gates.py tests/test_run_service_retained_closure.py` exited 0.

## RED proof (in memory, scratch runner `p63/63-03-red.py`; no on-disk disarm)

Each test was called directly. Every mutation was applied under `pytest.MonkeyPatch.context()`. Every failure counted
below is an AssertionError; there were no ImportError, NameError or collection errors.

| Mutation (in memory) | Problems measured | Test outcome |
|---|---|---|
| none (baseline) | `[]` / `[]` | both real-tree tests GREEN |
| `READER_NAMERS_TESTS` cut to four (view path dropped) | `['extra: tests/test_ems_v2_decision_view.py']` | `test_no_other_test_module_names_the_decision_reader` RED |
| `files_naming_the_reader` drops the view hit | `['missing: tests/test_ems_v2_decision_view.py']` | same test RED |
| `crash._run_service_import_closure` returns the real closure plus `MOD_NAME` | `['reader in closure: hayes_verify.ems_v2_decision_reader']` | `test_the_reader_is_outside_every_run_service_import_closure` RED |
| restored | `[]` / `[]` | both GREEN again |

## Invariants

- The R62-02 line is present byte-for-byte (`grep -qxF`), and no existing line was changed or removed.
- `tests/test_run_service_crash_matrix.py`, `tests/test_run_service_entry_gates.py` and
  `tests/test_run_service_retained_closure.py` are byte-unchanged since BASE, so the closure lists are untouched.
- Worktree snapshots taken before Task 1: full `-uall` porcelain 292 lines, porcelain count 268, and `git diff` sha256
  `d84eeab9...8e62`. They are compared after this SUMMARY's commit.

## Deviations from Plan

**1. RED-proof label: a four-path list gives `extra:`, not `missing:`**

- **Found during:** Task 1, in the RED proof.
- **Issue:** The plan's acceptance text says "four-path list -> `missing:`". Removing an admitted path while the real
  file still names the reader makes that file an unadmitted hit, which `not_wired_problems` reports as `extra:`. The
  measured result is `['extra: tests/test_ems_v2_decision_view.py']`, and the test is RED as required.
- **What was done:** No committed code or figure was changed. I added a mirror mutation that drops the hit, which
  measures `missing:`. Both directions are now proven RED in memory, and the committed tmp_path leg asserts both
  `extra:` and `missing:` readings. This is reported for the orchestrator to judge.

Otherwise, the plan was executed as written. One small addition is the helper `_run_service_module_names()`, which sits
inside the inserted block.

## Self-Check: PASSED

- tests/test_ems_v2_decision_reader_purity.py FOUND; commit 6e0797f7ae FOUND (name-status is exactly the one file,
  and its parent is PLAN_BASE).
