---
phase: 92
slug: address-tech-debt-v8-0-carried-findings
status: draft
nyquist_compliant: false
wave_0_complete: false
created: 2026-12-19
---

# Phase 92 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution.
> Source: `92-RESEARCH.md` § Validation Architecture. The planner fills the per-task map.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest 8.4.2, Python 3.12.10 |
| **Config file** | `pyproject.toml` (frozen; do not touch) |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock <edited test file(s)>` |
| **Full suite command** | not run in this phase; touched governed shards 3, 4, 6 only (D92-12), launched in the background |
| **Estimated runtime** | quick: seconds to minutes; shards 3+4+6: about 1.8 h serial |

---

## Sampling Rate

- **After every task commit:** run the edited test file(s) only, one pytest process at a time, with no `--basetemp` and no pipe to `tail`.
- **After every plan wave:** run all `tests/test_demo6_console_*.py` and `tests/test_demo5_read_model.py`, in the background if they take over 600 s.
- **Before verification:** touched shards 3, 4 and 6 are classified against FROZEN1 `641da05b57` (FINDINGS 0, RULED 3). The crash-matrix node now passes.
- **Max feedback latency:** 600 s, the executor silence budget.

---

## Per-Task Verification Map

| Task ID | Plan | Wave | Decision | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---------|------|------|----------|------------|-----------------|-----------|-------------------|-------------|--------|
| (planner fills) | | | D92-01..13 | | | | see `92-RESEARCH.md` § Decision -> Test Map | | ⬜ pending |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [ ] New tests in existing files: surrogate, held-result plus mutants, crash-matrix load-bearing, RCKEY-02 pins, and the per-item D92-06 FIX tests.
- [ ] `tests/test_ems_v2_output_regen.py` post-69 chain step (D92-02), only if the developer's ruling covers it.
- [ ] Disposition check script (outside `.planning/`) and `92-DISPOSITION.md` (D92-10).
- [ ] Ruling records committed alone (D92-13, plus the D92-06 sitting record).

---

## Manual-Only Verifications

| Behavior | Decision | Why Manual | Test Instructions |
|----------|----------|------------|-------------------|
| ACCEPT rulings on proposed items, and the open scope questions | D92-06 | developer ruling; agents never record an accept | blocking sitting, one AskUserQuestion per item, record committed alone |
| Code-review round outcome | D92-03 | review judgement | scoped gsd-code-review with `--files`; any Critical gets a gap plan |
| A run survives Ctrl-C (CR89-IN-06), if FIXed | D92-06 | not fixture-testable | covered by the class-attribute test only; disclosed |

---

## Validation Sign-Off

- [ ] All tasks have `<automated>` verify or Wave 0 dependencies
- [ ] Sampling continuity: no 3 consecutive tasks without automated verify
- [ ] Wave 0 covers all MISSING references
- [ ] No watch-mode flags
- [ ] Feedback latency < 600s
- [ ] `nyquist_compliant: true` set in frontmatter

**Approval:** pending
