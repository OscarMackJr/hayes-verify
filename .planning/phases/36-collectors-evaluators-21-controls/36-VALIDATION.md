---
phase: 36
slug: collectors-evaluators-21-controls
status: draft
nyquist_compliant: false
wave_0_complete: false
created: 2026-10-07
---

# Phase 36 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution. Source: `36-RESEARCH.md`
> § Validation Architecture. Test names are proposals; the plans fix the spellings.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest 8.4.2 (venv), jsonschema 4.26.0 |
| **Config file** | existing repository pytest config (no change allowed); `-p tests.aa4_suite_netblock` |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo3_*.py tests/test_demo2_layer_confinement.py` |
| **Full suite command** | three serial shards per `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md` (background only) |
| **Estimated runtime** | quick: minutes; each shard ~40-50 min |

Never bare `python` (T-1-28). Background anything over one minute (600 s executor watchdog). Read
pass/fail from pytest's own summary line, never a piped exit code.

---

## Sampling Rate

- **After every task commit:** the task's new test file(s), plus after any task adding a module or
  test file: `tests/test_demo1a_profile_boundaries.py tests/test_demo3_w1_reach.py
  tests/test_suite_shard_partition.py tests/test_lint_line_length_regression.py
  tests/test_demo2_layer_confinement.py`
- **After every plan wave:** all `tests/test_demo3_*.py` and `tests/test_demo2_*.py`; plus
  `tests/test_demo0_*.py` in the background after any new src module (Phase 15 discovery-token collision)
- **Before `/gsd-verify-work`:** three serial shards; baseline is the known failures recorded in
  `35-SUITE-RUN.md`; anything else is new
- **Max feedback latency:** quick run under 600 s

---

## Per-Task Verification Map

Filled by the planner per task. Requirement-level map:

| Req | Behavior | Test Type | Automated Command | File Exists | Status |
|-----|----------|-----------|-------------------|-------------|--------|
| EVAL-01 | each pure comparison kind on synthetic criteria; total on hostile input; comparison/collector modules outcome-free | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo3_comparison_kinds.py` | ❌ W0 | ⬜ pending |
| EVAL-01 | per-control: compares (PASS/HRR on match, FAIL with field/expected/observed on mismatch) or emits recorded unsupported reason, ×21 | unit | `... tests/test_demo3_control_evaluators.py` | ❌ W0 | ⬜ pending |
| EVAL-01 | presence alone never PASS (011, 017, 020, 021, 042, 079) with disarm leg | unit | `... tests/test_demo3_control_evaluators.py` | ❌ W0 | ⬜ pending |
| EVAL-01 | collectors: binding table = 21 controls; injected `observed_content` digest-verified (R36-P1) | unit | `... tests/test_demo3_control_collectors.py` | ❌ W0 | ⬜ pending |
| EVAL-01 | no synthetic criterion value in `src/` or the ruled record (planted control fires) | sweep | `... tests/test_demo3_synthetic_criteria_sweep.py` | ❌ W0 | ⬜ pending |
| EVAL-01 | ruled-criteria record: closed schema, built by code, bound to ruling commit, verbatim transcription | structural | `... tests/test_demo3_criteria_ruling_record.py` | ❌ W4 | ⬜ pending |
| EVAL-01 | post-criteria counts: sum 21, derived by code, bound to ruling commit, `EXPECTED_COUNTS.json` byte-unchanged | structural | `... tests/test_demo3_expected_counts_post_criteria.py` | ❌ W5 | ⬜ pending |
| EVAL-02 | 6 kinds × 21 controls × 2 regimes: no PASS, no HRR; per-check disarm/restore legs (ImportError is not RED) | unit | `... tests/test_demo3_degraded_inputs.py tests/test_demo3_chain_load_bearing.py` | ❌ W0 | ⬜ pending |
| EVAL-02 | clean-input leg under all-admitted test criteria reaches PASS/HRR for the 16 | unit | `... tests/test_demo3_degraded_inputs.py` | ❌ W0 | ⬜ pending |
| EVAL-02 | tampered = digest mismatch against Phase 35 binding, every class | unit | `... tests/test_demo3_degraded_inputs.py` | ❌ W0 | ⬜ pending |
| EVAL-03 | transitive import closure of every `src/hayes_verify/demo3_*` never reaches the tests/-only seam; planted imports fire | closure | `... tests/test_demo3_seam_isolation.py` | ❌ W0 | ⬜ pending |
| EVAL-03 | `TEST_ONLY_SEAM`-stamped result rejected where live required; real authority refuses all 21 first | schema/unit | `... tests/test_demo3_seam_isolation.py tests/test_demo3_evaluator_output.py` | ❌ W0 | ⬜ pending |
| guard | purity/network/discovery/live-path sweeps | sweep | `... tests/test_demo2_layer_confinement.py tests/test_demo3_w1_reach.py` | ✅ | ⬜ pending |
| guard | checkpoint packet fidelity, pinned questions, never auto-approvable | structural | `... tests/test_demo3_criteria_gate.py` | ❌ W2 | ⬜ pending |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [ ] New test modules listed above, each assigned in `tests/suite_shards.json`
- [ ] `tests/`-only helpers: applicability seam, synthetic criteria, fixture content / `observed_content` builder (outside the live-path EMS sweep globs)
- [ ] R36-P1/P2 rulings recorded before the first module lands — done (`36-PLANNING-RULINGS.md`, 3baa5b90d4)

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| Per-control criteria and thresholds ruled (D36-01) | EVAL-01 | developer judgement; `checkpoint:human-verify gate="blocking"`, never auto-approvable | orchestrator's own AskUserQuestion in main session; verbatim record committed alone |

---

## Validation Sign-Off

- [ ] All tasks have `<automated>` verify or Wave 0 dependencies
- [ ] Sampling continuity: no 3 consecutive tasks without automated verify
- [ ] Wave 0 covers all MISSING references
- [ ] No watch-mode flags
- [ ] Feedback latency < 600s
- [ ] `nyquist_compliant: true` set in frontmatter

**Approval:** pending
