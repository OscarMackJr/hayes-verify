---
phase: 44
slug: idempotency-single-use-resume-crash-matrix
status: draft
nyquist_compliant: false
wave_0_complete: false
created: 2026-10-24
---

# Phase 44 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution. Derived from
> 44-RESEARCH.md § Validation Architecture, with the R44-01..R44-10 rulings applied
> (44-RULINGS-RESEARCH.md): the crash matrix has 24 rows (R44-07), not 22.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest 8.4.2 |
| **Config file** | `pyproject.toml` `[tool.pytest.ini_options]` (owns `--basetemp`; never pass it on the command line) |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock <the task's own test file>` |
| **Phase subset (background)** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_run_service_*.py tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set tests/test_lint_line_length_regression.py` |
| **Sweep node (after every test-file edit)** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record` |
| **Full suite command** | Not run by plans. Six serial shards, about 5.5 h; a separate developer decision (Phase 45 SHARD-05 re-measures). |
| **Estimated runtime** | quick: under 60 s; the 8 touched run-service files measured 74.11 s at `d7643fe6fc`; full `run_service_*` subset several minutes (background) |

One pytest process at a time. Background anything over a minute with `run_in_background`; check
`ps -W | grep -i venv | grep -ic "pytho[n]"` is 0 first. Judge pass/fail from the pytest summary line,
never from a piped command's exit code.

---

## Sampling Rate

- **After every task commit:** the task's own test file, plus the one gate file it touches, plus the sweep node.
- **After every module commit (chain, store, terminal, recovery, entry):** the phase subset (background), plus `tests/test_run_service_pins.py`.
- **After every plan wave:** the phase subset, and `git -C C:/temp/standars/hayes-verify diff --quiet -- pyproject.toml` exits 0, and the full `git status --porcelain` count is compared with the pre-executor baseline.
- **Before `/gsd-verify-work`:** the phase subset is green, and every `tests/test_demo0_*.py` (background, about 77 min) differs from baseline only by the known `EXPECTED_FAILED_IDS`.
- **Max feedback latency:** 60 seconds per task (quick command).

---

## Per-Task Verification Map

Filled by the planner and executors. Requirement → test map (names are recommendations until the plans
fix them):

