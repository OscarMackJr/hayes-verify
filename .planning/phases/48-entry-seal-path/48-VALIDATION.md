---
phase: 48
slug: entry-seal-path
status: draft
nyquist_compliant: false
wave_0_complete: false
created: 2026-11-04
---

# Phase 48 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution. Drawn from
> `48-RESEARCH.md` § Validation Architecture; the per-task map is filled by the planner.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest 8.4.2 on CPython 3.12.10 (`./.venv/Scripts/python.exe`) |
| **Config file** | `pyproject.toml:25-28` |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q --tb=short -p tests.aa4_suite_netblock tests/<edited file>.py` |
| **Full suite command** | D48-08 gate (background only): `./.venv/Scripts/python.exe -m pytest -q --tb=short -p tests.aa4_suite_netblock tests/test_run_service_*.py tests/test_v6_closing_packet.py tests/test_v6_closing_gate.py` |
| **Estimated runtime** | quick runs 2-20 s per file; crash matrix ~264 s; phase gate 15-60 min |

---

## Sampling Rate

- **After every task commit:** the quick run of each edited test file (never the crash matrix in the
  foreground).
- **After every plan:** the crash matrix in the background, after src is committed.
- **Phase gate:** the D48-08 command, once, in the background, no concurrent pytest, judged from its
  output file's final line (never through a pipe).
- **Max feedback latency:** 60 s for quick runs.

---

## Per-Task Verification Map

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---------|------|------|-------------|------------|-----------------|-----------|-------------------|-------------|--------|
| (filled by the planner from `48-RESEARCH.md` § Phase requirements → test map) | | | HSEAL-01..07, CR43-09 | | | | | | ⬜ pending |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [ ] New tests in existing files only (a new test file breaks the shard partition): the HSEAL-01..07
  and CR43-09 rows of `48-RESEARCH.md` § Phase requirements → test map marked ❌.
- [ ] Shard-6 AST-floor headroom is 133 items; the planner states the count added.

---

## Manual-Only Verifications

All phase behaviors have automated verification.

---

## Validation Sign-Off

- [ ] All tasks have `<automated>` verify or Wave 0 dependencies
- [ ] Sampling continuity: no 3 consecutive tasks without automated verify
- [ ] Wave 0 covers all MISSING references
- [ ] No watch-mode flags
- [ ] Feedback latency < 60s
- [ ] `nyquist_compliant: true` set in frontmatter

**Approval:** pending
