# Phase 54: Nyquist Validation of Phases 48-51 - Research

**Researched:** 2026-11-18 at HEAD `af6cb29e0f` (last Phase 53 code commit `7a5671a976`)
**Domain:** planning-record validation: row-to-test mapping, targeted test runs, line-neutral edits of four VALIDATION files, one new N/A record, one blocking residual checkpoint
**Confidence:** HIGH on measured figures (every count, node id and command output below was run by the researcher at HEAD); MEDIUM on the three mapping judgements flagged in the Open Questions

## Summary

This file is a pre-registered ground truth: the researcher measured every figure below before any plan
exists. A planner or executor that later derives a different figure must report the difference, not
recompute this one away.

The four files hold **49 Per-Task Verification Map rows** (48: 8, 49: 16, 50: 8, 51: 17) and **25 checkbox
lines** (48: 8, of which 6 ticked; 49: 6; 50: 6; 51: 11). Every row's status cell reads pending: 48, 50 and
51 use `⬜ pending`, and 49 uses a bare `pending`. **This differs from the CONTEXT table** (`54-CONTEXT.md:18-21`),
which gives "rows pending / green" as 0/3, 16/0, 0/6, 0/0. That column was mis-measured. The real figures
are 8/0, 16/0, 8/0 and 17/0. All four files are LF only, with byte-exact line counts 84 / 93 / 81 / 108,
and each is identical to its HEAD blob.

