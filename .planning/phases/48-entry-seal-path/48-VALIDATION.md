---
phase: 48
slug: entry-seal-path
status: draft
nyquist_compliant: true
wave_0_complete: true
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
- **Max feedback latency:** < 60 s for quick runs (one edited file); every longer run (the
  crash matrix, any multi-file run, the phase gate) is background-only and is judged from its
  output file's final summary line.

---

## Per-Task Verification Map

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---------|------|------|-------------|------------|-----------------|-----------|-------------------|-------------|--------|
| 48-01-T1 | 48-01 | 1 | HSEAL-01, HSEAL-02, HSEAL-03, HSEAL-05, HSEAL-06 | T-48-01..05, T-48-09 | src change matches the rehearsed AST figures (14 sites, handler 3, 8 exits, placement rule []); only the F1-F5/F9 nodes go red | static + regression | `./.venv/Scripts/python.exe "$SP/plan48-01-rehearse.py" src/hayes_verify/run_service_entry.py`, then all `tests/test_run_service_*.py` (background) | ✅ (script created in-task) | residual, ruled (54-CHECKPOINT-NYQ.md NYQ 48:46) |
| 48-01-T2 | 48-01 | 1 | HSEAL-01, HSEAL-02, HSEAL-03 | T-48-01, T-48-02, T-48-03, T-48-04 | no package beside a binding refusal; corpus difference refused before publish; no coded cause re-coded RAISED; a failure in each `_run_opened` coded or SEALED seal escapes, never RAISED; `main` prints one envelope, exit 36, `err == ""`, for a second failure inside the handler and for a failure in the SEALED seal; R48-06 replay STOP_DIFFERS | integration + static + load-bearing | `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_run_service_retained_seal.py tests/test_run_service_entry.py tests/test_run_service_entry_gates.py tests/test_run_service_ledger.py tests/test_run_service_command.py` | ❌ W0 (14 new items, in existing files) | ✅ green |
| 48-01-T3 | 48-01 | 1 | HSEAL-03, HSEAL-05, HSEAL-06, HSEAL-07 | T-48-03, T-48-05, T-48-06, T-48-08 | a failure in each `_existing_run` SEALED or coded FAILED seal (ordinals 3-5) escapes, never RAISED; stale set journals a spent authorization; ledger refusal 33; pin = Design B in one commit; each moved site load-bearing; T5 guard; 45 certified files unchanged | integration + static + load-bearing | `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_run_service_crash_matrix.py tests/test_run_service_single_use.py tests/test_run_service_resume.py` (background, ~264 s+) | ❌ W0 (10 new items) | ✅ green |
| 48-02-T1 | 48-02 | 2 | HSEAL-04 | T-48-13, T-48-17, T-48-18 | VERIFY pre-check added with existing codes only; site/handler/exit figures unchanged; only F6-F8 go red | static + regression | `./.venv/Scripts/python.exe "$SP/plan48-01-rehearse.py" src/hayes_verify/run_service_entry.py`, then all `tests/test_run_service_*.py` (background) | ✅ | residual, ruled (54-CHECKPOINT-NYQ.md NYQ 48:49) |
| 48-02-T2 | 48-02 | 2 | HSEAL-04 | T-48-13, T-48-14, T-48-15 | one named test per unbound cause (35 / 34, run left open, next bound call SEALED); bound rebuild that differs and unbound applicability still FAILED | integration + load-bearing | `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_run_service_resume.py tests/test_run_service_retained_recovery.py tests/test_run_service_retained_gaps.py` | ❌ W0 (8 new items) | ✅ green |
| 48-02-T3 | 48-02 | 2 | CR43-09 (D48-07) | T-48-16 | the module docstring names every file the entry reads; two in-memory plants fail it | static + load-bearing | `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_run_service_entry_gates.py` | ❌ W0 (2 new items) | ✅ green |
| 48-03-T1 | 48-03 | 3 | HSEAL-01..07, CR43-09 | T-48-24, T-48-26, T-48-27 | D48-08 gate: every `tests/test_run_service_*.py` + both v6 closing tests, 0 failed, uncut | regression (phase gate) | `./.venv/Scripts/python.exe -m pytest -q -rA --durations=25 -p tests.aa4_suite_netblock tests/test_run_service_*.py tests/test_v6_closing_packet.py tests/test_v6_closing_gate.py` (background, 15-60 min, no timeout wrapper) | ✅ | ✅ green |
| 48-03-T2 | 48-03 | 3 | HSEAL-01, HSEAL-04, HSEAL-07 | T-48-22, T-48-23, T-48-25 | pin changed in exactly one commit and equals Design B; R48-01/03/05/06, D48-05, D44-14a-d quoted as exact single-line substrings with pre-registered sha256 prefixes | record check + self-test | `./.venv/Scripts/python.exe .planning/phases/48-entry-seal-path/48-PIN-DELTA-CHECK.py.txt` and `... --self-test` (`SELF-TEST 5/5`) | ❌ W0 (created in-task) | ✅ green |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [x] New tests in existing files only (a new test file breaks the shard partition): the HSEAL-01..07
  and CR43-09 rows of `48-RESEARCH.md` § Phase requirements → test map marked ❌.
- [x] Shard-6 AST-floor headroom is 133 items. Planned additions: 24 collected items in 48-01
  (14 in Task 2, 10 in Task 3), 10 in 48-02 (8 in Task 2, 2 in Task 3), 0 in 48-03; total
  34. The floor goes from 1602 to at most 1636, against 1735 recorded. No other shard changes.

---

## Manual-Only Verifications

All phase behaviors have automated verification.

---

## Validation Sign-Off

- [x] All tasks have `<automated>` verify or Wave 0 dependencies
- [x] Sampling continuity: no 3 consecutive tasks without automated verify
- [x] Wave 0 covers all MISSING references
- [x] No watch-mode flags
- [x] Feedback latency < 60 s for quick runs; longer runs background-only
- [x] `nyquist_compliant: true` set in frontmatter

**Approval:** Nyquist-compliant with ruled residuals (54-NYQUIST-MAP.md; 54-CHECKPOINT-NYQ.md at fe62f369bf)
