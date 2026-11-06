# Phase 50 -- the D50-15 gate record (plan 50-09)

Status: written by an agent (plan 50-09, executor) on 2026-11-06. It records one gate run and
the judgement of `50-GATE-CHECK.py.txt`. It rules on nothing. Every reading below that is not a
quote or a measured figure is labelled "agent reading, not a ruling".

## Rulings quoted (verbatim)

D50-15, `50-CONTEXT.md:223`:

> - **D50-15 (F15):** "Run-service, shard, v6, touched (Recommended)".

R50-11, `50-RULINGS-EXECUTE.md:71`:

> **Option selected (verbatim):** "After the gate (Recommended)"

## Gate

Command (run once, through `run_in_background`, no timeout wrapper, output to the session
scratchpad as `g50.txt`):

```
./.venv/Scripts/python.exe -m pytest -q -rA --durations=25 -p tests.aa4_suite_netblock tests/test_run_service_*.py tests/test_suite_shard_*.py tests/test_demo3_debt_suite_measurement.py tests/test_v6_closing_packet.py tests/test_v6_closing_gate.py tests/test_demo1a_certification_gate_record.py tests/test_demo1a_certification_replay.py tests/test_demo1a_readonly_proof.py tests/test_demo1a_reconciliation.py tests/test_governance_coverage_phase_fourteen_checkpoint.py tests/test_governance_gate_mutation_kills.py tests/test_demo0_terminal_determinism.py tests/test_demo0_summary.py
```

- `P0` = `G` (HEAD at the run) = `8c40e32f1b`. The last code commit is `eeb2c5a295` (R50-13).
- `N0` = `268`; porcelain during the run `269` (the uncommitted check); `0` venv python
  processes before the launch and after the completion notice.
- Start `2026-11-06T22:18:14Z`; end `2026-11-06T23:17:48Z`. Exit code `1` (13 failures).

Final line: `13 failed, 1970 passed in 3572.43s (0:59:32)`

- Collected: `1983` (13 + 1970), as pre-registered (`50-PREREGISTRATION-ADDENDUM.md` section D).
- Seconds: `3572.43`.

The 25 slowest durations, verbatim:

```
352.44s call     tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected
352.31s call     tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value
348.18s call     tests/test_demo0_summary.py::test_the_real_milestone_walk_agrees_with_git_rev_list
347.57s call     tests/test_demo0_summary.py::test_divergence_is_flagged_and_never_refused
180.11s call     tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected
180.04s call     tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist
129.96s setup    tests/test_run_service_retained.py::test_verify_returns_the_set_view
94.66s setup    tests/test_run_service_applicability_pin.py::test_the_pinned_records_equal_a_fresh_resolution
63.90s call     tests/test_v6_closing_packet.py::test_every_quote_block_equals_its_source
43.36s call     tests/test_v6_closing_packet.py::test_the_committed_packet_passes_every_sweep
35.61s call     tests/test_v6_closing_gate.py::test_the_k_and_r_tests_hold_over_a_ruled_head
34.68s call     tests/test_v6_closing_packet.py::test_the_debt_section_separates_ruled_asked_and_listed
34.17s call     tests/test_demo3_debt_suite_measurement.py::test_the_record_names_the_measured_commit_and_is_absent_from_it
33.30s call     tests/test_suite_shard_completeness.py::test_the_opening_commit_is_in_history_and_holds_the_watched_trees
31.42s call     tests/test_demo1a_reconciliation.py::test_a_citation_with_a_wrong_blob_is_refused
31.04s setup    tests/test_demo1a_reconciliation.py::test_the_presence_class_counts_are_the_pinned_measurement
29.20s call     tests/test_demo1a_reconciliation.py::test_building_the_record_leaves_every_untracked_twin_byte_unchanged
26.73s call     tests/test_demo1a_reconciliation.py::test_a_judged_dependency_on_unheld_authority_blocks_reuse
26.14s call     tests/test_v6_closing_packet.py::test_the_k_command_route_holds_under_a_non_ascii_temp_path
25.69s call     tests/test_demo1a_reconciliation.py::test_every_origin_main_authority_record_is_blocked_whatever_its_status_text
25.57s call     tests/test_demo1a_reconciliation.py::test_an_empty_judgements_directory_yields_every_path_unjudged
25.35s call     tests/test_demo1a_reconciliation.py::test_reuse_stays_available_for_code_with_neither_import
22.94s call     tests/test_v6_closing_packet.py::test_the_forks_ruled_are_listed_for_each_phase
19.21s call     tests/test_v6_closing_packet.py::test_the_k_route_is_load_bearing
17.85s setup    tests/test_demo1a_readonly_proof.py::test_the_merge_base_with_origin_main_is_still_the_pinned_commit
```

The 13 `FAILED` lines of the `short test summary info` section, verbatim (this `-q -rA` output
carries no reason suffix on them; the reasons are in the FAILURES section):

```
FAILED tests/test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest
FAILED tests/test_demo1a_certification_replay.py::test_each_golden_replays_through_the_entry_point_and_reproduces
FAILED tests/test_demo1a_certification_replay.py::test_main_exits_non_zero_under_a_shadowed_hayes_verify
FAILED tests/test_demo1a_readonly_proof.py::test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch
FAILED tests/test_demo1a_readonly_proof.py::test_the_layers_hold_together_and_cover_what_they_claim
FAILED tests/test_demo1a_readonly_proof.py::test_no_reflog_identity_enters_the_record
FAILED tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build
FAILED tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries
FAILED tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module
FAILED tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist
FAILED tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected
FAILED tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value
FAILED tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected
```

