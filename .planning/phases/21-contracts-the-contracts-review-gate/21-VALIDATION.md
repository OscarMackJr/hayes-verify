---
phase: "21"
slug: "contracts-the-contracts-review-gate"
# status lifecycle: draft (seeded by plan-phase) → validated (set by validate-phase §6)
# audit-milestone §5.5 distinguishes NOT-VALIDATED (draft) from PARTIAL (validated + nyquist_compliant: false) (#2117)
status: audited
nyquist_compliant: true
wave_0_complete: true
created: "2026-09-17"
audited: "2026-09-27"
audit_authority: "v4.0 close ruling C4 (.planning/v4.0-CLOSE-RULINGS.md) — retroactive Nyquist audit"
---

# Phase 21 — Validation Strategy

> Per-phase validation contract. Seeded as a draft on 2026-09-17 and never filled; this is a
> **retroactive** audit, written 2026-09-27 after the phase closed, under developer ruling C4
> ("Close process gaps first (Recommended)"). It maps each requirement and each ROADMAP success
> criterion to the automated test or recorded human verification that covers it. It re-rules
> nothing: the checkpoint rulings are cited from `21-CHECKPOINT-CONTRACTS-REVIEW.md`, not re-opened.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest >=8,<9 (pyproject.toml:19) |
| **Config file** | pyproject.toml [tool.pytest.ini_options] (basetemp .pytest-temp, gitignored) |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_target_contract_schema.py tests/test_demo1a_supported_control_profile_schema.py tests/test_demo1a_assessment_package_schema.py tests/test_demo1a_result_rules.py tests/test_demo1a_decision_record.py tests/test_demo1a_checkpoint_record.py tests/test_demo1a_checkpoint_ancestry.py tests/test_demo1a_profile_consumption_gate.py` |
| **Full suite command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock` (background it; 1-8 h, not run by this audit) |
| **Measured runtime (audit)** | 285 passed in 176.40 s, exit 0, one process, 2026-09-27 |

---

## Requirement Coverage

| Requirement | Verdict | Covering test(s) / record |
|-------------|---------|---------------------------|
| CONTRACT-01 | COVERED | `tests/test_demo1a_target_contract_schema.py`: `test_a_target_contract_naming_a_branch_is_rejected`, `test_a_target_contract_naming_a_tag_is_rejected`, `test_a_target_contract_naming_a_short_sha_is_rejected`, `test_a_branch_field_beside_the_sha_is_rejected`; CR-01 closure `test_every_pattern_bearing_string_definition_is_protected`, `test_the_protection_sweep_fires_on_a_planted_unprotected_definition`. RED observed first per `21-RED-OBSERVATIONS.md`. |
| CONTRACT-02 | COVERED | `tests/test_demo1a_supported_control_profile_schema.py` (schema fields); `tests/test_demo1a_profile_consumption_gate.py`: `test_a_profile_without_an_approval_block_is_refused`, CR-02 closure `test_a_dangling_committed_ruling_record_is_refused` + paired `test_the_same_dangling_commit_is_consumable_once_it_is_reachable`, `test_the_trusted_head_parameter_has_no_default`, `test_the_gate_calls_an_ancestry_check`. |
| CONTRACT-03 | COVERED | `tests/test_demo1a_assessment_package_schema.py`: `test_a_package_whose_run_id_equals_its_target_id_is_rejected` and siblings (35 tests). |
| CONTRACT-04 | COVERED (structure) + recorded human ruling | `tests/test_demo1a_decision_record.py` enforces D1-D7 structure and that the record carries no self-ruling; the rulings themselves live only in `21-CHECKPOINT-CONTRACTS-REVIEW.md` §§ D1-D7 (developer, 2026-09-17). |
| CONTRACT-05 | COVERED (automated) + MANUAL-ONLY (the ruling itself) | Automated: `tests/test_demo1a_checkpoint_record.py` (record shape, `ruling_record_problems`, 20-UAT quote binding), `tests/test_demo1a_checkpoint_ancestry.py::test_no_phase_22_to_27_artifact_predates_the_contracts_ruling` and `::test_the_pinned_ruling_commit_is_the_first_fully_ruled_version_of_the_record`. Manual: the blocking `checkpoint:human-verify` of plan 21-08, performed by the developer 2026-09-17 via the orchestrator's own AskUserQuestion, 20 of 20 APPROVING, record committed alone at 683372fbed. Cited, not re-ruled. |
| RESULT-01 | COVERED | `tests/test_demo1a_result_rules.py` (closed six-token `$defs.control_outcome`, no default branch; NOT_APPLICABLE rule-source leg). |
| RESULT-02 | COVERED | `test_an_evaluated_pass_citing_zero_evidence_records_is_rejected`, `test_an_evaluated_fail_citing_zero_evidence_records_is_rejected`. |
| RESULT-03 | COVERED | `test_no_run_status_token_is_success_shaped` and the `NO_CONTROL_RESOLVED` controls in `tests/test_demo1a_result_rules.py`. |
| RESULT-04 | COVERED | `test_an_authority_gap_without_a_reason_code_is_rejected`, `test_an_authority_gap_reason_on_any_other_outcome_is_rejected`, `test_the_authority_gap_reason_rule_is_load_bearing`, `test_the_authority_gap_reasons_distinguish_missing_from_disagreeing_sources`. |
| RESULT-05 | COVERED | `test_a_package_carrying_an_aggregate_score_grade_or_percentage_is_rejected`, `test_no_contract_schema_declares_a_score_grade_or_percentage_property`, `test_the_score_property_ban_fires_on_a_planted_property` (non-vacuity leg). |

## ROADMAP Success Criteria Coverage

