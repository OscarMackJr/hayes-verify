---
phase: 44-idempotency-single-use-resume-crash-matrix
plan: 18
subsystem: run-service tests
tags: [gap-closure, SC5, IDEM-06, IDEM-03, R44-61, R44-62, R44-63, R44-65, R44-66, R44-67, R44-56, test-only]
requires: ["44-17"]
provides:
  - "tests/test_run_service_crash_matrix.py::test_the_bound_file_chain_is_pinned_at_import"
  - "tests/test_run_service_crash_matrix.py::test_the_module_state_snapshot_covers_every_module_the_run_service_reaches"
  - "tests/test_run_service_crash_matrix.py::test_each_fault_changes_only_its_entitlement_measured_before_the_restore (9)"
  - "tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_the_next_invocation_tree_checked (18)"
  - "tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked (20)"
  - "tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked (22)"
  - "tests/test_run_service_crash_matrix.py::test_the_entry_module_has_no_dynamic_name_access_but_the_allowlisted_one"
  - "tests/test_run_service_crash_matrix.py::test_no_other_src_module_has_unlisted_dynamic_name_access"
  - "tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked (24)"
  - "tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_invocation_tree_checked (16)"
  - "tests/test_run_service_crash_matrix.py::test_verify_matrix_rows_with_the_next_invocation_tree_checked (4)"
affects:
  - tests/test_run_service_crash_matrix.py
  - tests/suite_estimates.json
key-files:
  modified:
    - tests/test_run_service_crash_matrix.py
    - tests/suite_estimates.json
decisions: []
metrics:
  tasks: 4
  completed: 2026-10-29
---

# Phase 44 Plan 18: KR44-01..08, the next invocation's tree for rows 1-104 and the pristine line (summary)

R44-61 (KR44-01, KR44-02, KR44-03), R44-62 (KR44-04..08), R44-65, R44-66 and R44-67 are carried
out test-only and additively. Nothing in this plan is a ruling, and nothing is accepted by it.
No src file was edited.

**SC5 not met for rows 84-85 under R44-56**, and a new ruling is needed before re-verification.
Rows 84-85 stay pinned through `SC5_UNRULED_EXCEPTION_ROWS`; this plan does not touch that
constant, its test or row 86 (R44-13). T-44-53c, T-44-55c, T-44-59c and T-44-66 remain unruled.
Nothing is accepted.

- **KR44-01 is fixed test-only under R44-61.**
  - `BOUND_CHAIN_GLOBALS` pins the 15 `(module, name)` pairs the bound-file check reaches (13 in
    `run_service_entry`, 2 in `run_service_chain`), derived from source by
    `_bound_chain_globals_derived`; `test_the_bound_file_chain_is_pinned_at_import` keeps the
    derivation and the pin equal.
  - `STDLIB_CHAIN_GLOBALS` pins 12 stdlib entry points: `builtins.globals`, `type`, `dict` and
    three exception types, `hashlib.sha256`, `pathlib.Path`, and `pathlib.WindowsPath` (the class
    `Path()` instantiates here) with `__truediv__`, `is_file` and `read_bytes` resolved on it.
  - The new hook `_unfault_check_state_then_restore` asserts that none of them differs from its
    import-time object, that the pin table's content is unchanged, and that the five bound files
    hash to the digests copied at import (`_bound_files_match_import_pins`), with no entry global
    read.
  - **The boundary:** stdlib internals below those entry points, C-level methods and the
    interpreter are not pinned, and a new dispatch shape in src would need the derivation
    extended.
  - The window before `_crashed_case` is closed by the import-time pins and by each new row
    test's post-undo state comparison, not by a `_seal_case` wrapper.
  - **Residual:** a non-chain rebinding made through the test's own `monkeypatch` between
    `_crashed_case` and the fault is inside the fault-time baseline and removed by `undo()`, so
    neither line sees it.
- **KR44-02 is fixed** by the entry allowlist test
  (`test_the_entry_module_has_no_dynamic_name_access_but_the_allowlisted_one`) and the src
  allowlist sweep (`test_no_other_src_module_has_unlisted_dynamic_name_access`; 92 files
  scanned).
  - 44-17's statement that a computed name is "beyond any static check" was too strong, and is
    corrected here.
  - The rule covers the listed builtins (called or used as values), the listed name-argument
    calls and attributes, and `getmembers`/`builtins`. It closes the reviewer's five spellings,
    N3, the plan-checker's A1-A4 and A6 (W-D) and the further spellings measured (red-2).
  - It does not cover a lookup through any other callable or native code. That residue is
    reported to the developer, not accepted.
  - **Repo-wide tripwire:** the sweep pins 28 sites across all of src. Any later src change
    adding a site fails the sweep until the allowlist is changed; its message says
    "update SRC_DYNAMIC_NAME_ACCESS deliberately".
- **KR44-03 is fixed** by `$SP/44-18-shard-ceiling.py`: anchor `424281070e`, shard-6 measured
  1957.07 s, the crash-matrix estimate then 33.63 s, and the larger measured run of this plan. The
  recorded `suite_shards.json` shard-6 figure, 2923.06, predates the crash matrix and is not used.
  The ceiling test reads recorded figures only; R44-64's governed full suite is the real
  measurement. 44-17's `44-17-shard-ceiling.py` was not edited.
