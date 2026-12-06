# Phase 72 -- suite comparison with the v6.6 final suite (RREG-01, SC3)

Written by the executor of plan 72-10 (agent-authored) from the SCRATCH run outputs and the CLASS72 output. It
records the run and rules on nothing. Every outcome change below is covered by a v6.7 plan or a recorded ruling.
This is the phase's last artifact (D72-11).

## Result

- **`FINDINGS 3`**. CLASS72 exits `1`. The three findings are exactly the three GONE nodes pre-registered in
  72-WREG-EXPECTED.txt (`# EXPECTED FINDINGS 3`). Each is `CLASS.baselined`, `baseline PASSED -> run ABSENT`, and is a
  Phase 71 rename (see § Named nodes).
- **No unnamed outcome change.** D72-12 put nothing to the developer.
- Shard 3 took more than 3600 s in both of its runs. Under R72-E23 the run is accepted and the reshard is carried (see
  § Shard 3 overrun and the machine-wide slowdown).

## Fixed values

- FROZEN = `2e1403d439af5d4dc82812352297ebc5315ef429` (the 72-09 SUMMARY commit). Every shard ran at FROZEN.
- After the run, the ruling-record commit `9600c8805ae601b7b4f69ab3a04f10ee8067ca45` (R72-E23) touched only
  `72-PLAN-RULINGS.md`.
- PLANS_COMMIT `105107e604`.
- C72-COUNTS `edf00be971905cd3eb78814d0a259aad6b758d7c`; collected counts 57/1534/1667/1498/1311/3646, total 9713.
- C72-X `353cda07c855b74d7ec6a72263d987dcb2eaf534` (72-WREG-EXPECTED.txt).
- C72-K `1a8c13c1fa4cf9f6c6ad999858f29991ebc39f89` (72-WREG-CLASSIFY.py.txt).
- All three are ancestors of FROZEN, in that order. No src, tests, docs, schemas or contracts commit falls in
  C72-COUNTS..FROZEN.
- Baseline: the v6.6 final suite.
  - Plan 69-11, recorded in 69-COMPARE.md; FROZEN `f82ae03ab0`.
  - Result: 10 failed / 9524 passed / 1 skipped (9535 nodes), recorded node by node in 69-WREG-FINAL.txt.
- Node record: 72-WREG-FINAL.txt, committed in C72-FR `e05bf4c6d198c579f09e765aad4c0aa59b4d72c0`.
- Shard-6 seconds: C72-S6 `d9e196cd0609dd191b487adecd16af2a68ee1c70` changed it from 2180.23 to 3347.65.

## Method

- **Pre-checks.** Each shard ran only after all of these held:
  - HEAD == FROZEN;
  - no venv Python process;
  - porcelain equal to PORC0 (266);
  - `git diff --quiet` over `pyproject.toml src schemas contracts .gitignore tests`;
  - no `conftest.py` added;
  - no dangling `.pytest-temp` link;
  - AC power.
- **Launch.** One shard at a time, in the background:
  `./.venv/Scripts/python.exe -m pytest -q -rA --no-fold-skipped --durations=0 -p tests.aa4_suite_netblock <shard
  files>`. Each shard's file list came from tests/suite_shards.json at FROZEN. The exit code was written unpiped to a
  `.exit` file.
- **Kernel-Power.** After each shard, the strict read (`72-10-kp-strict.ps1`, the 64-14 text) covered that shard's
  window.
- **Re-run.** D64-13 allows one re-run of a shard whose output holds `TimeoutExpired` or whose window has Kernel-Power
  events. Shard 3 used it.
- **Classification.** CLASS72 was run as follows, with `--collected 57,1534,1667,1498,1311,3646`:

  ```
  ./.venv/Scripts/python.exe -B 72-WREG-CLASSIFY.py.txt --baseline 69-WREG-FINAL.txt
    --expected 72-WREG-EXPECTED.txt --shards <six outputs> --shard-kp n=<kp> (n = 1..6)
    --rerun 3=<shard-3 re-run> --rerun-kp 3=<its kp>
  ```

- **Node record.** It was written by script from the outputs, using CLASS72's own `parse_output`. It has 7
  `# command:` blocks: the six counted runs, plus shard 3's first run as a block marked uncounted (R72-E23).

## Digests

| Input or output | sha256 |
|---|---|
| 72-WREG-CLASSIFY.py.txt (CLASS72) | `834ba5147231f48524dff6d7964633f2b9da3632f77bba6d098e247e0b95ac24` |
| 72-WREG-EXPECTED.txt | `2c4b472efa5a3333a9ecd1078a1e3c378e9c8915874001484b299dd63d0c8444` |
| 69-WREG-FINAL.txt (baseline) | `0d66dff1b489b43d6b2bdfb67e8cd32bd54878f345c6550900b5fb463e62282c` |
| 72-10-kp-strict.ps1 | `44a099662d56057dd93bf41516a71645fc7efef5c7575f815db4905c2e9af0f5` |
| 72-10-shard-1.txt | `9ef3373bcbdfcc8948d572b3589d4d980f748b342ecd5a1957edd72063fad82b` |
| 72-10-shard-2.txt | `e297129bb30df5f500be207ebe26aae97b122dce02bb68bd717c52b1e00af34a` |
| 72-10-shard-3.txt (first, uncounted) | `b88d8bcdda93ae56dc2419562d1cbe3e3bba69e8d252f852cd298a36292495e5` |
| 72-10-shard-3-rerun.txt (counted) | `cc9798d2af4550bb05620a5ba895b9575155336c63f0e82293eb8140261543a3` |
| 72-10-shard-4.txt | `6f0a14a395c0d0923e8d14490c3956e3b51ecb4b4ae4f41ca38be2a23af77deb` |
| 72-10-shard-5.txt | `02f032d351f45a666494d936d6b7aa868b49df2db01aa181483660b83d1f08c7` |
| 72-10-shard-6.txt | `9bdf5fa48b9ed407a03c83b4d5cc732604530516aec9da18adeb541935000996` |
| 72-10-class.txt (CLASS72 output) | `a749872f5116e81d8465511f603e47bfb2f4acbecc0142297e2e99d4a2d1beb8` |
| 72-WREG-FINAL.txt (node record) | `04d7250391248a92bd7ce3c6b2a540d5130c75323d850ed297eac8a04d2d0d56` |

