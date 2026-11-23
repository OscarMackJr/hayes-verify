---
phase: 62
slug: translation-dispatch-rule-ems-v2-run-records-builder-2-0-3-records-file
status: draft
nyquist_compliant: false
wave_0_complete: false
created: 2026-11-22
---

# Phase 62 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution.
> Derived from 62-RESEARCH.md § Validation Architecture and the rulings R62-01..03 (62-RULINGS-PLAN.md).

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest (venv `./.venv/Scripts/python.exe` only, never bare `python`), plus a stdlib dispatch-check script under `.planning/` |
| **Config file** | `pyproject.toml` (`testpaths = ["tests"]`, `addopts = "--basetemp=.pytest-temp"`, ruff `line-length = 100`) |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_ems_v2_run_records.py tests/test_ems_v2_run_records_purity.py` |
| **Full suite command** | not run in Phase 62 (start ruling Q12: once, at Phase 64). Phase end runs the WREG-01 targeted set (Run A + Run B) in the background |
| **Estimated runtime** | quick run ~30 s; Run A + Run B several minutes (background) |

---

## Sampling Rate

- **After every task commit:** the quick run command, plus `ruff check` on only the files the task edited (never repo-wide, never `--fix`) and `tests/test_lint_line_length_regression.py`.
- **After every plan wave:** the Run B subset the wave could affect (`test_ems_v2_decision_reader_purity.py`, `test_suite_shard_partition.py`, `test_lint_line_length_regression.py`, `test_demo3_seam_isolation.py`, `test_run_service_entry_gates.py`), after the builder commit.
- **Phase gate:** Run A and Run B in the background, compared node by node with the committed baseline; dispatch check `--end HEAD` and `--self-test`; the WREG-01 `git diff --quiet` command. Every outcome change against the baseline goes to the developer per test. The one expected change is the R62-02 widening of `test_no_other_src_module_names_the_decision_reader`, which must stay green.
- **Max feedback latency:** ~30 s per task.

---

## Per-Task Verification Map

To be filled by the planner with task IDs. Requirement-level map:

| Requirement | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|-------------|-----------------|-----------|-------------------|-------------|--------|
| WGOV-01 | every v6.5 plan has a permitted-paths section; every existing-file path in it lies in the seam (incl. R62-01 shard rows, R62-03 six test files, R62-02 not-wired gate) | script + self-test | `./.venv/Scripts/python.exe -B .planning/phases/62-.../62-DISPATCH-CHECK.py.txt --end HEAD` (exit 0, `PROBLEMS 0`); `... --self-test` | ❌ W0 | ⬜ pending |
| WGOV-01 | WREG-01 baseline committed before the first non-`.planning/` add | script leg | same command | ❌ W0 | ⬜ pending |
| WBLD-01 | closed 8-key record, `EMS_AUTHORITY` stamp, `RESOLVED_APPLICABLE` only for APPLICABLE, 2.0.3 citation triple, fixed `resolution_basis` keys | unit | quick run, `tests/test_ems_v2_run_records.py` | ❌ W0 | ⬜ pending |
| WBLD-01 (SC2) | non-APPLICABLE refuses and writes nothing; load-bearing in-memory leg | unit | `test_a_non_applicable_decision_never_yields_resolved_applicable`, `test_the_non_applicable_refusal_is_load_bearing` | ❌ W0 | ⬜ pending |
| WBLD-01 (SC4) | builder pure bytes-in: import closure allowlisted, no env/process/network names; load-bearing legs | unit | `tests/test_ems_v2_run_records_purity.py` | ❌ W0 | ⬜ pending |
| WREC-01 (D62-03) | staged `ems_v2_` file == fresh derivation byte for byte; 21 ids == `APPROVED_CONTROL_IDS`; Gate 1 accepts | unit | `test_the_staged_records_equal_a_fresh_derivation` | ❌ W0 | ⬜ pending |
| WREC-01 (D62-03) | live v1 records file untouched in 62 | git + existing | `git diff --quiet f46c390cc9 -- docs/run_service/PINNED_APPLICABILITY_RECORDS.json`; `tests/test_run_service_applicability_pin.py` | ✅ | ⬜ pending |
| WREG-01 | 45 pinned files, `demo1a_*`/`demo1b_*`, profile, `.gitignore` unchanged; pins test passes | git + existing | `git diff --quiet <base> -- <paths>`; `tests/test_run_service_pins.py` | ✅ | ⬜ pending |
| R62-01 | shard manifest changed only by sorted shard-3 row inserts for new `tests/test_ems_v2_*.py` | pytest + script | `tests/test_suite_shard_partition.py`, `tests/test_suite_shard_completeness.py`, dispatch-check manifest leg | ✅ / ❌ W0 | ⬜ pending |
| R62-02 | not-wired gate widened to an exact two-element list; its load-bearing test still red on a planted third importer | existing (edited) | `tests/test_ems_v2_decision_reader_purity.py` | ✅ | ⬜ pending |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [ ] `.planning/v6.5-DISPATCH-RULE.md` and `62-DISPATCH-CHECK.py.txt` (adapted from `59-DISPATCH-CHECK.py.txt`; manifest leg strips only rows added after the base)
- [ ] WREG-01 baseline run record plus a v6.5 copy of the compare script, committed before the first source edit
- [ ] `tests/test_ems_v2_run_records.py`, `tests/test_ems_v2_run_records_purity.py`, each with its shard-3 row (R62-01)

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| Any WREG-01 outcome change against the baseline is ruled per test | WREG-01 | developer ruling (D62-05); never agent-decided | orchestrator lists each changed node and asks the developer via its own `AskUserQuestion` |

---

## Validation Sign-Off

- [ ] All tasks have `<automated>` verify or Wave 0 dependencies
- [ ] Sampling continuity: no 3 consecutive tasks without automated verify
- [ ] Wave 0 covers all MISSING references
- [ ] No watch-mode flags
- [ ] Feedback latency < 30s
- [ ] `nyquist_compliant: true` set in frontmatter

**Approval:** pending
