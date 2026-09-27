# Feature Landscape — v4.1 DEMO-1B (One-Run Acceptance)

**Domain:** One live, read-only GitHub assessment run against a single named external repository,
under a 21-control profile, ending at a human acceptance ruling — not a product feature space.
**Researched:** 2026-09-27
**Confidence:** MEDIUM overall. HIGH on what the current source consumes (read directly). MEDIUM on
GitHub API endpoint/permission mapping (docs.github.com fetched this session, single-source per
endpoint). LOW on "what each EMS control actually requires as evidence" beyond its catalog name,
because the EMS control catalog's normative text lives in `../ems`, which this research is
forbidden to read; only the catalog's `control_name` field, transcribed into this repository's own
committed `generated/demo/demo_0_control_support_matrix.json` at the same EMS pin the profile uses
(`62a8955dc28d9458cd1167fad314926e057c31fc`), is available.

## Reading note for the roadmapper

**The single most important finding in this file is not in the reachability table — it is above
it.** Independent of GitHub API reachability, the codebase as it stands cannot produce a real
per-control PASS or FAIL for any of the 21 controls, for two compounding reasons measured directly
from source, not inferred:

1. **W1 (audit-confirmed, v4.0-MILESTONE-AUDIT.md):** every real run resolves all 21 controls
   `APPLICABILITY_UNRESOLVED` before any evaluator is invoked. `demo1a_control_evaluators.py`'s own
   `evaluate_control` gates every per-control evaluator call on
   `applicability.code == RESOLVED_APPLICABLE`; D22-07 measured this unreachable for all 80 real EMS
   controls because EMS classification inputs cannot be carried by the target contract, and Hayes may
   not set an EMS value to make it reachable. This is precisely what v4.1's first phase is scoped to
   diagnose before any transport is built (`.planning/v4.1-MILESTONE-START-RULINGS.md` Q1).
2. **No per-control pass criterion exists anywhere in the source, even hypothetically.** Read
   `demo1a_control_evaluators.py`'s own docstring: *"No per-control pass criterion is declared
   anywhere in this milestone's source artifacts. An evaluator reaching the end of the chain with no
   evidence-quality condition firing does not emit PASS or FAIL... It emits the same `UNSUPPORTED`
   stop under `EVALUATION_CRITERION_UNDECLARED`."* Even if W1 were fixed today, a perfectly clean,
   fully-populated evidence bundle for, say, EMS-CTRL-009 (Branch Protection Required) would still
   resolve `UNSUPPORTED` — nothing in this codebase compares acquired evidence content against what
   the control actually requires.
3. **Evidence acquisition is per evidence-source class, not per control** (`demo1a_evidence_acquisition.py`
   docstring, "Stated limit"; `demo1a_control_collectors.py` docstring, same). All fifteen
   `EMS_REPOSITORY_EVIDENCE` controls — Branch Protection Required through Repository Health Review —
   currently receive **the identical four-file bundle** (`README.md`, `SECURITY.md`, `CODEOWNERS`,
   `.github/workflows/ci.yml`, from `tests/fixtures/demo1a/target_repositories/fixture_target_repositories.json`).
   That bundle is a fixture placeholder, not a per-control evidence design — it was never intended to
   answer "does this repo require signed commits" (CTRL-012) or "does this repo generate an SBOM"
   (CTRL-021) specifically. **Building a live transport that fetches these same four generic paths
   from GitHub would reproduce nothing except W1's outcome by a different mechanism** — every control
   would still resolve `UNSUPPORTED`, now via `EVALUATION_CRITERION_UNDECLARED`/`EVIDENCE_INSUFFICIENT`
   instead of `APPLICABILITY_UNRESOLVED`.