## Shards

All windows are local time (EST), 2026-12-05.

| Shard | Window | Exit | Summary line | KP line |
|---|---|---|---|---|
| 1 | 17:59:53 .. 18:09:23 | 0 | `57 passed in 569.59s (0:09:29)` | `read ok events 0` |
| 2 | 18:09:34 .. 18:31:39 | 1 | `2 failed, 1532 passed in 1324.08s (0:22:04)` | `read ok events 0` |
| 3 first (uncounted) | 18:32:20 .. 19:45:20 | 1 | `6 failed, 1661 passed in 4379.85s (1:12:59)` | `read ok events 0` |
| 3 re-run (counted) | 19:46:05 .. 20:56:48 | 1 | `5 failed, 1662 passed in 4242.12s (1:10:42)` | `read ok events 0` |
| 4 | 20:57:11 .. 21:36:00 | 0 | `1498 passed in 2327.89s (0:38:47)` | `read ok events 0` |
| 5 | 21:36:43 .. 22:04:26 | 1 | `1 failed, 1310 passed in 1662.01s (0:27:42)` | `read ok events 0` |
| 6 | 22:04:43 .. 23:00:32 | 1 | `3 failed, 3642 passed, 1 skipped in 3347.65s (0:55:47)` | `read ok events 0` |

- Counted total: 11 failed / 9701 passed / 1 skipped = 9713 nodes, in 13473.34 s. (Corrected at the Phase 72 close per 72-VERIFICATION.md W-1; the committed figure read 20 failed / 9692 passed.)
- Each KP file holds exactly one `read ok events` line. Every `.err` file is empty.

## Shard 3 overrun and the machine-wide slowdown

**Shard 3 went over the 3600 s ceiling in both runs:**
- first run: 4379.85 s;
- counted re-run: 4242.12 s.

Plan 72-10 treats any shard at or above 3600 s as a STOP. The executor stopped with nothing committed.

**The first run's `TimeoutExpired`.**
- Node: `tests/test_ems_v2_pin_copy.py::test_the_copy_and_pin_record_were_added_after_the_verify_record_and_its_test`.
  Its baseline outcome is PASSED.
- It FAILED when a `git cat-file tree` call (`src/hayes_verify/demo1a_git_reader.py` `_run_git`, reached through
  `demo1a_profile_consumption_gate.blob_at_commit`) exceeded its 30 s timeout. The test call took 404.71 s.
- That justified D64-13's one re-run, in which the node PASSED. CLASS72 printed `INFO RERUN shard-3 clean` and
  `CLASS RERUN ... shard-3 FAILED re-run PASSED (counted by the clean re-run)`.

**The slowdown is machine-wide, not specific to shard 3.** Every shard ran slower than in the 69-11 final suite:

| Shard | 69-11 seconds | 72-10 seconds | Ratio |
|---|---|---|---|
| 1 | 464.67 | 569.59 | 1.23 |
| 2 | 895.49 | 1324.08 | 1.48 |
| 3 | 3025.80 | 4242.12 (counted) / 4379.85 (first) | 1.40 / 1.45 |
| 4 | 1359.03 | 2327.89 | 1.71 |
| 5 | 912.05 | 1662.01 | 1.82 |
| 6 | 2180.23 | 3347.65 | 1.54 |
| total (counted) | 8837.27 | 13473.34 | 1.52 |

- Shard 6 now holds 3646 nodes against 3485 in 69-11. Shard 3 holds 1667 against 1656.
- All seven Kernel-Power reads show 0 events (506/507), so no standby occurred in any window.
- The machine was on AC power before every shard.

**R72-E23** (72-PLAN-RULINGS.md, recorded at `9600c8805a`). Asked through the orchestrator's own AskUserQuestion,
header "72-10 secs".
- Selection (verbatim): "Accept run, carry reshard (Recommended)".
- Option text: "Keep this run. Record shard 3's overrun and the slowdown in 72-COMPARE.md; reshard goes to the cleanup
  milestone. 72-10 commits the node record (both shard-3 runs listed), shard-6 seconds, SUMMARY, then 72-COMPARE.md."

**The reshard of shard 3 is carried to the post-demo cleanup milestone.**
- Shard 3's stored `seconds` in tests/suite_shards.json is unchanged at 3074.73.
- Only shard-6's value was re-measured (C72-S6).
- After C72-S6, `tests/test_suite_shard_partition.py` and `tests/test_suite_shard_completeness.py` gave
  `15 passed`.

## CLASS72 output

Every line of `72-10-class.txt` that is not a per-node `CLASS` line:

```
INFO BASELINE files 307 node-files 307 nodes 9535 lines 9535 runs shard-1=57 shard-2=1534 shard-3=1656 shard-4=1498 shard-5=1305 shard-6=3485
INFO SHARD shard-1 nodes 57 summary "57 passed in 569.59s (0:09:29)"
INFO KP shard-1 READ events 0
INFO COLLECTED shard-1 effective nodes 57 collected 57
INFO SHARD shard-2 nodes 1534 summary "2 failed, 1532 passed in 1324.08s (0:22:04)"
INFO KP shard-2 READ events 0
INFO COLLECTED shard-2 effective nodes 1534 collected 1534
INFO SHARD shard-3 nodes 1667 summary "6 failed, 1661 passed in 4379.85s (1:12:59)"
INFO KP shard-3 READ events 0
INFO SHARD shard-3 re-run nodes 1667 summary "5 failed, 1662 passed in 4242.12s (1:10:42)"
INFO KP shard-3 re-run READ events 0
INFO RERUN shard-3 clean
INFO COLLECTED shard-3 effective nodes 1667 collected 1667
INFO SHARD shard-4 nodes 1498 summary "1498 passed in 2327.89s (0:38:47)"
INFO KP shard-4 READ events 0
INFO COLLECTED shard-4 effective nodes 1498 collected 1498
INFO SHARD shard-5 nodes 1311 summary "1 failed, 1310 passed in 1662.01s (0:27:42)"
INFO KP shard-5 READ events 0
INFO COLLECTED shard-5 effective nodes 1311 collected 1311
INFO SHARD shard-6 nodes 3646 summary "3 failed, 3642 passed, 1 skipped in 3347.65s (0:55:47)"
INFO KP shard-6 READ events 0
INFO COLLECTED shard-6 effective nodes 3646 collected 3646
FINDING BASELINED tests/test_run_service_entry_gates.py::test_the_entry_catches_exception_once_and_never_base_exception baseline PASSED -> run ABSENT [CLASS.baselined]
FINDING BASELINED tests/test_v66_gate_records.py::test_the_go_no_go_record_is_absent_or_verbatim baseline PASSED -> run ABSENT [CLASS.baselined]
FINDING BASELINED tests/test_v66_gate_records.py::test_the_owner_approval_record_is_absent_or_verbatim baseline PASSED -> run ABSENT [CLASS.baselined]
COUNTS CARRIED=0 KEEPOLD=0 ACCEPTED=181 NAMED=8 PRIOR=11 ASK_IF_RED=0 BASELINED=9513 NO_BASELINE_PASS=0 NO_BASELINE_RED=0 NO_BASELINE_OTHER=0
FINDINGS 3
```

The `CLASS RERUN` line:
`CLASS RERUN tests/test_ems_v2_pin_copy.py::test_the_copy_and_pin_record_were_added_after_the_verify_record_and_its_test shard-3 FAILED re-run PASSED (counted by the clean re-run)`.

## Named nodes

### R71-E1

- `tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs` is FAILED in
  shard 3 (both runs). It is **red as expected** under R71-E1 ("Record as expected red (Recommended)") and is listed
  PRIOR in 72-WREG-EXPECTED.txt. In v6.6 (69-WREG-FINAL.txt) it was PASSED.

### The ten v6.6 ruled reds (PRIOR, red as in the baseline)

| Ruling | Node | Shard |
|---|---|---|
| R66-C01 | `tests/test_demo0_source_classifier.py::test_a_candidate_source_cannot_be_the_authority_that_raises_demo_eligible` | 6 |
| R66-C02 | `tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected` | 2 |
| R66-C03 | `tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value` | 2 |
| R66-C04 | `tests/test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest` | 3 |
| R66-C05 | `tests/test_demo1a_certification_replay.py::test_each_golden_replays_through_the_entry_point_and_reproduces` | 6 |
| R66-C06 | `tests/test_demo1a_certification_replay.py::test_main_exits_non_zero_under_a_shadowed_hayes_verify` | 6 |
| R66-C09 | `tests/test_demo1a_readonly_proof.py::test_no_reflog_identity_enters_the_record` | 3 |
| R66-C10 | `tests/test_demo1a_readonly_proof.py::test_the_layers_hold_together_and_cover_what_they_claim` | 3 |
| R66-C11 | `tests/test_demo1a_readonly_proof.py::test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch` | 3 |
| R66-C12 | `tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build` | 5 |

All ten are FAILED, as in the baseline (`.planning/v6.6-RULED-REDS.json`, REBASELINED).

### The three Phase 71 renames (the three GONE findings)

Each old node is a `CLASS.baselined` finding (`baseline PASSED -> run ABSENT`). Each new node is ACCEPTED and PASSED,
citing 71-09-SUMMARY.md § Renamed nodes.

| Old node (baseline PASSED, now absent) | New node (ACCEPTED, PASSED) | Renamed by |
|---|---|---|
| `tests/test_run_service_entry_gates.py::test_the_entry_catches_exception_once_and_never_base_exception` | `tests/test_run_service_entry_gates.py::test_the_entry_has_five_exception_handlers_and_no_base_or_bare_handler` | 71-06-SUMMARY.md |
| `tests/test_v66_gate_records.py::test_the_go_no_go_record_is_absent_or_verbatim` | `tests/test_v66_gate_records.py::test_the_go_no_go_record_is_present_and_verbatim` | 71-04-SUMMARY.md |
| `tests/test_v66_gate_records.py::test_the_owner_approval_record_is_absent_or_verbatim` | `tests/test_v66_gate_records.py::test_the_owner_approval_record_is_present_and_verbatim` | 71-04-SUMMARY.md |

