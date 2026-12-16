---
phase: 86-end-suite-disposition-closure
plan: 20
subsystem: planning-records
tags: [CDEND-02, D83-08, D86-07, end-suite, node-record, round-2]
requires: [86-19]
provides:
  - ".planning/phases/86-end-suite-disposition-closure/86-WREG-END.txt: END72 NODES, the end-suite node record (pass 1 at FROZEN1, pass 2 at FROZEN_R), 12 blocks"
  - ".planning/phases/86-end-suite-disposition-closure/86-CLASS-END.txt: the committed CHECK86 classification ending FINDINGS 0"
affects: [86-21 disposition table and END72 --check]
tech-stack:
  added: []
  patterns: [record written by code through sha-pinned CLASS72 parse_output, END72 parse_nodes over the written bytes]
key-files:
  created:
    - .planning/phases/86-end-suite-disposition-closure/86-WREG-END.txt
    - .planning/phases/86-end-suite-disposition-closure/86-CLASS-END.txt
    - .planning/phases/86-end-suite-disposition-closure/86-20-SUMMARY.md
  modified: []
key-decisions:
  - "Node record command lines expand the $(cat files-<n>.txt) substitution to the file list and start at ./.venv, as 83-08-record.py did (agent pick, not a ruling)"
  - "The CLASS file is a CR-stripped, LF copy of $SP/86-20-class.txt (agent pick, not a ruling)"
requirements-completed: []
requirements-contributed: [CDEND-02, CDEND-01]
duration: 30min
completed: 2026-12-16T01:51:37Z
---

# Phase 86 Plan 20: End-suite node record and classification Summary

The end-suite run is now committed evidence. CHECK86 `--classify` over the pass-2 effective outputs prints
`FINDINGS 0` again, and its output matches 86-19's last classification line for line. The node record has 12 blocks
(pass 1 and pass 2, six shards each). END72's own `parse_nodes` reads it with 0 problems. All 35 ledger TEST nodes and
all 3 store legs are PASSED in the deciding pass, which is pass 2 for every one of them.

## C86-R

- Commit `2d751be9e0e1b88e444fce5503204a61d370dce2`
  `docs(86-20): end-suite node record and CHECK86 classification FINDINGS 0 (CDEND-02; D86-07)`.
  Name-status:
  `A .planning/phases/86-end-suite-disposition-closure/86-CLASS-END.txt`,
  `A .planning/phases/86-end-suite-disposition-closure/86-WREG-END.txt`. Porcelain afterwards: 266.
- `86-WREG-END.txt` sha256 `2de8b7ee5b6f04ed444ec3616876c7effc4cd5fa22c179d7bffb14439252af3f`
- `86-CLASS-END.txt` sha256 `13766da0acac96568f31d4a00eaffe9c4bbb8aa71d166c47ba11602adae27e32`

## Step 0 (`$SP/86-20-start.txt`)

`PLAN_BASE f6c656701ac6d0f9f8d8aa6174b7016f4985db34`, `N0 266`, `PLAN_SHA` OK, pins CHECK86, END72, SIT86,
CHECK83, ENDCHK and CLASS72 OK, `FROZEN 0`, `PROC 0`, `RUNREC 1`, `EFF_SAME 1` (all six effective copies against the
pass-2 EFFECTIVE lines), `NOREC 1`, `RULINGS committed`, `FROZEN_AGREE 1` (FROZEN1 732965c3af, FROZEN_R 3186ef00ca),
`STEP0 OK`.

## Classification tail (verbatim, `$SP/86-20-class.txt`, `EXIT=0`)

```
CLASS83 RULED tests/test_suite_shard_six_measurement.py::test_the_record_names_the_measured_commits_and_is_absent_from_them FAILED ## R86-E03
CLASS83 RULED tests/test_suite_shard_six_tools.py::test_no_estimate_summary_line_carries_a_clock_suffix FAILED ## R86-E02
INFO NEW79 67
INFO GONE79 0
COUNTS PRE 11 PRE_TIMEOUT 0 PASS_OK 40 ABSENT_OK 3 KNOWN_SKIP 1 WATCH_OK 1 RULED 2 nodes 10117
FINDINGS 0
```

It used `--prereg PH/86-PREREG-PASS2.json`, because `$SR/86-windows.txt` has a FROZEN_R line. Both files are 69
lines. `CLASS_SAME True` compares it with `$SR/86-19-class-2b.txt`.

## Task 1 lines (`$SP/86-20-record.py --check-only`, `$SP/86-20-verify.txt`)

```
BLOCKS 12
NODES_WRITTEN 20234
END72_PARSE_PROBLEMS 0
DECIDED 10117
FIXED_PASSED 35/35
STORE_PASSED 3/3
RED_FAILED 11/11
LF_OK
CLASS_SAME True vs run\86-19-class-2b.txt
RECORD_OK
EXIT=0
```

There are no `NOT_PASSED` lines. `REGEN_SAME True`: the committed files equal a fresh regeneration. `HEAD_SAME True`:
the working files equal HEAD. `FROZEN_RECOMPUTE_EQUAL 2`, with no DIFFER line. The ledger has 56 TEST entries
covering 35 distinct nodes, and `FIXED_PASSED` counts the distinct nodes.

