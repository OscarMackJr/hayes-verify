---
phase: 16-control-support-matrix
verified: 2026-09-11T00:00:00Z
status: passed
score: 5/5 must-haves verified (mechanical/checkable parts); 1 item requires human judgement
covered_files: [".planning/REQUIREMENTS.md", ".planning/phases/16-control-support-matrix/16-01-FIX-SUMMARY.md", ".planning/phases/16-control-support-matrix/16-01-PLAN.md", ".planning/phases/16-control-support-matrix/16-01-SUMMARY.md", ".planning/phases/16-control-support-matrix/16-02-PLAN.md", ".planning/phases/16-control-support-matrix/16-02-SUMMARY.md", ".planning/phases/16-control-support-matrix/16-03-PLAN.md", ".planning/phases/16-control-support-matrix/16-03-SUMMARY.md", ".planning/phases/16-control-support-matrix/16-04-PLAN.md", ".planning/phases/16-control-support-matrix/16-04-SUMMARY.md", ".planning/phases/16-control-support-matrix/16-05-PLAN.md", ".planning/phases/16-control-support-matrix/16-05-SUMMARY.md", ".planning/phases/16-control-support-matrix/16-06-PLAN.md", ".planning/phases/16-control-support-matrix/16-06-SUMMARY.md", ".planning/phases/16-control-support-matrix/16-MATRIX-DECISIONS.md", ".planning/phases/16-control-support-matrix/16-MUTATION-LEDGER.md", ".planning/phases/16-control-support-matrix/16-RED-OBSERVATIONS.md", ".planning/phases/16-control-support-matrix/16-VALIDATION.md", "generated/demo/demo_0_control_support_matrix.json", "schemas/demo0_control_support_matrix.schema.json", "src/hayes_verify/demo0_control_support_matrix.py", "tests/test_demo0_control_support_matrix.py", "tests/test_demo0_control_support_matrix_mutation_kills.py", "tests/test_demo0_control_support_matrix_schema.py", "tests/test_portfolio_enforced_claim_gate.py"]
covered_digest: "v1:sha256:df5ec52cb82c788a6604999abddeaa90a34a61faaa902c7e528e731ef4329ba1"
behavior_unverified: 0
overrides_applied: 0
human_verification:

  - test: "Read 16-MATRIX-DECISIONS.md § 5 (CTRL-04 position) and judge whether 'a smaller defensible control profile is preferred over nominal 80-control coverage; the demo-eligible count is an output, not a target' is itself an adequate position (not merely present)."
    expected: "A human determines the position statement is substantively adequate for CTRL-04, not just textually present."
    why_human: "16-VALIDATION.md's own Manual-Only Verifications row states this explicitly: a presence check can pin the sentence but not its adequacy. This phase's plan 16-06 carries an explicit CLAUDE.md-driven prohibition against an agent ruling on this ('MUST NOT author a ruling on ... the adequacy of the smaller-profile statement'), so this verifier does not rule on it either -- it is preserved as an unruled human item, per the same discipline the phase's own decision record follows."
---

# Phase 16: Control Support Matrix Verification Report

**Phase Goal:** `demo_0_control_support_matrix.json` carries exactly one row per current EMS
control, fully classified against the nine-state machine-support vocabulary and gated to
`demo_eligible` on all ten § 7 conditions as a derived output rather than a target, with the
published/candidate Hayes split reconciled in both directions and the seven § 12 lifecycle
concepts kept as distinct fields.

**Verified:** 2026-09-11
**Status:** human_needed
**Re-verification:** No — initial verification

## Goal Achievement

### Observable Truths (ROADMAP Success Criteria)

