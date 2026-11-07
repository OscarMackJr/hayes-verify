---
phase: 43
slug: terminal-records-the-run-entry
status: draft
nyquist_compliant: true
wave_0_complete: false
created: 2026-10-20
---

# Phase 43 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution.
> Derived from 43-RESEARCH.md § Validation Architecture under rulings R43-01..R43-14
> (43-RULINGS-RESEARCH.md, 43-RULINGS-COMMAND.md). Test names and files are the ones the six plans
> 43-01..43-06 create; every task of every plan has an `<automated>` verify command.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest 8.4.2 |
| **Config file** | `pyproject.toml` `[tool.pytest.ini_options]` (`addopts = "--basetemp=.pytest-temp"`, ignored by `.gitignore:9`) |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q --tb=short -p tests.aa4_suite_netblock tests/test_run_service_terminal.py tests/test_run_service_terminal_gates.py` |
| **Phase subset command** | `./.venv/Scripts/python.exe -m pytest -q --tb=short -p tests.aa4_suite_netblock tests/test_run_service_*.py tests/test_demo1a_profile_boundaries.py tests/test_lint_line_length_regression.py` (background; one pytest process at a time) |
| **Full suite command** | Not run by plans: six serial shards, ~49-60 min each (~5.5 h), background only; a separate developer decision |
| **Estimated runtime** | quick ~seconds; pinned-records re-resolution ~62 s; each DEMO-0 sweep ~77 min |

---

## Sampling Rate

- **After every task commit:** the task's own new test file plus the gate file it touches; background if over 1 min.
- **After every src-changing plan (43-01, 43-02, 43-04, 43-05, 43-06):** the phase subset, then every `tests/test_demo0_*.py` in the background, read against `EXPECTED_FAILED_IDS` before the next plan starts (the sweep runs directly after the src commit, a stated deviation from 43-CONTEXT.md § Traps; an unexpected id is a developer stop attributed to that plan).
- **Before `/gsd-verify-work`:** phase subset green; the final DEMO-0 sweep (43-06 Task 2) green except `EXPECTED_FAILED_IDS`; `git diff --quiet -- pyproject.toml` exits 0.
- **Max feedback latency:** 600 s per foreground command (executor watchdog); anything longer is backgrounded.

---

## Per-Requirement Verification Map

Command prefix: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock`.

