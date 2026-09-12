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
| 18-01-02 | 01 | 1 | REUSE-01 | T-18-03 | No classification row reaches the artifact without cited evidence | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_component_reuse_matrix.py --basetemp=.pytest-temp-18` | ❌ W0 | ⬜ pending |
| 18-01-02 | 01 | 1 | REUSE-01 | T-18-01 | The matrix module does not perturb Phase 15's component discovery | integration | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_component_reuse_matrix.py::test_the_reuse_matrix_module_does_not_perturb_phase_fifteen_component_discovery --basetemp=.pytest-temp-18` | ❌ W0 | ⬜ pending |
| 18-01-02 | 01 | 1 | REUSE-01 | T-18-04 | A CANDIDATE artifact can never supersede a component | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_component_reuse_matrix.py::test_a_candidate_can_never_supersede --basetemp=.pytest-temp-18` | ❌ W0 | ⬜ pending |
| 18-02-01 | 02 | 2 | REUSE-01 | T-18-12 / T-18-13 | D18-07's precedence predicate and its arm ordering are load-bearing on every input | unit (mutation) | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_component_reuse_matrix_mutation_kills.py --basetemp=.pytest-temp-18` | ❌ W0 | ⬜ pending |
| 18-02-02 | 02 | 2 | REUSE-01 | T-18-16 / T-18-17 | The reuse-matrix schema rejects a near-miss and both directions of the fourteen-row count | schema | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_component_reuse_matrix_schema.py --basetemp=.pytest-temp-18` | ❌ W0 | ⬜ pending |
| 18-03-02 | 03 | 3 | REUSE-02 | T-18-22 / T-18-24 | The pre-registered criteria are digest-pinned and the unperformed-ruling cap sits above the all-satisfied arm | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_runtime_gap_matrix.py --basetemp=.pytest-temp-18` | ❌ W0 | ⬜ pending |
| 18-04-02 | 04 | 4 | REUSE-02 | T-18-33 / T-18-36 | Each runtime gap is statused from repository evidence, and an evidence-role citation on the September roadmap is refused | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_runtime_gap_matrix.py --basetemp=.pytest-temp-18` | ❌ W0 | ⬜ pending |
| 18-04-02 | 04 | 4 | REUSE-02 | T-18-37 | Gap 3 names D4-15 as unperformed and no open ruling can reach RESOLVED | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_runtime_gap_matrix.py -k "unperformed_ruling or open_ruling" --basetemp=.pytest-temp-18` | ❌ W0 | ⬜ pending |
| 18-05-02 | 05 | 5 | REUSE-03 | T-18-46 | The D18-15 adversary contradiction is ruled on by the developer, never by an agent | manual (blocking-human checkpoint) | `none -- see Manual-Only Verifications below` | ❌ W0 | ⬜ pending |
| 18-05-03 | 05 | 5 | REUSE-03 | T-18-48 / T-18-49 / T-18-50 | No AA4 candidate or proposed artifact reaches published-authority position, and the surface pin fails on drift both ways | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_runtime_gap_matrix.py -k published_candidate --basetemp=.pytest-temp-18` | ❌ W0 | ⬜ pending |
| 18-06-01 | 06 | 6 | REUSE-02 | T-18-57 / T-18-58 / T-18-59 / T-18-60 | Every pre-registered criterion, the rule's arm ordering and both admission gates are load-bearing | unit (mutation) | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_runtime_gap_matrix_mutation_kills.py --basetemp=.pytest-temp-18` | ❌ W0 | ⬜ pending |
| 18-06-02 | 06 | 6 | REUSE-02, REUSE-03 | T-18-62 / T-18-63 / T-18-64 | The runtime-gap schema rejects a ruling status other than NOT_PERFORMED and an admitted candidate member | schema | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_runtime_gap_matrix_schema.py --basetemp=.pytest-temp-18` | ❌ W0 | ⬜ pending |
| 18-07-02 | 07 | 7 | REUSE-01, REUSE-02, REUSE-03 | T-18-73 / T-18-74 | No Phase 18 document or test file instructs an unbound interpreter (T-1-28) | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_component_reuse_matrix.py -k eighteen --basetemp=.pytest-temp-18` | ❌ W0 | ⬜ pending |
| 18-07-03 | 07 | 7 | REUSE-01, REUSE-02, REUSE-03 | T-18-75 / T-18-77 / T-18-79 | The full suite is green at phase close, run once, unpiped | full suite | `./.venv/Scripts/python.exe -m pytest -q --basetemp=.pytest-temp-18` | ❌ W0 | ⬜ pending |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

*Task IDs, plan numbers, waves and threat refs were made real on 2026-09-12 against `18-01-PLAN.md` .. `18-07-PLAN.md`. Task ID format is `{phase}-{plan}-{task}`. Every listed file is created by the plan named in its Plan column, so the File Exists column stays ❌ W0 until that plan executes. The behaviors and commands are carried from research and are binding.*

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
| **Plan `18-05` Task 2** (`checkpoint:human-verify`, `gate="blocking-human"` -- never auto-approved in any mode). Ruling on the D18-15 adversary contradiction — research measured that the CONTEXT.md-named artifact classifies `UNRESOLVED`/`SOURCE_PATH_GITIGNORED`, not `CANDIDATE` | REUSE-03 | A locked decision's wording cannot be amended by an agent; CLAUDE.md § Human checkpoints forbids agent-authored rulings | Present the measured classification of both the CONTEXT.md-named artifact and the proposed replacement adversary; the developer rules which artifact the REUSE-03 test asserts against and whether D18-15's invariant is amended. Record the verbatim ruling in `18-CHECKPOINT-D18-15.md` § `Developer ruling (verbatim)`. Plan `18-05` Task 3 carries a `<precondition>` that refuses to run while that section still reads `RULING NOT PERFORMED`. |

---

## Validation Sign-Off

- [ ] All tasks have `<automated>` verify or Wave 0 dependencies
- [ ] Sampling continuity: no 3 consecutive tasks without automated verify
- [ ] Wave 0 covers all MISSING references
- [ ] No watch-mode flags
- [ ] Feedback latency < 30s for the quick loop
- [ ] `nyquist_compliant: true` set in frontmatter

**Approval:** pending
