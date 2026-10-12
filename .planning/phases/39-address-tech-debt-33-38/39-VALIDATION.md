---
phase: 39
slug: address-tech-debt-33-38
status: draft
nyquist_compliant: false
wave_0_complete: false
created: 2026-10-12
---

# Phase 39 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution. Drafted by the orchestrator
> from `39-RESEARCH.md` § Validation Architecture before planning. Test node names below are the
> researcher's proposals; the plans' own node names govern.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest (8.4.2 inferred from cached pyc names, not measured), plain functions, `monkeypatch` / `tmp_path`; no `conftest.py`, no `tests/__init__.py` |
| **Config file** | `pyproject.toml` (byte-unchanged in this phase) |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/<the task's new test file>` |
| **Full suite command** | the three serial shards of `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md`, background only |
| **Estimated runtime** | quick: under 60 s per new file (unmeasured until written); full: Phase 38 measured 5186 / 4663 / 4711 s per shard |

---

## Sampling Rate

- **After every task commit:** the task's own new test file with the quick command. Background any run
  expected over one minute; one pytest process at a time; never `--basetemp`; pass/fail read from
  pytest's own summary line, never from a piped exit code.
- **After every plan wave:** the affected existing pins, one file at a time, in the background:
  `tests/test_suite_shard_partition.py`, `tests/test_demo3_seam_isolation.py`,
  `tests/test_demo3_run_request_ruling_record.py`, `tests/test_demo3_run_request_ruling_builder.py`,
  `tests/test_demo3_run_request_hygiene.py`,
  `tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record`,
  `tests/test_lint_line_length_regression.py::test_no_tracked_python_file_carries_an_over_length_line`.
- **Phase gate:** the three-shard close run, run by the orchestrator (D39-13), compared to the
  known-failure ids only (D39-16). No unsharded run.
- **Max feedback latency:** 60 s for a task's own file. The wave pins and the close run are slower
  and are stated as such, not ticked as quick.

---

## Per-Task Verification Map