### The 8 D70-01 re-pinned nodes (NAMED, all PASSED)

From 70-02-SUMMARY.md § The 8 named nodes:

- `tests/test_v61_closing_gate.py::test_claude_md_is_unchanged_over_committed_trees` PASSED
- `tests/test_v61_closing_gate.py::test_the_claude_md_pin_is_load_bearing` PASSED
- `tests/test_v61_closing_packet.py::test_every_figure_traces_to_its_source` PASSED
- `tests/test_v61_closing_packet.py::test_review_packet_is_the_renderers_output` PASSED
- `tests/test_v61_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs` PASSED
- `tests/test_v61_closing_packet.py::test_the_unfixed_review_ids_are_listed_with_their_rulings` PASSED
- `tests/test_v62_closing_gate.py::test_claude_md_is_unchanged_over_committed_trees` PASSED
- `tests/test_v62_closing_gate.py::test_the_claude_md_pin_is_load_bearing` PASSED

### Every new Phase 70-72 node (ACCEPTED)

Each node is new in v6.7 and cites the first Phase 70-72 SUMMARY that names its test function. Where none does, it
cites the first PLAN, marked `(R72-E22)` ("Cite first PLAN (Recommended)"). Every citing record sits in its phase's
directory under `.planning/phases/`.

181 nodes, every one PASSED as ACCEPTED requires (CLASS.accepted raised no finding).

#### Phase 70 (19 nodes)

`70-01-PLAN.md (R72-E22)` (1):

- `tests/test_v67_run_package.py::test_the_committed_claude_md_prefix_is_the_named_base` PASSED

`70-03-PLAN.md (R72-E22)` (1):

- `tests/test_riskmvp_fetch.py::test_the_temp_sibling_detail_is_load_bearing` PASSED

`70-03-SUMMARY.md` (4):

- `tests/test_riskmvp_fetch.py::test_a_blocked_cleanup_after_a_read_refusal_names_the_leftover` PASSED
- `tests/test_riskmvp_fetch.py::test_a_blocked_cleanup_after_an_exhausted_rename_names_the_leftover_and_the_next_fetch_names_it` PASSED
- `tests/test_riskmvp_fetch.py::test_an_exhausted_rename_leaves_no_partial_sibling_when_a_retried_cleanup_succeeds` PASSED
- `tests/test_riskmvp_fetch.py::test_the_cleanup_retry_is_load_bearing` PASSED

`70-04-PLAN.md (R72-E22)` (9):

- `tests/test_v67_run_package.py::test_each_output_labels_controls_030_052_062_075_synthetic` PASSED
- `tests/test_v67_run_package.py::test_the_amendment_draft_and_walkthrough_name_the_base_by_length_and_sha256` PASSED
- `tests/test_v67_run_package.py::test_the_commands_use_distinct_placeholders_for_out_store_root_and_retained_set` PASSED
- `tests/test_v67_run_package.py::test_the_fetch_and_run_commands_parse_under_the_real_argument_parsers` PASSED
- `tests/test_v67_run_package.py::test_the_label_check_is_load_bearing` PASSED
- `tests/test_v67_run_package.py::test_the_pair_is_refused_when_the_retained_set_is_not_the_fetch_out` PASSED
- `tests/test_v67_run_package.py::test_the_pair_is_refused_when_the_store_root_and_retained_set_overlap` PASSED
- `tests/test_v67_run_package.py::test_the_run_package_states_the_assessment_package_stays_unlabelled` PASSED
- `tests/test_v67_run_package.py::test_the_v66_package_fails_the_v67_checks` PASSED

`70-04-SUMMARY.md` (4):

- `tests/test_v67_run_package.py::test_the_base_statement_check_is_load_bearing` PASSED
- `tests/test_v67_run_package.py::test_the_claude_md_base_check_is_load_bearing` PASSED
- `tests/test_v67_run_package.py::test_the_overlap_clause_is_load_bearing` PASSED
- `tests/test_v67_run_package.py::test_the_retained_set_clause_is_load_bearing` PASSED

#### Phase 71 (120 nodes)

`71-01-PLAN.md (R72-E22)` (3):

- `tests/test_run_service_applicability_pin.py::test_a_dict_subclass_or_never_unequal_manifest_is_refused` PASSED
- `tests/test_v67_run_package.py::test_run_service_refuses_overlapping_store_and_retained_set` PASSED
- `tests/test_v67_run_package.py::test_the_overlap_normaliser_treats_win32_equivalent_spellings_as_one_directory` PASSED

`71-01-SUMMARY.md` (3):

- `tests/test_run_service_applicability_pin.py::test_a_test_only_seam_liar_stamp_is_refused_on_a_fresh_run` PASSED
- `tests/test_v67_run_package.py::test_overlap_refusal_is_load_bearing` PASSED
- `tests/test_v67_run_package.py::test_the_win32_spelling_normalisation_is_load_bearing` PASSED

`71-02-PLAN.md (R72-E22)` (3):

- `tests/test_v66_gate_records.py::test_a_missing_gate_record_is_reported` PASSED
- `tests/test_v66_gate_records.py::test_the_phase_69_declared_surface_equals_the_changed_files` PASSED
- `tests/test_v66_gate_records.py::test_v66_gate_records_equal_ruling_commit_blobs` PASSED

