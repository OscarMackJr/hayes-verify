---
phase: 21-contracts-the-contracts-review-gate
verified: 2026-09-17T23:00:00Z
status: passed
score: 5/5 must-haves verified
covered_files: [".planning/REQUIREMENTS.md", ".planning/phases/20-read-only-reconciliation-of-origin-main/20-UAT.md", ".planning/phases/21-contracts-the-contracts-review-gate/21-01-PLAN.md", ".planning/phases/21-contracts-the-contracts-review-gate/21-01-SUMMARY.md", ".planning/phases/21-contracts-the-contracts-review-gate/21-02-PLAN.md", ".planning/phases/21-contracts-the-contracts-review-gate/21-02-SUMMARY.md", ".planning/phases/21-contracts-the-contracts-review-gate/21-03-PLAN.md", ".planning/phases/21-contracts-the-contracts-review-gate/21-03-SUMMARY.md", ".planning/phases/21-contracts-the-contracts-review-gate/21-04-PLAN.md", ".planning/phases/21-contracts-the-contracts-review-gate/21-04-SUMMARY.md", ".planning/phases/21-contracts-the-contracts-review-gate/21-05-PLAN.md", ".planning/phases/21-contracts-the-contracts-review-gate/21-05-SUMMARY.md", ".planning/phases/21-contracts-the-contracts-review-gate/21-06-PLAN.md", ".planning/phases/21-contracts-the-contracts-review-gate/21-06-SUMMARY.md", ".planning/phases/21-contracts-the-contracts-review-gate/21-07-PLAN.md", ".planning/phases/21-contracts-the-contracts-review-gate/21-07-SUMMARY.md", ".planning/phases/21-contracts-the-contracts-review-gate/21-08-PLAN.md", ".planning/phases/21-contracts-the-contracts-review-gate/21-08-SUMMARY.md", ".planning/phases/21-contracts-the-contracts-review-gate/21-09-PLAN.md", ".planning/phases/21-contracts-the-contracts-review-gate/21-09-SUMMARY.md", ".planning/phases/21-contracts-the-contracts-review-gate/21-10-PLAN.md", ".planning/phases/21-contracts-the-contracts-review-gate/21-10-SUMMARY.md", ".planning/phases/21-contracts-the-contracts-review-gate/21-11-PLAN.md", ".planning/phases/21-contracts-the-contracts-review-gate/21-11-SUMMARY.md", ".planning/phases/21-contracts-the-contracts-review-gate/21-CHECKPOINT-CONTRACTS-REVIEW.md", ".planning/phases/21-contracts-the-contracts-review-gate/21-CONTEXT.md", ".planning/phases/21-contracts-the-contracts-review-gate/21-DECISION-RECORD.md", ".planning/phases/21-contracts-the-contracts-review-gate/21-DISCUSSION-LOG.md", ".planning/phases/21-contracts-the-contracts-review-gate/21-PATTERNS.md", ".planning/phases/21-contracts-the-contracts-review-gate/21-RED-OBSERVATIONS.md", ".planning/phases/21-contracts-the-contracts-review-gate/21-RESEARCH.md", ".planning/phases/21-contracts-the-contracts-review-gate/21-REVIEW-PACKET.md", ".planning/phases/21-contracts-the-contracts-review-gate/21-REVIEW.md", ".planning/phases/21-contracts-the-contracts-review-gate/21-VALIDATION.md", "schemas/demo1a_assessment_package.schema.json", "schemas/demo1a_contract_defs.schema.json", "schemas/demo1a_supported_control_profile.schema.json", "schemas/demo1a_target_contract.schema.json", "src/hayes_verify/demo1a_checkpoint_ancestry.py", "src/hayes_verify/demo1a_contracts.py", "src/hayes_verify/demo1a_profile_consumption_gate.py", "tests/test_demo1a_assessment_package_schema.py", "tests/test_demo1a_checkpoint_ancestry.py", "tests/test_demo1a_checkpoint_record.py", "tests/test_demo1a_decision_record.py", "tests/test_demo1a_profile_consumption_gate.py", "tests/test_demo1a_result_rules.py", "tests/test_demo1a_supported_control_profile_schema.py", "tests/test_demo1a_target_contract_schema.py"]
covered_digest: "v1:sha256:e42d400bbbaa2197983b8a153cc5ed3cbef832337f56964e2126a36a49cb021e"
behavior_unverified: 0
overrides_applied: 0
re_verification: null
---

