# Requirements: Hayes Verify — AA4 D8 Implementation & Readiness

**Defined:** 2026-08-27
**Milestone:** v1.0 Complete AA4 work — D8 implementation & readiness
**Core Value:** A missing target identity, reviewer authority, evidence, runtime binding, or execution authorization must always produce a governed stop — never an inferred PASS or FAIL.

> **Standing constraint on every requirement below.** All four modules are
> static-only until implementation review and corrected readiness complete.
> Nothing here authorizes execution, live evidence acquisition, result
> persistence, assessment, GitHub App use against Bluto, workflow dispatch,
> push, merge, or binding activation. "Operator can X" throughout means the
> capability exists and is exercised against fixtures — not that X is run live.

## v1 Requirements

### GitHub App Launcher — `aa4_github_app_launcher.py`

- [x] **LAUNCH-01**: Operator can construct a GitHub App client bound to App `4738698` and installation `157004879` without any private-key material read from, or written to, the repository
- [x] **LAUNCH-02**: Launcher resolves App credentials only through the approved secure-edit helper path, and never logs, echoes, or persists the secret value
- [x] **LAUNCH-03**: Launcher declares its required read-only permission set (`metadata`, `contents`, `actions`, `administration`, `security_events`) and refuses to proceed on any deviation from it — shortfall (a required permission absent), over-grant (a permission granted outside the required set), level escalation (a required permission granted above its required level), or an unrecognized permission level. Each class is refused under its own reason code and is never collapsed into shortfall. *Amended 2026-08-28 under the developer's D-10 ruling recorded in `phases/01-github-app-launcher/01-06-SUMMARY.md` § Point 8: the module's refusal of the latter three classes is ratified as intentional strictness, and this text is corrected to describe the module rather than the module narrowed to match the text. Original wording required refusing shortfall only.*
- [x] **LAUNCH-04**: Launcher refuses to proceed when installation scope is not selected-repository limited to `REPO-001`
- [x] **LAUNCH-05**: Launcher issues no token and performs no network call in static mode
- [x] **LAUNCH-06**: Launcher emits a governed BLOCKED state with a named reason when credential provisioning fails (including DPAPI `0x8009000B`), rather than falling back to an unauthenticated client

### CTRL-039 Live Runtime — `aa4_live_runtime.py`

- [x] **RUNTIME-01**: Operator can produce a frozen local binding object capturing the AA4 target tuple — `REPO-001`, `OscarMackJr/bluto`, `7d3e12a2f7804041efd2840268f4d3d46f4266f9`, `CONTROLLED_NON_PRODUCTION`
- [x] **RUNTIME-02**: Runtime exposes a live environment source for CTRL-039 that is separately identified from, and never conflated with, the frozen binding object
- [x] **RUNTIME-03**: Runtime reconstructs the target tuple from committed Git objects rather than accepting it from a narrative document or caller parameter
- [x] **RUNTIME-04**: Runtime rejects any target revision that does not match the frozen binding, with a governed stop naming the mismatch
- [x] **RUNTIME-05**: Runtime operates within the collector's GET-only constraint and rejects any non-GET evidence request
- [x] **RUNTIME-06**: Runtime records the CTRL-039 reviewer (`jo2082`) as distinct from the operator and blocks when the two resolve to the same identity

### Real Evidence Acquisition — `aa4_real_evidence.py`

- [x] **EVIDENCE-01**: Operator can acquire evidence through a single governed surface that stamps provenance on every record
- [x] **EVIDENCE-02**: Evidence surface refuses to run without an active, unexpired, attributable one-run authorization
- [x] **EVIDENCE-03**: Evidence surface returns a governed BLOCKED result when authorization is absent or expired — never an inferred PASS or FAIL
- [x] **EVIDENCE-04**: Evidence records are schema-conformant and validate against the existing contracts layer
- [x] **EVIDENCE-05**: Evidence surface never promotes evidence into the EMS authoritative set, per the `AUTHORITY.md` boundary
- [x] **EVIDENCE-06**: In static mode the surface produces evidence only from fixtures and cannot reach the network

### Run Orchestration — `aa4_run_orchestration.py`

- [x] **ORCH-01**: Operator can seal a complete blocked run — a run ending `EXECUTION_BLOCKED` persists as a complete, schema-conformant record rather than failing to persist
- [x] **ORCH-02**: A sealed record keeps coverage/execution state distinct from assessment result status
- [x] **ORCH-03**: A sealed record carries the authorization identifier, its window, and whether it was consumed
- [x] **ORCH-04**: Orchestration emits no aggregate PASS when any required underlying result is `UNRESOLVED` or `EXECUTION_BLOCKED`
- [x] **ORCH-05**: Orchestration refuses to reuse an expired authorization (such as `AA4-BLUTO-ONE-RUN-002`) and names expiry as the block reason
- [x] **ORCH-06**: A run stopping at any gate leaves an auditable trail naming the gate and the unmet prerequisite

### Fixture Tests

- [x] **TEST-01**: Each of the four modules has a fixture test suite that passes offline with no network access
- [x] **TEST-02**: Fixture tests cover the governed-stop path for every fail-closed condition, not only the success path
- [x] **TEST-03**: Test fixtures contain no real credentials, tokens, or private-key material
- [x] **TEST-04**: The suite runs under the project's existing pytest and ruff configuration

