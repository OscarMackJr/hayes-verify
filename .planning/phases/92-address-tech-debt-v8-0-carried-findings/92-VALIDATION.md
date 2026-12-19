---
phase: 92
slug: address-tech-debt-v8-0-carried-findings
status: approved
nyquist_compliant: true
wave_0_complete: true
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
| 92-01-T1 | 92-01 | 1 | D92-13, D92-05, D92-08, D92-02 (R92-S2) | T-92-01 | the ruling record quotes developer selections verbatim and is committed alone, first | record + command | `./.venv/Scripts/python.exe -I C:/temp/v80-p92/plan/92-01-verbatim.py` prints `VERBATIM_OK`; `git show --stat --format=%h <C92-R>` lists one path | created by task | ✅ green |
| 92-01-T2 | 92-01 | 1 | D92-02 | T-92-02 | the allowlist names exactly the demo6_console import; any other reach still fails | AST sweep + in-memory load-bearing | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock "tests/test_run_service_crash_matrix.py::test_no_other_tracked_src_module_reaches_entry_or_stores_its_globals" "tests/test_run_service_crash_matrix.py::test_the_entry_reach_allowlist_is_load_bearing"` | node exists; load-bearing test new | ✅ green |
| 92-01-T3 | 92-01 | 1 | D92-02 (R92-S2) | T-92-03, T-92-04 | regen admits exactly the R92-02 crash-matrix commit; nothing else moves | governance (background) | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_ems_v2_output_regen.py` EXIT=0 | new tests in an existing file | ✅ green |
| 92-02-T1/T2 | 92-02 | 2 | D92-01 | T-92-10, T-92-11 | a planted lone-surrogate approval is a coded 409, never a dropped connection | unit + core + server, RED first | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo6_console_records.py tests/test_demo6_console_core.py tests/test_demo6_console_server.py` | new tests | ✅ green |
| 92-02-T3 | 92-02 | 2 | D92-04 | T-92-12 | another run's held start result is never linked | unit + HTTP + in-memory mutants | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo6_console_server.py tests/test_demo6_console_inspection.py` | new tests | ✅ green |
| 92-03-T1/T2 | 92-03 | 3 | D92-09 | T-92-20, T-92-21 | RCKEY-02 carried sites pinned; a fixed or a new uncoded site fails | behavioural + deletion sweep | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo5_read_model.py`; `git diff --quiet <PLAN_BASE> HEAD -- src/hayes_verify/demo5_read_model.py src/hayes_verify/demo5_labels.py src/hayes_verify/demo5_report.py` | new tests | ✅ green |
| 92-04-T1/T2 | 92-04 | 4 | D92-06 (CR91-IN-01/02, CR90G2-IN-02, CR90-IN-01 per R92-S3, CR90-IN-07, CR89G-IN-04) | T-92-30..T-92-33 | test-only pins, each with an in-memory load-bearing leg | unit / HTTP / AST | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo6_console_inspection.py tests/test_demo6_console_boundary.py tests/test_demo6_console_server.py` | new tests | ✅ green |
| 92-05-T1 | 92-05 | 5 | D92-06 (CR91-IN-03/04, CR90-IN-02/04, CR89-IN-11) | T-92-40 | comment- and docstring-only change | inspection command | `./.venv/Scripts/python.exe -I C:/temp/v80-p92/92-astequal.py <base> <path>` prints `AST_EQUAL <path>` | created by task | ✅ green |
| 92-05-T2/T3 | 92-05 | 5 | D92-06 (CR90-IN-03; CR89-IN-05/06 per R92-S4) | T-92-41, T-92-42 | the note follows CAP_BYTES; the server class refuses SO_REUSEADDR and uses non-daemon request threads; exit 0 kept | unit + AST + in-memory | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo6_console_views.py tests/test_demo6_console_server.py` | new tests | ✅ green |
| 92-06 | 92-06 | 6 | D92-03 | T-92-50, T-92-51 | one scoped review round; a Critical is gap-closed | written record | `92-REVIEW.md` exists with a real `reviewed:` instant; `critical: 0`, or the gap plan's SUMMARY exists | n/a | ✅ green |
| 92-07 | 92-07 | 7 | D92-12 | T-92-60..T-92-64 | touched shards at FROZEN92, classified against 91-CLASS-END.txt | governed shards (orchestrator, background) | `./.venv/Scripts/python.exe -B scripts/suite_precheck.py <FROZEN92> 266`; the shard commands; `C:/temp/v80-p92/run/92-classify.py` prints `FINDINGS 0` | n/a | ✅ green |
| 92-08 | 92-08 | 8 | D92-10, D92-11, D92-07, D92-05, D92-08, R92-S1..S4 | T-92-70, T-92-71 | every AUD80 id and finding id is disposed | command | `./.venv/Scripts/python.exe -I C:/temp/v80-p92/92-disposition-check.py <audit> <table>` exits 0 with `MISSING 0 [] EXTRA 0 [] COUNTS True` | created by task | ✅ green |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [x] New tests in existing files: surrogate, held-result plus mutants, crash-matrix load-bearing, RCKEY-02 pins, and the per-item D92-06 FIX tests.
- [x] `tests/test_ems_v2_output_regen.py` post-69 chain step (D92-02), only if the developer's ruling covers it.
- [x] Disposition check script (outside `.planning/`) and `92-DISPOSITION.md` (D92-10).
- [x] Ruling records committed alone (D92-13, plus the D92-06 sitting record).

---

## Manual-Only Verifications

| Behavior | Decision | Why Manual | Test Instructions |
|----------|----------|------------|-------------------|
| ACCEPT rulings on proposed items, and the open scope questions | D92-06 | developer ruling; agents never record an accept | blocking sitting, one AskUserQuestion per item, record committed alone |
| Code-review round outcome | D92-03 | review judgement | scoped gsd-code-review with `--files`; any Critical gets a gap plan |
| A run survives Ctrl-C (CR89-IN-06), if FIXed | D92-06 | not fixture-testable | covered by the class-attribute test only; disclosed |

---

## Validation Sign-Off

- [x] All tasks have `<automated>` verify or Wave 0 dependencies
- [x] Sampling continuity: no 3 consecutive tasks without automated verify
- [x] Wave 0 covers all MISSING references
- [x] No watch-mode flags
- [x] Feedback latency < 600s
- [x] `nyquist_compliant: true` set in frontmatter

**Approval:** approved at the Phase 92 close (92-07 green after run-time ruling R92-E01 "Accept")
