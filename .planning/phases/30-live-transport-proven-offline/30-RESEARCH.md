# Phase 30: Live Transport, Proven Offline - Research

**Researched:** 2026-09-28
**Domain:** A single injectable, in-process, read-only GitHub REST/HTTP transport (stdlib `urllib`),
built and proven entirely against synthetic recorded responses, satisfying two existing fixture-shaped
`Protocol` seams (`RepositoryEvidenceProvider`, `PlatformEvidenceProvider`) plus a new live target
resolver and a retained-response writer/replay pair — never exercised against a live network
connection in this phase.
**Confidence:** HIGH for repository-internal mechanisms and pin inventory (every claim below is read
directly from the committed tree at file:line, or measured this session with two scoped, netblock-loaded
pytest runs); MEDIUM for GitHub REST API shape specifics (inherited from `.planning/research/v4.1/STACK.md`'s
own sourced-but-not-independently-refetched-this-session findings); LOW/flagged explicitly wherever a
genuine open design fork remains (marked `[ASSUMED]` or under Open Questions).

## Summary

Phase 30 builds exactly four new capability-holding parts — a live repository-evidence provider, a
live platform-evidence provider, a live target resolver, and a retained-response writer/replay pair —
plus the one shared low-level HTTP transport module all four call through, and proves every one of
them against synthetic recorded GitHub REST responses. No live network connection is opened anywhere
in this phase; `tests/aa4_suite_netblock.py`'s existing socket-level block already covers `urllib`
(confirmed this session: `socket.create_connection` and `socket.getaddrinfo` are both in
`_PATCH_TARGETS`, and `http.client`'s connect path — which `urllib.request.urlopen` calls internally
for both HTTP and HTTPS — resolves through exactly those two functions), so no new netblock work is
needed for the in-process channel; what Phase 30 must add is a **new, demo1b-scoped** import-confinement
gate (D30-07), because the existing suite-wide gate
(`tests/test_aa4_suite_offline.py::test_suite_wide_network_capable_imports_are_confined`) derives its
surface from `aa4_*`/`test_aa4_*` file-name prefixes only (`_is_aa4_suite_member`,
`tests/test_aa4_suite_offline.py:524-535`) and is structurally blind to every `demo1a_`/`demo1b_`
path — measured, not assumed, by reading `_derive_aa4_suite_surface`'s own two search predicates.

The four seams this phase must satisfy exactly are all read from source this session:
`TargetProvider`, `RepositoryEvidenceProvider`, `PlatformEvidenceProvider`
(`src/hayes_verify/demo1a_evidence_acquisition.py:214-288`), and the five-check refusal-code shape of
`src/hayes_verify/demo1a_target_resolution.py:144-150`. Every existing seam is a **zero-argument
callable** with all capability bound at construction time — the same discipline this phase's new
providers must reproduce, because the enforcing check that makes a purity claim *true* rather than
merely *green* is the call-signature test, not the import-closure test alone (both providers'
docstrings state this explicitly, e.g. `demo1a_repository_evidence_provider.py:10-19`).

**A genuine scope gap, found by reading rather than assumed, and important for the planner to see
before writing tasks:** Phase 30's own Phase Boundary text names exactly four deliverables — repository
provider, platform provider, target resolver, writer/replay — and does **not** name a live-shaped
acquisition *orchestrator*. But `demo1a_evidence_acquisition.acquire_repository_evidence` — the only
pure chain that assembles provider envelopes into a governed acquisition result — is hard-pinned to
`FIXTURE_SOURCE_PREFIX = "fixture:"` at chain position 7 (`_every_record_is_fixture_marked`,
`demo1a_evidence_acquisition.py:448-458`) and refuses any `live_github_api:`-marked record outright.
Phase 29 deliberately left `demo1a_evidence_acquisition.py` untouched (it is not in D29-01's
byte-identical pin list because it was never a target of that pin — it simply was not edited). **No
demo1b-namespace acquisition orchestrator exists anywhere in the tree today.** This phase's four parts
can be built, unit-proven, and never wired together into anything that produces a governed acquisition
result — that wiring (a `demo1b_`-namespace analog of `acquire_repository_evidence`, or folding the
same logic into whatever live-shaped entry point Phase 31 builds) is not covered by any current phase's
named scope. Flagged prominently under Open Questions; the planner should either scope a thin
`demo1b_evidence_acquisition.py` into this phase's own module list (cheapest, keeps Phase 30
self-contained) or explicitly hand the gap to Phase 31's own research with a written note — silence is
the one option this research does not support.

**Primary recommendation:** one shared low-level transport module
(`demo1b_github_transport.py`) is the *only* new `src/hayes_verify/demo1b_*` module permitted to import
`urllib`/`http` (D30-07); every other new module — the two evidence providers, the target resolver, the
writer, the replay provider, and (if scoped here) the orchestrator — calls only this module's typed,
GET-only, SHA-explicit public functions. Every provider's envelope shape, `source` marker
(`live_github_api:`), and digest-recomputation discipline mirrors the existing fixture providers
exactly; nothing about `demo1a_evidence_acquisition.py`'s Protocol shapes needs to change for a live
provider to satisfy them structurally.

## Architectural Responsibility Map

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Raw GitHub REST HTTP call (GET-only, one call site) | Transport module (`demo1b_github_transport.py`) | — | The only tier that may hold `urllib`/`http` capability (D30-07); every other tier calls through it |
| Repository evidence acquisition (commit → tree → blob) | Provider seam (`demo1b_live_repository_evidence_provider.py`) | Transport module | Mirrors `RepositoryEvidenceSource`'s existing tier split: capability-holding provider behind a zero-argument seam, never the pure orchestrator |
| Platform evidence acquisition (CTRL-022 repo metadata, CTRL-042 workflow content) | Provider seam (`demo1b_live_platform_evidence_provider.py`) | Transport module | Same tier as repository evidence; CTRL-042's *mechanism* is commit→tree→blob but its *evidence-source class* stays `EMS_PLATFORM_EVIDENCE` — a classification fact, not a transport fact |
| Target identity resolution (SHA shape, registration, object existence, API self-consistency) | Resolver module (`demo1b_live_target_resolution.py`) | Transport module | Mirrors `demo1a_target_resolution.py`'s pure-chain-over-injected-registry shape, ported to HTTP |
| Raw response retention with provenance | Writer module (`demo1b_retained_response_writer.py`) | Filesystem (confined write, no tier of its own) | Persists what the transport returned; holds no network capability itself |
| Replay from retained responses | Replay provider (`demo1b_retained_response_replay_provider.py`) | Filesystem (read-only) | Structurally identical in role to `PlatformEvidenceSource` — reads committed/recorded bytes, never a live source |
| Credential read (env var) | **Out of this phase's tier entirely** | — | TRANSPORT-04/D30-02: read only in the Phase 31 entry-point script the developer runs; no Phase 30 module calls `os.environ` |
| Pure acquisition-chain orchestration for a live run | **Unassigned — see Summary gap** | — | `demo1a_evidence_acquisition.py` cannot serve this role (hard-pinned to `fixture:`); no demo1b equivalent exists yet |

There is no browser, frontend-server, or database tier anywhere in this phase's scope. The nearest
analog to an "API tier" is GitHub's own REST API, which this phase never calls live — every test
constructs a synthetic, recorded, or monkeypatched response.

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| TRANSPORT-01 | Live repository evidence provider, commit→tree→blob, never resolves a branch/ref | § Objective 1 (seams), § Objective 2 (GitHub shapes), § Code Examples (repository provider) |
| TRANSPORT-02 | Live platform evidence provider serves CTRL-022/042, endpoint ruled at this phase (D30-03/04) | § Objective 2, § Code Examples (platform provider), D30-03/D30-04 verbatim re-cited |
| TRANSPORT-03 | GET-only, ruled-repository-paths-only, proven by a named test | § Objective 5 (verb allowlist), § Common Pitfalls Pitfall 3 |
| TRANSPORT-04 | Credential read only in the run command; no token-shaped string escapes | § Objective 7 (credential handling), § Common Pitfalls Pitfall 1, § Security Domain |
| TRANSPORT-05 | Every acquisition failure (403/404/rate-limit/truncation) is a classified read error, never retried | § Common Pitfalls Pitfall 2, § Code Examples (read_error classification) |
| TRANSPORT-06 | Every raw response retained with provenance under the run's package directory | § Objective 8 (retained-response writer) |
| TRANSPORT-07 | Proven entirely against recorded responses; no test opens a network connection, including via subprocess | § Objective 3 (netblock), § Objective 4 (module inventory / D30-07 gate) |
</phase_requirements>

<user_constraints>
## User Constraints (from CONTEXT.md)

### Locked Decisions

**Open forks from the roadmap**
- **D30-01 Client: stdlib `urllib.request`.** A single, injectable, in-process fetch function is the
  only network call site. The `-p tests.aa4_suite_netblock` socket block covers it, which is how
  TRANSPORT-07 is enforced. GET-only is enforced at that one call site (TRANSPORT-03). No `gh`
  subprocess and no new runtime dependency.
