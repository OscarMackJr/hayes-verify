---
phase: "16"
slug: "control-support-matrix"
# status lifecycle: draft (seeded by plan-phase) → validated (set by validate-phase §6)
# audit-milestone §5.5 distinguishes NOT-VALIDATED (draft) from PARTIAL (validated + nyquist_compliant: false) (#2117)
status: draft
nyquist_compliant: false
wave_0_complete: false
created: "2026-09-11"
---

# Phase 16 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution.
> Seeded from `16-RESEARCH.md` § Validation Architecture. The per-task map is filled in by the planner.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest (via `./.venv/Scripts/python.exe -m pytest` — never bare `python`, T-1-28) |
| **Config file** | repository-root config, unchanged by this phase |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_control_support_matrix.py tests/test_demo0_control_support_matrix_schema.py tests/test_demo0_control_support_matrix_mutation_kills.py --basetemp=.pytest-temp` |
| **Full suite command** | `./.venv/Scripts/python.exe -m pytest -q -rf --basetemp=.pytest-temp` |
| **Estimated runtime** | quick: ~30 seconds; full suite: 8.5–30 minutes (measured variance in this tree) |

---

## Sampling Rate

- **After every task commit:** the task's targeted per-file run, plus `tests/test_portfolio_enforced_claim_gate.py` and `tests/test_lint_line_length_regression.py` whenever a `demo0_*.py` file is added or edited. Lint only the files the task edits (`ruff check <files>`); never repo-wide, never `--fix` (T-1-11).
- **After every plan wave:** `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_*.py --basetemp=.pytest-temp`
- **Before `/gsd-verify-work`:** at most one full-suite run for the phase, budgeted, taken once at the end
- **Max feedback latency:** ~60 seconds for per-file runs

---

## Per-Task Verification Map

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---------|------|------|-------------|------------|-----------------|-----------|-------------------|-------------|--------|
| (planner fills) | | | | | | | | | ⬜ pending |

### Requirement → Test Map (from research)

| Req ID | Behavior | Test Type | Automated Command |
|--------|----------|-----------|-------------------|
| CTRL-01 | Exactly one row per control, all 19 fields, six validation assertions computed | unit + schema | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_control_support_matrix.py -k population --basetemp=.pytest-temp` |
| CTRL-01/02 | No machine-support-state value emitted inside a result-shaped artifact | unit (named, structural) | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_control_support_matrix.py -k result_shaped --basetemp=.pytest-temp` |
| CTRL-02 | Every row carries one of the nine § 6 states | schema + unit | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_control_support_matrix_schema.py -k machine_support_state --basetemp=.pytest-temp` |
| CTRL-03 | Unsupported evaluator never reaches `MACHINE_READY` — observed RED first | mutation-kill / inversion | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_control_support_matrix_mutation_kills.py -k machine_ready_inversion --basetemp=.pytest-temp` |
| CTRL-03 | No-evidence-authority control never reaches `demo_eligible` — observed RED first | mutation-kill / inversion | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_control_support_matrix_mutation_kills.py -k eligibility_inversion --basetemp=.pytest-temp` |
| CTRL-03 | Every non-eligible row names its failing condition in `blocking_reason` | unit | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_control_support_matrix.py -k blocking_reason --basetemp=.pytest-temp` |
| CTRL-04 | Eligible count derived from rows; no literal 15/20/25/80 governs eligibility | AST/structural | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_control_support_matrix.py -k no_literal_governs_eligibility --basetemp=.pytest-temp` |
| CTRL-05 | Eligibility strictly against published authority; candidate delta isolated — RED first | unit + isolation | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_control_support_matrix.py -k candidate_isolation --basetemp=.pytest-temp` |
| CTRL-06 | Seven § 12 concepts distinct, pairwise-disjoint vocabularies | unit (structural) | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_control_support_matrix.py -k concept_vocabularies_disjoint --basetemp=.pytest-temp` |
| D16-07 | Name-mismatch arm fires by mutation (0 real mismatches) | mutation-kill | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_control_support_matrix_mutation_kills.py -k name_mismatch --basetemp=.pytest-temp` |
| Regression | Enforced-claim gate covers new `demo0_*.py` modules | existing gate | `./.venv/Scripts/python.exe -m pytest -q tests/test_portfolio_enforced_claim_gate.py --basetemp=.pytest-temp` |
| Regression | Line-length carve-out set unchanged | existing gate | `./.venv/Scripts/python.exe -m pytest -q tests/test_lint_line_length_regression.py --basetemp=.pytest-temp` |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [ ] `tests/test_demo0_control_support_matrix.py` — CTRL-01/02/04/05/06 row-level assertions
- [ ] `tests/test_demo0_control_support_matrix_schema.py` — schema validation + negative controls
- [ ] `tests/test_demo0_control_support_matrix_mutation_kills.py` — the two CTRL-03 inversions, D16-07's arm, and any other vacuously-passing condition arm
- [ ] `schemas/demo0_control_support_matrix.schema.json` — required before the schema tests can be written

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| Written record states preference for a smaller defensible profile over nominal 80-control coverage | CTRL-04 | Prose content; a presence check can pin the sentence but not its adequacy | Read the phase decision record; confirm the statement is present and not contradicted |

*All other phase behaviors have automated verification.*

---

## Validation Sign-Off

- [ ] All tasks have `<automated>` verify or Wave 0 dependencies
- [ ] Sampling continuity: no 3 consecutive tasks without automated verify
- [ ] Wave 0 covers all MISSING references
- [ ] No watch-mode flags
- [ ] Feedback latency < 60s
- [ ] `nyquist_compliant: true` set in frontmatter

**Approval:** pending
