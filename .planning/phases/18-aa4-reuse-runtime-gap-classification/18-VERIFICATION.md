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
  - ".planning/phases/18-aa4-reuse-runtime-gap-classification/18-08-PLAN.md"
  - ".planning/phases/18-aa4-reuse-runtime-gap-classification/18-08-SUMMARY.md"
  - ".planning/phases/18-aa4-reuse-runtime-gap-classification/18-09-PLAN.md"
  - ".planning/phases/18-aa4-reuse-runtime-gap-classification/18-09-SUMMARY.md"
  - ".planning/phases/18-aa4-reuse-runtime-gap-classification/18-CHECKPOINT-D18-15.md"
  - ".planning/phases/18-aa4-reuse-runtime-gap-classification/18-CLOSE-MEASUREMENTS.md"
  - ".planning/phases/18-aa4-reuse-runtime-gap-classification/18-CONTEXT.md"
  - ".planning/phases/18-aa4-reuse-runtime-gap-classification/18-DISCUSSION-LOG.md"
  - ".planning/phases/18-aa4-reuse-runtime-gap-classification/18-MUTATION-LEDGER.md"
  - ".planning/phases/18-aa4-reuse-runtime-gap-classification/18-PATTERNS.md"
  - ".planning/phases/18-aa4-reuse-runtime-gap-classification/18-RECONCILIATION-DECISIONS.md"
  - ".planning/phases/18-aa4-reuse-runtime-gap-classification/18-RED-OBSERVATIONS.md"
  - ".planning/phases/18-aa4-reuse-runtime-gap-classification/18-RESEARCH.md"
  - ".planning/phases/18-aa4-reuse-runtime-gap-classification/18-REVIEW-GAPCLOSURE.md"
  - ".planning/phases/18-aa4-reuse-runtime-gap-classification/18-REVIEW.md"
  - ".planning/phases/18-aa4-reuse-runtime-gap-classification/18-SECURITY.md"
  - ".planning/phases/18-aa4-reuse-runtime-gap-classification/18-VALIDATION.md"
  - "generated/demo/demo_0_component_reuse_matrix.json"
  - "generated/demo/demo_0_runtime_gap_matrix.json"
  - "schemas/demo0_component_reuse_matrix.schema.json"
  - "schemas/demo0_runtime_gap_matrix.schema.json"
  - "src/hayes_verify/demo0_component_reuse_matrix.py"
  - "src/hayes_verify/demo0_runtime_gap_matrix.py"
  - "tests/test_d8_closure_checkpoint_d4_15.py"
  - "tests/test_demo0_component_reuse_matrix.py"
  - "tests/test_demo0_component_reuse_matrix_mutation_kills.py"
  - "tests/test_demo0_component_reuse_matrix_schema.py"
  - "tests/test_demo0_runtime_gap_matrix.py"
  - "tests/test_demo0_runtime_gap_matrix_mutation_kills.py"
  - "tests/test_demo0_runtime_gap_matrix_schema.py"
  - "tests/test_portfolio_enforced_claim_gate.py"
