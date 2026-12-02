# Phase 68 -- phase-end targeted compare against BASE65 (SC3, SC5)

Plan: 68-04 (`.planning/phases/68-fetch-command-offline-end-to-end/68-04-PLAN.md`, sha256
`b7fd4ebbd063534ea30d4870e9434f1d61ed1ab7b7bf164ecf4f2f53298ad154`). Dispatch rule: `.planning/v6.6-DISPATCH-RULE.md`.
Rules: 68 § Common (68-01-PLAN.md). P0 = `c2ff829173032e6a317cd25e7fd4d03c9b30b9c7`; PLANS_COMMIT =
`6697f52546a14e325c611aaa42d02cbe7a622c83`; PLAN_BASE (HEAD at run) = `ac3220865febb54d6282c33fa529ce7c305ba9c1`.
BASE65 = `.planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s/65-WREG-BASELINE.txt`.

## Result

`REAL_OK`, 0 `DIFF` lines, judge exit 0. 3 failed nodes, exactly the pre-registered R66-C01..C03 environmental DEMO-0
reds, each FAILED in BASE65 and so unchanged (R68-08), each failure location in exactly one section with its
pre-registered error line (`FAILURES_OK`). No `CAP_EXCEEDED`, no `RERUN_3600`. SC3: 27/27 named nodes PASSED and every
SC3 file unchanged P0..HEAD and HEAD..worktree. DOUT-01 vacuous: no golden moved.

## Method

The 67-12 shape. One serial background run of the 77-file Phase 68 set at PLAN_BASE, in 23 groups, merged by the
67-12 merge script and judged node by node against BASE65 by the 66-04 judge. The judge execs CLASS65
(`65-WREG-CLASSIFY.py.txt`) `parse_output` / `parse_baseline`; it rules on nothing. Every script and list was extracted
with the 68 § Common EXTRACT command (never retyped). Each digest matched its pre-registered value:

| Script / list | Source | sha256 |
|---|---|---|
| `68-04-judge.py` | 66-04-PLAN.md `#### EXACT judge` | `21a96e1e1880c6fa911f7a9c50a4e6284cbe5e6d2879ca36d9562e4d2c290b84` |
| `68-04-merge.py` | 67-12-SUMMARY.md `### 67-12-merge.py` | `a15493a683e2aa101a9bcd3a7e6c37bb375dec3ce9d576de64a45126b2ab7de7` |
| `68-04-spec.py` | 68-04-PLAN.md `#### EXACT spec` | `a862bccbba09f1d86f87dab0eac42642d65627e782596a32f6bca5ad1b9df438` |
| `68-04-run.sh` | 68-04-PLAN.md `#### EXACT runner` (`bash -n` clean) | `2150e6d482885e16217c71a76244dd220578a8fa81acead17030939ad06116d3` |
| `68-04-options.txt` (44 lines) | 68-04-PLAN.md `#### EXACT options` | `2b635920bc0a07a8ffdf3e4ab8e24c9164ad24a45a0a789dd8e0c38e8ae55234` |
| `68-04-fileset.txt` (77 lines) | 68-04-PLAN.md `#### EXACT fileset` | `fc9105507a0c780426a0d01be43ad2e5f22a94a09f41f4ad8cbc748c2d78338b` |
| `68-04-groups.txt` (23 lines) | 68-04-PLAN.md `#### EXACT groups` | `6c87274cb604453384f3d6317e3dd7fcb2bd74f16651d1832e08803510f1a7a1` |
| `68-04-failures.py` | 68-04-PLAN.md `#### EXACT failures` | `c12474e0f7985a3e49243c4013f2c5d645e4523165fd4595157636371a85eda1` |

Caps per R68-07 "3,600 s for that file (Recommended)" -- "Adopt the X67-08 shape for Phase 68:
test_demo0_terminal_determinism.py (and any single file that alone exceeds 900 s) gets its own background run capped at
3,600 s. Every other group stays at 900 s." Every pytest ran with `-p tests.aa4_suite_netblock`, one process at a time,
with 0 venv python processes, PowerOnline True and at least 4 GB free physical memory checked before each group.

## Collect and spec

A read-only `--collect-only -q -p no:cacheprovider -p tests.aa4_suite_netblock` over the 77 files (0 venv python
processes before it) printed `3032 tests collected in 27.91s`, `PYTEST_EXIT=0`. The spec builder printed:

```text
GROUPS 23 FILES 77 NODES 3032
SPEC_OK
```

## File set (77)

