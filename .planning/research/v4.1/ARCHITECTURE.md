# Architecture Research — v4.1 DEMO-1B (W1 root cause + live transport integration)

**Domain:** Internal Python governance/evidence-assessment engine (not a web app) — a fail-closed
pipeline that resolves EMS control applicability, acquires evidence, evaluates controls, and seals
an immutable JSON assessment package.
**Researched:** 2026-09-27
**Confidence:** HIGH for W1 root cause and the seam architecture (read directly from shipped source
and schemas); MEDIUM for the live-transport design recommendation (no live transport exists yet in
this tree; recommendation is derived from this codebase's own established patterns, not from an
external spec).

Read-only research. No network call was made. Nothing under `../ems` or `standars/ems` was read;
every EMS-side fact below is cited from `docs/demo1a/DEMO_1A_EMS_AUTHORITY_REQUESTS.md` and the
module docstrings/tests that already measured it against the pinned EMS commit
(`62a8955dc28d9458cd1167fad314926e057c31fc`).

---

## Part 1 — W1 root cause: why every real run resolves UNSUPPORTED/APPLICABILITY_UNRESOLVED

### The decision point, cited

`src/hayes_verify/demo1a_applicability_resolution.py::_entry_refusal` (lines 814-856) is the
function that decides, per control, per real run. Walked in this order for every one of the 80 real
EMS-CTRL-* entries at the pinned commit:

1. `_control_entry_well_formed` — passes (each entry has a `control_id`).
2. `_control_id_shared` — passes (no duplicate ids).
3. `_control_default_applicability_recognised` (line 700) — **passes**. Every real entry's
   `default_applicability_result` is exactly `"APPLICABILITY_UNRESOLVED"`, and the module's own
   docstring (lines 18-24) states why this is forced rather than incidental: EMS's own
   `schemas/archive_assessment_applicability_authority.schema.json` pins
   `default_applicability_result` to a `const` for the whole population.
4. `_not_applicable_rule_present` (line 796) — **fails**. Every real entry's
   `not_applicable_rule` is `null`. The same EMS schema pins `not_applicable_rule` to
   `type: null` for the whole population (module docstring, lines 18-24). Refusal code:
   `EMS_NOT_APPLICABLE_RULE_ABSENT`.

This is the terminal refusal for all 80 controls, for **every** call, regardless of what
`target_classification` is supplied — the rule-presence check is chain position 4, and
`target_classification` is only consulted at chain position 9 (`_entry_refusal`'s final loop,
line 850-854), which this control never reaches. `resolve_control_applicability`'s own docstring
(lines 918-993) states the terminal applicability for every refusal member is the module's own
`APPLICABILITY_UNRESOLVED` constant, "never a value read out of the EMS document."

**Root cause, stated precisely:** applicability is unresolved not because a target-classification
input is missing (that would show up only if a rule existed to evaluate against), but because
**the EMS applicability authority document itself, at the pinned commit, publishes zero
`not_applicable_rule` entries across all 80 controls** — the resolver has nothing to apply a
classification fact *to*. Supplying the eight classification facts perfectly would not move a
single control past `EMS_NOT_APPLICABLE_RULE_ABSENT`.

### The classification-inputs problem is a second, independent blocker

`docs/demo1a/DEMO_1A_EMS_AUTHORITY_REQUESTS.md` § EMSREQ-APPLIC-RULES records, as an EMS fact
measured at the pin: `archive_classification_prerequisites` names eight fields — `production`,
`internet_exposed`, `contains_customer_data`, `ai_enabled`, `owner`, `tier`, `service_criticality`,
`data_classification` — that a rule (if one existed) would need in order to resolve. The same
document's "Hayes-side contract fact" paragraph (lines 22-24) records, as **not an EMS ask**: the
C1-approved `demo1a_target_contract.schema.json` is `additionalProperties: false` (confirmed by
reading it directly — properties are exactly `schema_version`, `contract_kind`,
`authority_domain`, `target_id`, `repository`) and **cannot carry any of the eight fields today**.
This is ruled closed and not re-opened (D22-07, D23-20) — it is recorded, not resolved.

So there are architecturally two independent gaps stacked on top of each other:

