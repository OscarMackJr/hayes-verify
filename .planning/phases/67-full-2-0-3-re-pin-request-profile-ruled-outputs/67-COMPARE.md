# Phase 67 -- phase-end targeted compare against BASE65 (SC5, D66-06 shape)

Written by plan 67-12, Task 1 (C67-C). The dispatch rule is `.planning/v6.6-DISPATCH-RULE.md`. The
compare is targeted (D66-06): every file of `67-FILESET.txt` is run once, at the Phase 67 head, and
judged node by node against BASE65
(`.planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s/65-WREG-BASELINE.txt`).
The full six-shard suite is Phase 69's (D66-06), and it is not run here. No requirement box is
ticked here; the orchestrator ticks them by hand after verification. The judge rules on nothing,
and agent text rules on nothing. The deviations below were ruled by the developer: X67-02, X67-08,
X67-09, X67-15 and X67-20..22, all in `67-EXECUTE-RULINGS.md`.

## Result

```text
SUMMARY 3 failed, 3095 passed in 5406.68s
NODES BASE65 3044 RUN 3098 NEW 55 FLIPS 3 DESELECTED 1
REAL_OK
```

That is the complete judge output: 0 `DIFF` lines, judge exit 0. The 3 failed nodes are the X67-09
environmental reds (R66-C01..C03). They are FAILED in BASE65 and FAILED here, so the judge's
same-outcome rule holds for them. Their E lines are unchanged from 67-11:
- `tests/test_demo0_source_classifier.py::test_a_candidate_source_cannot_be_the_authority_that_raises_demo_eligible`: `:1309`, `assert 'UNRESOLVED' == 'CANDIDATE'`.
- `tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value`: `:404`, `['ems_commit'...] == []`.
- `tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected`: `:409`, the same.

## Method

- **Judge.**
  - The `#### EXACT judge` block of
    `.planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test/66-04-PLAN.md` was
    extracted by the 66-01 `exact()` method: the lines between the heading's fence and the next
    bare fence, plus LF.
  - Its sha256 is `21a96e1e1880c6fa911f7a9c50a4e6284cbe5e6d2879ca36d9562e4d2c290b84`, the
    dispatched value.
  - It execs CLASS65 (`65-WREG-CLASSIFY.py.txt`) `parse_output` / `parse_baseline` / `file_of`.
  - It was invoked as `real <67-FILESET copy> <merged run> <49 options>`.
- **File set.** `67-FILESET.txt` (86 files) was copied byte-for-byte. The X67-08 run spec covers it
  exactly, each file once (`SPEC_EQUALS_FILESET`). Of the 86, only `tests/test_v67_repin.py` has no
  node in BASE65.
