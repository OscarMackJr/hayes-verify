# Stack Research — v4.1 DEMO-1B Live Read-Only GitHub Transport

**Domain:** A single read-only HTTP transport to GitHub's REST API, feeding two existing
fixture-backed, zero-argument evidence-provider seams (`demo1a_repository_evidence_provider.py`,
`demo1a_platform_evidence_provider.py`) for exactly one authorized run against
`https://github.com/oscarmackjr-twg/RiskMVP` at `42aa362c76980a934fbaa470e603b48c7ef4b0b7`.
**Researched:** 2026-09-27
**Confidence:** HIGH for endpoint shapes, versioning, rate limits, pagination (verified against
docs.github.com with URLs below). MEDIUM for exact fine-grained-PAT permission set (verified
per-endpoint against GitHub's own permission tables, but the *mapping* of EMS-CTRL-022/042 to
specific GitHub features is inferred, not sourced from EMS authority — flagged below).

## Recommended Stack

### Core Technologies

| Technology | Version | Purpose | Why Recommended |
|------------|---------|---------|------------------|
| `urllib.request` (stdlib) | Python 3.12.10 (repo's `.venv`; `requires-python = ">=3.11"`) | HTTPS GET transport to `api.github.com` | `pyproject.toml` is byte-frozen by project rule (guard-hook-enforced: editing it is denied outright). A new runtime dependency is a cost the milestone doesn't need to pay — every endpoint this milestone needs is a single authenticated `GET`, which `urllib.request.urlopen()` + `ssl.create_default_context()` (its default, TLS-verifying) handles with no additional install. `requests`/`httpx` add nothing this scope needs: no multipart, no connection pooling across many hosts, no async. |
| `json` (stdlib) | — | Decode REST JSON bodies | Already an approved import surface elsewhere in the repo's pure/impure boundary conventions (`demo1a_platform_evidence_provider.py` already imports it). |
| `base64` (stdlib) | — | Decode blob/content payloads (`encoding: "base64"`) | Trees/Blobs and Contents responses are base64-encoded; no third-party codec needed. |
| `hashlib` (stdlib) | — | Recompute `content_sha256` from raw bytes (ACQUIRE-03 pattern) | Matches the existing digest-recomputation-never-trust discipline both current providers already implement. |

### Supporting Libraries

None. Nothing beyond the four stdlib modules above is needed for the transport itself. See
§ What NOT to Use for the third-party clients this deliberately excludes.

### Development Tools

| Tool | Purpose | Notes |
|------|---------|-------|
| `unittest.mock` (stdlib) | Fixture-proving the transport without a socket | Inject a fake `http.client.HTTPResponse`-shaped object, or monkey-patch the one low-level "issue this GET" function, so `tests.aa4_suite_netblock`'s in-test socket block (already used by both existing providers) is never touched by the transport's own test suite. |
| `tests/aa4_suite_netblock.py` (existing, in-repo) | Proves the transport's *tests* open no socket | Same discipline the two existing providers already carry; the transport module needs its own version of `test_the_acquisition_path_opens_no_socket_while_the_netblock_is_installed`, but structured so the one real network call (the live run itself) is isolated behind a single injectable low-level function — never the whole transport class — so that function, and only it, is what the developer's `! <command>` run exercises live and every other test proves absent. |

## Recommended Design: One Injectable Seam, Not a New Provider Contract

Both existing providers are **zero-argument callables** (`__call__(self) -> dict`) whose capability
is bound entirely at `__init__` time — proven by
`test_every_repository_seam_call_signature_is_zero_argument` and
`test_every_platform_seam_call_signature_is_zero_argument`. The live transport should slot in as an
**alternative constructor argument to the existing provider classes** (or a sibling class with the
same envelope shape), not a redesign of the acquisition orchestrator
(`demo1a_evidence_acquisition.py`), which is pure, capability-free, and calls its four seams through
`Protocol`s it does not otherwise know the shape of.

Concretely, the repository provider's local-git shape maps onto GitHub's REST git-object endpoints
almost one-for-one:

| Existing fixture/local-git seam | Verb it reaches | Live GitHub REST equivalent |
|---|---|---|
| `walk_blobs(commit_sha, repository_root=...)` — commit's whole blob inventory, `{path: (mode, blob_sha)}` | `cat-file` (via `demo1a_git_reader`) | `GET /repos/{owner}/{repo}/git/trees/{tree_sha}?recursive=1` — **not** the commit SHA directly (see caveat below) |
| `read_blob_bytes(blob_sha, repository_root=...)` | `cat-file` | `GET /repos/{owner}/{repo}/git/blobs/{file_sha}` |
| (new — commit existence/identity) | n/a locally | `GET /repos/{owner}/{repo}/commits/{ref}` — verifies the exact SHA exists and yields `commit.tree.sha` for the tree call above |

**Caveat, load-bearing.** GitHub's own parameter description for `tree_sha` reads "The SHA1 value or
ref (branch or tag) name of the tree" (docs.github.com/en/rest/git/trees) — it does **not** document
accepting a raw commit SHA. The safe, doc-supported sequence is therefore two calls, not one:
`GET commits/{sha}` → read `.commit.tree.sha` → `GET git/trees/{that_tree_sha}?recursive=1`. This
also gives the transport commit metadata (author, committer, message) essentially for free, which is
useful provenance to carry alongside `commit_sha` in the envelope the same way the fixture provider
already does (D24-10's `commit_sha` member).

For the two platform-evidence controls (`EMS-CTRL-022`, `EMS-CTRL-042`), the fixture responses in
`tests/fixtures/demo1a/platform/*.json` are entirely synthetic placeholders
(`"ems_ctrl_022_synthetic_observation"`) with no real endpoint bound yet. From the evaluator registry
(`registry/wave2d_evaluator_registry_v1_8.json`), `EMS-CTRL-022` is named "Security Advisory
Monitoring" (family `github_security_monitoring`) and `EMS-CTRL-042` is named "IaC Security Scanning"
(family `dependency_supply_chain`). **This is a LOW-confidence lead, not a resolved mapping** — it is
inferred from control names in a registry file, not read from EMS control-catalog authority (which
this research is scoped not to touch). Two plausible REST sources exist and are both cheaply
reachable read-only:

- `GET /repos/{owner}/{repo}` — its `security_and_analysis` object (secret scanning, Dependabot
  security updates, etc.) needs only `Metadata: read` (i.e., no extra permission grant at all).
- `GET /repos/{owner}/{repo}/dependabot/alerts` and `GET /repos/{owner}/{repo}/code-scanning/alerts`
  — each needs its own named fine-grained permission (`Dependabot alerts: read-only` and
  `Code scanning alerts: read-only` respectively — confirmed rows below), separate from
  Contents/Metadata.

Resolving which of these (if either) actually answers EMS-CTRL-022/042 is a Phase-25-collector-level
question, not a transport-stack question, and should be flagged for the phase that designs the live
platform collector, not decided here.

### GitHub REST endpoints, verified

| Endpoint | Method | Purpose | Fine-grained permission (verified) |
|---|---|---|---|
| `/repos/{owner}/{repo}/commits/{ref}` | GET | Verify the exact commit exists; get its tree SHA and commit metadata | `Contents: read` |
| `/repos/{owner}/{repo}/git/trees/{tree_sha}?recursive=1` | GET | Full path→blob-SHA inventory of the commit's tree (mirrors `walk_blobs`) | `Contents: read` |
| `/repos/{owner}/{repo}/git/blobs/{file_sha}` | GET | One declared path's raw bytes, base64-encoded (mirrors `read_blob_bytes`) | `Contents: read` |
| `/repos/{owner}/{repo}/contents/{path}?ref={sha}` | GET | Alternative single-file read at a ref; **not recommended** for this transport (see below) | `Contents: read` |
| `/repos/{owner}/{repo}` | GET | Repository settings/metadata, including `security_and_analysis` | `Metadata: read` (always available) |
| `/repos/{owner}/{repo}/branches/{branch}/protection` | GET | Branch protection settings | `Administration: read` — **elevated**, see below |
| `/repos/{owner}/{repo}/rules/branches/{branch}` | GET | Active repository rulesets applying to a branch | `Metadata: read` |
| `/repos/{owner}/{repo}/rulesets` | GET | All repository rulesets | `Metadata: read` |
| `/repos/{owner}/{repo}/dependabot/alerts` | GET | Dependabot alert list | `Dependabot alerts: read` — separate named permission |
| `/repos/{owner}/{repo}/code-scanning/alerts` | GET | Code scanning alert list | `Code scanning alerts: read` — separate named permission |

**Why Trees+Blobs over Contents for repository evidence.** The Contents API
(`/repos/{owner}/{repo}/contents/{path}?ref=`) folds "does this path exist at this ref" and "read its
bytes" into one call per path, and is capped at 1,000 entries for a directory listing and 100 MB per
file, with files 1–100 MB losing their `content` field entirely (only `raw`/`object` media types
work). The existing local-git seam design instead does one inventory walk
(`walk_blobs`) followed by one read per *declared* path (`read_blob_bytes`) — cheaper (one Trees call
covers all fifteen declared repository-evidence paths at once, with up to 100,000 entries / 7 MB
before truncation) and structurally identical to what `RepositoryEvidenceSource.__call__` already
does. Preserving that shape keeps the acquisition orchestrator's `missing_paths` /
`commit_sha`-comparison logic (D24-10) unchanged for a live transport, rather than rederiving it
against a different envelope shape.

**Branch protection is genuinely a different permission tier.** `GET
.../branches/{branch}/protection` is listed under the **Administration** repository permission at
**read** access level (not write) — confirmed directly against GitHub's own permission table
(`#administration` anchor), which lists the ten protection-detail GET endpoints as `read` rows
distinct from the ~22 write rows (PUT/PATCH/POST/DELETE) under the same permission. A read-only PAT
*can* read branch protection — but only if the token additionally grants `Administration: Read-only`,
which is a materially more sensitive grant than `Contents`/`Metadata` (Administration also gates
collaborator and webhook management endpoints, even though none of those are reachable at
"read-only"). **Recommendation: do not request `Administration: Read-only` unless a specific
in-scope control genuinely needs branch-protection or ruleset data that `Metadata: read`'s
`/rules/branches/{branch}` and `/rulesets` rows cannot already answer** (those two *are* under
`Metadata`, not `Administration` — verified directly). Given W1's measured fact that a real run as
built currently resolves all 21 controls `UNSUPPORTED` at applicability, granting the broadest
permission set "just in case" is precisely the unminimized posture CLAUDE.md's `EVENT scope`
discipline exists to avoid.

### Minimum fine-grained PAT for this run

Given the developer is both the token creator and the repository's sole owner (per the Phase 27
ruling — "Developer is the sole owner and committer; approval is this ruling"), the fine-grained PAT
outside-collaborator limitation
(docs.github.com/en/authentication/keeping-your-account-and-data-secure/creating-a-personal-access-token
— "Using fine-grained personal access token to contribute to repositories where the user is an
outside or repository collaborator" is a documented gap) does not apply: this is an owner-scoped
token against the owner's own repository.

**Recommended minimum, repository-scoped to `RiskMVP` only** ("Only select repositories" →
`RiskMVP`, never "All repositories"):

- **Contents: Read-only** — trees, blobs, commit lookup, branch list.
- **Metadata: Read-only** — repository object, rulesets, tags/topics/languages. GitHub's fine-grained
  UI includes Metadata automatically as a dependency once any other repository permission is
  selected (confirmed via GitHub community/docs cross-reference — MEDIUM confidence, the exact
  wording "automatically added, cannot be removed" was not found verbatim in the fetched page text,
  but is consistent with every other source checked and with the permission table's own structure).
- **No `Administration`, `Dependabot alerts`, or `Code scanning alerts` grant** unless and until a
  named in-scope control is confirmed to need one of them (see the CTRL-022/042 caveat above). Adding
  either later is a one-token-edit change, not an architectural one.
- **Expiration:** the shortest value GitHub's API allows that still comfortably spans the one
  authorized run — the `expires_in` parameter accepts 1–366 days or `none`; pick a small integer
  (e.g. `1`–`7`), never `none`, independent of and in addition to the milestone's own
  "expires at close of milestone v4.1" authorization bound (start ruling Q3). The two expiries are
  different mechanisms — GitHub's token TTL and this milestone's authorization TTL — and both should
  be short.

### API versioning, rate limits, pagination, conditional requests

| Concern | Verified behavior |
|---|---|
| **Version header** | `X-GitHub-Api-Version: 2022-11-28` — send explicitly rather than relying on the default. Two versions are currently supported: `2022-11-28` (the default if the header is omitted; supported until at least March 2028) and a newer `2026-03-10` (github.blog/changelog/2026-03-12-rest-api-version-2026-03-10-is-now-available). **Recommendation: pin `2022-11-28` explicitly** — it is the longest-supported, best-documented version, and this transport needs none of whatever the newer version adds; pinning (rather than omitting the header and trusting the default) means a future GitHub default-version change cannot silently alter this run's behavior. |
| **Auth header** | `Authorization: Bearer <token>` (GitHub docs: "in most cases you can use `Authorization: Bearer` or `Authorization: token`" — use `Bearer`, the form GitHub's own current examples lead with). Also send `Accept: application/vnd.github+json`. |
| **Rate limit (primary)** | 5,000 requests/hour for an authenticated PAT. This run needs on the order of tens of requests (one commit lookup, one recursive tree call, ~15 blob reads, ~2 platform calls) — nowhere near the ceiling. |
| **Rate limit (secondary)** | No more than 100 concurrent requests; no more than 900 points/minute, where GET/HEAD/OPTIONS cost 1 point and mutating verbs cost 5. Irrelevant here since every call is a GET and the transport should call seams sequentially (matches the existing providers' sequential, single-call-per-seam design; `test_the_seams_are_each_called_exactly_once` already enforces "each seam called exactly once" at the orchestrator level). |
| **On 403/429** | Honor `retry-after` if present; otherwise wait past `x-ratelimit-reset` (UTC epoch seconds). For a single one-shot authorized run, the simplest correct behavior is: do not retry at all — surface the rate-limit response as a classified read failure (matching the existing `read_error` convention both providers already use), and let the governed-stop path handle it. Retrying automatically inside a single-use, developer-started live run adds a failure mode this milestone doesn't need. |
| **Pagination** | `Link` response header with `rel="next"/"prev"/"first"/"last"`; `per_page` up to 100. **Not needed for this transport's endpoint set** — Trees (recursive) returns the whole tree in one response (subject to the 100,000-entry/7 MB truncation limit, well above any real repository's evidence-path count), Blobs/Commits/Contents are single-resource GETs, and `/rulesets` for one repository is very unlikely to need a second page. Worth handling defensively (stop and classify on `truncated: true` or an unconsumed `next` link) but not worth building general pagination machinery for a single-repository, single-run transport. |
| **Conditional requests (ETag)** | GitHub responses include an `Etag` header, but the fetched documentation did not confirm `If-None-Match`/304 semantics for this specific API surface in the pages checked (LOW confidence on the specifics — flagged, not needed for a single one-shot run in any case; conditional requests matter for repeated polling, which this milestone explicitly is not: one run, once). **Recommendation: do not build conditional-request support** — no second run exists to benefit from a cache, and it is unbuilt-scope the milestone doesn't call for. |

## Credential Handling — keep it out of every persisted artifact

The developer holds the credential and starts the run themselves via `! <command>` (start ruling
Q4) — no agent ever holds or transmits it. The transport module's own obligations, matching the
existing providers' capability-boundary discipline:

1. **Read once, from the environment, at the latest possible point.** The transport's low-level "do
   the GET" function should accept the token as a constructor-time parameter (mirroring
   `RepositoryEvidenceSource.__init__` binding `repository_root`/`commit_sha` at construction), read
   from `os.environ` by the thin entry-point script the developer runs — never by any pure or
   orchestrator-level module. `demo1a_evidence_acquisition.py`'s own import allowlist (`__future__`,
   `typing` only) and zero-argument-seam contract already forbid it from ever holding a credential;
   preserve that by construction rather than by convention.
2. **Never log, print, or persist the `Authorization` header or the raw token value.** Every
   provider-exception path in the existing code (`_call_seam`) already converts an exception to
   `{"provider_exception_type": type(exc).__name__}` rather than `str(exc)` — extend that same
   discipline to the transport: an `HTTPError`'s message or a `urllib.error.URLError`'s `reason` can
   legitimately include the request URL, which must never include the token (GitHub's REST API takes
   the token only via the `Authorization` header, never a query parameter, so this is achievable by
   construction as long as the transport never adds the token to a URL). Recommend a
   `test_no_token_shaped_string_appears_in_any_classified_error_or_envelope` style check, matching the
   "named enforcing check" discipline CLAUDE.md's threat-model rule requires, rather than a docstring
   claim.
3. **Never write the token into the assembled evidence record.** `build_repository_evidence_record`
   and `build_platform_evidence_record` already only ever touch bytes/response payloads the caller
   hands them, never a credential — preserve that: the transport hands the orchestrator/provider
   already-read bytes, exactly like the fixture reader does today, so a credential is never a
   parameter anywhere past the transport's own lowest layer.
4. **Never write the token into the assessment package.** `evidence/demo1a_runs/` packages carry
   evidence records, provenance, and the manifest — none of which have ever had a credential-shaped
   field, and the transport must not add one. Test this the same way as (2): a scan of the persisted
   package for token-shaped substrings (the existing repository already has this pattern —
   `test_no_key_material_in_repository`, named in CLAUDE.md's own § Threat models as the canonical
   satisfying example — extend that same sweep to the run's own output tree).
5. **Fixture-prove the transport without ever holding a real token.** Every test of the transport
   short of the one live run itself should use a synthetic, obviously-fake token string, so no test
   fixture, golden file, or CI log can ever leak a real credential — matching the whole milestone's
   "built and proven on fixtures, never exercised live before the run" framing.

## Alternatives Considered

| Recommended | Alternative | When to Use Alternative |
|---|---|---|
| `urllib.request` (stdlib) | `requests` | If this were a multi-endpoint, long-lived service making many concurrent calls across sessions/retries/connection pools — none of which describes a single one-shot authorized run against one repository. Would also cost a new frozen-`pyproject.toml` dependency this milestone has no budget for. |
| `urllib.request` (stdlib) | `httpx` | Same reasoning as `requests`, plus httpx's async support is unused here — the transport is four sequential GETs. |
| `urllib.request` (stdlib) | `PyGithub` / `ghapi` (full API-client wrapper libraries) | These wrap the *entire* GitHub REST surface and bring their own dependency trees (`PyGithub` pulls in `pyjwt`, `pynacl`, `requests`, `typing-extensions`). This transport needs exactly six endpoint shapes; a full client wrapper is a much larger, harder-to-audit import closure for a milestone whose entire design principle is a minimal, provably-bounded import allowlist per module. |
| REST | GraphQL v4 | GraphQL could fetch a commit + its tree in one round trip and would reduce call count from ~3 to ~1 for the repository side, but it introduces a different auth header convention (`Authorization: bearer`, same), a query-language surface to construct and validate, and a different pagination/cursor model (`first`/`after`) purely to shave two HTTP calls off a run whose total call count is already far below any rate limit. Not worth the added surface for a single-run milestone. |
| GitHub App installation token | Personal access token (fine-grained) | The developer's own start ruling (Q4) already settles this: the developer supplies a read-only credential personally, via their own environment, at run time. A GitHub App requires a private key, an installation flow, and (per the AA4 precedent in this same repository, `aa4_github_app_launcher.py`) its own dedicated launcher module — considerably more machinery than one fine-grained PAT for one owner-scoped repository, one run. |

## What NOT to Use

| Avoid | Why | Use Instead |
|---|---|---|
| `requests`, `httpx`, or any third-party HTTP client | New dependency against a byte-frozen `pyproject.toml`; the guard hook (`scripts/claude_hooks/guard.py`) denies any edit to that file outright, so it cannot even be added without a separate developer-approved exception. | `urllib.request` (stdlib) |
| `PyGithub`, `ghapi`, `octokit`-style wrapper libraries | Full API-surface clients with their own transitive dependency trees; this transport needs six endpoint shapes, not the whole REST API. | Hand-written thin GET wrapper over `urllib.request`, scoped to exactly the endpoints in the table above |
| `Administration: Read-only` (or any other elevated fine-grained permission) granted "just in case" | Broader-than-needed grant on a repository whose real-run applicability is currently measured at 21/21 `UNSUPPORTED` (W1) — granting scope the run may never exercise is the unminimized posture the milestone's own diagnose-first-then-gate sequencing (start ruling Q1) exists to avoid. | Grant `Contents: read` + `Metadata: read` first; add a named additional permission only once a specific in-scope control is confirmed (by the W1 diagnosis or the collector design) to need it |
| Classic personal access tokens (`ghp_...`, all-or-nothing repo scope) | Cannot be scoped to a single repository; grants broad account-wide access far exceeding "read-only access to one repository," which is explicitly what CLAUDE.md's Scope amendment authorizes ("Read-only GitHub API access to that repository only"). | Fine-grained PAT, repository-scoped to `RiskMVP` alone |
| GitHub App / installation-token auth for this run | Explicitly not what the developer ruled (Q4: the developer supplies the credential personally via `! <command>`); also heavier machinery (private key, installation flow) than one repository, one run needs. | Fine-grained PAT held by the developer only |
| Retrying automatically on rate-limit or transient failure | Adds a hidden-retry failure mode to a single-use, single-run authorization the milestone deliberately keeps simple and observable; a governed stop that a human can act on is preferable to a silent retry loop inside the one authorized live call. | Classify the failure (matching the existing `read_error` convention) and stop; let the developer decide whether to re-run manually — noting a second run is itself out of scope this milestone. |
| Conditional requests / response caching | Nothing to cache across — one run, once. Adds surface with no beneficiary. | Plain unconditional GETs |

## Stack Patterns by Variant

**If a later milestone needs a second or repeated run (explicitly out of scope for v4.1):**
- Add conditional-request support (`If-None-Match`/`Etag`) and a small retry/backoff policy honoring
  `retry-after`.
- Reconsider whether GraphQL's single-round-trip commit+tree query is worth its added surface once
  call volume is no longer "a handful, once."

**If a named in-scope control turns out to need branch protection or org-level data:**
- Request `Administration: Read-only` explicitly and narrowly, with the specific control named in the
  request — do not pre-grant it.

## Version Compatibility

| Package | Compatible With | Notes |
|---|---|---|
| Python 3.12.10 (this repo's `.venv`) | `requires-python = ">=3.11"` in `pyproject.toml` | `urllib.request`, `ssl`, `json`, `base64`, `hashlib` are all present unchanged across 3.11–3.12; no compatibility risk. |
| `X-GitHub-Api-Version: 2022-11-28` | GitHub REST API (api.github.com) | Supported until at least March 2028 per GitHub's own versioning policy (24-month minimum support window after a newer version ships); safe to pin for the life of this milestone. |

## Sources

- https://docs.github.com/en/rest/using-the-rest-api/getting-started-with-the-rest-api — auth header
  forms (`Authorization: Bearer`), general request shape. HIGH.
- https://docs.github.com/en/rest/about-the-rest-api/api-versions — `X-GitHub-Api-Version` header,
  current supported versions (`2022-11-28` default, `2026-03-10` newer), support window. HIGH,
  cross-checked against https://github.blog/changelog/2026-03-12-rest-api-version-2026-03-10-is-now-available/
  via WebSearch.
- https://docs.github.com/en/rest/git/trees — `GET /repos/{owner}/{repo}/git/trees/{tree_sha}`,
  `recursive=1` behavior, truncation limits (100,000 entries / 7 MB), `tree_sha` parameter wording
  (SHA or ref — not documented as accepting a commit SHA). HIGH.
- https://docs.github.com/en/rest/git/blobs — `GET /repos/{owner}/{repo}/git/blobs/{file_sha}`,
  base64 encoding, 100 MB blob limit. HIGH.
- https://docs.github.com/en/rest/repos/contents — `GET /repos/{owner}/{repo}/contents/{path}?ref=`,
  size-tiered behavior (≤1 MB / 1–100 MB / >100 MB), 1,000-entry directory-listing cap. HIGH.
- https://docs.github.com/en/rest/commits/commits — `GET /repos/{owner}/{repo}/commits/{ref}`,
  `GET /repos/{owner}/{repo}/commits`. HIGH (endpoint paths); permission confirmed instead via the
  permissions page below.
- https://docs.github.com/en/rest/branches/branch-protection — `GET
  /repos/{owner}/{repo}/branches/{branch}/protection` and its sub-resource GETs. HIGH.
- https://docs.github.com/en/rest/repos/rules — `GET /repos/{owner}/{repo}/rules/branches/{branch}`,
  `GET /repos/{owner}/{repo}/rulesets`. HIGH.
- https://docs.github.com/en/rest/authentication/permissions-required-for-fine-grained-personal-access-tokens
  (and its `#contents`, `#metadata`, `#administration`, `#dependabot-alerts`,
  `#code-scanning-alerts` anchors) — the full per-endpoint permission tables this research's
  permission claims are drawn from directly. HIGH — this is the authoritative source page; every
  permission-to-endpoint mapping above was read from its own tables, not inferred.
- https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/creating-a-personal-access-token
  — `expires_in` range (1–366 days or `none`), single-repository scoping, the documented
  outside-collaborator limitation. HIGH.
- https://docs.github.com/en/rest/using-the-rest-api/rate-limits-for-the-rest-api — 5,000/hour
  primary limit, `x-ratelimit-*` headers, `retry-after` handling, 100-concurrent/900-points-per-minute
  secondary limits, GET=1pt/mutating=5pt. HIGH.
- https://docs.github.com/en/rest/using-the-rest-api/using-pagination-in-the-rest-api — `Link` header,
  `rel=` values, `per_page` cap of 100. HIGH.
- https://docs.github.com/en/rest/overview/resources-in-the-rest-api — checked for ETag/conditional-
  request (`If-None-Match`/304) semantics; **not confirmed** in the fetched content. LOW confidence,
  flagged as not needed for this milestone's single-run scope rather than resolved.
- `registry/wave2d_evaluator_registry_v1_8.json` (in-repo, read-only) — control names for
  `EMS-CTRL-022` ("Security Advisory Monitoring") and `EMS-CTRL-042` ("IaC Security Scanning"), used
  only as a LOW-confidence lead toward which live GitHub endpoint might answer them; this is not EMS
  authority and is not read as such.
- `src/hayes_verify/demo1a_repository_evidence_provider.py`,
  `src/hayes_verify/demo1a_platform_evidence_provider.py`,
  `src/hayes_verify/demo1a_evidence_acquisition.py` (in-repo) — the seam contracts, purity/import-
  closure disciplines, envelope shapes, and D24-06/D24-10 design decisions this transport must fit
  into without altering. HIGH (read directly).
- `pyproject.toml` (in-repo) — confirmed frozen dependency set (`jsonschema`, `PyYAML`, dev-only
  `pytest`/`ruff`); no HTTP client present today. HIGH (read directly).

---
*Stack research for: v4.1 DEMO-1B live read-only GitHub transport*
*Researched: 2026-09-27*