covered_digest: "v1:sha256:31569dd8faead8dd73713452c14d16e9813fc2c61959df06f4d3f3872380fd5f"
behavior_unverified: 0
overrides_applied: 0
re_verification:
  previous_status: passed
  previous_score: "3/3 must-haves verified (5042815f45)"
  gaps_closed:
    - "18-REVIEW.md CR-02 (Critical): row_inputs derived carrier_classification/carrier_authority_admitted/aa4_governed_surface/hard_bound_to_frozen_target from discovered_paths[0] alone on the one cardinality=set row (spec item 4, three real carriers, one PUBLISHED/admitted and two CANDIDATE). Plan 18-08 (commits f8c1296f6f, b79bff79ec, fe7297c23c, ffbc2bdbba) added carrier_facts/frozen_binding_facts_over_set/aggregate_carrier_inputs to aggregate over every declared carrier, added a writer-side _semantic_contradictions refusal for two of the four aggregates, two new mutants (M18-29, M18-30), and re-derived the artifact with all fourteen classification/arm triples measured byte-identical."
    - "18-REVIEW.md WR-01..WR-05 and IN-01: five brittle whole-file substring/co-occurrence fact extractors in demo0_runtime_gap_matrix.py replaced with genuine ast structural tracing; CRITERIA_PRE_REGISTRATION_COMMIT made a git-verified named constant (WR-03); AA4_SURFACE_PREFIXES pinned equal across both modules (IN-01). Plan 18-09 (commits 5e4f9efac2, 6ae9a84314, d797627e55, ff402dfb99) added three new mutants (M18-31..M18-33) and a counterfactual-tree test proving all nine criteria reach their opposite outcome from repository state."
    - "18-CLOSE-MEASUREMENTS.md section C6 (G2-C1 reason/facts.combined_in mismatch): resolved by construction -- G2-C1's reason string is now generated from its own measured facts.combined_in (which moved to ['FrozenTargetBinding', 'LiveEnvironmentSource'], pre-registered in 18-09-PLAN.md before execution and independently reproduced during this verification) -- so prose and facts can no longer diverge."
  gaps_remaining:
    - "GC-WR-01 (Warning, 18-REVIEW-GAPCLOSURE.md): _semantic_contradictions re-derives and refuses on disagreement for carrier_authority_admitted and aa4_governed_surface only -- carrier_classification (the third of CR-02's four named aggregates) has no corresponding re-derivation check, so a record whose carrier_classification is edited independently of its own carrier_facts would pass every existing semantic check. Does not affect any of the fourteen rows' actual classification/precedence_arm (derive_component_reuse_state never consumes carrier_classification). Disclosed, non-blocking, carried forward as open debt by developer decision 2026-09-13."
    - "GC-WR-02 (Warning, 18-REVIEW-GAPCLOSURE.md): the shared typed-source tracer credits a same-module callee's return-annotation class as 'combined' once the callee is merely called, without requiring the call's result to be captured or used. Does not currently mis-fire against aa4_live_runtime.py (the real combiner captures and uses every typed-source-returning callee's result). Disclosed, non-blocking, carried forward as open debt by developer decision 2026-09-13."
    - "GC-IN-01 (Info, 18-REVIEW-GAPCLOSURE.md): schemas/demo0_runtime_gap_matrix.schema.json's criterion_entry.facts is declared only {\"type\": \"object\"} with no per-key shape constraint -- pre-existing, unchanged by either gap-closure plan, out of both plans' declared files_modified scope. Disclosed, non-blocking."
  regressions: []
---

# Phase 18: AA4 Reuse and Runtime-Gap Classification Verification Report

**Phase Goal:** All fourteen § 9 AA4 components are classified against the six-state reuse
vocabulary and the three named runtime gaps are statused from current repository evidence, with no
correction implemented and no AA4 candidate treated as published authority.

**Verified:** 2026-09-13
**Status:** passed
**Re-verification:** Yes — after gap closure (plans 18-08, 18-09, closing 18-REVIEW.md CR-02/WR-01..05/IN-01 and 18-CLOSE-MEASUREMENTS.md § C6)

## Goal Achievement

Every truth below was re-derived independently this session (own pytest run, own JSON re-parse,
own schema validation, own git-diff and digest recomputation) — none of the following is a copy of
the prior 18-VERIFICATION.md's verdicts or of any SUMMARY.md narrative.

### Observable Truths

