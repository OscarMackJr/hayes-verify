---
phase: 44-idempotency-single-use-resume-crash-matrix
plan: 16
subsystem: run-service tests
tags: [gap-closure, SC5, IDEM-06, IDEM-03, R44-52, R44-53, R44-56, test-only]
requires: ["44-15"]
provides:
  - "tests/test_run_service_crash_matrix.py::test_each_seal_plant_leaves_every_sibling_source_unchanged (10)"
  - "tests/test_run_service_crash_matrix.py::test_each_sited_seal_plant_fires_at_its_own_call_site_only (10)"
  - "tests/test_run_service_crash_matrix.py::test_the_spent_plant_key_matches_the_resume_authorization_site_and_the_sited_plant_does_not"
  - "tests/test_run_service_crash_matrix.py::test_every_fresh_failed_seal_write_boundary_has_two_rows_over_a_restored_case_tree"
  - "tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree (20)"
  - "tests/test_run_service_crash_matrix.py::test_only_the_criteria_writing_faults_leave_the_case_tree_changed (5)"
  - "tests/test_run_service_crash_matrix.py::test_every_extra_seal_write_boundary_has_two_rows"
  - "tests/test_run_service_crash_matrix.py::test_the_extra_seal_completeness_check_fires_when_a_row_is_dropped"
  - "tests/test_run_service_crash_matrix.py::test_the_extra_seal_completeness_check_fires_when_the_seal_gains_a_publish (4)"
  - "tests/test_run_service_crash_matrix.py::test_the_extra_seal_rows_are_spelled_by_hand"
  - "tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows (22)"
  - "tests/test_run_service_crash_matrix.py::test_every_seal_call_site_is_pinned_and_named"
  - "tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_extra_sources_unchanged (10)"
  - "tests/test_run_service_crash_matrix.py::test_the_finish_plant_fires_on_every_finish_seal_state_and_the_sited_ones_do_not"
  - "tests/test_run_service_crash_matrix.py::test_sc5_is_not_met_for_rows_84_and_85_under_r44_56"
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

# Phase 44 Plan 16: HR44-01..04 fixes and the two R44-53 seal paths (summary)

R44-52 (HR44-01..04) and R44-53 (the two T-44-66 paths) are carried out test-only and additively.
Nothing in this plan is a ruling, and nothing is accepted by it.

**SC5 not met for rows 84-85 under R44-56, open until ruled again before re-verification.**

- **HR44-01..04 are fixed test-only under R44-52**, by new sited plants, exclusivity tests, a
  snapshot-and-restore fault hook and a restored-tree rerun of rows 63-82.
  - 44-15's own plants, controls, `_unfault_and_check` and `FRESH_FAILED_TABLE` are unchanged
    (byte prefix, 0 removed lines).
  - 44-15's rows 63-66 and 71-74 still run their next invocation over a changed criteria file
    (`docs/demo3/CRITERIA_RULING_RECORD.json`).
    `test_only_the_criteria_writing_faults_leave_the_case_tree_changed` pins that. The same rows
    hold over a restored tree, in `test_fresh_failed_rows_hold_over_a_restored_case_tree`.
- **44-15's `spent` plant also fires at the resume-authorization call site.** That input is
  `resume_auth_consumed`: the seal reached with cause `SVC_AUTHORIZATION_ALREADY_CONSUMED`.
  **Its `finish` plant also fires at `finish_blocked` and `finish_failed`.** Both facts are pinned:
  - the first by `test_the_spent_plant_key_matches_the_resume_authorization_site_and_the_sited_plant_does_not`;
  - the second by `test_the_finish_plant_fires_on_every_finish_seal_state_and_the_sited_ones_do_not`.

  The sited plants are the exclusive ones. T-44-60's "into that source only" is backed by the
  sited tests named in T-44-67:
  - `test_each_sited_seal_plant_fires_at_its_own_call_site_only` (10);
  - `test_the_extra_seal_completeness_check_fires_when_the_seal_gains_a_publish` (4), which checks
    exclusivity over all fourteen sources and the crosstalk input;
  - `test_each_earlier_sited_plant_leaves_the_extra_sources_unchanged` (10);
  - `test_every_seal_call_site_is_pinned_and_named`.
