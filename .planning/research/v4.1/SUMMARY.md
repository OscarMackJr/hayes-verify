# Project Research Summary

**Project:** hayes-verify — v4.1 DEMO-1B (One-Run Acceptance)
**Domain:** Internal governance/evidence-assessment engine; this milestone adds one live, read-only
HTTP transport (GitHub REST API) feeding two existing fixture-backed evidence seams, for exactly one
authorized, single-use run against a named external repository, ending at a human acceptance ruling.
Not a product feature space — no UI, no new user, no second run.
**Researched:** 2026-09-27
**Confidence:** MEDIUM overall — HIGH on repository-internal mechanisms and W1 root cause (read
directly from shipped source); MEDIUM on GitHub REST endpoint/permission mapping (single-fetch-pass
against docs.github.com this session); LOW on which endpoint substantively answers any given EMS
control, and on whether a per-control pass criterion may ever be authored by Hayes at all.

## Executive Summary

This milestone builds and runs exactly one thing: a read-only GitHub REST transport that plugs into
two already-existing, already-proven zero-argument evidence-provider seams
(`RepositoryEvidenceProvider`, `PlatformEvidenceProvider`), so the pure orchestrator and evaluators
need no changes. All four research files agree the seam architecture (D24 series) transports
cleanly and that no new dependency is needed against a byte-frozen `pyproject.toml` (no third-party
wrapper library, no GraphQL). The client shape is NOT agreed: STACK.md recommends stdlib
`urllib.request`, ARCHITECTURE.md a `gh api` subprocess — see the CONFLICT below. Two schema/contract
constants (`FIXTURE_SOURCE_PREFIX`/`source` pattern, and the target contract's `authority_domain`/
`repository_kind` consts) currently hard-refuse anything that isn't fixture-marked, and must be
deliberately widened — never loosened — to admit a second, explicit `live_github_api:`-style marker
before a live provider can even validate. Target identity resolution (`demo1a_target_resolution.py`)
is local-git-shaped and cannot be reused as-is; a parallel live resolver is needed. The milestone's
order is already fixed by developer ruling, not open for the roadmapper to reorder: W1 diagnosis
(fixture-only) then blocking gate then transport build (fixture-proven, never live before the run)
then blocking go/no-go then developer-started run (via `!` command, credential in the developer's own
environment, never held by an agent) then DEMO-1 acceptance certification. Four evidence classes
(service, organizational, application, EMS) have no acquisition seam and stay `UNSUPPORTED`,
disclosed, by explicit ruling (Q2) — building seams for them is out of scope.

The single most load-bearing finding, stated plainly and not softened: **the likely outcome of the
one authorized live run is 21 of 21 controls `UNSUPPORTED`.** This is not a hypothesis — it is
measured, twice over, independent of whether the GitHub transport is built perfectly. First,
`demo1a_applicability_resolution.py::_entry_refusal` refuses every one of the 80 real EMS controls at
chain position 4 (`EMS_NOT_APPLICABLE_RULE_ABSENT`) because EMS's own schema pins
`not_applicable_rule` to `null` for the whole population — target-classification facts are never
even reached (position 9). No path exists inside current EMS authority to change this; only a fresh
EMS governance commit publishing real rules could. Second, even if applicability resolved, no
per-control pass criterion exists anywhere in this codebase — `demo1a_control_evaluators.py`'s own
docstring says so verbatim — so a perfectly acquired, perfectly clean evidence bundle would still
resolve `UNSUPPORTED` under `EVALUATION_CRITERION_UNDECLARED`. A 21-UNSUPPORTED package is not a
milestone failure under this charter (DEMO-1 acceptance certifies the package's traceability and
completeness, never a compliance conclusion about the target) — but the roadmap and every gate packet
must state this plainly, in the first paragraph a reviewer reads, never buried or reframed as
"success," "passed," or "complete."

