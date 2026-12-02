---
phase: 69-run-package-final-suite-gates-owner-approval-and-go-no-go
plan: 03
subsystem: run-service terminal record
tags: [DSYN-01, D69-02, R69-01, R69-04, DOUT-01]
requires: [69-02 (C69-W producer, C69-R pre-registration), R69-03, R69-04]
provides: [C69-L, SYNTHETIC_CONTROLS_LABEL, synthetic_controls_label in the terminal record and schema]
affects: [69-04, 69-05, 69-06, 69-07]
key-files:
  modified:
    - src/hayes_verify/run_service_terminal.py
    - schemas/run_service_terminal_record.schema.json
key-decisions:
  - "R69-04 (developer, Adopt measured set): the 69-03 red-set cmp is against the 47-node list in 69-EXECUTE-RULINGS.md, not 69-PREREG.md § Expected reds at 69-03"
completed: 2026-12-02
---

# Phase 69 Plan 03: terminal-record synthetic-controls label (C69-L) Summary

Every terminal record the run service builds now carries the required field `synthetic_controls_label`. Its value
is the pre-registered LABEL, which says in words that EMS-CTRL-030/052/062/075 are synthetic. The schema requires
the field as a const in all three closed variants, and its bytes are exactly the committed producer's output.

## Fixed values

- P0 = `dfa8c9f310c532a2a9a57a08f8d0cd2007057e61`
- PLANS_COMMIT = `31ebd7586039d989c4fc22150be1a9bc2d353d2d`
- PLAN_BASE = `a75d2032ad611f248f93919dee5e208e4327ff54`. This is the R69-04 ruling commit. 69-03 was re-run from
  it. The first attempt's PLAN_BASE was `1b2ffb5693f37e8dc171582337984a287c8ab288`. That attempt was hand-reverted
  and committed nothing.
- Plan sha256 `f34314566c0e84ba57bba89edd3065d06693401212255ea83b016b6b830a333e`. 69-PREREG.md sha256
  `74fc0d2cdaa509f42fccd38ca4899b245bbb1086c8904857e18933da9dc00de2`. Both were unchanged, and neither was edited.
- Ancestry: PLANS_COMMIT 1, C69-R 1. Commit window: foreign count 0 at start.

## C69-L

`a0bea12ad4e1a431668e68f9e5507cd9c03e50c1` `feat(69-03): label controls 030/052/062/075 synthetic in the terminal
record (DSYN-01, D69-02, R69-01)`

```text
M	schemas/run_service_terminal_record.schema.json
M	src/hayes_verify/run_service_terminal.py
```

- Module: `SYNTHETIC_CONTROLS_LABEL: Final[str]` was added after `KNOWN_LIMITATIONS`. `"synthetic_controls_label"`
  was added to `TERMINAL_FIELDS` (13 -> 14), to the dict `terminal_record_for` builds (after
  `known_limitations`), and to `_scalars_ok` as an equality conjunct. There is also one module-docstring sentence.
  No new import, name or file read. The module sha256 after the edit is
  `6b9802df80ef06dfdc2a8d42eea0e7e3dc4c2be6eebeb1319aed3010be7826d4`. Before the edit it was `a622e035…6a`, the P0 pin.
- In-memory check (exec of `69-WOUT-SCHEMA.py.txt`): `SYNTHETIC_CONTROLS_LABEL == LABEL` printed True. Label
  sha256 is `4dc3907bbcb63a07ed5db2572079e48f41e9ec19e9f8419534b27c4635f1235f`, 241 B, equal to 69-PREREG § Label.
- Schema: written only by `./.venv/Scripts/python.exe -B 69-WOUT-SCHEMA.py.txt --write`. The producer printed:

```text
WROTE 90742 5ef57bebef1cc9d9f3a193e4e33f0c41f2e8b0b381aa218f2e45b4eea56c29f8
SCHEMA_OK
```

  On-disk sha256 is `5ef57bebef1cc9d9f3a193e4e33f0c41f2e8b0b381aa218f2e45b4eea56c29f8`, 90742 B. Before the write it
  was `6dd01bfa…222`, 89614 B.