## Deciding pass per FIXED node (END72 `parse_nodes`, D86-07)

Pass 2 re-ran all six shards, so pass 2 alone decides (the D86-07 floor). Every node below is PASSED in pass 2:

- tests/test_demo5_read_model.py: `test_a_deeply_nested_consumption_record_gives_case_b`;
  `test_a_missing_run_record_key_refuses_with_a_code[...]` with these 5 parameters: accounting_row_no_control_id,
  package_control_no_control_id, terminal_no_manifest_sha256, terminal_no_package_sha256, terminal_no_terminal_state;
  `test_the_missing_key_details_are_load_bearing`. All pass-2.
- tests/test_demo5_real_render_driver.py: `test_a_build_inputs_failure_exits_9`,
  `test_a_listing_failure_after_render_exits_8`, `test_a_listing_failure_before_render_exits_8`,
  `test_a_manifest_parse_failure_exits_10`, `test_a_resolve_failure_exits_7_without_a_traceback`,
  `test_an_unlistable_output_dir_exits_7_without_a_traceback`. All pass-2.
- tests/test_planning_record_frontmatter.py: `test_closed_new_phases_have_a_compliant_validation`,
  `test_new_summaries_carry_a_requirements_completed_list`, `test_new_verified_and_reviewed_instants_are_real`,
  `test_placeholder_suffixes_are_subsumed_by_is_midnight`, `test_r_inst_is_load_bearing[a]`, `[b]`, `[c]`,
  `test_r_sum_is_load_bearing`, `test_r_val_is_load_bearing`,
  `test_the_coarse_scope_count_sees_lowercase_and_nested_paths`,
  `test_the_floor_comparison_calls_coarse_verification_once`, `test_the_floor_is_load_bearing`,
  `test_the_floor_val_count_follows_the_frontmatter`, `test_the_module_docstring_dates_the_utc_judgement_to_84_06`,
  `test_the_recurrence_floor_is_pinned`. All pass-2.
- tests/test_suite_precheck_scripts.py: `test_a_failing_git_status_fails_porcelain`,
  `test_a_failing_rev_parse_fails_head`, `test_a_frozen_sha_that_is_not_40_hex_is_a_usage_error`,
  `test_a_missing_git_fails_its_check_without_a_traceback`, `test_a_non_ascii_digit_n0_is_a_usage_error`. All pass-2.
- tests/test_suite_shard_partition.py: `test_every_measured_shard_is_under_the_sixty_minute_ceiling`. Pass-2.
- tests/test_v67_consumption_record.py: `test_the_aud71_5_test_leaves_no_dangling_link`. Pass-2.

The full per-node list is in the `DECIDING` lines of `$SP/86-20-verify.txt`.

## Task 2 gates

- `86-20-gate-check86` `EXIT=0` `SELF-TEST 151/151`
- `86-20-gate-end72` `EXIT=0` `SELF-TEST 106/106`
- `86-20-gate-rehearse` `EXIT=0` `REHEARSE_OK`
- `86-20-gate-pins` `EXIT=0` `PINS_SAME` (from `$SP/86-20-pins.py`, which re-reads the six Step 0 pins)
- Credential sweep `EXIT=0`, `1 passed` (process check 0 beforehand).

## Agent picks

- The header wording of the node record follows the § Fixed values form, with `; FROZEN_R <sha> is pass 2`. Agent
  pick (not a ruling).
- Each `# command:` line starts at `./.venv` and expands the `$(cat ".../files-<n>.txt")` substitution to the file
  list, as `83-08-record.py` did. Agent pick (not a ruling).
- The CLASS file is a CR-stripped LF copy of `$SP/86-20-class.txt`. Agent pick (not a ruling).
- `$SP/86-20-record.py` writes only when every check holds. It printed `RECORD_OK` and then `WROTE`. Agent pick (not
  a ruling).
- `RED_FAILED` is part of `RECORD_OK`: each of the 11 reds must be FAILED or carry a Fix ruling. All 11 are FAILED.
  Agent pick (not a ruling).

## Deviations from Plan

1. **[R86-P2-13] SUMMARY frontmatter.** The plan pins `requirements-contributed: [CDEND-02]`. This SUMMARY reads
   `requirements-contributed: [CDEND-02, CDEND-01]` with `requirements-completed: []`, as ruling R86-P2-13
   (86-REQCOV-RULING.md, "Add CDEND-01 to contributed (Recommended)") requires. As a result, the Task 2 verify line
   `grep -cx 'requirements-contributed: \[CDEND-02\]'` prints `0`, not the pinned `1`. The plan file was not edited,
   and no requirement was ticked.
2. **Credential sweep interpreter flag.** The sweep ran with the plan's verbatim command
   (`./.venv/Scripts/python.exe -m pytest ...`), which has no `-B`. The dispatch rule asks for `-B`. The recurrence
   test does the same. The interpreter is the venv in both cases (T-1-28).

## Self-Check: PASSED

The C86-R commit `2d751be9e0` exists. Both C86-R files exist and equal HEAD (`HEAD_SAME True`).
