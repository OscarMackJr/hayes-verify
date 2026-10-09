---
phase: 37
slug: fixture-end-to-end-package
status: draft
nyquist_compliant: false
wave_0_complete: false
created: 2026-10-09
---

# Phase 37 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution. Source: `37-RESEARCH.md`
> § Validation Architecture. Test names there are proposals; the plans fix them.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest, always through `./.venv/Scripts/python.exe -m pytest` (never bare `python` or `pytest`) |
| **Config file** | `pyproject.toml` (byte-pinned, no edits); no `conftest.py`; never pass `--basetemp` |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo3_fixture_run_<module>.py` |
| **Full suite command** | the three serial shards of `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md`; never the unsharded run |
| **Estimated runtime** | quick: about a minute per module (child-process replay tests longer); each shard over 3600 s |

---

## Sampling Rate

- **After every task commit:** the new module's own test file, plus lint of only the files that task
  edited, plus `tests/test_lint_line_length_regression.py`.
- **After every plan wave:** the new `tests/test_demo3_fixture_run_*.py` set plus the pin modules:
  `test_demo3_seam_isolation.py`, `test_demo2_layer_confinement.py`, `test_demo3_w1_reach.py`,
  `test_demo3_layer_hygiene.py`, `test_demo3_module_surface.py`, `test_demo2_fixture_sweep.py`,
  `test_demo1a_profile_boundaries.py`, `test_suite_shard_partition.py`.
- **After the first src module lands, and again at close:** every `tests/test_demo0_*.py`, in the
  background (about 55 min).
- **Before `/gsd-verify-work`:** the three shards, compared against the known-failure baseline.
- **Run discipline:** one pytest process at a time; any run over a minute goes to the background via
  `run_in_background`; pass or fail is read from pytest's own summary line, never from a piped exit code.

---

## Per-Task Verification Map

Task ids are filled in when the plans exist. Rows are the distinct checks the plans must create.

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---------|------|------|-------------|------------|-----------------|-----------|-------------------|-------------|--------|
| TBD | TBD | TBD | D37-07 / R37-P2 | — | CR36-W1..W4 confirmed closed by 36-19; nothing edited | unit | the four named 36-19 tests | ✅ | ⬜ pending |
| TBD | TBD | TBD | EVAL-04 SC1 | — | all 21 controls run end to end into a package valid under the new schema | integration | named end-to-end test | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | EVAL-04 SC1 | — | demo1a and demo1b package schemas byte-unchanged | unit | sha256 pin test + `git diff --quiet` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | D37-03 | T-36-48, T-36-89 | package schema refuses `TEST_ONLY_SEAM`; seam schema refuses `EMS_AUTHORITY`; negative control each way | unit | named refusal tests | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | D37-02 / R37-P1 | — | entry refuses mixed or absent stamps; entry and launcher closures clear D35-15 and EVAL-03 | unit | named closure and stamp tests | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | EVAL-04 SC2, D37-10 | — | fresh-process second run reproduces package and seam artifact bytes | integration | named replay tests (child process, venv interpreter) | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | D37-09 | — | no clock or run-root field; different directories give identical bytes | unit | named test | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | D37-11 | — | committed goldens equal a fresh run | integration | named rebuild test | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | D37-12 | — | command refuses `evidence/`, `generated/`, links and outside-root output; launcher takes no applicability argument | unit | named refusal tests with disarm and restore legs | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | D37-06 | T-36-115 | slot-naming refusal with a named code, disarm and restore leg | unit | named test | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | D37-08 | — | every binding digest recomputed from committed files; fixture statement const | unit | named test | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | D37-05 / R37-P3 | — | 21 empty citation lists under real authority; no bundle or raw observation in the package | unit | named test | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | D37-04 | — | mismatch fixture reaches `FAIL` end to end and stays out of the counts | integration | named test | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | EVAL-04 SC3, D37-13 | — | matrix derived from the sealed documents only; a planted difference reads `DIFFER` | unit | named tests | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | D37-14 | — | observed figures against both pre-registrations; Phase 34 difference reported without stopping | integration | named test | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | D37-15 | — | comparison record: closed schema, rebuild equality, `.md` view check, score and compliance wording sweep | unit | named tests | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | D37-16 / R37-P4 | — | limitation list pinned, four codes at least | unit | named test | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | Hygiene | — | new files and the new fixture root pass the hygiene and fixture sweeps | unit | new sibling hygiene module | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | Cap gate (D34-03) | — | every new string field cites `FIELD_LENGTH_MEASUREMENT.json` | unit | named cap tests with a negative control | ❌ W0 | ⬜ pending |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [ ] New `tests/test_demo3_fixture_run_*.py` modules and the tests-side builders they use
- [ ] The clean and mismatch fixture directories (outside `tests/fixtures/`) and their sweep
- [ ] The two src modules, each with its R37-P1 pre-registration bump in the same commit
- [ ] Rows and `collected` bumps in `tests/suite_shards.json`
- [ ] Ground truth measured by the orchestrator before the executor is dispatched (21 observed rows; the
      split on the R37-P4 clean content)

No framework install is needed.

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| A difference from the post-criteria pre-registration | D37-14 | The developer decides whether to record it as found or investigate a defect; no test can rule | Execution halts; the orchestrator reports observed and expected values and asks |

All other phase behaviors have automated verification.

---

## Validation Sign-Off

- [ ] All tasks have `<automated>` verify or Wave 0 dependencies
- [ ] Sampling continuity: no 3 consecutive tasks without automated verify
- [ ] Wave 0 covers all MISSING references
- [ ] No watch-mode flags
- [ ] Feedback latency within the per-task sampling above
- [ ] `nyquist_compliant: true` set in frontmatter

**Approval:** pending