- Counts: `SYNTHETIC_CONTROLS_LABEL` 3, `"synthetic_controls_label"` 3. `run_service_*.py` count is 8, the same as P0.

## Lint and gates

- `ruff check src/hayes_verify/run_service_terminal.py`: All checks passed.
- `tests/test_lint_line_length_regression.py`: 8 passed.
- `tests/test_run_service_terminal_gates.py`: 8 passed. This file holds the token, clock, environment and network
  gates, so these results are the check for T-69-03-03.
- `tests/test_run_service_pins.py`: 9 passed.

## Red set (measured before C69-L, the working tree carrying the edit)

Every run used `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock -rfE <module>`. They ran one at
a time, in the background, and each exit code was written to its own file:

| Module | Exit | Result |
|---|---|---|
| terminal | 1 | 2 failed, 15 passed |
| terminal_gates | 0 | 8 passed |
| pins | 0 | 9 passed |
| command | 1 | 2 failed, 19 passed |
| duplicate | 1 | 1 failed, 12 passed |
| entry | 1 | 4 failed, 41 passed |
| ledger | 1 | 1 failed, 20 passed |
| replay | 1 | 2 failed, 12 passed |
| resume | 1 | 1 failed, 52 passed |
| retained_seal | 1 | 1 failed, 8 passed |
| ems_v2_output_regen | 1 | 8 failed, 27 passed (82.3 s) |
| crash_matrix | 1 | 176 failed, 520 passed (261.2 s) |

The runs produced 198 raw FAILED/ERROR lines. Reduced to function-level node ids (`name[...]` -> `name`), they give
47 nodes. The sha256 of `69-03-reds.txt` is `ab0a36a3fbefef6ba3fd947899b26832adf8d143bb3e8f6a38018c40745b5e04`. I
compared it by `cmp` with the R69-04 list extracted from 69-EXECUTE-RULINGS.md (47 nodes, same sha256). The result
was **equal (REDS_AS_RULED_R69_04)**. The raw 198-line list is byte-equal to the first attempt's.