`71-02-SUMMARY.md` (12):

- `tests/test_v67_run_package.py::test_a_malformed_command_line_is_a_named_problem` PASSED
- `tests/test_v67_run_package.py::test_each_base_statement_clause_is_load_bearing` PASSED
- `tests/test_v67_run_package.py::test_each_placeholder_clause_is_load_bearing` PASSED
- `tests/test_v67_run_package.py::test_head_claude_md_is_the_8091_byte_base` PASSED
- `tests/test_v67_run_package.py::test_the_amendment_draft_is_not_adopted` PASSED
- `tests/test_v67_run_package.py::test_the_no_instant_check_catches_every_iso_8601_shape` PASSED
- `tests/test_v67_run_package.py::test_the_package_states_the_working_directory_and_path_spelling` PASSED
- `tests/test_v67_run_package.py::test_the_pre_swap_commit_is_the_swap_parent_and_every_copy_equals_it` PASSED
- `tests/test_v67_run_package.py::test_the_run_package_names_the_run_service_overlap_refusal` PASSED
- `tests/test_v67_run_package.py::test_the_synthetic_label_branch_is_load_bearing` PASSED
- `tests/test_v67_run_package.py::test_the_synthetic_label_ids_match_control_slots` PASSED
- `tests/test_v67_run_package.py::test_the_whole_file_claude_md_pin_is_load_bearing` PASSED

`71-03-SUMMARY.md` (4):

- `tests/test_riskmvp_fetch.py::test_a_blocked_cleanup_after_an_unexpected_error_names_the_leftover` PASSED
- `tests/test_riskmvp_fetch.py::test_an_interrupted_fetch_names_a_blocked_leftover_on_stderr` PASSED
- `tests/test_riskmvp_fetch.py::test_the_interrupted_leftover_print_is_load_bearing` PASSED
- `tests/test_riskmvp_fetch.py::test_the_leftover_naming_is_load_bearing` PASSED

`71-04-PLAN.md (R72-E22)` (38):

- `tests/test_v67_gate_records.py::test_each_rgate_refusal_case_is_reported[RGATE-01:absent]` PASSED
- `tests/test_v67_gate_records.py::test_each_rgate_refusal_case_is_reported[RGATE-01:agent_marker]` PASSED
- `tests/test_v67_gate_records.py::test_each_rgate_refusal_case_is_reported[RGATE-01:carried_over]` PASSED
- `tests/test_v67_gate_records.py::test_each_rgate_refusal_case_is_reported[RGATE-01:no_question]` PASSED
- `tests/test_v67_gate_records.py::test_each_rgate_refusal_case_is_reported[RGATE-01:options_not_recorded]` PASSED
- `tests/test_v67_gate_records.py::test_each_rgate_refusal_case_is_reported[RGATE-01:relay_missing]` PASSED
- `tests/test_v67_gate_records.py::test_each_rgate_refusal_case_is_reported[RGATE-01:selection_empty]` PASSED
- `tests/test_v67_gate_records.py::test_each_rgate_refusal_case_is_reported[RGATE-01:selection_unoffered]` PASSED
- `tests/test_v67_gate_records.py::test_each_rgate_refusal_case_is_reported[RGATE-02:absent]` PASSED
- `tests/test_v67_gate_records.py::test_each_rgate_refusal_case_is_reported[RGATE-02:agent_marker]` PASSED
- `tests/test_v67_gate_records.py::test_each_rgate_refusal_case_is_reported[RGATE-02:carried_over]` PASSED
- `tests/test_v67_gate_records.py::test_each_rgate_refusal_case_is_reported[RGATE-02:no_question]` PASSED
- `tests/test_v67_gate_records.py::test_each_rgate_refusal_case_is_reported[RGATE-02:options_not_recorded]` PASSED
- `tests/test_v67_gate_records.py::test_each_rgate_refusal_case_is_reported[RGATE-02:owner_slot_absent]` PASSED
- `tests/test_v67_gate_records.py::test_each_rgate_refusal_case_is_reported[RGATE-02:relay_missing]` PASSED
- `tests/test_v67_gate_records.py::test_each_rgate_refusal_case_is_reported[RGATE-02:run_slot_absent]` PASSED
- `tests/test_v67_gate_records.py::test_each_rgate_refusal_case_is_reported[RGATE-02:selection_empty]` PASSED
- `tests/test_v67_gate_records.py::test_each_rgate_refusal_case_is_reported[RGATE-02:selection_unoffered]` PASSED
- `tests/test_v67_gate_records.py::test_each_rgate_refusal_case_is_reported[RGATE-02:wording_absent]` PASSED
- `tests/test_v67_gate_records.py::test_each_rgate_refusal_case_is_reported[RGATE-03:absent]` PASSED
- `tests/test_v67_gate_records.py::test_each_rgate_refusal_case_is_reported[RGATE-03:agent_marker]` PASSED
- `tests/test_v67_gate_records.py::test_each_rgate_refusal_case_is_reported[RGATE-03:carried_over]` PASSED
- `tests/test_v67_gate_records.py::test_each_rgate_refusal_case_is_reported[RGATE-03:free_go_owner_not_approving]` PASSED
- `tests/test_v67_gate_records.py::test_each_rgate_refusal_case_is_reported[RGATE-03:free_go_without_adoption]` PASSED
- `tests/test_v67_gate_records.py::test_each_rgate_refusal_case_is_reported[RGATE-03:free_go_without_owner]` PASSED
- `tests/test_v67_gate_records.py::test_each_rgate_refusal_case_is_reported[RGATE-03:go_before_append]` PASSED
- `tests/test_v67_gate_records.py::test_each_rgate_refusal_case_is_reported[RGATE-03:go_owner_not_approving]` PASSED
- `tests/test_v67_gate_records.py::test_each_rgate_refusal_case_is_reported[RGATE-03:go_without_adoption]` PASSED
- `tests/test_v67_gate_records.py::test_each_rgate_refusal_case_is_reported[RGATE-03:go_without_owner]` PASSED
- `tests/test_v67_gate_records.py::test_each_rgate_refusal_case_is_reported[RGATE-03:no_question]` PASSED
- `tests/test_v67_gate_records.py::test_each_rgate_refusal_case_is_reported[RGATE-03:nogo_permits_run]` PASSED
- `tests/test_v67_gate_records.py::test_each_rgate_refusal_case_is_reported[RGATE-03:options_not_recorded]` PASSED
- `tests/test_v67_gate_records.py::test_each_rgate_refusal_case_is_reported[RGATE-03:records_one_text]` PASSED
- `tests/test_v67_gate_records.py::test_each_rgate_refusal_case_is_reported[RGATE-03:relay_missing]` PASSED
- `tests/test_v67_gate_records.py::test_each_rgate_refusal_case_is_reported[RGATE-03:selection_empty]` PASSED
- `tests/test_v67_gate_records.py::test_each_rgate_refusal_case_is_reported[RGATE-03:selection_unoffered]` PASSED
- `tests/test_v67_gate_records.py::test_every_rgate_answered_form_is_well_formed` PASSED
- `tests/test_v67_gate_records.py::test_rgate_presence_is_load_bearing` PASSED