- **R44-53's two paths now have rows, completeness and phantom controls**: `verify_failed` (rows
  83-86) and `resume` (rows 87-100). **T-44-66 is not accepted by this or any ruling.** The reading
  of "RESUME continuing through `_run_opened` to its seal" is the planner's reading (planner's
  reading 5), not a ruling. HR44-03's FINISH_SEAL arms are sources of their own: `finish_blocked`
  (rows 101-102) and `finish_failed` (rows 103-104).
- **SC5 not met for rows 84-85 under R44-56, open until ruled again before re-verification.**
  - A crash inside the VERIFY FAILED-interrupted seal leaves a consumed run that FINISH_SEAL
    refuses on every later invocation (exit 33, no final event). That is a consumed run without an
    outcome.
  - The rows are pinned as unchanged src behaves today. They are exempted from exactly two SC5
    checks, and only through `SC5_UNRULED_EXCEPTION_ROWS`, which
    `test_sc5_is_not_met_for_rows_84_and_85_under_r44_56` pins.
  - R44-56 accepts nothing and authorizes no src change.
  - Row 86's exit 33 stays under R44-13 (`R44_13_RULED_ROWS`).
- **T-44-53c, T-44-55c and T-44-59c remain unruled.** This plan does not close, accept or rule
  them.
- **The full suite was not run by this plan.** R44-54 orders it after this plan's review.
  - The crash-matrix file's runtime grew from 53.76 s to 125.55 s
    (`232 passed in 125.55s (0:02:05)`).
  - Shard 6 last ran 1957.07 s against a 3600 s ceiling. Adding this file's growth (about 72 s)
    leaves it about 2029 s. That is an estimate; shard 6 has not been run since.
- **The review round, 44-SECURITY.md (R44-55) and the re-verification have not been done by this
  plan.**
- No src file was edited, so no DEMO-0 sweep was run. R44-49: the module docstring was not edited.

## Start state

- HEAD at start: `78cc3f3303` (the plan commit). `git log --format=%h de8bcb4905..HEAD` listed
  only `78cc3f3303`, and that commit adds only `44-16-PLAN.md`.
- N0 = 268 (`git status --porcelain | wc -l`). Venv python processes: `0`.
- Every pre-registered sha256 reproduced (S4):
  - `tests/test_run_service_crash_matrix.py` (3327 lines):
    `62ff516c9e319f4ad7170c5982454029e641566bd993f97b469d5d05b2628217`;
  - `tests/suite_estimates.json`:
    `e59fbc2010a831542e78bed68c0d2bf1994c4b659eaca0fa1e76c58f78cf89a4`;
  - `src/hayes_verify/run_service_entry.py`:
    `72e529d2261edd020b7382520814ac044e0ed6b0ad5dee18b9d3c462f1017a88`.
- Backups are in `$SP`:
  - `44-16-bak-*` carry the sha256 values above;
  - `44-16-bak2-*`, taken before Task 2, are
    `b42c84b228e38280758f2d520e3515c27ba7ff17e46fbbf295984446c7424e93` (crash matrix) and
    `b02e040bdd89c29529d79ce4aaf0fd030707fc3e84116679b514aa13cf17aa0e` (estimates).

## Commits

| Commit | Message | name-status | numstat |
|--------|---------|-------------|---------|
| `94100db86c` | `test(44-16): sited phantom plants with sibling and call-site exclusivity, and a snapshot-and-restore fault hook with a restored-tree rerun of rows 63-82 (HR44-01..04, R44-52)` | `M tests/suite_estimates.json`, `M tests/test_run_service_crash_matrix.py` | `2 2 tests/suite_estimates.json`, `476 0 tests/test_run_service_crash_matrix.py` |
| `e737b21e81` | `test(44-16): hand-written rows for the VERIFY FAILED arm, RESUME to its seal and FINISH_SEAL over BLOCKED and FAILED, with completeness, sited phantom controls, a seal call-site pin and the R44-56 SC5 exception for rows 84-85 (R44-53, HR44-03, R44-56)` | `M tests/suite_estimates.json`, `M tests/test_run_service_crash_matrix.py` | `2 2 tests/suite_estimates.json`, `987 0 tests/test_run_service_crash_matrix.py` |
| (this SUMMARY) | `docs(44-16): add plan summary (2/2 edit tasks; gate (a) 878 passed)` | `A .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-16-SUMMARY.md` | - |

