# Roadmap: Hayes Verify — AA4 Controlled Live-Repository Assessment

## Milestones

- ✅ **v1.0 — AA4 D8 Implementation & Readiness** — Phases 1–6 (shipped 2026-09-01)

Full detail: [`milestones/v1.0-ROADMAP.md`](./milestones/v1.0-ROADMAP.md) ·
Requirements: [`milestones/v1.0-REQUIREMENTS.md`](./milestones/v1.0-REQUIREMENTS.md) ·
Audit: [`milestones/v1.0-MILESTONE-AUDIT.md`](./milestones/v1.0-MILESTONE-AUDIT.md)

## Phases

<details>
<summary>✅ v1.0 — AA4 D8 Implementation & Readiness (Phases 1–6) — SHIPPED 2026-09-01</summary>

- [x] Phase 1: GitHub App Launcher (6/6 plans) — completed 2026-08-28
- [x] Phase 2: CTRL-039 Live Runtime & Frozen Binding (6/6 plans) — completed 2026-08-28
- [x] Phase 3: Real Evidence Acquisition (8/8 plans) — completed 2026-08-29
- [x] Phase 4: Run Orchestration (9/9 plans) — completed 2026-08-30
- [x] Phase 5: Fixture Test Suite & Static Verification (17/17 plans) — completed 2026-08-31
- [x] Phase 6: D8 Gate Closure (7/7 plans) — completed 2026-08-31

</details>

### 📋 v1.1 / v2.0 — Not yet planned

Two requirement groups were deferred out of v1.0 and are tracked but not scheduled. Neither has a
roadmap yet; `/gsd:new-milestone` defines the next one.

- **D9-01..03 — One-Run Request Package.** Assemble the artifact set a fresh one-run authorization
  request requires, bound to a reconstructed and verified target tuple, with submission remaining a
  human governance action and never an automated one. v1.0's readiness declaration already
  enumerates the four prerequisites, so this starts from a list rather than a blank page — but none
  of the four is inside this repository's power to change.
- **PORT-01..04 — Portfolio Convergence.** A read-only federated assurance layer across the AA4,
  Ruby, and C++ streams, preserving each stream's immutable target/authorization/reviewer/evidence
  identity, referencing stream evidence rather than creating it, behind a distinct portfolio
  certification gate.

## Progress

| Phase | Milestone | Plans Complete | Status | Completed |
|-------|-----------|----------------|--------|-----------|
| 1. GitHub App Launcher | v1.0 | 6/6 | Complete | 2026-08-28 |
| 2. CTRL-039 Live Runtime & Frozen Binding | v1.0 | 6/6 | Complete | 2026-08-28 |
| 3. Real Evidence Acquisition | v1.0 | 8/8 | Complete | 2026-08-29 |
| 4. Run Orchestration | v1.0 | 9/9 | Complete | 2026-08-30 |
| 5. Fixture Test Suite & Static Verification | v1.0 | 17/17 | Complete | 2026-08-31 |
| 6. D8 Gate Closure | v1.0 | 7/7 | Complete | 2026-08-31 |

**v1.0 shipped:** 6 phases · 53 plans · 114 tasks · 33/33 requirements · suite 765 passed.

## Standing Scope Constraint

Carried forward into every future milestone until a fresh human authorization changes it:

> No live run, live evidence acquisition, result persistence, GitHub App use against the target
> repository, workflow dispatch, push, merge, or binding activation is authorized. The one-run
> authorization `AA4-BLUTO-ONE-RUN-002` expired unused. Every success criterion must be checkable by
> fixture test, code inspection, or written record.

`AA4 executions = 0` at v1.0 close, restated unchanged from an unedited authorization of record.
