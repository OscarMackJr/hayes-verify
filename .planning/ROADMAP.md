# Roadmap: Hayes Verify — AA4 Controlled Live-Repository Assessment

## Milestones

- ✅ **v1.0 — AA4 D8 Implementation & Readiness** — Phases 1–6 (shipped 2026-09-01)
- 🔨 **v2.0 — Portfolio Convergence** — Phases 7–9 (started 2026-09-01)

Full detail: [`milestones/v1.0-ROADMAP.md`](./milestones/v1.0-ROADMAP.md) ·
Requirements: [`milestones/v1.0-REQUIREMENTS.md`](./milestones/v1.0-REQUIREMENTS.md) ·
Audit: [`milestones/v1.0-MILESTONE-AUDIT.md`](./milestones/v1.0-MILESTONE-AUDIT.md)
Current requirements: [`REQUIREMENTS.md`](./REQUIREMENTS.md)

## Phases

### 🔨 v2.0 — Portfolio Convergence (Phases 7–9)

A read-only federated assurance layer across the AA4, Ruby and C++ streams, referencing each
stream's committed evidence rather than creating any. Re-sequenced ahead of D9-01..03, whose four
prerequisites are all outside this repository's power to change. All three evidence chains are in
this repository's object store — verified, not assumed.

- [x] Phase 7: Stream Evidence Readers (10/10 plans) — completed 2026-09-02
- [x] Phase 8: Identity Preservation & Non-Substitution (7/7 plans) — completed 2026-09-02
- [x] Phase 9: Coverage Matrix & Portfolio Certification Gate (7/7 plans) — completed 2026-09-03

#### Phase 7: Stream Evidence Readers

**Goal:** A read-only reader that resolves all three streams' evidence chains from committed Git
objects and produces one governed envelope per stream, with every citation proven to resolve.

**Requirements:** ADAPT-01, ADAPT-02, ADAPT-03, ADAPT-04, ADAPT-05, REF-01

**Plans:** 10/10 plans executed

Plans:
**Wave 1**
- [x] 07-01-PLAN.md — Portfolio envelope schema, its gates, and the pinned stream manifest

**Wave 2** *(blocked on Wave 1 completion)*
- [x] 07-02-PLAN.md — Impure git object provider and its capability-boundary gates

**Wave 3** *(blocked on Wave 2 completion)*
- [x] 07-03-PLAN.md — Provider real-git behaviour, confinement gates, phase governance file

**Wave 4** *(blocked on Wave 3 completion)*
- [x] 07-04-PLAN.md — AA4 stream adapter and ADAPT-03's behaviour gates

**Wave 5** *(blocked on Wave 4 completion)*
- [x] 07-05-PLAN.md — Ruby stream adapter, cited-hash verification, cross-stream assertions

**Wave 6** *(blocked on Wave 5 completion)*
- [x] 07-06-PLAN.md — C++ stream adapter and the persistent-evidence boundary

**Wave 7** *(blocked on Wave 6 completion)*
- [x] 07-07-PLAN.md — Adapters purity gate and the reader composition root

**Wave 8** *(blocked on Wave 7 completion)*
- [x] 07-08-PLAN.md — Reader integration gates: cardinality, citations, hash identity, anchor status

**Wave 9** *(blocked on Wave 8 completion)*
- [x] 07-09-PLAN.md — D7-18's negative controls and the reason-code coverage gate

**Wave 10** *(blocked on Wave 9 completion)*
- [x] 07-10-PLAN.md — Anchor-fragility recommendation, phase governance gates, human checkpoint

Waves are strictly sequential (1–10). Two plans running pytest concurrently in this tree would
collide on the fixed `--basetemp=.pytest-temp` path, so no two plans share a wave.

**Success criteria:**

1. Each of the three streams resolves from committed Git objects; a fixture proves that a missing,
   ambiguous, or unresolvable artifact yields a governed `BLOCKED` carrying its own reason code —
   never a silent omission from the portfolio
2. The AA4, Ruby and C++ adapters each report their stream's recorded state by reading committed
   records, without recomputing or re-deriving any of it
3. An unresolvable citation fails the gate rather than being skipped, with the negative control
   observed red before it is believed