After each edit commit:
- porcelain read `268`;
- `git diff --quiet -- pyproject.toml src contracts .gitignore schemas; echo EXIT=$?` printed
  `EXIT=0`.

Append-only checks:
- Commit A: `git diff HEAD~1 HEAD -- tests/test_run_service_crash_matrix.py | grep -c "^-[^-]"`
  printed `0`, and the hunk count was `1`. HEAD~1's 122613 bytes are a raw-byte prefix of HEAD's
  145139 bytes (`startswith` True).
- Commit B: removed lines `0`, hunks `1`. HEAD~1's 145139 bytes
  (`b42c84b2...4e93`) are a raw-byte prefix of HEAD's 179657 bytes.
- Across the plan: `git diff HEAD~2 HEAD` gave removed `0` and hunks `1`. `git show
  HEAD~2:tests/test_run_service_crash_matrix.py | sha256sum` printed
  `62ff516c9e319f4ad7170c5982454029e641566bd993f97b469d5d05b2628217`, and those bytes are a prefix
  of HEAD's file.
- `grep -c "with .* as monkeypatch"` printed `0`.
- With comment lines removed (`grep -v '^ *#'`):
  - `grep -c "^FRESH_FAILED_RESTORED_TABLE: Final"` printed `1`;
  - `grep -c "^EXTRA_SEAL_ROWS: Final"` printed `1`;
  - `grep -c "^SC5_UNRULED_EXCEPTION_ROWS: Final"` printed `1`;
  - `grep -c "EXTRA_SEAL_FINDINGS"` printed `0`.

Lint covered this file only, after each task:
- `ruff check` printed `All checks passed!`;
- `ruff format --check` printed `1 file already formatted`.

Formatting was done on the scratch copies `$SP/44-16-candidate1.py` and `$SP/44-16-candidate2.py`
(`ruff format --line-length 100`). The committed prefix was checked unchanged on raw bytes before
each copy-in.

## Task 1: commit A `94100db86c`

The append follows the last line of `test_fresh_failed_matrix_rows`, under the banner "Gap closure
44-16: HR44-01..04, plant exclusivity and fault restoration (R44-52)". It adds these definitions:
- `SEAL_CALL_SITE_FUNCTIONS` and `_seal_call_sites`, the AST call-site map;
- `SEAL_PLANT_SITES`, `EARLIER_SEAL_SOURCES` and the `CROSSTALK_*` constants;
- `install_sited_seal_phantom`, `_seal_source_table`, `observed_every_seal_source` and `_rows_of`;
- the HR44-02 helpers: `FAULT_SNAPSHOT`, `SNAPSHOT_MODULES`, `_case_tree_bytes`,
  `_snapshot_then`, `_restore_case_tree`, `_rebindings_since`, `_module_rebindings` and
  `_unfault_restore_and_check`;
- `FRESH_FAILED_RESTORED_TABLE` and `FRESH_FAILED_TREE_CHANGES`.

It also adds 47 test nodes (10 + 10 + 1 + 1 + 20 + 5). No import was added, and no existing line
was edited.

### RED (Task 1), `$SP/44-16-red-1.txt`, verbatim

