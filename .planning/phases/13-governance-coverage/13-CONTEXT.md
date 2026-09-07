# Phase 13: Governance Coverage - Context

**Gathered:** 2026-09-07
**Status:** Ready for planning

<domain>
## Phase Boundary

Close four already-diagnosed governance gaps, each with a named source finding:

- **GOV-01** — Phase 7 acquires a `SECURITY.md`, produced the same way Phases 1–6 and 8–9 were, and
  every enforcing check its threat register cites is verified to *exist* (the discipline Phase 9's
  audit applied).
- **GOV-02** — Two plan acceptance criteria carrying arithmetically wrong `-k` collection counts
  (`09-05` Task 2, `09-07` Task 1) state the correct counts. The **test names are not changed** —
  threat row T-9-p cites them verbatim.
- **GOV-03** — Every v2.0 plan SUMMARY declares the requirement IDs it completed in frontmatter, so
  that field becomes a usable coverage signal.
- **GOV-04** — An updated, explicitly **non-binding** CERT-03 recommendation is prepared, re-measured
  against the Phase 10–12 repairs and the current suite, and the blocking question is put again.
  **No ruling is authored, inferred, or recorded.**

This phase writes governance records and the checks that keep them honest. It ships almost no
production code.

**Not in this phase:**

- Any live run, evidence acquisition, result persistence, GitHub App use, workflow dispatch, push,
  merge, or binding activation — the standing milestone constraint.
- **Ruling on CERT-03.** An agent may prepare; it may not rule, and it may not record a ruling that
  was not given.
- **Re-presenting D4-15, D5-13, or D7-02.** Terminal under D3-29/D4-15 semantics. See D13-13 for the
  developer's 2026-09-07 resolution of the ambiguity in the 2026-09-03 decline's own wording.
- **Repairing Phase 7's threat coverage.** GOV-01 records gaps; it does not close them (D13-03).
- v1.0 `tech_debt` triage — that is Phase 14 (DEBT-01/02). Do not pre-empt its dispositions.
- Any widening of a shipped Phase 5/6/7/8/9 gate. Copy-and-scope, as Phase 9 and Phase 12 did.

</domain>

<decisions>
## Implementation Decisions

Seventeen decisions, all taken by the developer on 2026-09-07. D13-01..D13-16 (four per
requirement) were taken during `/gsd:discuss-phase 13`; **D13-17 was taken during
`/gsd:plan-phase 13`**, after `13-RESEARCH.md` surfaced evidence the discuss-phase session did not
have. Where a decision names a "rejected" alternative, that alternative was presented and declined —
it is recorded so a downstream agent does not re-derive it.

### GOV-01 — Phase 7's SECURITY.md

- **D13-01: `/gsd:secure-phase 7` produces the register; a separate Phase 13 plan verifies it.**
  GOV-01 has two halves — *produced the same way Phases 1–6 and 8–9 were*, and *its register is
  verified for enforcing-check existence as Phase 9's was* — and they stay two halves. The auditor is
  not asked to grade its own citations; that self-certification is the shape `09-SECURITY.md`'s own
  Finding 1 was about.
  *Rejected — accept the auditor's output as-is:* the literal reading of "produced the same way", but
  GOV-01's second sentence would then have nothing behind it.
  *Rejected — hand-author in-plan:* full control and no relayed-context risk, but it is not "the same
  way" the other eight were produced, and 53 rows is a great deal of hand transcription.