4. The reader's transitive import closure carries no network and no write capability, proven by the
   existing `import_closure` / `assert_pure` gates rather than by inspection

#### Phase 8: Identity Preservation & Non-Substitution

**Goal:** Prove the layer carries each stream's identity through unchanged, cannot collapse two
streams into one, cannot substitute one stream's authority for another's, and leaves every source
artifact byte-identical.

**Requirements:** IDENT-01, IDENT-02, IDENT-03, REF-02, REF-03

**Plans:** 7 plans

Plans:
**Wave 1**
- [x] 08-01-PLAN.md — CR-01's fail-open citation arm repaired before IDENT-01 is built on it

**Wave 2** *(blocked on Wave 1 completion)*
- [x] 08-02-PLAN.md — The identity map: envelope schema 1.1.0, manifest bindings, all three adapters

**Wave 3** *(blocked on Wave 2 completion)*
- [x] 08-03-PLAN.md — IDENT-01's independent re-read, two legs per stream

**Wave 4** *(blocked on Wave 3 completion)*
- [x] 08-04-PLAN.md — Runtime provenance binding, the MERGED offenders, the COLLAPSED control

**Wave 5** *(blocked on Wave 4 completion)*
- [x] 08-05-PLAN.md — IDENT-02's AVERAGED verb: the AST no-arithmetic gate and its non-vacuity control

**Wave 6** *(blocked on Wave 5 completion)*
- [x] 08-06-PLAN.md — IDENT-03's pure authority predicate and the live RB6G18 refusal

**Wave 7** *(blocked on Wave 6 completion)*
- [x] 08-07-PLAN.md — REF-02's observation leg and REF-03's 18-object mutation proof

**Success criteria:**

1. Every stream's target, authorization, reviewer, evidence and certification identity is
   byte-comparable to its source artifact
2. A negative control fails if two streams' identities are ever merged, averaged, or collapsed into
   a single portfolio identity
3. A portfolio claim resting on the wrong stream's authority fails the gate — v1.0's hard boundary
   (a CPP3 or RB-6G18 result is not AA4 authority) made executable rather than stated
4. Every stream artifact is byte-identical after a full layer run, proven by comparison rather than
   asserted, and the layer writes no evidence, approval, or certification into any stream's record

#### Phase 9: Coverage Matrix & Portfolio Certification Gate

**Goal:** A technical coverage matrix and a distinct, fail-closed portfolio certification gate that
prepares a recommendation and never records a ruling.

**Requirements:** CERT-01, CERT-02, CERT-03

**Success criteria:**

1. The technical coverage matrix reports per-stream coverage and asserts no portfolio-level PASS
2. The portfolio certification gate is distinct from every stream's own gate and fails closed when
   any stream is incomplete, unreadable, or blocked
3. Where no human ruling has been given, the certification record states that it has not been
   performed, in the `RULING NOT PERFORMED` form v1.0 established
4. A test proves the layer cannot write a ruling — an agent may prepare a recommendation, never
   record one

**Plans:** 7 plans, in 7 strictly sequential waves (`pyproject.toml` pins a fixed `--basetemp`, so no
two plans may run concurrently in this tree).

Plans:
- [x] 09-01-PLAN.md — Phase 9's own governance surface: interpreter binding over `09-*-PLAN.md`,
      prior-gate non-widening re-confirmation, D5-16 name-marker clearance, approver-identifier sweep
- [x] 09-02-PLAN.md — the pure coverage-matrix module and its JSON Schema (CERT-01)
- [x] 09-03-PLAN.md — the no-portfolio-verdict prohibition made executable, plus the anti-fusion AST
      gate (CERT-01)
- [x] 09-04-PLAN.md — the distinct, refusal-only certification gate module and its own schema (CERT-02)
- [x] 09-05-PLAN.md — one driving test per refusal code, the fixture-only-arm controls, and the
      bidirectional vocabulary-disjointness proof (CERT-02)
- [x] 09-06-PLAN.md — the prepared, non-binding certification recommendation and the anti-fabrication
      leg (CERT-03)
- [x] 09-07-PLAN.md — the four-state record gate and the blocking human checkpoint (CERT-03)

