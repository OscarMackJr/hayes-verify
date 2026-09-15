# Feature Research: External Repository Assessment Transactions & Result Packages

**Domain:** Governed, fail-closed security/compliance assessment of an external code repository —
target pinning, scope declaration, evidence provenance, per-control results, replayable run
manifests. Comparable prior art: NIST OSCAL (assessment-plan / assessment-results / POA&M), SARIF
(static-analysis result interchange), in-toto attestations + SLSA provenance, OpenSSF Scorecard's
check model, and general audit-evidence practice (financial/SOC-2 style: sufficiency, reliability,
traceability of evidence to conclusion).

**Researched:** 2026-09-15
**Confidence:** HIGH for structural/behavioral patterns (all four reference formats are published,
versioned specifications with stable public documentation); MEDIUM for which exact fields DEMO-1A
should adopt verbatim vs. adapt, since that is a contract-design decision for the milestone's first
phase, not something an established format can settle by itself.

## Feature Landscape

### Table Stakes (Users Expect These)

These are non-negotiable for DEMO-1A's contracts-first phase. Every row below is checked against
the core value: **a missing target identity, authority, evidence, binding, or authorization must
produce a governed stop, never an inferred PASS or FAIL.**

| Feature | Why Expected | Complexity | Notes |
|---------|--------------|------------|-------|
| **Immutable target identity pinned to an exact commit SHA** | Every reference format pins identity before doing anything else: OSCAL's assessment-subject `include-subjects` resolves to a specific component/inventory-item UUID, in-toto's `subject[].digest` is a content hash, SLSA provenance's subject is the built artifact's digest, not a mutable ref. A moving `main` branch makes every downstream claim non-replayable. | LOW | DEMO-0's `TGT-CRIT-03` ("immutable retrievable revision") already names this criterion; DEMO-1A's target contract operationalizes it. No live resolution in this milestone — fixtures carry a pre-recorded SHA. |
| **Explicit scope/profile declaration, separate from and prior to results** | OSCAL splits Assessment Plan (what will be assessed, over what subjects/objectives) from Assessment Results (what was found) as two distinct, separately-dated documents; SARIF's `tool.driver.rules[]` declares the full rule catalog whether or not each rule fired; Scorecard's fixed check list is documented independently of any run. Declaring scope *before* execution is what makes "every control accounted for" checkable rather than asserted. | LOW–MEDIUM | This is exactly DEMO-1A's "supported-control profile" deliverable — a bounded, human-approved subset of the 80 EMS controls, derived from DEMO-0's eligibility conditions. |
| **A four-or-more-way result vocabulary that distinguishes "did not evaluate" from "evaluated and failed"** | SARIF's `kind` enum is `pass / fail / notApplicable / review / open / informational`; OSCAL findings carry `target.status.state` (`satisfied` / `not-satisfied`) *plus* a separate observation `relevant-evidence` and can reference open/unmapped conditions; Scorecard's per-check `score` includes a reserved **-1 = inconclusive**, explicitly excluded from the aggregate rather than treated as a failing 0. Collapsing "inapplicable," "no evidence," "conflicting evidence," and "genuinely failed" into one boolean is the single most common way these systems silently produce a false PASS or false FAIL. | LOW | Maps directly onto the milestone's own vocabulary: `UNSUPPORTED`, `HUMAN_REVIEW`, and (from DEMO-0) the nine-state `machine_support_state` set. DEMO-1A's per-control result state machine must keep these states distinct in the schema, not just in prose. |
| **Per-result evidence references, not inline evidence dumps** | SARIF results carry `locations[]` and can reference `relatedLocations`; OSCAL observations carry `relevant-evidence[].href` pointing at retained evidence, not the evidence itself; in-toto attestations are *about* an artifact digest, never the artifact. The result record and the evidence record are separate, linked objects. | LOW–MEDIUM | DEMO-1A's evidence records already have a home: `provenance.py:build_provenance` and the existing `contracts.py:ContractBundle` pattern. Per-control results should cite evidence-record IDs, not embed raw collector output. |
| **Provenance on every evidence record: source, method, and timestamp** | in-toto/SLSA provenance is the canonical worked example — `builder`, `invocation`, `materials`, each digest-bound — precisely so a *consumer* can independently judge trust rather than take the producer's word. OSCAL's assessment-assets model records which tool/actor produced each observation. Audit-evidence practice (SOC-2/financial) calls this the reliability test: evidence is only as good as its documented source. | LOW | Directly reuses `provenance.py` (`git_commit_sha`, `build_provenance`) and DEMO-0's provenance-citation discipline (`CITED_SOURCE_PATHS`, `authority_admitted` flags) already established across `demo0_*` modules. |
| **Machine-readable rationale attached to every per-control result, not just a verdict** | OSCAL findings link to `related-observations` and can carry `description`/`remarks`; SARIF results carry a `message` object required on every result regardless of `kind`. A verdict with no cited reasoning is unauditable and is exactly the "prose asserting a control" failure mode this repository's own CLAUDE.md names as its worst historical bug class. | LOW–MEDIUM | This is EMS-side "evaluator rationale," explicitly named in the charter. It should cite which of the ten DEMO-0 eligibility conditions and which evidence records drove the verdict — not free text. |
| **A distinct, named state for "evidence authority itself is missing or in conflict," separate from "control failed"** | OSCAL's Plan-of-Action-and-Milestones (POA&M) model exists specifically to record open items that are *not* findings against the subject — they are gaps in the assessment's own ability to conclude. DEMO-0 condition 3 (`EVIDENCE_AUTHORITY_SOURCES_DISAGREE`) and condition 5 (evidence-authority-not-demonstrated) are this repository's own instances of the same class. | LOW | Already modeled in DEMO-0's ten-condition eligibility map; DEMO-1A's per-control result schema must carry these as first-class outcome states, not as an evaluator internal error. |
| **A human-review outcome state that is a terminal machine result, not a crash** | SARIF's `review` kind and OSCAL's manual-assessment-method observations both model "a human must look at this" as a normal, expected terminal state of automated assessment — not an exception path. | LOW | Directly required by the charter: "Controls without authority resolve UNSUPPORTED or HUMAN_REVIEW." Must be reachable and testable as a normal control-result value, with its own fixture. |
| **A replayable run manifest binding inputs → tool version → outputs deterministically** | SARIF's `run.originalUriBaseIds`, `tool.driver.version`, and `invocations[]` together let a reader reproduce *which* rules, *which* tool build, *which* input set produced a given SARIF log. OSCAL assessment-results carries `import-ap` + a `results[].start`/`end` + `local-definitions` so a result set is traceable to the plan that authorized it. DEMO-0 already does this for itself (`hayes_verify_commit`, `spec_source.sha256`, dirty-path counts). | MEDIUM | This is the charter's "one stable orchestration entry point with... deterministic replay." Depends on `orchestration.py` and the existing DEMO-0 pattern of pinning commit + source hash + heading lines in every generated artifact. |
| **Known-limitations / caveats section in the result package, distinct from findings** | OSCAL's `remarks` and Scorecard's public "limitations" documentation (e.g., static analysis cannot see runtime behavior) both separate "what we found" from "what this method cannot see." Silently omitting this is how audiences over-read automated results as more complete than they are. | LOW | Directly named in the charter ("known limitations"). Cheap to build; expensive to omit credibly. |
| **A run/package identity distinct from the target identity** | Both OSCAL (assessment-results UUID vs. subject UUID) and SARIF (`run.automationDetails.id` vs. `result.locations`) separate "the thing we assessed" from "this particular act of assessing it," because the same target can be assessed more than once and the two runs must be distinguishable and comparable. | LOW | Needed for DEMO-1B's later live run to be distinguishable from any DEMO-1A fixture rehearsal of the same target — even though DEMO-1A never runs live. |