| Requirement | Behavior | Test Type | Automated Command (prefix as Quick run) | File Exists | Status |
|-------------|----------|-----------|-------------------|-------------|--------|
| IDEM-01 | every bound field changes the identity | unit | `tests/test_run_service_request.py::test_each_identity_member_changes_the_digest` | ✅ | ✅ green |
| IDEM-01 | same identity across two `now`s; a planted volatile member fails; detector load-bearing | unit | `tests/test_run_service_identity.py` | ✅ | ✅ green |
| IDEM-02 | duplicate of SEALED/BLOCKED/FAILED: existing record, new token, original exit, store byte-identical | integration | `tests/test_run_service_duplicate.py` | ✅ | ✅ green |
| IDEM-02 | duplicate of a tampered run: `STORE_LOG_NOT_INTACT`, exit 33, byte-identical | integration | `tests/test_run_service_duplicate.py -k not_intact` | ❌ W0 | ⬜ pending |
| IDEM-02 / R44-10 | `-m` exit 34 precedes the duplicate path and writes nothing | integration | `tests/test_run_service_command.py -k duplicate` | ✅ (edited) | ✅ green |
| IDEM-03 | second consumption of one id by another run id fails `STORE_RECORD_EXISTS`; ledger untouched | unit + integration | `tests/test_run_service_ledger.py -k at_most_once` | ❌ W0 | ⬜ pending |
| IDEM-03 / R44-06 | the ledger-race loser seals BLOCKED at once, exit 30; `consumed/` byte-identical | integration | `tests/test_run_service_ledger.py -k race` | ❌ W0 | ⬜ pending |
| IDEM-03 | malformed or mismatched ledger file refused, never skipped; link refused | unit | `tests/test_run_service_ledger.py -k "read_consumed_ids or link"` | ❌ W0 | ⬜ pending |
| IDEM-03 / R44-03 | expired and consumed authorizations refused: `runs/` and `consumed/` byte-identical, exactly one new journal entry | integration | `tests/test_run_service_resume.py -k authorization` | ✅ | ✅ green |
| IDEM-04 | a FAILED run's id is in the ledger; a new authorization id is a new run id | integration | `tests/test_run_service_resume.py -k failed_then_new_request` | ❌ W0 | ⬜ pending |
| IDEM-05 / R44-09 | resume appends missing R/V/A, then drift compare, then authorization re-check | integration | `tests/test_run_service_resume.py -k order` | ❌ W0 | ⬜ pending |
| IDEM-05 | planted drift per manifest binding seals BLOCKED with the binding as cause; load-bearing | integration | `tests/test_run_service_resume.py -k drift` | ✅ | ✅ green |
| IDEM-05 / R44-04 | resume authorization refusal: new BLOCKED reason, stage-3 code as `cause_code` | integration | `tests/test_run_service_resume.py -k authorization_refused` | ❌ W0 | ⬜ pending |
| IDEM-05 / R44-08 | after consumption (and legacy CONSUMED without a ledger record): seal FAILED interrupted, no acquisition | integration | `tests/test_run_service_resume.py -k after_consumption` | ✅ | ✅ green |
| IDEM-05 | recovery decision table total; exact closure; planted impure fires | unit | `tests/test_run_service_recovery.py tests/test_run_service_recovery_gates.py` | ✅ | ✅ green |
| IDEM-06 / R44-07 | 24-row crash matrix: residue, next action, acquisition and ledger counts | table-driven | `tests/test_run_service_crash_matrix.py` | ✅ | ✅ green |
| IDEM-06 | completeness: rows == 2 × publishes; a dropped row fails; an added publish fails | unit | `tests/test_run_service_crash_matrix.py -k complete` | ✅ | ✅ green |
| IDEM-06 / R44-05 | rebuild through `_rebuild_document` is not counted; `_acquire_document` at most once | integration | `tests/test_run_service_crash_matrix.py -k acquisition` | ✅ | ✅ green |
| D44-17 / R44-01 | the authorized pin sites re-pointed (3 + (a)-(d)); T-43-12/52 tests byte-unchanged and green | regression | `tests/test_run_service_entry.py tests/test_run_service_entry_gates.py tests/test_run_service_terminal.py tests/test_run_service_replay.py` | ✅ (edited) | ✅ green |
| R44-02 | `LEDGER_LIMITATION`, the schema consts and the golden byte-unchanged | regression | `tests/test_run_service_terminal.py -k known_limitations` | ✅ | ✅ green |
| D44-18 | tripwire 59; `outside - new_since_phase_23 == 35` | unit | `tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set` | ✅ (edited) | ✅ green |
| D44-04 | consumption record builder, closed schema, builder agrees with schema | unit | `tests/test_run_service_consumption.py` | ✅ | ✅ green |
| D44-19 | exit table unchanged; code table complete and disjoint | unit | `tests/test_run_service_terminal.py -k code_table` | ✅ (edited) | ✅ green |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [x] `tests/test_run_service_identity.py` (IDEM-01)
- [x] `tests/test_run_service_consumption.py` and `schemas/run_service_consumption_record.schema.json` (D44-04)
- [x] `tests/test_run_service_ledger.py` (IDEM-03)
- [x] `tests/test_run_service_recovery.py`, `tests/test_run_service_recovery_gates.py` (D44-18)
- [x] `tests/test_run_service_duplicate.py` (IDEM-02)
- [x] `tests/test_run_service_resume.py` (IDEM-03/04/05)
- [x] `tests/test_run_service_crash_matrix.py` (IDEM-06)
- [ ] Each new test file gets a shard-6 `files` row and an `entries` estimate in `tests/suite_estimates.json` (Phase 43 precedent).

No framework install is needed. Each file is created by the plan that owns its behaviour.

---

## Manual-Only Verifications

All phase behaviors have automated verification. The full six-shard suite is a separate developer
decision, not a plan step.

---

## Validation Sign-Off

- [ ] All tasks have `<automated>` verify or Wave 0 dependencies
- [ ] Sampling continuity: no 3 consecutive tasks without automated verify
- [ ] Wave 0 covers all MISSING references
- [ ] No watch-mode flags
- [ ] Feedback latency < 60s
- [ ] `nyquist_compliant: true` set in frontmatter

**Approval:** residual outcome in 50-CHECKPOINT-NYQ.md (NYQ 44): Accept as ruled residuals
