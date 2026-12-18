---
phase: 90
slug: inspection-screens
status: draft
nyquist_compliant: true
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
| 90-01-T1 | 90-01 | 1 | RCVIEW-01 | T-90-01..08 | POST needs a same-origin signal (D90-01); cookie mutants killed (D90-02) | unit RED | `./.venv/Scripts/python.exe -m pytest -q -rfEs --tb=short -p tests.aa4_suite_netblock tests/test_demo6_console_server.py` | yes | ⬜ pending |
| 90-01-T2 | 90-01 | 1 | RCVIEW-01 | T-90-01..08 | same-origin rule load-bearing (RED lines same_origin_*) | unit + set | `./.venv/Scripts/python.exe -m pytest -q -rfEs --tb=short -p tests.aa4_suite_netblock tests/test_demo6_console_server.py tests/test_demo6_console_pages.py` | yes | ⬜ pending |
| 90-02-T1 | 90-02 | 2 | RCVIEW-01 | T-90-09..17 | HEAD no body, 405 Allow, port 80 refused, coded bind failure, Target links | unit RED | `./.venv/Scripts/python.exe -m pytest -q -rfEs --tb=short -p tests.aa4_suite_netblock tests/test_demo6_console_server.py tests/test_demo6_console_pages.py` | yes | ⬜ pending |
| 90-02-T2 | 90-02 | 2 | RCVIEW-01 | T-90-09..17 | same, green | unit + set | `./.venv/Scripts/python.exe -m pytest -q -rfEs --tb=short -p tests.aa4_suite_netblock tests/test_demo6_console_server.py tests/test_demo6_console_pages.py` | yes | ⬜ pending |
| 90-03-T1 | 90-03 | 3 | RCVIEW-01 | T-90-18..24 | approver Cc/Cf refused (D90-03, R90-P1) | unit RED | `./.venv/Scripts/python.exe -m pytest -q -rfEs --tb=short -p tests.aa4_suite_netblock tests/test_demo6_console_records.py tests/test_demo6_console_core.py tests/test_demo6_console_server.py` | yes | ⬜ pending |
| 90-03-T2 | 90-03 | 3 | RCVIEW-01 | T-90-18..24 | unicodedata in core; four pins; adapter tops unchanged | unit + boundary | `./.venv/Scripts/python.exe -m pytest -q -rfEs --tb=short -p tests.aa4_suite_netblock tests/test_demo6_console_records.py tests/test_demo6_console_core.py tests/test_demo6_console_server.py tests/test_demo6_console_boundary.py` | yes | ⬜ pending |
| 90-04-T1 | 90-04 | 4 | RCVIEW-01 | T-90-25..31 | CR89-IN-07..10 RED (linked files, concurrent approvals, review copies) | unit RED | `./.venv/Scripts/python.exe -m pytest -q -rfEs --tb=short -p tests.aa4_suite_netblock tests/test_demo6_console_core.py` | yes | ⬜ pending |
| 90-04-T2 | 90-04 | 4 | RCVIEW-01 | T-90-25..31 | same, green | unit + set | `./.venv/Scripts/python.exe -m pytest -q -rfEs --tb=short -p tests.aa4_suite_netblock tests/test_demo6_console_core.py tests/test_demo6_console_boundary.py` | yes | ⬜ pending |
| 90-05-T1 | 90-05 | 5 | RCVIEW-01, RCVIEW-02 | T-90-32..41 | guarded run reads; each demo5 class coded; claim check; fixture label | unit RED | `./.venv/Scripts/python.exe -m pytest -q -rfEs --tb=short -p tests.aa4_suite_netblock tests/test_demo6_console_core.py tests/test_demo6_console_boundary.py` | yes | ⬜ pending |
| 90-05-T2 | 90-05 | 5 | RCVIEW-01, RCVIEW-02 | T-90-32..41 | same, green; core and server pins gain demo5 modules | unit + boundary | `./.venv/Scripts/python.exe -m pytest -q -rfEs --tb=short -p tests.aa4_suite_netblock tests/test_demo6_console_core.py tests/test_demo6_console_boundary.py tests/test_demo6_console_records.py tests/test_demo6_console_pages.py` | yes | ⬜ pending |
| 90-06-T1 | 90-06 | 6 | RCVIEW-01 | T-90-42..49 | citations resolved per entry; ledger lookup; one exempt consumption reach (R90-P2) | unit RED | `./.venv/Scripts/python.exe -m pytest -q -rfEs --tb=short -p tests.aa4_suite_netblock tests/test_demo6_console_core.py tests/test_demo6_console_boundary.py` | yes | ⬜ pending |
| 90-06-T2 | 90-06 | 6 | RCVIEW-01 | T-90-42..49 | same, green (RED line reach_exemption) | unit + boundary | `./.venv/Scripts/python.exe -m pytest -q -rfEs --tb=short -p tests.aa4_suite_netblock tests/test_demo6_console_core.py tests/test_demo6_console_boundary.py` | yes | ⬜ pending |
| 90-07-T1 | 90-07 | 7 | RCVIEW-01, RCVIEW-02 | T-90-50..57 | views escape, label, explanations, cap; module pin 71 -> 72 | unit RED | `./.venv/Scripts/python.exe -m pytest -q -rfEs --tb=short -p tests.aa4_suite_netblock tests/test_demo6_console_views.py tests/test_demo6_console_boundary.py tests/test_demo1a_profile_boundaries.py` | created in task | ⬜ pending |
| 90-07-T2 | 90-07 | 7 | RCVIEW-01, RCVIEW-02 | T-90-50..57 | same, green (RED line views_escape) | unit + boundary | `./.venv/Scripts/python.exe -m pytest -q -rfEs --tb=short -p tests.aa4_suite_netblock tests/test_demo6_console_views.py tests/test_demo6_console_boundary.py tests/test_demo6_console_pages.py` | yes | ⬜ pending |
| 90-08-T1 | 90-08 | 8 | RCVIEW-01 | T-90-58..67 | four screens; ids checked before any read; SC2 plants per class | handler RED | `./.venv/Scripts/python.exe -m pytest -q -rfEs --tb=short -p tests.aa4_suite_netblock tests/test_demo6_console_inspection.py tests/test_demo6_console_server.py` | created in task | ⬜ pending |
| 90-08-T2 | 90-08 | 8 | RCVIEW-01 | T-90-58..67 | same, green (RED lines route_shape, control_route_shape) | handler + boundary | `./.venv/Scripts/python.exe -m pytest -q -rfEs --tb=short -p tests.aa4_suite_netblock tests/test_demo6_console_inspection.py tests/test_demo6_console_server.py tests/test_demo6_console_boundary.py` | yes | ⬜ pending |
| 90-09-T1 | 90-09 | 9 | RCVIEW-01, RCVIEW-02 | T-90-68..77 | ledger link, Start redirect, unaltered downloads, no write, REPORT class | handler RED | `./.venv/Scripts/python.exe -m pytest -q -rfEs --tb=short -p tests.aa4_suite_netblock tests/test_demo6_console_inspection.py tests/test_demo6_console_server.py` | yes | ⬜ pending |
| 90-09-T2 | 90-09 | 9 | RCVIEW-01, RCVIEW-02 | T-90-68..77 | same, green (RED line redirect_shape) | handler + set | `./.venv/Scripts/python.exe -m pytest -q -rfEs --tb=short -p tests.aa4_suite_netblock tests/test_demo6_console_inspection.py tests/test_demo6_console_server.py tests/test_demo6_console_pages.py` | yes | ⬜ pending |

Each plan's own `<verify><automated>` block is the authoritative check; the command above is its test core. Every plan's
Task 2 also runs the plan's verify set, which includes the line-length gate, the demo0 discovery tests, the shard
partition test and `tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record`. Plans run in
nine sequential waves (every plan edits `tests/suite_shards.json`). Shard-6 moves 1904 -> 1968 and the unsharded
count 10308 -> 10372 across the phase; each plan pre-registers its own step.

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

- [x] All tasks have an `<automated>` verify or a Wave 0 dependency
- [x] Sampling continuity: no 3 consecutive tasks without an automated verify
- [x] Wave 0 covers every MISSING reference
- [x] No watch-mode flags
- [ ] Feedback latency < 60s
- [x] `nyquist_compliant: true` set in frontmatter

**Approval:** pending
