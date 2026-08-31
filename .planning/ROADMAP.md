# Roadmap: Hayes Verify — AA4 D8 Implementation & Readiness (v1.0)

## Overview

This milestone builds the four approved static-only AA4 modules — a
dedicated GitHub App launcher, the CTRL-039 live runtime and frozen
binding, a real-evidence acquisition surface, and run orchestration
capable of sealing a complete blocked run — and closes them out with a
fixture test suite and a written D8 implementation review and corrected
readiness declaration. No phase in this roadmap executes a live run,
acquires live evidence, persists a result, performs an assessment, uses
the GitHub App against Bluto, dispatches a workflow, pushes, merges, or
activates a binding — the one-run authorization required for any of that
expired unused and does not exist. Every phase is verified offline: by
fixture tests, code inspection, and written review/readiness records.
The milestone ends at the D8 gate; the D9 one-run request package is
explicitly out of scope and is a future milestone's work.

**Granularity note:** No `.planning/config.json` was found in this
workspace, so standard granularity guidance (5-8 phases) is applied by
default. The six phases below were derived from the natural dependency
structure of the 33-requirement set as documented in
`.planning/REQUIREMENTS.md`, not fit to a target count.

**Requirement count note:** `.planning/REQUIREMENTS.md` originally stated
"31 total" in its Coverage section, but the v1 list it enumerates
(LAUNCH-01..06, RUNTIME-01..06, EVIDENCE-01..06, ORCH-01..06, TEST-01..04,
GATE-01..05) contains 33 discrete requirement IDs. All 33 enumerated
requirements are mapped to phases here, and the Coverage count in
REQUIREMENTS.md was corrected to 33 to match the enumerated list — rather
than dropping two requirements to hit an inaccurate stated total. No
requirement content changed.

## Phases

**Phase Numbering:**
- Integer phases (1, 2, 3): Planned milestone work
- Decimal phases (2.1, 2.2): Urgent insertions (marked with INSERTED)

This is milestone v1.0 with no prior GSD milestone, so phase numbering
starts at Phase 1.

