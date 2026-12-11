---
phase: 83
slug: end-suite-disposition-closure
status: draft
nyquist_compliant: false
wave_0_complete: false
created: 2026-12-10
---

# Phase 83 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution (round 2).
> Source: `83-RESEARCH.md` § Validation Architecture.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest 8.4.2, Python 3.12.10 |
| **Config file** | `pyproject.toml` (netblock plugin `-p tests.aa4_suite_netblock`) |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock <file>::<node>` |
| **Full suite command** | six serial shards per `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md` (orchestrator only, background, never in an executor's verify set) |
| **Estimated runtime** | quick: seconds; full suite: ~5.5 h |

---

## Sampling Rate

- **After every task commit:** the task's named node (RED before, GREEN after), then its whole test file.
- **After every fix plan:** the plan's last verify set (edited files, purity, line-length gate, partition test, credential
  sweep, the two consumption sweeps, the real-render pin test last), backgrounded when over a minute, one pytest process
  at a time, the verdict read from the output file and never from a pipe.
- **Before `/gsd-verify-work`:** the six-shard end suite at the frozen commit, then `--classify` `FINDINGS 0` and the END
  check `PROBLEMS 0`.
- **Max feedback latency:** about 60 s per fix task.

---

## Per-Task Verification Map

The planner fills in the task ids. Requirement coverage is from 83-RESEARCH.md:

| Item | Requirement | Test Type | Automated Command | File Exists |
|------|-------------|-----------|-------------------|-------------|
| P83-01 | CLEND-01/02 (D83-08) | unit | `tests/test_demo5_read_model.py::test_a_deeply_nested_run_record_is_refused_unreadable` | ❌ W0 |
| P83-02 | CLEND-01/02 | unit | `tests/test_demo5_read_model.py::test_a_corrupt_packaged_schema_is_not_reported_as_a_run_record` | ❌ W0 |
| P83-03 | CLEND-01/02 | unit (mutant) | `tests/test_demo5_read_model.py::test_the_condition_code_shape_rule_refuses_before_any_lookup_on_each_branch` | ❌ W0 |
| P83-13 | CLEND-01/02 | unit | `tests/test_demo5_real_render_driver.py::test_a_failing_deliver_or_a_file_output_dir_exits_5_without_a_traceback` | ❌ W0 |
| P83-14 | CLEND-01/02 | unit | `tests/test_demo5_real_render_driver.py::test_a_malformed_result_in_the_checks_is_a_hit_not_a_traceback` | ❌ W0 |
| P83-15 | CLEND-01/02 | unit | `tests/test_demo5_real_render_driver.py::test_each_root_alone_overlapping_is_refused_by_main` | ❌ W0 |
| P83-16 | CLEND-01/02 | unit (mutant) | `tests/test_demo5_real_render_driver.py::test_deliver_leaves_no_partial_on_failure` | ❌ W0 |
| P83-17 | CLEND-01/02 | unit | `tests/test_run_service_retained_gates.py::test_each_labels_retained_use_rule_fires_alone` | ❌ W0 |
| P83-23 | CLEND-01/02 | unit | `tests/test_demo5_real_render_driver.py::test_a_claim_values_failure_is_a_hit_not_a_traceback` | ❌ W0 |
| P83-25 | CLEND-01/02 | unit | `tests/test_demo5_real_render_driver.py::test_a_non_plain_root_spelling_is_refused_by_the_overlap_check` | ❌ W0 |
| CLEND-01 | CLEND-01 | check | `83-PREREG-CHECK.py.txt --self-test / --check-record / --freeze / --classify` → `FINDINGS 0` | ❌ W0 |
| CLEND-02 | CLEND-02 | check | `.planning/v7.1-END-DISPOSITION-CHECK.py.txt --check-table` → `ROWS 65`, `EXTRA n`, `PROBLEMS 0`; `--self-test` | ❌ W0 |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [ ] ten new test functions (above), each RED first
- [ ] `83-PREREG.json` + `83-PREREG-CHECK.py.txt` (`.py.txt` under `.planning/`)
- [ ] `.planning/v7.1-END-DISPOSITION-CHECK.py.txt` and `.planning/v7.1-DISPOSITION.md`

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| Unregistered red after the freeze, or a stall | CLEND-01 (D83-04, D79-02) | a developer ruling, never agent-recorded | blocking checkpoint, one red at a time, Accept / Fix |

---

## Validation Sign-Off

- [ ] All tasks have `<automated>` verify or Wave 0 dependencies
- [ ] Sampling continuity: no 3 consecutive tasks without automated verify
- [ ] Wave 0 covers all MISSING references
- [ ] No watch-mode flags
- [ ] Feedback latency < 60s
- [ ] `nyquist_compliant: true` set in frontmatter

**Approval:** pending