**Consequence for the roadmap.** Unless the W1-diagnosis phase's ruling and/or a fresh developer
ruling explicitly authorizes designing real per-control evidence acquisition (which endpoint answers
which control) and a real per-control pass criterion (which is arguably `../ems` authority Hayes may
not invent), **the one authorized live run is very likely to produce a 21-of-21 UNSUPPORTED package**
regardless of how faithful the GitHub transport is. That is not a defect to fix quietly in v4.1 — the
milestone's own start rulings already anticipate it (Q1, Q2) and the charter is explicit that
DEMO-1 acceptance certification is a ruling on **the run package's traceability and completeness**,
never a compliance conclusion about the target. A 21-UNSUPPORTED package can be a fully credible,
fully accepted DEMO-1 run — see § Credible vs success-shaped below. The risk is not "the run found
nothing"; the risk is presenting that finding, or any subset of it, as if it were something else.

---

## Per-control evidence and reachability table

Source for control names: `generated/demo/demo_0_control_support_matrix.json` (`control_name.value`),
cited to `ems:registry/control_catalog.yaml` at the same EMS commit the approved profile pins
(`62a8955dc28d9458cd1167fad314926e057c31fc`). **Confidence: MEDIUM** — internally consistent with the
profile's own EMS pin, but this file's own record labels EMS authority `CANDIDATE`, never `PUBLISHED`
(v3.0 DEMO-0 finding), so the name is the catalog's own candidate-authority label, not a verified
description of intent. The control's *substantive requirement* (what specifically must be true for a
PASS) is **not available to this research** — it is normative EMS text this research may not read,
and, per finding 2 above, it is also not encoded anywhere in this codebase yet.

"Plausible GitHub API source" is this researcher's inference from the control's catalog name, not a
citation to any EMS-authored evidence-source declaration (none exists — `PROFILE-03` in v4.0 recorded
per-control eligibility conditions, not evidence endpoints). Treat every mapping below as a design
proposal for the live-transport build, not a confirmed requirement.

"Reachable read-only" is sourced from `docs.github.com/en/rest/authentication/permissions-required-for-fine-grained-personal-access-tokens`,
fetched this session (2026-09-27), cross-checked by targeted search where the fetch tool's summary
was ambiguous. **Confidence: MEDIUM per row** — one fetch, one small-model summarization pass, not
independently re-verified against the raw permissions table; treat "yes" answers as needing a
manual spot-check against the live docs page before the transport is built, and "unknown"/"partial"
answers as needing that check before any control is scoped in.

### Repository class (15 controls) — has a Phase 24 acquisition seam, but a generic one

