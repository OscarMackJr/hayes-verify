# 72-RREC-MEASURE -- RREC-01 write-point measurement (research Open Question 1)

Plan 72-01, agent-prepared measurement. It records outcomes; it rules nothing. Every option
below is agent-prepared, not ruled. No tracked file outside `.planning/` was edited, and the real
`.planning/` received no v6.7 record or marker.

## Method

- PLAN_BASE `262a85abba94bb066599e61fdf1be1fe81843a5c`; PORC0 266 (full porcelain count).
- Copy (agent pick, not a ruling: the 72-RESEARCH.md scratch-copy method): `shutil.copytree` of
  `src`, `tests`, `docs`, `schemas`, `contracts`, `examples`, `registry` and `pyproject.toml` into
  `SCRATCH/72-01-copy/`, ignoring `__pycache__` and `.pytest-temp` (719 files, `COPY_OK`). No `.git`
  and no `.planning` were copied. The copy's `pyproject.toml` only gained `pythonpath = ["src"]`
  under `[tool.pytest.ini_options]`. SCRATCH is
  `C:/Users/OMack/AppData/Local/Temp/claude/s/108095367919/scratchpad/p72`.
- Interpreter: `C:/temp/standars/hayes-verify/.venv/Scripts/python.exe -m pytest -q -rA -p
  tests.aa4_suite_netblock --junitxml=<xml>`, run from the copy directory, in the background, one
  pytest at a time.
- File list (base and P1): the 39 `tests/test_run_service_*.py` files, `tests/test_v67_run_package.py`,
  `tests/test_v6_closing_packet.py`, and the scratch-only probe `tests/test_zz_scratch_probe.py`.
- Probe: `test_the_copy_imports_its_own_src` asserts `hayes_verify.run_service_entry.__file__` lies
  under the copy's `src`. It PASSED in every run (base, P1, P3, base re-run): the copy imported its
  own src, not the editable install.
- Comparison (agent pick, not a ruling): `SCRATCH/72-01-diff.py` reads `{node: outcome}` from the two
  junit XML files (passed / failed / error / skipped; absent counts) and prints one `CHANGED` line per
  difference, then `RED_SET <n>`. No outcome is read from an exit code.
- Pre-registered facts: every fact of 72-01-PLAN.md was confirmed by command into
  `SCRATCH/72-01-start.txt` (entry 2212 lines, store 904 lines, 39 files, `STORE_ATTRIBUTE_NAMES`
  69 names, `CASE_TREE_DIRECTORIES` holds `.planning/`, `_case` creates `.git`, `evidence`,
  `generated`, `.planning`; `RSA-V67` absent from tests and src).
- P1 design, exactly as 72-01-PLAN.md Task 2 states it, applied only inside
  `SCRATCH/72-01-copy/src/hayes_verify/` by `SCRATCH/72-01-patch-p1.py` (unified diff against the
  real src: `SCRATCH/72-01-p1.diff`):
  - Store, appended after its last line: `V67_CONSUMPTION_RECORD_NAME =
    "v6.7-RISKMVP-CONSUMPTION.json"`; `V67_CLOSE_MARKER_RELATIVE_PATHS =
    (".planning/v6.7-MILESTONE-AUDIT.md", ".planning/milestones/v6.7-MILESTONE-AUDIT.md")`;
    `v67_close_marker_exists(*, repository_root)` (any marker `exists() or is_symlink()`);
    `v67_consumption_record_exists(*, repository_root)` (same test on
    `repository_root / ".planning" / V67_CONSUMPTION_RECORD_NAME`);
    `publish_v67_consumption_record(data, *, repository_root)`: `tempfile.mkstemp` in that
    `.planning` directory, an `os.write` loop, `os.fsync`, `os.close`, `os.link` to the record name,
    then `_remove_temporary`; `FileExistsError` -> read the existing bytes: equal returns, else
    `StoreRefusedError(STORE_RECORD_EXISTS, detail=V67_CONSUMPTION_RECORD_NAME)`; any other `OSError`
    -> `_write_failed`. Not routed through `_publish_exclusive`.
  - Entry: `SVC_AUTHORIZATION_EXPIRED` and `SVC_CONSUMPTION_RECORD_EXISTS` (beside
    `SVC_STORE_RETAINED_OVERLAP`), both added to the exit-35 tuple of `exit_code_of`;
    `_v67_start_refusal(repository_root)` (close marker first, then the record); in `run`, directly
    after `if found is not None: return found`, the refusal returns `_envelope(reason_code=code)`
    (new starts only, R72-03); `_v67_record_bytes(request, run_id, manifest_bytes)` =
    `chain.record_bytes` of `{record_kind: V67_RISKMVP_CONSUMPTION, schema_version: 1,
    authorization_id, run_id, manifest_sha256, target_repository, commit_sha}` (no time field);
    in `_run_opened`, as its own statement inside the outer `try`, immediately before the inner
    `try:` holding `store.publish_consumption(`, `store.publish_v67_consumption_record(...)`.
    The two helpers sit directly before `def run(`.
