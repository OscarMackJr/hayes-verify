---
phase: 44-idempotency-single-use-resume-crash-matrix
plan: 19
subsystem: run-service tests
tags: [gap-closure, SC5, IDEM-06, IDEM-03, R44-68, R44-69, R44-70, R44-72, R44-73, R44-74, R44-56, test-only]
requires: ["44-18"]
provides:
  - "tests/test_run_service_crash_matrix.py::test_no_tracked_src_module_has_unlisted_dynamic_name_access"
  - "tests/test_run_service_crash_matrix.py::test_the_tracked_src_listing_runs_only_git_ls_files"
  - "tests/test_run_service_crash_matrix.py::test_the_entry_module_reaches_the_builtins_only_at_the_allowlisted_sites"
  - "tests/test_run_service_crash_matrix.py::test_no_tracked_src_module_reaches_the_builtins_unlisted"
  - "tests/test_run_service_crash_matrix.py::test_every_first_refusal_call_names_a_pinned_check_table"
  - "tests/test_run_service_crash_matrix.py::test_no_other_tracked_src_module_reaches_the_entry_first_refusal"
  - "tests/test_run_service_crash_matrix.py::test_each_checked_driver_is_its_original_plus_the_window (4)"
  - "tests/test_run_service_crash_matrix.py::test_the_window_copy_check_fires_on_a_moved_window_and_a_changed_constant"
  - "tests/test_run_service_crash_matrix.py::test_the_path_class_pins_follow_the_platform"
  - "tests/test_run_service_crash_matrix.py::test_the_code_class_and_read_path_snapshots_cover_the_chain"
  - "tests/test_run_service_crash_matrix.py::test_verify_matrix_rows_with_code_classes_and_read_path_checked (4)"
  - "tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_code_classes_and_read_path_checked (18)"
  - "tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked (20)"
  - "tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked (22)"
  - "tests/test_run_service_crash_matrix.py::test_the_next_publishes_are_pinned_for_rows_1_to_40"
  - "tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned (24)"
  - "tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_publishes_pinned (16)"
  - "tests/test_run_service_crash_matrix.py::test_the_next_publishes_pin_fires_on_a_residue_keyed_phantom (8)"
affects:
  - tests/test_run_service_crash_matrix.py
  - tests/suite_estimates.json
key-files:
  modified:
    - tests/test_run_service_crash_matrix.py
    - tests/suite_estimates.json
decisions: []
metrics:
  tasks: 5
  completed: 2026-10-29
---

# Phase 44 Plan 19: LR44-01..07, rows 1-40's next-invocation publishes, and the R44-72/R44-74 edits (summary)

R44-68 (LR44-01, LR44-02, LR44-03), R44-69 (LR44-04, LR44-05 part 1, LR44-06, LR44-07), R44-70
(rows 1-40), R44-72 (44-18's src sweep), R44-73 (the post-undo chain line) and R44-74 (44-18's
path-class line) are carried out test-only. Commits A, B and C are additive; commit D is the one
non-additive commit R44-72 and R44-74 permit. Nothing in this plan is a ruling, and nothing is
accepted by it. No src file was edited.

**SC5 not met for rows 84-85 under R44-56**, and a new ruling is needed before re-verification.
Rows 84-85 stay pinned through `SC5_UNRULED_EXCEPTION_ROWS`; this plan does not touch that
constant, its test or row 86 (R44-13). T-44-53c, T-44-55c, T-44-59c and T-44-66 remain unruled.
Nothing is accepted.

## What each finding's fix is

- **LR44-01 fixed by the new tracked-only sweep plus the R44-72 edit.**
  `test_no_tracked_src_module_has_unlisted_dynamic_name_access` scans only the files
  `git ls-files -z -- src` lists (82; 81 without the entry module) against
  `TRACKED_SRC_DYNAMIC_NAME_ACCESS` (27 sites, copied literally from `SRC_DYNAMIC_NAME_ACCESS`
  without its one untracked-file tuple; its message says
  "update TRACKED_SRC_DYNAMIC_NAME_ACCESS deliberately").
  `test_the_tracked_src_listing_runs_only_git_ls_files` pins that `subprocess` is
  imported and used only in `_tracked_src_python_files`, and that function's six body statements
  literally (`TRACKED_SRC_LISTING_BODY`, including the `GIT_*`-dropping `env` statement). Under
  R44-72, 44-18's `test_no_other_src_module_has_unlisted_dynamic_name_access` now iterates the same
  listing (`for path in _tracked_src_python_files():`) and `SRC_DYNAMIC_NAME_ACCESS` no longer
  pins the untracked `evaluator_registry.py` site (28 to 27 tuples). Both pass on what a clean
  checkout holds (`CLEAN CHECKOUT EQUIVALENT: PASS 12/12`; `git ls-files` equals `git ls-tree` for
  `src`, 82 = 82). Commit D's edit check read `EDIT CHECK: PASS removed 8 added 2 hunks 3`. The
  two edited tests' docstrings were not edited (R44-72 and R44-74 permit only the named lines) and
  now read wider than the code: 44-18's sweep docstring still says "every other `*.py` under
  `src`", and the chain test's docstring still says "`Path()` instantiates the pinned
  `WindowsPath`".