The key risks cluster around three things a single-use, developer-started, credential-bearing live
run makes newly possible that fixtures never exercised: (1) burning the one authorization on a crash
or preflight failure before any real acquisition happens — mitigated by a mechanically distinguishable
preflight/live-acquisition split and a written, dated consumption record written at the start of
live acquisition, surviving a crash; (2) credential leakage through tracebacks, provenance records,
or the prepared `!` command itself — mitigated by zero-argument credential injection (mirroring the
existing fixture-provider pattern), a redaction sweep, and never passing the token as a CLI literal;
(3) SHA drift (the transport silently resolving a moving ref instead of the pinned commit) and
partial-acquisition-mistaken-for-absence (rate limits, pagination truncation, or scope-insufficient
404s reading identically to "the evidence genuinely doesn't exist") — both need new, named,
first-class states and enforcing tests, because fixtures cannot exercise this failure class by
construction. Every one of these mitigations is only real if it names an executable check per
CLAUDE.md's threat-model rule; PITFALLS.md already proposes specific test names for each, which the
roadmap should carry forward as literal task deliverables, not paraphrase into prose.

## Key Findings

### Recommended Stack

`urllib.request` + `json` + `base64` + `hashlib`, all stdlib, is sufficient and preferred: the run
needs on the order of tens of sequential GET calls (well inside GitHub's 5,000 req/hr authenticated
rate limit), no connection pooling, no async, no multipart. Adding `requests`/`httpx`/`PyGithub`
would cost a new frozen-`pyproject.toml` dependency this milestone has no budget for and a much
larger, harder-to-audit import closure. Trees+Blobs (not Contents API) mirrors the existing
`walk_blobs`/`read_blob_bytes` local-git shape almost one-for-one, preserving the acquisition
orchestrator's `missing_paths`/`commit_sha`-comparison logic unchanged. A fine-grained PAT
(`Contents: read` + `Metadata: read` minimum, repository-scoped to the one target, short expiry,
never "all repositories") is preferred over classic PATs (unscopable) and over a GitHub App
(heavier machinery than one owner-scoped repository, one run needs, and not what the developer
ruled — Q4 names a developer-supplied credential explicitly).

**Core technologies:**
- `urllib.request` (stdlib): HTTPS GET transport to `api.github.com` — no new dependency, TLS
  verification via `ssl.create_default_context()` by default.
- `json`/`base64`/`hashlib` (stdlib): decode REST bodies, decode base64 blob/content payloads,
  recompute `content_sha256` from raw bytes (matches ACQUIRE-03's existing digest-never-trust
  discipline).
- `unittest.mock` + `tests/aa4_suite_netblock.py` (existing, in-repo): prove the transport's own
  tests open no socket, structured so only one injectable low-level function is what the one live
  run actually exercises.

**Version pin:** `X-GitHub-Api-Version: 2022-11-28` sent explicitly (supported until at least March
2028) — never rely on the header-omitted default, so a future GitHub default-version change cannot
silently alter this run's behavior.

**CONFLICT (unresolved, surface at the transport-design gate, do not pick for the roadmapper):**
STACK.md recommends a direct `urllib.request` HTTP client; ARCHITECTURE.md recommends a `gh api`
subprocess wrapper (for consistency with this codebase's existing verb-allowlist review pattern,
citing `demo1a_git_reader.py` and the unproven `pilots/github_collectors.py` precedent) as its own
primary recommendation, while naming direct HTTPS as the alternative. PITFALLS.md is the tiebreaker
consideration, not the resolution: `tests/aa4_suite_netblock.py` explicitly does not cover a
subprocess-spawned client — a `gh api` transport would be invisible to the one network block this
repository has, and Pitfall 7 names this exact gap. Whichever is chosen, the transport-build phase
must resolve this explicitly and its own plan must show how the chosen shape stays inside (or
compensates for being outside) the netblock's coverage.

### Expected Features (from the run, the gate packets, and the acceptance record — not a product
feature space)

**Must have (table stakes):**
- The go/no-go packet restates the ruled target tuple verbatim, cites the W1 diagnosis's conclusion,
  proves the transport was fixture-only until this point, names every credential scope, and states
  plainly what the run will and will not conclude (most likely: 21/21 UNSUPPORTED) — an informed go,
  not a surprised one later.