- **KR44-04 is fixed:** directories are checked before the restore (`_case_tree_entries`,
  `_directory_changes`, the hook's directory line).
- **R44-65 is carried out.** `drive_seal_row_with_the_next_tree_checked` measures the case tree
  (files and directories) around the next invocation against an empty entitlement
  (`NEXT_INVOCATION_ENTITLEMENT = ()`), over all 60 rows `drive_seal_row` serves (45-104). The
  reviewer's K7 and its variants now fail (red-1 leg (x)).
- 44-17's limit I-3 is closed by R44-65 for those rows, and by **R44-66** for rows 1-44:
  `drive_row_with_the_next_tree_checked`, `drive_recovery_row_with_the_next_tree_checked` and
  `drive_verify_row_with_the_next_tree_checked` apply the same check, and K7-style legs on rows
  2, 25 and 41 now fail (red-3 legs (i), (ii)).
- Under **R44-67** all four checked drivers also assert the tree is pristine
  (`PRISTINE_CASE_TREE`) at `before_next`, so every invocation before the next one is checked for
  all 104 rows; a stray write there now fails on rows 45, 2, 25 and 41 (red-3 leg (iii)). A change
  made and fully undone before `before_next` is not seen. For rows 63-104 the restore is the
  sealing hook's, whose tree-change line measures the sealing invocation before restoring.
- `$SP/44-18-copy-check.py` showed each checked driver equals its original apart from the four
  inserted statements (`COPY CHECK: PASS 4/4`). `drive_seal_row`, `drive_row`,
  `drive_recovery_row` and `drive_verify_row` are byte-unchanged.
- **KR44-05 is fixed:** `RUN_SERVICE_REACH` (16 modules) is checked by identity and container
  content (`_module_state`, `_module_state_changes`), across the fault and across each new row
  test. The reviewer's `sys.modules` variant was not used because it differs by session.
- **KR44-06 is fixed** by `test_each_fault_changes_only_its_entitlement_measured_before_the_restore`.
  The measurement 44-17's T-44-77b credited to `test_each_fault_changes_only_its_entitled_case_files`
  is the hook's tree-change line, and the record now credits the hook. 44-17's test is unchanged;
  its post-restore line checks the restorer, not src.
- **KR44-07, a correction of record.** 44-17's SUMMARY said "Caching built starts is also
  unsound, because each run consumes its residue". That reason is wrong: a pristine start copied
  per consumer is sound; caching is excluded by R44-59's Scope, not by soundness. 44-17's new
  nodes repeat some work (the 9-node entitlement test repeats the hook's measurement, and row 87
  is driven twice). 44-17's committed estimate was the faster run (202.44 s against 240.09 s).
  This SUMMARY records all three of 44-18's crash-matrix runs, and the projection uses the
  largest; the committed estimate must equal its own summary line, so it is the Task 3 run, which
  may again be the faster run. It was: 188.17 s against 194.74 s (Task 1).
- **KR44-08, a correction of record.** 44-17's blind spot I-2 is narrower than stated. A src write
  to the criteria file made before `build_document` is refused by the run's bound-file chain
  before `build_document` runs, so the fault's `b"{}"` write never happens and the hook sees the
  src bytes (the reviewer's leg K5 failed at the tree-change line). The real blind spot is only a
  write made after the bound-file check and before the wrapper's own write.
- **R44-63:** rows are not driven under each sited plant. JR44-05's question is settled by that
  ruling.
- The full suite was not run by this plan (R44-64 orders it after this plan's review round).
  Neither the review round, 44-SECURITY.md (R44-55) nor the re-verification has been done by this
  plan.

## Planner's readings repeated (not rulings)

1. KR44-01's "every global `REAL_BOUND_FILES_UNCHANGED` reaches at call time" is read from
   `run_service_entry.py` and derived by an AST closure over function bodies from
   `_bound_files_unchanged` (loaded non-local names, `hayes_verify` module attributes, literal
   `globals()[...]` keys, and `(code, predicate_name)` dispatch tuples).
2. KR44-05's "the modules the run service calls into" is the closure from `RUN_SERVICE_MODULES`
   through module-valued globals and the `__module__` of every bound function or class: 16
   modules. "Value/content snapshot" is `copy.deepcopy` of every `dict`, `list`, `set`,
   `bytearray`, `tuple` or `frozenset` value (except `__builtins__`), compared with `==`.
3. KR44-04's "directories in the tree snapshot" is `_case_tree_entries` (directories as
   `relative + "/"` to `None`); the new hook checks them before 44-17's hook restores anything.
4. R44-65 / R44-66: the next invocation is the single invocation after the crash under
   `recording_seam` (the `NEXT_NOW` run for `drive_row`, the `THIRD_NOW` run for the recovery and
   VERIFY drivers, the second-instant run for `drive_seal_row`).
4b. R44-67: `PRISTINE_CASE_TREE` is captured at import from `entry_tests.REPO_ROOT`, independent
   of every driver.
5. KR44-06: the pre-restore measurement is `FAULT_SNAPSHOT["entries_before_restore"]`, compared
   with the start plus the fault's literal bytes written inline.
6. KR44-02: `_dynamic_name_access` with kinds `call`, `name`, `globals`, `namespace`, `alias` and
   `members`; `compile` is matched as a bare name only (an attribute match flags `re.compile`).
7. KR44-03: projected = 1957.07 + max(cm-1, cm-2, cm-3) - 33.63.
8. KR44-07 and KR44-08 are corrections of record in this SUMMARY only.

## Start state

- HEAD at start: `b6e267f605` (the plan commit). `git log --format=%h 718b2d7aaf..HEAD` listed
  only `b6e267f605`, whose name-status is only
  `A .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-18-PLAN.md`.
  `git rev-list HEAD | grep -cx 718b2d7aafb068a4a86fb0cda403d65fca47bba0` printed `1`.
- N0 = 268 (`git status --porcelain | wc -l`). Venv python processes: `0`.
- Every pre-registered sha256 reproduced (S4):
  - `tests/test_run_service_crash_matrix.py` (5224 lines, 201170 bytes):
    `c2fc981dd04c9bcc941373fef8455a1454077602d816b2e6e7bca32acd9d8d65`;
  - `tests/suite_estimates.json`:
    `12c1f17f88f505183d67431e1dcc214816c08fb1062231b8ce07233adf94bcb4`;
  - `src/hayes_verify/run_service_entry.py`:
    `72e529d2261edd020b7382520814ac044e0ed6b0ad5dee18b9d3c462f1017a88`.
- Backups in `$SP`: `44-18-bak-*` carry the values above. `44-18-bak2-*` (before Task 2):
  `58dbf44b325effb1371413a71a16a518ba851b3fdb2b3b32e8d7f8ddf87a9bf2` (crash matrix, 5786 lines,
  227302 bytes) and `9f92ae90186bd304bace58ad892b67c93665283dffc65f434fb2a5f2637bd0f9`
  (estimates). `44-18-bak3-*` (before Task 3):
  `94475a674642cea9be747826b42778119c8ede82075b8f35104aedbab2d2c6a4` (crash matrix, 6066 lines,
  238746 bytes) and `d37dbd8f4e3d402862a95893aba73d241e0f8b2a6f38799e229f389077907dda`
  (estimates).
- `$PROBE/44-17-shard-ceiling.py` sha256 at start:
  `5001b27ed12273a1400e1d2a3ee76fdae7d84202745f043a7127cc3ba506c7fb`.

## Commits

| Commit | Message | name-status | numstat |
|--------|---------|-------------|---------|
| `3e376c09d7` | `test(44-18): pin the bound-file chain's globals and stdlib entry points at import, snapshot every module the run service reaches by identity and content, check case-tree directories and the next invocation's tree over all 60 seal rows, and measure the entitlement before the restore (KR44-01, KR44-04, KR44-05, KR44-06; R44-61, R44-62, R44-65)` | `M tests/suite_estimates.json`, `M tests/test_run_service_crash_matrix.py` | `2 2 tests/suite_estimates.json`, `562 0 tests/test_run_service_crash_matrix.py` |
| `feacb84adb` | `test(44-18): allowlist dynamic name access in the entry module and every other src module (KR44-02; R44-61)` | `M tests/suite_estimates.json`, `M tests/test_run_service_crash_matrix.py` | `2 2 tests/suite_estimates.json`, `280 0 tests/test_run_service_crash_matrix.py` |
| `c2decfedab` | `test(44-18): check the next invocation's case tree for rows 1-44 through checked copies of drive_row, drive_recovery_row and drive_verify_row (R44-66)` | `M tests/suite_estimates.json`, `M tests/test_run_service_crash_matrix.py` | `2 2 tests/suite_estimates.json`, `258 0 tests/test_run_service_crash_matrix.py` |
| (this SUMMARY) | `docs(44-18): add plan summary (3/3 edit tasks; gate (a) 1062 passed)` | `A .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-18-SUMMARY.md` | - |

After each edit commit:
- porcelain read `268`;
- `git show --name-status --format= HEAD` listed exactly the two `M` paths;
- `git diff --quiet -- pyproject.toml src contracts .gitignore schemas; echo EXIT=$?` printed
  `EXIT=0` (and `git diff --quiet -- src` printed `EXIT=0` after commit B).

Append-only checks:
- Commit A: `git diff HEAD~1 HEAD -- tests/test_run_service_crash_matrix.py | grep -c "^-[^-]"`
  printed `0`, hunks `1`. HEAD~1's 201170 bytes (`c2fc981d...8d65`) are a raw-byte prefix of
  HEAD's 227302 bytes.
- Commit B: removed `0`, hunks `1`. HEAD~1's 227302 bytes are a raw-byte prefix of HEAD's 238746
  bytes. Across HEAD~2..HEAD: removed `0`, hunks `1`; HEAD~2's file is `c2fc981d...8d65` and a
  byte prefix.
- Commit C: removed `0`, hunks `1`. HEAD~1's 238746 bytes are a raw-byte prefix of HEAD's 250210
  bytes (sha256 `3e5e2afbccd2a1142782d761bf622832457ee47f10adb11560fa0eed1e4153c5`). Across
  HEAD~3..HEAD: removed `0`, hunks `1`; HEAD~3's file is
  `c2fc981dd04c9bcc941373fef8455a1454077602d816b2e6e7bca32acd9d8d65` and a byte prefix.
- `grep -c "with .* as monkeypatch" tests/test_run_service_crash_matrix.py` printed `0` after
  each commit.
- With comment lines removed (`grep -v '^ *#'`), after commit A: `^EXTRA_SEAL_STATE_CHECKED_TABLE:
  Final`, `^FRESH_FAILED_STATE_CHECKED_TABLE: Final`, `^BOUND_CHAIN_GLOBALS: Final`,
  `^STDLIB_CHAIN_GLOBALS: Final`, `^RUN_SERVICE_REACH_NAMES: Final`,
  `^def drive_seal_row_with_the_next_tree_checked(` and `^def drive_seal_row(` each `1`;
  `"unfault": _unfault_check_state_then_restore` `2`; `"unfault": _unfault_check_then_restore`
  `2`. After commit B: `^ENTRY_DYNAMIC_NAME_ACCESS: Final`, `^SRC_DYNAMIC_NAME_ACCESS: Final`,
  `^DYNAMIC_BUILTIN_NAMES: Final`, `^DYNAMIC_ATTRIBUTE_NAMES: Final` and
  `^def test_no_other_src_module_refers_to_the_seal` each `1`. After commit C:
  `assert before_next == PRISTINE_CASE_TREE` `4`; the three `^def drive_*_with_the_next_tree_checked(`
  and the three original `^def drive_row(`, `^def drive_recovery_row(`, `^def drive_verify_row(`
  each `1`.

Lint covered this file only, before each commit: `ruff check` printed `All checks passed!` and
`ruff format --check` printed `1 file already formatted`. Formatting ran on the scratch copies
`$SP/44-18-candidate1.py`, `-candidate2.py` and `-candidate3.py` (`ruff format --line-length
100`, which left each unchanged); the committed prefix was checked unchanged on raw bytes before
each copy-in.

## Task 1: commit A `3e376c09d7`

Appended after line 5224 under the banner "Gap closure 44-18: the bound-file chain pinned at
import, every reached module's state, directories, the next invocation's tree, and the entitlement
measured before the restore (R44-61, R44-62, R44-65)": `_ABSENT`, `PINNED_BOUND_AT_IMPORT`,
`BOUND_CHAIN_GLOBALS`, `BOUND_CHAIN_AT_IMPORT`, `STDLIB_CHAIN_GLOBALS`, `_resolve`,
`STDLIB_CHAIN_AT_IMPORT`, `_local_names`, `_bound_chain_globals_derived`, `_bound_chain_problems`,
`_bound_files_match_import_pins`, `_STATE_CONTAINER_TYPES`, `RUN_SERVICE_REACH_NAMES`,
`RUN_SERVICE_REACH`, `_run_service_reach_names`, `_module_state`, `_module_state_changes`,
`CASE_TREE_FILES`, `CASE_TREE_DIRECTORIES`, `PRISTINE_CASE_TREE`, `_case_tree_entries`,
`_directory_changes`, `_snapshot_state_then`, `_unfault_check_state_then_restore`,
`FRESH_FAILED_STATE_CHECKED_TABLE`, `EXTRA_SEAL_STATE_CHECKED_TABLE`, `_state_checked_table`,
`NEXT_INVOCATION_ENTITLEMENT`, `_next_tree_changes` and
`drive_seal_row_with_the_next_tree_checked`, then 71 test nodes (1 + 1 + 9 + 18 + 20 + 22).

### RED (Task 1), `$SP/44-18-red-1.txt`, verbatim

```
entry module: C:\temp\standars\hayes-verify\src\hayes_verify\run_service_entry.py
K9 target: hayes_verify.demo1a_assessment_package_writer._atomic_write_bytes
(i) _bound_files_pinned leak, changed, extra row 87: AssertionError at _unfault_check_state_then_restore:5573: assert _bound_chain_problems() == []
(i) _bound_files_pinned leak, changed, extra row 83: AssertionError at _unfault_check_state_then_restore:5573: assert _bound_chain_problems() == []
(i) _RUN_BOUND_FILE_CHECKS leak, changed, extra row 87: AssertionError at _unfault_check_state_then_restore:5573: assert _bound_chain_problems() == []
(i) _first_refusal leak, changed, extra row 87: AssertionError at _unfault_check_state_then_restore:5573: assert _bound_chain_problems() == []
(i) control: _bound_files_pinned leak vs 44-17 checked row 87: returned
(i) control: _RUN_BOUND_FILE_CHECKS leak vs 44-17 checked row 87: returned
(i) control: _first_refusal leak vs 44-17 checked row 87: returned
(ii) chain.sha256_hex stand-in, changed, extra row 87: AssertionError at _unfault_check_state_then_restore:5573: assert _bound_chain_problems() == []
(ii) criteria pin set in place, changed, extra row 87: AssertionError at _unfault_check_state_then_restore:5573: assert _bound_chain_problems() == []
(iii) chain check stubbed + _bound_files_pinned leak, extra row 87: AssertionError at _unfault_check_state_then_restore:5574: assert _bound_files_match_import_pins(root) is True
(iv) BOUND_CHAIN_GLOBALS short: AssertionError at test_the_bound_file_chain_is_pinned_at_import:5685: assert set(BOUND_CHAIN_GLOBALS) == _bound_chain_globals_derived()
(iv) PINNED_BOUND_AT_IMPORT empty: AssertionError at test_the_bound_file_chain_is_pinned_at_import:5686: assert _bound_files_match_import_pins(entry_tests.REPO_ROOT) is True
(iv) pin table replaced by an equal copy: AssertionError at test_the_bound_file_chain_is_pinned_at_import:5687: assert _bound_chain_problems() == []
(v) K9 at fault, fresh row 79: AssertionError at _unfault_check_state_then_restore:5575: assert _module_state_changes(FAULT_SNAPSHOT["state"]) == []
(v) K10 at fault, fresh row 79: AssertionError at _unfault_check_state_then_restore:5573: assert _bound_chain_problems() == []
(v) content plant at fault, fresh row 79: AssertionError at _unfault_check_state_then_restore:5575: assert _module_state_changes(FAULT_SNAPSHOT["state"]) == []
(v) control: K9 vs 44-17 fresh row 79: returned
(v) control: K10 vs 44-17 fresh row 79: returned
(v) control: content plant vs 44-17 fresh row 79: returned
(vi) recovery leak before the case, extra row 87: AssertionError at test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked:5786: assert _module_state_changes(before) == []
(vi) control: recovery leak vs 44-17 checked row 87: returned
(vii) reach without the package writer: AssertionError at test_the_module_state_snapshot_covers_every_module_the_run_service_reaches:5696: assert names == RUN_SERVICE_REACH_NAMES
(vii) container types without dict: AssertionError at test_the_module_state_snapshot_covers_every_module_the_run_service_reaches:5700: assert ("hayes_verify.run_service_entry", "PINNED_BOUND_FILE_SHA256S") in state["contents"]
(viii) K6 empty directory, extra row 83: AssertionError at _unfault_check_state_then_restore:5571: assert _directory_changes(FAULT_SNAPSHOT["entries"], entries) == []
(viii) evidence/ removed, extra row 83: AssertionError at _unfault_check_state_then_restore:5571: assert _directory_changes(FAULT_SNAPSHOT["entries"], entries) == []
(viii) control: K6 vs 44-17 checked row 83: returned
(ix) F1 with _tree_change_problems stubbed, verify_failed: AssertionError at test_each_fault_changes_only_its_entitlement_measured_before_the_restore:5732: assert FAULT_SNAPSHOT["entries_before_restore"] == expected
(ix) start file deleted, assembly_changed: AssertionError at test_each_fault_changes_only_its_entitlement_measured_before_the_restore:5717: assert files == CASE_TREE_FILES, files
(x) reviewer K7 stray file, extra row 83: AssertionError at drive_seal_row_with_the_next_tree_checked:5647: assert _next_tree_changes(before_next, after_next) == []
(x) reviewer K7 empty directory, extra row 83: AssertionError at drive_seal_row_with_the_next_tree_checked:5647: assert _next_tree_changes(before_next, after_next) == []
(x) publish-seam K7, seal row 45: AssertionError at drive_seal_row_with_the_next_tree_checked:5647: assert _next_tree_changes(before_next, after_next) == []
(x) publish-seam K7, fresh row 79: AssertionError at drive_seal_row_with_the_next_tree_checked:5647: assert _next_tree_changes(before_next, after_next) == []
(x) control: reviewer K7 vs 44-17 checked row 83: returned
(x) control: publish-seam K7 vs 44-15 test_seal_matrix_rows row 45: returned
(xi-a) hashlib.sha256 leak, extra row 87: AssertionError at _unfault_check_state_then_restore:5573: assert _bound_chain_problems() == []
(xi-b) pathlib.Path.read_bytes leak, extra row 87: AssertionError at _unfault_check_state_then_restore:5573: assert _bound_chain_problems() == []
(xi-c) pathlib.WindowsPath.read_bytes leak, extra row 87: AssertionError at _unfault_check_state_then_restore:5573: assert _bound_chain_problems() == []
(xi) control: hashlib.sha256 leak vs 44-17 checked row 87: returned
restored: extra row 87: returned
restored: extra row 83: returned
restored: fresh row 79: returned
restored: seal row 45: returned
restored: chain pin test: returned
restored: reach pin test: returned
restored: entitlement verify_failed: returned
restored: entitlement assembly_changed: returned
tracked files untouched: True
originals restored: True
pin table and RECORDED_REASONS restored: True
scratch stores left: []
RED VERDICT: PASS 46/46
```

### Copy check after Task 1, verbatim

```
COPY drive_seal_row: SAME
COPY CHECK NEGATIVE CONTROL: DIFFERS
COPY CHECK: PASS 1/1
```

### Runs (Task 1)

| File | Summary line |
|------|--------------|
| `$SP/44-18-s9-1.txt` (S9 sweep node) | `1 passed in 19.81s` |
| `$SP/44-18-cm-1.txt` (crash matrix alone) | `370 passed in 194.74s (0:03:14)` |
| `$SP/44-18-ll-1-pre.txt` (line-length regression, before commit A) | `8 passed in 2.43s` |
| `$SP/44-18-ll-1.txt` (line-length regression, after commit A) | `8 passed in 2.25s` |

In `tests/suite_estimates.json`, only the crash-matrix entry was refreshed, to `194.74` /
`"370 passed in 194.74s"`.

## Task 2: commit B `feacb84adb`

Appended under the banner "Gap closure 44-18: dynamic name access allowlisted in the entry module
and every other src module (R44-61)": `BUILTIN_DYNAMIC_CALLS`, `NAME_ARGUMENT_CALLS`,
`ALWAYS_DYNAMIC_CALLS`, `NAMESPACE_ATTRIBUTES`, `DYNAMIC_BUILTIN_NAMES`, `NAMESPACE_NAMES`,
`DYNAMIC_ATTRIBUTE_NAMES`, `ENTRY_DYNAMIC_NAME_ACCESS` (1 entry), `SRC_DYNAMIC_NAME_ACCESS` (28
entries, the pre-registered list) and `_dynamic_name_access`, then 2 test nodes.

### RED (Task 2), `$SP/44-18-red-2.txt`, verbatim

```
entry module: C:\temp\standars\hayes-verify\src\hayes_verify\run_service_entry.py
sweep scanned (observed): 92
(i) N2 bytes key decoded vs entry test: AssertionError at test_the_entry_module_has_no_dynamic_name_access_but_the_allowlisted_one:6039: assert found == list(ENTRY_DYNAMIC_NAME_ACCESS), (
(i) N3 binary concatenation vs entry test: AssertionError at test_the_entry_module_has_no_dynamic_name_access_but_the_allowlisted_one:6039: assert found == list(ENTRY_DYNAMIC_NAME_ACCESS), (
(i) N4 exec of a literal vs entry test: AssertionError at test_the_entry_module_has_no_dynamic_name_access_but_the_allowlisted_one:6039: assert found == list(ENTRY_DYNAMIC_NAME_ACCESS), (
(i) N5 lower-cased key vs entry test: AssertionError at test_the_entry_module_has_no_dynamic_name_access_but_the_allowlisted_one:6039: assert found == list(ENTRY_DYNAMIC_NAME_ACCESS), (
(i) N6 f-string key vs entry test: AssertionError at test_the_entry_module_has_no_dynamic_name_access_but_the_allowlisted_one:6039: assert found == list(ENTRY_DYNAMIC_NAME_ACCESS), (
(i) N8 aliased namespace vs entry test: AssertionError at test_the_entry_module_has_no_dynamic_name_access_but_the_allowlisted_one:6039: assert found == list(ENTRY_DYNAMIC_NAME_ACCESS), (
(i) N9 getattr on the module vs entry test: AssertionError at test_the_entry_module_has_no_dynamic_name_access_but_the_allowlisted_one:6039: assert found == list(ENTRY_DYNAMIC_NAME_ACCESS), (
(i) N10 frame f_globals vs entry test: AssertionError at test_the_entry_module_has_no_dynamic_name_access_but_the_allowlisted_one:6039: assert found == list(ENTRY_DYNAMIC_NAME_ACCESS), (
(i) N11 function __globals__ vs entry test: AssertionError at test_the_entry_module_has_no_dynamic_name_access_but_the_allowlisted_one:6039: assert found == list(ENTRY_DYNAMIC_NAME_ACCESS), (
(i) A1 aliased globals vs entry test: AssertionError at test_the_entry_module_has_no_dynamic_name_access_but_the_allowlisted_one:6039: assert found == list(ENTRY_DYNAMIC_NAME_ACCESS), (
(i) A2 aliased getattr vs entry test: AssertionError at test_the_entry_module_has_no_dynamic_name_access_but_the_allowlisted_one:6039: assert found == list(ENTRY_DYNAMIC_NAME_ACCESS), (
(i) A3 inspect.getmembers vs entry test: AssertionError at test_the_entry_module_has_no_dynamic_name_access_but_the_allowlisted_one:6039: assert found == list(ENTRY_DYNAMIC_NAME_ACCESS), (
(i) A4 reduce over getattr vs entry test: AssertionError at test_the_entry_module_has_no_dynamic_name_access_but_the_allowlisted_one:6039: assert found == list(ENTRY_DYNAMIC_NAME_ACCESS), (
(i) A5 builtins.globals vs entry test: AssertionError at test_the_entry_module_has_no_dynamic_name_access_but_the_allowlisted_one:6039: assert found == list(ENTRY_DYNAMIC_NAME_ACCESS), (
(i) A6 aliased object.__getattribute__ vs entry test: AssertionError at test_the_entry_module_has_no_dynamic_name_access_but_the_allowlisted_one:6039: assert found == list(ENTRY_DYNAMIC_NAME_ACCESS), (
(i) control: N2 bytes key decoded vs 44-17 reference test: returned
(i) control: N3 binary concatenation vs 44-17 reference test: returned
(i) control: N4 exec of a literal vs 44-17 reference test: returned
(i) control: N5 lower-cased key vs 44-17 reference test: returned
(i) control: N6 f-string key vs 44-17 reference test: returned
(ii) S4 bytes-decoded getattr vs sweep: AssertionError at test_no_other_src_module_has_unlisted_dynamic_name_access:6063: assert found == list(SRC_DYNAMIC_NAME_ACCESS), (
(ii) S5 dunder dict with computed key vs sweep: AssertionError at test_no_other_src_module_has_unlisted_dynamic_name_access:6063: assert found == list(SRC_DYNAMIC_NAME_ACCESS), (
(ii) S6 vars with computed key vs sweep: AssertionError at test_no_other_src_module_has_unlisted_dynamic_name_access:6063: assert found == list(SRC_DYNAMIC_NAME_ACCESS), (
(ii) S7 object.__getattribute__ vs sweep: AssertionError at test_no_other_src_module_has_unlisted_dynamic_name_access:6063: assert found == list(SRC_DYNAMIC_NAME_ACCESS), (
(ii) S8 attrgetter vs sweep: AssertionError at test_no_other_src_module_has_unlisted_dynamic_name_access:6063: assert found == list(SRC_DYNAMIC_NAME_ACCESS), (
(ii) control: S4 bytes-decoded getattr vs 44-17 sweep: returned
(ii) control: S5 dunder dict with computed key vs 44-17 sweep: returned
(iii) entry allowlist emptied: AssertionError at test_the_entry_module_has_no_dynamic_name_access_but_the_allowlisted_one:6039: assert found == list(ENTRY_DYNAMIC_NAME_ACCESS), (
(iii) src allowlist short by one: AssertionError at test_no_other_src_module_has_unlisted_dynamic_name_access:6063: assert found == list(SRC_DYNAMIC_NAME_ACCESS), (
restored: entry test: returned
restored: sweep: returned
tracked files untouched: True
read_text restored: True
RED VERDICT: PASS 31/31
```

### Runs (Task 2)

| File | Summary line |
|------|--------------|
| `$SP/44-18-s9-2.txt` (S9 sweep node) | `1 passed in 23.03s` |
| `$SP/44-18-cm-2.txt` (crash matrix alone) | `372 passed in 168.52s (0:02:48)` |
| `$SP/44-18-ll-2-pre.txt` (line-length regression, before commit B) | `8 passed in 2.45s` |
| `$SP/44-18-ll-2.txt` (line-length regression, after commit B) | `8 passed in 2.28s` |

In `tests/suite_estimates.json`, only the crash-matrix entry was refreshed, to `168.52` /
`"372 passed in 168.52s"`.

## Task 3: commit C `c2decfedab`

Appended under the banner "Gap closure 44-18: the next invocation's case tree for rows 1-44
(R44-66)": `drive_row_with_the_next_tree_checked`,
`drive_recovery_row_with_the_next_tree_checked` and `drive_verify_row_with_the_next_tree_checked`,
then 44 test nodes (24 + 16 + 4).

### RED (Task 3), `$SP/44-18-red-3.txt`, verbatim

```
entry module: C:\temp\standars\hayes-verify\src\hayes_verify\run_service_entry.py
(i) stray file in the next invocation, row 2: AssertionError at drive_row_with_the_next_tree_checked:6119: assert _next_tree_changes(before_next, after_next) == []
(i) stray file in the next invocation, row 25: AssertionError at drive_recovery_row_with_the_next_tree_checked:6195: assert _next_tree_changes(before_next, after_next) == []
(i) stray file in the next invocation, row 41: AssertionError at drive_verify_row_with_the_next_tree_checked:6261: assert _next_tree_changes(before_next, after_next) == []
(ii) empty directory in the next invocation, row 2: AssertionError at drive_row_with_the_next_tree_checked:6119: assert _next_tree_changes(before_next, after_next) == []
(ii) empty directory in the next invocation, row 25: AssertionError at drive_recovery_row_with_the_next_tree_checked:6195: assert _next_tree_changes(before_next, after_next) == []
(ii) empty directory in the next invocation, row 41: AssertionError at drive_verify_row_with_the_next_tree_checked:6261: assert _next_tree_changes(before_next, after_next) == []
(iii) pristine stray, seal row 45: AssertionError at drive_seal_row_with_the_next_tree_checked:5635: assert before_next == PRISTINE_CASE_TREE
(iii) pristine stray, row 2: AssertionError at drive_row_with_the_next_tree_checked:6107: assert before_next == PRISTINE_CASE_TREE
(iii) pristine stray, row 25: AssertionError at drive_recovery_row_with_the_next_tree_checked:6181: assert before_next == PRISTINE_CASE_TREE
(iii) pristine stray, row 41: AssertionError at drive_verify_row_with_the_next_tree_checked:6248: assert before_next == PRISTINE_CASE_TREE
(i) control: stray file vs test_crash_matrix_rows row 2: returned
(i) control: stray file vs test_recovery_matrix_rows row 25: returned
(i) control: stray file vs test_verify_matrix_rows row 41: returned
(iii) control: pristine stray vs test_seal_matrix_rows row 45: returned
(iii) control: pristine stray vs test_crash_matrix_rows row 2: returned
(iii) control: pristine stray vs test_recovery_matrix_rows row 25: returned
(iii) control: pristine stray vs test_verify_matrix_rows row 41: returned
restored: row 2: returned
restored: row 25: returned
restored: row 41: returned
restored: seal row 45: returned
tracked files untouched: True
originals restored: True
scratch stores left: []
RED VERDICT: PASS 21/21
```

### Copy check after Task 3, verbatim

```
COPY drive_seal_row: SAME
COPY drive_row: SAME
COPY drive_recovery_row: SAME
COPY drive_verify_row: SAME
COPY CHECK NEGATIVE CONTROL: DIFFERS
COPY CHECK: PASS 4/4
```

### Runs (Task 3)

| File | Summary line |
|------|--------------|
| `$SP/44-18-s9-3.txt` (S9 sweep node) | `1 passed in 24.29s` |
| `$SP/44-18-cm-3.txt` (crash matrix alone) | `416 passed in 188.17s (0:03:08)` |
| `$SP/44-18-ll-3-pre.txt` (line-length regression, before commit C) | `8 passed in 2.37s` |
| `$SP/44-18-ll-3.txt` (line-length regression, after commit C) | `8 passed in 2.29s` |

In `tests/suite_estimates.json`, only the crash-matrix entry was refreshed, to `188.17` /
`"416 passed in 188.17s"`. `tests/suite_shards.json` was not edited.

## Task 4: gates

No repository file was edited between the start of gate (a) and the end of the shard script.
Before each launch, venv python processes read `0`.

| Gate | File | Summary line |
|------|------|--------------|
| (a) phase subset, exactly 44-17's gate (a) | `$SP/44-18-gate-a.txt` | `1062 passed in 512.56s (0:08:32)` |
| consumption-record file, after (a) | `$SP/44-18-cr.txt` | `25 passed in 40.11s` |
| purity node | `$SP/44-18-purity.txt` | `1 passed in 0.10s` |

- Gate (a) matches the pre-registered **1062 passed** (945 + 71 + 2 + 44), with 0 failed and 0
  errors.
- (b) `git -C C:/temp/standars/hayes-verify diff --quiet -- pyproject.toml src contracts .gitignore
  schemas; echo EXIT=$?` printed `EXIT=0`.
- (c) `$SP/44-18-shard.txt`, verbatim:

  ```
anchor: 424281070e shard-6 measured 1957.07 crash-matrix estimate then 33.63 runs 194.74 168.52 188.17 max 194.74 projected 2118.18
suite_shards.json shard-6 2923.06 predates the crash matrix and is not used
SHARD CEILING: PASS
  ```

  `44-17-shard-ceiling.py`'s sha256 after the gates: `5001b27ed12273a1400e1d2a3ee76fdae7d84202745f043a7127cc3ba506c7fb` (unchanged).
  `test_every_measured_shard_is_under_the_sixty_minute_ceiling` reads recorded figures only; R44-64's
  governed full suite is the real measurement.
- The porcelain after the gates read `268`.

## Threat register

- T-44-84: the chain and import-pins lines run in every node of the fresh (20) and extra (22)
  state-checked row tests and the entitlement test (9), all passing in `$SP/44-18-cm-3.txt` and
  gate (a). Red-1 legs (i)-(iv) and (xi-a)-(xi-c) show them live; leg (i)'s and (xi)'s controls
  reproduce KR44-01 and W2 against 44-17's unchanged row test.
- T-44-84b: red-1 legs (ii) (pin set in place) and (v) K10 fail at the chain line; leg (iv) shows
  the test-time chain line live.
- T-44-85: red-1 legs (v) K9 and the content plant fail at the state line; leg (vii) shows the
  reach pin test live. The three (v) controls return against 44-17's row 79.
- T-44-85b: red-1 leg (vi) fails at the post-undo line; its control returns against 44-17's row 87.
- T-44-86: red-1 leg (viii) fails at the directory line (K6 and `evidence/` removed); the K6
  control returns against 44-17's row 83.
- T-44-87: red-1 leg (ix) fails at the recorded line (with `_tree_change_problems` stubbed) and at
  the case-files line (a missing start file).
- T-44-91: red-1 leg (x) fails at the next-tree line on extra row 83 (twice), seal row 45 and
  fresh row 79; its two controls return.
- T-44-92: red-3 legs (i) and (ii) fail at the next-tree line of each Task 3 driver on rows 2, 25
  and 41; the three controls return against the existing row tests.
- T-44-93: red-3 leg (iii) fails at the pristine line of all four checked drivers (rows 45, 2, 25,
  41); the four controls return against the existing row tests.
- T-44-88: red-2 legs (i)-(iii) fail at the entry allowlist line or the sweep line; the seven
  controls return against 44-17's reference test and sweep.
- T-44-89: `SHARD CEILING: PASS` (above), on figures read from git and asserted.
  `test_the_estimates_file_is_closed_and_each_seconds_matches_its_summary_line` is in gate (a).
- T-44-90: this SUMMARY carries the KR44-07 and KR44-08 corrections of record above.
- T-44-83: `test_sc5_is_not_met_for_rows_84_and_85_under_r44_56` passes in gate (a), and this
  SUMMARY states SC5 not met for rows 84-85 under R44-56 and R44-63.
- T-44-74: the three RED scripts judge themselves against literal `EXPECTED` tables and print
  `RED VERDICT: PASS 46/46`, `RED VERDICT: PASS 31/31` and `RED VERDICT: PASS 21/21`. Every disarm
  was held on a second `pytest.MonkeyPatch()` the test never saw; each prints tracked files
  untouched `True`.
- T-44-54c: see the append-only checks and both copy checks above, and `44-17-shard-ceiling.py`'s
  unchanged sha256.
- T-44-44f: the S9 node passed after each edit, and the whole consumption-record file passed.
- T-44-32g: covered by gate (a).
- T-44-31g: `EXIT=0`.
- T-44-20: each RED script printed
  `entry module: C:\temp\standars\hayes-verify\src\hayes_verify\run_service_entry.py`, and the
  purity node passed.
- T-44-21: porcelain read 268 after each commit and after the gates.

## Deviations from Plan

No pre-registered count differed, and no S15 trigger fired. These are minor departures; none of
them changes an existing line.

1. **Helper shape.** `_bound_chain_globals_derived` and `_run_service_reach_names` each define the
   probe's `_is_hayes` check as a nested function (with `type(entry)` as the module type) rather
   than as a new module-level helper, so no module-level name is added beyond the plan's list.
   `_bound_files_match_import_pins` writes the probe's compound `or` as two `if` statements, with
   the same result.
2. **Content lookup.** `_module_state_changes` reads each snapshotted container's live value
   through `vars(sys.modules[name])`; for the 16 reached modules that is the same module object
   `RUN_SERVICE_REACH` holds.
3. **Multi-line allowlist asserts.** The two KR44-02 assertions carry a two-element message tuple,
   so `ruff format` spreads each over four lines. Each assert's first line begins with the prefix
   its RED `EXPECTED` entry names, and the traceback reports that first line (red-2).
4. **Extra runs.** Before the Task 1 RED, the 71 new Task 1 nodes were run alone once
   (`$SP/44-18-quick-1.txt`: `71 passed, 299 deselected in 17.76s`), and before the Task 2 RED the
   two new Task 2 nodes (`2 passed, 370 deselected in 1.02s`). Both are scratch evidence, not
   gates.
5. **Extra scratch files** the plan does not name: `$SP/44-18-append-1.txt`, `-append-2.txt`,
   `-append-3.txt`, `$SP/44-18-build.py`, `$SP/44-18-estimates.py`, `$SP/44-18-postcommit.sh`,
   `$SP/44-18-quick-1.txt` and `$SP/44-18-SUMMARY-draft.md`. All are outside the repository.

## Known Stubs

None.

## Self-Check

Before this SUMMARY's commit:
- `git rev-list HEAD | grep -cx` found the full shas of `3e376c09d7`, `feacb84adb` and
  `c2decfedab`;
- the eleven new test functions (117 nodes) are in the tree and passed in gate (a);
- the scratch evidence files named above exist in `$SP`.

## Self-Check: PASSED