`71-05-SUMMARY.md` (30):

- `tests/test_v66_ruled_reds.py::test_a_duplicate_ruling_or_diagnosis_section_is_reported` PASSED
- `tests/test_v66_ruled_reds.py::test_each_review_branch_is_load_bearing[base65_sha_pin]` PASSED
- `tests/test_v66_ruled_reds.py::test_each_review_branch_is_load_bearing[baseline_pin]` PASSED
- `tests/test_v66_ruled_reds.py::test_each_review_branch_is_load_bearing[d13_description_not_offered]` PASSED
- `tests/test_v66_ruled_reds.py::test_each_review_branch_is_load_bearing[d13_label_differs]` PASSED
- `tests/test_v66_ruled_reds.py::test_each_review_branch_is_load_bearing[empty_field_line]` PASSED
- `tests/test_v66_ruled_reds.py::test_each_review_branch_is_load_bearing[empty_location]` PASSED
- `tests/test_v66_ruled_reds.py::test_each_review_branch_is_load_bearing[evidence_mismatch]` PASSED
- `tests/test_v66_ruled_reds.py::test_each_review_branch_is_load_bearing[expected_outcome_mismatch]` PASSED
- `tests/test_v66_ruled_reds.py::test_each_review_branch_is_load_bearing[fix_id_not_a_str]` PASSED
- `tests/test_v66_ruled_reds.py::test_each_review_branch_is_load_bearing[fix_id_without_fixed]` PASSED
- `tests/test_v66_ruled_reds.py::test_each_review_branch_is_load_bearing[fixed_without_fix_id]` PASSED
- `tests/test_v66_ruled_reds.py::test_each_review_branch_is_load_bearing[malformed_prefix_line]` PASSED
- `tests/test_v66_ruled_reds.py::test_each_review_branch_is_load_bearing[missing_field_line]` PASSED
- `tests/test_v66_ruled_reds.py::test_each_review_branch_is_load_bearing[missing_fixdigest]` PASSED
- `tests/test_v66_ruled_reds.py::test_each_review_branch_is_load_bearing[n_is_a_bool]` PASSED
- `tests/test_v66_ruled_reds.py::test_each_review_branch_is_load_bearing[node_not_a_str]` PASSED
- `tests/test_v66_ruled_reds.py::test_each_review_branch_is_load_bearing[node_not_failed]` PASSED
- `tests/test_v66_ruled_reds.py::test_each_review_branch_is_load_bearing[numbering]` PASSED
- `tests/test_v66_ruled_reds.py::test_each_review_branch_is_load_bearing[order]` PASSED
- `tests/test_v66_ruled_reds.py::test_each_review_branch_is_load_bearing[prefix_not_16_hex]` PASSED
- `tests/test_v66_ruled_reds.py::test_each_review_branch_is_load_bearing[record_kind_pin]` PASSED
- `tests/test_v66_ruled_reds.py::test_each_review_branch_is_load_bearing[row_key_set]` PASSED
- `tests/test_v66_ruled_reds.py::test_each_review_branch_is_load_bearing[rule_key_set]` PASSED
- `tests/test_v66_ruled_reds.py::test_each_review_branch_is_load_bearing[selected_label_differs]` PASSED
- `tests/test_v66_ruled_reds.py::test_each_review_branch_is_load_bearing[source_path_pin]` PASSED
- `tests/test_v66_ruled_reds.py::test_each_review_branch_is_load_bearing[subject_differs]` PASSED
- `tests/test_v66_ruled_reds.py::test_each_review_branch_is_load_bearing[unoffered_label]` PASSED
- `tests/test_v66_ruled_reds.py::test_ruled_red_nodes_refuses_an_invalid_record` PASSED
- `tests/test_v66_ruled_reds.py::test_the_d13_subject_and_offered_labels_are_checked` PASSED

