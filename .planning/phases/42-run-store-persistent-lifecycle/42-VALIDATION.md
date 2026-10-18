---
phase: 42
slug: run-store-persistent-lifecycle
status: draft
nyquist_compliant: false
wave_0_complete: false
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
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_run_service_chain.py tests/test_run_service_chain_gates.py tests/test_run_service_store.py tests/test_run_service_store_gates.py` |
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

Filled in by the planner and executor from the plans. The requirement → test map is in 42-RESEARCH.md § Validation Architecture.

| Requirement / SC | Named test | File |
|------------------|-----------|------|
| LIFE-02 / SC1 | `test_a_second_manifest_write_is_refused_and_the_first_is_unchanged` | `tests/test_run_service_store.py` |
| LIFE-03 / SC2 | `test_verify_chain_reports_each_planted_defect_with_its_own_code` (middle-event plants, per R42-04) | `tests/test_run_service_chain.py` |
| LIFE-04 / SC3 | `test_store_root_refusals_on_every_spelling`, `test_a_store_test_run_leaves_no_new_file_in_the_repository`, `test_the_store_offers_no_delete_and_no_overwrite` (one gated unlink site, per R42-01) | `tests/test_run_service_store.py`, `tests/test_run_service_store_gates.py` |
| LIFE-05 / SC4 | `test_each_refusal_stage_appends_one_journal_entry_and_no_run`, `test_a_past_journal_entry_cannot_be_rewritten` | `tests/test_run_service_store.py` |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [ ] `tests/test_run_service_chain.py`: LIFE-02/03/05 pure behaviour and schema agreement
- [ ] `tests/test_run_service_chain_gates.py`: D42-08 closure, D42-13 clock, token sweeps
- [ ] `tests/test_run_service_store.py`: LIFE-02/04/05 impure behaviour, SC3 no-new-file
- [ ] `tests/test_run_service_store_gates.py`: SC3 AST no-delete/no-overwrite, in the R42-01 shape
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
- [ ] `nyquist_compliant: true` set in frontmatter

**Approval:** pending
