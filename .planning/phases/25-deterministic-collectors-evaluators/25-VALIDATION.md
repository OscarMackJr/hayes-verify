---
phase: 25
slug: deterministic-collectors-evaluators
status: approved
nyquist_compliant: true
wave_0_complete: false
created: 2026-09-22
---

# Phase 25 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution.
> Derived from `25-RESEARCH.md` § Validation Architecture. Every command uses the bound interpreter
> (`./.venv/Scripts/python.exe`, CLAUDE.md T-1-28). Never pass `--basetemp`.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest 8.4.2 |
| **Config file** | `pyproject.toml` (fixed basetemp — do not override) |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_control_collectors.py tests/test_demo1a_control_evaluators.py tests/test_demo1a_phase_governance.py` |
| **Full suite command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_*.py` (1287 collected at `4e20d169b8`; ~2095s) and `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_*.py tests/test_portfolio_enforced_claim_gate.py` (1133; ~2131s) |
| **Estimated runtime** | quick: < 60s; each full suite: ~35 min — run in the background |

---

## Sampling Rate

- **After every task commit:** quick run command.
- **After each new `src/` module (collectors plan, evaluators plan):** both full suites, backgrounded.
- **Before `/gsd-verify-work`:** both full suites green; `tests/test_lint_line_length_regression.py`
  unchanged (arrivals list stays at three); credential sweep
  `tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository` green;
  `git status --porcelain | wc -l` reads 265.
- **Max feedback latency:** 60 seconds (quick run).

---

## Per-Task Verification Map

Requirement-level map; the planner binds each row to task IDs in the PLAN files.

| Requirement / Decision | Behavior | Test Type | Automated Command | File Exists | Status |
|------------------------|----------|-----------|-------------------|-------------|--------|
| EVALUATE-01 / D25-04 | Evidence only through the seam; import set allowlisted, RED on a planted stray import | import-closure | `pytest tests/test_demo1a_control_collectors.py -k import` | planned | ⬜ pending |
| EVALUATE-01 / D25-02 | Binding table equals the approved profile; unknown `control_id` is a governed stop | unit | `pytest tests/test_demo1a_control_collectors.py -k binding` | planned | ⬜ pending |
| EVALUATE-02 / D25-01 | MISSING / UNSUPPORTED / CONFLICTING / INSUFFICIENT each produce their own condition code; precedence fixture | unit | `pytest tests/test_demo1a_control_evaluators.py -k "missing or unsupported or conflicting or insufficient or precedence"` | planned | ⬜ pending |
| EVALUATE-02 / D25-06 | `test_no_governed_outcome_raises_uncaught` over every `_defective_` case; ≥5 RED observations recorded | unit + record | `pytest tests/test_demo1a_control_evaluators.py -k no_governed_outcome_raises_uncaught` | planned | ⬜ pending |
| EVALUATE-03 / D25-07 | Results validate against the frozen `control_result` schema; citations + condition codes present; byte-identical canonical JSON over two runs (unsorted RED leg) | unit + schema | `pytest tests/test_demo1a_control_evaluators.py -k "shape or rationale or determinism"` | planned | ⬜ pending |
| D25-05 | 21 controls, 21 stops, 0 resolved, 0 evaluators invoked, `NO_CONTROL_RESOLVED` | integration | end-to-end test named in the plan | planned | ⬜ pending |
| D25-03 | Module-count pin 15→16→17, each RED-first | governance | `pytest tests/test_demo1a_phase_governance.py -k test_every_shipped_demo1a_module_is_reached_by_the_scanner` | ✅ exists | ⬜ pending |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [ ] `tests/test_demo1a_control_collectors.py` — EVALUATE-01, D25-02, D25-03 (first widening), D25-04
- [ ] `tests/test_demo1a_control_evaluators.py` — EVALUATE-02, EVALUATE-03, D25-01, D25-03 (second widening), D25-05, D25-06, D25-07
- [ ] `.planning/phases/25-deterministic-collectors-evaluators/25-RED-OBSERVATIONS.md` — append-only, `24-RED-OBSERVATIONS.md` format, ≥5 sections

*No framework install is needed.*

---

## Manual-Only Verifications

All phase behaviors have automated verification. The RED observations are written records, backed by
committed `_defective_` cases that the tests re-run.

---

## Validation Sign-Off

- [x] All tasks have `<automated>` verify or Wave 0 dependencies
- [x] Sampling continuity: no 3 consecutive tasks without automated verify
- [x] Wave 0 covers all MISSING references
- [x] No watch-mode flags
- [x] Feedback latency < 60s
- [x] `nyquist_compliant: true` set in frontmatter

**Approval:** approved 2026-09-22 (orchestrator, after plan-checker iteration 2: every task in 25-01/25-02/25-03 carries an `<automated>` verify, no watch-mode flag, and no unresolved Wave 0 reference)

---

## Pre-registered figures (chained from the plans' own file-scoped counts)

DEMO-1A glob 1287 → 1301 (25-01) → 1326 (25-02) → 1340 (25-03). DEMO-0 regression 1133 throughout.
`demo1a_*.py` modules/pin 15 → 16 → 17. `_defective_` cases 12 → 16. RED ledger sections 2 → 10 → 12.
Hayes porcelain 265; EMS porcelain 116 at `62a8955d`; line-length arrivals 3.