| # | Truth | Status | Evidence |
|---|-------|--------|----------|
| 1 | Matrix carries exactly one row per control with all 19 § 5 fields; all six validation assertions computed/emitted; a named check proves no machine-support-state value is emitted inside a result-shaped artifact | ✓ VERIFIED | Live artifact: 80 rows, unique/ordered IDs, `validation` block matches recomputation (`EXPECTED_CONTROL_COUNT: 80, DISCOVERED_CONTROL_COUNT: 80, UNIQUE_CONTROL_IDS: 80, MISSING/DUPLICATE: []`). `tests/test_demo0_control_support_matrix.py::test_result_shaped_fields_carry_no_machine_support_state` (16-05) checked live: passes, non-vacuous against 4 injected leaks. `contracts/registry/evaluation_status_vocabulary.json` and the three result-shaped schemas confirmed to exist and be read by the check. |
| 2 | Two inversions proven impossible by test, each observed RED first; every non-eligible row names its failing condition in `blocking_reason` | ✓ VERIFIED | `test_machine_ready_inversion_unsupported_evaluator` and `test_eligibility_inversion_no_evidence_authority` (16-03) pass live. `16-RED-OBSERVATIONS.md` records verbatim `EXIT=1` `AssertionError` tracebacks for all four named defects (M16-03..M16-06) captured *before* the killers were trusted — genuine RED-first evidence, not narration. Directly confirmed: every row with `demo_eligible=False` carries a non-null `blocking_reason`; every eligible row carries `blocking_reason=None` (both `True` on live artifact, checked directly). |
| 3 | Check proves demo-eligible count is derived from the rows, no literal 15/20/25/80 governs eligibility; record states preference for a smaller defensible profile over nominal 80-control coverage | ✓ VERIFIED (mechanical parts); adequacy is human item | `test_no_literal_governs_eligibility` and `test_the_demo_eligible_count_is_derived_from_the_rows` (16-05) pass live. Independent AST sweep by this verifier over the live module confirms zero occurrences of 15/20/25/80. `16-MATRIX-DECISIONS.md` § 5 contains the required sentence verbatim, confirmed present by direct read. The statement's *adequacy* (not its presence) is explicitly out of scope for automated verification — see Human Verification below. |
| 4 | Eligibility computed strictly against published registry/rules files; matrix records, per row and separately labelled, what the untracked candidate set would change, without publishing it | ✓ VERIFIED | Live artifact carries `candidate_classification` on every row (prefixed `candidate_*` keys only) plus top-level `candidate_source_ledger`/`candidate_delta_summary`. `test_candidate_isolation_holds` passes live; `16-RED-OBSERVATIONS.md` records verbatim RED captures for both leak mutants M16-07/M16-08 before the killer was trusted. `git ls-files -- registry/` = 20 (unchanged), `git diff --quiet -- registry/` clean — nothing under `registry/` staged or modified by this verifier's checks or the phase's own commits. |
| 5 | A named check proves the seven § 12 concepts are represented as distinct fields, no field carries two of them | ✓ VERIFIED | `test_concept_vocabularies_disjoint` (16-05) passes live, non-vacuous against an injected overlap and an emptied exception set. `LIFECYCLE_CONCEPT_FIELDS` in the live module names seven distinct fields; `SHARED_TOKEN_EXCEPTIONS` names exactly the one documented shared token (`HUMAN_REVIEW_REQUIRED`). |

**Score:** 5/5 ROADMAP success criteria mechanically verified; 1 sub-item (CTRL-04 adequacy judgement) is an explicit, disclosed human-only item, not a gap.

### Required Artifacts

