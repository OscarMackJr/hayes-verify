# Phase 1: GitHub App Launcher - Context

**Gathered:** 2026-08-27
**Status:** Ready for planning

<domain>
## Phase Boundary

Deliver `aa4_github_app_launcher.py` — a static, fail-closed constructor for a
GitHub App client binding to App `4738698` / installation `157004879`.

The module must:
- bind to the App/installation identity without any private-key material read
  from, or written to, the repository (LAUNCH-01)
- resolve credentials only through the approved secure-edit helper path, never
  logging, echoing, or persisting the secret value (LAUNCH-02)
- declare its required read-only permission set (`metadata`, `contents`,
  `actions`, `administration`, `security_events`) and refuse on shortfall
  (LAUNCH-03)
- refuse when installation scope is not selected-repository limited to
  `REPO-001` (LAUNCH-04)
- issue no token and perform no network call in static mode (LAUNCH-05)
- emit a governed BLOCKED state with a named reason on credential provisioning
  failure, including DPAPI `0x8009000B`, rather than falling back to an
  unauthenticated client (LAUNCH-06)

**Hard boundary:** static-only. No live App use, no token issuance, no network,
no execution. The one-run authorization required for any of that
(`AA4-BLUTO-ONE-RUN-002`) expired unused and does not exist. Every success
criterion is verified by fixture test and code inspection, offline.

**Not this phase:** the frozen target-tuple binding and CTRL-039 live
environment source (Phase 2), evidence acquisition (Phase 3), run sealing
(Phase 4), suite-wide test invariants (Phase 5), the D8 review and readiness
records (Phase 6).

</domain>

<decisions>
## Implementation Decisions

### Module shape and purity

- **D-01:** Construction returns a **frozen binding descriptor** — a plain,
  schema-validated `dict`. No live client object, no lazy client factory, no new
  dependencies (no PyJWT, no httpx, no PyGithub). Rationale: the existing engine
  reaches GitHub through the `gh` CLI and carries no Python GitHub SDK; a
  descriptor makes "zero network" provable by absence rather than by guard.
- **D-02:** **Zero network is structural, not guarded.** The module imports
  nothing network-capable — no `socket`, `urllib`, `http`, `httpx`, `requests` —
  **and no `subprocess`**. A test asserts the module's import graph contains no
  network-capable module. This is proof by absence; there is deliberately no
  runtime sentinel and no live code path to prove unreachable.
- **D-03:** App identity constants (`4738698`, `157004879`, `REPO-001`, the five
  read-only permissions) are **frozen module-level constants with no override**.
  The construction function takes **no** `app_id` / `installation_id`
  parameter — there is nothing to pass wrong. This mirrors the "immutable, never
  selected" treatment the AA4 target tuple gets.
- **D-04:** All external state arrives through **injected provider seams**
  (Protocols). Three seams total: `installation_state_provider`,
  `credential_provider`, and provenance (see D-14). Fixtures supply stubs; **no
  live provider implementation is written in this milestone.** The module itself
  stays pure — nothing to mock inside it, no network import, and an explicit
  seam for Phase 3 to wire against later.

### Outcomes and control flow

- **D-05:** The launcher **always returns a dict**, never raises for a
  governance condition. Both outcomes share one envelope shape distinguished by
  a `state` field. Rationale: matches the engine's dict-everywhere style
  (collectors/evaluators return dicts) and keeps blocked states first-class
  persistable records, which Phase 4's blocked-run sealing needs.
- **D-06:** Two states: **`READY_STATIC`** and **`BLOCKED`**. `READY_STATIC` is
  a named non-blocked verdict meaning "the binding is constructible and all
  preconditions verified, under static mode." It is **explicitly not an
  authorization to connect** — Phase 6's readiness record can cite the state name
  directly.
- **D-07:** **Evaluate all checks, report all failures.** Every check runs on
  every call; a `BLOCKED` result carries a list of named reasons plus a
  designated `primary_reason`. No short-circuiting — this gives Phase 6's review
  the complete picture in one record and serves the auditable-trail requirement
  that Phase 4 inherits (ORCH-06).
- **D-08:** Four checks, always evaluated: **identity**, **scope**,
  **permissions**, **credential availability**. Credential availability is not
  deferred to a live path — so `READY_STATIC` genuinely implies credential
  provisioning succeeded, and LAUNCH-06's governed-BLOCKED path is exercised by
  the module's normal flow rather than a special mode.

