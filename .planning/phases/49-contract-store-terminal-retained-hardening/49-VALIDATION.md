---
phase: 49
slug: contract-store-terminal-retained-hardening
status: draft
nyquist_compliant: true
wave_0_complete: true
created: 2026-11-05
---

# Phase 49 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution. Drawn from
> `49-RESEARCH.md` § Validation Architecture; the per-task map is filled by the planner.
> Gate criterion per R49-03 (`49-RULINGS-PLAN.md`).

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest 8.4.2 on CPython 3.12.10 (`./.venv/Scripts/python.exe`) |
| **Config file** | `pyproject.toml` (owns `--basetemp`; never pass one) |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q --tb=short -p tests.aa4_suite_netblock tests/<edited file>.py` |
| **Phase gate command (D49-12)** | `./.venv/Scripts/python.exe -m pytest -q --tb=short -p tests.aa4_suite_netblock tests/test_run_service_*.py tests/test_v6_closing_packet.py tests/test_v6_closing_gate.py tests/test_demo0_*.py` — one `run_in_background` run, no other pytest alive |
| **Estimated runtime** | quick runs under 60 s each; gate ~1.5-2.5 h (run-service + v6 measured 962 s; demo0 1119 tests, >65 min) |

---

## Sampling Rate

- **After every task commit:** quick runs of the files the task edited.
- **After every plan:** the plan's files plus `tests/test_run_service_entry_gates.py` and `tests/test_run_service_pins.py`; the crash matrix only in the background, and only after `src/` is committed.
- **Phase gate:** the D49-12 command. Per R49-03 it passes when every failure is exactly
  `tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value` and
  `tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected`, recorded verbatim with the
  observed EMS HEAD; any other failure fails the gate. Never judge from a piped exit code.
- **Max feedback latency:** 60 s per task (background anything longer).

---

## Per-Task Verification Map

Filled by the planner from `49-RESEARCH.md` § Phase requirements to test map.

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---------|------|------|-------------|------------|-----------------|-----------|-------------------|-------------|--------|
| 49-01-T1 | 49-01 | 1 | HCON-01, HCON-02, HRET-03 | T-49-16, T-49-19 | `.git` refused on every surface; run ids unchanged | measure + regression | `$SP/p49-01-measure.py --after` | scratch | ✅ green |
| 49-01-T2 | 49-01 | 1 | HCON-01 | T-49-01, T-49-02, T-49-16 | stage 1, scope and identity pinned; case accept evidence | unit + load-bearing | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_run_service_request.py tests/test_run_service_authorization.py tests/test_run_service_identity.py` | yes | ✅ green |
| 49-01-T3 | 49-01 | 1 | HCON-02, HCON-01, HRET-03 | T-49-17, T-49-18, T-49-14 | `is_legal` total; three-schema leg; sorted `required` | unit + load-bearing | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_run_service_lifecycle.py tests/test_run_service_retained_gates.py` | yes | ✅ green |
| 49-02-T1 | 49-02 | 2 | HSTO-01, HSTO-02 | T-49-15 | line pins 167/200/317 unmoved; red set = F1's three | regression | `$SP/p49-02-measure.py --lines-only`; 54-02: `tests/test_run_service_store_gates.py::test_the_49_02_commit_kept_the_three_cited_store_lines`, `tests/test_run_service_store_gates.py::test_the_cited_store_line_check_is_load_bearing` | scratch | residual, ruled (54-CHECKPOINT-NYQ.md NYQ 49:51) |
| 49-02-T2 | 49-02 | 2 | HSTO-01 | T-49-03, T-49-04, T-49-22 | package into a terminal run refused; F1 tree identical | unit + load-bearing | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_run_service_store_sealed.py tests/test_run_service_resume.py` | yes | ✅ green |
| 49-02-T3 | 49-02 | 2 | HSTO-02 | T-49-05, T-49-06 | non-file manifest NOT_INTACT from five readers; journal round trip | unit + load-bearing | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_run_service_store_records.py tests/test_run_service_store_journal.py` | yes | ✅ green |
| 49-03-T1 | 49-03 | 3 | HTRM-02 | T-49-09, T-49-25, T-49-28 | location gate by name, 0 new hits; 8-pair plant matrix | static + plant | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_run_service_entry_gates.py` | yes | ✅ green |
| 49-03-T2 | 49-03 | 3 | HTRM-02 | T-49-26, T-49-27 | bindings guard plants; all five residuals; demo3 refusal counted | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_run_service_entry.py tests/test_run_service_replay.py` | yes | ✅ green |
| 49-04-T1 | 49-04 | 4 | HTRM-01, HTRM-02 | T-49-07, T-49-08, T-49-33 | 14 seal codes; red set = F2-F6 | regression | `$SP/p49-04-check.py` | scratch | residual, ruled (54-CHECKPOINT-NYQ.md NYQ 49:56) |
| 49-04-T2 | 49-04 | 4 | HTRM-01, HTRM-02 | T-49-07, T-49-08, T-49-32 | swapped SEALED package is a content mismatch; CR43-10 | unit + load-bearing | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_run_service_terminal.py tests/test_run_service_terminal_gates.py` | yes | ✅ green |
| 49-04-T3 | 49-04 | 4 | HTRM-01 | T-49-31 | F2/F3; v6 closing files untouched and green | regression | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_run_service_replay.py tests/test_run_service_resume.py` | yes | ✅ green |
| 49-05-T1 | 49-05 | 5 | HRET-01, HRET-02, HRET-03, HTRM-02 | T-49-40 | every P0 retained gap now a coded refusal | measure + regression | `$SP/p49-05-measure.py --after` | scratch | ✅ green |
| 49-05-T2 | 49-05 | 5 | HRET-01, HRET-02, HRET-03 | T-49-10, T-49-11, T-49-12, T-49-38 | forged method, eight look-alikes, None dir, deep JSON refused | unit + load-bearing | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_run_service_retained_gaps.py tests/test_run_service_retained_gaps_two.py` | yes | ✅ green |
| 49-05-T3 | 49-05 | 5 | HRET-03 | T-49-37, T-49-39 | base64 newline rule, int index version, replay rule scope | unit + load-bearing | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_run_service_retained.py` | yes | ✅ green |
| 49-06-T1 | 49-06 | 6 | all nine | T-49-43, T-49-47, T-49-48 | D49-12 gate passes R49-03 | phase gate (background) | `./.venv/Scripts/python.exe $PH/49-RECORD-CHECK.py.txt --gate "$SP/g49.txt"` | created by task | residual, ruled (54-CHECKPOINT-NYQ.md NYQ 49:62) |
| 49-06-T2 | 49-06 | 6 | all nine | T-49-13, T-49-44, T-49-45, T-49-46 | record quotes, items with file:line, forbidden paths unchanged | record check | `./.venv/Scripts/python.exe $PH/49-RECORD-CHECK.py.txt` | created by task | ✅ green |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

No framework gaps; all new tests go in existing files (no new test file, shard partition). Wave 0 is
the pre-registration, committed before any `src/` edit: the two fixture run ids, the 0/0/0
location-gate counts (R49-02 by-name reading), 24 of 24 fixture sources passing the D49-10 allowlist,
shard-6 headroom 105, and the 12 GET provenance files (`49-RESEARCH.md` § A, D, E, F, G).

---

## Manual-Only Verifications

All phase behaviors have automated verification.

---

## Validation Sign-Off

- [x] All tasks have `<automated>` verify or Wave 0 dependencies
- [x] Sampling continuity: no 3 consecutive tasks without automated verify
- [x] Wave 0 covers all MISSING references
- [x] No watch-mode flags
- [x] Feedback latency < 60s
- [x] `nyquist_compliant: true` set in frontmatter

**Approval:** Nyquist-compliant with ruled residuals (54-NYQUIST-MAP.md; 54-CHECKPOINT-NYQ.md at fe62f369bf)