# Phase 21: Contracts, the Contracts Review Gate — Verification Report

**Phase Goal:** the target-contract, supported-control-profile and assessment-package schemas —
including the four hard result rules — are written, every open contract decision is resolved
rather than silently defaulted, and the whole set is put to the developer at a blocking
checkpoint; no implementation phase begins before the developer's ruling is recorded verbatim.

**Verified:** 2026-09-17
**Status:** passed
**Re-verification:** No — initial verification

## Goal Achievement

### Observable Truths (ROADMAP Success Criteria)

| # | Truth | Status | Evidence |
|---|-------|--------|----------|
| 1 | The three DEMO-1A contract schemas (target contract, supported-control profile, assessment package) exist and are structurally sound | ✓ VERIFIED | `schemas/demo1a_target_contract.schema.json`, `schemas/demo1a_supported_control_profile.schema.json`, `schemas/demo1a_assessment_package.schema.json` exist; `./.venv/Scripts/python.exe -m pytest -q tests/test_demo1a_target_contract_schema.py tests/test_demo1a_supported_control_profile_schema.py tests/test_demo1a_assessment_package_schema.py` — all pass as part of the 667-test full-suite run below; direct field inspection confirms `repository.commit_sha` pinned to exact 40-hex, `profile_id`/`repository_name`/`evidence_record.source` all carry the `no_control_characters` allOf guard |
| 2 | The four hard result rules (closed outcome enum, no PASS/FAIL without evidence, no-resolution terminal status, authority-gap outcome, no aggregate score — RESULT-01..05) are schema-enforced with named negative controls | ✓ VERIFIED | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo1a_result_rules.py` → **50 passed** (run directly, not from SUMMARY). Direct inspection: `$defs.control_outcome` is the closed 6-token enum with no default; `$defs.per_state_counts` has `additionalProperties: false` over exactly the 6 outcome keys, admitting no score/grade/percentage field |
| 3 | Every open contract decision (CONTRACT-04's seven items) is resolved by an explicit developer ruling, not silently defaulted | ✓ VERIFIED | `21-DECISION-RECORD.md` D1-D7 each carry alternatives, measured facts and an agent recommendation but explicitly no ruling of their own ("Recorded only in 21-CHECKPOINT-CONTRACTS-REVIEW.md § Dn. Not recorded here."); `21-CHECKPOINT-CONTRACTS-REVIEW.md` §§ D1-D7 each carry `Option selected (verbatim)` and dated provenance. `ruling_record_problems()` run directly against the checkpoint file at HEAD returns `[]` |
| 4 | The whole set (three contracts, five result rules, seven decision items, and the 289 origin/main judgements) is put to the developer at a single blocking checkpoint, never auto-approved or satisfied by agent-authored text | ✓ VERIFIED | `21-CHECKPOINT-CONTRACTS-REVIEW.md` records 20 items (C1-C3, R1-R5, D1-D7, J1-J5), each with `Option selected (verbatim)` and a provenance line naming 2026-09-17, asked by the orchestrator's own `AskUserQuestion` calls, not relayed through any subagent. `21-08-SUMMARY.md` states plainly it was written by the orchestrator, not the executor, and that the executor halted at Task 3 without calling any question tool or writing any ruling (`git grep` for ruling text at the skeleton commits printed nothing). Disposition table: 20 of 20 APPROVING |
| 5 | No Phase 22-onward artifact predates the recorded checkpoint ruling | ✓ VERIFIED | Ran `tests/test_demo1a_checkpoint_ancestry.py::test_no_phase_22_to_27_artifact_predates_the_contracts_ruling` and `::test_the_pinned_ruling_commit_is_the_first_fully_ruled_version_of_the_record` directly against this repository's own real HEAD (not a throwaway fixture) — **both pass**. Independently confirmed no Phase 22+ directory exists in `.planning/phases/` and no non-`21-06`-throwaway commit in `git log --all` touches a `22-`..`27-` phase path. Confirmed the tracking commit `02ede9527856a830eaa660e54f7b25f2b0a776b7` (which wrote STATE/ROADMAP/REQUIREMENTS) is a *descendant* of the ruling commit `683372fbed4ded42150f82d294af25c9ad0c803a` via `git merge-base --is-ancestor` (exit 0), confirming correct ordering |

**Score:** 5/5 truths verified (0 present, behavior-unverified)

### Required Artifacts

| Artifact | Expected | Status | Details |
|----------|----------|--------|---------|
| `schemas/demo1a_target_contract.schema.json` | CONTRACT-01 schema | ✓ VERIFIED | Exists, valid JSON, `commit_sha` pinned exact-40-hex, `repository_name` carries `no_control_characters` guard |
| `schemas/demo1a_supported_control_profile.schema.json` | CONTRACT-02 schema | ✓ VERIFIED | Exists, `profile_id` carries the guard, wired to `demo1a_profile_consumption_gate.py`'s consumption refusal |
| `schemas/demo1a_assessment_package.schema.json` | CONTRACT-03 schema | ✓ VERIFIED | Exists, `control_outcome`/`per_state_counts`/`control_result.allOf` all present and enforced |
| `schemas/demo1a_contract_defs.schema.json` | Shared `$defs` (CONTRACT-01/02/03) | ✓ VERIFIED | `no_control_characters`, `control_outcome`, `authority_gap_reason` all present and referenced cross-schema |
| `src/hayes_verify/demo1a_checkpoint_ancestry.py` | D21-12 live ancestry check (CONTRACT-05, criterion 5) | ✓ VERIFIED | `pre_ruling_phase_artifact_commits`, `RULING_RECORD_COMMIT` pinned to `683372fbed...`, live tests pass against real repo history |
| `src/hayes_verify/demo1a_profile_consumption_gate.py` | Profile approval-record consumption gate (CONTRACT-02) | ✓ VERIFIED | `ruling_commit_is_recorded`, `reachable_from` required keyword-only param, `PROFILE_APPROVAL_RECORD_COMMIT_UNREACHABLE` refusal code present and wired (CR-02 closure) |
| `21-CHECKPOINT-CONTRACTS-REVIEW.md` | Ruling record (CONTRACT-05) | ✓ VERIFIED | 20/20 items ruled, `ruling_record_problems` returns `[]`, 0 CR bytes |
| `21-DECISION-RECORD.md` | Decision record (CONTRACT-04) | ✓ VERIFIED | D1-D7 present, each with alternatives/measured facts/recommendation, no self-ruling |

### Key Link Verification

| From | To | Via | Status | Details |
|------|-----|-----|--------|---------|
| `demo1a_profile_consumption_gate.profile_consumption_refusal` | `demo1a_git_reader.is_ancestor` | `ruling_commit_is_recorded` | ✓ WIRED | Directly inspected source: line 298 calls `is_ancestor(commit, reachable_from, ...)`; `test_the_gate_calls_an_ancestry_check` (ast-based) and its non-vacuity leg both pass |
| `demo1a_checkpoint_ancestry.pre_ruling_phase_artifact_commits` | this repository's real git history | `RULING_RECORD_COMMIT` pin | ✓ WIRED | Live test run directly against HEAD (not a fixture): `test_no_phase_22_to_27_artifact_predates_the_contracts_ruling` passes |
| `21-CHECKPOINT-CONTRACTS-REVIEW.md` disposition table | `21-08-PLAN.md`'s pinned approving options | mechanical string comparison | ✓ WIRED | 20/20 rows APPROVING, independently re-derived per 21-09-SUMMARY.md's key-decisions and spot-checked by direct reading above |
| `.planning/REQUIREMENTS.md` CONTRACT-01/02 derivations | 21-REVIEW.md's CR-01/CR-02 findings | narrative citation naming the closing plan and test | ✓ WIRED | Both derivations (lines 106-110, 119-125) name the Critical finding, the closing plan (21-10/21-11) and the named closing test, matching what was independently re-run below |

### Code Review Closure (21-REVIEW.md, commit 88c6bac8f8)

| Finding | Fix location | Independent verification | Status |
|---------|--------------|---------------------------|--------|
| CR-01: trailing-newline acceptance on 9 pattern-only string fields | `schemas/demo1a_contract_defs.schema.json#/$defs/no_control_characters` wired via `allOf` into all 9 fields (plan 21-10) | Ran `tests/test_demo1a_target_contract_schema.py::test_every_pattern_bearing_string_definition_is_protected`, `::test_every_pattern_bearing_string_definition_rejects_a_trailing_newline_value`, `::test_the_protection_sweep_fires_on_a_planted_unprotected_definition` directly — **all pass**. Directly inspected `profile_id`, `repository_name`, `evidence_record.source` JSON and confirmed each carries `allOf: [{"$ref": "...#/$defs/no_control_characters"}]` | ✓ CLOSED |
| CR-02: dangling (unreferenced) git commit accepted as "recorded" ruling | `demo1a_profile_consumption_gate.ruling_commit_is_recorded`, required keyword-only `reachable_from`, `PROFILE_APPROVAL_RECORD_COMMIT_UNREACHABLE` (plan 21-11) | Ran `tests/test_demo1a_profile_consumption_gate.py::test_a_dangling_committed_ruling_record_is_refused`, `::test_the_same_dangling_commit_is_consumable_once_it_is_reachable`, `::test_the_trusted_head_parameter_has_no_default`, `::test_the_gate_calls_an_ancestry_check`, `::test_the_ancestry_wiring_check_fires_on_a_module_without_it` directly — **all pass**. Directly inspected source: `reachable_from` is a required keyword-only parameter with no default on both `profile_consumption_refusal` and `require_consumable_profile` | ✓ CLOSED |