```
entry module: C:\temp\standars\hayes-verify\src\hayes_verify\run_service_entry.py
(i) HR44-04 sibling exclusivity DISARMED: AssertionError at test_each_seal_plant_leaves_every_sibling_source_unchanged:3643: assert [name for name, names in observed.items() if "phantom.json" in names] == [path]
(i) HR44-04 sibling exclusivity RESTORED: returned
(ii) HR44-01 sited spent exclusivity DISARMED: AssertionError at test_each_sited_seal_plant_fires_at_its_own_call_site_only:3679: assert [name for name, names in observed.items() if "phantom.json" in names] == [path]
(ii) HR44-01 sited spent exclusivity RESTORED: returned
(iii) HR44-01 spent vs sited DISARMED: AssertionError at test_the_spent_plant_key_matches_the_resume_authorization_site_and_the_sited_plant_does_not:3727: assert sited[CROSSTALK_PATH] == EXPECTED_CROSSTALK_BOUNDARIES, sited
(iii) HR44-01 spent vs sited RESTORED: returned
(iv) HR44-02 tree restore DISARMED: AssertionError at _unfault_restore_and_check:3606: assert _case_tree_bytes(root) == FAULT_SNAPSHOT["tree"]
(iv) HR44-02 tree restore RESTORED: returned
(v) HR44-02 leaked binding DISARMED: AssertionError at _unfault_restore_and_check:3605: assert _module_rebindings() == []
(v) HR44-02 leaked binding RESTORED: returned
(vi) HR44-02 disclosure DISARMED: AssertionError at test_only_the_criteria_writing_faults_leave_the_case_tree_changed:3792: assert changed == FRESH_FAILED_TREE_CHANGES[path], changed
(vi) HR44-02 disclosure RESTORED: returned
(vii) restored completeness DISARMED: AssertionError at test_every_fresh_failed_seal_write_boundary_has_two_rows_over_a_restored_case_tree:3735: assert observed == EXPECTED_FRESH_FAILED_BOUNDARIES
(vii) restored completeness RESTORED: returned
(viii) test_fresh_failed_matrix_rows[63] RESTORED: returned
(viii) test_every_fresh_failed_seal_write_boundary_has_two_rows RESTORED: returned
tracked files untouched: True
scratch stores left: []
```

Each of legs (i)-(vii) failed with a real `AssertionError` at its named line, and each restored
call returned. Leg (viii)'s two calls (44-15's own checks, with no disarm) returned.

Every disarm was made in memory, through a `pytest.MonkeyPatch()` bound to `mp`. Leg (iii)'s
test calls `monkeypatch.undo()` between its two halves, so its disarm went through a second
in-memory `pytest.MonkeyPatch()` that the test never sees, undone in `finally` (see Deviations).
Stores used the prefix `44-16-red1-` under `$SP` and were removed (`scratch stores left: []`).

### Runs (Task 1)

| File | Summary line |
|------|--------------|
| `$SP/44-16-s9-1.txt` (S9 sweep node) | `1 passed in 20.76s` |
| `$SP/44-16-cm-1.txt` (crash matrix alone) | `190 passed in 93.28s (0:01:33)` |
| `$SP/44-16-ll-1.txt` (line-length regression, after commit A) | `8 passed in 2.33s` |

In `tests/suite_estimates.json`, only the crash-matrix entry was refreshed: `seconds` to `93.28`,
`summary_line` to `"190 passed in 93.28s"`.

## Task 2: commit B `e737b21e81`

The append follows Task 1's last test, under the banner "Gap closure 44-16: the VERIFY FAILED arm,
RESUME to its seal, and FINISH_SEAL over BLOCKED and FAILED (R44-53, HR44-03)". It adds:
- the `Final` literal constants `EXTRA_SEAL_*`, `FIRST_EXTRA_SEAL_ROW`,
  `EXPECTED_EXTRA_SEAL_BOUNDARIES` and `EXTRA_ACQUIRING_ROWS`;
- the exemption constants `SC5_UNRULED_EXCEPTION_ROWS` / `SC5_UNRULED_EXCEPTION_PROBLEMS` (R44-56)
  and `R44_13_RULED_ROWS` / `R44_13_RULED_PROBLEMS` (R44-13);
- `EXTRA_SEAL_ROWS`: 22 literal 12-column tuples;
- `EXPECTED_SEAL_CALL_SITES` and `SEAL_CALL_SITE_SOURCES`;
- `_raise_planted_uncoded_error`, `_extra_seal_set_up`, `_install_extra_seal_fault`,
  `EXTRA_SEAL_TABLE` and `extra_seal_row_problems`;
- 42 test nodes (1 + 1 + 4 + 1 + 22 + 1 + 10 + 1 + 1).

No Task 1 or 44-15 helper was edited.

### RED (Task 2), `$SP/44-16-red-2.txt`, verbatim