```text
tests/test_ems_v2_output_regen.py::test_admission_is_bound_to_the_ruled_after_bytes
tests/test_ems_v2_output_regen.py::test_apply67_plans_a_reask_id_only_under_its_reask_record
tests/test_ems_v2_output_regen.py::test_apply67_refuses_a_path_not_at_its_start_commit_bytes
tests/test_ems_v2_output_regen.py::test_apply67_writes_only_admitted_ids
tests/test_ems_v2_output_regen.py::test_every_admitted_output_equals_a_fresh_regeneration
tests/test_ems_v2_output_regen.py::test_the_admission_chain_is_load_bearing
tests/test_ems_v2_output_regen.py::test_the_phase_67_edits_table_is_the_emit_of_a_fresh_regeneration
tests/test_ems_v2_output_regen.py::test_the_ruled_bytes_binding_is_load_bearing
tests/test_run_service_command.py::test_every_command_outcome_prints_one_json_envelope
tests/test_run_service_command.py::test_the_command_refuses_relative_paths_with_exit_35_and_writes_nothing
tests/test_run_service_crash_matrix.py::test_crash_matrix_rows
tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged
tests/test_run_service_crash_matrix.py::test_each_moved_run_opened_seal_site_is_load_bearing
tests/test_run_service_crash_matrix.py::test_each_sited_seal_plant_fires_at_its_own_call_site_only
tests/test_run_service_crash_matrix.py::test_every_extra_seal_write_boundary_has_two_rows
tests/test_run_service_crash_matrix.py::test_every_extra_seal_write_boundary_has_two_rows_with_the_tree_checked
tests/test_run_service_crash_matrix.py::test_every_fresh_failed_seal_write_boundary_has_two_rows
tests/test_run_service_crash_matrix.py::test_every_fresh_failed_seal_write_boundary_has_two_rows_over_a_restored_case_tree
tests/test_run_service_crash_matrix.py::test_every_fresh_failed_seal_write_boundary_has_two_rows_with_the_tree_checked
tests/test_run_service_crash_matrix.py::test_every_seal_write_boundary_has_two_rows
tests/test_run_service_crash_matrix.py::test_every_swept_src_file_matches_its_head_blob
tests/test_run_service_crash_matrix.py::test_every_verify_seal_write_boundary_has_two_rows
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked
tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked
tests/test_run_service_crash_matrix.py::test_rows_84_and_85_finish_to_the_run_row_86_seals_under_r44_106
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows
tests/test_run_service_crash_matrix.py::test_the_extra_seal_completeness_check_fires_when_the_seal_gains_a_publish
tests/test_run_service_crash_matrix.py::test_the_fresh_failed_completeness_check_fires_when_the_seal_gains_a_publish
tests/test_run_service_crash_matrix.py::test_the_seal_completeness_check_fires_when_the_seal_gains_a_publish
tests/test_run_service_crash_matrix.py::test_the_spent_plant_key_matches_the_resume_authorization_site_and_the_sited_plant_does_not
tests/test_run_service_crash_matrix.py::test_the_verify_completeness_check_fires_when_the_seal_gains_a_publish
tests/test_run_service_crash_matrix.py::test_verify_matrix_rows
tests/test_run_service_duplicate.py::test_a_duplicate_of_a_sealed_run_returns_the_existing_record
tests/test_run_service_entry.py::test_a_clean_run_is_sealed_with_21_evaluated_rows
tests/test_run_service_entry.py::test_a_second_seal_is_refused
tests/test_run_service_entry.py::test_the_bound_file_recheck_is_load_bearing
tests/test_run_service_entry.py::test_the_pre_run_applicability_check_is_load_bearing
tests/test_run_service_ledger.py::test_a_run_publishes_its_ledger_record_before_consumed
tests/test_run_service_replay.py::test_a_sealed_run_replays_byte_for_byte
tests/test_run_service_replay.py::test_the_terminal_golden_is_independently_consistent
tests/test_run_service_resume.py::test_a_terminal_record_without_its_final_event_is_finished
tests/test_run_service_retained_seal.py::test_a_fixture_only_seal_is_unchanged
tests/test_run_service_terminal.py::test_the_builder_agrees_with_the_schema
tests/test_run_service_terminal.py::test_the_rows_follow_the_profile_and_number_exactly_21
```

After C69-L, `tests/test_run_service_crash_matrix.py::test_every_swept_src_file_matches_its_head_blob` was run alone
in the background. It printed `PYTEST_EXIT=0` and `1 passed`, as R69-04 requires. It leaves the red set, so 46 nodes
remain red until 69-04/69-07.

## Deviations: the 69-03 STOP and R69-04

The first attempt (PLAN_BASE `1b2ffb5693`) measured the same 47 nodes. That set did not equal 69-PREREG.md § Expected
reds at 69-03, which lists 64 nodes. Under the plan this was a STOP, so I hand-reverted both files from the
before-bytes (`cmp` equal), committed nothing, and reported both difference lists. The developer ruled **R69-04
"Adopt measured set (Recommended)"**, which is committed alone at `a75d2032ad611f248f93919dee5e208e4327ff54`. Under
R69-04, the 69-03 red-set `cmp` is against the ruling's 47-node list. 69-PREREG.md is not edited.

**Expected but passed (21, all crash matrix).** 69-PREREG says its crash-matrix list is an upper bound from a static
AST closure. These 21 nodes must still pass at 69-07 (R69-04):

