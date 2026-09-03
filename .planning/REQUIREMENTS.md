# Requirements: Hayes Verify — Portfolio Convergence

**Defined:** 2026-09-01
**Milestone:** v2.0 Portfolio Convergence
**Core Value:** A missing target identity, reviewer authority, evidence, runtime binding, or
execution authorization must always produce a governed stop — never an inferred PASS or FAIL.

## Anchors and decomposition

v1.0 deferred four coarse requirements, `PORT-01..04`, recorded in
`.planning/milestones/v1.0-REQUIREMENTS.md:88-91`. They are anchors, not plannable units. Each
requirement below names the anchor it **decomposes from**, following the pattern the D8 closure
record already uses, where every gap disposition carries the `handoff.md:24` source item it
decomposes from.

| Anchor | Text as deferred in v1.0 | Decomposed into |
|---|---|---|
| PORT-01 | Read-only federated assurance layer across AA4, Ruby, and C++ | `ADAPT-01..05` |
| PORT-02 | Layer preserves each stream's immutable target, authorization, reviewer, evidence, and certification | `IDENT-01..03` |
| PORT-03 | Layer references stream evidence and approvals rather than creating them | `REF-01..03` |
| PORT-04 | Technical coverage matrix and executive certification behind a distinct portfolio certification gate | `CERT-01..03` |

The anchors are not retired and are not restated as satisfied by decomposition alone. An anchor is
discharged when every requirement decomposing from it is verified.

## v2 Requirements

### Stream Evidence Adapters — decomposes from PORT-01

- [x] **ADAPT-01**: The reader resolves each stream's evidence chain from committed Git objects in
      this repository, never from a working-tree file and never from another repository
- [x] **ADAPT-02**: Each stream adapter returns a governed envelope; a missing, ambiguous, or
      unresolvable stream artifact produces a governed `BLOCKED` carrying its own reason code, never
      an inferred PASS and never a silent omission from the portfolio
- [x] **ADAPT-03**: The AA4 adapter reports that stream's own recorded state — `0` executions, an
      expired and unconsumed authorization, D8 closed — by reading the committed records, without
      recomputing or re-deriving any of it
- [x] **ADAPT-04**: The Ruby adapter reports the RB-6G closure chain's recorded state from its
      committed governance objects
- [x] **ADAPT-05**: The C++ adapter reports the CPP3 closeout state from `b51c050f63` — the
      aggregate-only 22-control demonstration, `0` failures, `0` persistent control results — and
      does not imply persistent control evidence the demonstration deliberately did not retain
      — *the partly-vacuous enforcing gate recorded here (`07-VERIFICATION.md` § Post-Review
      Corrections, CR-01: the citation-set divergence check could not fire for
      `review_git_blob_oid`) was repaired by plan 08-01. `declared_fields` now derives that field's
      presence from the record, and `tests/test_stream_adapter_cpp3.py::
      test_a_record_that_no_longer_declares_review_git_blob_oid_diverges` was observed red against
      the unrepaired adapter first. Closed.*

### Identity Preservation — decomposes from PORT-02

- [x] **IDENT-01**: Each stream's target, authorization, reviewer, evidence, and certification
      identity is carried through unchanged and is byte-comparable to its source artifact
- [x] **IDENT-02**: The layer cannot merge, average, or collapse two streams' identities into a
      single portfolio identity, proven by a negative control that fails if it ever does
- [x] **IDENT-03**: One stream's authority is never substituted for another's — a CPP3 or RB-6G18
      result cannot satisfy an AA4 assertion, and the gate fails if a portfolio claim rests on the
      wrong stream's authority

### Reference Integrity — decomposes from PORT-03

- [x] **REF-01**: Every artifact the layer cites resolves to a committed object; an unresolvable
      citation fails the gate rather than being skipped or silently dropped
- [x] **REF-02**: The layer writes no stream evidence, no approval, and no certification into any
      stream's record
- [x] **REF-03**: Running the layer leaves every stream artifact byte-identical, proven by
      comparison rather than asserted

### Portfolio Certification Gate — decomposes from PORT-04

- [x] **CERT-01**: A technical coverage matrix reports per-stream coverage without asserting a
      portfolio-level PASS
- [x] **CERT-02**: The portfolio certification gate is distinct from every stream's own gate and
      fails closed when any stream is incomplete, unreadable, or blocked
- [x] **CERT-03**: Portfolio certification is a human ruling. The layer prepares a recommendation
      and never records a ruling; where no ruling has been given, the record says so

**Coverage:** 14 requirements across 4 categories, decomposing 4 anchors.

## Future Requirements

### D9 Request Package — deferred behind v2.0

- **D9-01..03**: Assemble the artifact set a fresh one-run authorization request requires, bound to
  a reconstructed and verified target tuple, with submission remaining a human governance action.
  Deferred because all four of its prerequisites — a fresh attributable authorization, a distinct
  reviewer identity, the reconstructed target tuple, and a provisioned secure-edit helper — are
  outside this repository's power to change, as v1.0's readiness declaration states directly.

## Out of Scope

Every v1.0 exclusion carries forward unchanged. These are the ones this milestone's shape makes it
newly tempting to cross:

- **Re-deriving, re-running, or re-certifying any stream result** — the layer references. Ruby
  (RB-6G18) and C++ (CPP3) are certified closed and their historical accounting stays intact
- **Substituting one stream's authority for another's** — a CPP3 or RB-6G18 result is not AA4
  authority. This is the hard boundary v1.0 recorded, and IDENT-03 is what enforces it
- **Any live run, evidence acquisition, result persistence, GitHub App use against the target
  repository, workflow dispatch, push, merge, or binding activation** — the standing scope
  constraint, carried into every future milestone until a fresh human authorization changes it
- **Portfolio certification recorded by an agent** — CERT-03. An agent may prepare a
  recommendation; it may not rule
- **Reaching outside this repository for stream evidence** — all three chains are in this object
  store. An adapter that reads a sibling worktree would make the layer unreproducible
- **Wave 2D evaluator registry work** — unrelated pre-existing workstream in this same worktree

## Traceability

| Requirement | Phase | Status |
|---|---|---|
| ADAPT-01 | Phase 7. Stream Evidence Readers | Complete |
| ADAPT-02 | Phase 7. Stream Evidence Readers | Complete |
| ADAPT-03 | Phase 7. Stream Evidence Readers | Complete |
| ADAPT-04 | Phase 7. Stream Evidence Readers | Complete |
| ADAPT-05 | Phase 7. Stream Evidence Readers | Complete |
| IDENT-01 | Phase 8. Identity Preservation & Non-Substitution | Complete |
| IDENT-02 | Phase 8. Identity Preservation & Non-Substitution | Complete |
| IDENT-03 | Phase 8. Identity Preservation & Non-Substitution | Complete |
| REF-01 | Phase 7. Stream Evidence Readers | Complete |
| REF-02 | Phase 8. Identity Preservation & Non-Substitution | Complete |
| REF-03 | Phase 8. Identity Preservation & Non-Substitution | Complete |
| CERT-01 | Phase 9. Coverage Matrix & Portfolio Certification Gate | Complete |
| CERT-02 | Phase 9. Coverage Matrix & Portfolio Certification Gate | Complete |
| CERT-03 | Phase 9. Coverage Matrix & Portfolio Certification Gate | Complete |

*Filled by the roadmap.*
