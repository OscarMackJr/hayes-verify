---
phase: 44-idempotency-single-use-resume-crash-matrix
plan: 17
subsystem: run-service tests
tags: [gap-closure, SC5, IDEM-06, IDEM-03, R44-57, R44-58, R44-59, R44-56, test-only]
requires: ["44-16"]
provides:
  - "tests/test_run_service_crash_matrix.py::test_the_wide_fault_snapshot_covers_every_run_service_module"
  - "tests/test_run_service_crash_matrix.py::test_each_fault_changes_only_its_entitled_case_files (9)"
  - "tests/test_run_service_crash_matrix.py::test_every_fresh_failed_seal_write_boundary_has_two_rows_with_the_tree_checked"
  - "tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked (20)"
  - "tests/test_run_service_crash_matrix.py::test_every_extra_seal_write_boundary_has_two_rows_with_the_tree_checked"
  - "tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked (22)"
  - "tests/test_run_service_crash_matrix.py::test_the_seal_is_referenced_only_at_its_definition_and_the_pinned_call_sites"
  - "tests/test_run_service_crash_matrix.py::test_no_other_src_module_refers_to_the_seal"
  - "tests/test_run_service_crash_matrix.py::test_the_pre_ledger_acquisition_exemption_is_row_87_only"
  - "tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged (10)"
affects:
  - tests/test_run_service_crash_matrix.py
  - tests/suite_estimates.json
key-files:
  modified:
    - tests/test_run_service_crash_matrix.py
    - tests/suite_estimates.json
decisions: []
metrics:
  tasks: 3
  completed: 2026-10-29
---

# Phase 44 Plan 17: JR44-01..06 fixes -- the case tree checked before the restore, a wide module snapshot, every `_seal` reference, the row-87 pin and the earlier sited plants (summary)

R44-57 (JR44-01), R44-58 (JR44-02, JR44-03) and R44-59 (JR44-04, JR44-05, JR44-06) are carried
out test-only and additively. Nothing in this plan is a ruling, and nothing is accepted by it.

**SC5 not met for rows 84-85 under R44-56**, and a new ruling is needed before re-verification.
Rows 84-85 stay pinned through `SC5_UNRULED_EXCEPTION_ROWS`; this plan does not touch that
constant, its test or row 86 (R44-13). T-44-53c, T-44-55c, T-44-59c and T-44-66 remain unruled.
Nothing is accepted.

