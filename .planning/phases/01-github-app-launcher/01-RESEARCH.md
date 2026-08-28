# Phase 1: GitHub App Launcher - Research

**Researched:** 2026-08-27
**Domain:** Static, fail-closed Python module design + structural (import-graph / canary) test proofs of negative properties
**Confidence:** HIGH (nearly every claim below was executed against this repository's own interpreter and toolchain in this session)

## Summary

This phase adds one pure-Python module, one JSON Schema, and a set of fixture tests to an
existing engine. It introduces **no new dependencies** and **no new tooling** — every
capability required (`ast`, `typing.Protocol`, `jsonschema.Draft202012Validator`, pytest
`capfd`/`caplog`/`monkeypatch`) is either stdlib or already a declared project dependency
that is installed and working in `.venv` [VERIFIED: local execution].

The hard part of this phase is not the module — it is **proving the negatives**
(LAUNCH-01, LAUNCH-02, LAUNCH-05) in a way that cannot silently pass. Research found three
concrete traps that would each have produced a green-but-inert test suite:

1. **`sys.modules` diffing is unusable here.** Measured under this project's pytest: `socket`,
   `subprocess`, and `urllib` are **already in `sys.modules` before any test body runs**. A
   before/after diff around `importlib.import_module()` of a module that literally contains
   `import socket` reports only `['pkg']` — it does **not** detect `socket`. A test built this
   way passes for a module that violates D-02 outright.
2. **`modulefinder` is unusable here.** A module whose only import is `import typing` produces a
   335-module closure that contains `socket`, `subprocess`, **and** `urllib`. The chain is
   `typing → collections → heapq → doctest → pdb → pydoc → platform → socket`. Since D-04
   requires `typing.Protocol`, any "transitive closure contains no network module" assertion is
   **unsatisfiable** and would be weakened until vacuous.
3. **`caplog` silently captures nothing** for `INFO`/`DEBUG` records without `set_level`, and
   captures nothing at all from a logger with `propagate = False` — the exact configuration a
   leak would plausibly use.

**Primary recommendation:** implement the purity proof as a **recursive AST import-closure
analyser that follows only into first-party `hayes_verify.*` source and enforces an explicit
allowlist** (`{"__future__", "typing"}`), paired with a set of deliberately-violating fixture
modules the analyser must reject. This runs in ~3.4 ms, catches top-level, function-local,
aliased, transitive-first-party, and dynamic (`importlib.import_module`) violations — all
verified in this session — and is non-vacuous by construction because the same assertion is
proven to fail on known-bad inputs and pass on a known-good one.

## Architectural Responsibility Map

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| App/installation identity constants | Module (frozen `Final` constants) | — | D-03: no parameter, nothing to pass wrong |
| Installation permission & scope facts | Injected provider seam (`Protocol`) | Fixture stub | D-09: never fetched by the module; the module is a pure verifier |
| Credential existence verdict | Injected provider seam (`Protocol`) | Fixture stub | D-12: the module holds a boolean + a code, never bytes and never a path |
| Provenance stamping | Injected value (caller/fixture) | — | D-14: `provenance.build_provenance()` imports `subprocess`; injecting keeps D-02 absolute |
| Check evaluation & governed verdict | Module (pure functions on dicts) | — | D-05/D-07/D-08: dict-in/dict-out, all checks always run |
| Record shape enforcement | `schemas/aa4_governed_result.schema.json` + test | `jsonschema` (existing dep) | D-15: one envelope for all four AA4 modules |
| Structural purity proof | Test-tier AST analyser | Violator fixture modules | D-02/D-19: proof by absence lives in tests, not in module guards |
| Network / token issuance | **No tier** | — | D-01/D-02: deliberately not scaffolded; absence *is* the design |

## Project Constraints (from CLAUDE.md)

`./CLAUDE.md` does **not exist** in this repository [VERIFIED: `ls` at repo root]. No
`.claude/skills/` or `.agents/skills/` directory exists either — `.claude/` is present but
contains no `skills/` subdirectory [VERIFIED: `find .claude -maxdepth 3 -type d`]. There are
therefore no project-instruction or project-skill directives to reconcile.

Binding constraints instead come from `.planning/PROJECT.md` (Constraints / Out of Scope),
`AUTHORITY.md`, and `01-CONTEXT.md` (D-01..D-20), reproduced below.

<user_constraints>
## User Constraints (from CONTEXT.md)

### Locked Decisions

**Module shape and purity**

- **D-01:** Construction returns a **frozen binding descriptor** — a plain, schema-validated
  `dict`. No live client object, no lazy client factory, no new dependencies (no PyJWT, no
  httpx, no PyGithub). Rationale: the existing engine reaches GitHub through the `gh` CLI and
  carries no Python GitHub SDK; a descriptor makes "zero network" provable by absence rather
  than by guard.
- **D-02:** **Zero network is structural, not guarded.** The module imports nothing
  network-capable — no `socket`, `urllib`, `http`, `httpx`, `requests` — **and no
  `subprocess`**. A test asserts the module's import graph contains no network-capable module.
  This is proof by absence; there is deliberately no runtime sentinel and no live code path to
  prove unreachable.
- **D-03:** App identity constants (`4738698`, `157004879`, `REPO-001`, the five read-only
  permissions) are **frozen module-level constants with no override**. The construction
  function takes **no** `app_id` / `installation_id` parameter — there is nothing to pass
  wrong. This mirrors the "immutable, never selected" treatment the AA4 target tuple gets.
- **D-04:** All external state arrives through **injected provider seams** (Protocols). Three
  seams total: `installation_state_provider`, `credential_provider`, and provenance (see D-14).
  Fixtures supply stubs; **no live provider implementation is written in this milestone.** The
  module itself stays pure — nothing to mock inside it, no network import, and an explicit seam
  for Phase 3 to wire against later.

**Outcomes and control flow**

- **D-05:** The launcher **always returns a dict**, never raises for a governance condition.
  Both outcomes share one envelope shape distinguished by a `state` field. Rationale: matches
  the engine's dict-everywhere style (collectors/evaluators return dicts) and keeps blocked
  states first-class persistable records, which Phase 4's blocked-run sealing needs.
- **D-06:** Two states: **`READY_STATIC`** and **`BLOCKED`**. `READY_STATIC` is a named
  non-blocked verdict meaning "the binding is constructible and all preconditions verified,
  under static mode." It is **explicitly not an authorization to connect** — Phase 6's readiness
  record can cite the state name directly.
- **D-07:** **Evaluate all checks, report all failures.** Every check runs on every call; a
  `BLOCKED` result carries a list of named reasons plus a designated `primary_reason`. No
  short-circuiting — this gives Phase 6's review the complete picture in one record and serves
  the auditable-trail requirement that Phase 4 inherits (ORCH-06).
- **D-08:** Four checks, always evaluated: **identity**, **scope**, **permissions**,
  **credential availability**. Credential availability is not deferred to a live path — so
  `READY_STATIC` genuinely implies credential provisioning succeeded, and LAUNCH-06's
  governed-BLOCKED path is exercised by the module's normal flow rather than a special mode.

**Permission and scope verification**

- **D-09:** `installation_state_provider` supplies the installation's **actual** granted
  permissions and repository-selection state. Never fetched by the module.
- **D-10:** ⚠ **The declared permission set is an exact contract, not a floor.** Any deviation
  blocks: shortfall, **over-grant**, unrecognized permission keys, or write-level where
  read-only is declared. **This is deliberately stricter than LAUNCH-03's literal wording**
  ("refuses to proceed when the installation grants less"). Rationale: under a fail-closed core
  value, an over-granted App is a real scope finding, not a convenience. **Phase 6's
  implementation review must record this as an intentional strictness decision, not scope
  drift** — no new capability is added; an existing refusal is widened.
- **D-11:** Provider failure gets its **own distinct blocked reason** (e.g.
  `LAUNCH_INSTALLATION_STATE_UNAVAILABLE` / `..._MALFORMED`), separate from shortfall and scope
  reasons. Exceptions raised by a provider are **caught and converted** to a governed result —
  never propagated. "We couldn't verify" must never be recorded as, or conflated with, "it
  verified" or "it was under-granted."

**Credential handling**

- **D-12:** `credential_provider` returns an **availability verdict only** — available /
  unavailable plus a named failure code. It never returns, and the launcher never accepts, the
  secret value **or its path**. There is no variable anywhere in the module that could hold
  private-key bytes. This is what makes LAUNCH-01 and LAUNCH-02 provable by inspection rather
  than only by test.
- **D-13:** DPAPI `0x8009000B` is carried as an **opaque provider-supplied failure code string,
  passed through**. The launcher recognizes the DPAPI code for naming purposes only and treats
  **any** provisioning failure identically — governed BLOCKED, never an unauthenticated
  fallback. No Windows/DPAPI knowledge is encoded in the module. Fixtures inject `0x8009000B` to
  satisfy LAUNCH-06.

**Result record and audit trail**

- **D-14:** Provenance is **injected as a third seam** (dict or callable supplied by the
  caller/fixture). Rationale: the existing `provenance.build_provenance()` shells out via
  `subprocess` to run `git rev-parse HEAD` (`src/hayes_verify/provenance.py:9`), which would
  violate D-02's absolute no-`subprocess` rule. Injecting keeps the structural test absolute and
  consistent with the other two seams. **The launcher module must not import
  `hayes_verify.provenance`.**
- **D-15:** One shared schema: **`schemas/aa4_governed_result.schema.json`**, covering the
  envelope all four AA4 modules return — `state`, `reasons[]`, `primary_reason`, `module`,
  `checks[]`, `mode`, `provenance` — with module-specific payload under a `detail` object. Not
  four per-module schemas (they drift, and Phase 4 would have to seal four differently-shaped
  records). Tests validate the launcher's output against it.
- **D-16:** Blocked reason codes are **module-prefixed frozen string constants** owned by the
  module that raises them — `LAUNCH_PERMISSION_MISMATCH`, `LAUNCH_SCOPE_UNBOUNDED`,
  `LAUNCH_INSTALLATION_STATE_UNAVAILABLE`, `LAUNCH_CREDENTIAL_PROVISIONING_FAILED`. No shared
  cross-module registry to keep in sync; the prefix makes a reason's origin obvious inside a
  sealed record. Phases 2–4 follow the same convention with their own prefixes.
- **D-17:** The result carries a **per-check verdict record** — a `checks` array with one entry
  per check (identity, scope, permissions, credential), each with its verdict and, where failed,
  its named reason. Nothing is implicit: a reviewer sees what was evaluated *and* what passed,
  not only what failed.

**Test strategy for the negatives**

- **D-18:** LAUNCH-02 is proven **two independent ways**:
  1. *Structural* — a test asserts the module imports no logging module and performs no
     file-write call.
  2. *Canary* — fixtures inject a sentinel string through every provider seam as if it were
     secret material; the test asserts the sentinel appears in no return value, no captured
     stdout/stderr, and no `caplog` record.
- **D-19:** LAUNCH-05 is proven by the D-02 import-graph assertion, not by monkeypatching a
  network call — there is no call site to patch.

**Conventions inherited from the existing engine**

- **D-20:** Python 3.12, pytest, ruff, under the project's **existing** configuration,
  unmodified. Plain functions and dicts over classes (the engine has one dataclass total,
  `ContractBundle`). Flat test files in `tests/`. `from __future__ import annotations` at the
  top of every module.

### Claude's Discretion

The following were not discussed and are left to research/planning, provided they do not
contradict any decision above:

- Module file placement (`src/hayes_verify/aa4_github_app_launcher.py` flat vs a new
  `src/hayes_verify/aa4/` package) — but the filename `aa4_github_app_launcher.py` is fixed by
  the approved implementation scope.
- Whether a `mode` parameter exists at all and what values it accepts. D-01/D-02 imply static is
  the only implemented behavior; a `mode` argument is optional and must not introduce a live
  code path.
- Exact envelope field names and whether a reason entry is a bare string or a small structured
  object (`{code, message, detail}`) — constrained by D-15's schema and D-16's constant naming.
- The Protocol signatures for the three seams.
- Exact test file naming and split.

### Deferred Ideas (OUT OF SCOPE)

- **Live `installation_state_provider` implementation** — the real provider would query the
  GitHub API for installation permissions and repository selection. Requires network and an
  authorized path; belongs to a post-D9 milestone, not here. The seam is defined in Phase 1; the
  implementation is not.
- **Live `credential_provider` implementation** — a real secure-edit helper invocation. Blocked
  by the same absent authorization, and DPAPI helper repair is explicitly out of scope per
  PROJECT.md.
- **Live client construction (JWT signing, token issuance)** — would require PyJWT/httpx and
  private-key handling. Explicitly out of scope; deliberately not scaffolded, per D-01.
- **A shared AA4 reason-code registry across all four modules** — considered and rejected for
  Phase 1 (D-16 chose module-prefixed constants). If Phase 6's review finds the codes hard to
  audit as a set, a generated index is the cheaper fix than a coupling point.
- **Sibling per-module result schemas** — rejected in favor of one shared envelope (D-15).
  Revisit only if a later module genuinely cannot fit the envelope.
</user_constraints>

<phase_requirements>
## Phase Requirements

Standing constraint prefixing every requirement (from `.planning/REQUIREMENTS.md`): *all four
modules are static-only; "Operator can X" means the capability exists and is exercised against
fixtures — not that X is run live.*

| ID | Description | Research Support |
|----|-------------|------------------|
| LAUNCH-01 | Operator can construct a GitHub App client bound to App `4738698` and installation `157004879` without any private-key material read from, or written to, the repository | Frozen `Final` constants idiom (§Frozen Constants); identity check semantics under D-03 (§Check Semantics); no-file-write structural assertion (§Structural Purity Assertion); repo-wide sentinel sweep (§Validation Architecture) |
| LAUNCH-02 | Launcher resolves App credentials only through the approved secure-edit helper path, and never logs, echoes, or persists the secret value | `credential_provider` Protocol returning a verdict only (§Protocol Seam Design); two-sentinel canary design (§Canary Leak Test); verified `caplog`/`capfd` capture matrix (§Capture Semantics — Measured) |
| LAUNCH-03 | Launcher declares its required read-only permission set and refuses to proceed when the installation grants less | `frozenset` of `(name, level)` pairs (§Frozen Constants); verified four-class set algebra (§Permission Deviation Algebra) — shortfall class satisfies the literal wording, the other three satisfy D-10 |
| LAUNCH-04 | Launcher refuses to proceed when installation scope is not selected-repository limited to `REPO-001` | Scope check design and reason codes (§Check Semantics); Phase-1/Phase-2 constant boundary note (§Pitfall 6) |
| LAUNCH-05 | Launcher issues no token and performs no network call in static mode | Recursive AST import closure with allowlist (§Import-Graph Assertion — Recommended); rejected alternatives with measured false-negative evidence (§Import-Graph Assertion — Rejected); `additionalProperties: false` token-key rejection (§Schema Design) |
| LAUNCH-06 | Launcher emits a governed BLOCKED state with a named reason when credential provisioning fails (including DPAPI `0x8009000B`), rather than falling back to an unauthenticated client | Opaque pass-through failure code (§Check Semantics — credential); schema `if/then` coupling that makes a silent-default record invalid (§Schema Design, verified); paired BLOCKED/READY_STATIC non-vacuity tests (§Validation Architecture) |
</phase_requirements>

## Standard Stack

### Core

| Library | Version | Purpose | Why Standard |
|---------|---------|---------|--------------|
| Python (CPython) | 3.12.10 installed; **ruff lints for 3.11** | Runtime | `pyproject.toml` declares `requires-python = ">=3.11"`; ruff resolves `linter.unresolved_target_version = 3.11` [VERIFIED: `ruff check --show-settings`]. CI pins `python-version: "3.12"` [VERIFIED: `.github/workflows/ci.yml`] |
| `pytest` | 8.4.2 | Test runner | Already a `dev` extra (`pytest>=8,<9`); config lives in `[tool.pytest.ini_options]` [VERIFIED: local `pytest --version`] |
| `ruff` | 0.16.3 | Lint | Already a `dev` extra (`ruff>=0.12,<1`); `line-length = 100` is the only project override [VERIFIED: local `ruff --version`] |
| `jsonschema` | 4.26.0 | Schema validation for D-15 | Already a **runtime** dependency (`jsonschema>=4.23,<5`). `Draft202012Validator` is the project's established validator [VERIFIED: `src/hayes_verify/contracts.py:6`, local import] |
| `ast` (stdlib) | — | Import-closure analysis in tests | Only approach that survived measurement (§Import-Graph Assertion) |
| `typing` (stdlib) | — | `Protocol`, `Final` for the three seams and frozen constants | D-04/D-03; the **only** non-`__future__` import the launcher needs |

### Supporting

| Library | Version | Purpose | When to Use |
|---------|---------|---------|-------------|
| `importlib.util` (stdlib) | — | `find_spec()` to resolve first-party module source paths in the analyser | Test tier only — **never** in the launcher module |
| pytest `capfd` fixture | built-in | Capture at file-descriptor level for the canary | Use **instead of** `capsys` (§Capture Semantics) |
| pytest `caplog` fixture | built-in | Log-record capture | Necessary but **not sufficient** — pair with a `logging.Logger.handle` interceptor |
| pytest `monkeypatch` fixture | built-in | Install the logging interceptor; the project's established negative-assertion idiom | `tests/test_github_api_invocation.py` precedent |

### Alternatives Considered

| Instead of | Could Use | Tradeoff |
|------------|-----------|----------|
| Recursive AST closure | `sys.modules` diffing | **Rejected — measured false negative.** `socket`, `subprocess`, `urllib` are already in `sys.modules` under pytest before any test body runs; a diff around importing a module containing `import socket` reports only `['pkg']` [VERIFIED: executed] |
| Recursive AST closure | `modulefinder.ModuleFinder` | **Rejected — measured false positive + cost.** `import typing` alone → 335 modules including `socket`/`subprocess`/`urllib`; 1.3–7.7 s per run [VERIFIED: executed] |
| Recursive AST closure | `vars(module)` walk for `ModuleType` values | **Rejected as primary.** Catches `from http import client as c` (→ `http.client`) but misses `from socket import socket` and all function-local imports [VERIFIED: executed]. Acceptable only as a cheap secondary assertion |
| Denylist of forbidden module names | **Allowlist** of permitted top-level modules | Allowlist recommended: a denylist cannot anticipate `asyncio`, `ftplib`, `xmlrpc`, `ctypes`, `multiprocessing`, `webbrowser`, or a future third-party package |
| Injected provenance dict | Importing `hayes_verify.provenance` | Forbidden by D-14 — and the analyser proves why: the closure of `hayes_verify.collectors` surfaces `subprocess` purely because it imports `provenance` [VERIFIED: executed against real source] |
| `types.MappingProxyType` for the permission map | `frozenset` of `(name, level)` tuples | `MappingProxyType` requires `import types`, widening the allowlist for no gain. `frozenset` of pairs keeps the allowlist at `{__future__, typing}` and gives direct set algebra |

**Installation:**

```bash
# NONE. D-01 forbids new dependencies. Everything required is already installed:
python -m pip install -e ".[dev]"   # existing, unchanged — pyproject.toml is NOT modified
```

**Version verification** [VERIFIED: local execution in `.venv`]:

```
Python 3.12.10 | pytest 8.4.2 | ruff 0.16.3 | jsonschema 4.26.0
```

## Package Legitimacy Audit

**This phase installs zero external packages.** D-01 explicitly forbids new dependencies
(no PyJWT, no httpx, no PyGithub, no requests). The `slopcheck` legitimacy gate is therefore
not applicable — there is no candidate package to audit.

| Package | Registry | Age | Downloads | Source Repo | slopcheck | Disposition |
|---------|----------|-----|-----------|-------------|-----------|-------------|
| *(none)* | — | — | — | — | — | N/A — no packages added |

Pre-existing dependencies (`jsonschema`, `PyYAML`, `pytest`, `ruff`) are already declared in
`pyproject.toml`, already installed, and are **not** modified by this phase. `pyproject.toml`
must remain byte-unchanged (D-20, TEST-04).

**Packages removed due to slopcheck [SLOP] verdict:** none
**Packages flagged as suspicious [SUS]:** none

## Architecture Patterns

### System Architecture Diagram

```
  CALLER / FIXTURE
        │
        │  keyword-only injection of THREE seams (D-04)
        │
        ├── installation_state_provider() ──┐
        ├── credential_provider() ──────────┤
        └── provenance (dict) ──────────────┤
                                            │
                                            ▼
        ┌───────────────────────────────────────────────────────────┐
        │  aa4_github_app_launcher.build_github_app_binding(...)     │
        │  imports: __future__, typing   ← ALLOWLIST, nothing else   │
        │                                                            │
        │   FROZEN CONSTANTS (D-03, no parameter, no override)       │
        │   APP_ID · INSTALLATION_ID · REPOSITORY_REGISTRY_IDENTITY  │
        │   REQUIRED_PERMISSIONS (frozenset of (name, level))        │
        │                                                            │
        │   ── provider calls, each wrapped, exceptions CONVERTED ── │
        │      (D-11: never propagated)                              │
        │                            │                               │
        │                            ▼                               │
        │   ┌────────┬────────┬─────────────┬────────────┐          │
        │   │identity│ scope  │ permissions │ credential │  ALL FOUR │
        │   │ check  │ check  │ check       │ check      │  ALWAYS   │
        │   └───┬────┴───┬────┴──────┬──────┴─────┬──────┘  RUN (D-07)│
        │       │        │           │            │                   │
        │       └────────┴─────┬─────┴────────────┘                   │
        │                      ▼                                      │
        │            aggregate: reasons[] + checks[]                  │
        │                      │                                      │
        │        ┌─────────────┴─────────────┐                        │
        │        ▼                           ▼                        │
        │  reasons == []               reasons != []                  │
        │  state = READY_STATIC        state = BLOCKED                │
        │  primary_reason = null       primary_reason = first by      │
        │                              deterministic precedence       │
        └──────────────────────────┬────────────────────────────────┘
                                   │  returns dict, NEVER raises (D-05)
                                   ▼
                     GOVERNED RESULT ENVELOPE (D-15)
                     {schema_version, module, mode:"STATIC",
                      state, reasons[], primary_reason,
                      checks[], provenance, detail}
                                   │
              ┌────────────────────┼────────────────────┐
              ▼                    ▼                    ▼
   schemas/aa4_governed_    Phase 4 run-sealing   Phase 6 readiness
   result.schema.json       (ORCH-01)             record cites
   (validated in tests)                           "READY_STATIC" by name

  ╔══════════════════════════════════════════════════════════════════╗
  ║  NOT PRESENT BY DESIGN (proof by absence, D-01/D-02/D-19):        ║
  ║  no HTTP client · no JWT signer · no token exchange · no socket   ║
  ║  no subprocess · no logging · no file write · no `gh` CLI call    ║
  ╚══════════════════════════════════════════════════════════════════╝

  TEST TIER (separate process-local concern, may import anything)
        │
        ├─ AST import-closure analyser ──► asserts launcher closure ⊆ allowlist
        │        │
        │        └─► ALSO run against tests/fixtures/aa4_purity/violator_*.py
        │            and MUST reject each  ← this is the non-vacuity proof
        │
        ├─ two-sentinel canary ──► capfd + caplog + Logger.handle interceptor
        │
        └─ jsonschema Draft202012Validator ──► envelope conformance
```

### Recommended Project Structure

```
src/hayes_verify/
├── __init__.py                      # UNCHANGED — currently `__all__ = []`, zero imports
├── aa4_github_app_launcher.py       # NEW — flat, sibling to provenance.py / contracts.py
└── (existing modules untouched)

schemas/
├── aa4_release_approver_authority.schema.json   # existing — convention source
└── aa4_governed_result.schema.json              # NEW (D-15)

tests/
├── test_aa4_github_app_launcher.py     # NEW — behavioural: states, checks, all block paths
├── test_aa4_launcher_purity.py         # NEW — structural: import closure, no-log, no-write,
│                                       #        canary, AND the analyser non-vacuity tests
├── test_aa4_governed_result_schema.py  # NEW — schema self-validity + record conformance
└── fixtures/
    └── aa4_purity/                     # NEW — deliberately-violating + clean control modules
        ├── clean_control.py
        ├── violator_toplevel_network.py
        ├── violator_function_local_subprocess.py
        ├── violator_transitive_first_party.py    # imports hayes_verify.provenance
        ├── violator_aliased_from_import.py
        ├── violator_dynamic_import.py
        ├── violator_logging.py
        └── violator_file_write.py
```

**Module placement recommendation: FLAT** — `src/hayes_verify/aa4_github_app_launcher.py`.
Four independent reasons:

1. **A package `__init__.py` is a real transitivity hazard.** Importing `hayes_verify.aa4.X`
   executes `hayes_verify/aa4/__init__.py` first. If Phase 2's `aa4_live_runtime` (which
   legitimately needs `subprocess` for RUNTIME-03's "reconstruct from committed Git objects")
   is ever re-exported there, it enters Phase 1's runtime import closure and the D-02 assertion
   breaks — through no change to the launcher. Flat placement removes the hazard entirely,
   which is exactly the CONTEXT.md "cannot happen over is prevented from happening" preference.
2. **The current flat `__init__.py` is provably inert.** `src/hayes_verify/__init__.py` is
   `__all__ = []` — its AST closure is empty [VERIFIED: analyser run against real source]. Flat
   placement inherits a zero-cost parent.
3. **The filename is fixed by approved scope.** A package would yield
   `hayes_verify.aa4.aa4_github_app_launcher` (stutter) unless the file is renamed to
   `github_app_launcher.py` — which the approved implementation scope forbids.
4. **Precedent matches.** `provenance.py`, `contracts.py`, `collectors.py`, `orchestration.py`,
   `evaluator_registry.py` are all flat. The two existing sub-packages (`evaluator_families/`,
   `pilots/`) exist to namespace modules whose names are *not* self-prefixed. The `aa4_` prefix
   already provides the namespace.

### Pattern 1: Frozen Constants (D-03)

**What:** Module-level `Final` constants with the permission contract expressed as a
`frozenset` of `(name, level)` pairs, with the key set derived rather than restated.
**When to use:** All four AA4 modules; Phases 2–4 follow this shape.

```python
# aa4_github_app_launcher.py  (allowlist-clean: only __future__ and typing)
from __future__ import annotations

from typing import Final, Protocol

MODULE_NAME: Final[str] = "aa4_github_app_launcher"
SCHEMA_VERSION: Final[str] = "1.0.0"
MODE: Final[str] = "STATIC"          # a CONSTANT, not a parameter — see Pattern 3

APP_ID: Final[str] = "4738698"
INSTALLATION_ID: Final[str] = "157004879"
REPOSITORY_REGISTRY_IDENTITY: Final[str] = "REPO-001"

REQUIRED_PERMISSIONS: Final[frozenset[tuple[str, str]]] = frozenset({
    ("actions", "read"),
    ("administration", "read"),
    ("contents", "read"),
    ("metadata", "read"),
    ("security_events", "read"),
})
# derived, never restated -- prevents the two constants drifting apart
REQUIRED_PERMISSION_KEYS: Final[frozenset[str]] = frozenset(
    name for name, _ in REQUIRED_PERMISSIONS
)
RECOGNIZED_PERMISSION_LEVELS: Final[frozenset[str]] = frozenset({"read", "write", "admin"})

# D-13: recognized for NAMING only. Never branches control flow.
DPAPI_BAD_KEY_STATE_CODE: Final[str] = "0x8009000B"
```

Note `Final[frozenset[tuple[str, str]]]` is a *runtime* subscript of `Final`, which is legal on
3.11+. `frozenset[...]` inside it is fine because PEP 585 builtin generics are subscriptable at
runtime from 3.9. No `from __future__ import annotations` dependency here, though the header is
still required by D-20.

### Pattern 2: Protocol Seam Design (D-04)

**What:** Three keyword-only injected seams typed as `typing.Protocol`.
**When to use:** Every external fact the module needs.

```python
class InstallationStateProvider(Protocol):
    """Supplies the installation's ACTUAL granted state. Never called by the module
    to reach a network; the caller owns that responsibility (D-09)."""

    def __call__(self) -> dict: ...
    # returns, by contract:
    #   {"app_id": str, "installation_id": str,
    #    "repository_selection": str,                  # "selected" | "all"
    #    "repositories": list[str],                    # registry identities
    #    "permissions": dict[str, str]}                # name -> level


class CredentialProvider(Protocol):
    """Returns an AVAILABILITY VERDICT ONLY (D-12). Must never return the secret
    value or its path; the launcher reads exactly two keys and copies nothing else."""

    def __call__(self) -> dict: ...
    # returns, by contract:
    #   {"available": bool, "failure_code": str | None}


def build_github_app_binding(
    *,
    installation_state_provider: InstallationStateProvider,
    credential_provider: CredentialProvider,
    provenance: dict,
) -> dict:
    ...
```

**`@runtime_checkable`: do NOT use it.** Three reasons: (a) it only verifies method *presence*,
never signatures or return shape, so it gives false confidence; (b) using it means the module
performs an `isinstance()` guard — which is precisely the "prevented from happening" pattern
CONTEXT.md rejects in favour of "cannot happen"; (c) it adds no test capability, since fixture
stubs are plain callables or tiny classes that satisfy the Protocol structurally with zero
runtime checking. Keep the Protocols as pure documentation-and-typing artifacts.

**Keyword-only (`*`) is load-bearing.** `installation_state_provider` and `credential_provider`
are both zero-arg callables returning a dict — positionally interchangeable, and swapping them
would produce a plausible-looking but wrong result. Keyword-only makes the swap a `TypeError`.

**Fixture stubs** are one-liners; no mocking library needed:

```python
def _state(**overrides) -> dict:
    base = {
        "app_id": "4738698",
        "installation_id": "157004879",
        "repository_selection": "selected",
        "repositories": ["REPO-001"],
        "permissions": {k: "read" for k in
                        ["actions", "administration", "contents", "metadata", "security_events"]},
    }
    base.update(overrides)
    return base

def state_provider(**overrides):
    return lambda: _state(**overrides)

def credential_provider(available=True, failure_code=None):
    return lambda: {"available": available, "failure_code": failure_code}

def raising_provider(exc=RuntimeError("boom")):
    def _p():
        raise exc
    return _p
```

### Pattern 3: `mode` as a Constant, Not a Parameter

**What:** The envelope carries `"mode": "STATIC"` sourced from a module `Final`; the function
signature has **no** `mode` parameter, and the schema pins `{"const": "STATIC"}`.
**When to use:** Here, and in Phases 2–4's modules.

This resolves the discretion item directly. D-15 requires a `mode` field in the envelope, but a
`mode` *parameter* would introduce a caller-settable value whose only other conceivable value is
a live one — i.e. the shape of a live code path, even if unimplemented. Pinning it as a schema
`const` means a record claiming any other mode is **invalid by construction**, which is a
stronger statement for Phase 6's review than a runtime check would be. Verified: the schema
rejects `"mode": "LIVE"` with `'STATIC' was expected` [VERIFIED: `jsonschema` execution].

### Pattern 4: Permission Deviation Algebra (D-10)

**What:** Set algebra producing four distinct, individually-nameable findings rather than one
lumped mismatch. **Verified end-to-end in this session** — output reproduced below.

```python
def _classify_permissions(granted: dict) -> dict[str, list[str]]:
    keys = frozenset(granted)
    return {
        "LAUNCH_PERMISSION_SHORTFALL":        sorted(REQUIRED_PERMISSION_KEYS - keys),
        "LAUNCH_PERMISSION_OVER_GRANT":       sorted(keys - REQUIRED_PERMISSION_KEYS),
        "LAUNCH_PERMISSION_UNRECOGNIZED":     sorted(
            k for k, v in granted.items()
            if not isinstance(v, str) or v not in RECOGNIZED_PERMISSION_LEVELS
        ),
        "LAUNCH_PERMISSION_LEVEL_ESCALATED":  sorted(
            k for k, v in granted.items()
            if k in REQUIRED_PERMISSION_KEYS
            and v in RECOGNIZED_PERMISSION_LEVELS and v != "read"
        ),
    }
```

Measured behaviour [VERIFIED: executed]:

```
exact match          -> COMPLIANT
shortfall            -> {'LAUNCH_PERMISSION_SHORTFALL': ['actions']}
over-grant           -> {'LAUNCH_PERMISSION_OVER_GRANT': ['issues']}
escalated            -> {'LAUNCH_PERMISSION_LEVEL_ESCALATED': ['contents']}
unrecognized level   -> {'LAUNCH_PERMISSION_UNRECOGNIZED': ['metadata']}
compound             -> {'LAUNCH_PERMISSION_SHORTFALL': ['actions'],
                         'LAUNCH_PERMISSION_OVER_GRANT': ['issues'],
                         'LAUNCH_PERMISSION_LEVEL_ESCALATED': ['contents']}
```

The compound row is the D-07 demonstration: all deviations reported simultaneously, no
short-circuit. `sorted()` on every set is **mandatory** — sets are unordered, and Phase 4 seals
these records; an unsorted list makes an otherwise-identical record non-reproducible and
non-diffable.

**D-16 reconciliation (planner must decide, see Open Question 1):** D-16 names
`LAUNCH_PERMISSION_MISMATCH` as the permission reason constant. Recommended resolution — keep
`LAUNCH_PERMISSION_MISMATCH` as the **check-level** identifier appearing in the `checks[]` entry
for `permissions`, and emit the four granular codes above as the `reasons[]` entries. This
satisfies D-16's convention (module-prefixed, module-owned constants) and D-07's "report all
failures" without contradicting either, and gives Phase 6 both a rollup and the detail.

### Pattern 5: Structural Purity Assertion — Recursive AST Import Closure (D-02/D-19)

**What:** The single most important test in this phase. Recommended and measured.

**Algorithm:**
1. Start from the launcher's source **path** (not module name — this lets violator fixtures stay
   non-importable and uncollected).