```
entry module: C:\temp\standars\hayes-verify\src\hayes_verify\run_service_entry.py
(i) problems under the sited resume plant: ['missing row resume 6 phantom.json after', 'missing row resume 6 phantom.json before', 'missing row resume 7 terminal.json after', 'missing row resume 7 terminal.json before', 'missing row resume 8 0007-SEALED.json after', 'missing row resume 8 0007-SEALED.json before', 'unexpected row resume 6 terminal.json before', 'unexpected row resume 6 terminal.json after', 'unexpected row resume 7 0007-SEALED.json before', 'unexpected row resume 7 0007-SEALED.json after']
(i) extra completeness, sited resume plant DISARMED: AssertionError at test_every_extra_seal_write_boundary_has_two_rows:4525: assert observed == EXPECTED_EXTRA_SEAL_BOUNDARIES
(i) extra completeness, sited resume plant RESTORED: returned
(ii) verify_failed plant, clean-run check: returned
(ii) verify_failed plant, recovery check: returned
(ii) verify_failed plant, VERIFY check: returned
(ii) verify_failed plant, seal check: returned
(ii) verify_failed plant, fresh FAILED check: returned
(ii) resume plant, clean-run check: returned
(ii) resume plant, recovery check: returned
(ii) resume plant, VERIFY check: returned
(ii) resume plant, seal check: returned
(ii) resume plant, fresh FAILED check: returned
(ii) finish_blocked plant, clean-run check: returned
(ii) finish_blocked plant, recovery check: returned
(ii) finish_blocked plant, VERIFY check: returned
(ii) finish_blocked plant, seal check: returned
(ii) finish_blocked plant, fresh FAILED check: returned
(ii) finish_failed plant, clean-run check: returned
(ii) finish_failed plant, recovery check: returned
(ii) finish_failed plant, VERIFY check: returned
(ii) finish_failed plant, seal check: returned
(ii) finish_failed plant, fresh FAILED check: returned
(iii) dropped-row control DISARMED: AssertionError at test_the_extra_seal_completeness_check_fires_when_a_row_is_dropped:4536: assert seal_matrix_problems(EXTRA_SEAL_TABLE, dropped, expected) == [
(iii) dropped-row control RESTORED: returned
(iv) resume control, no plant DISARMED: AssertionError at test_the_extra_seal_completeness_check_fires_when_the_seal_gains_a_publish:4553: assert observed[path] == EXTRA_SEAL_PHANTOM_OBSERVED[path], observed
(iv) resume control, no plant RESTORED: returned
(v) resume control, 5-tuple plant only DISARMED: AssertionError at test_the_extra_seal_completeness_check_fires_when_the_seal_gains_a_publish:4562: assert clean == EXPECTED_BOUNDARIES
(v) resume control, 5-tuple plant only RESTORED: returned
(vi) by-hand AST check DISARMED: AssertionError at test_the_extra_seal_rows_are_spelled_by_hand:4635: assert len(values) == 1 and assigned == []
(vi) by-hand AST check RESTORED: returned
(vii) row 84 exit 31 DISARMED: AssertionError at test_extra_seal_matrix_rows:4652: assert extra_seal_row_problems(row, observed) == [], (
(vii) row 84 exit 31   message: ['exit: expected 31, observed 33']
(vii) row 84 as written RESTORED: returned
(vii) row 87 acquisitions (0, 1) DISARMED: AssertionError at test_extra_seal_matrix_rows:4652: assert extra_seal_row_problems(row, observed) == [], (
(vii) row 87 acquisitions (0, 1)   message: ['acq_next: expected 0, observed 1']
(vii) row 87 as written RESTORED: returned
(viii) call-site pin, extra _run_opened site DISARMED: AssertionError at test_every_seal_call_site_is_pinned_and_named:4678: assert set(SEAL_CALL_SITE_SOURCES) == {
(viii) call-site pin, extra _run_opened site RESTORED: returned
(ix) earlier sited finish plant vs extra sources DISARMED: AssertionError at test_each_earlier_sited_plant_leaves_the_extra_sources_unchanged:4718: assert observed == EXPECTED_EXTRA_SEAL_BOUNDARIES
(ix) earlier sited finish plant vs extra sources RESTORED: returned
(ix) finish-state test DISARMED: AssertionError at test_the_finish_plant_fires_on_every_finish_seal_state_and_the_sited_ones_do_not:4754: assert [name for name, names in sited.items() if "phantom.json" in names] == [path], sited
(ix) finish-state test RESTORED: returned
(x) extra fault not removed, row 83 DISARMED: AssertionError at _unfault_restore_and_check:3605: assert _module_rebindings() == []
(x) extra fault not removed, row 83 RESTORED: returned
(xi) SC5_UNRULED_EXCEPTION_ROWS = (84, 85, 86) DISARMED: AssertionError at test_sc5_is_not_met_for_rows_84_and_85_under_r44_56:4769: assert SC5_UNRULED_EXCEPTION_ROWS == (84, 85)
(xi) SC5_UNRULED_EXCEPTION_ROWS = (84, 85, 86) RESTORED: returned
(xii) SC5_UNRULED_EXCEPTION_ROWS = (), row 84 DISARMED: AssertionError at test_extra_seal_matrix_rows:4652: assert extra_seal_row_problems(row, observed) == [], (
(xii) SC5_UNRULED_EXCEPTION_ROWS = (), row 84   message: ['SC5 final_event_last: the run does not end with its final event', "SC5 seal_problems: ('TERMINAL_RECORD_ORPHANED',)"]
(xii) SC5_UNRULED_EXCEPTION_ROWS = (), row 84 RESTORED: returned
(xiii) set-up leak, row 103 DISARMED: AssertionError at _extra_seal_set_up:4466: assert _rebindings_since(before) == []
(xiii) set-up leak, row 103 RESTORED: returned
(xiv) verify_failed control, 5-tuple plant only DISARMED: AssertionError at test_the_extra_seal_completeness_check_fires_when_the_seal_gains_a_publish:4566: assert recovered == EXPECTED_RECOVERY_BOUNDARIES
(xiv) verify_failed control, 5-tuple plant only RESTORED: returned
tracked files untouched: True
entry._bound_files_unchanged is the original: True
scratch stores left: []
```