- **D13-02: The verification is an executable resolver gate *and* a written record.** The gate
  extracts every `test_*` identifier from `07-SECURITY.md`'s mitigation cells and asserts each
  resolves to a collected test, with a mandatory non-vacuity control — reusing plan `10-08`'s
  cross-file citation resolver and plan `10-10`'s AST citation gate rather than inventing a third.
  The written record is what ROADMAP SC1 literally asks for (*"a written verification record
  confirms"*); the gate is what keeps it true after Phase 13 closes.
  *Rejected — written record only:* satisfies SC1 and matches what Phase 9's audit produced, but
  nothing fails if a cited test is later renamed or deleted.
  *Rejected — gate only:* a passing test is not a written record a reader can audit.

- **D13-03: A row naming a check that was never written is recorded as a Finding, not repaired.**
  Numbered Finding in `07-SECURITY.md` giving the row, the missing check, and what is actually
  unprotected — exactly what `09-SECURITY.md` did with its three Findings, and what quick task
  `260828-cvw` was later spun up to fix for Phase 1. Phase 7 is shipped and closed; building new
  checks into it is a scope expansion this phase's four requirements do not authorize, and the record
  is what makes the gap visible enough to schedule.
  *Rejected — repair every gap:* strongest end state, but the blast radius is unknown until the audit
  runs (Phase 1's audit found three such rows across 14 files; Phase 7 has 53 threats), which puts
  unbounded work inside a phase scoped to four named items.
  *Rejected — split by severity:* the severity judgement is itself the audit's opinion, and it makes
  the phase's size unpredictable at plan time.

- **D13-04: The resolver resolves tests and *classifies* the other two enforcement kinds — it never
  silently skips one.** Phase 7's mitigation cells cite three kinds: named tests
  (`file.py::test_name`, the large majority), shell commands (e.g. T-7-38's `grep -v … | grep -c`
  pipeline), and explicit `accept` rows with a rationale (T-7-21). The gate fails on any `test_*`
  citation that does not resolve. Command citations and `accept` rows are enumerated, counted and
  named in the written record as *not machine-resolvable*. **A row that is neither a resolvable test,
  a named command, nor an `accept` is a Finding** — fail-closed on the unclassifiable.
  *Rejected — tests only:* a row could then evade the check by being written as a command, which is
  the fail-open shape this milestone exists to close.
  *Rejected — re-run the cited commands too:* strongest coverage, but it puts subprocess `grep`
  pipelines in the suite (D12-01's version-dependence objection in a new costume) and T-7-38's grep
  reaches `src/` files Phase 12 just reflowed.

### GOV-02 — the two wrong `-k` counts

- **D13-05: Corrected in place, and disclosed.** `exactly 2` → the measured value, `exactly 4` → the
  measured value, nothing else on either line; both edits recorded in the phase's disclosure document
  with before/after and the measuring command. This is D11-07's route, and it is the right one here
  **because the text is genuinely false** — which is precisely the distinction D12-12 drew when it
  declined in-place editing for prose that was merely under-specified.
  *Rejected — appended dated correction note:* D12-12 already weighed this and called it
  resolution-by-supersession leaving a reader needing two passages; and there, unlike here, the
  original was not false.
  *Rejected — correct in place with no separate disclosure:* inconsistent with D13-08's decision to
  disclose the GOV-03 edits, and that inconsistency would itself be a finding.

- **D13-06: The criterion keeps its `exactly` form and states the true count.** `exactly` is what
  makes an over-collection detectable at all — a floor would have silently absorbed both drifts and
  W-3 would never have been found. GOV-02 asks for the counts to be correct, not for the criterion's
  shape to change. These are acceptance criteria in *closed* plans: nothing re-runs them, so future
  drift is a documentation fact, not a failing gate.
  *Rejected — convert to `at least N`:* matches the `collects at least` form used 25 times
  project-wide, including two lines above the wrong one in `09-05` itself, and is drift-proof by
  construction. Declined because it weakens a closed plan's criterion to make a documentation error
  unrepeatable, and the over-collection it would hide is exactly the signal that caught this.
  *Rejected — state both measured and intended:* rewrites more of a closed criterion's text than the
  fix needs; GOV-02's own constraint is that the diff show only the count changed.

- **D13-07: Sweep all 26 `collects exactly N` criteria and correct every one that is wrong.** W-3
  audited 2 of 26. The sweep is one `--collect-only` run per selector. Closing the two W-3 names
  while leaving 24 unmeasured would repeat the exact pattern this milestone exists to end — finding a
  defect class by hand, twice.
  **Note the deliberate asymmetry with D13-03:** GOV-01 records rather than repairs because repair
  there means *authoring new tests* into a closed phase; GOV-02 corrects because the repair here is a
  bounded documentation-text edit of the requirement's own class. A planner must not "harmonise"
  these two into one rule.
  *Rejected — the two W-3 names only:* GOV-02's literal scope and the smallest closed-record diff,
  but it leaves 24 criteria in the same class unmeasured, including Phase 11's five written this
  milestone against a suite that has since grown.
  *Rejected — sweep and report, correct only the two:* consistent with D13-03, but it leaves known-
  wrong text standing when the correction costs two characters.

- **D13-08: No in-suite gate pins the counts. The dated sweep table is the record, and it must say
  so plainly.** Two reasons, both hard. (1) A gate would have to run pytest inside pytest, and
  `pyproject.toml`'s `addopts` pin `--basetemp=.pytest-temp`; a nested run shares that path with its
  own parent and can delete the outer run's live `tmp_path`. That is a measured hazard in this tree,
  not a theoretical one. (2) These are criteria in *closed* plans; nothing re-runs them, so a red
  suite would signal only that an unrelated test was added.
  **Consequence the plan must carry:** wherever the sweep table or a threat register describes this,
  it must state that **no gate enforces these counts** rather than implying one — the exact failure
  shape CLAUDE.md's threat-model rule was written for, and the same discipline D12's *"say plainly
  what is manual"* applied to the ruff command.
  *Rejected — a pinned-count gate:* strongest durability, but needs the nested-pytest subprocess
  above and makes adding any test to Phases 9–11 a red suite for a documentation reason.
  *Rejected — a static `-k`-expression resolver:* genuinely avoids the basetemp hazard, but
  reimplementing pytest's `-k` boolean-expression semantics to be authoritative about a count is a
  new engine with its own drift, built for closed plans.

### GOV-03 — the v2.0 SUMMARY frontmatter

- **D13-09: The field is `requirements-completed` (hyphen). The requirement documents are corrected,
  not the tree.** REQUIREMENTS.md and ROADMAP.md both write `requirements_completed` (underscore),
  which matches **nothing on disk**. The hyphen form is carried by every SUMMARY across six phases,
  including all of Phases 10–12 written this milestone. Phase 13 fills the hyphen field and appends a
  dated note recording that the underscore spelling was a transcription slip, never the field.
  *Rejected — rename the field to the underscore:* silently rewrites the frontmatter key in ~30
  shipped records across six phases for a cosmetic gain, and breaks anything already reading it.
  *Rejected — write both keys:* two keys that can disagree is the drift shape D10-01 and D11-02 exist
  to prevent.

- **D13-10: A REQ-ID is written into a SUMMARY's frontmatter only when that file's own body, prose,
  or tags already name it and state what it delivered — with the passage cited per file.** The field
  then becomes a machine-readable index of what the record *already says*, not a new claim
  retroactively attributed. Anything the body does not support stays out and is listed as an
  unfillable gap.
  *Rejected — take the mappings from `v2.0-MILESTONE-AUDIT.md`'s traceability table:* authoritative
  and complete by construction, but it imports one document's after-the-fact judgement into 24 others
  as if each had declared it at the time, making the audit unfalsifiable by the records it was
  derived from.
  *Rejected — copy each plan's own stated requirements:* a plan states intent, a SUMMARY states
  outcome, and the two diverge exactly when a plan under-delivered — the case the field exists to
  surface.

- **D13-11: Frontmatter-only edits, disclosed in a standalone `13-COVERAGE-RECORD.md`.** It names
  every file touched, the REQ-IDs written into it, the body passage each rests on, and every file
  left empty with the reason — following D11-07 and `10-BOUNDARY-DECISIONS.md` §6's precedent that
  editing shipped planning prose is governance-sensitive and must be disclosed in one citable place.
  It also carries the coverage arithmetic ROADMAP SC3 asks for.
  *Rejected — dated notes inside each SUMMARY:* disclosure lands where the reader is, but it scatters
  the record across 24 files so nobody can see the coverage picture, and it edits each file's body as
  well as its frontmatter.
  *Rejected — no disclosure, on the grounds that frontmatter is metadata:* 24 files edited with no
  written trace is precisely what a later audit cannot distinguish from drift.

- **D13-12: Evidence beats ROADMAP SC3's "non-empty". SC3 is corrected in place, with disclosure.**
  SC3 demands every one of the 24 SUMMARYs carry a **non-empty** field, but some v2.0 plans genuinely
  completed no requirement — they built schemas, fixtures, or test scaffolding for later plans. Fill
  what each body supports; such a plan keeps `[]`, and `13-COVERAGE-RECORD.md` names it and says what
  it delivered instead. SC3's "non-empty" clause is then corrected in place and disclosed (the D11-07
  route, used because the criterion as written is *false about the work*, not merely under-specified).
  **SC3's load-bearing half is unchanged and must still be met exactly: all 14 v2.0 REQ-IDs appear
  across the set, with none orphaned.**
  *Rejected — meet SC3 verbatim by attributing every plan to some requirement:* manufactures
  "completed" claims for enabling work, making the field less usable as a coverage signal — the
  opposite of GOV-03's stated purpose.
  *Rejected — add a second "contributed-to" key:* more expressive, but it invents a project-wide
  frontmatter key mid-milestone that no requirement or tool asks for.

- **D13-17: `07-VERIFICATION.md`'s Requirements Coverage row is admissible evidence under D13-10.
  ADAPT-02..05 are filled; SC3's "none orphaned" half survives intact.** Added 2026-09-07 after
  `13-RESEARCH.md` § Concerns C-1 measured a collision D13-10's framing did not anticipate: every
  Phase 7 adapter SUMMARY (`07-03`…`07-08`, `07-10`) carries a first-person disclaimer in its own
  body — *"names requirements this plan contributes to, not requirements it completes… Completion
  is settled at phase verification once every contributing plan has landed, not per-plan."* Read
  literally, D13-10's "that file's own body … states what it delivered" leaves `ADAPT-02`,
  `ADAPT-03`, `ADAPT-04` and `ADAPT-05` with no honest host, which would orphan 4 of the 14 and
  break the one half of SC3 that D13-12 deliberately left standing.
  **Put to the developer on 2026-09-07, who selected "Admit the phase-verification row as
  evidence."** D13-10's evidence rule is therefore widened by exactly one admissible source: the
  per-requirement row in that phase's own `*-VERIFICATION.md` Requirements Coverage table, which
  names its Source Plan(s) and its evidence. Each of `ADAPT-02..05` is written into the
  `requirements-completed` frontmatter of **every** SUMMARY that row names as a Source Plan, citing
  the `07-VERIFICATION.md` row as the passage. The five clean orphans (`IDENT-01`→`08-03`,
  `IDENT-02`→`08-05`, `IDENT-03`→`08-06`, `REF-02`/`REF-03`→`08-07`) are unaffected and still rest
  on their own bodies' unhedged language, per D13-10 unmodified.
  **Consequence the plan must carry:** this creates a visible contradiction inside seven shipped
  files — `07-04-SUMMARY.md` will carry `requirements-completed: [ADAPT-03]` in frontmatter directly
  above a paragraph stating it does not complete ADAPT-03. `13-COVERAGE-RECORD.md` must disclose
  that contradiction **per file**, quoting the disclaimer verbatim and naming the
  `07-VERIFICATION.md` row that overrides it, so a later reader finds the reconciliation rather than
  the discrepancy. A silent fill here would be indistinguishable from the manufactured-claim shape
  D13-10 exists to prevent.
  *Rejected — accept 4 orphans and correct SC3's "none orphaned" clause too:* the D11-07 route
  D13-12 already used on this same criterion's other clause, and the reading most faithful to
  D13-10's text, but D13-12 explicitly preserved this half and the developer declined to move it.
  *Rejected — defer to a second blocking checkpoint at execute time:* would put the passages in the
  developer's hand before the fill, but it adds a second non-delegable checkpoint to a phase that
  already carries GOV-04's, and the question was answerable now.

### GOV-04 — the CERT-03 re-put

- **D13-13: Phase 13 re-puts CERT-03 and nothing else. The written scope holds.** The 2026-09-03
  decline recorded in `09-07-SUMMARY.md` reads *"I will decline to rule on all four. These decisions
  will be deffered until a future maintainance/cleanup milestone."* — and this is that milestone,
  which made the scope of "all four" a genuine question. **Put to the developer on 2026-09-07, who
  selected "CERT-03 only — the written scope holds."** D4-15, D5-13 and D7-02 stay terminal exactly
  as recorded; the Phase 9 no-re-presentation gates stay green and unwidened; REQUIREMENTS.md
  § Out of Scope, written 2026-09-03 with that decline in front of it, already made this call.
  *This is a scoping selection, not a ruling on any of the four judgements.* No agent inferred it.
  *Rejected — re-put all four:* the reading the 2026-09-03 wording most directly supports, but it
  would require amending REQUIREMENTS.md § Out of Scope in writing first and giving the Phase 9
  re-presentation gates a scoped sibling.
  *Rejected — re-put CERT-03 and flag the other three in writing:* nothing would be re-presented and
  no gate would move, but the developer chose the plain scope instead.

- **D13-14: A new `13-CERTIFICATION-RECOMMENDATION.md`. The Phase 9 document is left exactly as it
  was at its checkpoint.** `09-CERTIFICATION-RECOMMENDATION.md` is the artifact `09-07-SUMMARY.md`
  records the developer having read end to end before declining. Phases 10–12 changed the gate itself
  — three fail-opens closed — so re-measuring is not a row refresh; it is a different document. A new
  one supersedes by citation and leaves what was actually seen reconstructable.
  **Consequence the plan must carry:** `tests/test_portfolio_certification_record.py:67` pins
  `RECOMMENDATION_PATH = PHASE_NINE_DIR / "09-CERTIFICATION-RECOMMENDATION.md"` **by path**, and the
  recommendation-only marker gate, the three-closed-judgements gate and T-9-t's
  every-§1-row-names-its-command gate all ride on that constant. Phase 13 must ship **copy-and-scope
  siblings** for its own document — never widen the Phase 9 constant or its gates.
  *Rejected — update the Phase 9 document in place:* GOV-04's word is "updated", and this exact file
  has in-place precedent (its §1 full-suite row was re-measured post-checkpoint, 1155 → 1162, with
  the prior figure preserved in the row's own note rather than overwritten), and it would keep all
  three shipped gates covering it with zero new test surface. Declined because this time most rows
  move, and a second checkpoint would then rest on a document whose Phase 9 identity had been
  rewritten twice.
  *Rejected — new document plus a superseded-by pointer in the old one:* best navigation, but it
  edits a closed, checkpoint-bearing record for a convenience.

- **D13-15: The response is recorded under a ruling heading in the executing plan's own
  `13-NN-SUMMARY.md`, classified by a copy-and-scope four-state classifier.** The classifier is
  scoped to that heading and to Phase 13's own SUMMARY surface, copied in structure from
  `tests/test_portfolio_certification_record.py` — which was itself copied from
  `tests/test_d8_closure_checkpoint_d4_15.py`. Phase 9's gate scopes to Phase 9's own ruling heading
  and SUMMARY surface, so it neither covers a Phase 13 record nor needs touching. Two copies is what
  this project's precedent has already chosen, twice. The four states are `RULED` / `NOT PERFORMED` /
  `PARTIAL` / `DEFECT`, per ROADMAP SC4.
  *Rejected — record the ruling inside `13-CERTIFICATION-RECOMMENDATION.md`:* one artifact for a
  reader, but it puts a ruling record inside a document whose entire identity is *"RECOMMENDATION
  ONLY — no ruling is recorded in this document"*, which the marker gate exists to keep true.
  *Rejected — a hand-written four-state record with no classifier:* the classifier is what makes a
  fabricated or malformed ruling detectable (T-9-r, T-9-f), and this is the one point in the phase
  where that discipline is load-bearing.

- **D13-16: The checkpoint task is held inline by the orchestrating session and the plan says so.**
  The task is marked non-delegable, with the Phase 9 rationale restated in the plan: the developer's
  response exists only in the orchestrating session's own transcript, and any paraphrase introduced
  in transit is indistinguishable from an invented ruling. Every other Phase 13 task runs under
  `gsd-executor` as normal. This is precedent — `09-07-SUMMARY.md`'s deviation record chose it after
  Phase 2 measured the cost.
  *Rejected — delegate with verbatim relay:* the precise mechanism CLAUDE.md § "Never re-open a
  genuinely-performed checkpoint" documents as having caused a subagent monitor to flag a genuine
  ruling as fabricated.
  *Rejected — hold it inline without writing the constraint down:* same outcome this time, but a
  practice nothing records is the unenforced-claim shape this milestone exists to close, and the next
  session would not know.

### Claude's Discretion

- **Plan and wave decomposition.** How GOV-01..04 split into plans, and their ordering. GOV-04's
  re-measurement should come last so its figures reflect everything Phase 13 itself lands.
- **Document consolidation.** Whether `13-COVERAGE-RECORD.md`, the `-k` sweep table, and GOV-01's
  written verification record are one document or three. D13-11 requires the GOV-03 disclosure be
  standalone and citable; the other two may join it or stand apart, at the planner's judgement.
- **Register shape for `07-SECURITY.md`.** Whether it enumerates all 53 distinct `T-7-NN` IDs
  one-per-row (Phase 8's shape, 67 rows) or condenses into lettered groups (Phase 9's shape, 24
  rows). The auditor's call. Note `T-7-23` is absent from the range and should be stated as absent
  rather than passed over.
- **Where the new test files live and what they are named.** Subject to the D12-19 constraint below.
- **Full-suite run budget.** Not pre-set. This suite has measured between 8.5 and 30 minutes in this
  same tree on the same day; the last measured figure is **1291 passed / 0 failed in 425.71s at
  commit `ca043e7122`**. Budget pessimistically and prefer targeted per-file runs, as plans
  `12-15..12-18` did.
- **Symbol-form citations, not line numbers,** in any comment or docstring this phase writes
  (D11-04, plan `10-10`).

</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Governing constraints — read first
- `CLAUDE.md` — the threat-model rule (a mitigation must name its enforcing check, or carry `accept`
  with a rationale); the two environment invariants (**interpreter binding** T-1-28 —
  `./.venv/Scripts/python.exe`, never bare `python`; **protected worktree** T-1-11 — no `git clean`,
  `reset`, `stash`, `checkout --`, no repo-wide `ruff check`); the milestone scope constraint; and
  § Critical anti-patterns, in particular **"Never re-open a genuinely-performed checkpoint"**, which
  governs D13-13, D13-14 and D13-16. **Append-only** if it is ever edited — it is line-number-cited
  from `03-RESEARCH.md`.
- `.planning/REQUIREMENTS.md` § "Governance Coverage" (GOV-01..04) and § "Out of Scope" — the latter
  names ruling on CERT-03, re-presenting D7-02/D4-15/D5-13, repo-wide lint, gate-widening, and Wave
  2D work as out of scope. D13-13 records the developer resolving its tension with the 2026-09-03
  decline in favour of this document.
- `.planning/ROADMAP.md` § "Phase 13: Governance Coverage" — the goal and four success criteria. Note
  **D13-12 corrects SC3's "non-empty" clause**; SC3's all-14-REQ-IDs-appear half is untouched.

### The findings being closed
- `.planning/phases/09-coverage-matrix-portfolio-certification-gate/09-VERIFICATION.md` — **W-3** in
  the frontmatter findings block (*"09-05 Task 2 states 2, collects 3. 09-07 Task 1 states 4,
  collects 5"*), and § 2's adjudication that the right fix is the criteria text, never the test names.
- `.planning/milestones/v1.0-MILESTONE-AUDIT.md` — records `SECURITY.md` absent for phases 3, 4 and 6
  (since produced); GOV-01's Phase 7 gap is the v2.0-side survivor.
- `.planning/milestones/v2.0-MILESTONE-AUDIT.md` — the v2.0 tech-debt block, and the traceability
  table **D13-10 deliberately declines to use** as the evidence source for frontmatter.
- `.planning/milestones/v2.0-REQUIREMENTS.md` — the authoritative list of the 14 v2.0 REQ-IDs
  (ADAPT-01..05, IDENT-01..03, REF-01..03, CERT-01..03) that GOV-03's coverage check must account for.

### GOV-01 surface
- `.planning/phases/07-stream-evidence-readers/07-01-PLAN.md` … `07-10-PLAN.md` — the ten
  `<threat_model>` registers the audit consumes. 53 distinct IDs, 96 row occurrences.
- `.planning/phases/09-coverage-matrix-portfolio-certification-gate/09-SECURITY.md` — **the model**:
  24 condensed rows, a `## Verification Method` table, three Findings recorded and not repaired, and
  a two-entry Accepted Risks Log. The shape D13-01/02/03 point at.
- `.planning/phases/08-identity-preservation-non-substitution/08-SECURITY.md` — the alternative
  shape: 67 rows one-per-threat, plus an `## Unregistered Flags` section and a re-audit block.
- `.planning/quick/260828-cvw-add-the-missing-t-1-19-grep-gate-and-t-1/` — what happened the last
  time a register was found citing checks that did not exist (Phase 1, T-1-19 and T-1-22).

### GOV-02 surface
- `.planning/phases/09-coverage-matrix-portfolio-certification-gate/09-05-PLAN.md:228` — the
  `-k "disjoint or another_streams_authority"` criterion stating `exactly 2`.
- `.planning/phases/09-coverage-matrix-portfolio-certification-gate/09-07-PLAN.md:183` — the
  four-needle criterion stating `exactly 4`.
- `.planning/phases/09-coverage-matrix-portfolio-certification-gate/09-SECURITY.md` — **T-9-p**,
  whose mitigation cell cites the test names verbatim. This is why the names must not change.

### GOV-04 surface
- `.planning/phases/09-coverage-matrix-portfolio-certification-gate/09-CERTIFICATION-RECOMMENDATION.md`
  — the document being superseded. Read its § 1 for the row-names-its-command discipline (T-9-t) and
  its § 3 for how the three closed judgements are cited without being re-presented. **Not edited by
  this phase** (D13-14).
- `.planning/phases/09-coverage-matrix-portfolio-certification-gate/09-07-SUMMARY.md` — the
  2026-09-03 checkpoint record: the verbatim decline, the `RULING NOT PERFORMED` shape, the
  inline-execution deviation note (D13-16's precedent), and the post-checkpoint §1 re-measurement
  note. **Read before writing anything about that checkpoint. Do not re-rule it, do not re-verify
  it, do not treat it as suspect.**
- `tests/test_portfolio_certification_record.py` — the gate to copy and scope, never widen. Key
  symbols: `RECOMMENDATION_PATH` (`:67`, path-pinned to the Phase 9 file), `VERBATIM_MARKER` /
  `NOT_PERFORMED_MARKER` (`:655-656`), the four-state `_summary_state` classifier and its seven state
  controls, `_phase_nine_governance_record_documents`,
  `test_the_phase_nine_documents_do_not_re_present_a_closed_judgement` (`:546`) and its three-leg
  non-vacuity control.
- `tests/test_d8_closure_checkpoint_d4_15.py` — the original four-state classifier, and the source
  the Phase 9 one was copied from. The precedent that two scoped copies is the house answer.

### Precedent for the patterns this phase reuses
- `.planning/phases/10-envelope-boundary-agreement/10-BOUNDARY-DECISIONS.md` — §6, the
  edit-shipped-prose-and-disclose precedent D13-05 and D13-12 both invoke; and the standalone-
  decision-record shape D13-11 copies.
- `.planning/phases/11-controls-that-actually-enforce/11-CONTROL-DECISIONS.md` — the second instance
  of that shape, and D11-07's rule that editing shipped planning prose is governance-sensitive.
- `.planning/phases/11-controls-that-actually-enforce/11-CONTEXT.md` — D11-02 (two independent
  derivations pinned to each other), D11-04 (symbol-form citations).
- `.planning/phases/12-lint-enforcement/12-CONTEXT.md` — **D12-19** (a new test file must be named
  outside the `aa4_` / `test_aa4_` prefixes or `_derive_aa4_suite_surface()` discovers it and the
  import-closure gate changes behaviour) and D12-12 (the under-specified-vs-false distinction D13-05
  turns on).
- `.planning/phases/10-envelope-boundary-agreement/10-CONTEXT.md` — D10-01 (derived oracle pinned by
  `==`), D10-04 (mandatory non-vacuity control).

</canonical_refs>

<code_context>
## Existing Code Insights

### Measured Baseline (measured 2026-09-06/07; re-measure at plan time before relying on it)

Every figure here was obtained by running the command in this tree under
`./.venv/Scripts/python.exe`, not read from a prior document. Re-measure before use — the tree moves.

**GOV-01 — Phase 7's threat surface**

| Fact | Measured |
|---|---|
| Distinct `T-7-NN` IDs across the ten plans | **53** (`T-7-01`…`T-7-54`; **`T-7-23` is never used**) |
| Total row occurrences | **96** (some IDs recur across plans, e.g. T-7-21 in `07-04` and `07-05`) |
| Per-plan row counts | 10, 13, 11, 8, 9, 9, 8, 11, 9, 8 for `07-01`…`07-10` |
| Phase 7 artifacts present | PLAN/SUMMARY ×10, RESEARCH, REVIEW, VERIFICATION, VALIDATION, PATTERNS, CONTEXT, DISCUSSION-LOG, ANCHOR-FRAGILITY-RECOMMENDATION — **no SECURITY.md** |
| Phases carrying a `SECURITY.md` | 1, 2, 3, 4, 5, 6, 8, 9 — eight of nine. Phase 7 is the only gap |
| `SECURITY.md` sizes | 196 / 743 / 683 / 733 / 437 / 1049 / 360 / 230 lines (phases 1,2,3,4,5,6,8,9) |

Most Phase 7 mitigation cells already name a check in `file.py::test_name` form, several also naming
the plan and task that created it — so D13-02's resolver is mechanical, not judgemental.

**GOV-02 — the `-k` counts, re-measured 2026-09-06 under `--collect-only`**

| Criterion | States | Collects |
|---|---|---|
| `09-05` Task 2 — `-k "disjoint or another_streams_authority"` | `exactly 2` | **3** |
| `09-07` Task 1 — `-k "needles_each_fire or checkpoint_plan_detector or at_least_one_checkpoint_plan or defect_in_a_later_plan"` | `exactly 4` | **5** |

W-3's figures still hold after Phases 10–12. Project-wide: **26** `collects exactly N` criteria
(7 files in Phase 9, 1 in Phase 10, 5 in Phase 11) and **25** `collects at least N`. D13-07 sweeps
all 26.

**GOV-03 — the 24 v2.0 SUMMARYs**

| Fact | Measured |
|---|---|
| Real frontmatter key | **`requirements-completed`** (hyphen) — REQUIREMENTS.md and ROADMAP.md both write the underscore form, which matches nothing on disk |
| Absent entirely (9) | `07-01`, `07-09`, and **all seven** of Phase 8 (`08-01`…`08-07`) |
| Present but `[]` (9) | `07-03`, `07-04`, `07-05`, `07-06`, `07-07`, `07-08`, `07-10`, `09-02`, `09-06` |
| Non-empty (6) | `07-02` `[ADAPT-01, REF-01]`; `09-01` `[CERT-01, CERT-02, CERT-03]`; `09-03` `[CERT-01]`; `09-04` `[CERT-02]`; `09-05` `[CERT-02]`; `09-07` `[CERT-03]` |
| Distinct REQ-IDs named | **5 of 14** — ADAPT-01, REF-01, CERT-01, CERT-02, CERT-03 |
| Orphaned REQ-IDs (9) | ADAPT-02, ADAPT-03, ADAPT-04, ADAPT-05, IDENT-01, IDENT-02, IDENT-03, REF-02, REF-03 |

**The evidence D13-10 needs mostly already exists inside the files.** A prose/tag scan finds REQ-IDs
named in bodies that declare nothing in frontmatter — `08-07-SUMMARY.md` names IDENT-01/02/03 and
REF-02/03; `07-05` names ADAPT-04, IDENT-02, IDENT-03, REF-01; `07-07` names ADAPT-01/03/04/05.
Phases 10–12 all carry the field correctly, so v2.0 is the only affected population.

### Reusable Assets
- **`tests/test_portfolio_certification_record.py`** — the four-state classifier, the `VERBATIM_MARKER`
  / `NOT_PERFORMED_MARKER` discipline, the anti-fabrication sweep, the closed-judgement
  re-presentation sweep with its three-leg control, and the bounded-section exclusion. D13-15 copies
  and scopes this; it is not widened.
- **Plan `10-08`'s cross-file citation resolver** and **plan `10-10`'s AST citation gate** (in
  `tests/test_portfolio_envelope_boundary_agreement.py`) — a stem-aware `\btest_[a-z0-9_]+`
  extractor resolved against a declared source-file set, with four non-vacuity legs, plus the
  line-citation ban and module-symbol resolution gate. D13-02's resolver copies this shape.
- **`09-SECURITY.md`'s `## Verification Method` table** — the written-record format D13-02's second
  half should follow.
- **`10-BOUNDARY-DECISIONS.md` / `11-CONTROL-DECISIONS.md`** — the standalone disclosure-record shape
  `13-COVERAGE-RECORD.md` copies.

### Established Patterns
- **A mitigation must name its enforcing check** (CLAUDE.md). This phase both *obeys* the rule in its
  own threat model and *audits* Phase 7 against it (GOV-01).
- **Copy-and-scope, never widen** (Phase 9; D12-13/D12-14/D12-19). Binding on D13-14 and D13-15.
- **Mandatory synthetic non-vacuity control** on any predicate a gate depends on (D10-04, D11-02).
- **Derive, never enumerate** (D10-01, D11-02) — the resolver's surface, and GOV-03's valid-REQ-ID
  set, should be derived from their source documents rather than hand-listed.
- **Say plainly what is manual** (Phase 12 § Specific Ideas). Binding on D13-08.
- **An agent may prepare; it may not rule**, and it may not un-record a ruling that was given.

### Integration Points
- **New test files must be named outside the `aa4_` / `test_aa4_` prefixes** unless the surface
  effect is intended — `_derive_aa4_suite_surface()` (`tests/test_aa4_suite_offline.py`) keys
  membership on exactly that prefix (D12-19). `tests/test_lint_line_length_regression.py` is the
  precedent name shape.
- **The E501 gate is now live.** Every line this phase writes in a tracked `.py` under `src/` or
  `tests/` is enforced at 100 columns by `tests/test_lint_line_length_regression.py` and by ruff
  config. Phase 12 closed with exactly **12 named, argued residuals**; do not add a thirteenth, and
  **no new `# noqa: E501`** — `test_the_only_ruff_suppression_is_the_documented_one` would turn red.
- **`tests/test_portfolio_certification_record.py:67`'s `RECOMMENDATION_PATH`** is path-pinned to the
  Phase 9 file. A Phase 13 recommendation document is outside it, in both directions — it gets no
  coverage from those gates, and it triggers none of them. D13-14's siblings are what close that.
- **Editing `09-05-PLAN.md` and `09-07-PLAN.md`** (D13-05) touches files inside Phase 9's own
  governance surface. `test_the_phase_nine_documents_do_not_re_present_a_closed_judgement` sweeps
  `*-SUMMARY.md` only, so plan-file edits are outside it — but confirm before editing, not after.
- **`/gsd:secure-phase 7`** writes `07-SECURITY.md` into a phase directory whose ten SUMMARYs are
  also GOV-03's edit targets. Sequence so the two do not collide.

</code_context>

<specifics>
## Specific Ideas

- **The asymmetry between D13-03 and D13-07 is deliberate and must survive planning.** GOV-01 records
  rather than repairs, because repairing means authoring new tests into a closed phase. GOV-02
  corrects rather than records, because the repair is a two-character documentation edit of exactly
  the class the requirement names. A planner or reviewer who "harmonises" these into one rule has
  changed the phase.

- **Do not quote W-3's figures; re-derive them.** They were re-measured on 2026-09-06 and still hold
  (3 not 2, 5 not 4) — but Phase 13 itself may add tests, and the sweep must run against the tree at
  the time it is written. The same discipline LINT-03 applied to W6, which turned out to understate
  its population by 8.7×.

- **`13-COVERAGE-RECORD.md` must name what it could not fill.** The valuable half of GOV-03 is not
  the 24 filled fields; it is the honest list of plans whose bodies do not support any REQ-ID, and
  the statement that SC3's "non-empty" was corrected because of them. A silently-complete coverage
  table is indistinguishable from a manufactured one.

- **§1 of the new recommendation must name the command behind every figure**, as
  `09-CERTIFICATION-RECOMMENDATION.md` §1 does — that attribution is T-9-t's whole point, and it is
  what makes a wrong figure falsifiable in one command. The re-measurement must cover the repaired
  gate: the three fail-opens closed on 2026-09-03, plus everything Phases 10–12 landed.

- **The recommendation must be non-binding on its face**, carrying the `RECOMMENDATION ONLY` marker
  in the shape the Phase 9 document uses, so that a Phase 13 copy-and-scope marker gate has something
  to assert.

</specifics>

<deferred>
## Deferred Ideas

- **Repairing any Phase 7 threat row whose enforcing check does not exist.** D13-03 records; it does
  not repair. The Findings `07-SECURITY.md` opens are the schedulable artifact — the Phase 1
  precedent is quick task `260828-cvw`, which closed two such rows well after the phase.
- **Re-putting D4-15, D5-13, or D7-02.** Terminal, and D13-13 confirms the written scope holds. Not
  a Phase 13 item and not a Phase 14 item without a fresh developer decision.
- **Retro-filling `requirements-completed` across v1.0's Phases 1–6 SUMMARYs.** GOV-03 scopes to
  v2.0's 24. The same gap plausibly exists in v1.0 and was not measured here.
- **A continuous gate over the 26 `collects exactly N` criteria.** D13-08 declined it on the nested-
  pytest basetemp hazard. If `--basetemp` isolation is ever solved for nested runs, this becomes
  cheap and worth revisiting.
- **The remaining v1.0 `tech_debt` items.** Phase 14 (DEBT-01/02) triages them. Do not pre-empt its
  dispositions.
- **Making `requirements-completed` a milestone-close gate** (every REQ-ID in the milestone appears
  in at least one SUMMARY, checked automatically at `complete-milestone` time). The natural home for
  GOV-03's coverage check once it exists, but it is tooling work outside this milestone.

</deferred>

---

*Phase: 13-Governance Coverage*
*Context gathered: 2026-09-07*
