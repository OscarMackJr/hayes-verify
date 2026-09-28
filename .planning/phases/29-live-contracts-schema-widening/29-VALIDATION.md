---
phase: 29
slug: live-contracts-schema-widening
status: draft
nyquist_compliant: false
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
- **After every plan wave:** every `tests/test_demo1b_*.py` file, plus
  `tests/test_demo1a_certification.py` (demo1a stays byte-identical, D29-01),
  `tests/test_demo1a_phase_governance.py` (module count 19 unchanged) and every
  `tests/test_demo0_*.py` (the Phase 15 discovery-token lesson for any new `src/hayes_verify` module).
- **Before verification:** the orchestrator's full-suite run. Its failures must be exactly the known
  set: DI-26-01, DI-26-02 and the four DI-28-SUITE-01 tests.
- **Max feedback latency:** 60 s per task (foreground only under 60 s).

---

## Per-Task Verification Map

The planner fills this in, one row per task. Required requirement and decision coverage:

| Req / Decision | Behavior | Test Type | Automated Command | File Exists | Status |
|----------------|----------|-----------|-------------------|-------------|--------|
| LCONTRACT-01 | The live package schema admits `live_github_api:` under `fixture:`'s rules | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_live_assessment_package_schema.py` | ❌ W0 | ⬜ pending |
| LCONTRACT-01 | A fixture-marked record in a live package is refused | negative control | same file, `-k cross_marker` | ❌ W0 | ⬜ pending |
| LCONTRACT-01 | A live-marked record in a demo1a package is refused by the unmodified demo1a schema | negative control | same file, `-k cross_marker_against_demo1a` | ❌ W0 | ⬜ pending |
| LCONTRACT-02 | The live target contract admits exactly the ruled tuple, with `additionalProperties: false` at every level | unit + negative | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_live_target_contract_schema.py` | ❌ W0 | ⬜ pending |
| LCONTRACT-02 | The demo1a fixture constants still refuse a live tuple | negative control | same file, `-k demo1a_refuses_live` | ❌ W0 | ⬜ pending |
| D29-01 | The demo1a schemas and `demo1a_contracts.py` are byte-identical | regression | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_certification.py` | ✅ | ⬜ pending |
| D29-02 | The package schemas differ at exactly the declared paths | structural | `tests/test_demo1b_live_assessment_package_schema.py -k declared_paths` | ❌ W0 | ⬜ pending |
| D29-11 | Gate constants, packet and unruled record shape; ruled record with provenance | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_review_gate_record.py` | ❌ W0 | ⬜ pending |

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

- [ ] All tasks have `<automated>` verify or Wave 0 dependencies
- [ ] Sampling continuity: no 3 consecutive tasks without automated verify
- [ ] Wave 0 covers all MISSING references
- [ ] No watch-mode flags
- [ ] Feedback latency < 60s
- [ ] `nyquist_compliant: true` set in frontmatter

**Approval:** pending