No `ERROR` line appears in the file. The four nodes the plan names are each `PASSED` once:
`tests/test_run_service_pins.py::test_every_pinned_file_has_its_opening_blob_at_head`,
`tests/test_run_service_crash_matrix.py::test_the_enumeration_label_set_fails_closed_off_win32_3_12`,
`tests/test_suite_shard_six_tools.py::test_the_v61_expected_ids_are_the_thirteen_kept_in_order`
and `tests/test_suite_shard_six_tools.py::test_no_estimate_summary_line_carries_a_clock_suffix`.

`./.venv/Scripts/python.exe $PH/50-GATE-CHECK.py.txt --gate "$SP/g50.txt"; echo EXIT=$?`,
verbatim:

```
FAILED NODE tests/test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest
FAILED NODE tests/test_demo1a_certification_replay.py::test_each_golden_replays_through_the_entry_point_and_reproduces
FAILED NODE tests/test_demo1a_certification_replay.py::test_main_exits_non_zero_under_a_shadowed_hayes_verify
FAILED NODE tests/test_demo1a_readonly_proof.py::test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch
FAILED NODE tests/test_demo1a_readonly_proof.py::test_the_layers_hold_together_and_cover_what_they_claim
FAILED NODE tests/test_demo1a_readonly_proof.py::test_no_reflog_identity_enters_the_record
FAILED NODE tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build
FAILED NODE tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries
FAILED NODE tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module
FAILED NODE tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist
FAILED NODE tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected
FAILED NODE tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value
FAILED NODE tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected
COLLECTED 1983
GATE PASS
PROBLEMS 0
EXIT=0
```

## Timing

The S13 pair (#10, #11) failed by `subprocess.TimeoutExpired`, as pre-registered. The reason
lines of the FAILURES section, verbatim. For
`test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist` (block at line
291 of the run file):

```
E               subprocess.TimeoutExpired: Command '['C:\\temp\\standars\\hayes-verify\\.venv\\Scripts\\python.exe', '-m', 'hayes_verify.demo0_summary', '--output', 'C:\\temp\\standars\\hayes-verify\\.pytest-temp\\test_two_seeded_subprocess_bui0\\repo_0\\generated\\demo\\demo_0_summary.json']' timed out after 180 seconds
```

For `test_a_non_volatile_or_sibling_difference_between_builds_is_detected` (block at line 347):

```
E               subprocess.TimeoutExpired: Command '['C:\\temp\\standars\\hayes-verify\\.venv\\Scripts\\python.exe', '-m', 'hayes_verify.demo0_summary', '--output', 'C:\\temp\\standars\\hayes-verify\\.pytest-temp\\test_a_non_volatile_or_sibling0\\repo_0\\generated\\demo\\demo_0_summary.json']' timed out after 180 seconds
```

Set against the timed `demo0_summary` build of 333.37 s (`50-XF-DIAGNOSIS.md:65-67`) and the
180 s bound: the two calls took 180.04 s and 180.11 s, the bound plus overhead. In the same run the
four `tests/test_demo0_summary.py` builds above took 347.57 s to 352.44 s, the order of the 333.37
s timed build. Agent reading, not a ruling: this is consistent with the timed-build figure and
does not by itself establish a cause.

The wall time, 3572.43 s (0:59:32), is just under the 1 to 2.5 hour range quoted in the
addendum's section D. The range was a quote for scheduling, not a pass criterion; it is disclosed
here as a figure that differed.

## What the gate covers

57 files, by group, with each group's `PASSED` and `FAILED` counts from `50-09-RUN-NODES.txt`
(1983 lines: 1970 `PASSED`, 13 `FAILED`). Each group's total equals the collected figure of the
addendum's section D.

| Group | Files | PASSED | FAILED |
|---|---|---|---|
| `tests/test_run_service_*.py` | 39 | 1416 | 0 |
| `tests/test_suite_shard_*.py` | 7 | 89 | 0 |
| `tests/test_demo3_debt_suite_measurement.py` | 1 | 42 | 0 |
| `tests/test_v6_closing_packet.py` | 1 | 50 | 0 |
| `tests/test_v6_closing_gate.py` | 1 | 63 | 0 |
| `tests/test_demo1a_certification_gate_record.py` | 1 | 63 | 1 |
| `tests/test_demo1a_certification_replay.py` | 1 | 9 | 2 |
| `tests/test_demo1a_readonly_proof.py` | 1 | 30 | 3 |
| `tests/test_demo1a_reconciliation.py` | 1 | 133 | 1 |
| `tests/test_governance_coverage_phase_fourteen_checkpoint.py` | 1 | 18 | 1 |
| `tests/test_governance_gate_mutation_kills.py` | 1 | 3 | 1 |
| `tests/test_demo0_terminal_determinism.py` | 1 | 12 | 2 |
| `tests/test_demo0_summary.py` | 1 | 42 | 2 |
| **Total** | **57** | **1970** | **13** |

`tests/test_run_service_retained_gaps.py`, the R50-13 measured home, is one of the 39
run-service files and passed whole. `tests/test_demo1b_consumption_record.py` is not a gate file.