- **D30-02 Credential: a fine-grained PAT in an environment variable.** The token is scoped to
  `oscarmackjr-twg/RiskMVP` only, has a short expiry and read-only permissions. The developer sets
  it in their own shell and runs the prepared command with `!`, in line with CLAUDE.md § Scope
  amendment ("Who starts it"). The code reads it only in the run command's entry path, injects it
  into request headers, and redacts it from every exception, log line, package and evidence record
  (TRANSPORT-04). **Required permissions:** `Contents: read` and `Metadata: read`, and nothing more
  (this follows from D30-03 and D30-04). The environment variable's name is the planner's choice,
  and it must be pinned.
- **D30-03 EMS-CTRL-022 endpoint: `GET /repos/oscarmackjr-twg/RiskMVP`**, reading its
  `security_and_analysis` block. Only `Metadata: read` is needed. The block may not expose the
  vulnerability-alerts flag itself; this is disclosed, and the control may still resolve
  UNSUPPORTED.
- **D30-04 EMS-CTRL-042 endpoint: the workflow files, read through contents.** The
  `.github/workflows/*` files at the pinned SHA are fetched along the repository provider's own
  commit → tree → blob path. `Contents: read` is enough, and this matches what the existing
  workflow-regex rule actually inspects.
- **D30-05 TARGET_REF_MOVED means API SHA drift in live mode.** Live check 5 refuses when the commit
  the API returns for the pinned SHA does not carry exactly that SHA, or when a fetched tree or blob
  does not belong to that commit. It stays load-bearing, needs no extra permission, and does not
  overlap TARGET_OBJECT_MISSING: a 404 or 422 remains check 4.

**Process**
- **D30-06 The SEC-23-01 tripwire is pre-registered per module.** The plan names every new
  `src/hayes_verify/demo1b_*` module up front. The same plan updates
  `tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set` to
  the exact new count and the exact pinned name set, the same way DI-29-01-01 pinned
  `demo1b_contracts.py`. This ruling covers exactly the modules the plan lists. Any module not
  listed still trips the tripwire, and execution stops for the developer's ruling.
- **D30-07 The network-import gate is extended to demo1b.** A new demo1b-scoped import-confinement
  check allows exactly one named demo1b module to import `urllib`/`http` (the transport's fetch
  module). Every other `src/hayes_verify/demo1b_*` module and every `tests/test_demo1b_*` file that
  imports a network-capable module goes red. It is additive; the existing aa4 gate is not touched.
- **D30-08 The phase runs unattended to close.** Research, planning, execution, review-fix,
  verification and security run without stopping. The only stops are for a developer ruling: a
  forced assertion change, an off-limits file, an unlisted module tripping SEC-23-01, or a review
  loop that keeps producing new Criticals inside earlier fixes.

**Carried forward (already ruled, not asked again)**
- Q6: the live transport mirrors the fixture evidence shape at the pinned SHA; there is no
  per-control evidence design.
- Q7: a live platform provider is built.
- Q8: four safeguards: a pre-registered prediction (done, Phase 28), a network-free preflight, a
  consumption record, and live-package replay. The replay half is this phase's
  retained-response writer and replay provider. The preflight and consumption record are Phase 31
  unless the planner shows they belong here.
- Phase 28 TRANSPORT ruling: "Proceed to transport". CRITERION: "Only as a request to EMS", so no
  per-control pass criterion is declared.
- Phase 29 contracts: approved "as committed". Live records use `live_github_api:` and validate
  against `schemas/demo1b_live_assessment_package.schema.json`. The target is the demo1b live target
  contract (github.com / oscarmackjr-twg / RiskMVP @ 42aa362c76980a934fbaa470e603b48c7ef4b0b7).

### Claude's Discretion
- Module names under `src/hayes_verify/demo1b_*` (each pre-registered, per D30-06).
- The environment variable name, the fetch function's signature, and the layout of recorded
  responses under `tests/fixtures/demo1b/`.
- How rate-limit headers are classified into read errors, provided nothing is retried
  (TRANSPORT-05).

### Deferred Ideas (OUT OF SCOPE)
- The go/no-go checkpoint and the run itself (Phase 31); acceptance (Phase 32); any per-control
  evidence design (Q6); any edit to the approved demo1b schemas or fixtures (frozen at `9674daa5e1`);
  anything demo1a (DEMO-1A stays certified).
- Held from Phase 28, still undecided: the R3-WR-01 follow-on, WR-09, `ALLOWED_HAYES_ATTRIBUTES`, and
  DI-28-SUITE-01.
- The network-free preflight and consumption record (Q8) belong to Phase 31 unless planning shows
  otherwise.
</user_constraints>

## Project Constraints (from CLAUDE.md)