Of the 49 rows, **46 map** to committed checks that pass at HEAD. **Two are GAP-TESTABLE**:
`49-VALIDATION.md:51` (the store line pins of T-49-15) and `51-VALIDATION.md:61` (the Phase 51 suite
record's failed ids equal the 13). **One is GAP-RESIDUAL**: `49-VALIDATION.md:62`, the D49-12 phase gate. It
includes `tests/test_demo0_*.py`, so it cannot be re-run in this phase. 111 distinct test functions (121
collected nodes) back the mapped rows. One targeted background run gave `121 passed in 111.59s (0:01:51)`.
The eight committed record checks and their self-tests all print `PROBLEMS 0` / `SELF-TEST n/n`.

There are three hazards. First, **shard-6 AST-floor headroom is only 5** (recorded 1735, floor 1730). N2 therefore goes
to a shard-2 file and N1 uses 1 of the 5. Second, the 9 v6.1 citations name exactly the
lines D54-03 changes (`:5`, `:6`, the boxes and Approval), so "keeps its text" cannot hold for them (see
Open Question 1). Third, a sibling EMS pytest run by another session made the repo guard deny pytest for
about 4 minutes during research.

**Primary recommendation:** Use three plans. (1) Commit the map, built by code, plus a committed map check.
(2) Add 2 tests (N1 in a shard-6 file, N2 in a shard-2 file) and run them. (3) Prepare the residual packet for
`49-VALIDATION.md:62` alone, hold the blocking checkpoint, then do the line-neutral edits by code and write
47-VALIDATION.md.

<user_constraints>
## User Constraints (from CONTEXT.md)

### Locked Decisions
- **D54-01:** "Map rows, test the gaps (Recommended)".
  - Each VALIDATION row of 48-51 is mapped to its named test at HEAD, and that test is run (targeted;
    anything over a minute in the background; one test process at a time).
  - A row with no passing test is a gap: it is closed by a new test (D54-02) or put to the developer as a
    residual.
  - No `gsd-nyquist-auditor` / `/gsd-validate-phase`.
- **D54-02:** "Test what a test can settle (Recommended)".
  - A test is added for every gap a fixture or unit test can close, in an existing file already listed in
    `tests/suite_shards.json` (the partition is unchanged; no new test file).
  - Only gaps no test can settle go to the residual checkpoint.
  - Any test added is named in that phase's VALIDATION row and appears in `tests/suite_shards.json` (SC1).
- **D54-03:** "In place, line-neutral (Recommended)".
  - Status cells, boxes, the two flags and the Approval line change in place; each file keeps its line count
    and every line cited elsewhere (9 citations in `.planning/v6.1-MILESTONE-AUDIT.md`,
    `.planning/milestones/v6.1-ROADMAP.md`, `.planning/v6.2-MILESTONE-START-RULINGS.md`) keeps its text at
    the cited line -- as D50-13 did for 40-46.
  - A flag is set to true only where every row maps to a passing named test (or to a ruled residual for
    SC1's residual branch); the sign-off box `nyquist_compliant: true set in frontmatter` is ticked exactly
    when the flag is true (SC3).
- **D54-04:** "New 47-VALIDATION.md (Recommended)".
  - A short file in `.planning/phases/47-governance-records-debt-closed-by-record/`: frontmatter marks it
    N/A, records-only; the body cites the Phase 47 commits and the empty `src/` / `schemas/` / `tests/`
    diff over the phase (SC2).
- Already ruled, carried here (not re-asked): Q14 "Run validation (Recommended)" -- the item fork. Q8 --
  only sub-forks at the discuss step. ROADMAP SC4: the residual checkpoint is blocking, never
  auto-approvable, never satisfied by agent text; answers recorded verbatim from the orchestrator's own
  `AskUserQuestion`; a partial ruling closes only the residuals it names. v6.2 dispatch rule
  (`.planning/v6.2-DISPATCH-RULE.md`): every plan lists its permitted paths.

### Claude's Discretion
- How the row-to-test map is recorded (a map file plus a committed check, as Phase 50's
  `50-NYQUIST-MAP.md` / `50-NYQUIST-CHECK.py.txt`), the plan split, and the checkpoint packet's layout.

### Deferred Ideas (OUT OF SCOPE)
None raised.

Also out of scope (CONTEXT § Phase Boundary): any `src/` or `schemas/` change (a gap needing one is a
residual), the Phase 55 gate, the governed six-shard suite.
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| KNYQ-01 | Nyquist validation is run on phases 48-51 and Phase 47 is recorded N/A (REQUIREMENTS.md:61; ROADMAP Phase 54 SC1-SC4) | § Row map (49 rows, 46 mapped, 2 testable, 1 residual); § Run status; § Line-neutral edit plan; § Phase 47 N/A evidence; § Residual checkpoint shape |
</phase_requirements>

## Project Constraints (from CLAUDE.md)

- Every `<threat_model>` row marked `mitigate` must name an executable enforcing check (a test, a schema
  constraint, or a command with its assertion) that exists or is created by a task in the same plan.
  Otherwise the row is `accept`, with a rationale.
- A `checkpoint:human-verify` is never satisfied by agent text and never auto-approvable. A partial ruling
  closes only what it names.
- Always run `./.venv/Scripts/python.exe`, never bare `python` (T-1-28).
- Never `git clean`, `reset`, `stash` or `checkout --` (and per memory also `restore`, `merge-base`). Never
  `ruff check --fix` or a repo-wide ruff. Lint only edited files (T-1-11).
- No live run, push, merge, dispatch or binding activation. Every SC is checkable by fixture test,
  inspection or record.
- Advisory: substitute the venv interpreter for any workflow `python -m`. Scope review file lists
  explicitly. Use absolute paths in verification commands.
- From the repo guard and memory: no `--basetemp`; one pytest process at a time, machine-wide (the guard
  counts any process whose command line contains "pytest", including a sibling EMS run); no
  gsd-sdk/gsd-tools state helpers; never edit `.gitignore` (a pinned population path); new planning
  files are swept by `tests/test_aa4_suite_credential_sweep.py` (tracked plus untracked, not ignored),
  so write no key-like strings.

## Architectural Responsibility Map

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Row-to-test map | Planning records (`.planning/phases/54-*`) | committed `.py.txt` check | Written by code from file bytes, as `50-NYQUIST-MAP.md` was |
| Gap-closing tests | `tests/` (existing shard-listed files) | -- | D54-02. Shard-6 headroom is 5 |
| VALIDATION edits | Planning records (48-51 dirs) | the map check's `--apply` | Line-neutral and LF, by code |
| Phase 47 N/A | Planning record (`47-VALIDATION.md`) | git commands | D54-04 |
| Residual ruling | Developer, through the orchestrator's `AskUserQuestion` | committed record and check | SC4 |

## Row map (pre-registered, measured at HEAD af6cb29e0f)

Legend:
- **MAPPED-N**: the row names committed tests or files; those tests exist and pass.
- **MAPPED-S**: the row's command is a `$SP` scratch script, or names no node, but committed tests at HEAD
  pin the same behaviour. The substitute node ids are listed.
- **MAPPED-R**: the row's command is a committed record check, or a git command with fixed endpoints, and
  it prints its stated pass output at HEAD.
- **MAPPED-G**: a phase-gate row whose command names committed test files. It needs one background re-run
  (not done in research).

The node lists were checked to exist (`def` count == 1 in the named file) by the scratch `rowmap.py`
(`rows 49 unique test refs 111 missing 0`) and then run (see § Run status).

### 48-VALIDATION.md (84 LF lines; 8 rows; MAPPED 8, GAP-TESTABLE 0, GAP-RESIDUAL 0)

| Line | Task | Req | Row's command | Kind | Nodes at HEAD (file::function) | Class |
|---|---|---|---|---|---|---|
| 46 | 48-01-T1 | HSEAL-01,02,03,05,06 | `$SP/plan48-01-rehearse.py` plus all run_service (bg) | scratch | crash_matrix::test_every_seal_call_site_is_pinned_and_named (14 sites); entry_gates::test_the_entry_catches_exception_once_and_never_base_exception (handler profile, now `exception: 4` at entry_gates:692, see note a); entry::test_the_exit_code_table_is_the_ruled_one; entry_gates::test_no_coded_seal_sits_in_a_try_body_that_catches_exception (placement rule []) | MAPPED-S |
| 47 | 48-01-T2 | HSEAL-01,02,03 | 5 named files | pytest files | retained_seal::{test_a_retained_binding_refusal_leaves_no_package_beside_its_record, test_the_pre_publish_binding_check_is_load_bearing, test_a_fixture_only_package_whose_corpus_differs_is_failed_before_publish, test_a_fixture_only_binding_refusal_replays_as_stop_differs}; entry::test_a_failure_in_each_coded_seal_is_never_recoded_raised[x5]; entry_gates::{test_no_coded_seal_sits_in_a_try_body_that_catches_exception, test_the_coded_seal_placement_rule_is_load_bearing}; command::{test_a_failure_escaping_run_prints_one_envelope[x2], test_the_command_guard_is_load_bearing} | MAPPED-N |
| 48 | 48-01-T3 | HSEAL-03,05,06,07 | 3 named files (bg) | pytest files | resume::test_a_failure_in_each_existing_run_seal_is_never_recoded_raised[x3]; single_use::{test_a_stale_consumed_set_journals_a_spent_authorization, test_the_ledger_union_is_load_bearing, test_a_ledger_refusal_in_run_answers_33_and_writes_nothing}; crash_matrix::{test_every_seal_call_site_is_pinned_and_named, test_each_moved_run_opened_seal_site_is_load_bearing[x4], test_a_fault_after_the_package_publish_never_seals_raised}; pins::test_every_pinned_file_has_its_blob_at_the_v6_opening_commit | MAPPED-N |
| 49 | 48-02-T1 | HSEAL-04 | `$SP/plan48-01-rehearse.py` plus all run_service (bg) | scratch | entry_gates::test_the_entry_catches_exception_once_and_never_base_exception; ledger::test_the_shared_tail_keeps_one_exception_handler; resume::test_an_uncoded_error_in_the_verify_input_check_falls_through_and_seals_failed; crash_matrix::test_every_seal_call_site_is_pinned_and_named; entry::test_the_exit_code_table_is_the_ruled_one | MAPPED-S |
| 50 | 48-02-T2 | HSEAL-04 | 3 named files | pytest files | resume::{test_verify_over_a_missing_fixture_directory_refuses_and_leaves_the_run_open, ..._wrong_fixture_directory_..., ..._different_corpus_..., test_verify_over_bound_file_drift_refuses_at_34_and_leaves_the_run_open, test_verify_over_a_bound_rebuild_that_differs_still_seals_failed, test_verify_over_unbound_applicability_records_still_seals_failed, test_the_verify_input_binding_check_is_load_bearing, test_a_durable_package_that_differs_seals_failed_and_unbound_inputs_refuse}; retained_recovery::test_verify_with_another_retained_set_refuses_and_leaves_the_run_open | MAPPED-N |
| 51 | 48-02-T3 | CR43-09 | entry_gates file | pytest file | entry_gates::{test_the_module_docstring_names_every_file_the_entry_reads, test_the_read_list_gate_is_load_bearing} | MAPPED-N |
| 52 | 48-03-T1 | HSEAL-01..07, CR43-09 | D48-08 gate: all `tests/test_run_service_*.py` plus both v6 closing files | gate (committed files) | the whole glob; last recorded `1490 passed in 905.75s` (48-04-SUMMARY.md:377) | MAPPED-G |
| 53 | 48-03-T2 | HSEAL-01,04,07 | `48-PIN-DELTA-CHECK.py.txt` and `--self-test` | record check | measured: `QUOTES 15` / `PROBLEMS 0`, EXIT=0; `SELF-TEST 5/5`, EXIT=0 | MAPPED-R |

Note a: 48-01-T1 states "handler 3". 48-02 (R48-09/R48-10) moved it to 4, which is the HEAD pin. The row is
historical. The HEAD test pins the current figure, and that test is the substitute [VERIFIED: grep
tests/test_run_service_entry_gates.py:692].

### 49-VALIDATION.md (93 LF lines; 16 rows; MAPPED 14, GAP-TESTABLE 1, GAP-RESIDUAL 1)

| Line | Task | Req | Row's command | Kind | Nodes at HEAD | Class |
|---|---|---|---|---|---|---|
| 48 | 49-01-T1 | HCON-01,02, HRET-03 | `$SP/p49-01-measure.py --after` | scratch | request::test_a_dot_git_target_is_refused_by_every_target_surface; identity::test_fixture_run_ids_do_not_move_under_the_target_rule | MAPPED-S |
| 49 | 49-01-T2 | HCON-01 | request, authorization, identity files | pytest files | authorization::{test_a_dot_git_scope_target_is_malformed, test_a_case_variant_target_fails_the_authorization_scope_match}; request::{test_a_case_variant_target_gets_its_own_identity, test_the_dot_git_rule_is_load_bearing} | MAPPED-N |
| 50 | 49-01-T3 | HCON-02, HCON-01, HRET-03 | lifecycle, retained_gates | pytest files | lifecycle::{test_is_legal_is_false_for_non_str_states, test_the_is_legal_type_guard_is_load_bearing}; retained_gates::{test_a_dot_git_target_is_refused_by_all_three_schema_patterns, test_every_schema_required_list_is_sorted} | MAPPED-N |
| 51 | 49-02-T1 | HSTO-01,02 | `$SP/p49-02-measure.py --lines-only` | scratch | **none**: no test pins `run_service_store.py:167/200/317` (T-49-15; cited by 43-REVIEW.md:92) | **GAP-TESTABLE** (see § New tests, N1) |
| 52 | 49-02-T2 | HSTO-01 | store_sealed, resume | pytest files | store_sealed::{test_a_package_cannot_be_published_into_a_run_with_a_terminal_record, test_the_package_into_terminal_refusal_is_load_bearing}; resume::{test_a_terminal_record_beside_an_unmatched_package_is_refused_not_finished, test_finishable_equals_the_post_append_seal_intact} | MAPPED-N |
| 53 | 49-02-T3 | HSTO-02 | store_records, store_journal | pytest files | store_records::{test_a_non_file_at_manifest_json_is_not_intact, test_the_non_file_manifest_check_is_load_bearing}; store_journal::test_read_journal_round_trips_a_journaled_refusal | MAPPED-N |
| 54 | 49-03-T1 | HTRM-02 | entry_gates | pytest file | entry_gates::{test_the_location_gate_reports_aliased_and_dynamic_spellings, test_the_location_site_gate_is_load_bearing} | MAPPED-N |
| 55 | 49-03-T2 | HTRM-02 | entry, replay | pytest files | entry::{test_the_document_bindings_check_is_load_bearing, test_the_bound_file_recheck_is_load_bearing}; replay::test_a_bound_file_change_that_makes_demo3_refuse_seals_changed_during_run | MAPPED-N |
| 56 | 49-04-T1 | HTRM-01,02 | `$SP/p49-04-check.py` | scratch | terminal::test_the_code_table_is_complete_and_shaped (`len(codes) == 11 + 6 + 14`, :460); terminal::test_seal_problems_binds_package_presence_to_terminal_state (`SEAL_FINDING_CODES[-1] == TERMINAL_PACKAGE_CONTENT_MISMATCH`, :725) | MAPPED-S |
| 57 | 49-04-T2 | HTRM-01,02 | terminal, terminal_gates | pytest files | terminal::{test_a_swapped_sealed_package_is_a_content_mismatch, test_the_package_content_check_is_load_bearing, test_the_row_condition_control_id_check_is_load_bearing, test_seal_problems_binds_package_presence_to_terminal_state} | MAPPED-N |
| 58 | 49-04-T3 | HTRM-01 | replay, resume | pytest files | replay::test_replay_reports_each_planted_difference; resume::test_the_finish_digest_check_is_load_bearing | MAPPED-N |
| 59 | 49-05-T1 | HRET-01,02,03, HTRM-02 | `$SP/p49-05-measure.py --after` | scratch | the P0 gaps I2/I3/I4/D49-09/D49-10 of 49-05-SUMMARY.md:68-81: retained_gaps::{test_a_retained_response_with_a_forged_method_is_refused, test_a_none_retained_directory_is_a_binding_refusal}; retained_gaps_two::{test_fixture_source_look_alikes_are_refused, test_deeply_nested_retained_json_is_unreadable_not_a_traceback}; retained::test_an_index_schema_version_must_be_the_int_one | MAPPED-S |
| 60 | 49-05-T2 | HRET-01,02,03 | retained_gaps, retained_gaps_two | pytest files | retained_gaps::{test_a_retained_response_with_a_forged_method_is_refused, test_provenance_method_check_is_load_bearing, test_a_none_retained_directory_is_a_binding_refusal}; retained_gaps_two::{test_fixture_source_look_alikes_are_refused, test_every_existing_fixture_source_passes_the_allowlist, test_source_names_retained_is_load_bearing, test_deeply_nested_retained_json_is_unreadable_not_a_traceback, test_the_recursion_error_conversion_is_load_bearing} | MAPPED-N |
| 61 | 49-05-T3 | HRET-03 | retained | pytest file | retained::{test_decode_base64_accepts_a_newline_at_any_position, test_an_index_schema_version_must_be_the_int_one, test_the_index_version_type_check_is_load_bearing, test_the_replay_docstring_limits_the_null_binding_rule}; retained_gaps_two::test_a_blocked_retained_replay_is_not_guarded | MAPPED-N |
| 62 | 49-06-T1 | all nine | `49-RECORD-CHECK.py.txt --gate "$SP/g49.txt"` | gate (scratch input) | **none runnable**: the D49-12 gate includes `tests/test_demo0_*.py` (more than 65 min, with `test_demo0_terminal_determinism.py`, which this phase must not run). R49-03 judged it against the observed EMS HEAD, and R49-06 admitted two determinism timeout nodes (49-RECORD-CHECK.py.txt:21). `$SP/g49.txt` no longer exists. The record leg (no argument) prints `PROBLEMS 0` | **GAP-RESIDUAL** |
| 63 | 49-06-T2 | all nine | `49-RECORD-CHECK.py.txt` | record check | measured: `PROBLEMS 0`, EXIT=0; `--self-test` gives `SELF-TEST 10/10` | MAPPED-R |

### 50-VALIDATION.md (81 LF lines; 8 rows; MAPPED 8, GAP-TESTABLE 0, GAP-RESIDUAL 0)

| Line | Req | Row's command | Kind | Nodes at HEAD | Class |
|---|---|---|---|---|---|
| 43 | HTST-01 | "crash matrix, enumeration test (new)" | names no node | crash_matrix::{test_the_enumeration_label_set_fails_closed_off_win32_3_12, test_the_enumeration_pins_and_the_independent_tree_reader_hold} | MAPPED-S |
| 44 | HTST-02 | "crash matrix, introspection tests (new)" | names no node | crash_matrix::{test_the_widened_frame_rules_are_load_bearing, test_no_other_tracked_src_module_introspects_frames, test_the_debugger_variant_spellings_are_sites, test_the_debugger_variant_rules_are_load_bearing} | MAPPED-S |
| 45 | HTST-03 | `tests/test_run_service_pins.py`, crash matrix head-blob | pytest file plus file | pins::{test_the_crlf_allowlist_is_load_bearing, test_the_crlf_allowlist_is_the_seven_measured_paths}; crash_matrix::{test_no_swept_src_file_holds_a_cr_after_crlf_stripping, test_every_swept_src_file_matches_its_head_blob, test_the_head_blob_allowlist_is_load_bearing} | MAPPED-N |
| 46 | HTST-04 | "six_tools, command, store_gates, retained tests" | names no node | six_tools::{test_union_check_reports_xfail_and_xpass_ids, test_a_skipped_id_is_collected_in_its_shard_and_partitioned}; command::{test_the_command_reads_no_environment_variable_at_run_time, test_the_five_undriven_exits_read_no_environment_variable_at_run_time, test_a_bad_ledger_answers_33_before_an_unreadable_fixture_manifest}; store_gates::{test_a_namespace_name_is_resolved_in_its_binding_scope, test_the_namespace_scope_rule_is_load_bearing}; retained_recovery::test_replay_of_a_failed_retained_run_keeps_its_bound_cause; retained_gates::test_the_transport_importer_gate_is_load_bearing; entry::test_a_store_refusal_mid_run_leaves_the_run_unsealed_with_exit_33 | MAPPED-S (MEDIUM: list chosen from the 50-04/05/13/15 SUMMARY test names, not from a per-fix table) |
| 47 | HTST-05 | "six_tools + partition" | names no node | six_tools::{test_no_estimate_summary_line_carries_a_clock_suffix, test_the_estimates_file_is_closed_and_each_seconds_matches_its_summary_line} | MAPPED-S |
| 48 | HXF-01 | "13-id run, pre-registered `13 failed`" | record | `50-XF-CHECK.py.txt` (record mode, checks `50-XF-DIAGNOSIS.md`): `PROBLEMS 0`; `--self-test` `SELF-TEST 10/10`. The 13-id run itself is not repeatable here (it includes demo0 terminal-determinism ids; 1137.64 s) | MAPPED-R (see Open Question 2) |
| 49 | HXF-02 | "six_tools" | names no node | six_tools::{test_the_v61_default_reports_a_fixed_id_that_fails_again, test_the_v61_expected_ids_are_the_thirteen_kept_in_order} | MAPPED-S |
| 50 | HNYQ-01 | "byte check + `47-DEBT-ALL-CHECK.py.txt`" | record | `50-NYQUIST-CHECK.py.txt`: `PROBLEMS 0`, `SELF-TEST 11/11`; `47-DEBT-ALL-CHECK.py.txt`: `PROBLEMS 0` (OWNERS ... total 107), `SELF-TEST 5/5`; `50-CHECKPOINT-NYQ-CHECK.py.txt`: `PROBLEMS 0`, `SELF-TEST 10/10` | MAPPED-R |

### 51-VALIDATION.md (108 LF lines; 17 rows; MAPPED 16, GAP-TESTABLE 1, GAP-RESIDUAL 0)

| Line | Req | Row's command | Kind | Nodes / output at HEAD | Class |
|---|---|---|---|---|---|
| 54 | HTST-04 | store_gates::test_the_store_uses_exactly_the_pinned_namespace_shapes | node | same | MAPPED-N |
| 55 | HTST-04 | `...::test_every_namespace_escape_family_is_refused_by_the_allowlist` | node | store_gates, same | MAPPED-N |
| 56 | HTST-04 | `...::test_the_namespace_allowlist_is_load_bearing` | node | store_gates, same | MAPPED-N |
| 57 | HTST-04 | `git diff --quiet HEAD -- src/hayes_verify/run_service_store.py` exits 0 | command | measured EXIT=0. Fixed-endpoint form `git diff --quiet 2fba8776f0 HEAD -- src/hayes_verify/run_service_store.py` gives EXIT=0 (P0 of 51-01 = `2fba8776f0`, 51-01-SUMMARY.md:40; the store was last changed at `efe8c02366`, 49-02) | MAPPED-R |
| 58 | HTST-04 | byte-prefix check prints `True 0`; `git diff -U0 P0 HEAD -- tests/test_run_service_store_gates.py \| grep -c '^-[^-]'` prints `0` | scratch plus command | measured: `0` over `2fba8776f0..3e187430b5` (the 51-01 commit) and `0` over `2fba8776f0..HEAD`. The byte-prefix leg was scratch | MAPPED-R |
| 59 | HGATE-01 | test_v61_closing_packet::test_the_committed_packet_passes_every_sweep | node | same | MAPPED-N |
| 60 | HGATE-01 | `51-ITEMS-CHECK.py.txt` `PROBLEMS 0` plus `--self-test` | record check | `PROBLEMS 0`; `SELF-TEST 22/22` | MAPPED-R |
| 61 | HGATE-02 | `scripts/suite_shard_tools.py union-check` (51-09) and `measure-record --phase 51` (51-10) | command over scratch outputs | **no committed test** asserts that `.planning/suite-runtime/SUITE-MEASURE-PHASE-51.json` holds 6 shards at one `run_commit` with `failed_ids == sorted(V61_EXPECTED_FAILED_IDS)`. Measured at HEAD: shards 6, failed 13, the sum of shard `failed` is 13, `known_failed_ids == runs[0].failed_ids` True, equal to `sorted(V61_EXPECTED_FAILED_IDS)` True. Precedent: `tests/test_suite_shard_phase45_measurement.py:164` `test_the_phase_45_failed_ids_are_exactly_the_thirteen` | **GAP-TESTABLE** (§ New tests, N2) |
| 62 | HGATE-02 | test_v61_closing_packet::test_the_suite_figures_equal_the_measurement_record | node | same | MAPPED-N |
| 63 | HGATE-02 | `51-EMS-CHECK.py.txt` prints `RECORDS EQUAL` or a disclosed `RECORDS DIFFER` | record check | `DIFFERS HEAD '663abf7551...' -> '08214d8d7c...'`, `PROBLEMS 0`; `SELF-TEST 12/12` | MAPPED-R |
| 64 | HGATE-03 | test_v61_closing_gate::test_the_q11_questions_quote_their_source_verbatim | node | same | MAPPED-N |
| 65 | HGATE-03 | `...::test_the_quote_span_exemption_is_load_bearing` | node | same | MAPPED-N |
| 66 | HGATE-03 | `...::test_the_quote_span_exempt_set_is_exactly_the_ruled_five` | node | same | MAPPED-N |
| 67 | HGATE-04 | `...::test_the_gate_fails_unperformed_and_passes_only_on_a_relayed_answer` | node | same (also exists in test_v6_closing_gate.py; the row's `...` refers to test_v61_closing_gate.py by the preceding row) | MAPPED-N |
| 68 | HGATE-04 | `...::test_the_ruling_commit_follows_the_records_commit` | node | same | MAPPED-N |
| 69 | SC4 | `...::test_claude_md_is_unchanged_over_committed_trees`; `git diff --quiet 1e84ed5e89 HEAD -- CLAUDE.md` exits 0 | node plus command | test PASSED; command EXIT=0 (committed trees). The worktree CLAUDE.md is modified (` M CLAUDE.md`, the pending developer swap), so a worktree-form diff would exit 1. The row's command is the committed-tree form | MAPPED-N |
| 70 | HGATE-04 | `...::test_no_answer_value_starts_a_run` | node | same | MAPPED-N |

### Totals

| File | Rows | MAPPED (N / S / R / G) | GAP-TESTABLE | GAP-RESIDUAL |
|---|---|---|---|---|
| 48 | 8 | 8 (4 / 2 / 1 / 1) | 0 | 0 |
| 49 | 16 | 14 (10 / 3 / 1 / 0) | 1 (`:51`) | 1 (`:62`) |
| 50 | 8 | 8 (1 / 5 / 2 / 0) | 0 | 0 |
| 51 | 17 | 16 (12 / 0 / 4 / 0) | 1 (`:61`) | 0 |
| **All** | **49** | **46 (27 / 10 / 8 / 1)** | **2** | **1** |

Total MAPPED-S rows: 48:46, 48:49, 49:48, 49:56, 49:59, 50:43, 50:44, 50:46, 50:47, 50:49 (10).

## Checkbox map (25 lines)

| File:line | Section | Now | Evidence at HEAD | Proposed |
|---|---|---|---|---|
| 48:61 | Wave 0 | `[ ]` | every new 48 test exists and passes (rows 47-51 above); `tests/test_suite_shard_partition.py::test_every_test_file_is_assigned_to_exactly_one_shard` PASSED | tick |
| 48:63 | Wave 0 | `[ ]` | `test_the_recorded_collected_counts_sum_and_clear_the_ast_floor` PASSED (shard-6 floor 1730 <= 1735). See note b | tick |
| 48:77-82 | Sign-off | `[x]` x6 | already ticked; `:82` matches `:5 true` | unchanged |
| 49:86-90 | Sign-off | `[ ]` x5 | every row has a command; scratch rows (48, 51, 56, 59) never 3 in a row; no watch flags; quick runs < 60 s | tick (planner states the evidence per box) |
| 49:91 | Sign-off (`nyquist_compliant`) | `[ ]` | ticked iff `:5` ends true (SC3) | tick with flag |
| 50:74-78 | Sign-off | `[ ]` x5 | as above | tick |
| 50:79 | Sign-off (`nyquist_compliant`) | `[ ]` | iff `:5` true | tick with flag |
| 51:78 | Wave 0 | `[ ]` | store_gates allowlist tests exist and pass (rows 54-56) | tick |
| 51:80 | Wave 0 | `[ ]` | `tests/v61_closing_gate.py`, `tests/test_v61_closing_gate.py` exist; shards.json:331, estimates.json:241 | tick |
| 51:82 | Wave 0 | `[ ]` | `tests/v61_closing_packet.py`, `tests/test_v61_closing_packet.py`; shards.json:119, estimates.json:246 | tick |
| 51:83 | Wave 0 | `[ ]` | `51-ITEMS-CHECK.py.txt`, `51-EMS-CHECK.py.txt` exist, both `PROBLEMS 0` | tick |
| 51:85 | Wave 0 | `[ ]` | "Framework install: none" | tick |
| 51:101-105 | Sign-off | `[ ]` x5 | as for 49 | tick |
| 51:106 | Sign-off (`nyquist_compliant`) | `[ ]` | iff `:5` true | tick with flag |

Note b: the box at 48:63 conflates collected items with AST-floor units. 48-01 added 24 items but only 14
floor units: 1602 -> 1616 (48-01-SUMMARY.md:255). 48-02 added 11 items, not the planned 10 (R48-09). The
invariant the box protects, floor <= recorded, holds at HEAD by test. Planner: cite the test, not the box's
arithmetic.

`49-VALIDATION.md` and `50-VALIDATION.md` have no Wave 0 checkbox; their Wave 0 is prose (49:71-74, 50:58).
`wave_0_complete` for those two is a judgement on the prose:
- 49: `49-PREREGISTRATION.md` committed before the src edits; the 24/24 allowlist test above.
- 50: "existing infrastructure covers".

State the evidence in the map.

## Run status (measured)

All runs used `./.venv/Scripts/python.exe -m pytest -q [-rA] -p tests.aa4_suite_netblock <nodes>`, with no
`--basetemp` and one process at a time. Each run was judged from its own output file's final line, not
from a pipe.

| Run | What | Final line (verbatim) |
|---|---|---|
| run1 | 111 nodes (node file had CR endings: researcher error) | `no tests ran in 2.08s` (EXIT=4, 110 "not found"). Discarded |
| run2 (background) | the 111 mapped test functions | `121 passed in 111.59s (0:01:51)`, EXIT=0; PASSED lines 121, FAILED/ERROR 0, 111 distinct functions |
| run3 | test_suite_shard_partition.py::{test_the_recorded_collected_counts_sum_and_clear_the_ast_floor, test_every_test_file_is_assigned_to_exactly_one_shard} | `2 passed in 1.39s` |
| collect | `--collect-only -q` on 5 candidate files | `226 tests collected in 0.79s` |

Record checks (`./.venv/Scripts/python.exe <file> [--self-test]`; read-only; no tracked file changed):

| Check | No-arg final line | Self-test |
|---|---|---|
| 48-PIN-DELTA-CHECK.py.txt | `PROBLEMS 0` (after `QUOTES 15`) | `SELF-TEST 5/5` |
| 49-RECORD-CHECK.py.txt | `PROBLEMS 0` | `SELF-TEST 10/10` |
| 50-XF-CHECK.py.txt | `PROBLEMS 0` | `SELF-TEST 10/10` |
| 50-NYQUIST-CHECK.py.txt | `PROBLEMS 0` | `SELF-TEST 11/11` |
| 50-CHECKPOINT-NYQ-CHECK.py.txt | `PROBLEMS 0` | `SELF-TEST 10/10` |
| 47-DEBT-ALL-CHECK.py.txt | `PROBLEMS 0` | `SELF-TEST 5/5` |
| 51-ITEMS-CHECK.py.txt | `PROBLEMS 0` | `SELF-TEST 22/22` |
| 51-EMS-CHECK.py.txt | `PROBLEMS 0` (prints `DIFFERS HEAD ...`) | `SELF-TEST 12/12` |

Not run: row 48:52's D48-08 gate (all `tests/test_run_service_*.py` plus the two v6 closing files). Last
measured `1490 passed in 905.75s` at 48-04. It is larger now, because phases 49-53 added tests, so the
estimate is 15-30 min [ASSUMED]. If the planner keeps MAPPED-G, it is one background run in the map plan.

## New tests (D54-02), pre-registered

| Id | Row | Proposed test | File (shard, collected now, AST floor of file) | Asserts | Expected at HEAD |
|---|---|---|---|---|---|
| N1 | 49:51 (T-49-15) | `test_the_49_02_commit_kept_the_three_cited_store_lines` | `tests/test_run_service_store_gates.py` (shard-6, collected 125, file floor 41): uses 1 of the 5 shard-6 headroom, leaving 4 (Pitfall 1) | `git show efe8c02366~1:` and `git show efe8c02366:src/hayes_verify/run_service_store.py`: lines 167/200/317 equal the three literals (49-02-SUMMARY.md:95-97) in both blobs. In-memory negative leg: a blob with one line moved is reported | PASS (measured: the three literals at `efe8c02366~1`, 881 lines; at `efe8c02366`, 904 lines; also at HEAD) |
| N2 | 51:61 (HGATE-02) | `test_the_phase_51_record_holds_six_shards_at_one_commit_and_the_thirteen` | `tests/test_suite_shard_six_tools.py` (shard-2, collected 40, file floor 40; shard-2 headroom 712); it already loads `TOOLS["V61_EXPECTED_FAILED_IDS"]` (:551) | record `phase == "51"`, `len(runs) == 1`, `len(runs[0]["shards"]) == 6`, one `run_commit`, `runs[0]["failed_ids"] == known_failed_ids == sorted(V61_EXPECTED_FAILED_IDS)`, `sum(failed) == 13`, `collected_total == collect_only.collected`. In-memory planted record with a 14th id is reported | PASS (measured, see 51:61) |

N1 deliberately reads the 49-02 commit blobs, not HEAD. A HEAD pin would forbid every future edit above line
317 of the store, which is a new constraint no ruling names (Q7). The row's claim is phase-scoped: "49-02 did
not move them". Each new test needs an in-memory load-bearing leg (memory: classifier denies on-disk disarm
legs; executors substitute ImportError for RED).

Collected counts now (`--collect-only`, measured): store_gates 125, six_tools 40, test_v61_closing_packet
41, partition 11, phase45_measurement 9.

## Line-neutral edit plan (D54-03)

All four files are LF only. CRLF count is 0 in each (raw bytes):

| File | Bytes | LF | CRLF | Non-ASCII bytes | = HEAD blob |
|---|---|---|---|---|---|
| 48-VALIDATION.md | 6830 | 84 | 0 | 82 | yes |
| 49-VALIDATION.md | 7415 | 93 | 0 | 33 | yes |
| 50-VALIDATION.md | 4433 | 81 | 0 | 79 | yes |
| 51-VALIDATION.md | 7338 | 108 | 0 | 119 | yes |

Lines that change (each one line for one line):
- **48:** `:6` (`wave_0_complete`); `:46-53` (status cells; `:5` stays `true`); boxes `:61`, `:63`; `:84`
  Approval.
- **49:** `:6`; `:48-63` status (`pending` -> green); `:86-91` boxes; `:93` Approval.
  - The `:51` row also gains N1's name (D54-02 "named in that phase's VALIDATION row").
  - The `:62` row's status becomes the residual outcome.
- **50:** `:5` false->true; `:6`; `:43-50` status; `:74-79` boxes; `:81` Approval.
- **51:** `:5`; `:6`; `:54-70` status; the `:61` row names N2; boxes `:78`, `:80`, `:82`, `:83`, `:85`,
  `:101-106`; `:108` Approval.

Lines that must not change: `:4` (`status: draft`) in every file, since D54-03 does not name it; every
continuation line of a box (48:62, 64-65; 51:79, 81); and all other rows' non-status cells.

The cited lines. `grep -o '(4[89]|5[01])-VALIDATION\.md:\d+'` over the repo, excluding 54-CONTEXT,
returns exactly 9: v6.1-MILESTONE-AUDIT.md:39, :191, :192, :193, :194, :260; v6.1-ROADMAP.md:9, :426;
v6.2-MILESTONE-START-RULINGS.md:230. Expanding their bare `:n` ranges gives this cited-line set, with the
current text:

| File:line | Current text | Changes under D54-03? |
|---|---|---|
| 48:4 / 49:4 / 50:4 / 51:4 | `status: draft` | no |
| 48:5, 49:5 | `nyquist_compliant: true` | no (stays true) |
| 50:5, 51:5 | `nyquist_compliant: false` | **yes** -> true |
| 48:6 .. 51:6 | `wave_0_complete: false` | **yes** -> true |
| 48:63 | `- [ ] Shard-6 AST-floor headroom is 133 items. Planned additions: 24 collected items in 48-01` | **yes** (box) |
| 48:77-82 | six `- [x] ...` sign-off lines | no |
| 48:84, 49:93, 50:81, 51:108 | `**Approval:** pending` | **yes** |
| 49:86-91 | six `- [ ] ...` (`:91` = `` - [ ] `nyquist_compliant: true` set in frontmatter ``) | **yes** |
| 50:74-79 | six `- [ ] ...` (`:79` the nyquist box) | **yes** |
| 51:101-106 | six `- [ ] ...` (`:106` the nyquist box) | **yes** |

Every cited line keeps its position and its subject (line 5 is still the flag, `:91` is still the
nyquist box). Most cited lines cannot keep their text, because the cited lines are the very flags, boxes
and Approval lines D54-03 orders changed. See Open Question 1.

Edit by code, as `50-NYQUIST-CHECK.py.txt --apply` did. Write UTF-8 bytes with LF only and assert the
line count before and after. Memory warns that the Edit tool CRLF-normalises lines in mixed-ending files,
and that `git show text=True` decodes cp1252, so compare bytes.

## Phase 47 N/A evidence (D54-04, SC2)

- Range: parent `4ef0f890af` (`docs: create milestone v6.1 roadmap ...`) .. `a066f886d8`
  (`docs(phase-47): complete ...`).
  - First Phase 47 commit: `c8cbc4a60d docs(47): capture phase context`.
  - 18 commits, all `docs(47...)` or `docs(state)`/`docs(phase-47)`: c8cbc4a60d, 829a95ebb3, 6d417c5365,
    dd00c055e1, 5bd3afac91, 59d5c0eb45, 209ef83c27, 9c0c6d8b4d, 845d390187, 0f7b951abc, 63ce485153,
    2d994a6ee3, de7e38d968, 7e16f65ce2, 41f9a3fb8a, b625cad72d, 85881a88c3, a066f886d8.
  - Full ids: `4ef0f890aff840ed5d4779683c2e99f490ad9ec0` .. `a066f886d8cc55dfd61f8036cb58082e305ad309`.
- Commands and measured output:
  - `git diff --quiet 4ef0f890af a066f886d8 -- src/ schemas/ tests/; echo $?` -> `0`.
  - `git diff --stat 4ef0f890af a066f886d8 -- src schemas tests` -> (empty).
  - `git log --format=%h 4ef0f890af..a066f886d8 -- src schemas tests | wc -l` -> `0`.
  - `git log --format=%h 4ef0f890af..a066f886d8 | wc -l` -> `18`.
- Paths touched in the range (by directory): `.planning` 3, phases 40 (1), 41 (3), 42 (3), 43 (2), 44 (1),
  45 (1), 46 (2), 47 (11). These are records only. The 43-VALIDATION.md rename edit and the 12 v6.0 SUMMARY
  edits are among them.
- The 47 dir has 11 tracked files and no VALIDATION.md. Its `__pycache__/` is ignored (`.gitignore:2`).

## Pinned / hazard check

- **No test or script reads 48-51 VALIDATION.md or the 47 dir's file list.** `grep` of `tests/*.py`,
  `scripts/` for `VALIDATION.md` finds only phases 02, 11, 13-15, 20, 22, 34, 38 and 39.
  `tests/v61_closing_packet.py:739` reads `47-DEBT-DISPOSITION.md` (unchanged by this phase).
  `tests/test_v61_closing_packet.py:727` uses the 50 dir as `PHASE_RELATIVE_DIR` in monkeypatched cases.
- **Shard-6 headroom 5** (measured with the partition test's own `ast_floor`):

  | Shard | Collected (recorded) | Floor | Headroom |
  |---|---|---|---|
  | shard-1 | 46 | 19 | 27 |
  | shard-2 | 1493 | 781 | 712 |
  | shard-3 | 1151 | 792 | 359 |
  | shard-4 | 1497 | 897 | 600 |
  | shard-5 | 1305 | 806 | 499 |
  | shard-6 | 1735 | 1730 | **5** |

  Every `test_run_service_*`, `test_v61_closing_gate.py` and `test_suite_shard_phase45_measurement.py` file is
  in shard 6. `test_suite_shard_six_tools.py` is in shard 2; `test_v61_closing_packet.py` and
  `test_suite_shard_partition.py` are in shard 3. The floor counts distinct `def test_*` names (parametrize
  counts once). A sixth new function in shard 6 fails
  `test_the_recorded_collected_counts_sum_and_clear_the_ast_floor` unless `suite_shards.json` is
  re-recorded, which is a count change and a Q7 stop.
- `.gitignore` is never edited. `tests/suite_shards.json` stays byte-unchanged (no new file).
- `tests/v61_closing_packet.py` / `tests/v61_closing_gate.py` (the modules) are pinned by Phase 55 SC1, so
  neither N1 nor N2 touches them.
- The credential sweep covers new `.planning` files. The line-length gate (`tests/test_lint_line_length_regression.py`)
  must be run after any test edit (memory: "ruff clean is not the lint contract").
- The concurrency guard is machine-wide. A sibling EMS pytest (another session, started 08:27:21) held the
  guard for about 4 minutes during research. Executors must wait and re-check, never kill a process they did
  not start.

## Residual checkpoint shape

Phase 50 precedent (`50-CHECKPOINT-NYQ-PACKET.md`, 90 lines; record `50-CHECKPOINT-NYQ.md`; check
`50-CHECKPOINT-NYQ-CHECK.py.txt`, 752+ lines):
- **Grouping:** one question per VALIDATION file that has gaps (`NYQ 40`, `NYQ 43`, ...). Files with no gaps
  get no question. At most 4 questions per call. Calls were in number order, with a `NYQ cite` (Approval
  line) question last.
- **Question text:** quotes every gap verbatim from the committed map's `## Gaps`, as `(n)` `` `gap line` ``
  `(MAP.md:<line>)`. It explains the reason codes, states the file's current flags, and asks "Accept these N
  gaps as developer-ruled residuals ..., or carry them open to Phase 51?"
- **Options:** two fixed literals: "Accept as ruled residuals" and "Do not accept; carry open to Phase 51".
  Neither is marked Recommended, and there is no recommendation. A typed "Other" answer counts as neither
  and is re-asked.
- **Record:** `Status: PERFORMED | PERFORMED (partial) | NOT PERFORMED`. Each section has Header, File,
  Call, Asked on, Question as asked, the options in order, and
  `Option selected (verbatim): "<label>"`. It is rendered by `--render` from an answers file holding the
  orchestrator's own AskUserQuestion result.
- **Check:** parses the packet, verifies each question's gap list equals the map's Gaps for its file
  (`GAP_RE`), validates the record's sections and status, decodes answers as JSON string literals, and
  checks the Approval lines against the ruled forms. Also `--self-test`.

**Phase 54 shape, given these gaps.** After N1 and N2 land, one residual remains: `49-VALIDATION.md:62`.
- One call with one question, `NYQ 49`, quoting that one gap line from `54-NYQUIST-MAP.md` § Gaps.
- Options: "Accept as ruled residual" / "Do not accept; carry open to Phase 55".
- No `NYQ cite` question: D54-03 already rules that the Approval line changes in place, and its form is the
  planner's (discretion).
- If the planner judges MAPPED-S or MAPPED-R rows insufficient (Open Questions 2 and 3), add those rows to
  the gap list instead. Group them per file, as Phase 50 did; do not invent new tests for them.
- Rehearse the check over an answered record in memory before asking (memory: "rehearse gate tests over a
  ruled record"; Phase 39 had 19 of 40 fail once answered). Do not write rehearsal files to disk.
- Relay rule: answers come only from the orchestrator's own `AskUserQuestion`, and the record is committed
  alone.

## Architecture Patterns

### Data flow
```
VALIDATION bytes (48-51 @ baseline commit) --> map code (54-NYQUIST-CHECK.py.txt --map)
      |                                             | reads committed node-list evidence (run output)
      v                                             v
 rows + boxes ----------------------------------> 54-NYQUIST-MAP.md (Rows / Gaps / Flags / Boxes)
                                                    |
              gaps a test can settle (N1, N2) ------+--> tests added (shard-6/2)   --> targeted run --> node list committed
                                                    |
              residual gaps (49:62) --> packet --> orchestrator AskUserQuestion --> record (--render) --> check
                                                    |
                                     --apply (line-neutral, LF) --> 48..51-VALIDATION.md edited in place
47 commits + empty src/schemas/tests diff --> 47-VALIDATION.md (N/A, records-only)
```

### Recommended plan split
1. **54-01 map:** commit the run-evidence node list, `54-NYQUIST-CHECK.py.txt` (`--map`, `--self-test`, a
   no-arg check with `--pending-ok`) and `54-NYQUIST-MAP.md`. Permitted paths: none in
   src/schemas/tests/scripts.
2. **54-02 tests:** N1 and N2 in existing files. The run of the new nodes is committed as evidence, then the
   map is regenerated. Permitted: the two test files only.
3. **54-03 47-VALIDATION.md:** records only.
4. **54-04 checkpoint:** packet, a blocking `checkpoint:human-verify`, record and check. Not autonomous.
5. **54-05 apply:** `--apply` line-neutral edits after the ruling, then all checks.

Plans 3 and 1 can run in parallel; plan 5 depends on plan 4.

### Anti-Patterns
- Hand-editing VALIDATION files with the Edit tool. Use code with byte compares.
- Copying a figure from a SUMMARY rather than re-measuring it at the map commit.
- Mapping a row by filename alone when the file has failing nodes. Phase 50's rule requires every node of
  every reference to be PASSED and none FAILED.

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---------|-------------|-------------|-----|
| Map parse, row verdicts, apply | a new parser | adapt `50-NYQUIST-CHECK.py.txt` (`map_rows`, `references`, `resolve`, `apply_edits`, `post_state`) | already self-tested 11/11, LF and line-neutral |
| Checkpoint packet, record and check | new format | adapt `50-CHECKPOINT-NYQ-CHECK.py.txt` (`parse_packet`, `render`, `record_problems`) | proven against a real ruling |
| AST floor | own counter | `tests.test_suite_shard_partition.ast_floor` | it is the gate |
| Phase 51 record facts | re-derive | `scripts/suite_shard_tools.py` `V61_EXPECTED_FAILED_IDS` | single source |

## Common Pitfalls

### Pitfall 1: Shard-6 floor overflow
**What goes wrong:** a sixth new `def test_*` in any shard-6 file turns
`test_the_recorded_collected_counts_sum_and_clear_the_ast_floor` red. Only the full suite or the partition
file shows it.
**How to avoid:** at most 5 new functions in shard 6 (N1 uses 1; N2 is in shard 2). Run the partition
test after each test commit.

### Pitfall 2: Line drift or CRLF in VALIDATION edits
**How to avoid:** apply by code. Assert `len(lines)` and `b"\r" not in data` before and after, and diff
the changed-line set against the plan's list.

### Pitfall 3: Node-list files with CR endings
On this machine, Python's `write_text` writes CRLF. pytest then reports every id "not found" and exits 4
(`no tests ran`). This happened in research run1. Write with `newline="\n"` or bytes. Memory notes that
venv 3.12 `read_text` has no `newline=`.

### Pitfall 4: Guard blocks on any machine-wide pytest
Even the literal `-m pytest` inside a process query string triggers the guard's process check. Query with
a pattern such as `py[t]est`.

### Pitfall 5: Treating a flag as settable before the ruling
Under SC1 a file with a residual (49) may be set true only after the ruling exists and is cited. Until
then, `:5` of 49 must not keep claiming compliance while `:91` is unticked. Either tick both or set both
false: SC3 forbids the current mismatch at every commit after the edit.

## Validation Architecture (for 54-VALIDATION.md)

### Test Framework
| Property | Value |
|----------|-------|
| Framework | pytest 8.4.2 on CPython 3.12.10 (`./.venv/Scripts/python.exe`) |
| Config file | `pyproject.toml` (never edited; owns basetemp) plus plugin `tests/aa4_suite_netblock.py` |
| Quick run command | `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock <nodes>` |
| Full suite command | none in this phase (the governed suite is Phase 55). Phase-level run: the committed 54 node list (121 nodes, ~112 s, background) |

### Phase Requirements -> Test Map
| Req ID | Behavior | Test Type | Automated Command | File Exists? |
|--------|----------|-----------|-------------------|-------------|
| KNYQ-01 / SC1 | every row of 48-51 maps or is a ruled residual; flags as ruled | record check | `./.venv/Scripts/python.exe .planning/phases/54-.../54-NYQUIST-CHECK.py.txt` -> `PROBLEMS 0`; `--self-test` | ❌ W0 (54-01) |
| KNYQ-01 / SC1 | N1 (T-49-15 line pins at the 49-02 commit) | unit (git blob) | `... -m pytest ... <file>::test_the_49_02_commit_kept_the_three_cited_store_lines` | ❌ W0 (54-02) |
| KNYQ-01 / SC1 | N2 (Phase 51 record: 6 shards, one commit, the 13) | unit (record) | `... tests/test_suite_shard_six_tools.py::test_the_phase_51_record_holds_six_shards_at_one_commit_and_the_thirteen` | ❌ W0 (54-02) |
| SC1 | added tests are in the partition, floor holds | unit | `tests/test_suite_shard_partition.py::test_every_test_file_is_assigned_to_exactly_one_shard` and `::test_the_recorded_collected_counts_sum_and_clear_the_ast_floor` | ✅ |
| SC1 | lint of edited test files | unit | `tests/test_lint_line_length_regression.py` | ✅ |
| SC2 | 47 N/A record cites the 18 commits and the empty diff | record check plus command | `git diff --quiet 4ef0f890af a066f886d8 -- src/ schemas/ tests/` exits 0; the map check verifies 47-VALIDATION.md's cited ids | ❌ W0 |
| SC3 | no file has `:5 true` with its nyquist box unticked; line counts 84/93/81/108; LF only; cited lines in place | record check | 54-NYQUIST-CHECK no-arg (post_state) | ❌ W0 |
| SC4 | the record equals the packet questions, holds verbatim answers, partial closes only named | record check | `54-CHECKPOINT-NYQ-CHECK.py.txt` -> `PROBLEMS 0`; `--self-test` | ❌ W0 |
| SC4 | the checkpoint itself | manual-only | blocking `checkpoint:human-verify`, orchestrator's own AskUserQuestion | n/a |

### Sampling Rate
- **Per task commit:** the touched test file's new nodes, then the line-length test. For planning-record
  tasks: that plan's check script.
- **Per wave merge:** the partition pair plus the committed 54 node list (background, ~2 min).
- **Phase gate:** all 54 checks `PROBLEMS 0`, the node-list run 0 failed, and line counts and LF re-measured.

### Wave 0 Gaps
- [ ] `54-NYQUIST-CHECK.py.txt` with `--self-test`, `--map`, `--apply`
- [ ] N1 and N2 test functions (no new test file)
- [ ] `54-CHECKPOINT-NYQ-CHECK.py.txt`, `54-CHECKPOINT-NYQ-PACKET.md`
- [ ] Framework install: none

## Security Domain

Records and test-only phase. No ASVS category V2-V6 applies: no auth, session, crypto or input surface is
added. Threats that apply:

| Pattern | STRIDE | Mitigation (must name a check) |
|---------|--------|---------------------|
| Agent-authored ruling recorded as the developer's | Spoofing / Repudiation | `54-CHECKPOINT-NYQ-CHECK.py.txt` (record equals packet; verbatim answer literal; NOT PERFORMED until answered) plus a blocking checkpoint |
| Flag set without evidence (the T-1-19 class) | Tampering | 54-NYQUIST-CHECK no-arg: flags true only where every row maps or is ruled |
| Cited-line drift | Tampering | 54-NYQUIST-CHECK asserts line counts and the cited-line subjects |
| Key-like text in new records | Info disclosure | `tests/test_aa4_suite_credential_sweep.py` |
| Wrong-repo test run | Tampering | the interpreter binding (guard denies bare python) |

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | The D48-08 re-run at HEAD takes 15-30 min | Run status | plan timing only |
| A2 | The HTST-04 substitute list (50:46) covers "each tool fix and each self-evidence plant" | Row map | the row might need more nodes; it would still map, since all exist and pass |
| A3 | MAPPED-S (a substitute node for a scratch command) is acceptable under D54-01 | Row map | if not, 10 rows become gaps; they are testable by naming the same nodes (no new code) |

## Open Questions (RESOLVED -- D54-05; R54-01/02/06)

1. **"Keeps its text at the cited line" against cited lines D54-03 itself changes.** All 9 citations point
   at `:4-6`, the boxes and Approval.
   - The ruled option text (54-DISCUSSION-LOG.md:38) says "line count and every cited line kept". CONTEXT
     expands this to "keeps its text".
   - Recommendation: read it as position and subject kept, and text kept only for cited lines no edit names
     (`:4`, 48:77-82). State this reading in the plan as the agent's reading. If the orchestrator thinks it
     needs a ruling, it is a sub-fork of D54-03, not a re-opening.
2. **Do record-check rows (MAPPED-R, 8 rows) count as "a passing named test"?** CLAUDE.md accepts "a named
   command with its assertion" as an enforcing check. Recommendation: yes, and the map states it. 50:48
   (HXF-01) is the weakest: its run leg cannot be repeated, and only the diagnosis record is checked.
3. **"Red set" clauses** (48:46 "only the F1-F5/F9 nodes go red", 48:49, 49:51, 49:56) describe one-time
   TDD observations at past commits.
   - Recommendation: map them to the in-memory `*_is_load_bearing` tests, which prove at HEAD what the red
     set proved then: placement-rule, moved-site, verify-input and package-content load-bearing tests, all
     PASSED in run2.
   - Otherwise list them as residuals in the per-file question.
4. **Command-cell edits for MAPPED-S rows.** D54-03 names status cells, boxes, flags and Approval, not the
   command cell. Recommendation: leave command cells unchanged and let the map carry the substitute ids.
   Only N1 and N2's rows gain a test name, as D54-02 requires.

## Environment Availability

| Dependency | Required By | Available | Version | Fallback |
|------------|------------|-----------|---------|----------|
| venv interpreter | all runs | ✓ | CPython 3.12.10 / pytest 8.4.2 (per VALIDATION headers; runs succeeded) | -- |
| git | evidence, N1 | ✓ | -- | -- |
| Git Bash | commands | flaky (`exit 5 ... add_item ... errno 1`, 7 times in research, nothing ran) | -- | retry |
| powershell | process query | ✓ | -- | -- |

## Sources

### Primary (HIGH, measured in this session)
- The four VALIDATION files (raw bytes); `50-NYQUIST-MAP.md`, `50-CHECKPOINT-NYQ*.md`, both `.py.txt`
  checks; the 48/49/50 SUMMARY files for test names; `tests/` grep (def counts); `tests/test_suite_shard_partition.py:156-195`;
  `tests/suite_shards.json`; `.planning/suite-runtime/SUITE-MEASURE-PHASE-51.json`; git log/diff for 47.
- Scratch: `rowmap.py`, `floors.py`, `nodes_lf.txt`, `run2.txt`, `collect.txt` under
  `C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206\da116460-eb6d-4d13-9716-ffd91aea5d61\scratchpad\p54\`.

## Metadata

**Confidence breakdown:** row map HIGH (every node exists and passed), except 50:46 (MEDIUM); edit plan
HIGH; hazard figures HIGH; residual shape HIGH (read from the precedent files).
**Research date:** 2026-11-18. **Valid until:** the next commit touching `tests/` or the four files.