- Run summaries (last pytest line, informational; RED_SET is from the XML):
  - base: `86 failed, 1487 passed, 1 error in 436.63s (0:07:16)`
  - P1: `404 failed, 1169 passed, 1 error in 481.48s (0:08:01)`
  - P3 base re-run: `15 failed, 755 passed, 2 warnings in 303.84s (0:05:03)`
  - P3: `16 failed, 754 passed in 295.68s (0:04:55)`

## P1 -- the D72-02 design

`BASE_NODES 1574 PROTO_NODES 1574`. Every CHANGED line verbatim, each tagged. Classification: IN_SEAM_PIN only when the
file is `tests/test_run_service_entry_gates.py` or `tests/test_run_service_store_gates.py` AND the
failure message names a pin the prototype's own additions explain; every other node is OUT_OF_SEAM.

Tally by file: `tests/test_run_service_command.py` 1 OUT_OF_SEAM, `tests/test_run_service_crash_matrix.py` 310 OUT_OF_SEAM, `tests/test_run_service_duplicate.py` 1 OUT_OF_SEAM, `tests/test_run_service_single_use.py` 2 OUT_OF_SEAM; `tests/test_run_service_store_gates.py` 4 IN_SEAM_PIN.

What the failure messages say (from `SCRATCH/72-01-msgs-p1.txt`):

- crash matrix (310 nodes): the case tree after a run now holds
  `.planning/v6.7-RISKMVP-CONSUMPTION.json`, an unentitled tree change against `PRISTINE_CASE_TREE`
  and the fault entitlements (e.g. `test_only_the_criteria_writing_faults_leave_the_case_tree_changed`:
  `'.planning/v6.7-RISKMVP-CONSUMPTION.json' != 'docs/demo3/CRITERIA_RULING_RECORD.json'`).
