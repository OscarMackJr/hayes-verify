---
phase: 44-idempotency-single-use-resume-crash-matrix
plan: 20
subsystem: run-service tests
tags: [gap-closure, SC5, IDEM-06, IDEM-03, R44-75, R44-76, R44-77, R44-79, R44-80, R44-81, R44-82, R44-83, R44-84, R44-56, test-only]
requires: ["44-19"]
provides:
  - "tests/test_run_service_crash_matrix.py::test_the_entry_module_never_stores_through_its_namespace"
  - "tests/test_run_service_crash_matrix.py::test_each_check_table_is_bound_once_counting_namespace_stores"
  - "tests/test_run_service_crash_matrix.py::test_the_entry_module_has_no_dynamic_resolution_reach"
  - "tests/test_run_service_crash_matrix.py::test_no_tracked_src_module_has_dynamic_resolution_reach"
  - "tests/test_run_service_crash_matrix.py::test_no_other_tracked_src_module_rebinds_an_entry_global"
  - "tests/test_run_service_crash_matrix.py::test_the_run_service_import_closure_holds_only_tracked_src"
  - "tests/test_run_service_crash_matrix.py::test_the_bound_file_chain_is_pinned_at_import_with_the_import_time_path_class"
  - "tests/test_run_service_crash_matrix.py::test_the_tracked_run_service_files_are_pinned"
  - "tests/test_run_service_crash_matrix.py::test_the_next_publishes_tables_equal_their_source_literals"
  - "tests/test_run_service_crash_matrix.py::test_the_next_publishes_tables_are_used_only_at_the_pinned_sites"
  - "tests/test_run_service_crash_matrix.py::test_the_next_publishes_pin_fires_on_a_phantom_keyed_on_the_residue (8)"
  - "tests/test_run_service_crash_matrix.py::test_the_row_checks_alone_stay_blind_to_the_residue_keyed_phantom (8)"
  - "tests/test_run_service_crash_matrix.py::test_the_enumeration_pins_and_the_independent_tree_reader_hold"
  - "tests/test_run_service_crash_matrix.py::test_verify_matrix_rows_with_enumeration_and_the_case_tree_checked (4)"
  - "tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_enumeration_and_the_case_tree_checked (18)"
  - "tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked (20)"
  - "tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked (22)"
  - "tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked (24)"
  - "tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_enumeration_and_the_case_tree_checked (16)"
  - "tests/test_run_service_crash_matrix.py::test_the_head_src_listing_runs_only_git_ls_tree"
  - "tests/test_run_service_crash_matrix.py::test_every_swept_src_file_matches_its_head_blob"
affects:
  - tests/test_run_service_crash_matrix.py
  - tests/suite_estimates.json
key-files:
  modified:
    - tests/test_run_service_crash_matrix.py
    - tests/suite_estimates.json
decisions: []
metrics:
  tasks: 6
  completed: 2026-10-30
---

# Phase 44 Plan 20: MR44-01..03, MR44-05..08, R44-81 and the R44-76/R44-79/R44-80 edits (summary)

R44-75 (MR44-01, MR44-02, MR44-03), R44-77 (MR44-05, MR44-06, MR44-07, MR44-08), R44-81 (the
cross-module rebinding sweep), R44-76 and R44-79 (tracked-only listings) and R44-80 (the HEAD-blob
check) are carried out test-only. Commits A, B and C are additive; commits D and E are the two
non-additive commits R44-76/R44-79 and R44-80 permit. No src file was edited. Nothing in this plan
is a ruling.

**SC5 not met for rows 84-85 under R44-56**; a new ruling is needed before re-verification. Row 86
stays under R44-13. T-44-53c, T-44-55c, T-44-59c and T-44-66 remain unruled. The one accepted item
is the open-ended dynamic-resolution class, accepted under R44-82 by the developer.

The full suite was not run by this plan (R44-78). Neither the review round, 44-SECURITY.md (R44-55)
nor the re-verification has been done by it.

## Record

- N0 = 268. P = `f0a07eaabf45f2cf959977cea628a764a08742fb` (parent `734e301384`).
- Commit A `6e5e22407686aa29847c1c866820698e37984b71`: `2 2 tests/suite_estimates.json`,
  `513 0 tests/test_run_service_crash_matrix.py`; one hunk; P's bytes (sha256
  `91cbb22750060861cbad09df7612022e30164bf75acba83200d26f4a6be14750`) a raw-byte prefix.
- Commit B `9e7c4211c14457e3cf99da537e1d25d2c9da5752`: `2 2` estimates, `220 0` crash matrix; one
  hunk; A a raw-byte prefix.
- Commit C `345e9d006064131863c82c02a7cb1bbd35b7984d`: `2 2` estimates, `364 0` crash matrix; one
  hunk; B a raw-byte prefix; `HEAD~3` was P and a byte prefix of C.
- Commit D `309e8822d4a12a80ce17bd2d9078c45fbf4d84ac`: `5 5 tests/test_run_service_crash_matrix.py`,
  five hunks (old starts 4980, 5172, 5180, 6054, 6472), base C.
- Rulings commit `a72f58364a08475e0e25d255508ac206e11fa391` (orchestrator, R44-83 and R44-84, only
  `44-RULINGS-REVIEW.md`); `git diff --quiet 309e8822d4 a72f58364a -- tests` exits 0.
- Commit E `a3c2c02609442bf42c320b7930be320988b89ece`: `2 2 tests/suite_estimates.json`,
  `97 2 tests/test_run_service_crash_matrix.py` (N = 95), two hunks (`-6528,2 +6528,2` and the
  appended block), base D's crash-matrix bytes (its parent is the rulings commit; see Deviations).
- The SUMMARY commit follows, alone.
- `git diff P HEAD -- tests/test_run_service_crash_matrix.py | grep "^-[^-]"` lists exactly the
  seven named lines (count 7).
- Porcelain 268 after every commit and after the gates. Hook tokens, `evaluator_registry`,
  `evaluator_families` and `with .* as monkeypatch` count 0 in the crash matrix after every commit.

### Summary lines, verbatim

- cm-1 (Task 1): `550 passed in 262.44s (0:04:22)`
- cm-2 (Task 2): `568 passed in 223.97s (0:03:43)`
- cm-3 (Task 3): `673 passed in 247.86s (0:04:07)`
- cm-4 (Task 4): `673 passed in 258.30s (0:04:18)`
- cm-5 (Task 5): `675 passed in 244.72s (0:04:04)`
- gate (a): `1321 passed in 607.71s (0:10:07)` (0 failed, 0 errors)
- `tests/test_demo1b_consumption_record.py`: `25 passed in 47.40s`
- purity node: `1 passed in 0.11s`; offline node (Task 6): `1 passed in 0.52s`; offline-1
  `1 passed in 0.46s`; offline-5a `1 passed in 0.46s`