| # | Criterion (short) | Verdict | Evidence |
|---|-------------------|---------|----------|
| 1 | Target contract: exact 40-hex SHA; branch, tag, short SHA each rejected by a firing negative control | COVERED | CONTRACT-01 row |
| 2 | Profile schema fields + dated approval record, unconsumable without it | COVERED | CONTRACT-02 row |
| 3 | Package schema fields, run id ≠ target id, four result rules each with its own named negative control | COVERED | CONTRACT-03, RESULT-01..05 rows |
| 4 | Decision record proposes, defaults none | COVERED (structure) + recorded human ruling | CONTRACT-04 row |
| 5 | Blocking checkpoint; no Phase 22+ artifact predates the ruling; never auto-approved or agent-authored | COVERED + MANUAL-ONLY | CONTRACT-05 row. The ancestry test was re-run on 2026-09-27 against the real HEAD, after Phases 22-27 all exist, and passes. |

---

## Per-Task Verification Map

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---------|------|------|-------------|------------|-----------------|-----------|-------------------|-------------|--------|
| 21-01 | 01 | 1 | CONTRACT-01 | see 21-SECURITY.md | branch/tag/short SHA rejected | unit (schema) | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_target_contract_schema.py` | ✅ | ✅ green |
| 21-02 | 02 | 2 | CONTRACT-02 | see 21-SECURITY.md | unapproved profile unconsumable | unit | `... tests/test_demo1a_supported_control_profile_schema.py tests/test_demo1a_profile_consumption_gate.py` | ✅ | ✅ green |
| 21-03 | 03 | 3 | CONTRACT-03 | see 21-SECURITY.md | run id distinct from target id | unit (schema) | `... tests/test_demo1a_assessment_package_schema.py` | ✅ | ✅ green |
| 21-04 | 04 | 4 | RESULT-01..05 | see 21-SECURITY.md | five result rules by construction | unit (schema) | `... tests/test_demo1a_result_rules.py` | ✅ | ✅ green |
| 21-05 | 05 | 5 | CONTRACT-04 (D21-16a) | see 21-SECURITY.md | sweep reaches golden location | integration | `... tests/test_demo1a_golden_package_sweep_coverage.py tests/test_demo1a_phase21_governance.py` | ✅ | ✅ green (sweep file re-run in the Phase 26 audit run, 2026-09-27) |
| 21-06 | 06 | 6 | CONTRACT-05 (crit. 5) | see 21-SECURITY.md | no pre-ruling Phase 22+ artifact | integration (git) | `... tests/test_demo1a_checkpoint_ancestry.py` | ✅ | ✅ green |
| 21-07 | 07 | 7 | CONTRACT-04 | see 21-SECURITY.md | seven items, none defaulted | unit (doc structure) | `... tests/test_demo1a_decision_record.py` | ✅ | ✅ green |
| 21-08 | 08 | 8 | CONTRACT-05 | see 21-SECURITY.md | ruling only by the developer | manual (checkpoint) + unit | `... tests/test_demo1a_checkpoint_record.py` | ✅ | ✅ green + human ruling recorded |
| 21-09 | 09 | 9 | CONTRACT-05 | see 21-SECURITY.md | ancestry pin only if all approved | integration (git) | `... tests/test_demo1a_checkpoint_ancestry.py tests/test_demo1a_checkpoint_record.py` | ✅ | ✅ green |
| 21-10 | 10 | 10 | CONTRACT-01/03 (CR-01) | see 21-SECURITY.md | no trailing-newline acceptance | unit (schema sweep) | `... tests/test_demo1a_target_contract_schema.py` | ✅ | ✅ green |
| 21-11 | 11 | 11 | CONTRACT-02 (CR-02) | see 21-SECURITY.md | dangling ruling commit refused | integration (git) | `... tests/test_demo1a_profile_consumption_gate.py` | ✅ | ✅ green |

`...` = `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock`.
*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

`tests/test_demo1a_phase21_governance.py` (6 tests) was not in this audit's run; it is cited from
`21-05-SUMMARY.md` and the phase's 667-test sweep recorded in `21-VERIFICATION.md`, not re-measured here.

---

## Wave 0 Requirements

Existing infrastructure covers all phase requirements. Every test file above existed and ran green
before the phase closed; no stub or fixture was missing. This audit added no test.

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Record |
|----------|-------------|------------|--------|
| The developer's twenty rulings on the three contracts, the result rules, D1-D7 and J1-J5 | CONTRACT-04, CONTRACT-05 | A human judgement no test can settle; CLAUDE.md § Human checkpoints | `21-CHECKPOINT-CONTRACTS-REVIEW.md`, committed alone at 683372fbed; 20/20 APPROVING. Performed 2026-09-17; cited, never re-ruled. |

---

## Audit Findings

- **MISSING: 0. PARTIAL: 0.** Every requirement and criterion has an automated check; the only
  manual element is the checkpoint ruling, which is a valid mitigation class and was performed.
- **Disclosed, not a gap:** review warnings WR-01 and WR-02 stay open by design (21-10/21-11 SUMMARYs).
- **Stale report:** the v4.0 audit lists `21-VERIFICATION.md` as stale; re-verifying it is out of
  C4's scope. This audit re-ran the eight phase test files directly (285 passed) instead of citing it.

## Validation Sign-Off

- [x] All tasks have automated verify, or a recorded human ruling for the checkpoint task
- [x] Sampling continuity: no 3 consecutive tasks without automated verify
- [x] Wave 0 covers all MISSING references (none)
- [x] No watch-mode flags
- [x] `nyquist_compliant: true` set in frontmatter

**Approval:** audited 2026-09-27 (retroactive, under ruling C4). Agent audit; not a developer ruling.