### D8 Gate Closure

- [x] **GATE-01**: Reviewer can read an implementation review record covering all four modules against the approved scope
- [x] **GATE-02**: Implementation review confirms no module exceeds the approved static-only scope
- [x] **GATE-03**: Corrected readiness declaration reflects actual implemented capability, marking each prior D8 gap closed or explicitly still open
- [x] **GATE-04**: D8 closure record restates the authorization ledger unchanged — AA4 executions `0`, run `002` unused and expired
- [x] **GATE-05**: D8 closure record identifies exactly what a subsequent one-run request would require, without requesting or issuing it

## v2 Requirements

Deferred. Tracked but not in this roadmap.

### D9 Request Package

- **D9-01**: Operator can assemble the artifact set a fresh one-run authorization request requires
- **D9-02**: Request package binds to a reconstructed, verified target tuple at request time
- **D9-03**: Package submission remains a human governance action, never an automated one

### Portfolio Convergence

- **PORT-01**: Read-only federated assurance layer across AA4, Ruby, and C++
- **PORT-02**: Layer preserves each stream's immutable target, authorization, reviewer, evidence, and certification
- **PORT-03**: Layer references stream evidence and approvals rather than creating them
- **PORT-04**: Technical coverage matrix and executive certification behind a distinct portfolio certification gate

## Out of Scope

| Feature | Reason |
|---------|--------|
| Executing a live run against Bluto | `AA4-BLUTO-ONE-RUN-002` expired unused and cannot be reused; a fresh attributable authorization is required and does not exist |
| Issuing, requesting, or consuming an execution authorization | Authority is granted by a human through governance, never by this milestone |
| Live evidence acquisition, result persistence, or assessment | Gated behind the same absent authorization |
| Workflow dispatch, push, merge, binding activation | Prohibited by the handoff, including "merely to test the migrated environment" |
| Extending the collector beyond GET | D8 records GET-only as a constraint to design within, not a gap to close |
| Repairing the DPAPI secure-edit helper in code | Environment provisioning handled through the helper's approved setup path; fixing it in code risks mishandling protected material |
| Selecting or replacing the AA4 target revision | The tuple is immutable and reconstructed from Git objects, never chosen |
| Substituting Ruby or C++ authority for AA4 authority | Hard boundary — a CPP3 or RB-6G18 result is not AA4 authority |
| Reworking closed Ruby (RB-6G18) or C++ (CPP3) streams | Certified closed; historical accounting stays intact |
| Wave 2D evaluator registry changes | Unrelated pre-existing workstream sharing this worktree; must be preserved untouched |
| Modifying the protected CPP3 human-response document | Preserve byte-for-byte, LF endings included, unless its owner directs otherwise |

## Traceability

| Requirement | Phase | Status |
|-------------|-------|--------|
| LAUNCH-01 | Phase 1 | Complete |
| LAUNCH-02 | Phase 1 | Complete |
| LAUNCH-03 | Phase 1 | Complete |
| LAUNCH-04 | Phase 1 | Complete |
| LAUNCH-05 | Phase 1 | Complete |
| LAUNCH-06 | Phase 1 | Complete |
| RUNTIME-01 | Phase 2 | Complete |
| RUNTIME-02 | Phase 2 | Complete |
| RUNTIME-03 | Phase 2 | Complete |
| RUNTIME-04 | Phase 2 | Complete |
| RUNTIME-05 | Phase 2 | Complete |
| RUNTIME-06 | Phase 2 | Complete |
| EVIDENCE-01 | Phase 3 | Complete |
| EVIDENCE-02 | Phase 3 | Complete |
| EVIDENCE-03 | Phase 3 | Complete |
| EVIDENCE-04 | Phase 3 | Complete |
| EVIDENCE-05 | Phase 3 | Complete |
| EVIDENCE-06 | Phase 3 | Complete |
| ORCH-01 | Phase 4 | Complete |
| ORCH-02 | Phase 4 | Complete |
| ORCH-03 | Phase 4 | Complete |
| ORCH-04 | Phase 4 | Complete |
| ORCH-05 | Phase 4 | Complete |
| ORCH-06 | Phase 4 | Complete |
| TEST-01 | Phase 5 | Complete |
| TEST-02 | Phase 5 | Complete |
| TEST-03 | Phase 5 | Complete |
| TEST-04 | Phase 5 | Complete |
| GATE-01 | Phase 6 | Complete |
| GATE-02 | Phase 6 | Complete |
| GATE-03 | Phase 6 | Complete |
| GATE-04 | Phase 6 | Complete |
| GATE-05 | Phase 6 | Complete |

**Coverage:**
- v1 requirements: 33 total (corrected from the prior "31 total" placeholder — the enumerated v1 list above contains 33 discrete requirement IDs: 6 LAUNCH + 6 RUNTIME + 6 EVIDENCE + 6 ORCH + 4 TEST + 5 GATE)
- Mapped to phases: 33
- Unmapped: 0 ✓

---
*Requirements defined: 2026-08-27*
*Last updated: 2026-08-27 after roadmap creation (Phases 1-6, 100% v1 coverage)*