| # | Truth | Status | Evidence |
|---|-------|--------|----------|
| 1 | All fourteen § 9 AA4 components classified across the six reuse states, each with a cited source path and evidence; a check enforces that no classification lacks cited evidence | ✓ VERIFIED | Independently re-parsed `generated/demo/demo_0_component_reuse_matrix.json` this session: 14 rows, `spec_item` 1..14, 0 uncited rows (`uncited=[]`), classification counts `REUSE_AS_IS=3, GENERALIZE=2, REFERENCE_PATTERN_ONLY=4, BLOCKED_PENDING_AUTHORITY=5, SUPERSEDED=0, NOT_RELEVANT_TO_DEMO=0` (14 total). Independently re-validated against `schemas/demo0_component_reuse_matrix.schema.json` with `Draft202012Validator` this session: `0 errors`. Plan 18-08 closed CR-02 (the set-cardinality row's aggregation gap): `carrier_facts`, `frozen_binding_facts_over_set`, `aggregate_carrier_inputs` now derive `carrier_authority_admitted`/`aa4_governed_surface`/`hard_bound_to_frozen_target` from every declared carrier of item 4 (three real files), not `discovered_paths[0]` alone; the empty-citation refusal (`ComponentReuseMatrixRefusedError`) is unchanged. Re-ran targeted suite this session (`tests/test_demo0_component_reuse_matrix*.py`): all pass within the combined 233-test run below. |
| 2 | Each of the three named runtime gaps statused RESOLVED/PARTIALLY_RESOLVED/UNRESOLVED/SUPERSEDED from current repository evidence; a check proves no status cites the September roadmap document as its source; no correction implemented | ✓ VERIFIED | Independently re-parsed `generated/demo/demo_0_runtime_gap_matrix.json` this session: gap 1 `PARTIALLY_RESOLVED`/`SOME_SATISFIED`, gap 2 `RESOLVED`/`ALL_SATISFIED`, gap 3 `PARTIALLY_RESOLVED`/`RULING_OPEN_CAPS_AT_PARTIAL` (G3-C3 correctly still `OPEN_PENDING_UNPERFORMED_RULING` — D4-15 has not been converted to a favorable status by an agent). Schema-validated this session: 0 errors. The roadmap-refusal check (`test_an_evidence_citation_pointing_at_the_roadmap_is_refused`) is part of the 233-passed run below. **No correction implemented, independently re-measured this session:** `git diff --name-only bf4217d48b82b23fe4f925cca13160d9f1abd711..HEAD` filtered against the four AA4-governed-surface prefixes returns `FORBIDDEN_TOUCHED []`, and `git diff --quiet -- src/hayes_verify/aa4_github_app_launcher.py src/hayes_verify/aa4_live_runtime.py src/hayes_verify/aa4_run_record_sink.py` exits 0 — true across both gap-closure plans' commits, which touched only the classification tooling (`demo0_component_reuse_matrix.py`, `demo0_runtime_gap_matrix.py`) and their own tests/schema/artifacts, never the AA4 runtime surface itself. Gap-closure plan 18-09 also resolved `18-CLOSE-MEASUREMENTS.md` § C6 (G2-C1's `reason` prose vs. `facts.combined_in` mismatch) by construction — `reason` is now generated from the same `combined_in` list, independently reproduced this session (`combined_in == ['FrozenTargetBinding', 'LiveEnvironmentSource']`, matching the reason text). The frozen wave-3 yardstick was independently recomputed this session using the exact recipe named in `18-09-PLAN.md`'s prohibitions block (`sha256(json.dumps({GAP_STATUSES, GAP_STATUS_RULE_ARMS, GAP_STATUS_RULE}, sort_keys=True))`) and matches `14dbab78bd3ee3552fe34382a6b75e3eff9403c9897e6828efd329e549cd5131` exactly, with `criteria_digest() == RUNTIME_GAP_CRITERIA_DIGEST` also `True` — the yardstick this phase's own governance discipline depends on is unmoved by either gap-closure plan. |
| 3 | A named test applies AUTH-02's published/candidate distinction to the AA4 surface specifically, proving no AA4 candidate or proposed artifact is classified as published authority | ✓ VERIFIED | Re-ran `tests/test_demo0_runtime_gap_matrix.py -k published_candidate` this session: `3 passed`. Independently re-parsed the committed artifact's `aa4_candidate_surface.members` this session: 5 members, every one `authority_admitted: False` (the two `.candidate.json` contracts, the one AA4-D2 generated non-admitted artifact, the one `.candidate.json` generated artifact, and the AA4 release-approver-authority schema). `18-CHECKPOINT-D18-15.md` remains byte-unchanged (`git diff --quiet` exits 0, independently confirmed this session) and was neither re-opened nor re-ruled by this verification, per CLAUDE.md § Human checkpoints and the binding orchestrator instruction. |

