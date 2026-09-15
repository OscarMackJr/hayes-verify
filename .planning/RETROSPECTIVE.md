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

## Milestone: v2.0 — Portfolio Convergence

**Shipped:** 2026-09-03
**Phases:** 3 (7–9) | **Plans:** 24 | **Tasks:** 41 | **Commits:** 161 | **Timeline:** 3 days

### What Was Built

A read-only federated assurance layer across the AA4, Ruby and C++ streams. Three pure stream
adapters and one impure four-verb git provider resolve each stream's evidence from committed
objects; `stream_identity_authority` makes the "one stream's authority is never another's" boundary
callable; and Phase 9's reporter/decider pair turns three envelopes into a coverage matrix and a
fail-closed certification outcome that never records a ruling. Suite 778 → 1184.

### What Worked

- **Observing every negative control RED first.** Used relentlessly and it kept paying: 07-09's
  three citation controls were written asserting the *wrong* code, seen to fail, then corrected;
  08-07's mutation proof was driven against a throwaway scratch repository; the CR-01/02/03
  remediation followed the same shape. Not one of these was believed on inspection alone.
- **Duplicate-then-cross-check for constants that cannot be imported.** The purity constraint forces
  `STREAM_IDS`, `MODULE_NAME_BY_STREAM` and `ENVELOPE_SCHEMA_VERSION` to be duplicated across five
  modules. Pairing each copy with a test asserting it against the adapters' own constants made that
  survivable — and the one place the discipline was *claimed* but not *done* (WARNING-1) is exactly
  where the audit found a real hole.
- **Refusing to relay a human ruling through a subagent.** 09-07 Task 3 was executed inline
  specifically because the developer's words existed only in the orchestrating session. This
  prevented a repeat of Phase 2's false fabrication flag.
- **Scoping the review gates to an explicit file list.** The commit-message fallback returns ~1.1MB
  of unrelated vendored history in this repository. Naming the 11 files cost one line and avoided it.

### What Was Inefficient

- **Two gates passed a decider with three fail-open paths.** Goal verification returned 15/15 and
  the phase's own six-shape malformed-envelope test passed — both probing garbage *values*, while
  every defect was in missing and empty *fields*. Only the code review found them. The rework was
  small (three commits) but it landed after the phase was declared complete and after the human
  checkpoint had been held on a document describing the gate.
- **Threat IDs allocated per-plan, in parallel waves.** `T-9-e` and `T-9-q` each ended up naming two
  different threats. Nothing went unmitigated, but the register cannot be indexed by identifier, and
  it cannot be fixed retroactively because the IDs are cited verbatim inside test files.
- **Planning documents drifted against each other and nobody reconciled them.** `09-CONTEXT.md` says
  the gate consumes IDENT-03's predicate; `09-02-PLAN.md` records that it does not. Both are
  committed. The audit found it; no gate would have.
- **SUMMARY frontmatter went unfilled.** `requirements_completed` names 5 of 14 REQ-IDs, and Phase 8
  declares none across seven plans. The audit had to verify coverage from VERIFICATION.md instead.

### Patterns Established

- **"The X reports; the Y decides."** Separating the reporting artifact from the deciding artifact
  keeps a no-verdict requirement structural. Caveat learned the hard way: it creates two validation
  surfaces, and they *will* drift unless something pins them to each other. `READ_STATES` — directly
  cross-checked matrix↔gate↔schema in one assertion — is the shape that works.
- **A refusal-only outcome vocabulary.** Two members, neither affirmative, pinned by `==` on both
  the module and schema side. `RECOMMENDATION_PREPARED` states that a recommendation is prepared and
  nothing more.
- **Fragment-assembled detector tokens.** A gate that greps source for a token trips on its own
  identifiers. Assembling the needle from ordinally-named fragments at call time fixed this three
  separate times in Phase 9 alone.

### Key Lessons

1. **"Never raises" and "fails closed" are different properties, and only the first is usually
   tested.** This is v2.0's headline lesson. The trust boundary was correctly identified in the
   threat model, the threat was dispositioned `mitigate`, and its named control existed and passed —
   and three fail-open paths went straight through it, because every test shape was value-shaped and
   every defect was absence-shaped. For any gate that must refuse: test the absence and emptiness of
   every field the decision reads.
2. **Verifying that a mitigation's named check *exists* is necessary and not sufficient.** Phase 9's
   security audit resolved all 99 cited enforcing checks with zero misses — a clean result by the
   rule CLAUDE.md wrote after Phase 1. The boundary still leaked. Existence is mechanically
   checkable; sufficiency is not.
3. **A green verifier is not evidence about a refusal path.** Treat any 15/15 on a fail-closed
   component as unproven until something hostile has been driven through it.