- **44-17's test_no_other_src_module_refers_to_the_seal still reads untracked files** (it walks
  `src` with `rglob`: 92 files read, 11 untracked, measured by the clean-checkout script). It pins
  no untracked site, but a Wave 2D edit that referred to `_seal` would fail it; it is outside
  R44-72's permitted edit and was not changed. Both src sweeps of 44-18 and the new tracked sweep
  still glob the entry module's `run_service_*.py` siblings on disk for their sibling check
  (`entry_path.parent.glob(...)`); an untracked `run_service_*.py` on disk would make that check
  fail, which this plan does not change.
- **LR44-02** is fixed by `_builtins_reach` and its entry and tracked sweeps
  (`test_the_entry_module_reaches_the_builtins_only_at_the_allowlisted_sites`,
  `test_no_tracked_src_module_reaches_the_builtins_unlisted`); both allowlists
  (`ENTRY_BUILTINS_REACH`, `TRACKED_SRC_BUILTINS_REACH`) are empty tuples. `_dynamic_name_access`
  is not edited. **T-44-88 correction of record:** 44-18's "`builtins.*`" claim was too broad; the
  rules now cover the builtins reached by name, attribute, `sys.modules`, a `"builtins"` or
  `"__builtins__"` string, or `from builtins import`, and the rule
  does not cover builtins reached through pickle or string.Formatter, or any other callable or
  native code (L6, L7: the disclosed residue). `compile` is in the string set but not the attribute set (it would flag
  `re.compile`).
- **LR44-03** is fixed by `test_every_first_refusal_call_names_a_pinned_check_table` (the seven
  calls by full text, no other load or string of `_first_refusal` in entry, its source, and the
  four check tables each stored once as a literal whose predicate names are pinned in source and
  live and never `_seal`) and, for other modules (W2),
  `test_no_other_tracked_src_module_reaches_the_entry_first_refusal` (only
  `run_service_store.py`'s own constant-keyed string; only `run_service_request.py` and
  `run_service_store.py` name `_first_refusal`, each defining its own).
