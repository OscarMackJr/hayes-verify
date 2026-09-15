# Project Research Summary

**Project:** hayes-verify — v4.0 DEMO-1A (External Repository Assessment MVP: Build & Certification)
**Domain:** Fixture-only, read-only-by-construction assessment-transaction build integrating into an existing governed pure/impure EMS evaluation engine (Python 3.12)
**Researched:** 2026-09-15
**Confidence:** HIGH overall — every research file is grounded in direct repository reads or primary published specifications, not general survey

## Executive Summary

DEMO-1A is not a new kind of system for this repository — it is the first time the repository's existing AA4/DEMO-0 primitives (governed reason-coded results, zero-argument capability seams, fixture-evidence providers, single-writer sealed record sinks, verb-allowlisted git readers) are assembled into a complete, certifiable assessment *transaction* against a repository outside the EMS/Hayes baseline. Every capability the charter names — target identity pinning, EMS classification/applicability, a bounded supported-control profile, provenance-stamped fixture evidence, deterministic collectors/evaluators, fail-closed handling, and a sealed assessment package — has a directly reusable shape already shipped in `src/hayes_verify/`. The stack needs zero new dependencies; `pyproject.toml` should stay byte-unchanged. The correct build strategy throughout is "copy-and-scope into a new sibling module," never edit or widen an existing frozen (`aa4_*.py`), verified (`demo0_*.py`), or shared multi-importer (`contracts.py`, `cli.py`, `orchestration.py`) file.

The developer's rulings bind sequencing hard: a contracts-first phase writes the target, profile, and assessment-package schemas and stops at a blocking human review before any implementation phase runs, and the milestone itself ends at a second human review gate where the developer — never an agent — names the target, SHA, and issues the single-use DEMO-1B authorization.

The dominant risk class, per PITFALLS.md and this repository's own recorded history, is the "never raises ≠ fails closed" defect — a missing-authority or missing-evidence condition silently collapsing into a passing or not-applicable result, or a fixture-only run reporting a success-shaped status over zero resolved controls. A second, Windows-specific and previously-exploited risk (case-insensitive path confinement, `GC-WR-01`) applies directly to the new assessment-package writer and must not be re-introduced. Every mitigation PITFALLS.md proposes is already phrased as a named test per CLAUDE.md's own threat-model rule — the roadmap should hold every phase to that same standard, not accept prose assurances.

**On the EMS classification/applicability question specifically:** research initially reported no executable compiler exists anywhere reachable from this milestone. Orchestrator corrections below (items 1 and 6) substantially revise that picture — a single applicability compiler file exists on `origin/main`, and `origin/main` in fact carries a full, tracked "New Repository Onboarding" MVP (WS1-WS10) that this branch's history diverged from. DEMO-0's accepted "no standalone onboarding module exists anywhere in the Hayes tree" finding is true of this branch, not of `origin/main`; it is a scope limitation of that reconciliation, not an error to re-rule. What to do with `origin/main`'s work (reconcile read-only, merge, or ignore) is now an open developer decision this synthesis explicitly does not resolve — merging is currently forbidden by CLAUDE.md § Scope regardless.

## Key Findings

### Recommended Stack

STACK.md's headline finding is that DEMO-1A needs zero new dependencies. jsonschema (4.26.0, Draft 2020-12) plus referencing.Registry for cross-file $ref, stdlib hashlib.sha256 plus json.dumps(sort_keys=True) for canonical digesting, stdlib subprocess behind a verb-allowlist wrapper for git reads, and pathlib/datetime(UTC)/typing.Protocol cover every capability the charter names. git and gh are the only external binaries already relied on; gh is read only as a response-shape reference this milestone (never invoked, no live call is authorized). No HTTP client, no cassette-recording library (vcrpy/responses), no pydantic/cerberus, no canonical-JSON package, and no git-binding library (GitPython/dulwich/pygit2) should be added, each has a proven in-repo stdlib-based idiom that already does the job and that a new dependency would fork or duplicate.