**Score:** 3/3 truths verified (0 present, behavior-unverified)

### Required Artifacts

| Artifact | Expected | Status | Details |
|----------|----------|--------|---------|
| `src/hayes_verify/demo0_component_reuse_matrix.py` | Fourteen declarations, discovery, classification, derived precedence, writer, CLI, set-aggregation over every declared carrier | ✓ VERIFIED | `carrier_facts`/`frozen_binding_facts_over_set`/`aggregate_carrier_inputs` confirmed present and imported; `row_inputs` no longer reads `discovered_paths[0]` alone (CR-02 closed). One residual gap disclosed below (GC-WR-01). |
| `schemas/demo0_component_reuse_matrix.schema.json` | Draft 2020-12, `additionalProperties: false`, closed enums, 14-row cardinality, `carrier_facts` required | ✓ VERIFIED | Root `additionalProperties: false` and `minItems`/`maxItems: 14` confirmed; `carrier_facts` required per component (plan 18-08 addition), confirmed present. |
| `generated/demo/demo_0_component_reuse_matrix.json` | 14-row, schema-valid, byte-stable, re-derived through its own writer post-gap-closure | ✓ VERIFIED | 14 rows, 0 uncited, 0 schema errors, all fourteen classification/arm triples unchanged from pre-gap-closure (independently re-parsed this session). |
| `src/hayes_verify/demo0_runtime_gap_matrix.py` | Pre-registered criteria, structural (ast) fact extractors, derivation, writer, CLI, AA4 candidate surface | ✓ VERIFIED | Five previously substring/co-occurrence-based extractors (G1-C1, G1-C2, G2-C1, G2-C2, G3-C2) confirmed replaced by `ast` structural tracing; `CRITERIA_PRE_REGISTRATION_COMMIT` confirmed as a named, git-verified constant. |
| `schemas/demo0_runtime_gap_matrix.schema.json` | Draft 2020-12, additionalProperties false, 3-gap cardinality, candidate-surface `$defs` | ✓ VERIFIED | Validated the committed artifact directly this session (0 errors). `criterion_entry.facts` shape looseness is pre-existing and unchanged (GC-IN-01, Info, disclosed). |
| `generated/demo/demo_0_runtime_gap_matrix.json` | 3-row gap ledger + 5-member candidate-surface block, re-derived post-gap-closure | ✓ VERIFIED | 3 gaps, all nine criterion outcomes unchanged, `criteria_disagreements` empty, schema-valid — independently re-parsed and re-validated this session. |
| `tests/test_demo0_component_reuse_matrix*.py` (3 files) | Declaration pin, refusals, mutation kills, schema negative controls, CR-02 aggregation tests | ✓ VERIFIED | Re-ran this session as part of the 233-test combined run: all pass, including `test_a_set_cardinality_row_derives_every_declared_carrier`, `test_a_non_first_carrier_alone_changes_the_row_inputs`, `test_a_row_whose_aggregate_disagrees_with_its_carriers_is_refused` (all confirmed present in source, not just named). |
| `tests/test_demo0_runtime_gap_matrix*.py` (3 files) | Criteria pin, derivation, roadmap refusal, mutation kills, schema negative controls, published/candidate separation, structural fact-extraction tests, counterfactual-tree reachability | ✓ VERIFIED | Re-ran this session: all pass within the 233-test run, including `test_a_disclaiming_docstring_is_never_read_as_authorization_evidence`, `test_a_credential_dict_returned_through_a_variable_is_detected`, `test_only_a_top_level_test_function_is_collectable`, `test_the_pre_registration_commit_carries_the_frozen_yardstick_byte_for_byte`, `test_the_aa4_surface_prefixes_match_the_component_reuse_matrix_module`, `test_the_combined_typed_sources_reason_names_exactly_its_own_facts` — all confirmed present in source, not just cited by name. |
| `.planning/phases/18-aa4-reuse-runtime-gap-classification/18-CHECKPOINT-D18-15.md` | Measured contradiction, both classifications, neutral options, labelled agent recommendation, verbatim developer ruling | ✓ VERIFIED | Present; byte-unchanged since plan 18-05's commit and across both gap-closure plans (`git diff --quiet` exits 0, independently confirmed this session). Read, not re-ruled or re-opened, per CLAUDE.md § Human checkpoints and this task's binding hazard instructions. |
| `.planning/phases/18-aa4-reuse-runtime-gap-classification/18-REVIEW-GAPCLOSURE.md` | Re-review of the diff introduced by plans 18-08/18-09 | ✓ VERIFIED | Present; 0 critical / 3 warning / 1 info; read in full — its residual findings (GC-WR-01, GC-WR-02, GC-IN-01) are carried below as disclosed, non-blocking debt, matching this verification's own independent reading of the source. |
| `.planning/phases/18-aa4-reuse-runtime-gap-classification/18-SECURITY.md` | Threat register covering all nine plans including 18-08/18-09 | ✓ VERIFIED | `threats_open: 0`; spot-checked ten named enforcing tests (T-18-80 through T-18-99) against the actual test source — every named test/mutant-killer exists in the file cited, satisfying CLAUDE.md's "a mitigation must name what enforces it" rule. |