2. `ast.parse` it; walk for `ast.Import` / `ast.ImportFrom` / `ast.Call`.
3. For each import node, compute all fully-qualified targets. **Critical:** for
   `from X import Y`, emit both `X` and `X.Y` — `Y` may be a *submodule*, not an attribute.
   Omitting this was measured to hide a real transitive violation (see Pitfall 1).
4. Record the top-level package of every target.
5. Recurse **only** into targets under `hayes_verify.*`, resolving source via
   `importlib.util.find_spec`. Do **not** recurse into stdlib or third-party (see Pitfall 2 —
   recursing into stdlib makes the assertion unsatisfiable).
6. Separately flag `ast.Call` nodes naming `__import__`, `import_module`, `eval`, `exec`,
   `compile`, `open`, `print`, `input`, `breakpoint`.
7. Assert `top_level_imports ⊆ ALLOWED` and `dynamic_calls == []`.

**Measured results against real repository source** [VERIFIED: executed]:

```
hayes_verify.provenance                tops=['__future__','datetime','pathlib','subprocess']  dyn=[]
hayes_verify.collectors                tops=['__future__','datetime','hashlib','hayes_verify',
                                             'pathlib','subprocess']                          dyn=[]
hayes_verify.contracts                 tops=['__future__','json','jsonschema','pathlib']      dyn=[]
hayes_verify.pilots.github_collectors  tops=['__future__','datetime','hashlib','hayes_verify',
                                             'json','pathlib','subprocess','typing','urllib'] dyn=[]
hayes_verify.__init__                  tops=[]                                                dyn=[]
```