1. **EMS-side (governance action, not Hayes code):** no published `not_applicable_rule` exists for
   any of the 80 controls. Chain position 4 refuses before classification facts are ever read.
2. **Hayes-side (code, not governance):** even if EMS published a rule, the target contract schema
   has no field to carry the eight classification facts a rule would need — the contract would have
   to be amended and re-reviewed (a CONTRACT-01 change) before `target_classification` could ever be
   populated from a real target rather than `None`.

### Candidate paths to resolve applicability for this target — classified

| # | Path | What it requires | Classification |
|---|---|---|---|
| A | EMS publishes a real `not_applicable_rule` + `not_applicable_authority` for one or more of the 21 profiled controls, in the exact recognised shape (`_rule_keys_recognised`/`_rule_kind_recognised`/`_authority_keys_recognised`, `RECOGNISED_NOT_APPLICABLE_RULE_KIND` = `HAYES_HYPOTHETICAL_CLASSIFICATION_MATCH_V1`) | An EMS governance action at a new pinned commit. The Hayes resolver already recognises this shape (it exists today only as a **Hayes-declared hypothetical**, D22-08, proven reachable by a throwaway fixture, never by real EMS data) | **EMS governance** |
| B | EMS republishes `default_applicability_result` as something other than the schema-pinned const | Would require EMS to change its own schema's `const` constraint — same governance action, deeper | **EMS governance** |
| C | Hayes amends `demo1a_target_contract.schema.json` to carry the eight classification fields, then populates `target_classification` from a real, developer-attested source (never inferred) | A CONTRACT-01-shaped schema amendment + a developer ruling on where the eight facts come from (attestation, not measurement — Hayes cannot measure "is this internet-exposed" from git objects) | **Hayes code**, but produces nothing on its own without path A also happening (chain position 4 still refuses first) |
| D | Do nothing; run as built | Certain: 21/21 UNSUPPORTED via `APPLICABILITY_UNRESOLVED` → the profile's `when_authority_absent` fallback (`demo1a_profile_approval_gate.outcome_when_authority_absent`) | Already selected as the honest baseline (D22-07: "Build it; unresolved is the honest result") |

**No path exists within current EMS authority (the pinned commit as published) to resolve
applicability for this or any target.** Every one of the 80 real entries is schema-locked to
`APPLICABILITY_UNRESOLVED` by EMS's own schema; nothing in Hayes's power changes that without a
fresh EMS commit publishing real rules (Path A). This is the diagnosis the v4.1 first phase must
hand the developer at its blocking gate (Q1 ruling: "Diagnose first, then gate").

### What the run looks like without a resolved applicability rule