- **JR44-01 is fixed test-only under R44-57.**
  - `_unfault_check_then_restore` measures the tree against `FAULT_TREE_ENTITLEMENT` before
    anything restores it: it records `FAULT_SNAPSHOT["changed"]`, asserts
    `_tree_change_problems(...) == []`, and only then calls 44-16's `_unfault_restore_and_check`.
  - `FRESH_FAILED_CHECKED_TABLE` and `EXTRA_SEAL_CHECKED_TABLE` drive rows 63-104 through it, in
    `test_fresh_failed_rows_hold_with_the_tree_checked` (20) and
    `test_extra_seal_matrix_rows_with_the_tree_checked` (22), and in the two checked completeness
    tests.
  - 44-16's `_unfault_restore_and_check`, `FRESH_FAILED_RESTORED_TABLE`, `EXTRA_SEAL_TABLE` and
    their tests are unchanged. They still restore before they compare, and 44-16's rows and its
    restored completeness test still pass under a sealing-time write: red-1 leg (i)'s control
    (`test_extra_seal_matrix_rows`, row 84, under F1) returned. The checked copies are the ones
    that catch it.
  - Hook limit I-2, the blind spot. The entitlement is exact bytes (planner's reading 1), with one
    blind spot. `assembly_changed`
    overwrites the criteria file with `b"{}"`, so a src write to that file before `build_document`
    runs, in rows 63-66 (or in that source's full sealing), is masked by the fault's own write.
    `bound_changed` appends, so it has no such blind spot.
  - Hook limit I-3, the scope. The checked hook covers the sealing invocation only (it runs in
    `_run_sealing`'s `finally`).
    Writes during the next invocation remain unchecked. That is outside JR44-01 as found.
  - 44-16's `:3801-3802` tautology is not edited.
    `test_each_fault_changes_only_its_entitled_case_files` (9) is the measurement taken before the
    restore, across all nine faulted sources.
- **JR44-04 is fixed.** The snapshot covers all eight run-service modules (`RUN_SERVICE_MODULES`)
  around the set-up (`_wide_checked_set_up`) and the fault (`_snapshot_wide_then`), and the bound
  check is the import-time function `REAL_BOUND_FILES_UNCHANGED`. 44-16's three-module snapshot
  is unchanged beside it. `test_the_wide_fault_snapshot_covers_every_run_service_module` pins the
  eight modules against `vars(entry)` and the `run_service_*.py` files.
- **JR44-02 is fixed** by the whole-module reference test
  (`test_the_seal_is_referenced_only_at_its_definition_and_the_pinned_call_sites`) and the src
  sweep (`test_no_other_src_module_refers_to_the_seal`; 92 files scanned). **Static limit:** a
  `_seal` name computed at run time (for example `"_se" + "al"` passed to `getattr`) is beyond any
  static check. This is reported to the developer, not accepted, and no threat row claims it.
- **JR44-03 is fixed.** `EXTRA_ACQUIRING_ROWS == (87,)` is pinned with row 87's raw problem
  `["SC5 acq_next: 1 acquisitions in recovery"]`, as the pre-ledger case (precedent
  `FIRST_ROW_AFTER_LEDGER`), in `test_the_pre_ledger_acquisition_exemption_is_row_87_only`. It is
  neither R44-56 nor R44-13. 44-16's T-44-76 wording ("nothing else in the plan exempts a row")
  was wrong.
- **JR44-05:**
  - The observation half is fixed:
    `test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged` (10)
    asserts, under each earlier sited plant, the clean-run, recovery and VERIFY observations equal
    their expected lists. Red-2 leg (ix) shows each of the three is load-bearing.
  - The `[]` half, a correction of record: in 44-16's two sibling tests
    (`test_each_seal_plant_leaves_every_sibling_source_unchanged` and
    `test_each_sited_seal_plant_fires_at_its_own_call_site_only`), the sibling
    `seal_matrix_problems(...) == []` line is implied by the equality just before it, and adds no
    independent check. 44-16's "its rows' problems read `[]`" is therefore not an independent
    check. Those lines are not edited, and 44-16's SUMMARY is not edited.
  - Whether rows should also be driven under each plant is a question for the developer. This
    plan does not answer it.
- **JR44-06: no sound additive trim exists.**
  - Every candidate either removes or changes an existing test, or changes existing tests'
    behaviour without changing their lines (for example an appended module-level rebinding that
    caches built starts behind `_seal_case`, a conftest hook, or deselecting nodes in the gate).
    Both are forbidden by R44-59's Scope.
  - Caching built starts is also unsound, because each run consumes its residue.
  - No trim was made, and none was worked around.
  - The crash-matrix runtime moved from 125.55 s to 202.44 s (299 passed in 202.44s (0:03:22)), inside the
    planner's 160-210 s estimate (not a gate). This plan's own 67 nodes add to it; they were
    designed not to repeat a check, with one stated exception: row 87 is driven twice through
    `EXTRA_SEAL_CHECKED_TABLE` (the checked row test and the row-87 pin, which alone asserts its
    raw problem).
- Shard projection (`$SP/44-17-shard.txt`, verbatim):
  `shard: shard-6 recorded 2923.06 measured 202.44 projected 2999.95` / `SHARD CEILING: PASS`. The ceiling test
  (`test_every_measured_shard_is_under_the_sixty_minute_ceiling`) reads recorded figures only,
  and so does this projection; R44-60's governed full suite is the real measurement.
- The full suite was not run by this plan (R44-60 orders it after this plan's review round).
  Neither the review round, 44-SECURITY.md (R44-55) nor the re-verification has been done by this
  plan.

## Start state

- HEAD at start: `e83ae30b62` (the plan commit). `git log --format=%h c1591ff0ac..HEAD` listed
  only `e83ae30b62`, whose name-status is only
  `A .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-17-PLAN.md`.
  `git rev-list HEAD | grep -cx <c1591ff0ac full sha>` printed `1`.
- N0 = 268 (`git status --porcelain | wc -l`). Venv python processes: `0`.
- Every pre-registered sha256 reproduced (S4):
  - `tests/test_run_service_crash_matrix.py` (4790 lines, 179657 bytes):
    `edc020aa4f788f60e01e70229bbf7c2f49893617ffbaceff53580c3f2039d946`;
  - `tests/suite_estimates.json`:
    `4a1d3b3a212668bab4fdb8b05c9b84bb57ea360d2b061d038a130bf75f697b5d`;
  - `src/hayes_verify/run_service_entry.py`:
    `72e529d2261edd020b7382520814ac044e0ed6b0ad5dee18b9d3c462f1017a88`.
- Backups in `$SP`: `44-17-bak-*` carry the values above; `44-17-bak2-*`, taken before Task 2,
  are `2305d9b659e98e8d5aeaca0a685226bdae44edfe984e2dd997aa9c6b8fc98d50` (crash matrix, 5097
  lines, 194088 bytes) and `c2eb340b5d10ae751593543cc04430d9a9581e21484c530b3513c4faf7ee16af`
  (estimates).

## Commits

| Commit | Message | name-status | numstat |
|--------|---------|-------------|---------|
| `841058425b` | `test(44-17): check the case tree against the fault's entitlement before restoring, snapshot every run-service module, and drive rows 63-104 through new checked tables (JR44-01, JR44-04; R44-57, R44-59)` | `M tests/suite_estimates.json`, `M tests/test_run_service_crash_matrix.py` | `2 2 tests/suite_estimates.json`, `307 0 tests/test_run_service_crash_matrix.py` |
| `6f50c68df5` | `test(44-17): count every _seal reference in the entry module and sweep src, pin the pre-ledger row-87 acquisition exemption, and observe the earlier sited plants against the clean, recovery and VERIFY sources (JR44-02, JR44-03, JR44-05; R44-58, R44-59)` | `M tests/suite_estimates.json`, `M tests/test_run_service_crash_matrix.py` | `2 2 tests/suite_estimates.json`, `127 0 tests/test_run_service_crash_matrix.py` |
| (this SUMMARY) | `docs(44-17): add plan summary (2/2 edit tasks; gate (a) 945 passed)` | `A .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-17-SUMMARY.md` | - |

After each edit commit:
- porcelain read `268`;
- `git diff --quiet -- pyproject.toml src contracts .gitignore schemas; echo EXIT=$?` printed
  `EXIT=0`.

Append-only checks:
- Commit A: `git diff HEAD~1 HEAD -- tests/test_run_service_crash_matrix.py | grep -c "^-[^-]"`
  printed `0`, and the hunk count was `1`. HEAD~1's 179657 bytes are a raw-byte prefix of HEAD's
  194088 bytes (`startswith` True); HEAD~1's sha256 is `edc020aa...d946`.
- Commit B: removed lines `0`, hunks `1`. HEAD~1's 194088 bytes (`2305d9b6...8d50`) are a raw-byte
  prefix of HEAD's 201170 bytes.
- Across the plan: `git diff HEAD~2 HEAD` gave removed `0` and hunks `1`.
  `git show HEAD~2:tests/test_run_service_crash_matrix.py` has sha256
  `edc020aa4f788f60e01e70229bbf7c2f49893617ffbaceff53580c3f2039d946` and is a byte prefix of
  HEAD's file.
- `grep -c "with .* as monkeypatch"` printed `0`.
- With comment lines removed (`grep -v '^ *#'`):
  - `grep -c "^EXTRA_SEAL_CHECKED_TABLE: Final"` printed `1`;
  - `grep -c "^FRESH_FAILED_CHECKED_TABLE: Final"` printed `1`;
  - `grep -c "\"unfault\": _unfault_check_then_restore"` printed `2`;
  - `grep -c "^def test_the_pre_ledger_acquisition_exemption_is_row_87_only"` printed `1`;
  - `grep -c "^EXTRA_ACQUIRING_ROWS: Final"` printed `1` (still the single 44-16 definition).
- `git diff --quiet -- src; echo EXIT=$?` after commit B printed `EXIT=0`.

Lint covered this file only, after each task:
- `ruff check` printed `All checks passed!`;
- `ruff format --check` printed `1 file already formatted`.

Formatting was done on the scratch copies `$SP/44-17-candidate1.py` and `$SP/44-17-candidate2.py`
(`ruff format --line-length 100`, which left each unchanged). The committed prefix was checked
unchanged on raw bytes before each copy-in.

## Task 1: commit A `841058425b`

The append follows the last line of `test_sc5_is_not_met_for_rows_84_and_85_under_r44_56`, under
the banner "Gap closure 44-17: the case tree checked before the restore, and a wide module
snapshot (R44-57, R44-59)". It adds, in this order: `RUN_SERVICE_MODULES`,
`RUN_SERVICE_MODULE_NAMES`, `REAL_BOUND_FILES_UNCHANGED`, `FAULT_TREE_ENTITLEMENT`,
`_fault_written_bytes`, `_tree_change_problems`, `_rebindings_across`, `_run_service_rebindings`,
`_snapshot_wide_then`, `_wide_checked_set_up`, `_unfault_check_then_restore`,
`FRESH_FAILED_CHECKED_TABLE`, `EXTRA_SEAL_CHECKED_TABLE` and `_checked_table`, then 54 test nodes
(1 + 9 + 1 + 20 + 1 + 22). No import was added, and no existing line was edited.

### RED (Task 1), `$SP/44-17-red-1.txt`, verbatim

```
entry module: C:\temp\standars\hayes-verify\src\hayes_verify\run_service_entry.py
(i) F1 checked row 83: AssertionError at _unfault_check_then_restore:4937: assert _tree_change_problems(FAULT_SNAPSHOT["path"], before, now) == []
(i) F1 checked row 84: AssertionError at _unfault_check_then_restore:4937: assert _tree_change_problems(FAULT_SNAPSHOT["path"], before, now) == []
(i) F1 checked row 85: AssertionError at _unfault_check_then_restore:4937: assert _tree_change_problems(FAULT_SNAPSHOT["path"], before, now) == []
(i) F1 checked row 86: AssertionError at _unfault_check_then_restore:4937: assert _tree_change_problems(FAULT_SNAPSHOT["path"], before, now) == []
(i) F1 checked extra completeness: AssertionError at _unfault_check_then_restore:4937: assert _tree_change_problems(FAULT_SNAPSHOT["path"], before, now) == []
(i) control: F1 vs 44-16 test_extra_seal_matrix_rows row 84: returned
(i) restored checked row 83: returned
(i) restored checked row 84: returned
(i) restored checked row 85: returned
(i) restored checked row 86: returned
(i) restored checked extra completeness: returned
(ii) stray file, checked fresh row 79: AssertionError at _unfault_check_then_restore:4937: assert _tree_change_problems(FAULT_SNAPSHOT["path"], before, now) == []
(ii) restored: returned
(iii) entitled file other bytes, checked fresh row 74: AssertionError at _unfault_check_then_restore:4937: assert _tree_change_problems(FAULT_SNAPSHOT["path"], before, now) == []
(iii) restored: returned
(iv) recorded change independent of comparison, verify_failed: AssertionError at test_each_fault_changes_only_its_entitled_case_files:5007: assert FAULT_SNAPSHOT["changed"] == FAULT_TREE_ENTITLEMENT[path]
(iv) restored: returned
(v) raised over-entitled: AssertionError at _unfault_check_then_restore:4937: assert _tree_change_problems(FAULT_SNAPSHOT["path"], before, now) == []
(v) restored: returned
(vi) C1 recovery leak, checked fresh row 79: AssertionError at _unfault_check_then_restore:4939: assert _run_service_rebindings() == []
(vi) control: C1 vs 44-16 restored row 79: returned
(vi) restored: returned
(vii) set-up leak, checked extra row 103: AssertionError at checked_set_up:4919: assert _rebindings_across(before) == []
(vii) restored: returned
(viii) pre-fault bound leak, checked row 83: AssertionError at _unfault_check_then_restore:4940: assert REAL_BOUND_FILES_UNCHANGED(root) is True
(viii) pre-fault bound leak, checked row 87: AssertionError at _unfault_check_then_restore:4940: assert REAL_BOUND_FILES_UNCHANGED(root) is True
(viii) restored row 83: returned
(viii) restored row 87: returned
(ix) modules without recovery: AssertionError at test_the_wide_fault_snapshot_covers_every_run_service_module:4972: assert names == RUN_SERVICE_MODULE_NAMES
(ix) bound check stand-in: AssertionError at test_the_wide_fault_snapshot_covers_every_run_service_module:4984: assert REAL_BOUND_FILES_UNCHANGED is vars(entry)["_bound_files_unchanged"]
(ix) restored: returned
(x) 44-16 test_extra_seal_matrix_rows row 83: returned
(x) 44-16 test_fresh_failed_rows_hold_over_a_restored_case_tree row 63: returned
(x) 44-16 test_every_extra_seal_write_boundary_has_two_rows: returned
tracked files untouched: True
originals restored: True
scratch stores left: []
RED VERDICT: PASS 34/34
```

### Runs (Task 1)

| File | Summary line |
|------|--------------|
| `$SP/44-17-s9-1.txt` (S9 sweep node) | `1 passed in 26.62s` |
| `$SP/44-17-cm-1.txt` (crash matrix alone) | `286 passed in 240.09s (0:04:00)` |
| `$SP/44-17-ll-1-pre.txt` (line-length regression, before commit A) | `8 passed in 2.88s` |
| `$SP/44-17-ll-1.txt` (line-length regression, after commit A) | `8 passed in 2.87s` |

In `tests/suite_estimates.json`, only the crash-matrix entry was refreshed, to `240.09` /
`"286 passed in 240.09s"`.

## Task 2: commit B `6f50c68df5`

The append follows Task 1's last test, under the banner "Gap closure 44-17: every `_seal`
reference, the pre-ledger acquisition exemption, and the earlier sited plants against the clean,
recovery and VERIFY sources (R44-58, R44-59)". It adds `_seal_references` and 13 test nodes
(1 + 1 + 1 + 10). No import was added, and no existing line was edited.

### RED (Task 2), `$SP/44-17-red-2.txt`, verbatim

```
entry module: C:\temp\standars\hayes-verify\src\hayes_verify\run_service_entry.py
(i) B1 bare call vs reference test: AssertionError at test_the_seal_is_referenced_only_at_its_definition_and_the_pinned_call_sites:5153: assert found["names"] == [], found
(i) control: B1 vs existing pin: returned
(ii) B2 globals().get vs reference test: AssertionError at test_the_seal_is_referenced_only_at_its_definition_and_the_pinned_call_sites:5162: assert len(found["strings"]) == pinned == expected == 14, (found, pinned, expected)
(ii) control: B2 vs existing pin: returned
(iii) B3 class method vs reference test: AssertionError at test_the_seal_is_referenced_only_at_its_definition_and_the_pinned_call_sites:5162: assert len(found["strings"]) == pinned == expected == 14, (found, pinned, expected)
(iii) control: B3 vs existing pin: returned
(iv) B4 alias vs reference test: AssertionError at test_the_seal_is_referenced_only_at_its_definition_and_the_pinned_call_sites:5153: assert found["names"] == [], found
(iv) control: B4 vs existing pin: returned
(v) B5 attribute vs reference test: AssertionError at test_the_seal_is_referenced_only_at_its_definition_and_the_pinned_call_sites:5154: assert found["attributes"] == [], found
(v) control: B5 vs existing pin: returned
(vi) S1 attribute in run_service_recovery vs sweep: AssertionError at test_no_other_src_module_refers_to_the_seal:5183: assert references == []
(vi) S2 import alias in run_service_recovery vs sweep: AssertionError at test_no_other_src_module_refers_to_the_seal:5183: assert references == []
(vi) S3 getattr string in run_service_recovery vs sweep: AssertionError at test_no_other_src_module_refers_to_the_seal:5183: assert references == []
(vii) EXTRA_ACQUIRING_ROWS grows: AssertionError at test_the_pre_ledger_acquisition_exemption_is_row_87_only:5194: assert EXTRA_ACQUIRING_ROWS == (87,)
(viii) row 87 raw problem changes: AssertionError at test_the_pre_ledger_acquisition_exemption_is_row_87_only:5202: assert raw == ["SC5 acq_next: 1 acquisitions in recovery"], raw
(ix) clean-run SEALED plant: AssertionError at test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged:5217: assert clean == EXPECTED_BOUNDARIES, clean
(ix) recovery interrupted-tail plant: AssertionError at test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged:5220: assert recovered == EXPECTED_RECOVERY_BOUNDARIES, recovered
(ix) VERIFY SEALED plant: AssertionError at test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged:5223: assert verified == EXPECTED_VERIFY_BOUNDARIES, verified
restored reference test: returned
restored sweep: returned
restored row-87 pin: returned
restored input observation test: returned
sweep scanned paths (observed, not asserted): 92
tracked files untouched: True
originals restored: True
scratch stores left: []
RED VERDICT: PASS 22/22
```

### Runs (Task 2)

| File | Summary line |
|------|--------------|
| `$SP/44-17-s9-2.txt` (S9 sweep node) | `1 passed in 53.32s` |
| `$SP/44-17-cm-2.txt` (crash matrix alone) | `299 passed in 202.44s (0:03:22)` |
| `$SP/44-17-ll-2-pre.txt` (line-length regression, before commit B) | `8 passed in 2.85s` |
| `$SP/44-17-ll-2.txt` (line-length regression, after commit B) | `8 passed in 2.68s` |

In `tests/suite_estimates.json`, only the crash-matrix entry was refreshed, to `202.44` /
`"299 passed in 202.44s"`. `tests/suite_shards.json` was not edited.

## Task 3: gates

No repository file was edited between the start of gate (a) and the end of the purity run. Before
each launch, venv python processes read `0`.

| Gate | File | Summary line |
|------|------|--------------|
| (a) phase subset, exactly 44-16's gate (a) | `$SP/44-17-gate-a.txt` | `945 passed in 650.20s (0:10:50)` |
| consumption-record file, after (a) | `$SP/44-17-cr.txt` | `25 passed in 54.43s` |
| purity node | `$SP/44-17-purity.txt` | `1 passed in 0.17s` |

- Gate (a) matches the pre-registered **945 passed** (878 + 54 + 13), with 0 failed and 0 errors.
- (b) `git -C C:/temp/standars/hayes-verify diff --quiet -- pyproject.toml src contracts .gitignore
  schemas; echo EXIT=$?` printed `EXIT=0`.
- (c) `$SP/44-17-shard.txt`, verbatim:

  ```
  shard: shard-6 recorded 2923.06 measured 202.44 projected 2999.95
  SHARD CEILING: PASS
  ```

  `test_every_measured_shard_is_under_the_sixty_minute_ceiling` reads recorded figures only, and
  this projection is from a recorded figure too. R44-60's governed full suite is the real
  measurement.
- The porcelain after the gates read `268`.

## Threat register

- T-44-77: the checked rows (20 + 22) and both checked completeness tests pass in
  `$SP/44-17-cm-2.txt` and gate (a). Red-1 legs (i), (ii), (iii) and (v) show the tree-change line
  live; leg (i)'s control reproduces JR44-01 against 44-16's unchanged row test.
- T-44-77b: `test_each_fault_changes_only_its_entitled_case_files` (9) passes. Red-1 leg (iv)
  shows its recorded line fails independently of `_tree_change_problems`. 44-16's tree lines stay
  and cannot fail (they run after the restore).
- T-44-78: `_run_service_rebindings() == []` runs in every checked sealing invocation. Red-1 legs
  (vi) and (ix) show it and the module pin live; leg (vi)'s control reproduces JR44-04.
- T-44-78b: red-1 legs (viii) and (ix) show `REAL_BOUND_FILES_UNCHANGED` live.
- T-44-78c: `_wide_checked_set_up`'s line runs on every checked start. Red-1 leg (vii) shows it
  live.
- T-44-79: red-2 legs (i)-(vi) show the reference test and sweep live; the B1-B5 controls
  reproduce JR44-02 against the unchanged pin.
- T-44-80: red-2 legs (vii) and (viii) show the row-87 pin live.
- T-44-81: red-2 leg (ix) shows each observation line of the earlier-plant test live.
- T-44-82: `SHARD CEILING: PASS` (above). The ceiling test reads recorded figures only.
- T-44-83: `test_sc5_is_not_met_for_rows_84_and_85_under_r44_56` passes in gate (a), and this
  SUMMARY states SC5 not met for rows 84-85 under R44-56.
- T-44-74: both RED scripts judge themselves against literal `EXPECTED` tables and print
  `RED VERDICT: PASS 34/34` and `RED VERDICT: PASS 22/22`. Every disarm was held on a second
  `pytest.MonkeyPatch()` the test never saw; both print tracked files untouched `True`.
- T-44-54c: see the append-only checks above.
- T-44-44f: the S9 node passed after each edit, and the whole consumption-record file passed.
- T-44-32g: covered by gate (a).
- T-44-31g: `EXIT=0`.
- T-44-20: each RED script printed `entry module: C:\temp\standars\hayes-verify\src\hayes_verify\run_service_entry.py`,
  and the purity node passed.
- T-44-21: porcelain read 268 after each commit and after the gates.

## Deviations from Plan

No pre-registered count differed, and no S15 trigger fired. These are minor departures; none of
them changes an existing line.

1. **Runtime variance (not a gate).** The crash matrix took 240.09 s after Task 1 (286 nodes),
   more than the 202.44 s it took after Task 2 (299 nodes); the planner's 160-210 s
   expectation was for after Task 2. The first figure is most likely run-to-run variance on this
   machine (not measured further); it is not a count difference, since both counts matched. The committed estimate is the Task 2 figure,
   and the shard projection uses it.
2. **Failure messages.** Several new assertions carry a message (for example `, found`, `, raw`,
   `, clean`). Each named assertion's line still starts with the prefix its RED `EXPECTED` entry
   names, and each fits in 100 columns.
3. **One extra condition in the sweep.** The sibling assertion reads `assert siblings and siblings
   <= set(scanned)`, so an empty sibling set cannot pass it vacuously.
4. **RED script shape.** Both scripts run each restored call as its own leg (with `held` empty),
   and red-2 also checks that `Path.read_text`, `install_sited_seal_phantom`,
   `recovery_row_problems` and `EXTRA_ACQUIRING_ROWS` are back after the run. Both ran once; no
   rerun was needed.
5. **Extra scratch files** the plan does not name: `$SP/44-17-append-1.txt`,
   `$SP/44-17-append-2.txt`, `$SP/44-17-build.py`, `$SP/44-17-estimates.py`,
   `$SP/44-17-postcommit.sh` and `$SP/44-17-SUMMARY-draft.md`.

## Self-Check

Before this SUMMARY's commit:
- `git rev-list HEAD | grep -cx` found the full shas of `841058425b` and `6f50c68df5`;
- the ten new test functions (67 nodes) are in the tree and passed in gate (a);
- the scratch evidence files named above exist in `$SP`.

## Self-Check: PASSED
