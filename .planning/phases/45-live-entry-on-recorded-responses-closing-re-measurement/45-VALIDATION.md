---
phase: 45
slug: live-entry-on-recorded-responses-closing-re-measurement
status: draft
nyquist_compliant: true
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
| 45-01-T1 | 45-01 | 1 | LIVE-03 | T-45-03 | new pin values predicted from HEAD bytes before any edit | scratch capture | `grep -cE "^MAP (570ccc...|f92ab...|beb795...) " $SP/p45-01-map.txt` (3 pairs) | scratch | ⬜ pending |
| 45-01-T2 | 45-01 | 1 | LIVE-03 | T-45-01, T-45-02 | 13th field required, null or 64-hex; drift binding 11 | unit + schema | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_run_service_chain.py tests/test_run_service_recovery.py tests/test_run_service_store_records.py` | ✅ existing files | ✅ green |
| 45-01-T3 | 45-01 | 1 | LIVE-03 | T-45-03, T-45-04 | only the named pins move, by the map | regression | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_run_service_store_sealed.py tests/test_run_service_terminal.py tests/test_run_service_identity.py tests/test_run_service_ledger.py` (+ every `tests/test_run_service_*.py` in background) | ✅ | ✅ green |
| 45-02-T1 | 45-02 | 2 | LIVE-01, LIVE-02 | T-45-05, T-45-07, T-45-08, T-45-11 | stage 1 retains with content; both digest equalities | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_run_service_retained.py` | ✅ (created) | ✅ green |
| 45-02-T2 | 45-02 | 2 | LIVE-02 | T-45-06, T-45-09, T-45-10 | every refusal has its own code; seven load-bearing legs | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_run_service_retained_refusals.py tests/test_run_service_retained.py` | ✅ (created) | ✅ green |
| 45-02-T3 | 45-02 | 2 | LIVE-02 | T-45-12, T-45-13, T-45-14 | pure module inside the entry closure; tripwire 60 | static gate | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_run_service_retained_closure.py tests/test_demo1a_profile_boundaries.py tests/test_run_service_gates.py tests/test_run_service_pins.py` | ✅ (created) | ✅ green |
| 45-03-T1 | 45-03 | 3 | LIVE-01, LIVE-03, LIVE-04 | T-45-16, T-45-17, T-45-19 | acceptance binding, target refusal, one optional flag | integration | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_run_service_retained_entry.py tests/test_run_service_command.py` | ✅ (created) | ✅ green |
| 45-03-T2 | 45-03 | 3 | LIVE-02 | T-45-18, T-45-22, T-45-23 | stage 2 in both seams; closure 18 | integration + gate | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_run_service_retained_entry.py tests/test_run_service_entry_gates.py tests/test_run_service_ledger.py` | ✅ | ✅ green |
| 45-04-T1 | 45-04 | 4 | LIVE-03 | T-45-24, T-45-25 | no inner document without the outer record (SC3) | integration | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_run_service_retained_seal.py tests/test_run_service_retained_entry.py tests/test_run_service_terminal.py` | ✅ (created) | ✅ green |
| 45-04-T2 | 45-04 | 4 | LIVE-02, LIVE-03 | T-45-27, T-45-28, T-45-29 | resume, rebuild, replay run stage 2 | integration | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_run_service_retained_recovery.py tests/test_run_service_resume.py tests/test_run_service_replay.py` | ✅ (created) | ✅ green |
| 45-04-T3 | 45-04 | 4 | LIVE-03 | T-45-26, T-45-30 | stage 2 the only retained-path caller of the demo3 build | static gate | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_run_service_retained_gates.py tests/test_run_service_ledger.py tests/test_run_service_entry_gates.py` | ✅ (created) | ✅ green |
| 45-05-T1 | 45-05 | 5 | LIVE-01, LIVE-04 | T-45-32, T-45-33, T-45-34 | transport byte-unchanged; no network; same path below the opener | gate | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_run_service_retained_gates.py` | ✅ (45-04) | ✅ green |
| 45-05-T2 | 45-05 | 5 | LIVE-04 | T-45-35, T-45-36, T-45-37 | no live mode; transport importers pinned; four classes supplied | gate | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_run_service_retained_gates.py tests/test_run_service_command.py` | ✅ | ✅ green |
| 45-06-T1 | 45-06 | 6 | SHARD-05 | T-45-38, T-45-39 | `--phase` default 40; Phase 40 record rebuilds byte for byte | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_suite_shard_six_tools.py tests/test_suite_shard_six_measurement.py` | ✅ | ✅ green |
| 45-06-T2 | 45-06 | 6 | SHARD-05 | T-45-40, T-45-41 | phase gate clean outside the 13 ids | gate | `./.venv/Scripts/python.exe "$SP/45-06-gate-compare.py"` (prints `UNEXPECTED []`, `ERRORS []`) | scratch | ⬜ pending |
| 45-07-T1 | 45-07 | 7 | SHARD-05 | T-45-44, T-45-45, T-45-47 | six shards at one frozen commit (orchestrator, main session) | full suite | `./.venv/Scripts/python.exe scripts/suite_shard_tools.py union-check ...` (prints `PROBLEMS 0`) | ✅ tool | ⬜ pending |
| 45-07-T2 | 45-07 | 7 | SHARD-05 | T-45-42 | record written by code; ceiling reported as measured | tool | `measure-record --phase 45` then the record read-back | ✅ tool | ⬜ pending |
| 45-07-T3 | 45-07 | 7 | SHARD-05 | T-45-42, T-45-43, T-45-46 | judge pinned to the record and frozen commit | judge | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_suite_shard_phase45_measurement.py tests/test_suite_shard_six_measurement.py tests/test_suite_shard_partition.py` | ❌ (created after the measurement) | ✅ green |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [x] `tests/test_run_service_retained.py`: LIVE-02 and LIVE-03 digest, binding and refusal tests
- [x] `tests/test_run_service_retained_gates.py`: LIVE-04 flag-set, no-mode and transport-import AST gates, each with a planted violation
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

**Approval:** residual outcome in 50-CHECKPOINT-NYQ.md (NYQ 45): Accept as ruled residuals