The refusal does not stop the run — it is absorbed by the already-shipped authority-absent
fallback. `demo1a_profile_approval_gate.py:767-786` (`outcome_when_authority_absent`) maps every
one of `AUTHORITY_ABSENT_REASONS` (all fourteen non-resolving `RESOLUTION_CODES`, including
`EMS_NOT_APPLICABLE_RULE_ABSENT`) onto the profiled control's own declared `when_authority_absent`
value — which for the approved 21-control profile is `UNSUPPORTED` for every control (measured in
the v4.0 audit's fixture golden: `per_state_counts.UNSUPPORTED: 21`). So a live run, exactly like
the fixture run, will resolve **all 21 controls UNSUPPORTED**, not crash and not leave anything
ungoverned — the fail-closed discipline holds; it just certifies nothing about the target.

---

## Part 2 — Live read-only transport integration

### 2.1 The seam already exists; a live transport is a new implementation behind it, not a rewrite

`src/hayes_verify/demo1a_evidence_acquisition.py` (`acquire_repository_evidence`) is a **pure**
orchestrator (import closure `{__future__, typing}` only, enforced by
`test_evidence_acquisition_import_closure_is_allowlisted`) that consumes evidence through four
zero-argument `Protocol` seams: `ProfileProvider`, `TargetProvider`, `RepositoryEvidenceProvider`,
`PlatformEvidenceProvider` (lines 214-289). It never imports either concrete provider
(`test_evidence_acquisition_does_not_import_its_providers`). This is the integration point: **a
live transport is a new class implementing `RepositoryEvidenceProvider.__call__(self) -> dict`
and `PlatformEvidenceProvider.__call__(self) -> dict`, constructed with every capability bound at
`__init__` time**, exactly mirroring `demo1a_repository_evidence_provider.RepositoryEvidenceSource`
and `demo1a_platform_evidence_provider.PlatformEvidenceSource`. No change to
`demo1a_evidence_acquisition.py`, `demo1a_control_collectors.py` or `demo1a_run_entrypoint.py`'s
pipeline composition (`_run_pipeline`) is needed to plug it in — `main()` and
`build_fixture_providers()` are the only call sites that construct concrete providers, and a live
equivalent is a sibling constructor, not a change to the pipeline.

### 2.2 Confirmed transport shape: read-only GitHub REST/API, not a local git clone

Two independent developer-ruled records fix this, not an inference:

- `27-REVIEW-PACKET.md` § CLASSES: "Not verified... whether a read-only GitHub API run could
  actually reach `EMS_REPOSITORY_EVIDENCE` or `EMS_PLATFORM_EVIDENCE` in practice."
- `27-CHECKPOINT-DEMO1B-GATE.md` § AUTHZ (adopted as drafted): "Read-only GitHub API access to
  that repository only."

So the transport is the GitHub REST (or GraphQL) API, over HTTPS, never a local `git fetch`/`git
clone` of the target. This has an architectural consequence the milestone must decide explicitly:
**`demo1a_target_resolution.py`'s entire five-check chain (`TargetRegistration`, `read_commit`,
`resolve_ref` via `demo1a_git_reader`) is local-git-shaped** — it walks a `repository_root: Path`
that must already be a confirmed local git toplevel. A GitHub-API-only transport has no local git
object store for the target, so **target identity resolution needs a parallel live-shaped
implementation**, not a reuse of `demo1a_target_resolution.py` as it stands. The natural mirror,
preserving D24-04's one-code-per-failure-mode discipline:

