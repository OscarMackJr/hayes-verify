---
phase: 18-aa4-reuse-runtime-gap-classification
verified: 2026-09-13T00:00:00Z
status: passed
score: 3/3 must-haves verified
covered_files:
  - ".planning/REQUIREMENTS.md"
  - ".planning/phases/18-aa4-reuse-runtime-gap-classification/18-01-PLAN.md"
  - ".planning/phases/18-aa4-reuse-runtime-gap-classification/18-01-SUMMARY.md"
  - ".planning/phases/18-aa4-reuse-runtime-gap-classification/18-02-PLAN.md"
  - ".planning/phases/18-aa4-reuse-runtime-gap-classification/18-02-SUMMARY.md"
  - ".planning/phases/18-aa4-reuse-runtime-gap-classification/18-03-PLAN.md"
  - ".planning/phases/18-aa4-reuse-runtime-gap-classification/18-03-SUMMARY.md"
  - ".planning/phases/18-aa4-reuse-runtime-gap-classification/18-04-PLAN.md"
  - ".planning/phases/18-aa4-reuse-runtime-gap-classification/18-04-SUMMARY.md"
  - ".planning/phases/18-aa4-reuse-runtime-gap-classification/18-05-PLAN.md"
  - ".planning/phases/18-aa4-reuse-runtime-gap-classification/18-05-SUMMARY.md"
  - ".planning/phases/18-aa4-reuse-runtime-gap-classification/18-06-PLAN.md"
  - ".planning/phases/18-aa4-reuse-runtime-gap-classification/18-06-SUMMARY.md"
  - ".planning/phases/18-aa4-reuse-runtime-gap-classification/18-07-PLAN.md"
  - ".planning/phases/18-aa4-reuse-runtime-gap-classification/18-07-SUMMARY.md"
  - ".planning/phases/18-aa4-reuse-runtime-gap-classification/18-CHECKPOINT-D18-15.md"
  - ".planning/phases/18-aa4-reuse-runtime-gap-classification/18-CLOSE-MEASUREMENTS.md"
  - ".planning/phases/18-aa4-reuse-runtime-gap-classification/18-CONTEXT.md"
  - ".planning/phases/18-aa4-reuse-runtime-gap-classification/18-DISCUSSION-LOG.md"
  - ".planning/phases/18-aa4-reuse-runtime-gap-classification/18-MUTATION-LEDGER.md"
  - ".planning/phases/18-aa4-reuse-runtime-gap-classification/18-PATTERNS.md"
  - ".planning/phases/18-aa4-reuse-runtime-gap-classification/18-RECONCILIATION-DECISIONS.md"
  - ".planning/phases/18-aa4-reuse-runtime-gap-classification/18-RED-OBSERVATIONS.md"
  - ".planning/phases/18-aa4-reuse-runtime-gap-classification/18-RESEARCH.md"
  - ".planning/phases/18-aa4-reuse-runtime-gap-classification/18-REVIEW.md"
  - ".planning/phases/18-aa4-reuse-runtime-gap-classification/18-VALIDATION.md"
  - "generated/demo/demo_0_component_reuse_matrix.json"
  - "generated/demo/demo_0_runtime_gap_matrix.json"
  - "schemas/demo0_component_reuse_matrix.schema.json"
  - "schemas/demo0_runtime_gap_matrix.schema.json"
  - "src/hayes_verify/demo0_component_reuse_matrix.py"
  - "src/hayes_verify/demo0_runtime_gap_matrix.py"
  - "tests/test_demo0_component_reuse_matrix.py"
  - "tests/test_demo0_component_reuse_matrix_mutation_kills.py"
  - "tests/test_demo0_component_reuse_matrix_schema.py"
  - "tests/test_demo0_runtime_gap_matrix.py"
  - "tests/test_demo0_runtime_gap_matrix_mutation_kills.py"
  - "tests/test_demo0_runtime_gap_matrix_schema.py"
  - "tests/test_portfolio_enforced_claim_gate.py"
covered_digest: "v1:sha256:b4632f0a51db6f455236b33fb42b2b19fb73cc13cbd67213604f9ed18e6c9f92"
behavior_unverified: 0
overrides_applied: 0
---

# Phase 18: AA4 Reuse and Runtime-Gap Classification Verification Report

**Phase Goal:** All fourteen § 9 AA4 components are classified against the six-state reuse
vocabulary and the three named runtime gaps are statused from current repository evidence, with no
correction implemented and no AA4 candidate treated as published authority.

**Verified:** 2026-09-13
**Status:** passed
**Re-verification:** No — initial verification

## Goal Achievement

### Observable Truths

