---
phase: 40
slug: six-shard-governed-suite
status: draft
nyquist_compliant: false
wave_0_complete: false
created: 2026-10-13
---

# Phase 40 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution.
> Source: `40-RESEARCH.md` § Validation Architecture. Proposed node names there are proposals; the
> plans fix the final names and this file's per-task map is filled from the plans.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest (version read from `.pyc` names as 8.4.2; not invoked to confirm) |
| **Config file** | `pyproject.toml` `[tool.pytest.ini_options]` (not edited; owns `--basetemp`) |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_suite_shard_partition.py tests/test_demo3_debt_pins.py tests/test_demo3_debt_suite_measurement.py <new test files>` |
| **Full suite command** | six serial shards from `tests/suite_shards.json` per `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md`; background only, one pytest process at a time |
| **Estimated runtime** | quick: pins 42.44 s + measurement 43.26 s (`39-VALIDATION.md:59-67`) plus the partition file and new files (not measured); full: about 4.5 to 5 hours of serial runs, twice that if the D40-14 second pass fires |

---

## Sampling Rate

- **After every task commit:** the quick run command plus the task's new file(s); then, because
  they read tracked files only, `tests/test_lint_line_length_regression.py` and
  `tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record`.
- **After every plan wave:** add the governance sweeps of `40-RESEARCH.md` § Governance Sweeps
  (credential sweep, the `tests/**/*.json` sweeps, the line-length trio).
- **Before `/gsd-verify-work`:** the six-shard measurement (the phase's own deliverable) judged
  green by the union-check command and the new record's judging test. There is no separate
  full-suite run.
- **Max feedback latency:** not measured; the two timed pinned files alone take about 86 s. Every
  pytest run over one minute goes to the background (executor watchdog).
- Pass or fail is read from the summary line in the output file, never from a piped exit code.

---

## Per-Task Verification Map

Filled by hand by the orchestrator on 2026-10-17 at the phase close, from the nine plans and their SUMMARYs; status from the last run of each file (closing set `168 passed in 278.62s`, fifth pass 1 `PROBLEMS 0`). The sign-off below is left to `/gsd-validate-phase`. Requirement-to-test map (existing nodes read from code;
new nodes proposed) is in `40-RESEARCH.md` § Validation Architecture → Phase Requirements → Test Map.

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---------|------|------|-------------|------------|-----------------|-----------|-------------------|-------------|--------|
| 40-01-1 | 40-01 | 1 | SHARD-02, SHARD-03 | T-40-01..09, T-40-76 | additive tool nodes; assignment refuses an untimed file with no estimate | unit (planted) | `tests/test_suite_shard_six_tools.py` | ✅ | ✅ green |
| 40-01-2 | 40-01 | 1 | SHARD-02 | T-40-01..09 | tools tests, estimates file, one manifest row; sweeps | unit (planted) + sweep | `tests/test_suite_shard_six_tools.py`, `tests/test_suite_shard_partition.py` | ✅ | ✅ green |
| 40-02-1 | 40-02 | 2 | SHARD-04 | T-40-10..17 | unruled checkpoint record built by code; grammar and renderer | unit (planted) | `tests/test_suite_shard_signed_list.py` | ✅ | ✅ green |
| 40-02-2 | 40-02 | 2 | SHARD-04 | T-40-10..17 | D40-06 comparator reports an unsigned touched node | unit (planted) | `tests/test_suite_shard_completeness.py` | ✅ | ✅ green |
| 40-03-1 | 40-03 | 3 | SHARD-04 | T-40-18..24, T-40-74 | pre-gate: record unruled, questions pinned, nothing pinned edited | command | 40-03-PLAN.md Task 1 verify | ✅ | ✅ green |
| 40-03-2 | 40-03 | 3 | SHARD-04 | T-40-18..24 | blocking human checkpoint, answers verbatim, committed alone (R40 c9efeddc27) | manual (blocking) | Manual-Only Verifications | ✅ | ✅ performed |
| 40-04-1 | 40-04 | 4 | SHARD-02, SHARD-03 | T-40-25..33, T-40-75 | `assign` arguments, `union-check`, `measure-record`, record builder | unit (planted) | `tests/test_suite_shard_six_tools.py` | ✅ | ✅ green |
| 40-04-2 | 40-04 | 4 | SHARD-03 | T-40-25..33 | command-level and record-builder controls; union-check rehearsal | unit (planted) | `tests/test_suite_shard_six_tools.py` | ✅ | ✅ green |
| 40-04-3 | 40-04 | 4 | SHARD-04 | T-40-25..33 | real completeness assertion; estimates of the final files | unit (planted) | `tests/test_suite_shard_completeness.py` | ✅ | ✅ green |
| 40-05-1 | 40-05 | 5 | SHARD-01, SHARD-02 | T-40-34..43 | six-way assignment equals the registered figures | command + unit | `tests/test_suite_shard_partition.py` | ✅ | ✅ green |
| 40-05-2 | 40-05 | 5 | SHARD-04 | T-40-34..43 | five re-keyed nodes and the additive helper (E1-E5a) | unit | `tests/test_suite_shard_partition.py`, `tests/test_demo3_debt_pins.py` | ✅ | ✅ green |
| 40-05-3 | 40-05 | 5 | SHARD-01 | T-40-34..43 | a dropped or doubled file fails the partition test; one commit | unit (planted) | `tests/test_suite_shard_partition.py` | ✅ | ✅ green |
| 40-06-1 | 40-06 | 6 | SHARD-04 | T-40-44..48 | six-shard procedure (E9, G4) | docs test | 40-06-PLAN.md Task 1 verify | ✅ | ✅ green |
| 40-06-2 | 40-06 | 6 | SHARD-04 | T-40-44..48 | dispatch template (E10, D3); docs test | docs test | 40-06-PLAN.md Task 2 verify | ✅ | ✅ green |
| 40-07-1 | 40-07 | 7 | SHARD-03 | T-40-49..58, T-40-73 | frozen commit, whole-tree and per-shard collect-only, collect-check PROBLEMS 0 | command (orchestrator) | `scripts/suite_shard_tools.py collect-check` | ✅ | ✅ green |
| 40-07-2 | 40-07 | 7 | SHARD-03 | T-40-49..58 | six serial shards under 3600 s, union PROBLEMS 0 with 13 failed, route EXIT 3 (fifth attempt) | manual (orchestrator) + command | `union-check`; 40-07-PLAN.md Task 2 verify | ✅ | ✅ green |
| 40-08-1 | 40-08 | 9 | SHARD-03 | T-40-60, T-40-61, T-40-72 | record and `measured: true` manifest by code; ceiling and count tests judge them | command + unit | `tests/test_suite_shard_partition.py` | ✅ | ✅ green |
| 40-08-2 | 40-08 | 9 | SHARD-03 | T-40-59..65 | record judged by a named test with a planted control per limb | unit (planted) | `tests/test_suite_shard_six_measurement.py` | ✅ | ✅ green |
| 40-08-3 | 40-08 | 9 | SHARD-04 | T-40-66..71 | bound completeness (D1 B1); supersession assertion (G5, S1); protected records unchanged | unit (planted) + command | `tests/test_suite_shard_completeness_bound.py`; 40-08-PLAN.md Task 3 verify | ✅ | ✅ green |
| 40-09-1 | 40-09 | 8 | SHARD-03, SHARD-04 | T-40-77..93 | draft record; gate rehearsed over answered forms | command | 40-09-PLAN.md Task 1 verify | ✅ | ✅ green |
| 40-09-2 | 40-09 | 8 | SHARD-03, SHARD-04 | T-40-77..93 | blocking ruling Q1-Q6, verbatim, committed alone (76c8e683f3) | manual (blocking) | Manual-Only Verifications | ✅ | ✅ performed |
| 40-09-3 | 40-09 | 8 | SHARD-03 | T-40-77..93 | thirteen expected failed ids; the DEMO-0 rule is load-bearing | unit (planted, in memory) | `tests/test_suite_shard_six_tools.py` | ✅ | ✅ green |
| 40-09-4 | 40-09 | 8 | SHARD-03 | T-40-77..93 | line-neutral plan and procedure edits | command | 40-09-PLAN.md Task 4 verify | ✅ | ✅ green |
| 40-09-5 | 40-09 | 8 | SHARD-03 | T-40-91, T-40-93 | fifth pass met every registered prediction (DIFFER {}); 40-08 dispatch gate | command (orchestrator) | 40-09-PLAN.md Task 5 verify (six halves) | ✅ | ✅ green |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [x] a new tool test file under `tests/` (research proposes `tests/test_suite_shard_six_tools.py`) — SHARD-02, SHARD-03 tool additions, byte-identical pins
- [x] a new signed-list test file (research proposes `tests/test_suite_shard_signed_list.py`) — SHARD-04 structure and completeness
- [x] a new measurement judging test (research proposes `tests/test_suite_shard_six_measurement.py`) — SHARD-03; a late file, written after the run
- [x] the estimates file beside the manifest (research proposes `tests/suite_estimates.json`) — needs a single-file run of each new test file
- [x] No framework install; no `conftest.py` (forbidden)

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| Sign-off of the pinned-edit list, one answer per group | SHARD-04 (D40-05, D40-08) | A `checkpoint:human-verify gate="blocking"`; never satisfied by agent text, never auto-approvable; a group not approved stays NOT YET RULED | The orchestrator asks each group at its own AskUserQuestion; the answer is recorded verbatim and committed alone |
| The six serial shard runs at the frozen commit | SHARD-03 (D40-16) | Hours of wall time; run by the orchestrator in session, one background process at a time; no executor runs a shard | Pre-shard checks, launch, confirm output file and live process, read the summary line from the file |

---

## Validation Sign-Off

- [ ] All tasks have `<automated>` verify or Wave 0 dependencies
- [ ] Sampling continuity: no 3 consecutive tasks without automated verify
- [ ] Wave 0 covers all MISSING references
- [ ] No watch-mode flags
- [ ] Feedback latency recorded once measured
- [ ] `nyquist_compliant: true` set in frontmatter

**Approval:** residual outcome in 50-CHECKPOINT-NYQ.md (NYQ 40): Accept as ruled residuals