The `#### EXACT fileset` block of 68-04-PLAN.md, extracted as `68-04-fileset.txt` (sha256 above): `tests/test_aa4_suite_*`
(2), the 31 `tests/test_demo0_*` files, `tests/test_demo1a_applicability_resolution.py`,
`tests/test_demo1a_demo0_byte_unchanged.py`, `tests/test_demo1a_phase_governance.py`,
`tests/test_demo1a_profile_boundaries.py`, `tests/test_demo1b_consumption_record.py`,
`tests/test_demo1b_phase30_governance.py`, `tests/test_demo2_layer_confinement.py`, the five `tests/test_demo3_*` files,
`tests/test_ems_v2_decision_reader_purity.py`, `tests/test_ems_v2_output_regen.py`,
`tests/test_ems_v2_run_records_purity.py`, `tests/test_lint_line_length_regression.py`, `tests/test_riskmvp_fetch.py`,
the 19 `tests/test_run_service_*` files, `tests/test_stream_identity_authority.py` and the seven
`tests/test_suite_shard_*` files. The groups are the `#### EXACT groups` block (23 rows, sha256 above).

## Run table

Runner start 2026-12-02T08:15:40-08:00, done 2026-12-02T09:28:02-08:00, HEAD `ac3220865febb54d6282c33fa529ce7c305ba9c1`,
done file `DONE`. Every group: 0 venv python processes before, PowerOnline True, no WAIT line, no kill file.

| Group | Result line | Seconds / cap | Free physical KB before | Exit |
|---|---|---|---|---|
| G01-sc3 | 237 passed in 78.83s | 82 / 900 | 15068348 | 0 |
| G02-retained | 104 passed in 63.45s | 66 / 900 | 15265132 | 0 |
| G03-crash | 696 passed in 319.71s | 325 / 900 | 14771164 | 0 |
| G04-fetch | 21 passed in 10.34s | 16 / 900 | 14798324 | 0 |
| G05-regen | 200 passed in 234.77s | 238 / 900 | 14748660 | 0 |
| G06-gates | 79 passed in 13.04s | 15 / 900 | 15935180 | 0 |
| G07-applic | 295 passed in 153.59s | 158 / 900 | 15866092 | 0 |
| G08-purity | 100 passed in 19.58s | 20 / 900 | 15649972 | 0 |
| G09-aa4 | 66 passed in 61.38s | 66 / 900 | 16006432 | 0 |
| G10-sweep | 25 passed in 44.15s | 46 / 900 | 16131656 | 0 |
| G11-byte | 58 passed in 29.91s | 31 / 900 | 15902812 | 0 |
| G12-d0a | 491 passed in 99.88s | 101 / 900 | 13921780 | 0 |
| G13-d0b | 1 failed, 256 passed in 38.94s | 41 / 900 | 14261168 | 1 |
| G14-d0c | 46 passed in 71.54s | 77 / 900 | 15082656 | 0 |
| G15-m1 | 22 passed in 1.87s | 6 / 900 | 14885288 | 0 |
| G16-m2 | 13 passed in 51.03s | 56 / 900 | 14975292 | 0 |
| G17-m3 | 5 passed in 15.61s | 20 / 900 | 14959908 | 0 |
| G18-m4 | 20 passed in 6.88s | 10 / 900 | 14832188 | 0 |
| G19-m5 | 25 passed in 17.02s | 21 / 900 | 14803056 | 0 |
| G20-mk | 57 passed in 505.08s | 509 / 900 | 14750692 | 0 |
| G21-sum | 2 failed, 63 passed in 479.95s | 483 / 900 | 14353688 | 1 |
| G22-ref | 136 passed in 521.69s | 524 / 900 | 14725496 | 0 |
| G23-det | 14 passed in 1406.53s | 1408 / 3600 | 14681724 | 0 |

`RERUN_3600` events: 0 (no `-killed900.txt` output exists). `CAP_EXCEEDED`: 0. The two red groups hold only the three
pre-registered reds (§ Failures).

Merge (`68-04-merge.py`, 23 inputs in spec order), last lines:

```text
MERGED 23 groups NODES 3032 SUMMARY 3 failed, 3029 passed in 4244.77s
MERGE_OK
```

## Options (44 lines) and their source records

