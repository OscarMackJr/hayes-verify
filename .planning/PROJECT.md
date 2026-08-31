# Hayes Verify — AA4 Controlled Live-Repository Assessment

## What This Is

Hayes Verify is an evidence collection and evaluation engine for controlled,
authority-first repository assurance. AA4 is its controlled live-repository
demonstration workstream: assessing `OscarMackJr/bluto` at an immutable revision
under `CONTROLLED_NON_PRODUCTION` scope, using a scoped GitHub App and a
governed, fail-closed evidence path. It is for the operator and reviewer running
EMS-governed assurance work, where every result must be traceable to an
attributable authorization.

## Core Value

A missing target identity, reviewer authority, evidence, runtime binding, or
execution authorization must always produce a **governed stop** — never an
inferred PASS or FAIL.

## Current Milestone: v1.0 Complete AA4 work — D8 implementation & readiness

**Goal:** Build the approved static-only AA4 implementation scope and close the
D8 capability/readiness gate, so a fresh attributable one-run authorization
becomes requestable.

**Target features:**
- `aa4_github_app_launcher.py` — dedicated GitHub App launcher for the scoped installation
- `aa4_live_runtime.py` — CTRL-039 live environment source plus a frozen local binding object
- `aa4_real_evidence.py` — real-evidence acquisition surface, static/fixture-driven
- `aa4_run_orchestration.py` — orchestration that can seal a complete blocked run
- Fixture test suites for all four modules, no network
- Implementation review and corrected readiness — the D8 gate itself

## Requirements

### Validated

<!-- Shipped and confirmed valuable. -->

