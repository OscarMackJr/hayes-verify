---
phase: 49
slug: contract-store-terminal-retained-hardening
status: draft
nyquist_compliant: true
wave_0_complete: false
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

- [ ] All tasks have `<automated>` verify or Wave 0 dependencies
- [ ] Sampling continuity: no 3 consecutive tasks without automated verify
- [ ] Wave 0 covers all MISSING references
- [ ] No watch-mode flags
- [ ] Feedback latency < 60s
- [ ] `nyquist_compliant: true` set in frontmatter

**Approval:** pending