| Option | Value | Source record |
|---|---|---|
| `--flip` | `tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set` | R66-C07 "Fix F7a (Recommended)" (66-RULINGS-CHECKPOINT.md) |
| `--flip` | `tests/test_demo1a_profile_boundaries.py::test_the_outside_glob_routing_exemptions_are_the_measured_set` | R66-C08 "Fix F8a (Recommended)" |
| `--flip` | `tests/test_suite_shard_partition.py::test_the_recorded_collected_counts_sum_and_clear_the_ast_floor` | R66-C13 "Fix F13a (Recommended)" |
| `--new-file` | `tests/test_riskmvp_fetch.py` | R68-05 new path (68-PLAN-RULINGS.md) |
| `--new-node` x13 | `test_ems_v2_output_regen.py::` `test_the_phase_64_tree_is_frozen_from_its_committed_table`, `test_the_phase_67_admitted_set_is_read_from_an_answered_record`, `test_apply67_refuses_a_halting_record`, `test_apply67_writes_only_admitted_ids`, `test_the_phase_67_record_and_table_are_both_present_or_both_absent`, `test_the_phase_67_edits_table_is_the_emit_of_a_fresh_regeneration`, `test_the_no_site_read_check_covers_the_phase_67_producers`, `test_the_reask_record_rules_the_reask_ids`, `test_the_reask_record_is_refused_unless_well_formed`, `test_apply67_plans_a_reask_id_only_under_its_reask_record`, `test_apply67_refuses_a_halting_or_unbound_reask_record`, `test_the_reask_binding_is_load_bearing`, `test_the_admission_chain_is_load_bearing` | 67-COMPARE.md § Options rows 4-15 and 46 |
| `--new-node` x5 | `test_ems_v2_output_regen.py::` `test_the_ruled_after_bytes_are_read_from_the_committed_packets`, `test_admission_is_bound_to_the_ruled_after_bytes`, `test_the_ruled_bytes_binding_is_load_bearing`, `test_the_committed_phase_67_record_admits_the_ruled_ids_and_does_not_halt`, `test_apply67_refuses_a_path_not_at_its_start_commit_bytes` | 67-13-SUMMARY.md § Design (X67-23) |

The options came only from the committed `#### EXACT options` block, never from the run.

## Judge output (full)

`68-04-judge.py real 68-04-files.txt 68-04-run.txt <44 options>`:

```text
SUMMARY 3 failed, 3029 passed in 4244.77s
NODES BASE65 2993 RUN 3032 NEW 39 FLIPS 3 DESELECTED 0
REAL_OK
```

`JUDGE_EXIT=0`; `DIFF` lines: 0. NEW 39 = 21 nodes of `tests/test_riskmvp_fetch.py` + 18 `--new-node` values.

## Failures (R66-C01..C03, R68-08)

Under R68-08 "Rely on BASE65 equality (Recommended)" -- "Drop the 'statement'. They pass the judge as unchanged against
BASE65 under R66-C01..C03 (re-baseline: environmental). Count each location separately and check the pre-registered
error lines. Any other change is a STOP." The merged run's FAILED lines are exactly:

```text
FAILED tests/test_demo0_source_classifier.py::test_a_candidate_source_cannot_be_the_authority_that_raises_demo_eligible
FAILED tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected
FAILED tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value
```

`68-04-failures.py` output (`FAILURES_EXIT=0`; `killed900` occurs 0 times in `68-04-failures.txt`):

```text
LOC tests/test_demo0_source_classifier.py:1309: AssertionError SECTIONS 1 FRAGMENT ok
LOC tests/test_demo0_summary.py:404: AssertionError SECTIONS 1 FRAGMENT ok
LOC tests/test_demo0_summary.py:409: AssertionError SECTIONS 1 FRAGMENT ok
GROUPS_READ 23
FAILURES_OK
```

The recorded sections (`68-04-failures.txt`, lines cut at 220 columns):

```text
## G13-d0b __ test_a_candidate_source_cannot_be_the_authority_that_raises_demo_eligible __
E           AssertionError: registry/real_repository_onboarding_pilot_authority.json classified 'UNRESOLVED', expected CANDIDATE -- D15-10's fixture is no longer a candidate source, this test's premise no longer holds
E           assert 'UNRESOLVED' == 'CANDIDATE'
tests/test_demo0_source_classifier.py:1309: AssertionError
## G21-sum __________ test_every_provenance_entry_resolves_to_the_emitted_value __________
E       AssertionError: assert ['ems_commit'...IES_MODIFIED'] == []
E         Left contains 3 more items, first extra item: 'ems_commit'
tests/test_demo0_summary.py:404: AssertionError
## G21-sum __________________ test_a_stale_provenance_value_is_detected __________________
E       AssertionError: assert ['ems_commit'...IES_MODIFIED'] == []
E         Left contains 3 more items, first extra item: 'ems_commit'
tests/test_demo0_summary.py:409: AssertionError
```

(Blank `E` and diff-marker lines are omitted above; they are in the scratch record.)

## SC3

ROADMAP § Phase 68 SC3: "LIVE-04, the run-service no-network gates and the four crash-matrix module lists are
unchanged, each asserted by its existing named test passing and by `git diff --quiet` over their files."

Named nodes in the merged run (`68-04-sc3.txt`, last line `SC3_NODES_OK 27`):