Filled from the revised plans on 2026-10-12. Task ids are `plan-task`. Commands are given per
test file; the plans name the nodes. `39-10-02` is the blocking human checkpoint.

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---------|------|------|-------------|------------|-----------------|-----------|-------------------|-------------|--------|
| 39-01-01, 39-01-02 | 01 | 1 | TD-05 | T-39-01..03 | the audit and `35-UAT.md` are committed byte-unchanged, one file per commit | command | blob-id and sha256 comparisons in each task's verify | n/a | pending |
| 39-02-01 | 02 | 2 | TD-02 (D39-01) | T-39-05 | no `src` module reaches or spells any tests-side `demo3_*` module; a planted import of each stem is reported | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo3_debt_seam_and_schema.py` | W0 | pending |
| 39-02-02 | 02 | 2 | TD-02 (D39-02) | 39-02 block | the Phase 37 entry's acquisition output is valid under `ACQUISITION_OUTPUT.schema.json`; an undeclared key is refused | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo3_debt_seam_and_schema.py` | W0 | pending |
| 39-03-01, 39-03-02 | 03 | 3 | TD-02 (D39-06) | T-39-10..16 | the Phase 38 builders' full import closure equals an explicit allowlist; planted extra imports are refused | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo3_debt_closure_allowlist.py` | W0 | pending |
| 39-04-01 | 04 | 4 | TD-02 (D39-07) | T-39-20, T-39-21, T-39-80 | every reader caller in `BINDINGS` compares its digest with a named pin; `RECORDS_ONLY` callers are stated, not called bound; a planted replace ref is refused | unit (scratch git in `tmp_path`) | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo3_debt_reader_callers.py` | W0 | pending |
| 39-04-02 | 04 | 4 | TD-02 (D39-08) | 39-04 block | the loopback legs address only loopback hosts; the four sweep modules equal their Phase 37 baseline | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo3_debt_security_rows.py` | W0 | pending |
| 39-05-01, 39-05-02 | 05 | 5 | TD-02 (D39-05) | T-39-30 and 39-05 block | the on-disk comparisons accept a CRLF checkout and refuse a one-byte change; RED observed as `2 failed` on assertions; the ruling record is byte-unchanged | unit + command | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo3_debt_checkout_independence.py` | W0 | pending |
| 39-06-01, 39-06-02 | 06 | 6 | TD-02 (D39-04), TD-05 | 39-06 block | the cited Scope amendment section is pinned (append passes, edit fails); Phase 33-38 records, the UAT blob and the manifest's recorded figures equal BASE | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo3_debt_pins.py` | W0 | pending |
| -- | -- | -- | TD-02 (D39-03) | -- | each history condition of `binding_problems` can fire | unit (existing) | `tests/test_demo3_run_request_ruling_record.py::test_each_history_limb_of_the_binding_check_is_load_bearing`; `tests/test_demo3_run_request_ruling_builder.py::test_the_changed_path_comparison_is_load_bearing` | yes | pending |
| 39-07-01, 39-07-02 | 07 | 7 | TD-01, TD-05 | T-39-38..40 | 43 parents in audit order with matching digests; every `ruled` row's quote occurs in the blob at its commit | command | the audit-and-citation acceptance command of 39-07 Task 1 (prints `43 True 14 12 []`) | n/a | pending |
| 39-08-01, 39-08-02 | 08 | 8 | TD-01, TD-05 | T-39-46, T-39-47 | every audit item dispositioned exactly once; closed rows name existing nodes; cited rulings match source bytes; the hand-off names the "authorizes nothing" test | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo3_debt_records.py` | W0 | pending |
| 39-09-01, 39-09-02 | 09 | 9 | TD-04, TD-01 | T-39-54, T-39-59 | the checkpoint record states its own status; questions pinned by digest; each question's ids equal its group's rows; the gate plan is non-autonomous and blocking | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo3_debt_checkpoint.py` | W0 | pending |
| 39-10-01 | 10 | 10 | TD-04 | 39-10 block | pre-gate: record unruled, questions pinned, no tracking write since K39 | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo3_debt_checkpoint.py` | by then | pending |
| 39-10-02 | 10 | 10 | TD-04 | T-39-59..61 | the developer answers; verbatim answers committed alone | human + unit | manual (see below), then the two record test files | by then | pending |
| 39-11-01, 39-11-02 | 11 | 11 | TD-01, TD-04 | T-39-69, T-39-70 | only checkpoint-routed rows change, each from the record's blob at the ruling commit; every Phase 39 file and the wave pins pass before the close run | unit | the Phase 39 test files and the listed pins, one process at a time, backgrounded | by then | pending |
| 39-12-01, 39-12-02 | 12 | 12 | TD-03, TD-01 | T-39-72..77 | each measured shard under 7200 s (over 3600 s reported, not failed); failed ids equal the known set; the manifest's untracked set is pinned | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo3_debt_suite_measurement.py` | W0, after the close run | pending |

*Status: pending / green / red / flaky*

---

## Wave 0 Requirements

- [ ] The new Phase 39 test files, each with a negative control or an in-memory
      `test_<rule>_is_load_bearing` leg (on-disk disarm edits are not used)
- [ ] The disposition record and its coverage test
- [ ] A `files` row in `tests/suite_shards.json` for each new test file, in shard 1 or 3 (research:
      shard 2 has 39 functions of headroom under the AST-floor check); the recorded figures untouched
- No framework install. No `conftest.py` is added or edited.

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| Acceptance of each carried item | TD-04 | A judgement no test can settle (CLAUDE.md § Human checkpoints). Never satisfied by agent text, never auto-approved | The developer answers the orchestrator's own AskUserQuestion; answers are written verbatim and committed alone. If not performed, the record says so |
| The Phase 35 UAT | TD-05 | Not performed in this phase (D39-23) | None. `35-UAT.md` is committed unchanged and the disposition record states it was not performed |

---

## Validation Sign-Off

- [ ] All tasks have `<automated>` verify or Wave 0 dependencies
- [ ] Sampling continuity: no 3 consecutive tasks without automated verify
- [ ] Wave 0 covers all MISSING references
- [ ] No watch-mode flags
- [ ] Feedback latency < 60 s for each task's own file
- [ ] `nyquist_compliant: true` set in frontmatter

**Approval:** pending
