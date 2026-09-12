---
phase: "18"
slug: "aa4-reuse-runtime-gap-classification"
# status lifecycle: draft (seeded by plan-phase) → validated (set by validate-phase §6)
# audit-milestone §5.5 distinguishes NOT-VALIDATED (draft) from PARTIAL (validated + nyquist_compliant: false) (#2117)
status: draft
nyquist_compliant: false
wave_0_complete: false
created: "2026-09-12"
---

# Phase 18 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution.
> Seeded from `18-RESEARCH.md` § Validation Architecture. The Per-Task Verification Map is
> filled once PLAN.md task IDs exist.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest 8.4.2, invoked as `./.venv/Scripts/python.exe -m pytest` (never bare `python` — CLAUDE.md § Interpreter binding, T-1-28) |
| **Config file** | none dedicated to this phase — existing `pytest.ini` / `pyproject.toml` config governs, unchanged |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_component_reuse_matrix.py tests/test_demo0_runtime_gap_matrix.py --basetemp=.pytest-temp-18` |
| **Full suite command** | `./.venv/Scripts/python.exe -m pytest -q --basetemp=.pytest-temp-18` |
| **Estimated runtime** | quick: ~10–30 s · full suite: 8.5–30 min (measured range varies 3.5× in this tree) |

**Two standing hazards for every command in this file:**
- Never judge pass/fail from a piped test command's exit code (`| tail` reports tail's status, not pytest's).
- Never run two pytest processes in this tree at once — the fixed `--basetemp` collides and each run deletes the other's live `tmp_path`.

---

## Sampling Rate

- **After every task commit:** Run the quick run command above, scoped to the two new test files.
- **After every plan wave:** Run the full `tests/test_demo0_*.py` sweep — every `test_demo0_*.py` file, not only the new ones (a new `src/hayes_verify` module naming a spec token can silently reclassify an AUTH-04 component).
- **Before `/gsd-verify-work`:** One full-suite run must be green.
- **Max feedback latency:** ~30 s for the quick loop.

---

## Per-Task Verification Map

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---------|------|------|-------------|------------|-----------------|-----------|-------------------|-------------|--------|
| {18-NN-NN} | {NN} | {N} | REUSE-01 | T-18-NN / — | No classification row reaches the artifact without cited evidence | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_component_reuse_matrix.py --basetemp=.pytest-temp-18` | ❌ W0 | ⬜ pending |
| {18-NN-NN} | {NN} | {N} | REUSE-01 | T-18-NN / — | The matrix module does not perturb Phase 15's component discovery | integration | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_component_reuse_matrix.py::test_matrix_module_does_not_perturb_phase_fifteen_component_discovery --basetemp=.pytest-temp-18` | ❌ W0 | ⬜ pending |
| {18-NN-NN} | {NN} | {N} | REUSE-01 | T-18-NN / — | D18-07's precedence predicate is load-bearing on every input | unit (mutation) | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_component_reuse_matrix_mutation_kills.py --basetemp=.pytest-temp-18` | ❌ W0 | ⬜ pending |
| {18-NN-NN} | {NN} | {N} | REUSE-02 | T-18-NN / — | Each runtime gap is statused from repository evidence, never citing the September roadmap document | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_runtime_gap_matrix.py --basetemp=.pytest-temp-18` | ❌ W0 | ⬜ pending |
| {18-NN-NN} | {NN} | {N} | REUSE-02 | T-18-NN / — | D18-11's status criteria are load-bearing | unit (mutation) | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_runtime_gap_matrix_mutation_kills.py --basetemp=.pytest-temp-18` | ❌ W0 | ⬜ pending |
| {18-NN-NN} | {NN} | {N} | REUSE-03 | T-18-NN / — | No AA4 candidate or proposed artifact reaches published-authority position | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_runtime_gap_matrix.py -k published_candidate --basetemp=.pytest-temp-18` | ❌ W0 | ⬜ pending |
| {18-NN-NN} | {NN} | {N} | REUSE-01/02 | T-18-NN / — | Both schemas reject a near-miss / missing-key instance (negative control) | schema | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_component_reuse_matrix_schema.py tests/test_demo0_runtime_gap_matrix_schema.py --basetemp=.pytest-temp-18` | ❌ W0 | ⬜ pending |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

*Task IDs, plan numbers, waves and threat refs are placeholders until PLAN.md exists; the behaviors, commands and file-existence column are carried from research and are binding.*

---

## Wave 0 Requirements

- [ ] `tests/test_demo0_component_reuse_matrix.py` — covers REUSE-01
- [ ] `tests/test_demo0_component_reuse_matrix_schema.py` — covers REUSE-01's schema enforcement
- [ ] `tests/test_demo0_component_reuse_matrix_mutation_kills.py` — covers D18-07's precedence predicate
- [ ] `tests/test_demo0_runtime_gap_matrix.py` — covers REUSE-02 and REUSE-03
- [ ] `tests/test_demo0_runtime_gap_matrix_schema.py` — covers REUSE-02's schema enforcement
- [ ] `tests/test_demo0_runtime_gap_matrix_mutation_kills.py` — covers D18-11's status criteria
- [ ] `schemas/demo0_component_reuse_matrix.schema.json` — new schema
- [ ] `schemas/demo0_runtime_gap_matrix.schema.json` — new schema
- [ ] Framework install: none — pytest 8.4.2 and jsonschema 4.26.0 are already present; no new dependency

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| Ruling on the D18-15 adversary contradiction — research measured that the CONTEXT.md-named artifact classifies `UNRESOLVED`/`SOURCE_PATH_GITIGNORED`, not `CANDIDATE` | REUSE-03 | A locked decision's wording cannot be amended by an agent; CLAUDE.md § Human checkpoints forbids agent-authored rulings | Present the measured classification of both the CONTEXT.md-named artifact and the proposed replacement adversary; the developer rules which artifact the REUSE-03 test asserts against. Record the verbatim ruling. |

---

## Validation Sign-Off

- [ ] All tasks have `<automated>` verify or Wave 0 dependencies
- [ ] Sampling continuity: no 3 consecutive tasks without automated verify
- [ ] Wave 0 covers all MISSING references
- [ ] No watch-mode flags
- [ ] Feedback latency < 30s for the quick loop
- [ ] `nyquist_compliant: true` set in frontmatter

**Approval:** pending