`collectors.py` surfacing `subprocess` is the transitivity proof: `collectors.py` contains no
`import subprocess`; it appears solely because `collectors` imports `hayes_verify.provenance`.
That is exactly the D-14 hazard, detected.

**Measured results against violator fixtures** [VERIFIED: executed]:

```
clean_control            tops=['__future__','typing']              dyn=[]      -> PASS
violator_toplevel        tops=['__future__','socket']              dyn=[]      -> REJECT
violator_deferred        tops=['__future__','subprocess']          dyn=[]      -> REJECT  (function-local!)
violator_transitive      tops=['__future__','pkg','urllib']        dyn=[]      -> REJECT
violator_dynamic         tops=['__future__','importlib']  dyn=[('import_module')] -> REJECT
violator_aliased         tops=['__future__','http']               dyn=[]      -> REJECT
```

**Cost:** ~3.4 ms per analysis of the largest real module [VERIFIED: 20-iteration timing].

**Working sketch** (test-tier helper; may import anything — the constraint is on the launcher,
not on the test):

```python
# tests/test_aa4_launcher_purity.py
from __future__ import annotations

import ast
import importlib.util
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
LAUNCHER = REPO_ROOT / "src" / "hayes_verify" / "aa4_github_app_launcher.py"
FIXTURES = Path(__file__).resolve().parent / "fixtures" / "aa4_purity"

ALLOWED_IMPORTS = frozenset({"__future__", "typing"})
FORBIDDEN_CALLS = frozenset({
    "__import__", "import_module", "eval", "exec", "compile",
    "open", "print", "input", "breakpoint",
})
FIRST_PARTY = "hayes_verify"


def _spec_path(name: str) -> Path | None:
    try:
        spec = importlib.util.find_spec(name)
    except (ImportError, AttributeError, ValueError):
        return None
    if spec is None or not spec.origin or not spec.origin.endswith(".py"):
        return None
    return Path(spec.origin)


def _targets(node: ast.AST, module_name: str) -> list[str]:
    if isinstance(node, ast.Import):
        return [alias.name for alias in node.names]
    parts = module_name.split(".")
    if node.level:
        base = ".".join(parts[: max(len(parts) - node.level, 0)])
        head = f"{base}.{node.module}" if node.module else base
    else:
        head = node.module or ""
    if not head:
        return []
    # `from X import Y` -- Y may be a SUBMODULE, so emit X.Y as well as X.
    return [head] + [f"{head}.{a.name}" for a in node.names if a.name != "*"]


def import_closure(source: Path, module_name: str) -> tuple[set[str], list[tuple[str, str]]]:
    """Return (top-level packages imported, dynamic-call sites), following only
    into first-party source. Never follows into stdlib -- see Pitfall 2."""
    seen: set[str] = set()
    tops: set[str] = set()
    dynamic: list[tuple[str, str]] = []
    pending: list[tuple[str, Path]] = [(module_name, source)]
    while pending:
        name, path = pending.pop()
        if name in seen:
            continue
        seen.add(name)
        tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        for node in ast.walk(tree):
            if isinstance(node, (ast.Import, ast.ImportFrom)):
                for target in _targets(node, name):
                    top = target.split(".")[0]
                    if top != "__future__" and importlib.util.find_spec(top) is None:
                        continue          # `from X import some_name` where some_name is an attr
                    tops.add(top)
                    if target == FIRST_PARTY or target.startswith(FIRST_PARTY + "."):
                        child = _spec_path(target)
                        if child is not None:
                            pending.append((target, child))
            elif isinstance(node, ast.Call):
                fn = getattr(node.func, "id", None) or getattr(node.func, "attr", None)
                if fn in FORBIDDEN_CALLS:
                    dynamic.append((name, fn))
    return tops, dynamic


def assert_pure(source: Path, module_name: str) -> None:
    tops, dynamic = import_closure(source, module_name)
    assert tops <= ALLOWED_IMPORTS, f"disallowed imports in {module_name}: {sorted(tops - ALLOWED_IMPORTS)}"
    assert dynamic == [], f"dynamic/IO call sites in {module_name}: {dynamic}"


# ---- the assertion under test -------------------------------------------------
def test_launcher_import_closure_is_allowlisted():
    assert_pure(LAUNCHER, "hayes_verify.aa4_github_app_launcher")


# ---- NON-VACUITY: the assertion must REJECT each known violation ---------------
@pytest.mark.parametrize("fixture_name", [
    "violator_toplevel_network",
    "violator_function_local_subprocess",
    "violator_transitive_first_party",
    "violator_aliased_from_import",
    "violator_dynamic_import",
    "violator_logging",
    "violator_file_write",
])
def test_purity_assertion_rejects_known_violation(fixture_name):
    with pytest.raises(AssertionError):
        assert_pure(FIXTURES / f"{fixture_name}.py", f"fixtures.{fixture_name}")


# ---- NON-VACUITY, other direction: it must ACCEPT a known-clean module ---------
def test_purity_assertion_accepts_clean_control():
    assert_pure(FIXTURES / "clean_control.py", "fixtures.clean_control")
```

