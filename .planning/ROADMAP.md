# Roadmap: Hayes Verify — AA4 Controlled Live-Repository Assessment

## Milestones

- ✅ **v1.0 — AA4 D8 Implementation & Readiness** — Phases 1–6 (shipped 2026-09-01)
- ✅ **v2.0 — Portfolio Convergence** — Phases 7–9 (shipped 2026-09-03)
- ✅ **v2.1 — Maintenance/Cleanup** — Phases 10–14 (shipped 2026-09-09)
- ✅ **v3.0 — DEMO-0: Current Authority and Supported-Control Reconciliation** — Phases 15–19 (shipped 2026-09-15)
- ✅ **v4.0 — DEMO-1A: External Repository Assessment MVP, Build & Certification** — Phases 20–27 (shipped 2026-09-27)
- ✅ **v4.1 — DEMO-1B: One-Run Acceptance** — Phases 28–32 (shipped 2026-10-03)
- ✅ **v5.0 — DEMO-2+3: Reusable Acquisition and Supported Control Execution** — Phases 33–39 (shipped 2026-10-13)
- ✅ **v6.0 — DEMO-4: Generalized Assessment Run Service** — Phases 40–46 (shipped 2026-11-04)
- ✅ **v6.1 — DEMO-4 Hardening** — Phases 47–51 (shipped 2026-11-16)
- ✅ **v6.2 — DEMO-4 Debt Closure** — Phases 52–55 (shipped 2026-11-19)
- ✅ **v6.3 — DEMO-4 Record Closure** — Phases 56–58 (shipped 2026-11-20)
- ✅ **v6.4 — EMS 2.0.3 Decision Reader** — Phases 59–61 (shipped 2026-11-22)
- ✅ **v6.5 — EMS 2.0.3 Wiring** — Phases 62–64 (shipped 2026-11-26)
- ✅ **v6.6 — EMS 2.0.3 Live Demo Readiness** — Phases 65–69 (shipped 2026-12-04)
- ✅ **v6.7 — RiskMVP One Live Run** — Phases 70–74 (shipped 2026-12-06)
- ✅ **v7.0 — DEMO-5 Report Contract** — Phases 75–78 (shipped 2026-12-08)
- ✅ **v7.1 — Post-Demo Cleanup** — Phases 79–83 (shipped 2026-12-12)
- ✅ **v7.2 — Carried-Debt Cleanup** — Phases 84–86 (shipped 2026-12-16)
- ✅ **v8.0 — DEMO-6 Review Console** — Phases 87–92 (shipped 2026-12-19)

Full detail: [`milestones/v1.0-ROADMAP.md`](./milestones/v1.0-ROADMAP.md) ·
[`milestones/v2.0-ROADMAP.md`](./milestones/v2.0-ROADMAP.md) ·
[`milestones/v2.1-ROADMAP.md`](./milestones/v2.1-ROADMAP.md)
Requirements: [`milestones/v1.0-REQUIREMENTS.md`](./milestones/v1.0-REQUIREMENTS.md) ·
[`milestones/v2.0-REQUIREMENTS.md`](./milestones/v2.0-REQUIREMENTS.md) ·
[`milestones/v2.1-REQUIREMENTS.md`](./milestones/v2.1-REQUIREMENTS.md) ·
[`REQUIREMENTS.md`](./REQUIREMENTS.md) (current — v3.0)
Audits: [`milestones/v1.0-MILESTONE-AUDIT.md`](./milestones/v1.0-MILESTONE-AUDIT.md) ·
[`milestones/v2.0-MILESTONE-AUDIT.md`](./milestones/v2.0-MILESTONE-AUDIT.md) ·
[`milestones/v2.1-MILESTONE-AUDIT.md`](./milestones/v2.1-MILESTONE-AUDIT.md)

## Phases

<details>
<summary>✅ v1.0 — AA4 D8 Implementation & Readiness (Phases 1–6) — SHIPPED 2026-09-01</summary>

- [x] Phase 1: GitHub App Launcher (6/6 plans) — completed 2026-08-28
- [x] Phase 2: CTRL-039 Live Runtime & Frozen Binding (6/6 plans) — completed 2026-08-28
- [x] Phase 3: Real Evidence Acquisition (8/8 plans) — completed 2026-08-29
- [x] Phase 4: Run Orchestration (9/9 plans) — completed 2026-08-30
- [x] Phase 5: Fixture Test Suite & Static Verification (17/17 plans) — completed 2026-08-31
- [x] Phase 6: D8 Gate Closure (7/7 plans) — completed 2026-08-31

Full detail: [`milestones/v1.0-ROADMAP.md`](./milestones/v1.0-ROADMAP.md)

</details>

<details>
<summary>✅ v2.0 — Portfolio Convergence (Phases 7–9) — SHIPPED 2026-09-03</summary>

A read-only federated assurance layer across the AA4, Ruby and C++ streams, referencing each
stream's committed evidence rather than creating any. Re-sequenced ahead of D9-01..03, whose four
prerequisites are all outside this repository's power to change. All three evidence chains are in
this repository's object store — verified, not assumed.

- [x] Phase 7: Stream Evidence Readers (10/10 plans) — completed 2026-09-02
- [x] Phase 8: Identity Preservation & Non-Substitution (7/7 plans) — completed 2026-09-02
- [x] Phase 9: Coverage Matrix & Portfolio Certification Gate (7/7 plans) — completed 2026-09-03

Full detail: [`milestones/v2.0-ROADMAP.md`](./milestones/v2.0-ROADMAP.md) ·
Audit: [`milestones/v2.0-MILESTONE-AUDIT.md`](./milestones/v2.0-MILESTONE-AUDIT.md)

</details>

<details>
<summary>✅ v2.1 — Maintenance/Cleanup (Phases 10–14) — SHIPPED 2026-09-09</summary>

**Milestone Goal:** Discharge the debt v1.0 and v2.0 closed over — close the remaining fail-open
paths, make every control that *claims* to be enforced actually enforced, and give the lint and
governance gates the teeth they were assumed to have. Every requirement here discharges a specific,
already-diagnosed finding with a named file, a named line, and a written record; see
[`REQUIREMENTS.md`](./REQUIREMENTS.md).

- [x] **Phase 10: Envelope Boundary Agreement** - The coverage matrix and certification gate agree, in both directions, on what a well-formed envelope is
 (completed 2026-09-04)
 (all 10 plans executed 2026-09-04; the first verification pass returned `gaps_found`, five gap-closure
  plans 10-06..10-10 closed it, and re-verification returned `passed` at 11/11 must-haves. One
  non-blocking Warning residual is disclosed in `10-VERIFICATION.md` and `10-REVIEW-GAP-CLOSURE.md`
  as GC-WR-01.)
- [x] **Phase 11: Controls That Actually Enforce** - The two controls that claim more than they enforce (`_REASON_PREFIX_BY_STREAM`, IDENT-03's wiring) become genuinely checked, and the class gets a continuous gate (completed 2026-09-05)
- [x] **Phase 12: Lint Enforcement** - `ruff` actually enforces the declared 100-column line length, and the surfaced lines are fixed within scope (plans 12-01..12-10 executed 2026-09-06; verification `gaps_found` 3/5 -- CR-01 test fail-open, CR-02 undisclosed repo-wide scope. Gap-closure plans 12-11..12-14 planned 2026-09-06; CR-02's disposition was ruled by the developer the same day ("Disposition in writing") -- the 345 E501 violations across 137 tracked `scripts/*.py` files are recorded and pinned, not corrected, so `ruff check .` still fails. Plans 12-11..12-14 executed 2026-09-06; full suite closed at 1291 passed, 0 failed, 0 errors under a stated one-run budget extension (run 6 of 6). Re-verified 2026-09-06: CR-01 and CR-02 confirmed genuinely closed, but a code review the same session (`12-REVIEW-GAPS.md`) found five NEW blocker-class fail-opens in the same defect class inside the two files that closed them, four reproduced live against ruff 0.16.3. Second gap-closure wave, plans 12-15..12-18, planned 2026-09-06; executed 2026-09-06 -- GR-01..GR-05, GW-01 and GW-02 closed in code, each naming a confirmed-present test, and GW-03..GW-07 and GI-01..GI-06 dispositioned in writing (18-row table, `12-LINT-MEASUREMENT.md` § Gap closure round two).) (completed 2026-09-06)
- [x] **Phase 13: Governance Coverage** - Every phase carries a `SECURITY.md`, two wrong `-k` counts are corrected, v2.0 SUMMARY frontmatter names its requirements, and a prepared (never ruled) CERT-03 recommendation is re-measured (all 9 plans executed 2026-09-07; the CERT-03 checkpoint was genuinely put and RULED in plan 13-09. **Not complete.** `13-VERIFICATION.md` 2026-09-07 returned `gaps_found`, 3/4 criteria: SC2/SC3 fully verified, SC4 verified for its literal text with a disclosed warning, SC1 FAILED. `13-REVIEW.md` (commit `32bdd3ccc4`) found 6 CRITICAL fail-opens in the two gate files the phase shipped to make GOV-01 and GOV-04 durable; three were independently re-executed and are still live at HEAD, and no closure document cites the review at all. Plans `13-10`..`13-14` executed gap closure on that precedent: all six CRITICALs are closed in code, each with a control observed RED against the unrepaired predicate first, and `13-REVIEW-DISPOSITIONS.md` dispositions all twenty-three findings.)
- [x] **Phase 13.1: Anchor Durability** - the two floating evidence commits are made durable under a dated developer authorisation, and the seven tests that pinned the pre-authorisation world are strengthened to pin the new one (both plans executed 2026-09-07). **Traced to a decision, not to a requirement** -- this phase carries no REQ-ID by deliberate choice; see its details section for why, and `.planning/phases/13.1-anchor-durability/13.1-D7-02-SUPERSESSION-RECORD.md` for the authorisation itself. Recorded retroactively 2026-09-09, after the v2.1 milestone audit found the phase had executed with no ROADMAP entry at all.
- [x] **Phase 14: v1.0 Debt Triage** - v1.0's 10 remaining `tech_debt` items are re-derived against the live tree and each discharged or honestly re-dispositioned (all 7 plans executed 2026-09-08; `14-DEBT-CLOSURE.md`, as amended by plan `14-11` in this gap closure, records 8 `discharged`, 2 `accept`, 9 `already-closed-deliberately`, and 0 outstanding -- V1-12 was discharged by plan `14-08` in this gap closure, pinned among its three discharging tests by `tests/test_aa4_evidence_contract.py::test_validate_evidence_record_raises_only_where_the_frozen_schema_says_so`. Phase completion is `/gsd:verify-work`'s call, not self-certified here.) **Ticked 2026-09-09**: `14-VERIFICATION.md` (re-verification over the post-`14-14` tree) records `status: passed`, 10/10 must-haves, superseding the `gaps_found` 8/10 pass that was 11 commits stale. GE-01 and GE-02 were both reproduced closed against the live modules by re-driving their original failure shapes, not by re-running green suites. The note above naming `/gsd:verify-work` is imprecise and left as written: that command is conversational UAT and writes `14-UAT.md`; the goal-backward report this tick rests on comes from the `gsd-verifier` agent.

Full detail: [`milestones/v2.1-ROADMAP.md`](./milestones/v2.1-ROADMAP.md) ·
Audit: [`milestones/v2.1-MILESTONE-AUDIT.md`](./milestones/v2.1-MILESTONE-AUDIT.md)

</details>

### ✅ v3.0 — DEMO-0: Current Authority and Supported-Control Reconciliation (Phases 15–19, shipped 2026-09-15)

**Milestone Goal:** Determine exactly what the current EMS and Hayes-Verify sources actually support
for a future user-facing external-codebase demo — an exact, defensible capability ledger — and stop
at the human review gate, recorded as reached and not performed:
`NEXT_GATE = HUMAN_DEMO_0_RECONCILIATION_REVIEW`. Governing spec `EMS-HAYES-DEMO-0-SPEC-1.0.0`;
requirements at [`REQUIREMENTS.md`](./REQUIREMENTS.md). `DEMO_0_STATUS = BLOCKED` with an exact
`BLOCKING_REASON` is a legitimate, successful terminal outcome — this milestone does not presume
`READY_FOR_SPECIFICATION`.

- [x] **Phase 15: Authority Resolution & Discovery** - Both repository identities resolved exactly
  from Git, published/candidate/activated authority distinguished everywhere, the 80-control
  population gate fails closed on every malformed shape, and current Hayes components discovered by
  path rather than assumed
- [x] **Phase 16: Control Support Matrix** - Exactly one row per EMS control, all nineteen fields, (completed 2026-09-11)
  classified against the nine-state vocabulary, `demo_eligible` gated on all ten conditions as an
  output never a target, and the published/candidate Hayes split reconciled in both directions
- [x] **Phase 17: Execution Path & External Target Reconciliation** - The generic CLI's
  demo-readiness reconciled from cited evidence without rewriting it, and the external-target
  eligibility criteria written down without authorizing any target
- [x] **Phase 18: AA4 Reuse & Runtime Gap Classification** - All fourteen AA4 components classified
  against the six-state reuse vocabulary and the three named runtime gaps statused from current
  evidence, with no correction implemented
- [x] **Phase 19: Outputs, Tooling Guarantees & the Terminal Gate** - The four required artifacts
  populated from measured values, the reconciliation tooling proven deterministic and fail-closed,
  and the terminal state recorded honestly at the human review gate

### ✅ v4.0 — DEMO-1A: External Repository Assessment MVP, Build & Certification (Phases 20–27, shipped 2026-09-27)

**Milestone Goal:** Build and certify, on fixtures only, the first complete and repeatable EMS/Hayes
assessment transaction for a repository outside the EMS/Hayes development and certification
baseline — target contract through EMS classification, a developer-approved supported-control
profile, fixture acquisition, deterministic evaluation, and a sealed assessment package — and stop
at the human review gate that alone can open DEMO-1B (v4.1, not opened here). Every success
criterion is checkable by fixture test, code inspection or written record (CLAUDE.md § Scope); no
live GitHub access, external target, merge, or write to `../ems` is authorized in any v4.0 phase.
Governing charter and rulings: `.planning/v4.0-MILESTONE-START-RULINGS.md`; requirements at
[`REQUIREMENTS.md`](./REQUIREMENTS.md). As in v3.0, concurrent pytest is unsafe in this tree —
`addopts = "--basetemp=.pytest-temp"` is a fixed path shared across sessions — so plans within a
phase execute in sequential waves, never parallel, the same discipline Phases 15–19 used.

- [x] **Phase 20: Read-Only Reconciliation of origin/main** - Every charter-relevant `origin/main`
  artifact is classified for reuse against the DEMO-1 charter by reading committed objects only,
  before any DEMO-1A contract is frozen
- [x] **Phase 21: Contracts & the Contracts Review Gate** - The target, profile and
  assessment-package contracts and the four hard result rules are frozen and put to the developer
  at a blocking checkpoint before any implementation phase begins
- [x] **Phase 22: EMS Classification & Applicability Resolution** - Repository classification and
  effective applicability resolve only from the developer-confirmed EMS commit, never defaulting to
  supported or not-applicable
- [x] **Phase 23: Supported-Control Profile & Its Approval Gate** - A bounded candidate profile is
  proposed, EMS-side gaps are written as requests rather than set by Hayes, and only a
  developer-approved profile can be consumed downstream
- [x] **Phase 24: Target Resolution & Fixture Acquisition** - A read-only resolver verifies fixture
  repository identity at read time, and evidence is acquired read-only with provenance recomputed
  rather than trusted, for exactly the approved profile's evidence-source classes
- [x] **Phase 25: Deterministic Collectors & Evaluators** - Collectors and evaluators run
  deterministically over the approved profile, consuming evidence only through the acquisition
  seam, fail-closed on every evidence-quality condition
- [x] **Phase 26: Assessment Package & Orchestration Entry Point** - A schema-valid assessment
  package is sealed atomically, and one stable orchestration entry point runs the transaction with
  machine-readable JSON output and proven deterministic replay
- [x] **Phase 27: Certification & the Closing Review Gate** - The DEMO-1A certification package and
  the review-gate packet are prepared, and v4.0 stops at the human review gate, reached and not
  performed until the developer rules

### ✅ v4.1 — DEMO-1B: One-Run Acceptance (Phases 28–32, shipped 2026-10-03)

**Milestone Goal:** Assess the developer-named target once, live and read-only --
`https://github.com/oscarmackjr-twg/RiskMVP` at `42aa362c76980a934fbaa470e603b48c7ef4b0b7`,
under the approved 21-control profile and all six evidence classes -- into one local,
non-promoted assessment package, and end at the DEMO-1 acceptance certification gate. Order is
fixed by developer ruling: W1 diagnosis (fixture-only, ending at a blocking gate) then live
contract/schema widening then live transport proven offline then the go/no-go blocking
checkpoint and the developer-started run then live-package replay and the DEMO-1 acceptance
blocking checkpoint. Requirements at [`REQUIREMENTS.md`](./REQUIREMENTS.md); rulings at
`.planning/v4.1-MILESTONE-START-RULINGS.md`.

- [x] **Phase 28: W1 Diagnosis & Blocking Ruling** - A fixture-only diagnosis names the exact
  applicability-refusal chain, classifies every candidate fix, pre-registers the predicted
  outcome, and stops at a blocking gate for the developer's ruling
- [x] **Phase 29: Live Contracts (Schema Widening)** - The assessment-package and
  target-contract schemas admit a closed live-source marker and the live target tuple shape,
  with fixture-only shapes unchanged
- [x] **Phase 30: Live Transport, Proven Offline** - A live, read-only GitHub REST transport
  satisfies the existing fixture-provider seams, GET-only and credential-safe by code, proven
  entirely against recorded responses
- [x] **Phase 31: One Run -- Go/No-Go Checkpoint & The Authorized Run** - A network-free
  preflight, a blocking go/no-go packet, and the developer-started single authorized run into
  one local non-promoted package
- [x] **Phase 32: DEMO-1 Acceptance Certification** - The live package replays
  byte-identically offline, the acceptance packet discloses per-state counts with no
  aggregate score, and a blocking checkpoint records the developer's own acceptance ruling

### ✅ v5.0 — DEMO-2+3: Reusable Acquisition and Supported Control Execution (Phases 33–39, shipped 2026-10-13)

**Milestone Goal:** Make the approved 21-control profile machine-evaluable end to end on fixtures,
extend the reusable acquisition to the four evidence classes v4.1 lacked (service, organizational,
application, EMS), and end at a blocking gate holding a prepared request for a new one-run
authorization. Nothing in this milestone runs live: CLAUDE.md § Scope governs unamended, and every
success criterion is checkable by fixture test, code inspection, or written record. Order is fixed by
the start rulings and the research build order: a suite-runtime phase first (Q6); then per-control
evidence design plus the W1 request, ending at a blocking developer checkpoint before any evaluator
code; then acquisition for the four classes; then collectors and evaluators; then the fixture
end-to-end package; and finally the closing gate with the run request (Q4). AA4/Bluto recovery is out
(Q1). Requirements at [`REQUIREMENTS.md`](./REQUIREMENTS.md); rulings at
`.planning/v5.0-MILESTONE-START-RULINGS.md`.

- [x] **Phase 33: Governed Suite Runtime (Sharded Full Suite)** - The full suite runs as serial shards
  from one committed manifest, each inside the 2-hour in-session limit, proven a true partition and
  equal to the unsharded baseline
- [x] **Phase 34: Per-Control Evidence Design, W1 Request & Blocking Design Ruling** - Real value shapes
  are measured, the 21-control design record and state derivation exist, the W1 request to EMS is filed
  untransmitted, and a blocking checkpoint rules the open design forks before any evaluator code
- [x] **Phase 35: Acquisition for the Four Classes** - Service, organizational, application and EMS
  evidence enter through typed, digest-bound seams proven on recorded fixtures, joined by a six-class
  orchestrator that keeps unavailable and incomplete distinct from missing
- [x] **Phase 36: Collectors & Evaluators (21 Controls)** - Every control has a collector and an
  evaluator comparing observed content to its ruled criterion, or a recorded unsupported reason, with
  degraded inputs never yielding a positive outcome
- [x] **Phase 37: Fixture End-to-End Package** - All 21 controls run through acquisition, collectors and
  evaluators into a schema-valid package that replays byte-identically and is compared with the
  pre-registered counts
- [x] **Phase 38: Closing Gate -- Run Request & Blocking Ruling** - A prepared run-authorization request
  and draft Scope amendment authorize nothing, and a blocking checkpoint records the developer's own
  ruling on them
- [x] **Phase 39: Address Tech Debt 33-38** - The debt the v5.0 milestone audit carried from Phases
  33 to 38 is closed or explicitly accepted before the milestone closes, fixtures only

### ✅ v6.0 — DEMO-4: Generalized Assessment Run Service (Phases 40–46, shipped 2026-11-04)

**Milestone Goal:** On fixtures only, turn the existing acquisition, collector, evaluator and package
primitives into one run-service transaction with a persistent, auditable run lifecycle, and end at a
blocking human gate. The service is a Python library with one `-m` command and JSON output; it opens no
listener and adds no dependency. Nothing in this milestone runs live: CLAUDE.md § Scope governs
unamended, the GATE-02 draft amendment is not appended, and every success criterion is checkable by
fixture test, code inspection, or written record. Order is fixed by the start rulings: re-sharding first
(Q1); then the contract and pure core, store and lifecycle persistence, terminal records and the entry,
idempotency and the crash matrix, and the live entry on recorded responses ("retain, then evaluate", Q9;
BLOCKED and FAILED both final, Q10); and finally the closing blocking gate (Q6). Every design fork not
ruled in the start rulings (request identity model, run-store location, state and accounting
vocabulary, consumption boundary, module names and count, how each pinned assertion is superseded) is
ruled by the developer in the phase that meets it (Q12). Requirements at
[`REQUIREMENTS.md`](./REQUIREMENTS.md); rulings at `.planning/v6.0-MILESTONE-START-RULINGS.md` and
`.planning/RESHARD-RULINGS-2026-10-13.md`.

- [x] **Phase 40: Six-Shard Governed Suite** - The full suite runs as six serial shards from one
  committed manifest built on the Phase 39 close-run timings, each measured under 3600 s, with every
  superseded pin named and ruled by the developer
- [x] **Phase 41: Run Request Contract & Pure Lifecycle Core** - A run request is a closed schema whose
  every missing field, profile mismatch and bad authorization is refused with its own reason code, and
  the lifecycle's legal transitions are a pure, total table, with no I/O and no edit to certified code
- [x] **Phase 42: Run Store & Persistent Lifecycle** - Accepted runs persist an immutable manifest and a
  hash-chained write-once event log under an explicit, protected-tree-refusing store root, and
  pre-run refusals land in a rejected-request journal
- [x] **Phase 43: Terminal Records & the Run Entry** - Every accepted run seals exactly one terminal
  record that accounts for all 21 controls, distinguishes BLOCKED from FAILED, and replays byte for byte
  through the one `-m` command
- [x] **Phase 44: Idempotency, Single Use, Resume & Crash Matrix** - A duplicate request creates nothing
  new, an authorization is consumed at most once, resume is possible only before consumption, and a
  crash at any write boundary leaves a state the next invocation handles safely
- [x] **Phase 45: Live Entry on Recorded Responses & Closing Re-measurement** - The 21-control layer is
  reachable from the transport's fetch seam through retain-then-evaluate, proven on recorded responses
  with no network reachable, and all six shards are measured again at the final build commit
- [x] **Phase 46: Closing Gate -- Review Packet & Blocking Ruling** - An agent-prepared review packet
  holds no ruling, and a blocking checkpoint records the developer's own decision on what is next

### ✅ v6.1 — DEMO-4 Hardening (Phases 47–51, shipped 2026-11-16)

**Milestone Goal:** On fixtures only, fix the debt v6.0 carried forward and nothing else: the nine
Phase 46 gate items and DEBT_ALL, the close C4 items WR41-02, WR44-03, CR45R3-W1 and W1-W3, Nyquist
validation for phases 40-46, and the three Q11 items (the 13 expected failures, the estimate-row
suffix, and ratification of the R44-95 orchestrator picks). Nothing in this milestone runs live:
CLAUDE.md § Scope governs unamended, there is no run request, CLAUDE.md is not edited, and every success
criterion is checkable by fixture test, code inspection, or written record. The phase shape is ruled
(Q10): governance records first, then the entry seal path so the crash-matrix seal call-site pin moves
once, then contract, store, terminal and retained hardening, then test governance, the expected
failures and Nyquist after the code phases, and finally a blocking gate where the developer rules on
each carried item's outcome (Q4). Every design fork is put to the developer in the phase that meets it
(Q9); a ruled fork pre-authorizes only the codes, counts and assertions its option names, and any other
change is a developer stop (Q8); each plan names the exact `src/`, `schemas/` and `tests/` paths it may
edit (Q7). Requirements at [`REQUIREMENTS.md`](./REQUIREMENTS.md); rulings at
`.planning/v6.1-MILESTONE-START-RULINGS.md` (Q1-Q11).

- [x] **Phase 47: Governance Records & Debt Closed by Record** - The v6.1 dispatch rule is recorded,
  stale and already-fixed DEBT_ALL ids are closed by cited record, and the W3 and SUMMARY metadata
  records are corrected by hand, with no code changed
- [x] **Phase 48: Entry Seal Path** - The run entry's pre-publish and seal path is made sound against
  CR45-W2, CR43-08, CR43-07, WR44-03, T-44-136 and W1 per the developer's rulings, with the crash-matrix
  seal call-site pin changed once
- [x] **Phase 49: Contract, Store, Terminal & Retained Hardening** - Request identity, store publish,
  the seal cross-check and the retained module are hardened item by item, each fixed with a named test
  or recorded, per the developer's rulings
- [x] **Phase 50: Test Governance, Expected Failures & Nyquist** - The crash-matrix governance gaps and
  shard-tool items are closed or ruled, each of the 13 expected failures is diagnosed then fixed or
  kept by ruling, and phases 40-46 are Nyquist-validated after the code has landed
- [x] **Phase 51: Closing Gate -- Review Packet, Governed Suite & Blocking Ruling** - An agent-prepared
  packet quotes every carried item's outcome, the governed six-shard suite runs at a frozen commit, and
  a blocking checkpoint records the developer's own ruling on each item

### ✅ v6.2 — DEMO-4 Debt Closure (Phases 52–55, shipped 2026-11-19)

**Milestone Goal:** On fixtures only, fix or record the debt v6.1 carried forward and nothing else:
the integration warnings WR1-WR5, Nyquist validation for phases 48-51 (Phase 47 N/A), the SUMMARY
`requirements-completed` metadata for 27 v6.1 ids, the CR5129* findings and T-50-98 routed to the gate,
a carried-to-packet guard, and the three Q19 extras (the 13 expected failing ids, the Phase 48 "3
plans" line, and NEXT/NEXT_NONE put to the developer again). Nothing in this milestone runs live:
CLAUDE.md § Scope governs unamended, there is no run request, CLAUDE.md is not edited, and every
success criterion is checkable by fixture test, code inspection, or written record (Q2). The phase
shape is ruled (Q18): records first, then code debt, then Nyquist after the code has landed, and
finally a blocking gate where the developer rules on each carried item's outcome (Q4). Item forks are
ruled at the start and only their sub-forks are asked at each phase (Q8); a ruled fork pre-authorizes
only the codes, counts and assertions its option names, and any other change is a developer stop (Q7);
each plan names the exact `src/`, `schemas/`, `tests/` and `scripts/` paths it may edit (Q6).
Requirements at [`REQUIREMENTS.md`](./REQUIREMENTS.md); rulings at
`.planning/v6.2-MILESTONE-START-RULINGS.md` (Q1-Q23).

- [x] **Phase 52: Records -- Dispatch Rule, Metadata, Phase 50 Round 3 & Phase 48 Line** - The v6.2
  dispatch rule is recorded, the 27 v6.1 ids are back-filled into SUMMARY metadata by hand, Phase 50 is
  re-verified to a new round-3 file, and the Phase 48 plans line is true, with no code changed
- [x] **Phase 53: Code Debt -- Compare Default, Seal Checks, Comment & Expected Failures** - `compare`
  defaults to the V61 ids, both seal checks are proven load-bearing, the stale v6.1 packet comment is
  fixed line-neutrally, and each of the 13 expected failing ids is diagnosed or re-ruled
- [x] **Phase 54: Nyquist Validation of Phases 48-51** - Phases 48-51 are Nyquist-validated after the
  code has landed, Phase 47 is recorded N/A, and each residual is ruled at a developer checkpoint
- [x] **Phase 55: Closing Gate -- Review Packet, Governed Suite & Blocking Ruling** - An agent-prepared
  v6.2 packet quotes every carried item's outcome, the governed six-shard suite runs at a frozen commit,
  and a blocking checkpoint records the developer's own ruling on each item

### ✅ v6.3 — DEMO-4 Record Closure (Phases 56–58, shipped 2026-11-20)

**Milestone Goal:** On fixtures and records only, close the four items v6.2 carried forward and nothing
else: C5 (the 55-07/08/09 SUMMARYs earning KGATE-02, KGATE-03 and KROUTE-01), C9 (the stale ROADMAP
Phase 54 plan count and Q1-Q21 citation), C8 (Nyquist for phases 52, 53 and 55; 54 rests on P54_W4)
and C7 (52, 53 and 55 re-verified to new `-R2` files), plus the Q13 full-sha disclosure. Nothing in this
milestone runs live: CLAUDE.md § Scope governs unamended, there is no run request, CLAUDE.md is not
edited, and every success criterion is checkable by fixture test, code inspection, or written record
(Q2). Records-only: no edit under `src/`, `schemas/`, `tests/` or `scripts/`, each plan lists its
`.planning/` paths, and any need for code is a developer stop (Q6); item forks are ruled at the start
and only their sub-forks are asked at each phase (Q7). The phase shape is ruled (Q12): records first,
then Nyquist, then re-verification last so it sees the final records; the milestone ends with
verification, the audit and close rulings, with no gate packet and no governed-suite freeze (Q4).
Requirements at [`REQUIREMENTS.md`](./REQUIREMENTS.md); rulings at
`.planning/v6.3-MILESTONE-START-RULINGS.md` (Q1-Q15).

- [x] **Phase 56: Records -- Dispatch Rule, 55-07/08/09 SUMMARYs, ROADMAP Lines & Full-Sha Disclosure** -
  The v6.3 dispatch rule is recorded, the three missing Phase 55 SUMMARYs are hand-written, the two
  stale ROADMAP lines are corrected line-neutrally, and the full-sha Phase 54 commands are disclosed,
  with no code changed
- [x] **Phase 57: Nyquist Validation of Phases 52, 53 & 55** - Phase 52 is recorded N/A, each 53 and
  55 VALIDATION row is mapped to an existing check, and each unsettled row is ruled at a developer
  checkpoint
- [x] **Phase 58: Re-verification of Phases 52, 53 & 55 to -R2 Files** - Phases 52, 53 and 55 are
  re-verified against the final records to new files, the originals unchanged and 52's item-2 tests
  re-run

### ✅ v6.4 — EMS 2.0.3 Decision Reader (Phases 59–61, shipped 2026-11-22)

**Milestone Goal:** On fixtures and new files only, carry out the EMS-2.0.3 re-pin rulings E1-E5: the
developer's three EMS verify steps for authority 2.0.3 at `1544dc19ba235d732c832d1651895550ed5a265d` print
PASS on the record before any pin write (E1, E5); a byte-copy of that authority is vendored and a new record
declares it the current Hayes applicability pin; a new record carries the eight classification facts for
the target; and the published v2 shape is read with the three consumption rules applied exactly (E4).
Nothing in this milestone runs live: CLAUDE.md § Scope governs unamended, there is no run request, and
every success criterion is checkable by fixture test, code inspection, or written record (Q1). The shipped
v1 chain (`CONFIRMED_EMS_PIN`, `RECORDED_EMS_PIN`, the approved profile, the goldens,
`PINNED_APPLICABILITY_RECORDS.json`) keeps `62a8955` unedited (Q5). New files only, at the Q9 paths
`src/hayes_verify/ems_v2_decision_reader.py`, `schemas/ems_v2_*.schema.json`, `tests/test_ems_v2_*.py`,
`tests/fixtures/ems_v2/` and `docs/ems_v2/`, plus `.planning/` records; an edit an existing file would
need, or an existing test that changes outcome against the baseline, is a finding put to the developer per
test, never repaired silently (Q9, Q11). The decision view is not wired into the evaluators or the run
service (Q8). The phase shape is ruled (Q12): verify and vendor, then target classification, then the
decision reader, strictly sequential; the milestone ends with targeted tests, the audit and close rulings,
with no gate packet and no full governed suite (Q3).
Requirements at [`REQUIREMENTS.md`](./REQUIREMENTS.md); rulings at
`.planning/EMS-2.0.3-REPIN-RULING.md` (E1-E5; E3 superseded by E4) and
`.planning/v6.4-MILESTONE-START-RULINGS.md` (Q1-Q14).

- [x] **Phase 59: Verify and Vendor -- EMS Verify Record, 2.0.3 Byte-Copy & Pin Record** - The
  developer's three EMS verify steps are recorded verbatim and checked for PASS; only then is the 2.0.3
  authority byte-copied with its blob id and a pin record written, the v1 chain unedited
- [x] **Phase 60: Target Classification -- Schema & RiskMVP Eight-Fact Record** - A new three-state schema
  and a RiskMVP record carry the eight classification facts, each value given by the developer one at a
  time at a blocking checkpoint
- [x] **Phase 61: Decision Reader -- Consumption Rules & Decision View** - A new reader applies the three
  consumption rules exactly, a committed decision view covers the 80 controls without being wired in, and
  EREG-01 is verified

### ✅ v6.5 — EMS 2.0.3 Wiring (Phases 62–64, shipped 2026-11-26)

**Milestone Goal:** On fixtures only, the run service resolves applicability from EMS 2.0.3 instead of the
v1 authority at `62a8955`, so the 21 approved controls reach their evaluators for the first time. The
records come from the v6.4 decision reader through a new offline `ems_v2_` builder, in the existing closed
8-key form, and a test re-derives them byte-for-byte (Q5). Only the run service is wired (Q2).

- 2.0.3 replaces v1 there: commit `1544dc19ba235d732c832d1651895550ed5a265d`, the v2 path and blob
  `e8637ed0aa` (Q3).
- `demo1a_*`/`demo1b_*`, the 45 files byte-pinned by `tests/test_run_service_pins.py`, the approved
  profile `347364b8` and `.gitignore` are not edited.
- The profile/authority split is ruled and tested (Q4).
- v6.4 Q5/Q8/Q9 are superseded within that seam only (Q7).
- Every expected or golden output that changes is accepted only at a blocking human-verify checkpoint,
  with one ruling per file (Q6).
- Nothing runs live. CLAUDE.md § Scope governs unamended, there is no run request, and every success
  criterion is checkable by fixture test, code inspection, or written record (Q1).
- The phase shape is ruled (Q8): translation, then the binding switch, then outcomes, strictly
  sequential. Targeted tests run at each phase end, and the full governed suite runs once in Phase 64,
  before the audit (Q12).

Requirements at [`REQUIREMENTS.md`](./REQUIREMENTS.md); rulings at `.planning/v6.5-MILESTONE-START-RULINGS.md` (Q0-Q13).

- [x] **Phase 62: Translation -- Dispatch Rule, ems_v2_run_records Builder & 2.0.3 Records File** - The
  seam is recorded and checked, a baseline is measured, and the builder turns the reader's 21 decisions
  into the 8-key records under a developer-ruled code mapping and source stamp; the records file is
  replaced and re-derived byte-for-byte
- [x] **Phase 63: Binding Switch -- Run Service Bound to 2.0.3, Profile Split & Not-Wired Gate** - The
  run service accepts only 2.0.3 citations with a v1 negative control, the profile/authority split is
  recorded and tested, and the not-wired gate admits only the builder
- [x] **Phase 64: Outcomes -- Per-File Rulings on Changed Outputs & Full Governed Suite** - Every changed
  expected and golden output is ruled per file at a blocking checkpoint, WREG-01 is verified, and the
  full governed suite runs once before the audit
- [x] **Phase 64.1: Close Gap -- WBIND-01 Verify-Path Citation Binding (INSERTED)** - A verify or
  resume over a miscited applicability records set ends in a governed stop, not SEALED (audit ruling A1)

### ✅ v6.6 — EMS 2.0.3 Live Demo Readiness (Phases 65–69, shipped 2026-12-04)

**Milestone Goal:** On fixtures only, the 2.0.3-wired run service is ready for one live demo run against
RiskMVP `42aa362c`, and the milestone stops at a blocking go/no-go gate with no run started (Q1, Q2). The
carried debt is closed first (Q4): FINISH_SEAL refuses a miscited set, CR641-W1/W2 are closed, and the 15
reds are fixed or re-baselined per test by the developer. The whole run is then pinned to EMS 2.0.3, request
and profile, retiring the v6.5 split (Q7). A separate fetch command, not `run_service_*`, fills a retained set
and is proven only against a recorded opener (Q5).

- One EMS pin everywhere: commit `1544dc19ba235d732c832d1651895550ed5a265d`, the v2 path and blob
  `e8637ed0aa`. A request citing 62a8955 or blob 26197f68 is refused (Q7).
- Controls 030, 052, 062 and 075 keep their supplied placeholders, labelled synthetic in words (Q6).
- LIVE-04, the run-service no-network gates and the crash-matrix module lists are unchanged (Q5).
- `demo1a_*`/`demo1b_*`, the DEMO-1A/1B chain, `.gitignore`, the v4.1 consumption record and audit marker,
  and the first 8091 bytes of CLAUDE.md are not edited. The one-run amendment is drafted as text only.
- Every new profile digest, changed golden and re-baselined red is accepted only by the developer at a
  blocking checkpoint, recorded verbatim. Owner approval and go/no-go are separate developer checkpoints,
  never auto-approved (Q3).
- Nothing runs live. CLAUDE.md § Scope governs unamended, and every success criterion is checkable by fixture
  test, code inspection, or written record.
- The full governed six-shard suite runs as a baseline in Phase 65 before the first source edit, and once
  more in Phase 69 before the go/no-go gate; targeted tests run at each phase end (Q8).

Requirements at [`REQUIREMENTS.md`](./REQUIREMENTS.md); rulings at `.planning/v6.6-MILESTONE-START-RULINGS.md` (Q1-Q11).

- [x] **Phase 65: Governance, Baseline & Carried Debt -- Dispatch Rule, FINISH_SEAL Stop, CR641-W1/W2** - The
  v6.6 seam is recorded and checked, the full-suite baseline is taken before the first source edit, and
  FINISH_SEAL and the binding check refuse what VERIFY and RESUME already refuse
- [x] **Phase 65.1: Close Gap -- Regen Pin and CR65-W1/W2 (INSERTED)** - The regen pin
  admits the R65-01 crash-matrix bytes, the binding check refuses instead of raising, and each exact-type
  clause gets its own load-bearing leg (rulings R65-E1..R65-E3)
- [x] **Phase 66: The 15 Reds -- Diagnose, Fix or Re-baseline Per Test** - Each test red at both F and F641 is
  diagnosed and either fixed or re-baselined, every re-baseline ruled by the developer one test at a time
- [x] **Phase 67: Full 2.0.3 Re-pin -- Request, Profile & Ruled Outputs** - The request and the approved profile
  pin only EMS 2.0.3, the developer approves the new profile digest, and every changed output is ruled per file
- [x] **Phase 68: Fetch Command & Offline End to End** - A read-only fetch command proven on a recorded opener
  writes a retained set that the 2.0.3-pinned run service turns into a sealed package offline
- [x] **Phase 69: Run Package, Final Suite & Gates -- Owner Approval and Go/No-Go** - The run package is drafted
  and validated with the four synthetic controls labelled, the full suite runs once more, and the milestone ends
  at the developer's go/no-go gate with no run started

### 📋 Deferred — not yet planned

- **D9-01..03 — One-Run Request Package.** Assemble the artifact set a fresh one-run authorization
  request requires, bound to a reconstructed and verified target tuple, with submission remaining a
  human governance action and never an automated one. v1.0's readiness declaration already
  enumerates the four prerequisites, so this starts from a list rather than a blank page — but none
  of the four is inside this repository's power to change. **Re-sequenced behind v2.0 on
  2026-09-01** for exactly that reason: sequencing the portfolio layer after D9 parked it behind a
  gate no work in this repository can open. v2.1 does not move it either.
- ~~**PORT-01..04 — Portfolio Convergence**~~ — **promoted to v2.0 on 2026-09-01**, decomposed into
  14 requirements across ADAPT / IDENT / REF / CERT, all 14 verified at v2.0 close. See
  [`milestones/v2.0-REQUIREMENTS.md`](./milestones/v2.0-REQUIREMENTS.md).
- ~~**Maintenance / cleanup milestone — carried debt.**~~ — **promoted to v2.1 on 2026-09-03**,
  decomposed into 15 requirements across BOUNDARY / CONTROL / LINT / GOV / DEBT, all 15 verified
  at v2.1 close. See
  [`milestones/v2.1-REQUIREMENTS.md`](./milestones/v2.1-REQUIREMENTS.md).
- **DEMO-1..9 — the demo product beyond DEMO-0.** External Target and Assessment Scope, runtime
  recovery and reusable acquisition, supported control execution profile, generalized run service,
  results and reporting contract, review console, human review and disposition, independent
  external pilot, and release baseline. Deferred behind DEMO-0's own reconciliation and behind the
  human review gate this milestone reaches and does not perform —
  `NEXT_GATE = HUMAN_DEMO_0_RECONCILIATION_REVIEW`. See `REQUIREMENTS.md` § Future Requirements.
- **DEMO-1B — One-Run Acceptance (v4.1).** Not opened; opens only after the v4.0 review gate,
  where the developer names the target repository, its exact commit SHA and owner approval, and
  issues the single-use authorization. Bounds: live read-only GitHub API acquisition against that
  exact repository, SHA, supported-control profile and evidence-source classes; a local,
  non-promoted assessment package; single-use authorization, consumed once; and DEMO-1 acceptance
  certification — the developer's ruling that the run package meets the charter's acceptance
  criterion, not a compliance conclusion about the target. See `REQUIREMENTS.md` § Future
  Requirements.

### ✅ v6.7 — RiskMVP One Live Run (Phases 70–74, shipped 2026-12-06)

**Milestone Goal:** The v6.6 C8 preconditions are closed on fixtures, the amended run package is put to the
developer again for owner approval, the one-run CLAUDE.md amendment is adopted in the developer's wording and
appended after the developer's own 8091-B base, and after the developer's go/no-go the developer runs the fetch
and the run service once each against RiskMVP `42aa362c` with `!`; the consumption and the outcome are then
recorded (Q1; C8). CR69-WR-01/03/04 are fixed first (C8), and the carried debt CR69-WR-02, CR69-IN-01..07 and
WR66/IN66/IN67/CR651 is fixed before the gates (Q2).

- The seam is recorded and checked before the first source edit (RGOV-01). Never edited: the
  `demo1a_*`/`demo1b_*` modules and the DEMO-1A/1B chain, `.gitignore`, the v4.1 consumption record and audit
  marker, the v6.6 gate records, and the first 8091 bytes of CLAUDE.md.
- The 8091-B CLAUDE.md swap, with the `tests/demo3_run_request_draft.py` re-pin, is the developer's own commit,
  made before the amendment-base fix (RFIX-02). No agent makes the swap. The amendment is appended after that
  base, append-only, and the base is named by length and sha256 `0555b210…` (Q3).
- The full governed six-shard suite runs once, after every fixture code change and the package amendment and
  before the first gate, with its ground truth pre-registered; targeted tests run at each phase end (Q4).
- Owner approval of the amended package, adoption of the amendment wording and the go/no-go are separate
  blocking `checkpoint:human-verify` gates, asked through the orchestrator's own `AskUserQuestion`, recorded
  verbatim, never auto-approved. The v6.6 approval (`bc00f8ef1a`) and Go (`24dbfe1c27`) do not carry over (C8).
- Every phase before the go/no-go is fixture-only and contemplates no network access; CLAUDE.md § Scope governs
  unamended until the adopted amendment is appended. The developer holds the credential and starts both `!`
  commands; no agent does. No push, merge, dispatch, activation, promotion, target mutation or second run.

Requirements at [`REQUIREMENTS.md`](./REQUIREMENTS.md); rulings at `.planning/v6.7-MILESTONE-START-RULINGS.md` (Q1-Q7).

- [x] **Phase 70: Governance & C8 Fixes -- Dispatch Rule, Fetch Cleanup, Amendment Base, Retained-Set Check** -
  The v6.7 seam is recorded and checked before any source edit; the fetch leaves no partial sibling after
  exhausted retries, the `!` pair is refused when `--retained-set` is not the fetch's `--out`, and, once the
  developer has committed the 8091-B swap, the amendment base is named by length and sha256
  (RGOV-01, RFIX-01, RFIX-02, RFIX-03)
- [x] **Phase 71: Carried Debt -- CR69-WR-02, CR69-IN-01..07, WR66/IN66/IN67/CR651** - The gate-record tests
  fail on a missing ruled record and cross-check selections, the seven CR69 Info items and the 28 older review
  items are each fixed with a named test or edit, and any item that would leave the seam or touch a byte-pinned
  file is ruled by the developer one at a time (RDEBT-01, RDEBT-02, RDEBT-03); the Phase 70 review debt
  CR70-WR-01..04/IN-01..07 is folded in by D71-01 (RDEBT-04)
- [x] **Phase 72: Amended Package, Second-Run Refusal & Full Suite** - The run package is amended for the C8
  fixes with no slot filled, a check refuses any fetch or run start once a v6.7 consumption record exists, and
  the full governed suite runs once against the v6.6 final suite before any gate (RPKG-01, RREC-01, RREG-01)
- [x] **Phase 73: Gates & Amendment -- Owner Approval, Wording, Append, Go/No-Go** - The developer approves the
  amended package, adopts the amendment wording and slot values, the adopted text is appended after the 8091-B
  base under a test, and the developer performs the go/no-go; no run starts in the phase
  (RGATE-01, RGATE-02, RAMD-01, RGATE-03)
- [x] **Phase 74: The One Run & Records -- Developer Run, Consumption and Outcome** - The developer runs the fetch
  and then the run service once each with `!`, holding the credential; the consumption record and an outcome
  record citing the sealed, unpromoted local package close the milestone (RRUN-01, RREC-02)
- [x] **Phase 74.1: Workflow-Blob Selection -- Amend R68-04 for the Real RiskMVP Tree (INSERTED)** - The
  fetch selects the workflow blob the S033/S039/S042 slots need when the tree at 42aa362c lists two, under
  a developer ruling amending R68-04 and a fixture leg with two workflow blobs; nothing is fetched or run,
  the authorization stays unconsumed, and 74-02 then resumes with a fresh D74-02 binding (RRUN-01, enabling)

### ✅ v7.0 — DEMO-5 Report Contract (Phases 75–78, shipped 2026-12-08)

**Milestone Goal:** A canonical results schema and a deterministic Markdown report over the run-service package. A
reviewer can trace every conclusion it shows to its source record. The report keeps the ruled outcome categories
distinct, labels the evidence origin of each result, and shows no percentage as compliance. It is proven on fixtures
whose shapes and values are measured from the real v6.7 package, and by one read-only render of the real v6.7 store
and retained set, kept outside the repository (Q2, Q3, Q10).

- The v6.7 run's synthetic evidence is disclosed first, in an appended record. 14 of its 21 controls (count corrected under Q11; close ruling C7) cite only
  `fixture:synthetic` records, and every v6.7 record stays byte-unchanged (Q7).
- The six report categories are ruled by the developer at a blocking `checkpoint:human-verify` in Phase 75, before
  any renderer code. The checkpoint is never auto-approved, not even under U1 (Q8). PASS is shown as "PASS
  (criterion matched)", never "compliant" (Q9).
- No new module carries a pinned prefix. Every new test file is assigned to a shard by the plan that creates it
  (D5GOV-01).
- The short route applies (Q4): one review round per phase; findings that break no requirement are carried.
- CLAUDE.md § Scope governs in full: no run, fetch, network access, push, merge, dispatch, activation or evidence
  promotion. No store or retained-set byte enters the repository.

Requirements at [`REQUIREMENTS.md`](./REQUIREMENTS.md); rulings at `.planning/v7.0-MILESTONE-START-RULINGS.md`
(Q1-Q10, U1, picks P1-P4).

- [x] **Phase 75: Disclosure & Semantics Gate** - The v6.7 synthetic-evidence disclosure is appended under a test.
  The category table is drafted over every reachable vocabulary value and ruled by the developer at a blocking
  checkpoint (D5DIS-01, D5SEM-01, D5SEM-02)
- [x] **Phase 76: Results Contract -- Schema, Read Model & Labels** - The ruled table is committed as data, the
  results schema refuses extra and score-shaped properties, and a pure read model carries every source value
  verbatim with live, evidence-origin and placeholder labels (D5SEM-03, D5SCH-01, D5SCH-02, D5READ-01, D5READ-02,
  D5LABEL-01, D5LABEL-02, D5LABEL-03, D5GOV-01)
- [x] **Phase 77: Markdown Report -- Citations, Limitations, Redaction, Determinism** - The report renders its
  summary, category sections, control detail, evidence trace and limitations from the read model. Every printed
  value re-resolves to its source, nothing sensitive is printed, and two renders are byte-identical (D5RPT-01,
  D5TRACE-01, D5TRACE-02, D5LIM-01, D5RED-01, D5DET-01)
- [x] **Phase 78: The One Real Render** - The v6.7 store and retained set are rendered once, read-only, outside the
  repository. A written record cites the render's and the inputs' sha256 (D5REAL-01)

### ✅ v7.1 — Post-Demo Cleanup (Phases 79–83, shipped 2026-12-12)

**Milestone Goal:** Dispose of every item that the v7.0 archive carries: 65 in-scope rows. Each is fixed with a named
test or check, or accepted by a recorded developer ruling. A full-suite baseline taken before the first source edit,
and a second full suite at the end, show no unregistered red (Q3, Q5, Q6). The work is fixture-only.

- The governed six-shard suite runs first, at a frozen commit, before any source or test edit. The orchestrator runs
  it in the background and pre-registers its reds. The reshard rule is applied to the measured seconds (Q5;
  R72-E23).
- Record-only debt is retired by one ruling record that states each item's measured extent. No cited SUMMARY,
  VALIDATION or VERIFICATION is edited (Q4).
- Every row the research proposes as ACCEPT-BY-RULING goes to the developer at a blocking
  `checkpoint:human-verify`. Each is asked through the orchestrator's own `AskUserQuestion`, recorded verbatim and
  never auto-approved. A declined row becomes a FIX in a later phase (Q6, Q8).
- No new or renamed `run_service_*` module, no `CLAUDE.md` or `.gitignore` edit, and no unadmitted edit to a
  byte-pinned regen candidate. Every new test file is assigned to a shard by the plan that creates it (CLGOV-01).
- CLAUDE.md § Scope governs in full: no run, fetch, network access, push, merge, dispatch, activation or evidence
  promotion. The v6.7 and v7.0 amendments are spent. The 14 audit-open items stay out (Q3).

Requirements at [`REQUIREMENTS.md`](./REQUIREMENTS.md); rulings at `.planning/v7.1-MILESTONE-START-RULINGS.md`
(Q1-Q8); triage at `.planning/research/v7.1/RESEARCH.md` (agent-written, not binding).

- [x] **Phase 79: Baseline Suite & Shard Measurement** - The full six-shard suite runs in the background at a frozen
  commit before any source or test edit, with its reds pre-registered. The per-shard seconds are recorded, and the
  reshard rule applies if any shard reaches 3600 s (CLBASE-01, CLBASE-02)
- [x] **Phase 80: Disposition Sitting & Record-Only Retirement** - One record retires the Q4 record-only debt with its
  measured extents. The developer rules on every proposed acceptance at a blocking checkpoint, and each declined row
  is routed to a later phase as a FIX (CLREC-01, CLDISP-01, CLDISP-02)
- [x] **Phase 81: demo5 Contract Hardening** - The read model, labels, report, schema and citations refuse malformed
  or unbound input with a code. Each fix has a named test, and the real render's pinned bytes are unchanged (CLD5-01,
  CLD5-02, CLD5-03, CLD5-04, CLGOV-01)
- [x] **Phase 82: Driver & Run-Service Test Hardening** - The real-render driver fails closed and its exit codes are
  tested over fixture stores. The real-render test checks what it claims, and the CR72 run-service and
  governance-test gaps are closed (CLDRV-01, CLDRV-02, CLRS-01)
- [x] **Phase 83: End Suite & Disposition Closure** - The full suite runs again and is compared node for node with the
  baseline, with no unregistered red. A 65-row disposition table maps each row to its fix and test, its ruling, or its
  closing commit (CLEND-01, CLEND-02)

### ✅ v7.2 — Carried-Debt Cleanup (Phases 84–86, shipped 2026-12-16)

**Milestone Goal:** Dispose of every item that the v7.1 archive carries: 32 in-scope items. Each item is fixed with a
named test or check, or accepted by a recorded developer ruling. One governed suite at the end shows no unregistered
red (Q3, Q5, Q6). The work is fixture-only.

- Record-only debt (AUD71-1..4) is retired by one ruling record that states each item's measured extent. No cited
  file is edited. A forward recurrence check exists before the first SUMMARY of a phase >= 84 is committed (Q4).
- Every item the research proposes as ACCEPT-BY-RULING goes to the developer at a blocking
  `checkpoint:human-verify`. Each is asked through the orchestrator's own `AskUserQuestion`, recorded verbatim and
  never auto-approved. A declined item becomes a FIX in a later phase (Q6, Q8).
- CHECK83, ENDCHK and every v7.1 record stay byte-frozen. Their findings are fixed in v7.2 successors (research
  § 4.1).
- The suite runs once, at the end. The v7.1 end suite is the baseline, AUD71-5 is fixed first, and the Re-sharding
  rule applies to shard-3 (Q5).
- CLAUDE.md § Scope governs in full: no run, fetch, network access, push, merge, dispatch, activation or evidence
  promotion. The 14 audit-open items stay out (Q3).

Requirements at [`REQUIREMENTS.md`](./REQUIREMENTS.md); rulings at `.planning/v7.2-MILESTONE-START-RULINGS.md`
(Q1, Q3-Q8); triage at `.planning/research/v7.2/RESEARCH.md` (agent-written, not binding).

- [x] **Phase 84: Records, Recurrence Check & Disposition Sitting** - The forward recurrence check lands first. One
  record retires AUD71-1..4 with measured extents. The developer rules every proposed acceptance at a blocking
  checkpoint, and each declined item is routed to a later phase as a FIX (CDREC-01, CDREC-02, CDDISP-01, CDDISP-02)
- [x] **Phase 85: Suite Precheck & Code Fixes** - The dangling-link test defect is fixed, and the precheck scripts
  become durable. The demo5 read model and the real-render driver refuse malformed input with a code, each fix RED
  first; the 18 carried Phase 84 review findings are fixed (CDFIX-01, CDFIX-02, CDFIX-03, CDFIX-04)
- [x] **Phase 86: End Suite & Disposition Closure** - Successor checkers fix the CHECK83 and ENDCHK findings before
  the freeze. The governed suite runs once with no unregistered red and shard-3 handled under the Re-sharding rule. A
  32-row disposition table maps each item to its fix or its ruling (CDEND-01, CDEND-02, CDEND-03)

### ✅ v8.0 — DEMO-6 Review Console (Phases 87–92, shipped 2026-12-19)

**Milestone Goal:** A non-developer can prepare, run and inspect an assessment in a local browser console, without
PowerShell or raw JSON, over fixture stores only (Q1, Q3).

- The 11 read-model residue keys get coded refusals first, because the console reads through that model (Q4).
- The fixture-only boundary and its named tests land before any HTTP code, so every later phase inherits a green Q5
  gate. Runs start only in a console-built sandbox repository root (OQ-1); approvals are a separate console record
  (OQ-4).
- stdlib `http.server`, loopback only, as a new `-m` module; `cli.py` and `pyproject.toml` unedited (Q2).
- One governed suite at the end, the v7.2 end suite as baseline (Q7). Unattended, stopping at gates (Q8).
- CLAUDE.md § Scope governs in full and is not amended. R7-IN-01..06 and the 43 section-E ids stay carried (Q4).

Requirements at [`REQUIREMENTS.md`](./REQUIREMENTS.md); rulings at `.planning/v8.0-MILESTONE-START-RULINGS.md`
(Q1-Q9) and `.planning/v8.0-RESEARCH-RULINGS.md` (OQ-1, OQ-4, OQ-9); research at
`.planning/research/v8.0/RESEARCH.md` (agent-written, not binding).

- [x] **Phase 87: Read-Model Residue Keys** - The 11 residue keys yield coded `READ_RECORDS_UNREADABLE` refusals,
  each plant RED first; residue beyond the 11 is listed and carried (RCKEY-01, RCKEY-02)
- [x] **Phase 88: Console Core & Fixture-Only Boundary** - Workspace, sandbox root, request/authorization/approval
  builders, run start and listing, with no HTTP; the Q5 closure and journey tests and the module-count pin bump
  (RCBND-01..04)
- [x] **Phase 89: Server & Preparation Screens** - The stdlib adapter (loopback, Host and token checks, escaping) and
  New Review, Target/Classification, Review Plan and Authorization, tested without sockets (RCSRV-01..03,
  RCPREP-01, RCPREP-02)
- [x] **Phase 90: Inspection Screens** - Run Status, Results, Control Detail and Export, with coded-refusal views
  (RCVIEW-01, RCVIEW-02)
- [x] **Phase 91: Human Journey Checkpoint & End Suite** - The developer performs the browser-journey checkpoint;
  then one governed six-shard suite against the v7.2 baseline (RCEND-01, RCEND-02)
- [x] **Phase 92: Address Tech Debt: v8.0 Carried Findings** - Fix, carry or accept the items the v8.0 milestone
  audit raised (AUD80-1..6, `.planning/v8.0-MILESTONE-AUDIT.md`); scope set at discuss-phase (no requirement ids)

## Phase Details

### Phase 10: Envelope Boundary Agreement
**Goal**: The coverage matrix (`portfolio_coverage_matrix.py`) and the certification gate
(`portfolio_certification_gate.py`) agree, in both directions, on what a well-formed envelope is —
closing GAP-1 and verifier W-2's unreachable check-4 arm for ruby and cpp3.
**Depends on**: Phase 9 (both files, and the fixtures they read, are Phase 9's surface)
**Requirements**: BOUNDARY-01, BOUNDARY-02, BOUNDARY-03
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. A parametrized fixture test degrades every field either module reads — absent, empty, and
     wrong-typed — and asserts the matrix and the gate refuse or accept *together* on each case; the
     four named divergences (`identity`, `citations`, `anchor_status` member types,
     `stream_recorded_state` entry count) are each closed in a stated direction, with the choice
     written down.
  2. `BLOCKING_RECORDED_STATUS`'s check-4 arm is proven reachable for all three streams by a passing
     test, or a named test asserts its unreachability for ruby and cpp3 rather than leaving that
     resting only on two `==` pins and a comment — and a regression test pins the D9-05 verdict-token
     sweep's tuple values unchanged, proving the fix did not weaken it.
  3. A non-vacuity control (a synthetic offender or a pre-fix replay) demonstrates the
     absence/emptiness sweep actually fires — observed red before the fix, green after.
**Plans**: 10 plans (5 original, 5 gap-closure added 2026-09-04)

Plans:
**Wave 1**
- [x] 10-01-PLAN.md — 8x5 degradation table, agreement harness, and the pre-fix RED observation

**Wave 2** *(blocked on Wave 1 completion)*
- [x] 10-02-PLAN.md — the strict-union module edits and the D10-16 three-site fixture repair

**Wave 3** *(blocked on Wave 2 completion)*
- [x] 10-03-PLAN.md — the D10-06 AST field-set gate and its non-vacuity controls

**Wave 4** *(blocked on Wave 3 completion)*
- [x] 10-04-PLAN.md — check-4 unreachability (structural + driven) and the three-leg sweep regression

**Wave 5** *(blocked on Wave 4 completion)*
- [x] 10-05-PLAN.md — 10-BOUNDARY-DECISIONS.md and the phase-closing verification pass

_Gap closure (`10-VERIFICATION.md` returned `gaps_found`, 3/4 — one FAILED plan-level truth plus
seven open review warnings). Every plan below is sequential: all five touch
`tests/test_portfolio_envelope_boundary_agreement.py`, so no two can share a wave._

**Wave 6** *(blocked on Wave 5 completion)*
- [x] 10-06-PLAN.md — CR-03: derive the boundary surface by call closure from the two entry points

**Wave 7** *(blocked on Wave 6 completion)*
- [x] 10-07-PLAN.md — WR-02/WR-03: make the single-route detector and the field-read collector as sound as their docstrings claim

**Wave 8** *(blocked on Wave 7 completion)*
- [x] 10-08-PLAN.md — CR-04/WR-06: cross-file citation resolution and a directional asymmetry allowlist

**Wave 9** *(blocked on Wave 8 completion)*
- [x] 10-09-PLAN.md — WR-01/WR-07: repair the permissive mirror and scope the fixture gate by intent

**Wave 10** *(blocked on Wave 9 completion)*
- [x] 10-10-PLAN.md — WR-04/WR-05: convert line citations to gated symbol citations and retire three expired narrations

### Phase 11: Controls That Actually Enforce
**Goal**: Cross-stream module-level constants that documentation claims are "cross-checked" are
provably read by production code or asserted by a test — closing WARNING-1 and GAP-2, and
generalizing the fix into a continuous gate so the class doesn't get found by hand a third time.
**Depends on**: Phase 10 (overlapping edit surface — `stream_portfolio_reader.py` and the
certification gate both appear in this phase's checks too)
**Requirements**: CONTROL-01, CONTROL-02, CONTROL-03
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. A new test asserts `stream_portfolio_reader._REASON_PREFIX_BY_STREAM`'s values equal the
     corresponding stream adapters' own prefix constants — not merely present, but equal — and is
     observed to fail when an adapter's prefix constant is mutated; the table's comment is corrected
     to describe what the check actually does.
  2. CONTROL-02 is resolved in exactly one direction and stated once: either `evaluate_claim` gains a
     production call site with a test proving it is reached, or a single corrected passage records
     test-tier-only consumption as deliberate and names the production protection that runs instead
     — with `09-CONTEXT.md:391-394` and `09-02-PLAN.md:110-118` reconciled to agree, verified by
     reading both passages side by side.
  3. A new continuous test enumerates every module-level constant across the `portfolio_*.py` and
     `stream_*.py` modules that is documented (by comment or docstring) as cross-checked,
     duplicated-then-verified, or otherwise enforced, and asserts each is read by at least one
     production code path or asserted by at least one test — observed to fail against a synthetic
     constant carrying a false claim before it passes on the real modules.
**Plans**: 8 plans in 6 waves

Plans:
**Wave 1**
- [x] 11-01-PLAN.md — CONTROL-01: two-derivation reason-prefix oracle pinned `==` to the reader's table, with its mutation and degeneracy controls (wave 1)
- [x] 11-02-PLAN.md — CONTROL-03: new gate file, eight-module discovery pin, constant/claim-text analyser, frozen claim vocabulary, marker parser (wave 1)

**Wave 2** *(blocked on Wave 1 completion)*
- [x] 11-03-PLAN.md — CONTROL-03: marker resolution plus the constant-name reference walk, with the real WARNING-1 historical negative leg (wave 2)

**Wave 3** *(blocked on Wave 2 completion)*
- [x] 11-04-PLAN.md — CONTROL-03: blast radius measured by the shipped analyser against the uncleaned tree, per-hit dispositions recorded (wave 3)

**Wave 4** *(blocked on Wave 3 completion)*
- [x] 11-05-PLAN.md — CONTROL-01: WARNING-1's comment corrected and marked, with a named no-collateral-change proof (wave 4)
- [x] 11-06-PLAN.md — CONTROL-02: absence pin, canonical docstring statement, and D11-03 leg 3's equality strengthening (wave 4)

**Wave 5** *(blocked on Wave 4 completion)*
- [x] 11-07-PLAN.md — CONTROL-03: real-surface sweep observed red on nine real hits, then the retrofit that turns it green (wave 5)

**Wave 6** *(blocked on Wave 5 completion)*
- [x] 11-08-PLAN.md — CONTROL-02: the two Phase 9 passages reconciled, disclosed in 11-CONTROL-DECISIONS.md, validation contract completed (wave 6)

### Phase 12: Lint Enforcement
**Goal**: `ruff` actually enforces the `line-length = 100` this project declares, the lines it
surfaces are corrected within the milestone's scope, and v1.0's W6 is re-measured and honestly
dispositioned — closing WR-07 and v1.0's W6.
**Depends on**: Phase 11 (LINT-02's blast radius is unknown until LINT-01 lands and E501 is
selected — a real sequencing constraint, not just numbering)
**Requirements**: LINT-01, LINT-02, LINT-03
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. `pyproject.toml`'s ruff configuration selects E501, and a documented command
     (`ruff check --select E501 src tests`, scoped per the protected-worktree rule) demonstrates it
     now reports violations where selecting it before reported none — proving the setting is live,
     not merely declared.
  2. Every E501 violation inside this milestone's scope (files this milestone touches, plus the
     Phase 9 module surface) is corrected, with a written record naming exactly which files were in
     scope and confirming no repo-wide `ruff check --fix` and no Wave 2D path was touched (T-1-11).
  3. v1.0's W6 is re-measured against the live tree — current file count and file list written down
     rather than quoted from the un-retro-edited v1.0 audit — and each file is either confirmed
     already compliant, fixed, or explicitly re-dispositioned to `accept` with a stated rationale.
**Plans**: 18 plans, 18 sequential waves (concurrent pytest is unsafe in this tree -- the fixed
`--basetemp=.pytest-temp` collides). Plans 12-01..12-10 executed 2026-09-06; plans 12-11..12-14 are
gap closure for `12-VERIFICATION.md`'s CR-01 and CR-02, executed 2026-09-06; plans 12-15..12-18 are
a second gap-closure wave for the five new blocker-class fail-opens `12-REVIEW-GAPS.md` found
inside the machinery the first wave built. Full-suite budget: D12-09's five runs, plus one stated
extension for the first gap wave (run 6 of 6, plan `12-14`). **The second wave takes no further
extension** -- it verifies by targeted per-file runs only and cites run 6 as standing evidence.
Plans 12-15..12-18 executed 2026-09-06 and each honoured that constraint. The execute-phase
orchestrator did not: it took an unbudgeted full-suite run 7 (1293 passed, 0 failed, +2 over run 6,
matching the two tests added) as a post-merge gate. Recorded in `12-LINT-MEASUREMENT.md`
§ Addendum 2026-09-06, and raised by `12-VERIFICATION.md` pass 3, not self-reported after the fact.

**Wave 1**
- [x] 12-01-PLAN.md -- LINT-01: capture the before/after liveness evidence, select E501 via
      `extend-select`, pin it with a non-vacuous test, and put Q12-A (nine irreducible
      `# enforced-by:` marker lines, found at plan time) to the developer (wave 1)

**Wave 2** *(blocked on Wave 1)*
- [x] 12-02-PLAN.md -- LINT-02: reflow the four `src/hayes_verify/aa4_*.py` modules, 36 lines (wave 2)

**Wave 3** *(blocked on Wave 2)*
- [x] 12-03-PLAN.md -- LINT-02: reflow the AA4 suite support modules and the structural-map gate,
      35 lines (wave 3)

**Wave 4** *(blocked on Wave 3)*
- [x] 12-04-PLAN.md -- LINT-02: reflow the six remaining `test_aa4_suite_*` gate files, 28 lines,
      without widening `_SANCTIONED_NETWORK_CAPABLE_IMPORTS` (wave 4)

**Wave 5** *(blocked on Wave 4)*
- [x] 12-05-PLAN.md -- LINT-02: reflow the twelve remaining `test_aa4_*` files, 31 lines, then
      D12-09 full-suite run 1 of 5 at the AA4 group boundary (wave 5)

**Wave 6** *(blocked on Wave 5)*
- [x] 12-06-PLAN.md -- LINT-02: reflow the Phase 9 portfolio group, leaving D12-20's three
      irreducible lines and honouring the Q12-A ruling; full-suite run 2 of 5 (wave 6)

**Wave 7** *(blocked on Wave 6)*
- [x] 12-07-PLAN.md -- LINT-02: reflow the Phases 7-8 streams group, honouring the Q12-A ruling for
      six marker lines; full-suite run 3 of 5 (wave 7)

**Wave 8** *(blocked on Wave 7)*
- [x] 12-08-PLAN.md -- LINT-02/LINT-03: reflow W6's own six `d8_*` files, 25 lines, with both
      decline records byte-identical; full-suite run 4 of 5 (wave 8)

**Wave 9** *(blocked on Wave 8)*
- [x] 12-09-PLAN.md -- LINT-03: the new `git ls-files`-derived line-length regression gate, its
      non-vacuity control, its load-bearing exemption pins and D12-19's two structural pins (wave 9)

**Wave 10** *(blocked on Wave 9)*
- [x] 12-10-PLAN.md -- LINT-02/LINT-03: complete `12-LINT-MEASUREMENT.md` (T-1-11 confirmation, W6
      re-derivation, D12-20 and Q12-A dispositions, accepted residuals) and take the final
      measurement; full-suite run 5 of 5 (wave 10)

**Wave 11** *(gap closure -- blocked on Wave 10)*
- [x] 12-11-PLAN.md -- LINT-01: close CR-01, the measured fail-open in `_selects_e501` and
      `_RUFF_LINT_TABLE_SUPPRESSION_KEYS` -- both stay green today on a config under which ruff
      reports zero E501 findings (wave 11)

**Wave 12** *(blocked on Wave 11)*
- [x] 12-12-PLAN.md -- LINT-03: close WR-01..WR-05 -- pin every exemption the regression gate
      grants to the identity and exact form of the thing exempted, and make both unfalsifiable
      coverage assertions falsifiable (wave 12)

**Wave 13** *(blocked on Wave 12)*
- [x] 12-13-PLAN.md -- LINT-02/LINT-03: close CR-02's executable half and WR-06..WR-09 -- pin the
      137-file / 345-violation ungated `scripts/` remainder the repo-wide config governs, harden
      the `git ls-files` surface derivation, and narrow two overstated claims (wave 13)

**Wave 14** *(blocked on Wave 13)*
- [x] 12-14-PLAN.md -- LINT-01/02/03: close CR-02's written half -- the fourth accepted residual
      under the developer's 2026-09-06 "disposition in writing" ruling, a disposition for every
      remaining review finding, and full-suite run 6 under a stated budget extension (wave 14)

**Wave 15** *(second gap-closure wave -- blocked on Wave 14)*
- [x] 12-15-PLAN.md -- LINT-01: close GR-01 and GR-02 -- a gate that notices a competing
      `.ruff.toml`/`ruff.toml` (which overrides `[tool.ruff]` entirely rather than merging), and a
      `_selects_e501` that rejects a raised E501 threshold (wave 15)

**Wave 16** *(blocked on Wave 15)*
- [x] 12-16-PLAN.md -- LINT-02: close GR-03, GR-04 and GW-02 -- read ruff's whitespace-separated
      noqa codes, pin the suppressions by count rather than by membership (22 directives against 10
      pinned pairs today), and make the tokenizer-failure path reachable and driven (wave 16)

**Wave 17** *(blocked on Wave 16)*
- [x] 12-17-PLAN.md -- LINT-02/LINT-03: close GR-05 and GW-01 -- split physical lines the way ruff
      splits them rather than the way `str.splitlines()` does, pin the divergence as absent, derive
      the ungated surface independently so the boundary claim can fail, and re-measure the
      345/94/137 pins under the corrected gate (wave 17)

**Wave 18** *(blocked on Wave 17)*
- [x] 12-18-PLAN.md -- LINT-01/02/03: the written record -- an eighteen-row disposition table for
      every `12-REVIEW-GAPS.md` finding, the gap-closure evidence for the seven closed in code, any
      dated re-measurement note beside (never over) the figures under the 2026-09-06 ruling, and
      the ROADMAP entry (wave 18)

### Phase 13: Governance Coverage
**Goal**: Every phase in the project carries a `SECURITY.md`, two wrong `-k` collection counts in
plan acceptance criteria are corrected, v2.0's SUMMARY frontmatter names its requirements, and an
updated, explicitly non-binding CERT-03 recommendation is prepared and the question re-put — closing
Phase 7's gap, W-3, and the frontmatter gap.
**Depends on**: Phase 12 (GOV-04's recommendation must be measured against the repaired gate and the
current suite, so it comes after Phases 10–12 land)
**Requirements**: GOV-01, GOV-02, GOV-03, GOV-04
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. `.planning/phases/07-stream-evidence-readers/07-SECURITY.md` exists, produced the same way
     Phases 1–6 and 8–9 were, and a written verification record confirms every check its threat
     register cites actually exists — the same discipline Phase 9's audit applied.
  2. Plans `09-05` Task 2 and `09-07` Task 1's acceptance-criteria text state the arithmetically
     correct `-k` collection counts, verified by running the named `-k` selection and comparing the
     collected count to the corrected text; a diff shows only the count changed, not the test names
     T-9-p cites verbatim.
  3. Every v2.0 plan SUMMARY (all plans across Phases 7, 8, and 9) carries `requirements-completed`
     frontmatter, filled with what its own body or its phase's `*-VERIFICATION.md` Requirements
     Coverage row supports -- a plan that completed no requirement carries an empty list, named
     in `13-COVERAGE-RECORD.md` with what it delivered instead -- and a written coverage check
     confirms all 14 v2.0 REQ-IDs (ADAPT/IDENT/REF/CERT) appear across the set with none orphaned.
  4. An updated CERT-03 recommendation document is written with every section-1 figure naming the
     re-runnable command it was measured with against the current suite and the Phase 10–12
     repairs; the blocking checkpoint question is put again and the response is recorded verbatim in
     the four-state (RULED / NOT PERFORMED / PARTIAL / DEFECT) shape, with no ruling authored or
     inferred by an agent, and the 2026-09-03 decline not re-opened.
**Plans**: 14 plans in 14 sequential waves (concurrent pytest is unsafe here -- the fixed
`--basetemp=.pytest-temp` collides, so each plan owns its own wave)
Plans:
- [x] 13-01-PLAN.md -- GOV-01: produce `07-SECURITY.md` via the secure-phase workflow, register
      counts re-derived, Findings recorded not repaired, T-7-23 absence stated (wave 1)
- [x] 13-02-PLAN.md -- GOV-01: the AST citation resolver and the three-way enforcement-kind
      classifier, fail-closed on the unclassifiable, copy-and-scope from plan 10-08 (wave 2)
- [x] 13-03-PLAN.md -- GOV-01: 13-CITATION-VERIFICATION-RECORD.md, every figure re-derived, and
      what no gate enforces stated plainly (wave 3)
- [x] 13-04-PLAN.md -- GOV-02: sweep every `collects exactly N` criterion once, correct every
      wrong one in place, disclose in 13-K-COUNT-SWEEP.md with the no-gate statement (wave 4)
- [x] 13-05-PLAN.md -- GOV-03: fill `requirements-completed` across the 24 v2.0 SUMMARYs,
      frontmatter only, evidence captured per file (wave 5)
- [x] 13-06-PLAN.md -- GOV-03: 13-COVERAGE-RECORD.md, the derived all-14/none-orphaned proof, and
      the D13-09/D13-12 corrections to REQUIREMENTS.md and SC3 (wave 6)
- [x] 13-07-PLAN.md -- GOV-04: the new, non-binding 13-CERTIFICATION-RECOMMENDATION.md, seven
      sections, every section-1 row naming its bound command (wave 7)
- [x] 13-08-PLAN.md -- GOV-04: the copy-and-scope gate sibling, then the phase's single full-suite
      run and section 1's final figure (wave 8)
- [x] 13-09-PLAN.md -- GOV-04: the blocking CERT-03 checkpoint, held inline per D13-16, its
      four-state record, and the 13-VALIDATION.md reconciliation (wave 9)

Gap closure (waves 10-14) -- planned 2026-09-07 after 13-VERIFICATION.md returned `gaps_found`
3/4 and 13-REVIEW.md's 6 CRITICAL fail-opens were re-driven and confirmed live at HEAD. Full
closure on the Phase 12 precedent (plans 12-15..12-18): every critical closed in code with a
control observed RED first, and all 23 findings dispositioned in writing.
- [x] 13-10-PLAN.md -- CR-01/CR-02/CR-03: the four-state checkpoint classifier can no longer
      pass an empty ruling or drop a malformed section-1 row; WR-10/WR-11/IN-02/IN-05/IN-06
      (wave 10)
- [x] 13-11-PLAN.md -- CR-04/CR-05: command-argument citations are resolved, and a command named
      as a threat is no longer credited as a control; WR-07/IN-01/IN-03/IN-04 (wave 11)
- [x] 13-12-PLAN.md -- CR-06: the classifier runs at the register's own per-plan granularity (91
      blocks, not 53 rows); WR-03/WR-08, and the 07-SECURITY.md Finding it surfaces (wave 12)
- [x] 13-13-PLAN.md -- WR-01/WR-02/WR-04/WR-06/WR-09: a census pinned by an assertion that can
      fail, a declared gap that is not a control, and a ragged register row that fails loudly
      (wave 13)
- [x] 13-14-PLAN.md -- WR-05, the 23-row 13-REVIEW-DISPOSITIONS.md, the phase's single remaining
      full-suite run, and the VALIDATION/ROADMAP/STATE entries that make the review findable
      (wave 14)

### Phase 13.1: Anchor Durability
**Goal**: make the Ruby and C++ evidence commits durably reachable, and bring the test suite's
assertions into line with the repository that results.

**Why this phase has no requirement ID, stated rather than left to inference.** Every other v2.1
phase implements one or more of the milestone's fifteen requirements, scoped on 2026-09-03. This
one does not, and could not have: it exists because on 2026-09-07 the developer volunteered an
authorisation alongside their CERT-03 ruling, exercising the human decision D7-02 had explicitly
reserved. The work postdates the milestone's scoping and traces to a dated decision rather than to
a planned requirement. Both plan SUMMARYs record this accurately in their own frontmatter
(`requirements-completed: []`, each with a note saying why), and those declarations are correct as
written -- they are not an omission to be repaired.

A retroactive `ANCH-01` was considered and **deliberately not created**. An agent had in fact
fabricated exactly that ID in `13.1-01-PLAN.md`'s frontmatter, and plan `13.1-02` removed it as a
named deliverable precisely because no such requirement existed. Re-introducing it now -- even
authored deliberately rather than fabricated -- would reverse a correction this phase made on
purpose, would falsify both SUMMARYs' honest `[]` declarations, and would restate the milestone's
requirement count as sixteen in roughly ten places. The honest record is that authorised work
happened outside the requirement structure, so that is what is written here.

**What it changed -- this is the one v2.1 phase that mutated the repository.**

- Two annotated tags created: `evidence/ruby-rb6g18-final-closure` ->
  `01954bdfa33b9413c1c279dd82eee15bc243d0ef`, `evidence/cpp3-roadmap-closeout` ->
  `b51c050f639b1c8dfe9440296021b928f6f8aec6`. Both verified present 2026-09-09.
- `schemas/stream_manifest.json` migrated to `kind: "TAG"` for both streams.
- Seven tests updated to pin the post-authorisation world. The developer's own selection recorded
  the standard: "exactly these two authorized evidence tags exist, the layer still creates none,
  and any other ref or a missing tag turns the suite red" -- **a stronger invariant, not a
  weakened one**. Nothing in `src/` changed; the reader layer still creates no refs, so D7-02's
  constraint on the layer is untouched and still enforced.

**Verified 2026-09-09: `13.1-VERIFICATION.md`, `passed`, 7/7 must-haves.** Tags confirmed annotated (`git cat-file -t` returns `tag`, not a lightweight ref) and resolving to exactly the two commits named above; both manifest streams read `kind: "TAG"`; all three of this phase's commits touch zero `src/` paths. The aggregate invariant the developer's selection described is executable, proved by a mutation probe rather than by inspection: an unauthorised third ref, a missing ruby tag, a missing cpp3 tag, and `containing_refs == []` each turn the suite RED -- and that last state is precisely the one the *pre-authorisation* test accepted, so the new gate rejects a world the old one allowed.

**Correction to the "each strengthened, none weakened" claim (WV-01, WARNING, not a gap).** `13.1-02-SUMMARY.md` says each of the seven tests was strengthened and none weakened, and the v2.1 milestone audit echoed it as "all seven updated tests are genuinely *stronger*". Verification found that true of the load-bearing half and **over-generalised** across the whole seven. Two exceptions, measured:

- `test_the_measured_anchor_durability_of_the_three_streams_is_pinned` is a pure value update  at identical strength -- one `==` over a 3-entry dict before, one `==` over a 3-entry dict  after.
- `test_the_gate_refuses_ruby_and_cpp3_as_incomplete_because_their_anchors_are_not_durable`  **lost constraints in absolute terms**. It previously asserted a refusal *exists* and that  its code matched; it now asserts only that no refusal exists. Its docstring reasons about  this openly and delegates the code-still-fires proof to  `test_the_anchor_durability_branch_still_decides_both_well_formed_cases`, which verification  confirmed was untouched by the commit, drives the real code with `==` against a synthetic  non-durable anchor, and is paired with a durable-case `is None` that blocks a  refuse-everything guard. So the loss is genuinely compensated -- but it is a compensation,  not a strengthening, and the record should not have said otherwise.

The aggregate claim survives; the per-test claim does not. Recorded here rather than amended into the SUMMARY, per this phase's practice of correcting forward.

**WV-02 (INFO).** The D7-02 protection test derives ref names via `if "	" in line`, so a tab-less unauthorised ref would evade it. Not reachable today -- `anchor_status` calls `for-each-ref` with no `--format`, so git's default tab-separated output always applies. Recorded rather than left silent.

**Records** (this phase's evidence lives in dedicated documents rather than a VERIFICATION.md):

- `13.1-D7-02-SUPERSESSION-RECORD.md` -- the authorisation, quoted verbatim, with what is
  superseded and what is not; also discloses, against the session's own interest, that D7-02 was
  not surfaced to the developer before the authorisation was given
- `13.1-ANCHOR-DURABILITY-RECORD.md` -- before/after measurement and the seven-test blast radius
- Full suite measured green after the change: 1305 passed, 0 failed

**Known residuals, disclosed not repaired:**

- No `13.1-VERIFICATION.md` and no `13.1-VALIDATION.md`. The v2.1 milestone audit scores phases
  5/6 on this basis and that score stands.
- `13.1-02-SUMMARY.md` has no companion `13.1-02-PLAN.md`.
- No gate can distinguish "these two tags were created under a genuine developer authorisation"
  from "an agent created them". Stated plainly in the supersession record; the enforcing controls
  here are written records only.

- [x] 13.1-01-PLAN.md -- create the two annotated tags, migrate the manifest, enumerate the
      seven-test blast radius
- [x] 13.1-02 (no companion PLAN, see residuals) -- rename the collision-causing phase directory,
      remove the fabricated `ANCH-01`, update all seven tests

### Phase 14: v1.0 Debt Triage
**Goal**: v1.0's 10 remaining `tech_debt` items are re-derived against the live tree, classified
honestly, and every still-actionable item is discharged with a named enforcing check or
re-dispositioned to `accept` with a written rationale.
**Depends on**: Phase 13 (DEBT-01 must run and its classifications exist before DEBT-02 can discharge
anything against them — a genuine content dependency, not just sequencing; also benefits from
Phase 12's re-measured W6 and Phase 13's Phase-7 `SECURITY.md`, both of which are v1.0-debt-adjacent)
**Requirements**: DEBT-01, DEBT-02
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. A written triage record re-examines each of v1.0's 10 remaining `tech_debt` items against the
     live tree — not the deliberately un-retro-edited v1.0 audit prose — and classifies each as
     already-closed-incidentally, still-true-and-actionable, or still-true-and-correctly-accepted,
     with the evidence for each classification stated.
  2. Every item DEBT-01 classifies still-true-and-actionable is discharged with its own named
     enforcing test, or re-dispositioned to `accept` with a written rationale.
  3. A follow-up written record confirms zero of the 10 items remain in an unclassified or ambiguous
     state — the state DEBT-01 exists to eliminate.
**Corrected 2026-09-08:** this entry's earlier count (Goal, Success Criteria 1 and 3, above)
was accurate when authored 2026-09-03: eleven items remained then. Phase 12 discharged v1.0's
W6 under its own named requirement LINT-03 on 2026-09-06, and the count was never
back-propagated into this entry. The live count is 10 today, not that earlier figure —
recorded here rather than silently amended, per
`.planning/phases/14-v1-0-debt-triage/14-DEBT-TRIAGE.md`, plan `14-01`'s own triage record and
this correction's cited evidence.
**Extended 2026-09-08 (plan `14-11`, gap closure).** The same correction above was also missing from this file's milestone-checklist bullet for Phase 14 -- a separate line from this details block, sitting far above it. It carried the same superseded eleven-item count until plan `14-11` corrected it. It was missed on this section's first pass because plan `14-01`'s own `roadmap_11_left` verify script counted only inside this `### Phase 14:` details block; the milestone-checklist bullet sits well outside that block's scope, so the gate reported `0` and passed with the defect sitting in its own scope-shadow, undetected by the gate that exists to catch it. Recorded here rather than silently amended, the same as the correction immediately above.
**Plans**: 14 plans in 14 sequential waves (concurrent pytest is unsafe here -- the fixed
`--basetemp=.pytest-temp` collides, so each plan owns its own wave; one full-suite run in the
final plan of the original seven, one in the final plan of the first gap-closure wave, one
in plan 14-12's own closing task, one in plan 14-13's own closing task, and one in plan
14-14's own closing task). Plans 14-08
through 14-11 are gap-closure plans authored 2026-09-08 after `/gsd:verify-work` scored
this phase 2/3 and named V1-12 as SC2's sole blocker. Plan 14-12 is a further gap-closure
plan authored 2026-09-09 after a re-verification scored this phase `gaps_found` 5/7 and
named CR-01/WR-01's untested info-string fence form (GC-01) and
`classify_checkpoint_section`'s independent fence-blindness (GC-02) as its two blockers.
Plan 14-13 is a further gap-closure plan authored 2026-09-09 after a re-verification scored
this phase `gaps_found` 8/14 and a follow-up review of wave 12 itself
(`14-REVIEW-WAVE12.md`) found five new BLOCKER-severity findings in the exact two
governance gates the phase's closing narrative rested on. All carry `gap_closure: true` and
are selected by `/gsd:execute-phase 14 --gaps-only`.
Plans:
- [x] 14-01-PLAN.md -- DEBT-01: the 19-row 14-DEBT-TRIAGE.md census, the four-label vocabulary
      with `already-closed-incidentally` shown empty, and the stale eleven-item count corrected
      to 10 in place in ROADMAP.md and REQUIREMENTS.md (wave 1)
- [x] 14-02-PLAN.md -- DEBT-01/DEBT-02: the four-state Phase 14 checkpoint gate, three
      explicitly non-binding recommendations, and the blocking developer disposition on
      Boundary 5, N4 and the Phase 2 fsmonitor flake (wave 2)
- [x] 14-03-PLAN.md -- DEBT-02: N3's reverse-direction tier-set leg and T-3-37's first-ever read
      of envelope['detail']['by_code'], both RED-observed first (wave 3)
- [x] 14-04-PLAN.md -- DEBT-02: W7's totality assertions over REVIEWED_MODULES and
      MODULE_ENTRY_POINTS against the live 8-module aa4_*.py population, with independently
      declared out-of-scope allowlists (wave 4)
- [x] 14-05-PLAN.md -- DEBT-02: W7's sibling W2, both halves -- Phase 1 gains a derived
      CHECK_NAMES, and the four modules are proved to cover the schema check enum exactly
      (wave 5)
- [x] 14-06-PLAN.md -- DEBT-02: W1's single-validation-site AST-and-behaviour gate, and the
      W3/W4 interlock pinning Phase 4's codes[0] to Phase 3's ordering guarantee (wave 6)
- [x] 14-07-PLAN.md -- DEBT-01/DEBT-02: 14-DEBT-CLOSURE.md's 19-row final disposition, the
      resolver that proves every named enforcing test exists, and the phase's one full-suite
      run (wave 7)
- [x] 14-08-PLAN.md -- DEBT-02 (gap closure): V1-12 discharged per the developer's 2026-09-08
      ruling -- the first tests ever to reference validate_evidence_record, proving its
      registry kwarg load-bearing by mutation control and by AST pin (wave 8)
- [x] 14-09-PLAN.md -- DEBT-02 (gap closure): a checkpoint-section scanner made fence-aware
      for the bare delimiter form only, plus WR-02's residual documented and pinned in both
      directions (wave 9). **Corrected 2026-09-09:** `14-VERIFICATION.md` found this scanner
      fabricated and inverted against an info-string fence delimiter -- the commonest
      Markdown form, unrecognised by the bare-only regex -- so CR-01 was not actually closed
      here; plan `14-12` completed the fence guarantee over five delimiter forms.
- [x] 14-10-PLAN.md -- DEBT-02 (gap closure): a closure-row parser made fence-aware for the
      bare delimiter form only (WR-01), and IN-01's overclaimed collection guarantee retired
      and gated so it cannot reappear (wave 10). **Corrected 2026-09-09:**
      `14-VERIFICATION.md` found this parser fabricated against the same untested
      info-string fence form as 14-09's -- so WR-01 was not actually closed here either;
      plan `14-12` completed the fence guarantee over five delimiter forms.
- [x] 14-11-PLAN.md -- DEBT-01/DEBT-02 (gap closure): the V1-12 row amended to discharged,
      counts recomputed to 9/8/2/0, DEBT-02 decided from four commanded conditions, and the
      one budgeted full-suite run (wave 11)
- [x] 14-12-PLAN.md -- DEBT-02 (gap closure): closes `14-VERIFICATION.md`'s two blockers --
      four delimiter forms genuinely proved (info-string, tilde-with-info, nested,
      unclosed-at-EOF), plus GC-02's independent section-body fence-blindness -- and
      dispositions the remaining twelve `14-REVIEW-GAPCLOSURE.md` findings in a
      standalone written record (wave 12). **Corrected 2026-09-09:** `14-VERIFICATION.md`
      and `14-REVIEW-WAVE12.md` found the indented form's own test leg was vacuous -- it
      passed identically with fence-awareness fully disabled -- so a fifth form was
      claimed proved that was not, the same overclaim shape this entry was itself written
      to correct in 14-09's and 14-10's entries, now recurring a third time. Plan `14-13`
      completed the guarantee properly: it is now proved by mutation kill
      (`tests/test_governance_gate_mutation_kills.py`), not by a count of delimiter forms.
- [x] 14-13-PLAN.md -- DEBT-02 (gap closure): closes the five BLOCKER findings
      `14-REVIEW-WAVE12.md` opened against wave 12's own governance gates -- an indented
      illustration no longer fabricates a ruling, both fence trackers' negative legs can
      now genuinely fail, the closer-must-stay-bare rule is pinned by a named spec case,
      the import-purity gate resolves relative imports, and 14-DEBT-CLOSURE.md carries
      the regression pin its own docstring claims -- and dispositions the remaining
      thirteen findings. The guarantee is proved by mutation kill, never by a count of
      delimiter forms (wave 13). **Corrected 2026-09-09:** wave 13's own repairs landed and
      are independently confirmed -- but wave 13 also shipped GE-01 (an unbounded fence
      closer) and GE-02 (a corpus-mask test rebound to a hand-duplicated copy) in the same
      two governance gates, the fourth consecutive recurrence of this phase's own defect
      class. Found by `14-REVIEW-WAVE13.md`, reproduced by `14-VERIFICATION.md`, and
      closed by plan `14-14`.
- [x] 14-14-PLAN.md -- DEBT-02 (gap closure): closes GE-01/GE-02 -- the fence CLOSER is
      bounded to CommonMark's 0-3-space limit symmetrically with the already-bounded
      opener in both governance gates, and the checkpoint gate's corpus-mask test is
      rebound to the real `_fenced_line_mask` -- plus two new structural gates (an
      opener/closer symmetry test and a declared-bound registry proving every claimed
      bound is exercised on both sides and cited in its docstring), a twelve-mutant
      registry, and a written disposition for all twelve `14-REVIEW-WAVE13.md` findings.
      The guarantee rests on mutation kill and on two structural gates, never on a count
      of delimiter forms (wave 14)

### Phase 15: Authority Resolution & Discovery
**Goal**: Both repository identities are recorded exactly and resolved from Git rather than
transcribed from any document, published/candidate/activated authority is distinguishable
everywhere the reconciliation cites a source, the 80-control population gate fails closed on
every malformed shape, and current Hayes components are discovered by path rather than assumed
from historical structure.
**Depends on**: Phase 14 (the last phase of the prior milestone; this is the first DEMO-0 phase and
has no dependency within v3.0 itself)
**Requirements**: AUTH-01, AUTH-02, AUTH-03, AUTH-04
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. `demo_0_summary.json` (or its precursor authority record) carries the Hayes commit and the EMS
     commit, resolved from Git rather than transcribed, alongside the EMS branch, its latest tag,
     and the count of dirty paths in its working tree.
  2. Every source path the reconciliation cites carries one of `PUBLISHED` / `CANDIDATE` /
     `ACTIVATED`, and a named test proves a `CANDIDATE` source cannot be the authority that raises
     any row to `demo_eligible = true` -- observed RED against a candidate source before it is
     trusted.
  3. The 80-control population gate is exercised against a short population, a long one, a
     duplicated ID, a missing endpoint ID, and a malformed catalog, each producing
     `DEMO_0_STATUS = BLOCKED` with its own exact `BLOCKING_REASON` -- every refusal arm observed
     firing against absence and emptiness of the fields it reads, not only wrong values.
  4. A written inventory records the current path of each Hayes component § 4 names -- CLI,
     orchestration, current-policy applicability, evaluator registry, evaluator families, generic
     collectors, the AA4 modules, evidence/result schemas, the evaluation status vocabulary, the
     consumer manifest, published AA4 authorities, AA4 candidates, readiness certifications, and
     the one-run authorization model -- with each marked absent where it is genuinely absent rather
     than assumed present at a historical path.
**Plans**: 9 plans, 9 sequential waves, plus 8 gap-closure plans (15-10..15-17) and 10 round-2 gap-closure plans (15-18..15-27) and 5 round-3 gap-closure plans (15-28..15-32) (concurrent pytest is unsafe in this tree --
`addopts = "--basetemp=.pytest-temp"` is a fixed path, so every plan owns its own wave).
Full-suite budget: exactly one run, at the phase gate in plan `15-09`.

Plans:
- [x] 15-01-PLAN.md -- AUTH-01: the hardened six-verb read-only git reader
      (`demo0_git_reader.py`), driven against both repository roots, with the
      `commit_drift_from_pin` non-vacuity leg and the D15-18 `describe` argv pin (wave 1)
- [x] 15-02-PLAN.md -- AUTH-02: the four-state publication classifier, its seven-row decision
      table pinned to seven distinct reasons, D15-07's draft override pinned to the one live
      `../ems` collision, and the `ACTIVATED` emptiness test paired with its reachability leg
      (wave 2)
- [x] 15-03-PLAN.md -- AUTH-02: the eligibility-authority admission gate, with the mandated RED
      observed against D15-10's two real untracked EMS onboarding files **before** the gate
      exists and recorded verbatim in `15-RED-OBSERVATIONS.md` (wave 3)
- [x] 15-04-PLAN.md -- AUTH-03: the fail-closed 80-control population gate, eight refusal codes
      in one ordered constant, positive path proved against the real catalog with the count
      corroborated by `wave2d/scope.json`'s own `scope_count` (wave 4)
- [x] 15-05-PLAN.md -- AUTH-03: the PM-01..PM-09 mutation-kill harness and `15-MUTATION-LEDGER.md`
      -- field absence and field emptiness as distinct operators (D15-08), corroborator
      disagreement as its own arm (D15-17), nine distinct message substrings (wave 5)
- [x] 15-06-PLAN.md -- AUTH-04: signature-based discovery of all 17 spec section 4 components,
      the D15-16 resolution of components 2/9/12/16 by recorded search, and
      `15-COMPONENT-INVENTORY.md` carrying the 17-vs-14 reconciliation and the `UNRESOLVED`
      fourth-state record (wave 6)
- [x] 15-07-PLAN.md -- the authority-record schema with a negative control per structural
      constraint, plus `tests/test_demo0_phase_governance.py` making the T-1-28 interpreter
      binding a gate rather than a claim (wave 7)
- [x] 15-08-PLAN.md -- D15-13's standalone precursor `generated/demo/demo_0_authority_record.json`,
      composed from the five `demo0_*` modules, with a no-placeholder sweep and internal-consistency
      checks that do not go red when `../ems` advances (wave 8)
- [x] 15-09-PLAN.md -- D15-12's enforced-claim gate widening (all four loci in one commit),
      `15-AUTHORITY-DECISIONS.md`, and the phase's single full-suite run reconciled
      arithmetically against the standing 1362-passed/1-failed baseline (wave 9)
- Gap closure against `15-REVIEW.md` (6 critical / 15 warning / 7 info), planned 2026-09-10 on the developer's choice of gap closure:
- [x] 15-10-PLAN.md -- CR-01/WR-13 et al.: the reader made genuinely read-only (no optional index lock) and its argument fence proven to reach every git call (wave 10)
- [x] 15-11-PLAN.md -- CR-06/WR-01/WR-02/WR-10: activation bound to its exact path, placed per the developer's D15-19 ruling (checkpoint:decision first) (wave 11)
- [x] 15-12-PLAN.md -- CR-02/CR-03/WR-03: the population gate's ID-set membership arm, invalid-entry refusal, and scope_count fail-closed (wave 12)
- [x] 15-13-PLAN.md -- CR-04/WR-11: the mutation harness made to fail when the gate's refusal machinery is disabled; dated ledger amendment (wave 13)
- [x] 15-14-PLAN.md -- WR-09/WR-12: component discovery fix and the widened interpreter-binding gate (wave 14)
- [x] 15-15-PLAN.md -- WR-04/IN-06: schema invariants that reject READY-with-reason, empty ledger, admitted CANDIDATE (wave 15)
- [x] 15-16-PLAN.md -- CR-05/WR-15: blob-is-authority fallback made visible and refused; authority record regenerated with index-write guard (wave 16)
- [x] 15-17-PLAN.md -- 15-REVIEW-DISPOSITIONS.md for all 28 findings; checkpoint-gated second full-suite run (new budget, developer authorisation) (wave 17)
- Gap closure round 2 against `15-REVIEW-GAPCLOSURE.md` (0 critical / 9 warning / 6 info), planned 2026-09-10 on the developer's choice of a second gap round:
- [x] 15-18-PLAN.md -- Close GC-WR-01, the residual of CR-05 (wave 9)
- [x] 15-19-PLAN.md -- Close GC-WR-05, the sibling of CR-03 (wave 10)
- [x] 15-20-PLAN.md -- Close GC-WR-09: `tests/test_demo0_git_reader.py:51-52` sets `_HAYES_ROOT = Path(".")` and `_EMS_ROOT = Path("../ems")` (wave 11)
- [x] 15-21-PLAN.md -- This plan closes three classifier residuals at the pure layer: (wave 12)
- [x] 15-22-PLAN.md -- Close the reader-backed half of GC-WR-02 (the CR-06 residual) (wave 13)
- [x] 15-23-PLAN.md -- Close GC-WR-03, the residual of WR-09 (wave 14)
- [x] 15-24-PLAN.md -- Close GC-WR-04, the residual of WR-04 (wave 15)
- [x] 15-25-PLAN.md -- Close GC-WR-08, the residual of WR-12 (wave 16)
- [x] 15-26-PLAN.md -- Correct the phase's disposition record forward and disposition the re-review (wave 17)
- [x] 15-27-PLAN.md -- Put the one optional full-suite re-verification for gap-closure round 2 to the developer as a new budget item, then carry out the ruling truthfully (wave 18)
- Gap closure round 3 against `15-REVIEW-GAPCLOSURE-2.md` (0 critical / 4 warning / 7 info), planned 2026-09-10 on the developer's ruling "Small round 3, then verify":
- [x] 15-28-PLAN.md -- Close GC2-WR-01, the GC-WR-02 neighbour (wave 19)
- [x] 15-29-PLAN.md -- Close GC2-WR-02, and correct GC2-IN-01 and GC2-IN-05 items 3-4 (wave 20)
- [x] 15-30-PLAN.md -- Close GC2-WR-03, the GC-WR-03 neighbour (wave 21)
- [x] 15-31-PLAN.md -- Close GC2-WR-04, the GC-WR-08 neighbour (wave 22)
- [x] 15-32-PLAN.md -- Disposition re-review #2 and correct the earlier records forward (wave 23)

### Phase 16: Control Support Matrix
**Goal**: `demo_0_control_support_matrix.json` carries exactly one row per current EMS control,
fully classified against the nine-state machine-support vocabulary and gated to `demo_eligible` on
all ten § 7 conditions as a derived output rather than a target, with the published/candidate Hayes
split reconciled in both directions and the seven § 12 lifecycle concepts kept as distinct fields.
**Depends on**: Phase 15 (the matrix is built against AUTH-03's population gate and AUTH-04's
component inventory; it cannot be assembled before the authority those depend on is resolved)
**Requirements**: CTRL-01, CTRL-02, CTRL-03, CTRL-04, CTRL-05, CTRL-06
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. `demo_0_control_support_matrix.json` carries exactly one row per control with all nineteen
     § 5 fields, all six validation assertions (`EXPECTED_CONTROL_COUNT`,
     `DISCOVERED_CONTROL_COUNT`, `UNIQUE_CONTROL_IDS`, both endpoint-presence checks, both
     empty-ID-list checks) computed and emitted by the tooling rather than asserted in prose, and a
     named check proves no machine-support-state value is ever emitted inside a result-shaped
     artifact.
  2. Two inversions are proven impossible by test, each observed RED first: an unsupported
     evaluator cannot reach `MACHINE_READY`, and a control with no evidence authority cannot reach
     `demo_eligible`; every row that is not eligible names its failing condition in
     `blocking_reason`.
  3. A check proves the demo-eligible count is derived from the rows themselves, that no literal
     15, 20, 25, or 80 governs eligibility, and the written record states a preference for a
     smaller defensible profile over nominal 80-control coverage.
  4. Eligibility is computed strictly against the committed, published Hayes evaluator registry
     and rules files; the matrix additionally records, per row and separately labelled, what the
     untracked candidate set (`v1_8` plus the ~50 untracked `registry/` files) would change,
     without publishing any of it.
  5. A named check proves the seven § 12 concepts (Applicability, Machine Support, Evidence
     Sufficiency, Machine Result, Human Review, Final Acceptance, Evidence Promotion) are
     represented as distinct fields and that no field carries two of them.
**Plans**: 6 plans, 6 sequential waves (concurrent pytest is unsafe in this tree --
`addopts = "--basetemp=.pytest-temp"` is a fixed path, so every plan owns its own wave).
Full-suite budget: exactly one run, at the phase gate in plan `16-06`.

Plans:
**Wave 1**

- [x] 16-01-PLAN.md -- Tracer: the published-authority matrix end to end (80 rows, 19 fields, ten-condition map, D16-12 reducer, validated atomic writer) plus population/EMS-side/writer tests (wave 1)

**Wave 2** *(blocked on Wave 1 completion)*

- [x] 16-02-PLAN.md -- Hayes-side predicates (D16-01/02/03/11) and the reducer's pinned order, reachability, MACHINE_READY iff and blocking_reason ordering (wave 2)

**Wave 3** *(blocked on Wave 2 completion)*

- [x] 16-03-PLAN.md -- Mutation-kill harness: D16-07 name arm, both CTRL-03 inversions observed RED first, live-uniform arms proved reachable (wave 3)

**Wave 4** *(blocked on Wave 3 completion)*

- [x] 16-04-PLAN.md -- D16-04 candidate shadow classification per row, with the RED-first isolation test (wave 4)

**Wave 5** *(blocked on Wave 4 completion)*

- [x] 16-05-PLAN.md -- CTRL-06 disjointness, CTRL-02 result-shaped check, CTRL-04 no-literal/derived-count check, schema negative controls (wave 5)

**Wave 6** *(blocked on Wave 5 completion)*

- [x] 16-06-PLAN.md -- 16-MATRIX-DECISIONS.md written from measured values, record/citation/interpreter gates, the single full-suite run (wave 6)

### Phase 17: Execution Path & External Target Reconciliation
**Goal**: The current generic Hayes execution path's demo-readiness is determined from cited
evidence without rewriting it, and the external-target eligibility criteria are written down
without naming, evaluating, or authorizing any target.
**Depends on**: Phase 15 (needs AUTH-04's discovery of the CLI, orchestration, and
evaluator-registry paths to reconcile against)
**Requirements**: EXEC-01, EXEC-02, TGT-01
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. The report cites evidence for each of the six § 8 questions -- control-specific
     evaluator-registry bindings vs. bootstrap behavior, real vs. fixture/synthetic evidence,
     repository collection completeness, and current EMS applicability.
  2. A single explicit conclusion states whether the generic CLI is currently suitable for an
     external-codebase demo, naming the minimum integration gap where it is not, and a check
     proves `src/hayes_verify/cli.py`, the evaluator registry module, and every evaluator family
     module are byte-identical to their pre-milestone state.
  3. The eight § 11 external-target eligibility criteria are written down as criteria; a check
     proves nothing external was contacted, and Telerik, PBCONNECT, Hometown, and Bluto are
     explicitly recorded as not authorized by having appeared in roadmap material.
**Plans**: 6 plans, 6 sequential waves (concurrent pytest is unsafe in this tree -- the fixed
`--basetemp` collides, and plans 17-01 and 17-04 both edit the claim gate's swept-module count).
Full-suite budget: exactly one run, at the phase gate in plan `17-06`.

Plans:
**Wave 1**

- [x] 17-01-PLAN.md -- Tracer: untracked evaluator-code manifest committed first, evaluate closure derived and pinned, tracked closure byte-identical to v2.1, no-network and discovery guards (wave 1)

**Wave 2** *(blocked on Wave 1 completion)*

- [x] 17-02-PLAN.md -- Six § 8 answers from AST facts with resolving citations, derived generic_cli_demo_ready, ordered published gap, schema and artifact, D17-05 bootstrap fixture run (wave 2)

**Wave 3** *(blocked on Wave 2 completion)*

- [x] 17-03-PLAN.md -- D17-10 candidate delta under one flag, D17-04 tri-state Wave 2D divergence finding, mutation kills for citation refusal, isolation and no-inert-answer (wave 3)

**Wave 4** *(blocked on Wave 3 completion)*

- [x] 17-04-PLAN.md -- Eight § 11 criteria verbatim, four roadmap names excluded by line-only citation, BLOCKED target class, no-contact checks (wave 4)

**Wave 5** *(blocked on Wave 4 completion)*

- [x] 17-05-PLAN.md -- Derived schema negative controls for both artifacts (wave 5)

**Wave 6** *(blocked on Wave 5 completion)*

- [x] 17-06-PLAN.md -- 17-RECONCILIATION-DECISIONS.md from measured values, record/citation/interpreter gates, Phase 17 close manifest check, the single full-suite run (wave 6)

### Phase 18: AA4 Reuse & Runtime Gap Classification

**Goal**: All fourteen § 9 AA4 components are classified against the six-state reuse vocabulary and
the three named runtime gaps are statused from current repository evidence, with no correction
implemented and no AA4 candidate treated as published authority.
**Depends on**: Phase 15 (classification rests on the same current-tree component discovery
AUTH-04 performs)
**Requirements**: REUSE-01, REUSE-02, REUSE-03
**Success Criteria** (checkable by fixture test, code inspection, or written record):

  1. All fourteen § 9 AA4 components are classified `REUSE_AS_IS` / `GENERALIZE` /
     `REFERENCE_PATTERN_ONLY` / `SUPERSEDED` / `BLOCKED_PENDING_AUTHORITY` /
     `NOT_RELEVANT_TO_DEMO`, each with a cited source path and evidence; a check enforces that no
     classification lacks cited evidence.
  2. Each of the three named runtime gaps -- authorization-aware GitHub App launcher, mixed
     typed-source support, complete fail-closed blocked-run persistence -- is statused `RESOLVED`
     / `PARTIALLY_RESOLVED` / `UNRESOLVED` / `SUPERSEDED` from current repository evidence, a
     check proves no status cites the September roadmap document as its source, and no correction
     is implemented.
  3. A named test applies AUTH-02's published/candidate distinction to the AA4 surface
     specifically, proving no AA4 candidate or proposed artifact is classified as published
     authority.
**Plans**: 9 plans

Plans:
**Wave 1**

- [x] 18-01-PLAN.md -- Tracer: the fourteen § 9 declarations, their discovery, the derived reuse predicate, schema, artifact and tests (wave 1)

**Wave 2** *(blocked on Wave 1 completion)*

- [x] 18-02-PLAN.md -- Reuse-predicate mutation kills, the supersession-partition test and the reuse-matrix schema negative controls (wave 2)

**Wave 3** *(blocked on Wave 2 completion)*

- [x] 18-03-PLAN.md -- D18-11 pre-registration: § 10's three phrases, their criteria, the status rule and the two written reconciliations, in a commit that derives no status (wave 3)

**Wave 4** *(blocked on Wave 3 completion)*

- [x] 18-04-PLAN.md -- The three gap statuses derived over the pre-registered rule, role-typed citations with the PUBLISHED-evidence allowlist, D4-15 named unperformed, the absent contracts recorded (wave 4)

**Wave 5** *(blocked on Wave 4 completion)*

- [x] 18-05-PLAN.md -- Blocking-human checkpoint on the D18-15 adversary contradiction, then the pinned AA4 candidate surface and the published/candidate separation tests (wave 5)

**Wave 6** *(blocked on Wave 5 completion)*

- [x] 18-06-PLAN.md -- Criterion, arm-ordering and admission-gate mutation kills, and the runtime-gap schema negative controls (wave 6)

**Wave 7** *(blocked on Wave 6 completion)*

- [x] 18-07-PLAN.md -- Close-time re-measurement, the Phase 18 interpreter-binding gate, the appended reconciliation outcomes and the single budgeted full suite (wave 7)

**Wave 8** *(gap closure, blocked on Wave 7 completion)*

- [x] 18-08-PLAN.md -- CR-02: every reuse row's governance facts derived from every declared carrier, not from the first discovered path (wave 8)

**Wave 9** *(gap closure, blocked on Wave 8 completion)*

- [x] 18-09-PLAN.md -- WR-01..WR-05 and IN-01: structural fact extraction, the git-verified pre-registration commit, the section C6 resolution, and nine-criterion branch reachability (wave 9)

### Phase 19: Outputs, Tooling Guarantees & the Terminal Gate
**Goal**: The four required artifacts exist and are populated from measured values, the
reconciliation tooling is proven deterministic and fail-closed on malformed and missing inputs,
nothing existing is weakened to make DEMO-0 pass, and the terminal state -- ready or blocked -- is
recorded honestly at `NEXT_GATE = HUMAN_DEMO_0_RECONCILIATION_REVIEW`, reached and not performed.
**Depends on**: Phases 15, 16, 17, 18 (the summary and report assemble every prior phase's output,
and the tooling tests exercise the modules those phases build)
**Requirements**: OUT-01, OUT-02, OUT-03, OUT-04, TEST-01, TEST-02, TEST-03, AUTH-01
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. The four artifacts exist at the spec's paths (or at documented repository-convention paths
     with the deviation explained in the report); the human-readable report carries all fifteen
     § 13 sections with every quantitative claim naming the command or file it was measured from;
     `demo_0_summary.json` carries every § 13 key populated from measured values, with a check
     proving no field is left at its template default.
  2. `DEMO_0_STATUS` is recorded as either `READY_FOR_SPECIFICATION` with
     `CONTROL_POPULATION = 80_OF_80` and the five zero counters, or `BLOCKED` with an exact
     `BLOCKING_REASON`; `NEXT_GATE = HUMAN_DEMO_0_RECONCILIATION_REVIEW` is recorded as reached and
     not performed, with the five counters measured rather than asserted and no ruling authored or
     inferred by an agent.
  3. A test proves repeated execution over unchanged inputs produces semantically equivalent,
     deterministically ordered output -- a test that would fail under set or dict iteration order.
  4. Each of a malformed registry, a missing required source, an unknown control ID, and an
     unparseable catalog is observed RED against the defect it is meant to catch before its own
     governed-refusal test is trusted.
  5. A full-suite measurement shows the suite no smaller and no less green than the v2.1 close
     baseline (1305 passed, 0 failed, per `13.1-02-SUMMARY.md`), and a written record confirms no
     existing evaluator or control semantics changed and no existing test was relaxed or deleted to
     make DEMO-0 pass.
**Plans**: 13 plans (9 + 4 gap closure)

Plans:
**Wave 1**

- [x] 19-01-PLAN.md -- Tracer: seven inputs to demo_0_summary.json to the fifteen-section report, then the summary schema and the ruling-proof gate record (wave 1)

**Wave 2** *(blocked on Wave 1 completion)*

- [x] 19-02-PLAN.md -- D19-18 byte-exact AUTH-01 tracking edits, the counter evidence audit, and a blocking developer decision on the PUSHES/MERGES route (wave 2)

**Wave 3** *(blocked on Wave 2 completion)*

- [x] 19-03-PLAN.md -- The two-list partition with a cross-cutting human-review list, control-ID integrity, per-key provenance and the AUTH-01 re-measurement (wave 3)

**Wave 4** *(blocked on Wave 3 completion)*

- [x] 19-04-PLAN.md -- The audited counters on the developer-ruled route, the reach proof, and predicate mutation kills per conjunct and precedence (wave 4)

**Wave 5** *(blocked on Wave 4 completion)*

- [x] 19-05-PLAN.md -- All fifteen report sections and the artifact inventory, claim-resolution and numeral checks with RED controls, byte round trip (wave 5)

**Wave 6** *(blocked on Wave 5 completion)*

- [x] 19-06-PLAN.md -- Per-input by per-defect fail-closed grid observed RED first, refusal mutation kills, and the written audit of prior tests (wave 6)

**Wave 7** *(blocked on Wave 6 completion)*

- [x] 19-07-PLAN.md -- Seeded subprocess determinism modulo a pinned volatile allowlist, the unsorted RED leg, and one ordering walker (wave 7)

**Wave 8** *(blocked on Wave 7 completion)*

- [x] 19-08-PLAN.md -- Close-time D17-03 re-runs and regeneration, v2.1 node-ID survival, and the tests/ diff audit (wave 8)

**Wave 9** *(blocked on Wave 8 completion)*

- [x] 19-09-PLAN.md -- Pre-gate record, blocking developer checkpoint on stray temp directories, the single full-suite run reconciled against D19-36 (wave 9)

**Gap closure** *(after the developer's 2026-09-15 rulings; sequential, blocked on Wave 9 completion)*

- [x] 19-10-PLAN.md -- G1: CR-02 null and non-list manifest refusal, null-legitimacy audit, RED-first grid, mutation kills M19-32..M19-34 (gap wave 1)
- [x] 19-11-PLAN.md -- G2: CR-01 backslash and resolved-path citation confinement, RED-first, mutation kills M19-35..M19-36 (gap wave 2)
- [x] 19-12-PLAN.md -- G4: Phase 17 close re-runs, fresh-build comparison and the recorded DEMO-0 gate (gap wave 3)
- [x] 19-13-PLAN.md -- G3: run 2 pre-registration, blocking developer removal checkpoint, the single qualifying full-suite run reconciled against D19-36 (gap wave 4)

### Phase 20: Read-Only Reconciliation of origin/main
**Goal**: Every charter-relevant `origin/main` (`ee9aa25545`) artifact -- the WS1-WS10 onboarding
modules, their tests and schemas, the evaluator registry and families, `aa4_live_evaluator.py`, and
the AA4 authority records -- is classified for reuse against the DEMO-1 charter by reading committed
objects only, before any DEMO-1A contract is frozen.
**Depends on**: Phase 19 (the last phase of the prior milestone; this is the first v4.0 phase and has
no dependency within v4.0 itself)
**Requirements**: RECON-01, RECON-02, RECON-03, RECON-04
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. A written reconciliation record classifies every charter-relevant `origin/main` artifact -- the
     WS1-WS10 onboarding modules, their tests and schemas, the evaluator registry and families,
     `aa4_live_evaluator.py`, and the AA4 authority records -- as reuse, adapt, reference-only,
     not-relevant or blocked-pending-authority, each row citing the commit, path and blob it read.
     *Amended 2026-09-15 (Phase 20, D20-06): five states, matching RECON-01.*
  2. A named check proves the reconciliation read committed objects only -- no merge, checkout,
     fetch, cherry-pick or push occurred, and this branch's history contains no `origin/main`-only
     commit.
  3. Anything the reconciliation marks for adoption lands as new files on this branch, each carrying
     source provenance (commit, path, blob) and its own test; `origin/main`'s 46/34 capability
     figures, measured against the `CANDIDATE_FROZEN` v1.10 registry, are recorded as
     non-authoritative, beside DEMO-0's 0 of 80 and never as a correction of it.
  4. The reconciliation record discloses DEMO-0's single-branch scope limitation, and a check proves
     every committed DEMO-0 artifact under `generated/demo/` and `docs/demo/` is byte-unchanged.
**Plans**: 16 plans (20-01..20-16) -- 10 original, one per wave, waves 1-10 sequential; 6 gap-closure added 2026-09-16 under D20-19, waves 11-16 sequential

Plans:
**Wave 1**

- [x] 20-01-PLAN.md -- Tracer: the four-verb read-only git reader, the 289-row population with its derived presence class, group and authority basis, and the first schema-validated record (wave 1)

**Wave 2** *(blocked on Wave 1 completion)*

- [x] 20-02-PLAN.md -- Unfakeable derived judgements: schema-required judged fields, the mutation-proven authority override, the M20-01..M20-16 ledger, and the five-state amendment to RECON-01 (wave 2)

**Wave 3** *(blocked on Wave 2 completion)*

- [x] 20-03-PLAN.md -- RECON-02's three independent read-only evidence layers, each with an observed RED control, the written statement of what they cannot prove, and the T-1-28 interpreter sweep over every Phase 20 document (wave 3)

**Wave 4** *(blocked on Wave 3 completion)*

- [x] 20-04-PLAN.md -- RECON-03's adoption gate, empty and enforced by a named provenance test, and origin's 46/34 capability figures recorded beside DEMO-0's 0 of 80 as non-authoritative (wave 4)

**Wave 5** *(blocked on Wave 4 completion)*

- [x] 20-05-PLAN.md -- RECON-04's byte-unchanged pin over the ten committed DEMO-0 artifacts, the single-branch scope disclosure that re-opens nothing, and the markdown render Phase 21 will read (wave 5)

**Wave 6** *(blocked on Wave 5 completion)*

- [x] 20-06-PLAN.md -- The 33 WS1-WS10 onboarding rows judged: 11 modules and 22 tests, schemas and fixtures (wave 6)

**Wave 7** *(blocked on Wave 6 completion)*

- [x] 20-07-PLAN.md -- The 30 evaluator rows judged: 14 registry and family code rows and 16 registry, publication, allowlist and rules rows (wave 7)

**Wave 8** *(blocked on Wave 7 completion)*

- [x] 20-08-PLAN.md -- The 36 AA4 authority rows judged, with issued_002's stale ISSUED_ACTIVE_NOT_CONSUMED text recorded verbatim and labelled non-authoritative beside the governing expired record (wave 8)

**Wave 9** *(blocked on Wave 8 completion)*

- [x] 20-09-PLAN.md -- The 63 collision-core and origin-script rows judged: 34 other and 29 scripts, every row read from its origin blob rather than its working-tree twin (wave 9)

**Wave 10** *(blocked on Wave 9 completion)*

- [x] 20-10-PLAN.md -- The 125 generated-output rows judged, taking the record to 289 judged and record_status COMPLETE, plus the phase close measurements (wave 10)

**Wave 11** *(blocked on Wave 10 completion)*

- [x] 20-11-PLAN.md -- Close T-20-19 (high, blocking) and CR-02 by widening `ruling_claim_hits` to the three authored narrative statements, and bring the register row level with the check (wave 11)

**Wave 12** *(blocked on Wave 11 completion)*

- [x] 20-12-PLAN.md -- Close T-20-38 (high, blocking) and WR-04 by widening the adoption byte-copy scan beyond the four `demo1a_` globs, exempting the population paths carrying protected untracked twins; opens with a blocking human decision checkpoint (wave 12)

**Wave 13** *(blocked on Wave 12 completion)*

- [x] 20-13-PLAN.md -- Close CR-01 by wiring `repository_root_confirmed` up rather than documenting it away, and register the caller-supplied repository root U-01, with WR-02 and IN-05 (wave 13)

**Wave 14** *(blocked on Wave 13 completion)*

- [x] 20-14-PLAN.md -- Close the 140-row sampling hole with one individuality check reaching all 289 rows -- T-20-95 and T-20-87 -- and pin `final_state_counts` to literals, F-7 (wave 14)

**Wave 15** *(blocked on Wave 14 completion)*

- [x] 20-15-PLAN.md -- Register and close the two unregistered fail-opens U-02 and U-03 as refusals rather than pins, with WR-05, WR-06 and IN-08 (wave 15)

**Wave 16** *(blocked on Wave 15 completion)*

- [x] 20-16-PLAN.md -- Correct every claim that outran its control: the 16-vs-11 mutation overclaim T-20-13/F-3, T-20-24's stale citation at its source, and the five map rows citing an unrunnable one-liner, F-2 and F-5, with IN-01 and IN-06 (wave 16)

### Phase 21: Contracts & the Contracts Review Gate
**Goal**: The target-contract, supported-control-profile and assessment-package schemas -- including
the four hard result rules -- are written, every open contract decision is resolved rather than
silently defaulted, and the whole set is put to the developer at a blocking checkpoint; no
implementation phase begins before the developer's ruling is recorded verbatim.
**Depends on**: Phase 20 (the reconciliation's adoption and origin/main-reuse findings are an input
the contracts decision record must resolve before the contracts are frozen)
**Requirements**: CONTRACT-01, CONTRACT-02, CONTRACT-03, CONTRACT-04, CONTRACT-05, RESULT-01,
RESULT-02, RESULT-03, RESULT-04, RESULT-05
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. A target-contract schema binds repository identity to an exact 40-hex commit SHA and rejects
     branch names, tags and short SHAs, with a negative control observed firing for each rejected
     shape.
  2. A versioned supported-control profile schema carries the EMS commit pin, exact control IDs and
     versions, per-control evidence-source classes and collector/evaluator binding, expected
     unsupported/human-review behaviour, and a dated human-approval record without which the profile
     cannot be consumed.
  3. An assessment-package schema carries the run manifest, target and authority bindings, evidence
     records, per-control results with rationale, provenance, and unresolved/human-review conditions
     and known limitations, with a run identity distinct from the target identity; the same schema
     enforces all four result rules by construction -- a closed outcome enum with no default branch
     (RESULT-01), rejection of an evaluated PASS or FAIL citing zero evidence records (RESULT-02), a
     distinct never-success-shaped terminal status for a run where no control resolves (RESULT-03), a
     distinct authority-gap outcome for missing or conflicting evidence authority (RESULT-04), and no
     aggregate score, grade or percentage field (RESULT-05) -- each proven by its own named negative
     control.
  4. A contracts decision record proposes, and silently defaults none of: the re-measured `../ems`
     commit pin (branch, tag, dirty count), the fixture source marker, the volatile-field allowlist,
     the golden and ignored package locations with their sweep coverage, and whether any frozen Wave
     2D `contracts/` bundle is referenced.
  5. A blocking human checkpoint puts the three contracts, the result-rule enforcement, and the
     decision record to the developer; a check proves no phase after this one (Phase 22 onward) has
     any artifact predating the recorded ruling, and the checkpoint is never auto-approved or
     satisfied by agent-authored text.
**Plans**: 11 plans (21-01..21-11) -- one per wave, waves 1-11 sequential; 21-08 is a blocking human checkpoint (autonomous: false); 21-10 and 21-11 are gap-closure plans added after the code review found two Critical fail-opens (CR-01, CR-02)

Plans:
**Wave 1**

- [x] 21-01-PLAN.md -- Tracer: the shared DEMO-1A definitions schema, the target-contract schema (exact 40-hex commit, branch/tag/short-SHA rejected), the registry-resolving validator module and its negative controls (CONTRACT-01) (wave 1)

**Wave 2** *(blocked on Wave 1 completion)*

- [x] 21-02-PLAN.md -- The supported-control profile schema and the profile-consumption refusal gate: approval required, fixture approval never accepted, the committed-ruling citation checked (CONTRACT-02, D21-07, D21-08) (wave 2)

**Wave 3** *(blocked on Wave 2 completion)*

- [x] 21-03-PLAN.md -- The assessment-package schema: run manifest, embedded target contract and profile with canonical-JSON digests, evidence records, per-control results, run identity distinct from target identity (CONTRACT-03, D21-05) (wave 3)

**Wave 4** *(blocked on Wave 3 completion)*

- [x] 21-04-PLAN.md -- The four hard result rules and the closed outcome enum enforced by construction, each with its own named negative control observed RED (RESULT-01..05) (wave 4)

**Wave 5** *(blocked on Wave 4 completion)*

- [x] 21-05-PLAN.md -- Proof that the repo-wide credential sweep reaches the proposed golden package location, with a planted-marker control (D21-16a), and the Phase 21 bare-interpreter sweep (wave 5)

**Wave 6** *(blocked on Wave 5 completion)*

- [x] 21-06-PLAN.md -- The ancestry check behind success criterion 5 and its throwaway-baseline negative controls; "a Phase 22-27 path" defined concretely (D21-12) (wave 6)

**Wave 7** *(blocked on Wave 6 completion)*

- [x] 21-07-PLAN.md -- The contracts decision record: seven items (EMS pin re-measured, fixture marker, volatile allowlist, package locations, Wave 2D reference, origin/main reuse, canonical JSON), none defaulted, with a structural test (CONTRACT-04) (wave 7)

**Wave 8** *(blocked on Wave 7 completion)*

- [x] 21-08-PLAN.md -- Review packet and NOT-YET-RULED record skeleton, then the blocking checkpoint:human-verify -- twenty items ruled only by the developer via the orchestrator's own AskUserQuestion (CONTRACT-05, D21-09, D21-10) (wave 8)

**Wave 9** *(blocked on Wave 8 completion)*

- [x] 21-09-PLAN.md -- After the committed ruling: 20-UAT item 1 records exactly what was reviewed; the ancestry check is pinned only if every item is approved, else GAP_CLOSURE_REQUIRED (D21-11) (wave 9)

**Wave 10** *(gap closure, blocked on Wave 9 completion)*

- [x] 21-10-PLAN.md -- CR-01: the shared no-control-characters guard wired to all nine pattern-bearing string fields that accepted a trailing newline, plus the sweep that fails if a tenth is added without it (wave 10)

**Wave 11** *(gap closure, blocked on Wave 10 completion)*

- [x] 21-11-PLAN.md -- CR-02: the ruling-record reachability check, its required keyword-only trusted-head parameter and the eighth refusal code, so a dangling commit is no longer read as a recorded ruling (wave 11)

### Phase 22: EMS Classification & Applicability Resolution
**Goal**: Repository classification and effective applicability for a declared fixture target resolve
only from the developer-confirmed EMS commit's committed objects, cite the rule sources they were
derived from, and never default to a supported or not-applicable outcome on missing or unresolvable
input.
**Depends on**: Phase 20 (adopts whatever applicability code the reconciliation classified reusable),
Phase 21 (the developer's contracts-review ruling, including the target-contract shape and any
`origin/main`-reuse decision, must be recorded before this implementation phase begins)
**Requirements**: APPLIC-01, APPLIC-02, APPLIC-03
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. Repository classification and effective applicability for a declared fixture target resolve only
     from the developer-confirmed EMS commit's committed objects; candidate and working-tree EMS
     files are never admitted as authority, enforced through AUTH-02's existing source classifier
     rather than a reimplementation.
  2. A named test proves unknown or unresolvable classification or applicability never falls through
     to `NOT_APPLICABLE` or to supported.
  3. Every resolved applicability cites the EMS rule sources it was derived from.
**Plans**: 12 plans (22-01..22-12) -- one per wave, waves 1-12 sequential; 22-05..22-09 are gap closure for 22-REVIEW.md, 22-10..22-11 for 22-REVIEW-GAPCLOSURE.md, 22-12 for the security audit's open rows; no human checkpoint

Plans:
**Wave 1**

- [x] 22-01-PLAN.md -- Tracer: one EMS control resolved end to end from the pinned commit through the unmodified source classifier, the D22-08 synthetic reachability fixture, the pin-equality control and the import-closure gate (wave 1)

**Wave 2** *(blocked on Wave 1 completion)*

- [x] 22-02-PLAN.md -- The full thirteen-code resolution set: structural and rule-side refusals, the EMS-declared-semantics gate, the default-applicability refusal, the precedence proof and the observed-codes equality gate (wave 2)

**Wave 3** *(blocked on Wave 2 completion)*

- [x] 22-03-PLAN.md -- The eighty-control sweep with its varying-field witness, rule-source citations with the planted-removal leg, and the catalog lineage recorded as measured (wave 3)

**Wave 4** *(blocked on Wave 3 completion)*

- [x] 22-04-PLAN.md -- The Phase 22 governance sweep over its own planning documents, and the D22-05 origin/main record with its equality test (wave 4)

**Wave 5** *(gap closure, blocked on Wave 4 completion)*

- [x] 22-05-PLAN.md -- CR-03, CR-04, CR-05: the sweep resolves the entry in hand; duplicate ids refuse as ambiguous, malformed entries and requested ids refuse or raise, and a sweep is never empty (wave 5)

**Wave 6** *(gap closure, blocked on Wave 5 completion)*

- [x] 22-06-PLAN.md -- CR-01, CR-02, WR-01, WR-07: not-applicable authority recognised only in a Hayes-declared hypothetical shape; extra rule keys, undeclared or UNKNOWN when-states and extra vocabulary keys refuse (wave 6)

**Wave 7** *(gap closure, blocked on Wave 6 completion)*

- [x] 22-07-PLAN.md -- WR-03, WR-04, WR-05: malformed targets, pathological nesting, git read failures after the precondition, and non-regular tree entries at the authority path (wave 7)

**Wave 8** *(gap closure, blocked on Wave 7 completion)*

- [x] 22-08-PLAN.md -- WR-02, WR-06: citation shape pinned to the authority path; the six stand-in legs rewritten to exercise the real checks, with a guard against the shape (wave 8)

**Wave 9** *(gap closure, blocked on Wave 8 completion)*

- [x] 22-09-PLAN.md -- IN-01: the full precedence chain over every adjacent stage, and the closure audit of every gap-closure test name (wave 9)

**Wave 10** *(gap closure round 2, blocked on Wave 9 completion)*

- [x] 22-10-PLAN.md -- GC-CR-01, GC-WR-02, GC-WR-03, GC-IN-01: repeated JSON member names at any depth and non-standard constants refuse as unreadable; a JSON null document is read; unread-code records are type- and applicability-checked (wave 10)

**Wave 11** *(gap closure round 2, blocked on Wave 10 completion)*

- [x] 22-11-PLAN.md -- GC-WR-01, GC-WR-04, GC-WR-05: the authority recogniser's kind, ref and key-set clauses each gated by a leg; resolved records name the Hayes-hypothetical shapes applied (resolution_basis); attribution decided from element and document (wave 11)

**Wave 12** *(security gap closure, blocked on Wave 11 completion)*

- [x] 22-12-PLAN.md -- T-22-100 (GC2-WR-02): non-printable authority refs refused and the isprintable-deleted mutant killed; T-22-40 (IN-06): the governance sweep declares every phase-22 plan and record and its legs observe the scanner; superseding rows correct T-22-25 and T-22-42 (wave 12)

### Phase 23: Supported-Control Profile & Its Approval Gate
**Goal**: A bounded candidate supported-control profile is derived per control from the
developer-confirmed EMS pin, every EMS-side authority gap is written as a request rather than set by
Hayes, and only a developer-approved profile can be consumed by any later phase.
**Depends on**: Phase 21 (the profile schema and EMS pin), Phase 22 (the applicability resolver feeds
the profile's condition 2)
**Requirements**: PROFILE-01, PROFILE-02, PROFILE-03, PROFILE-04
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. The ten DEMO-0 eligibility conditions are re-derived per control against the developer-confirmed
     EMS pin, producing a per-control condition map that uses DEMO-0's matrix only as a cross-check,
     never as authority.
  2. A bounded candidate profile, naming the failing conditions of every excluded control, is put to
     the developer at a human checkpoint; a check proves only a developer-approved profile can be
     consumed by Phase 24 onward, and the checkpoint is never auto-approved.
  3. Every EMS-side authority gap blocking a candidate control is written as a request to EMS
     governance naming the control, the condition, the missing authority and the evidence, and a
     named check proves Hayes writes nothing to `../ems`.
  4. A control in the approved scope whose authority does not arrive resolves `UNSUPPORTED` or
     `HUMAN_REVIEW` in every run, proven never inferred by a named test.
**Plans**: 8 plans (23-01..23-08) -- one per wave, waves 1-8 sequential; 23-07 ends at a blocking human checkpoint (autonomous: false)

Plans:
**Wave 1**

- [x] 23-01-PLAN.md -- The pure derivation core over synthetic data only, the owner closure and the phase-23 document sweep (wave 1)

**Wave 2** *(blocked on Wave 1 completion)*

- [x] 23-02-PLAN.md -- The entry point bound to the confirmed EMS pin (refusing any other commit), strict readers, the real-pin condition map and the read-only boundary sweeps (wave 2)

**Wave 3** *(blocked on Wave 2 completion)*

- [x] 23-03-PLAN.md -- The committed derived records under docs/demo1a/: condition map, candidate over all six rules, DEMO-0 cross-check, EMS request register (wave 3)

**Wave 4** *(blocked on Wave 3 completion)*

- [x] 23-04-PLAN.md -- The Phase 23 approval gate composing the unchanged Phase 21 gate: selected-option (all seven items), pin, record-path and digest binding (wave 4)

**Wave 5** *(blocked on Wave 4 completion)*

- [x] 23-05-PLAN.md -- The absent-authority fallback (never PASS, FAIL or NOT_APPLICABLE) and the approved-profile state tests (wave 5)

**Wave 6** *(blocked on Wave 5 completion)*

- [x] 23-06-PLAN.md -- Only an approved profile is consumed by Phase 24 onward: consumer AST sweep and ancestry from the ruling commit (wave 6)

**Wave 7** *(blocked on Wave 6 completion)*

- [x] 23-07-PLAN.md -- Review packet and ruling-record skeleton, then the BLOCKING checkpoint:human-verify ruled only by the developer via the orchestrator (never auto-approved) (wave 7)

**Wave 8** *(blocked on Wave 7 completion)*

- [x] 23-08-PLAN.md -- Acts on the committed ruling only: pins the ruling commit, branches (an empty or rejected candidate produces no profile), widens governance (wave 8)

**Wave 9** *(gap closure, blocked on Wave 8 completion)*

- [x] 23-09-PLAN.md -- Pin the ruling record's commit in the gate beside its path, and make the ancestry test assert the first-ruled-version claim its name makes (CR-01, IN-04) (wave 9)

**Wave 10** *(blocked on Wave 9 completion)*

- [x] 23-10-PLAN.md -- Condition 2 refuses an unrecognised token and a resolved token with a non-resolving reason; no membership rule sees a row whose blocking cell has no owner (CR-02, WR-05) (wave 10)

**Wave 11** *(blocked on Wave 10 completion)*

- [x] 23-11-PLAN.md -- Bind the profile's identity and approval date to the ruling record; derive the declared refusal order from the enforced one (WR-01, IN-01) (wave 11)

**Wave 12** *(blocked on Wave 11 completion)*

- [x] 23-12-PLAN.md -- The builder raises what it documents and checks the pin it projects; an unadmitted EMS source refuses instead of reading empty (WR-02, WR-03) (wave 12)

**Wave 13** *(blocked on Wave 12 completion)*

- [x] 23-13-PLAN.md -- A declared path home for Phases 24-27 with its fourth limit stated, and cardinality pins an optimised interpreter keeps (WR-04, IN-06) (wave 13)

### Phase 24: Target Resolution & Fixture Acquisition
**Goal**: A read-only resolver verifies a fixture repository's declared identity against the
contracted SHA at read time, and repository and platform evidence for exactly the approved profile's
evidence-source classes is acquired read-only, with provenance recomputed rather than trusted and no
network call possible.
**Depends on**: Phase 21 (target contract and provenance rules), Phase 23 (the approved profile names
the evidence-source classes to acquire)
**Requirements**: TARGET-01, TARGET-02, ACQUIRE-01, ACQUIRE-02, ACQUIRE-03, ACQUIRE-04
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. A read-only target resolver verifies at read time that a fixture repository's declared identity
     resolves to exactly the contracted SHA; a moved ref, short SHA, substituted repository or
     missing object is each a governed stop.
  2. The resolver uses its own verb allowlist, and a named check proves the three existing pinned
     allowlists (`aa4_git_object_provider.py`, `stream_git_object_provider.py`,
     `demo0_git_reader.py`) stay byte-unchanged.
  3. Repository evidence is acquired read-only from fixture repositories at the contracted SHA, for
     exactly the `EMS_REPOSITORY_EVIDENCE` and `EMS_PLATFORM_EVIDENCE` classes of the approved
     profile (its four other classes are out of scope per D24-06 and resolve `UNSUPPORTED` through
     the authority-absent fallback, with no acquisition attempted), and platform evidence comes only
     from authored, recorded fixture responses behind a transport-agnostic provider seam; an
     import-closure check and the network block prove no network call is possible.
  4. Every evidence record carries provenance (source, method, time, digest) with the fixture source
     marker; digests are recomputed rather than trusted, and a package containing unmarked evidence is
     refused.
  5. A named test proves the credential sweep covers every new fixture directory and that recorded
     fixtures contain no credential or token material.
**Plans**: 8 plans (24-01..24-08), waves 1-5. D24-05's dedicated guard plan is wave 1 (24-01 and 24-02 in parallel), so every inherited guard covers this phase's own paths before any Phase 24 module exists in wave 2.

Plans:
**Wave 1** *(D24-05: the guard wave -- no Phase 24 module exists yet)*

- [x] 24-01-PLAN.md -- The widened ancestry walk, the thirteen-path Phase 24 declared set, and TARGET-02's byte-unchanged pin (wave 1)
- [x] 24-02-PLAN.md -- The profile-consumer sweep widened (VER-23-01), the boundary sweeps' module scope declared (SEC-23-01), and the Phase 24 document sweep (wave 1)

**Wave 2** *(blocked on Wave 1 completion)*

- [x] 24-03-PLAN.md -- The read-only target resolver: fixture registry, five-code refusal chain, positive path (wave 2)
- [x] 24-04-PLAN.md -- The demo1a platform evidence provider seam, its recorded fixtures, and both no-network proofs (wave 2)

**Wave 3** *(blocked on Wave 2 completion)*

- [x] 24-05-PLAN.md -- The four target-identity failure modes driven and load-bearing, and TARGET-02's structural half (wave 3)
- [x] 24-06-PLAN.md -- The repository evidence provider: read at the contracted SHA, digests recomputed not trusted (wave 3)

**Wave 4** *(blocked on Wave 3 completion)*

- [x] 24-07-PLAN.md -- acquire_repository_evidence: the pure orchestrator, the seven-code chain, D24-06's two-class scope (wave 4)

**Wave 5** *(blocked on Wave 4 completion)*

- [x] 24-08-PLAN.md -- Every acquisition code driven and load-bearing, and ACQUIRE-04's credential-sweep coverage (wave 5)


### Phase 25: Deterministic Collectors & Evaluators
**Goal**: Collectors and evaluators run deterministically over the approved profile's controls,
consuming evidence only through Phase 24's provider seam, and every governed evidence-quality outcome
is fail-closed and proven RED-first rather than assumed.
**Depends on**: Phase 23 (the approved profile), Phase 24 (ACQUIRE-02's acquisition seam is the only
evidence source consumed)
**Requirements**: EVALUATE-01, EVALUATE-02, EVALUATE-03
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. Collectors and evaluators run deterministically over the approved profile's controls, consuming
     evidence only through the provider seam Phase 24 built.
  2. Missing, unsupported, conflicting and insufficient evidence each yield their own governed
     outcome; each is proven by a fixture observed RED against the defect before its test is trusted,
     and a named check proves none raises uncaught.
  3. Every per-control result carries machine-readable rationale citing the evidence-record IDs and
     eligibility conditions behind it.
**Plans**: 3 plans (25-01..25-03), waves 1-3 sequential -- each plan edits the module or test files the previous one created. D25-03 requires the module-count pin to be widened twice, 15 to 16 in 25-01 and 16 to 17 in 25-02, each with the RED at the old count observed and recorded first.

Plans:
**Wave 1**

- [x] 25-01-PLAN.md -- The collectors module, the profile-derived binding table, D25-04's import boundary, and the pin at 16 (wave 1)

**Wave 2** *(blocked on Wave 1 completion)*

- [x] 25-02-PLAN.md -- The evaluators module: the four evidence-quality condition codes in ruled precedence, the RED-first defective cases, the frozen control_result builder, and the pin at 17 (wave 2)

**Wave 3** *(blocked on Wave 2 completion)*

- [x] 25-03-PLAN.md -- D25-05's applicability gate and composed DEMO-1A run, and D25-07's byte-identical determinism check with its unsorted-order RED leg (wave 3)

Cross-cutting constraints:
- Evidence reaches the collectors only through `acquire_repository_evidence`; neither new module imports `demo1a_contracts` (orchestrator decision OQ1, not a developer ruling), so both closures stay `{__future__, typing, hayes_verify}` with no dynamic call site.
- Every governed stop is a returned result object, never a raised exception; `test_no_governed_outcome_raises_uncaught` drives all 16 `_defective_` cases through the public entry.
- At least five RED observations are recorded verbatim in 25-RED-OBSERVATIONS.md before the code that turns them green (D25-06).

### Phase 26: Assessment Package & Orchestration Entry Point
**Goal**: A schema-valid assessment package is sealed atomically under a confined root, with the
package-writer defect classes closed by test, and one stable orchestration entry point runs the whole
transaction with machine-readable JSON output and proven deterministic replay.
**Depends on**: Phase 21 (the package schema, volatile-field allowlist and storage decision), Phase 25
(the evaluator results the package seals)
**Requirements**: PACKAGE-01, PACKAGE-02, PACKAGE-03, ENTRY-01, ENTRY-02
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. The package writer seals a schema-valid package atomically under a confined root; named tests
     prove it refuses path traversal, a case-variant junction escape (closing the GC-WR-01 pattern for
     this new writer) and a symlink cycle.
  2. Fixture-run packages write under the gitignored `evidence/demo1a_runs/` root; one golden package
     per fixture scenario is committed under a non-ignored fixtures path, and a named test proves the
     credential sweep covers that golden directory.
  3. Two runs over unchanged fixtures produce byte-identical canonical JSON except fields on an
     exactly pinned, non-vacuous volatile allowlist, with the named test including an unsorted-order
     RED leg.
  4. One stable orchestration entry point runs the transaction from target contract through sealed
     package and emits machine-readable JSON, and a check proves `src/hayes_verify/cli.py` and
     `src/hayes_verify/orchestration.py` stay byte-unchanged.
  5. The entry point replays a sealed package's manifest and reproduces its results under PACKAGE-03's
     byte-identity rule.
**Plans**: 14 plans -- 5 original in 4 waves; 7 gap-closure (26-06..26-12, waves 5-11 sequential)
added 2026-09-24 against 26-REVIEW.md (5 critical / 12 warning / 5 info); 26-13 (wave 12) added
2026-09-24 under developer ruling R26-02 after 26-VERIFICATION.md returned human_needed; 26-14
(wave 13) added 2026-09-25 under developer ruling R26-05 after the re-verification
Plans:
- [x] 26-01-PLAN.md — D26-05 blocking developer ruling: how run_id is derived, given the frozen
      schema pattern and D3/D26-04 pulling in opposite directions (wave 1)
- [x] 26-02-PLAN.md — PACKAGE-01: the confined atomic package writer, with the symlink/junction
      cycle mechanism chosen, measured and proven by negative controls (wave 1)
- [x] 26-03-PLAN.md — ENTRY-01: the composed orchestration entry point, its module-execution
      surface, and the cli.py/orchestration.py byte-unchanged pin (wave 2)
- [x] 26-04-PLAN.md — PACKAGE-03 and ENTRY-02: the pinned non-vacuous volatile allowlist, the
      unsorted-order RED leg, and re-executing replay (wave 3)
- [x] 26-05-PLAN.md — PACKAGE-02: three golden packages, credential-sweep coverage, the gitignored
      run root, and the phase governance test (wave 4)

Gap closure *(against 26-REVIEW.md; closes CR-01..05, WR-01..09, WR-11, WR-12, IN-02, IN-04;
WR-10, IN-01, IN-03, IN-05 stay open as information; sequential)*
- [x] 26-06-PLAN.md — CR-03, WR-09, IN-04, WR-12: the ledger under the raw-byte check, its
      reviewed prefix pinned, the D26-05 record pinned, .gitattributes restored to LF (wave 5)
- [x] 26-07-PLAN.md — CR-02, WR-01, IN-02, WR-04 (writer): exclusive temp file, fsync, hard-link
      publish, PACKAGE_WRITE_FAILED (wave 6)
- [x] 26-08-PLAN.md — WR-03, WR-02: real link-cycle detection, per-link hops, the case-variant
      root pinned (wave 7)
- [x] 26-09-PLAN.md — CR-01, WR-07: seams and applicability built from the gated documents, the
      authority anchor pinned to this repository (wave 8)
- [x] 26-10-PLAN.md — CR-04, WR-04 (entry point), WR-05, WR-06: binary stdout, the governing exit
      code, short result sets and bad clocks refused (wave 9)
- [x] 26-11-PLAN.md — CR-05, WR-11: evidence recorded_at_utc from the contracted commit's
      committer instant, a discriminating pin leg (wave 10)
- [x] 26-12-PLAN.md — WR-08, WR-01 (disclosure): the fixture commit clock pinned, goldens
      regenerated, every real package discloses the seal residual (wave 11)
- [x] 26-13-PLAN.md — IN-05, per developer ruling R26-02: the default run root is
      evidence/demo1a_runs/<run_id>/, and a path outside it is refused (wave 12)
- [x] 26-14-PLAN.md — per developer ruling R26-05: a run-output root, or any ancestor of it,
      that is a link or does not resolve to itself is refused (wave 13)

### Phase 27: Certification & the Closing Review Gate
**Goal**: A DEMO-1A certification package records the verified build, a review-gate packet names every
decision the developer must rule on to open DEMO-1B, and v4.0 stops at that human review gate --
reached and not performed until the developer rules, never agent-approved.
**Depends on**: Phase 20 (the reconciliation record), Phase 23 (the approved profile), Phase 26 (the
golden packages and replay proof)
**Requirements**: CERTIFY-01, CERTIFY-02, CERTIFY-03
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. A DEMO-1A certification package records the verified build: the contracts, the approved profile,
     the fixture scenarios, the golden packages, the replay proof, the carried debt and the known
     limitations.
  2. A review-gate packet names every decision needed to open DEMO-1B -- target repository, exact
     commit SHA, owner approval, exact supported-control profile, evidence-source classes,
     single-use authorization, and any CLAUDE.md amendment; agents prepare the packet and do not rule
     on it, the gate is recorded as reached and not performed until the developer rules, and it is
     never auto-approved regardless of `workflow.auto_advance`.
  3. A full-suite measurement shows the suite no smaller and no less green than the v3.0 close (19-13
     run 2: 2481 passed, with only the two D2 accepted-residual failures), and a written record
     confirms no existing test was relaxed or deleted, no DEMO-0 artifact changed, and
     `pyproject.toml` is byte-unchanged.
**Plans**: 21 plans (9 + 12 gap closure)
- [x] 27-01-PLAN.md -- DI-25-01/02: pinned-clean-filter hash-object reads (wave 1)
- [x] 27-02-PLAN.md -- DI-25-03a reflow; DI-25-03b unfixed; D2 residual re-confirmed (wave 2)
- [x] 27-03-PLAN.md -- declared paths 26->34; dated RECON supersession, DI-26-04 (wave 3)
- [x] 27-04-PLAN.md -- Phase 27 governance checks and the fresh-replay driver (wave 4)
- [x] 27-05-PLAN.md -- the DEMO-1A certification record (certifying commit) (wave 5)
- [x] 27-06-PLAN.md -- certifying full suite, fresh replay, measurement record (wave 6)
- [x] 27-07-PLAN.md -- unruled gate record and measurement-consistency checks (wave 7)
- [x] 27-08-PLAN.md -- the review packet and its fidelity checks (wave 8)
- [x] 27-09-PLAN.md -- the blocking human checkpoint (wave 9)
- [x] 27-10-PLAN.md -- gap: measurement checks CR-01/CR-02/CR-03 half, WR-09 clauses (wave 10)
- [x] 27-11-PLAN.md -- gap: record pinned to e92a5c7ad6, CR-04/CR-05, WR-05/06; R27-03 (2) (wave 11)
- [x] 27-12-PLAN.md -- gap: R27-01 replay main() fails closed; WR-01, WR-07 (wave 12)
- [x] 27-13-PLAN.md -- gap: WR-02/03/04 certification checks; WR-08 pinned DEMO-0 re-hash (wave 13)
- [x] 27-14-PLAN.md -- gap: re-certification at 11fbac04aa; DI-25-03b resolution (wave 14)
- [x] 27-15-PLAN.md -- gap: re-certifying run preconditions and prediction (wave 15)
- [x] 27-16-PLAN.md -- gap: re-certifying measurement; R27-03 (1); R27-04 (wave 16)
- [x] 27-17-PLAN.md -- gap: blocking checkpoint, CERT extension (R27-02) (wave 17)
- [x] 27-18-PLAN.md -- gap round 3: GC-CR-01 run/replay bound to the fixed tree; GC-WR-01/02 (wave 18)
- [x] 27-19-PLAN.md -- gap round 4: GC2-CR-01 strict ledger/prediction binding; outcome check (wave 19)
- [x] 27-20-PLAN.md -- gap: T-27-129 timeout-admission cap; head_at_task1 parent binding (wave 20)
- [x] 27-21-PLAN.md -- post-close, R27-06: GC2-WR-03 checkout-independent DEMO-0 pin controls (wave 21)

### Phase 28: W1 Diagnosis & Blocking Ruling
**Goal**: A fixture-only diagnosis names the exact applicability-refusal chain the ruled target would
hit, classifies every candidate fix as EMS-governance action or Hayes code, pre-registers the
predicted per-control outcome before any transport code exists, and stops at a blocking checkpoint
for the developer's ruling on whether v4.1 proceeds to the transport and whether a per-control pass
criterion is within Hayes's own authority.
**Depends on**: Phase 27 (the existing applicability resolver, control evaluators, and the Phase 27
gate rulings this diagnosis measures against)
**Requirements**: DIAG-01, DIAG-02, DIAG-03, DIAG-04
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. A fixture-only test runs the applicability resolver against the ruled target tuple offline and
     names, for each of the 21 approved controls, the exact refusal chain position and code
     (file:function), matching the measured `_entry_refusal` position-4 finding or explaining any
     divergence.
  2. A written table classifies every candidate path to resolving applicability as EMS-governance
     action or Hayes code, with any new or changed request recorded in the EMS authority request
     register; a code-inspection check confirms nothing in this phase writes to `../ems`.
  3. A dated, written pre-registered prediction of the per-control outcome is committed before any
     Phase 29 or Phase 30 transport code exists, checkable by commit order.
  4. A blocking `checkpoint:human-verify gate="blocking"` packet records the developer's verbatim
     ruling on whether v4.1 proceeds to the transport, and separately on whether declaring a
     per-control pass criterion is within Hayes's own authority; the ruling is never agent-authored
     and never auto-approved regardless of `workflow.auto_advance`.
**Plans**: 6 plans

- [x] 28-01-PLAN.md -- diagnosis tests: 21-control reach, Leg 1/Leg 2, Path B; register coverage (wave 1)
- [x] 28-02-PLAN.md -- pre-registered prediction JSON + prose, committed alone (wave 2)
- [x] 28-03-PLAN.md -- governance tests: EMS no-write AST sweep, prediction pin, commit order (wave 3)
- [x] 28-04-PLAN.md -- the W1 diagnosis record and its claim checks (wave 4)
- [x] 28-05-PLAN.md -- gate constants, review packet, unruled skeleton record (wave 5)
- [x] 28-06-PLAN.md -- the blocking human checkpoint (wave 6)

**Open fork, not resolved here.** Whether declaring a per-control pass criterion is within Hayes's
own authority is put to the developer at this phase's blocking checkpoint (DIAG-04); this roadmap
does not answer it.

### Phase 29: Live Contracts (Schema Widening)
**Goal**: The assessment-package and target-contract schemas admit an explicit, closed live-source
marker and the ruled live GitHub target tuple shape alongside the existing fixture constants, with
every fixture-only shape still validating and still refusing exactly what it refused before.
**Depends on**: Phase 28 (the developer's ruling to proceed to the transport)
**Requirements**: LCONTRACT-01, LCONTRACT-02
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. The evidence-record `source` schema pattern admits a second, closed, named live marker alongside
     `fixture:`, and a negative-control test proves a fixture-marked record inside a live package,
     and a live-marked record inside a fixture package, are both refused.
  2. The target-contract schema admits exactly the ruled live GitHub target tuple shape (repository,
     full 40-hex commit SHA, owner-approval reference, authorization reference) with
     `additionalProperties: false` unchanged, and a negative-control test proves the fixture constants
     still refuse a live tuple.
  3. Each widened schema and const is reviewed the way Phase 21's CONTRACT-01..03 were, with every
     newly admitted shape backed by its own named test function rather than asserted in prose.
**Plans**: 4 plans

- [x] 29-01-PLAN.md -- demo1b loader + live target contract (LCONTRACT-02) (wave 1)
- [x] 29-02-PLAN.md -- live assessment-package schema, cross-marker refusal (LCONTRACT-01) (wave 2)
- [x] 29-03-PLAN.md -- gate constants, review packet, unruled skeleton (wave 3)
- [x] 29-04-PLAN.md -- the blocking contract-review gate (wave 4)

### Phase 30: Live Transport, Proven Offline
**Goal**: A live, read-only GitHub REST transport -- repository and platform evidence providers, a
live target resolver, and a retained-response writer/replay provider -- satisfies the existing
fixture-provider seam shapes exactly, enforces GET-only acquisition and credential safety by code
rather than by credential scope alone, and is proven entirely against recorded responses; it is
never exercised against a live network connection in this phase.
**Depends on**: Phase 29 (the widened schemas a live record must validate against)
**Requirements**: TRANSPORT-01, TRANSPORT-02, TRANSPORT-03, TRANSPORT-04, TRANSPORT-05, TRANSPORT-06,
TRANSPORT-07
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. A named test proves the live repository evidence provider acquires the fixture-shaped repository
     evidence (commit, then tree, then blobs) at the pinned SHA only, and never resolves a branch or
     ref name.
  2. A named test proves the live platform evidence provider serves EMS-CTRL-022 and EMS-CTRL-042 from
     the endpoints the developer selects at this phase, under the narrowest token permissions unless
     the developer grants more.
  3. A named test (e.g. `test_the_http_verb_allowlist_is_pinned_to_exactly_get`) proves the transport
     issues GET requests only, to the ruled repository's API paths only, refusing any other verb or
     host.
  4. A named test proves no credential-shaped string appears in any package, evidence record, log line
     or raised exception, and that the credential is read only in the command the developer runs.
  5. A named test proves every acquisition failure (403, 404, rate limit, truncated or paginated-away
     listing) becomes a classified read error and a governed stop -- never read as absence of evidence
     and never retried -- that every raw response is retained with its provenance under the run's
     package directory, and that none of this phase's own tests open a network connection, running
     only under `-p tests.aa4_suite_netblock` with the chosen client shape shown to be covered by (or
     to explicitly compensate for) that netblock.
**Plans**: 8 plans

- [x] 30-01-PLAN.md -- transport module: GET-only, ruled paths, no redirect/retry; recorded corpus (wave 1)
- [x] 30-02-PLAN.md -- Phase 30 governance: demo1b network-import gate, import rows, env/log ban (wave 2)
- [x] 30-03-PLAN.md -- live target resolver, five refusal codes (SHA drift, substitution) (wave 3)
- [x] 30-04-PLAN.md -- live repository and platform evidence providers (CTRL-022/042) (wave 4)
- [x] 30-05-PLAN.md -- retained-response writer and replay provider (wave 5)
- [x] 30-06-PLAN.md -- demo1b evidence acquisition chain (live-marked records only) (wave 6)
- [x] 30-07-PLAN.md -- run_live_assessment end to end on recorded responses (D30-11) (wave 7)
- [x] 30-08-PLAN.md -- phase-end regression sampling (DEMO-0, certification, demo1b) (wave 8)

**Open forks, not resolved here.** This phase's own plan must resolve, explicitly and by developer
ruling where research leaves it unsettled: the transport client shape (`urllib.request` vs a
`gh api` subprocess, and its netblock-coverage consequence); the credential form (fine-grained PAT vs
another shape); which endpoint answers EMS-CTRL-022 and EMS-CTRL-042; and the live meaning of
`TARGET_REF_MOVED` for a target with no local git equivalent. None of these are settled by this
roadmap.

### Phase 31: One Run -- Go/No-Go Checkpoint & The Authorized Run
**Goal**: A network-free preflight proves the full pipeline against recorded responses for the ruled
target tuple without consuming the authorization; a blocking go/no-go packet presents the
pre-registered prediction, the preflight result, the exact command and every credential scope; and,
on a developer "go," the developer starts the one authorized run, which writes a dated consumption
record and produces exactly one local, non-promoted assessment package.
**Depends on**: Phase 30 (the transport proven offline)
**Requirements**: ONERUN-01, ONERUN-02, ONERUN-03, ONERUN-04
**Success Criteria** (checkable by fixture test, code inspection, or written record -- except
Criterion 4, checkable only by the consumption record and the package on disk):
  1. A named test proves the network-free preflight runs the full pipeline over recorded responses for
     the ruled target tuple and does not write the consumption record or consume the authorization.
  2. A blocking `checkpoint:human-verify gate="blocking"` packet presents the pre-registered
     prediction, the preflight result, the exact `!` command, and every token permission, and records
     the developer's verbatim ruling -- including what counts as "started" for authorization
     consumption -- never agent-authored and never auto-approved.
  3. A named test proves a dated consumption record is written the instant live acquisition starts,
     that a second start under the same authorization is refused, and that any start after v4.1's
     close is refused.
  4. The developer starts the run with the prepared `!` command; it is checkable by the dated
     consumption record on disk and by exactly one sealed assessment package present under
     `evidence/demo1a_runs/`, gitignored, never committed and never promoted.
**Plans**: 6 plans

- [x] 31-01-PLAN.md -- demo1b_run.py: consumption record (exclusive), second-start and after-close refusals, both "started" points (wave 1)
- [x] 31-02-PLAN.md -- the no-argument run command: pinned inputs (four Q6 paths, id 1147623580), one credential read, token sweep (wave 2)
- [x] 31-03-PLAN.md -- network-free preflight over recorded responses (id 1147623580); absent-path behaviour pinned (wave 3)
- [x] 31-04-PLAN.md -- go/no-go gate constants, record-shape tests, unruled record, packet; phase-end regression (wave 4)
- [x] 31-05-PLAN.md -- BLOCKING go/no-go checkpoint: GO_NO_GO, STARTED, ID_LOOKUP, asked by the orchestrator only (wave 5)
- [x] 31-06-PLAN.md -- after a Go: the one ruled line, the developer runs the command, record committed, inspection only (wave 6)

**Open fork, not resolved here.** What counts as "started" for authorization consumption (e.g.
whether an authenticated, metadata-only preflight call would count) is put to the developer at this
phase's go/no-go checkpoint, not inferred by an agent.

### Phase 32: DEMO-1 Acceptance Certification
**Goal**: The sealed live package replays byte-identically from its own retained responses with no
network access; the acceptance packet presents per-state counts, the actual outcome against the
pre-registered prediction, and every disclosure, carrying no aggregate score and no compliance claim;
and a blocking checkpoint records the developer's own ruling on whether the package meets the
charter's acceptance criterion, structurally provable to never be recorded as accepted without it.
**Depends on**: Phase 31 (the sealed package and its consumption record)
**Requirements**: ACCEPT-01, ACCEPT-02, ACCEPT-03
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. A named replay test proves the live package reproduces the sealed package from retained responses
     alone, with no network access, under the same byte-identity rule PACKAGE-03 established.
  2. The acceptance packet presents per-state counts, the actual per-control outcome against the
     pre-registered prediction, and every disclosure (W1, the four seamless classes, the absent
     per-control pass criterion, and W2-W5), and a code-inspection check confirms no aggregate-score
     or compliance-claim field exists anywhere in the packet's schema.
  3. A structural test proves a sealed package can never be recorded as accepted without the
     developer's verbatim blocking-checkpoint ruling present in the record.
**Plans**: 11 plans

- [x] 32-01-PLAN.md -- replay driver and sealed-package helper: always-on mechanism proof (clock and HEAD injected, retained-set byte compare), leak-scope and hygiene pins (wave 1)
- [x] 32-02-PLAN.md -- the certifying replay over the real sealed package: skip only on absence, digest-only record with its pins (wave 2)
- [x] 32-03-PLAN.md -- packet builder core: three-state comparison (D32-18/20/21), the three run observations, ruled paths (wave 3)
- [x] 32-04-PLAN.md -- closed packet schema (exact enumerations), pinned cited disclosures, build_packet, not-predicted section (wave 4)
- [x] 32-11-PLAN.md -- the one renderer and the view check for the packet's .md (wave 5)
- [x] 32-05-PLAN.md -- the committed acceptance packet and .md built from the sealed package; body, vocabulary and integer sweeps (wave 6)
- [x] 32-06-PLAN.md -- gate constants, record-shape tests over unruled and ruled, the unruled checkpoint record (wave 7)
- [x] 32-10-PLAN.md -- review packet: figure fidelity, pinned statements, question fidelity, no agent conclusion (wave 8)
- [x] 32-07-PLAN.md -- closed acceptance-record schema, one-argument derivation, record builder; phase-end regression sampling (wave 9)
- [x] 32-08-PLAN.md -- BLOCKING acceptance checkpoint: ACCOUNTED, TRACEABLE, ACCEPTANCE, asked by the orchestrator only (wave 10)
- [x] 32-09-PLAN.md -- after the ruling commit: the JSON acceptance record built by code, with its binding test (wave 11)

### Phase 33: Governed Suite Runtime (Sharded Full Suite)
**Goal**: The governed full suite fits the 2-hour in-session limit with measured headroom by running as
serial shards defined in one committed manifest, with no pytest configuration change, and the sharded
run is proven to be the same suite as the unsharded one.
**Depends on**: Nothing (first phase of v5.0; follows Phase 32)
**Requirements**: SUITE-01, SUITE-02, SUITE-03
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. One committed manifest lists explicit test files per shard, each shard is a separate
     `./.venv/Scripts/python.exe -m pytest -p tests.aa4_suite_netblock` command, and the recorded
     wall-clock time of every shard is inside 2 hours with the headroom stated; `git diff --quiet --
     pyproject.toml` exits 0 and no `conftest.py` exists.
  2. A named partition test proves shards are disjoint, their union is every `tests/test_*.py` file,
     nothing is unassigned, and per-shard collected counts sum to the unsharded count; a planted negative
     control (an unassigned or doubly assigned file) makes it fail.
  3. A written record shows the sharded run and the unsharded baseline measured once each, with the same
     passed count and the same nine known-failure node ids.
**Plans**: 3 plans
- [x] 33-01-PLAN.md -- shard tools script, partition test, provisional manifest, procedure and dispatch template; REDs (wave 1)
- [x] 33-02-PLAN.md -- unsharded baseline with durations at A; conditional D33-02 developer checkpoint; manifest-only rebalance at B (wave 2)
- [x] 33-03-PLAN.md -- collect-only partition, three serial shards at B, node-id-exact compare, measured manifest and records (wave 3)

### Phase 34: Per-Control Evidence Design, W1 Request & Blocking Design Ruling
**Goal**: Real value shapes are measured before any schema caps a field; a per-control evidence design
for exactly the 21 approved-profile controls exists, labelled as Hayes proposals; "fixture-evaluable" and
"live-reachable" are defined with one derivation; a W1 request to EMS is filed untransmitted; the
developer's own verbatim ruling settles the open design forks before any evaluator code; and the
expected counts are pre-registered only after that ruling.
**Depends on**: Phase 33 (the sharded suite is the regression gate for everything added here)
**Requirements**: DESIGN-01, DESIGN-02, DESIGN-03, DESIGN-04, W1-01, W1-02
**Human checkpoint**: DESIGN-03 is a `checkpoint:human-verify` gate, blocking, never auto-approvable and
never answered by agent text. It is asked only through the orchestrator's own AskUserQuestion, recorded
verbatim and committed alone. It rules: the test-only applicability seam; developer-ruled versus
Hayes-proposed criteria and what a control with no ruled criterion emits; the admissible outcome
vocabulary and whether presence-only controls count; how EMS-class evidence is acquired; and CTRL-033. A
partial ruling closes only the part ruled on. Order inside the phase: DESIGN-04, the DESIGN-01 rows and
the derivation first; then the checkpoint; then the pre-registered counts.
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. A measurement record shows value lengths and shapes taken from committed sources, and every field
     cap in a new schema is pinned by a named test against those measured values (the Phase 32
     31-character lesson).
  2. The per-control design record has exactly the 21 control ids read from the approved profile, each
     row marked a Hayes proposal by a schema constant, with evidence class, required slots, observation
     read, and a proposed criterion or a recorded unsupported reason; one function derives every
     control's state and reason, the counts sum to 21, and the expected counts are pre-registered in a
     committed record after the DESIGN-03 ruling and before Phase 36 begins.
  3. A W1 request for `not_applicable_rule` covering the 21 controls, bound to the v4.1 measurement, is
     filed in a new file marked not transmitted and states no answer; a named test proves that under real
     EMS authority all 21 controls still refuse at applicability (`EMS_NOT_APPLICABLE_RULE_ABSENT`) and
     that no Hayes code or fixture on the live path supplies an EMS value.
  4. The DESIGN-03 ruling is recorded verbatim in its own commit with the question as asked; if it has
     not been performed, the record says it has not been performed, and no later phase starts without it.
**Plans**: 8 plans (8 sequential waves)
- [x] 34-01-PLAN.md -- Field-length measurement before any cap; shared cap and closed-schema helpers (DESIGN-04) (wave 1)
- [x] 34-02-PLAN.md -- The 21-row design record, Hayes proposals, closed schema and rendered view (DESIGN-01) (wave 2)
- [x] 34-03-PLAN.md -- Pure derivation module demo3_support_derivation.py; SEC-23-01 44 to 45 (DESIGN-02) (wave 3)
- [x] 34-04-PLAN.md -- W1 request NOT_TRANSMITTED; 21/21 refuse under real EMS authority (W1-01, W1-02) (wave 4)
- [x] 34-05-PLAN.md -- Freeze the design record; review packet built by code; questions pinned; K (DESIGN-03) (wave 5)
- [x] 34-06-PLAN.md -- BLOCKING DESIGN-03 checkpoint, asked only by the orchestrator; ruling committed alone as R (wave 6)
- [x] 34-07-PLAN.md -- Ruling record built by code and bound to R (DESIGN-03) (wave 7)
- [x] 34-08-PLAN.md -- Pre-registered expected counts built by derive, bound to R (DESIGN-02, DESIGN-04) (wave 8)

### Phase 35: Acquisition for the Four Classes
**Goal**: Service (CTRL-030), organizational (CTRL-052), application (CTRL-062) and EMS (CTRL-075)
evidence each enter through a typed seam that ingests a supplied, digest-bound artifact with provenance,
proven on recorded fixtures only, and a six-class orchestrator in the new `demo2_*` layer keeps
unavailable and incomplete distinct from missing, with the demo1a and demo1b orchestrators byte-stable.
**Depends on**: Phase 34 (DESIGN-03 rules how EMS-class evidence is acquired; DESIGN-04 pins field caps)
**Requirements**: ACQ-01, ACQ-02, ACQ-03, ACQ-04, ACQ-05
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. For each of the service, organizational and application classes, a recorded fixture is ingested by
     its seam and a digest mismatch or missing provenance is refused; the organizational seam discloses
     the catalog/scope evidence-authority disagreement in its output rather than remapping the class.
  2. The EMS-class seam takes exactly the form DESIGN-03 ruled, and a named test sweeps every fixture and
     shows no fabricated EMS-issued record exists in any of them.
  3. The six-class orchestrator returns distinct results for unavailable source, incomplete acquisition
     and missing evidence, and refuses evidence stamped with the wrong class; each is shown by a named test.
  4. A named import-closure test proves the new layer imports no network-capable module, and
     `git diff --quiet` on the demo1a and demo1b orchestrator files exits 0.
**Plans**: 12 plans, waves 1-12 sequential: 35-01 seam + orchestrator + SEC-23-01 45 to 47 (R35-P1); 35-02 load-bearing legs + D35-12 injection; 35-03 fixtures + SC2 sweep; 35-04 closed output schema; 35-05 D35-15 network sweep + SC4 + phase gate; gap closure of review rounds 1-4 under R35-G1..G10: 35-06/07 (CR35-01..12), 35-08/09 (CR35R2-W1..W4), 35-10/11 (CR35R3-W1..W3), 35-12 (CR35R4-W1, structural D35-05)

### Phase 36: Collectors & Evaluators (21 Controls)
**Goal**: Each of the 21 controls has a per-control collector and an evaluator that compares observed
content against its criterion as DESIGN-03 ruled, or emits its recorded unsupported reason; no outcome
comes from artifact presence alone unless a ruling admits it; and no degraded input can produce a
positive outcome.
**Depends on**: Phase 35 (acquired observations), Phase 34 (ruled criteria and pre-registered counts)
**Requirements**: EVAL-01, EVAL-02, EVAL-03
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. For each of the 21 controls a named test shows its evaluator either compares observed content to the
     ruled criterion or emits its recorded unsupported reason, and a test fails if any outcome is derived
     from presence alone where no ruling admits it.
  2. A named degraded-input test runs every control against missing, malformed, conflicting,
     insufficient, unsupported and tampered inputs and asserts none yields a positive outcome, with a
     per-control disarm and restore control proving each check can fire.
  3. If DESIGN-03 admitted a test-only applicability seam, an import-closure test with a negative control
     proves it is unreachable from the live path; if it did not, the record states the seam is absent and
     a test proves its absence.
**Plans**: 11 plans, waves 1-11 sequential: 36-01 helpers + contracts; 36-02 three demo3 modules + R36-P2 (47 to 50, 9 to 10); 36-03 kinds/sweep/collector tests; 36-04 per-control evaluator tests; 36-05 EVAL-02 matrix + chain legs; 36-06 EVAL-03 seam isolation + evaluator-output schema + hygiene; 36-07 freeze + packet + unruled record (K); 36-08 BLOCKING D36-01 checkpoint (25 items, 7 calls); 36-09 ruled-criteria record bound to R; 36-10 ruled-record regime; 36-11 post-criteria pre-registration. Gap closure before the checkpoint (R36-E8, pre-gate review 36-REVIEW-PREGATE.md, 2 critical / 10 warning): 36-12 PG-CR-01 + hostile tests; 36-13 PG-CR-02, PG-WR-01, PG-WR-02; 36-14 PG-WR-03, 06, 07; 36-15 PG-WR-04, 05 (R36-E9), 08, 09; 36-16 re-freeze (K2). Round 2 (R36-E10, confirmation review 36-REVIEW-PREGATE-2.md, 0 critical / 4 warning): 36-17 PG2-WR-01..04; 36-18 re-freeze (K3). Execution order 36-01..07, 36-12..18, then 36-08..11. Close (R36-E12, after the phase-close review and the security audit): 36-19 T-36-33, T-36-145, CR36-W1..W4

### Phase 37: Fixture End-to-End Package
**Goal**: One fixture entry runs all 21 controls through acquisition, collectors and evaluators into a
package valid under a new sibling package schema, replays byte-identically, and yields a support matrix
compared against the counts pre-registered in Phase 34, any difference being reported and not hidden.
**Depends on**: Phase 36
**Requirements**: EVAL-04
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. A named end-to-end test runs all 21 controls through acquisition, collectors and evaluators and
     writes a package that validates under the new sibling schema; the existing demo1a and demo1b package
     schemas are byte-unchanged.
  2. A named replay test shows a second run reproduces the package byte for byte.
  3. The derived support matrix is compared with the pre-registered counts in a committed record that
     states the actual figures and reports any difference; it contains no aggregate score and no
     compliance claim.
**Plans**: 10 plans (9 plus gap closure 37-10), waves 1-10 sequential: 37-01 read-only confirmation of CR36-W1..W4 (R37-P2) + standing rules; 37-02 clean and mismatch fixtures by code (R37-P4); 37-03 package schema + test-only artifact schema, each refusing the other; 37-04 entry module, assembly half + slot-naming refusal + SEC-23-01 50 to 51 (R37-P1); 37-05 sealing, output confinement, SC1 end to end (R37-P3); 37-06 launcher + SEC-23-01 51 to 52 (R37-P1); 37-07 goldens + fresh-process replay (SC2); 37-08 observed matrix + comparison record, schema and view (SC3); 37-09 file hygiene sweep + credential and network sweeps; 37-10 gap closure of review findings CR37-C1 and CR37-C2 (D37-17). The three-shard close run and final DEMO-0 pass are the orchestrator's.

### Phase 38: Closing Gate -- Run Request & Blocking Ruling
**Goal**: A prepared run-authorization request and a draft Scope amendment name the target, every
endpoint and evidence class a live run could reach, and the pre-registered live-reachable count, and
state that they authorize no run; a blocking checkpoint then records the developer's own ruling on the
request, which is only a decision whether to request a new authorization.
**Depends on**: Phase 37
**Requirements**: GATE-01, GATE-02
**Human checkpoint**: GATE-02 is a `checkpoint:human-verify` gate, blocking, never auto-approvable, never
answered or recorded by agent text. It is asked only by the orchestrator, recorded verbatim and committed
alone. A partial ruling closes only what was ruled on, and no run follows from it.
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. The request and draft Scope amendment name the target, every endpoint and evidence class a live run
     could reach, and the pre-registered live-reachable count, and a named test or sweep confirms both
     state that no run is authorized by them and that the draft is not applied to CLAUDE.md.
  2. The review packet carries the figures from Phase 37 unchanged and no agent conclusion; a fidelity
     test compares them with the source records.
  3. The developer's ruling is recorded verbatim, committed alone, and a structural test proves any record
     built from it is bound to that ruling commit and cannot exist without it; if not yet performed, the
     record says it has not been performed.
**Plans**: 11 plans, waves 1-11 sequential: 38-01 D38-04 live_reachable rule tightened RED-first, comparison bytes unchanged; 38-02 import-closure predicate, List A by ast over the transport's source text, the eleven source codes in three labelled groups; 38-03 run-authorization request record, schema and view, built by code; 38-04 draft Scope amendment by code, not-applied test and CLAUDE.md prefix pin; 38-05 gate module: eleven pinned items in three calls, free-text grammar; 38-06 skeleton checkpoint record and the quote table; 38-07 review packet by code, figure fidelity, no agent conclusion; 38-08 ruling-record builder, schema and binding check, no record written; 38-09 Phase 38 file hygiene sweep and pre-gate run; 38-10 the blocking GATE-02 checkpoint (autonomous false; asked only by the orchestrator; R holds only the record); 38-11 post-R ruling record bound to R or nothing built, requirement ticks by hand. The three-shard close run and final DEMO-0 pass are the orchestrator's.

### Phase 39: Address Tech Debt 33-38
**Goal**: The tech debt recorded in `.planning/v5.0-MILESTONE-AUDIT.md` (audited 2026-10-12 at
`87b5711700`, status `tech_debt`) for Phases 33 to 38 is either closed by a named executable check or
explicitly accepted by the developer, so the milestone can close without unreviewed carried items.
**Depends on**: Phase 38
**Requirements**: TD-01, TD-02, TD-03, TD-04, TD-05
**Scope**: Fixtures only (CLAUDE.md § Scope, unamended for v5.0). No run is prepared or started, and
the GATE-02 ruling record at `d667f67bda` is not re-opened, rewritten or re-ruled.
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. Each gap selected for a fix (G4, G5, I4, CR38R3-W1, CR38R3-W2, CR38-W3, the CLAUDE.md citation,
     the two 37-SECURITY rows) has a named test with a negative control, and `git diff --quiet` shows
     the GATE-02 ruling record, the goldens, `src/hayes_verify/demo1a_git_reader.py` and the recorded
     figures of `tests/suite_shards.json` unchanged.
  2. A committed suite measurement record holds the Phase 39 close run's per-shard figures, and a named
     test asserts each shard is under 7200 s and pins the manifest's untracked files.
  3. A disposition record lists every item of the committed audit exactly once as closed, ruled or
     NOT YET RULED; a named test proves the coverage and that each cited ruling matches its source
     bytes; the records of Phases 33 to 38 are byte-unchanged.
  4. The acceptance checkpoint is performed by the developer, recorded verbatim and committed alone; if
     it has not been performed, the record says it has not been performed.
**Plans**: 12 plans, waves 1-12 sequential (eight plans add a manifest row, three edit the disposition record, and one pytest process runs at a time): 39-01 audit and 35-UAT.md committed byte-unchanged; 39-02 D39-01 derived banned set, D39-02 output schema; 39-03 D39-06 closure allowlist, seven superseding rows; 39-04 D39-07 reader callers (digest branch only), D39-08 loopback and T-37-90 rows; 39-05 D39-05 RED-first checkout-independent comparisons; 39-06 D39-04 section pin, shipped-record and manifest-figure pins; 39-07 39-DISPOSITION.md (43 parents, 56 leaf rows) and the CR38R3-W3 hand-off; 39-08 record tests; 39-09 unruled checkpoint record and its tests; 39-10 BLOCKING HUMAN CHECKPOINT (autonomous: false, seven questions, orchestrator asks); 39-11 rows updated from the ruling, pre-close readiness; 39-12 suite measurement record, held until the orchestrator's three-shard close run. Not planned: gap plans for pulled items (D39-20), the close run, the re-audit, tracking writes (orchestrator, by hand)

### Phase 40: Six-Shard Governed Suite
**Goal**: Every later full-suite run in this milestone fits the 2-hour in-session limit with headroom,
because the suite runs as six serial shards from one committed manifest, assigned from the Phase 39
close-run timings, and the six-shard run is measured and proven to be the same suite. Each existing
pinned assertion, procedure document or record the change touches (the partition test's three-name
constants, the shard tool commands, the manifest-figure pin, the Phase 39 measurement test, the procedure
and dispatch documents, the TD33 disposition rows) is named in the plan and superseded under a recorded
developer ruling, made in this phase's discussion or at a checkpoint; no pinned edit is decided by the
planner or the executor.
**Depends on**: Nothing (first phase of v6.0; follows Phase 39)
**Requirements**: SHARD-01, SHARD-02, SHARD-03, SHARD-04
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. One committed manifest lists explicit test files for six shards, and a named partition test fails
     on a planted dropped file and on a planted duplicated file (negative controls), while the
     union of the six shards equals every collected test file.
  2. Every test file has a measured time from the Phase 39 close-run junit files or a recorded estimate
     under one stated rule, and a named test fails when assignment is given an untimed file with no
     estimate (planted negative control).
  3. A new measurement record shows all six shards run serially at one frozen commit, each under 3600 s,
     with the failed ids equal to the eleven known ids and the two DEMO-0 provenance ids (40-09); `SUITE-MEASURE-PHASE-39.json`,
     `39-DISPOSITION.md` and the GATE-02 record are byte-identical, proven by named pin tests, and
     `git diff --quiet -- pyproject.toml` exits 0.
  4. A written record, signed off by the developer's own answer, lists every pinned assertion and
     document the change touches and how each is superseded; any touched item missing from that list
     makes a named completeness test fail.
**Plans**: 9 plans, waves 1-9 sequential (every plan runs pytest and one pytest process runs at a time; 40-03 and 40-07 are not autonomous): 40-01 additive tool functions, the tools test file, the estimates file and one manifest row; 40-02 the unruled checkpoint record built by code, the signed-list test file and the D40-06 completeness comparator; 40-03 the blocking human checkpoint (D40-05, D40-08; questions D1-D5, G1-G5, GM), recorded verbatim and committed alone; 40-04 the tool commands under G3 (shard count, repeatable junit, estimates, union-check, measure-record) and the real completeness assertion; 40-05 one commit holding the six-shard `measured: false` manifest, the re-keyed pinned nodes and the weights record; 40-06 the procedure document and, if ruled, the dispatch template; 40-07 the orchestrator-run measurement at a frozen commit (collect-only, six serial shards, union-check, the 3600 s route of D40-14); 40-08 the measurement record and `measured: true` by code, the late judging test and the supersession record; 40-09 the two DEMO-0 provenance ids as expected failures under a developer ruling, before the fifth pass 1

### Phase 41: Run Request Contract & Pure Lifecycle Core
**Goal**: A run request is accepted or refused on its own terms before any side effect: the closed
request schema, the profile and control-set check and the run-authorization check each refuse with a
distinct reason code, EMS applicability authority is kept apart from run authorization, and the
lifecycle's states and legal transitions exist as a pure, total table that touches no disk, network or
certified code. The request identity model, the state vocabulary, the module names and count, and any
tripwire or pinned-count bump are ruled by the developer in this phase's discussion or at a checkpoint.
**Depends on**: Phase 40
**Requirements**: SVC-01, SVC-03, SVC-04, SVC-05, LIFE-01
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. A request missing or empty in any one of target repository, 40-hex commit SHA, profile digest, EMS
     authority pin or run authorization id is refused with that field's own reason code, and a named
     test mutates each field in turn; a request with an extra unknown field is refused by the closed
     schema (negative control).
  2. A requested profile or control set that differs from the approved 21-control profile is refused with
     its own reason code before any side effect, proven by a test that asserts no file is created.
  3. An authorization that is absent, malformed, expired, out of scope, or already consumed (given a
     ledger state as an input) is refused with five distinct reason codes, and a planted case where EMS
     applicability authority is supplied in place of a run authorization is refused.
  4. A transition-table totality test enumerates every state and event pair and fails when a pair is
     unclassified or an illegal transition is accepted; current state is derived from write-once record
     inputs, never read from a status file.
  5. Every new module has a network-import gate and a purity gate created by a task in the same plan as
     the module; named pin tests prove the AA4 sealed-record schema, the `aa4_*` modules and the
     certified demo1a, demo1b, demo2 and demo3 code are byte-unchanged, and each gate fails on a planted
     violation.
**Plans**: 4 plans, waves 1-4 sequential (every plan edits the shard manifest and the estimates file, and one pytest process runs at a time): 41-01 D41-15/P41-02 certified-code blob pins (45 files); 41-02 lifecycle table and fold, purity and network gates, tripwire 52->53; 41-03 request schema, stages 1-2, identity, exact-closure gate, tripwire 53->54; 41-04 authorization schema, stage 3 (five defect codes plus the P41-03 clock code), evaluate_request, phase-gate affected sweep

### Phase 42: Run Store & Persistent Lifecycle
**Goal**: An accepted request becomes a persisted run whose history cannot be silently rewritten: an
immutable manifest binding every input digest, an append-only hash-chained event log, an explicit
store root that refuses protected trees, and a rejected-request journal for requests refused before a
run exists. The terminal record's schema is fixed before the event-log layout is frozen, because the
last event cites its digest. The run-store location, the on-disk layout, the event vocabulary and the
module names are ruled by the developer in this phase's discussion or at a checkpoint.
**Depends on**: Phase 41
**Requirements**: LIFE-02, LIFE-03, LIFE-04, LIFE-05
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. The manifest is written once when a request is accepted and binds the digest of every input the run
     reads; a named test shows a second write is refused and leaves the first byte-identical.
  2. A named verification function reports a removed, a reordered and an altered event in a chained log
     (three planted negative controls), and reports a clean log as intact.
  3. The store root is a required argument; a root inside a protected tree is refused, a named test using
     temporary directories proves a test run leaves no new file in the repository, and an AST test
     fails if the store module offers a delete or overwrite of a written record.
  4. A request refused before a run exists appends one journal entry with its reason code, the entry is
     not a run and consumes no authorization, and the journal rejects a rewrite of a past entry.
**Plans**: 3 plans, waves 1-3 sequential (every plan edits the shard manifest and the estimates file, and one pytest process runs at a time): 42-01 pure run_service_chain module (manifest, event and journal builders, verify_chain, verify_journal), three closed schemas, chain gates, tripwire 54->55; 42-02 impure run_service_store module (root refusal chain, exclusive publish with the R42-01 single gated unlink, submit and append), SC3 no-delete/no-overwrite AST gate, root refusals and the no-new-file test, tripwire 55->56; 42-03 SC1 write-once manifest, append guards, SC4 rejected-request journal, phase-gate affected sweep with every DEMO-0 test

### Phase 43: Terminal Records & the Run Entry
**Goal**: Every accepted run, whatever stops it, ends in exactly one sealed terminal record that
accounts for all 21 controls from the profile, says whether it was blocked or failed and where, and
never carries a score or a compliance claim, reachable through one `-m` command that opens no listener.
The state and accounting vocabulary, the terminal record's field names, the exit-code table and the
module names are ruled by the developer in this phase's discussion or at a checkpoint.
**Depends on**: Phase 42
**Requirements**: SVC-02, TERM-01, TERM-02, TERM-03, TERM-04
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. A named test drives every refusal and stop path of the entry on fixtures and shows each ends in
     exactly one sealed record; a second seal is refused, and a path that exits without sealing fails
     the test (planted negative control).
  2. Each terminal record holds 21 control rows built from the profile, one per control; a control not
     evaluated carries a state distinct from every evaluator outcome, and a planted record with 20 or
     22 rows is rejected by the schema.
  3. A blocked and a failed record differ by a field and each carries a reason code and a stopped-at
     stage; a missing source appears as a named condition, and a test shows no missing source yields
     PASS or FAIL.
  4. A completed run's sealed package replays byte for byte from its manifest, compared against a
     golden; no terminal record contains a score or compliance field (planted-field control).
  5. The one `-m` command emits JSON, a gate proves its module closure imports no network module and
     reads no environment variable, and `git diff --quiet -- pyproject.toml` exits 0.
**Plans**: 6 plans, waves 1-6 strictly sequential (every plan edits the shard manifest and the estimates file, and one pytest process runs at a time), all autonomous, no checkpoint (R43-14 ruled during planning): 43-01 D43-02 corpus digest in manifest/schema/submit_request and the three R43-01 public store functions; 43-02 pure run_service_terminal module, closed terminal schema, gates, tripwire 56->57; 43-03 pinned applicability records file and drift test; 43-04 run_service_entry run(), exit table, input checks and _seal, entry gates incl. closure env-read walk, SC1 matrix, tripwire 57->58; 43-05 R43-02 missing-source tests through run(), replay() and the terminal golden; 43-06 main() with the R43-14 hand-written parser, zero runtime env reads, phase gate with every DEMO-0 test

### Phase 44: Idempotency, Single Use, Resume & Crash Matrix
**Goal**: Repeating, retrying or interrupting a run can never create a second consumption or a run
with no outcome. A duplicate request returns the existing record, an authorization is consumed at most
once by a record that cannot be overwritten, BLOCKED and FAILED are both final for their request (Q10),
resume works only before consumption, and a crash matrix proves what every write boundary leaves behind.
The request identity model, the consumption boundary, the crash-point set and the resume rules are ruled
by the developer in this phase's discussion or at a checkpoint.
**Depends on**: Phase 43
**Requirements**: IDEM-01, IDEM-02, IDEM-03, IDEM-04, IDEM-05, IDEM-06
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. A named test changes each bound field in turn and shows a different request identity, and shows the
     same identity across two submissions at different times; a planted volatile field in the identity
     makes it fail.
  2. A duplicate request returns the existing record, and a named test shows the store is byte-identical
     before and after it, with no second consumption.
  3. A second consumption attempt, an expired authorization and a consumed authorization are each refused
     and leave the store byte-identical; a run blocked before consumption consumes nothing; a FAILED
     run's authorization is spent and a further attempt is a new request with a new identity.
  4. Resume before consumption re-verifies every manifest digest and refuses when one input is changed
     (planted drift control); resume after consumption is refused.
  5. A table-driven crash matrix stops a run at every write boundary on a counting fixture transport and
     asserts for each the on-disk residue and the next invocation's action; no row yields a second
     consumption or an accepted run without a terminal outcome, and removing one boundary from the
     matrix makes a completeness test fail.
**Plans**: 9 plans, waves 1-9 strictly sequential (every plan edits the shard manifest and the estimates file, and one pytest process runs at a time); 44-06 is a blocking checkpoint:decision (DS-4), already ruled during planning as R44-11, so its Task 2 is satisfied by that record: 44-01 SC1 identity tests and the D44-04 consumption record + closed schema; 44-02 store ledger, consumption boundary and counted _acquire_document seam (R44-05); 44-03 pure run_service_recovery decision table, closure gates, tripwire 58->59, targeted DEMO-0 check; 44-04 duplicate path before evaluation, command reads the ledger (D44-17 sites, R44-01 b, R44-10, R44-14); 44-05 post-consumption recovery, interrupted FAILED code, verify-by-rebuild (R44-12, R44-13); 44-06 DS-4 re-verification (R44-11); 44-07 resume before consumption, two BLOCKED resume codes, ledger-race loser (R44-04, R44-06, R44-09); 44-08 SC3 single-use tests (R44-03), 24-row crash table and completeness (R44-07); 44-09 crash rows driven to the next invocation, T-43-12/52 closed, phase gate with every DEMO-0 test

### Phase 45: Live Entry on Recorded Responses & Closing Re-measurement
**Goal**: The 21-control demo3 layer is reachable from the existing transport's fetch seam by retain-then-
evaluate (Q9): stage 1 reads and retains each response with its content, stage 2 evaluates the retained
copy with the demo3 chain unchanged, and the service manifest records the true origin. It is proven on
recorded responses only, with no network reachable and no mode that starts a live read. As the last build
phase it ends with the SHARD-05 closing re-measurement of all six shards at one frozen commit, so the gate
sees current figures; it sits here rather than in the gate phase so the gate stays a pure human
checkpoint, and any later code change in this phase voids the measurement and forces a repeat. The
consumption of the retained set, module names and any pinned-count bump are ruled by the developer in this
phase's discussion or at a checkpoint.
**Depends on**: Phase 44
**Requirements**: LIVE-01, LIVE-02, LIVE-03, LIVE-04, SHARD-05
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. Stage 1 reads through the transport's fetch seam and retains each response with its content; a pin
     test shows the transport's method and path allowlist is byte-unchanged.
  2. Each record stage 2 evaluates is bound one-to-one to a retained response, with digest equality proven
     by a named test, and a planted record with no retained response is refused.
  3. The service manifest records the true evidence origin and the digest of the retained set, and a test
     fails if the inner fixture-run document is emitted without that outer record.
  4. A named gate proves no network call is reachable in tests, the one `-m` command has no mode that
     starts a live read (mode enumeration test), the same code path runs below the opener seam, and the
     four classes with no live transport remain disclosed supplied artifacts.
  5. A new record shows all six shards measured again at one frozen commit with their own record file;
     any shard over 3600 s is reported as measured, never adjusted, and the record names the commit the
     gate's review packet will cite.
**Plans**: 9 plans (7 planned + gap plans 45-08, 45-09 after code review), executed 01-05, 08, 09, 06, 07 strictly sequentially; rulings R45-01..R45-08; SHARD-05 measured at 34b8330f96 (six shards, PROBLEMS 0, max 1901.88 s, no ceiling); verified passed 5/5 (R45-07 carries CR45R3-W1, R45-08 accepts the dirty-tree disclosure). Original plan list: 7 plans, waves 1-7 strictly sequential (every plan edits the shard manifest or the estimates file, and one pytest process runs at a time); 45-07 is autonomous: false (the orchestrator runs the six shards in the main session; the D45-12 stop is a blocking developer ruling); recorded corpus is the Phase 30 synthetic one (R45-03): 45-01 D45-04 thirteenth manifest field retained_set_sha256 and the pins it forces (HEAD-derived map); 45-02 pure run_service_retained module (verify, origin index, materialise), test-only stage-1 driver, own-code refusals, tripwire 59->60; 45-03 entry acceptance binding, target check, one optional --retained-set flag, stage 2 in both seams, ENTRY_FIRST_PARTY 7->8, MEASURED_CLOSURE 17->18; 45-04 _seal outer-record check (SC3), resume/rebuild/replay on stage 2, static gate; 45-05 the LIVE-04 named gate (transport byte-unchanged, no network, no live mode, importers pinned, four supplied classes); 45-06 measure-record --phase (default 40), phase gate with every DEMO-0 test, code-final commit; 45-07 SHARD-05 six shards at one frozen commit, SUITE-MEASURE-PHASE-45.json, judge committed after

### Phase 46: Closing Gate -- Review Packet & Blocking Ruling
**Goal**: The developer, not an agent, decides what is next after reviewing the service as built. An
agent-prepared review packet shows the service, every measured figure with its command, the forks ruled
in each phase and the debt carried, labelled as agent-prepared and holding no ruling; a blocking
checkpoint records the developer's own answers. No run is prepared or started, CLAUDE.md is not edited,
and the transport allowlist is unchanged. This checkpoint is never auto-approvable and is never satisfied
by agent-authored text; until performed, the correct record is that it has not been performed.
**Depends on**: Phase 45
**Requirements**: SGATE-01, SGATE-02
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. The review packet exists, is labelled agent-prepared, cites every measured figure with the command
     that produced it, lists the forks ruled in each phase and the debt carried, and a named test fails
     if it contains a ruling or an unmeasured figure.
  2. A gate test fails while the checkpoint is unperformed and passes only when a verbatim developer
     answer, relayed from the orchestrator's own `AskUserQuestion`, is recorded; the answered form is
     rehearsed in memory before the question is asked.
  3. The developer's record is committed alone, and `git diff --quiet <v6.0 opening commit> -- CLAUDE.md`
     and a pin on the transport allowlist both pass; no answer is recorded as starting a run.
**Plans**: 8 plans, executed 01-08 strictly sequentially; review rounds 1-9 (Criticals 2, 1, 1, 1, then 0 x5), rulings R46-01..R46-22; K 06438fc021, R c89791251b (the developer performed the gate 2026-11-03); verified passed 3/3. Original plan list: 8 plans, waves 1-8 strictly sequential (one pytest process at a time; 46-01 and 46-05 add shard and estimate rows); 46-08 is autonomous: false (the blocking checkpoint, asked only by the orchestrator); rulings R46-01..R46-03 (46-RULINGS-PLAN.md); no src module, no full suite (D46-13): 46-01 gate items and pinned texts (NEXT/NEXT_NONE per R46-01, ACCEPT with the conditional ACCEPT_WHY, nine debt items per R46-03, DEBT_ALL), swept and digested; 46-02 single-select record grammar, skeleton, apply_answers, record_problems; 46-03 multi-select NEXT, contradictory pair rule, gate_problems (R46-02 predicate), rehearsal over every answered form, skeleton record written; 46-04 SC3 pins over committed trees bound to K, no answer starts a run; 46-05 packet machinery (quotes, derived blocks, FIG lines, unmeasured-number and no-ruling sweeps), service as built, SHARD-05 figures; 46-06 forks ruled, ruled items cited, debt quoted and listed, disclosures, questions, 46-REVIEW-PACKET.md written; 46-07 pre-freeze (review rounds closed, rehearsal green, phase-gate targeted pass); 46-08 K, the blocking checkpoint, record committed alone (R)

### Phase 47: Governance Records & Debt Closed by Record
**Goal**: Before any code phase, the records that govern v6.1 are true. The Phase 40 rule-4 exception is
recorded as lapsed and every v6.1 dispatch carries its plan's permitted-paths list (Q7); each DEBT_ALL id
that is already fixed or stale at HEAD is closed by a written record citing current file:line; and the
stale test name in `43-VALIDATION.md` and the missing `requirements-completed` SUMMARY metadata are
corrected by hand. No `src/`, `schemas/` or `tests/` file changes in this phase.
**Depends on**: Nothing (first phase of v6.1; follows Phase 46)
**Requirements**: HGOV-01, HGOV-02, HGOV-03
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. A written record states that the Phase 40 rule-4 exception (CR40R4-16) has lapsed for v6.1 under
     Q7, that each v6.1 plan names its permitted `src/`, `schemas/` and `tests/` paths and its dispatch
     prompt carries that list, and that `pyproject.toml`, `.gitignore`, `conftest.py`, `generated/` and
     `../ems` stay forbidden; every later v6.1 PLAN.md can be inspected for its list.
  2. Each DEBT_ALL id closed by record cites a current file:line at HEAD that an inspection confirms is
     fixed or stale, and every DEBT_ALL id not closed by record is listed against the v6.1 phase that
     owns it, so no id that still needs code is closed by record.
  3. `43-VALIDATION.md` names `test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate`
     and no longer names the pre-43-08 test name (W3 / GC43-IN-08), by a line-neutral edit.
  4. Each of the 27 v6.0 requirement ids missing from `requirements-completed` appears in the frontmatter
     of the SUMMARY that completed it, edited by hand with no `requirements.mark-complete` call, and
     `git diff --quiet <phase-start commit> HEAD -- src schemas tests pyproject.toml .gitignore` exits 0.
**Plans**: 2 plans, waves 1-2 strictly sequential
- [x] 47-01-PLAN.md -- the v6.1 dispatch rule, B11 re-verified, the DEBT_ALL disposition and its check (HGOV-01, HGOV-02)
- [x] 47-02-PLAN.md -- requirements-completed metadata, the 43-VALIDATION.md name fix, phase gates (HGOV-03)

### Phase 48: Entry Seal Path
**Goal**: The run entry's fresh-run and existing-run seal path is sound against its carried debt, in one
change at the shared pre-publish point: a retained-binding refusal (CR45-W2), the fresh-run corpus
binding (CR43-08), cause preservation and the single envelope (CR43-07), verify-then-seal beside a
possibly valid package (WR44-03), the RAISED-after-publish residue (T-44-136, after CR43-07 and
CR45-W2), and the library `run()` consumed-set contract (W1). Each fork is ruled by the developer in
this phase's discussion (Q9), and only the codes, counts and assertions a ruled option names are
authorized (Q8). The crash-matrix seal call-site pin changes once for the phase.
**Depends on**: Phase 47
**Requirements**: HSEAL-01, HSEAL-02, HSEAL-03, HSEAL-04, HSEAL-05, HSEAL-06, HSEAL-07
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. Named fixture tests plant a retained-binding refusal and a fresh-run corpus binding that differs
     from the manifest, and assert the store state the developer's CR45-W2 and CR43-08 rulings name; for
     CR45-W2 no `package.json` sits beside the terminal record unless the ruling accepts that residue,
     and the acceptance is then recorded verbatim.
  2. A named test plants a failure in each coded FAILED seal and in the SEALED seal and shows the coded
     cause is never re-coded `SVC_RUN_RAISED_UNEXPECTEDLY`, and a named test drives every outcome of
     `main`, including a second failure inside the handler, and shows exactly one envelope each time;
     any code, exit or handler-count change is one the ruled CR43-07 option names.
  3. D44-14's text and VERIFY_PACKAGE_THEN_SEAL's behaviour agree under the developer's WR44-03 ruling,
     with a named test per verify-failure cause (a missing or wrong fixture directory, a different
     corpus, bound-file drift) asserting the ruled outcome.
  4. The RAISED-after-publish residue (T-44-136) is shown unreachable by a named regression test,
     exercised by a named real-fault test, or recorded as developer-accepted, as ruled; and the `run()`
     consumed-authorization-set contract (W1) is enforced or stated as ruled, with a named test that
     passes a stale set and asserts the ruled outcome.
  5. `EXPECTED_SEAL_CALL_SITES` and `SEAL_CALL_SITE_SOURCES` change in a single commit of this phase,
     each changed seal site has a named load-bearing leg that fails when the site is disarmed, and
     `tests/test_run_service_pins.py` still proves the 45 certified files byte-unchanged.
**Plans**: 4 plans (3 planned + gap plan 48-04 from the code review), waves 1-4 strictly sequential
- [x] 48-01-PLAN.md -- pre-publish refusal, Design B handler, main guard, ledger union, the one pin commit (HSEAL-01/02/03/05/06/07)
- [x] 48-02-PLAN.md -- VERIFY refusal for unbound inputs, docstring read-list gate (HSEAL-04, CR43-09)
- [x] 48-03-PLAN.md -- the D48-08 gate and the records (HSEAL-01/04/07)
- [x] 48-04-PLAN.md -- gap: CR48-01 refuse 35, WR48-01..04 (HSEAL-03/04; R48-11/R48-12)

### Phase 49: Contract, Store, Terminal & Retained Hardening
**Goal**: The request contract, run store, terminal seal cross-check and retained module are hardened
item by item: equivalent GitHub target spellings (WR41-02) and the Phase 41 contract items, a publish
into an already-terminal run (T-43-64), a non-file manifest and the journal's read side, the SEALED
package content binding (T-43-63) and the remaining Phase 43 terminal items, the retained provenance
method (T-45-62), fixture-source look-alikes (CR45R3-W1) and the retained-module edge cases. Each fork is
ruled by the developer in this phase's discussion (Q9); a ruled option authorizes only the codes, counts
and assertions it names (Q8). The certified demo3 code and the transport stay byte-unchanged.
**Depends on**: Phase 48
**Requirements**: HCON-01, HCON-02, HSTO-01, HSTO-02, HTRM-01, HTRM-02, HRET-01, HRET-02, HRET-03
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. The run id of every existing fixture is measured and recorded before any WR41-02 change and again
     after it, and named tests drive case and `.git`-suffix variants through the request identity, the
     authorization scope check and the target pattern of all three schemas, asserting the developer's
     WR41-02 ruling; each of IN41-01..07 is fixed with a named test or recorded with its file:line.
  2. A named test publishes a package into a run that already has a terminal record and shows
     `publish_package` refuses it, and the residual race between check and publish is stated in its
     docstring and in a threat row that names its check or carries `accept`; a planted non-file at
     `manifest.json` and `read_journal`'s read side behave or are documented as the developer's
     R2-IN42-02 and W2 rulings name.
  3. A named test swaps the bytes of a SEALED run's `package.json` and asserts the outcome the developer's
     T-43-63 ruling names for the seal cross-check; CR43-10 and each GC43 item is fixed with a named test
     or recorded with its file:line.
  4. Named tests plant retained provenance records whose `method` is `"POST"`, `"get"` and a non-string,
     and each is refused, with a named load-bearing leg, while the recorded GET corpus still verifies.
  5. Named tests drive the CR45R3-W1 look-alike spellings and assert the developer's ruling, and the
     alias normaliser's docstring describes no more than its tests prove; each of CR45-I1..I5 and
     CR45R3-I1/I2 is fixed with a named test or recorded; the 45-file pin test and the transport sha pin
     still pass.
**Plans**: 6 plans, waves 1-6 strictly sequential (one pytest process at a time, shared worktree)
- [x] 49-01-PLAN.md -- request contract: `.git` refused on every target surface, total `is_legal`, IN41 text, sorted manifest `required` (HCON-01, HCON-02, HRET-03 I5)
- [x] 49-02-PLAN.md -- store: package into a terminal run refused, non-file manifest not intact, `read_journal` documented, F1 (HSTO-01, HSTO-02)
- [x] 49-03-PLAN.md -- tests only: location gate by name, 8-pair plant matrix, bindings and residual legs (HTRM-02, D49-08)
- [x] 49-04-PLAN.md -- terminal: TERMINAL_PACKAGE_CONTENT_MISMATCH (13 -> 14), CR43-10, F2-F7 (HTRM-01, HTRM-02)
- [x] 49-05-PLAN.md -- retained: method GET, fixture-source allowlist, CR45 edge cases, GC43-IN-05/07 docstrings (HRET-01..03, HTRM-02)
- [x] 49-06-PLAN.md -- the D49-12 gate (R49-03) and the hardening record with its check (all nine)

### Phase 50: Test Governance, Expected Failures & Nyquist
**Goal**: The test-governance debt is closed or ruled: the crash-matrix checks that skip off CPython 3.12,
miss introspection spellings or accept CRLF-only drift (T-44-118/119/120 with IN41-05), the remaining
DEBT_ALL test-governance items, and the estimate-row suffix through the shard procedure. Each of the 13
`EXPECTED_FAILED_IDS` is diagnosed before any fix is planned, then fixed or kept by ruling, with nothing
changed in `../ems`. Last, after the code of phases 48-50 has landed, each v6.0 VALIDATION.md is brought
to Nyquist compliance or its gaps recorded as ruled residuals. Each fork is ruled by the developer in this
phase's discussion (Q9).
**Depends on**: Phase 49
**Requirements**: HTST-01, HTST-02, HTST-03, HTST-04, HTST-05, HXF-01, HXF-02, HNYQ-01
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. A named test presents a non-3.12 interpreter version to the crash-matrix enumeration label-set check
     and shows it no longer passes by silently skipping, with the outcome the developer's T-44-118 ruling
     names; the frame and traceback introspection class is closed or widened with a named test that fails
     on a planted spelling, or its acceptance is recorded verbatim, as the T-44-119 ruling names.
  2. A named test plants a CRLF-only change to an LF-blob file in a temporary copy and shows it is
     detected or matched against an explicit allowlist, as the T-44-120 ruling names, alongside
     IN41-05's HEAD leg; `git status --porcelain | wc -l` is unchanged apart from files the ruling
     names; the remaining DEBT_ALL test-governance items are each fixed with a named test or recorded,
     and each UR44-07 `mitigate` row names an in-tree check or carries `accept`.
  3. No row of `tests/suite_estimates.json` carries a `(h:mm:ss)` suffix, the change went through the
     shard procedure, and the shard partition test passes.
  4. A written diagnosis names each of the 13 `EXPECTED_FAILED_IDS` with its cause, read from code and
     measured where measurable, and is committed before any fix plan; each id is then fixed with a named
     test or kept by recorded developer ruling, the expected-failure list changes only as ruled, and the
     `../ems` sibling tree's HEAD and status are recorded equal before and after.
  5. Each of `40-VALIDATION.md` to `46-VALIDATION.md` reads `nyquist_compliant: true` and
     `wave_0_complete: true`, or records each remaining gap as a developer-ruled residual citing the
     ruling, written after the last code commit of phases 48-50; any test added is listed in
     `tests/suite_shards.json`.
**Plans**: 6 initial plans, waves 1-6 strictly sequential; HXF fixes, the D50-04 constant, EMS record #2, the R50-07 run, the D50-15 gate and Nyquist (HNYQ-01) are re-planned after the 50-02 checkpoint
- [x] 50-01-PLAN.md -- EMS record #1 (developer `!`), the 13-id run, the timed build, 50-XF-DIAGNOSIS.md committed alone (HXF-01)
- [x] 50-02-PLAN.md -- blocking fix-or-keep checkpoint per cluster, R50-06 if any id is ruled fixed (HXF-02)
- [x] 50-03-PLAN.md -- crash matrix and pins: fail closed off 3.12, widened introspection rules, CRLF allowlist of seven, IN41-05 HEAD leg (HTST-01..03)
- [x] 50-04-PLAN.md -- shard tool additive hardening, six_tools items, estimate-row suffix (HTST-04, HTST-05)
- [x] 50-05-PLAN.md -- run-service self-evidence: CR43-11 exits, namespace scoping, CR45R2 rename/docstring (HTST-04)
- [x] 50-06-PLAN.md -- records: Phase 40 checker limits, procedure stated limits, UR44-07 addendum, the HTST-04 id map (HTST-02..04)
- [x] 50-07-PLAN.md -- the D50-04 live constant V61_EXPECTED_FAILED_IDS (all 13 kept) and the kept-id record (HXF-02)
- [x] 50-08-PLAN.md -- the R50-07 extra run over the 50 VALIDATION-named files outside the gate (R50-12) (HNYQ-01)
- [x] 50-09-PLAN.md -- the D50-15 gate over 57 files: 13 failed, 1970 passed, judged by its check (HXF-02, HTST-01..05)
- [x] 50-10-PLAN.md -- EMS record #2, the developer's `!` command, equal to record #1 (HXF-02, SC4)
- [x] 50-11-PLAN.md -- the record-first, line-neutral Nyquist pass over 40-46-VALIDATION.md (HNYQ-01)
- [x] 50-12-PLAN.md -- the blocking end-of-phase Nyquist residual checkpoint (HNYQ-01)
- [x] 50-13-PLAN.md -- gap: CR50-C1, rule (c) evaluates defaults/decorators in the enclosing scope and honours global/nonlocal (R50-14) (HTST-04)
- [x] 50-14-PLAN.md -- gap: CR50-W1..W3 and the R50-16 re-run of the changed files (R50-15, R50-17, R50-18) (HXF-02, HTST-02..04)
- [x] 50-15-PLAN.md -- gap: rule (c) reverted to P0 plus a fail-closed class-body rule, the R50-21 SC5 re-confirmation, the R50-22 Phase 49 debt append (R50-19..R50-27) (HTST-04, HNYQ-01)
- [x] 50-16-PLAN.md -- gap: the SC5 check refuses a failed git diff (CR50R3-W2, R50-28) (HNYQ-01)

### Phase 51: Closing Gate -- Review Packet, Governed Suite & Blocking Ruling
**Goal**: The developer, not an agent, rules on each carried item's outcome. An agent-prepared review
packet quotes every carried item with its source record and its outcome, and names the command behind
every figure; the governed six-shard full suite runs at a frozen commit; the R44-95 orchestrator picks are
put to the developer to ratify or reopen (Q11); and a blocking `checkpoint:human-verify` records the
developer's own answers. This checkpoint is never auto-approvable and is never satisfied by
agent-authored text; until performed, the correct record is that it has not been performed. No run is
prepared or started, and CLAUDE.md is not edited.
**Depends on**: Phase 50
**Requirements**: HGATE-01, HGATE-02, HGATE-03, HGATE-04
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. The review packet exists, is labelled agent-prepared, and quotes every carried item (the nine gate
     items, DEBT_ALL, the C4 items, Nyquist and the Q11 items) with its source record and its outcome as
     fixed, recorded or developer-accepted; a named test fails if an item is missing, a figure names no
     command, or the packet contains a ruling.
  2. A measurement record shows the governed six-shard full suite run serially at one frozen commit, and
     its failed ids equal the expected-failure list as ruled under HXF-02; any shard over 3600 s is
     reported as measured, never adjusted.
  3. QR44-01..04 and the R44-98, R44-101, R44-102 and R44-118 picks are each put to the developer as a
     question to ratify or reopen, and the record holds each answer verbatim.
  4. A gate test fails while the checkpoint is unperformed and passes only when a verbatim developer
     answer, relayed from the orchestrator's own `AskUserQuestion`, is recorded; the record is committed
     alone, a partial ruling closes only the items it names, and `git diff --quiet 1e84ed5e89 HEAD --
     CLAUDE.md` exits 0.
**Plans**: 11 plans (51-01..51-11), 11 strictly sequential waves; 51-09..51-11 are orchestrator-run and not autonomous (planning rulings R51-01..05 in 51-RULINGS-PLAN.md)
- [x] 51-01-PLAN.md -- rule-(c) namespace allowlist added beside the denylist: 10-site pin, 33 plants in six families, attribute rule, in-memory disarm legs (R51-01) (HTST-04)
- [x] 51-02-PLAN.md -- the gate's items and questions: 51-ITEMS-CHECK.py.txt inventory by code, 25 questions by source family (R51-03, R51-04), Q11 quote spans (R51-02, R51-05) (HGATE-01, HGATE-03, HGATE-04)
- [x] 51-03-PLAN.md -- checkpoint record grammar, gate_problems, rehearsed answered forms, closed_ids (HGATE-04, HGATE-03)
- [x] 51-04-PLAN.md -- CLAUDE.md pinned over committed trees, no-run rule, ruling committed alone, unruled skeleton record, EMS record skeleton and check (HGATE-04, HGATE-02)
- [x] 51-05-PLAN.md -- packet machinery: Phase 46 primitives, FIG lines, sweeps, pure suite-figure judge (OD51-02) (HGATE-01, HGATE-02)
- [x] 51-06-PLAN.md -- per-id outcomes and sources (ID_OUTCOMES), per-item packet sections (HGATE-01, HGATE-03)
- [x] 51-07-PLAN.md -- the whole review packet rendered, committed and bound byte for byte (HGATE-01, HGATE-02, HGATE-03)
- [x] 51-08-PLAN.md -- ready to freeze: review closed at 0 Critical, HTST-04 ticked by hand (D51-03), pre-F facts (HTST-04, HGATE-02)
- [x] 51-09-PLAN.md -- freeze and measure: the developer's EMS record 1 is F, six serial shards, union-check, mismatch as measured (HGATE-02) -- not autonomous
- [x] 51-10-PLAN.md -- the developer's EMS record 2, the one records commit, D51-06 stop only on a failed-id mismatch (HGATE-02, HGATE-01) -- not autonomous
- [x] 51-11-PLAN.md -- the blocking checkpoint:human-verify closing gate, record committed alone (HGATE-04, HGATE-03, HGATE-01) -- not autonomous
- [x] 51-12-PLAN.md -- gap: CR51-C1 subscript-call rule R5 plus the store attribute-name allowlist, W1, I2 (R51-22, R51-27) (HTST-04)
- [x] 51-13-PLAN.md -- gap: CR51-C2, C3 (two Phase 51 assertions restored to Phase 46, R51-23), I3, I6 (HGATE-04)
- [x] 51-14-PLAN.md -- gap: CR51-W3, W4, I4, I5 and the freeze-condition line (HGATE-01, HGATE-02)
- [x] 51-15-PLAN.md -- gap: CR51-W2, W5 (two developer questions first) (HGATE-01)
- [x] 51-16-PLAN.md -- gap: CR51R2-C1 literal getattr/hasattr and class-pattern attribute reads refused unless pinned, SELFKEY bound to the round-2 plants (R51-41, R51-48, R51-49) (HTST-04)
- [x] 51-17-PLAN.md -- gap: CR51R2-C2 first-parent merge files, HEAD-equals-R blob pin, W2 skeleton-revert cases, I4 (R51-42, R51-43, R51-46, R51-47) (HGATE-04)
- [x] 51-18-PLAN.md -- gap: CR51R2-W1 claim sweep, W3 SELFKEY plants, I6 self-checks, I7 cache clears (R51-43, R51-44) (HGATE-01)
- [x] 51-19-PLAN.md -- gap: CR51R3-W1..W7, I3, I5 -- class-pattern and starred getattr plants, block check run by a test, MALFORMED counted as ruled, revert test on a simulated chain, unrelated-ruling pin, wider claim sweep (R51-59..R51-66) (HGATE-01)
- [x] 51-20-PLAN.md -- gap: CR51R4-W1, W2, I3 -- accepted skeleton blob pinned, a ruling block opens only at its own heading, docstring correction (R51-67..R51-71) (HGATE-04, HGATE-01)
- [x] 51-21-PLAN.md -- gap: CR51R5-C1, W1, I2 -- a pinned blob holding a ruling line is refused, a heading listing a second ruling opens no block, docstring correction (R51-72..R51-74) (HGATE-04, HGATE-01)
- [x] 51-22-PLAN.md -- gap: CR51R6-W1 and R51-76 -- a ruling block does not open at a heading whose prefix names another ruling, the record-pin mechanism removed (R51-75..R51-79) (HGATE-04, HGATE-01)
- [x] 51-23-PLAN.md -- gap: the 26 unfixed Phase 51 review ids listed in the packet with their rulings, 51-REVIEW-FIX.md and its check (R51-80..R51-86) (HGATE-01, HTST-04)
- [x] 51-24-PLAN.md -- gap: FIG newest_review_round_critical renamed newest_review_round_open_c, packet re-rendered (R51-88..R51-90) (HGATE-01, HTST-04)
- [x] 51-25-PLAN.md -- gap: pass-1 records set aside (51-SUITE-MISMATCH-PASS-1.md, 51-EMS-RECORD-PASS-1.md), EMS record reset to the skeleton, packet restored by hand; line-neutral amendments of 51-09/51-10 (R51-96, R51-98, R51-100..R51-103) (HGATE-02, HGATE-01) -- not autonomous
- [x] 51-26-PLAN.md -- gap: suite and EMS FIG sources cite short blob ids, RED test and in-memory disarm leg, two authorized expected values (R51-94, R51-99) (HGATE-01, HGATE-02)
- [x] 51-27-PLAN.md -- gap: M19-34 evidence (targeted run, Kernel-Power events, call path) and the blocking defect/stall checkpoint; keep-awake prepared for the developer; no fix pre-written (R51-95, R51-97) (HGATE-02) -- not autonomous
- [x] 51-28-PLAN.md -- gap: the post-F path rehearsed in git clone --local copies before F, EQUAL and MISMATCH states plus a rehearsal-marked R'; settles G2 (R51-94, R51-103) (HGATE-02, HGATE-01) -- not autonomous
- [x] 51-29-PLAN.md -- gap: code review of the gap diff with an explicit file list to 51-29-REVIEW.md, every finding disposed by the developer (HGATE-01, HGATE-02) -- not autonomous
- [x] 51-30-PLAN.md -- gap: re-freeze -- keep-awake checkpoint, gap set shown closed, wave-merge set, targeted pass within the 13, collected count and run order re-registered; then 51-09..51-11 by id (R51-94, R51-104) (HGATE-02) -- not autonomous
- [x] 51-31-PLAN.md -- gap: walk git reads re-issued on TimeoutExpired, then the named exit-6 refusal WALK_GIT_TIMEOUT; the walk's root check also refuses by name (R51-106 fixes 1+2, R51-110) (HGATE-02) -- not autonomous
- [x] 51-32-PLAN.md -- gap: _default_walk memoized per process under a key holding its call-time bindings; no mutant targets the walk (R51-106 fix 4) (HGATE-02) -- not autonomous
- [x] 51-33-PLAN.md -- gap: killer legs retried harness-wide on a raw TimeoutExpired or the walk refusal; a persisting timeout never counts as a kill (R51-106 fix 3, R51-107, R51-108) (HGATE-02)
- [x] 51-34-PLAN.md -- gap: full mutation-kill run, demo0 companion set and collected count by the orchestrator; 51-28..51-30 re-waved and 51-29's surface narrowed line-neutrally (R51-109, R51-111) (HGATE-02) -- not autonomous
- [x] 51-35-PLAN.md -- gap: the rehearsal driver excuses only the named selfkey clone limitation (reported per run) and reads -vv wrapped diffs whole; then 51-28 Task 2 re-runs over r51-28-clones-2 (R51-112, R51-113) (HGATE-02) -- not autonomous
- [x] 51-36-PLAN.md -- gap: walk memo key widened to every name the walk reaches plus a _git_env snapshot, _copy_walk tuple-normalized, killer-leg timeout matched on the refusal prefix; 5 tests (CR5129-W1, I1, I2; R51-122, R51-124, R51-125) (HGATE-02) -- not autonomous
- [x] 51-37-PLAN.md -- gap: rehearsal driver measures its porcelain baseline at start and matches template prefixes; build check gains --independent, relabels --double, scrubs GIT_* (CR5129-W2, I4, I5; R51-123, R51-127, R51-131) (HGATE-02) -- not autonomous
- [x] 51-38-PLAN.md -- gap: CR5129-I3 ledger record, 51-10 :129 and 51-29 :92 line-neutral, 51-30 re-waved after 51-40 (R51-121, R51-126, R51-128) (HGATE-02)
- [x] 51-39-PLAN.md -- gap: review round R2 to 51-29-REVIEW-R2.md (CR5129R2-, fixed surface, no ledger) and developer rulings (R51-129, R51-130) (HGATE-02) -- not autonomous
- [x] 51-40-PLAN.md -- gap: 51-28 driver re-run 2 at the new HEAD over r51-28-clones-3, G2 re-established (R51-114..121) (HGATE-02) -- not autonomous
- [x] 51-41-PLAN.md -- gap: _walk_memo_key and _copy_walk docstrings state value equality, hashability and flat str sequences (CR5129R2-I1, I2; R51-144, R51-145) (HGATE-02)
- [x] 51-42-PLAN.md -- gap: rehearsal driver compares sorted porcelain lines and a wider no-literal regex; marks explained only for real ITEM_IDS (CR5129R2-I3, I4; R51-146, R51-137, R51-150) (HGATE-02)
- [x] 51-43-PLAN.md -- gap: build check refuses duplicate outputs and a missing child output; build_once checks the hayes_verify import root (CR5129R2-I5, I6; R51-138, R51-139, R51-150) (HGATE-02)
- [x] 51-44-PLAN.md -- gap: line-neutral edits 51-30 every-round and baseline, 51-29 :95, 51-10 :129 command, 51-40 driver pins; 51-44-AMEND-CHECK (CR5129R2-W1, I7, I8, I9; R51-143, R51-140, R51-147, R51-148, R51-151) (HGATE-02)
- [x] 51-45-PLAN.md -- gap: build check refuses an existing output path; import root checked once for every mode, children's IMPORT ROOT lines printed (CR5129R3-I1, I2; R51-163, R51-164, R51-171) (HGATE-02)
- [x] 51-46-PLAN.md -- gap: rehearsal driver also guards all-files porcelain lines and content sha256; widened n0 literal regex (CR5129R3-I3, I4; R51-165, R51-166, R51-171) (HGATE-02)
- [x] 51-47-PLAN.md -- gap: 51-30 (b) highest round reads 0, (a) covers 51-41+, 51-40 pins and lines; 51-47-AMEND-CHECK runs the driver; 51-47-PRECONDITION-B-CHECK (CR5129R3-W1, I5, I6; R51-162, R51-167, R51-168, R51-172..174) (HGATE-02)
- [x] 51-48-PLAN.md -- gap: build check existing_outputs drops the dead symlink clause (CR5129R4-I5; R51-187) (HGATE-02)
- [x] 51-49-PLAN.md -- gap: 51-30 (b) counts every round, Fix-before-F record, frontmatter only, refuses strays; 51-49-PRECONDITION-B-CHECK runs it through Git Bash (CR5129R4-W1, I1, I3, I4; R51-182, R51-183, R51-185, R51-186, R51-193) (HGATE-02)
- [x] 51-50-PLAN.md -- gap: 51-30 (a) names 51-48..51-50, 51-40 :138 warning, 51-50-AMEND-CHECK re-pins (b) code, 51-40 pin lines and driver (CR5129R4-I2, I6; R51-181, R51-184, R51-188, R51-191, R51-192) (HGATE-02)
- [x] 51-51-PLAN.md -- gap: 51-30 (b) round-prefix and per-round uniqueness of Critical ids; 51-51-PRECONDITION-B-CHECK adds the cross-section case (CR5129R5-W1, W2; R51-200, R51-201, R51-206) (HGATE-02)
- [x] 51-52-PLAN.md -- gap: 51-30 (a) names 51-51..51-52, 51-40 :138 warning binds the orchestrator, 51-52-AMEND-CHECK re-pins (CR5129R5-I3, I4; R51-202, R51-203, R51-191, R51-192) (HGATE-02)

### Phase 52: Records -- Dispatch Rule, Metadata, Phase 50 Round 3 & Phase 48 Line
**Goal**: Before any code phase, the records that govern v6.2 are true. The v6.2 dispatch rule is
written down (Q6, Q7); each of the 27 v6.1 requirement ids missing from SUMMARY `requirements-completed`
is back-filled by hand into the SUMMARY that completed it (Q15); Phase 50 gets a fresh goal-backward
round-3 re-verification in a new file covering 418bf1eaee, with the round-2 file left byte-unchanged so
its citations hold (Q13); and the ROADMAP Phase 48 plans line is true by a line-neutral edit or a cited
record (Q19). Which SUMMARY gets which id, and the metadata key form, are sub-forks asked in this
phase's discussion (Q8). No `src/`, `schemas/`, `tests/` or `scripts/` file changes in this phase.
**Depends on**: Nothing (first phase of v6.2; follows Phase 51)
**Requirements**: KGOV-01, KMETA-01, KWR-05, KREC-01
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. `.planning/v6.2-DISPATCH-RULE.md` states that every v6.2 plan names its permitted `src/`,
     `schemas/`, `tests/` and `scripts/` paths and its dispatch prompt carries that list, and that a ruled
     fork pre-authorizes only the codes, counts and assertions its option names, anything else being a
     developer stop; every later v6.2 PLAN.md can be inspected for its list.
  2. Each of the 27 v6.1 requirement ids appears in `requirements-completed` in the frontmatter of the
     SUMMARY that completed it, placed and keyed as the developer's verbatim sub-fork rulings name, edited
     by hand with no `requirements.mark-complete` call; a byte comparison against the phase-start commit
     shows no SUMMARY body line changed.
  3. A new round-3 re-verification file for Phase 50 exists, is goal-backward and names 418bf1eaee among
     what it covers, and `git diff --quiet 8bedd97216 HEAD --
     .planning/phases/50-test-governance-expected-failures-nyquist/50-VERIFICATION.md` exits 0.
  4. The ROADMAP Phase 48 `**Plans**` line names its four ticked plans 48-01..48-04, any edit made for it
     leaves the ROADMAP line count unchanged, and a written record cites the commit that made it true;
     `git diff --quiet <phase-start commit> HEAD -- src schemas tests scripts pyproject.toml .gitignore`
     exits 0.
**Plans**: 3 plans (52-01..52-03), 3 strictly sequential waves; 52-03 is orchestrator-run and not autonomous (planning picks R52-01, R52-02 in 52-RULINGS-PLAN.md)
- [x] 52-01-PLAN.md -- v6.2 dispatch rule and the KREC-01 closing record, with 52-RECORDS-CHECK (KGOV-01, KREC-01)
- [x] 52-02-PLAN.md -- the 27-id requirements-completed back-fill into 17 SUMMARYs, insert-only, with 52-METADATA-CHECK (KMETA-01)
- [x] 52-03-PLAN.md -- Phase 50 round-3 re-verification to 50-VERIFICATION-R3.md by gsd-verifier, with 52-R3-CHECK (KWR-05) -- not autonomous

### Phase 53: Code Debt -- Compare Default, Seal Checks, Comment & Expected Failures
**Goal**: The carried code warnings are fixed as ruled and the 13 expected failing ids are settled.
`compare` in `scripts/suite_shard_tools.py` defaults to `V61_EXPECTED_FAILED_IDS` with the D40-07 test
kept (WR1, Q9); both seal checks, TERMINAL_PACKAGE_CONTENT_MISMATCH and the Phase 44 digest check in
`_sealed_consistent`, are kept and each proven load-bearing (WR2, Q10); the stale comment at
`tests/v61_closing_packet.py:690` is rewritten in place (WR4, Q12); and each of the 13
`V61_EXPECTED_FAILED_IDS` is diagnosed or re-ruled (Q19). The 13-ids approach and whether a small
helper is lifted in `src/` for WR2 are sub-forks asked in this phase's discussion (Q8); the expected
failed set this phase ends with is the one Phase 55's governed suite is compared against (KGATE-02).
Each plan names its permitted paths under the v6.2 dispatch rule, and nothing in `../ems` changes.
**Depends on**: Phase 52
**Requirements**: KWR-01, KWR-02, KWR-04, KXF-01
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. Code inspection shows `compare` defaults `expected_failed` to `V61_EXPECTED_FAILED_IDS`;
     `test_the_run_comparison_reports_a_missing_an_extra_and_a_moved_node_id` still exists and passes,
     changed only as the Q9 option names, and the removed-tests check in
     `tests/test_suite_shard_completeness.py` passes.
  2. Both seal checks remain in `src/`, and two named in-memory tests each disarm one check and show the
     other still refuses; any helper lifted in `src/` is the one the developer's sub-fork ruling names,
     and the crash-matrix call-site and module-name lists pass with it.
  3. `tests/v61_closing_packet.py` no longer says "HTST-04 and HGATE-* are open", its line count is
     unchanged, and its diff against the phase-start commit is that one comment line and nothing else.
  4. A written record names each of the 13 `V61_EXPECTED_FAILED_IDS` with its diagnosed cause or its
     re-ruling, under the approach the developer rules as this phase's sub-fork; the resulting expected
     failed set is recorded as the developer's verbatim ruling for Phase 55 to compare against, and the
     `../ems` sibling tree's HEAD and status are recorded equal before and after.
  5. Every path the phase edits is on its plan's permitted list, any test added is listed in
     `tests/suite_shards.json`, and the shard partition test passes.
**Plans**: 8 plans (53-01..53-08), 8 strictly sequential waves in the order 53-02, 53-03, 53-04, 53-05, 53-01, 53-06, 53-07, 53-08; 53-01 and 53-07 are orchestrator-run and not autonomous (EMS records by the developer's own ! command); rulings R53-01..R53-08 in 53-RULINGS-PLAN.md
- [x] 53-01-PLAN.md -- EMS Record 1 from the developer's ! command, taken immediately before 53-06 (KXF-01, SC4) -- not autonomous
- [x] 53-02-PLAN.md -- compare defaults to V61_EXPECTED_FAILED_IDS (block moved), one identity test, V62_EXPECTED_FAILED_IDS (the nine) and its pin (KWR-01, KXF-01)
- [x] 53-03-PLAN.md -- two in-memory tests proving each seal check load-bearing, no src change (KWR-02)
- [x] 53-04-PLAN.md -- tests/v61_closing_packet.py :690 and :725 comments rewritten line-neutral (KWR-04)
- [x] 53-05-PLAN.md -- fence-mask check fixed with an in-memory RED/GREEN test; #8, #9 pass (KXF-01)
- [x] 53-06-PLAN.md -- timed build, then the :33 timeout set to T = ceil(1.5 x S / 10) x 10; #10, #11 pass (KXF-01)
- [x] 53-07-PLAN.md -- shard-3 re-measured by the orchestrator, then EMS Record 2 from the developer's ! command (KXF-01) -- not autonomous
- [x] 53-08-PLAN.md -- 53-XF-CHECK committed first, then 53-XF-RECORD naming all 13 ids (KXF-01)

### Phase 54: Nyquist Validation of Phases 48-51
**Goal**: After the Phase 53 code has landed, each of `48-VALIDATION.md` to `51-VALIDATION.md` is
brought to Nyquist compliance or its remaining gaps are put to the developer as residuals, and Phase 47
is recorded N/A as records-only (Q14). Residuals are ruled at a developer checkpoint, as Phase 50 did
for phases 40-46; that checkpoint is never auto-approvable and is never satisfied by agent-authored
text.
**Depends on**: Phase 53
**Requirements**: KNYQ-01
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. Each of `48-VALIDATION.md` to `51-VALIDATION.md` reads `nyquist_compliant: true` and
     `wave_0_complete: true`, or records each remaining gap as a developer-ruled residual citing the
     ruling, written after the last code commit of Phase 53; any test added is listed in
     `tests/suite_shards.json`.
  2. A written record states Phase 47 is N/A for Nyquist as records-only, citing the commits that show
     no `src/`, `schemas/` or `tests/` change in that phase.
  3. No VALIDATION.md of phases 48-51 states compliance in its frontmatter while its own sign-off
     checkbox is unticked (the `49-VALIDATION.md` :5 / :91 contradiction is resolved).
  4. The residual checkpoint's answers are recorded verbatim from the orchestrator's own
     `AskUserQuestion`, the record is committed, and a partial ruling closes only the residuals it names.
**Plans**: 8 plans (54-01..54-08), 8 strictly sequential waves; 54-06 is the blocking residual checkpoint, orchestrator-run and not autonomous; rulings D54-01..05 in 54-CONTEXT.md, planning picks R54-01..10 in 54-RULINGS-PLAN.md
- [x] 54-01-PLAN.md -- 47-VALIDATION.md, Phase 47 N/A as records-only (D54-04, SC2)
- [x] 54-02-PLAN.md -- two gap tests with load-bearing companions: 49:51 store line pins, 51:61 Phase 51 record (D54-02)
- [x] 54-03-PLAN.md -- 54-NYQUIST-CHECK.py.txt: row verdicts, map, rehearse, apply and cited modes, SELF-TEST 20/20
- [x] 54-04-PLAN.md -- evidence runs (141 passed, D48-08 gate, record checks), then 54-NYQUIST-MAP.md (49 rows, 42 mapped, 7 gaps)
- [x] 54-05-PLAN.md -- 54-CHECKPOINT-NYQ-CHECK.py.txt and the residual packet, rehearsed 5/5 before asking
- [x] 54-06-PLAN.md -- blocking residual checkpoint: 7 per-row questions by the orchestrator's own AskUserQuestion (SC4) -- not autonomous
- [x] 54-07-PLAN.md -- line-neutral VALIDATION edits for 48-51 (SC1, SC3), 54-CITED-LINES.md (D54-05), final checks at --end C8
- [x] 54-08-PLAN.md -- gap closure: CRLF-safe --cited (ROADMAP.md is CRLF) and 54-07 Task 2 finished (C8 2196f98b9d)

### Phase 55: Closing Gate -- Review Packet, Governed Suite & Blocking Ruling
**Goal**: The developer, not an agent, rules on each carried item's outcome. An agent-prepared v6.2
review packet, built by new `tests/v62_*` modules that import the v6.1 primitives, quotes every carried
item with its source record and outcome and names the command behind every figure, including FIG lines
for the 14th seal code and exit 36 (WR3, Q11); a `**Carried to the packet:**` guard proves listed
ruling ids land in the packet (Q17); the CR5129* findings (grouped) and T-50-98 (singly) are gate items
(Q16); the governed six-shard full suite runs at a frozen commit F; NEXT/NEXT_NONE from the v6.0 gate is
put to the developer again (Q19); and a blocking `checkpoint:human-verify` records the developer's own
answers. This checkpoint is never auto-approvable and is never satisfied by agent-authored text; until
performed, the correct record is that it has not been performed. No run is prepared or started, and
CLAUDE.md is not edited.
**Depends on**: Phase 54
**Requirements**: KGATE-01, KCARRY-01, KROUTE-01, KGATE-02, KGATE-03
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. The review packet exists, is labelled agent-prepared, and quotes every carried item with its source
     record and its outcome; a named test fails if an item is missing, a figure names no command, or the
     packet contains a ruling; `tests/v61_closing_gate.py` is unchanged and `tests/v61_closing_packet.py`
     differs from the v6.2 opening commit only by the KWR-04 comment line.
  2. The packet carries FIG lines for the seal finding-code count (14, including
     TERMINAL_PACKAGE_CONTENT_MISMATCH) and for the exit-code set including 36, each computed from code at
     F and naming its command.
  3. A packet test fails when a ruling id on a `**Carried to the packet:**` line in a v6.2 ruling record
     is absent from the packet, with its positive and negative controls both proven in memory.
  4. A measurement record shows the governed six-shard full suite run serially at one frozen commit F,
     and its failed ids equal the expected failed set as ruled under KXF-01; any shard over 3600 s is
     reported as measured, never adjusted.
  5. The CR5129* group, T-50-98 and NEXT/NEXT_NONE are each put to the developer as gate items; a gate
     test fails while the checkpoint is unperformed and passes only when a verbatim developer answer,
     relayed from the orchestrator's own `AskUserQuestion`, is recorded; the record is committed alone,
     a partial ruling closes only the items it names, and `git diff --quiet 1e84ed5e89 HEAD -- CLAUDE.md`
     exits 0.
**Plans**: 9 plans (55-01..55-09), 9 strictly sequential waves; 55-07 and 55-08 are orchestrator-run (governed run at F, the developer's ! EMS records); 55-09 is the blocking closing gate (40 questions, 10 calls), not autonomous; rulings D55-01..07 in 55-CONTEXT.md, picks R55-01..07 in 55-RULINGS-PLAN.md
- [x] 55-01-PLAN.md -- T-50-98 fail-closed test (D55-01) and --expected {v61,v62} for union-check/measure-record with three tests (D55-02)
- [x] 55-02-PLAN.md -- tests/v62_closing_gate.py: forty items, Covers, carried-id scan pinned at P0, neutral questions, ask payloads (D55-05, D55-07, KCARRY-01)
- [x] 55-03-PLAN.md -- gate record grammar, apply/rehearse, skeleton record committed (KGATE-03)
- [x] 55-04-PLAN.md -- tests/v62_closing_packet.py: v6.1 primitives, seal/exit FIG lines (Q11), EMS record skeleton and check (KGATE-01, D55-06)
- [x] 55-05-PLAN.md -- the forty item sections, KCARRY guard, SC1 rule, disclosures; 55-REVIEW-PACKET.md rendered and committed (KGATE-01, KCARRY-01)
- [x] 55-06-PLAN.md -- 55-GATE-CHECK.py.txt, test battery, collections, 55-PREREGISTRATION.md (READY)
- [x] 55-07-PLAN.md -- EMS Record 1 by the developer = F; six shards serially with the keep-awake helper (KGATE-02) -- not autonomous
- [x] 55-08-PLAN.md -- EMS Record 2; union-check/measure-record --expected v62; run record and packet re-render (KGATE-02) -- not autonomous
- [x] 55-09-PLAN.md -- blocking closing gate: the developer rules each carried item by the orchestrator's own AskUserQuestion (KGATE-03) -- not autonomous

### Phase 56: Records -- Dispatch Rule, 55-07/08/09 SUMMARYs, ROADMAP Lines & Full-Sha Disclosure
**Goal**: Before Nyquist and re-verification, the records v6.3 rests on are true. The v6.3 dispatch rule
is written down (Q6 "Records-only v6.3", Q7) and cited by every v6.3 dispatch prompt; the three missing
Phase 55 SUMMARYs 55-07, 55-08 and 55-09 are hand-written by the orchestrator from the committed
records, each naming the ids it earns, with KROUTE-01's earning SUMMARY a sub-fork asked in this phase's
discussion (Q8); the ROADMAP Phase 54 plans line and the v6.2 rulings citation are corrected by a
raw-byte, CRLF-preserving, line-neutral edit located by content (Q11); and the Phase 54 check commands
are disclosed with the full base sha beside the audit's short-sha form, the v6.2 audit unedited (Q13).
No `src/`, `schemas/`, `tests/` or `scripts/` file changes in this phase.
**Depends on**: Nothing (first phase of v6.3; follows Phase 55)
**Requirements**: LGOV-01, LMETA-01, LREC-01, LREC-02
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. `.planning/v6.3-DISPATCH-RULE.md` states Q6 (no edit under `src/`, `schemas/`, `tests/` or
     `scripts/`; each plan lists its `.planning/` paths; any need for code is a developer stop) and Q7;
     every v6.3 PLAN.md can be inspected for its `.planning/` path list and a dispatch prompt citing the
     rule; `git diff --quiet d37e54d481 HEAD -- src schemas tests scripts pyproject.toml .gitignore`
     exits 0.
  2. `55-07-SUMMARY.md`, `55-08-SUMMARY.md` and `55-09-SUMMARY.md` exist with `requirements-completed`
     reading `[]`, `[KGATE-02]` and `[KGATE-03]` respectively, and KROUTE-01 added to exactly the one
     SUMMARY the developer's verbatim sub-fork ruling names; `git diff --name-status d37e54d481 HEAD --
     .planning/phases/55-*` lists only those three files, each as added, and no line of them starts
     with the carry phrase.
  3. In `.planning/ROADMAP.md` the Phase 54 plans line reads 8 plans and 8 strictly sequential waves and
     the v6.2 rulings citation reads Q1-Q23, both located by content; a raw-byte count of the commit
     that makes the edit shows the line count, the CRLF count and the 2 bare CRs unchanged, the Phase 54
     SC3 line citing `49-VALIDATION.md` byte-identical, and the edit is disclosed in the phase record.
  4. The Phase 56 record shows both Phase 54 check commands with the full base sha
     `16d6df9c5de7176231a848b639c36ba9ccc0facc` printing `PROBLEMS 0` beside the short-sha form
     `16d6df9c5d` printing `PROBLEMS 2`, with the reproduction, and `git diff --quiet 33eb2182dc HEAD --
     .planning/v6.2-MILESTONE-AUDIT.md` exits 0.
**Plans**: 4 plans (56-01..56-04), 4 strictly sequential waves; 56-02 is orchestrator-run (Q8), not autonomous; ruling D56-01 in 56-CONTEXT.md, planning ruling R56-01 (developer selection) in 56-RULINGS-PLAN.md
- [x] 56-01-PLAN.md -- v6.3 dispatch rule (Q6, Q7) and 56-DISPATCH-CHECK.py.txt (LGOV-01)
- [x] 56-02-PLAN.md -- orchestrator hand-writes 55-07/08/09 SUMMARYs, KROUTE-01 in 55-09 per D56-01 (LMETA-01) -- not autonomous
- [x] 56-03-PLAN.md -- raw-byte, line-neutral ROADMAP edit of the Phase 54 plans line and the v6.2 rulings citation; 56-RECORD.md (LREC-01)
- [x] 56-04-PLAN.md -- Phase 54 checks with short and full base sha, recorded as measured per R56-01; 56-DISCLOSURE-CHECK.py.txt (LREC-02)

### Phase 57: Nyquist Validation of Phases 52, 53 & 55
**Goal**: After the Phase 56 records have landed, v6.2's own phases have a Nyquist record without any
new test (Q10). Phase 52 is recorded N/A as records-only; each Phase 53 and Phase 55 VALIDATION row is
mapped to an existing passing test node or a committed record check; Phase 54 rests on P54_W4 and is not
re-mapped. Every row no existing check settles is put to the developer at a blocking residual
checkpoint, one question per row. That checkpoint is never auto-approvable and is never satisfied by
agent-authored text; until performed, the correct record is that it has not been performed. v6.3
records live outside `.planning/phases/52-*`..`55-*`.
**Depends on**: Phase 56
**Requirements**: LNYQ-01
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. A written record states Phase 52 is N/A for Nyquist as records-only, citing the commits that show no
     `src/`, `schemas/` or `tests/` change in that phase.
  2. A v6.3 map record names, for every row of `53-VALIDATION.md` and `55-VALIDATION.md`, either an
     existing test node with its passing result at a recorded commit or a committed record check with
     its command, or marks the row residual; no row is omitted, and `git diff --quiet d37e54d481 HEAD --
     src schemas tests scripts` exits 0 (no new test).
  3. Each residual row is put to the developer through the orchestrator's own `AskUserQuestion`, one
     question per row; the answers are recorded verbatim, the record is committed, and a partial ruling
     closes only the rows it names.
  4. Phase 54 is recorded as resting on P54_W4 with that ruling cited and none of its rows re-mapped, and
     `git diff --quiet d37e54d481 HEAD -- .planning/phases/52-* .planning/phases/53-*
     .planning/phases/54-*` exits 0.
**Plans**: 10 plans (57-01..57-10), 10 strictly sequential waves (57-07..57-10 are gap_closure from the code review rounds, R57E-01/R57E-02); 57-03 (node runs, D57-01) and 57-06 (blocking residual checkpoint, D57-03) are orchestrator-run, not autonomous; decisions D57-01..03 in 57-CONTEXT.md
- [x] 57-01-PLAN.md -- Phase 52 N/A record and Phase 54 P54_W4 record; 57-NA-CHECK.py.txt (LNYQ-01, SC1, SC4)
- [x] 57-02-PLAN.md -- 57-NYQUIST-CHECK.py.txt: all 37 53/55 rows pinned as code, classes, --nodes, --map (LNYQ-01)
- [x] 57-03-PLAN.md -- orchestrator runs every mapped node at a v6.3 commit, transcripts committed (LNYQ-01, D57-01) -- not autonomous
- [x] 57-04-PLAN.md -- 57-NYQUIST-MAP.md written by code against the run evidence (LNYQ-01, SC2)
- [x] 57-05-PLAN.md -- 57-CHECKPOINT-NYQ-CHECK.py.txt and packet (16 questions), rehearsed over answered records (LNYQ-01)
- [x] 57-06-PLAN.md -- blocking residual checkpoint, the orchestrator's own AskUserQuestion, record committed alone (LNYQ-01, SC3) -- not autonomous
- [x] 57-07-PLAN.md -- gap closure CR57-01/02/03/06: 57-NYQUIST-CHECK rules E3, T6, guard MW, self-test s16-s28 (LNYQ-01)
- [x] 57-08-PLAN.md -- gap closure CR57-04/05/07: NA mutants m10-m13, render_guard, --require-performed (LNYQ-01)
- [x] 57-09-PLAN.md -- gap closure CR57R2-01..04 (R57E-01): call-site self-tests s29, c18-c20; 57-SC3-GATE-RECORD.md (LNYQ-01)
- [x] 57-10-PLAN.md -- gap closure CR57R3-01 (R57E-02): pair-world leg in c19/c20 (LNYQ-01)

### Phase 58: Re-verification of Phases 52, 53 & 55 to -R2 Files
**Goal**: Last, so it sees the final records, each of phases 52, 53 and 55 gets a fresh goal-backward
round-2 re-verification in a new `-R2` file outside `.planning/phases/52-*`..`55-*`, with the original
VERIFICATION files left byte-unchanged so the v6.2 packet's quotations hold (Q9). 52's item 2 is
settled by actually re-running the v6.1 closing packet and gate tests at HEAD, and each already-ruled
HEAD-red check is named with the ruling that settled it, never re-ruled by an agent.
**Depends on**: Phase 57
**Requirements**: LVER-01
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. Three new `-R2` VERIFICATION files for phases 52, 53 and 55 exist outside
     `.planning/phases/52-*`..`55-*`, each goal-backward and naming the last Phase 56 and Phase 57
     commits it covers, and `git diff --quiet d37e54d481 HEAD --
     .planning/phases/5[235]-*/5?-VERIFICATION.md` exits 0 (the three originals unchanged).
  2. The 52 `-R2` file records the result of `./.venv/Scripts/python.exe -m pytest
     tests/test_v61_closing_packet.py tests/test_v61_closing_gate.py` run at a named HEAD commit, with
     the counts as measured and the exit code read from pytest itself, not from a pipe.
  3. Each already-ruled HEAD-red check is named in its `-R2` file with the ruling that settled it
     (52-RECORDS 2 by R52-03, 53-XF 7 by C4, 55-GATE 1 by the post-REC ruling); any other red check is
     reported as a finding for the developer, not ruled.
  4. `git diff --quiet d37e54d481 HEAD -- src schemas tests scripts CLAUDE.md` exits 0 at the end of the
     phase.
**Plans**: 7 plans (58-01..58-07), 5 waves (58-07 is gap_closure from the code review, R58E-02/R58E-03); 58-02 (the D58-01 re-run) and 58-03..58-06 are orchestrator-run, not autonomous; decisions D58-01..02 in 58-CONTEXT.md, planning rulings R58-01..02 in 58-RULINGS-PLAN.md
- [x] 58-01-PLAN.md -- 58-R2-CHECK.py.txt: legs R0-R8, self-test 29/29, committed alone first (LVER-01)
- [x] 58-02-PLAN.md -- the 52 item-2 re-run of the v6.1 packet and gate tests at HEAD, transcript by code (LVER-01, SC2, D58-01) -- not autonomous
- [x] 58-03-PLAN.md -- 58-52-VERIFICATION-R2.md (R58-01, the run, the dirty-import disclosure) (LVER-01) -- not autonomous
- [x] 58-04-PLAN.md -- 58-53-VERIFICATION-R2.md (C4, Record 3, the 7 residuals) (LVER-01) -- not autonomous
- [x] 58-05-PLAN.md -- 58-55-VERIFICATION-R2.md (R58-02, 7475a20f81, the 9 residuals) (LVER-01) -- not autonomous
- [x] 58-06-PLAN.md -- phase-end gate, 58-GATE-RUN.txt by code (LVER-01, SC1-SC4) -- not autonomous
- [x] 58-07-PLAN.md -- gap closure CR58-01, WR58-01..03 (R58E-02) and V12 (R58E-03): 58-R2-CHECK SELF-TEST 43/43, gate re-run 58-GATE-RUN-R2.txt (LVER-01)

### Phase 59: Verify and Vendor -- EMS Verify Record, 2.0.3 Byte-Copy & Pin Record
**Goal**: Before any file names `1544dc19ba` as the current Hayes applicability pin, the developer's own
three EMS verify steps have printed PASS and that is on the record (E1, E5, Q10). The v6.4 dispatch rule is
written down (Q9 "New files only", Q11) and the EREG-01 regression baseline is measured before the first
edit. The developer runs the three steps on the EMS tree with `!` (`--validate --at-pin` at `1544dc1`;
plain `--validate` at `87a46d1` or later; the notice check), never an agent; the output is committed
verbatim by script and a committed check asserts three PASS results and the pin sha. A non-PASS stops for
the developer. Only after that check passes does the developer show the 2.0.3 authority with `!`, a
byte-copy is committed under `tests/fixtures/ems_v2/` with its git blob id, and a pin record under
`docs/ems_v2/` declares the pin current (Q5, Q6). No agent command runs in `../ems`.
**Depends on**: Nothing (first phase of v6.4; follows Phase 58)
**Requirements**: EGOV-01, EVER-01, EPIN-01 (EREG-01's baseline is measured here, before the first edit)
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. `.planning/v6.4-DISPATCH-RULE.md` states Q9 with the exact permitted paths and Q11, and a committed
     check asserts that every v6.4 PLAN.md carries its permitted-paths section; a baseline of the ten
     EREG-01 test files, with per-test outcomes, is committed before the first file outside `.planning/`
     is added.
  2. A Phase 59 record carries the developer's `!` output of the three verify steps verbatim, written by
     script, and a committed check over it asserts three PASS results and the sha
     `1544dc19ba235d732c832d1651895550ed5a265d`; if any step is not PASS, the record says so and the phase
     stops for the developer with no pin record and no vendored copy written.
  3. The vendored copy under `tests/fixtures/ems_v2/` and the pin record under `docs/ems_v2/` are first
     added in commits later than the commit that adds the verify record and its check (inspectable with
     `git log --diff-filter=A`); the blob id recorded beside the copy equals `git rev-parse HEAD:<copy
     path>`, and a `tests/test_ems_v2_*.py` test checks the copy against `../ems` at the pin when pytest
     runs.
  4. `git diff --name-status --diff-filter=MDRT 2237ab9d23 HEAD -- src schemas tests scripts docs
     .gitignore` prints nothing, so `CONFIRMED_EMS_PIN`, `RECORDED_EMS_PIN`, the approved profile, the
     goldens and `PINNED_APPLICABILITY_RECORDS.json` keep `62a8955`; and `git diff --name-only
     --diff-filter=A 2237ab9d23 HEAD -- src schemas tests scripts docs` lists only paths under the Q9
     permitted paths.
  5. The ten EREG-01 test files rerun at the phase's end show no outcome change against the baseline, or
     each change is put to the developer per test and the ruling recorded verbatim, never repaired.
**Plans**: 8 plans (59-01..59-08), 8 strictly sequential waves (59-07 and 59-08 are gap_closure from code-review rounds 1 and 2, R59E-01 and R59E-04); 59-02 (EREG-01 baseline), 59-03 Task 1 (verify record), 59-04 (three blocking developer checkpoints and the copy) and 59-06 (phase-end runs, per-test rulings) are orchestrator-run, not autonomous; decisions D59-01..04 in 59-CONTEXT.md, planning rulings R59-01..03 in 59-RULINGS-PLAN.md
- [x] 59-01-PLAN.md -- v6.4 dispatch rule + 59-DISPATCH-CHECK.py.txt, self-test 18/18 (EGOV-01, SC1, SC4)
- [x] 59-02-PLAN.md -- EREG-01 baseline: runs A (ten files) and B (sweep watchlist), transcript by code, before any tests/ file (EREG-01) -- not autonomous
- [x] 59-03-PLAN.md -- the developer's verify paste committed alone, then tests/test_ems_v2_verify_record.py + its shard-3 row (EVER-01, SC2) -- Task 1 not autonomous
- [x] 59-04-PLAN.md -- developer fetch, cat-file, ls-tree and cmd copy into docs/ems_v2/; blob-id check; copy, sidecar and pin record (EPIN-01, SC3) -- not autonomous
- [x] 59-05-PLAN.md -- tests/test_ems_v2_pin_copy.py + its shard-3 row (EPIN-01, SC3)
- [x] 59-06-PLAN.md -- phase-end runs A and B compared with the baseline; per-test rulings if any change (EREG-01, SC4, SC5) -- not autonomous
- [x] 59-07-PLAN.md -- gap closure WR59-01..09 (R59E-01): the three committed checks and the two v6.4 tests strengthened additively (EGOV-01, EVER-01, EPIN-01, EREG-01)
- [x] 59-08-PLAN.md -- gap closure WR59R2-01..05 (R59E-04): DISPATCH-CHECK SELF-TEST 99/99, EREG-COMPARE 29/29 with the pinned run set; SC5 re-run under R59E-08, CHANGES 0 (EGOV-01, EVER-01, EPIN-01, EREG-01)

### Phase 60: Target Classification -- Schema & RiskMVP Eight-Fact Record
**Goal**: The target description carries the eight classification facts (E4) in a new record, never in a
pinned schema or contract (Q7). A new schema `schemas/ems_v2_target_classification.schema.json` requires
all eight facts (`production`, `internet_exposed`, `contains_customer_data`, `ai_enabled`, `owner`,
`tier`, `service_criticality`, `data_classification`), each `KNOWN_TRUE`, `KNOWN_FALSE` or `UNKNOWN`, and a
committed record carries them for RiskMVP at `42aa362c76980a934fbaa470e603b48c7ef4b0b7`. Every value is
the developer's, given one at a time at a blocking human checkpoint; no agent infers or defaults a value.
The checkpoint is never auto-approvable and never satisfied by agent-authored text; until performed, the
correct record is that it has not been performed. If the vendored v2 document gives a fact another value
form, that is a finding for the developer at this phase, not an agent choice.
**Depends on**: Phase 59
**Requirements**: EFACT-01, EFACT-02
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. A `tests/test_ems_v2_*.py` test validates the RiskMVP record against the new schema and shows the
     schema rejecting a record that omits any one of the eight facts and a record that gives a fact a
     value outside `KNOWN_TRUE`, `KNOWN_FALSE` and `UNKNOWN`.
  2. Each of the eight values is put to the developer through the orchestrator's own `AskUserQuestion`,
     one fact per question, and the answers are committed verbatim in a ruling record; a committed test
     or check asserts that the RiskMVP record's eight values equal the recorded answers, and a partial
     ruling fills only the facts it names.
  3. Any fact the vendored v2 copy gives in a value form other than the three states is recorded as a
     finding put to the developer, with the developer's ruling recorded verbatim; no such form is adopted
     or mapped by an agent.
  4. The Phase 59 new-files-only checks against `2237ab9d23` still print nothing for existing files (so
     no demo1a or demo1b target contract, schema or fixture changes), and the ten EREG-01 test files show
     no outcome change against the baseline, or each change is put to the developer per test.
**Plans**: 13 plans (60-01..60-13), 13 strictly sequential waves in the order 60-01..05, 60-09..13, 60-06..08 (60-09..13 are gap_closure from code-review rounds 1-3, R60E-01..05); 60-05, 60-11, 60-13 (reviews and rulings), 60-06 (the blocking eight-fact checkpoint, D60-04/05) and 60-08 (phase-end runs) are orchestrator-run; decisions D60-01..09 in 60-CONTEXT.md, execution rulings R60E-01..05 in 60-RULINGS-EXECUTE.md
- [x] 60-01-PLAN.md -- tests/test_ems_v2_target_questions.py: question generator from the vendored copy (D60-03), SC3 copy rules, question sheet + D60-01 finding record, shard-3 row (EFACT-01, EFACT-02, SC3)
- [x] 60-02-PLAN.md -- schemas/ems_v2_target_classification.schema.json + tests/test_ems_v2_target_classification.py part 1: accept/reject, schema mutants, identity ast cross-check, shard-3 row (EFACT-01, SC1)
- [x] 60-03-PLAN.md -- skeleton ruling record (UNASKED), answer writer, ruling parser R1-R7, 20-case rehearsal (EFACT-02, SC2)
- [x] 60-04-PLAN.md -- render_record/write_record, R8/R9 record-equals-ruling, 11-case coupling rehearsal; no record written (EFACT-01, EFACT-02, SC2)
- [x] 60-05-PLAN.md -- code review into 60-REVIEW.md, R60E-01 on the findings; Criticals gap-closed (EFACT-01, EFACT-02) -- not autonomous
- [x] 60-09-PLAN.md -- gap closure WR60-02, WR60-03 (R60E-01): per-control fields quoted in every question, options scoped to the resolution table, copy rules S6-S8, S5 halves (EFACT-01, EFACT-02)
- [x] 60-10-PLAN.md -- gap closure WR60-01, WR60-04..06 (R60E-01): schema path shapes, answer-file check T1-T3, strict notes, unreferenced findings fail R5 (EFACT-01, EFACT-02)
- [x] 60-11-PLAN.md -- re-review to 60-REVIEW-R2.md, gate STOP_R2_WARNINGS_TO_DEVELOPER, R60E-02..04 ruled (EFACT-01, EFACT-02) -- not autonomous
- [x] 60-12-PLAN.md -- gap closure WR60R2-01..04 (R60E-02..04): typed none / empty answer, one LF rule, finding line 13, S7 halves (EFACT-01, EFACT-02)
- [x] 60-13-PLAN.md -- re-review to 60-REVIEW-R3.md, gate STOP_R3_WARNINGS_TO_DEVELOPER, R60E-05 ruled; WR60R3-01 closed by the 60-06 gate edit (EFACT-01, EFACT-02) -- not autonomous
- [x] 60-06-PLAN.md -- the blocking checkpoint: eight AskUserQuestion calls, one fact each; ruling committed alone; partial pauses (EFACT-02, SC2) -- not autonomous
- [x] 60-07-PLAN.md -- RiskMVP record docs/ems_v2/ems_v2_target_classification_riskmvp_42aa362c.json written by script from the COMPLETE ruling, committed alone (EFACT-01, EFACT-02, SC1, SC2)
- [x] 60-08-PLAN.md -- phase end: runs A-D, compare with the Phase 59 baseline, SC4 diff, dispatch check (EREG-01, SC4) -- not autonomous

### Phase 61: Decision Reader -- Consumption Rules & Decision View
**Goal**: Hayes reads the published v2 authority shape at the pin and shows each control's decision as
published (E4). A new module `src/hayes_verify/ems_v2_decision_reader.py` applies the three consumption
rules exactly: `NO_RULE_WILL_BE_PUBLISHED` is a decision, never "not applicable"; `NOT_YET_DECIDED` shows
as undecided; `UNKNOWN` never resolves to not-applicable, so a rule-based control with a fact left
`UNKNOWN` stays `APPLICABILITY_UNRESOLVED`. It takes the Phase 60 record as input. A committed decision
view under `docs/ems_v2/` over the 80 controls is regenerated and checked by a test, and is not wired into
the evaluators or the run service (Q8). EREG-01 is verified here; the milestone then ends with the audit
and close rulings, with no gate packet and no full governed suite (Q3).
**Depends on**: Phase 60
**Requirements**: EREAD-01, EVIEW-01, EREG-01 (measured in every phase against Phase 59's baseline;
verified here)
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. `tests/test_ems_v2_*.py` tests over synthetic throwaway repos (the D22-08 precedent) show each
     consumption rule: a `NO_RULE_WILL_BE_PUBLISHED` control comes out as a decision and never as
     not-applicable; a `NOT_YET_DECIDED` control comes out undecided; a rule-based control whose
     condition reads an `UNKNOWN` fact comes out `APPLICABILITY_UNRESOLVED`, never not-applicable.
  2. A test runs the reader over the vendored 2.0.3 copy and the Phase 60 record, and the decision
     view's per-state counts are those read from the copy, not taken from the EMS notice.
  3. The committed decision view under `docs/ems_v2/` lists all 80 controls with a decision state each,
     and a test regenerates it and fails on any byte difference from the committed view.
  4. Not wired in: `git grep -l ems_v2_decision_reader -- src` lists only the module itself, and the
     Phase 59 new-files-only checks against `2237ab9d23` still print nothing for existing files.
  5. The ten EREG-01 test files rerun at the phase's end show no outcome change against the Phase 59
     baseline, or each change is put to the developer per test with the ruling recorded verbatim; a
     written record states the EREG-01 result for each of phases 59, 60 and 61.
**Plans**: 15 plans (61-01..61-15), 15 strictly sequential waves (gap plans 61-06..61-09 for R61E-01 with R61G-01/R61G-02, 61-10..61-11 for R61E-02, 61-12..61-13 for R61E-03, 61-14..61-15 for R61E-04, 61-05 re-waved to 15; each of 61-01..03 adds a shard-3 row to tests/suite_shards.json); 61-04 (pre-freeze code review, R61E-01) and 61-05 (phase-end runs, EREG-01 record) are orchestrator-run, not autonomous; decisions D61-01..06 in 61-CONTEXT.md; refusal rules beyond D61-05 are agent recommendations, labelled in 61-01
- [x] 61-01-PLAN.md -- src/hayes_verify/ems_v2_decision_reader.py test-first + tests/test_ems_v2_decision_reader.py: three consumption rules over tmp_path repos, refusal rules DR01-DR22 with in-memory load-bearing legs, shard-3 row (EREAD-01, EREG-01, SC1)
- [x] 61-02-PLAN.md -- tests/test_ems_v2_decision_reader_purity.py: import allowlist + environment-name check (D61-04), not-wired walk (Q8), crash-matrix sweeps and hygiene, planted violators, shard-3 row (EREAD-01, EREG-01, SC4)
- [x] 61-03-PLAN.md -- tests/test_ems_v2_decision_view.py + docs/ems_v2/ems_v2_decision_view_riskmvp_42aa362c.md: pre-registered figures 59/18/3 and 21/0/59, byte regeneration, shard-3 row (EVIEW-01, SC2, SC3)
- [x] 61-04-PLAN.md -- code review into 61-REVIEW.md before the freeze, R61E-01 on the findings; gap plans 61-06+ if any (EREAD-01, EVIEW-01) -- not autonomous
- [x] 61-06-PLAN.md -- gap: CR61-01, CR61-02 (DR13 five-row pin, R61G-01), WR61-01, WR61-02 in the reader; rotation test refused, TV leg (a) DR13 disarm in memory (R61G-02) (EREAD-01, EVIEW-01)
- [x] 61-07-PLAN.md -- gap: CR61-03 (no remote $ref), WR61-03, WR61-05, WR61-06 in the reader (EREAD-01)
- [x] 61-08-PLAN.md -- gap: WR61-04 rendered header and vocabulary text checks (EVIEW-01, EREAD-01)
- [x] 61-09-PLAN.md -- re-review into 61-REVIEW-R2.md, R61E-02 on the findings (EREAD-01, EVIEW-01) -- not autonomous
- [x] 61-10-PLAN.md -- gap: WR61R2-01 (check_schema exceptions refused, DR15), WR61R2-02 (vocabulary exactly the three results, DR13/DR20), WR61R2-03 (ReaderInputs exact types, DR00) (EREAD-01, EVIEW-01)
- [x] 61-11-PLAN.md -- re-review into 61-REVIEW-R3.md, R61E-03 on the findings (EREAD-01, EVIEW-01) -- not autonomous
- [x] 61-12-PLAN.md -- gap: CR61R3-01 (one checked read: exact ReaderInputs container and a single snapshot, DR00) and WR61R3-01 (non-ReaderInputs refused) (EREAD-01, EVIEW-01)
- [x] 61-13-PLAN.md -- re-review into 61-REVIEW-R4.md, R61E-04 on the findings (EREAD-01, EVIEW-01) -- not autonomous
- [x] 61-14-PLAN.md -- gap: WR61R4-01 (the DR00 container message names the class without running metaclass code: exact-str copy for type, type.__repr__ otherwise) (EREAD-01, EVIEW-01)
- [x] 61-15-PLAN.md -- re-review into 61-REVIEW-R5.md, R61E-05 on the findings (EREAD-01, EVIEW-01) -- not autonomous
- [x] 61-05-PLAN.md -- phase end: runs A-D, compare with the Phase 59 baseline, SC4 diffs, dispatch check, per-test rulings, 61-EREG01-RECORD.md for Phases 59-61 (EREG-01, SC4, SC5) -- not autonomous

### Phase 62: Translation -- Dispatch Rule, ems_v2_run_records Builder & 2.0.3 Records File
**Goal**: The v6.4 reader's decisions reach the run service's input in the form the run service already
accepts. `.planning/v6.5-DISPATCH-RULE.md` records the Q2/Q7 seam, and a committed check holds every v6.5
plan to it. A baseline of the WREG-01 test set is measured before the first edit. A new pure module
`src/hayes_verify/ems_v2_run_records.py` turns the decisions for the 21 `APPROVED_CONTROL_IDS` into the
closed 8-key record, citing 1544dc1, the v2 path and blob `e8637ed0aa`. Its output replaces
`docs/run_service/PINNED_APPLICABILITY_RECORDS.json`.
**Depends on**: Nothing (first phase of v6.5; follows Phase 61)
**Requirements**: WGOV-01, WBLD-01, WREC-01, WREG-01 (measured in every phase; verified in Phase 64)
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. `.planning/v6.5-DISPATCH-RULE.md` states the seam. A committed check asserts that every v6.5 plan
     carries a permitted-paths section and that every existing-file path listed in one lies inside the
     seam. The baseline of the WREG-01 test set is committed before the first source edit.
  2. The `decision_state` -> `code` mapping and the `applicability_source` stamp are given by the
     developer at a blocking checkpoint, recorded verbatim, and never chosen by an agent. A test asserts
     that no decision other than APPLICABLE yields `RESOLVED_APPLICABLE`.
  3. A test re-derives `docs/run_service/PINNED_APPLICABILITY_RECORDS.json` byte-for-byte from the
     vendored copy and the classification record. It asserts 21 records whose ids equal
     `APPROVED_CONTROL_IDS`, all uniformly stamped, each citing 1544dc1, the v2 path and `e8637ed0aa`.
  4. The builder is pure bytes-in: no git, subprocess or environment access, proven by an import and
     name check with a load-bearing leg.
  5. `git diff --quiet` holds over the 45 byte-pinned files, the `demo1a_*`/`demo1b_*` modules, the
     approved profile and `.gitignore`. Any WREG-01 outcome change is put to the developer per test.
**Plans**: 8 plans (62-01..62-08; 62-06..08 gap closure), all executed; 62-02 (WREG-01 baseline) and 62-05 (phase-end runs, per-test rulings at a blocking checkpoint) orchestrator-run; decisions D62-01..05 in 62-CONTEXT.md, planning rulings R62-01..03 in 62-RULINGS-PLAN.md; R62-B1 (baseline reds), R62-S1 (self-test gap 62-06), R62E-01..03 (review rounds 1-3) recorded verbatim

Plans:
- [x] 62-01-PLAN.md -- .planning/v6.5-DISPATCH-RULE.md + 62-DISPATCH-CHECK.py.txt (seam, permitted paths, R62-01 manifest leg vs base f46c390cc9, D62-01/D62-03 amendments pinned, in-memory self-test) (WGOV-01, SC1)
- [x] 62-02-PLAN.md -- WREG-01 baseline runs A/B/C committed before the first source edit (WREG-01, WGOV-01, SC1) -- not autonomous
- [x] 62-03-PLAN.md -- src/hayes_verify/ems_v2_run_records.py + tests/test_ems_v2_run_records.py + staged docs/ems_v2/ems_v2_run_records_2_0_3.json (15340 B, f1570977), shard-3 row, R62-02 widening in the same commit (WBLD-01, WREC-01, SC2, SC3)
- [x] 62-04-PLAN.md -- tests/test_ems_v2_run_records_purity.py: import closure, environment names, sweeps, load-bearing legs, shard-3 row (WBLD-01, SC4)
- [x] 62-05-PLAN.md -- phase end: pinned compare vs baseline, runs A/B/C, WREG/D62-03/WGOV commands, per-test rulings (WREG-01, WGOV-01, WREC-01, SC5) -- not autonomous
- [x] 62-06-PLAN.md -- gap: dispatch-check self-test s88/s89 tree-independent (R62-S1) (WGOV-01)
- [x] 62-07-PLAN.md -- gap: review Warnings CR62-WR-01..04 (real load-bearing legs, atomic write_staged, filesystem-scope gate, builder-name walk) (R62E-01) (WBLD-01, WREC-01)
- [x] 62-08-PLAN.md -- gap: allowlist scope gate replaces the FS_NAMES denylist, CR62R2-WR-01..03 (R62E-02); round-3 findings carried (R62E-03) (WBLD-01)

### Phase 63: Binding Switch -- Run Service Bound to 2.0.3, Profile Split & Not-Wired Gate
**Goal**: The run service binds applicability only to 2.0.3 (Q3): the records sha pin in
`run_service_entry.py` and `tests/test_run_service_applicability_pin.py`, and the citation identity in
`run_service_request.py` and `_applicability_bound`. A records file citing 62a8955 or blob 26197f68 is
refused. The approved profile `347364b8` stays unchanged, and the split between its `ems_pin` and the
applicability authority is recorded and enforced (Q4). The not-wired gate is narrowed so that only the
builder and its tests name the reader (Q5, Q7). The run-service import closure and the crash-matrix
module lists do not change.
**Depends on**: Phase 62
**Requirements**: WBIND-01, WSPLIT-01, WGATE-01, WREG-01
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. The run service accepts the Phase 62 records file. A committed negative control shows that a
     records file citing 62a8955 / 26197f68 is refused with a named stop.
  2. A named test shows that the profile `ems_pin` (62a8955) and the applicability authority (2.0.3)
     are each checked in their own place. The profile file and its ruling record are byte-unchanged,
     and a committed record states the split as ruled at Q4.
  3. `tests/test_ems_v2_decision_reader_purity.py` admits `ems_v2_run_records.py` and its tests as the
     only names of the reader, and asserts the reader is outside every `run_service_*` import closure,
     each with a load-bearing leg.
  4. `RUN_SERVICE_IMPORT_CLOSURE`, `ENTRY_FIRST_PARTY`, `MEASURED_CLOSURE` and the crash-matrix module
     lists are unchanged. `tests/test_run_service_pins.py` passes.
  5. Any WREG-01 outcome change against the Phase 62 baseline is named by a Phase 63 plan or put to the
     developer per test.
**Plans**: 10 plans (63-01..63-10; 63-07..10 gap closure after review rounds 1-4, rulings RV1-RV25), all executed; originally 6 strictly sequential waves; 63-06 (phase-end runs A/B/C/N, per-test rulings at a blocking checkpoint) is orchestrator-run, not autonomous; 63-04 (atomic swap) judges the uncommitted swap before committing and STOPs to the orchestrator on any unexpected red; decisions D63-01..05 in 63-CONTEXT.md, planning rulings R63-01..04 in 63-RULINGS-PLAN.md; constant names, the WSPLIT record path and no new test file are agent picks under the developer's delegation

Plans:
- [x] 63-01-PLAN.md -- R63-03 appended to .planning/v6.5-DISPATCH-RULE.md (lines 1-196 byte-identical) + 63-DISPATCH-CHECK.py.txt (helper-line-only rule, self-test 93/93) (WBIND-01)
- [x] 63-02-PLAN.md -- tests/test_ems_v2_run_records_purity.py: construct gate for CR62R3-WR-01..03 (match, global/nonlocal, attribute stores), 7 round-3 plants, WRITER_ONLY pinned (D63-04) (WREC-01)
- [x] 63-03-PLAN.md -- tests/test_ems_v2_decision_reader_purity.py: exact 5-path tests list + reader outside every run_service closure, each with a load-bearing leg (D63-05) (WGATE-01, SC3)
- [x] 63-04-PLAN.md -- atomic swap C63-4 (7 paths: install f1570977, v1 fixture 149c4187, 2.0.3 constants, citation switch, sha pins, 4 B-node rewrites, R63-03 helper line); 98 carried reds sha-pinned; packet before/after (R63-04) (WBIND-01, WREC-01, WREG-01, SC1, SC4)
- [x] 63-05-PLAN.md -- leg 1 SVC_APPLICABILITY_FILE_DIGEST_MISMATCH, leg 2 SVC_APPLICABILITY_FILE_NOT_BOUND, test_each_pin_is_checked_in_its_own_place, docs/ems_v2/ems_v2_pin_split_record.md, profile byte pin (WBIND-01, WSPLIT-01, SC1, SC2)
- [x] 63-06-PLAN.md -- phase end: pre-registered expected set, runs A/B/C/N vs Phase 62 baseline, per-test rulings at a blocking checkpoint (WREG-01, SC5) -- not autonomous
- [x] 63-07-PLAN.md -- gap closure (code review RV1/RV2/RV4): builder capability gate (writer-only callables call-only, self pin, nested-def) with 8 round-4 plants; WSPLIT-01 test + split record name both pin checks (WREC-01, WSPLIT-01)
- [x] 63-08-PLAN.md -- gap closure (round-2 review, RV14-RV16): builder pinned by its parsed-code digest (ast sha256 ca9abfc8) with the ruled-pin record check; replaces further gate rounds (WREC-01)
- [x] 63-09-PLAN.md -- gap closure (round-3 review, RV17-RV19): builder byte pin bedd48b5 with the ruled byte record check; RV16 record read at HEAD via git; .pyc and import-time rebinding carried (WREC-01)
- [x] 63-10-PLAN.md -- gap closure (round-4 review, RV20-RV23): ruling-record read hardened (--git-dir, --no-replace-objects) and its argv asserted; PATH-resolved git carried with RV18 (WREC-01)

### Phase 64: Outcomes -- Per-File Rulings on Changed Outputs & Full Governed Suite
**Goal**: With the 21 controls now APPLICABLE, their evaluators run. Every expected or golden output that
changes is regenerated by script, for example `EXPECTED_COUNTS*.json`,
`docs/run_service/TERMINAL_RECORD_GOLDEN.json` and the fixture-run goldens. Each is shown as a
before/after diff at a blocking `checkpoint:human-verify`, and accepted only by the developer's ruling for
that file (Q6). WREG-01 is verified here. The full governed six-shard suite then runs once in the
background, before the milestone audit (Q12).
**Depends on**: Phase 63
**Requirements**: WOUT-01, WREG-01 (verified here)
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. Every changed output file has a before/after diff and a verbatim developer ruling, one per file. A
     file left unruled is not changed, and the phase pauses. No ruling is agent-authored or
     auto-advanced.
  2. The accepted outputs are regenerated by a committed script, and the tests that read them pass at
     the phase end.
  3. A written record states the WREG-01 result for each of phases 62, 63 and 64. Every outcome change
     is either named by a plan, accepted under WOUT-01, or ruled per test by the developer.
  4. The full governed suite has run once at the phase end. Its result is recorded, and any outcome
     change in it has been put to the developer.
  5. `git diff --quiet` holds over the 45 byte-pinned files, the `demo1a_*`/`demo1b_*` modules, the
     approved profile and `.gitignore`.
**Plans**: 10 plans (64-01..64-10), 10 strictly sequential waves; 64-02 (S1 shard-row ruling), 64-06 (WOUT-01 per-file rulings), 64-08 (S2 shard counts, B1/B2 comparison basis) and 64-09 (classifier, full governed suite, per-test rulings) are orchestrator-run blocking checkpoints, not autonomous; decisions D64-01..14 in 64-CONTEXT.md, planning rulings R64-01..04, R64-06, R64-07 in 64-RULINGS-PLAN.md (R64-05 script location is an agent pick); plan-checker 3 rounds plus a targeted fix pass chosen by the developer Gap closure 64-11..64-15 added 2026-11-25 from 64-REVIEW.md (G00 'Gap-close CR64-01 first'); 15/15 complete; 64-VERIFICATION.md passed 5/5 (8b24ea13c4).

Plans:
- [x] 64-01-PLAN.md -- R64-01/R64-04/R64-06 appended to .planning/v6.5-DISPATCH-RULE.md; 64-DISPATCH-CHECK.py.txt (CHECK64: D11 ruled-output legs, D10 revised per R64-04, D7 revised per D64-09, self-test); RV24 wording (D64-08) (WOUT-01, WREG-01)
- [x] 64-02-PLAN.md -- S1: shard-3 row for tests/test_ems_v2_output_regen.py at a blocking checkpoint (D64-09, R64-05) (WREG-01) -- not autonomous
- [x] 64-03-PLAN.md -- tests/test_ems_v2_output_regen.py: generator from the real code path at E63 (D64-02), --out/--apply, D64-03 determinism tests, helper-independence child test (WOUT-01)
- [x] 64-04-PLAN.md -- regenerate into scratch; 64-WOUT-EDITS.json (49 positioned edits, every value attributed, D64-06); R64-02 rewrite drafts; off-tree probe (WOUT-01)
- [x] 64-05-PLAN.md -- 64-WOUT-PACKET.md rendered by script: one section per file/node, attribution flags first, full diffs (D64-04, D64-06) (WOUT-01)
- [x] 64-06-PLAN.md -- WOUT-01 per-file and R64-02 per-node rulings in batches of 4, verbatim, committed alone (D64-05, R64-01..03, R64-06) (WOUT-01) -- not autonomous
- [x] 64-07-PLAN.md -- apply only Accept/Rewrite ids by the committed script, one commit per batch; real-tree judge JUDGE_OK (D64-07) (WOUT-01, WREG-01)
- [x] 64-08-PLAN.md -- S2 shard counts (F2) and B1/B2 full-run comparison basis at a blocking checkpoint; tests/suite_shards.json edited only to the ruled option (D64-09) (WREG-01) -- not autonomous
- [x] 64-09-PLAN.md -- pre-registered classifier, six shards in the background with Kernel-Power reads and re-runs (D64-13); WREG-01 record for 62/63/64; per-test rulings (D64-11, D64-14, R64-07) (WREG-01) -- not autonomous
- [x] 64-10-PLAN.md -- WREC-01 amendment citing R63-01 (D64-12); phase-end CHECK64, SC5 git diff --quiet, pins, closemap, D64-08 carried debt (WOUT-01, WREG-01, WREC-01)
- [x] 64-11-PLAN.md -- gap round (64-REVIEW.md): G00 recorded; G01/G02/G03 ruled (Carry as named debt / Carry, latent / Fixed-rev hybrid in R2) -- orchestrator-run
- [x] 64-12-PLAN.md -- 64-DISPATCH-CHECK-R2.py.txt (CHECK64R2): CR64-01 heading refusal, append-only records, diff-sha binding, strict argv; self-test 132/132 at HEAD (WOUT-01, WREG-01)
- [x] 64-13-PLAN.md -- REGEN --apply refuses a halting record and a malformed heading (WR64-03, CR64-01 in REGEN) (WOUT-01)
- [x] 64-14-PLAN.md -- 64-WREG-CLASSIFY-R2.py.txt (WR64-06/07) and offline re-check of the 64-09 run, SAME_FINDINGS 11 (WREG-01)
- [x] 64-15-PLAN.md -- re-review 64-REVIEW-R2.md (0 critical; 14 original findings dispositioned); developer ruled 'Proceed to verification' -- orchestrator-run

### Phase 64.1: Close Gap -- WBIND-01 Verify-Path Citation Binding (INSERTED)
**Goal**: Close the gap the v6.5 audit found and the developer ruled at A1 (`.planning/v6.5-AUDIT-RULINGS.md`,
5f26a80403): since the 2.0.3 switch, a verify or resume over applicability records whose citation is not the
2.0.3 triple seals SEALED with the golden package, because the 2.0.3 rebuild reads no citation and the R48-01
pre-check does not inspect the supplied records. Such a set must end in a governed stop.
**Depends on**: Phase 64
**Requirements**: WBIND-01 (gap reopened by A1); WREG-01 (holds at the phase end)
**Success Criteria** (checkable by fixture test, code inspection, or written record; drafted from the A1 option
text, to be confirmed at discuss-phase):
  1. A verify or resume over an applicability records set with a citation other than the 2.0.3 triple ends in
     a governed stop. The form of the stop (refuse and leave the run open, or seal FAILED) is the developer's
     ruling at `/gsd-discuss-phase 64.1`, recorded verbatim.
  2. A named test uses the original miscite plant (`ems_commit` set to `"1"*40` on one record) on the verify
     path and asserts the ruled stop, with a load-bearing leg.
  3. Any existing test whose outcome changes against the Phase 64 end is named by a 64.1 plan or ruled per test
     by the developer (WREG-01).
  4. `git diff --quiet` holds over the 45 byte-pinned files, the `demo1a_*`/`demo1b_*` modules, the approved
     profile and `.gitignore`; an existing file outside the v6.5 seam is edited only by a recorded ruling.
**Plans**: 4 plans (64.1-01..64.1-04), 4 strictly sequential waves; 64.1-04 (full governed suite once, per-test
rulings at a blocking checkpoint) is orchestrator-run, not autonomous; decisions D64.1-01..03 in 64.1-CONTEXT.md;
planning picks are agent picks under the developer's 'continue unattended using recommended actions' (2026-11-25);
plan-checker passed round 2 (round 1: 4 blockers, 6 warnings fixed); plans P0 874c18d516

Plans:
- [x] 64.1-01-PLAN.md -- CHECK641 dispatch check (64.1 plan-name admission) and node-level F baseline 64.1-WREG-BASELINE-F.txt (WREG-01)
- [x] 64.1-02-PLAN.md -- STOPTEST/LEGTEST/RESUMETEST first (RED), then one _applicability_bound clause in _verified_rebuild; targeted compare vs F (WBIND-01, WREG-01)
- [x] 64.1-03-PLAN.md -- pre-registration: 64.1-WREG-EXPECTED.txt and classifier CLASS641, committed alone before shard 1 (WREG-01)
- [x] 64.1-04-PLAN.md -- full governed suite once, classify, run record and SC4 evidence, per-test rulings checkpoint -- orchestrator-run (WBIND-01, WREG-01)

### Phase 65: Governance, Baseline & Carried Debt -- Dispatch Rule, FINISH_SEAL Stop, CR641-W1/W2
**Goal**: `.planning/v6.6-DISPATCH-RULE.md` records the v6.6 seam for all 14 requirements, and a committed
check holds every v6.6 plan to it (Q1, Q5, Q7). The full governed six-shard suite runs as the DREG-01
baseline before the first source edit (Q8). The carried debt is then closed first (Q4): FINISH_SEAL refuses
an applicability set that does not bind to the 2.0.3 triple, as VERIFY and RESUME already do (v6.5 R2-3);
a dict subclass with an overridden `.get` cannot pass the binding check through `run()` (CR641-W1); and the
64.1 binding clause gets a clause-specific load-bearing leg (CR641-W2).
**Depends on**: Nothing (first phase of v6.6; follows Phase 64.1)
**Requirements**: DGOV-01, DDEBT-01, DDEBT-02, DDEBT-03
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. `.planning/v6.6-DISPATCH-RULE.md` states which existing files each requirement may edit and the
     never-edited set (`demo1a_*`/`demo1b_*`, the DEMO-1A/1B chain, `.gitignore`, the v4.1 consumption record
     and audit marker, the first 8091 bytes of CLAUDE.md). A committed check asserts that every v6.6 plan
     carries a permitted-paths section and that every existing-file path it lists lies inside the seam, with
     a self-test whose negative controls show it refuses an out-of-seam path.
  2. The DREG-01 baseline of the full governed suite (six shards, background, Kernel-Power reads) is
     committed as a written record before the commit of the first v6.6 source edit, as `git log` order shows.
  3. A named test shows FINISH_SEAL refusing an applicability set whose citation is not the 2.0.3 triple, and
     an in-memory load-bearing leg shows the clause matters. No existing refusal code or outcome changes beyond
     what that test names.
  4. A named test drives a dict subclass with an overridden `.get` through `run()` and asserts the binding
     check refuses it (CR641-W1).
  5. The 64.1 binding-clause leg disarms only that clause, asserts the call count, and carries the assertions
     64.1-REVIEW.md CR641-W2 found missing; any existing test whose outcome changes against the baseline is
     named by a Phase 65 plan or put to the developer per test.
**Plans**: 5 plans (65-01..65-05), 5 strictly sequential waves (D65-08 rule -> pre-register -> baseline -> debt);
65-03 (full governed suite baseline, per-test rulings at a blocking checkpoint) is orchestrator-run, not
autonomous; decisions D65-01..09 in 65-CONTEXT.md; plan-time rulings R65-01..03 in 65-PLAN-RULINGS.md (OQ2/4/6/7
agent picks marked); plan-checker passed round 2 (round 1: 0 blockers, 5 warnings fixed); 37 threat rows audited
every-row. Executed 2026-11-26: 5/5 plans; baseline FINDINGS 0 (eeb7e6e813); verification gaps_found 3/5
(f850340c14), gaps G1-G3 routed to Phase 65.1 by execute rulings R65-E1..R65-E3; SC1 met under the OQ4
reading by R65-E4 (65-RULINGS-EXECUTE.md)

Plans:
- [x] 65-01-PLAN.md -- .planning/v6.6-DISPATCH-RULE.md + .planning/v6.6-DISPATCH-CHECK.py (self-test, base fdd84a4be9), committed first (DGOV-01)
- [x] 65-02-PLAN.md -- pre-registration 65-WREG-EXPECTED.txt (15 F641 reds PRIOR, 8 NAMED) and classifier, committed alone before shard 1 (DREG-01)
- [x] 65-03-PLAN.md -- full governed six-shard baseline, Kernel-Power reads, node-level record, per-test divergence rulings -- orchestrator-run (DREG-01)
- [x] 65-04-PLAN.md -- FINISH_SEAL NOT_BOUND stop on both arms (RED first), the 35 crash-matrix nodes named and rows 46/47/101/102 edited per R65-01 (DDEBT-01, DREG-01)
- [x] 65-05-PLAN.md -- exact-type _applicability_bound (CR641-W1) and the clause-specific 64.1 load-bearing leg (CR641-W2) (DDEBT-02, DDEBT-03)

### Phase 65.1: Close Gap -- Regen Pin and CR65-W1/W2 (INSERTED)
**Goal**: Close the three Phase 65 gaps the developer routed here (65-RULINGS-EXECUTE.md R65-E1..R65-E3;
65-VERIFICATION.md G1-G3): `tests/test_ems_v2_output_regen.py::test_every_admitted_output_equals_a_fresh_regeneration`
admits the R65-01 crash-matrix bytes (G1); `_applicability_bound` refuses instead of raising on a key or a
citation whose comparison raises, so the FINISH_SEAL stop returns exit 34 (CR65-W1, G2); and each exact-type
clause that is the only guard against a plant gets its own load-bearing leg with a driven plant (CR65-W2, G3).
**Depends on**: Phase 65
**Requirements**: DDEBT-01, DDEBT-02 (Phase 65 gaps G1-G3); DREG-01 (holds at the phase end)
**Success Criteria** (checkable by fixture test, code inspection, or written record; drafted from the ruled
option text, to be confirmed at discuss-phase):
  1. The regen node passes at the phase end, with a load-bearing leg showing the R65-01 admission matters; no
     Phase 64 record is edited.
  2. A named test drives a key and a citation whose comparison raises through `run()` at FINISH_SEAL and
     asserts exit 34 with nothing written.
  3. Each exact-type clause that is the only guard against a plant has a leg that loosens it alone and a test
     that drives that plant.
  4. `## Seam -- Phase 65.1` in `.planning/v6.6-DISPATCH-RULE.md` names exactly the four existing files of
     R65-E2/R65-E3/R65.1-01 (five since R65.1-E4/R65.1-02: `tests/test_run_service_ledger.py` added to that
     line in place by 65.1-06), appended in the same commit as the narrowing of check self-test case `rule Phase 65 seam
     parses as pinned` to the Phase 65 entry, with a negative control (R65-E5), and the self-test passes; any
     existing test whose outcome changes against the Phase 65 baseline is named by a 65.1 plan or put to the
     developer per test.
**Plans**: 8 plans (65.1-01..65.1-08; 65.1-06 gap closure for R65.1-E4, runs before 65.1-05 re-runs as written; 65.1-07 gap closure for review CR651-C1, R65.1-E5/R65.1-05; 65.1-08 gap closure for review-R2 CR651R2-W1, R65.1-E8/E10),
5 strictly sequential waves plus the gap plan; the R65-E5/R65.1-01 check-and-seam commit
is first and alone; decisions D65.1-01..04 in 65.1-CONTEXT.md; plan-time ruling R65.1-01 in
65.1-PLAN-RULINGS.md (handler pin 4 -> 5, seam widened to four files); plan-checker passed round 1 (0
blockers, 4 warnings); 40 threat rows audited every-row; plans P0 c2bcc1a075; gap rulings R65.1-02..04 (84eeccb891, efa1e15eff),
65.1-06 plan-checker round 1 0 blockers, 1 warning (this SC4/Plans text), 13 threat rows audited every-row

Plans:
- [x] 65.1-01-PLAN.md -- check self-test case 416 narrowed + negative control, four-file Phase 65.1 seam appended, one commit first (R65-E5, R65.1-01) (DREG-01)
- [x] 65.1-02-PLAN.md -- regen ruled-commit chain ADMISSION_CHAIN (crash matrix, edc3132a4c, R65-01) + CHAINLEG (DDEBT-01, DREG-01)
- [x] 65.1-03-PLAN.md -- HOSTILE/STRSUB/EXACTAST RED, then the total exact-str _applicability_bound + handler pin 4 -> 5 (DDEBT-01, DDEBT-02)
- [x] 65.1-04-PLAN.md -- per-clause EXACTLEG (8 ids) and PLANTTEST (8 plants) (DDEBT-02)
- [x] 65.1-05-PLAN.md -- background TARGETED vs BASE65, COMPARE_OK with NEW 27 (DREG-01)
- [x] 65.1-06-PLAN.md -- gap R65.1-E4: 65.1 seam line + ledger (R65.1-02), ledger pin 4 -> 5, ADMISSION_CHAIN row + 2 CHAINLEG assertions (R65.1-04); gate reads PLANS 11 (R65.1-03) (DREG-01, DDEBT-02)
- [x] 65.1-07-PLAN.md -- gap CR651-C1 (R65.1-E5): exact-type applicability_source stamp check in _applicability_bound, liar_stamp plant + stamp_str leg, AST pin 1 -> 2; R65.1-05 docstring + two-clause broad_except row; TARGETED NEW 29 (DDEBT-01, DDEBT-02, DREG-01)
- [x] 65.1-08-PLAN.md -- gap CR651R2-W1 (R65.1-E8): exact-str record keys before both dict.get reads in _applicability_bound, liar_record_key plant + record_key_str leg; residuals accepted (R65.1-E10); TARGETED NEW 31 (DDEBT-01, DDEBT-02, DREG-01)

### Phase 66: The 15 Reds -- Diagnose, Fix or Re-baseline Per Test
**Goal**: Each of the 15 tests red at both F (Phase 64) and F641 (Phase 64.1), as confirmed against the Phase
65 baseline, is diagnosed and then either fixed or re-baselined (Q4). Every re-baseline is the developer's
ruling for that one test, recorded verbatim; recorded environmental causes, such as the DEMO-0 provenance
tests that read live `../ems` HEAD, are named as such. No agent decides that a red is expected.
**Depends on**: Phase 65.1
**Requirements**: DRED-01
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. A written diagnosis record lists all 15 test node ids, each with its observed failure at F, F641 and the
     Phase 65 baseline, and its diagnosed cause; an environmental cause is named as environmental with the
     evidence for it.
  2. Every test is either fixed, and passes in a targeted run at the phase end, or re-baselined. Each
     re-baseline carries a verbatim developer ruling for that test from a blocking `checkpoint:human-verify`,
     never agent-authored or auto-approved; a test left unruled is left as it was and the phase pauses.
  3. A test-count check over the diagnosis record asserts 15 rows, each with a disposition of fixed or a
     ruling reference, and no disposition of "expected" without a ruling.
  4. No `../ems` command or change is made by an agent, and any existing test outside the 15 whose outcome
     changes against the baseline is named by a Phase 66 plan or put to the developer per test.
**Plans**: 3 plans before the per-test checkpoint (66-01 seam + R66-02 self-test, 66-02 diagnosis record, 66-03 blocking checkpoint, orchestrator-run); fix, registry and TARGETED66 compare plans are planned after the rulings (D66-04); research f91acb73ab; plan-time rulings R66-01..05 (66-PLAN-RULINGS.md); plan-checker PASS round 3; 35 threat rows audited every-row; plans P0 60db307156
Plans:
- [x] 66-01-PLAN.md -- Phase 66 seam (R66-01) + CHECK66 computed-free-id self-test (R66-02), one commit first (DRED-01)
- [x] 66-02-PLAN.md -- 15-row diagnosis record 66-DIAGNOSIS.md, whole-file rehearsals of F4a/F7a/F8a/F13a/F14a, answered-record rehearsal (DRED-01)
- [x] 66-03-PLAN.md -- blocking per-test checkpoint:human-verify (R66-C01..C15, R66-P01..P05, R66-D13), verbatim record (DRED-01)
- [x] 66-04-PLAN.md -- fix F7a + F8a in test_demo1a_profile_boundaries (C66-F 3d28ed1a43; DRED-01)
- [x] 66-05-PLAN.md -- fix F14a: the v6.2 packet's code section bound to packet_commit() (e34cb82cac; DRED-01)
- [x] 66-06-PLAN.md -- ruled-reds record v6.6-RULED-REDS.json, its test, F13a manifest edit (182943cef5; DRED-01)
- [x] 66-07-PLAN.md -- phase-end TARGETED66 vs BASE65: CHANGED 5 NEW 45 GONE 0, COMPARE_OK/EXPECT_OK (81b1b99af7; DRED-01)
- [x] 66-08-PLAN.md -- gap (R66-E6): reader-namer gate admits the boundaries file, pins 7/6/6 (09c5232e91; DRED-01)
- [x] 66-09-PLAN.md -- gap (R66-E7, CR66-01): missing R66-D13 section reported, one planted control, 9441 (bc3079a9a2; DRED-01)

### Phase 67: Full 2.0.3 Re-pin -- Request, Profile & Ruled Outputs
**Goal**: One EMS pin, 2.0.3, governs the whole run (Q7). The run request's `ems_authority_pin` cites
`1544dc19ba235d732c832d1651895550ed5a265d`, `registry/archive_assessment_applicability_authority_v2.json` and
blob `e8637ed0aa`, in `schemas/run_service_request.schema.json` and `run_service_request.py`. The run service's
approved profile pins 2.0.3, giving a new profile digest that the developer approves. The v6.5 WSPLIT-01 split
is retired by a committed record. Every expected or golden output that changes because of the re-pin or the
Phase 65 debt fixes is regenerated by script and ruled per file; DOUT-01 also governs every golden changed
later in v6.6 (Phases 68-69).
**Depends on**: Phase 66
**Requirements**: DPIN-01, DPIN-02, DOUT-01
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. The request schema and `run_service_request.py` accept only the 2.0.3 triple. A committed negative control
     shows a request citing 62a8955 or blob 26197f68 refused with a named stop.
  2. The developer's choice of a new profile file (leaving the DEMO-1A profile and its 45 byte pins untouched)
     or an edit to the existing one, and the developer's approval of the new profile digest, are each recorded
     verbatim from a blocking checkpoint; neither is agent-authored or auto-approved.
  3. A committed record states that WSPLIT-01 is retired, and a named test proves that the single 2.0.3 pin
     governs both control selection and applicability, with a load-bearing leg.
  4. Every changed expected or golden output is regenerated by a committed script, shown as a before/after
     diff, and accepted only by a verbatim developer ruling for that file at a blocking
     `checkpoint:human-verify`; an unruled file is not changed, and the tests that read the accepted outputs
     pass at the phase end.
  5. Any existing test whose outcome changes against the Phase 65 baseline is named by a Phase 67 plan,
     covered by a DOUT-01 ruling, or put to the developer per test.
**Plans**: 14 plans (12 + gap plans 67-13/67-14 after code review, X67-23; plans 30a5ee342e), 14 strictly sequential waves; 67-03, 67-05 and 67-10 are blocking orchestrator-run checkpoints (file choice, digest approval, per-file outputs), not autonomous; research bdb230a6fc; plan-time rulings R67-01..R67-10 (67-PLAN-RULINGS.md, e59a6ca457); plan-checker PASS iteration 2; 78 threat rows audited every-row; plans P0 89b2ffca2d
Plans:
- [x] 67-01-PLAN.md -- Phase 67 seam (R67-01) appended verbatim, committed first and alone; 67 § Common
- [x] 67-02-PLAN.md -- pre-registration of moved sites, derived literals and red nodes (scratch-only measurement)
- [x] 67-03-PLAN.md -- checkpoint 1: profile file choice (blocking; "edit existing" is a STOP, R67-02)
- [x] 67-04-PLAN.md -- 2.0.3 profile candidate built, digest measured, CP2 packet (R67-05)
- [x] 67-05-PLAN.md -- checkpoint 2: digest approval with diff (blocking); PREREG-2; unchanged record (R67-08)
- [x] 67-06-PLAN.md -- core re-pin: one 2.0.3 source, SVC_EMS_PIN_SUPERSEDED stage-2 stop, schemas, profile file (DPIN-01/02)
- [x] 67-07-PLAN.md -- SC3 one-pin test, WSPLIT-01 retirement record, restructured old-pin tests
- [x] 67-08-PLAN.md -- regen harness generation 2 framework (R67-06)
- [x] 67-09-PLAN.md -- generation 2 producers for the derived-literal families
- [x] 67-10-PLAN.md -- output checkpoint: one ruling per file (blocking; keep-old restates D67-03, R67-07)
- [x] 67-11-PLAN.md -- --apply67 of admitted ids only; harness, targeted set and crash matrix judged vs PREREG
- [x] 67-12-PLAN.md -- phase-end compare vs BASE65 (D66-06 shape)
- [x] 67-13-PLAN.md -- gap: ruled after-bytes binding, committed-halt gate, apply_plan_67 START_COMMIT_67 check (CR67-01, WR67-01, WR67-02; X67-23)
- [x] 67-14-PLAN.md -- gap: WR67-03 dangling enforced_by line disclosed in the retirement record + load-bearing test (X67-24, X67-25)

### Phase 68: Fetch Command & Offline End to End
**Goal**: A new fetch command, whose prefix is not `run_service_*`, fetches RiskMVP at `42aa362c` over
read-only GitHub (GET only, an allowlist of that repository and commit, the token read from the developer's
environment) and writes a retained set in the exact form `--retained-set` accepts (Q5). It is built and proven
only against a recorded opener; no test reaches the network. The 2.0.3-pinned run service then consumes that
retained set and produces a sealed terminal record and assessment package offline, end to end, stating its
evidence source as recorded, not live (Q1).
**Depends on**: Phase 67
**Requirements**: DFETCH-01, DE2E-01
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. Named tests drive the fetch command through a recorded opener and assert that only GET requests are
     issued, that a request outside the RiskMVP/`42aa362c` allowlist is refused, and that the token is read
     only from the environment; a committed check asserts no test in the phase opens a socket or reaches the
     network.
  2. A named test asserts the fetch command's output is accepted unchanged by `--retained-set`.
  3. LIVE-04, the run-service no-network gates and the four crash-matrix module lists are unchanged, each
     asserted by its existing named test passing and by `git diff --quiet` over their files.
  4. A named end-to-end test feeds the recorded-opener retained set to the 2.0.3-pinned run service and asserts
     a sealed terminal record and an assessment package whose evidence source reads recorded, not live.
  5. Any existing test whose outcome changes against the Phase 65 baseline is named by a Phase 68 plan or put
     to the developer per test; any golden that changes is regenerated by script and ruled per file under
     DOUT-01.
**Plans**: 5 plans (4 + gap plan 68-05 after code review, R68-14; plan 4dc7326c6c), 5 strictly sequential waves; research fdb4a9a595 (STOP S1 -> R68-01); plan-time rulings R68-01..R68-13 (68-PLAN-RULINGS.md); validation c2ff829173; plan-checker rounds 1-3 ISSUES, round 4 PASS; 39 threat rows audited every-row
Plans:
- [x] 68-01-PLAN.md -- Phase 68 seam (R68-05) appended verbatim, committed first and alone; 68 § Common
- [x] 68-02-PLAN.md -- src/hayes_verify/riskmvp_fetch.py (narrowed GET-only transport, R68-01) + tripwire 61 -> 62 in one commit
- [x] 68-03-PLAN.md -- tests/test_riskmvp_fetch.py (21 named nodes) + shard-6 row and re-recorded counts in one commit
- [x] 68-04-PLAN.md -- phase-end compare vs BASE65 (R68-07 caps, R68-08), SC3 record, DOUT-01 vacuity record
- [x] 68-05-PLAN.md -- gap: CR68-WR-01/02 read-refusal tests, DEMO-1B copy pin, TLS and redirect-dispatch gates; tests only (R68-14)

### Phase 69: Run Package, Final Suite & Gates -- Owner Approval and Go/No-Go
**Goal**: The run package for one later live run is drafted, and nothing in it is applied (Q1, Q2): the run
request (RiskMVP @ `42aa362c`, the 2.0.3 profile, the 21 controls), an `RSA-` authorization record draft with
its window left for the developer, the exact `!` commands for the fetch and the run, the text of a CLAUDE.md
one-run amendment (to be appended past byte 8091 only when a later milestone opens for the run), and a demo
walkthrough. Controls 030, 052, 062 and 075 are labelled synthetic in the package, the terminal record and the
walkthrough (Q6). The full governed suite runs once more and DREG-01 is verified. The developer answers the
owner-approval and go/no-go checkpoints, and the milestone ends at go/no-go whatever its answer; no run starts.
**Depends on**: Phase 68
**Requirements**: DSYN-01, DPKG-01, DREG-01 (baseline taken in Phase 65; verified here), DGATE-01
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. A committed check validates the drafted run request and `RSA-` authorization draft against their schemas,
     and asserts the draft scopes RiskMVP, `42aa362c` and the 2.0.3 profile with its window unset. CLAUDE.md
     is byte-unchanged; the amendment exists only as drafted text.
  2. A named test asserts that the assessment package, the terminal record and the walkthrough each label
     controls 030, 052, 062 and 075 as synthetic in words; any golden the labels change is regenerated by
     script and ruled per file under DOUT-01.
  3. The full governed suite has run once more (six shards, background, Kernel-Power reads) before the go/no-go
     checkpoint. A written record compares it with the Phase 65 baseline, and every outcome change is named by
     a v6.6 plan, covered by a DOUT-01 or DRED-01 ruling, or ruled per test by the developer.
  4. The owner-approval checkpoint and then the go/no-go checkpoint are each answered by the developer and
     recorded verbatim, in separate records; neither is agent-authored, inferred or auto-approved, and a
     partial answer closes only what it names.
  5. No run, fetch, network access, push, merge, dispatch or activation occurs in the phase, as the written
     phase record and the unchanged consumption record show; the milestone ends at the go/no-go record.
**Plans**: 13 plans, 13 strictly sequential waves; research + plan-time rulings R69-01..02 dfa8c9f310 (69-PLAN-RULINGS.md); validation 69-VALIDATION.md; plan-checker round 1 PASS (0 blockers, 3 warnings as agent picks P69-W1..W3); 78 threat rows audited every-row
Plans:
- [x] 69-01-PLAN.md -- Phase 69 seam (R69-02) appended verbatim, committed first and alone; 69 § Common
- [x] 69-02-PLAN.md -- DSYN-01 pre-registration: schema regenerator 69-WOUT-SCHEMA.py.txt + measured moved set (P69-A1)
- [x] 69-03-PLAN.md -- synthetic_controls_label const in run_service_terminal.py; schema written by the regenerator
- [x] 69-04-PLAN.md -- output_regen generation 3 part 1: freeze the Phase 67 step from its committed records
- [x] 69-05-PLAN.md -- output_regen generation 3 part 2: START_COMMIT_69, --emit69/--apply69, named tests
- [x] 69-06-PLAN.md -- DOUT-01 packet + one blocking per-file golden ruling (checkpoint)
- [x] 69-07-PLAN.md -- --apply69 for admitted ids only; pre-registered reds turn green
- [x] 69-08-PLAN.md -- run package docs/v66_run_package/ (5 files) + tests/test_v66_run_package.py (SC1, SC2)
- [x] 69-09-PLAN.md -- tests/test_v66_gate_records.py, green absent and answered (P69-A3)
- [x] 69-10-PLAN.md -- final-suite pre-registration: expected set, then the classifier copy, each alone (P69-A2)
- [x] 69-11-PLAN.md -- final six-shard governed suite, 69-COMPARE.md vs BASE65, shard-6 seconds (CR68-IN-08)
- [x] 69-12-PLAN.md -- owner-approval checkpoint, own verbatim record (DGATE-01)
- [x] 69-13-PLAN.md -- go/no-go checkpoint, separate verbatim record, SC5 phase record; milestone ends here
- [x] 69-14-PLAN.md -- gap (R69-05/06): freeze Phase 67 checks at START_COMMIT_69 + HAND_OVERLAY_69
- [x] 69-15-PLAN.md -- gap (R69-09..13): move the stale fetch-test terminal-record pin
- [x] 69-16-PLAN.md -- gap (R69-14..16): PermissionError-only bounded retry on the fetch output rename

### Phase 70: Governance & C8 Fixes -- Dispatch Rule, Fetch Cleanup, Amendment Base, Retained-Set Check
**Goal**: `.planning/v6.7-DISPATCH-RULE.md` records the v6.7 seam for all 16 requirements, and a committed check
holds every v6.7 plan to it, before the first source edit (Q1, Q3). The three C8 fixes are then made on fixtures:
an exhausted fetch rename refuses and leaves no `<out>.partial` sibling, or names the leftover when cleanup is
itself blocked (CR69-WR-01); the two `!` commands use distinct placeholders and the pair is refused when the
run's `--retained-set` is not the fetch's `--out` (CR69-WR-04); and the amendment draft, walkthrough and package
tests name the amendment base as the committed 8091-B CLAUDE.md by length and sha256 (CR69-WR-03).
**Depends on**: Nothing (first phase of v6.7; follows Phase 69)
**Precondition (developer step, recorded; not an agent task)**: before any RFIX-02 plan starts, the developer
commits the pending 8091-B CLAUDE.md swap together with the `tests/demo3_run_request_draft.py` re-pin. The phase
records the commit id and measures the committed `HEAD:CLAUDE.md` length (8091) and sha256
(`0555b210993a59cbdf2af2c248f449beafb569dac78bc742e3285ca30a7d3ee2`) by bytes. No agent edits the first 8091
bytes of CLAUDE.md or makes the swap; if the swap is not committed, RFIX-02 waits and the record says so.
**Requirements**: RGOV-01, RFIX-01, RFIX-02, RFIX-03
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. `.planning/v6.7-DISPATCH-RULE.md` states which existing files each v6.7 requirement may edit and the
     never-edited set (`demo1a_*`/`demo1b_*`, the DEMO-1A/1B chain, `.gitignore`, the v4.1 consumption record
     and audit marker, `69-CHECKPOINT-OWNER.md`, `69-CHECKPOINT-GONOGO.md`, the first 8091 bytes of CLAUDE.md).
     A committed check asserts every v6.7 plan carries a permitted-paths section whose existing-file paths lie
     inside the seam, with negative controls showing it refuses an out-of-seam path; `git log` shows it
     committed before the first v6.7 source edit.
  2. A named test shows the fetch refusing after exhausted rename retries with no `<out>.partial` sibling left,
     and a second named test shows a blocked cleanup producing a refusal that names the leftover path; an
     in-memory load-bearing leg shows the cleanup clause matters (RFIX-01).
  3. A named test shows the `!` pair refused when the run's `--retained-set` differs from the fetch's `--out`,
     the two commands use distinct placeholders for fetch output, store root and retained set, and an
     in-memory load-bearing leg shows the check matters (RFIX-03).
  4. The developer's swap commit is recorded with measured length and sha256; the amendment draft, walkthrough
     and package tests name that base by length and sha256 rather than a bare offset, and a named test fails
     when the committed first 8091 bytes of CLAUDE.md differ from `0555b210…` (RFIX-02).
  5. No existing test changes outcome against the v6.6 final suite unless a Phase 70 plan names it; any other
     change is put to the developer per test. Targeted tests run at phase end; no network access occurs.
**Plans**: 4 plans (plan eb446d6853), 4 strictly sequential waves; research + validation fc327b9e64; plan-time rulings R70-01..R70-04 2f9a3d9c4a (70-PLAN-RULINGS.md); plan-checker round 1 ISSUES (1 blocker, 4 warnings), round 2 PASS; 40 threat rows audited every-row
Plans:
- [x] 70-01-PLAN.md -- v6.7 dispatch rule + check (R70-01..04, D70-02), committed first and alone (RGOV-01)
- [x] 70-02-PLAN.md -- D70-01 re-pin of the 8 swap reds to 1673c996d8; three test files only, frozen modules byte-identical
- [x] 70-03-PLAN.md -- RFIX-01 fetch cleanup retry + named leftover (D70-03/04), RED/GREEN/load-bearing
- [x] 70-04-PLAN.md -- docs/v67_run_package/ + tests/test_v67_run_package.py + suite_shards.json (RFIX-02/03)

### Phase 71: Carried Debt -- CR69-WR-02, CR69-IN-01..07, WR66/IN66/IN67/CR651
**Goal**: The debt carried into v6.7 by Q2 is fixed on fixtures. The gate-record tests stop passing vacuously:
they fail when a ruled record is missing and cross-check the owner-approval and go/no-go selections, and the
v6.7 gate records (RGATE-01..03) get the same treatment (CR69-WR-02). CR69-IN-01..07 are each fixed, and the 28
older items (WR66-01..11, IN66-01..03, IN67-01..05, CR651-W1/W2/I1..I3, CR651R2-W2/I1/I2, CR651R3-I1) are each
fixed, with one named test or edit per item.
Added by the developer's discussion ruling D71-01 (71-CONTEXT.md): the Phase 70 review debt CR70-WR-01..04 and
CR70-IN-01..07 is fixed here too, WR-01 as a run-service overlap refusal (D71-02) and WR-03 as a whole-file
CLAUDE.md pin held until Phase 73 (D71-03).
**Depends on**: Phase 70
**Requirements**: RDEBT-01, RDEBT-02, RDEBT-03, RDEBT-04
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. Named tests show the v6.6 gate-record tests failing when `69-CHECKPOINT-OWNER.md` or
     `69-CHECKPOINT-GONOGO.md` is absent (in memory, not by deleting the pinned records) and when the recorded
     selections disagree; the v6.7 gate-record tests behave the same and are rehearsed over answered record
     forms in memory before any gate is asked (RDEBT-01).
  2. A written per-item table maps each of CR69-IN-01..07 to the named test or edit that fixes it, and each
     named test exists in the tree (RDEBT-02).
  3. A written per-item table maps all 28 RDEBT-03 items to a named test or edit, or to the developer's
     verbatim per-item ruling where the fix would leave the seam or change a byte-pinned file; no such item is
     fixed before its ruling (RDEBT-03).
  4. No existing test changes outcome against the v6.6 final suite unless a Phase 71 plan names it; any other
     change is put to the developer per test. Targeted tests run at phase end; no network access occurs.
  5. A written per-item table maps each of CR70-WR-01..04 and CR70-IN-01..07 to a named test or edit, or to
     the developer's verbatim per-item ruling; a named test shows the run service refusing an overlapping store
     root and retained set, with an in-memory load-bearing leg, and a named test fails when HEAD:CLAUDE.md is
     not exactly 8091 B with sha256 0555b210... (RDEBT-04; D71-01..03).
**Plans**: 11 plans (9 planned at c416443f0d, 9 strictly sequential waves; gap plans 71-10 per R71-E3 at 4efd6411df and 71-11 per R71-E4 at d6d0710d37, orchestrator-written); executed 2026-12-04, verified passed 5/5 df480b8c75, review 71-REVIEW.md bddc774519 (CR71-WR-03/04/05/07 and CR71-IN-01..08 carried to Phase 72 per R71-E4); execute-time rulings R71-E1..E4 (71-RULINGS-EXECUTE.md); validation a83ef42c8b; plan-time rulings R71-01..15 d88470754b and R71-16 72338b27a2 (71-PLAN-RULINGS.md); seam 576b34f7c9; plan-checker round 1 ISSUES (3 blockers, 8 warnings), round 2 PASS; 58 threat rows audited every-row
Plans:
- [x] 71-01-PLAN.md -- D71-02 overlap refusal SVC_STORE_RETAINED_OVERLAP (exit 35) in run_service_entry.py; CR651-I1 exact-type; applicability-pin items (RDEBT-03/04)
- [x] 71-02-PLAN.md -- 71-DEBT-DISPOSITION.md (47 rows); v67 package and docs items; CLAUDE.md 8091 B whole-file pin (D71-03); CR70-IN-02 assert-only (RDEBT-02/03/04)
- [x] 71-03-PLAN.md -- fetch tests and riskmvp_fetch.py: CR69-IN-01, CR70-WR-04, CR70-IN-01, CR70-IN-07 (RDEBT-02/04)
- [x] 71-04-PLAN.md -- v6.6 gate records present-and-verbatim; new tests/test_v67_gate_records.py RGATE helpers (D71-04/05) (RDEBT-01/02)
- [x] 71-05-PLAN.md -- ruled-reds: WR66-01..07 incl. 18 WR66-05 branch plants, IN66-01, WR66-03 docstring (R71-05) (RDEBT-03)
- [x] 71-06-PLAN.md -- repin IN67-02, schemas IN67-03, entry-gates rename CR651-I3, v61 packet CR70-IN-03 (RDEBT-03/04)
- [x] 71-07-PLAN.md -- boundaries file WR66-09, WR66-10, WR66-11 in-seam self-check (R71-16) (RDEBT-03)
- [x] 71-08-PLAN.md -- regen harness CR69-IN-06, IN67-01/CR651-W2 structural (R71-11/12), CR651-W1, IN67-05 (RDEBT-02/03)
- [x] 71-09-PLAN.md -- shard counts once, 47-row disposition check, phase-end targeted gate (RDEBT-01..04)
- [x] 71-10-PLAN.md -- gap (R71-E3): boundaries legs pass stub scanners, no sys.modules handle; consumption sweep green (RDEBT-03)
- [x] 71-11-PLAN.md -- gap (R71-E4): CR71-WR-01 \\.\UNC overlap, CR71-WR-02 free-text Go fails closed, CR71-WR-06 observed-only print; shard-6 3610 (RDEBT-04)

### Phase 72: Amended Package, Second-Run Refusal & Full Suite
**Goal**: The run package is amended for RFIX-02/03 (the request, the `RSA-` authorization draft, both `!`
commands, the amendment draft and the walkthrough), with the phase ruling whether that is a new directory or an
in-place edit of `docs/v66_run_package/`; nothing in it is applied and no slot is filled by an agent (Q1; C8).
A fixture check refuses any fetch or run start once a v6.7 consumption record exists, and the consumption record
is written when the first run starts, whatever its outcome (Q1). Then, with every v6.7 code change and the
package amendment in place, the full governed six-shard suite runs once before any gate (Q4).
**Depends on**: Phase 71
**Requirements**: RPKG-01, RREC-01, RREG-01
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. The package location (new directory or in-place) is recorded as a ruling; a committed check validates the
     amended request and `RSA-` draft against their schemas and asserts that both `!` commands, the amendment
     draft and the walkthrough reflect RFIX-02/03, with every owner-approval, authorization and window slot
     left unfilled. CLAUDE.md is byte-unchanged in the phase.
  2. A named test shows the fetch and the run service each refusing to start when a v6.7 consumption record
     exists, and a named test shows the record written at first run start on a fixture whatever the outcome;
     an in-memory load-bearing leg shows the refusal clause matters (RREC-01).
  3. The suite's ground truth is pre-registered and committed before shard 1; the six shards run once in the
     background with Kernel-Power reads, after the last v6.7 code change and the package amendment, as
     `git log` order shows (RREG-01).
  4. A written record compares the run with the v6.6 final suite; every outcome change is named by a v6.7 plan
     or ruled per test by the developer, verbatim. No network access occurs.
**Plans**: 10 plans (planned at 105107e604, 10 strictly sequential waves; code review and any gap fixes run between 72-08 and 72-09 per D72-11); research 476f0f1c5c; plan-time rulings R72-01..10 6909fdb184 and R72-06a 001a37e344 (72-PLAN-RULINGS.md); seam appended 6909fdb184; validation 5fe88b5384; plan-checker round 1 PASS (0 blockers, 4 warnings, revised), round 2 PASS; 67 threat rows audited every-row; executed 2026-12-05 (72-01..72-10; gap drafts 72-11/72-12 withdrawn unexecuted by R-SR-S3, 95c5c40200), suite CLASS72 FINDINGS 3 = the 3 GONE renames (72-COMPARE.md 24e1d1722c, W-1 corrected 7b4fc6b12a), verified passed 4/4 4c6fa8de5d; review 72-REVIEW.md 665129393b: CR72-CR-01/02 accepted (R-SR-S2), CR72-WR-01..04/IN-01..08 carried to the post-demo cleanup milestone (R-SR-S3); shard-3 reshard carried (R72-E23); execute-time rulings R72-E1..E23 (72-PLAN-RULINGS.md), short route R-SR-S1..S4 5219f1f4b5
Plans:
- [x] 72-01-PLAN.md -- measure the RREC-01 repo-record write on a scratch copy first; VERDICT PROCEED/STOP (RREC-01)
- [x] 72-02-PLAN.md -- run side: store check + exclusive publish, new-start refusal (R72-03), write at D44-02, legs (RREC-01)
- [x] 72-03-PLAN.md -- fetch refusal (D72-03/04), fixture redirect, v6.7 real-record sweep (RREC-01)
- [x] 72-04-PLAN.md -- D72-09 shared overlap guard main/run/replay; IN-05 .upper(); IN-01 leg (RPKG-01/RREG-01)
- [x] 72-05-PLAN.md -- CR71-WR-03/04/05 boundaries fixes, in-memory legs (RREG-01)
- [x] 72-06-PLAN.md -- IN-02, IN-08, IN-03 per R72-06a; IN-07 closed, no edit (RREG-01)
- [x] 72-07-PLAN.md -- regen harness WR-07 row binding (R72-01), IN-04 TableError (R72-02) (RREG-01)
- [x] 72-08-PLAN.md -- RSA-V67 drafts proven at HEAD (D72-05/06); consumption statements in the docs (D72-07) (RPKG-01)
- [x] 72-09-PLAN.md -- shard counts once; expected set + classifier committed before shard 1 (RREG-01)
- [x] 72-10-PLAN.md -- six background shards, Kernel-Power reads, 72-COMPARE.md last (RREG-01)

### Phase 73: Gates & Amendment -- Owner Approval, Wording, Append, Go/No-Go
**Goal**: The developer performs the gates in order, each a blocking `checkpoint:human-verify` asked through the
orchestrator's own `AskUserQuestion`, recorded verbatim, never auto-approved, a partial ruling closing only what
it names: owner approval of the amended package, asked again under C8 (RGATE-01); adoption of the amendment
wording including the owner-approval and run-authorization slot values (RGATE-02); the adopted text appended to
CLAUDE.md after the 8091-B base, append-only (RAMD-01); then the go/no-go (RGATE-03). No run starts in the phase.
**Depends on**: Phase 72
**Requirements**: RGATE-01, RGATE-02, RAMD-01, RGATE-03
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. The owner-approval ruling and the amendment-wording ruling are each recorded verbatim in their own record,
     with the question, the options offered and the relay path; neither is agent-authored, inferred, carried over
     from v6.6 or auto-approved, and the RDEBT-01 gate-record tests pass over them (RGATE-01, RGATE-02).
  2. CLAUDE.md is the 8091-B base followed by the RGATE-02 text; a named test asserts the first 8091 bytes keep
     sha256 `0555b210993a59cbdf2af2c248f449beafb569dac78bc742e3285ca30a7d3ee2` and the appended bytes equal the
     RGATE-02 ruling byte for byte, and `git show` of the commit shows an append only (RAMD-01).
  3. The go/no-go is asked only after the append is committed and is recorded verbatim in its own record; the
     record states whether a run is permitted, and a No-Go ends the milestone without a run (RGATE-03).
  4. No fetch, run, network access, push, merge, dispatch or activation occurs in the phase, as the phase
     record and the absence of a v6.7 consumption record show. Targeted tests run at phase end.
**Plans**: 2 plans (D73-03: one sitting, two plans); plan-time rulings R73-P1 (reword 2 places) and R73-P2 (seam) 53244072b8; plan-checker round 1 ISSUES (2 blockers, 6 warnings), round 2 ISSUES (1 blocker, a grep anchor, fixed line-neutrally by the orchestrator; R-SR-S1 allows no third round); 29 threat rows audited every-row
Plans:
- [x] 73-01-PLAN.md -- gate packet (D73-04), RGATE-01..03 texts and derived amendment bound into tests/test_v67_gate_records.py, every branch rehearsed in memory; no record path (RGATE-01..03, RAMD-01)
- [x] 73-02-PLAN.md -- the sitting: RGATE-01, RGATE-02, CLAUDE.md append + RAMD-01 pin, RGATE-03, each committed alone; phase-end targeted tests (RGATE-01..03, RAMD-01)

### Phase 74: The One Run & Records -- Developer Run, Consumption and Outcome
**Goal**: Under the appended amendment and a recorded Go, the developer runs the agent-prepared fetch command and
then the run service, once each, with `! <command>`, holding the read-only credential in the developer's own
environment (RRUN-01). An outcome record then cites the sealed local package (not promoted), its terminal state
and the consumption record (RREC-02). The authorization is consumed by the first run, whatever its outcome.
**Depends on**: Phase 73 (a recorded Go and the committed amendment)
**Requirements**: RRUN-01, RREC-02
**Success Criteria** (the run is the developer's own act; the rest is checkable by written record or fixture test):
  1. The developer, not an agent, ran the fetch and then the run service once each with `!`; the phase record
     carries the exact commands as prepared, the developer's run transcript, and no credential. No agent held
     the credential or started either command.
  2. A v6.7 consumption record exists, written at the first run start, and the RREC-01 refusal check refuses
     any further fetch or run start against it.
  3. The outcome record cites the sealed local package by path and digest, its terminal state (whatever it
     is, including a governed stop) and the consumption record; the package is not promoted.
  4. No push, merge, workflow dispatch, binding activation, evidence promotion, target mutation or second run
     occurs, as the phase record, `git log` and the single consumption record show.
**Plans**: 3 plans (D74-07: prep / sitting / records); short route R-SR-S1: no research, pattern map or review; plan-checker round 1 ISSUES (0 blockers, 8 warnings, 5 info), W1-W8 + I1-I3/I5 revised by the planner as agent picks (detached launch so a `!` timeout cannot orphan the run; Git Bash and PowerShell 7 forms, chosen by a probe at the sitting), no second round (no blocker); 33 threat rows audited every-row, 0 problems
Plans:
- [x] 74-01-PLAN.md -- prep: C:/temp/v67-run/{retained-parent,store,inputs}, draft copies, both prepared line forms + wrappers + preflight_check.py (sha256 in 74-PREP.md), fixture preflight; starts neither command (RRUN-01)
- [x] 74-02-PLAN.md -- the sitting: shell + detachment probes, D74-02 binding, developer `!` fetch then `!` run, D74-03/D74-04 branches, orchestrator-only checkpoints (RRUN-01)
- [x] 74-03-PLAN.md -- records: consumption record committed alone, 74-OUTCOME.md + tests/test_v67_outcome_record.py, phase record with both logs, RRUN-01/RREC-02 ticked by hand, no close marker (RRUN-01, RREC-02)

### Phase 74.1: Workflow-Blob Selection -- Amend R68-04 for the Real RiskMVP Tree (INSERTED)
**Goal**: Let the fetch retain the RiskMVP tree as it really is at
`42aa362c76980a934fbaa470e603b48c7ef4b0b7`. Fetch attempt 4 of the 74-02 sitting reached the target
and refused `FETCH_WORKFLOW_BLOB_COUNT` (`2 workflow blobs`): `workflow_blob_sha`
(src/hayes_verify/riskmvp_fetch.py:545-561) requires exactly one `.github/workflows/*.ya?ml` blob (R68-04,
"zero or several is a refusal"), and the synthetic fixture carries one, so no fixture test could see it.
The phase amends R68-04 by a developer ruling so that the blob (or blobs) the S033, S039 and S042 workflow
slots need is selected by a ruled rule, proven by a fixture leg with two workflow blobs. Nothing is fetched
or run in the phase; the v6.7 authorization stays unconsumed and Phase 74 resumes 74-02 afterwards with a
fresh D74-02 binding at the new HEAD (the next fetch is `attempt 5`).
Inserted by the developer's ruling "Pause for a fix phase (agent rec.)" on 2026-12-06
(74-CHECKPOINT-FETCH-REPEAT-4.md, c63cfc99df). That ruling covers only the pause and the insertion; how
R68-04 is amended is ruled in this phase's own discussion.
**Depends on**: Phase 74 plan 74-01 and the paused 74-02 sitting (c63cfc99df); Phase 74 resumes after it
**Requirements**: RRUN-01 (enabling fix; no new requirement id unless one is ruled at discuss-phase)
**Success Criteria** (drafted from the ruled option text, to be confirmed at discuss-phase; checkable by
fixture test, code inspection, or written record):
  1. `## Seam -- Phase 74.1` in `.planning/v6.7-DISPATCH-RULE.md` names every file the phase edits, recorded
     and checked before any source edit (RGOV-01).
  2. The R68-04 amendment is a developer ruling recorded verbatim; the fetch selects the workflow blob by the
     ruled rule and still refuses zero matches and any case the ruling leaves ambiguous, before any blob is
     requested.
  3. A fixture leg whose tree lists two workflow blobs retains the set under the ruled rule, and a
     load-bearing leg shows the one-blob rule refuses it; no existing test changes outcome unless a 74.1
     plan names it.
  4. No fetch, run, network access, push, merge, dispatch or activation occurs in the phase; no agent reads
     the target; `.planning/v6.7-RISKMVP-CONSUMPTION.json` stays absent.
**Plans**: 1/1 plans complete (74.1-01; verified 4/4 e5434b1f02, 2026-12-06)

### Phase 75: Disclosure & Semantics Gate
**Goal**: The v6.7 synthetic-evidence finding is disclosed in an appended, dated record. A semantics table that maps
every outcome, condition-code, terminal-state and reason-code value to one report category, or to "no category"
with a reason, is drafted and then ruled by the developer at a blocking `checkpoint:human-verify` before any renderer
code exists (Q7, Q8).
**Depends on**: Nothing (first phase of v7.0)
**Requirements**: D5DIS-01, D5SEM-01, D5SEM-02
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. The disclosure record lists the evidence origin of each of the 21 v6.7 controls. A named test re-derives the
     synthetic-fixture list from the committed `tests/demo3_run_fixtures/clean/manifest.json`, and `git diff --quiet`
     holds on 74-OUTCOME.md, the WALKTHROUGH and the other v6.7 records (D5DIS-01).
  2. The draft table covers every value in the research vocabulary inventory, including the schema-legal values
     that are never emitted. Each value maps to exactly one category or to "no category" with a reason (D5SEM-01).
  3. The developer's ruling on the table is recorded verbatim, with the question, the options and the relay path.
     It is not agent-authored or auto-approved, and a partial ruling closes only what it names. No renderer code is
     committed in the phase (D5SEM-02).
**Plans**: 4 plans, waves 1-4 in sequence (planned 4fd55f8ccc, 2026-12-06)
- [x] 75-01-PLAN.md -- dated disclosure record of the v6.7 evidence origin (14 synthetic / 2 target / 1 mixed / 4 placeholder, Q11) + tests/test_demo5_disclosure_record.py (D5DIS-01)
- [x] 75-02-PLAN.md -- draft semantics table JSON + generated Markdown + tests/test_demo5_semantics_draft.py completeness test (D5SEM-01)
- [x] 75-03-PLAN.md -- checkpoint questions, recorder and record rules, rehearsed in memory over answered forms; no record written (D5SEM-02)
- [x] 75-04-PLAN.md -- the blocking sitting: orchestrator-only AskUserQuestion per cluster + BULK + EXCL; record committed alone; phase stays open until every row is ruled (D5SEM-02)

### Phase 76: Results Contract -- Schema, Read Model & Labels
**Goal**: The ruled table becomes data the report reads. The canonical results schema refuses extra and
score-shaped properties. A pure read model over the run records (package, manifest, terminal, events, and
optionally the retained set and consumption record) carries every source value verbatim, in `manifest.control_ids`
order. It derives the run-level label without `fixture_statement`, an evidence origin for each control, and the
placeholder labels.
**Depends on**: Phase 75 (the ruled table)
**Requirements**: D5SEM-03, D5SCH-01, D5SCH-02, D5READ-01, D5READ-02, D5LABEL-01, D5LABEL-02, D5LABEL-03, D5GOV-01
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. Named tests assert that every value has exactly one category, that an unknown token is refused, and that no
     output contains "compliant" (D5SEM-03).
  2. The schema has `additionalProperties: false` at every object level and no score-shaped property. Each rule
     has a planted negative control (D5SCH-01, D5SCH-02).
  3. The read model's rows follow `manifest.control_ids` (reordered-package control), every source value
     round-trips verbatim over the measured-shape fixture, and an import-closure purity test passes (D5READ-01,
     D5READ-02).
  4. The live label passes its three-case test and load-bearing leg. The fixture reproducing the v6.7 split (14
     synthetic-only, 2 target-only, 1 mixed, 4 placeholders) yields the right origin label for each control. The
     placeholders cross-check against `synthetic_controls_label` (D5LABEL-01..03).
  5. `test_run_service_pins.py`, the crash-matrix tests, `tests/test_demo0_component_discovery.py` and
     `test_suite_shard_partition.py` pass with the new module and test files (D5GOV-01).
**Plans**: 10 plans, waves 1-6 in sequence (planned 2026-12-07; rulings R76-P1..P4 f4e4c33e8d); gap plans 76-07..09, waves 7-9 in sequence (gap rulings G76-01..04 08741136e8; plan-checker round 1 PASS, 3 warnings fixed inline as agent picks; 37 threat rows audited every-row, 0 problems); gap plan 76-10, wave 10 (gap-review rulings GR76-01..03 a3a482ceb0 on 76-REVIEW-GAPS.md 3608a94590; plan-checker round 1 PASS, 6 warnings and 2 info fixed inline as agent picks; 16 threat rows audited every-row, 0 problems)
- [x] 76-01-PLAN.md -- Phase 75 review debt CR-01, WR-01..06/08, IN-01..10 closed additively in the three Phase 75 test files (D5SEM-03, D5LABEL-02)
- [x] 76-02-PLAN.md -- WR-07 under a blocking developer ruling (autonomous: false, never auto-approved) (D5SEM-03)
- [x] 76-03-PLAN.md -- docs/demo5/SEMANTICS_TABLE.json + demo5_semantics lookup + purity and closure-pin tests; demo0 baseline (D5SEM-03, D5GOV-01)
- [x] 76-04-PLAN.md -- demo5_labels: run label (3 ruled cases, R76-P2), evidence origin (R76-P3), placeholders; measured-shape fixtures (D5LABEL-01..03, D5READ-02, D5GOV-01)
- [x] 76-05-PLAN.md -- docs/demo5/RESULTS.schema.json, closed oneOf variants, per-path extra-key and score-property plants (D5SCH-01, D5SCH-02 schema clause)
- [x] 76-06-PLAN.md -- demo5_read_model: rows in manifest order, verbatim round trip, self-validating, binding refusals (D5READ-01/02, D5LABEL-01..03, D5GOV-01)
- [x] 76-07-PLAN.md -- gap: evidence origin per record by digest; consumption record kind, version and id shape (G76-01, G76-04; D5LABEL-01/02)
- [x] 76-08-PLAN.md -- gap: every condition code resolves to its own ruled row; null control_result refused by code (G76-02, G76-03 WR-01; D5SEM-03)
- [x] 76-09-PLAN.md -- gap: fixture manifest bound and placeholders cross-checked in every terminal state, under a blocking developer ruling (G76-03 WR-03; autonomous: false; D5LABEL-03, D5READ-01)
- [x] 76-10-PLAN.md -- gap: a cited digest of the wrong shape refused by code; R018/R019 BLOCKED runs recorded as unreadable through the read model (GR76-01, GR76-02; D5LABEL-02, D5READ-01)

### Phase 77: Markdown Report -- Citations, Limitations, Redaction, Determinism
**Goal**: The Markdown report renders from the read model. It contains an executive summary (counts per ruled
category and per evidence origin, no percentages), one section per category, control detail with the support and
applicability dimensions, the evidence and provenance trace, and limitations. Every printed value is a citation
that re-resolves to its source.
**Depends on**: Phase 76
**Requirements**: D5RPT-01, D5TRACE-01, D5TRACE-02, D5LIM-01, D5RED-01, D5DET-01
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. Every required section is present in every fixture render (D5RPT-01).
  2. The citation checker returns `[]`, and a planted drift is caught. Every cited evidence record shows its id,
     digest, origin and source class, and its digest is re-verified when the retained set is supplied (D5TRACE-01,
     D5TRACE-02).
  3. The limitations section always carries the four required statements (D5LIM-01).
  4. The redaction test passes, and a planted absolute path, store root and token shape are each caught. Two renders
     of the same inputs are byte-identical (D5RED-01, D5DET-01).
  5. The rendered Markdown shows no percentage next to an outcome or category word, and a planted control is
     caught (D5SCH-02, Markdown clause, carried from Phase 76 by ruling R76-P4, f4e4c33e8d).
**Plans**: 4 plans, waves 1-4 in sequence (planned 2026-12-08, f96946f449; ruling R77-P1 27d54db6f9; agent picks AP77-01..06; plan-checker round 1 found 3 blockers, 4 warnings and 4 info, all fixed as agent picks; round 2 PASS; 71 threat rows audited every-row, 0 violations)
- [x] 77-01-PLAN.md -- .planning/v7.0-CLEANUP-LIST.md (D77-15..17, nothing folded) + pure demo5_citations: claim form copied from demo0_report, store-citation and derive: grammar, closed-set refusals (D5TRACE-01)
- [x] 77-02-PLAN.md -- demo5_report.render_report + claim_mismatches: run header, summary, seven category sections, control detail with the R77-P1 dimensions, ruled limitations verbatim (D5RPT-01, D5TRACE-01, D5LIM-01)
- [x] 77-03-PLAN.md -- evidence trace: per-record origin, id, digest and source class; D77-03 retained-set re-verification refuses on mismatch (D5TRACE-02, D5TRACE-01, D5RPT-01)
- [x] 77-04-PLAN.md -- test-side sweeps: redaction, determinism, SC5 percentage, banned word, scope (D5RED-01, D5DET-01, D5SCH-02 Markdown clause)

### Phase 78: The One Real Render
**Goal**: The v6.7 store and retained set are rendered once, read-only and in place, to an output outside the
repository. A written record cites the render's sha256 and the input digests (Q2, Q10).
**Depends on**: Phase 77
**Requirements**: D5REAL-01
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. The git porcelain count is equal before and after, a sha256 listing of the store and retained set is unchanged,
     and no store byte is in the repository.
  2. The written record cites the render's sha256 and the input digests. A named skip-when-absent test re-renders
     and matches that sha256 when the store is present.
  3. No run, fetch, network access, push, merge, dispatch, activation or promotion occurs.
**Plans**: 3 plans, waves 1-3 in sequence (planned 2026-12-08, 83560c80f2; agent picks AP78-01..09; plan-checker round 1 2 blockers/5 warnings, round 2 1 blocker/4 warnings, all fixed as agent picks; round 3 PASS; 40 threat rows audited every-row, 0 problems)
- [x] 78-01-PLAN.md -- driver scripts/demo5_real_render.py (imported detectors, membership/re-verification/figure checks, write-once bytes) + tests/test_demo5_real_render.py 12 fixture/in-memory tests + shard-1 and estimates entries (D5REAL-01)
- [x] 78-02-PLAN.md -- the one real render to C:/temp/v70-render/ with before/after porcelain and listings; D78-06 blocking STOP; 78-RENDER-RECORD.md (hashes and counts only); EXPECTED_RENDER_SHA256 pin + 5 skip-when-absent store/record legs (D5REAL-01)
- [x] 78-03-PLAN.md -- close CR77-WR-01/02/03 and VER77-W-1 on .planning/v7.0-CLEANUP-LIST.md; governance set without the render test (D78-10); SC1-SC3 map (D5REAL-01)

### Phase 79: Baseline Suite & Shard Measurement
**Goal**: Before any v7.1 source or test edit, the governed six-shard suite runs once at a frozen commit. The
orchestrator runs it in the background, and the expected reds are pre-registered in a committed record before the
first shard starts. The per-shard seconds are measured, and `SUITE-SHARD-PROCEDURE.md` § Re-sharding rule applies
if any shard reaches 3600 s (Q5; R72-E23). If the rule fires, its mandatory re-run of all six shards about doubles
the phase's wall time (about 5.5 h per run).
**Depends on**: Nothing (first phase of v7.1)
**Requirements**: CLBASE-01, CLBASE-02
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. `git diff --quiet 45ea4b20c0 <frozen> -- src tests scripts` exits 0. The pre-registration record is an ancestor
     of the frozen commit: `git rev-list <frozen> | grep -cx <sha>` prints 1. It lists:
     - the ruled set R66-C01..C12;
     - the two DEMO0-TIMEOUT ids, as `subprocess.TimeoutExpired` only;
     - the 72-10 CLASS findings carried forward.
  2. The committed node record and CLASS output list every red as pre-registered or as a named baseline finding.
     Each baseline finding is held for the Phase 80 sitting. No commit lands while a shard runs (CLBASE-01).
  3. The three store legs of `tests/test_demo5_real_render.py` show PASSED, not skipped. This closes OA-D7810
     (CLBASE-01).
  4. `tests/suite_shards.json` carries the measured seconds. `tests/test_suite_shard_partition.py` (where
     `ceiling_problems` returns `[]` over the measured seconds) and `tests/test_suite_shard_six_measurement.py` pass.
     A shard still at or over 3600 s after the one re-run stops the milestone for the developer (D40-14) (CLBASE-02).
**Plans**: 3 plans

Plans:
- [x] 79-01-PLAN.md -- pre-registration record 79-PREREG.json + checker 79-PREREG-CHECK.py.txt, committed alone as the frozen commit (CLBASE-01; D79-03/04; R79-02)
- [x] 79-02-PLAN.md -- orchestrator-run six-shard baseline in the background with keep-awake loop, Kernel-Power check-then-ask, store-leg STOP, reshard rule (CLBASE-01, CLBASE-02; D79-01/02/03)
- [x] 79-03-PLAN.md -- node/CLASS record vs the pre-registration and 72-10, measured seconds by measure-record with V62 rebound in memory (R79-01/01a), Phase 80 findings list (CLBASE-01, CLBASE-02)

### Phase 80: Disposition Sitting & Record-Only Retirement
**Goal**: One record retires the Q4 record-only debt and states the measured extent of each item:
- META-66/67/70;
- the Nyquist VALIDATION state of phases 65-78;
- the placeholder `verified:` instants (AUD67-6, AUD70-4);
- the AUD67-1 seam;
- the AUD67-5 script.

At a blocking `checkpoint:human-verify`, the developer rules on each of the 32 rows the research proposes as
ACCEPT-BY-RULING. Each is asked through the orchestrator's own `AskUserQuestion` and never auto-approved. The same
sitting asks:
- the IN-07 sub-points;
- the Phase 79 baseline findings;
- the R72-E23 question;
- how Phase 81 checks the real-render pin.

The sitting may be prepared while Phase 79 runs. It is committed only after the baseline runs end (Q4, Q6, Q8).
**Depends on**: Phase 79 (its baseline findings are put to the sitting)
**Requirements**: CLREC-01, CLDISP-01, CLDISP-02
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. `git diff --quiet 45ea4b20c0 HEAD -- '.planning/phases/6[5-9]*' '.planning/phases/7[0-8]*'` exits 0. The
     record's read-only check, run as `./.venv/Scripts/python.exe -B`, prints figures equal to the record's
     (CLREC-01).
  2. The sitting record holds, for each of the 32 rows, the question, the options in order, the verbatim selection
     and the relay path. Its check prints `ROWS 32` and `PROBLEMS 0`. No selection is agent-authored, and a partial
     ruling closes only what it names. OA-SYNTH is confirmed closed (f925311a6a, e904ffacef) (CLDISP-01).
  3. Every declined row, and every baseline finding ruled "fix", names the later phase where it becomes a FIX with a
     named test. ROADMAP.md and REQUIREMENTS.md are updated by hand for each. A declined DEMO0-TIMEOUT gets its own
     inserted phase between 82 and 83 (CLDISP-02).
**Plans**: 3 plans

Plans:
- [x] 80-01-PLAN.md -- HEAD re-measure of the 32 rows and extra asks, 80-SITTING-PACKET.md, debt record draft, debt and sitting .py.txt checks with self-tests and answered-form rehearsal, committed alone before the sitting (CLREC-01, CLDISP-01, CLDISP-02; D80-07/08/10/11)
- [x] 80-02-PLAN.md -- orchestrator-only blocking sitting: 40 questions via AskUserQuestion, never auto-approved, rulings in scratch then committed alone (CLDISP-01; D80-01..06; R80-P1/P2)
- [x] 80-03-PLAN.md -- debt record re-measured at its own commit, sitting record and both checks run, declined rows and fix findings routed into ROADMAP/REQUIREMENTS by hand at an orchestrator checkpoint (CLREC-01, CLDISP-01, CLDISP-02; D80-07/12)

### Phase 81: demo5 Contract Hardening
**Goal**: The demo5 read model, labels, report, results schema and citations refuse malformed or unbound input with
a code. Each FIX row is closed with its named test:
- IN-01, IN-02 with GI-01, IN-03 and IN-04;
- IN-05 with GI-06;
- IN-07 (`$id`), GI-02, GI-05 and GI-07(b);
- CR77-WR-04, CR77-IN-01, CR77-IN-02, CR77-IN-03 and CR77-IN-06.

Rows the developer accepted at Phase 80 drop out; declined demo5 rows join. The real render's pinned bytes stay
unchanged.
**Depends on**: Phase 80 (the rulings fix the row set); Phase 79 (no source edit before the baseline)
**Requirements**: CLD5-01, CLD5-02, CLD5-03, CLD5-04, CLGOV-01
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. Each named test in CLD5-01..03 exists and passes, and each has a load-bearing leg. Where a test is in memory,
     its disarm leg is in memory too, never on disk (CLD5-01, CLD5-02, CLD5-03).
  2. `tests/test_demo5_purity.py`, with `CLOSURE_PINS` unchanged, and `tests/test_lint_line_length_regression.py`
     pass in every plan's verify set (CLD5-04).
  3. `tests/test_demo5_real_render.py::test_the_real_render_matches_the_pinned_sha256` passes where the Phase 80
     sitting ruled: in the last plan's verify set, or first in the Phase 83 suite (CLD5-04).
     Ruled at the Phase 80 sitting (R80-40): in Phase 81's last verify set.
  4. `tests/test_run_service_pins.py`, `tests/test_run_service_crash_matrix.py`, `tests/test_ems_v2_output_regen.py`,
     `tests/test_demo0_component_discovery.py` and `tests/test_suite_shard_partition.py` pass in every plan that
     adds a module or a test file. CLAUDE.md and `.gitignore` are unchanged (CLGOV-01).
**Plans**: 3 plans

Plans:
- [x] 81-01-PLAN.md -- read model: READ_RECORDS_UNREADABLE for IN-02/GI-01 and GI-02, IN-03 private _table/_schema, IN-04 READ_RECORDS_NOT_BOUND, GI-07(b) docstring (CLD5-01, CLD5-04, CLGOV-01; D81-01/02/07)
- [x] 81-02-PLAN.md -- labels: IN-01 index bound by materialised digest, IN-05/GI-06 whole ids, public content_digest, GI-05 ORIGIN_RECORD_UNKNOWN with the R81-P2 nulled-leg edit, D81-06 pin probe (CLD5-02, CLD5-04, CLGOV-01)
- [x] 81-03-PLAN.md -- report/schema/citations: CR77-IN-01/02/03, IN-07 $id with the R81-P1 edit, CR77-WR-04, CR77-IN-06, last verify set with the pin and the three R81-P3 nodes (CLD5-03, CLD5-04, CLGOV-01; R80-40)

### Phase 82: Driver & Run-Service Test Hardening
**Goal**: The real-render driver fails closed and its exit codes are tested over fixture stores, never the real
store. The real-render test checks what it claims. The CR72 run-service and governance-test gaps are closed. The FIX
rows are:
- CR78-WR-01..05;
- CR78-IN-01, CR78-IN-02 and CR78-IN-03;
- CR72-WR-03, CR72-IN-01, CR72-IN-02, CR72-IN-07 and CR72-IN-08.
- the Phase 79 baseline findings R66-C07, R66-C08, RSG-STAGE-TWO and RSG-GATE, ruled "Fix in Phase 82" at
  the Phase 80 sitting (R80-33..R80-36; CLRS-03).

Rows the developer accepted at Phase 80 drop out. Declined CR72, driver or other rows routed here by CLDISP-02 join.
**Depends on**: Phase 81
**Requirements**: CLDRV-01, CLDRV-02, CLRS-01, CLRS-03
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. The new `tests/test_demo5_real_render_driver.py` holds the six CLDRV-01 tests, including
     `test_main_exit_codes_and_fail_closed_order` over exits 0/2/3/4/5/6. The file is assigned to shard-1 with an
     estimates entry and reads no real store (CLDRV-01).
  2. `test_the_inputs_are_unchanged_by_the_render` renders between its before-listing and after-listing.
     `test_each_imported_detector_is_called` passes (CLDRV-02).
  3. Each CLRS-01 test passes: the `ß`/`SS` row of the overlap-normaliser table, the single-stray allowlist plant,
     the non-UTF-8 sweep leg, the HEAD-read draft tests with a working-tree-only leg, and
     `test_no_untracked_module_bypasses_the_fallback`. A `run_service_entry.py` edit is followed by green runs of
     the crash matrix, `tests/test_run_service_entry_gates.py`, `tests/test_ems_v2_output_regen.py` and
     `tests/test_run_service_applicability_pin.py` (CLRS-01).
  4. Each CLRS-03 node passes in the Phase 83 suite after its stale pin is updated (R80-33..R80-36):
     `tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set`,
     `tests/test_demo1a_profile_boundaries.py::test_the_outside_glob_routing_exemptions_are_the_measured_set`,
     `tests/test_run_service_retained_gates.py::test_stage_two_is_the_only_src_caller_of_the_demo3_build_on_the_retained_path` and
     `tests/test_run_service_retained_gates.py::test_the_retained_path_gate_is_load_bearing` (CLRS-03).
**Plans**: 4 plans (82-04 gap closure, R82-E1)

Plans:
- [x] 82-01-PLAN.md -- driver fail-closed: check-then-write via .partial + Path.replace, OUTPUT_DIR_OVERLAPS_INPUT exit 5, exceptions and absent figures as hits, None __file__ shadowed, injectable main keywords (R82-P4); new tests/test_demo5_real_render_driver.py (six CLDRV-01 tests + two T-82-07 guards) in shard-1; R82-P1 helpers; test_each_imported_detector_is_called; WR-05 render between listings; D82-05 store probe last (CLDRV-01, CLDRV-02, CLGOV-01; D82-01..05)
- [x] 82-02-PLAN.md -- CR72: run_service_entry one-to-one fold + sharp-s/SS row, HEAD-read drafts with a working-tree-only leg, IN-02 guard removed with the R82-P3 fixture rename, non-UTF-8 sweep leg, test_no_untracked_module_bypasses_the_fallback (D82-06); entry-edit gates (CLRS-01, CLGOV-01)
- [x] 82-03-PLAN.md -- the four CLRS-03 pins: R66-C07 62->67 and R66-C08 11->13 with each demo5 name pinned (D82-07), RSG importers exactly ['demo5_labels.py'] + the R82-P2 three-constant AST assertion, RSG-GATE green (CLRS-03, CLGOV-01; D82-08, D82-10)
- [x] 82-04-PLAN.md -- gap closure (R82-E1): CR82-CR-01 driver refuses a non-drive-letter output dir (verbatim, device, UNC; junction leg; main-level exit 5) and CR82-CR-02 _fold titlecase fallback for the 27 Greek partners (+2 OVERLAP_TABLE rows, load-bearing proof) (CLDRV-01, CLRS-01, CLGOV-01)

### Phase 83: End Suite & Disposition Closure
**Goal**: After the last fix, the full governed six-shard suite runs once more in the background at a frozen commit,
and is compared node for node with the Phase 79 baseline. A disposition table accounts for all 65 in-scope rows,
plus any baseline finding. Each row is FIXED with a commit and named test, ACCEPTED with its Phase 80 ruling, or
CLOSED with its commit. The milestone is then closed by hand, following the precedent (Q5, Q6).
**Depends on**: Phase 82 (and any phase inserted for a declined row)
**Requirements**: CLEND-01, CLEND-02
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. The committed node record and CLASS comparison show 0 unregistered reds. Every red is pre-registered at Phase
     79, ruled at Phase 80, or ruled by the developer at a blocking checkpoint in this phase. Every test named in
     CLD5, CLDRV and CLRS shows PASSED (CLEND-01).
  2. The disposition check, run as `./.venv/Scripts/python.exe -B`, prints `ROWS 65` and `PROBLEMS 0` only when all
     of these hold (CLEND-02):
     - the id set equals RESEARCH.md § 3 exactly;
     - every cited commit resolves;
     - every named test exists;
     - every ACCEPTED row's selection appears verbatim in the sitting record.
  3. No run, fetch, network access, push, merge, dispatch, activation or promotion occurs in the milestone.
**Plans**: 11 plans (round 1: 83-01..02, executed; round 2: 83-03..10, planned 2026-12-10, D83-10; gap: 83-11, planned 2026-12-11, R83-V01..V03)

Plans:
- [x] 83-01-PLAN.md -- measure the 33 post-research items at HEAD (CR81-WR/IN, CR82-WR/IN, K-1/K-2, CR82G-WR-01/IN-01..05, A3, OBS82-V-01, CHECKER-W-1); sitting packet with the frozen 37-id § B list and the read-only 83-SITTING-CHECK.py.txt (self-test + answered-form rehearsal), committed alone (D83-01, D83-02, D83-06, D83-07)
- [x] 83-02-PLAN.md -- orchestrator-only blocking sitting: one Accept / Fix in Phase 83 question per item, never auto-approved; verbatim record committed alone and checked; tally for round 2 (D83-01, D83-02, D83-10)
- [x] 83-03-PLAN.md -- fixes P83-01/02/03 in the read model, each RED first; real-render pin last (R83-01..03)
- [x] 83-04-PLAN.md -- driver fixes P83-25, P83-13, then P83-23 before P83-14, error lines pre-registered; pin last (R83-13/14/23/25)
- [x] 83-05-PLAN.md -- blocking R83-F01 (rule 7/8 co-fire), then P83-15/16 and P83-17 RED first by in-memory mutants; records LASTFIX (R83-15/16/17)
- [x] 83-06-PLAN.md -- 83-PREREG.json built by code + 83-PREREG-CHECK.py.txt (self-test, compare79, re-run rules), committed alone as the frozen commit (CLEND-01, D79-04)
- [x] 83-07-PLAN.md -- orchestrator-only six-shard end suite in the background; one-red-at-a-time Accept/Fix checkpoint (D83-04); re-run scope and re-shard questions to the developer; run record by code
- [x] 83-08-PLAN.md -- end-suite node record and classification (FINDINGS 0, named nodes PASSED), committed; row derivation checked against a pre-registered table
- [x] 83-09-PLAN.md -- orchestrator-only blocking row-type sitting for OA-SUITE and SHARD3-RESHARD; record committed alone
- [x] 83-10-PLAN.md -- v7.1-END-DISPOSITION-CHECK.py.txt (self-test, rehearsal) committed alone; v7.1-DISPOSITION.md written by code, ROWS 65 / EXTRA 37 / PROBLEMS 0 (CLEND-02, D83-06..08)
- [x] 83-11-PLAN.md -- gap closure: ENDCHK hardened for CR83-CR-01/CR-02/WR-02/WR-05, each RED first against C83-X (R83-V01..V03); committed table re-checked PROBLEMS 0; review re-run to 83-REVIEW-2.md

### Phase 84: Records, Recurrence Check & Disposition Sitting
**Goal**: Before the first SUMMARY of a v7.2 phase is committed, a forward recurrence check enforces three rules:
- SUMMARY `requirements-completed`;
- the Nyquist VALIDATION state of passed phases;
- real `verified:`/`reviewed:` instants.

It applies from phase 84 on, under a literal floor. One record retires AUD71-1..4 with each extent re-measured by a
committed read-only check, and no cited file is edited. At a blocking `checkpoint:human-verify`, the developer rules
on each of the 15 items the research proposes as ACCEPT-BY-RULING: AUD71-1..4, AUD71-7a..g, V79-W1, V79-W2,
CR83-IN-03 and CR83G-IN-02. Each is asked through the orchestrator's own `AskUserQuestion` and never auto-approved
(Q4, Q6, Q8).
**Depends on**: Nothing (first phase of v7.2)
**Requirements**: CDREC-01, CDREC-02, CDDISP-01, CDDISP-02
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. The recurrence test file passes, `FIRST_CHECKED_PHASE == 84` is asserted literally, and each rule's in-memory
     load-bearing leg goes red when its rule is disarmed. The commit adding the file precedes the first `84-*-SUMMARY.md`
     commit (`git log` order). The file is assigned to a shard, and `tests/test_suite_shard_partition.py` passes
     (CDREC-01).
  2. The record-debt check, run as `./.venv/Scripts/python.exe -B`, prints figures equal to the record's and
     `PROBLEMS 0`. No v7.1 SUMMARY, VALIDATION, VERIFICATION or REVIEW file differs from 7a31b0fd21 (CDREC-02).
  3. The sitting record holds, for each of the 15 items, the question, the options in order, the verbatim selection
     and the relay path. Its check prints `UNRULED 0` and `PROBLEMS 0`. No selection is agent-authored, and a
     partial ruling closes only what it names (CDDISP-01).
  4. Every declined item names the phase where it becomes a FIX: Phase 85 for code or tests, Phase 86 for a checker
     (CDDISP-02).
**Plans**: 6 plans (4 original, 2 gap-closure added 2026-12-12: 84-05 under R84-E1, 84-06 under R84-E2)

Plans:
**Wave 1**
- [x] 84-01-PLAN.md -- recurrence test committed first, shard-1 entry, verify set, SUMMARY judged

**Wave 2** *(blocked on Wave 1 completion)*
- [x] 84-02-PLAN.md -- record-debt check + draft, re-measure pass, 16-row packet, sitting check

**Wave 3** *(blocked on Wave 2 completion)*
- [x] 84-03-PLAN.md -- orchestrator-only blocking sitting, 16 questions, record committed alone

**Wave 4** *(blocked on Wave 3 completion)*
- [x] 84-04-PLAN.md -- debt record final, routing by hand, VALIDATION compliant before verification

**Wave 5** *(blocked on Wave 4 completion)*
- [x] 84-05-PLAN.md -- gap closure (R84-E1): CR-01..07 fixed additively with in-memory plants, VALIDATION DEBT72 claim corrected

**Wave 6** *(blocked on Wave 5 completion)*
- [x] 84-06-PLAN.md -- gap closure (R84-E2): CR84G-CR-01 is_midnight judges the UTC instant (plant inst-midnight-utc-in-offset), CR84G-WR-01 floor count via coarse_verification; IN-01 to Phase 85

### Phase 85: Suite Precheck & Code Fixes
**Goal**: The AUD71-5 test no longer leaves dangling links under the basetemp. The dangling-link walk and the shard
precheck become committed scripts under `scripts/`. The demo5 read model refuses a missing terminal or row key and
deep nesting in the consumption record with a coded refusal (AUD71-6, CR83-IN-01). The real-render driver fails
closed with a tested exit code on resolve, listing, input-build and manifest-parse errors (CR83-IN-02). Each fix is
RED first. Any item declined at the Phase 84 sitting and routed here is fixed the same way.
**Depends on**: Phase 84 (the sitting fixes the item set; the recurrence check judges this phase's SUMMARYs)
**Requirements**: CDFIX-01, CDFIX-02, CDFIX-03, CDFIX-04
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. A named test fails if the AUD71-5 test leaves a dangling link, and it was shown red before the fix. The verify
     set includes `tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record`. After
     the run, the committed walk prints `DANGLING 0` (CDFIX-01).
  2. One named plant per read-model key and for deep nesting yields a coded refusal, each shown red before the fix.
     `tests/test_demo5_purity.py` passes (CDFIX-02).
  3. Each driver failure leg in `tests/test_demo5_real_render_driver.py` asserts its exit code over a fixture store,
     each shown red before the fix (CDFIX-03).
  4. No new or renamed `run_service_*` module, no `CLAUDE.md` or `.gitignore` edit, and every new test file is
     assigned to a shard.
  5. Each of the 18 carried Phase 84 review findings has a named in-memory plant shown red before its fix; DEBT72
     and SIT84 `--check-record` over the unchanged ruled records still print `PROBLEMS 0` (CDFIX-04; added
     2026-12-12, D85-03).
**Plans**: 8 plans, waves 1-8 in sequence (planned 2026-12-12; research + validation 31688b0c16, pattern map cfff7983eb; agent picks on research OQ1-OQ5 under Q8; plan-checker round 1 2 blockers/3 warnings, all fixed; round 2 PASS; 67 threat rows audited every-row)

Plans:
**Wave 1**
- [x] 85-01-PLAN.md -- CDFIX-01: committed walk and precheck with fixture-tree tests and in-memory controls, AUD71-5 fixed RED first

**Wave 2** *(blocked on Wave 1 completion)*
- [x] 85-02-PLAN.md -- CDFIX-02: coded refusals for missing run-record keys, deep consumption is case b

**Wave 3** *(blocked on Wave 2 completion)*
- [x] 85-03-PLAN.md -- CDFIX-03: driver fails closed with codes 7-10 (`error <stage>: <ExcType>`, OQ1 agent pick)

**Wave 4** *(blocked on Wave 3 completion)*
- [x] 85-04-PLAN.md -- CDFIX-04: DEBT72 WR-05/06/07, IN-05 half (SELF-TEST 30/30)

**Wave 5** *(blocked on Wave 4 completion)*
- [x] 85-05-PLAN.md -- CDFIX-04: SIT84 WR-03/04, IN-03, IN-05 half (SELF-TEST 46/46)

**Wave 6** *(blocked on Wave 5 completion)*
- [x] 85-06-PLAN.md -- CDFIX-04: R-INST WR-01, IN-01, CR84G-IN-01, CR84G2-WR-01/02

**Wave 7** *(blocked on Wave 6 completion)*
- [x] 85-07-PLAN.md -- CDFIX-04: R-SUM WR-02, clause (c) IN-02

**Wave 8** *(blocked on Wave 7 completion)*
- [x] 85-08-PLAN.md -- CDFIX-04: floor test IN-04, CR84G2-WR-03, CR84G2-IN-01/02; shard counts; phase gate; completes CDFIX-04

**Wave 9** *(gap closure, R85-E3; blocked on Wave 8 completion)*
- [x] 85-09-PLAN.md -- CDFIX-01: precheck honours git return codes and a 40-hex frozen sha (CR85-WR-01/02), git-missing and non-ASCII N0 fail cleanly (CR85-IN-01/02)

**Wave 10** *(gap closure, R85-E3; blocked on Wave 9 completion)*
- [x] 85-10-PLAN.md -- CDFIX-03/02: driver output-dir probe exits 7 without a traceback (CR85-WR-03), per-plant missing-key detail pinned additively (CR85-WR-04); shard counts 377/10072

### Phase 86: End Suite & Disposition Closure
**Goal**: Before the freeze, two successors are built RED first:
- **A pre-registration checker** that succeeds CHECK83. It fixes CR83-CR-03/04, WR-01/03/04 and IN-05, and adds the
  pass-2 registration form.
- **A disposition checker** that succeeds ENDCHK. It fixes CR83-IN-04, CR83G-WR-01..03 and CR83G-IN-01.

The governed six-shard suite then runs once at a frozen commit, in the background, by the orchestrator. The 11 v7.1
reds are pre-registered with their reasons. If shard-3 exceeds 3600 s, the Re-sharding rule applies, with
`measure-record` and a pass 2 (Q5). A disposition table accounts for all 62 in-scope items (32, plus the 18 CDFIX-04 findings; D85-04; plus CR85-IN-03..08 and CR85G-IN-01..06; R85-C1).
**Depends on**: Phase 85 (no freeze before the last fix)
**Requirements**: CDEND-01, CDEND-02, CDEND-03
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. The successor pre-registration checker's `--self-test` passes in full, with one named plant per CR83 finding
     and for the pass-2 form. CHECK83 is byte-identical to 7a31b0fd21 (CDEND-01).
  2. The successor checker prints `FINDINGS 0` over the committed node record. The three real-render store legs and
     every FIXED item's named test are PASSED, not skipped. `tests/suite_shards.json` carries measured seconds, with
     no shard at or over 3600 s after the rule is applied (CDEND-02).
  3. The disposition checker's `--self-test` passes in full and its `--check` prints `ROWS 62` (R85-C1) and `PROBLEMS 0`.
     ENDCHK is byte-identical to 7a31b0fd21 (CDEND-03).
  4. No run, fetch, network access, push, merge, dispatch, activation or promotion occurs.
**Plans**: 6 plans (round 1 of 2, D86-11), waves 1-6 in sequence (planned 2026-12-13; research + validation 2c40deae2d; agent picks under Q8; plan-checker round 1 PASS, 0 blockers/0 warnings; 83 threat rows audited every-row). Round 2 (fix plan, pre-registration and freeze, governed run, table; CDEND-02) is planned after the sitting record and the round-1 review.
Closed by hand 2026-12-15: 20 plans executed, namely 86-01..06, gap plans 86-07..15 after review rounds 1-5, and round 2 86-17..21 (D86-11; the sitting ruled TALLY FIX 0, so round 2 has no fix plan). 86-16 was stopped before any file existed (R86-STOP-01, R86-R6-V02). Review R7 rulings R86-R7-V01..V03; 86-VERIFICATION.md passed 4/4 (cce8dc9eb7).

Plans:
**Wave 1**
- [x] 86-01-PLAN.md -- CDEND-03: sitting packet (12 R85-C1 items + CHECK83-PIN placement ask) and SIT86, committed alone (C86-K)

**Wave 2** *(blocked on Wave 1 completion)*
- [x] 86-02-PLAN.md -- CDEND-03: blocking disposition sitting, orchestrator only, record committed alone (C86-S)

**Wave 3** *(blocked on Wave 2 completion)*
- [x] 86-03-PLAN.md -- CDEND-01: CHECK83 successor part 1 (CR83-CR-03, WR-01, WR-03, IN-05), RED first

**Wave 4** *(blocked on Wave 3 completion)*
- [x] 86-04-PLAN.md -- CDEND-01: CHECK83 successor part 2 (CR83-CR-04, WR-04, pass-2 form), RED first

**Wave 5** *(blocked on Wave 4 completion)*
- [x] 86-05-PLAN.md -- CDEND-03: ENDCHK successor part 1 (frozen ids A32/B18/C12/EXTRA, CR83-IN-04, CR83G-WR-01..03, CR83G-IN-01), RED first

**Wave 6** *(blocked on Wave 5 completion)*
- [x] 86-06-PLAN.md -- CDEND-03: ENDCHK successor part 2 (latest pass per node, CHECK evidence form) and the round-1 gate

**Wave 7** *(gap closure, R86-V01..V04; blocked on Wave 6 completion)*
- [x] 86-07-PLAN.md -- CDEND-03: END72 CR-01 (all-six pass 2 alone decides) and WR-04 (watched inputs), 87/87

**Wave 8** *(gap closure, R86-V01..V04; blocked on Wave 7 completion)*
- [x] 86-08-PLAN.md -- CDEND-01: CHECK86 WR-01..03 (run-ruling headings, repeated ruling id, rename-safe pass-2 paths), 91/91

**Wave 9** *(gap closure, R86-V01..V04; blocked on Wave 8 completion)*
- [x] 86-09-PLAN.md -- CDEND-01: CHECK86 CR-02 (--check-record re-derives every exemption list at the add commit), 107/107

**Wave 10** *(gap closure, R86-R2-V01..V04; blocked on Wave 9 completion)*
- [x] 86-10-PLAN.md -- CDEND-03: END72 R2-CR-01, R2-WR-01/02 (highest all-six pass floors the decision), 98/98

**Wave 11** *(gap closure, R86-R2-V01..V04; blocked on Wave 10 completion)*
- [x] 86-11-PLAN.md -- CDEND-01: CHECK86 R2-CR-02, R2-IN-02 (expected_red scopes bound; shared pass-2 path helper), 115/115

**Wave 12** *(gap closure, R86-R2-V01..V04, R86-R2-G01; blocked on Wave 11 completion)*
- [x] 86-12-PLAN.md -- CDEND-01: CHECK86 R2-WR-03 (--classify --baseline bound to the v7.1 end-suite record), 120/120

**Wave 13** *(gap closure, R86-R3-V01..V04; blocked on Wave 12 completion)*
- [x] 86-13-PLAN.md -- CDEND-01/03: R3-WR-01/02, R3-IN-04 pins (END72 106/106, CHECK86 131/131)

**Wave 14** *(gap closure, R86-R4-V01..V04; blocked on Wave 13 completion)*
- [x] 86-14-PLAN.md -- CDEND-01: CHECK86 R4-WR-01/02, R4-IN-01/02 (default-path pin cases; off-pin derivations refused), 141/141

**Wave 15** *(gap closure, R86-R5-V01..V03; blocked on Wave 14 completion)*
- [x] 86-15-PLAN.md -- CDEND-01: CHECK86 R5-WR-01/02, R5-IN-01 (pins judged at FROZEN_R and the add commit; default table pinned), 151/151

**Wave 16** *(round 2, D86-11; blocked on Wave 15 completion)*
- [x] 86-17-PLAN.md -- CDEND-02/03: FIXED-evidence ledger (ENTRIES 94, IDS 41)

**Wave 17** *(round 2, D86-11; blocked on Wave 16 completion)*
- [x] 86-18-PLAN.md -- CDEND-02: pre-registration committed alone as FROZEN1 732965c3af (whole 10117, R86-P2-12)

**Wave 18** *(round 2, D86-11; blocked on Wave 17 completion)*
- [x] 86-19-PLAN.md -- CDEND-02: governed six-shard run, pass 1 FINDINGS 0 and D86-05 pass 2 (max 2681.43 s); run rulings R86-E01..E03; blocking, orchestrator inline

**Wave 19** *(round 2, D86-11; blocked on Wave 18 completion)*
- [x] 86-20-PLAN.md -- CDEND-02: end-suite node record and classification FINDINGS 0, FIXED_PASSED 35/35

**Wave 20** *(round 2, D86-11; blocked on Wave 19 completion)*
- [x] 86-21-PLAN.md -- CDEND-03: `.planning/v7.2-DISPOSITION.md`, ROWS 62, EXTRA 6, PROBLEMS 0, uncounted section E (R86-P2-01)

### Phase 87: Read-Model Residue Keys
**Goal**: Each of the 11 read-model keys carried by v7.2 C6 yields a coded `READ_RECORDS_UNREADABLE` refusal with a
literal detail when missing, using the AUD71-6 pattern, with no new import in the demo5 closure (Q4).
**Depends on**: Nothing (first phase of v8.0)
**Requirements**: RCKEY-01, RCKEY-02
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. Eleven in-memory plants on the `plain` fixture, one per key, each shown RED by `AssertionError` before the fix
     and green after; the two load-bearing legs in `tests/test_demo5_read_model.py` cover all of them (RCKEY-01).
  2. The demo5 closure pins in `tests/test_demo5_purity.py` pass unchanged (RCKEY-01).
  3. The phase record lists every uncoded `KeyError` site beyond the 11 from research § 3 by name, as carried
     (RCKEY-02).
**Plans**: 1 plan (planned 2026-12-16; research + validation bf33854a5a; agent picks under Q8; plan-checker round 1 PASS, 0 blockers/1 warning fixed; 12 threat rows audited every-row); gap plan 87-02, wave 2 (developer ruling 2026-12-16 "write gap plan 87-02", 87-REVIEW WR-01; plan-checker round 2 PASS; 13 threat rows T-87-13..25 audited every-row)
Closed by hand 2026-12-16: 2 plans executed (87-01; gap plan 87-02 for 87-REVIEW WR-01). 87-VERIFICATION.md passed 13/13 (d4e87368de), re-verified passed 20/20 after 87-02 (a14b598f6d). Review IN-01..IN-04 not fixed (out of 87-02 scope).

Plans:
**Wave 1**
- [x] 87-01-PLAN.md -- RCKEY-01/02: 11 in-memory plants RED by AssertionError first, then 11 presence checks; residue carried by name in the SUMMARY

**Wave 2** *(gap closure, 87-REVIEW WR-01; blocked on Wave 1 completion)*
- [x] 87-02-PLAN.md -- RCKEY-01 (D87-01): last-row plants for the eight row checks and a per-check row-0-only mutant leg, test-only, 83/83

### Phase 88: Console Core & Fixture-Only Boundary
**Goal**: A pure console core, with no HTTP, can create a workspace, build a sandbox repository root, prepare a
request, record a console approval, start a fixture run and list runs, and no code path can reach the network, a
subprocess, a live acquisition or a spent authorization (Q5, OQ-1, OQ-4, OQ-9).
**Depends on**: Phase 87
**Requirements**: RCBND-01, RCBND-02, RCBND-03, RCBND-04
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. `test_console_core_closure_reaches_no_network` and
     `test_console_journey_opens_no_connection_and_starts_no_process` (or their recorded renames) pass, and each
     in-memory load-bearing leg goes red when its rule is disarmed (RCBND-01).
  2. A named test proves the sandbox root is never the real repository, the real repository's v6.7 start refusal
     still fires, and no consumption record exists under the sandbox after a run (RCBND-02).
  3. A named test proves the spent v4.1 and v6.7 ids and any ledgered id are refused, and the journey spy shows no
     `retained_set_directory` and no `consumption=` (RCBND-03).
  4. The module-count pin names every new module and passes; every new test file is in one shard and
     `tests/test_suite_shard_partition.py` passes (RCBND-04).
**Plans**: 4 plans (planned 2026-12-16; research 37fdb3d162, validation 2d3709a7bd, patterns bb70d42185; agent picks under Q8; D88-09 v4.1-id route is an agent pick with disclosure (no v4.1 RSA id exists); plan-checker round 1 PASS, 0 blockers, 3 warnings + 1 info fixed by anchored revision; 75 threat rows T-88-01..75 audited every-row)

Plans:
**Wave 1**
- [x] 88-01-PLAN.md -- RCBND-03/04: pure demo6_console_records (codes, review/approval hand checks, spent-id predicate, C7), closed schemas/console_approval.schema.json, 33 tests; pin 67->68

**Wave 2** *(blocked on Wave 1 completion)*
- [x] 88-02-PLAN.md -- RCBND-02/04: demo6_console part 1: workspace refusals + marker, foreign store, sandbox of exactly the six files main reads, plain-file commit reader, 16 tests; pin 68->69

**Wave 3** *(blocked on Wave 2 completion)*
- [x] 88-03-PLAN.md -- RCBND-02/03/04: create_review, write-once approve, start_run (main under the single-flight lock), list_runs, C7 on every stage; sandbox-never-the-repo test + leg, 15 tests

**Wave 4** *(blocked on Wave 3 completion)*
- [x] 88-04-PLAN.md -- RCBND-01/03/04: closure, denylist, journey recorders, spent ids, run spy, module set; 14 tests, 19 in-memory RED legs; RCBND-01 narrowings disclosed in the SUMMARY

**Gap closure** *(R88-C2, CR88-WR-01; planned 2026-12-16, plan-checker round 2 PASS, threat rows T-88-76..91 audited every-row)*
- [x] 88-05-PLAN.md -- RCBND-02/04: workspace path guard compares resolved paths (8.3 short name, ancestor junction refused; subst expected, not proven); 11 tests, shard-6 1791->1802

**Gap closure 2** *(R88-C5 GC-01, R88-C6 GW-01/GI-01..03; planned 2026-12-16 3172b07f95, plan-checker round 2 PASS, threat rows T-88-92..111 audited every-row)*
- [x] 88-06-PLAN.md -- RCBND-02/04: file-identity overlap (st_dev/st_ino over existing ancestors, both directions, fail closed) refuses the UNC admin-share alias; 7 tests, shard-6 1802->1809
Closed by hand 2026-12-17: 6 plans executed (88-01..04; gap plans 88-05 for CR88-WR-01 and 88-06 for GC-01). 88-VERIFICATION.md human_needed (914d8ac84a), re-verified passed 4/4, 58/58 truths (56799a45fe); rulings R88-C1..C8. Carried to Phase 89: RCBND-01 http/urllib tops pin (R88-C1), CR88-WR-02..04 and IN-01..04 (R88-C4), G2W-01/02 (R88-C7), G2I-01..03 (R88-C8).

### Phase 89: Server & Preparation Screens
**Goal**: A stdlib `http.server` adapter, bound to loopback with Host and per-launch token checks and full escaping,
serves New Review, Target/Classification, Review Plan and Authorization over the Phase 88 core (Q2, Q3, OQ-4).
**Depends on**: Phase 88
**Requirements**: RCSRV-01, RCSRV-02, RCSRV-03, RCPREP-01, RCPREP-02
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. `git diff --quiet <v8.0-open>..HEAD -- pyproject.toml src/hayes_verify/cli.py` exits 0, and the v2.1 byte pin
     passes (RCSRV-01).
  2. Socketless handler tests prove loopback-only binding, foreign-Host and bad-token rejection, and escaping of a
     planted `<script>` value (RCSRV-02, RCSRV-03).
  3. The preparation screens render from the request shape, the 2.0.3 profile and the pinned applicability records,
     and state that the fixture corpus is evaluated whatever target is typed (RCPREP-01).
  4. Approval writes a separate console record; a start without one is refused; approve and start are separate
     requests (RCPREP-02).
  5. The Phase 88 boundary tests still pass with the adapter in place (RCBND-01).
**Plans**: 5 plans (planned 2026-12-17; research 340f882343, rulings R89-P1/P2 + validation 8445591554, patterns 39960f9036, plans c0bef60488; R89-P1 adapter extra tops {html, http, urllib} and R89-P2 secrets.compare_digest are developer rulings; read_review in the core and the result page after a restart are agent picks under Q8; plan-checker round 1 one blocker (research open-questions marker) + 2 warnings fixed, round 2 PASS; 80 threat rows T-89-01..80 audited every-row, 77 mitigate, 3 accept)

Plans:
**Wave 1**
- [x] 89-01-PLAN.md -- RCPREP-01/02, RCBND-02: carried CR88-WR-02/03/04 (guard first in every stage, write-once exclusive create, malformed capture as data); read_review, pinned_package_kind

**Wave 2** *(blocked on Wave 1 completion)*
- [x] 89-02-PLAN.md -- RCBND-01/02: carried CR88-IN-01/02/03, G2W-01/02, G2I-01/02; CONSOLE_WORKSPACE_NAME_INVALID (result codes 22->23)

**Wave 3** *(blocked on Wave 2 completion)*
- [x] 89-03-PLAN.md -- RCSRV-03, RCPREP-01, RCBND-04: pure demo6_console_pages (escaping, coded explanations, preparation screens, result and refusal pages); pin 69->70

**Wave 4** *(blocked on Wave 3 completion)*
- [x] 89-04-PLAN.md -- RCSRV-01/02/03, RCBND-01/04: demo6_console_server (loopback bind, Host check, token to cookie, security headers, silent log, main); adapter tops pin (R89-P1); pin 70->71

**Wave 5** *(blocked on Wave 4 completion)*
- [x] 89-05-PLAN.md -- RCSRV-01/03, RCPREP-01/02, RCBND-01: review routes, separate approve and start POSTs, launch-held result, handler journey; SC1 and v2.1 pin at phase end

**Gap closure** *(R89-C1, CR89-WR-01..06; plan-checker PASS, committed d6a6aeec84)*
- [x] 89-06-PLAN.md -- RCSRV-02/03, RCPREP-01/02: port-carrying cookie name, hand-written cookie parser, strict UTF-8 form, refusing Target route, every-route security headers, load-bearing type leg and kind guard; shard-6 1895->1904
Closed by hand 2026-12-17: 6 plans executed (89-01..05; gap plan 89-06 for CR89-WR-01..06 per R89-C1). 89-VERIFICATION.md passed 5/5 SC, 42/42 must-haves (0fae0224ab), re-verified passed 5/5 SC, 50/50 must-haves after the gap (1d42c077bf); rulings R89-C1..C3 (89-CHECKPOINT-CLOSE.md; R89-C2 accepts the 89-04 in-place closure fix, not a precedent). Carried to Phase 90 (R89-C3): CR89G-WR-01/02 (Origin or Sec-Fetch-Site check on every POST; T-89-81's rationale is wrong until Phase 90 corrects it) and CR89G-IN-01..05. Carried to Phase 91: the browser journey (D89-09), the governed suite (Q7) and the CR89-IN-13 shard-6 re-measure. CR89-IN-01..12 carried. Shard-6 1904, unsharded 10308.

### Phase 90: Inspection Screens
**Goal**: Run Status, Results, Control Detail and Export render from the store, the read model, the label and
citation helpers and the report, with the fixture-run label everywhere and a coded-refusal view instead of any
traceback (Q3).
**Depends on**: Phase 89
**Requirements**: RCVIEW-01, RCVIEW-02
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. Socketless handler tests render each inspection screen over a fixture run, and show the fixture-run label
     (RCVIEW-01).
  2. A planted refusal for each read-model and report refusal class renders the coded-refusal view (RCVIEW-01).
  3. Export returns the `render_report` Markdown with `claim_mismatches == []` and the results JSON, writing no file
     (RCVIEW-02).

**Plans**: 9 plans (planned 2026-12-17; research 1c0058df4f, rulings R90-P1/P2 + validation 4d5ac62b42, patterns b9fec33332, plans cc2e57f13d; R90-P1 unicodedata in the core with adapter tops unchanged and R90-P2 the exact read_consumption exemption are developer rulings; plan-checker round 1 2 blockers + 2 warnings fixed, round 2 PASS; 77 threat rows audited every-row)

Plans:
**Wave 1**
- [x] 90-01-PLAN.md -- RCVIEW-01: carried CR89G-WR-01/02 (same-origin signal on every POST, T-89-81 superseded; cookie cases); CR89G-IN-01/03 documented; shard-6 1904->1909

**Wave 2** *(blocked on Wave 1 completion)*
- [x] 90-02-PLAN.md -- RCVIEW-01: CR89-IN-01..04 (HEAD no body, 405 Allow, port 80 refused, coded bind failure); CR89G-IN-05 Target refusal links

**Wave 3** *(blocked on Wave 2 completion)*
- [x] 90-03-PLAN.md -- RCVIEW-01: D90-03 approver refuses Cc/Cf (R90-P1, unicodedata in the core; result codes 23->24)

**Wave 4** *(blocked on Wave 3 completion)*
- [x] 90-04-PLAN.md -- RCVIEW-01: CR89-IN-07..10 core records (concurrent approvals, linked files, write-once review, stored id check)

**Wave 5** *(blocked on Wave 4 completion)*
- [x] 90-05-PLAN.md -- RCVIEW-01/02: guarded core inspection reads, each demo5 refusal class coded (result codes 24->29)

**Wave 6** *(blocked on Wave 5 completion)*
- [x] 90-06-PLAN.md -- RCVIEW-01: control_detail citations (D90-09), review_run_id from the ledger (D90-06), R90-P2 exemption

**Wave 7** *(blocked on Wave 6 completion)*
- [x] 90-07-PLAN.md -- RCVIEW-01/02: new demo6_console_views (explanations, 4096-byte cap); pin 71->72

**Wave 8** *(blocked on Wave 7 completion)*
- [x] 90-08-PLAN.md -- RCVIEW-01: /runs index, Run Status, Results, Control Detail routes; SC2 class-to-test map

**Wave 9** *(blocked on Wave 8 completion)*
- [x] 90-09-PLAN.md -- RCVIEW-01/02: review run link, Start redirect, Export page + two downloads, report-only refusal; shard-6 ->1968

**Gap closure** *(R90-C1, CR90-WR-01..03; R90-C2 read through R90-C6, CR90G-WR-01)*
- [x] 90-10-PLAN.md -- RCVIEW-01/02: Export refuses a refusing results step, Run Status refuses a non-fixture run, a recorded approval wins (CR90-WR-01..03; plan 872f168785)
- [x] 90-11-PLAN.md -- RCVIEW-02: Export page withholds a refused report link and shows its code, results.json still offered, adapter only (CR90G-WR-01; plan 57927244f1)
Closed by hand 2026-12-18: 11 plans executed (90-01..09; gap plans 90-10 for CR90-WR-01..03 per R90-C1 and 90-11 for CR90G-WR-01 per R90-C2/R90-C6). 90-VERIFICATION.md human_needed 3/3 SC, 87/87 (ed081831a0), re-verified passed 3/3 SC, 103/103 after the gaps (c5290312fb); reviews e1d915d453, 9dee4fbbbd (90-REVIEW-GAPS.md), 5d07fdd748 (90-REVIEW-GAPS2.md, 0C/0W/2I); close rulings R90-C1..C6 (90-CHECKPOINT-CLOSE-RULINGS.md). Accepted and disclosed (R90-C3): CR90G-WR-02, including the runs-index residue of CR90-WR-02. Carried to Phase 91: CR90-IN-01..09 and CR90G-IN-01..03 (R90-C5), CR90G2-IN-01/02 (R90-C4), the browser journey (D89-09), the governed suite (Q7) and the shard-6 seconds re-measure. Shard-6 1974, unsharded 10378.

### Phase 91: Human Journey Checkpoint & End Suite
**Goal**: The developer walks the full browser journey at a blocking `checkpoint:human-verify`; then one governed
six-shard suite runs at a frozen commit against the v7.2 end-suite baseline (Q7, Q8).
**Depends on**: Phase 90
**Requirements**: RCEND-01, RCEND-02
**Success Criteria** (checkable by fixture test, code inspection, or written record):
  1. The checkpoint record holds the developer's verbatim ruling on the journey, accessibility and usability; no
     part is agent-authored or auto-approved, and a partial ruling closes only what it names (RCEND-01).
  2. Pre-registration is committed alone before the suite runs; classification shows no unregistered red against
     `FINDINGS 0`, FROZEN_R 3186ef00ca (RCEND-02).

**Plans**: 9 plans (91-01..07; gap plans 91-08, 91-09), one per wave

Plans:
- [x] 91-01-PLAN.md -- D91-11: seven carried Info fixes, R91-F01 (CR90G-IN-01 by negating the :1040 assertion)
- [x] 91-02-PLAN.md -- RCEND-01: journey packet and JCHECK with socketless rehearsal, committed alone (C91-K)
- [x] 91-03-PLAN.md -- RCEND-01: the developer's walk and three-question sitting (orchestrator-only); CLOSED 3/3
- [x] 91-04-PLAN.md -- RCEND-02: CHECK91 from CHECK86 bytes, re-pointed at the v7.2 baseline (C91C e1689213c8)
- [x] 91-05-PLAN.md -- RCEND-02: R91-P01, pre-registration committed alone as FROZEN1 641da05b57 (R91-P02 manifest fix)
- [x] 91-06-PLAN.md -- RCEND-02: the governed six-shard suite at FROZEN1 (orchestrator-only), run rulings R91-E01..E04, run record
- [x] 91-07-PLAN.md -- RCEND-02: node record 91-WREG-END.txt and committed classification FINDINGS 0 (C91-R 704ea25314)

**Gap closure** *(R91-W03/W04 Fail-fix; R91-E04)*
- [x] 91-08-PLAN.md -- RCEND-01: a browser form POST with `Origin: null` is decided by Sec-Fetch-Site (NULL_ORIGIN); re-walk Passed
- [x] 91-09-PLAN.md -- RCEND-02: CHECK91's reason_changed branch honours a single Accept run ruling (C91C c8816794d7, 163/163)
Closed by hand 2026-12-18: 9 plans executed (91-01..07; gap plans 91-08 per R91-W03/W04 and 91-09 per R91-E04). Checkpoint CLOSED 3/3 at walked commit d3507359ea (Journey and Accessibility Pass on the re-walk after 91-08, Usability Pass R91-W05). One pass at FROZEN1 641da05b57, every shard under 3600 s (shard-6 1954.26 s), no pass 2; run rulings R91-E01..E03 Accept, R91-E04 extend CHECK91; classification FINDINGS 0 (RULED 3, nodes 10408). 91-VERIFICATION.md passed 9/9 (3ca8ac93a6). Reviews 7a8cf31575 (91-REVIEW.md), 13b8f7b1cd (91-REVIEW-CHECK91.md), 0b7dd3130e (91-REVIEW-CHECK91-R2.md), Critical 0 each. Carried to the v8.0 close: CR91-WR-01/02, CR91-IN-01..05, CR91C-WR-01..03, CR91C-IN-01..05, CR91R-WR-01/02, CR91R-IN-01..05, CR90-IN-01..04, CR90-IN-07, CR90G2-IN-02, and the verifier's advisories (R91-E03 accepts a real crash-matrix regression; the 91-08 fix had no code review).

### Phase 92: Address Tech Debt: v8.0 Carried Findings
**Goal**: Each item the v8.0 milestone audit raised for a developer ruling (AUD80-1..6,
`.planning/v8.0-MILESTONE-AUDIT.md`) is fixed with a named test, carried, or accepted by a recorded developer
ruling, before the v8.0 close. Which items are fixed in this phase is set at `/gsd-discuss-phase 92`.
**Depends on**: Phase 91
**Requirements**: none mapped (tech debt; REQUIREMENTS.md unchanged)
**Success Criteria** (checkable by fixture test, code inspection, or written record): set at discuss-phase (92-CONTEXT.md D92-01..13) and the D92-06 sitting (92-SITTING-D92-06.md R92-S1..S4)

**Plans**: 8 plans (92-01..08), one per wave

Plans:
- [x] 92-01-PLAN.md -- D92-13 ruling record committed alone; D92-02 crash-matrix pin (R92-02) and regen POST_69_CHAIN admission (R92-S2)
- [x] 92-02-PLAN.md -- D92-01 refuse Cs (surrogate tests RED first); D92-04 held-result run-id test
- [x] 92-03-PLAN.md -- D92-09 RCKEY-02 Carried list pinned by test (read model unchanged)
- [x] 92-04-PLAN.md -- D92-06 test-only FIX items (CR91-IN-01/02, CR90G2-IN-02, CR90-IN-01 per R92-S3, CR90-IN-07, CR89G-IN-04)
- [x] 92-05-PLAN.md -- D92-06 src FIX items (5 comment-only, CR90-IN-03, CR89-IN-05/06 _ConsoleServer per R92-S4)
- [x] 92-06-PLAN.md -- D92-03 one scoped code-review round (orchestrator); a Critical gets a gap plan
- [x] 92-07-PLAN.md -- D92-12 touched shards at FROZEN92 vs FROZEN1 classification (orchestrator-only)
- [x] 92-08-PLAN.md -- D92-10/11 disposition table and named check (IDS 45 MISSING 0 EXTRA 0)
Closed by hand 2026-12-19: 8/8 plans, verified passed 12/12 (35c02781ff). Review 9238a9b46b Critical 0 (CR92-WR/IN carried under R86-STOP-01); touched shards 3/4/6 at FROZEN92 305ad58be9 FINDINGS 0 with run ruling R92-E01 "Accept" (c7aee2f5d1); disposition IDS 45 MISSING 0 EXTRA 0 (bd08838619).

## Progress

**Execution Order:**
Phases execute in numeric order: 9 → 10 → 11 → 12 → 13 → 14 → 15 → 16 → 17 → 18 → 19

| Phase | Milestone | Plans Complete | Status | Completed |
|-------|-----------|----------------|--------|-----------|
| 1. GitHub App Launcher | v1.0 | 6/6 | Complete | 2026-08-28 |
| 2. CTRL-039 Live Runtime & Frozen Binding | v1.0 | 6/6 | Complete | 2026-08-28 |
| 3. Real Evidence Acquisition | v1.0 | 8/8 | Complete | 2026-08-29 |
| 4. Run Orchestration | v1.0 | 9/9 | Complete | 2026-08-30 |
| 5. Fixture Test Suite & Static Verification | v1.0 | 17/17 | Complete | 2026-08-31 |
| 6. D8 Gate Closure | v1.0 | 7/7 | Complete | 2026-08-31 |
| 7. Stream Evidence Readers | v2.0 | 10/10 | Complete | 2026-09-02 |
| 8. Identity Preservation & Non-Substitution | v2.0 | 7/7 | Complete | 2026-09-02 |
| 9. Coverage Matrix & Portfolio Certification Gate | v2.0 | 7/7 | Complete | 2026-09-03 |
| 10. Envelope Boundary Agreement | v2.1 | 10/10 | Complete    | 2026-09-04 |
| 11. Controls That Actually Enforce | v2.1 | 8/8 | Complete    | 2026-09-05 |
| 12. Lint Enforcement | v2.1 | 18/18 | Complete    | 2026-09-06 |
| 13. Governance Coverage | v2.1 | 14/14 | Complete    | 2026-09-08 |
| 14. v1.0 Debt Triage | v2.1 | 14/14 | Complete    | 2026-09-09 |
| 15. Authority Resolution & Discovery | v3.0 | 32/32 | Complete | 2026-09-11 |
| 16. Control Support Matrix | v3.0 | 6/6 | Complete | 2026-09-11 |
| 17. Execution Path & External Target Reconciliation | v3.0 | 6/6 | Complete | 2026-09-12 |
| 18. AA4 Reuse & Runtime Gap Classification | v3.0 | 9/9 | Complete | 2026-09-13 |
| 19. Outputs, Tooling Guarantees & the Terminal Gate | v3.0 | 13/13 | Complete | 2026-09-15 |
| 20. Read-Only Reconciliation of origin/main | v4.0 | 16/16 | Complete | 2026-09-16 |
| 21. Contracts & the Contracts Review Gate | v4.0 | 11/11 | Complete | 2026-09-17 |
| 22. EMS Classification & Applicability Resolution | v4.0 | 12/12 | Complete | 2026-09-19 |
| 23. Supported-Control Profile & Its Approval Gate | v4.0 | 13/13 | Complete | 2026-09-20 |
| 24. Target Resolution & Fixture Acquisition | v4.0 | 8/8 | Complete | 2026-09-21 |
| 25. Deterministic Collectors & Evaluators | v4.0 | 3/3 | Complete | 2026-09-23 |
| 26. Assessment Package & Orchestration Entry Point | v4.0 | 14/14 | Complete | 2026-09-25 |
| 27. Certification & the Closing Review Gate | v4.0 | 21/21 | Complete | 2026-09-27 |
| 28. W1 Diagnosis & Blocking Ruling | v4.1 | 6/6 | Complete | 2026-09-28 |
| 29. Live Contracts (Schema Widening) | v4.1 | 4/4 | Complete | 2026-09-28 |
| 30. Live Transport, Proven Offline | v4.1 | 8/8 | Complete | 2026-09-30 |
| 31. One Run -- Go/No-Go Checkpoint & The Authorized Run | v4.1 | 6/6 | Complete | 2026-10-02 |
| 32. DEMO-1 Acceptance Certification | v4.1 | 11/11 | Complete | 2026-10-03 |
| 33. Governed Suite Runtime (Sharded Full Suite) | v5.0 | 3/3 | Complete | 2026-10-04 |
| 34. Per-Control Evidence Design, W1 Request & Blocking Design Ruling | v5.0 | 8/8 | Complete | 2026-10-05 |
| 35. Acquisition for the Four Classes | v5.0 | 12/12 | Complete | 2026-10-07 |
| 36. Collectors & Evaluators (21 Controls) | v5.0 | 19/19 | Complete | 2026-10-08 |
| 37. Fixture End-to-End Package | v5.0 | 10/10 | Complete | 2026-10-10 |
| 38. Closing Gate -- Run Request & Blocking Ruling | v5.0 | 11/11 | Complete | 2026-10-12 |
| 39. Address Tech Debt 33-38 | v5.0 | 12/12 | Complete | 2026-10-13 |
| 40. Six-Shard Governed Suite | v6.0 | 9/9 | Complete | 2026-10-17 |
| 41. Run Request Contract & Pure Lifecycle Core | v6.0 | 4/4 | Complete | 2026-10-18 |
| 42. Run Store & Persistent Lifecycle | v6.0 | 9/9 | Complete | 2026-10-19 |
| 43. Terminal Records & the Run Entry | v6.0 | 14/14 | Complete | 2026-10-24 |
| 44. Idempotency, Single Use, Resume & Crash Matrix | v6.0 | 24/24 | Complete | 2026-10-31 |
| 45. Live Entry on Recorded Responses & Closing Re-measurement | v6.0 | 9/9 | Complete | 2026-11-01 |
| 46. Closing Gate -- Review Packet & Blocking Ruling | v6.0 | 8/8 | Complete | 2026-11-03 |
| 47. Governance Records & Debt Closed by Record | v6.1 | 2/2 | Complete | 2026-11-04 |
| 48. Entry Seal Path | v6.1 | 4/4 | Complete | 2026-11-04 |
| 49. Contract, Store, Terminal & Retained Hardening | v6.1 | 6/6 | Complete | 2026-11-05 |
| 50. Test Governance, Expected Failures & Nyquist | v6.1 | 16/16 | Complete | 2026-11-07 |
| 51. Closing Gate -- Review Packet, Governed Suite & Blocking Ruling | v6.1 | 52/52 | Complete | 2026-11-16 |
| 52. Records -- Dispatch Rule, Metadata, Phase 50 Round 3 & Phase 48 Line | v6.2 | 3/3 | Complete | 2026-11-17 |
| 53. Code Debt -- Compare Default, Seal Checks, Comment & Expected Failures | v6.2 | 8/8 | Complete | 2026-11-17 |
| 54. Nyquist Validation of Phases 48-51 | v6.2 | 8/8 | Complete | 2026-11-18 |
| 55. Closing Gate -- Review Packet, Governed Suite & Blocking Ruling | v6.2 | 9/9 | Complete | 2026-11-19 |
| 56. Records -- Dispatch Rule, 55-07/08/09 SUMMARYs, ROADMAP Lines & Full-Sha Disclosure | v6.3 | 4/4 | Complete | 2026-11-19 |
| 57. Nyquist Validation of Phases 52, 53 & 55 | v6.3 | 10/10 | Complete | 2026-11-19 |
| 58. Re-verification of Phases 52, 53 & 55 to -R2 Files | v6.3 | 7/7 | Complete | 2026-11-20 |
| 59. Verify and Vendor -- EMS Verify Record, 2.0.3 Byte-Copy & Pin Record | v6.4 | 8/8 | Complete | 2026-11-21 |
| 60. Target Classification -- Schema & RiskMVP Eight-Fact Record | v6.4 | 13/13 | Complete | 2026-11-21 |
| 61. Decision Reader -- Consumption Rules & Decision View | v6.4 | 15/15 | Complete | 2026-11-22 |
| 62. Translation -- Dispatch Rule, ems_v2_run_records Builder & 2.0.3 Records File | v6.5 | 8/8 | Complete | 2026-11-23 |
| 63. Binding Switch -- Run Service Bound to 2.0.3, Profile Split & Not-Wired Gate | v6.5 | 10/10 | Complete | 2026-11-24 |
| 64. Outcomes -- Per-File Rulings on Changed Outputs & Full Governed Suite | v6.5 | 15/15 | Complete | 2026-11-25 |
| 64.1. Close Gap -- WBIND-01 Verify-Path Citation Binding (INSERTED) | v6.5 | 4/4 | Complete | 2026-11-25 |
| 65. Governance, Baseline & Carried Debt -- Dispatch Rule, FINISH_SEAL Stop, CR641-W1/W2 | v6.6 | 5/5 | Complete (gaps G1-G3 to 65.1) | 2026-11-26 |
| 65.1. Close Gap -- Regen Pin and CR65-W1/W2 (INSERTED) | v6.6 | 8/8 | Complete | 2026-11-27 |
| 66. The 15 Reds -- Diagnose, Fix or Re-baseline Per Test | v6.6 | 9/9 | Complete | 2026-11-28 |
| 67. Full 2.0.3 Re-pin -- Request, Profile & Ruled Outputs | v6.6 | 14/14 | Complete | 2026-12-01 |
| 68. Fetch Command & Offline End to End | v6.6 | 5/5 | Complete | 2026-12-02 |
| 69. Run Package, Final Suite & Gates -- Owner Approval and Go/No-Go | v6.6 | 16/16 | Complete | 2026-12-04 |
| 70. Governance & C8 Fixes -- Dispatch Rule, Fetch Cleanup, Amendment Base, Retained-Set Check | v6.7 | 4/4 | Complete | 2026-12-04 |
| 71. Carried Debt -- CR69-WR-02, CR69-IN-01..07, WR66/IN66/IN67/CR651 | v6.7 | 11/11 | Complete | 2026-12-04 |
| 72. Amended Package, Second-Run Refusal & Full Suite | v6.7 | 10/10 | Complete | 2026-12-05 |
| 73. Gates & Amendment -- Owner Approval, Wording, Append, Go/No-Go | v6.7 | 2/2 | Complete | 2026-12-06 |
| 74. The One Run & Records -- Developer Run, Consumption and Outcome | v6.7 | 3/3 | Complete | 2026-12-06 |
| 74.1. Workflow-Blob Selection -- Amend R68-04 for the Real RiskMVP Tree (INSERTED) | v6.7 | 1/1 | Complete | 2026-12-06 |
| 75. Disclosure & Semantics Gate | v7.0 | 4/4 | Complete | 2026-12-07 |
| 76. Results Contract -- Schema, Read Model & Labels | v7.0 | 10/10 | Complete | 2026-12-08 |
| 77. Markdown Report -- Citations, Limitations, Redaction, Determinism | v7.0 | 4/4 | Complete | 2026-12-08 |
| 78. The One Real Render | v7.0 | 3/3 | Complete | 2026-12-08 |
| 79. Baseline Suite & Shard Measurement | v7.1 | 3/3 | Complete | 2026-12-09 |
| 80. Disposition Sitting & Record-Only Retirement | v7.1 | 3/3 | Complete | 2026-12-09 |
| 81. demo5 Contract Hardening | v7.1 | 3/3 | Complete | 2026-12-09 |
| 82. Driver & Run-Service Test Hardening | v7.1 | 4/4 | Complete | 2026-12-10 |
| 83. End Suite & Disposition Closure | v7.1 | 11/11 | Complete | 2026-12-11 |
| 84. Records, Recurrence Check & Disposition Sitting | v7.2 | 6/6 | Complete | 2026-12-12 |
| 85. Suite Precheck & Code Fixes | v7.2 | 10/10 | Complete | 2026-12-13 |
| 86. End Suite & Disposition Closure | v7.2 | 20/20 | Complete | 2026-12-15 |
| 87. Read-Model Residue Keys | v8.0 | 2/2 | Complete | 2026-12-16 |
| 88. Console Core & Fixture-Only Boundary | v8.0 | 6/6 | Complete | 2026-12-17 |
| 89. Server & Preparation Screens | v8.0 | 6/6 | Complete | 2026-12-17 |
| 90. Inspection Screens | v8.0 | 11/11 | Complete | 2026-12-18 |
| 91. Human Journey Checkpoint & End Suite | v8.0 | 9/9 | Complete | 2026-12-18 |
| 92. Address Tech Debt: v8.0 Carried Findings | v8.0 | 8/8 | Complete | 2026-12-19 |

**v1.0 shipped:** 6 phases · 53 plans · 114 tasks · 33/33 requirements · suite 765 passed.
Tagged `v1.0` (as shipped) and `v1.0.1` (post-lane-wave, suite 778).

**v2.0 shipped:** 3 phases · 24 plans · 41 tasks · 14/14 requirements · suite 1184 passed, 0 failed,
0 skipped. Audit status `tech_debt` — all requirements met, no blockers, debt carried to the
maintenance milestone above. Tagged `v2.0`.

**v2.1 shipped:** 6 phases (10, 11, 12, 13, 13.1, 14) · 65 plans · 15/15 requirements verified ·
391 commits since `v2.0`. Threats registered: 658 across six phases, `threats_open: 0`. Audit
`passed` (`milestones/v2.1-MILESTONE-AUDIT.md`).

**v3.0 in progress:** 5 phases roadmapped (15–19) · 23/23 requirements mapped, 0 verified. Not yet
planned — run `/gsd:plan-phase 15` to begin.

**v4.0 in progress:** 8 phases roadmapped (20–27) · 38/38 requirements mapped, 0 verified. Not yet
planned — run `/gsd:plan-phase 20` to begin.

**v6.0 complete:** 7 phases (40–46) · 31/31 requirements ticked; Phase 46 closing gate performed by the developer
2026-11-03 (record committed alone at c89791251b).

## Standing Scope Constraint

Carried forward into every future milestone until a fresh human authorization changes it:

> No live run, live evidence acquisition, result persistence, GitHub App use against the target
> repository, workflow dispatch, push, merge, or binding activation is authorized. The one-run
> authorization `AA4-BLUTO-ONE-RUN-002` expired unused. Every success criterion must be checkable by
> fixture test, code inspection, or written record.

`AA4 executions = 0` at v1.0 close and unchanged at v2.0 close, restated from an unedited
authorization of record. v2.0 added no execution capability of any kind: its entire surface is
read-only, and the two Phase 9 decision modules carry a transitive import closure of exactly
`{__future__, typing}`. v2.1 adds no execution capability either — it is entirely fixes, tests, lint
configuration, and governance records; AA4 executions remain 0 by construction, not by restraint
alone.

## Standing Operational Hazard

Recorded at v2.0 close because v2.0's evidence base depends on it.

> The Ruby (`01954bdfa33b9413c1c279dd82eee15bc243d0ef`) and C++
> (`b51c050f639b1c8dfe9440296021b928f6f8aec6`) evidence commits are reachable from **no ref**. The
> detached HEAD of the sibling worktree `C:/temp/hayes-rb0-benchmark` is the only thing keeping both
> alive. Removing that worktree, or running `git gc` after it is gone, would make both commits
> gc-eligible and leave Phases 7, 8 and 9 with nothing to read for those two streams. AA4 carries no
> equivalent exposure (anchored by the `v1.0.1` tag). Measured and reported under D7-02; the
> question of creating anchor refs was put to the developer on 2026-09-02 and declined, so the
> exposure stands unrepaired by decision, not by oversight. The `v2.0` tag does **not** close it —
> it anchors this repository's HEAD, not the two sibling-worktree commits.

**v2.1 does not re-present this question.** D7-02 was declined and is terminal under D3-29/D4-15
semantics; Phase 9 shipped gates specifically against re-presenting a closed judgement, and this
milestone's phases must not weaken them. The hazard remains recorded here as a standing fact, not an
open question.

**SUPERSEDED 2026-09-07, recorded 2026-09-09.** The quoted block above and the paragraph immediately preceding this one are left exactly as written -- they were true when measured, and this milestone's own gates exist to stop closed judgements being quietly rewritten. They are no longer a current statement of the repository. Both evidence commits are now anchored by annotated tags created under a developer authorisation: `evidence/ruby-rb6g18-final-closure` -> `01954bdfa33b9413c1c279dd82eee15bc243d0ef` and `evidence/cpp3-roadmap-closeout` -> `b51c050f639b1c8dfe9440296021b928f6f8aec6`, both verified present this session. "Reachable from **no ref**" and "stands unrepaired by decision" are both false as of 2026-09-07.

**This is not v2.1 re-presenting the question, and the paragraph above is not thereby wrong.** The question was never re-put to the developer by any v2.1 phase. It was *volunteered* by the developer alongside their CERT-03 ruling on 2026-09-07 -- a new dated decision exercising the human judgement D7-02 explicitly reserved, not a re-litigation of the 2026-09-02 decline. D7-02's constraint on the reader layer is unchanged and still enforced; nothing in `src/` was modified; the layer still creates no refs. The seven tests that pinned the pre-authorisation world were updated to pin the new one, and the developer's own selection recorded that as "a stronger invariant than today's, not a weakened one": exactly these two authorised tags exist, any other ref or a missing tag turns the suite red. Full record, including the disclosed agent error that D7-02 was not surfaced before the authorisation was given: `.planning/phases/13.1-anchor-durability/13.1-D7-02-SUPERSESSION-RECORD.md`.
