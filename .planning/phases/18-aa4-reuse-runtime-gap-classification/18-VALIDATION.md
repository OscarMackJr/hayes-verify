---
phase: "18"
slug: "aa4-reuse-runtime-gap-classification"
# status lifecycle: draft (seeded by plan-phase) → validated (set by validate-phase §6)
# audit-milestone §5.5 distinguishes NOT-VALIDATED (draft) from PARTIAL (validated + nyquist_compliant: false) (#2117)
status: validated
nyquist_compliant: true
wave_0_complete: true
created: "2026-09-12"
validated: "2026-09-13"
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
| 18-01-02 | 01 | 1 | REUSE-01 | T-18-03 | No classification row reaches the artifact without cited evidence | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_component_reuse_matrix.py --basetemp=.pytest-temp-18` | ✅ | ✅ green |
| 18-01-02 | 01 | 1 | REUSE-01 | T-18-01 | The matrix module does not perturb Phase 15's component discovery | integration | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_component_reuse_matrix.py::test_the_reuse_matrix_module_does_not_perturb_phase_fifteen_component_discovery --basetemp=.pytest-temp-18` | ✅ | ✅ green |
| 18-01-02 | 01 | 1 | REUSE-01 | T-18-04 | A CANDIDATE artifact can never supersede a component | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_component_reuse_matrix.py::test_a_candidate_can_never_supersede --basetemp=.pytest-temp-18` | ✅ | ✅ green |
| 18-02-01 | 02 | 2 | REUSE-01 | T-18-12 / T-18-13 | D18-07's precedence predicate and its arm ordering are load-bearing on every input | unit (mutation) | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_component_reuse_matrix_mutation_kills.py --basetemp=.pytest-temp-18` | ✅ | ✅ green |
| 18-02-02 | 02 | 2 | REUSE-01 | T-18-16 / T-18-17 | The reuse-matrix schema rejects a near-miss and both directions of the fourteen-row count | schema | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_component_reuse_matrix_schema.py --basetemp=.pytest-temp-18` | ✅ | ✅ green |
| 18-03-02 | 03 | 3 | REUSE-02 | T-18-22 / T-18-24 | The pre-registered criteria are digest-pinned and the unperformed-ruling cap sits above the all-satisfied arm | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_runtime_gap_matrix.py --basetemp=.pytest-temp-18` | ✅ | ✅ green |
| 18-04-02 | 04 | 4 | REUSE-02 | T-18-33 / T-18-36 | Each runtime gap is statused from repository evidence, and an evidence-role citation on the September roadmap is refused | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_runtime_gap_matrix.py --basetemp=.pytest-temp-18` | ✅ | ✅ green |
| 18-04-02 | 04 | 4 | REUSE-02 | T-18-37 | Gap 3 names D4-15 as unperformed and no open ruling can reach RESOLVED | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_runtime_gap_matrix.py -k "unperformed_ruling or open_ruling" --basetemp=.pytest-temp-18` | ✅ | ✅ green |
| 18-05-02 | 05 | 5 | REUSE-03 | T-18-46 | The D18-15 adversary contradiction is ruled on by the developer, never by an agent | manual (blocking-human checkpoint) | `none -- see Manual-Only Verifications below` | n/a | ✅ performed -- developer ruling 2026-09-12, recorded in `18-CHECKPOINT-D18-15.md` § Developer ruling (verbatim); cited here, not re-verified or re-ruled |
| 18-05-03 | 05 | 5 | REUSE-03 | T-18-48 / T-18-49 / T-18-50 | No AA4 candidate or proposed artifact reaches published-authority position, and the surface pin fails on drift both ways | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_runtime_gap_matrix.py -k published_candidate --basetemp=.pytest-temp-18` | ✅ | ✅ green |
| 18-06-01 | 06 | 6 | REUSE-02 | T-18-57 / T-18-58 / T-18-59 / T-18-60 | Every pre-registered criterion, the rule's arm ordering and both admission gates are load-bearing | unit (mutation) | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_runtime_gap_matrix_mutation_kills.py --basetemp=.pytest-temp-18` | ✅ | ✅ green |
| 18-06-02 | 06 | 6 | REUSE-02, REUSE-03 | T-18-62 / T-18-63 / T-18-64 | The runtime-gap schema rejects a ruling status other than NOT_PERFORMED and an admitted candidate member | schema | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_runtime_gap_matrix_schema.py --basetemp=.pytest-temp-18` | ✅ | ✅ green |
| 18-07-02 | 07 | 7 | REUSE-01, REUSE-02, REUSE-03 | T-18-73 / T-18-74 | No Phase 18 document or test file instructs an unbound interpreter (T-1-28) | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_component_reuse_matrix.py -k eighteen --basetemp=.pytest-temp-18` | ✅ | ✅ green |
| 18-07-03 | 07 | 7 | REUSE-01, REUSE-02, REUSE-03 | T-18-75 / T-18-77 / T-18-79 | The full suite is green at phase close, run once, unpiped | full suite | `./.venv/Scripts/python.exe -m pytest -q --basetemp=.pytest-temp-18` | ✅ | ❌ red, disposed -- 3 failed / 2129 passed at close, all three pre-existing and not attributable to Phase 18 (`18-CLOSE-MEASUREMENTS.md` § F); recorded as disposed red by developer selection 2026-09-13 |
| 18-08-01 | 08 | 8 | REUSE-01 | T-18-80 / T-18-83 | Every governance fact on a reuse row is derived from every declared carrier, and a stored aggregate that disagrees with its own carriers is refused at write time (closes CR-02) | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_component_reuse_matrix.py::test_a_set_cardinality_row_derives_every_declared_carrier tests/test_demo0_component_reuse_matrix.py::test_a_row_whose_aggregate_disagrees_with_its_carriers_is_refused --basetemp=.pytest-temp-18` | ✅ | ✅ green |
| 18-08-02 | 08 | 8 | REUSE-01 | T-18-81 / T-18-82 / T-18-84 | A non-first carrier alone moves the row inputs, mutants M18-29 and M18-30 are killed, and the schema requires `carrier_facts` | unit (mutation), schema | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_component_reuse_matrix.py::test_a_non_first_carrier_alone_changes_the_row_inputs tests/test_demo0_component_reuse_matrix_mutation_kills.py tests/test_demo0_component_reuse_matrix_schema.py --basetemp=.pytest-temp-18` | ✅ | ✅ green |
| 18-08-03 | 08 | 8 | REUSE-01 | T-18-85 / T-18-89 | The reuse artifact is re-derived through its own writer and validates against its schema | integration | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_component_reuse_matrix.py tests/test_demo0_component_reuse_matrix_schema.py tests/test_demo0_component_reuse_matrix_mutation_kills.py tests/test_portfolio_enforced_claim_gate.py tests/test_lint_line_length_regression.py --basetemp=.pytest-temp-18` | ✅ | ✅ green |
| 18-09-01 | 09 | 9 | REUSE-02 | T-18-94 | G2-C1's `reason` is generated from its own measured `combined_in` (closes section C6) | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_runtime_gap_matrix.py::test_the_combined_typed_sources_reason_names_exactly_its_own_facts --basetemp=.pytest-temp-18` | ✅ | ✅ green |
| 18-09-02 | 09 | 9 | REUSE-02 | T-18-90 / T-18-91 / T-18-92 / T-18-93 / T-18-95 / T-18-96 / T-18-97 / T-18-98 | Structural fact extraction (WR-01, WR-02, WR-04, WR-05), the git-verified pre-registration block (WR-03), the pinned surface prefixes (IN-01), and every criterion's reachability of its opposite outcome | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_runtime_gap_matrix.py tests/test_d8_closure_checkpoint_d4_15.py --basetemp=.pytest-temp-18` | ✅ | ✅ green |
| 18-09-03 | 09 | 9 | REUSE-02 | T-18-92 / T-18-99 | Mutants M18-31..M18-33 are killed and the runtime-gap artifact is re-derived through its own writer | unit (mutation) | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_runtime_gap_matrix.py tests/test_demo0_runtime_gap_matrix_mutation_kills.py tests/test_demo0_runtime_gap_matrix_schema.py tests/test_demo0_component_reuse_matrix.py tests/test_demo0_component_reuse_matrix_mutation_kills.py tests/test_demo0_component_reuse_matrix_schema.py tests/test_portfolio_enforced_claim_gate.py tests/test_lint_line_length_regression.py --basetemp=.pytest-temp-18` | ✅ | ✅ green |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

*Task IDs, plan numbers, waves and threat refs were made real on 2026-09-12 against `18-01-PLAN.md` .. `18-07-PLAN.md`, and extended on 2026-09-13 to gap-closure plans `18-08-PLAN.md` and `18-09-PLAN.md`. Task ID format is `{phase}-{plan}-{task}`. All nine plans have executed, so every listed test file exists. Each `::` node id and `-k` selection above was confirmed to collect at least one test on 2026-09-13.*

---

## Wave 0 Requirements

- [x] `tests/test_demo0_component_reuse_matrix.py` — covers REUSE-01
- [x] `tests/test_demo0_component_reuse_matrix_schema.py` — covers REUSE-01's schema enforcement
- [x] `tests/test_demo0_component_reuse_matrix_mutation_kills.py` — covers D18-07's precedence predicate
- [x] `tests/test_demo0_runtime_gap_matrix.py` — covers REUSE-02 and REUSE-03
- [x] `tests/test_demo0_runtime_gap_matrix_schema.py` — covers REUSE-02's schema enforcement
- [x] `tests/test_demo0_runtime_gap_matrix_mutation_kills.py` — covers D18-11's status criteria
- [x] `schemas/demo0_component_reuse_matrix.schema.json` — new schema
- [x] `schemas/demo0_runtime_gap_matrix.schema.json` — new schema
- [x] Framework install: none — pytest 8.4.2 and jsonschema 4.26.0 are already present; no new dependency

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| **Plan `18-05` Task 2** (`checkpoint:human-verify`, `gate="blocking-human"` -- never auto-approved in any mode). Ruling on the D18-15 adversary contradiction — research measured that the CONTEXT.md-named artifact classifies `UNRESOLVED`/`SOURCE_PATH_GITIGNORED`, not `CANDIDATE` | REUSE-03 | A locked decision's wording cannot be amended by an agent; CLAUDE.md § Human checkpoints forbids agent-authored rulings | Present the measured classification of both the CONTEXT.md-named artifact and the proposed replacement adversary; the developer rules which artifact the REUSE-03 test asserts against and whether D18-15's invariant is amended. Record the verbatim ruling in `18-CHECKPOINT-D18-15.md` § `Developer ruling (verbatim)`. Plan `18-05` Task 3 carries a `<precondition>` that refuses to run while that section still reads `RULING NOT PERFORMED`. |

**Status of the manual verification above:** performed. The developer ruled on 2026-09-12, and the ruling is recorded in `18-CHECKPOINT-D18-15.md` § Developer ruling (verbatim). This audit cites that record; it does not re-verify, re-rule, or restate it.

---

## Validation Sign-Off

- [x] All tasks have `<automated>` verify or Wave 0 dependencies (the single manual row, 18-05-02, is a blocking-human checkpoint by design)
- [x] Sampling continuity: no 3 consecutive tasks without automated verify
- [x] Wave 0 covers all MISSING references
- [x] No watch-mode flags
- [ ] Feedback latency < 30s for the quick loop -- not met as measured: the scoped eight-file verification sets took 2:19 to 5:42 on 2026-09-13 (the two-file quick loop was not separately timed)
- [x] `nyquist_compliant: true` set in frontmatter

**Approval:** validated 2026-09-13 by `/gsd-validate-phase 18`. Every requirement (REUSE-01, REUSE-02, REUSE-03) has automated, green verification. The one red row (18-07-03, full suite at close) is a recorded result, not a coverage gap, and its disposition as disposed red was selected by the developer on 2026-09-13.

---

## Validation Audit 2026-09-13

| Metric | Count |
|--------|-------|
| Gaps found | 1 (PARTIAL: 18-07-03, full suite red at close) |
| Resolved | 0 |
| Escalated | 0 |

- **MISSING:** none. **COVERED:** every automated row, including the six rows added for gap-closure plans 18-08 and 18-09.
- **18-07-03:** recorded as disposed red by developer selection. No Nyquist auditor was spawned because no test could close this row: its three failures are pre-existing (`18-CLOSE-MEASUREMENTS.md` § F), and both causes were still in place on 2026-09-13.
- **Evidence (all with `./.venv/Scripts/python.exe`, read from pytest's own summary line, one pytest process at a time):** regression gate over all 26 DEMO-0 phase test files plus the enforced-claim, line-length and D4-15 closure tests, 823 passed in 1144.28s; 18-08's plan verification set, 229 passed; 18-09's eight-file set, 241 passed.
- **Selector check:** `--collect-only` confirmed each narrowed command selects tests: the phase-fifteen-discovery and candidate-supersede node ids (1 each), `unperformed_ruling or open_ruling` (3 of 32), `published_candidate` (3 of 32), `eighteen` (2 of 17).