- S9 node: s9-1 `1 passed in 36.47s`, s9-2 `1 passed in 19.59s`, s9-3 `1 passed in 19.55s`, s9-4
  `1 passed in 24.94s`, s9-5 `1 passed in 25.53s`
- line-length regression: `8 passed` at every ll-1..ll-5 pre and post point
- frozen-path diff (Task 6 (b)): `EXIT=0`

### Verdicts

- `RED VERDICT: PASS 56/56` (red-1), `RED VERDICT: PASS 22/22` (red-2), `RED VERDICT: PASS 37/37`
  (red-3), `RED VERDICT: PASS 13/13` (red-4), `RED VERDICT: PASS 9/9` (red-5); each also printed
  `tracked files untouched: True`, `read_text restored: True`, `stores left: []` and
  `originals restored: True`; red-3 printed `class state changes vs script start: []`.
- `EDIT CHECK BASE: 345e9d006064131863c82c02a7cb1bbd35b7984d` and
  `EDIT CHECK D: PASS removed 5 added 5 hunks 5` (before the commit and `--committed`).
- `EDIT CHECK BASE: 309e8822d4a12a80ce17bd2d9078c45fbf4d84ac`,
  `EDIT CHECK RULING PARENT: a72f58364a08475e0e25d255508ac206e11fa391 (tests equal to base: True)`
  and `EDIT CHECK E: PASS removed 2 added 97 hunks 2 (pin 2, appended 95)`.
- Clean checkout after A: `CLEAN CHECKOUT EQUIVALENT: PASS 8/8`,
  `44-17 SEAL SWEEP READS UNTRACKED: 11`, `RUN-SERVICE GLOBS ON DISK: 4`.
- Clean checkout after D (`--after-edit`): `CLEAN CHECKOUT EQUIVALENT: PASS 12/12`,
  `44-17 SEAL SWEEP READS UNTRACKED: 0`, `RUN-SERVICE GLOBS ON DISK: 0`.
- Clean checkout after E and in Task 6 (`--final`): `CLEAN CHECKOUT EQUIVALENT: PASS 15/15`,
  `44-17 SEAL SWEEP READS UNTRACKED: 0`, `RUN-SERVICE GLOBS ON DISK: 0`.
- Every clean-checkout run: `LS-FILES EQUALS LS-TREE: True (82 = 82)`,
  `SRC WORKTREE EQUALS HEAD: True`, `SRC INDEX EQUALS HEAD: True`.
- Shard script, verbatim:
  - `anchor: 424281070e shard-6 measured 1957.07 crash-matrix estimate then 33.63 runs 262.44 223.97 247.86 258.30 244.72 max 262.44 projected 2185.88`
  - `suite_shards.json shard-6 2923.06 predates the crash matrix and is not used`
  - `SHARD CEILING: PASS`
- The five scratch files of the plan's Baseline still have their recorded sha256.

The per-leg RED outputs and the clean-checkout outputs are reproduced verbatim at the end.

## What each finding's fix is

- **MR44-01** is fixed by `test_the_entry_module_never_stores_through_its_namespace` and
  `test_each_check_table_is_bound_once_counting_namespace_stores`, and **R44-81's** cross-module
  spelling by `test_no_other_tracked_src_module_rebinds_an_entry_global`. **T-44-97 correction of record:**
  44-19 marked "a rebinding of one of its tables" mitigated; a constant-keyed `globals()`
  store (M1) passed every static test until this plan. `globals().update` with a keyword is caught
  by the namespace test only.
- **MR44-02** is fixed by `_resolution_reach` and its two tests. **T-44-96 correction of record:**
  44-19's T-44-96 and its T-44-88 correction said the builtins reached through `sys.modules` or a
  `"builtins"` string were covered; M6 and M2 passed until this plan. The open-ended
  dynamic-resolution class (pickle, string.Formatter, operator.attrgetter, functools, gc, ctypes, and strings built other than by `+` of literals) is accepted under R44-82, by the developer; it is the only accepted item.
- **MR44-03** is fixed by `_enumeration_problems`, `_independent_case_tree`, the new hook
  (`_unfault_check_enumeration_then_restore`) and the successors of rows 1-104. **T-44-100 correction of record:**
  44-19's residue "below open and stat" omitted enumeration; a leaked
  `os.scandir` or `WindowsPath.rglob` filter blinded the pristine, next-tree and post-undo lines
  until this plan.
- **MR44-04, R44-76 and R44-79:** 44-17's seal sweep, the three sibling checks and the wide snapshot
  test read tracked files only (`44-17 SEAL SWEEP READS UNTRACKED: 0`, `RUN-SERVICE GLOBS ON DISK:
  0`); their subset lines hold by construction and `test_the_tracked_run_service_files_are_pinned`
  carries the independent pin; the edited tests' docstrings read wider than the code (44-17's
  still says "no `*.py` under `src`").
- **MR44-05 and R44-80:** **T-44-94b correction of record:** R44-72's tracked-only listing gave up
  coverage of untracked importable src and read working-tree bytes of the index's list;
  `test_the_run_service_import_closure_holds_only_tracked_src` shows the import closure (17 pinned
  modules) holds only tracked src, and `test_every_swept_src_file_matches_its_head_blob` shows every
  swept file is its HEAD blob: working-tree bytes compared after CRLF-to-LF normalisation, equivalent to git's autocrlf clean conversion; 0 lone-CR files today; a CRLF-only change is invisible (7 files are CRLF on disk; red-5 leg Y1b returns, as disclosed).
  Standing hazard: the node fails whenever a tracked src file differs from HEAD (an uncommitted TDD
  GREEN step, a Wave 2D edit), so future plans must commit src before running the crash matrix or gate (a).
  44-19's pin docstring ("`subprocess` is imported and used in this file only inside
  `_tracked_src_python_files`") now reads narrower than the code.
