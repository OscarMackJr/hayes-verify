---
phase: "20"
slug: "read-only-reconciliation-of-origin-main"
# status lifecycle: draft (seeded by plan-phase) → validated (set by validate-phase §6)
# audit-milestone §5.5 distinguishes NOT-VALIDATED (draft) from PARTIAL (validated + nyquist_compliant: false) (#2117)
status: draft
nyquist_compliant: false
wave_0_complete: false
created: "2026-09-15"
---

# Phase 20 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest 8.x (`pyproject.toml` dev extra `pytest>=8,<9`) |
| **Config file** | `pyproject.toml` `[tool.pytest.ini_options]` (`testpaths = ["tests"]`, `addopts = "--basetemp=.pytest-temp"`, gitignored) |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_<module>.py` |
| **Full suite command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock` (background it: 8.5–30 min) |
| **Estimated runtime** | quick ~30 seconds per file; full suite 510–1800 seconds |

---

## Sampling Rate

- **After every task commit:** Run the quick run command scoped to the test file(s) that task added or touched
- **After every plan wave:** Run `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock -k demo1a` plus the regression gates a new module or test file must satisfy (named per plan)
- **Before `/gsd-verify-work`:** Full suite must be green (backgrounded; never two pytest runs in this tree at once)
- **Max feedback latency:** 60 seconds for per-task runs

---

## Per-Task Verification Map

Seeded from RESEARCH.md § Validation Architecture; the planner assigns Task IDs and the executor updates Status.

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---------|------|------|-------------|------------|-----------------|-----------|-------------------|-------------|--------|
| TBD | TBD | TBD | RECON-01 | T-20-03 | Population pinned `==` 289 and presence-class counts pinned | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_population.py` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | RECON-01 | T-20-08 | Every row has rationale, ≥1 citation, charter clause; authority input not inert | schema + mutation | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_reconciliation.py` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | RECON-02 | T-20-01 / T-20-02 | Allowlist `==` four verbs; forbidden verbs raise before subprocess | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_git_reader.py` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | RECON-02 | T-20-02 | Subprocess reached only through sanctioned reader(s) | structural | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_reconciliation.py -k sanctioned_subprocess` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | RECON-02 | — | Strong / ref / moderate evidence layers hold | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_readonly_proof.py` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | RECON-03 | T-20-05 | Adoption set empty; planted wrong-blob adoption goes RED | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_adoption_manifest.py` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | RECON-03 | T-20-06 | 46/34 never worded as a correction of 0 of 80 | text-guard | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_reconciliation.py -k wording` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | RECON-04 | T-20-07 | 10 DEMO-0 paths byte-unchanged vs `v3.0` and literal blob ids | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_demo0_byte_unchanged.py` | ❌ W0 | ⬜ pending |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [ ] `tests/test_demo1a_git_reader.py` — RECON-02 allowlist and refusal tests
- [ ] `tests/test_demo1a_population.py` — RECON-01 population and presence-class pins
- [ ] `tests/test_demo1a_reconciliation.py` — RECON-01 schema, precedence mutation kill, RECON-03 wording guard
- [ ] `tests/test_demo1a_readonly_proof.py` — RECON-02 evidence layers
- [ ] `tests/test_demo1a_adoption_manifest.py` — RECON-03 provenance gate with RED control
- [ ] `tests/test_demo1a_demo0_byte_unchanged.py` — RECON-04 byte pin with RED control
- [ ] `schemas/demo1a_reconciliation_record.schema.json`, `schemas/demo1a_adoption_manifest.schema.json`
- No framework install needed — pytest and jsonschema are already present.

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| Judged technical state of each row is substantively right against the DEMO-1 charter | RECON-01 | "Usable against the charter" is a judgement (D20-07); schema checks presence, not correctness | Reviewer reads the five named-group rows in the rendered record against `.planning/v4.0-MILESTONE-START-RULINGS.md` |

---

## Validation Sign-Off

- [ ] All tasks have `<automated>` verify or Wave 0 dependencies
- [ ] Sampling continuity: no 3 consecutive tasks without automated verify
- [ ] Wave 0 covers all MISSING references
- [ ] No watch-mode flags
- [ ] Feedback latency < 60s
- [ ] `nyquist_compliant: true` set in frontmatter

**Approval:** pending