### Permission and scope verification

- **D-09:** `installation_state_provider` supplies the installation's **actual**
  granted permissions and repository-selection state. Never fetched by the
  module.
- **D-10:** ⚠ **The declared permission set is an exact contract, not a floor.**
  Any deviation blocks: shortfall, **over-grant**, unrecognized permission keys,
  or write-level where read-only is declared.
  **This is deliberately stricter than LAUNCH-03's literal wording** ("refuses to
  proceed when the installation grants less"). Rationale: under a fail-closed
  core value, an over-granted App is a real scope finding, not a convenience.
  **Phase 6's implementation review must record this as an intentional
  strictness decision, not scope drift** — no new capability is added; an
  existing refusal is widened.
- **D-11:** Provider failure gets its **own distinct blocked reason** (e.g.
  `LAUNCH_INSTALLATION_STATE_UNAVAILABLE` / `..._MALFORMED`), separate from
  shortfall and scope reasons. Exceptions raised by a provider are **caught and
  converted** to a governed result — never propagated. "We couldn't verify" must
  never be recorded as, or conflated with, "it verified" or "it was
  under-granted."

### Credential handling

- **D-12:** `credential_provider` returns an **availability verdict only** —
  available / unavailable plus a named failure code. It never returns, and the
  launcher never accepts, the secret value **or its path**. There is no variable
  anywhere in the module that could hold private-key bytes. This is what makes
  LAUNCH-01 and LAUNCH-02 provable by inspection rather than only by test.
- **D-13:** DPAPI `0x8009000B` is carried as an **opaque provider-supplied
  failure code string, passed through**. The launcher recognizes the DPAPI code
  for naming purposes only and treats **any** provisioning failure identically —
  governed BLOCKED, never an unauthenticated fallback. No Windows/DPAPI
  knowledge is encoded in the module. Fixtures inject `0x8009000B` to satisfy
  LAUNCH-06.

### Result record and audit trail

- **D-14:** Provenance is **injected as a third seam** (dict or callable
  supplied by the caller/fixture). Rationale: the existing
  `provenance.build_provenance()` shells out via `subprocess` to run
  `git rev-parse HEAD` (`src/hayes_verify/provenance.py:9`), which would violate
  D-02's absolute no-`subprocess` rule. Injecting keeps the structural test
  absolute and consistent with the other two seams. **The launcher module must
  not import `hayes_verify.provenance`.**
- **D-15:** One shared schema: **`schemas/aa4_governed_result.schema.json`**,
  covering the envelope all four AA4 modules return — `state`, `reasons[]`,
  `primary_reason`, `module`, `checks[]`, `mode`, `provenance` — with
  module-specific payload under a `detail` object. Not four per-module schemas
  (they drift, and Phase 4 would have to seal four differently-shaped records).
  Tests validate the launcher's output against it.
- **D-16:** Blocked reason codes are **module-prefixed frozen string constants**
  owned by the module that raises them — `LAUNCH_PERMISSION_MISMATCH`,
  `LAUNCH_SCOPE_UNBOUNDED`, `LAUNCH_INSTALLATION_STATE_UNAVAILABLE`,
  `LAUNCH_CREDENTIAL_PROVISIONING_FAILED`. No shared cross-module registry to
  keep in sync; the prefix makes a reason's origin obvious inside a sealed
  record. Phases 2–4 follow the same convention with their own prefixes.
- **D-17:** The result carries a **per-check verdict record** — a `checks` array
  with one entry per check (identity, scope, permissions, credential), each with
  its verdict and, where failed, its named reason. Nothing is implicit: a
  reviewer sees what was evaluated *and* what passed, not only what failed.

### Test strategy for the negatives

- **D-18:** LAUNCH-02 is proven **two independent ways**:
  1. *Structural* — a test asserts the module imports no logging module and
     performs no file-write call.
  2. *Canary* — fixtures inject a sentinel string through every provider seam as
     if it were secret material; the test asserts the sentinel appears in no
     return value, no captured stdout/stderr, and no `caplog` record.
- **D-19:** LAUNCH-05 is proven by the D-02 import-graph assertion, not by
  monkeypatching a network call — there is no call site to patch.