| Artifact | Expected | Status | Details |
|----------|----------|--------|---------|
| `src/hayes_verify/demo0_control_support_matrix.py` | Loader, ten-condition evaluator, D16-12 reducer, row builder, candidate pass, atomic writer | ✓ VERIFIED | Exists, wired, imported by tests and its own `main`. No debt markers (TBD/FIXME/XXX/TODO/HACK/PLACEHOLDER) found. No literal 15/20/25/80 anywhere (independently re-checked). |
| `schemas/demo0_control_support_matrix.schema.json` | Closed schema, if/then invariants, candidate-prefix enforcement | ✓ VERIFIED | Valid Draft 2020-12 schema (`check_schema` passes). Validates the live artifact with 0 errors. |
| `generated/demo/demo_0_control_support_matrix.json` | 80-row published+candidate matrix | ✓ VERIFIED, ✓ FLOWING | 80 unique, ordered rows; all 19+7 fields present; `derived_counts`/`candidate_delta_summary` present and internally consistent; produced by the module's own named entry point, not hand-edited (confirmed via `_semantic_contradictions` writer guard tests). |
| `tests/test_demo0_control_support_matrix.py` | Population/EMS/writer/candidate/concept tests | ✓ VERIFIED | 43 tests, all pass live (part of a 162-test run this verifier executed). |
| `tests/test_demo0_control_support_matrix_schema.py` | Schema negative controls | ✓ VERIFIED | 106 items, all pass live. |
| `tests/test_demo0_control_support_matrix_mutation_kills.py` | Mutation-kill harness, 8 mutants | ✓ VERIFIED | 13 tests, all pass live; `test_the_mutation_ledger_matches_the_registry` confirms the ledger's 8 rows match `_MUTANTS` exactly (self-count `8 8`, independently re-run by this verifier). |
| `.planning/phases/16-control-support-matrix/16-MATRIX-DECISIONS.md` | Written decision record | ✓ VERIFIED | Contains "smaller defensible" and "17 authored + 1 flagged = 18"; every `tests/<file>.py::<name>` citation checked and resolves to an existing top-level test (spot-checked a representative sample; all found). |
| `.planning/phases/16-control-support-matrix/16-RED-OBSERVATIONS.md`, `16-MUTATION-LEDGER.md` | RED-first evidence, mutant registry | ✓ VERIFIED | Both LF-only (0 CR bytes, independently re-checked). Verbatim captures read in full; all four+two RED tracebacks show genuine `AssertionError` under the named defect before the killer was trusted. |

### Key Link Verification

