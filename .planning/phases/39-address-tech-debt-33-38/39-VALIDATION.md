---
phase: 39
slug: address-tech-debt-33-38
status: partial
nyquist_compliant: false
wave_0_complete: true
created: 2026-10-12
audited: 2026-10-13
---

# Phase 39 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution. Drafted by the orchestrator
> from `39-RESEARCH.md` § Validation Architecture before planning. The draft's test node names were
> the researcher's proposals; this audit (2026-10-13) replaced them with the names as they exist in
> the tests at HEAD 6f705c07e7. The draft's statements that still hold are kept; superseded ones are
> marked as superseded.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest (8.4.2 inferred from cached pyc names in the draft, not measured), plain functions, `monkeypatch` / `tmp_path`; no `conftest.py`, no `tests/__init__.py` (both confirmed absent 2026-10-13) |
| **Config file** | `pyproject.toml` (byte-unchanged in this phase) |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/<the task's new test file>` |
| **Full suite command** | the three serial shards of `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md`, background only |
| **Estimated runtime** | quick: measured 2026-10-13, see Latency measured below (one file of nine is over 60 s). Full: the Phase 39 close run measured 5959.28 / 5070.82 / 5269.63 s per shard (`39-SUITE-RUN.md`). *Superseded:* the draft's "unmeasured until written" and its Phase 38 figures 5186 / 4663 / 4711 s |

---

## Sampling Rate

- **After every task commit:** the task's own new test file with the quick command. Background any run
  expected over one minute; one pytest process at a time; never `--basetemp`; pass/fail read from
  pytest's own summary line, never from a piped exit code.
- **After every plan wave:** the affected existing pins, one file at a time, in the background:
  `tests/test_suite_shard_partition.py`, `tests/test_demo3_seam_isolation.py`,
  `tests/test_demo3_run_request_ruling_record.py`, `tests/test_demo3_run_request_ruling_builder.py`,
  `tests/test_demo3_run_request_hygiene.py`,
  `tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record`,
  `tests/test_lint_line_length_regression.py::test_no_tracked_python_file_carries_an_over_length_line`.
- **Phase gate:** the three-shard close run, run by the orchestrator (D39-13), compared to the
  known-failure ids only (D39-16). No unsharded run. Performed at `d0667e2278`: 11 failed, 7129
  passed, 1 skipped of 7141; the eleven are exactly the known ids (`39-SUITE-RUN.md`).
- **Max feedback latency:** 60 s for a task's own file. The wave pins and the close run are slower
  and are stated as such, not ticked as quick. *Measured 2026-10-13: not met for one file; see below.*

### Latency measured 2026-10-13

Each of the nine `tests/test_demo3_debt_*.py` files alone, one process at a time, at HEAD
6f705c07e7, command `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock <file>`.
"Wall" is the launcher's clock (interpreter start-up and collection included); "pytest" is pytest's
own summary figure. Pass/fail is read from the summary line in each output file.

| File | Wall s | Summary line | Over 60 s? |
|------|--------|--------------|------------|
| `tests/test_demo3_debt_seam_and_schema.py` | 2.1 | `10 passed in 1.16s` | no |
| `tests/test_demo3_debt_closure_allowlist.py` | 6.9 | `28 passed in 6.30s` | no |
| `tests/test_demo3_debt_reader_callers.py` | 1.8 | `15 passed in 1.32s` | no |
| `tests/test_demo3_debt_security_rows.py` | 4.3 | `18 passed in 3.86s` | no |
| `tests/test_demo3_debt_checkout_independence.py` | 40.8 | `18 passed in 39.92s` | no |
| `tests/test_demo3_debt_pins.py` | 21.2 (first audit); 42.9 after the gap fill | `15 passed in 20.83s`; now `18 passed in 42.44s` | no |
| `tests/test_demo3_debt_records.py` | 52.9 (first audit); 57.6 after the gap fill | `39 passed in 51.79s`; now `40 passed in 56.46s` | no, but 2.4 s from the limit |
| `tests/test_demo3_debt_checkpoint.py` | 62.5 | `105 passed in 61.92s (0:01:01)` | **yes** |
| `tests/test_demo3_debt_suite_measurement.py` | 44.1 | `42 passed in 43.26s` | no |

Total 290 passed, 0 failed, 0 skipped, about 236 s wall for the nine. One file exceeds the 60 s
target (the checkpoint file, by under 3 s on a single reading); the records file is within 8 s of it.
The 60 s box of the Sign-Off therefore stays unticked. The figures are single readings on one
machine and one day, not a distribution.

---

## Per-Task Verification Map

Task ids are `plan-task`. Twelve plans, 24 tasks; the map covers every task (a row may name two).
Every one of the 24 tasks carries an `<automated>` element in its plan, including the blocking
checkpoint task `39-10-02`. `39-10-02` is the blocking human checkpoint.