| Existing fixture check | Live-API equivalent |
|---|---|
| `TARGET_SHA_TOO_SHORT` (`_commit_sha_is_full_length`) | Unchanged — pure string check, no transport needed |
| `TARGET_REPOSITORY_NOT_REGISTERED` | A registration record naming `owner/repo` instead of a local root |
| `TARGET_REPOSITORY_SUBSTITUTED` (root-commit identity) | `GET /repos/{owner}/{repo}` returning the repository's own `id`/`node_id`, compared against a registered value — the API's analogue of "this is the same repository, not a same-named substitute" |
| `TARGET_OBJECT_MISSING` (`read_commit`) | `GET /repos/{owner}/{repo}/commits/{sha}` (or the Git Data API's `GET /repos/{owner}/{repo}/git/commits/{sha}`) resolving 200 |
| `TARGET_REF_MOVED` (`resolve_ref`) | Not applicable in the same shape — DEMO-1B pins an exact SHA and never re-reads a moving ref; this check's live analogue is closer to "the commit predates or belongs to a ref the API reports for the repository," and needs its own developer ruling on what "moved" means for a one-shot external run rather than being ported as-is |

This table is the open design fork for the transport phase to resolve with its own ruling — it is
not resolved by this research. **Recommendation:** build a new, small module (e.g.
`demo1a_live_target_resolution.py`) with the same first-match-wins, named-refusal-code shape as
`demo1a_target_resolution.py`, rather than trying to bend the git-reader-shaped module to serve two
transports. Keep the same `TargetResolutionRefusedError`-carrying contract so `_run_pipeline`'s
error handling in `demo1a_run_entrypoint.py` needs no change beyond which resolver `main()` wires
in for a live run.

### 2.3 The `RepositoryEvidenceProvider`/`PlatformEvidenceProvider` seams themselves transport cleanly

Unlike target resolution, the two evidence-provider Protocols are already transport-agnostic by
contract (`demo1a_evidence_acquisition.py:246-289`): a zero-argument callable returning
`{"records": ..., "missing_paths"/"read_error": ..., "commit_sha": ...}`. A live provider:

- Repository evidence: one call per declared evidence path, via the GitHub Contents API
  (`GET /repos/{owner}/{repo}/contents/{path}?ref={sha}`, base64-decoded) or the Git Data API
  (`GET .../git/blobs/{sha}` after a tree walk) — either satisfies the same envelope shape
  `RepositoryEvidenceSource.__call__` already returns (lines 203-239): `records`, `missing_paths`
  (a 404 for a declared path is a missing-path disclosure, exactly as an absent blob today —
  never dropped, per the existing module docstring's own discipline), `read_error`, and
  `commit_sha` (read back from the API response, never assumed — mirrors D24-10's existing
  commit-mismatch check in `demo1a_evidence_acquisition._repository_commit_matches_the_contract`,
  which needs no change to keep enforcing "evidence about the contracted commit or nothing").
- Platform evidence: one call per platform check the two profiled controls need
  (EMS-CTRL-022, EMS-CTRL-042 — branch-protection/ruleset-shaped checks, per
  `platform_response_*.json` fixture naming), via the corresponding read-only GitHub endpoint
  (e.g. `GET /repos/{owner}/{repo}/branches/{branch}/protection`).
- **Digest recomputation, unchanged in spirit (ACQUIRE-03).** Both existing providers recompute
  `content_sha256` from bytes actually read, never from a caller-declared digest
  (`build_repository_evidence_record`, `build_platform_evidence_record`). The live providers must
  keep this: hash the raw response bytes (or the canonicalised JSON, for the platform class,
  exactly as `build_platform_evidence_record` already canonicalises with
  `json.dumps(response, sort_keys=True)`), never trust a digest the API or a cassette file declares.

### 2.4 The schema-level blocker a live provider hits immediately: the `fixture:` marker

Both the acquisition orchestrator and the assessment-package schema hard-pin evidence provenance to
fixtures today, and this is deliberate, not an oversight:

- `demo1a_evidence_acquisition.py:448-458` (`_every_record_is_fixture_marked`) refuses any record
  whose `source` does not start with `FIXTURE_SOURCE_PREFIX = "fixture:"` — chain position 7,
  described in the module docstring as "the chain's cheapest and most consequential record check:
  an unmarked record is the one that could later be read as live evidence."
- `schemas/demo1a_assessment_package.schema.json:168-174` pins `evidence_record.source` to the
  regex `^fixture:[^ \t\r\n]+$`, with the comment: "T-21-24: every v4.0 evidence record's source is
  marked `fixture:` so it can never be read as live evidence."

**A live provider producing a `source` such as `github-api:owner/repo@sha:path` will be refused at
both of these gates as built.** This is not a bug to route around; it is the exact fail-closed
control the milestone needs to widen *deliberately, under its own review* — mirroring how CONTRACT-
01/02/03 were each built and reviewed in Phase 21. Concretely, the transport phase's own plan must:

1. Amend `demo1a_assessment_package.schema.json`'s `source` pattern to admit a second, equally
   explicit marker for live evidence (e.g. `^(fixture|live_github_api):[^ \t\r\n]+$`), with a
   negative-control test proving an unmarked or wrongly-prefixed `source` still refuses.
2. Widen (never remove) `demo1a_evidence_acquisition._every_record_is_fixture_marked` and its
   `FIXTURE_SOURCE_PREFIX` constant to a small, explicit, named set of recognised marker prefixes —
   following the same "recognised, not guessed" discipline `demo1a_applicability_resolution.py`
   already uses for `RECOGNISED_NOT_APPLICABLE_RULE_KIND`. The enforcing test is the direct
   descendant of `test_evidence_record_class_out_of_scope`'s reasoning: a record carrying neither
   marker must still refuse.
3. Amend `demo1a_target_contract.schema.json`'s two pinned `const`s — `authority_domain:
   "DEMO_1A_FIXTURES_ONLY"` and `repository.repository_kind: "FIXTURE_REPOSITORY"` — to admit a new,
   equally explicit live-domain value (this schema's own description already anticipates this: "a
   live repository kind is a contract change for a later phase's own review, not a value this
   schema admits").

All three are **Hayes-code changes with their own named tests**, not EMS asks, and all three are
naturally scoped to the transport phase rather than the W1 diagnosis phase (W1 stays fixture-only
per Q1's ruling).

### 2.5 Retained evidence, provenance, and deterministic replay without re-fetch

The milestone's own requirement — "replay from recorded responses, never re-fetch" — has a direct
precedent already shipped: `demo1a_platform_evidence_provider.PlatformEvidenceSource` reads
*committed, authored* `platform_response_*.json` cassette files rather than calling anything live,
and its record's `source` already carries the fixture's own repository-relative path. The
recommended live-transport design generalizes that same cassette shape to a *runtime-recorded*
cassette:

1. **At acquisition time** (the one authorized run only), the live provider makes each read-only
   HTTP call once and persists the raw response — method, URL, status, a minimal header subset,
   the response body, and the instant retrieved — as one retained artifact per call, alongside the
   sealed package rather than inside it (the frozen `$defs/evidence_record` is six fields only; it
   is not amended to carry raw HTTP metadata, matching the existing rule that a `commit_sha` or
   HTTP status is "not a value the frozen record carries" without its own ruling, per D24-10's
   precedent of keeping such facts *beside* the record rather than inside it).
   Recommended location: `evidence/demo1a_runs/<run_id>/retained_responses/` — under the same
   gitignored, credential-sweep-exempt run-output root `demo1a_run_entrypoint.RUN_OUTPUT_ROOT`
   already uses (`evidence/demo1a_runs/`), so no new gitignore or sweep-boundary decision is
   needed.
2. **The evidence record's `content_sha256`** is still computed from the bytes actually read (per
   §2.3), and its `source` field should additionally identify which retained-response artifact it
   came from (e.g. embedding the artifact's own filename or a content-addressed id), so a human
   auditor can walk from a control result to the evidence record to the exact raw response —
   provenance in the CLAUDE.md sense: an executable/inspectable link, not an assertion.
3. **Replay** (`demo1a_run_entrypoint.replay_sealed_package`) already takes its two evidence seams
   from the caller, never constructs them itself (module docstring, "The two evidence seams... are
   injected"). For a live-acquired package, the caller passes a **third provider
   implementation** — a "recorded-response replay provider" that reads the retained artifacts from
   step 1 and reconstructs the same envelope shape the live provider produced, making **no HTTP
   call at all**. This is architecturally identical to how `PlatformEvidenceSource` already reads
   committed fixtures instead of a live source; the retained-response replay provider is the same
   pattern pointed at the run's own retained artifacts instead of `tests/fixtures/demo1a/platform/`.
   No change to `_run_pipeline`, `run_assessment`, or `replay_sealed_package` themselves is needed —
   they already accept whichever seam the caller constructs.
4. **A new test is the enforcing check** for "replay never re-fetches": construct the
   recorded-response replay provider with a poisoned/absent network (or simply assert it imports no
   HTTP-capable module and opens no socket, mirroring `demo1a_platform_evidence_provider.py`'s own
   "acquisition path opens no in-process socket while the netblock is installed" control) and prove
   `replay_sealed_package` still reproduces the sealed package byte-for-byte modulo D3's three
   volatile pointers (`packages_agree_except_volatile`, already shipped).

### 2.6 Where the credential boundary sits

Confirmed by ruling (v4.1 start rulings Q4, adopted verbatim): **"You, via a `!` command... you run
it yourself with `! <command>` and supply the read-only credential in your own environment. No
agent ever holds the token or starts the run."** Architecturally:

- The live transport module is constructed inside the process the developer starts (a `-m
  hayes_verify.demo1a_run_entrypoint`-shaped invocation, or a small dedicated live-run script), not
  inside any agent process.
- The credential is read from the developer's own shell environment (e.g. an env var such as
  `GITHUB_TOKEN`), never accepted as a CLI argument (which would land in process listings/shell
  history more readably than an env var) and never written to the sealed package, a log, or a
  retained-response artifact. This needs its own named test: a redaction sweep over every retained
  artifact and every sealed package field, proving the credential substring never appears — the
  same "named enforcing check" discipline CLAUDE.md's threat-model rule requires, and the same
  shape as this repository's existing credential sweep already referenced in project memory
  (`in-repo-basetemp-trips-credential-sweep`).
- Only the live transport module may hold this capability. Every other module in the existing
  pipeline stays exactly as pure/impure as it is today — the credential never reaches
  `demo1a_evidence_acquisition.py` (still `{__future__, typing}` only) or
  `demo1a_control_evaluators.py`.
- **Credential form is an open question this research does not settle.** Two shapes exist as
  precedent in this repository, neither proven for a live run: (a) `aa4_github_app_launcher.py`'s
  GitHub App / installation model (App `4738698`, installation `157004879`), which needs the app
  installed on the target repository — an operational step on an external, developer-owned repo
  that is not evidenced anywhere in the DEMO-1B rulings; (b) a fine-grained, read-only personal
  access token scoped to `contents:read` (and whatever the platform class needs, e.g.
  administration:read for branch protection), which needs no app installation and matches "you...
  supply the read-only credential in your own environment" more directly. **Recommendation:** (b),
  raised as an explicit item at the go/no-go gate rather than assumed.
- `src/hayes_verify/pilots/github_collectors.py` is an existing, **unproven** (no accompanying test
  file found) pattern in this repository that shells out to the `gh` CLI (`subprocess.run(["gh",
  "api", ...])`) for read-only GitHub calls, using `gh`'s own stored authentication rather than a
  raw HTTP client. It is read here as reference shape only and is not imported by the recommended
  design (it lives under `pilots/`, is not part of the demo1a surface, and its default-branch
  discovery targets a different use case). Two viable transport implementations exist, both
  read-only:
  - **`gh api` subprocess, GET-only** — mirrors `demo1a_git_reader.py`'s own verb-allowlist
    discipline almost exactly (an `ALLOWED_GH_METHODS = frozenset({"GET"})`-shaped guard, refusing
    before the argv is built), reuses a binary already present in this environment, adds no new
    third-party dependency, and inherits this repository's existing subprocess-allowlist review
    pattern almost verbatim.
  - **Direct HTTPS via the stdlib (`urllib.request` + `ssl`)** — no dependency on an external CLI
    tool being installed/authenticated in whatever environment runs the live command, but is a
    materially different capability shape from anything else in this tree (no other shipped module
    opens a socket) and needs its own from-scratch review of TLS verification, timeout, and
    redirect handling.
  **Recommendation:** the `gh api` subprocess approach, for consistency with this codebase's
  established verb-allowlist review pattern and because it needs no new dependency; flag both as
  options for the transport phase's own plan rather than deciding here.

### 2.7 New components vs modified components

**New (built fresh in the transport phase):**

- A live repository-evidence provider (`RepositoryEvidenceProvider` implementation) — new module,
  e.g. `demo1a_live_github_repository_provider.py`.
- A live platform-evidence provider (`PlatformEvidenceProvider` implementation) — new module, e.g.
  `demo1a_live_github_platform_provider.py`.
- A live target-identity resolver (§2.2) — new module, e.g. `demo1a_live_target_resolution.py`.
- A retained-response writer (persists raw HTTP responses under `evidence/demo1a_runs/<run_id>/
  retained_responses/` with provenance) and a matching recorded-response replay provider that reads
  those artifacts back — two new small modules or one module exposing both roles.
- A credential-redaction sweep test, proving no retained artifact or sealed package carries the
  token substring.
- A go/no-go checkpoint record (`checkpoint:human-verify`, `gate="blocking"`), mirroring
  `27-CHECKPOINT-DEMO1B-GATE.md`'s own committed-ruling shape — never agent-authored, never
  auto-approved.

**Modified (existing, load-bearing, schema/contract changes only — pipeline code untouched):**

- `schemas/demo1a_assessment_package.schema.json` — widen `evidence_record.source`'s pattern to
  admit a second, explicit live marker prefix, with its own negative-control test.
- `schemas/demo1a_target_contract.schema.json` — add a live `authority_domain` / `repository_kind`
  value alongside the existing fixture-only consts, with its own negative-control test proving the
  old fixture-only values still validate unchanged.
- `demo1a_evidence_acquisition.py` — widen `FIXTURE_SOURCE_PREFIX`/`_every_record_is_fixture_marked`
  to a named, closed set of recognised marker prefixes (never removed, never loosened to "anything
  goes").
- `demo1a_run_entrypoint.main()` (or a new sibling entry function) — construct the live providers
  and the live target resolver instead of `build_fixture_providers()`'s fixture ones, gated by
  which authority domain the target contract declares. `_run_pipeline` itself needs no change
  (§2.1).

**Untouched by design (the point of the seam architecture):**

- `demo1a_evidence_acquisition.py`'s pure orchestrator logic and its ten-check chain.
- `demo1a_control_collectors.py`, `demo1a_control_evaluators.py`.
- `demo1a_assessment_package_writer.py`'s sealing mechanism (exclusive temp create → fsync →
  hard-link publish; confinement walk).
- `demo1a_run_entrypoint._run_pipeline`'s stage composition and exit-code contract.

---

## Recommended build order

The v4.1 start rulings already fix the top-level order (Q1: diagnose before gate before transport
before run); this section only orders the *internal* steps of the transport and gate stages, which
the rulings leave open.

1. **W1 diagnosis (fixture-only), ending at a blocking gate.** Deliver exactly Part 1 above as a
   written record — the precise chain position, the schema-const root cause, the candidate-path
   table classified EMS-governance vs Hayes-code — and stop for the developer's ruling before
   anything below is built. No code changes in this step.
2. **Contract/schema amendments (Hayes-code, reviewed like Phase 21's CONTRACT-01..03).** Widen the
   two schemas named in §2.4/§2.7 *before* writing any live provider, so the live provider's own
   tests can assert against the final schema shape rather than a moving target. Each amendment
   ships with its own negative-control test proving the old fixture-only shapes still validate and
   still refuse what they refused before.
3. **Live transport, proven on fixtures (never exercised live).** Build the three new provider/
   resolver modules (§2.2, §2.3) plus the retained-response writer and replay provider (§2.5)
   against a local mock HTTP server or a recorded-cassette test double — never real GitHub. Prove,
   with named tests: (a) every seam is zero-argument at the public boundary, mirroring
   `test_every_repository_seam_call_signature_is_zero_argument`; (b) digest recomputation from
   bytes actually read, never a declared digest; (c) the credential-redaction sweep (§2.6); (d) the
   commit-mismatch check still refuses a live seam bound to the wrong commit (D24-10's existing
   test already covers this at the orchestrator level — extend its fixture set to include a live
   seam double rather than writing a parallel check); (e) replay from retained responses alone,
   with no network-capable import reachable and no socket opened while
   `tests/aa4_suite_netblock.py`'s block is installed.
4. **Go/no-go checkpoint (`checkpoint:human-verify`, blocking).** Mirrors
   `27-CHECKPOINT-DEMO1B-GATE.md`'s committed-ruling shape exactly: every item unruled until the
   developer answers, never agent-authored, never auto-approved regardless of
   `workflow.auto_advance`. Presents: the transport's own test results, the credential form
   decided in step 2/3, and a restatement that the run will still resolve 21/21 UNSUPPORTED unless
   Q1's gate produced a different EMS ruling.
5. **Developer-started run.** The developer runs the agent-prepared command with `! <command>` and
   supplies the credential in their own environment (§2.6). The agent never holds the token and
   never starts the run itself.
6. **DEMO-1 acceptance certification.** The developer's ruling on whether the sealed package meets
   the charter's acceptance criterion — never a compliance conclusion about the target, never an
   aggregate score, mirroring the existing DEMO-1A `CERT` item's shape in
   `27-CHECKPOINT-DEMO1B-GATE.md`.

**Dependency notes on this order:** step 2 must precede step 3 because the live provider's records
cannot validate against schemas that still hard-pin `fixture:`/`FIXTURE_REPOSITORY`. Step 3 must
fully precede step 4, because the go/no-go gate's entire content is "here is what was proven on
fixtures" — there is nothing to gate on before the transport exists and is tested. Step 1 has no
code dependency on 2/3 and can run first exactly as ruled, but its output (whether EMS governance
is asked to act, and whether the developer wants to wait for that before running) may change
whether step 5 is worth running at all — which is exactly why Q1 puts it first.

---

## Anti-Patterns to avoid in this phase

### Loosening the `fixture:` marker instead of widening it to a named second marker

**What could go wrong:** relaxing `_every_record_is_fixture_marked` or the schema's `source`
pattern to "anything non-empty" to unblock the live provider quickly.
**Why it's wrong:** this is exactly the control the module docstring says exists "so a record can
never be read as live evidence downstream" — loosening it to admit anything defeats the one gate
that currently makes "this evidence is real" a structural, checkable claim rather than a comment.
**Do this instead:** a closed, named set of exactly two recognised prefixes, each with its own
positive and negative test, per §2.4.

### Treating the live-evidence-class ruling as if it authorizes building four more provider seams

**What could go wrong:** reading "All six classes" (CLASSES ruling) as license to also build
service/organizational/application/EMS acquisition seams in this milestone.
**Why it's wrong:** the v4.1 start rulings (Q2) explicitly rule the opposite — "Leave UNSUPPORTED,
disclosed... no new seams" — the six-class scope declaration is about what the run *declares* in
scope, not what Hayes acquires for.
**Do this instead:** build exactly the two providers named in §2.3; the other four resolve
`UNSUPPORTED` through the existing `outcome_when_authority_absent` fallback, unchanged.

### Reusing `demo1a_target_resolution.py` unmodified for a live target

**What could go wrong:** passing a live `owner/repo` string into `TargetRegistration.repository_root`
somehow, or shimming the git-reader calls to hit a shallow local clone just to avoid writing a new
resolver.
**Why it's wrong:** the ruled transport is "read-only GitHub API access... only" — a local clone
(even shallow, even read-only from GitHub's perspective) is a different, unruled capability, and
silently substituting it is exactly the kind of "the design makes it impossible" unenforced claim
CLAUDE.md's threat-model rule exists to catch.
**Do this instead:** build the parallel live resolver named in §2.2, or bring the git-vs-API
question back to the developer explicitly if a local mirror is actually preferred.

---

## Sources

- `src/hayes_verify/demo1a_applicability_resolution.py` (module docstring lines 1-63; `_entry_refusal`
  lines 814-856; `resolve_control_applicability` lines 911-1002)
- `docs/demo1a/DEMO_1A_EMS_AUTHORITY_REQUESTS.md` (§ EMSREQ-APPLIC-RULES, "Hayes-side contract fact")
- `schemas/demo1a_target_contract.schema.json` (full file — `additionalProperties: false`, pinned
  `authority_domain`/`repository_kind` consts)
- `schemas/demo1a_assessment_package.schema.json` (lines 150-178 — `evidence_record` shape and the
  `^fixture:...` pattern, T-21-24)
- `src/hayes_verify/demo1a_evidence_acquisition.py` (module docstring; `_ACQUISITION_CHECKS` lines
  176-194; `_every_record_is_fixture_marked` lines 448-458; the four `Protocol` seams lines 214-289)
- `src/hayes_verify/demo1a_repository_evidence_provider.py`,
  `src/hayes_verify/demo1a_platform_evidence_provider.py` (full files — envelope shape, digest
  recomputation, zero-argument contract)
- `src/hayes_verify/demo1a_target_resolution.py` (full file — five-check chain, git-reader coupling)
- `src/hayes_verify/demo1a_git_reader.py` (lines 1-150 — four-verb allowlist, subprocess hardening)
- `src/hayes_verify/demo1a_run_entrypoint.py` (full file — `_run_pipeline`, `replay_sealed_package`,
  `build_fixture_providers`, `main`)
- `src/hayes_verify/demo1a_profile_approval_gate.py` (`outcome_when_authority_absent` lines 767-786)
- `src/hayes_verify/demo1a_assessment_package_writer.py` (seal mechanism, confinement walk)
- `src/hayes_verify/aa4_github_app_launcher.py` (GitHub App precedent, lines 1-60 — not proven for
  a live run)
- `src/hayes_verify/pilots/github_collectors.py` (lines 1-90 — `gh api` subprocess precedent, read
  as reference shape only, unproven, not imported)
- `.planning/v4.0-MILESTONE-AUDIT.md` (W1 measurement, frontmatter and § Integration and flows)
- `.planning/v4.1-MILESTONE-START-RULINGS.md` (Q1-Q4 verbatim rulings)
- `.planning/phases/27-certification-the-closing-review-gate/27-CHECKPOINT-DEMO1B-GATE.md` (§
  CLASSES, § AUTHZ dispositions)
- `.planning/phases/27-certification-the-closing-review-gate/27-REVIEW-PACKET.md` (§ CLASSES, §
  AUTHZ, § SCOPE draft text)
- `CLAUDE.md` (§ Threat models — the "named enforcing check" rule this document's recommendations
  are written to satisfy)

---
*Architecture research for: Hayes Verify v4.1 DEMO-1B*
*Researched: 2026-09-27*