| Control | Name (EMS catalog, candidate) | What the current collector/evaluator actually consumes | Plausible live GitHub API source | Reachable read-only (fine-grained PAT) |
|---|---|---|---|---|
| EMS-CTRL-009 | Branch Protection Required | The shared 4-file bundle; evaluator checks only count/consistency, never branch-protection settings | `GET /repos/{owner}/{repo}/branches/{branch}/protection` | **Yes** — `Administration: read`. [docs](https://docs.github.com/en/rest/branches/branch-protection) |
| EMS-CTRL-010 | Pull Request Review | Same shared bundle | `GET /repos/{owner}/{repo}/branches/{branch}/protection` (`required_pull_request_reviews`) or `GET /repos/{owner}/{repo}/pulls?state=all` for review history | **Yes** — `Administration: read` for the protection settings; `Pull requests: read` for review history. [docs](https://docs.github.com/en/rest/pulls/reviews) |
| EMS-CTRL-011 | CODEOWNERS Enforcement | Same shared bundle (the `CODEOWNERS` path is one of the 4 declared paths — the one control this bundle even plausibly touches) | `GET /repos/{owner}/{repo}/contents/CODEOWNERS` (and `.github/`, `docs/` variants) or `GET /repos/{owner}/{repo}/codeowners/errors` for validity | **Yes** — `Contents: read`. [docs](https://docs.github.com/en/rest/repos/repos#list-codeowners-errors) |
| EMS-CTRL-012 | Signed Commits | Same shared bundle (none of the 4 paths relate to commit signatures) | `GET /repos/{owner}/{repo}/commits/{ref}` — `commit.verification.verified` field | **Yes** — `Contents: read`, standard commits read. [docs](https://docs.github.com/en/rest/commits/commits#get-a-commit) |
| EMS-CTRL-013 | Protected Release Tags | Same shared bundle | `GET /repos/{owner}/{repo}/rulesets` (tag rulesets) — legacy `GET /repos/{owner}/{repo}/tags/protection` is deprecated/being removed | **Unknown** — rulesets endpoint permission not confirmed this session; legacy tag-protection endpoint's permission was not returned by the fetch. Needs a direct docs check before scoping. |
| EMS-CTRL-014 | Mandatory Issue Linkage | Same shared bundle | No single REST endpoint; GraphQL `PullRequest.closingIssuesReferences`, or REST PR body text-mining | **Partial/Unknown** — GraphQL needs `Pull requests: read` + `Issues: read`; no confirmed single-call answer. Composite evidence, not a lookup. |
| EMS-CTRL-015 | Repository Template Compliance | Same shared bundle | `GET /repos/{owner}/{repo}` — `is_template`, `template_repository` | **Yes** — `Metadata: read` (default). [docs](https://docs.github.com/en/rest/repos/repos#get-a-repository) |
| EMS-CTRL-017 | Secure Coding Standard | Same shared bundle | No single endpoint — presence of lint/SAST config (`Contents: read`) or CodeQL default-setup status (`GET /repos/{owner}/{repo}/code-scanning/default-setup`) | **Partial** — contents reachable (`Contents: read`); default-setup status needs `Code scanning alerts: read` per this session's fetch, unconfirmed independently |
| EMS-CTRL-018 | Secret Scanning | Same shared bundle | `GET /repos/{owner}/{repo}/secret-scanning/alerts`, or `GET /repos/{owner}/{repo}` → `security_and_analysis.secret_scanning.status` | **Yes** — `Secret scanning alerts: read` for the alerts endpoint. [docs](https://docs.github.com/en/rest/secret-scanning/secret-scanning) |
| EMS-CTRL-019 | Dependency Vulnerability Scanning | Same shared bundle | `GET /repos/{owner}/{repo}/dependabot/alerts`, or `GET /repos/{owner}/{repo}/vulnerability-alerts` (enablement check) | **Yes** — `Dependabot alerts: read` for the alerts endpoint (confirmed by search, docs excerpt). `vulnerability-alerts` enablement check reported as needing `Administration: read` this session — unconfirmed independently. [docs](https://docs.github.com/en/rest/dependabot/alerts) |
| EMS-CTRL-020 | License Compliance | Same shared bundle | `GET /repos/{owner}/{repo}/license` | **Yes** — `Metadata: read`. [docs](https://docs.github.com/en/rest/licenses/licenses#get-the-license-for-a-repository) |
| EMS-CTRL-021 | SBOM Generation | Same shared bundle | `GET /repos/{owner}/{repo}/dependency-graph/sbom` | **Yes** — `Contents: read` per GitHub's own prose ("at least read access to the repository"), fetched this session. [docs](https://docs.github.com/en/rest/dependency-graph/sboms) |
| EMS-CTRL-033 | Reproducible Builds | Same shared bundle (`.github/workflows/ci.yml` is one of the 4 declared paths) | No GitHub API concept of this at all; would need workflow-file inspection plus independent re-build and artifact-hash comparison, entirely outside API reach | **No** — not a GitHub-API-answerable question; needs out-of-band tooling this milestone's scope (read-only GitHub API only) forbids building |
| EMS-CTRL-039 | Release Approval Workflow | Same shared bundle | `GET /repos/{owner}/{repo}/environments` — `deployment_branch_policy`/`protection_rules.required_reviewers` | **Partial** — reported this session as needing an "Environments"-labelled read permission (the fetch mislabelled it "Actions"); needs a direct docs re-check, not the deployments/actions permission it may appear to be |
| EMS-CTRL-079 | Repository Health Review | Same shared bundle | `GET /repos/{owner}/{repo}/community/profile` | **Yes** — `Contents: read` reported this session; this is GitHub's purpose-built "health percentage + file checklist" endpoint, a strong single-call fit. [docs](https://docs.github.com/en/rest/metrics/community) |

### Platform class (2 controls) — has a Phase 24 seam, but a wholly synthetic one

| Control | Name (EMS catalog, candidate) | What the current collector/evaluator actually consumes | Plausible live GitHub API source | Reachable read-only (fine-grained PAT) |
|---|---|---|---|---|
| EMS-CTRL-022 | Security Advisory Monitoring | `tests/fixtures/demo1a/platform/platform_response_ems_ctrl_022.json` — a synthetic `{"platform_check": "ems_ctrl_022_synthetic_observation", "status": "observed"}` stub with **no relationship to any real GitHub response shape** | `GET /repos/{owner}/{repo}/security-advisories` | **Yes** — `Repository security advisories: read`. [docs](https://docs.github.com/en/rest/security-advisories/repository-advisories) |
| EMS-CTRL-042 | IaC Security Scanning | `tests/fixtures/demo1a/platform/platform_response_ems_ctrl_042.json` — same synthetic-stub shape | No single endpoint; would need `GET /repos/{owner}/{repo}/code-scanning/alerts` filtered by tool name (Checkov/tfsec/etc.), or workflow-file inspection for an IaC scanner step | **Partial** — `Code scanning alerts: read` reaches the alerts if the target actually runs an IaC scanner through CodeQL/third-party SARIF upload; a target with no such workflow returns nothing distinguishable from "not scanned," which this control cannot tell apart from "scanned clean" without more design |

**The load-bearing finding for both platform-class fixtures:** neither `platform_response_*.json`
file encodes anything resembling a real GitHub API response. They are placeholders authored to prove
the *acquisition plumbing* (seam shape, digest recomputation, fixture marker), not to model what
EMS-CTRL-022 or EMS-CTRL-042 evidence looks like. Building the live platform provider therefore
requires **new design work**, not a drop-in transport swap: someone must decide which GitHub endpoint
answers each control before a live seam can be written, because the fixture gives no hint.

### The four seamless classes (4 controls) — out of scope by ruling, not by capability gap alone

| Control | Name | Class | GitHub-API reachable? |
|---|---|---|---|
| EMS-CTRL-030 | Disaster Recovery Testing | Service | **No** — an operational/DR-drill fact, not a repository or platform artifact; no GitHub endpoint answers it |
| EMS-CTRL-052 | AI Attribution | Organizational | **No** — an org-policy fact; commit metadata could hint at it but no GitHub endpoint asserts compliance |
| EMS-CTRL-062 | Schema Version Control | Application | **No** — an application-level artifact-versioning fact; not generically derivable from a repository's Git history or GitHub platform metadata |
| EMS-CTRL-075 | Continuous Compliance Scan | EMS | **No** — a fact about EMS's own scanning process, not about the target at all |

These four resolve `UNSUPPORTED` through the existing authority-absent fallback with **no acquisition
attempted and no refusal code of their own** (D24-06, `demo1a_evidence_acquisition.py`). The Q2 ruling
("Leave UNSUPPORTED, disclosed") is not a workaround for a missing GitHub feature — three of the four
are not repository- or platform-shaped facts at all, so no read-only GitHub transport, however
complete, could ever acquire them.

---

## Table stakes vs differentiators vs anti-features

### (a) The pre-run go/no-go gate packet

| Feature | Complexity | Notes |
|---|---|---|
| **Table stakes** | | |
| Restate the ruled target tuple (repo, SHA, profile, classes) verbatim, unmodified from Phase 27's gate | Low | Pure transcription; a named byte-diff test against the ruled record is the enforcing check, per CLAUDE.md's own rule |
| State the W1-diagnosis phase's conclusion and ruling explicitly, including whether it changes anything about applicability | Low–Med | This *is* the phase's own deliverable; the gate packet cites it, does not re-derive it |
| Prove the live transport was built and proven on fixtures only, never exercised live, before this gate | Med | Needs the same "no live call yet" proof pattern Phase 24 already used for fixtures (import-closure check + netblock test) |
| Name every credential scope the run will need, and confirm none exceeds read-only | Low | A fine-grained PAT's permission set is inspectable before use; a scope audit is a cheap, high-value gate item |
| State plainly what the run **will** and **will not** be able to conclude, given the § Reading note findings above (most likely: 21/21 UNSUPPORTED) | Med | This is the single highest-value packet item — a developer ruling "go" on a run that can only ever emit UNSUPPORTED needs to be an *informed* go, not a surprised one later |
| **Differentiators** | | |
| A dry-run "what would each control resolve to, and why" table computed against the fixture provider one more time, immediately before the gate, so the packet's predictions are falsifiable against the real run's outcome | Low–Med | Directly serves the credibility question below: pre-registering the expected outcome before the live call is what makes the eventual result evidence rather than a story fitted after the fact |
| **Anti-features** | | |
| Any agent-authored recommendation phrased as if it were the ruling itself | — | CLAUDE.md § Human checkpoints: never satisfied by agent-authored text, never auto-approvable |
| Silently narrowing "all six classes" to "two classes with a seam" without saying so in the packet | — | The four seamless classes must appear in the packet as declared-and-unsupported, not omitted because they have no seam |

### (b) The run itself

| Feature | Complexity | Notes |
|---|---|---|
| **Table stakes** | | |
| A read-only GitHub transport reusing the exact Phase 24 seam shapes (`RepositoryEvidenceProvider`, `PlatformEvidenceProvider` protocols), so the pure orchestrator and evaluators need zero changes | Med | The whole point of the zero-argument seam design (D24 series) was to make this swap possible without touching the capability-free layers; re-verify that promise before building rather than assuming it |
| GET-only enforcement at the transport layer (no `POST`/`PATCH`/`PUT`/`DELETE` verb reachable), proven by a named test, not by code review alone | Med | Mirrors the four-verb git-reader allowlist pattern (`ALLOWED_GIT_VERBS`) this codebase already uses twice; a fifth ad hoc allowlist here would repeat, not extend, an established pattern |
| Per-control evidence acquisition, replacing the current per-class placeholder, for at least the controls whose GitHub source is well-established (015, 018, 019, 020, 021, 079 per the table above) | High | This is new design, not a transport swap — it requires deciding, control by control, which endpoint answers which control, which nothing in this milestone's ruled scope has done yet |
| A single, one-time run — the seams must not be callable twice per control, matching `test_the_seams_are_each_called_exactly_once`'s existing discipline | Low | Already proven at the orchestrator level; the live provider inherits it for free if it honors the same protocol |
| Rate-limit and timeout handling that fails closed to a governed stop, never a retry-until-success loop that could be mistaken for a second run | Med | GitHub's REST API rate-limits at 5,000 req/hr for an authenticated read-only token (unauthenticated is far lower); a 15-control × several-endpoints run is small against that limit, but a fail-closed single-attempt design avoids the ambiguity of "was that the one authorized run or a retry" |
| **Differentiators** | | |
| Per-record provenance carrying the literal API response's `ETag`/`Last-Modified` or a request-response digest, beyond the existing content digest | Med | Strengthens "traceable to retained evidence" for the acceptance criterion, at the cost of a schema change PACKAGE-01..03 did not anticipate |
| **Anti-features** | | |
| Any write-shaped call, even a harmless-seeming one (e.g., a GraphQL mutation to fetch derived data, or accepting an API's suggested "mark as read") | — | CLAUDE.md § Scope: read-only, no exceptions; a fine-grained PAT scoped to read-only permissions is the intended enforcement, but the transport should not rely on scope alone — GET-only at the code layer too |
| Falling back to unauthenticated or broader-scoped credentials "just to get more data" if the read-only token is denied something | — | A denial is a governed stop (the same doctrine as a missing evidence path), never a reason to widen the credential |
| Silently substituting the generic four-file bundle for the live run because the per-control mapping wasn't finished in time | — | This is the precise failure mode of finding 3 above; shipping it live without disclosure would make every repository-class control's `UNSUPPORTED` look like a considered evaluation rather than an unfinished acquisition design |

### (c) The acceptance certification record

| Feature | Complexity | Notes |
|---|---|---|
| **Table stakes** | | |
| Every one of the 21 controls in declared scope accounted for by name, with its outcome and the reason chain that produced it (applicability stop, evidence-quality stop, or — if ever reached — a resolved outcome) | Low | This is CONTRACT-03/RESULT-03's existing shape; the record already cannot omit a control silently |
| Per-state counts only, no aggregate score, grade, or percentage — RESULT-05's existing ban, carried forward | Low | Already schema-enforced; the acceptance record must not add a narrative summary that smuggles a de facto grade back in ("18 of 21 look healthy") |
| Explicit statement of what evidence was and was not acquired, per control, with the acquisition method and provenance fields intact | Low–Med | Already required by PACKAGE-01/ACQUIRE-03; the acceptance record's job is to make this legible to a human ruling on it, not merely present in JSON |
| A traceability statement connecting every machine conclusion to (i) the EMS authority pin cited and (ii) the retained evidence record ids — the charter's own acceptance criterion, verbatim | Med | This is literally the test the developer is ruling against; the record should quote the criterion and answer it point by point, not paraphrase it |
| Explicit disclosure of the four seamless classes' UNSUPPORTED status and why (no seam, ruled Q2), never silently folded into "21 controls resolved" | Low | Prevents the single most likely success-shaped misreading: a naive reader could see "21/21 have an outcome" and mistake that for "21/21 were meaningfully evaluated" |
| **Differentiators** | | |
| A one-line, pre-registered prediction (from the go/no-go packet's dry run) sitting next to the actual outcome, so a reviewer can see whether the live run surprised anyone | Low | Directly answers "is this credible or fitted after the fact" — a live run that reproduces its own pre-registered fixture-run prediction exactly is far more credible than one whose narrative appears only after the numbers are in |
| **Anti-features** | | |
| Treating "21 of 21 controls accounted for" (a completeness count) as if it answered "21 of 21 controls assessed" (a coverage claim) | — | This is the exact shape of the risk the question names: a 21-UNSUPPORTED run *is* a legitimate, acceptable DEMO-1 package under this charter, provided every UNSUPPORTED is disclosed with its real cause (W1 applicability, missing per-control evidence design, or no seam) — but it stops being credible the moment the record's prose implies more than its own per-state counts do |
| Any compliance conclusion about the target repository ("RiskMVP passed/failed its security posture") | — | Explicitly excluded by the charter; DEMO-1 acceptance certification is a ruling on the *run package*, never on the target |
| A ruling recorded by an agent, or an agent's recommendation copied into the ruling field | — | CLAUDE.md § Human checkpoints, restated because this is the milestone's terminal gate and the one place a shortcut here is least recoverable |

---

## What makes a DEMO-1 acceptance record credible vs success-shaped

Given findings 1–3 above, the most probable real outcome of the one authorized run is **21 of 21
controls `UNSUPPORTED`**, the large majority stopped at `APPLICABILITY_UNRESOLVED` (W1) and the
rest — if W1 is somehow resolved for this target before the run — stopped at
`EVALUATION_CRITERION_UNDECLARED` or an evidence-quality code, because no per-control pass criterion
or per-control evidence mapping exists yet. That outcome is **not** itself a failure of the milestone;
the charter's acceptance criterion is about traceability and completeness of the *package*, not about
finding problems in the target. The distinguishing question is whether the record that carries that
outcome is credible or success-shaped:

- **Credible:** the record states, per control, which of the three causes (no applicability, no
  acquisition seam, evidence-quality stop) produced `UNSUPPORTED`, cites the exact code and the
  evidence records or applicability citations behind it, and its own prose does not claim more than
  its per-state counts show. A reader who reads only `per_state_counts` and a reader who reads the
  full record reach the same conclusion.
- **Success-shaped:** the record reports "21 controls processed" or "assessment complete" in a
  headline, prominent position, with the fact that all 21 are `UNSUPPORTED` demoted to a footnote or
  a `known_limitations` array a reader has to go looking for. Equally success-shaped: a record that
  emphasizes the four seamless classes' disclosure so heavily that a reader assumes the other
  seventeen were meaningfully evaluated, when in fact they too resolve `UNSUPPORTED` for reasons the
  disclosure paragraph does not mention. Equally success-shaped: any record that lets "acquired
  evidence for 15 controls" stand unqualified when that evidence is the same four generic files for
  all fifteen, never validated against what any individual control requires.
- **The sharpest test a reviewer can apply**, borrowing directly from this project's own recorded
  lesson (v2.1's transferable lesson, `.planning/PROJECT.md` § Current State): **would the record
  survive someone going looking for the mechanism it names?** If it says "evidence was acquired for
  Signed Commits (CTRL-012)," does the cited evidence record actually pertain to commit signatures —
  or is it the same `README.md` every other repository control cites? If the answer is the latter,
  the record is prose asserting a control the mechanism does not provide, which is precisely the
  defect class CLAUDE.md's own threat-model rule exists to catch, and it applies to a run package's
  narrative exactly as it applies to a plan's mitigation column.

## Confidence Assessment

| Area | Confidence | Notes |
|---|---|---|
| What the current collectors/evaluators consume, per control | HIGH | Read directly from `demo1a_control_collectors.py`, `demo1a_control_evaluators.py`, `demo1a_evidence_acquisition.py`, `demo1a_repository_evidence_provider.py`, `demo1a_platform_evidence_provider.py`, and the fixture JSON they read |
| W1's mechanism (applicability gate blocks all evaluators) | HIGH | Confirmed both in the audited `v4.0-MILESTONE-AUDIT.md` and independently in `demo1a_control_evaluators.py`'s own `_is_resolved_applicable` gate |
| No per-control pass criterion exists | HIGH | Stated verbatim in the module's own docstring, not inferred |
| EMS control names (Branch Protection Required, etc.) | MEDIUM | Sourced from this repository's own committed `demo_0_control_support_matrix.json`, itself citing candidate (not published) EMS authority at the same commit the approved profile pins; the substantive requirement behind each name is not available to this research |
| GitHub API endpoint mapping per control | MEDIUM-LOW | This researcher's own inference from the control name, not an EMS-authored evidence-source declaration; no such declaration exists in the source this milestone has produced |
| Fine-grained PAT permission per endpoint | MEDIUM | Fetched from `docs.github.com`'s own fine-grained-permissions reference page this session, via one fetch-and-summarize pass; several rows explicitly flagged "unknown"/"partial" where the fetch could not resolve the permission name cleanly, and even the "yes" rows should be spot-checked against the live docs page before the transport is built |

## Gaps to address (flag for phase-specific research)

- **No EMS-authored evidence-source mapping exists per control.** Someone — this milestone's own W1-
  diagnosis phase, or a dedicated design phase after it — must decide which GitHub endpoint(s) answer
  each of the 15 repository-class and 2 platform-class controls before the live transport can acquire
  anything meaningful. This research proposes plausible mappings; it does not and cannot rule them.
- **No per-control pass criterion exists**, and inventing one may itself be an EMS-authority act this
  milestone's scope forbids ("Hayes sets no EMS value"). This may be a structural reason the run stays
  21-UNSUPPORTED even after W1 and the acquisition-mapping gaps are addressed, and the roadmap should
  treat that as a live possibility rather than an oversight to eliminate.
- **Fine-grained PAT permission names should be re-verified directly against the live docs page**
  immediately before the transport-build phase, not taken from this session's single fetch pass —
  several rows above are marked unknown/partial and at least one ("Environments" vs a possibly
  different actual permission label) is flagged as needing a direct re-check.
- **Rate-limit and abuse-detection behavior for a fine-grained PAT against a single small private-or-
  public repository** was not measured this session (no live call is authorized for this research); a
  budget of roughly 17-20 GET calls (one or two per in-scope control) is almost certainly well inside
  GitHub's 5,000 req/hr authenticated limit, but this is an inference from general API knowledge, not
  a verified figure for this specific token type.