The last two tests are what make this suite non-vacuous: a checker that always passes fails
`test_purity_assertion_rejects_known_violation`, and a checker that always fails breaks
`test_purity_assertion_accepts_clean_control`. Both directions are pinned.

`violator_transitive_first_party.py` should import `hayes_verify.provenance` — a real,
in-repository module whose closure genuinely contains `subprocess` [VERIFIED]. That makes the
non-vacuity proof anchored on production source rather than a synthetic stub, and it
simultaneously documents D-14's rationale in executable form.

### Pattern 6: Two-Sentinel Canary (D-18.2)

**What:** The canary test must distinguish values the launcher is *supposed* to surface from
values it must never surface. A single sentinel cannot do this.

`failure_code` is a legitimate pass-through (D-13) — a sentinel placed there *will* appear in
the returned record, correctly. If the test uses one sentinel for everything, it must therefore
be excluded from the return-value assertion, which silently defeats the whole check.

**Use two sentinels:**

| Sentinel | Injected into | Expected in return record | Expected in stdout/stderr/logs |
|----------|---------------|---------------------------|--------------------------------|
| `PASSTHROUGH-<uuid>` | `credential_provider()["failure_code"]` | **YES** (assert present — proves the record is real) | NO |
| `SECRET-<uuid>` | extra keys the launcher must ignore: `private_key_pem`, `secret_path`, `token`, `client_secret` on **both** provider dicts, and an extra key on the provenance dict | **NO** — must appear nowhere in `json.dumps(result)` | NO |

The `SECRET-` sentinel is what catches the realistic bug: a launcher that does
`detail["credential"] = provider_result` (copying the whole provider dict) instead of reading
exactly two keys. Without extra keys carrying a distinct sentinel, that bug is invisible.

**Non-vacuity for the canary:** include a deliberately-leaky local function in the test file
that `print()`s and logs the `SECRET-` sentinel, and assert the canary harness reports it. If
the harness cannot fail, it is not testing anything.

### Anti-Patterns to Avoid

- **`sys.modules` diffing to prove no network import.** Measured false negative under this
  project's own pytest. Do not use, even as a secondary check — a passing secondary assertion
  reads as corroboration to a reviewer.
- **`modulefinder` for the same purpose.** Measured false positive on `import typing`.
- **A runtime network guard / sentinel inside the launcher.** Explicitly rejected by D-02 and by
  CONTEXT.md's "cannot happen over is prevented from happening." A guard implies a call site
  worth guarding.
- **`@runtime_checkable` Protocols with `isinstance()` gates.** Same reason; also structurally
  unsound (method presence only).
- **Copying the provider result dict wholesale into `detail`.** Violates D-12 the moment a
  provider carries an extra field. Read named keys only.
- **Unsorted sets in the record.** Non-reproducible sealed records for Phase 4.
- **Raising on a governance condition.** D-05: always return a dict.
- **`capsys` for the canary.** Measured miss on `os.write(1, ...)` and `sys.__stdout__.write` —
  use `capfd`.
- **`caplog` alone for the canary.** Measured miss on `propagate = False` loggers and on
  `INFO`/`DEBUG` without `set_level`.
- **Adding `OscarMackJr/bluto` or the target SHA to this module.** Those belong to Phase 2's
  frozen tuple (RUNTIME-01). D-03 lists exactly four frozen values for Phase 1:
  `4738698`, `157004879`, `REPO-001`, and the five permissions.

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---------|-------------|-------------|-----|
| Envelope shape enforcement | Hand-written `assert "state" in result` chains | `jsonschema.Draft202012Validator` against `schemas/aa4_governed_result.schema.json` | Already a project dependency; `additionalProperties: false` catches keys nobody thought to assert about — including a stray `token` [VERIFIED: rejected with `Additional properties are not allowed ('token' was unexpected)`] |
| State ↔ reasons coupling | Imperative checks in the module | Schema `allOf` + `if`/`then` | Makes "BLOCKED with no reasons" and "READY_STATIC with a reason" **structurally invalid**, not merely untested [VERIFIED: both rejected] |
| Transitive import analysis | Manual `grep` for `import socket` | Recursive AST closure (Pattern 5) | grep misses transitive, aliased, and function-local imports; measured on real source |
| Log capture | Custom `logging.Handler` in each test | `caplog` + a `monkeypatch`-installed `logging.Logger.handle` interceptor | The interceptor catches records `caplog` structurally cannot see [VERIFIED] |
| Provider stubs | `unittest.mock.MagicMock` | Plain closures returning dicts | `MagicMock` auto-creates attributes, so a typo'd key silently returns a Mock and the test passes; no new dependency and matches the engine's function-first style |
| Reproducible ordering | Ad-hoc list building | `sorted()` on every set-derived list | Phase 4 seals these records; ordering instability breaks diffability |

