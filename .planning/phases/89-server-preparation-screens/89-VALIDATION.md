---
phase: 89
slug: server-preparation-screens
status: approved
nyquist_compliant: true
wave_0_complete: true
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
| 89-01-T1 | 89-01 | 1 | RCPREP-02, RCBND-02, RCBND-04 | T-89-01..14 | carried CR88-WR-02/03/04 fixes specified RED first: guard first in every stage, write-once exclusive create, malformed capture not a refusal | unit (RED) | `./.venv/Scripts/python.exe -m pytest -q -rfEs --tb=short -p tests.aa4_suite_netblock tests/test_demo6_console_core.py` -> `9 failed, 15 passed` | W0: tests added in this task | ✅ green |
| 89-01-T2 | 89-01 | 1 | RCPREP-01, RCPREP-02, RCBND-02 | T-89-01..14 | guard wired; read_review and pinned_package_kind in the core | unit | same command -> `24 passed`; plan verify set exit 0 | ✅ after T1 | ✅ green |
| 89-02-T1 | 89-02 | 2 | RCBND-01, RCBND-02, RCBND-04 | T-89-15..30 | CR88-IN-01/02/03, G2W-01/02, G2I-01/02 specified RED first (environment sweep, bytes packed-refs, half-built detail, name rule) | unit (RED) | `./.venv/Scripts/python.exe -m pytest -q -rfEs --tb=short -p tests.aa4_suite_netblock tests/test_demo6_console_workspace.py tests/test_demo6_console_boundary.py tests/test_demo6_console_records.py` -> `17 failed, 87 passed` | W0: tests added in this task | ✅ green |
| 89-02-T2 | 89-02 | 2 | RCBND-01, RCBND-02 | T-89-15..30 | name check and readers wired; RESULT_CODES 23 | unit | same command -> `104 passed`; plan verify set exit 0 | ✅ after T1 | ✅ green |
| 89-03-T1 | 89-03 | 3 | RCSRV-03, RCPREP-01, RCBND-04 | T-89-31..44 | escaping, coded explanations, accessible structure, label and notice specified RED first; module pinned in its own commit | unit (RED) | `./.venv/Scripts/python.exe -m pytest -q -rfEs --tb=short -p tests.aa4_suite_netblock tests/test_demo6_console_pages.py` -> `19 failed, 2 passed` | W0: `tests/test_demo6_console_pages.py` created here | ✅ green |
| 89-03-T2 | 89-03 | 3 | RCSRV-03, RCPREP-01 | T-89-31..44 | every value escaped (load-bearing `pages_escape`); no detail on refusal pages | unit | same command -> `21 passed`; governance set exit 0 | ✅ after T1 | ✅ green |
| 89-04-T1 | 89-04 | 4 | RCSRV-01, RCSRV-02, RCSRV-03, RCBND-01, RCBND-04 | T-89-45..64 | loopback bind, Host check, token and cookie, security headers, silent log specified RED first; adapter extra tops pinned {html, http, urllib} (R89-P1) | unit (RED, socketless) | `./.venv/Scripts/python.exe -m pytest -q -rfEs --tb=short -p tests.aa4_suite_netblock tests/test_demo6_console_server.py` -> `16 failed` | W0: `tests/test_demo6_console_server.py` created here | ✅ green |
| 89-04-T2 | 89-04 | 4 | RCSRV-01, RCSRV-02, RCSRV-03 | T-89-45..64 | access layer green with load-bearing `bind_loopback`, `host_check`, `token_check`; `cli.py`/`pyproject.toml` unchanged | unit (socketless) | same command -> `16 passed`; `git diff --quiet 310fc6bf5d..HEAD -- pyproject.toml src/hayes_verify/cli.py` exits 0 | ✅ after T1 | ✅ green |
| 89-05-T1 | 89-05 | 5 | RCPREP-01, RCPREP-02, RCSRV-03, RCBND-01 | T-89-65..80 | review routes, separate approve and start POSTs, no state change on GET, handler journey with no reach specified RED first | unit (RED, socketless) | `./.venv/Scripts/python.exe -m pytest -q -rfEs --tb=short -p tests.aa4_suite_netblock tests/test_demo6_console_server.py tests/test_demo6_console_boundary.py` -> `15 failed, 34 passed` | ✅ (files from 89-04) | ✅ green |
| 89-05-T2 | 89-05 | 5 | RCSRV-01, RCSRV-03, RCPREP-01, RCPREP-02, RCBND-01 | T-89-65..80 | preparation flow usable over HTTP; journey seals a fixture run with no connection or process; SC1 at phase end | unit + governance set | same command -> `49 passed`; SC1 command exits 0; governance set exit 0 | ✅ after T1 | ✅ green |
| 89-06-T1 | 89-06 | 1 (gap) | RCSRV-02, RCSRV-03, RCPREP-01, RCPREP-02 | T-89-81..93 | CR89-WR-01..06 specified RED first (R89-C1) | unit (RED, socketless) | `./.venv/Scripts/python.exe -m pytest -q -rfEs --tb=short -p tests.aa4_suite_netblock tests/test_demo6_console_server.py tests/test_demo6_console_pages.py tests/test_demo6_console_core.py` -> `9 failed, 75 passed` (c10c494ef3) | W0: tests added in this task | ✅ green |
| 89-06-T2 | 89-06 | 1 (gap) | RCSRV-02, RCPREP-01, RCPREP-02 | T-89-81..93 | port cookie, hand cookie parser, UTF-8 forms, truthful kind; both guard mutants killed | unit + mutants | four files -> `103 passed`; each mutant `1 failed, 25 passed`; closure byte-equal to 89-05 (a952a54ee1) | ✅ after T1 | ✅ green |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [x] `tests/test_demo6_console_pages.py`: new.
- [x] `tests/test_demo6_console_server.py`: new. The fake-request driver lives in this file, not in a new helper module.
- [x] Shard-6 `collected` and `unsharded_collected` updated from measured `--collect-only` counts.

No framework install is needed.

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| A real browser loads the console on 127.0.0.1 | RCSRV-02 | The netblock forbids binding a socket in tests, so no test can open a real listening port | Not required for this phase. Any developer-run local launch is decided in Phase 91. |

---

## Validation Sign-Off

- [x] All tasks have `<automated>` verify or Wave 0 dependencies
- [x] Sampling continuity: no 3 consecutive tasks without automated verify
- [x] Wave 0 covers all MISSING references
- [x] No watch-mode flags
- [x] Feedback latency < 60s
- [x] `nyquist_compliant: true` set in frontmatter

**Approval:** approved at the Phase 89 close (2026-12-17). Every row was run green by its executor (89-01..89-06 SUMMARYs); the gap rows follow close ruling R89-C1. Feedback latency per file is under 60 s; the governance sets take minutes and run in background mode. The manual row is deferred to Phase 91 (D89-09).
