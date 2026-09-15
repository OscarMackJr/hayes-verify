---
phase: 15
slug: authority-resolution-discovery
status: validated
nyquist_compliant: false
wave_0_complete: false
created: 2026-09-09
validated: "2026-09-15"
---

# Phase 15 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution.
> Derived from `15-RESEARCH.md` § Validation Architecture. The Per-Task Verification Map is
> populated by the planner; every other section is fixed before planning begins.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest (installed in `./.venv`; no literal version pin in `pyproject.toml`) |
| **Config file** | `pyproject.toml` — `[tool.pytest.ini_options]`, `addopts = "--basetemp=.pytest-temp"` |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_<module>.py --basetemp=.pytest-temp` |
| **Full suite command** | `./.venv/Scripts/python.exe -m pytest -q --basetemp=.pytest-temp` |
| **Estimated runtime** | quick run ~5–30s per file; full suite 8.5–30 min (measured range in this tree, same day) |

**Interpreter binding (T-1-28) is part of the command, not a suggestion.** Every command in this
document invokes `./.venv/Scripts/python.exe`. Bare `python` resolves a sibling worktree at
`C:\temp\standars\hayes-aa4-runtime-promotion\src` that shadows `hayes_verify` and silently tests
the wrong repository.

**Concurrent pytest is unsafe in this tree.** `--basetemp=.pytest-temp` is a fixed path, so two
simultaneous runs delete each other's live `tmp_path`. Every plan owns its own wave; no parallel
test execution.

---

## Sampling Rate

- **After every task commit:** the quick run command for whichever `test_demo0_*.py` file that
  task's code touches.
- **After every plan wave:** `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_*.py tests/test_portfolio_enforced_claim_gate.py --basetemp=.pytest-temp`
- **Before `/gsd:verify-work`:** one full-suite run, reconciled arithmetically against the standing
  baseline `1 failed, 1362 passed in 352.67s` (STATE.md, plan `14-14`). The 1 failure is a named
  pre-existing environmental artifact, not a regression target — the phase gate is
  "no *new* failures", proved by arithmetic against that baseline, not "zero failures".
- **Max feedback latency:** 30s at task granularity, 5 min at wave granularity.

**Full-suite budget for this phase: exactly one run, at the phase gate.** Suite runtime has been
measured between 8.5 and 30 minutes in this same tree on the same day, so per-plan full runs are not
affordable. Plans cite the standing baseline rather than re-running it.

---

## Per-Task Verification Map

*Populated by the planner, 2026-09-09, from the nine Phase 15 plans. Each row names a command a
reader can run. Status is filled by plan 15-09 Task 3 after the phase gate.*

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---------|------|------|-------------|------------|-----------------|-----------|-------------------|-------------|--------|
| 15-01 T1 | 15-01 | 1 | AUTH-01 | T-15-01, T-15-02, T-15-03, T-15-05 | Six-verb read-only allowlist, caller-supplied repository root, no hardcoded root | unit (import probe) | `./.venv/Scripts/python.exe -c "import hayes_verify.demo0_git_reader as m; print(sorted(m.ALLOWED_GIT_VERBS))"` | ❌ W0 | ✅ green |
| 15-01 T2 | 15-01 | 1 | AUTH-01 | T-15-01..05, T-15-19, T-15-20 | Every capability control fires; drift computed in both directions; `describe` pinned by argv | unit + non-vacuity | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_git_reader.py --basetemp=.pytest-temp` | ❌ W0 | ✅ green |
| 15-02 T1 | 15-02 | 2 | AUTH-02 | T-15-24 | Pure four-state classifier, no subprocess, no filesystem, no git-reader import | unit (import probe) | `./.venv/Scripts/python.exe -c "import hayes_verify.demo0_source_classifier as c; print(sorted(c.SOURCE_CLASSIFICATIONS))"` | ❌ W0 | ✅ green |
| 15-02 T2 | 15-02 | 2 | AUTH-02 | T-15-08, T-15-09, T-15-23, T-15-25 | Seven table rows, seven distinct reasons; draft override pinned to the real collision; read-failure beats absence | unit | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_source_classifier.py -k "draft or unresolved or decision_table" --basetemp=.pytest-temp` | ❌ W0 | ✅ green |
| 15-02 T3 | 15-02 | 2 | AUTH-02 | T-15-07 | `ACTIVATED` partition empty over the real ledger **and** reachable given a D15-09-shaped input | unit + structural non-vacuity | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_source_classifier.py -k activated --basetemp=.pytest-temp` | ❌ W0 | ✅ green |
| 15-03 T1 | 15-03 | 3 | AUTH-02 | T-15-06, T-15-30 | The mandated RED, observed against D15-10's two real untracked EMS files before the gate exists | RED-first capture | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_source_classifier.py -k candidate_cannot --basetemp=.pytest-temp; echo "PYTEST_EXIT=$?"` (must be non-zero) | ❌ W0 | ✅ green — selector corrected: `candidate_cannot` no longer matches the shipped test name `test_a_candidate_source_cannot_be_the_authority_that_raises_demo_eligible` (drifted from plan-time measurement, `-k candidate_cannot` collects 0 / exit 5); `-k candidate_source_cannot` selects it, 1 passed. The historical RED-first capture is preserved verbatim in `15-RED-OBSERVATIONS.md`, not re-run here. |
| 15-03 T2 | 15-03 | 3 | AUTH-02 | T-15-06, T-15-27, T-15-28, T-15-29, T-15-31 | `CANDIDATE` and `UNRESOLVED` refused with distinct path-naming reasons; `PUBLISHED` admitted; unknown values refused | unit + non-vacuity | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_source_classifier.py --basetemp=.pytest-temp` | ❌ W0 | ✅ green |
| 15-04 T1 | 15-04 | 4 | AUTH-03 | T-15-38 | Pure gate over parsed dicts; eight refusal codes in one ordered constant; parse failure is a named `load_error` | unit (import probe) | `./.venv/Scripts/python.exe -c "import hayes_verify.demo0_population_gate as g; print(len(g.POPULATION_BLOCKING_REASONS))"` | ❌ W0 | ✅ green |
| 15-04 T2 | 15-04 | 4 | AUTH-03 | T-15-33, T-15-34, T-15-35, T-15-36, T-15-37 | Real catalog passes 80/80 with both endpoints; count corroborated by an independent source; precedence deterministic | unit, positive path | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_population_gate.py --basetemp=.pytest-temp` | ❌ W0 | ✅ green |
| 15-05 T1 | 15-05 | 5 | AUTH-03 | T-15-10, T-15-11, T-15-40, T-15-41, T-15-42 | PM-01..PM-09 each killed by a named control with its own message substring; harness restores every swap | mutation-kill | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_population_gate_mutation_kills.py --basetemp=.pytest-temp` | ❌ W0 | ✅ green |
| 15-05 T2 | 15-05 | 5 | AUTH-03 | T-15-43, T-15-44 | Ledger carries verbatim observed kill messages and is pinned `==` to the registry; parser proven non-vacuous | regression + non-vacuity | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_population_gate_mutation_kills.py -k ledger --basetemp=.pytest-temp` | ❌ W0 | ✅ green |
| 15-06 T1 | 15-06 | 6 | AUTH-04 | T-15-13, T-15-50 | Components 2/9/12/16 resolved by recorded search or recorded judgement; the non-normative roadmap never cited | written record | `./.venv/Scripts/python.exe -c "import pathlib,sys; t=pathlib.Path('.planning/phases/15-authority-resolution-discovery/15-COMPONENT-INVENTORY.md').read_text(encoding='utf-8'); req=['D15-14','D15-16','13-02','folded-into-sibling','aa4_live_runtime']; m=[x for x in req if x not in t]; print('MISSING:',m); sys.exit(1 if m else 0)"` | ❌ W0 | ✅ green |
| 15-06 T2 | 15-06 | 6 | AUTH-04 | T-15-12, T-15-49, T-15-51 | All 17 resolve to one of six statuses; no ambiguity; no unresolved search; walks scoped to four directories | unit (discovery probe) | `./.venv/Scripts/python.exe -c "from pathlib import Path; import hayes_verify.demo0_component_discovery as d; r=d.discover_all_components(repository_root=Path('.')); print(r['status_counts'])"` | ❌ W0 | ✅ green |
| 15-06 T3 | 15-06 | 6 | AUTH-04 | T-15-46, T-15-47, T-15-48 | Pin fails on narrowing, on widening, on ambiguity and on search failure; absences carry their searches | unit + non-vacuity | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_component_discovery.py --basetemp=.pytest-temp` | ❌ W0 | ✅ green |
| 15-07 T1 | 15-07 | 7 | AUTH-01, AUTH-02, AUTH-03, AUTH-04 | T-15-54, T-15-55, T-15-56, T-15-58 | Every object closed, every field required, every enum `==` the shipped constant, `jsonschema` absent from `src/` | schema check | `./.venv/Scripts/python.exe -c "import json; from jsonschema import Draft202012Validator as V; V.check_schema(json.load(open('schemas/demo0_authority_record.schema.json',encoding='utf-8'))); print('schema ok')"` | ❌ W0 | ✅ green |
| 15-07 T2 | 15-07 | 7 | AUTH-01, AUTH-02, AUTH-03, AUTH-04 | T-15-16, T-15-53 | Every structural rejection observed firing, with a positive control proving it is not reject-everything | negative controls | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_authority_record_schema.py --basetemp=.pytest-temp` | ❌ W0 | ✅ green |
| 15-07 T3 | 15-07 | 7 | AUTH-01, AUTH-02, AUTH-03, AUTH-04 | T-15-18, T-15-57 | No Phase 15 plan or test names a bare interpreter; scanner surface non-empty; prose not read as invocation | governance gate | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_phase_governance.py --basetemp=.pytest-temp` | ❌ W0 | ✅ green |
| 15-08 T1 | 15-08 | 8 | AUTH-01, AUTH-02, AUTH-03, AUTH-04 | T-15-66, T-15-67 | Record composed from the five modules, 17 component rows, 11 ledger rows, no blob content emitted | schema conformance | `./.venv/Scripts/python.exe -c "import json; from jsonschema import Draft202012Validator as V; V(json.load(open('schemas/demo0_authority_record.schema.json',encoding='utf-8'))).validate(json.load(open('generated/demo/demo_0_authority_record.json',encoding='utf-8'))); print('VALID')"` | ❌ W0 | ✅ green |
| 15-08 T2 | 15-08 | 8 | AUTH-01, AUTH-02, AUTH-03, AUTH-04 | T-15-15, T-15-60..T-15-65 | No placeholder anywhere; drift, dirty counts, admissions and inventory internally consistent; ordering deterministic | unit + non-vacuity | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_authority_record.py --basetemp=.pytest-temp` | ❌ W0 | ✅ green |
| 15-09 T1 | 15-09 | 9 | AUTH-04 | T-15-14, T-15-68, T-15-69 | `demo0_*.py` inside the enforced-claim sweep; no assertion relaxed; cited test name preserved | regression | `./.venv/Scripts/python.exe -m pytest -q tests/test_portfolio_enforced_claim_gate.py --basetemp=.pytest-temp` | ✓ exists — edit, not create | ✅ green |
| 15-09 T2 | 15-09 | 9 | AUTH-01, AUTH-02, AUTH-03, AUTH-04 | T-15-74, T-15-75 | Every discretion ruling, the `tag`→`describe` substitution and the undecided items recorded with their enforcing checks | written record | `./.venv/Scripts/python.exe -c "import pathlib,sys; t=pathlib.Path('.planning/phases/15-authority-resolution-discovery/15-AUTHORITY-DECISIONS.md').read_text(encoding='utf-8'); req=['D15-18','describe --tags --abbrev=0','dirty_path_count_raw','SOURCE_READ_FAILED','TEST-03']; m=[x for x in req if x not in t]; print('MISSING:',m); sys.exit(1 if m else 0)"` | ❌ W0 | ✅ green |
| 15-09 T3 | 15-09 | 9 | AUTH-01, AUTH-02, AUTH-03, AUTH-04 | T-15-70, T-15-71, T-15-72, T-15-73 | No *new* failure against the standing baseline, proved by arithmetic; line endings unchanged | full suite (phase gate, one run) | `./.venv/Scripts/python.exe -m pytest -q --basetemp=.pytest-temp` | ✓ exists | ❌ red — observed `3 failed, 1446 passed`: RED-2 and RED-3 (named, accepted residual, D2) plus one new failure, `test_lint_line_length_regression.py::test_no_tracked_python_file_carries_an_over_length_line`, caused by plans 15-05/15-06. Fixed post-run (commit `22ce68cf26`) and confirmed by targeted (not full-suite) reruns, all green. `15-AUTHORITY-DECISIONS.md` § 7 has the full reconciliation. Later evidence, recorded 2026-09-15: the qualifying full-suite run 2 (plan 19-13) measured `2 failed, 2481 passed in 927.23s`, only the accepted residual RED-2/RED-3 -- the line-length failure did not recur. Under 15-AUTHORITY-DECISIONS.md § 7 this does not retroactively turn this row green (developer selection "Keep false, cite run 2 (Recommended)", `.planning/v3.0-AUDIT-CLOSE-RULINGS.md` Q1). |
| 15-10 (2 tasks) | 15-10 | 1 (gap) | AUTH-01, AUTH-02 | T-15-101..T-15-111 (11 rows) | Close the reader findings of `15-REVIEW.md`: | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_git_reader.py` | ✅ | ✅ green (gap gate at `0e71aa447e`: every `tests/test_demo0_*.py` file green, 14 + 1119 passed; run 2 at plan 19-13: only the accepted residual failed) |
| 15-11 (3 tasks) | 15-11 | 2 (gap) | AUTH-02 | T-15-121..T-15-130 (10 rows) | Close CR-06 and the classifier warnings WR-01, WR-02 and WR-10 from `15-REVIEW.md`. | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_source_classifier.py` | ✅ | ✅ green (gap gate at `0e71aa447e`: every `tests/test_demo0_*.py` file green, 14 + 1119 passed; run 2 at plan 19-13: only the accepted residual failed) |
| 15-12 (2 tasks) | 15-12 | 3 (gap) | AUTH-03 | T-15-141..T-15-148 (8 rows) | Close CR-02 (READY while `MISSING_CONTROL_IDS` is non-empty, through ID substitution), CR-03 (entries without a usable `control_id` silently droppe... | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_population_gate.py` | ✅ | ✅ green (gap gate at `0e71aa447e`: every `tests/test_demo0_*.py` file green, 14 + 1119 passed; run 2 at plan 19-13: only the accepted residual failed) |
| 15-13 (3 tasks) | 15-13 | 4 (gap) | AUTH-03 | T-15-161..T-15-168 (8 rows) | Close CR-04 (the mutation harness cannot tell a working gate from a disabled one: | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_population_gate_mutation_kills.py` | ✅ | ✅ green (gap gate at `0e71aa447e`: every `tests/test_demo0_*.py` file green, 14 + 1119 passed; run 2 at plan 19-13: only the accepted residual failed) |
| 15-14 (2 tasks) | 15-14 | 5 (gap) | AUTH-04, AUTH-01, AUTH-02, AUTH-03 | T-15-181..T-15-187 (7 rows) | Close WR-09 and WR-12 from `15-REVIEW.md`. | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_component_discovery.py tests/test_demo0_phase_governance.py` | ✅ | ✅ green (gap gate at `0e71aa447e`: every `tests/test_demo0_*.py` file green, 14 + 1119 passed; run 2 at plan 19-13: only the accepted residual failed) |
| 15-15 (2 tasks) | 15-15 | 6 (gap) | AUTH-01, AUTH-02, AUTH-03, AUTH-04 | T-15-201..T-15-209 (9 rows) | Close WR-04: | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_authority_record.py tests/test_demo0_authority_record_schema.py` | ✅ | ✅ green (gap gate at `0e71aa447e`: every `tests/test_demo0_*.py` file green, 14 + 1119 passed; run 2 at plan 19-13: only the accepted residual failed) |
| 15-16 (3 tasks) | 15-16 | 7 (gap) | AUTH-01, AUTH-02, AUTH-03, AUTH-04 | T-15-221..T-15-229 (9 rows) | Close CR-05: | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_authority_record.py tests/test_demo0_authority_record_schema.py tests/test_demo0_population_gate.py` | ✅ | ✅ green (gap gate at `0e71aa447e`: every `tests/test_demo0_*.py` file green, 14 + 1119 passed; run 2 at plan 19-13: only the accepted residual failed) |
| 15-17 (3 tasks) | 15-17 | 8 (gap) | AUTH-01, AUTH-02, AUTH-03, AUTH-04 | T-15-241..T-15-248 (8 rows) | Write the standalone disposition record over `15-REVIEW.md`, following `.planning/phases/13-governance-coverage/13-REVIEW-DISPOSITIONS.md`'s preced... | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_review_dispositions.py` | ✅ | ✅ green (gap gate at `0e71aa447e`: every `tests/test_demo0_*.py` file green, 14 + 1119 passed; run 2 at plan 19-13: only the accepted residual failed) |
| 15-18 (2 tasks) | 15-18 | 9 (gap) | AUTH-03 | T-15-301..T-15-307 (7 rows) | Close GC-WR-01, the residual of CR-05. | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_authority_record.py tests/test_demo0_population_gate.py` | ✅ | ✅ green (gap gate at `0e71aa447e`: every `tests/test_demo0_*.py` file green, 14 + 1119 passed; run 2 at plan 19-13: only the accepted residual failed) |
| 15-19 (2 tasks) | 15-19 | 10 (gap) | AUTH-03 | T-15-311..T-15-318 (8 rows) | Close GC-WR-05, the sibling of CR-03. | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_population_gate.py tests/test_demo0_population_gate_mutation_kills.py` | ✅ | ✅ green (gap gate at `0e71aa447e`: every `tests/test_demo0_*.py` file green, 14 + 1119 passed; run 2 at plan 19-13: only the accepted residual failed) |
| 15-20 (2 tasks) | 15-20 | 11 (gap) | AUTH-01 | T-15-321..T-15-325 (5 rows) | Close GC-WR-09: | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_git_reader.py` | ✅ | ✅ green (gap gate at `0e71aa447e`: every `tests/test_demo0_*.py` file green, 14 + 1119 passed; run 2 at plan 19-13: only the accepted residual failed) |
| 15-21 (2 tasks) | 15-21 | 12 (gap) | AUTH-02 | T-15-331..T-15-339 (9 rows) | This plan closes three classifier residuals at the pure layer: | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_source_classifier.py` | ✅ | ✅ green (gap gate at `0e71aa447e`: every `tests/test_demo0_*.py` file green, 14 + 1119 passed; run 2 at plan 19-13: only the accepted residual failed) |
| 15-22 (2 tasks) | 15-22 | 13 (gap) | AUTH-02 | T-15-341..T-15-347 (7 rows) | Close the reader-backed half of GC-WR-02 (the CR-06 residual). | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_authority_record.py` | ✅ | ✅ green (gap gate at `0e71aa447e`: every `tests/test_demo0_*.py` file green, 14 + 1119 passed; run 2 at plan 19-13: only the accepted residual failed) |
| 15-23 (2 tasks) | 15-23 | 14 (gap) | AUTH-04 | T-15-351..T-15-356 (6 rows) | Close GC-WR-03, the residual of WR-09. | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_component_discovery.py` | ✅ | ✅ green (gap gate at `0e71aa447e`: every `tests/test_demo0_*.py` file green, 14 + 1119 passed; run 2 at plan 19-13: only the accepted residual failed) |
| 15-24 (2 tasks) | 15-24 | 15 (gap) | AUTH-01, AUTH-02, AUTH-03 | T-15-361..T-15-369 (9 rows) | Close GC-WR-04, the residual of WR-04. | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_authority_record.py tests/test_demo0_authority_record_schema.py` | ✅ | ✅ green (gap gate at `0e71aa447e`: every `tests/test_demo0_*.py` file green, 14 + 1119 passed; run 2 at plan 19-13: only the accepted residual failed) |
| 15-25 (2 tasks) | 15-25 | 16 (gap) | AUTH-01, AUTH-02, AUTH-03, AUTH-04 | T-15-371..T-15-376 (6 rows) | Close GC-WR-08, the residual of WR-12. | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_phase_governance.py` | ✅ | ✅ green (gap gate at `0e71aa447e`: every `tests/test_demo0_*.py` file green, 14 + 1119 passed; run 2 at plan 19-13: only the accepted residual failed) |
| 15-26 (2 tasks) | 15-26 | 17 (gap) | AUTH-01, AUTH-02, AUTH-03, AUTH-04 | T-15-381..T-15-387 (7 rows) | Correct the phase's disposition record forward and disposition the re-review. | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_review_dispositions.py` | ✅ | ✅ green (gap gate at `0e71aa447e`: every `tests/test_demo0_*.py` file green, 14 + 1119 passed; run 2 at plan 19-13: only the accepted residual failed) |
| 15-27 (2 tasks) | 15-27 | 18 (gap) | AUTH-01, AUTH-02, AUTH-03, AUTH-04 | T-15-391..T-15-396 (6 rows) | Put the one optional full-suite re-verification for gap-closure round 2 to the developer as a new budget item, then carry out the ruling truthfully. | record check | record-only plan -- its task `<verify>` one-liners in 15-27-PLAN.md | ✅ | ✅ recorded (no test file; the plan's record checks per its SUMMARY; phase verified passed 11/11 in 15-VERIFICATION.md) |
| 15-28 (2 tasks) | 15-28 | 19 (gap) | AUTH-02 | T-15-401..T-15-409 (9 rows) | Close GC2-WR-01, the GC-WR-02 neighbour. | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_authority_record.py tests/test_demo0_source_classifier.py` | ✅ | ✅ green (gap gate at `0e71aa447e`: every `tests/test_demo0_*.py` file green, 14 + 1119 passed; run 2 at plan 19-13: only the accepted residual failed) |
| 15-29 (2 tasks) | 15-29 | 20 (gap) | AUTH-03 | T-15-411..T-15-416 (6 rows) | Close GC2-WR-02, and correct GC2-IN-01 and GC2-IN-05 items 3-4. | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_population_gate.py tests/test_demo0_population_gate_mutation_kills.py` | ✅ | ✅ green (gap gate at `0e71aa447e`: every `tests/test_demo0_*.py` file green, 14 + 1119 passed; run 2 at plan 19-13: only the accepted residual failed) |
| 15-30 (2 tasks) | 15-30 | 21 (gap) | AUTH-02, AUTH-04 | T-15-421..T-15-427 (7 rows) | Close GC2-WR-03, the GC-WR-03 neighbour. | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_authority_record.py` | ✅ | ✅ green (gap gate at `0e71aa447e`: every `tests/test_demo0_*.py` file green, 14 + 1119 passed; run 2 at plan 19-13: only the accepted residual failed) |
| 15-31 (2 tasks) | 15-31 | 22 (gap) | AUTH-01, AUTH-02, AUTH-03, AUTH-04 | T-15-431..T-15-436 (6 rows) | Close GC2-WR-04, the GC-WR-08 neighbour. | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_phase_governance.py` | ✅ | ✅ green (gap gate at `0e71aa447e`: every `tests/test_demo0_*.py` file green, 14 + 1119 passed; run 2 at plan 19-13: only the accepted residual failed) |
| 15-32 (2 tasks) | 15-32 | 23 (gap) | AUTH-01, AUTH-02, AUTH-03, AUTH-04 | T-15-441..T-15-449 (9 rows) | Disposition re-review #2 and correct the earlier records forward. | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_review_dispositions.py` | ✅ | ✅ green (gap gate at `0e71aa447e`: every `tests/test_demo0_*.py` file green, 14 + 1119 passed; run 2 at plan 19-13: only the accepted residual failed) |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

### Requirement → test map (fixed pre-planning)

| Req ID | Behavior | Test Type | Automated Command | File Exists? |
|--------|----------|-----------|-------------------|-------------|
| AUTH-01 | Hayes commit + EMS commit resolved from git, not transcribed; branch/tag/dirty-count present | unit | `./.venv/Scripts/python.exe -m pytest tests/test_demo0_git_reader.py -x --basetemp=.pytest-temp` | ❌ W0 |
| AUTH-01 | `commit_drift_from_pin` computed live, not a dead literal | unit, non-vacuity | `./.venv/Scripts/python.exe -m pytest tests/test_demo0_git_reader.py -k drift -x --basetemp=.pytest-temp` | ❌ W0 |
| AUTH-02 | Every cited source classified `PUBLISHED`/`CANDIDATE`/`ACTIVATED`/`UNRESOLVED` | unit | `./.venv/Scripts/python.exe -m pytest tests/test_demo0_source_classifier.py -x --basetemp=.pytest-temp` | ❌ W0 |
| AUTH-02 | A `CANDIDATE` source cannot raise `demo_eligible` to true — observed RED first against the real D15-10 fixtures | unit, RED-first | `./.venv/Scripts/python.exe -m pytest tests/test_demo0_source_classifier.py -k candidate_cannot -x --basetemp=.pytest-temp` | ❌ W0 |
| AUTH-02 | `ACTIVATED` partition empty over the real ledger, AND classifier structurally *capable* of reaching it | unit + structural non-vacuity | `./.venv/Scripts/python.exe -m pytest tests/test_demo0_source_classifier.py -k activated -x --basetemp=.pytest-temp` | ❌ W0 |
| AUTH-03 | Population gate fails closed on all 9 mutant arms, each with its own exact `BLOCKING_REASON` | mutation-kill | `./.venv/Scripts/python.exe -m pytest tests/test_demo0_population_gate_mutation_kills.py -x --basetemp=.pytest-temp` | ❌ W0 |
| AUTH-03 | The unmutated real catalog passes (80 unique IDs, both endpoints present) | unit, positive path | `./.venv/Scripts/python.exe -m pytest tests/test_demo0_population_gate.py -k real_catalog -x --basetemp=.pytest-temp` | ❌ W0 |
| AUTH-04 | All 17 components resolve to `found`/`moved`/`absent`, none silently skipped | unit + non-vacuity | `./.venv/Scripts/python.exe -m pytest tests/test_demo0_component_discovery.py -x --basetemp=.pytest-temp` | ❌ W0 |
| AUTH-04 | `_SWEPT_MODULE_STEM_GLOBS` widened to include `demo0_*.py`, drift assertion updated in the same edit | regression | `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_enforced_claim_gate.py -x --basetemp=.pytest-temp` | ✓ exists — edit, not create |

---

## Wave 0 Requirements

- [ ] `tests/test_demo0_git_reader.py` — stubs for AUTH-01
- [ ] `tests/test_demo0_source_classifier.py` — stubs for AUTH-02
- [ ] `tests/test_demo0_population_gate.py` — stubs for AUTH-03 positive path
- [ ] `tests/test_demo0_population_gate_mutation_kills.py` — stubs for AUTH-03 fail-closed arms
- [ ] `tests/test_demo0_component_discovery.py` — stubs for AUTH-04
- [ ] `.planning/phases/15-authority-resolution-discovery/15-MUTATION-LEDGER.md` — the mutant ledger
      the D15-08 harness pins itself against (PM-01..PM-09)
- [ ] `generated/demo/` — new directory, no existing scaffold
- [ ] `schemas/demo0_authority_record.schema.json` — recommended, no existing scaffold

*No framework install needed — pytest is already the project framework and already configured.*

---

## Non-Vacuity Audit — what would make each named check fail

> This project's documented defect class is **a control that passes identically with the feature
> under test disabled** (met five times in six phases; plan `14-14` reached the "mutation kill,
> never a count of forms" rule after three consecutive overclaims). A check whose failure condition
> cannot be stated here is a check that cannot fire, and must not be counted as a mitigation.

| Check | What makes it fail |
|-------|--------------------|
| `test_demo0_git_reader.py` drift leg | Fails if `commit_drift_from_pin` is hard-coded rather than computed from a live `rev-parse HEAD`. Non-vacuity leg monkeypatches a resolved commit ≠ `RECORDED_PIN` and asserts the field flips to `True`. |
| `test_demo0_source_classifier.py` candidate-cannot-raise leg | Must be **observed RED pre-fix** (AUTH-02's own mandate) against the two real untracked EMS onboarding files (D15-10). Fails if the classifier or the eligibility function is changed to skip the classification check. |
| `test_demo0_source_classifier.py` `ACTIVATED`-emptiness leg | Emptiness alone can never fail — nothing in the real ledger triggers `ACTIVATED` either way. **Must** be paired with a synthetic-input leg proving the classifier *can* reach `ACTIVATED` given a D15-09-shaped input. Without that pairing the check is vacuous by construction (RESEARCH Pitfall 3). |
| `test_demo0_population_gate_mutation_kills.py` | Fails if any of PM-01..PM-09 survives — i.e. if field-absence/field-emptiness handling regresses to checking wrong *values* only. A surviving mutant is a finding about the controls, not about the mutant. |
| `test_demo0_component_discovery.py` | Two assertion legs required. Fails if the discovered/declared comparison narrows silently (a search regresses to matching nothing) **or** widens silently (a signature loosens and matches an unintended file). Follows `test_the_swept_module_discovery_pin_is_not_vacuous`. |
| `tests/test_portfolio_enforced_claim_gate.py` (widened) | Fails if `demo0_*.py` modules land in `src/hayes_verify/` without `_SWEPT_MODULE_STEM_GLOBS` / `_SWEPT_MODULE_STEMS` being updated in the same commit. The existing drift assertion (line 126) already fires when the two constants disagree. |

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| The 17-vs-14 component reconciliation is written down | AUTH-04 / D15-14 | A written record, not a runtime behavior — SC4 grades it "by written record" | Read the reconciliation section of the phase's inventory artifact; confirm all 17 spec § 4 items are enumerated and the four collapsed AA4 entries are named |
| The `UNRESOLVED` fourth state is recorded as a deliberate addition to a three-state requirement | AUTH-02 / D15-11 | Judgement about whether the addition is disclosed, not a computable property | Confirm the artifact and plan record `UNRESOLVED` as an addition with the `13-02` enforcement-kind precedent cited |
| The dirty-path count's raw-vs-filtered choice is stated, with **both** numbers recorded | AUTH-01 / Claude's Discretion | Which number is authoritative is a recorded decision; that both appear is checkable, that the choice is right is not | Confirm the record carries both `dirty_path_count_raw` and `dirty_path_count_filtered` and names which is authoritative |

---

## Validation Sign-Off

- [x] All tasks have `<automated>` verify or Wave 0 dependencies
- [x] Sampling continuity: no 3 consecutive tasks without automated verify
- [x] Wave 0 covers all MISSING references
- [x] No watch-mode flags
- [x] Every check in the Non-Vacuity Audit names a real failure condition
- [x] Feedback latency < 30s at task granularity
- [ ] `nyquist_compliant: true` set in frontmatter — **left unticked.** The phase's one budgeted
      full-suite run (plan `15-09` Task 3) observed a new failure
      (`tests/test_lint_line_length_regression.py::test_no_tracked_python_file_carries_an_over_length_line`),
      not only the two accepted-residual RED-2/RED-3 failures. `nyquist_compliant` is set `false` in
      the frontmatter per this plan's own Step D condition, with the full reasoning in
      `15-AUTHORITY-DECISIONS.md` § 7. The new failure was fixed and confirmed green by targeted
      (not full-suite) reruns after the budgeted run — the fix is real, but it does not retroactively
      satisfy a condition gated on what the qualifying run itself observed. Re-affirmed 2026-09-15 at the
      retroactive `/gsd-validate-phase 15`: a later qualifying run (19-13 run 2) showed no recurrence, and the
      developer selected "Keep false, cite run 2 (Recommended)" (`.planning/v3.0-AUDIT-CLOSE-RULINGS.md` Q1).

**Approval:** pending

---

## Validation Audit 2026-09-15

Retroactive `/gsd-validate-phase 15` (State A), run as route B of the v3.0 milestone audit (`.planning/v3.0-MILESTONE-AUDIT.md`). No test was added and no nyquist auditor was spawned: every requirement AUTH-01..04 already has automated verification, and the gap-closure plans' test files are green in the orchestrator's DEMO-0 gate at `0e71aa447e` and in run 2 (plan 19-13).

| Metric | Count |
|--------|-------|
| Requirements audited | 4 (AUTH-01 carried to Phase 19; AUTH-02, AUTH-03, AUTH-04) |
| Gaps found | 2 -- the 23 gap-closure plans 15-10..15-32 had no map rows; row 15-09 T3 red |
| Resolved | 1 -- 23 plan rows added (developer selection "One row per plan (Recommended)", Q2) |
| Kept as recorded | 1 -- 15-09 T3 stays red and `nyquist_compliant: false` under § 7, with run 2 cited as later non-recurrence (developer selection "Keep false, cite run 2 (Recommended)", Q1) |
| Tests added by this audit | 0 |