4. **Documented-and-cross-checked is a claim like any other.** `MODULE_NAME_BY_STREAM` (CR-03) and
   `_REASON_PREFIX_BY_STREAM` (WARNING-1) were both `Final`, both commented, both described as
   cross-checked. One was read by no code path; the other's cited test compares against hardcoded
   literals. Two instances of the same pattern, found on the same day. Grep for the use, not the
   declaration.

### Cost Observations

- Sessions: 1 for the close (resume → remediation → security audit → milestone audit → archive)
- Notable: the three CR fixes took three commits and under an hour; finding them took a full
  code-review pass that ran *after* verification had already passed the same code. The review gate
  paid for itself in one phase.

---

## Milestone: v2.1 — Maintenance/Cleanup

**Shipped:** 2026-09-09
**Phases:** 6 (10, 11, 12, 13, 13.1, 14) | **Plans:** 65 | **Commits:** 391 since `v2.0`

### What Was Built

The v1.0 fail-open asymmetry closed with the boundary surface derived by call-graph closure rather
than restated. Two controls that claimed more than they enforced made real. Lint enforcement made
true against a measured baseline of 234 E501 violations across 53 tracked files — the first real
measurement, replacing an awk proxy that had said 254/55. Governance coverage completed, including
six CRITICAL fail-opens the phase's own review found in the gate files it had just shipped. v1.0's
ten remaining `tech_debt` items triaged to 19 rows and zero pending. Both floating evidence anchors
made durable under a dated developer authorisation. And, at close, a `SECURITY.md` for every phase.

### What Worked

- **Re-verifying instead of declaring victory.** Every phase that found gaps ran gap-closure and
  re-verified: Phase 10 ran five plans, Phase 12 two full waves, Phase 13 five, Phase 14 four. No
  phase closed on its first optimistic read.
- **Reverting requirement checkboxes when the SDK ticked them early.** Three times, each with a
  dated correction preserved in place rather than erased. GOV-04's revert note reasons explicitly
  about the asymmetry it was removing.
- **Accepted residuals that state their cost.** D2 leaves two tests permanently red and says so —
  refusing `xfail`/`skip` on the grounds that tailoring the measurement to the result is the exact
  defect class the phase spent five waves eliminating.
- **Disclosing agent error against the session's own interest.** The 13.1 supersession record admits
  it failed to surface D7-02 before the authorisation was given, and names exactly what no gate can
  enforce.

### What Was Inefficient

- **Four consecutive gap-closure waves in Phase 14**, each shipping a fresh BLOCKER-severity instance
  of the phase's own named defect class, usually in the exact control the previous wave repaired.
  Three phases in a row (12, 13, 14) needed a gap-closure wave that itself needed another one.
- **Spot-checks that re-ran green suites.** Every check passed while the defect was live. The bug
  surfaced only when someone reconstructed the original attack shape and ran it against the tracked
  module.
- **A stale verification blocking the milestone audit.** Phase 14's verification sat 11 commits
  behind HEAD while the plan written to close its gaps had already landed. One re-verification pass
  moved two requirements from `unsatisfied` to `satisfied`; nothing needed fixing, only verifying.
- **Tooling that reports success while measuring nothing.** Four separate threat-register parser
  blind spots in one audit (letter suffixes, hex-looking IDs, a family change mid-phase, literal
  `|` inside backticked regexes). `roadmap.analyze` returned `phase_count: 0` for a six-phase
  milestone. `audit-open` reported 5 phantom open items out of 6.

### Patterns Established

- **A mitigation must name what enforces it** — now with five worked counter-examples. Five Phase 10
  rows cited a gate hard-pinned to `06-*-PLAN.md`, whose own docstring reasons about vacuous gates.
- **Close a finding by reproducing its failure shape**, never by showing the new tests pass.
- **A negative control proved over only the convenient input form is not a proof.** Thirteen legs
  across two fence tests all used a bare fence; the defect lived in the commonest Markdown form.
- **Two independent implementations agreeing is not corroboration.** Two `_fenced_line_mask` copies
  were byte-identical including the same bug.
- **Amend forward, never edit history.** Superseded claims keep their text with a dated note beneath.
- **`T-<phase>-<n>` is not a key.** Threat IDs collide within and across phases.

### Key Lessons

1. **"Nothing failed" is not evidence that a control works.** Every phantom gate this milestone
   found sat over an invariant that held anyway — which is exactly why none was noticed. The rule
   exists for the case where the control is absent *and* the sky does not fall.
2. **A tool that reports zero is more dangerous than one that errors.** Several parsers this
   milestone printed success while measuring nothing.
3. **A record and a verification are different acts.** Phase 13.1 was given a record first, which
   explicitly did not claim verification; the pass came separately.