**Key insight:** in this phase the *tests* are the deliverable's proof surface, and every
hand-rolled shortcut in a negative test converts a governance guarantee into an unverified
claim. The measured false negatives above are not hypothetical — they were reproduced against
this repository's own toolchain.

## Common Pitfalls

### Pitfall 1: `from X import Y` where `Y` is a submodule
**What goes wrong:** An AST analyser that maps `ast.ImportFrom` to `node.module` only records
`X`, never `X.Y`. A launcher doing `from hayes_verify import provenance` would be recorded as
importing only `hayes_verify` — whose `__init__.py` is empty — and the analyser would **pass a
module that transitively imports `subprocess`.**
**Why it happens:** `node.names` on `ImportFrom` are ambiguous between attributes and submodules
at parse time.
**How to avoid:** Emit both `head` and `head.<alias>` for every alias, then filter unresolvable
names via `find_spec` (an attribute name will not resolve as a module).
**Warning signs:** Analyser output for `violator_transitive_first_party` shows the parent package
but not the forbidden top-level. [VERIFIED: reproduced — first analyser draft reported
`tops=['__future__','pkg']` and missed `urllib`; the corrected version reported it.]

### Pitfall 2: Following the closure into stdlib makes the assertion unsatisfiable
**What goes wrong:** `import typing` — required by D-04's Protocols — transitively reaches
`socket` via `typing → collections → heapq → doctest → pdb → pydoc → platform → socket`. Any
"full transitive closure contains no network module" test fails on a perfectly compliant module.
**Why it happens:** stdlib modules contain conditional and function-local imports (doctest
blocks, lazy platform detection) that static analysers over-approximate.
**How to avoid:** Scope the recursion to first-party source (`hayes_verify.*`) and use an
**allowlist** at the boundary. The precise phrasing of the assertion is: *"the launcher's own
source, plus the transitive closure over first-party modules it imports, imports only
`__future__` and `typing`."* The plan should record this scoping explicitly — otherwise a later
maintainer reads the unsatisfiable literal form of D-02, cannot make it pass, and weakens it.
**Warning signs:** The clean control fixture fails the assertion; someone proposes adding
`typing` to a "forbidden-but-ignore" list. [VERIFIED: `modulefinder` on `import typing` → 335
modules, `socket=True`.]

### Pitfall 3: `caplog` captures nothing and the test still passes
**What goes wrong:** `assert SENTINEL not in caplog.text` is trivially true when `caplog` never
saw the record.
**Why it happens (two independent causes, both measured):**
- The originating logger's *effective* level is inherited from root (`WARNING`), so
  `logger.info(SECRET)` never produces a record for the caplog handler. Measured:
  `n_records: 0`.
- `logger.propagate = False` — caplog's handler is on the root logger, so nothing reaches it.
  Measured: caplog `False` while the record was genuinely emitted.
**How to avoid:** `caplog.set_level(logging.DEBUG)` **and** a universal interceptor:

```python
@pytest.fixture
def emitted_records(monkeypatch):
    seen = []
    original = logging.Logger.handle
    def spy(self, record):
        seen.append(record)
        return original(self, record)
    monkeypatch.setattr(logging.Logger, "handle", spy)
    return seen
```

[VERIFIED: this interceptor caught a `DEBUG` record on a `propagate=False` logger where
`caplog.text` was empty.]
**Warning signs:** `len(caplog.records) == 0` in a test that expected the code to log something.

### Pitfall 4: the sentinel is in `record.args`, not `record.msg`
**What goes wrong:** `logger.warning("code=%s", SECRET)` puts the sentinel in `record.args`.
Scanning `str(record.msg)` finds nothing.
**How to avoid:** Scan `record.getMessage()` (and defensively `record.args` and
`record.exc_text`). [VERIFIED: sentinel present in `getMessage()`, absent from raw `.msg`.]

### Pitfall 5: `capsys` misses low-level writes
**What goes wrong:** `os.write(1, ...)` and `sys.__stdout__.write(...)` bypass `capsys`.
**How to avoid:** Use `capfd` — it captures at the file-descriptor level. Measured matrix:

| Write method | `capsys` | `capfd` |
|---|---|---|
| `print(...)` | ✓ | ✓ |
| `os.write(1, ...)` | ✗ **silent miss** | ✓ |
| `sys.__stdout__.write(...)` | ✗ **silent miss** | ✓ |

[VERIFIED: all six cells executed.]

### Pitfall 6: Importing the target tuple into Phase 1
**What goes wrong:** Adding `OscarMackJr/bluto` and `7d3e12a2...` as launcher constants.
**Why it happens:** They appear together with `REPO-001` in PROJECT.md's Constraints and in the
existing AA4 schema's `target` object.
**How to avoid:** D-03 enumerates exactly four frozen values for this module. RUNTIME-01/03
assign the tuple to Phase 2, where it must be **reconstructed from committed Git objects, not
accepted from a narrative document**. Hard-coding it here would create a second,
narrative-sourced copy that Phase 2 is specifically required not to have.
**Warning signs:** A `TARGET_SHA` constant in the launcher; a plan task that copies the schema's
`target` object into Phase 1.

### Pitfall 7: `ruff check src tests` already fails on this branch
**What goes wrong:** A verification step of "run `ruff check src tests`, expect exit 0" fails for
a reason unrelated to this phase.
**Root cause:** `tests/test_repository_filesystem_registry_promotion.py:2:21` has a pre-existing
`F401 pathlib.Path imported but unused` [VERIFIED: reproduced]. Fixing it would touch a file
outside this phase's boundary, which the preservation constraint forbids.
**How to avoid:** Scope Phase 1's lint verification to the new files only:
`python -m ruff check src/hayes_verify/aa4_github_app_launcher.py tests/test_aa4_*.py tests/fixtures/aa4_purity/`.
Record the pre-existing finding in the plan so Phase 5's criterion 4 ("`ruff check` passes clean
on all four modules and their test suites") is read as scoped-to-new-files, not repo-wide.
**Warning signs:** A task that runs `ruff check --fix src tests` — this would silently modify
unrelated Wave 2D-adjacent test files.

### Pitfall 8: Violator fixture modules fail lint
**What goes wrong:** CI runs `ruff check src tests`; `tests/fixtures/aa4_purity/` is under
`tests/`. A violator containing `import socket` with no use triggers `F401`, and an import block
without a blank line after `from __future__ import annotations` triggers `I001`.
**Notable:** with the installed ruff 0.16.3, **`I001` (isort) is enabled by default** for this
project's config — this is newer behaviour than the historical `["E4","E7","E9","F"]` default
[VERIFIED: `ruff check` on a scratch file with unsorted imports reported `I001`; `--show-settings`
confirms `linter.isort.*` is active].
**How to avoid:** Make each violator *use* its forbidden import (`def _f(): return socket`), and
format imports isort-clean. Prefer this over `# noqa` — a `noqa` in a fixture whose entire
purpose is to be structurally inspected is confusing to a reviewer.
**Warning signs:** `ruff check` reports `F401`/`I001` in `tests/fixtures/`.

### Pitfall 9: Provider exceptions escaping as exceptions
**What goes wrong:** A provider raises; the launcher propagates; the caller sees an exception
instead of a governed record. D-05 and D-11 both forbid this, and Phase 4 cannot seal an
exception.
**How to avoid:** Wrap every provider invocation in `try/except Exception` and convert to
`LAUNCH_INSTALLATION_STATE_UNAVAILABLE` / `LAUNCH_CREDENTIAL_PROVISIONING_FAILED`. Note this
means catching broad `Exception` deliberately — ruff's default rule set does not flag it
(`BLE001` is not in the default selection [VERIFIED: only `F401` fires repo-wide]).
**Subtlety:** the exception's `str()` may itself contain secret material if a badly-written
provider embeds it. Do **not** copy `str(exc)` into the record; record
`type(exc).__name__` only. The `SECRET-` sentinel canary should include a raising provider whose
exception message contains the sentinel — this is a case a naive implementation gets wrong.

### Pitfall 10: Test-file collection of fixture modules
**What goes wrong:** Fixture modules under `tests/` get imported or collected unexpectedly.
**Why it does not happen here:** `testpaths = ["tests"]` with pytest's default
`python_files = test_*.py`; `violator_*.py` and `clean_control.py` do not match, and the
analyser reads them **by path** rather than importing them, so a violator never executes.
**Warning signs:** A design that resolves violators via `importlib.import_module` — that would
execute `import socket` for real and pollute `sys.modules` further.

## Code Examples

### Check semantics — what each of the four checks actually verifies (D-08)

```python
# identity: NOT vacuous under D-03. The frozen constants are the module's claim;
# the provider's report is the observation. This check catches a MIS-WIRED provider
# describing a different installation.
def _check_identity(state: dict) -> list[str]:
    reasons = []
    if state.get("app_id") != APP_ID:
        reasons.append(LAUNCH_IDENTITY_APP_MISMATCH)
    if state.get("installation_id") != INSTALLATION_ID:
        reasons.append(LAUNCH_IDENTITY_INSTALLATION_MISMATCH)
    return reasons


# scope (LAUNCH-04)
def _check_scope(state: dict) -> list[str]:
    reasons = []
    if state.get("repository_selection") != "selected":
        reasons.append(LAUNCH_SCOPE_UNBOUNDED)
    repositories = state.get("repositories")
    if not isinstance(repositories, list):
        reasons.append(LAUNCH_INSTALLATION_STATE_MALFORMED)
    elif sorted(repositories) != [REPOSITORY_REGISTRY_IDENTITY]:
        # covers both "target absent" and "extra repositories selected"
        reasons.append(LAUNCH_SCOPE_NOT_TARGET_LIMITED)
    return reasons


# credential (LAUNCH-06). Reads EXACTLY two keys -- never the whole dict (D-12).
def _check_credential(verdict: dict) -> tuple[list[str], dict]:
    available = verdict.get("available")
    failure_code = verdict.get("failure_code")
    if available is True:
        return [], {"available": True}
    detail = {
        "available": False,
        "provider_failure_code": failure_code if isinstance(failure_code, str) else None,
    }
    # D-13: recognition is for NAMING only -- control flow is identical either way.
    detail["recognized_failure"] = (failure_code == DPAPI_BAD_KEY_STATE_CODE)
    return [LAUNCH_CREDENTIAL_PROVISIONING_FAILED], detail
```

### Schema — `schemas/aa4_governed_result.schema.json` (D-15)