### Requirements Coverage

| Requirement | Source Plan(s) | Description | Status | Evidence |
|-------------|-----------------|-------------|--------|----------|
| CONTRACT-01 | 21-01, closed by 21-10 | Target-contract schema, exact commit SHA binding | ✓ SATISFIED | REQUIREMENTS.md derivation names both the base schema and CR-01's closure; independently re-run |
| CONTRACT-02 | 21-02, closed by 21-11 | Supported-control profile schema + consumption gate | ✓ SATISFIED | REQUIREMENTS.md derivation names both the base schema/gate and CR-02's closure; independently re-run |
| CONTRACT-03 | 21-03, reached by 21-10's guard | Assessment-package schema | ✓ SATISFIED | REQUIREMENTS.md derivation cites `test_a_package_whose_run_id_equals_its_target_id_is_rejected` and CR-01's guard reach; independently confirmed field-level |
| CONTRACT-04 | 21-05, 21-07 | Decision record, seven items, none defaulted | ✓ SATISFIED | `21-DECISION-RECORD.md` D1-D7 read in full; each item's own `### Ruling` section is a pointer, not a ruling |
| CONTRACT-05 | 21-06, 21-08, 21-09 | Blocking checkpoint, verbatim ruling, ancestry pin | ✓ SATISFIED | See Truth 4 and Truth 5 above |
| RESULT-01 | 21-03, 21-04 | Closed outcome enum | ✓ SATISFIED | `tests/test_demo1a_result_rules.py` run directly (50 passed) |
| RESULT-02 | 21-04 | No PASS/FAIL without evidence | ✓ SATISFIED | Same run |
| RESULT-03 | 21-04 | No-resolution terminal status, never success-shaped | ✓ SATISFIED | Same run |
| RESULT-04 | 21-04 | Authority-gap outcome, own reason vocabulary | ✓ SATISFIED | Same run |
| RESULT-05 | 21-03, 21-04 | No aggregate score, per-state counts only | ✓ SATISFIED | Same run; `per_state_counts.additionalProperties: false` directly inspected |