```text
tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_extra_sources_unchanged
tests/test_run_service_crash_matrix.py::test_each_fault_changes_only_its_entitled_case_files
tests/test_run_service_crash_matrix.py::test_each_fault_changes_only_its_entitlement_measured_before_the_restore
tests/test_run_service_crash_matrix.py::test_each_seal_plant_leaves_every_sibling_source_unchanged
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked
tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked
tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked
tests/test_run_service_crash_matrix.py::test_no_row_is_exempted_from_the_final_event_check_under_r44_106
tests/test_run_service_crash_matrix.py::test_only_the_criteria_writing_faults_leave_the_case_tree_changed
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_code_classes_and_read_path_checked
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_enumeration_and_the_case_tree_checked
tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_the_next_invocation_tree_checked
tests/test_run_service_crash_matrix.py::test_the_extra_seal_completeness_check_fires_when_a_row_is_dropped
tests/test_run_service_crash_matrix.py::test_the_finish_plant_fires_on_every_finish_seal_state_and_the_sited_ones_do_not
tests/test_run_service_crash_matrix.py::test_the_fresh_failed_completeness_check_fires_when_a_row_is_dropped
tests/test_run_service_crash_matrix.py::test_the_pre_ledger_acquisition_exemption_is_row_87_only
tests/test_run_service_crash_matrix.py::test_the_seal_completeness_check_fires_when_a_row_is_dropped
tests/test_run_service_crash_matrix.py::test_the_stray_package_finish_is_load_bearing
```

**Red but not pre-registered (4).**

```text
tests/test_ems_v2_output_regen.py::test_admission_is_bound_to_the_ruled_after_bytes
tests/test_ems_v2_output_regen.py::test_apply67_refuses_a_path_not_at_its_start_commit_bytes
tests/test_ems_v2_output_regen.py::test_the_ruled_bytes_binding_is_load_bearing
tests/test_run_service_crash_matrix.py::test_every_swept_src_file_matches_its_head_blob
```

- The three output_regen nodes fail on the Phase 67 ruled-bytes drift, with findings X02/X03 such as `X03: the
  after-bytes 66080 B sha256 1f7e94e102f93f63 are not the 66080 B sha256 dee2d1694ce7a053 its ruling was shown`.
  69-02 probed only tests whose sole parameter is `fresh`, so it never ran these. R69-04 requires 69-04 to turn
  them green.
- **Head-blob order.** The head-blob node compares the working tree to HEAD. It fails only because the plan measures
  before C69-L is committed. R69-04 judges it after the commit, and there it passed (see above).

**FAILED, not ERROR.** 69-PREREG pre-registered
`tests/test_ems_v2_output_regen.py::test_apply67_writes_only_admitted_ids` as `ERROR(ApplyRefused …)`. It was
measured as **FAILED** in both attempts, with the same X02 ApplyRefused message (`the after-bytes 7649 B sha256
c039470a2ee3cc7d are not the 7374 B sha256 6a9c2aa38e3b8783 …`). ApplyRefused is raised inside the test body, not in
a fixture. Counting FAILED and ERROR together, as the plan says, it is in both sets.

No other deviation. No golden and no test literal was edited. The R69-03 HAND lines in
`tests/test_run_service_terminal.py` (:86, :427-428) are untouched and are left for 69-07.

## Agent picks

- Agent pick (not a ruling): the constant sits directly after `KNOWN_LIMITATIONS` (the plan names this place). The
  LABEL is split into three adjacent literals, each line at most 100 columns.
- Agent pick (not a ruling): the docstring sentence is placed after the "Known limitations" paragraph and reads
  "Synthetic controls (DSYN-01, D69-02 as narrowed by R69-01): every record carries `synthetic_controls_label`, which
  states in words that controls EMS-CTRL-030, EMS-CTRL-052, EMS-CTRL-062 and EMS-CTRL-075 are synthetic." The
  terminal gates pass with it in place.
- Agent pick (not a ruling): the red set is compared at function level, with `[param]` suffixes stripped, because
  both 69-PREREG and R69-04 list function-level ids. The raw parametrized lines are in `69-03-reds-raw.txt`.

## Delta checks (at close)

The values are listed in the orchestrator report. The checks are: the whole-porcelain `cmp`, refs, scripts, the
paths outside `.planning/` changed since PLANS_COMMIT, and the commit window.

## Threat register

- T-69-03-01: the producer printed the WROTE line and the schema sha256 is equal to it.
- T-69-03-02: in-memory LABEL equality is True.
- T-69-03-03: the terminal gates pass.
- T-69-03-04: the red set is equal by `cmp` to the R69-04 list.
- T-69-03-05: the module count is 8, and only the two seam files are in C69-L.