Core technologies:
- jsonschema.Draft202012Validator (+ referencing.Registry when $ref is needed): validates the three new DEMO-1A contracts, reuse the two existing call shapes (demo0_authority_record.py:617-618 direct; aa4_evidence_contract.py:56-57 registry-based) depending on whether a schema is self-contained
- hashlib.sha256 over json.dumps(x, sort_keys=True): this repository's one hashing/canonicalization idiom, used at 20+ call sites, do not introduce RFC 8785 or a canonical-JSON package
- subprocess behind a verb-allowlisted wrapper, copy-and-scope from demo0_git_reader.py: the shape for any new read-only acquisition surface, never widen an existing pinned allowlist
- typing.Protocol, zero-argument __call__ seams: the contract every capability-holding provider (fixture evidence, target repository, EMS authority) must expose to keep pure decision modules purity claims literally true

### Expected Features

FEATURES.md benchmarks against OSCAL, SARIF, in-toto/SLSA, and OpenSSF Scorecard. DEMO-1A's own fail-closed core value already exceeds common practice in several of these formats' known gaps.

Must have (table stakes), all charter-named:
- Immutable target identity pinned to an exact commit SHA, fixture-resolved this milestone
- Explicit supported-control profile contract, declared and human-approved before any evidence collection
- A 4+-way result vocabulary that keeps UNSUPPORTED, HUMAN_REVIEW, and evaluated-fail structurally distinct, never collapsed into one boolean
- Per-result evidence references (not inline dumps), each with source/method/timestamp provenance
- Machine-readable rationale on every per-control result, citing evidence-record IDs, not free text
- A distinct state for "evidence authority itself is missing/conflicting," separate from "control failed"
- A replayable run manifest and a run/package identity distinct from the target identity
- Known-limitations section, distinct from findings