### Key Link Verification

| From | To | Via | Status | Details |
|------|----|----|--------|---------|
| `demo0_component_reuse_matrix.py` | `demo0_component_discovery.py` (Phase 15) | `discover_component` reused, not reimplemented | ✓ WIRED | Confirmed by import; non-perturbation test present and passing in this session's run. |
| `demo0_component_reuse_matrix.py` / `demo0_runtime_gap_matrix.py` | `demo0_source_classifier.py` (Phase 15, AUTH-02) | `classify_from_git_state`, `eligibility_authority_admission` | ✓ WIRED | Both modules import these symbols directly; REUSE-03's published/candidate test routes through them, confirmed passing this session. |
| `demo0_component_reuse_matrix.py`'s `_semantic_contradictions` | its own `carrier_facts` | conjunction/disjunction re-derivation and refusal | ⚠️ WIRED (partial) | Two of the four `aggregate_carrier_inputs` outputs (`carrier_authority_admitted`, `aa4_governed_surface`) are re-derived and gated at write time; `carrier_classification` and `hard_bound_to_frozen_target` re-derivation is narrower (GC-WR-01) — see Anti-Patterns. Does not affect any of the fourteen rows' actual `classification`/`precedence_arm`, so it does not block truth #1. |
| `tests/test_portfolio_enforced_claim_gate.py` | both classification modules | claim-phrase-vocabulary sweep, `# enforced-by:` marker exemption count | ✓ WIRED | Re-ran this session as part of the combined suite; passes with the plan-18-09 comment rewording (avoiding claim-phrase vocabulary) rather than a tenth marker exemption. |

### Behavioral Spot-Checks