| # | Truth | Status | Evidence |
|---|-------|--------|----------|
| 1 | All fourteen § 9 AA4 components classified across the six reuse states, each with a cited source path and evidence; a check enforces that no classification lacks cited evidence | ✓ VERIFIED | `generated/demo/demo_0_component_reuse_matrix.json` carries exactly 14 rows (`spec_item` 1..14, verified independently by re-parsing the committed JSON), 0 uncited rows (`UNCITED []`, re-measured), schema validates with 0 errors against `schemas/demo0_component_reuse_matrix.schema.json` (`additionalProperties: false` root-confirmed, `components` pinned `minItems`/`maxItems: 14`). The enforcing check is `demo0_component_reuse_matrix.py:941` (`if not citations: raise ComponentReuseMatrixRefusedError(...)`), independently located and read; `tests/test_demo0_component_reuse_matrix.py::test_a_row_with_no_citation_is_refused` and `::test_a_candidate_can_never_supersede` re-run green this session (12 tests in that file, all pass; 217 tests across the full Phase 18 target set pass, exit 0). |
| 2 | Each of the three named runtime gaps statused RESOLVED/PARTIALLY_RESOLVED/UNRESOLVED/SUPERSEDED from current repository evidence; a check proves no status cites the September roadmap document as its source; no correction implemented | ✓ VERIFIED | `generated/demo/demo_0_runtime_gap_matrix.json` carries 3 gaps (re-parsed independently): gap 1 `PARTIALLY_RESOLVED`/`SOME_SATISFIED`, gap 2 `RESOLVED`/`ALL_SATISFIED`, gap 3 `PARTIALLY_RESOLVED`/`RULING_OPEN_CAPS_AT_PARTIAL` — schema-valid, 0 errors. The roadmap-refusal enforcement is `evidence_citation`'s classification gate plus the read-side check `tests/test_demo0_runtime_gap_matrix.py::test_no_status_cites_the_roadmap_as_its_source` (asserts every `evidence`-role citation is `authority_admitted: True` and never names the roadmap or `handoff.md`) — re-run green. **No correction implemented:** `git diff --stat` from the phase's pre-start commit (`bf4217d48b`) to `HEAD` touches zero AA4-governed-surface files (`src/hayes_verify/aa4_github_app_launcher.py`, `aa4_live_runtime.py`, `aa4_run_record_sink.py` all byte-unchanged — confirmed directly, not merely asserted), and the phase-close `FORBIDDEN_TOUCHED []` diff (`18-CLOSE-MEASUREMENTS.md` § D, independently re-verified: `git diff --name-only bf4217d48b..HEAD` filtered against the four AA4 prefixes is empty even after the post-close CR-1 correction commits, which touched only `demo0_runtime_gap_matrix.py`'s own criterion-derivation code, not any AA4 module). |
| 3 | A named test applies AUTH-02's published/candidate distinction to the AA4 surface specifically, proving no AA4 candidate or proposed artifact is classified as published authority | ✓ VERIFIED | `tests/test_demo0_runtime_gap_matrix.py::test_published_candidate_separation_holds_across_the_derived_aa4_surface` (read in full) derives the AA4 candidate surface via `derive_aa4_candidate_surface`, routes every member through `hayes_verify.demo0_source_classifier`'s actual `classify_from_git_state`/`eligibility_authority_admission` (imported directly — confirmed at `demo0_runtime_gap_matrix.py:46-47` — not reimplemented), asserts `authority_admitted is False` for all 5 derived members, and cross-checks that no member path is ever cited with `authority_admitted: True` in either committed matrix. Re-run green this session (3 `published_candidate` tests pass). The D18-15 checkpoint this test's docstring cites is a genuine, developer-ruled, byte-unchanged record (`git diff --quiet` over `18-CHECKPOINT-D18-15.md` exits 0, independently confirmed) — not an agent-authored ruling. |

**Score:** 3/3 truths verified (0 present, behavior-unverified)

### Required Artifacts

| Artifact | Expected | Status | Details |
|----------|----------|--------|---------|
| `src/hayes_verify/demo0_component_reuse_matrix.py` | Fourteen declarations, discovery, classification, derived precedence, writer, CLI | ✓ VERIFIED | Present, 50,673 bytes; imports confirmed; the D18-07 precedence predicate and the empty-citation refusal read directly from source. `row_inputs` confirmed to use `discovered_paths[0]` only (CR-02, see Anti-Patterns below — disclosed, not hidden). |
| `schemas/demo0_component_reuse_matrix.schema.json` | Draft 2020-12, `additionalProperties: false`, closed enums, 14-row cardinality | ✓ VERIFIED | Root `additionalProperties: False` confirmed; `components.minItems`/`maxItems` both 14, confirmed. |
| `generated/demo/demo_0_component_reuse_matrix.json` | 14-row, schema-valid, byte-stable | ✓ VERIFIED | 14 rows, `spec_item` 1..14, 0 uncited, 0 schema errors — all re-measured directly, not read from SUMMARY claims. |
| `src/hayes_verify/demo0_runtime_gap_matrix.py` | Pre-registered criteria, fact extractors, derivation, writer, CLI, AA4 candidate surface | ✓ VERIFIED | Present, 87,705 bytes. `_discover_representation_combiner_path` (the CR-1 fix) confirmed present in the committed source, replacing the pre-review hand-typed literal. |
| `schemas/demo0_runtime_gap_matrix.schema.json` | Draft 2020-12, additionalProperties false, 3-gap cardinality, candidate-surface `$defs` | ✓ VERIFIED | Present; validated the committed artifact against it directly (0 errors). |
| `generated/demo/demo_0_runtime_gap_matrix.json` | 3-row gap ledger + 5-member candidate-surface block | ✓ VERIFIED | 3 gaps, statuses as reported; re-derivable and schema-valid, 0 errors. |
| `tests/test_demo0_component_reuse_matrix*.py` (3 files) | Declaration pin, refusals, mutation kills, schema negative controls | ✓ VERIFIED | Re-ran this session: all pass. |
| `tests/test_demo0_runtime_gap_matrix*.py` (3 files) | Criteria pin, derivation, roadmap refusal, mutation kills, schema negative controls, published/candidate separation | ✓ VERIFIED | Re-ran this session: all pass, including the M18-28 CR-1 mutation-kill test and the ledger union-pin test. |
| `.planning/phases/18-aa4-reuse-runtime-gap-classification/18-CHECKPOINT-D18-15.md` | Measured contradiction, both classifications, neutral options, labelled agent recommendation, verbatim developer ruling | ✓ VERIFIED | Present; ruling section is non-empty and reads as a labelled selection, not free-authored prose; byte-unchanged since plan 18-05's commit (confirmed via `git diff --quiet`). Per binding orchestrator instruction and CLAUDE.md, this record was read but not re-ruled or re-opened. |

### Key Link Verification

| From | To | Via | Status | Details |
|------|----|----|--------|---------|
| `demo0_component_reuse_matrix.py` | `demo0_component_discovery.py` (Phase 15) | `discover_component` reused, not reimplemented | ✓ WIRED | Confirmed by import and by the non-perturbation test (`test_the_reuse_matrix_module_does_not_perturb_phase_fifteen_component_discovery`, re-run green). |
| `demo0_component_reuse_matrix.py` / `demo0_runtime_gap_matrix.py` | `demo0_source_classifier.py` (Phase 15, AUTH-02) | `classify_from_git_state`, `eligibility_authority_admission` | ✓ WIRED | Both modules import these symbols directly (grep-confirmed); REUSE-03's own test routes through them rather than a parallel classifier. |
| `tests/test_portfolio_enforced_claim_gate.py` | both new modules | `_SWEPT_MODULE_STEMS` widened 16→17→18 across plans 18-01/18-03 | ✓ WIRED | Re-ran; gate passes with both stems included. |

### Behavioral Spot-Checks

| Behavior | Command | Result | Status |
|----------|---------|--------|--------|
| Reuse-matrix schema validates the committed artifact | `Draft202012Validator` over both files, re-run this session | `REUSE ERRORS 0` | ✓ PASS |
| Runtime-gap schema validates the committed artifact | same | `GAP ERRORS 0` | ✓ PASS |
| Uncited-row refusal exists and is exercised | direct JSON re-parse + source read of the raise site | `UNCITED []`; raise site confirmed at line 941 | ✓ PASS |
| Roadmap-as-evidence refusal is tested | targeted pytest run | `test_an_evidence_citation_pointing_at_the_roadmap_is_refused` passes | ✓ PASS |
| AA4 candidate surface / published-authority separation | targeted pytest run | 3 `published_candidate` tests pass | ✓ PASS |
| No AA4-governed-surface file was touched by the phase (including the post-close CR-1 fix) | `git diff --name-only bf4217d48b..HEAD` filtered against 4 AA4 prefixes | empty | ✓ PASS |
| Both governance rulings (Phase 2 checkpoint, D4-15, D18-15) byte-unchanged | `git diff --quiet` over all three files | exit 0 | ✓ PASS |
| Full Phase 18 targeted test set | `./.venv/Scripts/python.exe -m pytest tests/test_demo0_component_reuse_matrix*.py tests/test_demo0_runtime_gap_matrix*.py tests/test_portfolio_enforced_claim_gate.py tests/test_lint_line_length_regression.py` | `217 passed, exit 0` | ✓ PASS |

### Requirements Coverage

| Requirement | Source Plan(s) | Description | Status | Evidence |
|-------------|-----------------|--------------|--------|----------|
| REUSE-01 | 18-01, 18-02, 18-07 | 14 components classified, cited evidence, enforced | ✓ SATISFIED | Truth #1 above; artifact + schema + tests re-verified directly. |
| REUSE-02 | 18-03, 18-04, 18-06, 18-07 | 3 gaps statused from repo evidence, roadmap refused as source, no correction | ✓ SATISFIED | Truth #2 above; forbidden-surface diff empty even across the post-close CR-1 commits. |
| REUSE-03 | 18-05, 18-06 | AA4 candidate/proposed artifacts never classified as published authority | ✓ SATISFIED | Truth #3 above; genuine D18-15 checkpoint, AUTH-02 machinery reused. |

**Note:** `.planning/REQUIREMENTS.md` still shows `[ ]` (unchecked) for all three REUSE requirements and `Planned` in its traceability table. This is a documentation-sync item, not a functional gap — per this repository's own logged pattern (`requirements.mark-complete checks the box too early`), the checkbox update is a separate, deliberate step and its absence here does not indicate missing implementation; the evidence above was independently gathered from the artifacts and tests, not from that table.

### Anti-Patterns Found

| File | Line | Pattern | Severity | Impact |
|------|------|---------|----------|--------|
| `src/hayes_verify/demo0_component_reuse_matrix.py` | 788-792 | CR-02 (open, disclosed): `row_inputs` derives `carrier_classification`/`aa4_governed_surface`/`hard_bound_to_frozen_target` from `discovered_paths[0]` only, even for the one `cardinality="set"` declaration (component 4, GitHub read-only client, 3 real carrier files). Confirmed present in the committed source this session. | Warning | Does not currently misclassify (verified: none of the 3 files hits `FROZEN_TARGET_TOKENS`), but is structurally capable of silently basing a row's classification on only one of several carriers if the other two ever diverged. Explicitly disclosed by the developer-authorized code review and left as debt for a future gap-closure plan — not hidden, and not in violation of any of the phase's 3 stated success criteria. |
| `src/hayes_verify/demo0_runtime_gap_matrix.py` | various (WR-01, WR-02, WR-04, WR-05 in `18-REVIEW.md`) | Several fact-extractor heuristics (docstring-inclusion in G1-C1's comment-exclusion, `Name`-return blindness in G1-C2, `ast.walk` over-reach in `_test_is_collectable`, substring-based G2/G3 checks) are sound against the *current* tree but not structurally tamper-proof. | Warning | Disclosed in `18-REVIEW.md`, none currently mis-fires (independently spot-checked for G2-C3, corrected as CR-1). Not blocking; recorded as open debt. |
| Four "decorative" mutation-kill criteria (G1-C1, G1-C2, G3-C1, G3-C2) | `18-MUTATION-LEDGER.md` § Decorative criteria | Honestly declared UNKILLED given today's measured vectors (each criterion is genuinely consulted, but flipping it alone does not move its gap's arm today) | Info | Explicitly disclosed, not dropped from the registry; a defensible, transparent choice consistent with this project's honesty rules. |
| Full test suite | (repo-wide) | The phase's own single full-suite run at close is red: 3 failed, 2129 passed. All three are pre-existing, non-Phase-18 findings (the 2026-09-09 developer-accepted D2 residual and Phase 17's already-disclosed `.pytest-temp-verifier/` credential-sweep finding), confirmed via the phase-surface diff that neither failing test's dependency file was touched by Phase 18. | Info | Not a Phase 18 regression; disclosed and disposed in `18-CLOSE-MEASUREMENTS.md` § F with a full investigation. Not re-verified by re-running the full suite here (per this project's own single-full-suite-run discipline and the instruction not to run the full suite during verification). |

No `TBD`/`FIXME`/`XXX` unreferenced debt markers found in the covered files during this review.

### Gaps Summary

No gaps block the phase goal. All three ROADMAP success criteria are met with directly re-verified,
independent evidence (not SUMMARY claims): the fourteen-row reuse ledger and its uncited-row refusal;
the three-gap runtime status ledger, its roadmap-refusal check, and the confirmed absence of any
correction to AA4-governed-surface files (including across the post-close CR-1 correction commits);
and the AUTH-02-derived published/candidate separation test applied specifically to the AA4 surface,
resting on a genuine, byte-unchanged developer checkpoint ruling.

Two categories of already-disclosed, open technical debt exist and are reported above for
transparency (CR-02's single-carrier reduction on a `cardinality="set"` row, and several brittle
substring/AST heuristics in the runtime-gap fact extractors) — both are honestly disclosed by the
phase's own code review and reconciliation records, do not currently produce incorrect output, and
do not violate any of the three literal success criteria this phase was scoped against. Whether they
warrant a follow-up gap-closure plan is a scope decision for the milestone owner, not a phase-18
completion blocker.

---

*Verified: 2026-09-13*
*Verifier: Claude (gsd-verifier)*
