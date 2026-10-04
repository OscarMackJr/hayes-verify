# Feature Landscape -- v5.0 DEMO-2+3 (Reusable Acquisition and Supported Control Execution)

**Domain:** Fixture-only, per-control end-to-end evaluation of the approved 21-control profile, plus acquisition
for four evidence classes (service, organizational, application, EMS), ending at a blocking gate with a prepared
run-authorization request. Not a product feature space.
**Researched:** 2026-10-03
**Confidence:** MEDIUM overall. HIGH on what the source consumes today (read directly from this tree). MEDIUM on
the per-control evidence proposals (inferred from control names and existing rule files; the EMS normative text
is in `../ems`, which this research may not read). LOW on any statement about what a control "requires" beyond
its catalog `control_name`.

## Labelling rule for this whole file

Every per-control evidence mapping, predicate, required-slot list and pass criterion below is a **Hayes proposal
for developer review**. None is EMS authority. Hayes sets no EMS value (`AUTHORITY.md`; start ruling Q5).
Control names come from `registry/wave2d_evaluator_registry_v1_5.json` (candidate-frozen, not published) and
`generated/demo/demo_0_control_support_matrix.json`; they are catalog labels, not statements of intent.

## Reading note for the roadmapper (read before the tables)

Five measured facts bound what v5.0 can honestly claim. Each is read from source, not inferred.

1. **W1 caps every live outcome regardless of anything v5.0 builds.** All 21 controls refuse at
   `_entry_refusal` position 4, `EMS_NOT_APPLICABLE_RULE_ABSENT`
   (`docs/demo1b/DEMO_1B_W1_DIAGNOSIS.md`; acceptance packet: 21 UNSUPPORTED, each with
   `APPLICABILITY_UNRESOLVED`, `EMS_NOT_APPLICABLE_RULE_ABSENT`, `EVALUATOR_NOT_INVOKED`).
   `evaluate_control` (`demo1a_control_evaluators.py`) only reaches a per-control evaluator when applicability is
   `RESOLVED_APPLICABLE`. Q5 keeps applicability UNRESOLVED. So after v5.0 a live run would still read
   21 UNSUPPORTED / `APPLICABILITY_UNRESOLVED`, unless EMS publishes `not_applicable_rule` and the target's eight
   classification inputs (production, internet_exposed, contains_customer_data, ai_enabled, owner, tier,
   service_criticality, data_classification) are supplied. The target contract cannot carry those inputs
   (`additionalProperties: false`; D22-07, D23-20). **Consequence:** v5.0's "machine-evaluable" can only mean
   "evaluable on fixtures given a *fixture-supplied* applicability record". The measured count must therefore be
   reported as two numbers, never one: *fixture-evaluable* (reaches PASS/FAIL/HUMAN_REVIEW given fixture
   applicability) and *live-reachable under current EMS authority* (0, while W1 stands). The run request at the
   closing gate must pre-register the second number and say a run would very likely reproduce 21 UNSUPPORTED.
   (Agent inference, for the developer's ruling at the gate; the gate decision is the developer's.)

2. **No per-control pass criterion exists anywhere.** `demo1a_control_evaluators.py` docstring: a clean bundle
   emits UNSUPPORTED under `EVALUATION_CRITERION_UNDECLARED`. The evaluators check evidence-record count and
   consistency (missing / conflicting / insufficient), never content. This is the largest missing piece, and it is
   per-control evidence design, not evaluator plumbing.

3. **`EVIDENCE_MINIMUM_RECORD_COUNT = 2` is a Hayes-owned policy (OQ2), applied uniformly.** A uniform record count
   is not a per-control requirement. Reusing it as "support" would be an invented support count (anti-feature
   below). Replace with per-control declared required slots (Hayes proposal).