Mirrors `aa4_release_approver_authority.schema.json`'s conventions exactly: same `$schema` draft
(`https://json-schema.org/draft/2020-12/schema`), same `$id` host
(`https://hayes-verify.local/schemas/<name>.schema.json`), `title`, `type: object`,
`additionalProperties: false`, an explicit `required` array listing every field, and `const`/
`enum` for frozen values [CITED: `schemas/aa4_release_approver_authority.schema.json`].

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://hayes-verify.local/schemas/aa4_governed_result.schema.json",
  "title": "AA4 governed result envelope",
  "type": "object",
  "additionalProperties": false,
  "required": ["schema_version", "module", "mode", "state", "reasons",
               "primary_reason", "checks", "provenance", "detail"],
  "properties": {
    "schema_version": { "const": "1.0.0" },
    "module": { "type": "string", "pattern": "^aa4_[a-z0-9_]+$" },
    "mode": { "const": "STATIC" },
    "state": { "enum": ["READY_STATIC", "BLOCKED"] },
    "reasons": { "type": "array", "items": { "$ref": "#/$defs/reason" } },
    "primary_reason": {
      "oneOf": [{ "type": "null" }, { "type": "string", "pattern": "^[A-Z][A-Z0-9_]+$" }]
    },
    "checks": { "type": "array", "minItems": 1, "items": { "$ref": "#/$defs/check" } },
    "provenance": { "type": "object" },
    "detail": { "type": "object" }
  },
  "$defs": {
    "reason": {
      "type": "object",
      "additionalProperties": false,
      "required": ["code", "message"],
      "properties": {
        "code": { "type": "string", "pattern": "^[A-Z][A-Z0-9_]+$" },
        "message": { "type": "string" },
        "detail": { "type": "object" }
      }
    },
    "check": {
      "type": "object",
      "additionalProperties": false,
      "required": ["check", "verdict", "reason_codes"],
      "properties": {
        "check": { "enum": ["identity", "scope", "permissions", "credential"] },
        "verdict": { "enum": ["PASS", "FAIL"] },
        "reason_codes": { "type": "array", "items": { "type": "string" } }
      }
    }
  },
  "allOf": [
    { "if":   { "properties": { "state": { "const": "READY_STATIC" } } },
      "then": { "properties": { "reasons": { "maxItems": 0 },
                                "primary_reason": { "type": "null" } } } },
    { "if":   { "properties": { "state": { "const": "BLOCKED" } } },
      "then": { "properties": { "reasons": { "minItems": 1 },
                                "primary_reason": { "type": "string" } } } }
  ]
}
```

**Verified behaviour** [VERIFIED: executed with `jsonschema` 4.26.0]:

```
check_schema(schema)                          -> OK
READY_STATIC sample                           -> VALID
BLOCKED sample (DPAPI 0x8009000B)             -> VALID
READY_STATIC carrying a reason                -> REJECTED ("is expected to be empty")
BLOCKED with empty reasons                    -> REJECTED ("[] should be non-empty")
mode = "LIVE"                                 -> REJECTED ("'STATIC' was expected")
stray "token" key at envelope root            -> REJECTED ("Additional properties are not allowed")
unknown state "READY"                         -> REJECTED ("not one of ['READY_STATIC','BLOCKED']")
```

`$defs` and `$ref` are draft 2020-12 features and are not used by the existing AA4 schema, but
they are fully supported by `Draft202012Validator` and keep the shared envelope DRY across the
four modules D-15 anticipates. If the planner prefers strict visual parity with the existing
schema, inlining the two `$defs` is equivalent and costs nothing.

### Schema test — note the project's `utf-8-sig` convention

There is currently **no test in `tests/` that validates anything in the root `schemas/`
directory** [VERIFIED: grep for `schemas/`, `jsonschema`, `Draft202012Validator` across `tests/`
returned no matches]. `ContractBundle` reads `contracts/schemas/`, a different directory. So this
is a genuinely new test, not an extension of an existing one.

```python
# tests/test_aa4_governed_result_schema.py
import json
from pathlib import Path

from jsonschema import Draft202012Validator

REPO_ROOT = Path(__file__).resolve().parents[1]     # idiom from tests/test_contracts.py
SCHEMA = REPO_ROOT / "schemas" / "aa4_governed_result.schema.json"


def _schema() -> dict:
    # utf-8-sig matches contracts.py and evaluator_registry.py -- BOM-tolerant
    return json.loads(SCHEMA.read_text(encoding="utf-8-sig"))


def test_schema_is_itself_valid():
    Draft202012Validator.check_schema(_schema())


def test_ready_static_record_validates(ready_static_result):
    Draft202012Validator(_schema()).validate(ready_static_result)