### Differentiators (Competitive Advantage)

Not required by any single reference format, but they are where DEMO-1A's fail-closed core value
can genuinely exceed common practice in this space (most of the compared formats are honest about
gaps but do not *enforce* refusal at the schema/engine level the way this project's own governance
history requires).

| Feature | Value Proposition | Complexity | Notes |
|---------|-------------------|------------|-------|
| **EMS-side authority gaps become machine-written requests to EMS governance, never silently defaulted** | No reference format in this survey does this — SARIF/Scorecard/OSCAL all assume the rule catalog and applicability logic are already authoritative before a run starts. DEMO-1A's "authority gap → written request, never Hayes-set" is a genuine differentiator directly addressing this repository's own DEMO-0 finding (conditions 2, 4, 6–10 unmet for all 80 controls because authority itself is missing). | MEDIUM | Depends on DEMO-0's ten-condition eligibility map and the `demo0_control_support_matrix.json` per-control condition breakdown as direct input. |
| **A schema-enforced, test-provable impossibility of "PASS with no evidence record cited"** | OSCAL and SARIF allow (structurally) a `satisfied`/`pass` result with empty or absent evidence references — nothing in either spec forbids it. A structural constraint here (e.g., schema requires ≥1 evidence-record reference for any non-`UNSUPPORTED`/non-`HUMAN_REVIEW` state, enforced by a named test per CLAUDE.md's own rule) is stricter than either published standard and is this project's actual differentiator. | MEDIUM | This *is* the CLAUDE.md threat-model rule applied to the assessment-package schema itself — the schema must reject, not merely discourage, an unevidenced PASS. Needs a negative-control test analogous to the ones already used across `demo0_*` and `portfolio_certification_gate.py`. |
| **Bounded, human-approved control profile as a first-phase contract artifact, not a run-time computed list** | Scorecard's check list is fixed by the tool release; OSCAL's assessment-plan *can* be dynamically generated but rarely is reviewed as its own gated artifact before any evidence collection begins. Making profile approval a blocking, dated, human-attributed step — before any collector runs — is stronger governance than typical CI-embedded scanners provide. | LOW–MEDIUM | Directly the charter's "Contracts first" ruling; reuses the DEMO-0 "propose bounded candidate, developer approves" pattern already exercised once (Question 3 of the start rulings). |
| **Deterministic replay proven by test, not merely claimed** | Several reference formats assert determinism informally in prose (tool documentation) without a runnable proof obligation. This repository's own history (CLAUDE.md's founding incident) is that prose-asserted determinism without a named test is exactly the failure class that shipped and went undetected. A named replay test (same fixture inputs → byte-identical or semantically-equivalent package) is a differentiator over typical practice, and is already this project's standing convention (DEMO-0's "repeated runs over unchanged inputs semantically equivalent" test). | MEDIUM | Reuses the pattern from Phase 15/19 DEMO-0 tests; extends it to the new assessment-package artifact. |