- **Runs (X67-08, replacing the plan's single background pytest and its 1800 s STOP).**
  - 35 serial background runs use the 67-11 grouping. The spec file is a byte copy of
    `67-11-x08-spec.txt`.
  - Caps are 900 s per group, and 3,600 s for `test_demo0_terminal_determinism.py` and the 6
    `*_mutation_kills.py` files.
  - Each run is
    `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock <files>`, output
    unpiped to its own file, with exit code and seconds in a separate file.
  - Before each run: 0 venv python processes and PowerOnline True (X67-03). Launch 2 also required
    FreePhysicalMemory >= 4 GB (X67-20).
- **Launches and provenance (X67-20).**
  - **Launch 1** (`67-12-x08.sh`, HEAD `d5070d000f`) finished A, B, D, the first 23 C files,
    `terminal_determinism` and `terminal_gate_no_ruling`.
    - It was then reported killed by the harness for low system memory.
    - `terminal_determinism` gave 5 failed / 9 passed. Each failure was a child-process start
      failure: rc 3221225794 = 0xC0000142, or `COMMIT_RESOLUTION_FAILED`.
    - The launch-1 bash runner was in fact still alive. The orchestrator force-stopped it while it
      was in `terminal_refusals`.
  - Under X67-20, the following launch-1 runs are kept. All are green apart from the X67-09 reds,
    and all ran with PROCS 0 and power on:
    - A, B and D;
    - the 23 C files;
    - `terminal_gate_no_ruling`.
  - Not used:
    - the launch-1 `terminal_determinism` output;
    - the partial `terminal_refusals` output, moved aside to a `.discarded` name.
  - **Launch 2** (`67-12-x20.sh`, HEAD `d8df04eed0`) re-ran `terminal_determinism` alone first,
    then `terminal_refusals`, the 6 M files and the crash matrix. The 5 terminal_determinism nodes
    are judged only from launch 2, where all 14 passed.
  - Before the merge, a Windows process query showed the launch-2 runner's process had exited, and
    no runner bash process remained.
- **Merge (X67-08).** CLASS65 `parse_output` reads only the outcome lines after the *last*
  `short test summary info` header and only the *last* summary line, so a plain concatenation would
  show the judge the last group alone. `67-12-merge.py` therefore:
  - parses each of the 35 group outputs alone with CLASS65, and refuses unless it has a summary,
    `counts_agree` holds and there is no TimeoutExpired;
  - refuses any node appearing in two groups;
  - writes one header, every group's outcome lines verbatim (spec order), and one summary line
    with the summed counts and seconds;
  - re-parses the result, and refuses unless the node map equals the disjoint union of the group
    maps.

  Result: `MERGE_OK`, 35 groups, 3098 nodes. The raw byte concatenation is kept beside it
  (`67-12-run.txt.cat`, sha256 `a9829d47673fa54a4ccec2a47b87ca05d33be2933532ae6ea76a5cfad2736e59`).
  The merged file `67-12-run.txt` has sha256
  `91f674ba99d4e085241dd18c17e88b95f915a2b469c7d549bab8c9954bc11758`.
- **Options.**
  - `67-12-options.py` builds the options only from committed records, read at HEAD with
    `git show`, never from the run. It asserts the expected count of each source.
  - X67-21 adds the 31 control nodes and the 3 flips. Each flip node is asserted FAILED in BASE65.
  - X67-22 accepts C67-G2c's added `def` lines as the source of the 5 X67-18 names. The script
    asserts the 5 equal the dispatched names and that the commit removes no `def`.
  - The 5 names do not appear in 67-11-SUMMARY.md, which the dispatch had named as their source.
  - R67-10's node keeps its id, so it is neither GONE nor NEW, and it needs no option.

## Run table

| Launch | Run | Result | Seconds / cap |
|--------|-----|--------|---------------|
| 1 | A (38 run_service files, no crash matrix) | 794 passed | 250 / 900 |
| 1 | B (3 closing packets) | 115 passed | 838 / 900 |
| 1 | D (13 files incl. the harness) | 342 passed | 440 / 900 |
| 1 | C authority_record | 30 passed | 41 / 900 |
| 1 | C authority_record_schema | 43 passed | 5 / 900 |
| 1 | C component_discovery | 13 passed | 6 / 900 |
| 1 | C component_reuse_matrix | 18 passed | 26 / 900 |
| 1 | C component_reuse_matrix_schema | 58 passed | 5 / 900 |
| 1 | C control_support_matrix | 46 passed | 87 / 900 |
| 1 | C control_support_matrix_schema | 107 passed | 21 / 900 |
| 1 | C execution_path_reconciliation | 34 passed | 36 / 900 |
| 1 | C execution_path_reconciliation_schema | 119 passed | 5 / 900 |
| 1 | C external_target_criteria | 14 passed | 5 / 900 |
| 1 | C external_target_criteria_schema | 29 passed | 5 / 900 |
| 1 | C git_reader | 26 passed | 5 / 900 |
| 1 | C phase_governance | 12 passed | 5 / 900 |
| 1 | C population_gate | 17 passed | 5 / 900 |
| 1 | C report | 35 passed | 6 / 900 |
| 1 | C review_dispositions | 17 passed | 6 / 900 |
| 1 | C runtime_gap_matrix | 33 passed | 47 / 900 |
| 1 | C runtime_gap_matrix_schema | 65 passed | 6 / 900 |
| 1 | C source_classifier | 1 failed (X67-09), 29 passed | 6 / 900 |
| 1 | C suite_baseline_survival | 3 passed | 6 / 900 |
| 1 | C summary | 2 failed (X67-09), 63 passed | 552 / 900 |
| 1 | C summary_schema | 37 passed | 5 / 900 |
| 1 | C terminal_gate_no_ruling | 8 passed | 5 / 900 |
| 2 | C terminal_determinism | 14 passed | 1524 / 3600 |
| 2 | C terminal_refusals | 136 passed | 564 / 900 |
| 2 | M component_reuse_matrix_mutation_kills | 22 passed | 5 / 3600 |
| 2 | M control_support_matrix_mutation_kills | 13 passed | 72 / 3600 |
| 2 | M execution_path_reconciliation_mutation_kills | 5 passed | 26 / 3600 |
| 2 | M population_gate_mutation_kills | 20 passed | 10 / 3600 |
| 2 | M runtime_gap_matrix_mutation_kills | 25 passed | 26 / 3600 |
| 2 | M summary_mutation_kills | 57 passed | 559 / 3600 |
| 2 | crash matrix | 696 passed | 317 / 900 |

No run in either launch exceeded its cap. Launch 2's free physical memory before each run was 6.7
to 7.5 GB.

## Options (49), each with its source record

| # | Option | Value | Source |
|---|--------|-------|--------|
| 1 | `--deselect` | `tests/test_run_service_entry_sources.py::test_each_pin_is_checked_in_its_own_place` | 67-PREREG.md ## Expected GONE and NEW (GONE) |
| 2 | `--new-file` | `tests/test_v67_repin.py` | 67-PREREG.md ## Expected GONE and NEW (NEW, every node of the file; R67-09) |
| 3 | `--new-node` | `tests/test_run_service_request.py::test_each_request_check_is_load_bearing[SVC_EMS_PIN_SUPERSEDED]` | 67-PREREG.md ## Expected GONE and NEW (NEW) |
| 4 | `--new-node` | `tests/test_ems_v2_output_regen.py::test_the_phase_64_tree_is_frozen_from_its_committed_table` | 67-08-SUMMARY.md ## Disarm legs table (6 new harness nodes) |
| 5 | `--new-node` | `tests/test_ems_v2_output_regen.py::test_the_phase_67_admitted_set_is_read_from_an_answered_record` | 67-08-SUMMARY.md ## Disarm legs table (6 new harness nodes) |
| 6 | `--new-node` | `tests/test_ems_v2_output_regen.py::test_apply67_refuses_a_halting_record` | 67-08-SUMMARY.md ## Disarm legs table (6 new harness nodes) |
| 7 | `--new-node` | `tests/test_ems_v2_output_regen.py::test_apply67_writes_only_admitted_ids` | 67-08-SUMMARY.md ## Disarm legs table (6 new harness nodes) |
| 8 | `--new-node` | `tests/test_ems_v2_output_regen.py::test_the_phase_67_record_and_table_are_both_present_or_both_absent` | 67-08-SUMMARY.md ## Disarm legs table (6 new harness nodes) |
| 9 | `--new-node` | `tests/test_ems_v2_output_regen.py::test_the_phase_67_edits_table_is_the_emit_of_a_fresh_regeneration` | 67-08-SUMMARY.md ## Disarm legs table (6 new harness nodes) |
| 10 | `--new-node` | `tests/test_ems_v2_output_regen.py::test_the_no_site_read_check_covers_the_phase_67_producers` | 67-09-SUMMARY.md (1 new node) |
| 11 | `--new-node` | `tests/test_ems_v2_output_regen.py::test_the_reask_record_rules_the_reask_ids` | X67-18 / X67-22: +def in C67-G2c 9f90d65d7fd1e684b9e0848ccd3531c5507f6b7b (harness) |
| 12 | `--new-node` | `tests/test_ems_v2_output_regen.py::test_the_reask_record_is_refused_unless_well_formed` | X67-18 / X67-22: +def in C67-G2c 9f90d65d7fd1e684b9e0848ccd3531c5507f6b7b (harness) |
| 13 | `--new-node` | `tests/test_ems_v2_output_regen.py::test_apply67_plans_a_reask_id_only_under_its_reask_record` | X67-18 / X67-22: +def in C67-G2c 9f90d65d7fd1e684b9e0848ccd3531c5507f6b7b (harness) |
| 14 | `--new-node` | `tests/test_ems_v2_output_regen.py::test_apply67_refuses_a_halting_or_unbound_reask_record` | X67-18 / X67-22: +def in C67-G2c 9f90d65d7fd1e684b9e0848ccd3531c5507f6b7b (harness) |
| 15 | `--new-node` | `tests/test_ems_v2_output_regen.py::test_the_reask_binding_is_load_bearing` | X67-18 / X67-22: +def in C67-G2c 9f90d65d7fd1e684b9e0848ccd3531c5507f6b7b (harness) |
| 16 | `--new-node` | `tests/test_run_service_applicability_pin.py::test_a_dict_subclass_with_an_overridden_get_is_refused_through_run` | X67-21: 67-PREREG.md ## Controls versus BASE65 (NEW_SINCE_BASE65 CONTROL=PASSED) |
| 17 | `--new-node` | `tests/test_run_service_applicability_pin.py::test_a_str_subclass_citation_is_refused_through_run` | X67-21: 67-PREREG.md ## Controls versus BASE65 (NEW_SINCE_BASE65 CONTROL=PASSED) |
| 18 | `--new-node` | `tests/test_run_service_applicability_pin.py::test_applicability_bound_uses_no_isinstance_on_its_inputs` | X67-21: 67-PREREG.md ## Controls versus BASE65 (NEW_SINCE_BASE65 CONTROL=PASSED) |
| 19 | `--new-node` | `tests/test_run_service_applicability_pin.py::test_each_exact_type_plant_is_refused_through_run[liar_field]` | X67-21: 67-PREREG.md ## Controls versus BASE65 (NEW_SINCE_BASE65 CONTROL=PASSED) |
| 20 | `--new-node` | `tests/test_run_service_applicability_pin.py::test_each_exact_type_plant_is_refused_through_run[liar_key]` | X67-21: 67-PREREG.md ## Controls versus BASE65 (NEW_SINCE_BASE65 CONTROL=PASSED) |
| 21 | `--new-node` | `tests/test_run_service_applicability_pin.py::test_each_exact_type_plant_is_refused_through_run[liar_record_key]` | X67-21: 67-PREREG.md ## Controls versus BASE65 (NEW_SINCE_BASE65 CONTROL=PASSED) |
| 22 | `--new-node` | `tests/test_run_service_applicability_pin.py::test_each_exact_type_plant_is_refused_through_run[liar_stamp]` | X67-21: 67-PREREG.md ## Controls versus BASE65 (NEW_SINCE_BASE65 CONTROL=PASSED) |
| 23 | `--new-node` | `tests/test_run_service_applicability_pin.py::test_each_exact_type_plant_is_refused_through_run[liar_value]` | X67-21: 67-PREREG.md ## Controls versus BASE65 (NEW_SINCE_BASE65 CONTROL=PASSED) |
| 24 | `--new-node` | `tests/test_run_service_applicability_pin.py::test_each_exact_type_plant_is_refused_through_run[lying_get]` | X67-21: 67-PREREG.md ## Controls versus BASE65 (NEW_SINCE_BASE65 CONTROL=PASSED) |
| 25 | `--new-node` | `tests/test_run_service_applicability_pin.py::test_each_exact_type_plant_is_refused_through_run[lying_list]` | X67-21: 67-PREREG.md ## Controls versus BASE65 (NEW_SINCE_BASE65 CONTROL=PASSED) |
| 26 | `--new-node` | `tests/test_run_service_applicability_pin.py::test_each_exact_type_plant_is_refused_through_run[ne_dict]` | X67-21: 67-PREREG.md ## Controls versus BASE65 (NEW_SINCE_BASE65 CONTROL=PASSED) |
| 27 | `--new-node` | `tests/test_run_service_applicability_pin.py::test_each_exact_type_plant_is_refused_through_run[raising_eq_stamp]` | X67-21: 67-PREREG.md ## Controls versus BASE65 (NEW_SINCE_BASE65 CONTROL=PASSED) |
| 28 | `--new-node` | `tests/test_run_service_applicability_pin.py::test_each_exact_type_plant_is_refused_through_run[values_override]` | X67-21: 67-PREREG.md ## Controls versus BASE65 (NEW_SINCE_BASE65 CONTROL=PASSED) |
| 29 | `--new-node` | `tests/test_run_service_applicability_pin.py::test_finish_seal_over_hostile_applicability_records_is_refused_not_raised[raising_eq_stamp]` | X67-21: 67-PREREG.md ## Controls versus BASE65 (NEW_SINCE_BASE65 CONTROL=PASSED) |
| 30 | `--new-node` | `tests/test_run_service_applicability_pin.py::test_finish_seal_over_hostile_applicability_records_is_refused_not_raised[raising_eq_value]` | X67-21: 67-PREREG.md ## Controls versus BASE65 (NEW_SINCE_BASE65 CONTROL=PASSED) |
| 31 | `--new-node` | `tests/test_run_service_applicability_pin.py::test_finish_seal_over_hostile_applicability_records_is_refused_not_raised[raising_lt_key]` | X67-21: 67-PREREG.md ## Controls versus BASE65 (NEW_SINCE_BASE65 CONTROL=PASSED) |
| 32 | `--new-node` | `tests/test_run_service_applicability_pin.py::test_finish_seal_over_miscited_applicability_records_is_refused_on_both_arms` | X67-21: 67-PREREG.md ## Controls versus BASE65 (NEW_SINCE_BASE65 CONTROL=PASSED) |
| 33 | `--new-node` | `tests/test_run_service_applicability_pin.py::test_the_exact_type_check_is_load_bearing[broad_except]` | X67-21: 67-PREREG.md ## Controls versus BASE65 (NEW_SINCE_BASE65 CONTROL=PASSED) |
| 34 | `--new-node` | `tests/test_run_service_applicability_pin.py::test_the_exact_type_check_is_load_bearing[citation0_type]` | X67-21: 67-PREREG.md ## Controls versus BASE65 (NEW_SINCE_BASE65 CONTROL=PASSED) |
| 35 | `--new-node` | `tests/test_run_service_applicability_pin.py::test_the_exact_type_check_is_load_bearing[citations_type]` | X67-21: 67-PREREG.md ## Controls versus BASE65 (NEW_SINCE_BASE65 CONTROL=PASSED) |
| 36 | `--new-node` | `tests/test_run_service_applicability_pin.py::test_the_exact_type_check_is_load_bearing[field_str]` | X67-21: 67-PREREG.md ## Controls versus BASE65 (NEW_SINCE_BASE65 CONTROL=PASSED) |
| 37 | `--new-node` | `tests/test_run_service_applicability_pin.py::test_the_exact_type_check_is_load_bearing[key_str]` | X67-21: 67-PREREG.md ## Controls versus BASE65 (NEW_SINCE_BASE65 CONTROL=PASSED) |
| 38 | `--new-node` | `tests/test_run_service_applicability_pin.py::test_the_exact_type_check_is_load_bearing[record_key_str]` | X67-21: 67-PREREG.md ## Controls versus BASE65 (NEW_SINCE_BASE65 CONTROL=PASSED) |
| 39 | `--new-node` | `tests/test_run_service_applicability_pin.py::test_the_exact_type_check_is_load_bearing[record_pair]` | X67-21: 67-PREREG.md ## Controls versus BASE65 (NEW_SINCE_BASE65 CONTROL=PASSED) |
| 40 | `--new-node` | `tests/test_run_service_applicability_pin.py::test_the_exact_type_check_is_load_bearing[records_type]` | X67-21: 67-PREREG.md ## Controls versus BASE65 (NEW_SINCE_BASE65 CONTROL=PASSED) |
| 41 | `--new-node` | `tests/test_run_service_applicability_pin.py::test_the_exact_type_check_is_load_bearing[stamp_str]` | X67-21: 67-PREREG.md ## Controls versus BASE65 (NEW_SINCE_BASE65 CONTROL=PASSED) |
| 42 | `--new-node` | `tests/test_run_service_applicability_pin.py::test_the_exact_type_check_is_load_bearing[value_str]` | X67-21: 67-PREREG.md ## Controls versus BASE65 (NEW_SINCE_BASE65 CONTROL=PASSED) |
| 43 | `--new-node` | `tests/test_run_service_applicability_pin.py::test_the_finish_seal_applicability_stop_is_load_bearing` | X67-21: 67-PREREG.md ## Controls versus BASE65 (NEW_SINCE_BASE65 CONTROL=PASSED) |
| 44 | `--new-node` | `tests/test_run_service_applicability_pin.py::test_the_finish_seal_stop_precedes_both_arms` | X67-21: 67-PREREG.md ## Controls versus BASE65 (NEW_SINCE_BASE65 CONTROL=PASSED) |
| 45 | `--new-node` | `tests/test_run_service_applicability_pin.py::test_the_verify_binding_clause_sits_only_in_verified_rebuild` | X67-21: 67-PREREG.md ## Controls versus BASE65 (NEW_SINCE_BASE65 CONTROL=PASSED) |
| 46 | `--new-node` | `tests/test_ems_v2_output_regen.py::test_the_admission_chain_is_load_bearing` | X67-21: 67-PREREG.md ## Controls versus BASE65 (NEW_SINCE_BASE65 CONTROL=PASSED) |
| 47 | `--flip` | `tests/test_suite_shard_partition.py::test_the_recorded_collected_counts_sum_and_clear_the_ast_floor` | X67-21: 66-RULINGS-CHECKPOINT.md ## R66-C13 (Fix, #13) + 66-09-SUMMARY.md (--flip on #13, #14 and #15); BASE65 FAILED |
| 48 | `--flip` | `tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs` | X67-21: 66-RULINGS-CHECKPOINT.md ## R66-C14 (Fix, #14) + 66-09-SUMMARY.md (--flip on #13, #14 and #15); BASE65 FAILED |
| 49 | `--flip` | `tests/test_v62_closing_packet.py::test_the_committed_packet_passes_every_sweep` | X67-21: 66-RULINGS-CHECKPOINT.md ## R66-C15 (Fix, #15) + 66-09-SUMMARY.md (--flip on #13, #14 and #15); BASE65 FAILED |

The 55 NEW run nodes are covered as follows:
- 44 by `--new-node` (rows 3-46);
- the remaining 11 by `--new-file tests/test_v67_repin.py`.

The judge also checks that every `--new-node` is present and PASSED; it printed no
`new-node-missing` line.

## Protected checks (`67-12-protect.txt`)

```text
UNCHANGED_PAIRS 8 PROBLEMS 0
UNCHANGED_SAME
P0_TO_HEAD_EXIT 0 HEAD_TO_WORKTREE_EXIT 0
PROTECTED_SAME
X67-15_SCRIPTS_SAME
```

- **UNCHANGED_SAME.** All 8 path/sha256 pairs in `67-UNCHANGED-RECORD.md` (R67-08) hold, both at
  HEAD and in the working tree, with the byte sizes too:
  - the 3 phase26 `package.json` goldens;
  - `scripts/preflight.ps1`;
  - `docs/demo3/PER_CONTROL_DESIGN_RECORD.json`;
  - W01 `docs/ems_v2/ems_v2_run_service_package_golden.json`;
  - `docs/demo1a/DEMO_1A_CERTIFICATION.json`;
  - `docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json`.
- **PROTECTED_SAME.** `git diff --quiet bed63b0bfd852f8ff650ecaa330dcc268aa5b18d HEAD --` over the
  following list exits 0, and the same list is unchanged in the working tree:
  - `docs/demo1a`, `docs/demo1b`;
  - `docs/ems_v2/ems_v2_pin_split_record.md`, `docs/ems_v2/EMS_2_0_3_PIN_RECORD.md`;
  - `docs/ems_v2/ems_v2_run_service_package_golden.json`;
  - the Phase 64 directory;
  - `src/hayes_verify/run_service_entry.py`, `src/hayes_verify/run_service_chain.py` (R67-03).
- **X67-15.** The 3 pre-existing modified `scripts/` paths keep the sha256 recorded at the 67-12
  start: `e1e108e6…`, `073dcb9f…` and `9702c88f…`.

## Scratch artefacts (sha256)

| File | sha256 |
|------|--------|
| `67-12-judge.py` | `21a96e1e1880c6fa911f7a9c50a4e6284cbe5e6d2879ca36d9562e4d2c290b84` |
| `67-12-extract.py` | `693168e8aad0edc9c7dbf9191a220507219d4f822624fd8e559684bcf6f576e7` |
| `67-12-options.py` | `1cce0f05826139f118d98ec32d57e4295056c30d390314277bfb046b31ffc9e5` |
| `67-12-merge.py` | `a15493a683e2aa101a9bcd3a7e6c37bb375dec3ce9d576de64a45126b2ab7de7` |
| `67-12-x08.sh` (launch 1) | `9e17467ad1dff919a8634bb065d5ad0e01ab0498e4c460dfaf8fbe19fad4aefa` |
| `67-12-x20.sh` (launch 2) | `ce5005bda1832f44dec4d1921fb4ed9df355264e315111c01adade8cd2e9368e` |
| `67-12-final.sh` | `d3c3cd1b74536310354f1eca2b9efae405546db96f6234b509bc16be2410ad0e` |
| `67-12-protect.py` | `3e622f43dc456bcc46cd6f045dfbcee2916854b32620928b8a50f301c869a972` |
| `67-12-x08-spec.txt` | `50518f058430fcbb460495aa4b0eb3ba452f582ecbe604eae87337f79781fc6e` |
| `67-12-x20-spec.txt` | `ab682386f70697fea67485d33c1789cf6a6685cabf6bd145e0332968b8802077` |
| `67-12-files.txt` | `829f76c838ad574dd07dc67d71d410dfa247afcd1252bba6a32ab00ec79a2f84` |
| `67-12-options.txt` | `d93c1c58ff36000983da426e45eaa10bdbe7df386008768eabecd9a7c34a704e` |
| `67-12-provenance.txt` | `697ee001f3b2a81bff2858c0fdd7ecafcbf705d40222bba8cdb0f005b9482fb2` |
| `67-12-run.txt` (merged) | `91f674ba99d4e085241dd18c17e88b95f915a2b469c7d549bab8c9954bc11758` |
| `67-12-judge-out.txt` | `b25076f4113ba3c0a2b515986dc8059655557f4aaba5aeb2e17e69d99922a946` |

Every 67-12 script was scanned with `grep -c '\.\./ems'`, and each prints 0.