4. **Collection is per evidence class, not per control** (`demo1a_control_collectors.py` "Stated limit"). The 15
   repository-class controls receive an identical shared bundle. The live providers (`demo1b_live_*`) fetch only
   commit -> tree -> blob and repository metadata, through a transport whose path allowlist
   (`demo1b_github_transport._path_is_ruled`) admits exactly four URL patterns (`/repos/{o}/{r}`, `/commits/{sha}`,
   `/git/trees/{sha}?recursive=1`, `/git/blobs/{sha}`) and is hard-bound to the RiskMVP owner/name. Any new
   endpoint (branch protection, alerts, SBOM, community profile) is a new allowlist entry and, for a live run, a
   new authorization item.

5. **Existing evaluator-family rules are artifact-presence heuristics.** `registry/repository_filesystem_rules.json`
   states for CTRL-011 "proves CODEOWNERS artifact presence only". CTRL-042 (IaC scanning) and CTRL-075
   (Continuous Compliance Scan) in `dependency_supply_chain_rules.json` share one `workflow_regex_any` check for
   Dependabot/Snyk/Trivy/pip-audit names. CTRL-052 is a markdown/yaml regex for "AI-assisted". Adopting these as
   PASS would be the DEMO-3 exit-criterion violation ("Artifact presence is not treated as operating
   effectiveness or compliance"). Also: `src/hayes_verify/evaluator_families/*`, `registry/*_rules.json` and
   `wave2d_evaluator_registry_v1_8.json` are **untracked** in this protected tree (condition 5 recorded
   `EVALUATOR_FAMILY_MODULE_ABSENT` / `EVALUATOR_CODE_NOT_ADMITTED`; v1_5 header says 3 IMPLEMENTED, rows say 24).
   They cannot be cited as published authority and must not be edited. Reuse means copy-with-provenance into new
   `demo2_*`/`demo3_*` modules, the same discipline v4.0 used for `origin/main`.

6. **A W1 request already exists.** `docs/demo1a/DEMO_1A_EMS_AUTHORITY_REQUESTS.md` carries `EMSREQ-APPLIC-RULES`
   (80 rows, including all 21), plus four siblings (`SCOPE-EVIDENCE`, `CONTROL-VERSION`, `CATALOG-STATUS`,
   `CATALOG-LINEAGE`), at the confirmed pin. v5.0's "formal W1 request" is therefore a scoped, re-pinned,
   self-contained filing (21 controls, with the v4.1 measurement as evidence), not a from-scratch discovery. Whether
   and how it is transmitted is the developer's act, not Hayes's.

## Per-control evaluation path (21 controls)

Columns: **Evidence that would defend it** (Hayes proposal); **Exists** (collector/evaluator family already in tree,
note most are untracked/candidate); **Missing**; **Honestly UNSUPPORTED when**. "Config-state" = a platform
setting observed as set; it is *not* a claim the control operates effectively.

### Repository class (15 controls)

| Control | Name | Evidence that would defend it (proposal) | Exists | Missing | Honestly UNSUPPORTED when |
|---|---|---|---|---|---|
| 009 | Branch Protection Required | Protection settings for the pinned default branch (enabled, required checks, enforce-admins) | `github_branch_policy` family (untracked); shared 4-file bundle (irrelevant) | Branch-protection endpoint acquisition (new allowlist entry, Administration:read); per-control predicate; ruled criterion | Endpoint 403/404 (404 is ambiguous: unprotected vs no permission) is a read error, never FAIL; criterion unruled |
| 010 | Pull Request Review | Required-review count / dismiss-stale from the same protection response | `github_branch_policy` (pilot spec `ctrl010_pilot_spec.json`) | Same acquisition as 009; threshold for "required" is an EMS/developer value, not Hayes's | Threshold unruled; response lacks `required_pull_request_reviews` |
| 011 | CODEOWNERS Enforcement | CODEOWNERS blob at pinned SHA (presence) plus branch-protection `require_code_owner_reviews` (enforcement) | `repository_filesystem` rule (presence only, by its own note); live blob reader | Join of the two facts; enforcement leg depends on 009/010 acquisition | Presence alone: bound to "artifact observed", never PASS-as-enforced |
| 012 | Signed Commits | Branch protection `required_signatures`, or `commit.verification.verified` on the pinned commit | `github_branch_policy` rule `required_signatures.enabled` | Acquisition; a single commit's verification is a sample, not a policy | Only the pinned commit sampled and policy field unreadable |
| 013 | Protected Release Tags | Tag rulesets (legacy tag-protection endpoint deprecated) | `github_branch_policy` rule (`v*`, `release-*`, `prod-*` patterns) | Rulesets acquisition; permission unconfirmed (v4.1 research: Unknown); the tag patterns are a Hayes guess | Rulesets unreadable at token scope; no declared tag pattern |
| 014 | Mandatory Issue Linkage | PR-to-issue linkage over a PR sample (GraphQL `closingIssuesReferences`) or required status check | `github_workflow_ci` regex over workflow text | REST has no single endpoint; any sample size is a Hayes choice | A workflow regex hit is presence only; sample size undeclared |
| 015 | Repository Template Compliance | `is_template` / template repository, or a declared template file set | `repository_filesystem` rule (README/SECURITY presence) | Meaning of "template compliance" is undefined in tree; the rule is not obviously the control | Template definition not supplied by EMS: UNSUPPORTED/AUTHORITY_GAP, do not infer |
| 017 | Secure Coding Standard | Standard document at a declared path and/or code-scanning default-setup state | `repository_filesystem` glob rule (document presence) | What qualifies as a "standard" is a content judgement | Document presence; content adequacy is HUMAN_REVIEW_REQUIRED territory |
| 018 | Secret Scanning | `security_and_analysis.secret_scanning.status` from the repo metadata already fetched | `ctrl018_pilot_spec.json`; `github_security_configuration` family; repo-metadata record already built live | Field extraction; absent `security_and_analysis` block (known: `PLATFORM_ALERT_FLAG_MAY_BE_ABSENT`) must be a stop, not FAIL | Block absent (token cannot see it): unreadable, not "disabled" |
| 019 | Dependency Vulnerability Scanning | Vulnerability-alerts enablement (`/vulnerability-alerts`) or Dependabot config blob | `dependency_supply_chain` regex rule | Enablement acquisition; alert *counts* must not be used as a pass signal | Only a config-file regex hit |
| 020 | License Compliance | `GET /license` (SPDX id) | `repository_filesystem` rule (LICENSE file presence) | License *compliance* (compatibility with dependencies) is not derivable; only "a license is declared" | Always bounded to "license declared"; compliance claim unsupported |
| 021 | SBOM Generation | Dependency-graph SBOM endpoint or an SBOM artifact blob | `repository_filesystem` glob rule (`*sbom*`, `*cyclonedx*`) | Acquisition; endpoint returns graph-derived SBOM that exists for any repo with a manifest, which is weaker than "the project generates an SBOM" | A GitHub-generated SBOM is not project SBOM generation: do not equate |
| 033 | Reproducible Builds | Independent rebuild + artifact hash comparison (needs execution) | `github_workflow_ci` regex (lockfile/`npm ci`) | Rebuild is outside read-only, fixture-only scope; a lockfile hit is presence | **Honestly UNSUPPORTED by design** unless a ruled narrower claim ("lockfile-pinned install observed") is accepted |
| 039 | Release Approval Workflow | Environments with required reviewers / deployment protection rules, plus release workflow text | `github_workflow_ci` regex (release...approval) | Environments acquisition (permission label partial); regex over text is presence | Environment endpoint unreadable; regex only |
| 079 | Repository Health Review | Community-profile endpoint (health files) | `repository_filesystem` rule (README/SECURITY presence) | "Review" implies a human/periodic act; file presence is not a review | **Presence only; the word Review needs a ruled interpretation**, else HUMAN_REVIEW_REQUIRED |

### Platform class (2 controls)

| Control | Name | Evidence (proposal) | Exists | Missing | Honestly UNSUPPORTED when |
|---|---|---|---|---|---|
| 022 | Security Advisory Monitoring | Vulnerability alerts enabled + Dependabot security updates enabled (`security_and_analysis`, `/vulnerability-alerts`) | `github_security_monitoring` rule (two checks); live platform provider reads repo metadata only (EV-1001) | Second signal (alerts enablement) not acquired; *monitoring* effectiveness (alerts triaged) not observable | Metadata block absent; any claim that alerts are acted on |
| 042 | IaC Security Scanning | Workflow blobs naming an IaC scanner (checkov/tfsec/kics) or code-scanning alerts filtered by tool | Live provider already reads workflow blobs; `dependency_supply_chain` rule uses the SCA regex, which names no IaC tool | The existing rule is the wrong predicate for this control (shares CTRL-019/075's regex). Needs an IaC-specific proposal | Repository has no IaC at all: applicability, not PASS/FAIL, and W1 owns that |

### The four new classes -- one profile control each

None of these is obtainable from a read-only GitHub API; v4.1 recorded all four as "No". Acquisition here means a
**typed seam that ingests a supplied, digest-bound artifact with declared provenance** (the DEMO-2 "typed source
support", "unavailable-source representation" and "missing sources are not substituted" outputs). On fixtures the
supplied artifact is a recorded file; in any later live run it would be something the target owner or EMS provides.

| Class | Control | Name | Evidence (proposal) | Exists | Missing | Honestly UNSUPPORTED when |
|---|---|---|---|---|---|---|
| Service | 030 | Disaster Recovery Testing | A supplied DR-test record (date, scope, outcome, signer) bound by digest | `github_workflow_ci` regex "disaster recovery ... test" over workflows (presence of a word, not a test) | Service-class provider, record schema, freshness rule (a Hayes-chosen window is an invented value) | No supplied record; or record present but freshness/outcome criterion unruled |
| Organizational | 052 | AI Attribution | A supplied org policy statement or attribution manifest | `repository_filesystem` content regex ("ai-assisted"); EMS catalog says ORGANIZATION, scope registry says EMS (condition 3 FAILED, `EVIDENCE_AUTHORITY_SOURCES_DISAGREE`) | Org-class provider; resolution of the catalog/scope-registry disagreement is an EMS request (`EMSREQ-SCOPE-EVIDENCE`) | No supplied statement; evidence authority still in dispute (see anti-feature on remapping) |
| Application | 062 | Schema Version Control | A supplied schema/migration inventory with versions, or repository migration artifacts if EMS rules the class repository-sourced | `repository_filesystem` glob (`migrations/`, `schemas/`) | App-class provider; "controlled versioning" is not "a directory exists" | Directory glob only |
| EMS | 075 | Continuous Compliance Scan | A supplied record of EMS's own scan runs against the target | `dependency_supply_chain` SCA regex (unrelated to the control) | EMS-class provider; a record only EMS can issue, so Hayes cannot author even a fixture of it as if real | Always UNSUPPORTED live; fixture proves plumbing only |

Class stamping must follow the existing rule (Pitfall 4, T-30-39): each provider stamps its own class on every
record it builds, never infers it from the transport call.

## Table Stakes

Missing any of these and v5.0 does not meet its stated goal or its DEMO-3 exit criteria.

| Feature | Why expected | Complexity | Dependencies / notes |
|---|---|---|---|
| Suite-runtime maintenance phase first (deterministic split, counts add up, recorded as the contract; no production behavior change) | Q6; 1h54m against a 2h limit with tests still to be added. The memory record shows runs of 2h18m and 7h44m, so the margin is not safe | Med | Touches the governed full-suite contract; must not trip pinned lint (E501 carve-out gate), `.gitignore` (pinned population path), or basetemp walkers. Tests added later must fit the split's accounting |
| Per-control evidence design record: for each of 21, required evidence slots, source, predicate, and the explicit bound on what a positive result means. Labelled Hayes proposal | Q-summary "per-control evidence design"; replaces the uniform shared bundle | High | Depends on control names only; EMS text not readable. Consumed by collectors, evaluators and the support matrix. Needs a developer review step before it is treated as the profile's criteria |
| Per-control required-slot declaration replacing the uniform `EVIDENCE_MINIMUM_RECORD_COUNT = 2` | Removes an invented count; makes "insufficient" mean something per control | Med | Edits shared evaluator logic: subset verification hides mutation-kill regressions, so run the full evaluator/collector mutation set |
| Per-control collectors that request control-specific evidence, not the class-wide bundle | Finding 4; otherwise every control still gets identical records | High | `demo1a_control_collectors.py` import allowlist (only `demo1a_evidence_acquisition`) is pinned by tests; changes need the same allowlist tests extended. New modules preferred over editing |
| Evaluators that compare record *content* to a declared predicate and emit PASS / FAIL / HUMAN_REVIEW_REQUIRED / UNSUPPORTED with a reason chain | DEMO-3 exit: defensible end-to-end path; no bootstrap green | High | Needs the criterion ruling (below); outcomes limited to the six-token `CONTROL_OUTCOMES` |
| Result vocabulary that separates "configuration observed" from "control operates effectively" (e.g., rationale text and condition code, never a bare PASS for presence-only controls) | DEMO-3 exit: "Artifact presence is not operating effectiveness" | Med | For artifact-presence-only controls (011, 014, 017, 033, 039, 042, 079), PASS may be unreachable by design; route to HUMAN_REVIEW_REQUIRED or UNSUPPORTED. Whether such controls count as "supported" is for the developer |
| Acquisition seams for service, organizational, application and EMS classes on the existing seam shape (zero-argument callable, never-raise envelope, own-class stamping, digest, provenance), fixture-proven | Q3 (all four) | Med each, High combined | Extends `demo1a_evidence_acquisition` which today treats the four classes as "no seam, no refusal code of their own" (D24-06): that behavior is pinned and must change deliberately, with the old assertions updated by a ruled decision, not silently |
| Unavailable-source representation: absent / unreadable / stale supplied artifact is a named governed stop, not a missing-path that looks like FAIL | DEMO-2 exit: missing sources not substituted | Med | Mirrors `read_error` classification; a truncated read is never read as absence (TRANSPORT-05 pattern) |
| Adverse fixtures per control and per new class: positive, negative, missing, malformed, unsupported, tamper (DEMO-3 output list) | DEMO-3 outputs | High (21 x ~6) | Fixtures must carry real-shaped values, not shaped-to-fit synthetics (memory: Phase 32 cap of 31 chars vs real 33-36). Use recorded RiskMVP-shaped API responses only if they already exist as non-secret fixtures; do not print retained `evidence/` content |
| Fixture-supplied applicability records, marked as test inputs, so evaluators are reachable on fixtures | Without it nothing past position 4 is exercisable | Med | Must be structurally unable to enter a live path (named test) and must not read as an EMS value. This is the riskiest table-stakes item (see anti-features) |
| Measured, two-number support count: fixture-evaluable and live-reachable, with per-control reason codes for each non-supported control | Q-summary "actual count recorded"; DEMO-3 exit | Med | Computed by a script from the evaluation outputs, never typed; pre-register the expectation before the wave runs (memory: pre-register ground truth) |
| W1 request to EMS for `not_applicable_rule` (21 controls, pinned, with the 8 classification inputs noted as a Hayes-side contract fact), applicability left UNRESOLVED and disclosed | Q5 | Low-Med | Builds on `EMSREQ-APPLIC-RULES`. No success criterion may depend on EMS acting |
| Transport allowlist extension for the new read-only endpoints, GET-only, proven fixture-only with the netblock | Needed for any platform-API-backed control (009, 010, 012, 013, 018, 019, 021, 039, 079) | Med | `demo1b_github_transport` is pinned to exactly four patterns by tests and bound to RiskMVP owner/name. Extending it widens what a later authorization must name, so each added endpoint must appear in the run request |
| Closing blocking gate with a prepared run-authorization request | Q4 | Med | CLAUDE.md human-checkpoint rules: agent prepares, developer rules, never auto-approved. The request must state the pre-registered outcome (likely 21 UNSUPPORTED while W1 stands), the exact endpoints, credential scopes, and the new Scope amendment it would need |

## Differentiators

Valued, not required.

| Feature | Value | Complexity | Notes |
|---|---|---|---|
| Developer-ruled per-control criterion table (a blocking review of the evidence-design record, one ruling per control or group, verbatim recorded) | Turns Hayes proposals into criteria the developer owns, without Hayes inventing EMS values; the only honest route to a reachable PASS/FAIL | Med | A checkpoint:human-verify; an agent may prepare options only. A partial ruling closes only what it named |
| Two-tier outcome presentation: "configuration observed" vs "effectiveness unassessed" as an explicit field per result | Makes the artifact-presence bound machine-readable, not prose | Med | Schema change to the control result; check the frozen Phase 21 `control_result` shape first (extra fields may be refused) |
| Pre-registered per-control prediction table before the gate, compared mechanically afterwards (v4.1 pattern) | Credibility of the run request | Low-Med | Reuses the `DEMO_1B_W1_PREDICTION` pattern |
| Sensitivity run: re-evaluate the same recorded evidence with the fixture applicability flipped, to show which controls would move if EMS published rules | Quantifies what the W1 request is worth, without claiming it | Low-Med | Fixture-only; report must say it is not a prediction of EMS's rules |
| Per-record response digest / ETag provenance for platform API reads | Stronger traceability | Med | Schema change; v4.1 flagged it as optional |
| Support matrix by control x evidence class x source with reason codes (DEMO-3 output) | Legibility for the gate | Low | Generated from evaluation output |

## Anti-Features

| Anti-feature | Why avoid | Do instead |
|---|---|---|
| Artifact presence treated as effectiveness or compliance (a CODEOWNERS file, a Dependabot regex hit, a LICENSE file, `README.md` as "health review") | DEMO-3 exit criterion; Core Value | Bound the claim in the result; route to HUMAN_REVIEW_REQUIRED or UNSUPPORTED; test that a presence-only fixture cannot yield an unbounded PASS |
| Invented support counts: a target "N of 21 supported", a uniform minimum record count presented as support, or a count typed into a doc | DEMO-3 exit ("recorded, not invented"); v3.0 lesson that counts are outputs | Count from evaluation output by script; state both numbers; list the reason for every non-supported control |
| Hayes setting EMS values: authoring `not_applicable_rule`, target classification, evidence-authority class, per-control version, or EMS pass thresholds | `AUTHORITY.md`; Q5 | File requests; keep proposals labelled; leave unresolved states UNRESOLVED |
| Remapping a control to a different evidence class to make it acquirable (e.g., treating 052/062/030/075 as repository-sourced because a regex exists) | Resolves the catalog/scope-registry disagreement by Hayes fiat (condition 3 FAILED for these) | Keep the declared class; UNSUPPORTED until EMS rules |
| Fixture applicability records that resolve APPLICABLE and are reachable from the live path | Would make a real run look evaluable | Test-only marker, import-closure and negative-control tests proving the live entry rejects them |
| Letting a clean-but-contentless bundle reach PASS ("no condition fired") | Present behavior correctly refuses (`EVALUATION_CRITERION_UNDECLARED`) | Keep the refusal until a ruled criterion exists for that control |
| Authoring a "real-looking" EMS scan record (CTRL-075) or DR-test record (CTRL-030) as evidence | Fabricated evidence that only the owner/EMS can issue | Fixtures are marked FIXTURE and prove plumbing only; live outcome remains UNSUPPORTED |
| Rebuild-and-compare for CTRL-033 | Execution against the target; outside read-only/fixture scope | Honest UNSUPPORTED, or a ruled narrower claim |
| Freshness windows, sample sizes, tag patterns, review-count thresholds chosen by Hayes and presented as control semantics | Invented values | Present as proposal in the design record; require a ruling before they gate an outcome |
| Editing the untracked family modules / rules JSON / v1_8 registry in place, or citing them as published | Protected worktree; condition 5 findings; CLAUDE.md prohibits git undo | Copy-with-provenance into new files |
| Any live call, run, or credential use; a second-run authorization assumed; AA4/Bluto recovery | Scope; Q1, Q4 | Gate request only |
| Agent-authored ruling on the closing gate or on criteria | CLAUDE.md human checkpoints | Prepare, do not rule |

## Feature Dependencies

```
Suite-runtime split (first)  -> every later phase's test additions fit the 2h limit

Per-control evidence design (Hayes proposals)
   -> developer criterion ruling (differentiator; blocks any reachable PASS/FAIL)
   -> per-control required slots -> per-control collectors -> content-comparing evaluators
   -> adverse fixtures -> two-number support count -> support matrix -> gate packet

Transport allowlist extension -> platform/repository API-backed controls
   (009 010 011-enforcement 012 013 018 019 021 022 039 079)
   -> the endpoints named in the run request (and the Scope amendment it would need)

Four-class seams (service 030, organizational 052, application 062, EMS 075)
   -> unavailable-source representation -> evaluator paths for those four
   -> EMSREQ-SCOPE-EVIDENCE (052 disagreement) is an EMS request, not a blocker

Fixture applicability record (test-only) -> any evaluator reachability on fixtures
W1 request to EMS -> nothing downstream may depend on it (Q5)
All of the above -> closing blocking gate + run-authorization request
```

Existing code each item leans on: `demo1a_evidence_acquisition.py` (seams, envelope), `demo1a_control_collectors.py`
(binding table, allowlist), `demo1a_control_evaluators.py` (quality chain, applicability gate, frozen
`control_result`), `demo1a_applicability_resolution.py`, `demo1b_github_transport.py` and the two
`demo1b_live_*_evidence_provider.py` modules, `demo1a_assessment_package_writer.py`, and the approved profile
`docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json` (any change to the 21 or their classes is
profile-approval territory under the Phase 23 gate and must not be made here).

## MVP Recommendation

Prioritize:
1. Suite-runtime phase (Q6 ordering).
2. Per-control evidence design record, then the blocking developer ruling on criteria, before evaluators are built.
3. Per-control collectors and content-comparing evaluators, repository and platform classes first (15 + 2 = 17
   controls, where API or blob evidence is at least plausible), on fixtures with adverse cases.
4. Four-class seams with unavailable-source handling; expect all four to end UNSUPPORTED live and show only
   plumbing on fixtures.
5. W1 request filing, the two-number measured count, and the gate packet with a pre-registered outcome.

Defer: CTRL-033 rebuild, any freshness/threshold semantics until ruled, per-record ETag provenance, anything
needing a live call.

Realistic expectation to carry into REQUIREMENTS.md (agent inference, to be measured not asserted): of the 17
repository/platform controls, roughly the config-state ones (009, 010, 012, 013, 018, 019, 020, 021, 022) have a
defensible bounded path; 011, 014, 015, 017, 039, 042, 079 are presence-bound or definition-limited and likely
route to HUMAN_REVIEW_REQUIRED or UNSUPPORTED; 033 and the four new-class controls are likely UNSUPPORTED live.
Do not write these as requirement targets; the requirement is that the count is measured and every
non-supported control carries a recorded reason.

## Sources

- Read directly: `.planning/v5.0-MILESTONE-START-RULINGS.md`; `.planning/PROJECT.md`; `CLAUDE.md`;
  `docs/demo1b/DEMO_1_ACCEPTANCE_PACKET.json`; `docs/demo1b/DEMO_1B_W1_DIAGNOSIS.md`;
  `docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json`, `DEMO_1A_PROFILE_CONDITION_MAP.json`,
  `DEMO_1A_EMS_AUTHORITY_REQUESTS.md`; `src/hayes_verify/demo1a_control_collectors.py`,
  `demo1a_control_evaluators.py`, `demo1b_github_transport.py`, `demo1b_live_repository_evidence_provider.py`,
  `demo1b_live_platform_evidence_provider.py`; `registry/wave2d_evaluator_registry_v1_5.json` and the
  `registry/*_rules.json` files; roadmap DEMO-2/DEMO-3 sections (HIGH for what exists).
- Reused, not re-researched: `.planning/research/v4.1/FEATURES.md` (GitHub endpoint and permission mapping,
  MEDIUM; one-fetch per endpoint, needs a spot-check against docs.github.com before any endpoint is allowlisted).
- Not available: EMS normative control text (`../ems` not read). Any statement of what a control requires beyond
  its name is LOW confidence.
- Population check: 15 repository + 2 platform + 4 new-class (one each) = 21.