**Post-phase remediation (2026-09-03).** The post-phase code-review gate found three critical
fail-open paths in `src/hayes_verify/portfolio_certification_gate.py`, independently reproduced
against the real envelopes. The developer dispositioned them **fix all three now**, and they are
closed in `5e60ddf61d` (CR-02, anchor durability), `9a07ef8ac2` (CR-01, `read_state` enum) and
`e19566e534` (CR-03, `module`-to-stream binding). Criterion 2's *fails closed* now holds against
field-degradation as well as value-degradation; the recorded `BLOCKED` outcome on the real,
undegraded envelopes is unchanged. See `09-REVIEW.md` § Remediation Status.

---

<details>
<summary>✅ v1.0 — AA4 D8 Implementation & Readiness (Phases 1–6) — SHIPPED 2026-09-01</summary>

- [x] Phase 1: GitHub App Launcher (6/6 plans) — completed 2026-08-28
- [x] Phase 2: CTRL-039 Live Runtime & Frozen Binding (6/6 plans) — completed 2026-08-28
- [x] Phase 3: Real Evidence Acquisition (8/8 plans) — completed 2026-08-29
- [x] Phase 4: Run Orchestration (9/9 plans) — completed 2026-08-30
- [x] Phase 5: Fixture Test Suite & Static Verification (17/17 plans) — completed 2026-08-31
- [x] Phase 6: D8 Gate Closure (7/7 plans) — completed 2026-08-31

</details>

### 📋 Deferred — not yet planned

- **D9-01..03 — One-Run Request Package.** Assemble the artifact set a fresh one-run authorization
  request requires, bound to a reconstructed and verified target tuple, with submission remaining a
  human governance action and never an automated one. v1.0's readiness declaration already
  enumerates the four prerequisites, so this starts from a list rather than a blank page — but none
  of the four is inside this repository's power to change. **Re-sequenced behind v2.0 on
  2026-09-01** for exactly that reason: sequencing the portfolio layer after D9 parked it behind a
  gate no work in this repository can open.
- ~~**PORT-01..04 — Portfolio Convergence**~~ — **promoted to v2.0 on 2026-09-01**, decomposed into
  14 requirements across ADAPT / IDENT / REF / CERT. See [`REQUIREMENTS.md`](./REQUIREMENTS.md).

## Progress

| Phase | Milestone | Plans Complete | Status | Completed |
|-------|-----------|----------------|--------|-----------|
| 1. GitHub App Launcher | v1.0 | 6/6 | Complete | 2026-08-28 |
| 2. CTRL-039 Live Runtime & Frozen Binding | v1.0 | 6/6 | Complete | 2026-08-28 |
| 3. Real Evidence Acquisition | v1.0 | 8/8 | Complete | 2026-08-29 |
| 4. Run Orchestration | v1.0 | 9/9 | Complete | 2026-08-30 |
| 5. Fixture Test Suite & Static Verification | v1.0 | 17/17 | Complete | 2026-08-31 |
| 6. D8 Gate Closure | v1.0 | 7/7 | Complete | 2026-08-31 |
| 7. Stream Evidence Readers | v2.0 | 7/10 | In Progress|  |
| 8. Identity Preservation & Non-Substitution | v2.0 | 0/? | Not started | — |
| 9. Coverage Matrix & Portfolio Certification Gate | v2.0 | 6/7 | In Progress | — |

**v1.0 shipped:** 6 phases · 53 plans · 114 tasks · 33/33 requirements · suite 765 passed.
Tagged `v1.0` (as shipped) and `v1.0.1` (post-lane-wave, suite 778).

**v2.0 in progress:** 3 phases · 14 requirements · all mapped, Phase 7 planned (10 plans, 25 tasks).

## Standing Scope Constraint

Carried forward into every future milestone until a fresh human authorization changes it:

> No live run, live evidence acquisition, result persistence, GitHub App use against the target
> repository, workflow dispatch, push, merge, or binding activation is authorized. The one-run
> authorization `AA4-BLUTO-ONE-RUN-002` expired unused. Every success criterion must be checkable by
> fixture test, code inspection, or written record.

`AA4 executions = 0` at v1.0 close, restated unchanged from an unedited authorization of record.
