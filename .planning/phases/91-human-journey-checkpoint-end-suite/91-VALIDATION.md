---
phase: 91
slug: human-journey-checkpoint-end-suite
status: draft
nyquist_compliant: false
wave_0_complete: false
created: 2026-12-18
---

# Phase 91 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution. Derived from 91-RESEARCH.md
> § Validation Architecture.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest (repo `.venv`, Python 3.12.10) with `-p tests.aa4_suite_netblock` |
| **Config file** | `pyproject.toml` `[tool.pytest.ini_options]` (byte-frozen; owns `--basetemp`) |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -rfEs --tb=short -p tests.aa4_suite_netblock tests/test_demo6_console_server.py tests/test_demo6_console_views.py tests/test_demo6_console_records.py` |
| **Full suite command** | Only the governed six-shard run of D91-14 step 6 (~5.5 h), started after `scripts/suite_precheck.py <frozen sha> <N0>` prints `PRECHECK_OK`; never ad hoc |
| **Estimated runtime** | quick ~60 s; fix-plan verify set ~111 s; governed suite ~5.5 h |

---

## Sampling Rate

- **After every task commit:** the touched test file(s) plus `tests/test_suite_shard_partition.py` and `tests/test_lint_line_length_regression.py`
- **After every plan wave:** the fix-plan verify set (every `tests/test_demo6_console_*.py`, `tests/test_demo1a_profile_boundaries.py`, `tests/test_lint_line_length_regression.py`, `tests/test_demo0_component_discovery.py`, `tests/test_demo0_execution_path_reconciliation.py`, the two crash-matrix dynamic-name nodes, `tests/test_suite_shard_partition.py`, `tests/test_suite_shard_completeness.py`, the consumption-record sweep node)
- **Before `/gsd-verify-work`:** the governed suite classified `FINDINGS 0` (or every red ruled)
- **Max feedback latency:** 120 seconds (excluding the governed suite)

---

## Per-Task Verification Map

To be filled by the planner/executor from the plans' task ids.

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---------|------|------|-------------|------------|-----------------|-----------|-------------------|-------------|--------|
| 91-01-* | 01 | 1 | D91-11 (RCEND-01 prep) | per plan | 7 carried Info fixes, RED by AssertionError | unit/handler | named tests in existing demo6 test files | ❌ W0 | ⬜ pending |
| 91-02-* | 02 | 2 | RCEND-01 | per plan | packet describes real pages; record verbatim | rehearsal / record check | `./.venv/Scripts/python.exe -B .planning/phases/91-human-journey-checkpoint-end-suite/91-JOURNEY-CHECK.py.txt --rehearse` → `REHEARSAL_OK`; `--self-test` | ❌ W0 | ⬜ pending |
| 91-0N-* | — | — | RCEND-02 | per plan | no unregistered red vs FROZEN_R 3186ef00ca | classification | CHECK91 `--classify …` → `FINDINGS 0`; `--check-record 91-PREREG.json` → `PROBLEMS 0` | ❌ W0 | ⬜ pending |
| 91-0N-* | — | — | RCEND-02 (same code) | per plan | walked == frozen console src | command | `git diff --quiet <walked>..<frozen> -- 'src/hayes_verify/demo6_console*.py'` exits 0 | n/a | ⬜ pending |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [ ] `91-JOURNEY-CHECK.py.txt` (`--rehearse`, `--check-record`, `--self-test`) — RCEND-01
- [ ] `91-PREREG-CHECK.py.txt` (CHECK91, from CHECK86 bytes, RED-first `--self-test`) — RCEND-02
- [ ] Fix-plan RED tests in their existing test files, with shard-6 `collected` / `unsharded_collected` bumps

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| Real-browser journey across eight screens and both downloads; refusal set shows coded pages | RCEND-01 | D89-09: only the developer judges real-browser use | Journey packet; developer launches the console in their own PowerShell window (D91-06) |
| Keyboard flow, focus visibility, contrast | RCEND-01 | D89-09 | Packet per-step keyboard and contrast notes |
| Usability | RCEND-01 | Human judgement | Three-question sitting (D91-07), verbatim record (D91-10) |

---

## Validation Sign-Off

- [ ] All tasks have `<automated>` verify or Wave 0 dependencies
- [ ] Sampling continuity: no 3 consecutive tasks without automated verify
- [ ] Wave 0 covers all MISSING references
- [ ] No watch-mode flags
- [ ] Feedback latency < 120s
- [ ] `nyquist_compliant: true` set in frontmatter

**Approval:** pending
