---
phase: "16"
slug: "control-support-matrix"
# status lifecycle: draft (seeded by plan-phase) → validated (set by validate-phase §6)
# audit-milestone §5.5 distinguishes NOT-VALIDATED (draft) from PARTIAL (validated + nyquist_compliant: false) (#2117)
status: validated
nyquist_compliant: true
wave_0_complete: true
created: "2026-09-11"
validated: "2026-09-15"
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
| 16-01.T1 | 16-01 | 1 | CTRL-01, CTRL-02, CTRL-05 | T-16-04 | Published matrix builds/validates/writes for all 80 controls, touching nothing under `registry/` or `../ems` | unit + other | `./.venv/Scripts/python.exe -m hayes_verify.demo0_control_support_matrix; echo "EXIT=$?"` | `src/hayes_verify/demo0_control_support_matrix.py` | ✅ green |
| 16-01.T2 | 16-01 | 1 | CTRL-01, CTRL-02, CTRL-03, CTRL-05, CTRL-06 | T-16-02 | Validation block and derived counts are computed from the rows; the writer refuses a contradicting count before any byte is written | unit | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_control_support_matrix.py --basetemp=.pytest-temp` | `tests/test_demo0_control_support_matrix.py` | ✅ green |
| 16-02.T1 | 16-02 | 2 | CTRL-05 | T-16-13 | Untracked evaluator code is never treated as published for condition 5, on a real supported row | unit | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_control_support_matrix.py -k real_supported_row --basetemp=.pytest-temp` | `tests/test_demo0_control_support_matrix.py` | ✅ green |
| 16-02.T2 | 16-02 | 2 | CTRL-02, CTRL-03 | T-16-11 | `MACHINE_READY` holds iff all six machine-side conditions are `DEMONSTRATED`, exhaustively | unit | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_control_support_matrix.py -k "state_precedence_is_pinned or machine_ready_iff_six_conditions or blocking_reason_order_is_numeric" --basetemp=.pytest-temp` | `tests/test_demo0_control_support_matrix.py` | ✅ green |
| 16-03.T1 | 16-03 | 3 | CTRL-03 | T-16-18 | The mutation harness restores every swapped module attribute; D16-07's rename mutant is killed | mutation-kill | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_control_support_matrix_mutation_kills.py -k name_mismatch --basetemp=.pytest-temp` | `tests/test_demo0_control_support_matrix_mutation_kills.py` | ✅ green |
| 16-03.T2 | 16-03 | 3 | CTRL-03 | T-16-15 | Both CTRL-03 inversions observed RED against four named defects (M16-03..M16-06) before being trusted | mutation-kill / inversion | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_control_support_matrix_mutation_kills.py -k "machine_ready_inversion or eligibility_inversion" --basetemp=.pytest-temp` | `.planning/phases/16-control-support-matrix/16-RED-OBSERVATIONS.md` | ✅ green |
| 16-03.T3 | 16-03 | 3 | CTRL-03 | T-16-17 | Every live-uniform condition arm (2, 4, 5, 6, 7-10) is proved reachable to its opposite status on synthetic sources | mutation-kill / reachability | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_control_support_matrix_mutation_kills.py --basetemp=.pytest-temp` | `.planning/phases/16-control-support-matrix/16-MUTATION-LEDGER.md` | ✅ green |
| 16-04.T1 | 16-04 | 4 | CTRL-05 | T-16-22 | The candidate shadow pass runs, changing nothing under `registry/`; published fields stay byte-identical | unit + other | `./.venv/Scripts/python.exe -m hayes_verify.demo0_control_support_matrix; echo "EXIT=$?"` | `src/hayes_verify/demo0_control_support_matrix.py` | ✅ green |
| 16-04.T2 | 16-04 | 4 | CTRL-05 | T-16-20 | No candidate value ever reaches a published field, state or count — observed RED against two leak mutants (M16-07, M16-08) | unit + isolation | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_control_support_matrix.py -k candidate_isolation --basetemp=.pytest-temp` | `tests/test_demo0_control_support_matrix.py` | ✅ green |
| 16-05.T1 | 16-05 | 5 | CTRL-06 | T-16-26 | The seven § 12 concepts are seven distinct fields with pairwise-disjoint vocabularies, apart from the one D16-14 pinned exception | unit (structural) | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_control_support_matrix.py -k concept_vocabularies_disjoint --basetemp=.pytest-temp` | `tests/test_demo0_control_support_matrix.py` | ✅ green |
| 16-05.T2 | 16-05 | 5 | CTRL-02, CTRL-04 | T-16-28 | No literal 15/20/25/80 (nor any out-of-scope integer) governs eligibility; the demo-eligible count is derived from the rows | AST/structural | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_control_support_matrix.py -k "result_shaped or no_literal_governs_eligibility or derived_from_the_rows" --basetemp=.pytest-temp` | `tests/test_demo0_control_support_matrix.py` | ✅ green |
| 16-05.T3 | 16-05 | 5 | CTRL-02, CTRL-04, CTRL-06 | T-16-30 | Every structural constraint in the schema has a firing negative control next to a positive control | schema | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_control_support_matrix_schema.py --basetemp=.pytest-temp` | `tests/test_demo0_control_support_matrix_schema.py` | ✅ green |
| 16-06.T1 | 16-06 | 6 | CTRL-01..CTRL-06 | T-16-03 | The decision record states its required positions, every cited test resolves, and no Phase 16 plan text invokes a bare interpreter | unit + documentation | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_control_support_matrix.py -k "decision_record or phase_sixteen_plan" --basetemp=.pytest-temp` | `.planning/phases/16-control-support-matrix/16-MATRIX-DECISIONS.md` | ✅ green |
| 16-06.T2 | 16-06 | 6 | CTRL-01..CTRL-06 | T-16-33 | The phase's single full-suite run is taken once and reconciled against the accepted residual by node ID, with no new failure rounded into it | other (full-suite reconciliation) | `./.venv/Scripts/python.exe -m pytest -q -rf --basetemp=.pytest-temp` | `.planning/phases/16-control-support-matrix/16-MATRIX-DECISIONS.md` § 11 | ✅ green |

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

- [x] `tests/test_demo0_control_support_matrix.py` — CTRL-01/02/04/05/06 row-level assertions
- [x] `tests/test_demo0_control_support_matrix_schema.py` — schema validation + negative controls
- [x] `tests/test_demo0_control_support_matrix_mutation_kills.py` — the two CTRL-03 inversions, D16-07's arm, and any other vacuously-passing condition arm
- [x] `schemas/demo0_control_support_matrix.schema.json` — required before the schema tests can be written

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| Written record states preference for a smaller defensible profile over nominal 80-control coverage | CTRL-04 | Prose content; a presence check can pin the sentence but not its adequacy | Read the phase decision record; confirm the statement is present and not contradicted |

**Resolved 2026-09-11:** the CTRL-04 adequacy judgement was ruled `pass` by the developer at `/gsd-verify-work 16` (`16-UAT.md` test 1).

*All other phase behaviors have automated verification.*

---

## Validation Sign-Off

- [x] All tasks have `<automated>` verify or Wave 0 dependencies
- [x] Sampling continuity: no 3 consecutive tasks without automated verify
- [x] Wave 0 covers all MISSING references
- [x] No watch-mode flags
- [x] Feedback latency < 60s
- [x] `nyquist_compliant: true` set in frontmatter

**Approval:** pending — developer. The CTRL-04 adequacy judgement was ruled `pass` by the developer (`16-UAT.md` test 1, 2026-09-11); no agent approves this sign-off.

---

## Validation Audit 2026-09-15

Retroactive `/gsd-validate-phase 16` (State A), run as route B of the v3.0 milestone audit. All 14 map rows were already green and every requirement CTRL-01..06 has automated verification; the one manual-only item is resolved by the developer's recorded `16-UAT.md` ruling. Its test files are also green in the orchestrator's DEMO-0 gate at `0e71aa447e` and in run 2 (plan 19-13).

| Metric | Count |
|--------|-------|
| Requirements audited | 6 (CTRL-01..06) |
| Gaps found | 0 |
| Resolved | 0 (the CTRL-04 manual item was already resolved by 16-UAT.md) |
| Escalated to manual-only | 0 |
| Tests added by this audit | 0 |
