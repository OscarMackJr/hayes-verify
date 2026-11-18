---
phase: 50
slug: test-governance-expected-failures-nyquist
status: draft
nyquist_compliant: true
wave_0_complete: true
created: 2026-11-05
---

# Phase 50 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution. Derived from `50-RESEARCH.md` § Validation Architecture.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest 8.4.2 on CPython 3.12.10 (venv) |
| **Config file** | `pyproject.toml` (never edited); plugin `tests/aa4_suite_netblock.py` |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock <the plan's files>` (run in the background if over 1 min) |
| **Full suite command** | The D50-15 gate: one background, uncut run of `tests/test_run_service_*.py`, `tests/test_suite_shard_*.py`, `tests/test_demo3_debt_suite_measurement.py`, `tests/test_v6_closing_packet.py`, `tests/test_v6_closing_gate.py` and the 8 files holding the 13 ids (`tests/test_demo0_*.py` added only if an HXF fix touches DEMO-0). The governed six-shard suite belongs to Phase 51. |
| **Estimated runtime** | The 13-id run alone took 1137.64 s at research; the gate is expected to take 1.5–3 h after the move |

---

## Sampling Rate

- **After every task commit:** run the touched file(s) alone, then `tests/test_lint_line_length_regression.py` after lint.
- **After every plan wave:** run the plan's files plus `tests/test_suite_shard_partition.py`. For the crash-matrix and pins plan, also run `tests/test_run_service_retained_gates.py`.
- **Before `/gsd-verify-work`:** the D50-15 gate is green apart from the pre-registered expected failures.
- **R50-07:** one extra background run of the test files named in `40-VALIDATION.md` to `46-VALIDATION.md` that the gate does not cover. It runs after the last code commit and before the Nyquist edits.

---

## Per-Task Verification Map

Filled by the planner per plan. Requirement → test map from research:

| Req | Behavior | Test Type | Automated Command | File Exists | Status |
|-----|----------|-----------|-------------------|-------------|--------|
| HTST-01 | non-(win32, 3.12) pairs fail by name | unit | crash matrix, enumeration test (new) | ✅ | ✅ green |
| HTST-02 | each new spelling planted → one site; HEAD has 0 | unit + real-tree | crash matrix, introspection tests (new) | ✅ | ✅ green |
| HTST-03 | a CRLF-only change on a non-allowlisted copy is reported; an allowlisted one passes; HEAD leg | unit + real-tree | `tests/test_run_service_pins.py`, crash matrix head-blob | ✅ | ✅ green |
| HTST-04 | each tool fix and each self-evidence plant | unit | six_tools, command, store_gates, retained tests | ✅ | ✅ green |
| HTST-05 | no `summary_line` carries ` (h:mm:ss)` | unit | six_tools + partition | ✅ | ✅ green |
| HXF-01 | diagnosis record | record | 13-id run, pre-registered `13 failed` | n/a | residual, ruled (54-CHECKPOINT-NYQ.md NYQ 50:48) |
| HXF-02 | new constant pinned by literal; a fixed id that fails again is reported | unit | six_tools (re-plan after the checkpoint) | ✅ | ✅ green |
| HNYQ-01 | flags and markers; 43 `post_state` | record | byte check + `47-DEBT-ALL-CHECK.py.txt` | n/a | ✅ green |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

Existing infrastructure covers all phase requirements. No new test file is needed (research § shard arithmetic; shard-6 AST-floor margin is 74).

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| EMS HEAD, branch and porcelain count, before and after | HXF-02 / SC4 | The guard denies agent commands that name the tree (D50-14, R50-05) | The developer runs the agent-prepared `!` command before 50-01 and after the last HXF fix plan |
| Fix-or-keep per cluster | HXF-02 | Developer ruling (D50-03) | Blocking `checkpoint:human-verify` after the diagnosis commit |
| Nyquist residuals | HNYQ-01 | Developer ruling (D50-13) | Blocking end-of-phase checkpoint |

---

## Validation Sign-Off

- [x] All tasks have `<automated>` verify or Wave 0 dependencies
- [x] Sampling continuity: no 3 consecutive tasks without automated verify
- [x] Wave 0 covers all MISSING references
- [x] No watch-mode flags
- [x] Feedback latency within the background-run rule
- [x] `nyquist_compliant: true` set in frontmatter

**Approval:** Nyquist-compliant with ruled residuals (54-NYQUIST-MAP.md; 54-CHECKPOINT-NYQ.md at fe62f369bf)