### Conventions inherited from the existing engine

- **D-20:** Python 3.12, pytest, ruff, under the project's **existing**
  configuration, unmodified. Plain functions and dicts over classes (the engine
  has one dataclass total, `ContractBundle`). Flat test files in `tests/`.
  `from __future__ import annotations` at the top of every module.

### Claude's Discretion

The following were not discussed and are left to research/planning, provided
they do not contradict any decision above:

- Module file placement (`src/hayes_verify/aa4_github_app_launcher.py` flat vs a
  new `src/hayes_verify/aa4/` package) — but the filename
  `aa4_github_app_launcher.py` is fixed by the approved implementation scope.
- Whether a `mode` parameter exists at all and what values it accepts. D-01/D-02
  imply static is the only implemented behavior; a `mode` argument is optional
  and must not introduce a live code path.
- Exact envelope field names and whether a reason entry is a bare string or a
  small structured object (`{code, message, detail}`) — constrained by D-15's
  schema and D-16's constant naming.
- The Protocol signatures for the three seams.
- Exact test file naming and split.

</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

ROADMAP.md carries no explicit `Canonical refs:` line for this phase. The list
below was accumulated from PROJECT.md, REQUIREMENTS.md, the handoff, and the
codebase scout.

### Governance and authority (read first — these bound what may be built)
- `AUTHORITY.md` — the Hayes Verify authority boundary: may not modify EMS
  control applicability, accept results for EMS, promote evidence into the
  authoritative set, or override control definitions.
- `handoff.md` (2026-08-27) — current authoritative handoff. Carries the App
  identity (`4738698` / installation `157004879`, selected-repository scope, the
  five read permissions), the target tuple, the reviewer (`jo2082`), the
  approved static-only implementation scope, the expired
  `AA4-BLUTO-ONE-RUN-002` window, and the explicit AA4 prohibition. **Supersedes
  the 2026-08-25 handoff.**
- `EMS_HAYES_STATE_2026-08-25_AA4_HANDOFF.md` — **superseded, read as history
  only.** Records AA4 as frozen pending reviewer provisioning; that gate has
  since closed.

### Milestone planning
- `.planning/PROJECT.md` — Constraints and Out of Scope sections are binding on
  this phase; Context section records the authorization ledger.
- `.planning/REQUIREMENTS.md` — LAUNCH-01 through LAUNCH-06 verbatim, plus the
  standing static-only constraint that prefixes every requirement.
- `.planning/ROADMAP.md` §"Phase 1: GitHub App Launcher" — the five success
  criteria this phase is verified against.

### Existing code to build on (do not replace)
- `src/hayes_verify/pilots/github_collectors.py` — how the engine currently
  reaches GitHub: `_run_gh()` shells out to the `gh` CLI. Establishes that no
  Python GitHub SDK exists in this project. The launcher deliberately does
  **not** follow this pattern (see D-02).
- `src/hayes_verify/provenance.py:9` — `build_provenance()` /
  `git_commit_sha()`. **Uses `subprocess`.** The launcher must not import it
  (see D-14); it is the reference shape for the injected provenance dict.
- `src/hayes_verify/contracts.py` — `ContractBundle`, the existing contracts
  layer. Phase 3's EVIDENCE-04 validates against it; Phase 1's schema (D-15)
  should sit alongside it stylistically, not inside it.
- `src/hayes_verify/collectors.py`, `src/hayes_verify/orchestration.py` —
  `run_evaluation(bundle, request) -> dict`. Confirms the dict-in/dict-out
  convention D-05 follows.

### Test conventions
- `tests/test_github_api_invocation.py` — the established
  `monkeypatch.setattr(subprocess, "run", …)` no-network pattern. Useful as a
  reference for how this project asserts negatives, though D-19 uses import-graph
  assertion instead.
- `tests/test_contracts.py` — schema-validation test conventions for the
  `schemas/` directory.

### Schemas
- `schemas/aa4_release_approver_authority.schema.json` — the only existing AA4
  schema. Follow its conventions (naming, `$schema` version, required-field
  style) when authoring `schemas/aa4_governed_result.schema.json` per D-15.

</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- **`schemas/` + `tests/test_contracts.py` pattern** — an established place and
  test convention for JSON Schema definitions; `aa4_governed_result.schema.json`
  (D-15) slots directly into it.