All ten requirement IDs are ticked in `.planning/REQUIREMENTS.md` (lines 99-181, 327-336) with
derivations naming concrete files and tests, not bare assertions. No orphaned requirement IDs
found mapped to Phase 21 beyond these ten.

### Anti-Patterns Found

Scanned the phase's key implementation files (`demo1a_contracts.py`,
`demo1a_profile_consumption_gate.py`, `demo1a_checkpoint_ancestry.py`, the four contract schemas,
and the eight result-rule/schema/checkpoint/decision-record test modules) for `TBD`/`FIXME`/`XXX`:
**zero matches.** No debt-marker gate violation.

Two intentionally-open items exist, both disclosed and outside this verification's scope per the
task brief's own "known open, all deliberate" list:
- `tests/test_lint_line_length_regression.py::test_no_tracked_python_file_carries_an_over_length_line`
  — re-run directly: `1 failed, 7 passed`, naming only `demo1a_reconciliation.py` (Phase 20 debt,
  developer-ruled "Carry as disclosed debt" 2026-09-17). Matches the disclosed baseline exactly.
- Review Warnings WR-01 (substring-match false-refusal risk in `ruling_record_problems`) and WR-02
  (`sorted()` without `key=repr`) remain open by design; both are documented in 21-10/21-11
  SUMMARYs as untouched and fail-closed/unreachable respectively. Neither is a Critical and neither
  blocks any of the five roadmap criteria.