- The live transport reuses the exact Phase 24 seam shapes with zero orchestrator/evaluator changes;
  GET-only enforcement at the code layer (not credential-scope alone), proven by a named test; a
  single, one-time run per seam (`test_the_seams_are_each_called_exactly_once` already proven at the
  orchestrator level).
- The acceptance record accounts for every one of the 21 controls by name with its outcome and
  reason chain; per-state counts only, no aggregate score (RESULT-05's existing ban); explicit
  disclosure of the four seamless classes' `UNSUPPORTED` status and why; a traceability statement
  answering the charter's acceptance criterion point by point.

**Should have (differentiators):**
- A dry-run "what would each control resolve to, and why" table, computed against the fixture
  provider immediately before the go/no-go gate, so the packet's prediction is falsifiable against
  the real run's outcome (pre-registration, directly serving the credibility test below).
- A one-line pre-registered prediction sitting next to the actual outcome in the acceptance record.

**Anti-features (explicitly do not build):**
- Any agent-authored recommendation phrased as if it were the ruling itself.
- Silently narrowing "all six classes" to "two classes with a seam" without saying so.
- Substituting the generic four-file fixture bundle for the live run because a per-control mapping
  wasn't finished — this would reproduce W1's outcome by a different mechanism
  (`EVALUATION_CRITERION_UNDECLARED` instead of `APPLICABILITY_UNRESOLVED`) while looking like a
  considered evaluation.
- Any compliance conclusion about the target repository, and any ruling recorded by an agent.
- Building acquisition seams for the four seamless classes (ruled out, Q2).

**Defer (explicitly out of this milestone, per rulings and charter):** a second run; conditional
requests/caching; general pagination machinery beyond what this endpoint set needs; per-control
evidence-source design and a per-control pass criterion, unless a fresh developer/EMS ruling
explicitly authorizes designing them — FEATURES.md flags this as possibly structurally undecidable
inside Hayes's own authority ("Hayes sets no EMS value").

### Architecture Approach

The pipeline is a fail-closed sequence (resolve applicability then acquire evidence then evaluate
then seal) built around `Protocol`-typed, zero-argument, capability-bound-at-`__init__` seams. A live
transport is new implementations behind two already-transport-agnostic seams
(`RepositoryEvidenceProvider`, `PlatformEvidenceProvider`) — not a redesign of the pure orchestrator.
Two things must change deliberately, under review, before the live provider can even validate: (1)
the `source` field's schema pattern and the orchestrator's `_every_record_is_fixture_marked` check,
both currently hard-pinned to `fixture:` — widen (never loosen) to a small, closed, named set
admitting a second `live_github_api:`-shaped marker; (2) the target contract's pinned
`authority_domain`/`repository_kind` consts, similarly widened with a negative-control test proving
old fixture-only values still validate. Target identity resolution needs a parallel new module
(`demo1a_live_target_resolution.py`) because the existing one is local-git-shaped
(`repository_root: Path`) and has no live-API equivalent for `TARGET_REF_MOVED` — that check's live
meaning is itself an open design fork this research does not resolve.

**Major components:**
1. Live repository/platform evidence providers (new modules) — GET-only HTTP calls satisfying the
   existing envelope shape (`records`, `missing_paths`, `read_error`, `commit_sha`), with digest
   recomputation from bytes actually read, never a declared digest.
2. Live target-identity resolver (new module) — mirrors the existing five-check, first-match-wins,
   named-refusal-code chain, but against `GET /repos/{owner}/{repo}` and `GET .../commits/{sha}`
   rather than local git objects.
3. Retained-response writer + recorded-response replay provider (new) — persists raw HTTP responses
   under `evidence/demo1a_runs/<run_id>/retained_responses/` so replay never re-fetches; generalizes
   the existing committed-cassette pattern (`PlatformEvidenceSource`) to a runtime-recorded cassette.
4. Widened schemas (`demo1a_assessment_package.schema.json`, `demo1a_target_contract.schema.json`) —
   modified, not new, each with its own negative-control test.
5. Credential-redaction sweep + go/no-go checkpoint record — new, human-gated, never agent-authored
   or auto-approved.

Untouched by design (the entire point of the seam architecture): the pure orchestrator's chain,
`demo1a_control_collectors.py`, `demo1a_control_evaluators.py`, the package writer's sealing
mechanism, and `_run_pipeline`'s stage composition.

### Critical Pitfalls

1. **Burning the single-use authorization on a crash or misconfiguration** — split the entry point
   into a freely re-runnable preflight stage and a live-acquisition stage that alone consumes the
   authorization; write a dated consumption record at the start of live acquisition, before the
   first evidence-fetching call, so it survives a mid-run crash.
2. **Credential leakage** (tracebacks, provenance records, error messages, shell history, the
   prepared `!` command itself) — zero-argument credential injection mirroring the existing fixture
   providers; a redaction wrapper around every raised exception; never store request headers in the
   package; tell the developer to supply the token via an already-set environment variable, never a
   CLI literal.
3. **SHA drift** — every acquisition call must carry the pinned SHA explicitly (never a ref default);
   centralize request building in one function with no default for the commit-SHA parameter; verify
   after the fact by comparing the API's own returned `sha` field against the pinned commit and
   refusing on disagreement.
4. **Partial acquisition mistaken for absence** — a rate-limited, scope-insufficient (404-on-elevated-
   endpoint), or truncated-pagination response must never look like a legitimate "no evidence found";
   needs its own first-class state (`ACQUISITION_INCOMPLETE` with a specific cause), never silently
   falling through to the same code path as an empty result.
5. **The 21-UNSUPPORTED outcome reported as acceptance** — "sealed: true" / exit-0 / schema-valid must
   never stand in for the developer's own acceptance ruling; the acceptance packet must foreground
   `run_status` and `per_state_counts`, unformatted, pulled by function call rather than typed prose,
   ahead of any success/failure framing.

Two more pitfalls carry real weight for phase sequencing: (7) tests exercising the live transport
must run only under `-p tests.aa4_suite_netblock`, and the transport itself must use an in-process
HTTP client (not a subprocess-spawned `gh`/`curl`) so the existing network block actually covers it —
directly bearing on the STACK-vs-ARCHITECTURE conflict noted above; (8) an HTTP verb allowlist
(`ALLOWED_HTTP_METHODS == {"GET"}`) must be built from scratch and enforced at the one call site, the
same discipline `demo1a_git_reader.ALLOWED_GIT_VERBS` already proves for local git.

## Implications for Roadmap

The milestone's phase *order* is not the roadmapper's to decide — it is fixed by the developer's
start ruling Q1 ("Diagnose first, then gate") and confirmed again by the summary the developer
accepted (Question 5). The roadmap's job is to structure the *internal* steps within that fixed
order, which the research (chiefly ARCHITECTURE.md § "Recommended build order") already lays out in
detail.

### Phase 1 (continuing from 28): W1 Diagnosis
**Rationale:** Ruled first (Q1), fixture-only, no code changes. Must be delivered and gated on before
any transport work begins, because its outcome (whether EMS governance is asked to act, and whether
the developer wants to wait for that) may change whether the run is worth doing at all.
**Delivers:** A written record of the exact refusal chain position (`_entry_refusal` position 4,
`EMS_NOT_APPLICABLE_RULE_ABSENT`), the schema-const root cause, and the candidate-path table
classified EMS-governance vs Hayes-code (Paths A-D in ARCHITECTURE.md). Stops at a blocking
`checkpoint:human-verify` gate for the developer's ruling.
**Addresses:** FEATURES.md's "state plainly what the run will and will not conclude" table-stakes
item, set up here so later gates can cite it rather than re-derive it.
**Avoids:** Pitfall 6 (21-UNSUPPORTED-as-acceptance) by setting the honest expectation before any
live action, and the technical-debt pattern of treating a fixture-measured finding as if it fully
explained the live outcome without re-checking after the run.

### Phase 2: Contract/Schema Amendments
**Rationale:** ARCHITECTURE.md's dependency note is explicit — this must precede the live provider
build, because a live record cannot validate against schemas that still hard-pin `fixture:`/
`FIXTURE_REPOSITORY`. Reviewed like Phase 21's CONTRACT-01..03.
**Delivers:** Widened `evidence_record.source` pattern (closed, named two-marker set) and widened
`authority_domain`/`repository_kind` consts, each with a negative-control test proving old fixture-
only shapes still validate and still refuse what they refused before.
**Uses:** No new stack elements — pure schema/JSON Schema work.
**Implements:** ARCHITECTURE.md § 2.4 exactly.

### Phase 3: Live Transport, Proven on Fixtures
**Rationale:** Cannot start before Phase 2's schemas exist; must fully precede the go/no-go gate,
because the gate's entire content is "here is what was proven on fixtures."
**Delivers:** The three new provider/resolver modules (live repository evidence, live platform
evidence, live target resolution) plus the retained-response writer and replay provider, built and
tested against a local mock/recorded-cassette double — never real GitHub. Resolves the
STACK-vs-ARCHITECTURE transport-shape conflict explicitly (urllib vs `gh api` subprocess) as part of
this phase's own plan, with the netblock-coverage question named and answered, not assumed.
**Addresses:** FEATURES.md's "table stakes" for the run itself (zero-orchestrator-change seam reuse,
GET-only enforcement, single-call-per-seam discipline).
**Avoids:** Pitfalls 2, 3, 4, 5, 7, 8 — all of which PITFALLS.md scopes explicitly to this phase, each
with named test functions the phase's plan should carry forward as literal tasks (e.g.
`test_the_http_verb_allowlist_is_pinned_to_exactly_get`,
`test_every_transport_request_names_the_pinned_commit_sha_not_a_ref`,
`test_no_credential_value_appears_in_any_raised_exception_or_logged_string`).