| Behavior | Command | Result | Status |
|----------|---------|--------|--------|
| Reuse-matrix schema validates the committed artifact | `Draft202012Validator` over both files, run this session with the bound interpreter | `schema errors 0` | ✓ PASS |
| Runtime-gap schema validates the committed artifact | same | `0 errors` | ✓ PASS |
| Uncited-row refusal / 14-row cardinality | direct JSON re-parse this session | `count 14`, `uncited []` | ✓ PASS |
| Frozen wave-3 yardstick unmoved by gap closure | reproduced the exact `sha256(json.dumps(...))` recipe from `18-09-PLAN.md`'s prohibitions this session | `14dbab78bd3ee3552fe34382a6b75e3eff9403c9897e6828efd329e549cd5131`, `criteria_digest()==RUNTIME_GAP_CRITERIA_DIGEST` `True` | ✓ PASS |
| No AA4-governed-surface file touched across the full phase, including both gap-closure plans | `git diff --name-only bf4217d48b..HEAD` filtered against 4 AA4 prefixes, run this session | `FORBIDDEN_TOUCHED []` | ✓ PASS |
| AA4 core runtime files byte-unchanged | `git diff --quiet -- src/hayes_verify/aa4_github_app_launcher.py src/hayes_verify/aa4_live_runtime.py src/hayes_verify/aa4_run_record_sink.py`, run this session | exit 0 | ✓ PASS |
| D18-15 checkpoint byte-unchanged across gap closure | `git diff --quiet` over `18-CHECKPOINT-D18-15.md`, run this session | exit 0 | ✓ PASS |
| Gap 3 / D4-15 still correctly unresolved | direct JSON re-parse this session | `G3-C3: OPEN_PENDING_UNPERFORMED_RULING`, gap 3 `PARTIALLY_RESOLVED` | ✓ PASS |
| AA4 candidate surface / published-authority separation | targeted pytest run this session, `-k published_candidate` | `3 passed` | ✓ PASS |
| Interpreter-binding gate over the widened Phase 18 document scope | targeted pytest run this session, `-k eighteen` | `2 passed` | ✓ PASS |
| No debt markers (TBD/FIXME/XXX) in the two classification modules | `grep` this session | no matches | ✓ PASS |
| Full Phase 18 + gap-closure targeted test set | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_component_reuse_matrix.py tests/test_demo0_component_reuse_matrix_mutation_kills.py tests/test_demo0_component_reuse_matrix_schema.py tests/test_demo0_runtime_gap_matrix.py tests/test_demo0_runtime_gap_matrix_mutation_kills.py tests/test_demo0_runtime_gap_matrix_schema.py tests/test_portfolio_enforced_claim_gate.py --basetemp=.pytest-temp-18`, run once this session, unpiped, own summary line read | `233 passed in 158.32s` | ✓ PASS |

### Requirements Coverage

| Requirement | Source Plan(s) | Description | Status | Evidence |
|-------------|-----------------|--------------|--------|----------|
| REUSE-01 | 18-01, 18-02, 18-07, 18-08 | 14 components classified, cited evidence, enforced, set-aggregation over every carrier | ✓ SATISFIED | Truth #1 above, re-derived independently this session; `.planning/REQUIREMENTS.md` now shows `[x]` with a dated traceability note (`REUSE-01 | 18 | Complete — SC1 verified 2026-09-13...`). |
| REUSE-02 | 18-03, 18-04, 18-06, 18-07, 18-09 | 3 gaps statused from repo evidence, roadmap refused as source, no correction, structural fact extraction | ✓ SATISFIED | Truth #2 above, re-derived independently this session; `.planning/REQUIREMENTS.md` shows `[x]` with a dated traceability note naming the CR-1 correction and the unchanged yardstick digest. |
| REUSE-03 | 18-05, 18-06 | AA4 candidate/proposed artifacts never classified as published authority | ✓ SATISFIED | Truth #3 above, re-derived independently this session; `.planning/REQUIREMENTS.md` shows `[x]` with a dated traceability note. |

No orphaned requirements: the REQUIREMENTS.md traceability table maps only REUSE-01/02/03 to phase 18, and all three appear in at least one plan's `requirements:` frontmatter field (18-01/02/07/08 for REUSE-01; 18-03/04/06/07/09 for REUSE-02; 18-05/06 for REUSE-03).

### Anti-Patterns Found

| File | Line | Pattern | Severity | Impact |
|------|------|---------|----------|--------|
| `src/hayes_verify/demo0_component_reuse_matrix.py` | `_semantic_contradictions`, ~1098-1152 | GC-WR-01 (open, disclosed by 18-REVIEW-GAPCLOSURE.md): the writer's re-derivation gate recomputes and refuses on disagreement for `carrier_authority_admitted` and `aa4_governed_surface` only — `carrier_classification` (one of CR-02's four named aggregates) and `hard_bound_to_frozen_target` have no corresponding recomputation/refusal. Confirmed by direct reading this session. | Warning | Cannot currently flip a row's `classification`/`precedence_arm` (`derive_component_reuse_state` never consumes `carrier_classification`), so it does not violate success criterion 1. Structurally capable of letting `carrier_classification` — published, schema-required, narrative-facing data — silently drift from its own recorded `carrier_facts`. Disclosed and carried forward as open debt by developer decision 2026-09-13; a named fix (`recomputed_carrier_classification` check plus a negative-control test) is specified in `18-REVIEW-GAPCLOSURE.md` for a future plan. |
| `src/hayes_verify/demo0_runtime_gap_matrix.py` | `_typed_sources_combined_in_function`, ~1110-1141 | GC-WR-02 (open, disclosed): the shared typed-source tracer credits a same-module callee's return-annotation class as "combined" once the callee is merely *called*, without requiring the call's result to be captured or used. | Warning | Does not currently mis-fire against `aa4_live_runtime.py` (the real combiner captures and uses every typed-source-returning callee's result) — confirmed by the review's own direct check. Disclosed and carried forward as open debt by developer decision 2026-09-13. |
| `schemas/demo0_runtime_gap_matrix.schema.json` | `$defs.criterion_entry.properties.facts`, ~114-129 | GC-IN-01 (pre-existing, unchanged by either gap-closure plan): `facts` is declared only `{"type": "object"}` with no per-key shape constraint, unlike the sibling reuse-matrix schema's `carrier_facts` items. | Info | Confirmed unchanged by `git diff d02adcfd45..HEAD -- schemas/demo0_runtime_gap_matrix.schema.json` (no output). Out of both gap-closure plans' declared `files_modified` scope. Module-level Python tests do assert specific `facts` keys/values directly, providing non-schema-level coverage. Disclosed, non-blocking. |
| Full test suite (repo-wide, pre-existing) | n/a | The phase's own full-suite run remains red at 3 failed / 2155 passed (measured after 18-09's commits, per this task's `<re_verification_context>`) — the same pre-existing three failures disposed in `18-CLOSE-MEASUREMENTS.md` § F (credential-sweep unreadable pytest temp dirs; a 14-14 heading finding; a governance-gate mutation harness). Not re-run in full this session per the repository's single-full-suite-run discipline and the instruction not to re-run it here. | Info | Not a Phase 18 regression — confirmed identical by node id to the pre-gap-closure disposition; none of the three failing tests' dependency files were touched by plans 18-08/18-09 (both plans' `files_modified` lists were independently cross-checked against the three disposed failures' known dependency files). |

No `TBD`/`FIXME`/`XXX` unreferenced debt markers found in `demo0_component_reuse_matrix.py` or `demo0_runtime_gap_matrix.py` (grepped directly this session).

### Gaps Summary

No gaps block the phase goal. All three ROADMAP success criteria are independently re-verified
this session against the current codebase, not against SUMMARY.md or the prior VERIFICATION.md's
claims: the fourteen-row reuse ledger (0 uncited, schema-valid, all fourteen classification/arm
triples unchanged by the CR-02 set-aggregation fix); the three-gap runtime status ledger (schema-
valid, gap 3 correctly still capped at `PARTIALLY_RESOLVED` by D4-15's unperformed ruling, the
roadmap-refusal check present and passing, the forbidden-AA4-surface diff empty across both
gap-closure plans' commits, and the frozen wave-3 yardstick digest independently reproduced byte
for byte); and the AUTH-02-derived published/candidate separation test applied specifically to the
AA4 surface (5/5 candidate-surface members `authority_admitted: False`), resting on the same
genuine, byte-unchanged D18-15 developer checkpoint as before.

Gap closure (plans 18-08, 18-09) closed `18-REVIEW.md`'s CR-02 (Critical), WR-01 through WR-05, and
IN-01, and resolved `18-CLOSE-MEASUREMENTS.md` § C6's reason/facts mismatch by construction — all
independently confirmed present in the current source this session, not merely claimed by the
SUMMARYs. The gap-closure re-review (`18-REVIEW-GAPCLOSURE.md`) found three residual, non-blocking
items (GC-WR-01 Warning, GC-WR-02 Warning, GC-IN-01 Info), none of which affects any of the three
success criteria's actual outcome; per the developer's 2026-09-13 decision these are carried forward
as disclosed open debt rather than re-opening the phase again. No regression was found relative to
the prior `passed` verification: all three previously-verified truths still hold, re-derived from
first principles rather than copied forward.

---

*Verified: 2026-09-13*
*Verifier: Claude (gsd-verifier)*