### Behavioral Spot-Checks / Direct Test Execution

| Behavior | Command | Result | Status |
|----------|---------|--------|--------|
| All five result rules enforced | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo1a_result_rules.py` | 50 passed | ✓ PASS |
| CR-01 closure (trailing-newline guard) | 8 named tests (see table above) | all pass | ✓ PASS |
| CR-02 closure (dangling-commit refusal) | 5 named tests (see table above) | all pass | ✓ PASS |
| Live ancestry check (criterion 5) | `tests/test_demo1a_checkpoint_ancestry.py::test_no_phase_22_to_27_artifact_predates_the_contracts_ruling` + `::test_the_pinned_ruling_commit_is_the_first_fully_ruled_version_of_the_record` | both pass | ✓ PASS |
| Checkpoint quote binding | `tests/test_demo1a_checkpoint_record.py::test_phase_twenty_uat_item_one_quotes_the_committed_ruling_record` | pass | ✓ PASS |
| Ruling record shape | `ruling_record_problems()` run directly against `21-CHECKPOINT-CONTRACTS-REVIEW.md` at HEAD | `[]` | ✓ PASS |
| Full phase regression | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo1a_*.py` (one process, backgrounded) | **667 passed, 0 failed in 580.34s** | ✓ PASS — matches the pre-registered fact exactly |
| Disclosed lint debt unchanged | `./.venv/Scripts/python.exe -m pytest -q tests/test_lint_line_length_regression.py` | `1 failed, 7 passed`, naming only `demo1a_reconciliation.py` | ✓ PASS (matches disclosed baseline) |
| Working-tree baseline unchanged | `git status --porcelain \| wc -l` | `265` | ✓ PASS (matches dispatch-time baseline) |

### Probe Execution

Not applicable — this phase is a schema/governance phase with no `scripts/*/tests/probe-*.sh`
convention in play and none declared in any PLAN/SUMMARY.

### Human Verification Required

None. Every ROADMAP success criterion was independently checkable by direct test execution,
direct schema/source inspection, or direct git history inspection, and all were confirmed. The
one item requiring the most care — that the checkpoint ruling is genuine and not to be re-opened
— is addressed by CLAUDE.md's own binding instruction and the task brief's pre-established facts,
which this report treats as authoritative per that instruction; this verifier confirmed the
record's *shape and provenance* (20/20 ruled, `ruling_record_problems` empty, correct commit
ordering relative to STATE/ROADMAP/REQUIREMENTS) without re-opening or re-ruling it.

### Gaps Summary

None. All five ROADMAP success criteria are independently verified against the actual codebase,
not against SUMMARY narration: the three schemas exist and are structurally sound; the five
result-rule tests run and pass (50/50); the seven decision-record items are resolved by explicit
developer ruling recorded only in the checkpoint file; the twenty-item blocking checkpoint was
performed by the developer through the orchestrator's own `AskUserQuestion` calls with verbatim
provenance and is never auto-approved or agent-authored; and the live ancestry check — run
directly against this repository's real HEAD, not a throwaway fixture — proves no Phase 22-27
artifact predates the ruling commit, with correct commit ordering independently confirmed via
`git merge-base --is-ancestor`. Both Critical code-review findings (CR-01, CR-02) are closed with
independently-executed named tests, not merely cited. The full `tests/test_demo1a_*.py` sweep
(667 passed, 0 failed) and the disclosed pre-existing lint debt (`1 failed, 7 passed`, unchanged)
both reproduce exactly what the task brief pre-registered.

---

_Verified: 2026-09-17_
_Verifier: Claude (gsd-verifier)_