### Phase 4: Go/No-Go Checkpoint + The One Authorized Run
**Rationale:** Ruled third and fourth (Q1 order, Q4 who-starts). Blocking, human-only, never
auto-approved.
**Delivers:** A `checkpoint:human-verify gate="blocking"` packet mirroring
`27-CHECKPOINT-DEMO1B-GATE.md`'s shape — transport test results, credential form, restated
21/21-UNSUPPORTED expectation stated in the first paragraph, every credential scope named — followed,
on a "go," by the developer running the agent-prepared `! <command>` themselves, supplying the
credential in their own environment. A written, dated consumption record is written at the instant
live acquisition begins.
**Addresses:** FEATURES.md's pre-run gate packet table stakes; the UX pitfall of a long, multi-flag,
typo-prone command (keep it short; keep everything short of the live call safely re-runnable).
**Avoids:** Pitfall 1 (authorization burned by crash) and Pitfall 9 (package committed/promoted —
verify `evidence/` stays gitignored and untouched by any commit in the session).

### Phase 5: DEMO-1 Acceptance Certification
**Rationale:** Terminal gate, ruled last, never inferred from a green pipeline.
**Delivers:** The developer's own ruling on whether the sealed package meets the charter's
acceptance criterion — reporting `run_status` and `per_state_counts` verbatim and unsoftened, even if
(as expected) it reads `NO_CONTROL_RESOLVED`/21-of-21 `UNSUPPORTED`.
**Addresses:** FEATURES.md § "Credible vs success-shaped" — the record must let a reader who reads
only `per_state_counts` and a reader who reads the full record reach the same conclusion.
**Avoids:** Pitfall 6 in its most consequential position — this is where "mechanical success" could
otherwise be conflated with "acceptance."