Status is as of 2026-10-13: **green** = a test exists, targets the stated behavior and passed in the
2026-10-13 runs above (or, where marked "orchestrator gate", in the orchestrator's `364 passed in
624.06s` at the current test bytes, which this audit did not repeat); **partial** = the row rests on
a one-time command or observation, or a stated sub-clause has no standing test.

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---------|------|------|-------------|------------|-----------------|-----------|-------------------|-------------|--------|
| 39-01-01, 39-01-02 | 01 | 1 | TD-05 | T-39-01..03 | the audit and `35-UAT.md` are committed byte-unchanged, one file per commit | command (+ one standing test for the UAT) | the plans' verify: blob-id comparison of HEAD's blob with the working file, then `git show --name-status --format= HEAD`. The comparison half is runnable at HEAD (audit blob `a43fe76146` equals the working file; UAT blob `b676614dc3` equals the working file, both read 2026-10-13); the `git show HEAD` half held only at each commit. Standing: `tests/test_demo3_debt_pins.py::test_the_uat_record_is_tracked_and_unchanged` | yes (UAT and, since the gap fill, the audit file: `::test_the_milestone_audit_is_tracked_and_unchanged`, and `::test_the_single_file_commits_changed_one_path_each` for "one file per commit") | green after the gap fill (commit 973b1f04a6; first audit: partial, G-1 and G-2) |
| 39-02-01 | 02 | 2 | TD-02 (D39-01) | T-39-05 | no `src` module reaches or spells any tests-side `demo3_*` module; a planted import of each stem is reported | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo3_debt_seam_and_schema.py`; nodes `test_every_tests_side_demo3_module_is_in_the_banned_set`, `test_no_src_closure_reaches_any_tests_side_demo3_module`, `test_no_src_file_spells_any_tests_side_demo3_module_name`, controls `test_a_module_missing_from_the_banned_set_is_reported`, `test_the_hand_kept_list_alone_misses_a_planted_later_module` | yes | green (10 passed) |
| 39-02-02 | 02 | 2 | TD-02 (D39-02) | 39-02 block | the Phase 37 entry's acquisition output is valid under `ACQUISITION_OUTPUT.schema.json`; an undeclared key is refused | unit | same file; nodes `test_the_entry_acquisition_output_is_valid_under_its_schema`, `test_an_undeclared_key_in_the_entry_acquisition_output_is_refused`, `test_the_schema_under_test_is_the_committed_closed_one` | yes | green |
| 39-03-01, 39-03-02 | 03 | 3 | TD-02 (D39-06) | T-39-10..16 | the Phase 38 builders' full import closure equals an explicit allowlist; planted extra imports are refused | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo3_debt_closure_allowlist.py`; nodes `test_the_phase_38_builders_import_closure_is_allowlisted`, `test_the_closure_walk_is_not_vacuous`, `test_a_planted_import_outside_the_allowlist_is_refused`, `test_the_allowlist_comparison_is_load_bearing`, `test_the_package_init_resolution_is_load_bearing` | yes | green (28 passed) |
| 39-04-01 | 04 | 4 | TD-02 (D39-07) | T-39-20, T-39-21, T-39-80 | every reader caller in `BINDINGS` compares its digest with a named pin; `RECORDS_ONLY` callers are stated, not called bound; a planted replace ref is refused | unit (scratch git in `tmp_path`) | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo3_debt_reader_callers.py`; nodes `test_every_reader_caller_binds_its_blob_digest`, `test_a_caller_without_a_binding_is_reported`, `test_a_planted_replace_ref_substitutes_bytes_and_the_digest_binding_refuses_them`, `test_no_caller_can_set_a_no_replace_environment` | yes | green (15 passed). Limit stated in `39-VERIFICATION.md`: four of ten real callers are `RECORDS_ONLY` and bind nothing |
| 39-04-02 | 04 | 4 | TD-02 (D39-08) | 39-04 block | the loopback legs address only loopback hosts; the four sweep modules equal their Phase 37 baseline | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo3_debt_security_rows.py`; nodes `test_the_loopback_legs_address_only_loopback_hosts`, `test_a_planted_remote_host_is_refused`, `test_the_four_existing_sweep_modules_are_unchanged_since_phase_37`, `test_a_changed_sweep_module_is_reported` | yes | green (18 passed) |
| 39-05-01, 39-05-02 | 05 | 5 | TD-02 (D39-05) | T-39-30 and 39-05 block | the on-disk comparisons accept a CRLF checkout and refuse a one-byte change; RED observed as `2 failed` on assertions; the ruling record is byte-unchanged | unit + one-time observation | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo3_debt_checkout_independence.py`; nodes `test_the_on_disk_checkpoint_comparison_is_checkout_independent`, `test_a_changed_on_disk_checkpoint_is_refused_under_both_line_endings`, `test_the_skeleton_header_digests_are_checkout_independent`, `test_the_on_disk_comparison_is_load_bearing`, `test_the_ruling_record_bytes_are_unmoved`. The RED (`2 failed, 7 passed`) is a one-time observation in `39-RED-OBSERVATIONS.md`; it cannot be re-run, because the builders are now fixed | yes | green (18 passed). Behavior covered by standing tests; the RED claim itself rests on the record (T-39-30) |
| 39-06-01, 39-06-02 | 06 | 6 | TD-02 (D39-04), TD-05 | 39-06 block | the cited Scope amendment section is pinned (append passes, edit fails); Phase 33-38 records, the UAT blob and the manifest's recorded figures equal BASE | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo3_debt_pins.py`; nodes `test_the_cited_scope_amendment_section_is_pinned`, `test_the_section_pin_survives_an_appended_section`, `test_the_section_pin_refuses_an_edit`, `test_the_shipped_records_of_phases_33_to_38_are_unchanged`, `test_the_uat_record_is_tracked_and_unchanged`, `test_the_manifest_recorded_figures_equal_the_base_blob` | yes | green (15 passed) |
| -- | -- | -- | TD-02 (D39-03) | -- | each history condition of `binding_problems` can fire | unit (existing) | `tests/test_demo3_run_request_ruling_record.py::test_each_history_limb_of_the_binding_check_is_load_bearing`; `tests/test_demo3_run_request_ruling_builder.py::test_the_changed_path_comparison_is_load_bearing` | yes | green by the orchestrator gate (the ruling-record file is in the 364); not run in this audit. No new test by design (D39-03) |
| 39-07-01, 39-07-02 | 07 | 7 | TD-01, TD-05 | T-39-38..40 | 43 parents in audit order with matching digests; every `ruled` row's quote occurs in the blob at its commit | command (+ standing tests) | the plan's acceptance command (printed `43 True 14 12 []` when written) is not re-run: it was bound to the record as first written, and rows have since been updated by the checkpoint and the close run, so it is likely stale. Standing equivalents: `tests/test_demo3_debt_records.py::test_every_audit_item_is_dispositioned_exactly_once`, `::test_cited_rulings_match_their_source_bytes`, `::test_a_planted_altered_quote_or_non_ancestor_is_refused`, `::test_a_short_quote_is_refused_for_every_cite` | yes | green via the standing tests |
| 39-08-01, 39-08-02 | 08 | 8 | TD-01, TD-05 | T-39-46, T-39-47 | every audit item dispositioned exactly once; closed rows name existing nodes; cited rulings match source bytes; the hand-off names the "authorizes nothing" test | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo3_debt_records.py`; nodes `test_every_audit_item_is_dispositioned_exactly_once`, `test_closed_rows_name_existing_test_nodes`, `test_the_handoff_names_the_authorizes_nothing_test`, `test_cited_rulings_match_their_source_bytes`, `test_the_closed_rows_and_their_test_nodes_are_pinned`, controls `test_a_planted_row_defect_is_reported`, `test_a_malformed_row_raises_rather_than_being_dropped` | yes | green (39 passed) |
| 39-09-01, 39-09-02 | 09 | 9 | TD-04, TD-01 | T-39-54, T-39-59 | the checkpoint record states its own status; questions pinned by digest; each question's ids equal its group's rows; the gate plan is non-autonomous and blocking | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo3_debt_checkpoint.py`; nodes `test_the_checkpoint_record_states_its_own_status`, `test_the_checkpoint_questions_are_pinned`, `test_each_checkpoint_question_names_exactly_its_groups_ids`, `test_the_gate_plan_is_not_autonomous_and_blocks_on_a_human`, `test_a_checkpoint_bound_row_reads_ruled_only_after_an_accept`, `test_the_ruled_row_rule_is_load_bearing` | yes | green (105 passed; the file grew from 39-09's count through five review rounds) |
| 39-10-01 | 10 | 10 | TD-04 | 39-10 block | pre-gate: record unruled, questions pinned, no tracking write since K39 | one-time command (+ standing tests for the form) | the plan's `-c` check described the record before the ruling and cannot hold now that the record is performed. Standing: `test_the_unruled_form_is_the_skeleton_whatever_was_answered`, `test_the_skeleton_is_pinned_before_and_after_any_answer`, `test_the_text_before_the_first_block_is_pinned`, `test_the_checkpoint_questions_are_pinned`. The "no tracking write since K39" part (`39-RED-OBSERVATIONS.md`: `git rev-list --count K39..T` read 0) is a one-time observation with no standing test | yes (form); none (tracking-write sub-clause) | **partial** (see Gap G-4) |
| 39-10-02 | 10 | 10 | TD-04 | T-39-59..61 | the developer answers; verbatim answers committed alone | human + unit | manual (see below), then `tests/test_demo3_debt_checkpoint.py` and `tests/test_demo3_debt_records.py` (both green above) | yes | manual-only; performed 2026-10-12, record committed alone at `ac4940634d5f80a7b71095f336d69a8ca6329503`. Structure tests green: `test_the_record_on_disk_must_equal_its_blob_at_the_cited_commit`, `test_every_accepted_row_reads_ruled_and_every_ruled_row_was_accepted`, `test_a_row_is_ruled_only_by_an_accept_in_its_routed_group` |
| 39-11-01, 39-11-02 | 11 | 11 | TD-01, TD-04 | T-39-69, T-39-70 | only checkpoint-routed rows change, each from the record's blob at the ruling commit; every Phase 39 file and the wave pins pass before the close run | unit | the checkpoint and records files above (green); `test_the_latest_tally_line_must_equal_the_counted_states`, `test_a_disposition_that_disagrees_with_the_checkpoint_is_reported`, `test_the_evidence_of_a_checkpoint_row_ends_with_its_generated_sentence`. Task 2 is a run of the nine files and the pins, which is what the 2026-10-13 runs and the orchestrator gate repeat | yes | green |
| 39-12-01, 39-12-02 | 12 | 12 | TD-03, TD-01 | T-39-72..77 | each measured shard under 7200 s (over 3600 s reported, not failed); failed ids equal the known set; the manifest's untracked set is pinned | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo3_debt_suite_measurement.py`; nodes `test_the_measurement_record_holds_the_close_run_figures`, `test_every_measured_shard_is_inside_the_two_hour_limit`, `test_shards_over_the_resharding_threshold_are_reported_not_failed`, `test_the_run_failures_are_only_the_known_ids`, `test_the_manifest_untracked_files_are_pinned`, `test_each_shards_counts_equal_its_summary_line_and_its_files_the_manifests` | yes | green (42 passed). Limit: the tests judge the committed record; the raw shard outputs are not in the repository, so no test can re-derive the figures from the run itself |

*Status: pending / green / red / flaky / partial*

Classification of the 16 rows at the first audit: 13 green (including 39-10-02's structure tests), 2
partial (39-01 and 39-10-01), 0 red, 0 missing; 39-10-02 is also manual-only and performed. Of the 13,
one (the D39-03 row) is green on the orchestrator's gate, not on a run in this audit.
After the gap fill (second audit, below): 14 green, 1 partial (39-10-01, G-4, no test recommended),
0 red, 0 missing; row 39-01 moved to green.

---

## Requirement Coverage (TD-01..TD-05, clause by clause)

Tests named here were grepped in the test files at HEAD and passed in the runs above.

| Req | Clause | Automated verification | Gap? |
|-----|--------|------------------------|------|
| TD-01 | every audit item exactly once, as closed, ruled or NOT YET RULED | `test_demo3_debt_records.py::test_every_audit_item_is_dispositioned_exactly_once`, `::test_a_later_audit_item_absent_from_the_record_is_reported`, `::test_an_audit_item_with_an_empty_leaves_cell_is_reported`, `::test_a_row_shaped_line_the_parser_skips_is_reported` | no |
| TD-01 | closed rows name their enforcing check | `::test_closed_rows_name_existing_test_nodes`, `::test_the_closed_rows_and_their_test_nodes_are_pinned`, `::test_a_test_file_named_under_another_case_is_reported` | no |
| TD-01 | ruled rows cite the ruling's file and commit | `::test_cited_rulings_match_their_source_bytes`, `::test_a_row_ruled_on_a_citation_that_does_not_list_it_is_reported`, `::test_a_citation_ruled_row_keeps_its_own_cites_and_the_cite_table_its_cells`; checkpoint-routed rows: `test_demo3_debt_checkpoint.py::test_every_accepted_row_reads_ruled_and_every_ruled_row_was_accepted` | no |
| TD-01 | a named test proves coverage and that every cited ruling matches its source bytes | the two tests above; planted controls `test_a_planted_altered_quote_or_non_ancestor_is_refused`, `test_a_short_quote_is_refused_for_every_cite` | no |
| TD-02 | G4 (TD36-01) closed by a named test with a negative control | `test_demo3_debt_seam_and_schema.py::test_no_src_closure_reaches_any_tests_side_demo3_module`, controls `test_a_module_missing_from_the_banned_set_is_reported`, `test_the_hand_kept_list_alone_misses_a_planted_later_module` | no |
| TD-02 | G5 (TD37-02) | `test_demo3_debt_reader_callers.py::test_every_reader_caller_binds_its_blob_digest`, `test_a_planted_replace_ref_substitutes_bytes_and_the_digest_binding_refuses_them`, `test_a_caller_without_a_binding_is_reported` | no test gap. Strength limit, stated by the verifier and not a Nyquist gap: four of ten real callers are `RECORDS_ONLY`, and the reader still applies replace refs. Whether this counts as "closed" is the developer's call (`39-VERIFICATION.md`) |
| TD-02 | I4 (TD35-04) | `test_demo3_debt_seam_and_schema.py::test_the_entry_acquisition_output_is_valid_under_its_schema`, `::test_an_undeclared_key_in_the_entry_acquisition_output_is_refused` | no |
| TD-02 | CR38R3-W1 (TD38-01a) | `test_demo3_debt_checkout_independence.py::test_the_on_disk_checkpoint_comparison_is_checkout_independent`, `::test_the_skeleton_header_digests_are_checkout_independent`, `::test_the_on_disk_comparison_is_load_bearing` | no test gap. Limit: TD38-01b (other assertions still checkout-dependent) is accepted at G5, not fixed |
| TD-02 | CR38R3-W2 (TD38-05a) | `test_demo3_run_request_ruling_record.py::test_each_history_limb_of_the_binding_check_is_load_bearing`, `test_demo3_run_request_ruling_builder.py::test_the_changed_path_comparison_is_load_bearing` (pre-existing tests; none added in Phase 39) | no test gap; the closure rests on tests older than the audit's base. Four error-path limbs have no control (TD38-05b, accepted) |
| TD-02 | CR38-W3 (TD38-02) | `test_demo3_debt_closure_allowlist.py::test_the_phase_38_builders_import_closure_is_allowlisted`, `::test_a_planted_import_outside_the_allowlist_is_refused`, `::test_the_allowlist_comparison_is_load_bearing` | no |
| TD-02 | the CLAUDE.md citation (TD38-03) | `test_demo3_debt_pins.py::test_the_cited_scope_amendment_section_is_pinned`, `::test_the_section_pin_survives_an_appended_section`, `::test_the_section_pin_refuses_an_edit` | no |
| TD-02 | the two 37-SECURITY rows (TD37-09 and its pair) | `test_demo3_debt_security_rows.py::test_the_loopback_legs_address_only_loopback_hosts`, `::test_a_planted_remote_host_is_refused`, `::test_the_four_existing_sweep_modules_are_unchanged_since_phase_37`, `::test_a_changed_sweep_module_is_reported` | no |
| TD-02 | no change to the bytes of a certified, pinned or bound file | standing, narrow: `test_demo3_debt_checkout_independence.py::test_the_ruling_record_bytes_are_unmoved`, `test_demo3_debt_pins.py::test_the_manifest_recorded_figures_equal_the_base_blob`, `::test_the_shipped_records_of_phases_33_to_38_are_unchanged`, `test_demo3_debt_security_rows.py::test_the_four_existing_sweep_modules_are_unchanged_since_phase_37` | first audit: partial (G-3). Gap fill: `test_demo3_debt_pins.py::test_the_reader_the_bound_record_and_the_goldens_are_unchanged_since_base` now pins `src/hayes_verify/demo1a_git_reader.py`, `docs/demo3/RUN_REQUEST_RULING_RECORD.json`, the two Phase 37 goldens `docs/demo3/FIXTURE_RUN_PACKAGE.json` and `docs/demo3/FIXTURE_RUN_TEST_ONLY_ARTIFACT.json`, and the four files under `tests/fixtures/demo1a/golden/` (8 paths) to their blobs at base 87b5711700. **Still uncovered:** every other certified, pinned or bound file the requirement's wording could reach (schemas, the approved profile, the pre-registrations, the earlier ruling records, `.gitignore`, `pyproject.toml`): the ROADMAP criterion 1 names only the four items above, so only those are pinned. The two tests-side builders were edited by design |
| TD-03 | the record holds per-shard collected counts and seconds, bound to its commit | `test_demo3_debt_suite_measurement.py::test_the_measurement_record_holds_the_close_run_figures`, `::test_each_shards_counts_equal_its_summary_line_and_its_files_the_manifests`, `::test_the_measured_run_commit_is_in_history`, `::test_the_record_names_the_measured_commit_and_is_absent_from_it` | no (judges the committed record; raw outputs not in the repository) |
| TD-03 | a named test asserts each shard inside the 2-hour limit | `::test_every_measured_shard_is_inside_the_two_hour_limit`, `::test_the_two_hour_limit_is_exclusive_and_the_shard_limbs_fire_alone`, `::test_a_planted_over_limit_shard_is_refused` | no |
| TD-03 | pins the manifest's untracked files | `::test_the_manifest_untracked_files_are_pinned`, `::test_a_planted_tracked_or_extra_file_moves_the_untracked_set` | no |
| TD-04 | a blocking human checkpoint, never auto-approved | `test_demo3_debt_checkpoint.py::test_the_gate_plan_is_not_autonomous_and_blocks_on_a_human` | no (the performing of it is manual-only) |
| TD-04 | never answered by agent text; answers recorded verbatim | `::test_the_record_on_disk_must_equal_its_blob_at_the_cited_commit`, `::test_typed_text_cannot_close_its_fence_and_forge_an_accept`, `::test_every_typed_answer_the_dialog_can_return_is_recordable`, `::test_a_reworded_question_at_the_cited_commit_does_not_rule_a_row` | no for the structure; whether a given answer was genuine is not testable and is not judged here |
| TD-04 | one question per group with every id named | `::test_each_checkpoint_question_names_exactly_its_groups_ids`, `::test_the_checkpoint_questions_are_pinned` | no |
| TD-04 | committed alone | `::test_the_record_names_the_measured_commit_and_is_absent_from_it` is a different record; "alone" for the checkpoint commit `ac4940634d` was checked only by hand at the first audit (`39-VERIFICATION.md`: one parent, changes only the checkpoint file). Gap fill: `test_demo3_debt_pins.py::test_the_single_file_commits_changed_one_path_each` asserts, for `ac4940634d`, one parent, exactly the checkpoint record changed, and an ancestor of HEAD | no (G-2 resolved) |
| TD-05 | the audit file enters history unchanged | none that compares the audit file to its committed blob. `test_demo3_debt_records.py` reads the blob at `AUDIT_COMMIT` and checks the 43 digests against that blob, so a later edit of the working file or of HEAD's copy would not fail it (first audit: none). Gap fill: `test_demo3_debt_pins.py::test_the_milestone_audit_is_tracked_and_unchanged` pins blob `a43fe761465f7a35cca3fbf6696511f9d1a14e9a` at HEAD and compares the working file with it, a CRLF checkout excepted, with planted untracked, changed-blob and changed-byte controls; `::test_the_single_file_commits_changed_one_path_each` covers `a5fa4d30c6` | no (G-1 resolved) |
| TD-05 | `35-UAT.md` enters history unchanged | `test_demo3_debt_pins.py::test_the_uat_record_is_tracked_and_unchanged`; committed alone: `::test_the_single_file_commits_changed_one_path_each` for `4d51311281` | no (G-2 resolved) |
| TD-05 | the shipped records of Phases 33 to 38 are superseded and never edited | `test_demo3_debt_pins.py::test_the_shipped_records_of_phases_33_to_38_are_unchanged`, `::test_a_changed_shipped_record_is_reported` | no |
| TD-05 | the CR38R3-W3 hand-off is written | `test_demo3_debt_records.py::test_the_handoff_names_the_authorizes_nothing_test` | no |
| TD-05 | the milestone audit is re-run after the close run | none. `.planning/v5.0-MILESTONE-AUDIT-R2.md` exists (commit `db7a20de49`), and the verifier ran the comparison by hand (29 messages). `test_a_later_audit_item_absent_from_the_record_is_reported` tests only the comparison helper on in-memory text; no test asserts that R2 exists, post-dates `run_commit`, or was compared (first audit). Gap fill: `test_demo3_debt_records.py::test_the_reaudit_file_exists_and_was_committed_after_the_close_run` asserts R2 is tracked at HEAD, added by the pinned commit `db7a20de49826d1ac30b6adca95612eaea5295b0` (one parent), an ancestor of HEAD, a descendant of `d0667e2278268d5721d66490372c3da5a63e0a42`, and parses with `audit_items` to a non-empty list; it does not assert `reaudit_problems` is empty (it returns 29 messages, the true result) | no (G-5 resolved) |

First audit: clauses with no or only partial automated verification were TD-02 "no change to bound
bytes" (G-3, partial), TD-04 "committed alone" (G-2, partial), TD-05 "audit file unchanged" (G-1,
none) and TD-05 "re-run after the close run" (G-5, none). After the gap fill, the only clause still
short of full automated verification is TD-02 "no change to the bytes of a certified, pinned or
bound file", beyond the eight paths pinned for ROADMAP criterion 1 (see its row).

---

## Wave 0 Requirements

- [x] The new Phase 39 test files, each with a negative control or an in-memory
      `test_<rule>_is_load_bearing` leg (on-disk disarm edits are not used). Nine files exist
      (`tests/test_demo3_debt_{seam_and_schema,closure_allowlist,reader_callers,security_rows,checkout_independence,pins,records,checkpoint,suite_measurement}.py`), 290 tests, all green 2026-10-13.
- [x] The disposition record (`39-DISPOSITION.md`) and its coverage test
      (`test_every_audit_item_is_dispositioned_exactly_once`).
- [x] A `files` row in `tests/suite_shards.json` for each new test file: all nine appear (lines 228-236,
      shard 3). *Superseded:* the draft said "shard 1 or 3 (research: shard 2 has 39 functions of
      headroom)". The nine are all in shard 3; the recorded figures are untouched
      (`test_the_manifest_recorded_figures_equal_the_base_blob`), and `tests/test_suite_shard_partition.py`
      ran in the orchestrator gate (not in this audit).
- No framework install. No `conftest.py` is added or edited (confirmed absent).

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| Acceptance of each carried item | TD-04 | A judgement no test can settle (CLAUDE.md § Human checkpoints). Never satisfied by agent text, never auto-approved | State: **performed** by the developer on 2026-10-12; the record was committed alone at `ac4940634d5f80a7b71095f336d69a8ca6329503`. This audit read only that it was performed and where its record is; it restates no answer and does not re-rule or question it. The structure of the record is covered by the tests named in row 39-10-02 |
| The Phase 35 UAT | TD-05 | Not performed in this phase (D39-23) | State: **not performed**. `35-UAT.md` is committed unchanged (blob `b676614dc3`, pinned by `test_the_uat_record_is_tracked_and_unchanged`), 6 of 6 items pending, and the disposition record states it was not performed. No instructions apply in this phase |

---

## Validation Sign-Off

- [x] All tasks have `<automated>` verify or Wave 0 dependencies (all 24 tasks carry an `<automated>` element; read from the plans 2026-10-13)
- [x] Sampling continuity: no 3 consecutive tasks without automated verify (0 tasks lack one; the longest run without is 0)
- [x] Wave 0 covers all MISSING references (no row is MISSING)
- [x] No watch-mode flags
- [ ] Feedback latency < 60 s for each task's own file (NOT met: `test_demo3_debt_checkpoint.py` measured 62.5 s wall, 61.92 s by pytest; after the gap fill records 57.6 s and pins 42.9 s, the other six are under 45 s)
- [ ] `nyquist_compliant: true` set in frontmatter (NOT set: TD-02 "no change to the bytes of a certified, pinned or bound file" is pinned only for the eight paths of ROADMAP criterion 1, and row 39-10-01 stays partial under G-4; the other clauses now have green automated verification)

**Approval:** not approved. Audited 2026-10-13 by gsd-nyquist-auditor (agent); the gap-fill tests were
written at the developer's selection of "Fix all gaps" (relayed by the orchestrator) for G-1, G-2, G-3
and G-5. No other developer ruling was asked for or given at this step.

---

## Validation Audit 2026-10-13

| Metric | Count |
|--------|-------|
| Gaps found | 5 |
| Resolved | 0 |
| Escalated | 0 |

Gaps found 5, resolved 0, escalated 0. None is an implementation bug, so nothing is a BLOCKER. The
pass was audit-and-record only by instruction: each gap below is held for the developer, because the
phase's suite measurement is bound to a commit and tests added after it are a decision, not a default.

State A audit of the 2026-10-12 draft (16 map rows, 24 tasks). Rows: 13 green, 2 partial (39-01,
39-10-01), 0 red, 0 missing; 39-10-02 also manual-only and performed.

| Gap | Requirement and clause | State | Suggested test (not written) |
|-----|------------------------|-------|------------------------------|
| G-1 | TD-05: the audit file enters history unchanged | no standing test; the comparison half of the 39-01 command holds at HEAD today | add `test_the_milestone_audit_is_tracked_and_unchanged` to `tests/test_demo3_debt_pins.py`, pinning blob `a43fe761465f7a35cca3fbf6696511f9d1a14e9a` as `UAT_BLOB` is pinned, with a planted changed-blob control. Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo3_debt_pins.py` |
| G-2 | TD-04 and TD-05: "committed alone" for the checkpoint commit (`ac4940634d`), the audit commit (`a5fa4d30c6`) and the UAT commit (`4d51311281`) | checked by hand only | same file, `test_the_single_file_commits_changed_one_path_each`: for each commit, one parent and exactly one changed path, read with `git diff-tree`, never `merge-base`. Same command |
| G-3 | TD-02: no change to the bytes of a certified, pinned or bound file | the verifier's one-time `git diff --name-status` against base | same file, a pin on the blob ids of the reader module and the bound ruling record at HEAD with a planted-change control. Same command |
| G-4 | TD-04 row 39-10-01: "no tracking write since K39" | one-time observation in `39-RED-OBSERVATIONS.md`; not reconstructable as a standing test without a history walk of low value | no test recommended; accept as a recorded observation |
| G-5 | TD-05: the milestone audit re-run after the close run | R2 exists (`db7a20de49`), comparison run by hand; the helper is tested only on in-memory text | add `test_the_reaudit_file_exists_and_was_committed_after_the_close_run` to `tests/test_demo3_debt_records.py`: R2 tracked, its introducing commit a descendant of `run_commit` (`git rev-list HEAD` membership, as the measurement tests do), and `reaudit_problems` returns a list without asserting it is empty (the clause asks for a re-run, not a clean result). Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo3_debt_records.py` |

**Runs, one process each, 2026-10-13.** The nine debt files alone: 290 passed in all, per-file lines
in the latency table above. The orchestrator's gate `364 passed in 624.06s` and the verifier's `301
passed in 247.33s` at the same test bytes were cited, not repeated. No shard, no full suite and no
`tests/test_demo0_*.py` was run.

**Limits of this audit.**

- Not run here: `tests/test_demo3_run_request_ruling_record.py`, `..._ruling_builder.py`,
  `..._hygiene.py`, `tests/test_suite_shard_partition.py`, the consumption-record node, the lint
  line-length node and the credential sweep. Their status rests on the orchestrator's gate.
- Tests added after the measured commit `d0667e2278` (`test_demo3_debt_suite_measurement.py` and
  the round-5 fixes) have been run in the orchestrator's gate and in this audit, not inside a shard.
- The 39-07 acceptance command and the plans' other `-c` commands were not re-run; the 39-07 figures
  it printed are likely stale after later row updates.
- The 80-row threat audit, the fail-open probe and the 43-digest recomputation are the verifier's
  and the security record's; they were not repeated.
- The latency figures are single readings.
- The developer's answers at the checkpoint were not read out, restated or judged. TD-02's closure
  of G5, the five rows left NOT YET RULED, and the re-audit's 26 new items are the developer's
  questions (`39-VERIFICATION.md` § human_verification); they are not Nyquist gaps and are not
  answered here.

---

## Validation Audit 2026-10-13 (gap fill)

| Metric | Count |
|--------|-------|
| Gaps taken to the developer | 5 |
| Resolved (test written, green) | 4 (G-1, G-2, G-3, G-5) |
| Not tested by recommendation | 1 (G-4) |
| Escalated | 0 |

At the orchestrator's question the developer selected "Fix all gaps" for G-1, G-2, G-3 and G-5;
G-4 gets no test. Four tests were added, additively, to two existing files (no new file, so
`tests/suite_shards.json` is untouched), in commit `973b1f04a6cd7a097c4c04ef93665934c1179fd3`
(name-status: `M tests/test_demo3_debt_pins.py`, `M tests/test_demo3_debt_records.py`; porcelain
count 265 before and after).

**These tests were added after the measured commit `d0667e2278`.** They ran in a gate (the runs
below) and not inside a shard run; the close run in `39-SUITE-RUN.md` does not include them, and
`39-SUITE-MEASURE-PHASE-39.json` was not changed.

| Gap | Test | Asserts | Control messages |
|-----|------|---------|------------------|
| G-1 | `test_demo3_debt_pins.py::test_the_milestone_audit_is_tracked_and_unchanged` | the audit is tracked at HEAD with blob `a43fe761465f7a35cca3fbf6696511f9d1a14e9a`, and its working bytes equal that blob's (CRLF checkout excepted when the blob holds no CR) | `<path> is not tracked at HEAD`; `<path> blob <x> != pinned <y>`; `<path> on disk differs from its blob at HEAD`; a CRLF checkout reports nothing |
| G-2 | `test_demo3_debt_pins.py::test_the_single_file_commits_changed_one_path_each` | `ac4940634d` (checkpoint record), `a5fa4d30c6` (audit), `4d51311281` (35-UAT.md): one parent, exactly the one expected path changed, ancestor of HEAD, read through `read_commit`, `diff_tree_blobs` and `is_ancestor` | `<label>: expected one parent, got 2`; `<label>: expected only <path> changed, got [...]` (two paths, and the wrong path); `<label>: commit is not an ancestor of HEAD` |
| G-3 | `test_demo3_debt_pins.py::test_the_reader_the_bound_record_and_the_goldens_are_unchanged_since_base` | the blobs at HEAD of 8 paths equal their blobs at base `87b5711700`: `src/hayes_verify/demo1a_git_reader.py`; `docs/demo3/RUN_REQUEST_RULING_RECORD.json`; `docs/demo3/FIXTURE_RUN_PACKAGE.json`; `docs/demo3/FIXTURE_RUN_TEST_ONLY_ARTIFACT.json`; the four `package.json` files under `tests/fixtures/demo1a/golden/` (exactly 8 pinned at base, so the pin cannot go vacuous) | `pinned file changed since base: ...`; `pinned file removed since base: ...`; `pinned path added since base: ...`; an unrelated added path reports nothing |
| G-5 | `test_demo3_debt_records.py::test_the_reaudit_file_exists_and_was_committed_after_the_close_run` | the re-audit file is tracked at HEAD, added by the pinned commit `db7a20de49826d1ac30b6adca95612eaea5295b0` (one parent), an ancestor of HEAD, a descendant of `d0667e2278268d5721d66490372c3da5a63e0a42`, and parses to a non-empty `audit_items` list; `reaudit_problems` is deliberately not asserted empty (29 messages is the true result) | `the re-audit file is not tracked at HEAD`; `... was not added by the pinned commit`; `... commit is not an ancestor of HEAD`; `... commit is not a descendant of the close run commit`; `the re-audit holds no tech_debt items` |

Which paths are "the goldens" was read from ROADMAP Phase 39 criterion 1 ("the GATE-02 ruling
record, the goldens, `src/hayes_verify/demo1a_git_reader.py` and the recorded figures"), D39-09 and
`39-CONTEXT.md` ("the goldens stay as they are"), and from `tests/test_demo3_fixture_run_goldens.py`
("the two committed goldens", `docs/demo3/FIXTURE_RUN_PACKAGE.json` and
`FIXTURE_RUN_TEST_ONLY_ARTIFACT.json`, the paths named by the Phase 37 driver) and the four
`tests/fixtures/demo1a/golden/*/package.json` golden packages of Phases 21 and 26. Both sets are pinned
because the roadmap word does not pick one. The recorded manifest figures were already pinned.

**Runs after the commit, one process each, pytest's own final line:**

| Target | Final line | Wall s |
|--------|-----------|--------|
| `tests/test_demo3_debt_pins.py` | `18 passed in 42.44s` | 42.9 |
| `tests/test_demo3_debt_records.py` | `40 passed in 56.46s` | 57.6 |
| `tests/test_demo3_debt_reader_callers.py` | `15 passed in 1.61s` | 2.6 |
| `tests/test_suite_shard_partition.py` | `11 passed in 1.08s` | 1.7 |
| `tests/test_lint_line_length_regression.py::test_no_tracked_python_file_carries_an_over_length_line` | `1 passed in 0.27s` | 0.6 |
| `tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record` | `1 passed in 18.44s` | 18.8 |
| `tests/test_aa4_suite_credential_sweep.py` | `29 passed in 4.36s` | 4.9 |

All read 0 failed. Ruff check of the two edited files: `All checks passed!` (no `--fix`, no format).

**State after the gap fill.** Gaps G-1, G-2, G-3 and G-5 are resolved. Open: G-4 (a one-time
observation, no test recommended) and the TD-02 clause "no change to the bytes of a certified, pinned
or bound file" for every file outside the eight pinned paths. `nyquist_compliant` stays `false` for
that reason, and the latency box stays unticked because `test_demo3_debt_checkpoint.py` is 62.5 s.
Not run here: the three-shard close run, which does not cover these tests.
