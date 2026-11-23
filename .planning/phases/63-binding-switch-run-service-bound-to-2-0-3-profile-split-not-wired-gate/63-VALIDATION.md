---
phase: 63
slug: binding-switch-run-service-bound-to-2-0-3-profile-split-not-wired-gate
status: draft
nyquist_compliant: false
wave_0_complete: false
created: 2026-11-23
---

# Phase 63 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution.
> Source: 63-RESEARCH.md § Validation Architecture, adjusted for 63-RULINGS-PLAN.md (R63-01..04).

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest 8.4.2 |
| **Config file** | `pyproject.toml` (`testpaths = ["tests"]`; `addopts` owns `--basetemp=.pytest-temp`, so never pass a basetemp flag) |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_ems_v2_decision_reader_purity.py tests/test_ems_v2_run_records_purity.py` |
| **Seam quick command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_run_service_applicability_pin.py tests/test_run_service_entry_sources.py tests/test_run_service_request.py tests/test_run_service_request_gates.py tests/test_run_service_pins.py` |
| **Full phase set** | runs A, B and C as in `62-WREG-BASELINE-RUN.txt` (run A command at :8). Always run them in the background with run_in_background, one pytest at a time. |
| **Estimated runtime** | quick < 60 s; seam quick a few minutes; runs A+B+C about 1 h or more |

---

## Sampling Rate

- **After every task commit:** the quick command for the files the task edits. Lint only those files, with
  `./.venv/Scripts/python.exe -m ruff check <edited files>`; never `--fix`, never repo-wide. Then run
  `tests/test_lint_line_length_regression.py`.
- **After every plan wave:**
  - the seam quick command, plus `tests/test_ems_v2_*.py` and `tests/test_run_service_pins.py`;
  - the dispatch check `./.venv/Scripts/python.exe -B .planning/phases/62-translation-dispatch-rule-ems-v2-run-records-builder-2-0-3-records-file/62-DISPATCH-CHECK.py.txt --end HEAD`, which must print `PROBLEMS 0`.
- **Phase gate:**
  - runs A, B and C, compared node by node with the Phase 62 baseline using `62-WREG-COMPARE.py.txt`;
  - every red must be on the R63-02 carried list of 98 nodes, be the R63-04 packet node, or be an R62-B1 demo0 red. Any other red goes to the developer by name.
  - Read the pytest summary line itself, never a piped exit code.
- **Max feedback latency:** 60 s for the per-task quick command.

---

## Per-Requirement Verification Map

The planner fills in task IDs. Each row's command must appear in a task's `<automated>` verify.

| Requirement | Behavior | Test Type | Automated Command | File Exists |
|-------------|----------|-----------|-------------------|-------------|
| WBIND-01 / WREC-01 install | Installed bytes equal the staged bytes. The sha pin is the f1570977 constant. The new 2.0.3 constants equal the builder's triple. 21 records, ids equal `APPROVED_CONTROL_IDS`, uniform stamp. | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_run_service_applicability_pin.py` | new tests in an existing file |
| WBIND-01 SC1 | Leg 1: the real v1 bytes, from the R63-01 fixture copy `docs/ems_v2/ems_v2_run_records_v1_negative_control.json` (sha 149c4187), are refused with `SVC_APPLICABILITY_FILE_DIGEST_MISMATCH`. Leg 2: the staged bytes with a v1 citation and a monkeypatched sha are refused with `SVC_APPLICABILITY_FILE_NOT_BOUND`. Each leg is disarmed and restored in memory. | unit | same file | new |
| WBIND-01 (R63-03) | The `PINNED_LEGS` pinned-file legs in `tests/test_run_service_command.py` stay green through the helper-only blob-constant change. | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_run_service_command.py -k "pinned"` | existing |
| SC4 | Closures and module lists unchanged. | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_run_service_entry_gates.py tests/test_run_service_retained_closure.py tests/test_run_service_pins.py "tests/test_run_service_crash_matrix.py::test_the_run_service_import_closure_holds_only_tracked_src" "tests/test_run_service_crash_matrix.py::test_the_tracked_run_service_files_are_pinned"` | existing |
| WSPLIT-01 | Each pin is checked in its own place, with load-bearing legs. The record at `docs/ems_v2/ems_v2_pin_split_record.md` states the Q4 split and cites D63-01. | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_run_service_entry_sources.py tests/test_run_service_request.py` | new |
| WSPLIT-01 | The profile and its ruling record are byte-unchanged. | command | `git diff --quiet f46c390cc9ff84dcc0f3632525f55a8a33dd0f8c HEAD -- docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json .planning/phases/23-supported-control-profile-its-approval-gate/23-CHECKPOINT-PROFILE-REVIEW.md` exits 0 | command |
| WGATE-01 | An exact list of src and test paths names the reader, and a planted extra file is refused. The reader is outside every `run_service_*` import closure, and a planted import is refused. | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_ems_v2_decision_reader_purity.py` | new |
| D63-04 | Plants using `match`, `global`/`nonlocal` and attribute stores are refused, and each is red against the old gate first. The nine writer-only names are pinned. | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_ems_v2_run_records_purity.py` | new |
| WREG-01 | No unnamed outcome change. | script | `./.venv/Scripts/python.exe -B .planning/phases/62-translation-dispatch-rule-ems-v2-run-records-builder-2-0-3-records-file/62-WREG-COMPARE.py.txt` against the Phase 62 baseline, plus the R63-02 ruled list | existing tool |
| R63-02 | No golden and no out-of-seam digest constant is edited. | command | `git diff --quiet 1fa7bda9f2 HEAD -- docs/run_service/TERMINAL_RECORD_GOLDEN.json docs/demo3/FIXTURE_RUN_PACKAGE.json` exits 0 | command |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [ ] The new tests above go into existing seam files (no new test file, so no R62-01 shard row).
- [ ] `docs/ems_v2/ems_v2_pin_split_record.md` (WSPLIT-01 record).
- [ ] `docs/ems_v2/ems_v2_run_records_v1_negative_control.json`, a byte copy of the 149c4187 file (R63-01). It is
      created in the swap commit, before the installed path is overwritten.

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| Disposition of any red not on the R63-02 list, including further closing-packet nodes (R63-04) | WREG-01 | Developer-owned ruling (D63-03) | The orchestrator asks per node through its own AskUserQuestion and records the answer verbatim. It is never agent-ruled and never auto-approved. |

---

## Validation Sign-Off

- [ ] All tasks have `<automated>` verify or Wave 0 dependencies
- [ ] Sampling continuity: no 3 consecutive tasks without automated verify
- [ ] Wave 0 covers all MISSING references
- [ ] No watch-mode flags
- [ ] Feedback latency < 60s
- [ ] `nyquist_compliant: true` set in frontmatter

**Approval:** pending
