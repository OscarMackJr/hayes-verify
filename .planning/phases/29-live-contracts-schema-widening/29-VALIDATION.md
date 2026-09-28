---
phase: 29
slug: live-contracts-schema-widening
status: draft
nyquist_compliant: true
wave_0_complete: false
created: 2026-09-28
---

# Phase 29 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest 8.x (`pyproject.toml`: `pytest>=8,<9`), jsonschema 4.26.0, referencing 0.37.0 |
| **Config file** | `pyproject.toml` `[tool.pytest.ini_options]` (`testpaths = ["tests"]`, `addopts = "--basetemp=.pytest-temp"`) |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_<file>.py` |
| **Full suite command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests` (orchestrator only, backgrounded; read the log's final line) |
| **Estimated runtime** | quick: under 60 s; full suite: 1-8 h |

Never bare `python`; never `--basetemp` on the command line; one pytest process at a time; runs
over 60 s go in the background with a scratchpad log; never judge from a piped exit code.

---

## Sampling Rate

- **After every task commit:** the new or touched `tests/test_demo1b_*.py` file(s), plus
  `tests/test_lint_line_length_regression.py`.
- **After every plan wave that adds or edits a schema or a `src/hayes_verify` module (29-01, 29-02; 29-04 re-checks before the gate; 29-03 touches neither):** every `tests/test_demo1b_*.py` file, plus
  `tests/test_demo1a_certification.py` (demo1a stays byte-identical, D29-01),
  `tests/test_demo1a_phase_governance.py` (module count 19 unchanged) and every
  `tests/test_demo0_*.py` (the Phase 15 discovery-token lesson for any new `src/hayes_verify` module).
- **Before verification:** the orchestrator's full-suite run. Its failures must be exactly the known
  set: DI-26-01, DI-26-02 and the four DI-28-SUITE-01 tests.
- **Max feedback latency:** 60 s per task (foreground only under 60 s).

---

## Per-Task Verification Map

Filled in by the planner from the plans' `<verify>` commands. Every test file is created by the
task that first runs it; no task depends on a file a later task creates, except 29-01 Task 1's
two loader tests and 29-03 Task 1's twelve file-reading tests, which are RED by design until
the same plan's next task.

| Task | Wave | Req / Decision | Behavior | Automated Command | Status |
|------|------|----------------|----------|-------------------|--------|
| 29-01 T1 | 1 | D29-01 | Loader guards; module import allowlist (Phase 15 tokens) | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_contracts.py -k "prefix or outside_the_schema or without_an_id or allowlist"` (6 passed, 2 deselected) | ⬜ pending |
| 29-01 T2 | 1 | LCONTRACT-02, D29-08/09/10 | Live target contract: exact tuple, references, closure, cross-refusal, pinned values vs the record at e92a5c7 | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_live_target_contract_schema.py tests/test_demo1b_contracts.py` (67 passed); `-k demo1a_refuses_live` selects 7 | ⬜ pending |
| 29-01 T3 | 1 | D29-01, H13 | demo1a byte-identical; module count 19; DEMO-0 discovery unchanged | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_phase_governance.py -k reached_by_the_scanner` (1 passed), plus backgrounded certification, profile-boundaries and `tests/test_demo0_*.py` runs (0 failed) | ⬜ pending |
| 29-02 T1 | 2 | LCONTRACT-01, D29-02..07 | Live package: declared-paths diff, cross-marker both directions, marker rules, kind, embedding, closure | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_live_assessment_package_schema.py tests/test_demo1b_live_target_contract_schema.py tests/test_demo1b_contracts.py` (100 passed); `-k cross_marker` 6, `-k cross_marker_against_demo1a` 2, `-k declared_paths` 2 | ⬜ pending |
| 29-02 T2 | 2 | D29-01, H13 | demo1a byte-identical after the second schema; DEMO-0 unchanged | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_assessment_package_schema.py -k "id_names_result_or_evidence or unmutated_package_fixture"` (2 passed), plus backgrounded regression runs (0 failed) | ⬜ pending |
| 29-03 T1 | 3 | D29-11 | Gate constants; fail-closed structural checks and their positive controls | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_review_gate_record.py -k "fires or every_header_is"` (7 passed, 12 deselected) | ⬜ pending |
| 29-03 T2 | 3 | D29-11, criterion 3 | Packet tables = AST-derived test sets (31 / 20); skeleton wholly unruled | the unruled-state `./.venv/Scripts/python.exe -c` command in 29-03 Task 2 `<verify>`; gate file 19 passed | ⬜ pending |
| 29-04 T1 | 4 | D29-11 | Gate ready, unruled, contracts unchanged since K, K..T = 0 | the unruled-state `./.venv/Scripts/python.exe -c` command in 29-04 Task 1 `<verify>`; `git rev-list --count "$K..$T"` prints 0 | ⬜ pending |
| 29-04 T2 | 4 | D29-11 (manual) | Blocking human checkpoint; orchestrator asks each item separately | after the ruling: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_review_gate_record.py` (19 passed) | ⬜ pending |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [ ] `tests/test_demo1b_live_target_contract_schema.py` — LCONTRACT-02
- [ ] `tests/test_demo1b_live_assessment_package_schema.py` — LCONTRACT-01, D29-02
- [ ] `tests/test_demo1b_review_gate_record.py` — D29-11
- [ ] `tests/fixtures/demo1b/contracts/` — valid live documents that the negative controls mutate
- [ ] `src/hayes_verify/demo1b_contracts.py` — the loader and validators (no edit to `demo1a_contracts.py`)

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| Developer review of each live contract (one item per contract) | LCONTRACT-01, LCONTRACT-02, ROADMAP criterion 3 | D29-11: a blocking human checkpoint; no test can rule | The orchestrator asks each item through its own AskUserQuestion; the answers are recorded verbatim and committed alone |

---

## Validation Sign-Off

- [x] All tasks have `<automated>` verify or Wave 0 dependencies
- [x] Sampling continuity: no 3 consecutive tasks without automated verify
- [x] Wave 0 covers all MISSING references
- [x] No watch-mode flags
- [x] Feedback latency < 60s
- [x] `nyquist_compliant: true` set in frontmatter

**Approval:** plan-checker VERIFICATION PASSED 2026-09-28 (0 blockers; its 3 warnings closed in this edit)