4. **A condition can become unmeetable by an unrelated decision.** Phase 11's "0 failed" bar was
   invalidated by D2's acceptance three phases later. Reverting the flag was more honest than
   re-earning it against a bar that no longer existed.

### Cost Observations

- Sessions: many; the close alone ran 8 subagents (2 verifiers, 6 security auditors).
- Notable: six auditors sharing one scratchpad overwrote each other's working files — one caught it
  via a `KeyError` and re-derived in a private directory. Distinct scratchpad paths must be assigned
  per agent when fanning out.
- Full-suite budget was exhausted and stayed exhausted; the close ran entirely on targeted per-file
  runs plus static analysis.

## Milestone: v3.0 — DEMO-0: Current Authority and Supported-Control Reconciliation

**Shipped:** 2026-09-15
**Phases:** 5 (15–19) | **Plans:** 66 | **Tasks:** 146 (SUMMARY extraction) | **Commits:** 431 since `v2.1` | **Timeline:** 2026-09-09 → 2026-09-15

### What Was Built

A ledger, not a capability. Authority is resolved from Git at pinned committed objects. The 80-control
support matrix derives `demo_eligible` (0 of 80). The generic execution path is reconciled from AST
facts (`generic_cli_demo_ready = false`) and the external-target criteria are written with no target
named. Fourteen AA4 components are classified and three runtime gaps statused over a pre-registered
yardstick. Last come the summary and a fifteen-section report whose every claim resolves, ending at
`DEMO_0_STATUS = BLOCKED` with the human gate reached. The developer performed that gate and accepted
the record.

### What Worked

- **Pre-registering ground truth before dispatch.** For 19-10..19-13 the orchestrator measured the
  collection counts, manifest results and directory sizes before any executor ran. Every prediction
  matched, which makes the executors' reports evidence rather than self-confirmation.
- **RED before production, stated as an ordering rule in the dispatch prompt.** 19-11's RED record was
  audited at 0 removed / 104 added lines, so the failing observation provably preceded the fix.
- **Recording every developer selection verbatim before any tracking write**, from the orchestrator's
  own `AskUserQuestion`, never relayed through a subagent. No ruling this milestone was contested.
- **Reproducing review findings before acting on them.** CR-01, CR-02, GC-WR-01 and GC-WR-02 were each
  reproduced by the orchestrator. Three security-auditor verdicts were overturned by direct measurement
  (one had measured a Phase 18 file for a Phase 15 row).
- **Hand tracking instead of SDK helpers**, with every write diffed against `git show HEAD:`.

### What Was Inefficient

- **Phase 15 took 32 plans across three gap-closure rounds.** Each re-review found residuals of the
  previous round's own fixes (GC-WR, then GC2-WR).
- **Tracking helpers corrupted STATE.md again and again.** `state.planned-phase`, `state.begin-phase`
  and `state.record-session` each rewrote fields their `updated` array did not name, as did a
  context-monitor hook at 75% context. Each rewrite was restored by hand.
- **Agent output needed re-measurement.** Re-verifiers dropped a disclosure three times. One executor
  ran a banned `git checkout --`, stopped only by the runtime. Another left an untracked scratch file
  outside its tracked-only baseline.
- **Phase 19's first governed full-suite run failed on its own temp directory.** A non-ignored
  `--basetemp=.pytest-temp-19-full` tripped the credential sweep (`D19_36_VERDICT UNMET`), so a second
  developer-authorized run was needed, using the gitignored default.
- **Phase 15 went without a security audit until the milestone audit found it**: 278 register rows,
  verified only at close under route B.
- **Verification digests staled on shared files.** REQUIREMENTS.md and ROADMAP.md sit in every
  report's covered set, so ordinary tracking ticks staled four reports, and the close itself staled
  the fifth.

### Patterns Established

- **A terminal `BLOCKED` with an exact reason is a deliverable.** Test the derivation, not the verdict.
- **The generated artifact never holds the human ruling.** `REACHED_NOT_PERFORMED` is schema-fixed,
  and the performed review lives in a checkpoint record.
- **Pre-register, dispatch, then compare.** A prediction written after measurement is not a prediction.
- **Record the ruling, commit it, then write tracking.**
- **Carry debt by named developer selection, and say it is not accepted as risk**, as with GC-WR-01..03.

### Key Lessons

1. **A digest over shared tracking files is fragile by construction.** Any honest bookkeeping edit
   stales every report that covers the file. Either take tracking files out of covered sets, or
   expect `stale` to mean "explained" at close.
2. **A tool's success report is a claim.** `init.manager` reported `phase_count: 0` for a five-phase
   milestone, and `milestone.complete`'s extracted accomplishments included the bare word "RED". Read
   the effect, not the return value.
