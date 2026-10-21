---
phase: 43
slug: terminal-records-the-run-entry
status: draft
nyquist_compliant: false
wave_0_complete: false
created: 2026-10-20
---

# Phase 43 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution.
> Derived from 43-RESEARCH.md § Validation Architecture, under rulings R43-01..R43-13
> (43-RULINGS-RESEARCH.md). Test names are the researcher's recommendations; the plans fix them.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest 8.4.2 |
| **Config file** | `pyproject.toml` `[tool.pytest.ini_options]` (`addopts = "--basetemp=.pytest-temp"`, ignored by `.gitignore:9`) |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q --tb=short -p tests.aa4_suite_netblock tests/test_run_service_terminal.py tests/test_run_service_terminal_gates.py` |
| **Phase subset command** | `./.venv/Scripts/python.exe -m pytest -q --tb=short -p tests.aa4_suite_netblock tests/test_run_service_*.py tests/test_demo1a_profile_boundaries.py tests/test_lint_line_length_regression.py` (background; one pytest process at a time) |
| **Full suite command** | Not run by plans: six serial shards, ~49-60 min each (~5.5 h), background only; a separate developer decision |
| **Estimated runtime** | quick ~seconds; pinned-records re-resolution ~62 s; DEMO-0 files ~77 min |

---

## Sampling Rate

- **After every task commit:** the task's own new test file plus the gate file it touches; background if over 1 min.
- **After every module commit:** the phase subset, including `tests/test_demo1a_profile_boundaries.py` (tripwire) and `tests/test_lint_line_length_regression.py`.
- **After every plan wave:** the phase subset plus `tests/test_run_service_pins.py`; in the final plan, every `tests/test_demo0_*.py` in the background.
- **Before `/gsd-verify-work`:** phase subset green; DEMO-0 green except `EXPECTED_FAILED_IDS`; `git diff --quiet -- pyproject.toml` exits 0.
- **Max feedback latency:** 600 s per foreground command (executor watchdog); anything longer is backgrounded.

---

## Per-Requirement Verification Map

| Requirement | Behavior | Test Type | Automated Command (prefix `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock`) | File Exists | Status |
|-------------|----------|-----------|------------------------------------------------|-------------|--------|
| SVC-02 | exactly one `-m` command among `run_service_*` | unit (AST) | `tests/test_run_service_entry_gates.py -k one_m_command` | ❌ W0 | ⬜ pending |
| SVC-02 | stdout is one JSON object, closed envelope key set, every exit path (R43-06, no schema file) | unit | `tests/test_run_service_entry.py -k envelope` | ❌ W0 | ⬜ pending |
| SVC-02 | `-h` / unreadable `--request`/`--authorization` → exit 35, nothing written (R43-07) | unit | `tests/test_run_service_entry.py -k arguments_refused` | ❌ W0 | ⬜ pending |
| SVC-02 | closure is network-free (no listener) | existing sweep | `tests/test_run_service_gates.py::test_every_run_service_module_closure_is_network_free` | ✅ | ⬜ pending |
| SVC-02 / SC5 | closure reads no environment variable (AST + runtime recording mapping, incl. argparse `COLUMNS`/`LINES`); `__file__` reads equal the pinned set | unit | `tests/test_run_service_entry_gates.py -k environment` | ❌ W0 | ⬜ pending |
| SVC-02 / SC5 | `pyproject.toml` byte-unchanged | command | `git -C C:/temp/standars/hayes-verify diff --quiet -- pyproject.toml` exits 0 | ✅ | ⬜ pending |
| SVC-02 | exit table 30-35 disjoint from every other `EXIT_*` | unit (AST) | `tests/test_run_service_entry_gates.py -k disjoint` | ❌ W0 | ⬜ pending |
| TERM-01 | every post-acceptance stop seals exactly once; pre-run refusals leave zero run dirs and one journal entry (32) or nothing (33-35) (R43-11) | integration | `tests/test_run_service_entry.py -k every_stop_path` | ❌ W0 | ⬜ pending |
| TERM-01 | second seal refused | integration | `tests/test_run_service_entry.py -k second_seal` | ❌ W0 | ⬜ pending |
| TERM-01 | planted path exiting without sealing is caught (in-memory disarm) | load-bearing | `tests/test_run_service_entry.py -k sealing_check_is_load_bearing` | ❌ W0 | ⬜ pending |
| TERM-01 | uncoded exception after CONSUMED seals FAILED, `cause_code` null (R43-04) | integration | `tests/test_run_service_entry.py -k raised_unexpectedly` | ❌ W0 | ⬜ pending |
| TERM-02 | 21 rows from the profile; 20/22/reordered rejected by schema and validator | unit | `tests/test_run_service_terminal.py -k rows` | ❌ W0 | ⬜ pending |
| TERM-02 | not-evaluated state ∉ evaluator outcomes | unit | `tests/test_run_service_terminal.py -k outside_the_outcomes` | ❌ W0 | ⬜ pending |
| TERM-03 | BLOCKED vs FAILED differ by field; each has `reason_code` + `stopped_at` | unit + integration | `tests/test_run_service_terminal.py -k stopped_at` | ❌ W0 | ⬜ pending |
| TERM-03 | missing-source: three tests per R43-02 (run() rows non-null condition, no PASS/FAIL; pure builder over stand-in; dropped class FAILED `FIXTURE_MANIFEST_UNUSABLE`) | integration + unit | `tests/test_run_service_entry.py -k missing_source` / `tests/test_run_service_terminal.py -k missing_source` | ❌ W0 | ⬜ pending |
| TERM-03 | code table complete, not success-shaped (new codes only), no collisions | unit | `tests/test_run_service_terminal.py -k code_table` | ❌ W0 | ⬜ pending |
| TERM-03 / R43-05 | terminal ⇔ final event cross-check | integration | `tests/test_run_service_replay.py -k cross_check` | ❌ W0 | ⬜ pending |
| TERM-04 | replay byte-for-byte; package vs `docs/demo3/FIXTURE_RUN_PACKAGE.json`, terminal vs new golden (R43-09, R43-12) | integration | `tests/test_run_service_replay.py` | ❌ W0 | ⬜ pending |
| TERM-04 | planted score/compliance field rejected | unit | `tests/test_run_service_terminal.py -k planted_field` | ❌ W0 | ⬜ pending |
| D43-04 | pinned applicability records sha == constant; re-resolution byte-equal | integration | `tests/test_run_service_applicability_pin.py` | ❌ W0 | ⬜ pending |
| D43-15 | terminal closure pure; tripwire 56→57→58 | unit / existing | `tests/test_run_service_terminal_gates.py`, `tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set` | ❌ W0 / ✅ | ⬜ pending |
| D41-15 | certified set byte-unchanged | existing | `tests/test_run_service_pins.py` | ✅ | ⬜ pending |
| discovery | no DEMO-0 reclassification from new module names | existing | every `tests/test_demo0_*.py`, background | ✅ | ⬜ pending |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [ ] `tests/test_run_service_terminal.py`, `tests/test_run_service_terminal_gates.py` (43-02)
- [ ] `tests/test_run_service_applicability_pin.py` (43-03)
- [ ] `tests/test_run_service_entry.py`, `tests/test_run_service_entry_gates.py` (43-04)
- [ ] `tests/test_run_service_replay.py` (43-05)
- [ ] For each new test file: a shard-6 row in `tests/suite_shards.json` and an entry in `tests/suite_estimates.json` (D40-12)
- [ ] No framework install needed.

---

## Manual-Only Verifications

All phase behaviors have automated verification.

---

## Validation Sign-Off

- [ ] All tasks have `<automated>` verify or Wave 0 dependencies
- [ ] Sampling continuity: no 3 consecutive tasks without automated verify
- [ ] Wave 0 covers all MISSING references
- [ ] No watch-mode flags
- [ ] Feedback latency < 600s (foreground)
- [ ] `nyquist_compliant: true` set in frontmatter

**Approval:** pending