### Phase Ordering Rationale

- The top-level order (diagnose, gate, build, gate, run, certify) is not derived from this
  research — it is a direct transcription of `.planning/v4.1-MILESTONE-START-RULINGS.md` Q1, Q4, and
  the confirmed milestone summary (Question 5). The roadmapper should not re-derive or second-guess
  it; ARCHITECTURE.md's own "Recommended build order" section independently arrives at the same
  sequence from source-code dependency analysis (schemas before providers before gate before run) and
  should be read as confirming, not overriding, the ruling.
- Grouping schema amendments as their own phase (rather than folding them into the transport build)
  follows ARCHITECTURE.md's explicit dependency note and the reviewed-like-CONTRACT-01..03 precedent
  this codebase already established in Phase 21 — schema changes are load-bearing enough to warrant
  their own review surface, separate from the provider code that depends on them.
- Every pitfall PITFALLS.md scopes to "Phase B" (transport build) in this document maps onto Phase 3
  above; none of them are deferrable to the go/no-go or run phases, because by then the design
  decisions they depend on (schema shape, verb allowlist, credential seam shape) are supposed to
  already be fixed and tested.

### Research Flags

Phases likely needing deeper research during planning:
- **Phase 3 (Live Transport):** the STACK-vs-ARCHITECTURE conflict (urllib vs `gh api` subprocess)
  is unresolved and load-bearing for netblock coverage (Pitfall 7); the EMS-CTRL-022/042 platform
  endpoint mapping is LOW confidence (inferred from a registry control name, not EMS authority); the
  `TARGET_REF_MOVED` live-analogue meaning is an explicit open design fork ARCHITECTURE.md declines
  to resolve; several fine-grained-PAT permission rows in FEATURES.md/STACK.md are marked
  unknown/partial (e.g. rulesets, environments/deployment-branch-policy) and need a direct docs
  re-check before being scoped into a task.