Differentiators (this project's actual competitive edge):
- EMS-side authority gaps become machine-written requests to EMS governance, never silently defaulted or Hayes-set
- A schema-enforced, test-provable impossibility of "PASS with no evidence record cited," stricter than OSCAL or SARIF, which both structurally permit it
- Deterministic replay proven by a named test, not merely asserted in prose (this repository's own founding incident class)

Explicitly excluded (anti-features, charter-named):
- Inferring UNSUPPORTED as silent PASS; a single aggregate score/grade; evidence promotion across runs; auto-resolving HUMAN_REVIEW; any best-effort live acquisition "just to validate the pipeline"; treating any roadmap-mentioned repository name (Telerik/PBCONNECT/Hometown/Bluto/DiagramTelerikBlazor) as a pre-vetted fixture candidate

### Architecture Approach

DEMO-1A is entirely additive: a new sibling module family (demo1a_*.py, schemas/demo1a_*.schema.json) that copies patterns from aa4_live_runtime.py, aa4_fixture_evidence_provider.py, aa4_run_orchestration.py, aa4_run_record_sink.py, and demo0_*.py, but imports none of the frozen/verified files directly. The one universal discipline every new module must follow: pure decision modules never import capability-bearing modules; every capability provider exposes zero-argument __call__ Protocol seams bound at construction, never a Path/config-accepting function (a Path-typed argument defeats the purity claim even though import-closure checks miss it); nothing raises on a governance condition, every failure classifies into a returned reason code; reason-code precedence is a frozen, iterated tuple, never an if/elif chain.

Major components:
1. Target contract resolver (demo1a_target_contract.py, pure): generalizes aa4_live_runtime.py's shape against an injected GitObjectProvider, consuming demo0_git_reader.py (directly reusable, multi-root by design) instead of the frozen AA4 tuple
2. EMS classification/applicability resolver (demo1a_ems_applicability.py, pure, wholly new on this branch, see Orchestrator Corrections 1 and 6 for the origin/main reuse question): reuses only demo0_source_classifier's admission gate; treats the untracked EMS onboarding governance records as design reference only, never as resolving authority
3. Supported-control profile builder (demo1a_supported_control_profile.py): generalizes demo0_control_support_matrix.py, feeding its previously-stubbed condition 2 from the new resolver
4. Fixture acquisition layer (demo1a_fixture_evidence_provider.py, impure, zero-arg seams): reference-patterned off aa4_fixture_evidence_provider.py; the PlatformEvidenceProvider Protocol is the seam DEMO-1B will later implement live without redesign
5. Deterministic collectors/evaluators (new, per-control): the one component with genuinely no in-branch reuse precedent; must be built transport-agnostic from day one
6. Assessment package sink (demo1a_run_record_sink.py): generalizes aa4_run_record_sink.py's single-writer, exclusive-create, sha256-digested seal, pointed at a new gitignored evidence/demo1a_runs/ root
7. One orchestration entry point (demo1a_orchestration.py, new, sibling to cli.py, never edits it): sequences steps 1-6, gate-then-seal shaped off aa4_run_orchestration.py

### Critical Pitfalls

1. Fixture evidence indistinguishable from live evidence: reserve and enforce (schema-level, not prose) a literal fixture: prefix on every provenance source/repository_path_or_url field; named test: test_demo1_assessment_package_provenance_is_fixture_only
2. Provenance as label, not proof: recompute (never trust) the declared hash on recorded platform evidence; named test: test_demo1_platform_evidence_hash_is_recomputed_not_trusted
3. Applicability/support silently defaulted: closed 3+-valued enum, no default, every branch explicit; the classifier must never fall through to NOT_APPLICABLE or SUPPORTED on missing data; named tests: test_demo1_applicability_classifier_never_defaults_to_not_applicable, test_demo1_a_control_with_no_evaluator_binding_resolves_unsupported_not_pass
4. Empty/near-empty profile reported as a successful run: a distinct terminal status for zero-resolved-controls, never folded into COMPLETE; named test: test_demo1_a_package_with_zero_resolved_controls_cannot_report_a_success_status
5. Case-insensitive path confinement / junction escape in the package writer: this exact defect (GC-WR-01) was found in this repository on this OS and is still open/undisclosed debt; the new package writer must add the fix Phase 19 did not ship, not merely repeat CR-01's partial protection; named test: test_demo1_package_writer_refuses_a_junction_to_a_case_variant_sibling_directory

## Orchestrator Corrections (measured after research, supersede the research files where noted)

1. ARCHITECTURE.md's "no EMS classification/applicability compiler exists anywhere" is false for the repository as a whole. src/hayes_verify/onboarding_applicability.py (164 lines; docstring: "WS3 current effective-applicability compiler; it never reads historical freezes"; public symbols compile_effective_applicability, ApplicabilityValidationError; imports hayes_verify.onboarding_classification, jsonschema, hashlib, json) exists as one identical blob (bd1fdc6662) on 49 refs of this repository, including origin/main, last changed in commit 8311815771 (2026-08-16, "Publish Hayes onboarding implementation for external review"). It is absent from the current branch planning/aa4-d8-milestone and from local main (neither is an ancestor of HEAD), and absent from ../ems on any ref. What remains true: nothing on the current branch compiles applicability, and this repository's own working tree has no such compiler today. Reusing this code is a decision for requirements/roadmap, presented here as an open reuse question, not settled. See correction 6: this file turns out not to be isolated.
2. EMS tracks applicability rule DATA, not just governance records. At pinned HEAD 62a8955, ../ems carries registry/policy_applicability.yaml, registry/applicability_profiles.yaml, registry/repository_applicability_overrides.yaml, registry/wave2d/applicability_rules.json, and registry/archive_assessment_applicability_authority.json (archive-scoped). Do not characterize EMS as having nothing; it has rule data and no compiler code.
3. The untracked ../ems/registry/new_repository_onboarding_*_authority.json count is 15, not 18. ARCHITECTURE.md and PITFALLS.md both cite 18 (following PROJECT.md's own prior count); the orchestrator's own re-measurement found 15 untracked, not-ignored files at the same commit. Treat 15 as current; the classification discipline (untracked to CANDIDATE, never admissible authority) is unaffected either way.
4. PITFALLS.md's citation of a "v3.0 Amendment 2" section for the v1_8 registry near-miss does not exist under that name. The correct citation is PROJECT.md, section "Current Milestone (v3.0)", assumption 1, "Amended 2026-09-11 (Phase 15, measured)".
5. Confirmed as stated in STACK.md and PITFALLS.md: FIXTURE_SOURCE_PREFIX = "fixture:" at src/hayes_verify/aa4_fixture_evidence_provider.py:57; pyproject.toml dependencies are exactly jsonschema>=4.23,<5 and PyYAML>=6.0,<7.
6. The onboarding compiler is not an isolated file. origin/main (ee9aa25545, the "public Hayes main" the non-normative roadmap inspected) is NOT an ancestor of this branch. Since their merge base c10105fd7f (2026-08-14), origin/main adds 88 files and modifies 5 under src/, tests/, schemas/, contracts/, and HEAD lacks 83 of its commits. On origin/main:
   - A full onboarding MVP: src/hayes_verify/onboarding_{identity,classification,applicability,plan,execution,checkout,review,summary,bundle,reassessment,orchestrator}.py (WS1-WS10; the orchestrator module's own docstring reads "Synthetic-only WS1--WS10 orchestration seam"). 11 matching tests/test_onboarding_*.py files and 9 schemas exist: assessment_plan, checkout_verification, classification_snapshot, effective_applicability_snapshot, evidence_resolution, execution_readiness_manifest, onboarding_orchestration_manifest, repository_snapshot, request_composition_manifest.
   - generated/onboarding/new_repository_onboarding_capability_inventory.json claims supported_control_count 46 and unsupported_control_count 34 against baseline_registry_version 1.10. This uses its own definition of support, NOT DEMO-0's ten-condition eligibility, which measured 0 of 80 on this branch. Both figures must be reported side by side; neither corrects the other.
   - generated/onboarding/new_repository_onboarding_gap_matrix.json classifies its own capabilities 5 MISSING, 3 PARTIAL, 1 EXISTS, 1 GOVERNANCE_BLOCKED ("New-target effective applicability").
   - src/hayes_verify/evaluator_registry.py and evaluator_families/ are TRACKED on origin/main (untracked, CANDIDATE on this branch). aa4_live_evaluator.py exists there (DEMO-0 recorded it absent on this branch). So do contract_hashing.py, wave2d_targets.py, and AA4 authority records under contracts/authorities/aa4/ and contracts/authority_candidates/aa4/, including issued one-run authorization records.
   - aa4_live_runtime.py, aa4_real_evidence.py, and aa4_run_orchestration.py were added independently on both sides of the merge base, divergent histories, not a common ancestor of the current shipped versions.
   - Implication: DEMO-0's accepted reconciliation covered this branch's tree only. Its component-3 finding, "No standalone onboarding module exists anywhere in the Hayes tree," is true of this branch, not of origin/main. DEMO-0 is accepted and must not be described as wrong or re-ruled; this is a scope limitation of that reconciliation, not an error in it. How DEMO-1A treats origin/main (reconcile read-only, merge, or ignore) is an open developer decision, not resolved here; merging is currently forbidden by CLAUDE.md section Scope regardless of what the developer decides about read-only reconciliation. This synthesis presents the reuse facts and recommends nothing that assumes a merge.

## Implications for Roadmap

The developer's Q4 ruling ("Charter + contracts first") is a hard, binding sequencing constraint, not a research recommendation, the roadmap must encode it as a literal blocking dependency. ARCHITECTURE.md's own recommended build order is the strongest single input to phase structure and is adopted here with the orchestrator corrections folded in.

### Phase 1: Contracts (target, profile, assessment-package schemas)
Rationale: Q4 ruling, must exist and be reviewed before any implementation phase runs. Every other feature (collectors, evaluators, fail-closed handling) depends on a contract, never the reverse (FEATURES.md's dependency graph).
Delivers: Three new JSON Schemas under schemas/ (demo1a_target_contract, demo1a_supported_control_profile, demo1a_assessment_package), each modeled on aa4_governed_result.schema.json's additionalProperties:false / closed-enum / allOf-coupled shape. No collector, no evaluator, no orchestration code. Must also decide and record (per PITFALLS #10): whether packages are tracked golden fixtures or gitignored generated output, and how each is swept; the reserved fixture-prefix and volatile-field allowlist (PITFALLS #1, #3); and, as an explicit open question this phase must surface to the developer, not silently default, the origin/main onboarding-MVP reuse question (Orchestrator Correction 6) and whether the assessment package references the frozen Wave 2D contracts/schemas bundle.
Addresses: Target identity pinning, scope/profile declaration, result vocabulary, provenance shape (all table stakes)
Avoids: Pitfall 10 (fixtures silently evading/tripping repo-wide gates) by deciding sweep scope up front; sets up the schema-level guard against Pitfall 5/6
Gate: checkpoint:human-verify gate="blocking", developer reviews the three contracts, including the origin/main reuse question. Never agent-approved.

### Phase 2: EMS classification and applicability resolver
Rationale: No in-branch precedent; must exist before the profile builder can resolve condition 2. Its scope is directly conditioned on the developer's Phase 1 ruling on origin/main reuse (Orchestrator Correction 6), building this before that ruling risks duplicating work origin/main already has, or wrongly assuming a merge that CLAUDE.md section Scope currently forbids.
Delivers: A pure module plus injected EMS-authority provider (via demo0_git_reader against ../ems's pinned root), tested only against fixture/synthetic target identities.
Uses: demo0_source_classifier.eligibility_authority_admission (REUSE_AS_IS)
Avoids: Pitfall 5 (applicability silently defaulted), Pitfall 7 (a DEMO-0 or EMS candidate record mistaken for published authority)

### Phase 3: Supported-control profile builder
Rationale: Depends on target contract shape (Phase 1) and the applicability resolver (Phase 2); "bounded set, EMS asks" is the single highest-leverage dependency for every phase after it (FEATURES.md).
Delivers: Generalized demo0_control_support_matrix.py, condition 2 wired to Phase 2, EMS-side gaps written as requests to EMS governance, never Hayes-set
Avoids: Pitfall 7

### Phase 4: Target contract resolver
Rationale: Independent of Phases 2-3's content; can run in parallel with them but is listed after per ARCHITECTURE.md's ordering since it validates against the Phase 1 contract.
Delivers: Generalized aa4_live_runtime.py shape against a fixture repository root via demo0_git_reader, with read-time SHA re-verification (not trust-the-declaration)
Avoids: Pitfall 4 (target identity substitution, moved/stale fixture repo)

### Phase 5: Fixture acquisition layer
Rationale: Needs the target/profile contracts settled first; is the seam DEMO-1B swaps without redesign.
Delivers: PlatformEvidenceProvider Protocol plus FixturePlatformEvidenceSource, confined fixture directory, deterministic digesting, fixture-prefix enforcement
Avoids: Pitfall 1 (unmarked fixture evidence), Pitfall 2 (unverifiable provenance), Pitfall 8 (secret material in recorded fixtures, "author, don't capture")

### Phase 6: Deterministic collectors/evaluators
Rationale: The one component with essentially zero in-branch reuse precedent (STACK.md, ARCHITECTURE.md row 13); highest technical risk, must be built transport-agnostic from the start or DEMO-1B forces a rewrite.
Delivers: New per-control logic over the bounded profile, consuming Phase 5's evidence, fail-closed on every charter-named evidence-quality condition (MISSING/UNSUPPORTED/CONFLICTING/INSUFFICIENT/PLATFORM_ERROR/RATE_LIMITED), proven against simulated fixtures for every named failure state, not only "file absent"
Avoids: Pitfall 11 (a DEMO-1A guarantee DEMO-1B cannot honor without relaxing it), the single highest-cost-to-recover pitfall in PITFALLS.md

### Phase 7: Orchestration entry point plus assessment package sink
Rationale: Sequences Phases 2-6; must exist before a certification package can be assembled.
Delivers: Generalized aa4_run_record_sink.py sealed writer pointed at the Phase 1 package schema and a new evidence/demo1a_runs/ root; JSON output; a named deterministic-replay test with an explicit, declared volatile-field allowlist; canonicalized/sorted serialization
Avoids: Pitfall 3 (nondeterministic replay, ordering, timestamps, CRLF), Pitfall 6 (empty profile reported as success), Pitfall 9 (path traversal/junction escape in package writes, must close GC-WR-01, not just repeat CR-01's partial fix)

### Phase 8: Certification package plus milestone-closing human review gate
Rationale: Terminal phase; the milestone's acceptance criterion (charter, per v4.0-MILESTONE-START-RULINGS.md).
Delivers: A packet naming what the developer must rule on: target repository, exact SHA, owner approval, supported-control profile, evidence-source classes, single-use DEMO-1B authorization, any needed CLAUDE.md amendment. An agent may prepare this; it may not rule on it.
Avoids: Pitfall 6 (a vacuous run reads as certified); the CLAUDE.md T-1-07 anti-pattern (a checkpoint auto-approved by an invented ruling), this dependency on Phase 1's review having genuinely happened must be a structural dependency, not an assumed one.

### Phase Ordering Rationale

- Contracts-first is not a research preference, it is the developer's Q4 ruling and the one hard ordering constraint (v4.0-MILESTONE-START-RULINGS.md).
- Phases 2-4 can plausibly parallelize once Phase 1's contracts are approved (none directly depends on another's output, only on the Phase 1 schemas), but the roadmap should still sequence them since Phase 3 wires from Phase 2 and downstream phases validate against Phase 4's shape.
- Phase 6 (collectors/evaluators) is deliberately placed after the acquisition layer (Phase 5) because it consumes that Protocol, building it first would risk hardcoding a concrete fixture path, exactly the Pitfall 11 failure mode.
- Every phase that introduces a new fixture directory inherits Phase 1's sweep-scope decision rather than making its own (Pitfall 10's stated fix).
- Phase 2's scope is explicitly gated on the Phase 1 human review resolving the origin/main reuse question (Orchestrator Correction 6), the roadmap should not let Phase 2 begin coding a from-scratch resolver until that question has been put to, and answered by, the developer.

### Research Flags

Phases likely needing deeper research during planning:
- Phase 2 (EMS classification/applicability resolver): No executable precedent on this branch; the origin/main onboarding-MVP reuse question (Orchestrator Correction 6) is unresolved and materially changes this phase's scope depending on the developer's answer, reconcile read-only, ignore entirely, or (not currently permitted) merge
- Phase 6 (deterministic collectors/evaluators): Essentially zero in-branch reuse precedent; the platform-error failure-state vocabulary and transport-agnostic seam design are architectural decisions with little in-repo prior art
- Phase 7 (orchestration plus package sink): The replay-determinism approach (byte-identity vs. semantic-equivalence, an explicitly open decision per the binding context) needs to be settled before this phase's plan is written

Phases with standard, well-documented in-repo patterns (research-phase likely unnecessary):
- Phase 1 (contracts): Direct schema-shape precedent in aa4_governed_result.schema.json and aa4_ctrl039_target_binding.schema.json
- Phase 3 (profile builder): Direct generalize-target in demo0_control_support_matrix.py
- Phase 4 (target contract resolver): Direct generalize-target in aa4_live_runtime.py plus demo0_git_reader.py
- Phase 5 (fixture acquisition): Direct reference-pattern in aa4_fixture_evidence_provider.py

## Open Decisions for the Developer (not resolved by research, surface, do not settle)

These were raised across the four research files, the binding context, and the orchestrator's post-research corrections; none should be treated as decided by this synthesis:

1. Replay determinism: byte-identity vs. semantic-equivalence for the two-run comparison test (PITFALLS.md Pitfall 3 leans toward a volatile-field-aware comparator, but the exact contract, byte-identical modulo declared fields, vs. semantically equivalent, is a phase-1 contract decision)
2. Whether the assessment package references the frozen Wave 2D contracts/schemas bundle: aa4_run_record_sink.py's own docstring states the existing rule ("never the frozen Wave 2D bundle"); DEMO-1A's contracts phase must decide explicitly whether a package needs to nest a Wave-2D-shaped evidence record, and record that decision rather than let an incidental $ref target decide it
3. Tracked golden fixtures vs. gitignored generated output for assessment packages, and how each gets swept (PITFALLS.md Pitfall 10): this decision belongs in the contracts phase so every later phase inherits one answer
4. The reserved fixture prefix and volatile-field allowlist: fixture: is the existing in-repo precedent (STACK.md, PITFALLS.md), but the exact allowlist of volatile fields (run ID, collected_at_utc, build-stamp equivalents) needs explicit declaration in the Phase 1 schema/docs
5. The EMS commit pin for DEMO-1A: v3.0 pinned 62a8955dc2; whether DEMO-1A re-uses that pin or takes a fresh one is unresolved
6. Reuse of origin/main's onboarding MVP, including onboarding_applicability.py (Orchestrator Corrections 1 and 6): origin/main carries a full, tracked, tested-looking WS1-WS10 onboarding capability (11 modules, 11 test files, 9 schemas) that this branch's history diverged from at a 2026-08-14 merge base, 83 commits behind. Whether DEMO-1A reconciles read-only against it, ignores it entirely, or (not currently permitted by CLAUDE.md section Scope) merges it, is an open developer decision this synthesis explicitly does not resolve or recommend a direction on. DEMO-0's accepted finding that no onboarding module exists "anywhere in the Hayes tree" is correct as a statement about this branch and must not be treated as contradicted or re-ruled, it is a scope limitation, not an error.

## Confidence Assessment

| Area | Confidence | Notes |
|------|------------|-------|
| Stack | HIGH | Every recommendation cites a shipped, tested in-repo pattern plus a live-measured installed-version check; the "zero-new-dependency" finding is measured, not inferred |
| Features | HIGH (structural patterns) / MEDIUM (exact field adoption) | Four reference formats (OSCAL, SARIF, in-toto/SLSA, Scorecard) are primary published specs; which fields DEMO-1A adopts verbatim vs. adapts is a Phase 1 contract-design decision, not something research can settle |
| Architecture | HIGH (in-branch reuse classification, file-level integration) / LOW-MEDIUM (EMS resolver shape) | Reuse classification is measured against committed objects and git status; the EMS classification/applicability resolver's "no precedent" claim held only for this branch, Orchestrator Correction 6 shows a full onboarding MVP exists on origin/main, downgrading this sub-area's confidence until the developer rules on reuse |
| Pitfalls | HIGH (repository-specific) / MEDIUM (general external-assessment-tooling patterns) | Repository-specific findings read directly from src/hayes_verify/, tests/, CLAUDE.md, .planning/RETROSPECTIVE.md, .planning/v3.0-MILESTONE-AUDIT.md; no prior milestone on this branch built a full assessment transaction, so some patterns (fail-closed platform-error vocabulary) are reasoned by analogy, not measured against a prior DEMO-1A-shaped implementation |

Overall confidence: MEDIUM-HIGH. The milestone is overwhelmingly a composition of already-proven repository patterns, but Orchestrator Correction 6 (a full, tracked onboarding MVP on origin/main this branch diverged from) is a material fact the original research did not have, and the roadmap's Phase 2 scope cannot be finalized until the developer rules on it.

### Gaps to Address

- origin/main reuse decision (Orchestrator Correction 6): Not resolvable by research; Phase 1's contract-review gate should put this to the developer explicitly, present the reuse facts (module list, test list, schema list, the two differently-defined support-count figures, the divergent-history warning on aa4_live_runtime.py/aa4_real_evidence.py/aa4_run_orchestration.py) and let the developer choose reconcile-read-only, ignore, or (out of scope today) merge.
- Exact volatile-field allowlist and replay-comparison semantics: Flagged as an open decision (item 1 above); Phase 1's contract-writing plan should make this decision explicit and testable rather than leave it implicit until Phase 7 discovers a false "not deterministic" failure.
- Sweep coverage for a genuinely new fixture-corpus shape (recorded platform responses, synthetic repository trees): PITFALLS.md documents that the credential sweep has needed five widening rounds already because each new artifact shape found a gap; Phase 1's contracts phase should treat this as a decision to record, not assume the standing full-suite run will catch it.
- GC-WR-01 (case-variant junction escape) is still open, disclosed debt as of this research, not closed anywhere in the repository; Phase 7's package writer must close it, not merely inherit CR-01's partial protection, this is a carried gap from a prior milestone, not new to DEMO-1A, but DEMO-1A's own package writer is the first new code that would repeat it if left unaddressed.

## Sources

### Primary (HIGH confidence, direct repository reads)
- src/hayes_verify/aa4_evidence_contract.py, aa4_fixture_evidence_provider.py, aa4_run_record_sink.py, aa4_live_runtime.py, aa4_run_orchestration.py, aa4_git_object_provider.py, pilots/github_collectors.py, demo0_git_reader.py, demo0_source_classifier.py, demo0_control_support_matrix.py, demo0_external_target_criteria.py, demo0_authority_record.py, contracts.py, provenance.py, collectors.py, evaluators.py, cli.py, orchestration.py, read live, this session
- generated/demo/demo_0_component_reuse_matrix.json, demo_0_execution_path_reconciliation.json, demo_0_runtime_gap_matrix.json, demo_0_control_support_matrix.json, demo_0_external_target_criteria.json (committed v3.0 artifacts)
- schemas/aa4_governed_result.schema.json, schemas/aa4_ctrl039_target_binding.schema.json
- CLAUDE.md, .planning/PROJECT.md, .planning/RETROSPECTIVE.md, .planning/v3.0-MILESTONE-AUDIT.md, AUTHORITY.md, .planning/v4.0-MILESTONE-START-RULINGS.md
- .planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-REVIEW-GAPCLOSURE.md, 19-SECURITY.md, 19-VALIDATION.md, 19-CHECKPOINT-GAPCLOSURE-REVIEW.md
- tests/test_aa4_suite_credential_sweep.py, tests/test_stream_mutation_proof.py
- Live environment check (./.venv/Scripts/python.exe -c "import importlib.metadata") for installed package versions
- ../ems (read-only): git status --porcelain, git rev-parse HEAD, registry/new_repository_onboarding_classification_authority.json, registry/new_repository_onboarding_effective_applicability.json, re-measured this session
- Orchestrator's own post-research measurement of src/hayes_verify/onboarding_applicability.py across 49 refs, commit 8311815771, and branch ancestry (Orchestrator Correction 1); and of origin/main's full divergent tree (merge base c10105fd7f, 88 added / 5 modified files, WS1-WS10 onboarding MVP, generated/onboarding/new_repository_onboarding_capability_inventory.json, new_repository_onboarding_gap_matrix.json) (Orchestrator Correction 6)

### Secondary (MEDIUM confidence)
- PyPI release history for jsonschema and PyYAML, web search summary confirming installed versions are current, not a primary changelog read

### Tertiary (published external specs, HIGH confidence as primary sources but MEDIUM for exact-field applicability to this project)
- OSCAL Assessment Results / Assessment Plan Model v1.1.2 JSON Reference (https://pages.nist.gov/OSCAL-Reference/models/v1.1.2/)
- SARIF tutorials, Displaying results in a viewer (https://github.com/microsoft/sarif-tutorials/blob/main/docs/Displaying-results-in-a-viewer.md)
- SLSA Build Provenance spec (https://slsa.dev/spec/draft/build-provenance), in-toto and SLSA (https://slsa.dev/blog/2023/05/in-toto-and-slsa)
- OpenSSF Scorecard (https://openssf.org/projects/scorecard/), scorecard.dev (https://scorecard.dev/)

---
Research completed: 2026-09-15
Ready for roadmap: yes