`71-06-SUMMARY.md` (2):

- `tests/test_v61_closing_packet.py::test_the_scope_section_clone_redirects_the_names_the_real_function_reads` PASSED
- `tests/test_v67_repin.py::test_the_request_and_manifest_schemas_cite_the_2_0_3_pin` PASSED

`71-07-SUMMARY.md` (5):

- `tests/test_demo1a_profile_boundaries.py::test_the_decision_reader_names_only_the_not_applicable_outcome` PASSED
- `tests/test_demo1a_profile_boundaries.py::test_the_decision_reader_outcome_pin_is_load_bearing` PASSED
- `tests/test_demo1a_profile_boundaries.py::test_the_reader_import_check_is_load_bearing` PASSED
- `tests/test_demo1a_profile_boundaries.py::test_the_routing_population_ignores_an_untracked_module` PASSED
- `tests/test_demo1a_profile_boundaries.py::test_this_file_does_not_import_the_decision_reader` PASSED

`71-08-SUMMARY.md` (6):

- `tests/test_ems_v2_output_regen.py::test_edits_table_69_reports_a_malformed_entry_as_table_error[Y01-whole-new_sha256]` PASSED
- `tests/test_ems_v2_output_regen.py::test_edits_table_69_reports_a_malformed_entry_as_table_error[Y02-edits-line]` PASSED
- `tests/test_ems_v2_output_regen.py::test_edits_table_69_reports_a_malformed_entry_as_table_error[Y02-edits-list]` PASSED
- `tests/test_ems_v2_output_regen.py::test_edits_table_69_reports_a_malformed_entry_as_table_error[Y02-edits-new]` PASSED
- `tests/test_ems_v2_output_regen.py::test_edits_table_69_reports_a_malformed_entry_as_table_error[Y10-overlay-new]` PASSED
- `tests/test_ems_v2_output_regen.py::test_the_chain_shape_check_is_load_bearing` PASSED

`71-09-SUMMARY.md` (3):

- `tests/test_run_service_entry_gates.py::test_the_entry_has_five_exception_handlers_and_no_base_or_bare_handler` PASSED
- `tests/test_v66_gate_records.py::test_the_go_no_go_record_is_present_and_verbatim` PASSED
- `tests/test_v66_gate_records.py::test_the_owner_approval_record_is_present_and_verbatim` PASSED

`71-11-SUMMARY.md` (11):

- `tests/test_v66_gate_records.py::test_the_go_needs_the_approving_owner_selection_is_load_bearing` PASSED
- `tests/test_v67_gate_records.py::test_each_rgate_rule_is_load_bearing[A1]` PASSED
- `tests/test_v67_gate_records.py::test_each_rgate_rule_is_load_bearing[A2]` PASSED
- `tests/test_v67_gate_records.py::test_each_rgate_rule_is_load_bearing[A3]` PASSED
- `tests/test_v67_gate_records.py::test_each_rgate_rule_is_load_bearing[R1]` PASSED
- `tests/test_v67_gate_records.py::test_each_rgate_rule_is_load_bearing[R2]` PASSED
- `tests/test_v67_gate_records.py::test_each_rgate_rule_is_load_bearing[R3]` PASSED
- `tests/test_v67_gate_records.py::test_each_rgate_rule_is_load_bearing[R4]` PASSED
- `tests/test_v67_gate_records.py::test_each_rgate_rule_is_load_bearing[R5]` PASSED
- `tests/test_v67_gate_records.py::test_each_rgate_rule_is_load_bearing[R6]` PASSED
- `tests/test_v67_gate_records.py::test_each_rgate_rule_is_load_bearing[V1]` PASSED

#### Phase 72 (42 nodes)

`72-02-PLAN.md (R72-E22)` (13):

- `tests/test_v67_consumption_record.py::test_a_non_v67_id_writes_no_record_and_is_still_refused_once_the_record_exists` PASSED
- `tests/test_v67_consumption_record.py::test_a_record_write_failure_leaves_no_record_and_no_temporary_file` PASSED
- `tests/test_v67_consumption_record.py::test_run_refuses_a_new_start_after_the_v67_close[archived]` PASSED
- `tests/test_v67_consumption_record.py::test_run_refuses_a_new_start_after_the_v67_close[planning]` PASSED
- `tests/test_v67_consumption_record.py::test_run_refuses_a_new_start_when_the_record_exists` PASSED
- `tests/test_v67_consumption_record.py::test_the_close_marker_and_record_checks_see_files_and_dangling_links` PASSED
- `tests/test_v67_consumption_record.py::test_the_close_marker_is_checked_before_the_record` PASSED
- `tests/test_v67_consumption_record.py::test_the_record_holds_no_absolute_path` PASSED
- `tests/test_v67_consumption_record.py::test_the_record_is_published_once_and_never_overwritten` PASSED
- `tests/test_v67_consumption_record.py::test_the_record_is_written_for_the_v67_authorization_id` PASSED
- `tests/test_v67_consumption_record.py::test_the_record_is_written_once_at_the_consumption_point_whatever_the_outcome` PASSED
- `tests/test_v67_consumption_record.py::test_the_record_refuses_only_new_starts_and_a_duplicate_is_still_answered` PASSED
- `tests/test_v67_consumption_record.py::test_the_remove_temporary_allowlist_admits_only_the_two_named_callers` PASSED