Legs (i) and (iii)-(xiv) each failed with a real `AssertionError` at the named line, and each
restored call returned. In leg (ii), all twenty earlier-check calls returned.

Leg (xii)'s printed problems are exactly the two SC5 strings. Legs (iv), (v), (ix), (xii) and
(xiv) hold their disarm on a second in-memory `pytest.MonkeyPatch()`, because the test under
attack calls `monkeypatch.undo()` before the checked line (see Deviations). Stores used the prefix
`44-16-red2-` and were removed.

### Runs (Task 2)

| File | Summary line |
|------|--------------|
| `$SP/44-16-s9-2.txt` (S9 sweep node) | `1 passed in 20.79s` |
| `$SP/44-16-cm-2.txt` (crash matrix alone) | `232 passed in 125.55s (0:02:05)` |
| `$SP/44-16-ll-2.txt` (line-length regression, after commit B) | `8 passed in 2.31s` |

In `tests/suite_estimates.json`, only the crash-matrix entry was refreshed, to `125.55` /
`"232 passed in 125.55s"`. `tests/suite_shards.json` was not edited.

## Task 3: gates

No repository file was edited between the start of gate (a) and the end of the purity run.
Before gate (a), the porcelain read `268` and venv python processes read `0`.

| Gate | File | Summary line |
|------|------|--------------|
| (a) phase subset, exactly 44-15's gate (a) | `$SP/44-16-gate-a.txt` | `878 passed in 433.28s (0:07:13)` |
| consumption-record file, after (a) | `$SP/44-16-cr.txt` | `25 passed in 36.94s` |
| purity node | `$SP/44-16-purity.txt` | `1 passed in 0.09s` |

- Gate (a) matches the pre-registered **878 passed** (789 + 47 + 42), with 0 failed and 0 errors.
  `grep -ci "failed\|error"` on the file printed `0`.
- (b) `git -C C:/temp/standars/hayes-verify diff --quiet -- pyproject.toml src contracts .gitignore
  schemas; echo EXIT=$?` printed `EXIT=0`.
- The porcelain after the gates read `268`.

## Threat register

- T-44-67: the named tests exist and pass in `$SP/44-16-cm-2.txt` and gate (a). They are:
  - `test_each_sited_seal_plant_fires_at_its_own_call_site_only`;
  - `test_the_spent_plant_key_matches_the_resume_authorization_site_and_the_sited_plant_does_not`;
  - `test_the_extra_seal_completeness_check_fires_when_the_seal_gains_a_publish`;
  - `test_each_earlier_sited_plant_leaves_the_extra_sources_unchanged`;
  - `test_every_seal_call_site_is_pinned_and_named`.

  RED legs (ii) and (iii) of red-1 and (v), (viii) and (ix) of red-2 show them live.
