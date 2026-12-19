---
phase: 91
slug: human-journey-checkpoint-end-suite
status: approved
nyquist_compliant: true
wave_0_complete: true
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

Filled at the Phase 91 close from the plans' task ids (91-01..91-09).

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---------|------|------|-------------|------------|-----------------|-----------|-------------------|-------------|--------|
| 91-01-T1 | 91-01 | 1 | D91-11 | T-91-01.. | R91-F01 asked by the orchestrator, verbatim record | checkpoint | 91-CHECKPOINT-FIX-RULING.md committed alone (42547d1ee5) | yes | ✅ green |
| 91-01-T2 | 91-01 | 1 | D91-11 | T-91-01.. | eight new tests RED by AssertionError | unit RED | `$SP/91-01-red.txt` (named nodes in tests/test_demo6_console_*.py) | yes | ✅ green |
| 91-01-T3 | 91-01 | 1 | D91-11 | T-91-01.. | additive fixes, verify set green, lint of edited files | unit + set | fix-plan verify set (§ Sampling Rate), `$SP/91-01-green.txt` | yes | ✅ green |
| 91-02-T1 | 91-02 | 2 | RCEND-01 | per plan | record side of JCHECK built RED first | self-test | `./.venv/Scripts/python.exe -B .planning/phases/91-human-journey-checkpoint-end-suite/91-JOURNEY-CHECK.py.txt --self-test` | yes | ✅ green |
| 91-02-T2 | 91-02 | 2 | RCEND-01 | per plan | packet describes real pages; socketless rehearsal | rehearsal | `./.venv/Scripts/python.exe -B .planning/phases/91-human-journey-checkpoint-end-suite/91-JOURNEY-CHECK.py.txt --check-packet` / `--rehearse` -> `REHEARSAL_OK` | yes | ✅ green |
| 91-02-T3 | 91-02 | 2 | RCEND-01 | per plan | packet and checker committed alone (C91-K) | command | `git show --name-status` of C91-K | yes | ✅ green |
| 91-03-T1 | 91-03 | 3 | RCEND-01 | per plan | pre-walk facts; developer walks in their own window (D91-06) | manual | 91-CHECKPOINT-RULINGS.md walked-commit line | yes | ✅ green |
| 91-03-T2 | 91-03 | 3 | RCEND-01 | per plan | three-question sitting, verbatim | manual | 91-CHECKPOINT-RULINGS.md R91-W sections | yes | ✅ green |
| 91-03-T3 | 91-03 | 3 | RCEND-01 | per plan | record closed 3/3 after the 91-08 re-walk | record check | `./.venv/Scripts/python.exe -B .planning/phases/91-human-journey-checkpoint-end-suite/91-JOURNEY-CHECK.py.txt --check-record ... --require-closed` -> `CLOSED 3/3`, `PROBLEMS 0` | yes | ✅ green |
| 91-08-T1 | 91-08 | 3 | RCEND-01 | per plan | null-Origin form POST tests RED by AssertionError | unit RED | `./.venv/Scripts/python.exe -m pytest -q -rfEs --tb=short -p tests.aa4_suite_netblock tests/test_demo6_console_server.py` | yes | ✅ green |
| 91-08-T2 | 91-08 | 3 | RCEND-01 | per plan | NULL_ORIGIN fix; foreign Origin still refused | unit + set | `./.venv/Scripts/python.exe -m pytest -q -rfEs --tb=short -p tests.aa4_suite_netblock tests/test_demo6_console_server.py` | yes | ✅ green |
| 91-04-T1 | 91-04 | 4 | RCEND-02 | per plan | CHECK91 from CHECK86 bytes, p91 cases RED first | self-test | `./.venv/Scripts/python.exe -B .planning/phases/91-human-journey-checkpoint-end-suite/91-PREREG-CHECK.py.txt --self-test` | yes | ✅ green |
| 91-04-T2 | 91-04 | 4 | RCEND-02 | per plan | constant changes GREEN; diff audit against CHECK86 | self-test | `./.venv/Scripts/python.exe -B .planning/phases/91-human-journey-checkpoint-end-suite/91-PREREG-CHECK.py.txt --self-test` -> 157/157 at e1689213c8 | yes | ✅ green |
| 91-05-T1 | 91-05 | 5 | RCEND-02 | per plan | R91-P01 asked, verbatim record | checkpoint | 91-PREREG-RULINGS.md (4ad6696bdd) | yes | ✅ green |
| 91-05-T2 | 91-05 | 5 | RCEND-02 | per plan | D91-16 pre-check; pre-registration built | command | `git diff --quiet <walked>..<frozen> -- 'src/hayes_verify/demo6_console*.py'` exit 0 | yes | ✅ green |
| 91-05-T3 | 91-05 | 5 | RCEND-02 | per plan | FROZEN1 is the record alone | record check | `./.venv/Scripts/python.exe -B .planning/phases/91-human-journey-checkpoint-end-suite/91-PREREG-CHECK.py.txt --check-record .planning/phases/91-human-journey-checkpoint-end-suite/91-PREREG.json` -> `PROBLEMS 0` | yes | ✅ green |
| 91-06-T1 | 91-06 | 6 | RCEND-02 | T-91-44.. | six shards at FROZEN1, effective outputs byte-proven | governed suite | `./.venv/Scripts/python.exe -B .planning/phases/91-human-journey-checkpoint-end-suite/91-PREREG-CHECK.py.txt --check-effective ...` -> `EFFECTIVE_OK` | yes | ✅ green |
| 91-06-T2 | 91-06 | 6 | RCEND-02 | T-91-44 | run rulings R91-E01..E04 verbatim, orchestrator-relayed | checkpoint | 91-RUN-RULINGS.md, 91-CHECKPOINT-REASON-RULING.md | yes | ✅ green |
| 91-09-T1 | 91-09 | 6 | RCEND-02 | T-91-60..64 | reason_changed goes through red_case; 4 cases seen RED | self-test | `./.venv/Scripts/python.exe -B .planning/phases/91-human-journey-checkpoint-end-suite/91-PREREG-CHECK.py.txt --self-test` -> `SELF-TEST 163/163` | yes | ✅ green |
| 91-09-T2 | 91-09 | 6 | RCEND-02 | T-91-64 | SUMMARY alone | command | `git show --name-status` c8990047a5 | yes | ✅ green |
| 91-06-T3 | 91-06 | 6 | RCEND-02 | T-91-45..46 | classification FINDINGS 0; run record by code | classification | `./.venv/Scripts/python.exe -B .planning/phases/91-human-journey-checkpoint-end-suite/91-PREREG-CHECK.py.txt --classify ...` -> `FINDINGS 0` | yes | ✅ green |
| 91-07-T1 | 91-07 | 7 | RCEND-02 | T-91-54..57 | node record and CLASS output committed (C91-R) | classification | `$SP/91-07-record.py --check-only` -> `RECORD_OK`, `READBACK_NODES 10408` | yes | ✅ green |
| 91-07-T2 | 91-07 | 7 | RCEND-02 | T-91-58..59 | gates, credential sweep, recurrence test | gates | `tests/test_planning_record_frontmatter.py`; credential sweep node | yes | ✅ green |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [x] `91-JOURNEY-CHECK.py.txt` (`--rehearse`, `--check-record`, `--self-test`) — RCEND-01
- [x] `91-PREREG-CHECK.py.txt` (CHECK91, from CHECK86 bytes, RED-first `--self-test`) — RCEND-02
- [x] Fix-plan RED tests in their existing test files, with shard-6 `collected` / `unsharded_collected` bumps

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| Real-browser journey across eight screens and both downloads; refusal set shows coded pages | RCEND-01 | D89-09: only the developer judges real-browser use | Journey packet; developer launches the console in their own PowerShell window (D91-06) |
| Keyboard flow, focus visibility, contrast | RCEND-01 | D89-09 | Packet per-step keyboard and contrast notes |
| Usability | RCEND-01 | Human judgement | Three-question sitting (D91-07), verbatim record (D91-10) |

---

## Validation Sign-Off

- [x] All tasks have `<automated>` verify or Wave 0 dependencies
- [x] Sampling continuity: no 3 consecutive tasks without automated verify
- [x] Wave 0 covers all MISSING references
- [x] No watch-mode flags
- [x] Feedback latency < 120s
- [x] `nyquist_compliant: true` set in frontmatter

**Approval:** approved at the Phase 91 close