`72-02-SUMMARY.md` (4):

- `tests/test_v67_consumption_record.py::test_a_start_refused_before_the_consumption_point_writes_no_record` PASSED
- `tests/test_v67_consumption_record.py::test_the_close_marker_refusal_is_load_bearing` PASSED
- `tests/test_v67_consumption_record.py::test_the_record_refusal_is_load_bearing` PASSED
- `tests/test_v67_consumption_record.py::test_the_record_write_is_load_bearing` PASSED

`72-03-SUMMARY.md` (10):

- `tests/test_riskmvp_fetch.py::test_fetch_refuses_after_the_v67_close[archived]` PASSED
- `tests/test_riskmvp_fetch.py::test_fetch_refuses_after_the_v67_close[planning]` PASSED
- `tests/test_riskmvp_fetch.py::test_fetch_refuses_when_the_v67_consumption_record_exists` PASSED
- `tests/test_riskmvp_fetch.py::test_the_fetch_close_marker_is_checked_before_the_record` PASSED
- `tests/test_riskmvp_fetch.py::test_the_fetch_consumption_refusal_is_load_bearing` PASSED
- `tests/test_riskmvp_fetch.py::test_the_fetch_may_be_repeated_while_no_record_exists` PASSED
- `tests/test_riskmvp_fetch.py::test_the_fixture_redirects_the_v67_guard_paths` PASSED
- `tests/test_v67_consumption_record.py::test_each_v67_sweep_rule_is_load_bearing` PASSED
- `tests/test_v67_consumption_record.py::test_no_test_writes_the_real_v67_record` PASSED
- `tests/test_v67_consumption_record.py::test_the_fetch_and_the_run_service_name_the_same_record_and_markers` PASSED

`72-04-SUMMARY.md` (5):

- `tests/test_run_service_applicability_pin.py::test_a_liar_eq_control_id_manifest_is_refused` PASSED
- `tests/test_run_service_applicability_pin.py::test_the_manifest_exact_type_checks_are_load_bearing` PASSED
- `tests/test_v67_run_package.py::test_replay_refuses_overlapping_store_and_retained_set` PASSED
- `tests/test_v67_run_package.py::test_run_refuses_overlapping_store_and_retained_set` PASSED
- `tests/test_v67_run_package.py::test_the_shared_overlap_guard_is_load_bearing_for_every_entry` PASSED

`72-05-SUMMARY.md` (1):

- `tests/test_demo1a_profile_boundaries.py::test_an_untracked_outcome_assigning_module_is_surfaced` PASSED

`72-07-SUMMARY.md` (4):

- `tests/test_ems_v2_output_regen.py::test_edits_table_69_reports_a_malformed_question_or_container_as_table_error[Y02-edits]` PASSED
- `tests/test_ems_v2_output_regen.py::test_edits_table_69_reports_a_malformed_question_or_container_as_table_error[Y02-question]` PASSED
- `tests/test_ems_v2_output_regen.py::test_edits_table_69_reports_a_malformed_question_or_container_as_table_error[Y10-overlay]` PASSED
- `tests/test_ems_v2_output_regen.py::test_the_admission_row_binding_is_load_bearing` PASSED

`72-08-PLAN.md (R72-E22)` (5):

- `tests/test_v67_run_package.py::test_each_consumption_statement_is_load_bearing` PASSED
- `tests/test_v67_run_package.py::test_the_package_describes_the_v67_consumption_record` PASSED
- `tests/test_v67_run_package.py::test_the_request_proof_is_load_bearing` PASSED
- `tests/test_v67_run_package.py::test_the_v67_authorization_draft_validates_under_the_derived_schema_only` PASSED
- `tests/test_v67_run_package.py::test_the_v67_request_draft_is_proven_against_head` PASSED

## Every changed outcome and the record that covers it

Measured against 69-WREG-FINAL.txt (9535 nodes).

| Change | Count | Covering record |
|---|---|---|
| R71-E1 node PASSED -> FAILED | 1 | R71-E1 ("Record as expected red (Recommended)"), PRIOR in 72-WREG-EXPECTED.txt |
| Baseline node PASSED -> ABSENT (renamed) | 3 | 71-04-SUMMARY.md / 71-06-SUMMARY.md, listed in 71-09-SUMMARY.md § Renamed nodes (the GONE lines) |
| New node ABSENT -> PASSED | 181 | the citing Phase 70-72 SUMMARY, or the first PLAN under R72-E22 (§ Named nodes) |
| Shard-3 node FAILED (first run) -> PASSED (counted re-run) | 1 | D64-13 one re-run of a shard whose output holds TimeoutExpired; counted outcome PASSED, equal to the baseline |

- The ten v6.6 ruled reds are unchanged (FAILED in both).
- The 8 D70-01 nodes are PASSED in both.
- Every other baselined node has the same outcome as in the baseline: all 9513 BASELINED nodes are present and equal.
  Together with the 3 GONE, the 11 PRIOR and the 8 NAMED, that accounts for all 9535 baseline nodes.

## Scope

- No live run, network, token, fetch or run command was used.
- Every pytest invocation carried `-p tests.aa4_suite_netblock`. That covers the six shards, the shard-3 re-run, and
  the shard-test run after C72-S6. All 7 `# command:` lines of 72-WREG-FINAL.txt carry it.
- No source or test file was edited except shard-6's `seconds` value in `tests/suite_shards.json` (C72-S6).