1. **Threat models — a mitigation must name what enforces it.** Every `mitigate` row in this phase's
   `<threat_model>` must cite a real test function, schema constraint, or command. A
   `checkpoint:human-verify` row is valid only if genuinely `gate="blocking"` and never
   auto-approvable. (Phase 30 itself schedules no blocking checkpoint — see § Validation Architecture —
   but D30-06's contingent stop on an unlisted module is exactly this discipline in miniature.)
2. **Interpreter binding.** Always `./.venv/Scripts/python.exe`, never bare `python` (T-1-28) — a
   sibling worktree shadows `hayes_verify` on the system interpreter.
3. **Protected worktree.** Never `git clean`/`reset`/`stash`/`checkout --`/`restore`; never
   `ruff check --fix` or repo-wide `ruff check src tests`; lint only files the task edits (T-1-11).
4. **Scope.** No live run, live evidence acquisition, network connection, GitHub App use, workflow
   dispatch, push, merge, or binding activation in Phase 30. Every success criterion checkable by
   fixture test, code inspection, or written record.
5. **Scope amendment — v4.1.** Governs the ruled target tuple and the "who starts it" boundary; no
   agent holds the credential or starts a run.
6. **Human checkpoints.** Never satisfied by agent-authored text; never auto-approvable; a partial
   ruling closes only the part ruled on.
7. **Bare `python`.** Substitute `./.venv/Scripts/python.exe` in every command.
8. **Code-review git-diff fallback.** Scope Phase 30's review surface explicitly.
9. **Bash cwd persistence.** Use absolute paths in every verification command.

## Standard Stack

This phase installs **no new external package.** Every module needed (`urllib.request`, `urllib.error`,
`http.client` transitively, `json`, `base64`, `hashlib`, `pathlib`, `typing`, `re`) is Python 3.12
stdlib, already the interpreter this repository's `.venv` runs
(`./.venv/Scripts/python.exe`, measured this session: `3.12.10`).

### Core (stdlib only)
| Library | Version | Purpose | Why Standard |
|---------|---------|---------|---------------|
| `urllib.request` | stdlib, Python 3.12.10 [VERIFIED: local venv, this session] | HTTPS GET transport to `api.github.com` | D30-01 locked this in; `pyproject.toml` is byte-frozen (guard-hook enforced), so no new runtime dependency can be added without a separate exception |
| `urllib.error` | stdlib | `HTTPError`/`URLError` classification into `read_error` strings | Already the exception surface `urllib.request.urlopen` raises |
| `json` | stdlib | Decode REST JSON bodies | Already imported by `demo1a_platform_evidence_provider.py` for the same purpose |
| `base64` | stdlib | Decode blob/content payloads (`encoding: "base64"`) | Trees/blobs responses are base64-encoded |
| `hashlib` | stdlib | Recompute `content_sha256` from bytes actually read (ACQUIRE-03 discipline) | Matches both existing providers' digest-recomputation-never-trust pattern |

No `pip install` step belongs in any Phase 30 plan. `pyproject.toml:10-15` [VERIFIED: read this
session] declares only `jsonschema>=4.23,<5` and `PyYAML>=6.0,<7` as runtime dependencies; neither
changes.

### Supporting (already installed, unaffected)
| Library | Version (measured) | Purpose |
|---------|---------------------|---------|
| `jsonschema` | 4.26.0 [VERIFIED: local venv] | Unaffected — Phase 30 makes no schema edits |
| `referencing` | 0.37.0 [VERIFIED: local venv] | Unaffected |
| `pytest` | 8.4.2 [VERIFIED: local venv] | Test runner, unchanged config |

### Alternatives Considered
| Instead of | Could Use | Tradeoff |
|------------|-----------|----------|
| `urllib.request` (stdlib) | `gh api` subprocess | Rejected by D30-01: the netblock does not cover a subprocess channel at all (`tests/aa4_suite_netblock.py:7-11`, confirmed this session), so a `gh`-shaped transport would be structurally invisible to TRANSPORT-07's one enforcing mechanism |
| One shared transport module | Each provider builds its own `urllib` calls | Rejected: would require D30-07's gate to sanction 3+ modules for `urllib`/`http` instead of exactly one, widening the audited surface for no benefit |

## Package Legitimacy Audit

**Not applicable — no new package is installed in this phase.** Every module used
(`urllib`, `json`, `base64`, `hashlib`, `pathlib`, `typing`, `re`, all stdlib) ships with the
interpreter already pinned by `pyproject.toml`'s `requires-python = ">=3.11"`. `slopcheck` was not run
because there is nothing to check; the planner does not need a `checkpoint:human-verify` package-install
gate for this phase.

## Architecture Patterns — Objective 1: The Seams The Live Providers Must Satisfy Exactly

### `TargetProvider`, `RepositoryEvidenceProvider`, `PlatformEvidenceProvider`

All three are `typing.Protocol` classes in `src/hayes_verify/demo1a_evidence_acquisition.py`, read
directly this session:

- **`TargetProvider`** (`:231-243`): `__call__(self) -> dict` returning `{"refusal": str | None,
  "repository_name": str, "commit_sha": str}`. Note: this is the *demo1a acquisition orchestrator's*
  view of a target seam — Phase 30 is not required to make its live target resolver conform to this
  exact dict shape, because (per the Summary's flagged gap) no demo1b acquisition orchestrator
  consumes it yet. Design `demo1b_live_target_resolution.py`'s own public return shape to be whatever
  is clean for a live resolver; if a future demo1b orchestrator is scoped into this phase, adapt at
  that boundary rather than distorting the resolver's own chain shape to match a dict a demo1a-only
  consumer needs.
- **`RepositoryEvidenceProvider`** (`:246-273`): `__call__(self) -> dict` returning `{"records":
  Sequence[dict], "missing_paths": Sequence[str], "read_error": str | None, "commit_sha": str}`. All
  four members are read by the (demo1a) orchestrator; `commit_sha` is the seam's own report of what it
  read, compared against the target contract at chain position 5 (D24-10). **This exact shape is what
  the live repository provider must return**, whether or not a demo1b orchestrator exists yet, because
  it is the shape any future consumer (including a Phase-31-built one) will expect by construction —
  building to it now avoids a rewrite later.
- **`PlatformEvidenceProvider`** (`:276-288`): `__call__(self) -> dict` returning `{"records":
  Sequence[dict], "read_error": str | None}`. Narrower than the repository shape — no `missing_paths`,
  no `commit_sha` (the fixture platform provider never claimed commit-boundedness either; D30-04's live
  design should still carry the commit_sha *internally* for its own SHA-drift check, but the public
  envelope stays two keys, matching the Protocol exactly).

### Fixture record builders' shape (mirror exactly, differ only at `source`/`acquisition_method`)

Both fixture builders assemble the same frozen six-key `$defs/evidence_record` shape
(`evidence_record_id`, `evidence_source_class`, `source`, `acquisition_method`, `recorded_at_utc`,
`content_sha256`) — read directly this session:

- `build_repository_evidence_record` (`demo1a_repository_evidence_provider.py:123-147`): `source =
  f"fixture:{repository_name}/{path}"`, `acquisition_method = "FIXTURE_GIT_BLOB_READ"`,
  `evidence_source_class = "EMS_REPOSITORY_EVIDENCE"`, digest = `hashlib.sha256(blob_bytes).hexdigest()`.
- `build_platform_evidence_record` (`demo1a_platform_evidence_provider.py:106-138`): `source =
  "fixture:" + relative_path`, `acquisition_method = "FIXTURE_RECORDED_RESPONSE"`,
  `evidence_source_class = "EMS_PLATFORM_EVIDENCE"`, digest over the canonicalised `response` payload
  (`json.dumps(response, sort_keys=True)`, sha256).

**How a live record differs — measured against the frozen schema, not assumed:**

| Field | Fixture value | Live value (recommended) |
|---|---|---|
| `evidence_record_id` | `EV-0001`, `EV-1001`, … | Unchanged shape; separate id ranges recommended (mirror the existing 1/1001 split) so repository and platform ids never collide by construction |
| `evidence_source_class` | `EMS_REPOSITORY_EVIDENCE` / `EMS_PLATFORM_EVIDENCE` | **Identical values.** This is a profile classification fact (Phase 23/24), not a transport fact — CTRL-042's live acquisition mechanism is repository-shaped (commit→tree→blob) but its record still carries `EMS_PLATFORM_EVIDENCE` (see Pitfall "Class confusion" below) |
| `source` | `fixture:<repo>/<path>` | `live_github_api:<owner>/<repo>@<sha>:<path>` (or equivalent) — must match `^live_github_api:[^ \t\r\n]+$`, `maxLength: 400`, and the shared `no_control_characters` guard [VERIFIED: `schemas/demo1b_live_assessment_package.schema.json`, read this session] |
| `acquisition_method` | `FIXTURE_GIT_BLOB_READ` / `FIXTURE_RECORDED_RESPONSE` | **Any string matching `^[A-Z][A-Z0-9_]{2,63}$`** — e.g. `LIVE_GITHUB_COMMIT_TREE_BLOB_READ`, `LIVE_GITHUB_REPOSITORY_METADATA_READ`. See next paragraph — **no schema change is needed.** |
| `recorded_at_utc` | Fixed, from the contracted commit's committer instant | The transport's own read-time instant, `^[0-9]{4}-...Z$` shape (`utc_timestamp` `$def`) |
| `content_sha256` | Recomputed from blob bytes / canonical JSON | Recomputed from the response bytes actually read, never a GitHub-declared digest |

**Answering the additional-context question directly, with evidence:** does the live package need an
`acquisition_method` value the frozen schema does not admit? **No.** Read this session,
`schemas/demo1b_live_assessment_package.schema.json`'s `$defs.evidence_record.properties.acquisition_method`
is `{"$ref": "demo1a_contract_defs.schema.json#/$defs/condition_code"}`, and `condition_code`
(`schemas/demo1a_contract_defs.schema.json`) is `{"type": "string", "pattern":
"^[A-Z][A-Z0-9_]{2,63}$", "minLength": 3, "maxLength": 64, ...}` — a generic closed-alphabet token
shape, **not a closed enum of specific values**. Any well-formed uppercase-snake token (e.g.
`LIVE_GITHUB_COMMIT_TREE_BLOB_READ`, 30 characters, well inside the 64-char bound) validates without
any change to the frozen, WR-01-pinned schema bytes at `9674daa5e1`. This removes what would otherwise
be a blocking developer-ruling item — flag it as resolved in the plan rather than re-raising it as an
open question.

## Architecture Patterns — Objective 2: The GitHub REST Shapes To Record

Endpoints and permissions confirmed by `.planning/research/v4.1/STACK.md` [CITED:
docs.github.com — see that file's own § Sources for URLs, fetched 2026-09-27, not re-fetched this
session] and consistent with D30-01..05's rulings:

| Call | Method | Path | Permission |
|---|---|---|---|
| 1. Commit lookup | GET | `/repos/{owner}/{repo}/commits/{sha}` | `Contents: read` |
| 2. Tree walk | GET | `/repos/{owner}/{repo}/git/trees/{tree_sha}?recursive=1` | `Contents: read` |
| 3. Blob read (per declared path) | GET | `/repos/{owner}/{repo}/git/blobs/{file_sha}` | `Contents: read` |
| 4. Repository metadata (CTRL-022) | GET | `/repos/{owner}/{repo}` | `Metadata: read` |
| 5. Workflow file blobs (CTRL-042) | GET | Same commit→tree→blob path as #1-3, filtered to `.github/workflows/*` | `Contents: read` |

**Call sequencing, load-bearing (STACK.md's own caveat, re-confirmed):** `tree_sha` is documented as
accepting a SHA *or ref name of a tree*, never a raw commit SHA — so the safe sequence is always
`GET commits/{sha}` → read `.commit.tree.sha` → `GET git/trees/{that_tree_sha}?recursive=1`, never a
single call skipping the intermediate read.

### Synthetic recorded-response shapes (design, not fetched — do not fetch anything live)

```json
// tests/fixtures/demo1b/transport/commit_response.json — synthetic, GET .../commits/{sha}
{
  "$comment": "Synthetic recorded response, authored for fixture use only. Never a live capture.",
  "sha": "42aa362c76980a934fbaa470e603b48c7ef4b0b7",
  "commit": {
    "tree": {
      "sha": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
      "url": "https://api.github.com/repos/oscarmackjr-twg/RiskMVP/git/trees/aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"
    },
    "message": "synthetic commit message",
    "author": {"name": "synthetic", "date": "2026-09-01T00:00:00Z"}
  },
  "parents": [{"sha": "bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb"}]
}
```

```json
// tests/fixtures/demo1b/transport/tree_response.json — synthetic, GET .../git/trees/{sha}?recursive=1
{
  "$comment": "Synthetic recorded response, authored for fixture use only.",
  "sha": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
  "tree": [
    {"path": "README.md", "mode": "100644", "type": "blob",
     "sha": "cccccccccccccccccccccccccccccccccccccccc", "size": 42},
    {"path": ".github/workflows/ci.yml", "mode": "100644", "type": "blob",
     "sha": "dddddddddddddddddddddddddddddddddddddddd", "size": 512}
  ],
  "truncated": false
}
```

```json
// tests/fixtures/demo1b/transport/blob_response.json — synthetic, GET .../git/blobs/{sha}
{
  "$comment": "Synthetic recorded response, authored for fixture use only.",
  "sha": "cccccccccccccccccccccccccccccccccccccccc",
  "size": 42,
  "content": "IyBSaXNrTVZQCgo=",
  "encoding": "base64"
}
```

```json
// tests/fixtures/demo1b/transport/repository_response.json — synthetic, GET /repos/{owner}/{repo}
{
  "$comment": "Synthetic recorded response, authored for fixture use only.",
  "id": 999999999,
  "node_id": "R_synthetic",
  "full_name": "oscarmackjr-twg/RiskMVP",
  "security_and_analysis": {
    "advanced_security": {"status": "enabled"},
    "secret_scanning": {"status": "enabled"},
    "secret_scanning_push_protection": {"status": "disabled"},
    "dependabot_security_updates": {"status": "enabled"}
  }
}
```

**Headers to record (a small, allowlisted subset — never the full header block, which could carry
request-side data):** `X-RateLimit-Remaining`, `X-RateLimit-Reset`, `X-GitHub-Request-Id`, plus the
HTTP status code. Never record request headers (the `Authorization` header lives there) — TRANSPORT-04's
"no token-shaped string reaches any... log or error message" is trivially violated if the writer ever
serializes the *request* object rather than only the *response*.

**Truncation/pagination signals to design against (synthetic, for Pitfall tests):** a tree response
with `"truncated": true`; a repository/commit response with a `403` status and
`X-RateLimit-Remaining: 0`; a `404` on the commit-lookup call.

## Architecture Patterns — Objective 3: The Netblock, Confirmed To Cover `urllib`

`tests/aa4_suite_netblock.py` (read in full this session) patches exactly seven targets
(`_PATCH_TARGETS`, `:67-75`): `socket.socket.connect`, `.connect_ex`, `.sendto`, `.bind`,
`socket.create_connection`, `socket.getaddrinfo`, `socket.socketpair`. `urllib.request.urlopen`
constructs an `http.client.HTTPConnection`/`HTTPSConnection`, whose `.connect()` method calls
`socket.create_connection(...)` internally — one of the seven patched targets — so **any** unstubbed
`urllib` call under the installed block raises `NetworkAccessBlockedError` (an `OSError` subclass)
before any DNS resolution or TCP handshake occurs. This was not measured live this session (doing so
would itself be a network attempt), but is a structural fact of `http.client`'s own implementation and
directly confirmed by the module's own docstring, which names `urllib`-shaped calls as covered
(`aa4_suite_netblock.py:1-11`, "It does not cover the subprocess channel... $D30-01$'s choice avoids
that gap entirely by construction").

**The proof test to write (TRANSPORT-07's positive control):**

```python
# tests/test_demo1b_github_transport.py — design, not yet written
def test_an_unstubbed_fetch_is_refused_by_the_netblock() -> None:
    """Positive control: call the module's real low-level fetch function, pointed at a
    syntactically valid but never-reachable host, with the netblock installed (this test file
    is run only with -p tests.aa4_suite_netblock), and assert it raises rather than silently
    succeeding or hanging. Proves TRANSPORT-07's claim is load-bearing, not merely asserted."""
    with pytest.raises(aa4_suite_netblock.NetworkAccessBlockedError):
        transport._github_get(
            "https://api.github.com/repos/oscarmackjr-twg/RiskMVP",
            token_provider=lambda: "synthetic-not-a-real-token",
        )
```

Run form: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_github_transport.py -k test_an_unstubbed_fetch_is_refused_by_the_netblock`.
This test is safe to run — it never leaves the process, because `socket.create_connection` raises
immediately, before any actual network I/O begins.

**What the netblock does NOT need to gain for Phase 30:** no new `_PATCH_TARGETS` entry, because
`urllib` reaches exactly the channel already covered. Only the subprocess channel (which D30-01's
choice of `urllib` over `gh api` avoids entirely) would have needed new coverage.

## Architecture Patterns — Objective 4: Every Pin A New `demo1b_*` Module Trips

### Pre-registered SEC-23-01 figures (D30-06)

Measured this session (`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock
tests/test_demo1a_profile_boundaries.py -k "test_the_module_scope_figures_are_the_measured_set or
test_the_outside_glob_routing_exemptions_are_the_measured_set"` → `2 passed, 21 deselected`):
current state is `outside == 36`, of which `demo1b_contracts.py` is the one non-legacy, non-`demo1a_`
addition (`tests/test_demo1a_profile_boundaries.py:1037-1058`, ruling DI-29-01-01).

**Recommended module list (6 new `src/hayes_verify/demo1b_*` files), pre-registered for the plan:**

| # | Module | Role | Imports `urllib`/`http`? |
|---|--------|------|---------------------------|
| 1 | `demo1b_github_transport.py` | The one GET-only, SHA-explicit HTTP call site | **Yes — the only one** |
| 2 | `demo1b_live_repository_evidence_provider.py` | `RepositoryEvidenceProvider` implementation | No — calls #1's typed functions |
| 3 | `demo1b_live_platform_evidence_provider.py` | `PlatformEvidenceProvider` implementation (CTRL-022, CTRL-042) | No — calls #1's typed functions |
| 4 | `demo1b_live_target_resolution.py` | Live target-identity resolver (mirrors the 5-check shape, see Objective 6) | No — calls #1's typed functions |
| 5 | `demo1b_retained_response_writer.py` | Persists raw responses with provenance (TRANSPORT-06) | No — pure filesystem write |
| 6 | `demo1b_retained_response_replay_provider.py` | Reconstructs provider envelopes from retained artifacts, no network | No — pure filesystem read |

If the planner also scopes the orchestrator gap named in the Summary into this phase, that is a 7th
module (`demo1b_evidence_acquisition.py`); pre-register accordingly and adjust the arithmetic below by
one.

**Resulting SEC-23-01 figures the plan should pin (6-module case):**
- `len(outside) == 42` (36 + 6)
- The new-since-Phase-23 name set grows from `{"demo1b_contracts.py"}` to `{"demo1b_contracts.py",
  "demo1b_github_transport.py", "demo1b_live_repository_evidence_provider.py",
  "demo1b_live_platform_evidence_provider.py", "demo1b_live_target_resolution.py",
  "demo1b_retained_response_writer.py", "demo1b_retained_response_replay_provider.py"}` (7 members)
- `len(outside - <that 7-member set>) == 35` stays unchanged (this is the pre-Phase-23 legacy floor)

Mirror DI-29-01-01's edit shape exactly in
`tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set`'s
docstring and assertions.

**Consumer-predicate sweep (`_gate_bypassing_consumers`, `test_no_module_at_all_consumes_a_profile_except_through_the_phase_23_gate`,
`tests/test_demo1a_profile_boundaries.py:1004-1009`):** none of the six new modules read a
`controls`/profile-shaped structure — they are pure transport/acquisition/persistence concerns, not
profile consumers — so this total sweep should stay green with zero code changes. **Verify, don't
assume:** run it after adding the modules; a false pass would be silent (this is exactly the total
sweep D30-06's own docstring exists to make non-vacuous).

**`ADOPTION_COLLISION_SCAN_GLOBS`** (`tests/test_demo1a_adoption_manifest.py:539-543`) is
`("src/hayes_verify/*.py", "tests/test_*.py", "schemas/*.json")` — a *wide* glob that **does** reach
every new demo1b file (unlike SEC-23-01's narrow `demo1a_*.py` glob). This scanner detects
byte-identical copies from `origin/main`'s own history; it is not a count pin, and since these are
genuinely new files (never existed on `origin/main`), it should not fire. No action needed beyond
running `tests/test_demo1a_adoption_manifest.py` once after adding the modules, per the same
non-vacuity discipline.

**`SANCTIONED_SUBPROCESS_READERS`** (`tests/test_demo0_summary.py:54-62`, checked by
`assert_reach_only_sanctioned_subprocess_readers`, `:739-763`) — this gate is scoped **only** to
`hayes_verify.demo0_summary` and `hayes_verify.demo0_report`'s own transitive import closures
[VERIFIED: `tests/test_demo0_summary.py:766-776`, read this session — the loop iterates exactly those
two module paths, not a suite-wide surface]. None of Phase 30's new modules are imported by either of
those two, and D30-01 chose `urllib` (not `subprocess`) in any case, so this pin is **not tripped by
Phase 30 under any module design** — recorded for completeness per the additional-context instruction,
not because it is a real risk here.

**Phase 15 discovery-token lesson.** `demo0_component_discovery.py`'s signature declarations include at
least a `source_token="applicability_state"` (`:225`) and `content_tokens=("live_evaluat",)` (`:298`,
scoped further by `scoped_content_token="evaluator"`) — a new module's source text or docstring
containing one of these substrings can silently reclassify an AUTH-04 component (measured precedent:
`demo1a_evidence_acquisition.py`'s own docstring names this exact hazard for its chosen function name).
**Run every `tests/test_demo0_*.py` after adding each new module**, as the existing canonical-refs entry
already instructs; do not attempt to hand-enumerate every banned token as a substitute for running the
sweep — the sweep is the enforcing check, not this research document.

## Architecture Patterns — Objective 5: D30-07's New Network-Import Confinement Gate

Mirror `tests/test_aa4_suite_offline.py::test_suite_wide_network_capable_imports_are_confined`
(`:559-598`), scoped to demo1b instead of aa4. Recommended design, additive (never touching the
existing AA4 gate):

```python
# tests/test_demo1b_phase30_governance.py — design, not yet written
_NETWORK_CAPABLE_MODULES: frozenset[str] = frozenset(
    {"socket", "http", "urllib", "requests", "httpx", "ftplib", "telnetlib", "smtplib",
     "asyncio", "subprocess"}
)

# Exactly one entry: the sole module D30-07 permits to import urllib/http.
_SANCTIONED_DEMO1B_NETWORK_CAPABLE_IMPORTS: dict[str, frozenset[str]] = {
    "src/hayes_verify/demo1b_github_transport.py": frozenset({"urllib"}),
    # Add "tests/test_demo1b_github_transport.py": frozenset({"urllib"}) ONLY if that test file
    # itself needs to construct a real urllib.error.HTTPError for a synthetic-response test --
    # measure this at plan-writing time rather than assuming it; prefer a hand-built fake
    # exception object over importing urllib.error where possible, to keep the sanctioned set at
    # exactly one entry.
}

def _derive_demo1b_surface() -> set[str]:
    """Every src/hayes_verify/demo1b_*.py and tests/test_demo1b_*.py file, derived from the tree
    -- never a hand-written enumeration (the same T-2-43 mitigation shape the AA4 gate uses)."""
    ...

def test_demo1b_network_capable_imports_are_confined() -> None:
    """D30-07: exactly the sanctioned module(s) above may import a network-capable module;
    every other demo1b-surface file goes red. Additive -- does not alter
    test_suite_wide_network_capable_imports_are_confined's own aa4-scoped surface or map."""
    ...
```

Because every non-transport demo1b module calls only `demo1b_github_transport`'s typed public
functions (e.g. `get_commit`, `get_tree`, `get_blob`, `get_repository`) — never `urllib` directly —
a plain first-level `Import`/`ImportFrom` AST scan (mirroring `_import_targets`,
`tests/test_aa4_suite_offline.py:462-500`) is sufficient; the AA4 gate's transitive-sibling-capability
closure exists to solve a bare-module-name import pattern specific to `tests/`'s own lack of a package
`__init__.py` (AA4 test files `import aa4_suite_structural_map` by bare name) and does not apply the
same way to `src/hayes_verify/demo1b_*.py` files, which import each other (if at all) through the
`hayes_verify.` package prefix. **Recommendation: keep the new gate's design simple — a direct-import
scan only — and add a dynamic-import check (`importlib.import_module`/`__import__` detection, mirroring
`_import_targets`'s own handling) as defense-in-depth, since it costs nothing and precedent already
exists to copy.**

## Architecture Patterns — Objective 6: The Live Target Resolver (D30-05)

`demo1a_target_resolution.py`'s five checks, first-match-wins (`_TARGET_CHECKS`, `:144-150`),
re-read this session:

1. `TARGET_SHA_TOO_SHORT` — pure string check, no I/O
2. `TARGET_REPOSITORY_NOT_REGISTERED` — repository name is a registry key
3. `TARGET_REPOSITORY_SUBSTITUTED` — the registration's root-commit fingerprint still matches
4. `TARGET_OBJECT_MISSING` — the contracted commit object exists
5. `TARGET_REF_MOVED` — the registration's identity ref still resolves to the contracted commit

**D30-05 ruled only check 5's live meaning** ("API SHA drift": the commit the API returns for the
pinned SHA carries exactly that SHA; a fetched tree or blob belongs to that commit) and explicitly
distinguished it from check 4 (still a 404/422). **No ruling addresses check 3's live analogue.**

For a single, fully-const-pinned live target (host/owner/name are schema `const`s, not a multi-target
registry the way fixtures are), check 3's original intent — "a registered root that happens to contain
the contracted SHA must still be refused if it isn't genuinely the registered repository" — has no
clean live equivalent: nothing in the ruled target tuple pins an expected GitHub repository `id`/
`node_id` against which a live `GET /repos/{owner}/{repo}` response could be compared. **Recommendation
(flagged as an assumption needing developer awareness, not a blocking gap for this phase):** do not
port `TARGET_REPOSITORY_SUBSTITUTED` to the live resolver in Phase 30. Ship four codes —
`TARGET_SHA_TOO_SHORT`, `TARGET_REPOSITORY_NOT_REGISTERED`, `TARGET_OBJECT_MISSING`, and
`TARGET_REF_MOVED` (repurposed per D30-05) — with a docstring paragraph stating explicitly, in
`demo1a_target_resolution.py:46-52`'s own style, that check 3 is deliberately not ported and why. If a
"same repository, not silently recreated" signal is later wanted, it can be added as a disclosed,
non-refusing provenance field (the observed `id`/`node_id`) surfaced at Phase 31's go/no-go packet for
the developer's own visual confirmation, rather than invented as a code-enforced refusal this research
cannot justify against the ruled tuple's actual content.

**Live registration shape (recommended, mirrors `TargetRegistration` minus git-local fields):**

```python
class LiveTargetRegistration(NamedTuple):
    repository_host: str
    repository_owner: str
    repository_name: str
```

(No `repository_root`/`identity_refname` — those are git-local concepts with no live analogue given
check 3 is not ported.)

**Chain order recommendation, reusing D24-04's own reasoning verbatim in spirit:**
1. SHA shape (pure string, before any request is built)
2. Registration lookup (before any request, since nothing to call without a registered repo)
3. Object existence (`GET commits/{sha}` — 404/422 → refuse)
4. API self-consistency (`response["sha"] == pinned_sha`; a walked tree/blob traces back to that
   commit's own `tree.sha`)

## Architecture Patterns — Objective 7: Credential Handling (D30-02, TRANSPORT-04)

**Where the environment variable is read: nowhere in this phase's own modules.** Per PITFALLS.md's own
recommendation (already vetted against this codebase's zero-argument-seam discipline) and D30-02's
text ("The code reads it only in the run command's entry path"), `demo1b_github_transport.py` must
accept the credential as a **zero-argument callable** (`token_provider: Callable[[], str]`), never a
plain `str` parameter and never an `os.environ.get(...)` call inside the module itself. The actual
`os.environ` read belongs to Phase 31's thin entry-point script.

**What Phase 30 should pin now:** the environment variable's *name*, as a documented constant (Claude's
Discretion per D30-02), even though the read itself happens later — e.g.
`demo1b_github_transport.CREDENTIAL_ENV_VAR_NAME: Final[str] = "HAYES_DEMO1B_GITHUB_TOKEN"`, referenced
in the module's own docstring and in whatever go/no-go packet Phase 31 writes, so the name is not
re-invented per phase.

**Header injection point:** `Authorization: Bearer <token>` [CITED: STACK.md, docs.github.com] plus
`Accept: application/vnd.github+json` and `X-GitHub-Api-Version: 2022-11-28` pinned explicitly (never
omitted to rely on the default). The token is added to the header dict at the single low-level call
site, never assembled into a URL (GitHub never accepts the token as a query parameter, so this is
achievable by construction).

**Redaction design, three independent surfaces (mirror T-24-74/75/76's "joint claim, no single test
carries the whole burden" discipline):**

1. **Exception messages.** Every caught `urllib.error.HTTPError`/`URLError` is converted to a synthetic
   string built from `(status_code, reason)` only — never `str(exc)` verbatim, which can embed the full
   request object including headers for some client shapes. Mirrors `_call_seam`'s own
   `{"provider_exception_type": type(exc).__name__}` pattern (`demo1a_evidence_acquisition.py:291-310`)
   — never the raw exception text.
2. **Retained artifacts.** The writer persists only response-side data (status, a small headers
   allowlist, body bytes, URL, retrieved-at instant) — never the request object, which is the only
   place the `Authorization` header value lives.
3. **A dedicated sweep test.** `test_no_token_shaped_string_appears_in_any_classified_error_or_retained_artifact`
   — construct the transport with a synthetic, obviously-fake token (e.g.
   `"github_pat_" + "SYNTHETIC_NOT_REAL_0000000000000000000000000000000000000000000000000000000000000000000"`,
   shaped like GitHub's own fine-grained PAT prefix `github_pat_`, and separately one shaped like the
   classic `ghp_` prefix), force every distinct failure path (401, 403, 404, malformed JSON, a
   truncated tree), and assert the token substring is absent from every exception string, retained
   artifact, and log line. **Both credential shapes matter**: `github_pat_...` (fine-grained, what D30-02
   actually selects) and `ghp_...` (classic) — testing only one shape and generalizing the claim to
   "credentials" would be exactly the "proof by absence with no test proving it" pattern CLAUDE.md's
   threat-model rule forbids.

## Architecture Patterns — Objective 8: Retained-Response Writer And Replay Provider (TRANSPORT-06)

**Provenance fields per retained artifact:** `url` (full request URL, no query-string token — GitHub
never needs one), `method` (always `"GET"`), `status` (int), `headers` (the allowlisted subset named in
Objective 2), `body_sha256` (recomputed from bytes, never trusted from a header), `retrieved_at_utc`,
and an `artifact_id` local to the run (mirrors `evidence_record_id`'s `EV-NNNN` shape, e.g.
`RESP-NNNN`).

**Where it writes — a caller-supplied `root: Path`, never a hardcoded path.** Per this phase's own
hazard list, tests must use `tmp_path`, never `evidence/`. `src/hayes_verify/demo1a_assessment_package_writer.py`'s
`seal_package(package, *, segments, root)` (`:377`) and its path-confinement machinery
(`_require_confined`, `_confined_target`, symlink-hop-limited resolution) is the precedent to mirror,
not necessarily to import directly — importing it from a demo1b module would cross the demo1a/demo1b
namespace boundary for a utility that is generic enough to duplicate cheaply (a handful of lines) and
keep the demo1b surface self-contained. **Recommendation:** write a small,
demo1b-local confinement helper (same discipline, own module), rather than importing
`demo1a_assessment_package_writer` from a demo1b module — the latter would also need its own D30-06-shaped
pin accounting for a cross-namespace import that currently has no precedent anywhere else in the tree.

**Where the real run will eventually write (Phase 31's decision, not Phase 30's):** ARCHITECTURE.md
recommends `evidence/demo1a_runs/<run_id>/retained_responses/`, reusing `demo1a_run_entrypoint.RUN_OUTPUT_ROOT`.
This phase should **not** hardcode that path or import `demo1a_run_entrypoint` — the writer's `root`
parameter stays caller-injected, and Phase 31 decides the real value (possibly `evidence/demo1b_runs/`
instead, given the demo1a/demo1b split Phase 29 established). Flagged under Open Questions.

**Replay provider design:** reads every retained artifact under a given root, reconstructs the same
envelope shape the live providers produced (`records`/`missing_paths`/`read_error`/`commit_sha` for
repository; `records`/`read_error` for platform), and imports **no** network-capable module at all —
its own import-closure test is a direct, simple proof (unlike the live providers, which need the
joint-proof discipline because they *do* reach the transport).

```python
# tests/test_demo1b_retained_response_replay_provider.py — design
def test_replay_provider_opens_no_socket_and_imports_no_network_capable_module(
    tmp_path: Path,
) -> None:
    """The replay provider reconstructs the exact envelope a live provider produced, from
    retained artifacts alone, with zero network capability -- proven both by import-closure
    scan and by running under the installed netblock."""
    ...
```

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---------|-------------|-------------|-----|
| GET-only enforcement | A convention/docstring claim that "this module only calls GET" | A named `ALLOWED_HTTP_METHODS: Final = frozenset({"GET"})` checked *before* `urllib.request.Request(...)` is constructed | Mirrors `demo1a_git_reader.ALLOWED_GIT_VERBS`'s own precedent (`demo1a_git_reader.py:102`, checked before argv construction, `:268-270`) — a docstring claim is not a control per CLAUDE.md's own threat-model rule |
| Path-traversal-safe artifact writes | A hand-rolled `os.path.join` + existence check | The confinement discipline `demo1a_assessment_package_writer.py`'s `_require_confined`/`_confined_target` already proves out (symlink hop limits, Windows reparse-point handling) — duplicate the *pattern*, not necessarily the code, per Objective 8 |
| Canonical JSON for digest computation | `json.dumps(..., sort_keys=True)` reinvented per module | The identical idiom both existing fixture providers already use (`build_platform_evidence_record`, `demo1a_platform_evidence_provider.py:128-129`) — copy the exact call shape, since D21-05's "one canonical form" discipline is a project-wide norm even though this phase's own records don't cross the demo1a/demo1b boundary |
| Cross-file `$ref` resolution | N/A this phase — no schema edits | N/A | Phase 30 makes no schema changes; the frozen `9674daa5e1` bytes stay untouched |
| Refusal-code derivation | A second hand-written tuple of code strings | `tuple(code for code, _predicate in _CHECKS)`, mirroring `TARGET_RESOLUTION_REFUSAL_CODES`'s own derivation (`demo1a_target_resolution.py:154-156`, IN-01's already-repaired defect class in this codebase) | A hand-duplicated second literal is exactly the drift risk IN-01 already found and fixed once |

**Key insight:** every mechanism this phase needs — zero-argument seam purity, verb allowlisting,
digest-recompute-never-trust, path confinement, derived-not-duplicated code tuples — already exists
once in this codebase, proven, for a different transport (local git / recorded fixture files). Nothing
here needs a genuinely new *technique*; it needs the same techniques ported to HTTP.

## Common Pitfalls

### Pitfall 1: Credential leakage through exception messages, retained artifacts, or the writer
**What goes wrong:** an unhandled `HTTPError`'s default `str()` embeds the full request including
headers on some client shapes; a provenance record that stores the request object "for auditability."
**Why it happens:** read-only + single-repository scope feels safe enough to be casual about.
**How to avoid:** zero-argument credential injection (Objective 7); redact every raised exception to a
synthetic `(status, reason)` string; the writer persists response-side data only.
**Warning signs:** any function signature in the transport module takes `token: str` as a plain
parameter rather than a zero-argument seam; the retained-artifact schema has an unconstrained
`request: object`-shaped field.

### Pitfall 2: Partial acquisition (rate limit, truncation, 403 on an elevated endpoint) read as absence
**What goes wrong:** the two providers' `read_error` field already carries any classified failure as a
governed stop (the pure orchestrator, if/when one exists, treats a non-`None` `read_error` as
`*_PROVIDER_UNAVAILABLE`, never as "zero records = nothing found") — **but only if the live provider
actually classifies these as `read_error` rather than silently returning `{"records": (), "read_error":
None}`**, which is what a too-broad `except Exception: return empty` block would produce.
**Why it happens:** the existing fixture providers' own `except Exception` blocks (`demo1a_repository_evidence_provider.py:227`,
`demo1a_platform_evidence_provider.py:184`) were written for a filesystem/git failure universe that has
no "empty success" shape to confuse with a real failure; copying that broad-catch pattern verbatim for
HTTP, where a rate-limited *200-shaped-looking-empty* response is possible, reintroduces exactly the
confusion those modules' own design avoided by accident rather than by a distinguishing check.
**How to avoid:** classify `403`/`429`/`truncated: true`/an admin-only `404` into `read_error` strings
that name the cause (`"RateLimited: ..."`, `"PaginationTruncated: ..."`, `"ForbiddenEndpoint: ..."`),
never falling through to the same shape as "the declared path genuinely doesn't exist at this commit."
**Warning signs:** any `except Exception:` block in the transport or providers that returns the same
envelope shape for a classified HTTP failure as for a clean "not found."

### Pitfall 3: SHA drift — building a request without the pinned commit explicit at every call site
**What goes wrong:** a convenience helper with `ref: str = "main"` as a default, or a URL template
missing the SHA/tree-SHA parameter entirely, silently reads `HEAD` instead of the ruled commit.
**How to avoid:** every typed transport function (`get_commit`, `get_tree`, `get_blob`) takes the SHA
as a required, no-default keyword argument; `inspect.signature` can assert this structurally
(`test_transport_functions_have_no_default_for_commit_or_tree_sha`).
**Warning signs:** any request-building function has a default value for a ref/SHA parameter.

### Pitfall 4: `EMS-CTRL-042`'s record silently reclassified as `EMS_REPOSITORY_EVIDENCE`
**What goes wrong:** because CTRL-042's live acquisition *mechanism* is commit→tree→blob — identical to
the repository provider's own mechanism — it is easy to build `evidence_source_class` from "which
function fetched this" rather than "which control this record answers," producing a record classified
`EMS_REPOSITORY_EVIDENCE` when the profile's own classification (Phase 23/24, unchanged by this phase)
says `EMS_PLATFORM_EVIDENCE`.
**Why it happens:** the mechanism and the classification happen to coincide in code shape but not in
meaning.
**How to avoid:** the live platform provider constructs the record with `evidence_source_class =
PLATFORM_EVIDENCE_SOURCE_CLASS` (a module-local constant, "EMS_PLATFORM_EVIDENCE") regardless of which
transport helper it called internally — never let the record builder infer the class from the call
site's own name.
**Warning signs:** a `test_ctrl_042_evidence_source_class_is_platform_not_repository` (or equivalent)
does not exist, or the class is derived positionally from which transport function returned bytes
rather than set explicitly by the platform provider's own record builder.

### Pitfall 5: Forgetting `-p tests.aa4_suite_netblock` on a new test file
**What goes wrong:** a bare `pytest tests/test_demo1b_github_transport.py` never loads the netblock
plugin (`aa4_suite_netblock.py:25-31`'s own documented opt-in limit) — a test that forgets the flag
would attempt a real connection in an environment where outbound is reachable.
**How to avoid:** every new demo1b test file that imports or exercises the transport documents the
required invocation in its own module docstring, mirroring `demo1a_run_entrypoint.py:102-105`'s
reproduction-line pattern; a meta-test can assert the docstring names the flag verbatim.
**Warning signs:** any new test file under `tests/test_demo1b_*` has no `-p tests.aa4_suite_netblock`
mention in its own docstring.

## Code Examples

### The transport module's one low-level call site (design)
```python
# Source: pattern derived from demo1a_git_reader.py's verb-allowlist-before-argv discipline
# (demo1a_git_reader.py:268-270) and demo1a_repository_evidence_provider.py's digest-recompute
# discipline, ported to HTTP -- not copied from any existing file verbatim.
ALLOWED_HTTP_METHODS: Final[frozenset[str]] = frozenset({"GET"})
API_VERSION: Final[str] = "2022-11-28"
CREDENTIAL_ENV_VAR_NAME: Final[str] = "HAYES_DEMO1B_GITHUB_TOKEN"  # read only in Phase 31's entry script


def _github_get(
    url: str, *, token_provider: Callable[[], str], method: str = "GET"
) -> TransportResponse:
    if method not in ALLOWED_HTTP_METHODS:
        raise TransportPreconditionError(f"method {method!r} is not on the read-only allowlist")
    request = urllib.request.Request(
        url,
        method="GET",
        headers={
            "Authorization": f"Bearer {token_provider()}",
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": API_VERSION,
        },
    )
    try:
        with urllib.request.urlopen(request) as response:
            body = response.read()
            status = response.status
            headers = {k: v for k, v in response.headers.items() if k in _RECORDED_HEADER_NAMES}
    except urllib.error.HTTPError as exc:
        return TransportResponse(status=exc.code, headers={}, body=b"", error=f"HTTPError: {exc.code}")
    except urllib.error.URLError as exc:
        return TransportResponse(status=None, headers={}, body=b"", error=f"URLError: {exc.reason!r}")
    return TransportResponse(status=status, headers=headers, body=body, error=None)
```

### The repository provider's record classification (design, mirrors the fixture provider exactly)
```python
# Mirrors src/hayes_verify/demo1a_repository_evidence_provider.py:123-147's shape exactly,
# differing only at source/acquisition_method (Objective 1's table).
def build_live_repository_evidence_record(
    *, owner: str, repo: str, commit_sha: str, path: str, blob_bytes: bytes,
    evidence_record_id: str, recorded_at_utc: str,
) -> dict:
    source = f"live_github_api:{owner}/{repo}@{commit_sha}:{path}"
    digest = hashlib.sha256(blob_bytes).hexdigest()
    return {
        "evidence_record_id": evidence_record_id,
        "evidence_source_class": "EMS_REPOSITORY_EVIDENCE",
        "source": source,
        "acquisition_method": "LIVE_GITHUB_COMMIT_TREE_BLOB_READ",
        "recorded_at_utc": recorded_at_utc,
        "content_sha256": digest,
    }
```

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | `TARGET_REPOSITORY_SUBSTITUTED` has no clean live analogue and should not be ported in Phase 30 | Objective 6 | If the developer disagrees, the live resolver ships with a 4-code chain instead of 5, and a later phase needs a schema-shaped addition to pin an expected repository `id`; low cost to add later since it is purely additive |
| A2 | `demo1a_evidence_acquisition.py`'s `RepositoryEvidenceProvider`/`PlatformEvidenceProvider` envelope shapes are the right target shape for the live providers even though no demo1b orchestrator consumes them yet | Objective 1, Summary | If Phase 31 designs a materially different envelope, Phase 30's providers need a compatibility shim rather than a rewrite — moderate cost, not high |
| A3 | The real run's retained-response root will live under `evidence/` (exact subpath TBD by Phase 31) | Objective 8 | No cost to Phase 30 itself since tests use `tmp_path`; only affects Phase 31's wiring decision |
| A4 | GitHub REST response shapes (commit/tree/blob/repository JSON fields) match STACK.md's Sept-27-2026 citations, not independently re-fetched this session | Objective 2 | If GitHub's API shape has changed since, the synthetic fixtures would need adjustment before Phase 31's real run — but Phase 30's own tests only need internal consistency with these synthetic shapes, not live accuracy, so this risk is low for THIS phase and higher for Phase 31 |
| A5 | No demo1b acquisition orchestrator exists and Phase 30's four-part scope does not include building one | Summary, Objective 1 | If the planner disagrees and scopes a 7th module here, all SEC-23-01 arithmetic in Objective 4 shifts by one module — cheap to adjust, flagged explicitly so it isn't missed |

**If this table were empty, no user confirmation would be needed — it is not empty:** A1 and A5 in
particular are genuine open design forks not settled by any CONTEXT.md ruling and should be surfaced
to the developer if the planner cannot resolve them from this research alone.

## Open Questions (RESOLVED: Q1 by D30-09, orchestrator built in Phase 30; Q2 by 30-04, both providers call the transport's typed reads directly and neither imports the other; Q3 by 30-01's pinned classify_response vocabulary)

1. **Does a demo1b-namespace acquisition orchestrator belong in Phase 30, Phase 31, or nowhere named
   yet?**
   - What we know: `demo1a_evidence_acquisition.py` cannot serve a live run (hard-pinned to `fixture:`);
     Phase 30's own Phase Boundary text names four parts, not five; Phase 31's stated scope is "the
     go/no-go checkpoint and the run itself," which presupposes something already knows how to run.
   - What's unclear: which phase's plan actually writes this module.
   - Recommendation: the planner should either (a) add a thin `demo1b_evidence_acquisition.py` as a
     5th deliverable in this phase — cheapest, since Phase 30 already builds every seam it would
     compose, and it stays provably fixture-proven with the rest of this phase's work — or (b) write an
     explicit note into Phase 30's own closing SUMMARY naming the gap for Phase 31's research step to
     pick up deliberately. Silence (building the four parts and never mentioning this) is the one
     option this research does not support.

2. **Should the live platform provider import the live repository provider for its CTRL-042 blob
   reads, or should both call the shared transport module independently?**
   - What we know: both need the same commit→tree→blob mechanism; D30-07 wants exactly one module
     importing `urllib`/`http`.
   - What's unclear: whether a repository-provider→platform-provider dependency is architecturally
     cleaner than duplicating a thin tree-walk helper in both, or than factoring the tree-walk into the
     shared transport module itself as a third typed function.
   - Recommendation: put the tree-walk-and-filter-by-path helper in `demo1b_github_transport.py`
     itself (a `get_blob_at_path(owner, repo, commit_sha, path, *, token_provider)` convenience
     wrapping `get_commit`/`get_tree`/`get_blob`), so both providers call the transport module directly
     and neither provider imports the other — keeps the dependency graph a strict star around the one
     sanctioned transport module.

3. **Exact rate-limit-header-to-`read_error`-string classification (TRANSPORT-05, Claude's Discretion).**
   - What we know: nothing is retried; a `403`/`429` with `X-RateLimit-Remaining: 0` must become a
     classified `read_error`, never an empty-success shape.
   - What's unclear: the exact string vocabulary (open, per CONTEXT.md's own grant of discretion here).
   - Recommendation: adopt a small closed set mirroring the existing `f"{type(exc).__name__}: {exc}"`
     shape both fixture providers already use, e.g. `"RateLimited: retry-after unavailable, 403 with
     X-RateLimit-Remaining=0"`, `"ForbiddenEndpoint: 404 on an endpoint requiring elevated scope"`,
     `"PaginationTruncated: tree response truncated=true"` — named, greppable, and distinguishable from
     each other in a written record without needing a new schema field.

## Environment Availability

| Dependency | Required By | Available | Version | Fallback |
|------------|------------|-----------|---------|----------|
| `urllib.request` (stdlib) | TRANSPORT-01..07 | ✓ | Python 3.12.10 stdlib | — |
| `jsonschema` | Unaffected — no schema edits this phase | ✓ | 4.26.0 [VERIFIED] | — |
| `referencing` | Unaffected | ✓ | 0.37.0 [VERIFIED] | — |
| `pytest` | All test execution | ✓ | 8.4.2 [VERIFIED] | — |
| GitHub REST API (`api.github.com`) | Nothing in Phase 30 — never called live | N/A (not authorized this phase) | — | Every test uses a synthetic recorded/monkeypatched response; no live reachability check is needed or performed |

**Missing dependencies with no fallback:** none.
**Missing dependencies with fallback:** the live GitHub API itself is the one "dependency" this phase
never exercises directly — its fallback (synthetic recorded responses) is not a degraded mode, it is
the entire, deliberate design of this phase (TRANSPORT-07).

## Validation Architecture

### Test Framework
| Property | Value |
|----------|-------|
| Framework | pytest 8.4.2 |
| Config file | `pyproject.toml` `[tool.pytest.ini_options]` — `testpaths = ["tests"]`, no `addopts` change (netblock stays opt-in) |
| Quick run command (per new file) | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_<module>.py` |
| Full suite command | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock` — **do not run this during research or without backgrounding it**; per this phase's own hazards, confirm `ps -W \| grep -i venv \| grep -ic "pytho[n]"` prints `0` first, one process at a time, anything over 60s through `run_in_background` |

### Phase Requirements → Test Map
| Req ID | Behavior | Test Type | Automated Command | File Exists? |
|--------|----------|-----------|-------------------|-------------|
| TRANSPORT-01 | Repository provider reads commit→tree→blob, never a ref | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_live_repository_evidence_provider.py -x` | ❌ Wave 0 |
| TRANSPORT-02 | Platform provider serves CTRL-022/042 at the ruled endpoints | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_live_platform_evidence_provider.py -x` | ❌ Wave 0 |
| TRANSPORT-03 | GET-only, ruled-paths-only, named test refuses a non-GET attempt before any socket opens | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_github_transport.py -k verb_allowlist -x` | ❌ Wave 0 |
| TRANSPORT-04 | No token-shaped string in any exception/artifact/log | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_github_transport.py -k redaction -x` | ❌ Wave 0 |
| TRANSPORT-05 | Rate-limit/404/truncation classified, never retried, never read as absence | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_live_repository_evidence_provider.py -k acquisition_incomplete -x` | ❌ Wave 0 |
| TRANSPORT-06 | Every raw response retained with provenance | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_retained_response_writer.py -x` | ❌ Wave 0 |
| TRANSPORT-07 | No test opens a network connection; new demo1b-scoped import gate | unit + governance | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_phase30_governance.py -x` | ❌ Wave 0 |

### Sampling Rate
- **Per task commit:** the quick run command for the file(s) just touched, plus
  `tests/test_demo1a_profile_boundaries.py -k "module_scope or consumer"` and
  `tests/test_demo0_summary.py` (Phase 15 discovery-token sweep) after any new module is added.
- **Per wave merge:** the full demo1b-scoped surface, `./.venv/Scripts/python.exe -m pytest -q -p
  tests.aa4_suite_netblock tests/test_demo1b_*.py`.
- **Phase gate:** full suite green before `/gsd-verify-work` (background it; do not run it during
  research).

### Wave 0 Gaps
- [ ] `tests/test_demo1b_github_transport.py` — covers TRANSPORT-03, TRANSPORT-04, TRANSPORT-07
- [ ] `tests/test_demo1b_live_repository_evidence_provider.py` — covers TRANSPORT-01, TRANSPORT-05
- [ ] `tests/test_demo1b_live_platform_evidence_provider.py` — covers TRANSPORT-02, TRANSPORT-05
- [ ] `tests/test_demo1b_live_target_resolution.py` — covers the D30-05 API-SHA-drift check
- [ ] `tests/test_demo1b_retained_response_writer.py` — covers TRANSPORT-06
- [ ] `tests/test_demo1b_retained_response_replay_provider.py` — covers the replay half of TRANSPORT-06
- [ ] `tests/test_demo1b_phase30_governance.py` — covers TRANSPORT-07's new import-confinement gate and
      D30-06's SEC-23-01 pin update
- [ ] Fixture directory `tests/fixtures/demo1b/transport/` — synthetic recorded GitHub REST responses
      (Objective 2)
- Framework install: none — pytest 8.4.2 is already present and configured.

## Security Domain

### Applicable ASVS Categories

| ASVS Category | Applies | Standard Control |
|---------------|---------|-------------------|
| V2 Authentication | No | This is not a user-authentication surface; the "credential" is a machine-to-machine API token, handled under V6/custom controls below |
| V3 Session Management | No | No session concept |
| V4 Access Control | Partial | The PAT's own scope (Contents:read + Metadata:read only) is the access-control boundary; enforced by the developer at token-creation time (out of this phase's code), reinforced in-process by the GET-only verb allowlist (TRANSPORT-03) |
| V5 Input Validation | Yes | Every response body is `json.loads`'d and every field read with `.get()`/explicit type checks, never trusted structurally — mirrors both existing providers' `isinstance` guards throughout |
| V6 Cryptography | Yes | `hashlib.sha256` for digest recomputation (never hand-rolled); TLS verification via `urllib.request`'s default `ssl.create_default_context()`, never disabled |

### Known Threat Patterns for this stack

| Pattern | STRIDE | Standard Mitigation |
|---------|--------|-----------------------|
| Credential (PAT) disclosure via exception/log/artifact | Information Disclosure | Zero-argument credential injection; redaction sweep test with two synthetic token shapes (`github_pat_...`, `ghp_...`); writer persists response-side data only |
| SHA drift — evidence acquired from the wrong commit presented as evidence about the pinned one | Spoofing / Tampering | Every call carries the pinned SHA explicitly, no default; post-response self-consistency check (D30-05) refuses a disagreeing `sha` field |
| Partial acquisition (rate limit/truncation/403) silently read as "no evidence" | Tampering (of meaning, not bytes) | Explicit `read_error` classification per failure cause, never falling through to the same shape as a clean empty result |
| Non-GET request reaching a real endpoint (accidental write) | Elevation of Privilege | `ALLOWED_HTTP_METHODS == {"GET"}` enforced before request construction, proven by a test that attempts a non-GET call and asserts refusal before any socket opens |
| A test silently reaching the real network | Tampering (of the offline-proof claim itself) | `-p tests.aa4_suite_netblock` documented per file, proven this session to cover `urllib`'s actual connect path; the new D30-07 gate closes the import-confinement half |

## Sources

### Primary (HIGH confidence — read directly this session)
- `src/hayes_verify/demo1a_evidence_acquisition.py` (full read) — the four `Protocol` seams,
  `_call_seam`, the ten-check chain, `FIXTURE_SOURCE_PREFIX`.
- `src/hayes_verify/demo1a_repository_evidence_provider.py` (full read) — record builder, envelope
  shape, verb-allowlist positioning.
- `src/hayes_verify/demo1a_platform_evidence_provider.py` (full read) — record builder, fixture-glob
  discovery.
- `src/hayes_verify/demo1a_target_resolution.py` (full read) — five-check chain, refusal codes.
- `src/hayes_verify/demo1b_contracts.py` (full read) — the Phase 29 loader/validator precedent.
- `src/hayes_verify/demo1a_assessment_package_writer.py` (surface scan) — path-confinement precedent.
- `src/hayes_verify/demo1a_run_entrypoint.py` (targeted read) — `_run_pipeline`, `replay_sealed_package`,
  `RUN_OUTPUT_ROOT`, confirming the demo1a orchestrator's `TargetRegistration`-shaped coupling.
- `src/hayes_verify/demo1a_git_reader.py` (targeted read) — `ALLOWED_GIT_VERBS` precedent.
- `tests/aa4_suite_netblock.py` (full read) — `_PATCH_TARGETS`, opt-in mechanism, subprocess-channel gap.
- `tests/test_aa4_suite_offline.py:300-599` (targeted read) — `_NETWORK_CAPABLE_MODULES`,
  `_SANCTIONED_NETWORK_CAPABLE_IMPORTS`, `_derive_aa4_suite_surface`,
  `test_suite_wide_network_capable_imports_are_confined`.
- `tests/test_demo1a_profile_boundaries.py:480-600, 1000-1100` (targeted read) — SEC-23-01 mechanics,
  `_OUTSIDE_GLOB_ROUTING_EXEMPTIONS`, the module-scope tripwire.
- `tests/test_demo1a_adoption_manifest.py:525-554` (targeted read) — `ADOPTION_COLLISION_SCAN_GLOBS`.
- `tests/test_demo0_summary.py:1-100, 720-800` (targeted read) — `SANCTIONED_SUBPROCESS_READERS`,
  scope of `assert_reach_only_sanctioned_subprocess_readers`.
- `schemas/demo1b_live_target_contract.schema.json`, `schemas/demo1b_live_assessment_package.schema.json`,
  `schemas/demo1a_contract_defs.schema.json` — read via `./.venv/Scripts/python.exe -c` this session;
  `condition_code`/`evidence_record`/`target_binding`/`run_manifest` `$defs` confirmed.
- `pyproject.toml` — dependency set, Python version floor.
- `.gitignore` — `evidence/`, `generated/`, `.pytest-temp/` confirmed ignored.
- Two scoped pytest runs this session (both under `-p tests.aa4_suite_netblock`, both process-count
  checked before and after per the phase's own hazards): SEC-23-01 figures (`2 passed`), the AA4
  network-capable-imports gate baseline (`1 passed`).

### Secondary (MEDIUM confidence)
- `.planning/research/v4.1/STACK.md`, `ARCHITECTURE.md`, `PITFALLS.md`, `SUMMARY.md` — the milestone's
  own prior research, dated 2026-09-27, citing docs.github.com URLs not re-fetched this session.
- `.planning/phases/29-live-contracts-schema-widening/29-RESEARCH.md` — the immediately prior phase's
  pin-inventory discipline and `$ref`-vs-copy reasoning, directly reused for this phase's own pin
  inventory.
- `.planning/phases/29-live-contracts-schema-widening/deferred-items.md` (DI-29-01-01) — the SEC-23-01
  precedent this phase's D30-06 explicitly continues.

### Tertiary (LOW confidence)
- `src/hayes_verify/collectors.py:15`, `registry/dependency_supply_chain_rules.json`,
  `src/hayes_verify/evaluator_families/dependency_supply_chain.py`'s `_workflow_regex` — the
  "existing workflow-regex rule" D30-04 cites; located this session but not read in full, since it sits
  outside Phase 30's own scope (an already-`adapt`-classified module from origin/main reconciliation,
  Phase 20) and only needed for confirming *what kind* of check CTRL-042 answers, not for building
  anything against it directly.

## Metadata

**Confidence breakdown:**
- Standard stack: HIGH — stdlib only, versions measured directly this session, zero new dependencies.
- Architecture (seams, envelope shapes, pin inventory): HIGH — every claim traced to a specific
  file:line read this session, two of the load-bearing pin claims independently re-measured by running
  the actual tests.
- GitHub REST shapes: MEDIUM — inherited from STACK.md's own sourced-but-not-refetched findings;
  synthetic fixtures are internally consistent but not independently re-verified against live docs this
  session (deliberately, per the "do not fetch anything live" instruction).
- Open design forks (TARGET_REPOSITORY_SUBSTITUTED's live analogue; the missing acquisition
  orchestrator): explicitly flagged LOW/unresolved rather than silently decided, per this project's own
  "never assert a control that isn't there" discipline.

**Research date:** 2026-09-28
**Valid until:** 30 days for the repository-internal mechanisms (stable, this milestone's own
convention); 7 days for anything citing GitHub's own API docs indirectly through STACK.md, should the
plan need a fresh permission/endpoint re-check before Phase 31's real run.
