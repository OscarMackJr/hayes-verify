---
phase: 45
slug: live-entry-on-recorded-responses-closing-re-measurement
status: draft
nyquist_compliant: false
wave_0_complete: false
created: 2026-10-31
---

# Phase 45 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution. Derived from
> `45-RESEARCH.md` § Validation Architecture. The planner fills the per-task map.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest 8.4.2, jsonschema Draft 2020-12 |
| **Config file** | `pyproject.toml` (`addopts = "--basetemp=.pytest-temp"`; pass no `--basetemp` of your own) |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock -p no:cacheprovider tests/test_run_service_gates.py tests/test_run_service_entry_gates.py tests/test_run_service_pins.py` |
| **Full suite command** | six shards via `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md`, always backgrounded (about 5.5 h serial) |
| **Estimated runtime** | quick run about 14 s (34 passed at research time) |

---

## Sampling Rate

- **After every task commit:** the quick run plus the touched test files. Lint only the edited files
  (`ruff check <file>`, never `--fix`). Then run the line-length regression gate.
- **After every plan wave:** all `tests/test_run_service_*.py`, backgrounded, one pytest process at a time.
- **After the new module lands:** all `tests/test_demo0_*.py` in background, and the tripwire
  `tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set`.
- **Before `/gsd-verify-work`:** the SHARD-05 six-shard measurement itself at the frozen commit.
- **Max feedback latency:** 60 s for task-level checks. Longer runs are backgrounded.

---

## Per-Task Verification Map

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---------|------|------|-------------|------------|-----------------|-----------|-------------------|-------------|--------|
| (filled by the planner from the plans' `<verify>` fields) | | | | | | | | | ⬜ pending |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [ ] `tests/test_run_service_retained.py`: LIVE-02 and LIVE-03 digest, binding and refusal tests
- [ ] `tests/test_run_service_retained_gates.py`: LIVE-04 flag-set, no-mode and transport-import AST gates, each with a planted violation
- [ ] a stage-1 driver under `tests/` (LIVE-01), using `RecordedOpener` under the netblock
- [ ] a new judge test for `SUITE-MEASURE-PHASE-45.json` (SHARD-05), committed after the measurement
- [ ] each new test file assigned in `tests/suite_shards.json` and in the `.planning/suite-runtime` estimates
- [ ] in-memory planted fixtures: a non-UTF-8 blob, a tampered body, and a record with no retained response

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| An unexpected shard failure, or a failed id outside `EXPECTED_FAILED_IDS`, gets a ruling | SHARD-05 | D45-12: stops for a developer ruling | Stop before writing any record, and ask with the orchestrator's own AskUserQuestion |

*Everything else has automated verification.*

---

## Validation Sign-Off

- [ ] All tasks have an `<automated>` verify step or a Wave 0 dependency
- [ ] Sampling continuity: no 3 consecutive tasks without an automated verify
- [ ] Wave 0 covers every MISSING reference
- [ ] No watch-mode flags
- [ ] Task-level feedback latency is under 60 s
- [ ] `nyquist_compliant: true` is set in the frontmatter

**Approval:** pending