- **MR44-06:** 44-19's commit D line is unchanged; its import-time companion is
  `test_the_bound_file_chain_is_pinned_at_import_with_the_import_time_path_class` (red-1 P1 fails it
  while 44-18's chain test returns; P2 fails it at the `os.name` agreement line).
- **MR44-07:** the tables are frozen from source (`NEXT_PUBLISHES_FROZEN`), compared with their
  literals, and their uses pinned (14 sites); the new row checks use the frozen copies; 44-19's
  successors still read the live tables (a mutation that runs after the literal test and spells
  the table without its name reaches only those).
- **MR44-08:** **T-44-103 correction of record:** 44-19's
  `test_the_next_publishes_pin_fires_on_a_residue_keyed_phantom` is keyed on the invocation count and
  asserts the row check's blindness; the residue-keyed control is
  `test_the_next_publishes_pin_fires_on_a_phantom_keyed_on_the_residue`, and the blindness is the
  named pin `test_the_row_checks_alone_stay_blind_to_the_residue_keyed_phantom`.

## Planner's readings (repeated; not rulings)

1. MR44-01: `_namespace_stores` flags subscript stores/deletes through a namespace call or alias
   (any key), any attribute of one, every alias, every `global`; the table test counts per table.
2. MR44-02 and R44-82: five spellings (imports of inspect/pkgutil/pydoc, six callables,
   literal-name dynamic calls, strings containing `builtins` or `hayes_verify.run_service_entry`,
   docstrings excluded); the open-ended remainder has no rule (R44-82).
3. R44-80: `_tracked_src_python_files` and `TRACKED_SRC_LISTING_BODY` not edited; a new pinned
   `_head_src_python_blobs` helper; only lines 6528-6529 of 44-19's pin changed.
4. R44-81: entry aliases to a fixed point; dotted base counts; `__setattr__`/`__delattr__` and
   `run_service_entry` strings flagged.
5. MR44-05: static closure only; dynamic imports are pinned by `TRACKED_SRC_DYNAMIC_NAME_ACCESS`.
6. MR44-06: commit D line repeated beside the import-time comparisons, not edited.
7. MR44-07: frozen copies by `ast.literal_eval` of source, `types.MappingProxyType` of tuples.
8. MR44-08: the plant fires once, in the next invocation, on every `PHANTOM_ROWS` row.
9. MR44-03: `_case_tree_entries` not edited; residual: a change written and removed within one
   invocation, C code and the interpreter.
10. R44-76/R44-79: after D each sibling set and scanned set share one tracked listing.

## Rulings applied during execution

- **R44-83** ("Expect 1; continue"): Task 4's acceptance `grep -c 'rglob("\*.py")'` (comments
  removed) reads **1**, not the plan's `0`; the one match is crash matrix line 8014,
  `on_disk = {path.resolve() for path in (entry_tests.REPO_ROOT / "src").rglob("*.py")}`, which
  Task 1 step 5 prescribes (the closure test's names-only observation). Corrected count recorded
  here, citing R44-83. 44-17's `sorted(source_root.rglob("*.py"))` loop is gone.
- **R44-84** ("Leave unformatted"): after commit D, `ruff format --check` on the crash matrix
  reports one reformat at lines 4978-4981 (the `files = {...}` comprehension in
  `test_the_wide_fault_snapshot_covers_every_run_service_module` would collapse to one line because
  the R44-79 edit shortened line 4980). No format change was made, citing R44-84. It is the only
  location `ruff format --check` reports after commit E; `ruff check` passes and the line-length
  regression reads 8 passed.

## Deviations from Plan

All are scratch-only; no committed byte depends on them.

1. **Execution paused after commit D** for the R44-83/R44-84 question (the executor stopped on
   the rglob count; the orchestrator recorded the rulings in `a72f58364a`).
2. **Commit E's parent is the rulings commit**, not D. The crash matrix and estimates are
   byte-identical between D and `a72f58364a`. `$SP/44-20-edit-check.py` gained a
   `--ruling-parent` option for `--committed`: it asserts `HEAD~1` is `a72f58364a`, `HEAD~2` is D
   and the `tests` diff between them is empty, instead of `HEAD~1 == base`; the diff is still
   taken against base D. Commit E's own numstat (`97 2`, two hunks) is judged against its parent,
   which has D's crash-matrix bytes. The `git diff P HEAD` count of 7 removed lines is unaffected
   (the rulings commit touches no test).
3. `$SP/44-20-shard-ceiling.py` was produced from `44-19-shard-ceiling.py` by a text substitution
   script (the five cm file names and the runs line), not typed with the Write tool. Its
   `git diff --name-only 424281070e HEAD -- tests src pyproject.toml` assertion holds unchanged
   (the rulings commit is under `.planning/`).
4. red-1 ran R1 and R2 last (their in-memory closure walk reaches the untracked package); red-3,
   red-4 and red-5 ran in the foreground with a timeout (each under one minute).
5. `$SP/44-20-clean-checkout.py` also folds the ls-tree, worktree, index and restore lines into its
   PASS condition. It records reads through `Path.read_text` only, so the HEAD-blob node shows
   `read 0` (it reads bytes).
6. The verbatim RED and clean-checkout outputs below were appended to this file by a byte-level
   scratch script from the `$SP` output files (UTF-8, LF), after this file was written with the
   Write tool.

## Known Stubs

None.

## Self-Check: PASSED

All six commits exist (A-E above and the rulings commit); the two modified files exist; every
pre-registered count matched except the R44-83 grep count, now ruled.

## Verbatim outputs

### `44-20-red-1.txt`

```text
entry module: C:\temp\standars\hayes-verify\src\hayes_verify\run_service_entry.py
LEG M1 vs test_the_entry_module_never_stores_through_its_namespace: AssertionError at test_the_entry_module_never_stores_through_its_namespace: assert found == list(ENTRY_NAMESPACE_STORES), (; fired ['read'] (0.0s)
LEG M1b vs test_the_entry_module_never_stores_through_its_namespace: AssertionError at test_the_entry_module_never_stores_through_its_namespace: assert found == list(ENTRY_NAMESPACE_STORES), (; fired ['read'] (0.0s)
LEG M1c vs test_the_entry_module_never_stores_through_its_namespace: AssertionError at test_the_entry_module_never_stores_through_its_namespace: assert found == list(ENTRY_NAMESPACE_STORES), (; fired ['read'] (0.0s)
LEG G vs test_the_entry_module_never_stores_through_its_namespace: AssertionError at test_the_entry_module_never_stores_through_its_namespace: assert found == list(ENTRY_NAMESPACE_STORES), (; fired ['read'] (0.0s)
LEG M1 vs test_each_check_table_is_bound_once_counting_namespace_stores: AssertionError at test_each_check_table_is_bound_once_counting_namespace_stores: assert bindings == {name: 1 for name in CHECK_TABLE_PREDICATES}, bindings; fired ['read'] (0.0s)
LEG M1b vs test_each_check_table_is_bound_once_counting_namespace_stores: AssertionError at test_each_check_table_is_bound_once_counting_namespace_stores: assert bindings == {name: 1 for name in CHECK_TABLE_PREDICATES}, bindings; fired ['read'] (0.0s)
LEG G vs test_each_check_table_is_bound_once_counting_namespace_stores: AssertionError at test_each_check_table_is_bound_once_counting_namespace_stores: assert declarations == {name: 0 for name in CHECK_TABLE_PREDICATES}, declarations; fired ['read'] (0.0s)
LEG M2 vs test_the_entry_module_has_no_dynamic_resolution_reach: AssertionError at test_the_entry_module_has_no_dynamic_resolution_reach: assert found == list(ENTRY_RESOLUTION_REACH), (; fired ['read'] (0.0s)
LEG M3 vs test_the_entry_module_has_no_dynamic_resolution_reach: AssertionError at test_the_entry_module_has_no_dynamic_resolution_reach: assert found == list(ENTRY_RESOLUTION_REACH), (; fired ['read'] (0.0s)
LEG M4 vs test_the_entry_module_has_no_dynamic_resolution_reach: AssertionError at test_the_entry_module_has_no_dynamic_resolution_reach: assert found == list(ENTRY_RESOLUTION_REACH), (; fired ['read'] (0.0s)
LEG M6 vs test_the_entry_module_has_no_dynamic_resolution_reach: AssertionError at test_the_entry_module_has_no_dynamic_resolution_reach: assert found == list(ENTRY_RESOLUTION_REACH), (; fired ['read'] (0.0s)
LEG M5 vs test_no_tracked_src_module_has_dynamic_resolution_reach: AssertionError at test_no_tracked_src_module_has_dynamic_resolution_reach: assert found == list(TRACKED_SRC_RESOLUTION_REACH), (; fired ['read'] (0.6s)
LEG X1 vs test_no_other_tracked_src_module_rebinds_an_entry_global: AssertionError at test_no_other_tracked_src_module_rebinds_an_entry_global: assert found == list(TRACKED_SRC_ENTRY_REBINDING), (; fired ['read'] (0.7s)
LEG X2 vs test_no_other_tracked_src_module_rebinds_an_entry_global: AssertionError at test_no_other_tracked_src_module_rebinds_an_entry_global: assert found == list(TRACKED_SRC_ENTRY_REBINDING), (; fired ['read'] (0.8s)
LEG X3 vs test_no_other_tracked_src_module_rebinds_an_entry_global: AssertionError at test_no_other_tracked_src_module_rebinds_an_entry_global: assert found == list(TRACKED_SRC_ENTRY_REBINDING), (; fired ['read'] (0.8s)
LEG X4 vs test_no_other_tracked_src_module_rebinds_an_entry_global: AssertionError at test_no_other_tracked_src_module_rebinds_an_entry_global: assert found == list(TRACKED_SRC_ENTRY_REBINDING), (; fired ['read'] (0.8s)
LEG X5 vs test_no_other_tracked_src_module_rebinds_an_entry_global: AssertionError at test_no_other_tracked_src_module_rebinds_an_entry_global: assert found == list(TRACKED_SRC_ENTRY_REBINDING), (; fired ['read'] (0.7s)
LEG X6 vs test_no_other_tracked_src_module_rebinds_an_entry_global: AssertionError at test_no_other_tracked_src_module_rebinds_an_entry_global: assert found == list(TRACKED_SRC_ENTRY_REBINDING), (; fired ['read'] (0.7s)
LEG X7 vs test_no_other_tracked_src_module_rebinds_an_entry_global: AssertionError at test_no_other_tracked_src_module_rebinds_an_entry_global: assert found == list(TRACKED_SRC_ENTRY_REBINDING), (; fired ['read'] (0.7s)
LEG X8 vs test_no_other_tracked_src_module_rebinds_an_entry_global: AssertionError at test_no_other_tracked_src_module_rebinds_an_entry_global: assert found == list(TRACKED_SRC_ENTRY_REBINDING), (; fired ['read'] (0.7s)
LEG P1 vs test_the_bound_file_chain_is_pinned_at_import_with_the_import_time_path_class: AssertionError at test_the_bound_file_chain_is_pinned_at_import_with_the_import_time_path_class: assert type(Path()) is PATH_CLASS; fired ['subclass'] (0.0s)
LEG P2 vs test_the_bound_file_chain_is_pinned_at_import_with_the_import_time_path_class: AssertionError at test_the_bound_file_chain_is_pinned_at_import_with_the_import_time_path_class: assert (os.name == "nt") is (sys.platform == "win32"); fired ['linux'] (0.0s)
LEG K vs test_the_tracked_run_service_files_are_pinned: AssertionError at test_the_tracked_run_service_files_are_pinned: assert names == list(TRACKED_RUN_SERVICE_FILES); fired ['no terminal'] (0.0s)
LEG E1-pre vs test_no_other_src_module_refers_to_the_seal: AssertionError at test_no_other_src_module_refers_to_the_seal: assert references == []; fired ['read'] (0.4s)
LEG E3-pre vs test_no_other_src_module_refers_to_the_seal: AssertionError at test_no_other_src_module_refers_to_the_seal: assert siblings and siblings <= set(scanned), sorted(siblings - set(scanned)); fired ['sibling'] (0.4s)
LEG E3-pre vs test_no_other_src_module_has_unlisted_dynamic_name_access: AssertionError at test_no_other_src_module_has_unlisted_dynamic_name_access: assert siblings and siblings <= set(scanned), sorted(siblings - set(scanned)); fired ['sibling'] (0.7s)
LEG E3-pre vs test_no_tracked_src_module_has_unlisted_dynamic_name_access: AssertionError at test_no_tracked_src_module_has_unlisted_dynamic_name_access: assert siblings and siblings <= set(resolved), sorted(siblings - set(resolved)); fired ['sibling'] (0.0s)
LEG M1 vs test_every_first_refusal_call_names_a_pinned_check_table: returned; fired ['read'] (0.0s)
LEG M2 vs test_the_entry_module_reaches_the_builtins_only_at_the_allowlisted_sites: returned; fired ['read'] (0.0s)
LEG M3 vs test_the_entry_module_reaches_the_builtins_only_at_the_allowlisted_sites: returned; fired ['read'] (0.0s)
LEG M4 vs test_the_entry_module_reaches_the_builtins_only_at_the_allowlisted_sites: returned; fired ['read'] (0.0s)
LEG M6 vs test_the_entry_module_reaches_the_builtins_only_at_the_allowlisted_sites: returned; fired ['read'] (0.0s)
LEG M5 vs test_no_tracked_src_module_reaches_the_builtins_unlisted: returned; fired ['read'] (0.4s)
LEG X1 vs test_no_other_tracked_src_module_reaches_the_entry_first_refusal: returned; fired ['read'] (0.4s)
LEG X1 vs test_no_tracked_src_module_reaches_the_builtins_unlisted: returned; fired ['read'] (0.5s)
LEG X2 vs test_no_other_tracked_src_module_reaches_the_entry_first_refusal: returned; fired ['read'] (0.6s)
LEG X2 vs test_no_tracked_src_module_reaches_the_builtins_unlisted: returned; fired ['read'] (0.4s)
LEG X3 vs test_no_other_tracked_src_module_reaches_the_entry_first_refusal: returned; fired ['read'] (0.4s)
LEG X3 vs test_no_tracked_src_module_reaches_the_builtins_unlisted: returned; fired ['read'] (0.4s)
LEG X6 vs test_no_other_tracked_src_module_reaches_the_entry_first_refusal: returned; fired ['read'] (0.4s)
LEG X6 vs test_no_tracked_src_module_reaches_the_builtins_unlisted: returned; fired ['read'] (0.4s)
LEG X7 vs test_no_other_tracked_src_module_reaches_the_entry_first_refusal: returned; fired ['read'] (0.4s)
LEG X7 vs test_no_tracked_src_module_reaches_the_builtins_unlisted: returned; fired ['read'] (0.4s)
LEG X8 vs test_no_other_tracked_src_module_reaches_the_entry_first_refusal: returned; fired ['read'] (0.4s)
LEG X8 vs test_no_tracked_src_module_reaches_the_builtins_unlisted: returned; fired ['read'] (0.4s)
LEG P1 vs test_the_bound_file_chain_is_pinned_at_import: returned; fired ['subclass'] (0.0s)
LEG restored test_the_entry_module_never_stores_through_its_namespace: returned; fired [] (0.0s)
LEG restored test_each_check_table_is_bound_once_counting_namespace_stores: returned; fired [] (0.0s)
LEG restored test_the_entry_module_has_no_dynamic_resolution_reach: returned; fired [] (0.0s)
LEG restored test_no_tracked_src_module_has_dynamic_resolution_reach: returned; fired [] (0.5s)
LEG restored test_no_other_tracked_src_module_rebinds_an_entry_global: returned; fired [] (0.7s)
LEG restored test_the_run_service_import_closure_holds_only_tracked_src: returned; fired [] (0.1s)
LEG restored test_the_bound_file_chain_is_pinned_at_import_with_the_import_time_path_class: returned; fired [] (0.0s)
LEG restored test_the_tracked_run_service_files_are_pinned: returned; fired [] (0.0s)
LEG R1 vs test_the_run_service_import_closure_holds_only_tracked_src: AssertionError at test_the_run_service_import_closure_holds_only_tracked_src: assert untracked_in_closure == [], (untracked_in_closure, untracked_importable); fired ['read'] (0.1s)
LEG R2 vs test_the_run_service_import_closure_holds_only_tracked_src: AssertionError at test_the_run_service_import_closure_holds_only_tracked_src: assert untracked_in_closure == [], (untracked_in_closure, untracked_importable); fired ['read'] (0.1s)
RED VERDICT: PASS 56/56
tracked files untouched: True
read_text restored: True
stores left: []
originals restored: True
```

### `44-20-red-2.txt`

```text
entry module: C:\temp\standars\hayes-verify\src\hayes_verify\run_service_entry.py
LEG W3b vs test_the_next_publishes_tables_are_used_only_at_the_pinned_sites: AssertionError at test_the_next_publishes_tables_are_used_only_at_the_pinned_sites: assert uses == list(NEXT_PUBLISHES_TABLE_USES), (; fired ['read'] (0.1s)
LEG W3b vs test_the_next_publishes_tables_equal_their_source_literals: returned; fired ['read'] (0.1s)
LEG W3b vs test_the_next_publishes_are_pinned_for_rows_1_to_40: returned; fired ['read'] (0.1s)
LEG W3b-live vs test_the_next_publishes_tables_equal_their_source_literals: AssertionError at test_the_next_publishes_tables_equal_their_source_literals: assert list(live) == [literals[name] for name in NEXT_PUBLISHES_TABLE_NAMES]; fired ['live'] (0.1s)
LEG W3b-live vs test_the_next_publishes_tables_are_used_only_at_the_pinned_sites: returned; fired ['live'] (0.1s)
LEG W3b-live vs test_the_next_publishes_are_pinned_for_rows_1_to_40: returned; fired ['live'] (0.1s)
LEG W3c vs test_the_next_publishes_tables_equal_their_source_literals: AssertionError at test_the_next_publishes_tables_equal_their_source_literals: assert list(live) == [literals[name] for name in NEXT_PUBLISHES_TABLE_NAMES]; fired ['live', 'read'] (0.1s)
LEG W3c vs test_the_next_publishes_tables_are_used_only_at_the_pinned_sites: returned; fired ['live', 'read'] (0.1s)
LEG B2' row 2 vs test_the_next_publishes_pin_fires_on_a_phantom_keyed_on_the_residue: AssertionError at test_the_next_publishes_pin_fires_on_a_phantom_keyed_on_the_residue: assert planted["published"] == list(table[number]) + ["lr44-phantom.json"]; fired ['blinded'] (0.3s)
LEG B2' row 25 vs test_the_next_publishes_pin_fires_on_a_phantom_keyed_on_the_residue: AssertionError at test_the_next_publishes_pin_fires_on_a_phantom_keyed_on_the_residue: assert planted["published"] == list(table[number]) + ["lr44-phantom.json"]; fired ['blinded'] (0.2s)
LEG K0 row 23 vs test_the_next_publishes_pin_fires_on_a_phantom_keyed_on_the_residue: AssertionError at test_the_next_publishes_pin_fires_on_a_phantom_keyed_on_the_residue: assert fired == ["lr44-phantom.json"]; fired [] (0.1s)
LEG S row 2 vs test_the_row_checks_alone_stay_blind_to_the_residue_keyed_phantom: AssertionError at test_the_row_checks_alone_stay_blind_to_the_residue_keyed_phantom: assert problems(row, planted["observed"]) == [], planted["observed"]; fired ['strengthened'] (0.3s)
LEG S row 25 vs test_the_row_checks_alone_stay_blind_to_the_residue_keyed_phantom: AssertionError at test_the_row_checks_alone_stay_blind_to_the_residue_keyed_phantom: assert problems(row, planted["observed"]) == [], planted["observed"]; fired ['strengthened'] (0.2s)
LEG S row 2 vs test_the_next_publishes_pin_fires_on_a_residue_keyed_phantom: AssertionError at test_the_next_publishes_pin_fires_on_a_residue_keyed_phantom: assert problems(row, planted["observed"]) == [], planted["observed"]; fired ['strengthened'] (0.3s)
LEG S row 2 vs test_the_next_publishes_pin_fires_on_a_phantom_keyed_on_the_residue: returned; fired ['strengthened'] (0.6s)
LEG S row 25 vs test_the_next_publishes_pin_fires_on_a_phantom_keyed_on_the_residue: returned; fired ['strengthened'] (0.5s)
LEG restored test_the_next_publishes_tables_equal_their_source_literals: returned; fired [] (0.1s)
LEG restored test_the_next_publishes_tables_are_used_only_at_the_pinned_sites: returned; fired [] (0.1s)
LEG restored row 2 test_the_next_publishes_pin_fires_on_a_phantom_keyed_on_the_residue: returned; fired [] (0.7s)
LEG restored row 2 test_the_row_checks_alone_stay_blind_to_the_residue_keyed_phantom: returned; fired [] (0.4s)
LEG restored row 25 test_the_next_publishes_pin_fires_on_a_phantom_keyed_on_the_residue: returned; fired [] (0.4s)
LEG restored row 25 test_the_row_checks_alone_stay_blind_to_the_residue_keyed_phantom: returned; fired [] (0.2s)
RED VERDICT: PASS 22/22
tracked files untouched: True
read_text restored: True
stores left: []
originals restored: True
```

### `44-20-red-3.txt`

```text
entry module: C:\temp\standars\hayes-verify\src\hayes_verify\run_service_entry.py
LEG B row 2 hide=None vs new: AssertionError at drive_row_with_the_next_tree_checked: assert _next_tree_changes(before_next, after_next) == []; fired ['stray', 'None'] (0.3s)
LEG B row 2 hide=scandir vs new: AssertionError at test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked: assert _enumeration_problems() == []; fired ['stray', 'scandir'] (0.3s)
LEG B row 2 hide=scandir vs 44-19: returned; fired ['stray', 'scandir'] (0.3s)
LEG B row 2 hide=rglob vs new: AssertionError at test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked: assert _enumeration_problems() == []; fired ['stray', 'rglob'] (0.3s)
LEG B row 2 hide=rglob vs 44-19: returned; fired ['stray', 'rglob'] (0.3s)
LEG B row 2 hide=selector vs new: AssertionError at test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked: assert _tree_reader_disagreements(tmp_path) == []; fired ['stray', 'selector'] (0.3s)
LEG B row 2 hide=selector vs 44-19: returned; fired ['stray', 'selector'] (0.3s)
LEG B row 25 hide=None vs new: AssertionError at drive_recovery_row_with_the_next_tree_checked: assert _next_tree_changes(before_next, after_next) == []; fired ['stray', 'None'] (0.2s)
LEG B row 25 hide=scandir vs new: AssertionError at test_recovery_matrix_rows_with_enumeration_and_the_case_tree_checked: assert _enumeration_problems() == []; fired ['stray', 'scandir'] (0.2s)
LEG B row 25 hide=scandir vs 44-19: returned; fired ['stray', 'scandir'] (0.2s)
LEG B row 25 hide=rglob vs new: AssertionError at test_recovery_matrix_rows_with_enumeration_and_the_case_tree_checked: assert _enumeration_problems() == []; fired ['stray', 'rglob'] (0.2s)
LEG B row 25 hide=rglob vs 44-19: returned; fired ['stray', 'rglob'] (0.2s)
LEG B row 25 hide=selector vs new: AssertionError at test_recovery_matrix_rows_with_enumeration_and_the_case_tree_checked: assert _tree_reader_disagreements(tmp_path) == []; fired ['stray', 'selector'] (0.2s)
LEG B row 25 hide=selector vs 44-19: returned; fired ['stray', 'selector'] (0.2s)
LEG B row 87 hide=None vs new: AssertionError at drive_seal_row_with_the_next_tree_checked: assert _next_tree_changes(before_next, after_next) == []; fired ['stray', 'None'] (0.3s)
LEG B row 87 hide=scandir vs new: AssertionError at test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked: assert _enumeration_problems() == []; fired ['stray', 'scandir'] (0.3s)
LEG B row 87 hide=scandir vs 44-19: returned; fired ['stray', 'scandir'] (0.3s)
LEG B row 87 hide=rglob vs new: AssertionError at test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked: assert _enumeration_problems() == []; fired ['stray', 'rglob'] (0.3s)
LEG B row 87 hide=rglob vs 44-19: returned; fired ['stray', 'rglob'] (0.3s)
LEG B row 87 hide=selector vs new: AssertionError at test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked: assert _tree_reader_disagreements(tmp_path) == []; fired ['stray', 'selector'] (0.3s)
LEG B row 87 hide=selector vs 44-19: returned; fired ['stray', 'selector'] (0.4s)
LEG B-undone row 2 vs new: AssertionError at test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked: assert _unpristine_case_repositories(tmp_path) == []; fired ['stray+hide'] (0.3s)
LEG B-undone row 2 vs 44-19: returned; fired ['stray+hide'] (0.3s)
LEG F1 row 1 vs new: AssertionError at test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked: assert driven["published"] == list(NEXT_PUBLISHES_FROZEN["ROWS_NEXT_PUBLISHES"][row[0]]), (; fired ['lr44-phantom.json'] (0.3s)
LEG F1 row 1 vs 44-19: returned; fired ['lr44-phantom.json'] (0.3s)
LEG G1 row 87 vs new: AssertionError at _unfault_check_enumeration_then_restore: assert _enumeration_problems() == []; fired ['delegating scandir at fault'] (0.2s)
LEG G1 row 79 vs new: AssertionError at _unfault_check_enumeration_then_restore: assert _enumeration_problems() == []; fired ['delegating scandir at fault'] (0.2s)
LEG G1 row 87 vs 44-19: returned; fired ['delegating scandir at fault'] (0.3s)
LEG G1 row 79 vs 44-19: returned; fired ['delegating scandir at fault'] (0.3s)
LEG restored row 1: returned; fired [] (0.3s)
LEG restored row 2: returned; fired [] (0.3s)
LEG restored row 25: returned; fired [] (0.2s)
LEG restored row 41: returned; fired [] (0.4s)
LEG restored row 45: returned; fired [] (0.2s)
LEG restored row 79: returned; fired [] (0.3s)
LEG restored row 87: returned; fired [] (0.3s)
LEG restored test_the_enumeration_pins_and_the_independent_tree_reader_hold: returned; fired [] (0.1s)
RED VERDICT: PASS 37/37
class state changes vs script start: []
tracked files untouched: True
read_text restored: True
stores left: []
originals restored: True
```

### `44-20-red-4.txt`

```text
entry module: C:\temp\standars\hayes-verify\src\hayes_verify\run_service_entry.py
LEG E1 vs test_no_other_src_module_refers_to_the_seal: returned; fired [] (0.5s)
LEG E2 vs test_no_other_src_module_refers_to_the_seal: AssertionError at test_no_other_src_module_refers_to_the_seal: assert references == []; fired ['read'] (0.4s)
LEG E3 vs test_no_other_src_module_refers_to_the_seal: returned; fired [] (0.4s)
LEG E3 vs test_no_other_src_module_has_unlisted_dynamic_name_access: returned; fired [] (0.6s)
LEG E3 vs test_no_tracked_src_module_has_unlisted_dynamic_name_access: returned; fired [] (0.6s)
LEG E3 vs test_the_wide_fault_snapshot_covers_every_run_service_module: returned; fired [] (0.0s)
LEG E4 vs test_no_other_src_module_refers_to_the_seal: AssertionError at test_no_other_src_module_refers_to_the_seal: assert siblings and siblings <= set(scanned), sorted(siblings - set(scanned)); fired ['empty listing'] (0.0s)
LEG E4 vs test_no_other_src_module_has_unlisted_dynamic_name_access: AssertionError at test_no_other_src_module_has_unlisted_dynamic_name_access: assert siblings and siblings <= set(scanned), sorted(siblings - set(scanned)); fired ['empty listing'] (0.0s)
LEG E4 vs test_no_tracked_src_module_has_unlisted_dynamic_name_access: AssertionError at test_no_tracked_src_module_has_unlisted_dynamic_name_access: assert entry_path in resolved; fired ['empty listing'] (0.0s)
LEG restored test_no_other_src_module_refers_to_the_seal: returned; fired [] (0.4s)
LEG restored test_no_other_src_module_has_unlisted_dynamic_name_access: returned; fired [] (0.6s)
LEG restored test_no_tracked_src_module_has_unlisted_dynamic_name_access: returned; fired [] (0.6s)
LEG restored test_the_wide_fault_snapshot_covers_every_run_service_module: returned; fired [] (0.0s)
RED VERDICT: PASS 13/13
tracked files untouched: True
read_text restored: True
stores left: []
originals restored: True
```

### `44-20-red-5.txt`

```text
entry module: C:\temp\standars\hayes-verify\src\hayes_verify\run_service_entry.py
LEG Y1 vs test_every_swept_src_file_matches_its_head_blob: AssertionError at test_every_swept_src_file_matches_its_head_blob: assert drifted == [], drifted; fired ['bytes'] (0.1s)
LEG Y1b vs test_every_swept_src_file_matches_its_head_blob: returned; fired ['bytes'] (0.1s)
LEG Y2 vs test_every_swept_src_file_matches_its_head_blob: AssertionError at test_every_swept_src_file_matches_its_head_blob: assert listed == sorted(blobs), sorted(set(listed) ^ set(blobs)); fired ['staged add'] (0.1s)
LEG Y3 vs test_every_swept_src_file_matches_its_head_blob: AssertionError at test_every_swept_src_file_matches_its_head_blob: assert drifted == [], drifted; fired ['blob'] (0.1s)
LEG Y4 vs test_the_head_src_listing_runs_only_git_ls_tree: AssertionError at test_the_head_src_listing_runs_only_git_ls_tree: assert body == list(HEAD_SRC_LISTING_BODY); fired ['read'] (0.1s)
LEG Y5 vs test_the_tracked_src_listing_runs_only_git_ls_files: AssertionError at test_the_tracked_src_listing_runs_only_git_ls_files: assert imports == ["_tracked_src_python_files", "_head_src_python_blobs"]; fired ['read'] (0.1s)
LEG restored test_every_swept_src_file_matches_its_head_blob: returned; fired [] (0.1s)
LEG restored test_the_head_src_listing_runs_only_git_ls_tree: returned; fired [] (0.1s)
LEG restored test_the_tracked_src_listing_runs_only_git_ls_files: returned; fired [] (0.1s)
RED VERDICT: PASS 9/9
tracked files untouched: True
read_text restored: True
stores left: []
originals restored: True
```

### `44-20-edit-d.txt`

```text
EDIT CHECK BASE: 345e9d006064131863c82c02a7cb1bbd35b7984d
EDIT CHECK D: PASS removed 5 added 5 hunks 5
```

### `44-20-edit-e.txt`

```text
EDIT CHECK BASE: 309e8822d4a12a80ce17bd2d9078c45fbf4d84ac
EDIT CHECK RULING PARENT: a72f58364a08475e0e25d255508ac206e11fa391 (tests equal to base: True)
EDIT CHECK E: PASS removed 2 added 97 hunks 2 (pin 2, appended 95)
```

### `44-20-clean.txt`

```text
entry module: C:\temp\standars\hayes-verify\src\hayes_verify\run_service_entry.py
CLEAN test_the_entry_module_never_stores_through_its_namespace: read 1, untracked 0, diff exit 0
CLEAN test_each_check_table_is_bound_once_counting_namespace_stores: read 1, untracked 0, diff exit 0
CLEAN test_the_entry_module_has_no_dynamic_resolution_reach: read 1, untracked 0, diff exit 0
CLEAN test_no_tracked_src_module_has_dynamic_resolution_reach: read 81, untracked 0, diff exit 0
CLEAN test_no_other_tracked_src_module_rebinds_an_entry_global: read 81, untracked 0, diff exit 0
CLEAN test_the_run_service_import_closure_holds_only_tracked_src: read 17, untracked 0, diff exit 0
CLEAN test_the_bound_file_chain_is_pinned_at_import_with_the_import_time_path_class: read 2, untracked 0, diff exit 0
CLEAN test_the_tracked_run_service_files_are_pinned: read 0, untracked 0, diff exit 0
CLEAN 44-17 test_no_other_src_module_refers_to_the_seal (disclosure): read 92, untracked 11, diff exit 0
44-17 SEAL SWEEP READS UNTRACKED: 11
RUN-SERVICE GLOBS ON DISK: 4
LS-FILES EQUALS LS-TREE: True (82 = 82)
SRC WORKTREE EQUALS HEAD: True
SRC INDEX EQUALS HEAD: True
read_text and glob restored: True
tracked files untouched: True
read_text restored: True
stores left: []
CLEAN CHECKOUT EQUIVALENT: PASS 8/8
```

### `44-20-clean-after.txt`

```text
entry module: C:\temp\standars\hayes-verify\src\hayes_verify\run_service_entry.py
CLEAN test_the_entry_module_never_stores_through_its_namespace: read 1, untracked 0, diff exit 0
CLEAN test_each_check_table_is_bound_once_counting_namespace_stores: read 1, untracked 0, diff exit 0
CLEAN test_the_entry_module_has_no_dynamic_resolution_reach: read 1, untracked 0, diff exit 0
CLEAN test_no_tracked_src_module_has_dynamic_resolution_reach: read 81, untracked 0, diff exit 0
CLEAN test_no_other_tracked_src_module_rebinds_an_entry_global: read 81, untracked 0, diff exit 0
CLEAN test_the_run_service_import_closure_holds_only_tracked_src: read 17, untracked 0, diff exit 0
CLEAN test_the_bound_file_chain_is_pinned_at_import_with_the_import_time_path_class: read 2, untracked 0, diff exit 0
CLEAN test_the_tracked_run_service_files_are_pinned: read 0, untracked 0, diff exit 0
CLEAN test_no_other_src_module_refers_to_the_seal: read 81, untracked 0, diff exit 0
CLEAN test_no_other_src_module_has_unlisted_dynamic_name_access: read 81, untracked 0, diff exit 0
CLEAN test_no_tracked_src_module_has_unlisted_dynamic_name_access: read 81, untracked 0, diff exit 0
CLEAN test_the_wide_fault_snapshot_covers_every_run_service_module: read 0, untracked 0, diff exit 0
CLEAN 44-17 test_no_other_src_module_refers_to_the_seal (disclosure): read 81, untracked 0, diff exit 0
44-17 SEAL SWEEP READS UNTRACKED: 0
RUN-SERVICE GLOBS ON DISK: 0
LS-FILES EQUALS LS-TREE: True (82 = 82)
SRC WORKTREE EQUALS HEAD: True
SRC INDEX EQUALS HEAD: True
read_text and glob restored: True
tracked files untouched: True
read_text restored: True
stores left: []
CLEAN CHECKOUT EQUIVALENT: PASS 12/12
```

### `44-20-clean-final.txt`

```text
entry module: C:\temp\standars\hayes-verify\src\hayes_verify\run_service_entry.py
CLEAN test_the_entry_module_never_stores_through_its_namespace: read 1, untracked 0, diff exit 0
CLEAN test_each_check_table_is_bound_once_counting_namespace_stores: read 1, untracked 0, diff exit 0
CLEAN test_the_entry_module_has_no_dynamic_resolution_reach: read 1, untracked 0, diff exit 0
CLEAN test_no_tracked_src_module_has_dynamic_resolution_reach: read 81, untracked 0, diff exit 0
CLEAN test_no_other_tracked_src_module_rebinds_an_entry_global: read 81, untracked 0, diff exit 0
CLEAN test_the_run_service_import_closure_holds_only_tracked_src: read 17, untracked 0, diff exit 0
CLEAN test_the_bound_file_chain_is_pinned_at_import_with_the_import_time_path_class: read 2, untracked 0, diff exit 0
CLEAN test_the_tracked_run_service_files_are_pinned: read 0, untracked 0, diff exit 0
CLEAN test_no_other_src_module_refers_to_the_seal: read 81, untracked 0, diff exit 0
CLEAN test_no_other_src_module_has_unlisted_dynamic_name_access: read 81, untracked 0, diff exit 0
CLEAN test_no_tracked_src_module_has_unlisted_dynamic_name_access: read 81, untracked 0, diff exit 0
CLEAN test_the_wide_fault_snapshot_covers_every_run_service_module: read 0, untracked 0, diff exit 0
CLEAN test_the_tracked_src_listing_runs_only_git_ls_files: read 1, untracked 0, diff exit 0
CLEAN test_the_head_src_listing_runs_only_git_ls_tree: read 1, untracked 0, diff exit 0
CLEAN test_every_swept_src_file_matches_its_head_blob: read 0, untracked 0, diff exit 0
CLEAN 44-17 test_no_other_src_module_refers_to_the_seal (disclosure): read 81, untracked 0, diff exit 0
44-17 SEAL SWEEP READS UNTRACKED: 0
RUN-SERVICE GLOBS ON DISK: 0
LS-FILES EQUALS LS-TREE: True (82 = 82)
SRC WORKTREE EQUALS HEAD: True
SRC INDEX EQUALS HEAD: True
read_text and glob restored: True
tracked files untouched: True
read_text restored: True
stores left: []
CLEAN CHECKOUT EQUIVALENT: PASS 15/15
```

### `44-20-clean-6.txt`

```text
entry module: C:\temp\standars\hayes-verify\src\hayes_verify\run_service_entry.py
CLEAN test_the_entry_module_never_stores_through_its_namespace: read 1, untracked 0, diff exit 0
CLEAN test_each_check_table_is_bound_once_counting_namespace_stores: read 1, untracked 0, diff exit 0
CLEAN test_the_entry_module_has_no_dynamic_resolution_reach: read 1, untracked 0, diff exit 0
CLEAN test_no_tracked_src_module_has_dynamic_resolution_reach: read 81, untracked 0, diff exit 0
CLEAN test_no_other_tracked_src_module_rebinds_an_entry_global: read 81, untracked 0, diff exit 0
CLEAN test_the_run_service_import_closure_holds_only_tracked_src: read 17, untracked 0, diff exit 0
CLEAN test_the_bound_file_chain_is_pinned_at_import_with_the_import_time_path_class: read 2, untracked 0, diff exit 0
CLEAN test_the_tracked_run_service_files_are_pinned: read 0, untracked 0, diff exit 0
CLEAN test_no_other_src_module_refers_to_the_seal: read 81, untracked 0, diff exit 0
CLEAN test_no_other_src_module_has_unlisted_dynamic_name_access: read 81, untracked 0, diff exit 0
CLEAN test_no_tracked_src_module_has_unlisted_dynamic_name_access: read 81, untracked 0, diff exit 0
CLEAN test_the_wide_fault_snapshot_covers_every_run_service_module: read 0, untracked 0, diff exit 0
CLEAN test_the_tracked_src_listing_runs_only_git_ls_files: read 1, untracked 0, diff exit 0
CLEAN test_the_head_src_listing_runs_only_git_ls_tree: read 1, untracked 0, diff exit 0
CLEAN test_every_swept_src_file_matches_its_head_blob: read 0, untracked 0, diff exit 0
CLEAN 44-17 test_no_other_src_module_refers_to_the_seal (disclosure): read 81, untracked 0, diff exit 0
44-17 SEAL SWEEP READS UNTRACKED: 0
RUN-SERVICE GLOBS ON DISK: 0
LS-FILES EQUALS LS-TREE: True (82 = 82)
SRC WORKTREE EQUALS HEAD: True
SRC INDEX EQUALS HEAD: True
read_text and glob restored: True
tracked files untouched: True
read_text restored: True
stores left: []
CLEAN CHECKOUT EQUIVALENT: PASS 15/15
```

### `44-20-shard.txt`

```text
anchor: 424281070e shard-6 measured 1957.07 crash-matrix estimate then 33.63 runs 262.44 223.97 247.86 258.30 244.72 max 262.44 projected 2185.88
suite_shards.json shard-6 2923.06 predates the crash matrix and is not used
SHARD CEILING: PASS
```
