---
phase: 89
slug: server-preparation-screens
status: draft
nyquist_compliant: false
wave_0_complete: false
created: 2026-12-17
---

# Phase 89 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution.
> Source: `89-RESEARCH.md` § Validation Architecture. The planner fills the per-task map.
> Planning rulings R89-P1 (tops pin `{"html","http","urllib"}`) and R89-P2 (`secrets.compare_digest`) are in
> `89-CHECKPOINT-PLAN-RULINGS.md`.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest `>=8,<9` |
| **Config file** | `pyproject.toml` (unedited; it owns `--basetemp=.pytest-temp`, so never pass `--basetemp`) |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -rfEs --tb=short -p tests.aa4_suite_netblock tests/test_demo6_console_server.py tests/test_demo6_console_pages.py` (only the files that exist at that point) |
| **Phase-wide set** | the quick set plus `tests/test_demo6_console_core.py tests/test_demo6_console_workspace.py tests/test_demo6_console_records.py tests/test_demo6_console_boundary.py tests/test_demo1a_profile_boundaries.py tests/test_suite_shard_partition.py tests/test_demo0_execution_path_reconciliation.py` |
| **Full suite command** | none in this phase (v8.0 Q7: the one governed suite is Phase 91's end suite) |
| **Estimated runtime** | ~30 seconds for the phase-wide set |

Console tests are socketless. They drive the handler over in-memory streams, because the netblock blocks
`socket.bind`. Positive-path workspaces use `tempfile.TemporaryDirectory()` outside the repo, never `tmp_path`.

---

## Sampling Rate

- **After every task commit:** run the new or edited test file plus its sibling demo6 files.
- **After every plan wave:** run the phase-wide set.
- **Before `/gsd-verify-work`:** the phase-wide set must be green, and the porcelain count must be 266 plus the plan's own files.
- **Max feedback latency:** 60 seconds

---

## Per-Task Verification Map

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---------|------|------|-------------|------------|-----------------|-----------|-------------------|-------------|--------|
| (filled by the planner from the plans) | | | | | | | | | ⬜ pending |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [ ] `tests/test_demo6_console_pages.py`: new.
- [ ] `tests/test_demo6_console_server.py`: new. The fake-request driver lives in this file, not in a new helper module.
- [ ] Shard-6 `collected` and `unsharded_collected` updated from measured `--collect-only` counts.

No framework install is needed.

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| A real browser loads the console on 127.0.0.1 | RCSRV-02 | The netblock forbids binding a socket in tests, and the scope forbids no live run but permits a local launch only by the developer | Not required for this phase. Phase 91 decides whether to perform a developer-run launch. |

---

## Validation Sign-Off

- [ ] All tasks have `<automated>` verify or Wave 0 dependencies
- [ ] Sampling continuity: no 3 consecutive tasks without automated verify
- [ ] Wave 0 covers all MISSING references
- [ ] No watch-mode flags
- [ ] Feedback latency < 60s
- [ ] `nyquist_compliant: true` set in frontmatter

**Approval:** pending
