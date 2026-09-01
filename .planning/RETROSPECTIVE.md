# Project Retrospective

*A living document updated after each milestone. Lessons feed forward into future planning.*

## Milestone: v1.0 — AA4 D8 Implementation & Readiness

**Shipped:** 2026-09-01
**Phases:** 6 | **Plans:** 53 | **Tasks:** 114 | **Commits:** 338

### What Was Built

- **Four pure decision modules** (`aa4_github_app_launcher`, `aa4_live_runtime`, `aa4_real_evidence`,
  `aa4_run_orchestration`) whose transitive import closure is exactly `{__future__, typing}` — plus
  four supporting impure modules holding every capability behind injected zero-argument seams.
  ~4,000 lines of source under ~15,600 lines of test and gate code.
- **A shared governed-result envelope** with an 18-value check vocabulary and 75 reason codes across
  three precedence groups, `additionalProperties: false` at every level, and an `allOf`/`if`/`then`
  coupling that makes a `BLOCKED`-with-no-reason record invalid by construction.
- **A sealed `EXECUTION_BLOCKED` run record** with three disjoint state vocabularies, a `PASS`-capable
  aggregation deliberately refused at sealing, and an always-complete gate trail.
- **An offline-provable fixture suite** — 765 tests, identical count under the network block.
- **The D8 gate itself**: an implementation review and a corrected readiness declaration, each claim
  citing a named test resolved by AST, and the four prior D8 gaps marked closed or explicitly open.

### What Worked

- **Separating verification from code review.** Every phase had review find real defects in code that
  had already passed verification — 27 criticals across 7 passes. Verification exercises criteria
  with well-formed inputs; review uses hostile ones. Neither substitutes for the other, and running
  both was the single highest-yield process decision in the milestone.
- **Requiring a regression test *observed failing* before the fix.** Not "a test that would fail" —
  one demonstrated red against the pre-fix behaviour. This caught vacuous tests repeatedly, including
  several the plans themselves had specified.
- **Negative controls shipped in the same commit as their gate.** Where this was done, gates held.
  Where it was skipped or faked, defects survived (see below).
- **Naming what a gate does *not* prove.** The strongest artifacts in this milestone are the ones
  that state their own residual: the implementation review's entailment-only modules, the Nyquist
  record's "compliant ≠ strong", the security audits' explicit Driven/Read/Cited depth counts.
- **Refusing to record a ruling that was not given.** Three blocking checkpoints: one ruled, two
  presented and declined. All three recorded exactly as they happened.

### What Was Inefficient

- **Threat registers were written before their enforcing checks existed, and never reconciled.**
  Rows cited functions later renamed by a legitimate downstream change (Phase 4's enum widening
  silently invalidated two Phase 3 citations). Registers should be re-derived at phase close, not
  trusted from plan time.
- **Plan-time documents were treated as measurements.** `06-VALIDATION.md` sat for a day saying
  `nyquist_compliant: false` while its coverage was complete; its own header said every pending row
  was "a commitment, not a measurement" and nobody re-ran it until milestone close.
- **Remediations stopped at phase boundaries.** WR-02's CRLF byte-pin fixed Phase 6's golden and left
  Phase 5's identical defect untouched; the same fix pass invented a `__doc__` gate for T-3-56 and
  did not apply it to W5, the false comment it would have caught.
- **Citation resolution was mistaken for verification.** Phase 4's own mitigation-enforcement audit
  marked all 74 rows `present` by checking that cited names existed. Two of the four real defects
  found later came from rows whose citations resolved perfectly.

### Patterns Established

- **A `mitigate` row must name an executable check or carry `accept` with a rationale.** Nine rows
  ended as honest `accept` across the milestone — that is a success, not a shortfall.
- **A control must *call* the predicate it validates, never restate it.** Three separate instances of
  a control re-implementing its predicate inline shipped and passed review (T-4-45, T-6-52, and
  Phase 6's CR-01 sibling). A control written as "assert the property would be detected" rather than
  "assert the detector detects it" enforces nothing.
- **Prefer `read_bytes().decode()` over `read_text()` in any assertion about bytes.** Universal-newline
  translation silently defeated two "byte-for-byte" gates and one CRLF guard.
- **`.strip()`-based truthiness on any committed field.** The D-11 conflation — a whitespace-only
  value read as absent-and-fine — appeared in four separate locations across four phases.
- **Copy-and-scope to your own phase; never widen a closed phase's gate.** Enforced by a deliberate
  file-prefix separation (`d8_closure` vs `aa4_`) that kept Phase 6's files out of Phase 5's golden.

### Key Lessons

1. **A gate that passes is not a gate that works.** The recurring defect in this milestone was never
   the missing check — it was the check that existed, was cited accurately, ran green, and could not
   fail. Every quality axis (verification, Nyquist, citation audits) reported those as covered.
2. **Ask "what mutation would make this fail?" of every control.** Where that question was asked, the
   gate held. Where it was not, the gate was decorative.
3. **Reconcile plan-time documents at phase close, as a required step.** Anything written before the
   work is a prediction, and this milestone shipped several predictions that read as measurements.
4. **When a remediation is designed, sweep the whole repository for its shape** — not just the file
   that surfaced it. Every fix pass here left a sibling instance untouched.
5. **Record the limits of a green result in the artifact itself.** A future reader has only the
   document; "5/5 verified" without its residual is how a false claim becomes load-bearing.

### Cost Observations

- Sessions: this milestone's phases were executed across multiple sessions; the closing session alone
  (verification → review → fix → 3 security audits → validation → audit → close) ran 26 commits.
- Subagents did the breadth work — code review, three security audits, two integration checks — and
  each was independently spot-checked before its findings were recorded. **Every one of them
  corrected the orchestrator's own preliminary pass**, in one case by a factor of three (15 suspected
  no-check rows were 5). The verification step was not optional overhead; it was where the accuracy
  came from.
- Notable: the highest-value single practice was cheap — driving a predicate directly with a hostile
  input, in a one-line probe, before believing any claim about it.

---

## Cross-Milestone Trends

### Process Evolution

| Milestone | Phases | Plans | Key Change |
|-----------|--------|-------|------------|
| v1.0 | 6 | 53 | Baseline. Established verification + review as separate gates, threat registers with enforcing-check rule, and human checkpoints that may be declined but never fabricated. |

### Cumulative Quality

| Milestone | Tests | Suite Growth | Zero-Dep Additions | Open Threats at Close |
|-----------|-------|--------------|--------------------|-----------------------|
| v1.0 | 765 | 246 → 765 | Yes — `pyproject.toml` byte-unchanged throughout | 6 (all Phase 6), 9 accepted |

### Top Lessons (Verified Across Milestones)

1. *(Awaiting a second milestone to cross-validate.)* The v1.0 candidate for promotion: **a check
   that cannot fail is indistinguishable from a check that passes** — and only adversarial review or
   a driven mutation tells them apart.
