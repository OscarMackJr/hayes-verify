# Phase 1: GitHub App Launcher - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md — this log preserves the alternatives considered.

**Date:** 2026-08-27
**Phase:** 1-GitHub App Launcher
**Areas discussed:** Client object shape, Permission/scope input, Credential contract, BLOCKED result shape

---

## Area selection

| Option | Description | Selected |
|--------|-------------|----------|
| Client object shape | What "construct a client" returns given the engine uses the `gh` CLI and has no GitHub SDK; how zero-network is structurally guaranteed | ✓ |
| Permission/scope input | Where the installation's actual granted permissions and repo-selection state come from with no network call | ✓ |
| Credential contract | How the secure-edit helper path is reached so the secret never surfaces; how DPAPI `0x8009000B` is simulated | ✓ |
| BLOCKED result shape | Dict vs exception; reason-code taxonomy; whether a JSON schema goes in `schemas/` | ✓ |

**User's choice:** All four areas.
**Notes:** Scout findings framed the options — the engine reaches GitHub via `gh` CLI subprocess only, uses plain dicts + JSON schemas, and has an existing `monkeypatch(subprocess.run)` no-network test idiom. Nothing AA4-executable exists yet.

---

## Client object shape

### Q1 — What should the launcher's construction function return in static mode?

| Option | Description | Selected |
|--------|-------------|----------|
| Frozen binding descriptor | Plain schema-validated dict; no live client, no new dependencies; makes "zero network" trivially provable | ✓ |
| Lazy client factory | Descriptor plus a zero-arg callable that would build a live client, raising BLOCKED in static mode | |
| Real App client object | Adds PyJWT + httpx (or PyGithub); introduces JWT signing and key handling — tension with LAUNCH-01 | |

**User's choice:** Frozen binding descriptor.
**Notes:** Avoids new dependencies and any private-key handling code in the repo.

### Q2 — How should zero network calls (LAUNCH-05) be structurally guaranteed?

| Option | Description | Selected |
|--------|-------------|----------|
| No network code at all | Module imports nothing network-capable; test asserts the import graph. Proof by absence | ✓ |
| Guard + no network code | Same, plus an explicit `mode` parameter returning BLOCKED for any non-static value | |
| Runtime network sentinel | Call-time guard that raises on socket/subprocess attempts; runtime-only, doesn't aid inspection | |

**User's choice:** No network code at all.
**Notes:** Absence over guard. Later forced the provenance decision (see BLOCKED result shape Q5) because the ban includes `subprocess`.

### Q3 — Where do the App identity constants live, and can a caller override?

| Option | Description | Selected |
|--------|-------------|----------|
| Frozen module constants, no override | No `app_id`/`installation_id` parameter exists at all — nothing to pass wrong | ✓ |
| Constants + validated params | Caller may pass values; mismatch returns a governed BLOCKED naming it (a 5th reason code) | |
| Config file | Read from committed JSON/TOML; flexible but the binding becomes editable data rather than code | |

**User's choice:** Frozen module constants, no override.
**Notes:** Mirrors the immutable treatment of the AA4 target tuple. Declined the extra symmetry with Phase 2's mismatch stop in favour of removing the parameter entirely.

### Q4 — What does a SUCCESS descriptor mean; should a non-blocked outcome exist?

| Option | Description | Selected |
|--------|-------------|----------|
| READY_STATIC verdict | Named non-blocked state: binding constructible, preconditions verified, under static mode. Not an authorization to connect | ✓ |
| Only blocked or descriptor | No named success state; success inferred from absence of a block | |
| Always blocked in static mode | Every call returns BLOCKED; descriptor carried as metadata | |

**User's choice:** READY_STATIC verdict.
**Notes:** Gives Phase 6's readiness record a state name to cite rather than an inference.

---

## Permission/scope input

### Q1 — Where does the launcher get actual granted permissions and repo-selection state, with zero network?

| Option | Description | Selected |
|--------|-------------|----------|
| Injected provider callable | An `installation_state_provider` Protocol; fixtures pass a stub, no live provider written this milestone | ✓ |
| Caller-supplied dict | Plain `installation_state: dict` parameter; simplest, but no named seam and grant provenance unrecorded | |
| Committed manifest file | JSON manifest under `generated/aa4/` or `schemas/`; durable record but can drift from the live installation | |

**User's choice:** Injected provider callable.
**Notes:** Consistent with "no network code at all" — the module stays pure and the seam is explicit for Phase 3.

### Q2 — What if the provider reports MORE than the five declared permissions?

