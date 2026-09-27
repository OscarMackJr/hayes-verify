---
phase: 28
slug: w1-diagnosis-blocking-ruling
status: approved
nyquist_compliant: true
wave_0_complete: false
created: 2026-09-27
---

# Phase 28 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest (in `.venv`, Python 3.12.10) |
| **Config file** | `pyproject.toml` |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock <targeted test file>` |
| **Full suite command** | `./.venv/Scripts/python.exe -m pytest -q --tb=short -p tests.aa4_suite_netblock` (always backgrounded) |
| **Estimated runtime** | quick: < 120 s per file; full: 1-8 h |

---

## Sampling Rate

- **After every task commit:** Run the targeted new test file(s) via the quick-run command.
- **After every plan wave:** Run `tests/test_demo1a_phase_governance.py`, `tests/test_demo1a_profile_ancestry.py`, `tests/test_demo1a_profile_boundaries.py`, `tests/test_lint_line_length_regression.py`.
- **Before `/gsd-verify-work`:** Full suite must be green (backgrounded; never judged from a piped exit code).
- **Max feedback latency:** 120 seconds (targeted files).

Never pass `--basetemp`. Never run two pytest processes at once. No verification command may name the EMS sibling path literally.

---

## Per-Task Verification Map

Filled by the planner/executor per plan. Requirement-level map (from 28-RESEARCH.md § Validation Architecture):

| Requirement | Behavior | Test Type | Automated Command | File Exists | Status |
|-------------|----------|-----------|-------------------|-------------|--------|
| DIAG-01 | 21/21 refuse `EMS_NOT_APPLICABLE_RULE_ABSENT` at `_entry_refusal` position 4 → `UNSUPPORTED` | fixture (in-process, EMS pin) | `... tests/test_demo1a_w1_diagnosis.py -k reach` | ❌ W0 | ⬜ pending |
| DIAG-01 | Leg 1 still refuses; Leg 2 (Hayes-hypothetical, in-memory) resolves | fixture | `... tests/test_demo1a_w1_diagnosis.py -k legs` | ❌ W0 | ⬜ pending |
| DIAG-01/02 | Path B counterfactual refuses at position 3 | fixture | `... tests/test_demo1a_w1_diagnosis.py -k path_b` | ❌ W0 | ⬜ pending |
| DIAG-02 | 21/21 profiled controls have an `EMSREQ-APPLIC-RULES` row; register regeneration still equal | fixture | `... tests/test_demo1a_profile_records.py -k "applic_rules_row or regeneration"` | ❌ W0 | ⬜ pending |
| DIAG-02 | No write-capable call reaches the EMS root (AST sweep, with negative control) | AST | `... tests/test_demo1a_phase28_governance.py -k no_write` | ❌ W0 | ⬜ pending |
| DIAG-03 | Prediction JSON sha256 pinned | digest | `... tests/test_demo1a_phase28_governance.py -k prediction` | ❌ W0 | ⬜ pending |
| DIAG-03 | Prediction commit is ancestor of every transport/live-path commit (positive + negative control) | git ancestry | `... tests/test_demo1a_phase28_governance.py -k commit_order` | ❌ W0 | ⬜ pending |
| DIAG-04 | Skeleton record NOT YET ASKED / NOT YET RULED; no recommendation label; pinned option labels; never auto-approved | structural | `... tests/test_demo1a_w1_gate_record.py -k checkpoint` | ❌ W0 | ⬜ pending |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [ ] `tests/test_demo1a_w1_diagnosis.py` — reach, legs, Path B (DIAG-01)
- [ ] register-coverage test in `tests/test_demo1a_profile_records.py` (DIAG-02)
- [ ] `tests/test_demo1a_phase28_governance.py` — no-write, prediction digest pin, commit-order (DIAG-02/03) — plan 28-03
- [ ] `tests/test_demo1a_w1_gate_record.py` — checkpoint structure (DIAG-04) — plan 28-05

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| Developer's two independent verbatim rulings (transport proceed; pass-criterion authority) | DIAG-04 | A human judgement; never agent-authored, never auto-approved | Orchestrator asks each item with its own `AskUserQuestion` in the main session; records only verbatim answers; commits the record alone |

---

## Validation Sign-Off

- [x] All tasks have `<automated>` verify or Wave 0 dependencies
- [x] Sampling continuity: no 3 consecutive tasks without automated verify
- [x] Wave 0 covers all MISSING references
- [x] No watch-mode flags
- [x] Feedback latency < 120s
- [x] `nyquist_compliant: true` set in frontmatter

**Approval:** plan-checker Nyquist dimension passed 2026-09-27 (plans 28-01..06); Wave 0 files are created by the plans named above
