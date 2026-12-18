---
phase: 90
slug: inspection-screens
status: draft
nyquist_compliant: false
wave_0_complete: false
created: 2026-12-17
---

# Phase 90 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution.
> Source: `90-RESEARCH.md` § Validation Architecture. The planner fills in the per-task map.
> The planning rulings are in `90-CHECKPOINT-PLAN-RULINGS.md`:
> - R90-P1: `unicodedata` goes in the core; the adapter tops stay `{"html","http","urllib"}`.
> - R90-P2: the needle is narrowed to the `read_consumption` call site only.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest `>=8,<9` |
| **Config file** | `pyproject.toml`. It is not edited, and it owns `--basetemp=.pytest-temp`, so never pass `--basetemp`. |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -rfEs --tb=short -p tests.aa4_suite_netblock <the demo6 test files the task edits>` |
| **Phase-wide set** | Every `tests/test_demo6_console_*.py` file, plus `tests/test_demo1a_profile_boundaries.py`, `tests/test_suite_shard_partition.py` and `tests/test_demo0_execution_path_reconciliation.py` |
| **Full suite command** | None in this phase. v8.0 Q7 makes the one governed suite Phase 91's end suite. |
| **Estimated runtime** | About 30 to 60 seconds for the phase-wide set |

Console tests are socketless: they drive the handler over in-memory streams, because the netblock blocks
`socket.bind`. Positive-path workspaces use `tempfile.TemporaryDirectory()` outside the repo, never `tmp_path`.

---

## Sampling Rate

- **After every task commit:** run the new or edited test file and its sibling demo6 files.
- **After every plan wave:** run the phase-wide set.
- **Before `/gsd-verify-work`:**
  - the phase-wide set must be green;
  - the porcelain count must be 266, plus the plan's own files.
- **Max feedback latency:** 60 seconds.

---

## Per-Task Verification Map

The planner fills in this map from the plans. Every task has an `<automated>` command.

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---------|------|------|-------------|------------|-----------------|-----------|-------------------|-------------|--------|

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

Existing infrastructure covers this phase: pytest, the netblock plugin, and the `request_bytes` and stub-server
helpers. New test files are created RED-first inside their own plans.

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| Real-browser journey, keyboard and contrast | RCVIEW-01 | Phase 91 owns it (D89-09) | None in this phase |

---

## Validation Sign-Off

- [ ] All tasks have an `<automated>` verify or a Wave 0 dependency
- [ ] Sampling continuity: no 3 consecutive tasks without an automated verify
- [ ] Wave 0 covers every MISSING reference
- [ ] No watch-mode flags
- [ ] Feedback latency < 60s
- [ ] `nyquist_compliant: true` set in frontmatter

**Approval:** pending