- T-44-68: `test_each_seal_plant_leaves_every_sibling_source_unchanged` and the finish-state test
  pass. Red-1 leg (i) shows them live.
- T-44-69: `_unfault_restore_and_check` runs in every restored-table and extra-table sealing
  invocation. Red-1 legs (iv) and (v) and red-2 leg (x) show it live.
- T-44-69b: `test_only_the_criteria_writing_faults_leave_the_case_tree_changed` passes. Red-1 leg
  (vi) shows it live.
- T-44-70, T-44-71 and T-44-72: the extra completeness test, the per-path phantom controls and
  rows 83-104 pass.
- T-44-72b: `test_the_extra_seal_rows_are_spelled_by_hand` passes. Red-2 leg (vi) shows it live
  (an `Assign` appended in memory through a rebound `Path.read_text`).
- T-44-73: rows 84-86 assert exit 33, `STORE_LOG_NOT_INTACT` and the exact exempted strings.
  Red-2 legs (vii) and (xii) show this live. This pins behaviour and accepts nothing.
- T-44-76: `test_sc5_is_not_met_for_rows_84_and_85_under_r44_56` passes. Red-2 legs (xi) and (xii)
  show it live. `EXTRA_SEAL_FINDINGS` count is `0`.
- T-44-74: every control asserts its literal phantom observation. Both RED files show only
  `AssertionError` at the named lines, with tracked files untouched `True`.
- T-44-75: `_extra_seal_set_up`'s `_rebindings_since(before) == []` passes on every start. Red-2
  leg (xiii) shows it live.
- T-44-54c: see the append-only checks above.
- T-44-44f: the S9 node passed after each edit, and the whole consumption-record file passed.
- T-44-32g: covered by gate (a).
- T-44-31g: `EXIT=0`.
- T-44-20: covered by the purity node.
- T-44-21: porcelain read 268 after each commit and after the gates.

## Deviations from Plan

No pre-registered figure differed, and no S15 trigger fired. These are minor departures; none of
them changes an existing line.

1. **RED script fixes (two reruns).** In the first run of red-1, leg (iii) returned instead of
   failing. In the first run of red-2, leg (xii) returned instead of failing.
   - Cause: in both, the test under attack calls `monkeypatch.undo()` before the checked line.
     That undid the script's disarm, which was installed on the same `mp`.
   - Fix: the script was changed to hold those disarms (and, by the same reasoning, legs (iv),
     (v), (ix) and (xiv) of red-2) on a second in-memory `pytest.MonkeyPatch()` the test never
     sees, undone in `finally`.
   - Both scripts were then rerun in full. The verbatim outputs above are the reruns.
   - No test was changed, and no disarm touched a file on disk.
2. **Call-site test assertion order.** `test_every_seal_call_site_is_pinned_and_named` puts the
   set-equality assertion first, then the reason-list equality. The plan lists them in the other
   order, but red-2 leg (viii) names the set-equality line. An extra `_run_opened` site also
   changes the reason list, so with the plan's order the leg would have failed one assertion
   earlier.
3. **One extra assertion.** The same test also asserts `tuple(sites) == SEAL_CALL_SITE_FUNCTIONS`,
   so the Task 1 constant the plan defines is used.
4. **The planted-error stand-in.** `_extra_seal_set_up` and `_install_extra_seal_fault` share one
   module-level stand-in, `_raise_planted_uncoded_error`, which raises
   `KeyError("planted uncoded error")`. The plan describes it inline.
5. **The row test's failure message.** `test_extra_seal_matrix_rows`' first assertion carries
   `(extra_seal_row_problems(row, observed), observed)` as its message. This lets red-2 legs (vii)
   and (xii) print the problems list.
6. **Extra scratch files** the plan does not name:
   - `$SP/44-16-append-1.txt` and `$SP/44-16-append-2.txt`;
   - `$SP/44-16-build.py`;
   - `$SP/44-16-headm1.py` and `$SP/44-16-prefix.py` (prefix-check copies);
   - `$SP/44-16-SUMMARY-draft.md`.

## Self-Check

Before this SUMMARY's commit:
- `git rev-list HEAD | grep -cx` found `94100db86c...` and `e737b21e81...`;
- the fifteen new test functions (89 nodes) are in the tree and passed in gate (a);
- the scratch evidence files named above exist in `$SP`.

## Self-Check: PASSED