| Option | Description | Selected |
|--------|-------------|----------|
| Block on over-grant too | Any deviation from the exact declared set blocks — extras, unknown keys, write-level where read-only declared | ✓ |
| Block only on shortfall | Literal LAUNCH-03 reading; extras recorded as an observation but non-blocking | |
| Shortfall blocks, over-grant warns | Middle path; introduces a third outcome class | |

**User's choice:** Block on over-grant too.
**Notes:** ⚠ Deliberately stricter than LAUNCH-03's literal wording. Flagged in CONTEXT.md (D-10) so Phase 6's implementation review records it as intentional strictness, not scope drift. No new capability is added — an existing refusal is widened.

### Q3 — What if the provider itself fails, returns None, or returns malformed state?

| Option | Description | Selected |
|--------|-------------|----------|
| Distinct blocked reason | Own named reason, separate from shortfall/scope; provider exceptions caught and converted, never propagated | ✓ |
| Reuse shortfall reason | Fewer codes, but conflates "under-granted" with "couldn't look" | |
| Let it propagate | Exceptions bubble up; honest about programmer error but produces no auditable named reason | |

**User's choice:** Distinct blocked reason.
**Notes:** Directly serves the core value — "we couldn't verify" must never be recorded as "it verified."

### Q4 — When several checks fail at once, what is reported?

| Option | Description | Selected |
|--------|-------------|----------|
| Evaluate all, report all | Run every check; one BLOCKED result carrying all named reasons plus a designated primary | ✓ |
| First failure wins | Short-circuit in fixed order; simplest but hides concurrent problems | |
| Ordered, first blocks + rest recorded | Short-circuit but record which checks went unevaluated | |

**User's choice:** Evaluate all, report all.
**Notes:** Also makes ORCH-06's auditable-trail requirement easier for Phase 4 to satisfy.

---

## Credential contract

### Q1 — How does the launcher interact with the secure-edit helper (LAUNCH-02)?

| Option | Description | Selected |
|--------|-------------|----------|
| Availability verdict only | Provider returns available/unavailable + named failure code; never the secret value or its path | ✓ |
| Opaque handle | Provider returns a redeemable handle stored on the descriptor; nothing readable but still credential-adjacent | |
| Direct helper subprocess | Launcher shells out to the helper CLI; most realistic but reintroduces `subprocess` and secret-handling code | |

**User's choice:** Availability verdict only.
**Notes:** No variable in the module can hold private-key bytes — makes LAUNCH-01/02 provable by inspection.

### Q2 — How is DPAPI `0x8009000B` represented?

| Option | Description | Selected |
|--------|-------------|----------|
| Opaque failure code, passed through | Provider-supplied code string; recognized for naming only, any failure treated identically | ✓ |
| Enumerated failure taxonomy | Closed enum of provisioning failure kinds; more structured but bakes environment knowledge into the module | |
| Boolean + free-text detail | `available=False` plus an unstructured string; weak for an audit record | |

**User's choice:** Opaque failure code, passed through.
**Notes:** Keeps Windows/DPAPI specifics out of the module; fixtures inject `0x8009000B` for LAUNCH-06.

### Q3 — How do we prove nothing logs, echoes, or persists the secret?

| Option | Description | Selected |
|--------|-------------|----------|
| Structural + canary test | No logging import and no file-write call (asserted), plus a sentinel injected through every seam and asserted absent from returns, stdout/stderr, and caplog | ✓ |
| Canary test only | Tests the behavior directly but a later refactor could add logging the sentinel doesn't reach | |
| Structural assertion only | Cheap; proves the shape of the code rather than the behavior | |

**User's choice:** Structural + canary test.
**Notes:** Two independent proofs of the same negative.

### Q4 — Is credential availability checked in static mode, or deferred?

| Option | Description | Selected |
|--------|-------------|----------|
| Always check | One of four checks on every call, contributing to the all-reasons BLOCKED list | ✓ |
| Optional provider, unknown if absent | Flexible, but introduces a third state readable as "fine" | |
| Deferred to live path | Cleanest separation, but LAUNCH-06 would have no home in Phase 1 | |

**User's choice:** Always check.
**Notes:** Means READY_STATIC genuinely implies credential provisioning succeeded.

---

## BLOCKED result shape

### Q1 — Return a governed result, or raise a typed exception?