- ✓ CTRL-039 distinct-reviewer gate closed — `jo2082` provisioned and approved AA4 PRs #38–#45
- ✓ Client binding, readiness, D6/D7 templates, D8 capability reconciliation, recovery contract, and implementation-scope correction merged (PRs #38–#45)
- ✓ Evaluator/collector engine, contracts, provenance, and Wave 2D evaluator registry (pre-existing, unrelated to AA4 scope)

### Active

<!-- Current scope. Building toward these. See REQUIREMENTS.md for REQ-IDs. -->

- [ ] Dedicated GitHub App launcher for App `4738698` / installation `157004879`
- [ ] CTRL-039 live environment source and frozen local binding object
- [ ] Real-evidence acquisition surface within the GET-only collector constraint
- [ ] Run orchestration able to seal a complete blocked run
- [ ] Fixture tests for every new module
- [ ] Implementation review and corrected readiness closing D8

### Out of Scope

<!-- Explicit boundaries. Includes reasoning to prevent re-adding. -->

- **Any live run execution against Bluto** — `AA4-BLUTO-ONE-RUN-002` expired unused and cannot be reused; a fresh attributable one-run authorization is required and does not exist
- **Issuing, requesting, or consuming an execution authorization** — authority is granted by a human through governance, never by this milestone
- **Live evidence acquisition, result persistence, or assessment** — gated behind the same absent authorization
- **Workflow dispatch, push, merge, or binding activation** — explicitly prohibited by the handoff, including "merely to test the migrated environment"
- **D9 and the one-run request package** — a downstream milestone; D8 must close first
- **DPAPI secure-edit-helper repair (`0x8009000B` / `NTE_BAD_KEY_STATE`)** — an environment provisioning prerequisite handled through the helper's approved setup path, not a code deliverable; no DPAPI key copying or profile-protection deletion
- **Target revision selection or replacement** — the target tuple is immutable and reconstructed from Git objects, never chosen
- **Ruby (RB-6G18) and C++ (CPP3) work** — closed streams; their authority is not AA4 authority
- **Portfolio convergence layer** — planned for after D9, read-only and fail-closed, not active authority
- **Wave 2D evaluator registry work** — unrelated pre-existing workstream in this same worktree

## Context

**Repository state.** This workspace (`C:\temp\standars\hayes-verify`) is the
primary local workspace. It carries substantial pre-existing, unrelated Wave 2D
evaluator-registry changes and many untracked files. Per the migration handoff,
these are user work and must be preserved — never cleaned, reset, stashed, or
bulk-formatted. AA4 planning artifacts live on a dedicated branch
(`planning/aa4-d8-milestone`) so they do not mix into the Wave 2D branch.

**Existing engine.** `src/hayes_verify/` provides `collectors.py`,
`contracts.py`, `evaluators.py`, `evaluator_registry.py`, `orchestration.py`,
`provenance.py`, a nine-family evaluator package, and a `pilots/` package with
GitHub collectors, evaluators, and orchestration. The four new AA4 modules build
on this, they do not replace it.

**Nothing AA4-executable exists yet.** Only
`generated/aa4/d2-reviewer-authority-preparation/` and
`schemas/aa4_release_approver_authority.schema.json` are present. All four
approved modules are unwritten — which is exactly the D8 capability gap.

**Authorization ledger, carried forward unchanged.**

| Stream | Count |
|---|---|
| AA4 executions | 0 |
| `AA4-BLUTO-ONE-RUN-002` | expired, unused |
| Ruby controlled runs | 2 |
| C++ bounded demonstration runs | 1 |

**Superseded material.** `EMS_HAYES_STATE_2026-08-25_AA4_HANDOFF.md` records AA4
as frozen at `AA4_STATE_FROZEN_PENDING_ADMINISTRATIVE_REVIEWER_PROVISIONING`.
The 2026-08-27 `handoff.md` supersedes this: the reviewer gate is closed and D8
is the current gate. Treat the older document as history.

**Non-authoritative sources.** `handoff.md`, `STATE.md`, `state_update.md`, and
`state_update_new.md` are recovery aids. Committed Git objects, approved
governance records, and live GitHub records remain authoritative. When they
conflict, prefer the authoritative object and record the discrepancy.

## Constraints

- **Authority**: No execution, evidence acquisition, result persistence, assessment, GitHub App use, workflow dispatch, push, merge, or binding activation — a fresh attributable one-run approval is required and absent
- **Scope**: Implementation is frozen to exactly four modules plus fixture tests; widening it requires a corrected implementation-scope approval
- **Static-only**: All four modules stay static/fixture-driven until implementation review and corrected readiness complete
- **Fail-closed**: Any missing prerequisite yields a governed stop with an explicit blocked state, never a default or inferred outcome
- **Collector**: The evidence collector supports GET only — the live runtime must work within that, not extend it
- **Authority boundary** (`AUTHORITY.md`): Hayes Verify may not modify EMS control applicability, accept results for EMS, promote evidence into the authoritative set, or override control definitions
- **Secrets**: No GitHub App private-key bytes, secret values, or secret paths in the repository, ever
- **Target**: `REPO-001` / `OscarMackJr/bluto` @ `7d3e12a2f7804041efd2840268f4d3d46f4266f9`, `CONTROLLED_NON_PRODUCTION` — immutable, reconstructed from Git objects rather than selected
- **App permissions**: App `4738698`, installation `157004879`, selected-repository scope, read-only `metadata`, `contents`, `actions`, `administration`, `security_events`
- **Separation of duty**: `jo2082` is the distinct CTRL-039 reviewer; the operator must not self-review, and repository admin status is not reviewer authority
- **Tech stack**: Python 3.12, pytest, ruff — matching the existing engine
- **Environment**: The secure-edit helper must be re-provisioned through its approved setup path on this machine before any secret-dependent step
- **Preservation**: Existing Wave 2D modifications and untracked files must survive this milestone untouched

## Key Decisions

| Decision | Rationale | Outcome |
|----------|-----------|---------|
| Milestone stops at the D8 gate | Everything past D8 needs an authorization that does not exist; planning past it would imply authority | — Pending |
| All four modules static-only until review | The approved implementation scope says so explicitly; live behavior before review would bypass the readiness gate | — Pending |
| DPAPI helper treated as environment prerequisite, not a deliverable | It is a machine-provisioning problem; fixing it in code risks exporting or mishandling protected material | — Pending |
| Planning artifacts on a separate branch | The Wave 2D branch carries unrelated dirty work the handoff requires preserving | — Pending |
| 2026-08-27 `handoff.md` supersedes the 2026-08-25 handoff | The reviewer gate it describes as blocked has since closed with `jo2082` approving PRs #38–#45 | — Pending |
| Bootstrapped as v1.0 rather than continuing a prior milestone | No `.planning/` existed; prior AA4/Ruby/CPP3 history is recorded as Context, not as completed GSD milestones | — Pending |
| Code review runs after verification, not before | Phases 2 and 3 both had review find critical defects in code that had already passed verification — the two gates ask different questions, verification with well-formed inputs and review with malformed ones | Validated in Phase 3: review found 3 criticals post-verification, incl. a corrupted evidence fixture yielding `READY_STATIC`/all-`PASS` |
| A regression test must be observed failing against the pre-fix defect | A test never seen to fail proves nothing; this is the same class as a mitigation naming a gate that was never written | Validated in Phase 3: 03-06 found one of its own tests vacuous this way, and 03-07's gate file was proven by 9 neutralise-and-restore demonstrations |

## Evolution

This document evolves at phase transitions and milestone boundaries.

**After each phase transition** (via `/gsd-transition`):
1. Requirements invalidated? → Move to Out of Scope with reason
2. Requirements validated? → Move to Validated with phase reference
3. New requirements emerged? → Add to Active
4. Decisions to log? → Add to Key Decisions
5. "What This Is" still accurate? → Update if drifted

**After each milestone** (via `/gsd:complete-milestone`):
1. Full review of all sections
2. Core Value check — still the right priority?
3. Audit Out of Scope — reasons still valid?
4. Update Context with current state

---
*Last updated: 2026-08-31 after Phase 5 (fixture-test-suite-static-verification) completed — TEST-01..TEST-04 validated; 4/4 criteria verified across 17 plans and three gap-closure rounds; suite 711 passed offline, identical under `-p tests.aa4_suite_netblock`. Phases 1–5 of 6 complete; only Phase 6 (D8 gate closure) remains. Two blocking human rulings stand NOT PERFORMED and deferred to Phase 6 GATE-02: D4-15 (scope) and D5-13 (reason-code vocabulary completeness).*