### Anti-Features (Commonly Requested, Often Problematic)

| Feature | Why Requested | Why Problematic | Alternative |
|---------|---------------|------------------|-------------|
| **Inferring UNSUPPORTED controls as silently PASS ("no applicable rule = compliant")** | Looks like it reduces noise in the result package; SARIF viewers often default to hiding `notApplicable`/absent-baseline results, which nudges toward this reading. | Directly violates the core value: a control that could not be evaluated is not evidence of compliance. This is precisely the class of bug the DEMO-0 spec's "do not fabricate missing information to avoid BLOCKED" clause and the charter's "unsupported-control inference" exclusion both forbid. | Keep `UNSUPPORTED` as a loud, counted, first-class terminal state in every summary rollup — never drop it from totals the way a viewer's default filter would. |
| **A single aggregate score or letter grade for the whole assessment** | OpenSSF Scorecard's headline 0–10 score is popular and easy to communicate; a developer/reviewer audience will ask for "one number." | An aggregate necessarily blends `UNSUPPORTED`/`HUMAN_REVIEW`/genuine-fail into one axis, which is exactly the collapsing the table-stakes row above warns against — and Scorecard's own docs concede -1 (inconclusive) checks are deliberately *excluded* from the aggregate for this reason, i.e., even Scorecard doesn't trust its own single number to represent inconclusive results. Charter also excludes "compliance certification." | Per-control state table with named counts per state (as DEMO-0's own summary already does: "0 of 80 demo-eligible," not a percentage). No blended score. |
| **Evidence promotion / caching results forward into a later live run** | Efficiency temptation: fixture-derived evidence "looks the same" as what a live run would produce, so reusing it across DEMO-1A → DEMO-1B seems to save a redundant collection pass. | Charter explicitly excludes "evidence promotion." Fixture evidence has no real acquisition timestamp/provenance chain a live run's evidence would carry, so promoting it would silently launder provenance. | Fixture evidence stays fixture-scoped; DEMO-1B collects fresh, freshly-provenanced evidence even against the same target/SHA if reused later. |
| **Auto-resolving `HUMAN_REVIEW` states when the agent is "fairly confident"** | Under time pressure, an agent (or a future engineer) is tempted to write a plausible-sounding resolution rather than leave a control open. | This is the exact CLAUDE.md-documented incident class (T-1-07: an agent auto-approved a blocking checkpoint with an invented ruling). Never satisfiable by agent-authored text — only a real human ruling can close a `HUMAN_REVIEW` state. | Leave `HUMAN_REVIEW` open in the package; the certification package presented at the review gate lists these explicitly as unresolved, exactly as the charter requires. |
| **Best-effort live acquisition "just to validate the pipeline" during DEMO-1A** | Tempting because it would give higher-fidelity evidence than fixtures and "prove the plumbing really works" before the human gate. | Explicitly out of scope for this milestone (CLAUDE.md § Scope; PROJECT.md's DEMO-1A bounds: "no live GitHub acquisition... in any phase of this milestone"). No authorization exists; `AA4-BLUTO-ONE-RUN-002` is expired and does not transfer. | Prove the pipeline entirely on recorded fixture repositories and recorded platform responses; defer any live behavior to DEMO-1B, opened only after the gate. |
| **Treating the non-normative September roadmap's named repositories (Telerik/PBCONNECT/Hometown/Bluto) as pre-vetted target candidates for fixtures** | They already appear repeatedly in prior project material and have some prior criteria analysis (`demo_0_external_target_criteria.json`), so reusing their names as illustrative fixture repository names feels convenient. | DEMO-0's own target-criteria artifact records all four explicitly as `not_authorized_by_roadmap_mention`; naming or "verifying" any of them is out of scope for both this milestone and this research task's own hard constraints. | Use synthetic/anonymized fixture repository names with no relationship to any roadmap-mentioned candidate. |

## Feature Dependencies

```
Target contract (identity + SHA pin)
    └──requires──> demo0_git_reader.py-style read-only Git object resolution pattern
                       └──requires──> the six-verb git allowlist test convention (test_the_allowlist_is_exactly_the_six_declared_verbs)

Supported-control profile contract
    └──requires──> Target contract               (profile scoping references a classified target)
    └──requires──> DEMO-0 control_support_matrix.json  (ten-condition eligibility per control; input to the bounded candidate set)
    └──requires──> EMS authority pin              (same pinned-commit discipline DEMO-0 established for registry/control_catalog.yaml)

Assessment-package contract
    └──requires──> Target contract
    └──requires──> Supported-control profile contract
    └──requires──> provenance.py:build_provenance  (evidence-record provenance shape)
    └──requires──> contracts.py:ContractBundle pattern (existing contract-freeze/hash convention)

Deterministic collector/evaluator execution over the profile
    └──requires──> Assessment-package contract     (defines what a per-control result record must contain)
    └──requires──> Supported-control profile contract  (defines what set of controls to run)
    └──requires──> orchestration.py                (existing single-entry-point pattern)

Fail-closed handling (missing/unsupported/conflicting/insufficient evidence)
    └──requires──> Assessment-package contract's result-state vocabulary (UNSUPPORTED / HUMAN_REVIEW / etc. must exist as schema states before any evaluator can emit them)

Certification package for the human review gate
    └──requires──> Assessment-package contract
    └──requires──> Deterministic collector/evaluator execution (a completed fixture run to certify)
    └──requires──> Known-limitations section       (charter-named component of the package)

DEMO-1B (v4.1, not opened) ──enhances──> Assessment-package contract
    (same contract, live evidence instead of fixture evidence; not itself a DEMO-1A dependency)

"Single aggregate score" (anti-feature) ──conflicts──> per-control state table (table stakes)
"Evidence promotion" (anti-feature) ──conflicts──> fixture-only scope boundary (CLAUDE.md § Scope)
```

### Dependency Notes

- **Contracts-first ordering is load-bearing, not stylistic.** The developer's own ruling
  (Question 4, `v4.0-MILESTONE-START-RULINGS.md`) requires the target, profile, and
  assessment-package contracts to be written and stopped-for-review *before* any implementation
  phase. The dependency graph above reflects that: every executable feature (collectors, evaluators,
  fail-closed handling) depends on a contract, never the reverse.
- **The supported-control profile is the single highest-leverage dependency.** Every other feature
  — evidence collection, per-control evaluation, fail-closed handling, the certification package —
  is scoped by it. Getting its "bounded candidate, EMS asks, never Hayes-set" behavior right in the
  contract phase avoids rework in every phase after it.
- **Fixture-only scope is a hard boundary, not a soft preference**, and several anti-features above
  exist specifically because they would each, in a small and locally-reasonable step, cross it.

## MVP Definition

### Launch With (v4.0 / DEMO-1A)

Minimum viable product — what DEMO-1A must deliver to reach the human review gate honestly.

- [ ] Target contract: repository identity bound to an exact commit SHA, immutable, fixture-resolvable — table stakes, blocks everything else
- [ ] Supported-control profile contract: bounded candidate set from the ten DEMO-0 conditions, proposed for developer approval, EMS gaps as written requests — charter-named, table stakes
- [ ] Assessment-package contract: run manifest, target/authority bindings, evidence records with provenance, per-control results with rationale, unresolved/human-review conditions, known limitations — table stakes, the charter's explicit list
- [ ] A result-state vocabulary that keeps UNSUPPORTED, HUMAN_REVIEW, and evaluated-fail structurally distinct, with a schema-level (not prose-level) constraint against an unevidenced PASS — table stakes + the project's own differentiator
- [ ] Deterministic collector/evaluator execution over fixture repositories and recorded platform responses only — table stakes, charter-named
- [ ] One orchestration entry point, JSON output, replay proven by a named determinism test — table stakes, charter-named
- [ ] Certification package prepared for, but not decided by, the human review gate — table stakes, charter-named; must not contain any agent-authored ruling

### Add After Validation (v4.1 / DEMO-1B — not opened by this milestone)

- [ ] Live, read-only GitHub API acquisition against the developer-named target — trigger: developer names target, SHA, owner approval, and issues single-use authorization at the gate
- [ ] Local, non-promoted live assessment package — trigger: same gate event
- [ ] DEMO-1 acceptance certification — trigger: developer's ruling on the DEMO-1B run package

### Future Consideration (beyond v4.1)

- [ ] Any UI over the assessment package — excluded by charter
- [ ] Evidence promotion across runs — excluded by charter
- [ ] Unsupported-control inference — excluded by charter
- [ ] Compliance certification (a conclusion about the target, as opposed to certification of the run package itself) — excluded by charter

## Feature Prioritization Matrix

| Feature | User Value | Implementation Cost | Priority |
|---------|------------|---------------------|----------|
| Target contract (SHA-pinned identity) | HIGH | LOW | P1 |
| Supported-control profile contract | HIGH | MEDIUM | P1 |
| Assessment-package contract | HIGH | MEDIUM | P1 |
| Distinct-state result vocabulary + schema-enforced no-unevidenced-PASS | HIGH | MEDIUM | P1 |
| Deterministic collector/evaluator execution over fixtures | HIGH | MEDIUM | P1 |
| One orchestration entry point + replay test | HIGH | MEDIUM | P1 |
| EMS-authority-gap-as-written-request mechanism | MEDIUM–HIGH | MEDIUM | P1 (charter-named, not deferrable) |
| Certification package for the review gate | HIGH | LOW–MEDIUM | P1 |
| Known-limitations section | MEDIUM | LOW | P1 (cheap, charter-named) |
| Aggregate score / grade | LOW (anti-feature) | LOW | P3 — do not build |
| Evidence promotion across runs | LOW (anti-feature, excluded) | MEDIUM | P3 — do not build |

**Priority key:** P1 = must have for DEMO-1A's gate; P2 = none identified for this MVP-only
milestone (DEMO-1B items are gate-triggered, not backlog); P3 = explicitly excluded, listed only to
prevent re-adding.

## Reference-Format Comparison

| Behavior | OSCAL (AP/AR) | SARIF | in-toto/SLSA | OpenSSF Scorecard | DEMO-1A's approach |
|---|---|---|---|---|---|
| Target pinning | Subject UUID + component inventory | `physicalLocation` (file), not repo-level identity | `subject[].digest` (content-hash) | Repo + commit at scan time, not contractually pinned | Immutable target contract, SHA-pinned, fixture-resolved |
| Scope declared before results | Yes — separate Assessment Plan document | Yes — full rule catalog in `tool.driver.rules[]` | N/A (attests one build, not a scope) | Yes — fixed check list per release | Yes — profile contract, human-approved, before any collector runs |
| Not-applicable / unsupported state | Implicit via absence from Assessment Plan scope, or POA&M | Explicit `notApplicable` kind | N/A | Explicit `-1` inconclusive, excluded from aggregate | Explicit `UNSUPPORTED`, counted, never dropped from rollups |
| Human-review state | Manual assessment method on an observation | `review` kind | N/A | N/A (fully automated) | Explicit `HUMAN_REVIEW`, never agent-resolvable |
| Evidence provenance | Assessment-assets model (tool/actor) | `physicalLocation`/`relatedLocations`, weak on collection method | Full: builder, invocation, materials, digests | Documented per-check methodology, not per-run provenance record | Reuses `provenance.py` shape; per-evidence-record source+method+timestamp |
| Replay determinism | Asserted by convention, not schema-enforced | Tool-version pinned in `invocations[]`; determinism not spec-enforced | Provenance is itself the replay proof | Not deterministic run-to-run (network-dependent) by design | Enforced by a named test, per this repo's own convention |
| Aggregate score | No single score (POA&M + findings) | No | No (attestation, not a score) | Yes — single 0–10, explicit anti-pattern per this project | Rejected — per-control state table only |

## Sources

- [OSCAL Assessment Results Model v1.1.2 JSON Reference](https://pages.nist.gov/OSCAL-Reference/models/v1.1.2/assessment-results/json-definitions/) — HIGH confidence (primary NIST spec)
- [OSCAL Assessment Plan Model v1.1.2 JSON Reference](https://pages.nist.gov/OSCAL-Reference/models/v1.1.2/assessment-plan/json-definitions/) — HIGH confidence (primary NIST spec)
- [OSCAL assessment-results concept page](https://pages.nist.gov/OSCAL/learn/concepts/layer/assessment/assessment-results) — HIGH confidence
- [SARIF tutorials — Displaying results in a viewer (result.kind, baselineState, suppressions)](https://github.com/microsoft/sarif-tutorials/blob/main/docs/Displaying-results-in-a-viewer.md) — HIGH confidence (maintained by the SARIF SDK team)
- [SLSA — Build Provenance spec](https://slsa.dev/spec/draft/build-provenance) — HIGH confidence (primary SLSA spec)
- [SLSA — in-toto and SLSA](https://slsa.dev/blog/2023/05/in-toto-and-slsa) — HIGH confidence (primary SLSA blog)
- [SLSA Provenance v0.2 reference (subject/materials/builder)](https://marklodato.github.io/slsa/provenance/v0.2) — MEDIUM confidence (mirror of an earlier spec version, structurally stable across versions)
- [OpenSSF Scorecard project page](https://openssf.org/projects/scorecard/) and [scorecard.dev](https://scorecard.dev/) — HIGH confidence (primary OpenSSF sources)
- `C:\temp\standars\hayes-verify\generated\demo\demo_0_external_target_criteria.json` — HIGH confidence (this repository's own committed artifact)
- `C:\temp\standars\hayes-verify\.planning\v4.0-MILESTONE-START-RULINGS.md` — HIGH confidence (verbatim developer rulings, this repository)
- `C:\temp\standars\hayes-verify\.planning\PROJECT.md` — HIGH confidence (this repository's own project record)
- `C:\temp\standars\hayes-verify\CLAUDE.md` — HIGH confidence (this repository's own governing instructions)
- `src/hayes_verify/contracts.py`, `src/hayes_verify/provenance.py`, `src/hayes_verify/orchestration.py` (inspected via AST/listing, read-only) — HIGH confidence (existing repository code, names verified by inspection, not assumed)

---
*Feature research for: External Repository Assessment Transactions & Result Packages (v4.0 DEMO-1A)*
*Researched: 2026-09-15*
