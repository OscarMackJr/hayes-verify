---
phase: 42
slug: run-store-persistent-lifecycle
status: draft
nyquist_compliant: true
wave_0_complete: true
created: 2026-10-18
---

# Phase 42 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution.
> Source: 42-RESEARCH.md § Validation Architecture, with the R42-01..05 rulings (42-RULINGS-RESEARCH.md) applied.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest (venv `./.venv/Scripts/python.exe`), plugin `-p tests.aa4_suite_netblock` |
| **Config file** | `pyproject.toml` `[tool.pytest.ini_options]` (owns `--basetemp=.pytest-temp`; never pass your own) |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_run_service_chain.py tests/test_run_service_chain_gates.py tests/test_run_service_store.py tests/test_run_service_store_gates.py tests/test_run_service_store_records.py tests/test_run_service_store_journal.py` (pass only the files that exist at that point in the wave order) |
| **Full suite command** | Orchestrator only: the governed six-shard run (about 5.5 h). Never run by a planner or executor |
| **Estimated runtime** | about 10-20 seconds for the quick run |

---

## Sampling Rate

- **After every task commit:** the quick run command, plus `tests/test_run_service_gates.py tests/test_run_service_request_gates.py tests/test_demo1a_profile_boundaries.py`
- **After every plan wave:** in the background, all `tests/test_run_service_*.py`, `tests/test_demo1a_profile_boundaries.py`, `tests/test_suite_shard_partition.py`, `tests/test_suite_shard_six_tools.py`, `tests/test_demo1b_consumption_record.py` and `tests/test_demo3_fixture_run_seal.py`. After the commit, `tests/test_demo3_debt_suite_measurement.py::test_the_manifest_untracked_files_are_pinned` and `tests/test_lint_line_length_regression.py`
- **Phase gate:** all `tests/test_demo0_*.py` in the background (about 77 min; fails only on `EXPECTED_FAILED_IDS`), then the orchestrator's governed six-shard run before `/gsd-verify-work`
- **Max feedback latency:** about 60 seconds per task

---

## Per-Task Verification Map

This map follows the plans after revision 1. The research's original map (42-RESEARCH.md § Validation Architecture) put every store test in one file; the plans split them across four.

| Requirement / SC | Plan / Task | Named tests | File |
|------------------|-------------|-------------|------|
| LIFE-02 / SC1 | 42-03 T1; 42-01 T3 | `test_a_second_manifest_write_is_refused_and_the_first_is_unchanged`; content half `test_the_manifest_binds_every_ruled_input`, `test_the_manifest_builder_agrees_with_its_schema` | `tests/test_run_service_store_records.py`; `tests/test_run_service_chain.py` |
| LIFE-03 / SC2 | 42-01 T3; 42-03 T1 | `test_verify_chain_reports_each_planted_defect_with_its_own_code` (middle-event plants, R42-04), `test_the_tail_limit_of_the_chain_is_pinned`; store side `test_append_refuses_a_broken_log_and_a_taken_sequence`, `test_each_append_check_is_load_bearing`, `test_append_extends_the_chain_and_refuses_an_illegal_step` | `tests/test_run_service_chain.py`; `tests/test_run_service_store_records.py` |
| LIFE-04 / SC3 | 42-02 T3; 42-02 T2 | `test_the_roots_are_required_keyword_arguments`, `test_store_root_refusals_on_every_spelling`, `test_store_root_refusals_against_the_real_repository_root`, `test_junction_relative_and_share_spellings_are_refused_against_the_real_root`, `test_a_share_spelling_of_a_protected_tree_is_refused`, `test_a_store_test_run_leaves_no_new_file_in_the_repository` (negative control `test_the_repository_listing_reports_a_planted_file`), `test_the_link_teardown_removes_every_registered_link_and_only_the_link`; gates `test_the_store_offers_no_delete_and_no_overwrite`, `test_the_no_delete_gate_fires_on_planted_modules`, `test_the_no_delete_gate_passes_a_clean_synthetic_store` (R42-01) | `tests/test_run_service_store.py`; `tests/test_run_service_store_gates.py` |
| LIFE-05 / SC4 | 42-03 T2 | `test_each_refusal_stage_appends_one_journal_entry_and_no_run`, `test_a_refusal_consumes_no_authorization`, `test_a_past_journal_entry_cannot_be_rewritten`, `test_verify_journal_reports_each_planted_defect` | `tests/test_run_service_store_journal.py` |
| D42-08 / D42-13 gates | 42-01 T2; 42-02 T2 | chain: `test_the_chain_closure_is_exactly_the_declared_set`, `test_the_chain_first_party_imports_are_exactly_the_allowlist`, `test_the_exact_set_check_fires_on_planted_impure_modules`, `test_the_chain_module_is_in_the_network_sweep`, `test_the_chain_module_reads_no_clock`; store: `test_the_store_closure_is_exactly_the_declared_set`, `test_the_store_first_party_imports_are_exactly_the_allowlist`, `test_the_closure_checks_fire_on_planted_modules`, `test_the_store_module_is_in_the_network_sweep`, `test_the_store_module_reads_no_clock`, `test_the_store_discovers_no_root_from_file_cwd_or_environment` | `tests/test_run_service_chain_gates.py`; `tests/test_run_service_store_gates.py` |
| D42-09 tripwire | 42-01 T1 (54→55); 42-02 T1 (55→56) | `test_the_module_scope_figures_are_the_measured_set` | `tests/test_demo1a_profile_boundaries.py` (ruled edit) |

DEMO-0 sweeps (every `tests/test_demo0_*.py`, in the background): 42-01 T3 run (b), 42-02 T3 run (b), and the 42-03 T3 phase gate.

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [x] `tests/test_run_service_chain_gates.py` (42-01 T2): D42-08 closure, D42-13 clock, token sweeps
- [x] `tests/test_run_service_chain.py` (42-01 T3): LIFE-02/03 pure behaviour and schema agreement
- [x] `tests/test_run_service_store_gates.py` (42-02 T2): SC3 AST no-delete/no-overwrite in the R42-01 shape, closure and clock gates
- [x] `tests/test_run_service_store.py` (42-02 T3): LIFE-04 root refusals, link teardown, SC3 no-new-file
- [x] `tests/test_run_service_store_records.py` (42-03 T1): SC1 write-once manifest, acceptance order, append guards
- [x] `tests/test_run_service_store_journal.py` (42-03 T2): LIFE-05 / SC4 journal
- [ ] Shard-6 entries and estimates for each new file (D40-12)

No framework install is needed.

---

## Manual-Only Verifications

All phase behaviours are verified automatically.

---

## Validation Sign-Off

- [ ] All tasks have `<automated>` verify or Wave 0 dependencies
- [ ] Sampling continuity: no 3 consecutive tasks without automated verify
- [ ] Wave 0 covers all MISSING references
- [ ] No watch-mode flags
- [ ] Feedback latency < 60s
- [x] `nyquist_compliant: true` set in frontmatter

**Approval:** Nyquist-compliant (50-NYQUIST-MAP.md)
