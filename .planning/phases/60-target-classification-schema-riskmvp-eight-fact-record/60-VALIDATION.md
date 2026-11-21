---
phase: 60
slug: target-classification-schema-riskmvp-eight-fact-record
status: validated
nyquist_compliant: true
wave_0_complete: true
created: 2026-11-21
---

# Phase 60 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution.
>
> Written from `60-RESEARCH.md` § Validation Architecture. Test file names are the research's proposals. The
> planner may rename them inside the Q9 pattern `tests/test_ems_v2_*.py`, and the per-task rows below are then
> filled from the final plans.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest (venv), `jsonschema` 4.26.0 `Draft202012Validator`, network block `-p tests.aa4_suite_netblock` |
| **Config file** | `pyproject.toml` `[tool.pytest.ini_options]` (testpaths `tests`; addopts owns the temp dir, never passed by hand) |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_ems_v2_target_classification.py tests/test_ems_v2_target_questions.py tests/test_suite_shard_partition.py` |
| **Full suite command** | not used (about 5.5 h; Q3 is targeted tests plus audit). The phase gate uses runs A, B and C |
| **Estimated runtime** | quick run: under 30 s. Run A: about 10.5 min. Run B: about 5.5 min |

---

## Sampling Rate

- **After every task commit:** the quick run command. Also run ruff on the edited files only, and
  `tests/test_lint_line_length_regression.py` after any `tests/*.py` edit.
- **After every plan wave:** the quick run, `tests/test_demo0_component_discovery.py` (about 8 s), and
  `59-DISPATCH-CHECK.py.txt --end HEAD` (`PROBLEMS 0`).
- **Phase gate:**
  - runs A and B one at a time in the background, then run C;
  - `59-EREG-COMPARE.py.txt` against `59-EREG-BASELINE-RUN.txt` must print `CHANGES 0`;
  - `git diff --name-status --diff-filter=MDRT 2237ab9d23 HEAD -- src schemas tests scripts docs .gitignore`
    prints only `M tests/suite_shards.json`.
- **Max feedback latency:** 30 s for the quick run.

---

## Per-Requirement Verification Map

| Req / SC | Behavior | Test Type | Automated Command | File Exists | Status |
|----------|----------|-----------|-------------------|-------------|--------|
| EFACT-01 / SC1 | schema is valid Draft 2020-12; omitting any one of 8 facts rejects; a value outside the three states rejects; extra key at root or on facts rejects; each constraint load-bearing | unit | quick run `-k schema` | ✅ | ✅ green |
| EFACT-01 / SC1 | the RiskMVP record validates once the ruling is COMPLETE; it is absent in UNASKED/PARTIAL | unit | quick run `-k record` | ✅ | ✅ green |
| EFACT-01 | record identity equals the RiskMVP URL and full commit; literals cross-checked against `tests/demo3_w1_builder.py` by `ast` (no import) | unit | quick run `-k identity` | ✅ | ✅ green |
| EFACT-02 / SC2 | ruling parser rules, each with `test_<rule>_is_load_bearing` (in memory); rehearsal over skeleton, partial, complete, Other, duplicate, missing | unit | quick run `-k ruling` | ✅ | ✅ green |
| EFACT-02 / SC2 | record values equal the recorded answers; a partial ruling fills only the facts it names | unit | quick run `-k coupling` | ✅ | ✅ green |
| EFACT-02 / D60-03 | generated question and effect text equals the committed sheet; quotes are substrings of the copy; resolution-table mutants change or refuse the output | unit | quick run (questions file) | ✅ | ✅ green |
| SC3 | the copy gives only the three states for all 8 facts; the undefined four equal `fields_not_usable_in_rules`; the finding record quotes equal the copy | unit | quick run `-k finding` | ✅ | ✅ green |
| SC4 / EREG-01 | dispatch check `PROBLEMS 0`; MDRT diff only `M tests/suite_shards.json`; runs A and B `CHANGES 0` | command | phase-gate commands above | ✅ (Phase 59) | ✅ green |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [x] `schemas/ems_v2_target_classification.schema.json`
- [x] `tests/test_ems_v2_target_classification.py` — schema, record, identity, ruling parser, coupling
- [x] `tests/test_ems_v2_target_questions.py` — generator, question sheet, finding record
- [x] a shard-3 row in `tests/suite_shards.json` for each new test file, in the same commit (R59-01, R59-03)

*No framework install is needed.*

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| The eight values are the developer's own answers | EFACT-02 | No test can prove authorship. The provenance-sentence check is a presence check only | A blocking `checkpoint:human-verify`, never auto-approved: the orchestrator's own `AskUserQuestion`, one fact per call, the three states only, none marked Recommended; the ruling is committed alone |
| An "Other" answer, or an SC3 finding, is ruled by the developer | EFACT-02 / SC3 | It is a judgement | It is recorded verbatim as a finding; the fact stays unanswered until a state is selected |

---

## Validation Sign-Off

- [x] All tasks have `<automated>` verify or Wave 0 dependencies
- [x] Sampling continuity: no 3 consecutive tasks without automated verify
- [x] Wave 0 covers all MISSING references
- [x] No watch-mode flags
- [x] Feedback latency < 30 s
- [x] `nyquist_compliant: true` set in frontmatter

**Approval:** validated 2026-11-21 (rows measured at 26cdfb7460: run C 222 passed, run D 13 passed, runs A/B CHANGES 0; 60-VERIFICATION.md 4/4)