| Requirement | Behavior | Test (file::name) | Plan | Status |
|-------------|----------|-------------------|------|--------|
| SVC-02 | exactly one `-m` command among `run_service_*` | `tests/test_run_service_command.py::test_the_command_is_the_one_m_command_of_the_service` | 43-06 | ✅ green |
| SVC-02 | one JSON envelope, closed key set, every exit path (R43-06, no schema file) | `tests/test_run_service_command.py::test_every_command_outcome_prints_one_json_envelope`; `tests/test_run_service_entry.py::test_the_envelope_carries_codes_only` | 43-06, 43-04 | ✅ green |
| SVC-02 | `-h`, bad flags, unreadable `--request`/`--authorization` → exit 35, nothing written (R43-07, R43-14) | `tests/test_run_service_command.py::test_the_command_refuses_bad_arguments_with_exit_35_and_writes_nothing`, `::test_a_null_authorization_is_journaled_with_exit_32` | 43-06 | ✅ green |
| SVC-02 | pinned applicability file checked before submission, exit 34 (D43-04) | `tests/test_run_service_command.py::test_the_pinned_applicability_file_is_checked_before_submission`, `::test_every_pinned_file_check_has_exactly_one_leg`; `tests/test_run_service_applicability_pin.py` (4 tests) | 43-06, 43-03 | ✅ green |
| SVC-02 / SC5 | closure network-free, no `subprocess` | `tests/test_run_service_gates.py::test_every_run_service_module_closure_is_network_free` (exists); `tests/test_run_service_entry_gates.py::test_the_entry_closure_reaches_no_process_and_no_network` | 43-04 | ✅ green |
| SVC-02 / SC5 | no environment-variable read: static closure walk, runtime recorder (zero reads, R43-14), no argparse/gettext | `tests/test_run_service_entry_gates.py::test_the_entry_closure_reads_no_environment_variable`, `::test_the_env_read_gate_fires_on_planted_modules`; `tests/test_run_service_command.py::test_the_command_reads_no_environment_variable_at_run_time`, `::test_the_entry_closure_holds_no_argument_parser_library` | 43-04, 43-06 | ✅ green |
| SVC-02 / SC5 | `pyproject.toml` byte-unchanged | `git -C C:/temp/standars/hayes-verify diff --quiet -- pyproject.toml` exits 0 | 43-06 Task 2 | ⬜ pending |
| SVC-02 | exit table 30-35 disjoint from every other `EXIT_*` | `tests/test_run_service_entry_gates.py::test_the_entry_exit_codes_are_disjoint_from_every_other_module`; `tests/test_run_service_entry.py::test_the_exit_code_table_is_the_ruled_one` | 43-04 | ✅ green |
| TERM-01 | write-once sealed files in the store (R43-01) | `tests/test_run_service_store_sealed.py::test_a_sealed_file_is_written_once` and 9 more | 43-01 | ✅ green |
| TERM-01 | every stop path seals exactly once; pre-run refusals leave one journal entry or nothing (R43-11) | `tests/test_run_service_entry.py::test_every_stop_path_seals_exactly_once` (12 cases) | 43-04 | ✅ green |
| TERM-01 | second seal refused | `tests/test_run_service_entry.py::test_a_second_seal_is_refused` | 43-04 | ✅ green |
| TERM-01 | planted path exiting without sealing is caught (in-memory disarm) | `tests/test_run_service_entry.py::test_the_sealing_check_is_load_bearing` | 43-04 | ✅ green |
| TERM-01 | uncoded exception after CONSUMED seals FAILED; before CONSUMED and BaseException propagate; store refusal while sealing is exit 33 (R43-04) | `tests/test_run_service_entry.py::test_every_stop_path_seals_exactly_once` (raised case), `::test_an_exception_before_consumption_is_not_caught`, `::test_a_base_exception_after_consumption_is_not_caught`, `::test_a_store_refusal_while_sealing_reaches_exit_33` | 43-04 | ✅ green |
| TERM-01 / R43-05 | terminal ⇔ final event cross-check | `tests/test_run_service_terminal.py::test_seal_problems_cross_checks_the_record_and_its_final_event`; `tests/test_run_service_replay.py::test_replay_reads_the_cross_check` | 43-02, 43-05 | ✅ green |
| TERM-02 | 21 rows from the profile; 20/22/reordered rejected by schema and validator | `tests/test_run_service_terminal.py::test_the_rows_follow_the_profile_and_number_exactly_21` | 43-02 | ✅ green |
| TERM-02 | not-evaluated state ∉ evaluator outcomes | `tests/test_run_service_terminal.py::test_the_accounting_states_are_outside_the_outcomes` | 43-02 | ✅ green |
| TERM-02 | schema closedness reaches the row nodes (finding 7) | `tests/test_run_service_terminal.py::test_the_closedness_helpers_see_every_row_node` | 43-02 | ✅ green |
| TERM-03 | BLOCKED vs FAILED differ by field; each has `reason_code` + `stopped_at` | `tests/test_run_service_terminal.py::test_blocked_and_failed_differ_by_a_field_and_carry_reason_and_stopped_at`; `tests/test_run_service_entry.py::test_stopped_at_is_derived_from_the_event_log` | 43-02, 43-04 | ✅ green |
| TERM-03 | missing source: R43-02 (i) run, (ii) pure builder over stand-in, (iii) dropped class | `tests/test_run_service_entry_sources.py::test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate`, `::test_a_dropped_supplied_class_fails_with_its_demo3_cause`; `tests/test_run_service_terminal.py::test_a_missing_source_is_copied_untouched_from_a_stand_in_artifact` | 43-05, 43-02 | ✅ green |
| TERM-03 | code table complete, not success-shaped, no collisions | `tests/test_run_service_terminal.py::test_the_code_table_is_complete_and_shaped`; `tests/test_run_service_entry_gates.py::test_every_stop_code_the_entry_seals_is_in_the_table` | 43-02, 43-04 | ✅ green |
| TERM-04 | manifest binds the corpus digest (D43-02) | `tests/test_run_service_store_sealed.py::test_the_manifest_binds_the_injected_fixture_corpus_digest`, `::test_an_opened_run_binds_the_corpus_digest_in_its_manifest` | 43-01 | ✅ green |
| TERM-04 | replay byte for byte against `docs/demo3/FIXTURE_RUN_PACKAGE.json` and the new terminal golden; BLOCKED/FAILED replay the record only with re-derived stops (R43-09, R43-12) | `tests/test_run_service_replay.py` (6 tests) | 43-05 | ✅ green |
| TERM-04 | planted score/compliance field rejected | `tests/test_run_service_terminal.py::test_a_planted_score_field_is_rejected` | 43-02 | ✅ green |
| D43-09 | AA4 sealed-record schema rejects the terminal kind | `tests/test_run_service_terminal.py::test_the_aa4_sealed_record_schema_rejects_the_terminal_kind` | 43-02 | ✅ green |
| D43-15 | terminal closure pure; entry gates; tripwire 56→57→58 | `tests/test_run_service_terminal_gates.py` (8), `tests/test_run_service_entry_gates.py` (12), `tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set` | 43-02, 43-04 | ✅ green |
| D41-15 | certified set byte-unchanged | `tests/test_run_service_pins.py` (exists) | all | ✅ green |
| discovery | no DEMO-0 reclassification | every `tests/test_demo0_*.py`, background, after each src-changing plan | 43-01, 43-02, 43-04, 43-05, 43-06 | ⬜ pending |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

Each new test file is created by the plan that owns its code; none exists yet.

- [x] `tests/test_run_service_store_sealed.py` (43-01)
- [x] `tests/test_run_service_terminal.py`, `tests/test_run_service_terminal_gates.py` (43-02)
- [x] `tests/test_run_service_applicability_pin.py` (43-03)
- [x] `tests/test_run_service_entry.py`, `tests/test_run_service_entry_gates.py` (43-04)
- [x] `tests/test_run_service_entry_sources.py`, `tests/test_run_service_replay.py` (43-05)
- [x] `tests/test_run_service_command.py` (43-06)
- [ ] For each new test file: a shard-6 row in `tests/suite_shards.json` and an entry in `tests/suite_estimates.json` (D40-12)
- [ ] No framework install needed.

---

## Manual-Only Verifications

None. The one human decision of the phase (the argument parser, R43-14) was ruled during planning and is committed at `9b9a8e6bb9`; no checkpoint remains in the plans.

---

## Validation Sign-Off

- [x] All tasks have `<automated>` verify or Wave 0 dependencies
- [x] Sampling continuity: no 3 consecutive tasks without automated verify
- [ ] Wave 0 covers all MISSING references (set when the files exist)
- [x] No watch-mode flags
- [x] Feedback latency < 600s (foreground)
- [x] `nyquist_compliant: true` set in frontmatter

**Approval:** residual outcome in 50-CHECKPOINT-NYQ.md (NYQ 43): Accept as ruled residuals
