# Roadmap: Hayes Verify — AA4 Controlled Live-Repository Assessment

## Milestones

- ✅ **v1.0 — AA4 D8 Implementation & Readiness** — Phases 1–6 (shipped 2026-09-01)
- ✅ **v2.0 — Portfolio Convergence** — Phases 7–9 (shipped 2026-09-03)

Full detail: [`milestones/v1.0-ROADMAP.md`](./milestones/v1.0-ROADMAP.md) ·
[`milestones/v2.0-ROADMAP.md`](./milestones/v2.0-ROADMAP.md)
Requirements: [`milestones/v1.0-REQUIREMENTS.md`](./milestones/v1.0-REQUIREMENTS.md) ·
[`milestones/v2.0-REQUIREMENTS.md`](./milestones/v2.0-REQUIREMENTS.md)
Audits: [`milestones/v1.0-MILESTONE-AUDIT.md`](./milestones/v1.0-MILESTONE-AUDIT.md) ·
[`milestones/v2.0-MILESTONE-AUDIT.md`](./milestones/v2.0-MILESTONE-AUDIT.md)

No current `REQUIREMENTS.md` — a fresh one is created by `/gsd:new-milestone`.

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

### 📋 Deferred — not yet planned

- **D9-01..03 — One-Run Request Package.** Assemble the artifact set a fresh one-run authorization
  request requires, bound to a reconstructed and verified target tuple, with submission remaining a
  human governance action and never an automated one. v1.0's readiness declaration already
  enumerates the four prerequisites, so this starts from a list rather than a blank page — but none
  of the four is inside this repository's power to change. **Re-sequenced behind v2.0 on
  2026-09-01** for exactly that reason: sequencing the portfolio layer after D9 parked it behind a
  gate no work in this repository can open.
- ~~**PORT-01..04 — Portfolio Convergence**~~ — **promoted to v2.0 on 2026-09-01**, decomposed into
  14 requirements across ADAPT / IDENT / REF / CERT, all 14 verified at v2.0 close. See
  [`milestones/v2.0-REQUIREMENTS.md`](./milestones/v2.0-REQUIREMENTS.md).
- **Maintenance / cleanup milestone — carried debt.** Named at v2.0 close, not yet planned:
  the 16 open findings in `09-REVIEW.md` (notably WR-07 — `ruff` has never enforced the declared
  `line-length = 100`, because E501 is absent from its default select); cross-phase GAP-1, GAP-2 and
  WARNING-1 from the v2.0 audit; Phase 7's missing `SECURITY.md`; the 11 undischarged v1.0
  tech-debt items; and the deferred CERT-03 certification decisions.

## Progress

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

**v1.0 shipped:** 6 phases · 53 plans · 114 tasks · 33/33 requirements · suite 765 passed.
Tagged `v1.0` (as shipped) and `v1.0.1` (post-lane-wave, suite 778).

**v2.0 shipped:** 3 phases · 24 plans · 41 tasks · 14/14 requirements · suite 1184 passed, 0 failed,
0 skipped. Audit status `tech_debt` — all requirements met, no blockers, debt carried to the
maintenance milestone above. Tagged `v2.0`.

## Standing Scope Constraint

Carried forward into every future milestone until a fresh human authorization changes it:

> No live run, live evidence acquisition, result persistence, GitHub App use against the target
> repository, workflow dispatch, push, merge, or binding activation is authorized. The one-run
> authorization `AA4-BLUTO-ONE-RUN-002` expired unused. Every success criterion must be checkable by
> fixture test, code inspection, or written record.

`AA4 executions = 0` at v1.0 close and unchanged at v2.0 close, restated from an unedited
authorization of record. v2.0 added no execution capability of any kind: its entire surface is
read-only, and the two Phase 9 decision modules carry a transitive import closure of exactly
`{__future__, typing}`.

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