- **`schemas/aa4_release_approver_authority.schema.json`** — the AA4 schema
  authoring convention to mirror.
- **`provenance.build_provenance()` output shape** — reusable as the *shape* of
  the injected provenance dict (D-14), even though the function itself must not
  be imported.
- **`monkeypatch`-based negative-assertion tests** (`tests/test_github_api_invocation.py`)
  — the project's idiom for proving "this never happens."

### Established Patterns
- **Plain dicts everywhere.** Collectors and evaluators take dicts and return
  dicts; there is exactly one dataclass in the engine (`ContractBundle`). D-05
  and D-15 follow this rather than introducing result classes.
- **Module-level functions, no classes.** `github_collectors.py`,
  `orchestration.py`, and the nine evaluator families are all function-based.
- **`from __future__ import annotations` header** on every module.
- **GitHub access via `gh` CLI subprocess** — this is the pattern the launcher
  deliberately departs from. Worth stating explicitly in the plan so a reviewer
  does not read the absence of `_run_gh` as an oversight.
- **Flat `tests/test_*.py` files**, one per concern, no nested test packages.

### Integration Points
- **Nothing AA4-executable exists yet.** Only
  `generated/aa4/d2-reviewer-authority-preparation/` and
  `schemas/aa4_release_approver_authority.schema.json` are present — this is
  precisely the D8 capability gap. Phase 1 writes the first AA4 module.
- **Phase 3 consumes this module's descriptor** — the three provider seams
  (D-04) are where a future authorized live path would attach. They are defined
  here and left unimplemented.
- **Phase 4 seals this module's results** — which is why D-05 (returned dict,
  never raised) and D-15 (shared envelope schema) matter beyond Phase 1.
- **No changes to `pyproject.toml`/`ruff`/`pytest` configuration** — D-01's
  no-new-dependencies choice keeps the existing configuration untouched, which
  TEST-04 later requires.

### Preservation constraint
This worktree carries substantial pre-existing, unrelated **Wave 2D
evaluator-registry** modifications and many untracked files. Per the migration
handoff these are user work: **never clean, reset, stash, or bulk-format them.**
Phase 1 adds files; it must not reformat or touch anything outside its own new
module, its tests, and its schema.

</code_context>

<specifics>
## Specific Ideas

- **"Proof by absence, not by guard."** The user consistently chose the option
  that removes the capability over the option that guards it — no network
  imports at all rather than a runtime sentinel; no `app_id` parameter rather
  than a validated one; a credential verdict rather than an opaque handle. This
  preference should carry into planning: **when a choice exists between "cannot
  happen" and "is prevented from happening," choose "cannot happen."**
- **Named states over inferred ones.** `READY_STATIC` exists specifically so
  Phase 6's readiness record can cite a name rather than infer success from the
  absence of a block. Same instinct behind the distinct
  `LAUNCH_INSTALLATION_STATE_UNAVAILABLE` reason (D-11).
- **Completeness over brevity in records.** Report all failing reasons (D-07)
  and every check's verdict including passes (D-17) — the record is written for
  a reviewer at the D8 gate, not for a caller deciding what to do next.

</specifics>

<deferred>
## Deferred Ideas

- **Live `installation_state_provider` implementation** — the real provider
  would query the GitHub API for installation permissions and repository
  selection. Requires network and an authorized path; belongs to a post-D9
  milestone, not here. The seam is defined in Phase 1; the implementation is not.
- **Live `credential_provider` implementation** — a real secure-edit helper
  invocation. Blocked by the same absent authorization, and DPAPI helper repair
  is explicitly out of scope per PROJECT.md.
- **Live client construction (JWT signing, token issuance)** — would require
  PyJWT/httpx and private-key handling. Explicitly out of scope; deliberately not
  scaffolded, per D-01.
- **A shared AA4 reason-code registry across all four modules** — considered and
  rejected for Phase 1 (D-16 chose module-prefixed constants). If Phase 6's
  review finds the codes hard to audit as a set, a generated index is the
  cheaper fix than a coupling point.
- **Sibling per-module result schemas** — rejected in favor of one shared
  envelope (D-15). Revisit only if a later module genuinely cannot fit the
  envelope.

</deferred>

---

*Phase: 1-GitHub App Launcher*
*Context gathered: 2026-08-27*