- `test_run_service_command.py::test_the_command_reads_the_consumption_ledger`: a second, different
  request in the same case repository is refused `SVC_CONSUMPTION_RECORD_EXISTS` (exit 35) where the
  test pins exit 32 (the store ledger's spent-authorization journal).
- `test_run_service_duplicate.py::test_the_duplicate_check_is_load_bearing`: with the duplicate check
  disarmed the pin expects `STORE_RECORD_EXISTS`; the new start refusal answers
  `SVC_CONSUMPTION_RECORD_EXISTS` first.
- `test_run_service_single_use.py` (2): a later new start in the same repository root is refused
  `SVC_CONSUMPTION_RECORD_EXISTS` where the tests pin `REQUEST_JOURNALED` / `RUN_OPENED`.
- store gates (4, IN_SEAM_PIN): `record_mutation_problems` reports `_remove_temporary call sites: 2`
  (the new publish function is the second caller); the three attribute-read plant tests see the same
  problem through their `file` refuser.

```
CHANGED tests/test_run_service_command.py::test_the_command_reads_the_consumption_ledger passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[01-manifest.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[02-manifest.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[03-0001-RECEIVED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[04-0001-RECEIVED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[05-0002-VALIDATED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[06-0002-VALIDATED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[07-0003-AUTHORIZED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[08-0003-AUTHORIZED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[09-RSA-PHASE41-TEST-01.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[10-RSA-PHASE41-TEST-01.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[11-0004-CONSUMED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[12-0004-CONSUMED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[13-0005-ACQUIRING.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[14-0005-ACQUIRING.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[15-0006-EVALUATING.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[16-0006-EVALUATING.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[17-package.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[18-package.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[19-terminal.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[20-terminal.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[21-0007-SEALED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[22-0007-SEALED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[01-manifest.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[02-manifest.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[03-0001-RECEIVED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[04-0001-RECEIVED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[05-0002-VALIDATED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[06-0002-VALIDATED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[07-0003-AUTHORIZED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[08-0003-AUTHORIZED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[09-RSA-PHASE41-TEST-01.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[10-RSA-PHASE41-TEST-01.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[11-0004-CONSUMED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[12-0004-CONSUMED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[13-0005-ACQUIRING.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[14-0005-ACQUIRING.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[15-0006-EVALUATING.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[16-0006-EVALUATING.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[17-package.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[18-package.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[19-terminal.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[20-terminal.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[21-0007-SEALED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[22-0007-SEALED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[01-manifest.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[02-manifest.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[03-0001-RECEIVED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[04-0001-RECEIVED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[05-0002-VALIDATED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[06-0002-VALIDATED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[07-0003-AUTHORIZED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[08-0003-AUTHORIZED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[09-RSA-PHASE41-TEST-01.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[10-RSA-PHASE41-TEST-01.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[11-0004-CONSUMED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[12-0004-CONSUMED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[13-0005-ACQUIRING.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[14-0005-ACQUIRING.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[15-0006-EVALUATING.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[16-0006-EVALUATING.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[17-package.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[18-package.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[19-terminal.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[20-terminal.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[21-0007-SEALED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[22-0007-SEALED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_each_fault_changes_only_its_entitled_case_files[assembly_changed] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_each_fault_changes_only_its_entitled_case_files[assembly_refused] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_each_fault_changes_only_its_entitled_case_files[bound_changed] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_each_fault_changes_only_its_entitled_case_files[finish_failed] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_each_fault_changes_only_its_entitled_case_files[package_refused] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_each_fault_changes_only_its_entitled_case_files[raised] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_each_fault_changes_only_its_entitled_case_files[resume] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_each_fault_changes_only_its_entitled_case_files[verify_failed] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_each_fault_changes_only_its_entitlement_measured_before_the_restore[assembly_changed] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_each_fault_changes_only_its_entitlement_measured_before_the_restore[assembly_refused] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_each_fault_changes_only_its_entitlement_measured_before_the_restore[bound_changed] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_each_fault_changes_only_its_entitlement_measured_before_the_restore[finish_failed] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_each_fault_changes_only_its_entitlement_measured_before_the_restore[package_refused] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_each_fault_changes_only_its_entitlement_measured_before_the_restore[raised] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_each_fault_changes_only_its_entitlement_measured_before_the_restore[resume] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_each_fault_changes_only_its_entitlement_measured_before_the_restore[verify_failed] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_every_extra_seal_write_boundary_has_two_rows_with_the_tree_checked passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_every_fresh_failed_seal_write_boundary_has_two_rows_with_the_tree_checked passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[100-resume-0007-SEALED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[103-finish_failed-0007-FAILED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[104-finish_failed-0007-FAILED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[83-verify_failed-terminal.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[84-verify_failed-terminal.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[85-verify_failed-0007-FAILED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[86-verify_failed-0007-FAILED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[87-resume-RSA-PHASE41-TEST-01.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[88-resume-RSA-PHASE41-TEST-01.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[89-resume-0004-CONSUMED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[90-resume-0004-CONSUMED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[91-resume-0005-ACQUIRING.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[92-resume-0005-ACQUIRING.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[93-resume-0006-EVALUATING.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[94-resume-0006-EVALUATING.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[95-resume-package.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[96-resume-package.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[97-resume-terminal.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[98-resume-terminal.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[99-resume-0007-SEALED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[100-resume-0007-SEALED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[103-finish_failed-0007-FAILED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[104-finish_failed-0007-FAILED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[83-verify_failed-terminal.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[84-verify_failed-terminal.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[85-verify_failed-0007-FAILED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[86-verify_failed-0007-FAILED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[87-resume-RSA-PHASE41-TEST-01.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[88-resume-RSA-PHASE41-TEST-01.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[89-resume-0004-CONSUMED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[90-resume-0004-CONSUMED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[91-resume-0005-ACQUIRING.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[92-resume-0005-ACQUIRING.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[93-resume-0006-EVALUATING.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[94-resume-0006-EVALUATING.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[95-resume-package.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[96-resume-package.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[97-resume-terminal.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[98-resume-terminal.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[99-resume-0007-SEALED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[100-resume-0007-SEALED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[103-finish_failed-0007-FAILED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[104-finish_failed-0007-FAILED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[83-verify_failed-terminal.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[84-verify_failed-terminal.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[85-verify_failed-0007-FAILED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[86-verify_failed-0007-FAILED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[87-resume-RSA-PHASE41-TEST-01.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[88-resume-RSA-PHASE41-TEST-01.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[89-resume-0004-CONSUMED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[90-resume-0004-CONSUMED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[91-resume-0005-ACQUIRING.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[92-resume-0005-ACQUIRING.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[93-resume-0006-EVALUATING.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[94-resume-0006-EVALUATING.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[95-resume-package.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[96-resume-package.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[97-resume-terminal.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[98-resume-terminal.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[99-resume-0007-SEALED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[100-resume-0007-SEALED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[87-resume-RSA-PHASE41-TEST-01.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[88-resume-RSA-PHASE41-TEST-01.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[89-resume-0004-CONSUMED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[90-resume-0004-CONSUMED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[91-resume-0005-ACQUIRING.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[92-resume-0005-ACQUIRING.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[93-resume-0006-EVALUATING.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[94-resume-0006-EVALUATING.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[95-resume-package.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[96-resume-package.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[97-resume-terminal.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[98-resume-terminal.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[99-resume-0007-SEALED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked[63-assembly_changed-terminal.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked[64-assembly_changed-terminal.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked[65-assembly_changed-0007-FAILED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked[66-assembly_changed-0007-FAILED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked[67-assembly_refused-terminal.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked[68-assembly_refused-terminal.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked[69-assembly_refused-0007-FAILED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked[70-assembly_refused-0007-FAILED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked[71-bound_changed-terminal.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked[72-bound_changed-terminal.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked[73-bound_changed-0007-FAILED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked[74-bound_changed-0007-FAILED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked[75-package_refused-terminal.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked[76-package_refused-terminal.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked[77-package_refused-0007-FAILED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked[78-package_refused-0007-FAILED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked[79-raised-terminal.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked[80-raised-terminal.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked[81-raised-0007-FAILED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked[82-raised-0007-FAILED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked[63-assembly_changed-terminal.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked[64-assembly_changed-terminal.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked[65-assembly_changed-0007-FAILED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked[66-assembly_changed-0007-FAILED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked[67-assembly_refused-terminal.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked[68-assembly_refused-terminal.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked[69-assembly_refused-0007-FAILED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked[70-assembly_refused-0007-FAILED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked[71-bound_changed-terminal.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked[72-bound_changed-terminal.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked[73-bound_changed-0007-FAILED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked[74-bound_changed-0007-FAILED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked[75-package_refused-terminal.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked[76-package_refused-terminal.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked[77-package_refused-0007-FAILED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked[78-package_refused-0007-FAILED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked[79-raised-terminal.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked[80-raised-terminal.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked[81-raised-0007-FAILED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked[82-raised-0007-FAILED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked[63-assembly_changed-terminal.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked[64-assembly_changed-terminal.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked[65-assembly_changed-0007-FAILED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked[66-assembly_changed-0007-FAILED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked[67-assembly_refused-terminal.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked[68-assembly_refused-terminal.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked[69-assembly_refused-0007-FAILED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked[70-assembly_refused-0007-FAILED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked[71-bound_changed-terminal.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked[72-bound_changed-terminal.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked[73-bound_changed-0007-FAILED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked[74-bound_changed-0007-FAILED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked[75-package_refused-terminal.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked[76-package_refused-terminal.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked[77-package_refused-0007-FAILED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked[78-package_refused-0007-FAILED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked[79-raised-terminal.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked[80-raised-terminal.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked[81-raised-0007-FAILED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked[82-raised-0007-FAILED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[63-assembly_changed-terminal.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[64-assembly_changed-terminal.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[65-assembly_changed-0007-FAILED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[66-assembly_changed-0007-FAILED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[67-assembly_refused-terminal.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[68-assembly_refused-terminal.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[69-assembly_refused-0007-FAILED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[70-assembly_refused-0007-FAILED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[71-bound_changed-terminal.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[72-bound_changed-terminal.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[73-bound_changed-0007-FAILED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[74-bound_changed-0007-FAILED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[75-package_refused-terminal.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[76-package_refused-terminal.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[77-package_refused-0007-FAILED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[78-package_refused-0007-FAILED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[79-raised-terminal.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[80-raised-terminal.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[81-raised-0007-FAILED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[82-raised-0007-FAILED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_only_the_criteria_writing_faults_leave_the_case_tree_changed[assembly_changed] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_only_the_criteria_writing_faults_leave_the_case_tree_changed[assembly_refused] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_only_the_criteria_writing_faults_leave_the_case_tree_changed[bound_changed] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_only_the_criteria_writing_faults_leave_the_case_tree_changed[package_refused] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_only_the_criteria_writing_faults_leave_the_case_tree_changed[raised] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_enumeration_and_the_case_tree_checked[35-interrupted-0004-CONSUMED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_enumeration_and_the_case_tree_checked[36-interrupted-0004-CONSUMED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_enumeration_and_the_case_tree_checked[37-interrupted-terminal.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_enumeration_and_the_case_tree_checked[38-interrupted-terminal.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_enumeration_and_the_case_tree_checked[39-interrupted-0005-FAILED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_enumeration_and_the_case_tree_checked[40-interrupted-0005-FAILED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_invocation_tree_checked[35-interrupted-0004-CONSUMED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_invocation_tree_checked[36-interrupted-0004-CONSUMED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_invocation_tree_checked[37-interrupted-terminal.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_invocation_tree_checked[38-interrupted-terminal.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_invocation_tree_checked[39-interrupted-0005-FAILED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_invocation_tree_checked[40-interrupted-0005-FAILED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_publishes_pinned[35-interrupted-0004-CONSUMED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_publishes_pinned[36-interrupted-0004-CONSUMED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_publishes_pinned[37-interrupted-terminal.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_publishes_pinned[38-interrupted-terminal.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_publishes_pinned[39-interrupted-0005-FAILED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_publishes_pinned[40-interrupted-0005-FAILED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_code_classes_and_read_path_checked[57-race-terminal.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_code_classes_and_read_path_checked[58-race-terminal.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_code_classes_and_read_path_checked[59-race-0004-BLOCKED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_code_classes_and_read_path_checked[60-race-0004-BLOCKED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_code_classes_and_read_path_checked[61-finish-0007-SEALED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_code_classes_and_read_path_checked[62-finish-0007-SEALED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[57-race-terminal.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[58-race-terminal.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[59-race-0004-BLOCKED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[60-race-0004-BLOCKED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[61-finish-0007-SEALED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[62-finish-0007-SEALED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_the_next_invocation_tree_checked[57-race-terminal.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_the_next_invocation_tree_checked[58-race-terminal.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_the_next_invocation_tree_checked[59-race-0004-BLOCKED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_the_next_invocation_tree_checked[60-race-0004-BLOCKED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_the_next_invocation_tree_checked[61-finish-0007-SEALED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_the_next_invocation_tree_checked[62-finish-0007-SEALED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_the_next_publishes_pin_fires_on_a_phantom_keyed_on_the_residue[10] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_the_next_publishes_pin_fires_on_a_phantom_keyed_on_the_residue[1] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_the_next_publishes_pin_fires_on_a_phantom_keyed_on_the_residue[21] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_the_next_publishes_pin_fires_on_a_phantom_keyed_on_the_residue[2] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_the_next_publishes_pin_fires_on_a_phantom_keyed_on_the_residue[35] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_the_next_publishes_pin_fires_on_a_phantom_keyed_on_the_residue[36] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_the_next_publishes_pin_fires_on_a_residue_keyed_phantom[10] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_the_next_publishes_pin_fires_on_a_residue_keyed_phantom[1] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_the_next_publishes_pin_fires_on_a_residue_keyed_phantom[21] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_the_next_publishes_pin_fires_on_a_residue_keyed_phantom[2] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_the_next_publishes_pin_fires_on_a_residue_keyed_phantom[35] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_the_next_publishes_pin_fires_on_a_residue_keyed_phantom[36] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_the_pre_ledger_acquisition_exemption_is_row_87_only passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_the_row_checks_alone_stay_blind_to_the_residue_keyed_phantom[10] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_the_row_checks_alone_stay_blind_to_the_residue_keyed_phantom[1] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_the_row_checks_alone_stay_blind_to_the_residue_keyed_phantom[21] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_the_row_checks_alone_stay_blind_to_the_residue_keyed_phantom[2] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_the_row_checks_alone_stay_blind_to_the_residue_keyed_phantom[35] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_the_row_checks_alone_stay_blind_to_the_residue_keyed_phantom[36] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_verify_matrix_rows_with_code_classes_and_read_path_checked[41-verify-terminal.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_verify_matrix_rows_with_code_classes_and_read_path_checked[42-verify-terminal.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_verify_matrix_rows_with_code_classes_and_read_path_checked[43-verify-0007-SEALED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_verify_matrix_rows_with_code_classes_and_read_path_checked[44-verify-0007-SEALED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_verify_matrix_rows_with_enumeration_and_the_case_tree_checked[41-verify-terminal.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_verify_matrix_rows_with_enumeration_and_the_case_tree_checked[42-verify-terminal.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_verify_matrix_rows_with_enumeration_and_the_case_tree_checked[43-verify-0007-SEALED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_verify_matrix_rows_with_enumeration_and_the_case_tree_checked[44-verify-0007-SEALED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_verify_matrix_rows_with_the_next_invocation_tree_checked[41-verify-terminal.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_verify_matrix_rows_with_the_next_invocation_tree_checked[42-verify-terminal.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_verify_matrix_rows_with_the_next_invocation_tree_checked[43-verify-0007-SEALED.json-before] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_crash_matrix.py::test_verify_matrix_rows_with_the_next_invocation_tree_checked[44-verify-0007-SEALED.json-after] passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_duplicate.py::test_the_duplicate_check_is_load_bearing passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_single_use.py::test_a_failed_run_spends_its_authorization_and_a_further_attempt_is_a_new_request passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_single_use.py::test_an_expired_authorization_cannot_start_a_run passed -> failed OUT_OF_SEAM
CHANGED tests/test_run_service_store_gates.py::test_a_positional_class_pattern_is_refused_by_the_match_class_rule passed -> failed IN_SEAM_PIN
CHANGED tests/test_run_service_store_gates.py::test_a_starred_getattr_is_refused_only_by_the_starred_clause passed -> failed IN_SEAM_PIN
CHANGED tests/test_run_service_store_gates.py::test_every_attribute_read_plant_is_refused passed -> failed IN_SEAM_PIN
CHANGED tests/test_run_service_store_gates.py::test_the_store_offers_no_delete_and_no_overwrite passed -> failed IN_SEAM_PIN
```

RED_SET 318

## P3 -- option B

Run because P1 has OUT_OF_SEAM nodes. Built as `SCRATCH/72-01-copy-p3/` (a copy of the P1 copy) by
`SCRATCH/72-01-patch-p3.py` (diff against P1: `SCRATCH/72-01-p3-vs-p1.diff`): the `_run_opened` write
removed; the record written from `main()` immediately before it calls `run(...)`, built from the
request's authorization id and `request_contract.request_digest(request)` instead of the run id and
manifest digest. Executor adaptation (recorded as a deviation, not a ruling): taken literally, a
record written before `run()` would make `run()`'s own new-start refusal refuse every start that
`main()` makes, so in P3 the refusal moved with the write into `main()`: close marker first
(`SVC_AUTHORIZATION_EXPIRED`), then the publish, idempotent for the same request bytes (a duplicate or
resume of the same request proceeds), other bytes -> `SVC_CONSUMPTION_RECORD_EXISTS` (exit 35); a
request whose digest cannot be minted writes nothing and `run()` refuses it at its own checks. `run()`
carries no v6.7 code in P3, so a caller of `run()` other than `main()` is neither refused nor recorded.

Files (base re-run from a fresh unmodified copy `SCRATCH/72-01-copy-base/`, and P3, same list):
`tests/test_run_service_command.py`, `tests/test_run_service_retained_entry.py`,
`tests/test_run_service_retained_gaps.py`, `tests/test_run_service_single_use.py` (the four that
drive `entry.main`) plus the P1 OUT_OF_SEAM files `tests/test_run_service_crash_matrix.py` and
`tests/test_run_service_duplicate.py`, and the probe. The store gates were not re-run for P3; the
store addition is identical to P1's, so its 4 IN_SEAM_PIN nodes apply unchanged.

`BASE_NODES 770 PROTO_NODES 770`.

```
CHANGED tests/test_run_service_command.py::test_the_command_reads_the_consumption_ledger passed -> failed OUT_OF_SEAM
```

RED_SET 1

## Option D

Write only under the v6.7 authorization id `RSA-V67-RISKMVP-42AA362C` at the D72-02 point; the
refusal unchanged for every id. Not run; the evidence is the grep:

```
$ grep -rn "RSA-V67" SCRATCH/72-01-copy/tests
exit=1 (1 = no match)
```

No existing test uses that id, so no existing test takes the write and no existing test repository
ever holds the record; the refusal never fires for them. Red set over existing tests: 0 OUT_OF_SEAM by
construction. The store addition is the same as P1's, so the 4 IN_SEAM_PIN store-gate nodes still
apply.

## Options for the developer

Each option is agent-prepared, not ruled. No executor chooses one.

- **A** (agent-prepared, not ruled) -- keep the D72-02 design and edit the byte-pinned tests through
  `ADMISSION_CHAIN` rows, one ruling per file, plus a Phase 72 seam amendment. OUT_OF_SEAM files: `tests/test_run_service_command.py` (1), `tests/test_run_service_crash_matrix.py` (310), `tests/test_run_service_duplicate.py` (1), `tests/test_run_service_single_use.py` (2). Red set 314 OUT_OF_SEAM nodes.
- **B** (agent-prepared, not ruled) -- write from `main()` before `run()` (moves the D72-02
  point). P3 red set: 1 (`tests/test_run_service_command.py::test_the_command_reads_the_consumption_ledger`, OUT_OF_SEAM, so B also needs one test ruling and
  a seam amendment), plus the 4 IN_SEAM_PIN store-gate nodes. B leaves direct `run()` callers
  unrecorded and unrefused (P3 adaptation above).
- **C** (agent-prepared, not ruled) -- skip the write when the `.planning` directory is absent. Not
  prototyped: every `_case` repository carries `.planning/`, so its red set equals P1's
  (314 OUT_OF_SEAM). Research: NOT recommended.
- **D** (agent-prepared, not ruled) -- write only under the v6.7 authorization id
  `RSA-V67-RISKMVP-42AA362C` at the D72-02 point, the refusal unchanged for every id (narrows
  RREC-01's write to the v6.7 run). Red set 0 OUT_OF_SEAM over existing tests, plus the 4
  IN_SEAM_PIN store-gate nodes.

## IN_SEAM pin updates

For the 4 IN_SEAM_PIN nodes (all from one pin), the edit plan 72-02 would make, under whichever option
is ruled (every option keeps `publish_v67_consumption_record`):

- File `tests/test_run_service_store_gates.py`, function `record_mutation_problems`: the clause
  `if len(remove_calls) != 1:` -> `_remove_temporary call sites: <n>` (R42-01: one caller of
  `_remove_temporary`). Old value: exactly 1 call site (inside `_publish_exclusive`). New value: two
  call sites, one in `_publish_exclusive` and one in `publish_v67_consumption_record`, each argument
  still required to be the `mkstemp` name of its own enclosing function (the `else:` branch generalised
  from `remove_calls[0]` to every call).
- Same file, plant `second_remove_temporary_call`: its source is the synthetic `_CLEAN_STORE`
  (one caller) plus an appended `extra` caller, and it pins the text
  `_REMOVE_TEMPORARY + " call sites: 2"`. A bare count change to 2 would let that plant pass (it
  stayed green under P1 only because the plant does not read the real store). The pin edit
  therefore needs the count replaced by an allowlist of enclosing functions
  (`_publish_exclusive`, `publish_v67_consumption_record`, at most one call each), with the plant's
  expected text changed to the allowlist problem for a call in `extra` (exact text set by 72-02).
- No entry-gate node changed and `test_the_store_calls_through_subscripts_only_at_pinned_sites` stayed
  green, so `STORE_ATTRIBUTE_NAMES` (69 names) needs no change for this design.
- Alternative a plan could take instead of the pin edit (agent note, not measured): route the new
  publish through one shared temporary-write helper so `_remove_temporary` keeps a single call site;
  it must not route through `_publish_exclusive` (research anti-pattern, write-boundary rows).

## Not measured here

87 nodes failed in BOTH base and P1 (the copy holds no `.git`, no `.planning` and nothing
outside the seven copied directories); they drop out of RED_SET. Verbatim from
`SCRATCH/72-01-diff-p1-both.txt`:

```
BOTH_FAILED tests/test_run_service_crash_matrix.py::test_every_swept_src_file_matches_its_head_blob failed failed
BOTH_FAILED tests/test_run_service_crash_matrix.py::test_no_other_src_module_has_unlisted_dynamic_name_access failed failed
BOTH_FAILED tests/test_run_service_crash_matrix.py::test_no_other_src_module_refers_to_the_seal failed failed
BOTH_FAILED tests/test_run_service_crash_matrix.py::test_no_other_tracked_src_module_introspects_frames failed failed
BOTH_FAILED tests/test_run_service_crash_matrix.py::test_no_other_tracked_src_module_reaches_entry_or_stores_its_globals failed failed
BOTH_FAILED tests/test_run_service_crash_matrix.py::test_no_other_tracked_src_module_reaches_the_entry_first_refusal failed failed
BOTH_FAILED tests/test_run_service_crash_matrix.py::test_no_other_tracked_src_module_rebinds_an_entry_global failed failed
BOTH_FAILED tests/test_run_service_crash_matrix.py::test_no_swept_src_file_holds_a_cr_after_crlf_stripping failed failed
BOTH_FAILED tests/test_run_service_crash_matrix.py::test_no_tracked_src_module_has_dynamic_resolution_reach failed failed
BOTH_FAILED tests/test_run_service_crash_matrix.py::test_no_tracked_src_module_has_unlisted_dynamic_name_access failed failed
BOTH_FAILED tests/test_run_service_crash_matrix.py::test_no_tracked_src_module_reaches_the_builtins_unlisted failed failed
BOTH_FAILED tests/test_run_service_crash_matrix.py::test_the_run_service_import_closure_holds_only_tracked_src failed failed
BOTH_FAILED tests/test_run_service_crash_matrix.py::test_the_tracked_run_service_files_are_pinned failed failed
BOTH_FAILED tests/test_run_service_crash_matrix.py::test_the_wide_fault_snapshot_covers_every_run_service_module failed failed
BOTH_FAILED tests/test_run_service_pins.py::test_every_pinned_file_has_its_blob_at_the_v6_opening_commit failed failed
BOTH_FAILED tests/test_run_service_pins.py::test_every_pinned_file_has_its_opening_blob_at_head failed failed
BOTH_FAILED tests/test_run_service_pins.py::test_the_crlf_allowlist_is_load_bearing failed failed
BOTH_FAILED tests/test_run_service_pins.py::test_the_glob_set_equals_the_set_at_the_v6_opening_commit failed failed
BOTH_FAILED tests/test_run_service_pins.py::test_the_opening_commit_is_an_ancestor_of_head failed failed
BOTH_FAILED tests/test_run_service_request.py::test_the_approved_profile_is_byte_unchanged failed failed
BOTH_FAILED tests/test_run_service_retained.py::test_verify_returns_the_set_view error error
BOTH_FAILED tests/test_run_service_retained_gaps.py::test_a_retained_response_with_a_forged_method_is_refused failed failed
BOTH_FAILED tests/test_run_service_retained_gates.py::test_the_transport_is_byte_unchanged failed failed
BOTH_FAILED tests/test_run_service_store.py::test_a_repository_root_that_is_not_a_repository_refuses failed failed
BOTH_FAILED tests/test_run_service_store.py::test_a_store_test_run_leaves_no_new_file_in_the_repository failed failed
BOTH_FAILED tests/test_run_service_store.py::test_junction_relative_and_share_spellings_are_refused_against_the_real_root failed failed
BOTH_FAILED tests/test_run_service_store.py::test_store_root_refusals_against_the_real_repository_root failed failed
BOTH_FAILED tests/test_run_service_store_gates.py::test_the_49_02_commit_kept_the_three_cited_store_lines failed failed
BOTH_FAILED tests/test_run_service_store_gates.py::test_the_block_check_binds_the_round_two_plant_text failed failed
BOTH_FAILED tests/test_run_service_store_gates.py::test_the_cited_store_line_check_is_load_bearing failed failed
BOTH_FAILED tests/test_v67_run_package.py::test_head_claude_md_is_the_8091_byte_base failed failed
BOTH_FAILED tests/test_v67_run_package.py::test_the_base_statement_check_is_load_bearing failed failed
BOTH_FAILED tests/test_v67_run_package.py::test_the_claude_md_base_check_is_load_bearing failed failed
BOTH_FAILED tests/test_v67_run_package.py::test_the_committed_claude_md_prefix_is_the_named_base failed failed
BOTH_FAILED tests/test_v67_run_package.py::test_the_overlap_clause_is_load_bearing failed failed
BOTH_FAILED tests/test_v67_run_package.py::test_the_pre_swap_commit_is_the_swap_parent_and_every_copy_equals_it failed failed
BOTH_FAILED tests/test_v67_run_package.py::test_the_v66_package_fails_the_v67_checks failed failed
BOTH_FAILED tests/test_v67_run_package.py::test_the_whole_file_claude_md_pin_is_load_bearing failed failed
BOTH_FAILED tests/test_v6_closing_packet.py::test_a_cited_edit_and_its_re_render_can_share_one_commit failed failed
BOTH_FAILED tests/test_v6_closing_packet.py::test_a_cited_name_its_module_lacks_is_a_problem failed failed
BOTH_FAILED tests/test_v6_closing_packet.py::test_a_cjk_numeral_is_swept failed failed
BOTH_FAILED tests/test_v6_closing_packet.py::test_a_derived_block_carries_only_a_pinned_locator failed failed
BOTH_FAILED tests/test_v6_closing_packet.py::test_a_digit_of_any_script_is_swept failed failed
BOTH_FAILED tests/test_v6_closing_packet.py::test_a_figure_command_is_regenerated_before_it_runs failed failed
BOTH_FAILED tests/test_v6_closing_packet.py::test_a_later_code_edit_moves_no_k_value failed failed
BOTH_FAILED tests/test_v6_closing_packet.py::test_a_later_value_change_moves_no_independent_route failed failed
BOTH_FAILED tests/test_v6_closing_packet.py::test_a_node_id_names_a_test_defined_in_its_file failed failed
BOTH_FAILED tests/test_v6_closing_packet.py::test_a_non_decimal_numeral_is_swept failed failed
BOTH_FAILED tests/test_v6_closing_packet.py::test_agent_recorded_quotes_are_swept failed failed
BOTH_FAILED tests/test_v6_closing_packet.py::test_agent_recorded_quotes_carry_no_figure_and_only_tracked_paths failed failed
BOTH_FAILED tests/test_v6_closing_packet.py::test_each_packet_sweep_is_load_bearing failed failed
BOTH_FAILED tests/test_v6_closing_packet.py::test_each_phase_success_criterion_cites_its_tests failed failed
BOTH_FAILED tests/test_v6_closing_packet.py::test_every_figure_traces_to_its_source failed failed
BOTH_FAILED tests/test_v6_closing_packet.py::test_every_item_has_its_presented_in_section failed failed
BOTH_FAILED tests/test_v6_closing_packet.py::test_every_quote_block_equals_its_source failed failed
BOTH_FAILED tests/test_v6_closing_packet.py::test_every_round_five_claim_form_is_caught failed failed
BOTH_FAILED tests/test_v6_closing_packet.py::test_every_round_four_claim_form_is_caught failed failed
BOTH_FAILED tests/test_v6_closing_packet.py::test_every_ruling_claim_form_is_caught failed failed
BOTH_FAILED tests/test_v6_closing_packet.py::test_from_k_on_the_packet_is_evaluated_at_k_alone failed failed
BOTH_FAILED tests/test_v6_closing_packet.py::test_k_values_are_bound_to_ks_own_tree failed failed
BOTH_FAILED tests/test_v6_closing_packet.py::test_one_figure_command_of_each_kind_reproduces_its_value failed failed
BOTH_FAILED tests/test_v6_closing_packet.py::test_py_and_gate_values_are_bound_to_this_repository failed failed
BOTH_FAILED tests/test_v6_closing_packet.py::test_py_and_gate_values_recompute_from_the_committed_blobs failed failed
BOTH_FAILED tests/test_v6_closing_packet.py::test_review_packet_is_the_renderers_output failed failed
BOTH_FAILED tests/test_v6_closing_packet.py::test_service_figures_are_derived_by_code failed failed
BOTH_FAILED tests/test_v6_closing_packet.py::test_sources_are_cited_by_content_not_by_commit failed failed
BOTH_FAILED tests/test_v6_closing_packet.py::test_the_committed_packet_passes_every_sweep failed failed
BOTH_FAILED tests/test_v6_closing_packet.py::test_the_debt_section_separates_ruled_asked_and_listed failed failed
BOTH_FAILED tests/test_v6_closing_packet.py::test_the_disclosures_are_quoted_not_assessed failed failed
BOTH_FAILED tests/test_v6_closing_packet.py::test_the_forks_ruled_are_listed_for_each_phase failed failed
BOTH_FAILED tests/test_v6_closing_packet.py::test_the_frozen_subprocesses_load_no_network_module failed failed
BOTH_FAILED tests/test_v6_closing_packet.py::test_the_frozen_tree_takes_a_full_commit_alone failed failed
BOTH_FAILED tests/test_v6_closing_packet.py::test_the_k_command_route_holds_under_a_non_ascii_temp_path failed failed
BOTH_FAILED tests/test_v6_closing_packet.py::test_the_k_route_is_load_bearing failed failed
BOTH_FAILED tests/test_v6_closing_packet.py::test_the_number_sweep_has_no_escape_route failed failed
BOTH_FAILED tests/test_v6_closing_packet.py::test_the_packet_carries_no_ruling_and_no_unmeasured_figure failed failed
BOTH_FAILED tests/test_v6_closing_packet.py::test_the_packet_opens_as_agent_prepared failed failed
BOTH_FAILED tests/test_v6_closing_packet.py::test_the_packet_states_the_claim_sweep_limits failed failed
BOTH_FAILED tests/test_v6_closing_packet.py::test_the_packet_states_the_number_sweep_limits failed failed
BOTH_FAILED tests/test_v6_closing_packet.py::test_the_questions_appear_exactly_as_pinned failed failed
BOTH_FAILED tests/test_v6_closing_packet.py::test_the_root_level_restriction_is_stated failed failed
BOTH_FAILED tests/test_v6_closing_packet.py::test_the_round_two_routes_around_the_number_sweep_are_closed failed failed
BOTH_FAILED tests/test_v6_closing_packet.py::test_the_ruled_items_are_cited_not_asked failed failed
BOTH_FAILED tests/test_v6_closing_packet.py::test_the_service_figures_are_read_at_k_alone failed failed
BOTH_FAILED tests/test_v6_closing_packet.py::test_the_shard_05_record_is_cited_with_its_figures failed failed
BOTH_FAILED tests/test_v6_closing_packet.py::test_the_tree_of_k_holds_ks_blobs failed failed
BOTH_FAILED tests/test_v6_closing_packet.py::test_the_whole_packet_assessment_sweep_is_load_bearing failed failed
```

Git-dependent tests are not measured by the scratch copy; they are covered by 72-02 Task 2's pre-commit run of the full tests/test_run_service_*.py set in the real tree, where a red outside the plan-named set is a STOP before C72-ENTRY.
A VERDICT PROCEED would therefore be conditional on that run; it does not clear those nodes.

VERDICT STOP