- **Phase 4 (Go/No-Go + Run):** "what counts as 'started' for authorization consumption" is an open
  fork the developer has not yet ruled on with the specificity Pitfall 1 needs (e.g. does an
  authenticated-but-metadata-only preflight call count as "started"?) — this needs an explicit
  developer ruling, not an agent inference, before the phase's plan can finalize the
  preflight/live-acquisition boundary.

Phases with standard patterns (skip research-phase):
- **Phase 1 (W1 Diagnosis):** the root cause and candidate-path table are already fully measured and
  cited to exact line numbers in ARCHITECTURE.md; this phase is a write-up-and-gate, not new design.
- **Phase 2 (Schema Amendments):** direct precedent exists in this codebase's own Phase 21
  CONTRACT-01..03 review pattern; the specific fields to widen are already named exactly.
- **Phase 5 (Acceptance Certification):** direct precedent exists in `27-CHECKPOINT-DEMO1B-GATE.md`'s
  own committed-ruling shape from the prior milestone's closing gate.

## Confidence Assessment

| Area | Confidence | Notes |
|------|------------|-------|
| Stack | HIGH for the stdlib-vs-third-party call and endpoint shapes/versioning/rate-limits (verified against docs.github.com); MEDIUM for the exact PAT permission set per endpoint, especially EMS-CTRL-022/042's mapping, which is inference from a registry control name, not EMS authority |
| Features | MEDIUM overall — HIGH on what current code consumes (read directly); LOW on what any EMS control substantively requires, because normative EMS text is out of scope for this research entirely |
| Architecture | HIGH for W1 root cause and seam architecture (read directly from shipped source and schemas); MEDIUM for the live-transport design recommendation, since no live transport exists yet anywhere in this tree to verify against |
| Pitfalls | HIGH for repository-internal mechanisms (read from source and tests); MEDIUM for GitHub REST API behavior specifics, since this pass did not re-verify every numeric claim (rate limits, pagination defaults) against current docs |

**Overall confidence:** MEDIUM. The internal architecture and root-cause findings are HIGH-confidence
and mutually reinforcing across all four files. The external (GitHub API) and EMS-substantive
findings are MEDIUM-to-LOW and explicitly flagged as needing direct re-verification before being
locked into a task's acceptance criteria.

### Gaps to Address