| Kind | Node | Outcome |
|---|---|---|
| LIVE-04 | `tests/test_run_service_retained_gates.py::test_a_dot_git_target_is_refused_by_all_three_schema_patterns` | PASSED |
| LIVE-04 | `...::test_every_schema_required_list_is_sorted` | PASSED |
| LIVE-04 | `...::test_no_network_call_is_reachable_in_tests` | PASSED |
| LIVE-04 | `...::test_no_src_module_outside_the_pinned_demo1b_set_imports_the_transport` | PASSED |
| LIVE-04 | `...::test_stage_two_is_the_only_src_caller_of_the_demo3_build_on_the_retained_path` | PASSED |
| LIVE-04 | `...::test_the_command_flag_set_is_closed_at_eight` | PASSED |
| LIVE-04 | `...::test_the_four_unserved_classes_remain_supplied_artifacts` | PASSED |
| LIVE-04 | `...::test_the_opener_seam_check_is_load_bearing` | PASSED |
| LIVE-04 | `...::test_the_real_request_checks_run_below_the_opener_seam` | PASSED |
| LIVE-04 | `...::test_the_request_schema_is_closed_and_has_no_mode` | PASSED |
| LIVE-04 | `...::test_the_retained_path_gate_fires_on_a_planted_caller` | PASSED |
| LIVE-04 | `...::test_the_retained_path_gate_is_load_bearing` | PASSED |
| LIVE-04 | `...::test_the_transport_importer_gate_is_load_bearing` | PASSED |
| LIVE-04 | `...::test_the_transport_is_byte_unchanged` | PASSED |
| No-network | `tests/test_run_service_gates.py::test_every_run_service_module_closure_is_network_free` | PASSED |
| No-network | `tests/test_run_service_entry_gates.py::test_the_entry_closure_reaches_no_process_and_no_network` | PASSED |
| No-network | `tests/test_run_service_entry_gates.py::test_the_entry_closure_reads_no_environment_variable` | PASSED |
| No-network | `tests/test_run_service_retained_closure.py::test_the_retained_module_reaches_no_network_process_or_environment` | PASSED |
| No-network | `tests/test_run_service_chain_gates.py::test_the_chain_module_is_in_the_network_sweep` | PASSED |
| No-network | `tests/test_run_service_store_gates.py::test_the_store_module_is_in_the_network_sweep` | PASSED |
| No-network | `tests/test_run_service_terminal_gates.py::test_the_terminal_module_is_in_the_network_sweep` | PASSED |
| No-network | `tests/test_run_service_recovery_gates.py::test_the_recovery_module_is_in_the_network_sweep` | PASSED |
| No-network | `tests/test_run_service_command.py::test_the_command_reads_no_environment_variable_at_run_time` | PASSED |
| Crash list | `tests/test_run_service_crash_matrix.py::test_the_wide_fault_snapshot_covers_every_run_service_module` | PASSED |
| Crash list | `...::test_the_module_state_snapshot_covers_every_module_the_run_service_reaches` | PASSED |
| Crash list | `...::test_the_run_service_import_closure_holds_only_tracked_src` | PASSED |
| Crash list | `...::test_the_tracked_run_service_files_are_pinned` | PASSED |

`git diff --quiet` over the ten SC3 test files, `src/hayes_verify/demo1b_github_transport.py` and
`'src/hayes_verify/run_service_*.py'` (8 tracked modules): P0..HEAD exit 0, HEAD..worktree exit 0 (`SC3_FILES_SAME`).
`git diff --quiet "$P0" HEAD -- pyproject.toml .gitignore tests/run_service_retained_stage1.py
tests/demo1b_recorded_github.py tests/fixtures docs/demo1a docs/demo1b`: exit 0 (`PROTECTED_SAME`).

## DOUT-01 / D68-08 vacuity

DOUT-01: "Every expected or golden output that changes anywhere in v6.6 ... is regenerated by a committed script. Each is
shown as a before/after diff at a blocking `checkpoint:human-verify`, with one ruling per file, recorded verbatim. No
output is ever accepted by an agent." D68-08: "A moved golden goes through DOUT-01."

`git diff --quiet` over `docs/run_service/TERMINAL_RECORD_GOLDEN.json` and
`docs/ems_v2/ems_v2_run_service_package_golden.json`: P0..HEAD exit 0, HEAD..worktree exit 0;
`tests/test_ems_v2_output_regen.py::test_every_admitted_output_equals_a_fresh_regeneration` PASSED in the merged run
(`DOUT01_VACUOUS`). No golden moved, so DOUT-01 has nothing to rule for Phase 68 and no checkpoint is owed.

## Phase surface

`git diff --name-only "$P0" HEAD -- . ':!.planning'` printed exactly (`PHASE_SURFACE_EXACT`):

```text
src/hayes_verify/riskmvp_fetch.py
tests/suite_shards.json
tests/test_demo1a_profile_boundaries.py
tests/test_riskmvp_fetch.py
```

## Scope

No full suite ran here; the full suite is Phase 69's (Q8). No requirement box is ticked here; the orchestrator ticks
DFETCH-01 and DE2E-01 by hand after verification. No live run, network call, GitHub use or token was involved.
