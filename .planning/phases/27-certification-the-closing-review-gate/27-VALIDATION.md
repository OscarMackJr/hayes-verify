---
phase: 27
slug: certification-the-closing-review-gate
status: draft
nyquist_compliant: false
wave_0_complete: false
created: 2026-09-25
---

# Phase 27 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest (the project's existing suite) |
| **Config file** | `pyproject.toml` — byte-unchanged is itself a CERTIFY-03 clause; never edit |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock <file>` |
| **Full suite command** | `./.venv/Scripts/python.exe -m pytest -q -rf -p tests.aa4_suite_netblock` — backgrounded, output redirected to a file, never piped, never `--basetemp`, never concurrent with another pytest |
| **Estimated runtime** | quick: seconds to ~12 min per file; full suite: 1-8 h (Phase 26: 2 h 18 m and 7 h 44 m) |

---

## Sampling Rate

- **After every task commit:** targeted single-file run of every test file the task touched, plus
  `tests/test_lint_line_length_regression.py` and `tests/test_aa4_suite_credential_sweep.py` when the
  task adds a tracked file.
- **After every plan wave:** the gap-closure targets together (`tests/test_demo1a_demo0_byte_unchanged.py`,
  `tests/test_demo1a_reconciliation.py`, `tests/test_lint_line_length_regression.py`) plus the
  governance-pin tests. **Not** the full suite — it takes hours; it runs once, as the certifying
  measurement (CERTIFY-03), after the certification digests are taken.
- **Before the checkpoint:** the certifying full suite and the fresh replay (D27-15), each result read
  from its output file.
- **Max feedback latency:** targeted runs only between tasks; background any run > 1 min.

---

## Per-Task Verification Map

Filled by the planner/executor per plan. Baseline map from 27-RESEARCH.md § Validation Architecture:

| Requirement | Behavior | Test Type | Automated Command | File Exists | Status |
|-------------|----------|-----------|-------------------|-------------|--------|
| CERTIFY-01 | Certification record carries every digest; dropped entry or drifted digest fails a named test | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_certification*.py` (name chosen by plan) | ❌ new | ⬜ pending |
| CERTIFY-02 | Packet + skeleton record exist; option labels pinned; every item NOT YET ASKED / NOT YET RULED until the orchestrator rules | unit + manual | record-shape test (name chosen by plan); the ruling itself is manual-only | ❌ new | ⬜ pending |
| CERTIFY-03 | Full suite no smaller / no less green than v3.0 (2481 passed; only the two D2 residuals = DI-26-01, DI-26-02); no test relaxed or deleted; DEMO-0 artifacts and `pyproject.toml` byte-unchanged | integration + unit | full suite; `tests/test_demo1a_demo0_byte_unchanged.py`; `git diff --quiet <phase-start> -- pyproject.toml` exits 0 | ✅ existing | ⬜ pending |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [x] DI-25-03's two failing node ids confirmed by the orchestrator 2026-09-25 (file alone, 2 failed / 6 passed in 3.68s):
      `test_no_tracked_python_file_carries_an_over_length_line`, `test_the_gate_surface_and_the_ruff_config_reach_agree`.
- [ ] Re-confirm DI-25-01, DI-25-02, DI-26-04 single reproductions at the plan's starting HEAD if any commit lands after `551f39bfdc`.

Existing infrastructure otherwise covers all phase requirements.

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| Developer rulings on the certification item, the DEMO-1B items, Phase 23 items 5-7 and any unfixable-failure item | CERTIFY-02 (and CERTIFY-01 acceptance, D27-04) | CLAUDE.md § Human checkpoints: never satisfied by agent-authored text, never auto-approvable | Orchestrator asks each item via its own AskUserQuestion and writes each answer verbatim into the checkpoint record, committed alone |

---

## Validation Sign-Off

- [ ] All tasks have `<automated>` verify or Wave 0 dependencies
- [ ] Sampling continuity: no 3 consecutive tasks without automated verify
- [ ] Wave 0 covers all MISSING references
- [ ] No watch-mode flags
- [ ] Targeted-run feedback backgrounded when > 1 min
- [ ] `nyquist_compliant: true` set in frontmatter

**Approval:** pending