- [x] **Phase 1: GitHub App Launcher** - Build a static, credential-safe, fail-closed launcher for App 4738698 / installation 157004879 — *5/5 criteria verified 2026-08-28; `threats_open: 0`*
- [x] **Phase 2: CTRL-039 Live Runtime & Frozen Binding** - Build the frozen target-tuple binding and the separately-identified live environment source, GET-only and reviewer-distinct — *5/5 criteria verified 2026-08-28 (re-verified after remediation); code review found 3 critical defects, all fixed with named non-vacuous gates; suite 246 → 310*
- [x] **Phase 3: Real Evidence Acquisition** - Build the single governed, provenance-stamping, fixture-only evidence surface that fails closed absent a live authorization — *4/4 criteria verified 2026-08-29 (verified after remediation); criterion 3's human code inspection performed and ruled 2026-08-29, all four inspection points closed; code review found 3 critical defects, all fixed with regression tests demonstrated failing pre-fix; WR-01/02/03 and IN-01 deliberately left open; suite 312 → 421*
- [x] **Phase 4: Run Orchestration** - Build orchestration that seals a complete, schema-conformant EXECUTION_BLOCKED run with full audit trail — *5/5 criteria verified 2026-08-30; code review found 6 critical defects (2 permissive-outcome fail-closed violations, a self-disabling checkpoint gate), all fixed with regression tests demonstrated failing pre-fix; D4-15's blocking human scope ruling NOT PERFORMED — recorded as absent, deferred to Phase 6 GATE-02; 12 warnings left open, of which WR-06 is a T-4-19 citation gap (cited reach control never fires); ORCH-01/06 were marked complete before the module existed — traceability accurate today; suite 421 → 554*
- [x] **Phase 5: Fixture Test Suite & Static Verification** - Prove all four modules' fail-closed paths offline under the project's existing pytest/ruff configuration - *4/4 criteria verified 2026-08-31 after three gap-closure rounds (17 plans); round 3 (05-12..05-17) closed CR-G01/02/03 and WR-G01..G14; verifier independently re-ran the suite, ruff, and every reverse-control rather than trusting SUMMARY claims; WR-G03's binding-shape widening changed no live coverage (113 crediting locations before and after) and is prospective hardening, not a live-gap fix; `named_but_not_driven` floor pinned at 0 as accepted limitation T-5-197; D5-13's blocking human ruling NOT PERFORMED — deferred to Phase 6 GATE-02 by developer commit 04d2d2b; suite 554 → 711*
- [x] **Phase 6: D8 Gate Closure** - Deliver the implementation review and corrected readiness record that closes the D8 gate — *5/5 criteria verified 2026-08-31; verifier re-ran all ten gates the review cites, all four pin attestations, and the suite four times under both run modes rather than quoting SUMMARY claims; 0 gaps, 0 blockers, 9 negative controls confirmed; criterion 2 carries two residuals disclosed by the record itself (entailment-only no-promotion proof for the launcher and runtime modules, and D4-15's unruled scope judgement on the one write capability); D4-15 and D5-13 both re-presented and independently declined at GATE-02 — terminal, not pending; two warnings recorded, W-1 a load-conditional skip of Phase 2's CR-03 gate (observed 1 run in 4) and W-2 a provenance misstatement in 06-07-SUMMARY § Step 5, flagged not repaired* (completed 2026-08-31)

## Phase Details

### Phase 1: GitHub App Launcher
**Goal**: Operator can construct a GitHub App client binding for App `4738698` / installation `157004879` that never exposes private-key material, refuses to proceed on any permission/scope shortfall, makes no network call in static mode, and emits a named governed BLOCKED state on any credential provisioning failure (including DPAPI `0x8009000B`) instead of an unauthenticated fallback.
**Depends on**: Nothing (first foundation phase)
**Requirements**: LAUNCH-01, LAUNCH-02, LAUNCH-03, LAUNCH-04, LAUNCH-05, LAUNCH-06
**Success Criteria** (what must be TRUE):
  1. A fixture-driven test proves client construction binds to App `4738698` / installation `157004879` with no private-key bytes present in the call, its logs, or the repository.
  2. A fixture test proves credential resolution goes only through the (mocked) secure-edit helper path and that no code path logs, echoes, or persists the secret value.
  3. A fixture test proves the launcher emits a governed BLOCKED result — not a silent default — when the declared permission set (`metadata`, `contents`, `actions`, `administration`, `security_events`) is under-granted, or when installation scope is not selected-repository-limited to `REPO-001`.
  4. Code inspection and a fixture test together confirm zero network calls and zero token issuance occur when the launcher runs in static mode.
  5. A fixture test proves credential provisioning failure (including a simulated DPAPI `0x8009000B`) produces a named governed BLOCKED reason rather than an unauthenticated client fallback.
**Plans**: 6 plans

Plans:
- [x] 01-01-PLAN.md — Purity substrate: eight violator/control fixtures plus the AST import-closure analyser, its repository-root origin guard, and its three non-vacuity proofs
- [x] 01-02-PLAN.md — Shared AA4 governed-result envelope schema and its conformance test with six malformation controls
- [x] 01-03-PLAN.md — The launcher module: frozen constants, Protocol seams, thirteen-code reason vocabulary, four checks, governed envelope
- [x] 01-04-PLAN.md — Behavioural fixture suite covering every LAUNCH governed-stop path with its specific reason code
- [x] 01-05-PLAN.md — Launcher structural purity assertions, repository key-material sweep, and the two-sentinel secret canary
- [x] 01-06-PLAN.md — Phase gate: full suite, scoped lint, preservation attestation, and the human code inspection criterion 4 requires

### Phase 2: CTRL-039 Live Runtime & Frozen Binding
**Goal**: Operator can produce a frozen local binding object for the immutable AA4 target tuple, reconstructed from committed Git objects, and a live environment source for CTRL-039 that stays separately identified from that binding — with governed stops on revision mismatch, non-GET requests, and reviewer/operator identity collision.
**Depends on**: Nothing (second foundation phase, independent of Phase 1)
**Requirements**: RUNTIME-01, RUNTIME-02, RUNTIME-03, RUNTIME-04, RUNTIME-05, RUNTIME-06
**Success Criteria** (what must be TRUE):
  1. A fixture test proves the frozen binding object captures exactly the target tuple (`REPO-001`, `OscarMackJr/bluto`, `7d3e12a2f7804041efd2840268f4d3d46f4266f9`, `CONTROLLED_NON_PRODUCTION`) reconstructed from local Git objects rather than accepted from a narrative document or caller parameter.
  2. Code inspection and a fixture test confirm the live environment source and the frozen binding object are distinct constructs that are never conflated (no shared mutable state, no silent substitution of one for the other).
  3. A fixture test proves the runtime emits a governed stop naming the mismatch when a reconstructed/supplied revision differs from the frozen binding.
  4. A fixture test proves the runtime rejects a non-GET evidence request within the collector's GET-only constraint.
  5. A fixture test proves the runtime blocks with a named reason when the CTRL-039 reviewer identity (`jo2082`) and the operator identity resolve to the same value.
**Plans**: 6 plans

Plans:
**Wave 1**
- [x] 02-01-PLAN.md — Data substrate: widen the shared envelope check enum, and author plus commit the frozen binding artifact with its shape-only schema and conformance test
- [x] 02-02-PLAN.md — The single impure module: read-only git verb allowlist refusing ten mutating verbs before subprocess.run, and the seven-key GitObjectProvider snapshot contract

**Wave 2** *(blocked on Wave 1 completion)*
- [x] 02-03-PLAN.md — The pure runtime module: fifteen-code reason vocabulary, three injected seams, three field-disjoint frozen types, four checks, governed envelope

**Wave 3** *(blocked on Wave 2 completion)*
- [x] 02-04-PLAN.md — Behavioural fixture suite for RUNTIME-01..06 and D2-03, with the phase single pinning test and a passing control beside every governed stop

**Wave 4** *(blocked on Wave 3 completion)*
- [x] 02-05-PLAN.md — Structural gates: runtime import-closure purity, the target-literal gate, phase-wide literal confinement by AST span, and the Phase 2 file/key-material sweep

**Wave 5** *(blocked on Wave 4 completion)*
- [x] 02-06-PLAN.md — Phase gate: full suite, scoped lint, preservation attestation, mitigation-enforcement audit, and the blocking human code inspection criterion 2 requires

### Phase 3: Real Evidence Acquisition
**Goal**: Operator can exercise a single governed evidence-acquisition surface — static/fixture-only — that stamps provenance on every record, validates against the existing contracts layer, never promotes evidence into the EMS authoritative set, and returns a governed BLOCKED result (never an inferred PASS/FAIL) whenever an active, unexpired, attributable one-run authorization is absent.
**Depends on**: Phase 1 (launcher-bound client construction), Phase 2 (frozen binding and GET-only runtime)
**Requirements**: EVIDENCE-01, EVIDENCE-02, EVIDENCE-03, EVIDENCE-04, EVIDENCE-05, EVIDENCE-06
**Success Criteria** (what must be TRUE):
  1. A fixture test proves every evidence record returned by the surface carries a provenance stamp and validates against the existing contracts-layer schema.
  2. A fixture test proves the surface returns a governed BLOCKED result — never PASS or FAIL — for both the "no authorization present" case and the "authorization expired" case (the real-world current state, since `AA4-BLUTO-ONE-RUN-002` expired unused).
  3. Code inspection confirms the module contains no call path that promotes evidence into the EMS authoritative set, per the `AUTHORITY.md` boundary.
  4. A fixture test proves the surface produces evidence only from local fixtures in static mode and makes zero network calls.
**Plans**: 8 plans

Plans:
**Wave 1**
- [x] 03-01-PLAN.md — Data substrate: widen the shared envelope check enum from eight values to thirteen before any module emits a record, and measure the suite baseline the phase must hold
- [x] 03-02-PLAN.md — Give `AA4-BLUTO-ONE-RUN-002` a structured, committed, schema-pinned existence with six synthetic authorization fixtures, converting the D3-07 ruling into a named enforcing check
- [x] 03-03-PLAN.md — The contracts validator: a loader over the frozen schemas rather than a parallel schema of its own, with the frozen-bundle path-containment guard

**Wave 2** *(blocked on Wave 1 completion)*
- [x] 03-04-PLAN.md — The one deliberately-impure module: fixture reads, clock, digests, and contracts-shaped provenance, all exposed through zero-argument callables returning already-read data

**Wave 3** *(blocked on Wave 2 completion)*
- [x] 03-05-PLAN.md — The pure decision module: holds no capability, reached only through four injected zero-argument seams, never raises, returns exactly one governed envelope

**Wave 4** *(blocked on Wave 3 completion)*
- [x] 03-06-PLAN.md — Behavioural suite: one dedicated test per governed stop asserting its own reason code, the EVIDENCE-01/04 record properties, and the envelope structure pins

**Wave 5** *(blocked on Wave 4 completion)*
- [x] 03-07-PLAN.md — Structural gates: B-1 no-promotion, F-1 import closure, F-2 network-capable confinement, F-3 fixture-only sourcing, analyser-identity pin, tree-derived file surface, key-material sweep

**Wave 6** *(blocked on Wave 5 completion)*
- [x] 03-08-PLAN.md — Phase gate: full suite under the bound interpreter, preservation attestation, the twenty-one-gate mitigation-enforcement audit, and the blocking human code inspection criterion 3 requires — *All three tasks complete (406 passed, 0 failed); Task 3's checkpoint genuinely ruled by the developer on 2026-08-29, all four inspection points closed, no code changed*

### Phase 4: Run Orchestration
**Goal**: Operator can seal a complete, schema-conformant `EXECUTION_BLOCKED` run record — with coverage/execution state kept distinct from assessment result status, authorization metadata (id, window, consumed flag) attached, no aggregate PASS ever hiding an `UNRESOLVED` or `EXECUTION_BLOCKED` underlying result, expired-authorization reuse refused by name, and an auditable trail left at every gate stop.
**Depends on**: Phase 3 (evidence surface's governed BLOCKED results feed orchestration)
**Requirements**: ORCH-01, ORCH-02, ORCH-03, ORCH-04, ORCH-05, ORCH-06
**Success Criteria** (what must be TRUE):
  1. A fixture test proves orchestration seals a complete `EXECUTION_BLOCKED` run as a schema-conformant persisted record rather than failing to persist.
  2. A fixture test/schema check proves the sealed record's coverage/execution-state field is kept structurally distinct from its assessment-result-status field.
  3. A fixture test proves the sealed record carries the authorization identifier, its validity window, and a consumed flag.
  4. A fixture test proves orchestration never emits an aggregate PASS when any required underlying result is `UNRESOLVED` or `EXECUTION_BLOCKED`.
  5. A fixture test proves orchestration refuses to reuse the expired `AA4-BLUTO-ONE-RUN-002` authorization (naming expiry as the block reason), and that every gate-stop scenario in the module leaves an auditable trail naming the gate and the unmet prerequisite.
**Plans**: 9 plans

Plans:
**Wave 1**
- [x] 04-01-PLAN.md — Data substrate: widen the shared envelope check enum from thirteen values to eighteen before any module emits a record, rewriting the pre-existing exactly-thirteen equality test in the same commit, and measure the suite baseline the phase must hold
- [x] 04-02-PLAN.md — The sealed run record's own schema, `additionalProperties: false` at its own root, with disjoint execution/result enums, a `PASS`-free aggregation enum, and a rejection control behind every load-bearing constraint
- [x] 04-03-PLAN.md — Fixture substrate: six upstream governed-envelope fixtures generated by running the three real modules, the synthetic consumed authorization the committed 002 record cannot express, and the extension of the direction-two reserved-prefix sweep in the same commit

**Wave 2** *(blocked on Wave 1 completion)*
- [x] 04-04-PLAN.md — The one deliberately-impure module: the write capability behind a path-containment guard rooted at `evidence/aa4_runs/`, the never-raising sealed-record validator, the single deterministic serializer, and three zero-argument sources

**Wave 3** *(blocked on Wave 2 completion)*
- [x] 04-05-PLAN.md — The pure decision module: twenty-nine `ORCH_` codes in three precedence groups, six injected seams none of which accepts a path, a genuinely `PASS`-capable aggregation refused at sealing, and a five-gate trail

**Wave 4** *(blocked on Wave 3 completion)*
- [x] 04-06-PLAN.md — Behavioural suite part one (ORCH-01/02/03): persistence proved by bytes on disk, the field-disjoint state guards, the committed authorization's metadata surviving sealing, and the one golden sealed record byte-compared

**Wave 5** *(blocked on Wave 4 completion)*
- [x] 04-07-PLAN.md — Behavioural suite part two (ORCH-04/05/06): the `PASS` positive control asserted before any suppression, the nine-case suppression matrix, the tier-completeness proof, expiry and already-consumed named distinctly, and the always-complete gate trail

**Wave 6** *(blocked on Wave 5 completion)*
- [x] 04-08-PLAN.md — Structural gates: F-1 import closure with its one sanctioned first-party import, F-2 network-capable confinement, the sole-writer sweep, B-1 no-promotion, the tree-derived file surface, the reserved-prefix coverage, the key-material sweep, and the threat-model gate-name existence check

**Wave 7** *(blocked on Wave 6 completion)*
- [x] 04-09-PLAN.md — Phase gate: full suite under the bound interpreter, evidence-root attestation, preservation attestation, the mitigation-enforcement audit, the validation map, and D4-15's blocking human ruling on the two capabilities this phase introduces — *not performed as of plan time*

### Phase 5: Fixture Test Suite & Static Verification
**Goal**: The complete fixture-driven test suite for all four AA4 modules runs offline, with no network access, under the project's existing pytest/ruff configuration — proving every fail-closed/governed-stop path identified in Phases 1-4, not only the success path, and containing no real credentials, tokens, or private-key material anywhere.
**Depends on**: Phase 1, Phase 2, Phase 3, Phase 4 (this phase verifies suite-wide invariants that only hold once all four modules and their per-module tests exist)
**Requirements**: TEST-01, TEST-02, TEST-03, TEST-04
**Success Criteria** (what must be TRUE):
  1. Running the project's test command executes fixture suites for all four AA4 modules and they pass fully offline, with no unmocked network call attempted by any test.
  2. Inspection of the suite confirms each governed-stop/fail-closed condition named in Phases 1-4's success criteria (launcher permission/scope refusal, DPAPI failure, runtime mismatch/non-GET/reviewer-collision, evidence authorization-absent/expired, orchestration expired-reuse and gate-stop trail) has at least one dedicated test — not only a success-path test.
  3. A repository-wide search of the test fixtures confirms zero real credentials, tokens, or private-key material appear anywhere in them.
  4. `ruff check` passes clean on all four modules and their test suites under the project's existing configuration, and the suite runs under the project's existing pytest configuration without modification.
**Plans**: 17 plans (6 shipped, 5 gap-closure from 05-REVIEW.md, 6 gap-closure from 05-REVIEW-GAP.md)

Plans:
- [x] 05-01-PLAN.md — Offline proof: the `-p`-loaded socket-block plugin, the mandatory always-running control proving it fires, and the suite-wide import-confinement gate bounding the subprocess channel, with each mechanism's limit asserted rather than merely written (TEST-01)
- [x] 05-02-PLAN.md — The behaviour-coupled coverage analyser: vocabularies derived from the four module objects, the assert/parametrize naming rule across all three AST node forms, the one-level entry-point call rule, and its own tests against both real in-tree cases (TEST-02)
- [x] 05-03-PLAN.md — The governed-stop coverage gate, built first and **observed failing** against a real gap with the red set recorded verbatim, then closed by dedicated tests in a new Phase-5-owned file; ends green (TEST-02)
- [x] 05-04-PLAN.md — The lint gate, **observed failing** on the real SIM103 in shipped code, then closed by one scoped documented `# noqa`; the derived four-pattern lint surface, the config-unmodified gate, and the extended `git diff --quiet` pin (TEST-04)
- [x] 05-05-PLAN.md — The repository-wide shape-tightened credential sweep with its re-derived pinned exclusions and mandatory real-shaped-key control, plus the Phase-5-scoped copy of the checkpoint-record gate (TEST-03)
- [x] 05-06-PLAN.md — The committed structural map with its golden byte comparison, the mitigation-enforcement audit across all six plans, the phase gate, and D5-13's blocking human ruling on the vocabulary residual — *not performed as of plan time* (TEST-01..04)

- [x] 05-07-PLAN.md — **Gap closure (CR-01, WR-01, WR-02, WR-08, WR-12).** The coverage analyser's two predicates connected: naming a code now requires the assert to be data-dependent on a value the entry-point drive produced. Observes the red set the tightening exposes, records it verbatim, closes it, and regenerates the governance map (TEST-02)
- [x] 05-08-PLAN.md — **Gap closure (CR-03, WR-07).** The credential sweep widened to bare PKCS#8 keys and all five GitHub token prefixes including `ghu_`, with controls parametrized over every prefix and key type, and silent skips made visible (TEST-03)
- [x] 05-09-PLAN.md — **Gap closure (WR-03, WR-04, WR-05, WR-06).** The netblock made idempotent and exactly-restoring, its stated scope matched to its patches, dynamic `importlib`/`__import__` reaches detected, and the offline claim test made to fail when a limits sentence is deleted (TEST-01)
- [x] 05-10-PLAN.md — **Gap closure (WR-09, WR-10, WR-11, WR-12).** Exclusion reasons derived from each entry's real phase, the volatility predicate extended to values, the golden diff made diagnosable, and the committed map regenerated against the settled tree (TEST-02, TEST-03)
- [x] 05-11-PLAN.md — **Gap closure (CR-02, CR-04).** The suppression gate widened to every directive form ruff honours and to the whole 47-file lint surface, ruff's configuration pinned, both phase-added suppressions recorded, and the false BLE001 measurement corrected (TEST-04)

- [x] 05-12-PLAN.md — **Gap closure round 3 (CR-G03, WR-G12, WR-G13, WR-G14).** The nested-install guard anchored on the interpreter so it holds across the two module identities `-p` creates, the `_ABSENT` branch made provable in both run modes, the netblock's target count derived rather than written, the pinned offline claim narrowed to what the block covers, and transitive network capability derived from the sanctioned set to a fixpoint (TEST-01)
- [x] 05-13-PLAN.md — **Gap closure round 3 (CR-G02, WR-G06, WR-G07).** The suppression scanner widened to the flake8-compatibility blanket forms, rule codes matched as code tokens rather than slurped spans, the scan scoped to comment tokens so a quoted directive is not scored, and each rationale checked on its own carrier line (TEST-04)
- [x] 05-14-PLAN.md — **Gap closure round 3 (WR-G08, WR-G09).** The key-material pattern widened along three independent axes with a control on each, git output decoded round-trippably so a non-UTF-8 path name cannot exclude itself, and the read accounting made an equality rather than a nine-tenths floor (TEST-03)
- [x] 05-15-PLAN.md — **Gap closure round 3 (CR-G01, WR-G01, WR-G02, WR-G04).** The connectedness and polarity rules applied on the `parametrize` path that carried 17% of the vocabulary with neither, connectedness narrowed to one comparison, the inert parameter term deleted; observes the red set the tightening exposes, records it verbatim, closes it by driving rather than loosening, and regenerates the governance map (TEST-02)
- [x] 05-16-PLAN.md — **Gap closure round 3 (WR-G03, WR-G05).** Walrus, `for`-target and `with ... as` bindings seeded into the connectedness set with the remaining bound written down, and the diagnostic-bucket gate given a claim that can fail independently of its sibling (TEST-02)
- [x] 05-17-PLAN.md — **Gap closure round 3 (WR-G10, WR-G11).** The volatile-value predicate widened to the offset and space-separated timestamp forms and one continuous hex range, and the golden-diff diagnostic's sentinel path made an explicit controlled branch (TEST-02, TEST-03)

**Wave structure:** W1 = 05-01, 05-02 (parallel, no file overlap) · W2 = 05-03 · W3 = 05-04 ·
W4 = 05-05 · W5 = 05-06 (`autonomous: false`).

**Gap-closure wave structure** (`/gsd:execute-phase 05 --gaps-only`): W1 = 05-07 · W2 = 05-08, 05-09
(parallel, no file overlap) · W3 = 05-10 · W4 = 05-11. All five are `autonomous: true`. The
serialization beyond file overlap is deliberate: every plan's `verify` runs the full suite (D3-30),
and the committed governance map is derived from values 05-07/05-08/05-09 change, so 05-10
regenerates it once against a settled tree and 05-11 pins the repository-wide suppression set last,
after every other plan has landed its final text.

**Gap-closure round 3 wave structure** (`/gsd:execute-phase 05 --gaps-only`): W1 = 05-12, 05-13,
05-14 (parallel, no `files_modified` overlap) · W2 = 05-15 · W3 = 05-16 · W4 = 05-17. All six are
`autonomous: true`. The serialization beyond file overlap is deliberate: 05-15 regenerates the
committed governance map after the wave-1 plans settle its inputs, 05-16 edits the same analyser
files 05-15 rewrites, and 05-17's volatility widening must run against the map 05-16 leaves behind.

**Why a third round, and again not from a VERIFICATION.md.** The suite was green at 672 passed when
`05-REVIEW-GAP.md` was written, so a verifier run would again have recorded `status: passed`. The
re-review confirmed all four round-2 blockers genuinely closed — each with a control that fails on
revert, checked by execution rather than taken on trust — and then found three more of the same
class, plus 14 warnings. The recurring shape is unchanged: a gate that passes while proving less
than its name and docstring claim. Round 3 covers all 17 findings; nothing is deferred silently, and
the two limits carried forward (flow insensitivity in the analyser's connectedness seed, and
`defaced`-class hex false positives in the volatility predicate) are dispositioned `accept` with an
executable consequence — a docstring bound enforced by a named grep criterion.

**Why gap closure, and why not from a VERIFICATION.md.** The full suite was green at 623 passed when
`05-REVIEW.md` was written, so a verifier run would very likely have recorded `status: passed` and
laundered defects that had already been measured. The review found 16 (4 BLOCKER, 12 WARNING), and
every blocker was independently reproduced against the live tree before planning. All four are the
same shape — a gate whose narrative claims more than its assertions enforce, the WR-04 / T-1-19
pattern `CLAUDE.md` names as this repository's recurring failure — this time appearing *inside* the
machinery Phase 5 built to close it. The sharpest instance: one vocabulary-shape tautology test was
crediting all 15 `LAUNCH_` codes, 20% of the 75-code gate.

**Two criteria start red, by design (D5-14).** Criterion 4 fails today on a real `ruff` SIM103 error
at `src/hayes_verify/aa4_real_evidence.py:289`, and criterion 2 fails on at least nine unasserted
`ORCH_` reason codes. Each designed-to-start-red gate and the work that closes it live in the *same*
plan: the gate is built and recorded failing first, later tasks in that plan close the gap, and the
plan's final `verify` is all-green. The observed red set is the non-vacuity proof. No `xfail`.

**Rationale for a dedicated test phase (not distributed into Phases 1-4):**
TEST-01 through TEST-04 describe suite-wide invariants that span all four
modules collectively ("each of the four modules has a fixture test
suite," "the suite runs under the project's existing pytest and ruff
configuration") rather than a property of any single module. Each build
phase (1-4) still writes and passes its own module's fixture tests as
part of delivering working fail-closed code — that discipline is
built into each phase's own success criteria above, which are only
checkable via fixture tests. Phase 5 is the point at which the complete,
cross-module suite is verified as a whole: offline execution across all
four modules together, deliberate coverage of every governed-stop path
(not just per-module happy paths), a repository-wide credential-absence
sweep, and a clean `ruff` pass under the existing project configuration.
Because a requirement can map to exactly one phase, and these four
requirements are inherently suite-wide rather than per-module, a
dedicated phase is the more honest home for them than forcing each into
one arbitrarily chosen build phase.

### Phase 6: D8 Gate Closure
**Goal**: A written implementation review and corrected readiness declaration close the D8 gate — confirming all four modules stay within the approved static-only scope, marking each prior D8 gap closed or explicitly still open, restating the authorization ledger unchanged, and identifying exactly what a future one-run request would require without requesting or issuing it.
**Depends on**: Phase 5 (review and readiness require the fully verified module set and test suite)
**Requirements**: GATE-01, GATE-02, GATE-03, GATE-04, GATE-05
**Success Criteria** (what must be TRUE):
  1. Reviewer can read a single implementation review record covering all four modules against the approved static-only scope.
  2. The implementation review record explicitly confirms no module exceeds the approved static-only scope (no live network calls, no persistence beyond sealed-blocked records, no evidence promotion into the EMS authoritative set).
  3. A corrected readiness declaration exists that marks each prior D8 gap (dedicated launcher, CTRL-039 dual-source binding, GET-only evidence, blocked-run sealing) as closed or explicitly still open.
  4. The D8 closure record restates the authorization ledger unchanged: AA4 executions = 0, `AA4-BLUTO-ONE-RUN-002` = expired and unused.
  5. The D8 closure record identifies exactly what a subsequent one-run request would require, without requesting or issuing that authorization.
**Plans**: 7 plans

Plans:
**Wave 1**
- [x] 06-01-PLAN.md — The D8 closure record's JSON Schema and the generator: derived module import closures, derived authorization fields, derived prior-checkpoint states, and the human judgements pinned as source literals (GATE-02, GATE-03, GATE-04)

**Wave 2** *(blocked on Wave 1 completion)*
- [x] 06-02-PLAN.md — The committed artifact and every gate that keeps it honest: golden byte comparison with a first-diverging-line diagnostic, the four GATE-03 structural properties, the GATE-04 pin-versus-frozen-note divergence gate, and the volatility guard — each with its negative control (GATE-03, GATE-04)

**Wave 3** *(blocked on Wave 2 completion)*
- [x] 06-03-PLAN.md — The implementation review record under `docs/`: per-module scope confirmation citing a named gate for every claim, the entailed-but-not-directly-tested residual for the two modules where it is true, the untidied verification history, and the D6-07 eight-conditions determination (GATE-01, GATE-02)
- [x] 06-04-PLAN.md — The corrected readiness declaration under `docs/`: four gap dispositions with evidence and residuals, the three-versus-four gap-list mapping, the ledger restated from an unedited authorization of record, both source conflicts recorded unresolved, and the future-request prerequisites with per-item status and an explicit non-goals section (GATE-03, GATE-04, GATE-05)

**Wave 4** *(blocked on Wave 3 completion)*
- [x] 06-05-PLAN.md — The records gate: section presence and non-emptiness over both records, citation integrity resolving every cited test by AST, transcription-drift detection against the pinned artifact, personal-identifier absence, and GATE-05's absence and prerequisite assertions — each with a control (GATE-01, GATE-02, GATE-05)
- [x] 06-06-PLAN.md — The two four-state checkpoint classifiers, separately scoped with distinct ruling headings and a newly created heading-distinctness check, plus the two prepared explicitly non-binding recommendations (GATE-02)

**Wave 5** *(blocked on Wave 4 completion)*
- [x] 06-07-PLAN.md — Phase gate: D4-15 and D5-13 re-presented separately at GATE-02 on 2026-08-31 and both independently declined by the developer ("Decline to rule now"), recorded as `RULING NOT PERFORMED` under each own exact heading; then the eleven-step gate — full suite (749 passed, 0 failed, 0 skipped), offline equality, prior-phase surface clearance, pin attestations, preservation attestation, and post-SUMMARY re-verification — all green (GATE-01..05)

**Wave structure:** W1 = 06-01 · W2 = 06-02 · W3 = 06-03, 06-04 (parallel, no `files_modified`
overlap) · W4 = 06-05, 06-06 (parallel, no overlap) · W5 = 06-07 (`autonomous: false`). Only
06-07 is non-autonomous; it carries both blocking human gates.

**Two structural constraints the plans encode.** First, every new `tests/*.py` file this phase adds
carries a `d8_closure` prefix rather than `aa4_`: `tests/test_aa4_suite_lint.py::_derive_aa4_lint_surface`
and `tests/aa4_suite_coverage_analyser.py::derive_test_surface` glob on the bare prefix with no phase
scoping, so an `aa4_`-named file would be swept into Phase 5's already-committed golden artifact and
turn a *closed* phase red, surfacing as "Phase 5 broke" far from its cause. Second, only
`06-07-PLAN.md` contains the checkpoint task marker string, so the two classifiers' plan globs
resolve to exactly the one plan that carries the blocking gates.

**The phase completes whether or not either ruling is given.** Per D3-29/D4-15/D6-06's completion
semantics, `RULING NOT PERFORMED` with a reason is a terminal, permissible outcome; GATE-03 then
continues to carry the blocked-run-sealing gap as `explicitly still open`. The plans treat the
not-performed case as the expected path, not the exception — the alternative is pressure toward the
fabricated approval Phase 1 already produced once.

## Progress

**Execution Order:**
Phases execute in numeric order: 1 → 2 → 3 → 4 → 5 → 6

| Phase | Plans Complete | Status | Completed |
|-------|-----------------|--------|-----------|
| 1. GitHub App Launcher | 6/6 | Complete | 2026-08-28 |
| 2. CTRL-039 Live Runtime & Frozen Binding | 6/6 | Complete | 2026-08-28 |
| 3. Real Evidence Acquisition | 8/8 | Complete | 2026-08-29 |
| 4. Run Orchestration | 9/9 | Complete | 2026-08-30 |
| 5. Fixture Test Suite & Static Verification | 17/17 | Complete | 2026-08-31 |
| 6. D8 Gate Closure | 7/7 | Complete   | 2026-08-31 |