- **LR44-04** is fixed by the code-object, read-path and class pins (`FUNCTION_CODE_AT_IMPORT`,
  `STDLIB_READ_PATH_AT_IMPORT`, `PATH_CLASS_AT_IMPORT`, `REACHED_CLASSES` (29)), checked in the new
  hook `_unfault_check_code_classes_and_read_path_then_restore` for rows 63-104 (read path and
  code first, then 44-18's hook, then the classes against the pre-fault snapshot) and after
  `monkeypatch.undo()` for rows 1-104, where R44-73's `_bound_chain_problems() == []` line also
  runs; R44-73 ruled that no before-next chain check is needed for rows 1-62, and none was added.
  **Residual:** a rebinding through the test's own `monkeypatch` is undone before the post-undo
  lines; stdlib internals below `open`/`stat`, C code and the interpreter are not pinned; class
  content is compared for the 21 `hayes_verify` classes only (over all 29 it differs from itself
  at once: `Draft202012Validator.__attrs_attrs__`). The label-set and coverage assertions of
  `test_the_code_class_and_read_path_snapshots_cover_the_chain` are tautological by construction,
  apart from the win32-only literal nine-label set (plan-checker I2).
- **LR44-05 part 1 and R44-70** are carried out: rows 22, 34 and 40 assert `published == []` on
  their own line again, `ROWS_NEXT_PUBLISHES`/`RECOVERY_NEXT_PUBLISHES` pin rows 1-40 by hand
  (written from the plan's lists; cross-checked equal to the planning measurement
  `44-19-published.json`, 40 rows), and the committed control
  `test_the_next_publishes_pin_fires_on_a_residue_keyed_phantom` shows the pin sees the
  residue-keyed phantom on rows 1, 2, 10, 21, 25, 26, 35 and 36 while the row check stays blind,
  as R44-47 did for VERIFY. The tables' AST shape is checked (W3).
- **LR44-06** is fixed by the committed window check
  `test_each_checked_driver_is_its_original_plus_the_window` (4) and its negative control
  `test_the_window_copy_check_fires_on_a_moved_window_and_a_changed_constant`.
- **LR44-07** is fixed by `PATH_CLASS`, `_platform_path_class()` and
  `test_the_path_class_pins_follow_the_platform`, and under R44-74 44-18's line now reads `assert
  type(Path()) is _platform_path_class()`.

The full suite was not run by this plan (R44-71 orders it after this plan's review round).
Neither the review round, 44-SECURITY.md (R44-55) nor the re-verification has been done by this
plan. No `state.*`, `roadmap.*`, `requirements.*` or `phase.*` helper was called; STATE.md,
ROADMAP.md and REQUIREMENTS.md were not touched.

## Commits

N0 = 268 (porcelain count, untracked included) before each task, after each commit, after the
gates and before the SUMMARY commit. `P` = `9e544c0db867a7b53e07bf73f80cc1fe6a552c07`, parent
`1a3a3f6d941b8b73f87fe5c756f3d6c5c8ed4100`.

| Commit | sha | numstat |
|--------|-----|---------|
| A (Task 1) | `eba96ec10571fecb28998a101753282bd1f70808` | `2 2 tests/suite_estimates.json`; `629 0 tests/test_run_service_crash_matrix.py` |
| B (Task 2) | `fca00948ae621467bdf499475fdf7af6997708b8` | `2 2 tests/suite_estimates.json`; `336 0 tests/test_run_service_crash_matrix.py` |
| C (Task 3) | `576895ea3d9d41b73996d4ab19bf6340cd28bc93` | `2 2 tests/suite_estimates.json`; `285 0 tests/test_run_service_crash_matrix.py` |
| D (Task 4) | `5b8129b8220a392261faf56d091f38294ecff1a3` | `2 8 tests/test_run_service_crash_matrix.py` (3 hunks) |
| SUMMARY | this commit | `A .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-19-SUMMARY.md` |

Commits A, B and C: removed lines `0`, one hunk each, and the previous bytes are a raw-byte prefix
(HEAD~1 and, after C, HEAD~3 = `P` with sha256
`3e5e2afbccd2a1142782d761bf622832457ee47f10adb11560fa0eed1e4153c5`). Banned text after each of A,
B and C: `evaluator_registry` 1, `EvaluatorRegistry` 1, the other four 0, and 0 in each commit's
added lines; after D all six are 0. `grep -c "with .* as monkeypatch"` is 0 throughout.
`git diff P HEAD -- tests/test_run_service_crash_matrix.py | grep "^-[^-]"` lists exactly the
eight Task 4 lines (count 8).

## Summary lines, verbatim

- crash matrix after Task 1 (`44-19-cm-1.txt`): `427 passed in 187.20s (0:03:07)`
- crash matrix after Task 2 (`44-19-cm-2.txt`): `493 passed in 212.97s (0:03:32)`
- crash matrix after Task 3 (`44-19-cm-3.txt`): `542 passed in 217.24s (0:03:37)`
- crash matrix after Task 4 (`44-19-cm-4.txt`): `542 passed in 220.99s (0:03:40)`
- gate (a) (`44-19-gate-a.txt`): `1188 passed in 558.44s (0:09:18)`
- `tests/test_demo1b_consumption_record.py` (`44-19-cr.txt`): `25 passed in 41.91s`
- purity node (`44-19-purity.txt`): `1 passed in 0.12s`
- offline node, Task 1 (`44-19-offline-1.txt`): `1 passed in 0.45s`
- offline node, Task 5 (`44-19-offline-5.txt`): `1 passed in 0.46s`
- S9 sweep node, Task 1 (`44-19-s9-1.txt`): `1 passed in 26.78s`
- S9 sweep node, Task 2 (`44-19-s9-2.txt`): `1 passed in 19.33s`
- S9 sweep node, Task 3 (`44-19-s9-3.txt`): `1 passed in 19.83s`
- S9 sweep node, Task 4 (`44-19-s9-4.txt`): `1 passed in 25.24s`
- line-length regression before commit A: `8 passed in 2.33s`
- line-length regression after commit A: `8 passed in 2.31s`
- line-length regression before commit B: `8 passed in 2.57s`
- line-length regression after commit B: `8 passed in 2.43s`
- line-length regression before commit C: `8 passed in 2.38s`
- line-length regression after commit C: `8 passed in 2.41s`
- line-length regression before commit D: `8 passed in 2.44s`
- line-length regression after commit D: `8 passed in 2.32s`

## RED scripts, verbatim

### red-1 (Task 1), `$SP/44-19-red-1.txt`

```
entry module: C:\temp\standars\hayes-verify\src\hayes_verify\run_service_entry.py
LEG L1 vs first_refusal: AssertionError at test_every_first_refusal_call_names_a_pinned_check_table: assert sorted(calls) == list(FIRST_REFUSAL_CALLS), sorted(calls); fired ['read'] (0.0s)
LEG L1 control vs 44-18 entry: returned; fired ['read'] (0.0s)
LEG L1b vs first_refusal: AssertionError at test_every_first_refusal_call_names_a_pinned_check_table: assert loads == []; fired ['read'] (0.0s)
LEG L1b control vs 44-18 entry: returned; fired ['read'] (0.1s)
LEG L1c vs first_refusal: AssertionError at test_every_first_refusal_call_names_a_pinned_check_table: assert len(stores) == 1, name; fired ['read'] (0.0s)
LEG L1c control vs 44-18 entry: returned; fired ['read'] (0.0s)
LEG L2 vs builtins entry: AssertionError at test_the_entry_module_reaches_the_builtins_only_at_the_allowlisted_sites: assert found == list(ENTRY_BUILTINS_REACH), (; fired ['read'] (0.0s)
LEG L2 control vs 44-18 entry: returned; fired ['read'] (0.0s)
LEG L3 vs builtins entry: AssertionError at test_the_entry_module_reaches_the_builtins_only_at_the_allowlisted_sites: assert found == list(ENTRY_BUILTINS_REACH), (; fired ['read'] (0.0s)
LEG L3 control vs 44-18 entry: returned; fired ['read'] (0.0s)
LEG L4 vs builtins entry: AssertionError at test_the_entry_module_reaches_the_builtins_only_at_the_allowlisted_sites: assert found == list(ENTRY_BUILTINS_REACH), (; fired ['read'] (0.0s)
LEG L4 control vs 44-18 entry: returned; fired ['read'] (0.0s)
LEG L5 vs builtins entry: AssertionError at test_the_entry_module_reaches_the_builtins_only_at_the_allowlisted_sites: assert found == list(ENTRY_BUILTINS_REACH), (; fired ['read'] (0.0s)
LEG L5 control vs 44-18 entry: returned; fired ['read'] (0.0s)
LEG L8 vs builtins sweep: AssertionError at test_no_tracked_src_module_reaches_the_builtins_unlisted: assert found == list(TRACKED_SRC_BUILTINS_REACH), (; fired ['read'] (0.5s)
LEG L8 control vs 44-18 sweep: returned; fired ['read'] (0.7s)
LEG L9 vs builtins sweep: AssertionError at test_no_tracked_src_module_reaches_the_builtins_unlisted: assert found == list(TRACKED_SRC_BUILTINS_REACH), (; fired ['read'] (0.4s)
LEG L9 control vs 44-18 sweep: returned; fired ['read'] (0.6s)
LEG T1 tracked site vs tracked sweep: AssertionError at test_no_tracked_src_module_has_unlisted_dynamic_name_access: assert found == list(TRACKED_SRC_DYNAMIC_NAME_ACCESS), (; fired ['read'] (0.6s)
LEG T2 untracked site vs tracked sweep: returned; fired [] (0.6s)
LEG T2 untracked site vs 44-18 sweep: AssertionError at test_no_other_src_module_has_unlisted_dynamic_name_access: assert found == list(SRC_DYNAMIC_NAME_ACCESS), (; fired ['read'] (0.6s)
LEG W1 moved window vs window[drive_row]: AssertionError at test_each_checked_driver_is_its_original_plus_the_window: assert problems == []; fired ['read'] (0.1s)
LEG W2 changed constant vs window[drive_row]: AssertionError at test_each_checked_driver_is_its_original_plus_the_window: assert problems == []; fired ['read'] (0.1s)
LEG S1 rogue subprocess vs shape: AssertionError at test_the_tracked_src_listing_runs_only_git_ls_files: assert imports == ["_tracked_src_python_files"]; fired ['read'] (0.1s)
LEG W1-env unfiltered env vs shape: AssertionError at test_the_tracked_src_listing_runs_only_git_ls_files: assert body == list(TRACKED_SRC_LISTING_BODY); fired ['read'] (0.1s)
LEG W2-reach import and call in recovery vs W2 node: AssertionError at test_no_other_tracked_src_module_reaches_the_entry_first_refusal: assert reach == list(FIRST_REFUSAL_OTHER_REACH); fired ['read'] (0.4s)
LEG W2-reach control vs first_refusal: returned; fired [] (0.0s)
LEG restored tracked sweep: returned; fired [] (0.6s)
LEG restored shape: returned; fired [] (0.1s)
LEG restored builtins entry: returned; fired [] (0.0s)
LEG restored builtins sweep: returned; fired [] (0.4s)
LEG restored first_refusal: returned; fired [] (0.0s)
LEG restored W2 node: returned; fired [] (0.4s)
LEG restored window[drive_row]: returned; fired [] (0.0s)
LEG restored window negative control: returned; fired [] (0.1s)
tracked files untouched: True
read_text restored: True
stores left: []
RED VERDICT: PASS 35/35
```

### red-2 (Task 2), `$SP/44-19-red-2.txt`

```
entry module: C:\temp\standars\hayes-verify\src\hayes_verify\run_service_entry.py
invocations seal 45: 3
invocations verify 41: 3
LEG V1a fresh 79 new: AssertionError at _unfault_check_code_classes_and_read_path_then_restore: assert _function_code_changes() == []; fired ['code'] (0.2s)
LEG V1a extra 87 new: AssertionError at _unfault_check_code_classes_and_read_path_then_restore: assert _function_code_changes() == []; fired ['code'] (0.3s)
LEG V1a control fresh 79 44-18: returned; fired ['code'] (0.4s)
LEG V1a control extra 87 44-18: returned; fired ['code'] (0.3s)
LEG V2 extra 87 new: AssertionError at _unfault_check_code_classes_and_read_path_then_restore: assert _read_path_problems() == []; fired ['changed', 'open'] (0.1s)
LEG V2 extra 83 new: AssertionError at _unfault_check_code_classes_and_read_path_then_restore: assert _read_path_problems() == []; fired ['changed', 'open'] (0.2s)
LEG V2 control extra 87 44-18: returned; fired ['changed', 'open'] (0.4s)
LEG V2 control extra 83 44-18: returned; fired ['changed', 'open'] (0.4s)
LEG V3 fresh 79 new: AssertionError at _unfault_check_code_classes_and_read_path_then_restore: assert _class_state_changes(FAULT_SNAPSHOT["classes"]) == []; fired ['class'] (0.2s)
LEG V3 control fresh 79 44-18: returned; fired ['class'] (0.3s)
LEG P-class seal 45 new: AssertionError at test_seal_matrix_rows_with_code_classes_and_read_path_checked: assert _class_state_changes(classes) == []; fired ['class'] (0.2s)
LEG P-class control seal 45 44-18: returned; fired ['class'] (0.2s)
LEG P-code seal 45 new: AssertionError at test_seal_matrix_rows_with_code_classes_and_read_path_checked: assert _function_code_changes() == []; fired ['code'] (0.2s)
LEG P-code control seal 45 44-18: returned; fired ['code'] (0.2s)
LEG P-class verify 41 new: AssertionError at test_verify_matrix_rows_with_code_classes_and_read_path_checked: assert _class_state_changes(classes) == []; fired ['class'] (0.4s)
LEG P-class control verify 41 44-18: returned; fired ['class'] (0.4s)
LEG P-code verify 41 new: AssertionError at test_verify_matrix_rows_with_code_classes_and_read_path_checked: assert _function_code_changes() == []; fired ['code'] (0.4s)
LEG P-code control verify 41 44-18: returned; fired ['code'] (0.4s)
LEG platform switched vs platform test: AssertionError at test_the_path_class_pins_follow_the_platform: assert PATH_CLASS.__name__ == expected; fired ['platform'] (0.0s)
LEG Path.stat stand-in vs platform test: AssertionError at test_the_path_class_pins_follow_the_platform: assert _read_path_problems() == []; fired ['stat'] (0.0s)
LEG Path.stat stand-in control vs 44-18 chain pin: returned; fired ['stat'] (0.0s)
LEG restored platform test: returned; fired [] (0.0s)
LEG restored coverage test: returned; fired [] (0.0s)
LEG restored fresh 79: returned; fired [] (0.3s)
LEG restored extra 87: returned; fired [] (0.3s)
LEG restored extra 83: returned; fired [] (0.4s)
LEG restored seal 45: returned; fired [] (0.2s)
LEG restored verify 41: returned; fired [] (0.4s)
tracked files untouched: True
read_text restored: True
stores left: []
originals restored: True
class state changes vs script start: []
RED VERDICT: PASS 28/28
```

### red-3 (Task 3), `$SP/44-19-red-3.txt`

```
entry module: C:\temp\standars\hayes-verify\src\hayes_verify\run_service_entry.py
LEG P row 1 new: AssertionError at test_crash_matrix_rows_with_the_next_publishes_pinned: assert driven["published"] == ROWS_NEXT_PUBLISHES[row[0]], driven["published"]; fired ['phantom'] (0.3s)
LEG P row 1 control original: returned; fired ['phantom'] (0.3s)
LEG P row 1 control 44-18: returned; fired ['phantom'] (0.3s)
LEG P row 2 new: AssertionError at test_crash_matrix_rows_with_the_next_publishes_pinned: assert driven["published"] == ROWS_NEXT_PUBLISHES[row[0]], driven["published"]; fired ['phantom'] (0.3s)
LEG P row 2 control original: returned; fired ['phantom'] (0.3s)
LEG P row 2 control 44-18: returned; fired ['phantom'] (0.3s)
LEG P row 10 new: AssertionError at test_crash_matrix_rows_with_the_next_publishes_pinned: assert driven["published"] == ROWS_NEXT_PUBLISHES[row[0]], driven["published"]; fired ['phantom'] (0.2s)
LEG P row 10 control original: returned; fired ['phantom'] (0.2s)
LEG P row 10 control 44-18: returned; fired ['phantom'] (0.2s)
LEG P row 21 new: AssertionError at test_crash_matrix_rows_with_the_next_publishes_pinned: assert driven["published"] == ROWS_NEXT_PUBLISHES[row[0]], driven["published"]; fired ['phantom'] (0.4s)
LEG P row 21 control original: returned; fired ['phantom'] (0.5s)
LEG P row 21 control 44-18: returned; fired ['phantom'] (0.5s)
LEG P row 25 new: AssertionError at test_recovery_matrix_rows_with_the_next_publishes_pinned: assert driven["published"] == RECOVERY_NEXT_PUBLISHES[row[0]], driven["published"]; fired ['phantom'] (0.3s)
LEG P row 25 control original: returned; fired ['phantom'] (0.2s)
LEG P row 25 control 44-18: returned; fired ['phantom'] (0.3s)
LEG P row 26 new: AssertionError at test_recovery_matrix_rows_with_the_next_publishes_pinned: assert driven["published"] == RECOVERY_NEXT_PUBLISHES[row[0]], driven["published"]; fired ['phantom'] (0.2s)
LEG P row 26 control original: returned; fired ['phantom'] (0.1s)
LEG P row 26 control 44-18: returned; fired ['phantom'] (0.2s)
LEG P row 35 new: AssertionError at test_recovery_matrix_rows_with_the_next_publishes_pinned: assert driven["published"] == RECOVERY_NEXT_PUBLISHES[row[0]], driven["published"]; fired ['phantom'] (0.3s)
LEG P row 35 control original: returned; fired ['phantom'] (0.2s)
LEG P row 35 control 44-18: returned; fired ['phantom'] (0.3s)
LEG P row 36 new: AssertionError at test_recovery_matrix_rows_with_the_next_publishes_pinned: assert driven["published"] == RECOVERY_NEXT_PUBLISHES[row[0]], driven["published"]; fired ['phantom'] (0.2s)
LEG P row 36 control original: returned; fired ['phantom'] (0.2s)
LEG P row 36 control 44-18: returned; fired ['phantom'] (0.3s)
LEG Q row 22 new: AssertionError at test_crash_matrix_rows_with_the_next_publishes_pinned: assert driven["published"] == []; fired ['phantom'] (0.4s)
LEG Q row 22 control 44-18: returned; fired ['phantom'] (0.3s)
LEG Q row 34 new: AssertionError at test_recovery_matrix_rows_with_the_next_publishes_pinned: assert driven["published"] == []; fired ['phantom'] (0.2s)
LEG Q row 34 control 44-18: returned; fired ['phantom'] (0.3s)
LEG Q row 40 new: AssertionError at test_recovery_matrix_rows_with_the_next_publishes_pinned: assert driven["published"] == []; fired ['phantom'] (0.2s)
LEG Q row 40 control 44-18: returned; fired ['phantom'] (0.2s)
LEG P-open row 2 new: AssertionError at test_crash_matrix_rows_with_the_next_publishes_pinned: assert _class_state_changes(classes) == []; fired ['open'] (0.3s)
LEG P-open row 2 control 44-18: returned; fired ['open'] (0.3s)
LEG P-stat row 2 new: AssertionError at test_crash_matrix_rows_with_the_next_publishes_pinned: assert _read_path_problems() == []; fired ['stat'] (0.3s)
LEG P-stat row 2 control 44-18: returned; fired ['stat'] (0.3s)
LEG C1 sha256 row 2 new: AssertionError at test_crash_matrix_rows_with_the_next_publishes_pinned: assert _bound_chain_problems() == []; fired ['sha256'] (0.4s)
LEG C1 sha256 row 2 control 44-18: returned; fired ['sha256'] (0.3s)
LEG B2 blinded driver node 2: AssertionError at test_the_next_publishes_pin_fires_on_a_residue_keyed_phantom: assert planted["published"] == table[number] + ["lr44-phantom.json"]; fired ['blind'] (0.4s)
LEG B2 blinded driver node 25: AssertionError at test_the_next_publishes_pin_fires_on_a_residue_keyed_phantom: assert planted["published"] == table[number] + ["lr44-phantom.json"]; fired ['blind'] (0.2s)
LEG W3 second store vs table test: AssertionError at test_the_next_publishes_are_pinned_for_rows_1_to_40: assert len(stores) == 1, name; fired ['read'] (0.1s)
LEG W3 computed table vs table test: AssertionError at test_the_next_publishes_are_pinned_for_rows_1_to_40: assert all(isinstance(node, allowed) for node in nodes), kinds; fired ['read'] (0.1s)
LEG restored crash row 1: returned; fired [] (0.3s)
LEG restored crash row 2: returned; fired [] (0.3s)
LEG restored crash row 10: returned; fired [] (0.2s)
LEG restored crash row 21: returned; fired [] (0.3s)
LEG restored crash row 22: returned; fired [] (0.3s)
LEG restored recovery row 25: returned; fired [] (0.2s)
LEG restored recovery row 26: returned; fired [] (0.2s)
LEG restored recovery row 34: returned; fired [] (0.2s)
LEG restored recovery row 35: returned; fired [] (0.2s)
LEG restored recovery row 36: returned; fired [] (0.2s)
LEG restored recovery row 40: returned; fired [] (0.3s)
LEG restored table test: returned; fired [] (0.1s)
LEG restored control node 2: returned; fired [] (0.6s)
LEG restored control node 25: returned; fired [] (0.5s)
tracked files untouched: True
read_text restored: True
stores left: []
originals restored: True
class state changes vs script start: []
RED VERDICT: PASS 54/54
```

### red-4 (Task 4), `$SP/44-19-red-4.txt`

```
entry module: C:\temp\standars\hayes-verify\src\hayes_verify\run_service_entry.py
LEG E1 untracked site vs edited 44-18 sweep: returned; fired [] (0.6s)
LEG E2 tracked site vs edited 44-18 sweep: AssertionError at test_no_other_src_module_has_unlisted_dynamic_name_access: assert found == list(SRC_DYNAMIC_NAME_ACCESS), (; fired ['read'] (0.7s)
LEG E3 platform switched vs edited chain test: AssertionError at test_the_bound_file_chain_is_pinned_at_import: assert type(Path()) is _platform_path_class(); fired ['platform'] (0.0s)
LEG restored edited 44-18 sweep: returned; fired [] (0.6s)
LEG restored edited chain test: returned; fired [] (0.0s)
tracked files untouched: True
read_text restored: True
stores left: []
platform restored: True
RED VERDICT: PASS 5/5
```

## Edit check, verbatim (`$SP/44-19-edit.txt`, `--committed`)

```
EDIT CHECK: PASS removed 8 added 2 hunks 3
```

## Clean-checkout outputs, verbatim

After commit A (`$SP/44-19-clean.txt`):

```
entry module: C:\temp\standars\hayes-verify\src\hayes_verify\run_service_entry.py
CLEAN test_no_tracked_src_module_has_unlisted_dynamic_name_access: read 81, untracked 0, diff exit 0
CLEAN test_the_tracked_src_listing_runs_only_git_ls_files: read 1, untracked 0, diff exit 0
CLEAN test_the_entry_module_reaches_the_builtins_only_at_the_allowlisted_sites: read 1, untracked 0, diff exit 0
CLEAN test_no_tracked_src_module_reaches_the_builtins_unlisted: read 81, untracked 0, diff exit 0
CLEAN test_every_first_refusal_call_names_a_pinned_check_table: read 1, untracked 0, diff exit 0
CLEAN test_no_other_tracked_src_module_reaches_the_entry_first_refusal: read 81, untracked 0, diff exit 0
CLEAN test_each_checked_driver_is_its_original_plus_the_window[drive_seal_row]: read 1, untracked 0, diff exit 0
CLEAN test_each_checked_driver_is_its_original_plus_the_window[drive_row]: read 1, untracked 0, diff exit 0
CLEAN test_each_checked_driver_is_its_original_plus_the_window[drive_recovery_row]: read 1, untracked 0, diff exit 0
CLEAN test_each_checked_driver_is_its_original_plus_the_window[drive_verify_row]: read 1, untracked 0, diff exit 0
CLEAN test_the_window_copy_check_fires_on_a_moved_window_and_a_changed_constant: read 1, untracked 0, diff exit 0
CLEAN 44-18 test_no_other_src_module_has_unlisted_dynamic_name_access (contrast): read 92, untracked 11, diff exit 0
44-18 SWEEP READS UNTRACKED: 11
read_text restored: True
CLEAN CHECKOUT EQUIVALENT: PASS 11/11
```

After commit D, `--after-edit` (`$SP/44-19-clean-after.txt`):

```
entry module: C:\temp\standars\hayes-verify\src\hayes_verify\run_service_entry.py
CLEAN test_no_tracked_src_module_has_unlisted_dynamic_name_access: read 81, untracked 0, diff exit 0
CLEAN test_the_tracked_src_listing_runs_only_git_ls_files: read 1, untracked 0, diff exit 0
CLEAN test_the_entry_module_reaches_the_builtins_only_at_the_allowlisted_sites: read 1, untracked 0, diff exit 0
CLEAN test_no_tracked_src_module_reaches_the_builtins_unlisted: read 81, untracked 0, diff exit 0
CLEAN test_every_first_refusal_call_names_a_pinned_check_table: read 1, untracked 0, diff exit 0
CLEAN test_no_other_tracked_src_module_reaches_the_entry_first_refusal: read 81, untracked 0, diff exit 0
CLEAN test_each_checked_driver_is_its_original_plus_the_window[drive_seal_row]: read 1, untracked 0, diff exit 0
CLEAN test_each_checked_driver_is_its_original_plus_the_window[drive_row]: read 1, untracked 0, diff exit 0
CLEAN test_each_checked_driver_is_its_original_plus_the_window[drive_recovery_row]: read 1, untracked 0, diff exit 0
CLEAN test_each_checked_driver_is_its_original_plus_the_window[drive_verify_row]: read 1, untracked 0, diff exit 0
CLEAN test_the_window_copy_check_fires_on_a_moved_window_and_a_changed_constant: read 1, untracked 0, diff exit 0
CLEAN test_no_other_src_module_has_unlisted_dynamic_name_access: read 81, untracked 0, diff exit 0
CLEAN 44-18 test_no_other_src_module_has_unlisted_dynamic_name_access (contrast): read 81, untracked 0, diff exit 0
44-18 SWEEP READS UNTRACKED: 0
LS-FILES EQUALS LS-TREE: True (82 = 82)
CLEAN 44-17 test_no_other_src_module_refers_to_the_seal (disclosure): read 92, untracked 11, diff exit 0
44-17 SEAL SWEEP READS UNTRACKED: 11
read_text restored: True
CLEAN CHECKOUT EQUIVALENT: PASS 12/12
```

On the final HEAD, `--after-edit` (`$SP/44-19-clean-5.txt`):

```
entry module: C:\temp\standars\hayes-verify\src\hayes_verify\run_service_entry.py
CLEAN test_no_tracked_src_module_has_unlisted_dynamic_name_access: read 81, untracked 0, diff exit 0
CLEAN test_the_tracked_src_listing_runs_only_git_ls_files: read 1, untracked 0, diff exit 0
CLEAN test_the_entry_module_reaches_the_builtins_only_at_the_allowlisted_sites: read 1, untracked 0, diff exit 0
CLEAN test_no_tracked_src_module_reaches_the_builtins_unlisted: read 81, untracked 0, diff exit 0
CLEAN test_every_first_refusal_call_names_a_pinned_check_table: read 1, untracked 0, diff exit 0
CLEAN test_no_other_tracked_src_module_reaches_the_entry_first_refusal: read 81, untracked 0, diff exit 0
CLEAN test_each_checked_driver_is_its_original_plus_the_window[drive_seal_row]: read 1, untracked 0, diff exit 0
CLEAN test_each_checked_driver_is_its_original_plus_the_window[drive_row]: read 1, untracked 0, diff exit 0
CLEAN test_each_checked_driver_is_its_original_plus_the_window[drive_recovery_row]: read 1, untracked 0, diff exit 0
CLEAN test_each_checked_driver_is_its_original_plus_the_window[drive_verify_row]: read 1, untracked 0, diff exit 0
CLEAN test_the_window_copy_check_fires_on_a_moved_window_and_a_changed_constant: read 1, untracked 0, diff exit 0
CLEAN test_no_other_src_module_has_unlisted_dynamic_name_access: read 81, untracked 0, diff exit 0
CLEAN 44-18 test_no_other_src_module_has_unlisted_dynamic_name_access (contrast): read 81, untracked 0, diff exit 0
44-18 SWEEP READS UNTRACKED: 0
LS-FILES EQUALS LS-TREE: True (82 = 82)
CLEAN 44-17 test_no_other_src_module_refers_to_the_seal (disclosure): read 92, untracked 11, diff exit 0
44-17 SEAL SWEEP READS UNTRACKED: 11
read_text restored: True
CLEAN CHECKOUT EQUIVALENT: PASS 12/12
```

## Shard projection, verbatim (`$SP/44-19-shard.txt`)

```
anchor: 424281070e shard-6 measured 1957.07 crash-matrix estimate then 33.63 runs 187.20 212.97 217.24 220.99 max 220.99 projected 2144.43
suite_shards.json shard-6 2923.06 predates the crash matrix and is not used
SHARD CEILING: PASS
```

`44-18-shard-ceiling.py` sha256 `fed805695bd67c750e61daf34eda09249232906f73b1cbfa363be0df3ae94437`
and `44-18-copy-check.py` sha256
`6fe6763587188678acc7e5076d4fa7d70adffd4871c1f8d2c5ba05df209cc19d`, unchanged from Task 1 step 1.
`44-18-copy-check.py 4` printed `COPY CHECK: PASS 4/4` after commit A's edit.

## Frozen paths

`git -C C:/temp/standars/hayes-verify diff --quiet -- pyproject.toml src contracts .gitignore schemas; echo EXIT=$?`
printed `EXIT=0` after each commit and in Task 5 (b).

## Planner's readings (not rulings), repeated

1. The crash matrix gains one function-local `import os` and `import subprocess`, in
   `_tracked_src_python_files` only; the file's basename does not begin `aa4_` or `test_aa4_`, so
   the offline suite's surface does not discover it, and
   `test_suite_wide_network_capable_imports_are_confined` stayed `1 passed`.
2. LR44-02 scope: a ruling covers only what its question named, so `pickle`, `marshal`,
   `copyreg` and `string.Formatter` are not added; they stay the disclosed residue.
3. LR44-03: only the predicate names are string literals; the W2 node pins the one string site
   and the two self-defining modules.
4. LR44-04 and R44-73, with the residual stated above.
5. LR44-07 and R44-74: on win32 `_platform_path_class()` returns the object 44-18 pinned. CI does
   not run this milestone.
6. LR44-06: the committed check removes the four inserted statements by exact `ast.unparse` text
   and compares the rest by `ast.dump`.
7. R44-70 follows R44-47's `VERIFY_THIRD_PUBLISHES` and its committed control node.

## Deviations and disclosures

- **Task 4 read_first figure.** The plan says `git diff --no-index --numstat` of `P`'s crash matrix
  against the rebuilt `44-19-full/edited_only.py` reads `2 8`. `44-19-build-rev.py` rebuilds that
  file from the working tree, which at Task 4 was commit C (`P` plus the 1250 appended lines), so
  against `P` it read `1252 8`; against commit C's blob it read `2 8` in 3 hunks, and the
  repository file after the Task 4 edit is byte-equal to the rebuilt `edited_only.py`. The edit
  itself is exactly the named one (`EDIT CHECK: PASS removed 8 added 2 hunks 3`).
- **Task 4 edit script.** Its first run stopped before writing because it asserted that the loop
  line `    for path in sorted(source_root.rglob("*.py")):` occurs once in the file; it occurs twice
  (line 6053 and 44-17's `test_no_other_src_module_refers_to_the_seal`, which keeps it). The
  assertion was changed to "at line 6053, with the one other occurrence inside 44-17's seal
  sweep"; the file was unchanged by the failed run (sha256 verified before the rerun).
- **Shell.** The dispatch asked for the PowerShell tool; this executor had only Git Bash. Every
  Python call used `./.venv/Scripts/python.exe`; Git Bash did not crash during the run.
- **RED scripts in the foreground.** red-1 (about 10 s), red-2 (about 12 s) and red-4 (about 3 s)
  ran in the foreground because each finished well under a minute; red-3 and every crash-matrix
  and gate (a) run went to the background, one pytest process at a time (the venv process count
  read `0` before each launch).
- **Shared RED harness.** The four RED scripts share `$SP/redharness4419.py` (the leg runner,
  in-memory `Path.read_text` plants, the self-judging `EXPECTED` comparison, and the final
  untouched/restored checks); each script holds its own literal `EXPECTED` table.
- `_tracked_src_python_files`, `_builtins_reach` and the tests were written from the plan; the
  candidate files were used for shapes only. `TRACKED_SRC_DYNAMIC_NAME_ACCESS`'s 27 tuples were
  copied as literal text from `SRC_DYNAMIC_NAME_ACCESS`'s lines, skipping the six R44-72 lines.
- The SUMMARY's verbatim blocks were filled from the `$SP` output files by a script; `$SP` is the
  session scratchpad
  `C:/Users/OMack/AppData/Local/Temp/claude/C--temp-standars-hayes-verify/c49a8fc8-d0e9-461d-baa2-5ca1b5761f07/scratchpad/`.

## Self-Check: PASSED

Commits A-D exist on `planning/aa4-d8-milestone`; the crash matrix holds the 126 new nodes (542
passed); every acceptance count above was read from its command's output.
