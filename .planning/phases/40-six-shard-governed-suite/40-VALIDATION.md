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

Filled from the plans once they exist. Requirement-to-test map (existing nodes read from code;
new nodes proposed) is in `40-RESEARCH.md` § Validation Architecture → Phase Requirements → Test Map.

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---------|------|------|-------------|------------|-----------------|-----------|-------------------|-------------|--------|
| TBD | TBD | TBD | SHARD-01 | TBD | a dropped or doubled file fails the partition test | unit (planted) | `tests/test_suite_shard_partition.py` | ✅ | ⬜ pending |
| TBD | TBD | TBD | SHARD-02 | TBD | assignment refuses an untimed file with no estimate | unit (planted) | new tool test file | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | SHARD-03 | TBD | union equals collect-only; failed ids equal the eleven; three records byte-identical | unit (planted) + record | new tool test file, new measurement test file | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | SHARD-04 | TBD | a touched item missing from the signed list fails | unit (planted) | new signed-list test file | ❌ W0 | ⬜ pending |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [ ] a new tool test file under `tests/` (research proposes `tests/test_suite_shard_six_tools.py`) — SHARD-02, SHARD-03 tool additions, byte-identical pins
- [ ] a new signed-list test file (research proposes `tests/test_suite_shard_signed_list.py`) — SHARD-04 structure and completeness
- [ ] a new measurement judging test (research proposes `tests/test_suite_shard_six_measurement.py`) — SHARD-03; a late file, written after the run
- [ ] the estimates file beside the manifest (research proposes `tests/suite_estimates.json`) — needs a single-file run of each new test file
- [ ] No framework install; no `conftest.py` (forbidden)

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

**Approval:** pending