- **No EMS-authored evidence-source mapping exists per control**, and no per-control pass criterion
  exists at all. Inventing either may itself be an act of EMS authority Hayes's own ruling record
  says it may not take. Flag this explicitly at the go/no-go gate (Phase 4) rather than treating it as
  solved by the transport's existence — the roadmap should not schedule "design a per-control pass
  criterion" as a task without a fresh developer ruling authorizing it.
- **STACK vs ARCHITECTURE transport-shape conflict** (urllib vs `gh api` subprocess) — resolve
  explicitly in Phase 3's own plan, citing the netblock-coverage consequence (Pitfall 7) as the
  deciding factor, not left as an implicit choice.
- **Credential form** (PAT vs GitHub App) — ARCHITECTURE.md recommends a fine-grained PAT but flags
  this as not proven for a live run in this repository; resolve explicitly at the go/no-go gate.
- **Meaning of `TARGET_REF_MOVED` for a live target** — explicit open design fork; needs its own
  developer ruling in Phase 3, not an agent-invented analogue.
- **"Started" for authorization consumption** — needs an explicit developer ruling before Phase 4's
  preflight/live-acquisition boundary can be finalized; do not let an agent infer the boundary.
- **EMS-CTRL-022/042 platform endpoint mapping** — LOW confidence, needs a Phase-3-level design
  decision, not assumed from the registry-name inference in this research.
- **Several fine-grained PAT permission rows** (rulesets, environments/deployment-branch-policy,
  ETag/conditional-request semantics) — re-verify directly against live docs.github.com immediately
  before Phase 3, not taken from this session's single fetch pass.

## Sources

### Primary (HIGH confidence)
- `src/hayes_verify/demo1a_applicability_resolution.py`, `demo1a_evidence_acquisition.py`,
  `demo1a_repository_evidence_provider.py`, `demo1a_platform_evidence_provider.py`,
  `demo1a_target_resolution.py`, `demo1a_git_reader.py`, `demo1a_run_entrypoint.py`,
  `demo1a_profile_approval_gate.py`, `demo1a_assessment_package_writer.py`,
  `demo1a_control_evaluators.py` — read directly, cited by line number in ARCHITECTURE.md.
- `schemas/demo1a_assessment_package.schema.json`, `schemas/demo1a_target_contract.schema.json` —
  read directly.
- `.planning/v4.1-MILESTONE-START-RULINGS.md`, `.planning/v4.0-MILESTONE-AUDIT.md`,
  `.planning/phases/27-certification-the-closing-review-gate/27-CHECKPOINT-DEMO1B-GATE.md`,
  `27-REVIEW-PACKET.md`, `27-08-PLAN.md` — verbatim rulings and measured facts.
- `tests/aa4_suite_netblock.py`, `tests/test_aa4_suite_offline.py` — read directly for coverage
  limits and the sanctioned-imports pattern.
- docs.github.com REST reference pages (git/trees, git/blobs, repos/contents, commits/commits,
  branches/branch-protection, repos/rules, permissions-required-for-fine-grained-personal-access-
  tokens, rate-limits, pagination, api-versions) — fetched 2026-09-27, cross-checked against
  github.blog changelog for API versioning.

### Secondary (MEDIUM confidence)
- `registry/wave2d_evaluator_registry_v1_8.json` and `generated/demo/demo_0_control_support_matrix.json`
  — control names only, cited as candidate (not published) EMS authority; used solely as a leads
  source for plausible GitHub endpoint mappings, never as a resolved requirement.
- GitHub fine-grained-PAT permission labels for rulesets, environments, and vulnerability-alerts
  enablement — reported via a single fetch-and-summarize pass this session, several rows explicitly
  marked unknown/partial.

### Tertiary (LOW confidence)
- ETag/`If-None-Match` conditional-request semantics for this API surface — not confirmed in fetched
  documentation; flagged as unneeded for a single-run scope rather than resolved.
- `src/hayes_verify/pilots/github_collectors.py` — read as unproven reference shape only, not part of
  the demo1a surface, no accompanying test file found.

---
*Research completed: 2026-09-27*
*Ready for roadmap: yes, with the flagged conflicts and gaps carried forward explicitly rather than
resolved by this synthesis*