| Option | Description | Selected |
|--------|-------------|----------|
| Always return a dict | Both states share one dict envelope with a `state` field; never raises for governance conditions | ✓ |
| Return dict, raise on programmer error | Governance outcomes are dicts, genuine bugs raise; requires drawing that line across four modules | |
| Typed GovernedStop exception | Hard to ignore, but not persistable as-is and Phase 4 would catch-and-convert | |

**User's choice:** Always return a dict.
**Notes:** Matches the engine's dict-everywhere style and keeps blocked states first-class persistable records for Phase 4's sealing.

### Q2 — How are blocked reason codes named and defined?

| Option | Description | Selected |
|--------|-------------|----------|
| Module-prefixed frozen constants | Each module owns its codes as `LAUNCH_*` frozen constants; no registry to sync, origin obvious in a sealed record | ✓ |
| Shared AA4 reason registry | One central enumeration across all four modules; guarantees uniqueness but creates a coupling point | |
| Free-form strings | Flexible and readable, but "named reason" becomes unenforceable and tests assert prose | |

**User's choice:** Module-prefixed frozen constants.
**Notes:** Phases 2–4 follow the same convention with their own prefixes. The rejected registry is noted in CONTEXT.md deferred ideas as the fallback if Phase 6 finds the codes hard to audit as a set.

### Q3 — Does the result get its own JSON Schema in `schemas/`?

| Option | Description | Selected |
|--------|-------------|----------|
| Yes — one AA4 result schema | Single `schemas/aa4_governed_result.schema.json` shared envelope for all four modules, module payload under `detail` | ✓ |
| Yes — per-module schema | Tighter validation but four near-duplicate schemas drift and Phase 4 seals four shapes | |
| No schema yet | Plain test assertions now, schema in Phase 4; likely retrofit cost given EVIDENCE-04/ORCH-01 | |

**User's choice:** Yes — one AA4 result schema.
**Notes:** Slots into the existing `schemas/` + `tests/test_contracts.py` convention.

### Q4 — What does the result carry beyond state and reasons?

| Option | Description | Selected |
|--------|-------------|----------|
| Per-check verdict record | `checks` array with one entry per check and its verdict, plus provenance; reviewer sees what passed as well as what failed | ✓ |
| Reasons + provenance only | Leaner; passing checks implied by absence of a reason | |
| Minimal — state and reasons | Smallest surface but no timestamp or collector identity on a record Phase 4 may seal | |

**User's choice:** Per-check verdict record.
**Notes:** Directly serves ORCH-06's auditable-trail requirement.

### Q5 — Reconciling provenance with the no-`subprocess` decision

Surfaced during discussion: `provenance.build_provenance()` shells out via `subprocess` to run `git rev-parse HEAD` (`src/hayes_verify/provenance.py:9`), colliding with the Client-shape Q2 decision.

| Option | Description | Selected |
|--------|-------------|----------|
| Inject provenance too | A third injected seam; module keeps zero `subprocess` imports and the structural test stays absolute | ✓ |
| Narrow the ban to network | Allow the `provenance` import since git is local-only; test forbids network modules instead. Weakens the at-a-glance "no subprocess" claim | |
| No provenance in the launcher | Phase 4 stamps provenance when sealing; keeps Phase 1 pure but leaves the result untimestamped | |

**User's choice:** Inject provenance too.
**Notes:** Consistent with the two seams already chosen. The launcher must not import `hayes_verify.provenance`; its output shape is still the reference for the injected dict.

---

## Claude's Discretion

The user did not select "You decide" on any question. The following were simply not raised and are left open in CONTEXT.md, bounded by the decisions above:

- Module file placement (flat `src/hayes_verify/aa4_github_app_launcher.py` vs a new `aa4/` package) — the filename itself is fixed by the approved implementation scope
- Whether a `mode` parameter exists and what values it accepts
- Exact envelope field names; whether a reason entry is a bare string or a structured object
- Protocol signatures for the three provider seams
- Test file naming and split

## Deferred Ideas

- Live `installation_state_provider` implementation — needs network and an authorized path; post-D9
- Live `credential_provider` implementation — blocked by the same absent authorization; DPAPI helper repair explicitly out of scope
- Live client construction with JWT signing and token issuance — would need PyJWT/httpx and private-key handling; deliberately not scaffolded
- Shared AA4 reason-code registry across all four modules — considered and rejected; a generated index is the cheaper fix if auditing the codes as a set proves hard at D8
- Sibling per-module result schemas — rejected in favour of one shared envelope; revisit only if a later module cannot fit it

*No scope creep occurred during this discussion — every area stayed inside the LAUNCH-01..06 boundary.*
