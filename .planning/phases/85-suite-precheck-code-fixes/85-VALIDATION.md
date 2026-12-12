---
phase: 85
slug: suite-precheck-code-fixes
status: draft
nyquist_compliant: false
wave_0_complete: false
created: 2026-12-12
---

# Phase 85 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution.
> Source: `85-RESEARCH.md` § Validation Architecture. The planner fills the per-task map.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest `>=8,<9`; the DEBT72 and SIT84 checkers have their own `--self-test` |
| **Config file** | `pyproject.toml` (it owns `--basetemp=.pytest-temp`; never pass `--basetemp`) |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q --tb=short -p tests.aa4_suite_netblock <file>[::node]` |
| **Full suite command** | none in this phase (v7.2 Q5: the one governed suite is Phase 86's end suite) |
| **Estimated runtime** | seconds per file (read model ~3 s, driver ~3 s, recurrence ~12.5 s, purity ~0.3 s); crash matrix ~264 s, run once in the background at the phase gate |

---

## Sampling Rate

- **After every task commit:** the touched file's own test file, plus RED/GREEN evidence for that task saved in the scratchpad.
- **After every plan:** that plan's requirement rows below, plus `tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record`, plus `tests/test_suite_shard_partition.py`, plus `ruff check` on the edited files only.
- **Phase gate:**
  - the D5GOV-01 four, the line-length regression gate and the recurrence test;
  - both checkers, run with `--self-test` and with `--check-record` (`PROBLEMS 0`);
  - `git diff --quiet` over the frozen Phase 84 and v7.1 records;
  - the committed walk printing `DANGLING 0`.
- **Never in this phase:** the full suite.
- **One pytest process at a time.** The guard enforces this.

---

## Per-Task Verification Map

| Req ID | Behavior | Test Type | Automated Command | File Exists | Status |
|--------|----------|-----------|-------------------|-------------|--------|
| CDFIX-01 | the AUD71-5 test leaves no dangling link | unit (new named) | `tests/test_v67_consumption_record.py` (new node) | ❌ W0 | ⬜ pending |
| CDFIX-01 | the sweep still passes | sweep | `tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record` | ✅ | ⬜ pending |
| CDFIX-01 | the walk prints `DANGLING 0` after the run | command | `./.venv/Scripts/python.exe -B scripts/suite_dangling_walk.py` | ❌ W0 | ⬜ pending |
| CDFIX-01 | walk and precheck fixtures (planted link, wrong head, porcelain mismatch, foreign venv process) | unit | `tests/test_suite_precheck_scripts.py` | ❌ W0 | ⬜ pending |
| CDFIX-02 | coded refusal per key, plus deep nesting | unit | `tests/test_demo5_read_model.py` (new nodes) | ❌ W0 | ⬜ pending |
| CDFIX-02 | purity and profile boundaries | structural | `tests/test_demo5_purity.py`, `tests/test_demo1a_profile_boundaries.py` | ✅ | ⬜ pending |
| CDFIX-03 | exit codes 7/8/9/10, stage token, empty output dir | unit over fixture stores | `tests/test_demo5_real_render_driver.py` (new nodes) | ❌ W0 | ⬜ pending |
| CDFIX-04 | the 11 recurrence-test findings | unit | `tests/test_planning_record_frontmatter.py` | ✅ (new plants W0) | ⬜ pending |
| CDFIX-04 | DEBT72 | self-test + record | `.planning/v7.2-RECORD-DEBT-CHECK.py.txt --self-test` / `--check-record` gives `PROBLEMS 0` | ✅ | ⬜ pending |
| CDFIX-04 | SIT84 | self-test + record | `84-SITTING-CHECK.py.txt --self-test` / `--check-record` gives `PROBLEMS 0` | ✅ | ⬜ pending |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [ ] `scripts/suite_dangling_walk.py`, `scripts/suite_precheck.py`, `tests/test_suite_precheck_scripts.py` (shard-1, with an estimates row)
- [ ] RED evidence directory in the scratchpad: one file per finding, with its AssertionError/FAIL count and a grep showing zero tracebacks
- [ ] Extract-then-plant seams land as commits that do not change behaviour, before their plants

---

## Manual-Only Verifications

All phase behaviors have automated verification.

---

## Validation Sign-Off

- [ ] All tasks have `<automated>` verify or Wave 0 dependencies
- [ ] Sampling continuity: no 3 consecutive tasks without automated verify
- [ ] Wave 0 covers all MISSING references
- [ ] No watch-mode flags
- [ ] Feedback latency < 300s
- [ ] `nyquist_compliant: true` set in frontmatter

**Approval:** pending