```

## State of the Art

| Old Approach | Current Approach | When Changed | Impact |
|--------------|------------------|--------------|--------|
| ruff default lint selection `["E4","E7","E9","F"]` | Installed ruff 0.16.3 also enforces `I` (isort) under this project's config | Recent ruff release; not pinned by `ruff>=0.12,<1` | New files must have isort-clean import blocks, including a blank line after `from __future__ import annotations` [VERIFIED: reproduced] |
| `jsonschema` draft-07 `Draft7Validator` | `Draft202012Validator` with `$defs`/`if`/`then` | jsonschema 4.x | Already the project's choice; conditional subschemas let the schema enforce state↔reasons coupling |
| `modulefinder` as the stdlib import-analysis tool | `ast`-based bounded analysis | `modulefinder` has been effectively unmaintained for years | Measured unusable for this purpose (335-module closure on `import typing`) |

**Deprecated/outdated:**
- `jsonschema.__version__` attribute access emits a `DeprecationWarning` on 4.26.0 [VERIFIED].
  Do not use it in tests; use `importlib.metadata` if a version assertion is ever needed.
- Python 3.12-only syntax (PEP 695 `type` aliases, `class Foo[T]`) must be avoided — ruff lints
  this project at `target-version = 3.11` [VERIFIED: `--show-settings`], and `pyproject.toml`
  declares `requires-python = ">=3.11"` even though CONTEXT.md D-20 and CI both say 3.12.

## Environment Availability

| Dependency | Required By | Available | Version | Fallback |
|------------|------------|-----------|---------|----------|
| CPython | Everything | ✓ | 3.12.10 (`.venv`) | — |
| pytest | All fixture tests | ✓ | 8.4.2 | — |
| ruff | Lint gate | ✓ | 0.16.3 | — |
| jsonschema | D-15 schema validation | ✓ | 4.26.0 | — |
| `ast`, `importlib.util`, `logging` (stdlib) | Purity + canary tests | ✓ | stdlib | — |
| git | Nothing in this phase | ✓ | — | Phase 1 needs no git operations at runtime |
| Network | **Nothing** | N/A | — | Phase is offline by construction |
| GitHub App private key / secure-edit helper | **Nothing in this phase** | ✗ (DPAPI `0x8009000B`, unrepaired) | — | **Not needed.** D-12 means the module never touches credential material; fixtures inject the failure code. The helper's brokenness is *fixture input*, not a blocker |
| `gh` CLI | **Nothing in this phase** | not probed | — | D-02 forbids `subprocess`; the launcher deliberately departs from `_run_gh` |
| `slopcheck` | Package legitimacy gate | not applicable | — | No packages installed by this phase |

**Missing dependencies with no fallback:** none.
**Missing dependencies with fallback:** none required — the two unavailable items (secure-edit
helper, live GitHub App access) are precisely the things this phase is defined not to use.

## Validation Architecture

### Test Framework

| Property | Value |
|----------|-------|
| Framework | pytest 8.4.2 [VERIFIED] |
| Config file | `pyproject.toml` → `[tool.pytest.ini_options]`: `testpaths = ["tests"]`, `addopts = "--basetemp=.pytest-temp"` — **must not be modified** (D-20, TEST-04) |
| Quick run command | `python -m pytest tests/test_aa4_github_app_launcher.py tests/test_aa4_launcher_purity.py tests/test_aa4_governed_result_schema.py -q` |
| Full suite command | `python -m pytest -q` |
| Lint command (scoped — see Pitfall 7) | `python -m ruff check src/hayes_verify/aa4_github_app_launcher.py tests/test_aa4_*.py tests/fixtures/aa4_purity/` |
| Offline | Yes — no test in this phase requires network. `TEST-01` is satisfied by construction |

### Phase Requirements → Test Map

| Req ID | Behavior | Test Type | Automated Command | File Exists? |
|--------|----------|-----------|-------------------|-------------|
| LAUNCH-01 | Binding record carries App `4738698` / installation `157004879`; no private-key material anywhere in module, record, or repository | unit + structural | `pytest tests/test_aa4_github_app_launcher.py::test_ready_static_record_binds_frozen_identity -x` | ❌ Wave 0 |
| LAUNCH-01 | No `open()`/file-write call site in the module | structural | `pytest tests/test_aa4_launcher_purity.py::test_launcher_import_closure_is_allowlisted -x` (allowlist excludes `pathlib`/`os`/`io`/`json`; `FORBIDDEN_CALLS` excludes builtin `open`) | ❌ Wave 0 |
| LAUNCH-02 | `credential_provider` returns a verdict only; launcher reads exactly `available` + `failure_code` | unit | `pytest tests/test_aa4_github_app_launcher.py::test_credential_extra_fields_are_never_copied -x` | ❌ Wave 0 |
| LAUNCH-02 | Structural: module imports no logging module, performs no file write (D-18.1) | structural | same allowlist assertion — `logging` is not in `{__future__, typing}` | ❌ Wave 0 |
| LAUNCH-02 | Canary: `SECRET-` sentinel appears in no return value, no fd-level stdout/stderr, no emitted log record (D-18.2) | unit | `pytest tests/test_aa4_launcher_purity.py::test_secret_sentinel_never_surfaces -x` | ❌ Wave 0 |
| LAUNCH-03 | Under-grant → BLOCKED with `LAUNCH_PERMISSION_SHORTFALL` (literal requirement wording) | unit | `pytest tests/test_aa4_github_app_launcher.py::test_permission_shortfall_blocks -x` | ❌ Wave 0 |
| LAUNCH-03 / D-10 | Over-grant, level escalation, unrecognized level each block with their own distinct code | unit (parametrized) | `pytest tests/test_aa4_github_app_launcher.py::test_permission_deviation_classes -x` | ❌ Wave 0 |
| LAUNCH-04 | `repository_selection != "selected"` → `LAUNCH_SCOPE_UNBOUNDED`; selected set ≠ `["REPO-001"]` → `LAUNCH_SCOPE_NOT_TARGET_LIMITED` | unit (parametrized) | `pytest tests/test_aa4_github_app_launcher.py::test_scope_refusals -x` | ❌ Wave 0 |
| LAUNCH-05 | Import closure ⊆ `{__future__, typing}`; no dynamic-import call sites | structural | `pytest tests/test_aa4_launcher_purity.py::test_launcher_import_closure_is_allowlisted -x` | ❌ Wave 0 |
| LAUNCH-05 | No token issued: record contains no `token`/`jwt`/`private_key` key; no `api.github.com` or `/access_tokens` string literal in the module | structural | `pytest tests/test_aa4_launcher_purity.py::test_no_token_artifacts -x` (schema `additionalProperties: false` provides a second, independent rejection) | ❌ Wave 0 |
| LAUNCH-06 | `available: false` + `failure_code: "0x8009000B"` → `state == "BLOCKED"`, `primary_reason == "LAUNCH_CREDENTIAL_PROVISIONING_FAILED"`, code passed through opaquely | unit | `pytest tests/test_aa4_github_app_launcher.py::test_dpapi_failure_blocks -x` | ❌ Wave 0 |
| LAUNCH-06 | Any other failure code blocks identically (no DPAPI-specific control flow, D-13) | unit (parametrized) | `pytest tests/test_aa4_github_app_launcher.py::test_all_failure_codes_block_identically -x` | ❌ Wave 0 |
| D-05 / D-11 | A raising provider yields a governed BLOCKED dict, never an exception | unit | `pytest tests/test_aa4_github_app_launcher.py::test_provider_exception_is_converted -x` | ❌ Wave 0 |
| D-07 | Compound-failure fixture yields **all** applicable reasons plus four `checks[]` entries | unit | `pytest tests/test_aa4_github_app_launcher.py::test_all_failures_reported -x` | ❌ Wave 0 |
| D-15 | Both records validate against `schemas/aa4_governed_result.schema.json`; schema itself is valid | schema | `pytest tests/test_aa4_governed_result_schema.py -x` | ❌ Wave 0 |
| TEST-04 (advance) | New files lint clean under existing ruff config | lint | scoped `ruff check` command above | ❌ Wave 0 |

### Non-Vacuity Proofs for the Negative Assertions

This is the crux of the phase. Each negative assertion below is one where "the test passes
because nothing happened" is indistinguishable from "the test passes because the test is inert."
Every one is paired with an explicit discrimination proof.

| Negative assertion | How it could be silently inert | Non-vacuity proof (a test that must FAIL if the assertion is inert) |
|---|---|---|
| **LAUNCH-05 / D-02** — import closure allowlisted | Analyser returns `set()` for any input (wrong path, parse failure swallowed, recursion never entered) | `test_purity_assertion_rejects_known_violation` — seven fixture modules under `tests/fixtures/aa4_purity/`, each violating a *different* mechanism (top-level `import socket`; **function-local** `import subprocess`; **transitive** via `hayes_verify.provenance`; **aliased** `from http import client as c`; **dynamic** `importlib.import_module`; `import logging`; `open(...)` call). Analyser must raise `AssertionError` for each. Plus `test_purity_assertion_accepts_clean_control` pins the other direction so a permanently-failing checker is also caught. **[VERIFIED: all seven discriminations reproduced in this session against equivalent fixtures.]** |
| **LAUNCH-02 canary — return value** | The sentinel is never actually injected (fixture builds the provider dict without it), so "not in result" is trivially true | Two-sentinel design: the `PASSTHROUGH-` sentinel injected into `failure_code` **must be asserted present** in the record. If injection is broken, that assertion fails, proving the harness is wired. The `SECRET-` sentinel absence assertion then means something. |
| **LAUNCH-02 canary — stdout/stderr** | `capsys` used instead of `capfd`, missing fd-level writes | `test_canary_harness_detects_deliberate_leak` — a local `_leaky()` helper in the test file that emits the `SECRET-` sentinel via `print`, `os.write(1, ...)`, and `sys.__stdout__.write`; the harness must flag all three. **[VERIFIED: `capsys` misses two of three; `capfd` catches all three.]** |
| **LAUNCH-02 canary — log records** | `caplog` sees nothing because of level inheritance or `propagate=False` | Same `test_canary_harness_detects_deliberate_leak`, extended: `_leaky()` also logs the sentinel at `DEBUG` on a `propagate=False` logger. `caplog` alone must be shown insufficient and the `logging.Logger.handle` interceptor sufficient. **[VERIFIED: caplog `False`, interceptor `True`.]** Also log via `logger.warning("code=%s", SECRET)` to force scanning of `record.getMessage()` rather than `record.msg`. **[VERIFIED.]** |
| **LAUNCH-01 — no private-key material** | Test only inspects the record, not the module or repo | Three independent signals: (a) allowlist forbids `pathlib`/`os`/`io`, so the module *cannot* read a key file; (b) `FORBIDDEN_CALLS` includes builtin `open`; (c) a repository-wide sweep asserting no fixture or source file under `src/hayes_verify/aa4_*` or `tests/test_aa4_*`/`tests/fixtures/aa4_purity/` contains `BEGIN RSA PRIVATE KEY`, `BEGIN PRIVATE KEY`, `ghs_`, `ghp_`, or `github_pat_`. The sweep's non-vacuity is proved by asserting it *does* match against a synthetic in-test string. (Also advances TEST-03.) |
| **LAUNCH-03/04 — refusal paths** | Implementation always returns `BLOCKED`, so every refusal test passes for the wrong reason | Every refusal test is paired with `test_compliant_state_yields_ready_static`, which asserts `state == "READY_STATIC"`, `reasons == []`, `primary_reason is None`, and four `PASS` entries in `checks[]`. A permanently-blocking implementation fails it. Conversely, refusal tests assert the **specific** reason code, not merely `state == "BLOCKED"` — so a wrong-reason implementation is caught too. |
| **LAUNCH-06 — governed BLOCKED, no fallback** | Test asserts `state == "BLOCKED"` but the implementation could still have built an unauthenticated client and blocked afterwards | The schema's `additionalProperties: false` at the envelope root, plus `detail` inspection asserting no `client`/`token`/`jwt` key at any depth, means a fallback client object has nowhere in the record to live. Combined with the allowlist (no HTTP capability exists to build one) this is proof by absence, matching D-01. |
| **D-11 — "couldn't verify" ≠ "under-granted"** | Provider exception mapped to the same code as shortfall, so the distinction is untested | `test_provider_exception_is_converted` asserts the reason code is `LAUNCH_INSTALLATION_STATE_UNAVAILABLE` and explicitly asserts `LAUNCH_PERMISSION_SHORTFALL` is **not** among `reasons`. |

### Sampling Rate

- **Per task commit:** `python -m pytest tests/test_aa4_github_app_launcher.py tests/test_aa4_launcher_purity.py tests/test_aa4_governed_result_schema.py -q` — measured cost is dominated by the AST analyser at ~3.4 ms per module, so the full Phase 1 suite should run in well under a second.
- **Per wave merge:** `python -m pytest -q` (full suite) **plus** the scoped `ruff check` from the table above.
- **Phase gate:** Full suite green, scoped `ruff check` exit 0, and the pre-existing repo-wide `F401` documented as out-of-scope and untouched, before `/gsd:verify-work`.

### Wave 0 Gaps

- [ ] `tests/fixtures/aa4_purity/` — seven violator modules + one clean control; the non-vacuity substrate for every structural assertion. **Build these first** — the purity assertion cannot be trusted until they exist and are shown to be rejected.
- [ ] `tests/test_aa4_launcher_purity.py` — import-closure analyser helper, its non-vacuity tests, the canary harness, and the canary's own leak-detection proof.
- [ ] `tests/test_aa4_github_app_launcher.py` — behavioural suite; needs shared provider-stub helpers (`_state`, `state_provider`, `credential_provider`, `raising_provider`).
- [ ] `tests/test_aa4_governed_result_schema.py` — schema self-validity plus record conformance.
- [ ] `schemas/aa4_governed_result.schema.json` — must exist before the schema test and before any record-shape assertion.
- [ ] Shared fixtures: the project has **no `tests/conftest.py`** [VERIFIED: not present in `tests/`]. Recommend keeping helpers module-local in `tests/test_aa4_github_app_launcher.py` and importing nothing across test files, matching the existing flat, self-contained test-file convention (D-20). Introducing a `conftest.py` would apply globally to the pre-existing Wave 2D tests and risks perturbing untouched work.
- [ ] Framework install: **none needed** — pytest, ruff, and jsonschema are already installed and working.

## Security Domain

`.planning/config.json` does not exist, so `security_enforcement` is absent → treated as
**enabled**. Note that this phase's security posture is unusual: it is a *credential-avoidance*
module, so most ASVS categories are satisfied by having no capability at all.

### Applicable ASVS Categories

| ASVS Category | Applies | Standard Control |
|---------------|---------|-----------------|
| V2 Authentication | **no** — deliberately | D-01/D-12: no JWT signing, no token exchange, no credential material. Absence is the control |
| V3 Session Management | no | No sessions; the module returns an inert descriptor dict |
| V4 Access Control | **yes** | The permission/scope checks *are* the access-control surface. Exact-contract set algebra (Pattern 4), fail-closed default: any deviation → BLOCKED (D-10) |
| V5 Input Validation | **yes** | Provider dicts are untrusted input. `Draft202012Validator` on the output envelope; explicit `isinstance` shape checks on provider input → `LAUNCH_INSTALLATION_STATE_MALFORMED` (D-11). Never `dict.update()` a provider result into the record |
| V6 Cryptography | **no** — deliberately | No crypto is performed. Any recommendation to add JWT signing here is out of scope (D-01) and must be rejected |
| V7 Error Handling & Logging | **yes** | Zero logging by design (D-18.1). Provider exceptions converted to governed reasons; only `type(exc).__name__` recorded, never `str(exc)` (Pitfall 9) |
| V8 Data Protection | **yes** | The secret never enters the process: `credential_provider` returns a verdict only (D-12). No variable in the module can hold key bytes |
| V14 Configuration | **yes** | Frozen `Final` constants with no override path (D-03); `mode` pinned as a schema `const`, not a parameter (Pattern 3) |

### Known Threat Patterns for this stack

| Pattern | STRIDE | Standard Mitigation |
|---------|--------|---------------------|
| Secret leakage via log/stdout | Information Disclosure | No logging import (structural); `capfd` + `Logger.handle` interceptor canary; two-sentinel design |
| Secret leakage via wholesale dict copy into the record | Information Disclosure | Read exactly two named keys from `credential_provider`; `SECRET-` sentinel on unread extra keys detects the copy |
| Secret leakage via exception message | Information Disclosure | Record `type(exc).__name__` only; canary includes a raising provider whose message carries the sentinel |
| Silent unauthenticated fallback on credential failure | Elevation of Privilege | LAUNCH-06 / D-13: any provisioning failure → BLOCKED; no client construction capability exists to fall back to |
| Over-privileged App installation accepted as "good enough" | Elevation of Privilege | D-10 exact-contract: over-grant and level escalation block with their own named codes |
| Unbounded installation scope (`repository_selection: "all"`) | Elevation of Privilege | LAUNCH-04 / `LAUNCH_SCOPE_UNBOUNDED` |
| Provider failure conflated with a verified negative | Repudiation / Spoofing | D-11 distinct reason code; test asserts shortfall code is absent |
| Test-time slopsquat / dependency injection | Tampering | Zero new dependencies (D-01); `pyproject.toml` unmodified |
| Committed credential material | Information Disclosure | TEST-03 sweep for `BEGIN * PRIVATE KEY`, `ghs_`, `ghp_`, `github_pat_` in new files; `.gitignore` already excludes `.env`, `generated/`, `evidence/` [VERIFIED] |
| Authority overreach | Elevation of Privilege | `AUTHORITY.md`: module produces a descriptor and a governed result only; it does not accept results for EMS, promote evidence, or alter control applicability. Phase 6 (GATE-02) reviews this explicitly |

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | The `installation_state_provider` contract shape (`app_id`, `installation_id`, `repository_selection`, `repositories`, `permissions`) is a reasonable model of GitHub's installation object. Not verified against live GitHub API docs — deliberately, since researching live API mechanics is out of scope per the phase boundary | Pattern 2 | Low for Phase 1 (the seam is fixture-driven and unimplemented per D-04's "no live provider implementation in this milestone"). Would need confirmation before any post-D9 live provider is written |
| A2 | `repositories` in the provider contract carries **registry identities** (`REPO-001`) rather than GitHub `owner/name` slugs | Pattern 2, `_check_scope` | Medium. LAUNCH-04 says "selected-repository limited to `REPO-001`", and D-03 freezes `REPO-001`, so registry identity is the better reading — but the planner should lock this explicitly. Getting it wrong means the scope check compares mismatched vocabularies. **RESOLVED in 01-03-PLAN.md `<decisions_settled_here>` item 5:** `repositories` carries registry identities (`REPO-001`), not `owner/name` slugs; plan 01-04's `test_scope_refusals` case 4 refuses `["OscarMackJr/bluto"]` and is the phase's only executable proof of this settlement. |
| A3 | `APP_ID` and `INSTALLATION_ID` are stored as **strings**, not integers | Pattern 1 | Low. GitHub uses integers, but strings serialize identically across JSON round-trips and avoid a numeric-type mismatch in the sealed record. Either is defensible; must be consistent between constant and schema |
| A4 | The `PASSTHROUGH-`/`SECRET-` two-sentinel split correctly interprets D-18's "inject a sentinel through every provider seam" | Pattern 6 | Low-medium. A single-sentinel reading would force excluding `failure_code` from the return-value assertion, weakening the test. The two-sentinel design is strictly stronger and satisfies the decision's intent, but is an interpretation. **RESOLVED in 01-05-PLAN.md `<decisions_settled_here>` item 1:** the two-sentinel split is adopted — `PASSTHROUGH-` is asserted *present* in `failure_code` (the wiring proof) and `SECRET-` is asserted absent on every unread provider/provenance key. |
| A5 | Splitting the tests across three files satisfies D-20's "flat test files in `tests/`" | Structure | Low. All three are flat `tests/test_*.py`; only `tests/fixtures/aa4_purity/` is a subdirectory, and it contains no collected tests |
| A6 | `LAUNCH_PERMISSION_MISMATCH` (D-16) can serve as the check-level rollup while granular codes populate `reasons[]` | Pattern 4 | Medium — see Open Question 1. If the planner instead reads D-16 as capping the reason vocabulary at four codes, D-10's four deviation classes must be carried in `reason.detail` rather than as distinct codes. **RESOLVED in 01-03-PLAN.md `<decisions_settled_here>` item 2:** one vocabulary, not two tiers. `LAUNCH_PERMISSION_MISMATCH` is the permissions rollup and always co-occurs with the granular codes in both `reasons[]` and `checks[].reason_codes`; thirteen codes total, all module-owned and `LAUNCH_`-prefixed, which is a refinement within D-16 rather than a departure from it. |
| A7 | Phase 1's ruff verification may be scoped to new files rather than repo-wide | Pitfall 7 | Low-medium. Repo-wide `ruff check src tests` fails today on unrelated pre-existing code, and the preservation constraint forbids fixing it. If the planner insists on repo-wide clean, this phase is blocked on a decision that belongs to the user. **RESOLVED in 01-06-PLAN.md Task 1 step 2:** the Phase 1 lint gate is scoped to the thirteen files this phase creates; the pre-existing `F401` is asserted still present, its file asserted `git diff --quiet`, and the finding documented in the SUMMARY as out-of-scope and pre-dating the phase. |

## Open Questions (RESOLVED)

> All four questions below were settled during phase planning. The `Recommendation:` bullets are
> retained verbatim as the historical research record; the `RESOLVED in …` line under each is the
> binding outcome, and the plan file named there is the authority. Nothing here is still open.

1. **Reason-code granularity vs D-16's enumerated list**
   - What we know: D-16 names four constants (`LAUNCH_PERMISSION_MISMATCH`,
     `LAUNCH_SCOPE_UNBOUNDED`, `LAUNCH_INSTALLATION_STATE_UNAVAILABLE`,
     `LAUNCH_CREDENTIAL_PROVISIONING_FAILED`) and describes the *convention*
     (module-prefixed, module-owned) rather than an exhaustive vocabulary. D-10 requires four
     distinguishable permission deviation classes, and D-07 requires reporting all of them.
   - What's unclear: whether adding `LAUNCH_PERMISSION_SHORTFALL`, `..._OVER_GRANT`,
     `..._UNRECOGNIZED`, `..._LEVEL_ESCALATED`, `LAUNCH_SCOPE_NOT_TARGET_LIMITED`,
     `LAUNCH_IDENTITY_*_MISMATCH`, and `LAUNCH_INSTALLATION_STATE_MALFORMED` is consistent with
     D-16 or an expansion of it.
   - Recommendation: treat D-16's four as the guaranteed-present rollup vocabulary (used in
     `checks[].reason_codes` and as `primary_reason` candidates) and add granular codes as
     `reasons[]` entries. Both satisfy the `^[A-Z][A-Z0-9_]+$` pattern and the `LAUNCH_` prefix
     rule. **Flag for the planner to confirm — it touches a locked decision.**
   - **RESOLVED in 01-03-PLAN.md `<decisions_settled_here>` item 2:** confirmed as a
     refinement *within* D-16, not an expansion of it — D-16's four constants exist and are
     emitted verbatim, `LAUNCH_PERMISSION_MISMATCH` serves as the permissions-check rollup
     always accompanied by granular codes, and `reasons[]` and `checks[].reason_codes` draw
     from one thirteen-code vocabulary with no two-tier duplication.

2. **`primary_reason` selection rule (D-07)**
   - What we know: D-07 requires a *designated* `primary_reason` alongside the full list.
   - What's unclear: the precedence order. "First failure encountered" is not deterministic when
     all checks run unconditionally and sets are involved.
   - Recommendation: a frozen, explicit precedence tuple in the module — e.g.
     `PRIMARY_REASON_PRECEDENCE: Final[tuple[str, ...]]` ordering
     `LAUNCH_INSTALLATION_STATE_UNAVAILABLE` → `..._MALFORMED` → identity → scope → permissions
     → credential. Rationale: "we couldn't verify" should outrank "we verified and it failed"
     (D-11's spirit). Assert the ordering in a compound-failure test so it is a stated
     governance choice, not an accident of iteration order.
   - **RESOLVED in 01-03-PLAN.md `<decisions_settled_here>` item 3:** adopted, with the
     thirteen-element `PRIMARY_REASON_PRECEDENCE` frozen in the module and asserted by
     `test_primary_reason_precedence_is_frozen` (plan 01-04 Task 3). All three "could not
     verify" codes outrank every "verified and it failed" code.

3. **Provenance seam: dict-only or dict-or-callable (D-14)**
   - What we know: D-14 says "dict or callable supplied by the caller/fixture."
   - What's unclear: whether accepting a callable is required.
   - Recommendation: accept a **plain dict only**. A callable adds an invocation and an exception
     surface (needing a `LAUNCH_PROVENANCE_UNAVAILABLE` code) for no Phase-1 benefit, and
     "cannot happen over is prevented from happening" argues for the narrower type. If the
     planner keeps callable support, it must be wrapped in the same D-11 exception conversion.
   - Also: the launcher must **not** compute a timestamp itself — that would require `datetime`
     in the allowlist and make records non-deterministic. Injection covers it.
   - **RESOLVED in 01-03-PLAN.md `<decisions_settled_here>` item 4 (schema half in
     01-02-PLAN.md):** dict-only, no callable. The five-key allowlist is enforced structurally
     by `$defs.provenance` with `additionalProperties: false`, and the launcher computes no
     timestamp.

4. **Whether `detail` should carry the observed installation state**
   - What we know: D-17 requires per-check verdicts; D-07 requires the complete picture for a
     reviewer.
   - What's unclear: whether echoing the provider's observed permissions/scope into `detail`
     conflicts with D-12's minimal-copy discipline.
   - Recommendation: echo **only** derived, named fields (the four sorted deviation lists, the
     observed `repository_selection`, the sorted `repositories` list) — never the raw provider
     dict. This preserves reviewer value while keeping the `SECRET-` sentinel assertion
     meaningful.
   - **RESOLVED in 01-03-PLAN.md Task 2 (`detail` payload):** adopted as recommended — only
     derived, named fields (`binding`, `scope`, `permissions`, `credential` sub-objects) are
     echoed; a raw provider dict is never copied, and no `.update()` / `dict(**...)` appears
     in the module.

## Sources

### Primary (HIGH confidence — executed in this session against this repository)

- Local execution, `C:\temp\standars\hayes-verify\.venv` — Python 3.12.10, pytest 8.4.2,
  ruff 0.16.3, jsonschema 4.26.0
- `sys.modules` pollution measurement under pytest — `socket`, `subprocess`, `urllib` present
  before any test body; diff around importing a `import socket` module reports only `['pkg']`
- `modulefinder.ModuleFinder` measurement — `import typing` → 335 modules containing
  `socket`/`subprocess`/`urllib`; import-free module → 1 module; 1.3–7.7 s per run
- Stdlib import chain trace — `typing → collections → heapq → doctest → pdb → pydoc → platform → socket`
- Recursive AST closure analyser — run against seven fixtures and five real `hayes_verify`
  modules; ~3.4 ms per analysis
- pytest capture matrix — 10 measured cases across `capsys`, `capfd`, `caplog`, and a
  `logging.Logger.handle` interceptor
- `jsonschema.Draft202012Validator` — candidate envelope schema: `check_schema` pass, two valid
  records, five negative controls all rejected with quoted messages
- Permission deviation algebra — six cases including a compound case, all four classes distinct
- `ruff check src tests` → pre-existing `F401` at
  `tests/test_repository_filesystem_registry_promotion.py:2:21`
- `ruff check --show-settings` → `linter.unresolved_target_version = 3.11`, isort rules active

### Primary (HIGH confidence — read from repository)

- `.planning/PROJECT.md`, `.planning/REQUIREMENTS.md`, `.planning/ROADMAP.md`,
  `.planning/phases/01-github-app-launcher/01-CONTEXT.md`
- `AUTHORITY.md`, `handoff.md` (2026-08-27) — App identity, permissions, DPAPI
  `CryptUnprotectData failed: 2148073483` (`0x8009000B`, `NTE_BAD_KEY_STATE`), AA4 prohibition
- `pyproject.toml`, `.github/workflows/ci.yml`, `.github/workflows/validate.yml`, `.gitignore`
- `src/hayes_verify/{__init__,provenance,contracts,collectors,orchestration,evaluator_registry}.py`,
  `src/hayes_verify/pilots/github_collectors.py`
- `tests/test_contracts.py`, `tests/test_github_api_invocation.py`
- `schemas/aa4_release_approver_authority.schema.json`

### Secondary (MEDIUM confidence)

- None required — every claim in this document was verified locally or read from a repository
  file. No WebSearch or external documentation lookup was necessary, because the phase adds no
  dependency and uses only stdlib and already-present tooling.

### Tertiary (LOW confidence)

- None.

## Metadata

**Confidence breakdown:**
- Standard stack: **HIGH** — zero new packages; every tool's presence and version measured locally
- Architecture: **HIGH** — module placement, Protocol seams, and constant idioms grounded in the
  actual tree; the `__init__.py`-transitivity argument was measured, not assumed
- Import-graph assertion: **HIGH** — recommended approach and both rejected alternatives were
  executed against seven purpose-built fixtures and five real modules
- Canary mechanics: **HIGH** — all ten capture cases executed
- Schema design: **HIGH** — `check_schema` plus seven positive/negative validations executed
- Permission algebra: **HIGH** — six cases executed
- Provider contract shapes (A1, A2): **MEDIUM** — deliberately not verified against live GitHub
  docs, since live API mechanics are out of scope for this phase
- D-16 reason-vocabulary reconciliation (A6): **MEDIUM** — an interpretation of a locked decision;
  flagged as Open Question 1

**Research date:** 2026-08-27
**Valid until:** 2026-09-26 (30 days — stable domain; the only fast-moving element is ruff's
default rule selection, which changed recently and is unpinned by `ruff>=0.12,<1`. Re-check
`ruff check --show-settings` if lint behaviour surprises)