3. **The expensive failures were environmental, not logical.** Temp-directory placement, cwd
   persistence, line endings and concurrent pytest each cost more than any code defect. Measure the
   environment first.
4. **An answer of "not yet" still needs a test that would go green if the answer were yes.**

### Cost Observations

- Sessions: many. The close ran across a deliberate pause at 74% context, so the irreversible archive
  and tag started in a fresh session.
- Full-suite runs took 776s and 927s. The DEMO-0 regression gate alone took about 11 minutes in pass 2,
  so every run over a minute was backgrounded to survive the executor watchdog.
- Notable: the orchestrator's own re-runs of each plan's verify commands caught every executor
  misreport. They were the milestone's cheapest effective control.

## Cross-Milestone Trends

### Process Evolution

| Milestone | Phases | Plans | Key Change |
|-----------|--------|-------|------------|
| v1.0 | 6 | 53 | Baseline. Established verification + review as separate gates, threat registers with enforcing-check rule, and human checkpoints that may be declined but never fabricated. |
| v2.0 | 3 | 24 | Pure-module discipline at scale (5 modules at closure exactly `{__future__, typing}`), duplicate-then-cross-check for un-importable constants, and mechanical verification that every named enforcing check exists (99/99). Surfaced the limit of that rule: existence ≠ sufficiency. |
| v3.0 | 5 | 66 | Reconciliation, not construction: every headline number derived and cited, `BLOCKED` accepted as a terminal outcome. Ground truth pre-registered before dispatch; developer rulings committed verbatim before tracking writes; tracking done by hand because the SDK helpers corrupted it. |

### Cumulative Quality

| Milestone | Tests | Suite Growth | Zero-Dep Additions | Open Threats at Close |
|-----------|-------|--------------|--------------------|-----------------------|
| v1.0 | 765 | 246 → 765 | Yes — `pyproject.toml` byte-unchanged throughout | 6 (all Phase 6), 9 accepted |
| v2.0 | 1184 | 778 → 1184 | Yes — no new runtime dependency; the five pure modules import only `__future__` and `typing` | 0 open in Phase 9 (47 mitigate all verified, 8 accepted); Phase 7 unaudited |
| v3.0 | 2483 collected; 2481 passed, 2 failed (the D2 residual) | 1305 → 2481 passed | Yes — `pyproject.toml` byte-unchanged since `v2.1` (`git diff --quiet v2.1 HEAD -- pyproject.toml`, exit 0) | 0 open in all five phases (546 registered); five Phase 15 rows open below `high` at `low` by ruling |

### Requirements and Gates

| Milestone | Requirements | Audit Status | Criticals Found Post-Verification | Human Checkpoints Held / Declined |
|-----------|--------------|--------------|-----------------------------------|-----------------------------------|
| v1.0 | 33/33 | tech_debt | 27 across 7 review passes | 3 ruled, 2 declined |
| v2.0 | 14/14 | tech_debt | 3 (all in one module, all fail-open) + 4 in Phase 8's review | 1 declined (CERT-03) |
| v3.0 | 23/23 | tech_debt | Not tallied at close. Recorded examples: `15-REVIEW.md` 6 critical, `19-REVIEW.md` 2 (CR-01, CR-02) | `HUMAN_DEMO_0_RECONCILIATION_REVIEW` performed (BLOCKED accepted); run budgets, removals, debt carries and all close choices ruled by the developer; none declined |

### Top Lessons (Verified Across Milestones)

1. **A check that cannot fail is indistinguishable from a check that passes.** *Promoted — confirmed
   across both milestones.* v1.0 raised it from mitigations naming gates nobody wrote; v2.0
   confirmed it in a sharper form, where the gates *did* exist and *did* pass and still could not
   fail against the input that mattered. Only adversarial review or a driven mutation tells them
   apart.
2. **Verification and code review ask different questions, and review must run after.** *Confirmed
   in both.* v1.0: 27 criticals found post-verification across 7 passes. v2.0: 3 fail-open paths in
   a module verification had just scored 15/15.
3. **A named control is a claim until you grep for its use.** *New in v2.0, two independent
   instances the same day* (CR-03's unread table, WARNING-1's non-existent cross-check). Watch for
   it in the next milestone to promote or retire it.
4. **Existence of an enforcing check is mechanically verifiable; sufficiency is not.** *New in
   v2.0.* The rule CLAUDE.md wrote after Phase 1 works — 99/99 checks resolved — and it is not the
   whole job.
5. **A digest over shared files cannot survive honest bookkeeping.** *New in v3.0.* Four reports
   staled on tracking ticks, and the milestone close staled the fifth. Watch in the next milestone
   before promoting it.