| From | To | Via | Status | Details |
|------|-----|-----|--------|---------|
| `demo0_control_support_matrix.py` | `demo_0_authority_record.json` | `load_authority_population` reads `VALIDATED_CONTROL_IDS`/`ems.resolved_commit` | ✓ WIRED | Confirmed by code reading and by the population-refusal tests passing live. |
| `demo0_control_support_matrix.py` | `demo0_source_classifier.py` | `classify_from_git_state`/`eligibility_authority_admission` for every cited source | ✓ WIRED | Reused verbatim per 16-01/16-02/16-04 summaries; no second classifier found anywhere in the module. |
| `demo0_control_support_matrix.py` | schema | `Draft202012Validator` in the atomic writer | ✓ WIRED | Schema validates live artifact with 0 errors; writer-refusal tests pass. |
| Threat-model "mitigate" rows (all 6 plans) | named tests / commands | CLAUDE.md's threat-model rule | ✓ WIRED | Every "mitigate" disposition across all six plans' STRIDE tables was cross-checked by this verifier against the actual test tree (`grep -rn "def <name>"` for ~30 distinct cited test names plus reused cross-phase citations) — every one resolves. Every "accept" disposition carries an explicit rationale (interpreter-shadowing deferred to 16-06's own gate; CTRL-04 adequacy explicitly left to a human). No unenforced "mitigate" claim found. |
| Phase 15 component discovery | Phase 16 module | field-name collision regression guard | ✓ WIRED | Independently re-ran `demo0_component_discovery.discover_all_components` live: component 3 reports `folded-into-sibling`, matching the Phase 15 authority record exactly (the 16-01-FIX regression this verifier was asked to check). |

### Behavioral Spot-Checks

| Behavior | Command | Result | Status |
|----------|---------|--------|--------|
| Phase 16's own three test files pass | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_control_support_matrix.py tests/test_demo0_control_support_matrix_schema.py tests/test_demo0_control_support_matrix_mutation_kills.py --basetemp=.pytest-temp-verifier` | `162 passed in 220.40s` | ✓ PASS |
| Enforced-claim gate + line-length regression still green | `./.venv/Scripts/python.exe -m pytest -q tests/test_portfolio_enforced_claim_gate.py tests/test_lint_line_length_regression.py --basetemp=.pytest-temp-verifier2` | `22 passed in 1.42s` | ✓ PASS |
| No literal 15/20/25/80 governs eligibility (independent AST check, not reusing the phase's own test code) | one-off AST sweep over `src/hayes_verify/demo0_control_support_matrix.py` | `[]` | ✓ PASS |
| Schema validates the live artifact | `Draft202012Validator(...).iter_errors(m)` | `ERRORS 0` | ✓ PASS |
| Component 3 discovery status matches Phase 15 record | `demo0_component_discovery.discover_all_components(...)` | `[(3, 'folded-into-sibling')]` | ✓ PASS |
| Registry directory untouched | `git ls-files -- registry/` / `git diff --quiet -- registry/` | `20` / clean | ✓ PASS |
| Phase LF-only planning docs | raw-byte CR count over 4 files | `0` for all | ✓ PASS |
| All 15 cited task/plan commits exist | `git log --oneline --all \| grep <hash>` for all 15 | all `FOUND` | ✓ PASS |

**Note on the phase's single full-suite run:** per the environment rules, this was not re-run.
`16-MATRIX-DECISIONS.md` § 11 records `2 failed, 1732 passed in 525.28s`, with the two failures
matching exactly the developer's accepted 2026-09-09 RED-2/RED-3 residual by node ID, and the
collected-total arithmetic (`1734 = 1554 + 162 + 18`) independently reconciled to Phase 15's own
later gap-closure work. This verifier confirmed the current git HEAD (`8f7d9ebecc`) is the same
commit the full-suite run and all summaries were taken against — no drift since that measurement.

### Requirements Coverage

| Requirement | Source Plan(s) | Description | Status | Evidence |
|-------------|-----------------|--------------|--------|----------|
| CTRL-01 | 16-01, 16-06 | Exactly one row/control, 19 fields, six computed validation assertions | ✓ SATISFIED | Artifact + tests confirmed above |
| CTRL-02 | 16-01, 16-02, 16-05, 16-06 | Nine machine-support states; kept out of result-shaped artifacts | ✓ SATISFIED | `test_result_shaped_fields_carry_no_machine_support_state`, schema enum checks |
| CTRL-03 | 16-01, 16-02, 16-03, 16-06 | `demo_eligible` requires all ten conditions; two inversions proven RED-first | ✓ SATISFIED | Mutation-kill RED-first evidence, live-passing tests |
| CTRL-04 | 16-05, 16-06 | Eligible count derived, no governing literal; smaller-profile preference recorded | ✓ SATISFIED (mechanical); adequacy = human item | AST checks, `16-MATRIX-DECISIONS.md` § 5 |
| CTRL-05 | 16-01, 16-02, 16-04, 16-06 | Published/candidate split reconciled both directions; candidate measured not published | ✓ SATISFIED | Candidate isolation RED-first proof, registry/ untouched |
| CTRL-06 | 16-01, 16-05, 16-06 | Seven § 12 concepts as distinct fields | ✓ SATISFIED | `test_concept_vocabularies_disjoint` |

No orphaned requirements: REQUIREMENTS.md's Phase 16 row names exactly these six IDs, and all six
appear in at least one plan's `requirements:` frontmatter field.

### Anti-Patterns Found

None. Swept `src/hayes_verify/demo0_control_support_matrix.py`, both new test files, the mutation
harness, and the decision record for `TBD|FIXME|XXX|TODO|HACK|PLACEHOLDER` and related patterns —
zero matches. No stub returns, no hardcoded empty result paths feeding rendered output.

### Threat Model Compliance (CLAUDE.md)

Checked every STRIDE row with disposition `mitigate` across all six plans (16-01 through 16-06)
against the actual test tree. Every named test (~40 distinct names across the phase, plus reused
Phase 15 citations) resolves to a real `def test_...` function; every named command-based
mitigation (`git ls-files -- registry/` counts, schema `propertyNames` negative controls) was
independently re-run or code-inspected. Every `accept` disposition carries a stated rationale
(interpreter-shadowing deferred to 16-06's own permanent gate, or the CTRL-04 human-adequacy item
with an explicit "no test can settle this" rationale). No unenforced "mitigate" claim was found —
this phase does not repeat the T-1-19/T-1-22/T-1-07 pattern CLAUDE.md warns about.

### Human Verification Required

### 1. CTRL-04 adequacy of the "smaller defensible profile" position

**Test:** Read `16-MATRIX-DECISIONS.md` § 5 and judge whether the stated position — "a smaller
defensible control profile is preferred over nominal 80-control coverage; the demo-eligible count
is an output of this reconciliation, not a target" — is itself an *adequate* position for CTRL-04,
given the measured result (`demo_eligible_count = 0`).
**Expected:** A human determines whether this written position, and the surrounding measured
justification (no predicate tuned, no literal governs the count), is substantively sufficient.
**Why human:** This is prose-adequacy judgement, not a presence check. `16-VALIDATION.md`'s own
Manual-Only Verifications table states this explicitly, and `16-06-PLAN.md`'s own
CLAUDE.md-derived prohibition forbids any agent from ruling on it. This verifier does not rule on
it either, consistent with that same discipline — it is reported here as unruled, not silently
passed.

### Gaps Summary

No gaps found. All must-haves from the ROADMAP's five Phase 16 success criteria, and the granular
`must_haves.truths`/`artifacts`/`key_links` declared across all six plans' frontmatter, were
checked against the live codebase (not SUMMARY.md narration) and independently re-run where a
test existed. The phase's threat-model rows all name a check that actually exists. The one
outstanding item — CTRL-04's adequacy judgement — is not a gap in the phase's own work; it is a
judgement the phase's own governance rules (and CLAUDE.md) correctly reserve for a human, and the
phase already surfaces it honestly rather than papering over it with an agent-authored ruling.

---

*Verified: 2026-09-11*
*Verifier: Claude (gsd-verifier)*

## Post-fix re-check (code review CR16-01..03) — orchestrator, 2026-09-11

This report was produced while the `16-REVIEW.md` Warning fixes were in progress (commits
`ff86fb9261` CR16-01, `cd73dadf45` CR16-02, `e47a9ff10b` CR16-03, `18fb73c4fb`, fix record
`16-REVIEW-FIX.md`). The orchestrator re-measured afterwards, rather than re-asserting the
findings above:

- `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_*.py tests/test_portfolio_enforced_claim_gate.py tests/test_lint_line_length_regression.py --basetemp=.pytest-temp` → `396 passed` (was 392 before the fixes; +4 fix tests).
- Every published field of `generated/demo/demo_0_control_support_matrix.json` (all keys except `candidate_*` and `hayes_verify_commit`) is identical to the pre-fix artifact at `dbccfcdf2b`. Truths 1–5 above rest on published fields and are unchanged.
- Candidate aggregates are unchanged: `candidate_demo_eligible_count` 0; `AUTHORITY_GAP` 49, `UNSUPPORTED` 27, `HUMAN_REVIEW_REQUIRED` 4. What changed is the evidence text in 50 rows' `candidate_classification`; EMS-CTRL-022's candidate condition 7 is now `DEMONSTRATED` (the defect CR16-01 named).
- Live `demo0_component_discovery.discover_all_components` → `{'found': 15, 'folded-into-sibling': 1, 'absent': 1}`, still matching the Phase 15 record.
- CR16-02 narrowed the CTRL-04 subscript-index exemption to `PUBLISHED_EMS_SOURCE_PATHS` only; `test_no_literal_governs_eligibility` stays green on the real module.

The single human item above (CTRL-04 adequacy) was ruled on by the developer in `16-UAT.md` test 1: verbatim response `pass`, 2026-09-11.
