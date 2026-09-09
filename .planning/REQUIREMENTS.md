# Requirements: Hayes Verify — Maintenance/Cleanup

**Defined:** 2026-09-03
**Milestone:** v2.1 Maintenance/Cleanup
**Core Value:** A missing target identity, reviewer authority, evidence, runtime binding, or
execution authorization must always produce a governed stop — never an inferred PASS or FAIL.

## Where these come from

Unlike v1.0 and v2.0, this milestone's requirements are not derived from a product goal. Every one
discharges a specific, already-diagnosed finding with a named file, a named line, and a written
record. Sources:

| Source | Findings drawn from it |
|---|---|
| [`milestones/v2.0-MILESTONE-AUDIT.md`](./milestones/v2.0-MILESTONE-AUDIT.md) | GAP-1, GAP-2, WARNING-1 |
| [`phases/09-.../09-REVIEW.md`](./phases/09-coverage-matrix-portfolio-certification-gate/09-REVIEW.md) | WR-07 and the remaining warning/info set |
| [`phases/09-.../09-VERIFICATION.md`](./phases/09-coverage-matrix-portfolio-certification-gate/09-VERIFICATION.md) | W-2, W-3 |
| [`phases/09-.../09-SECURITY.md`](./phases/09-coverage-matrix-portfolio-certification-gate/09-SECURITY.md) | Finding 1's carried-forward clause |
| [`milestones/v1.0-MILESTONE-AUDIT.md`](./milestones/v1.0-MILESTONE-AUDIT.md) | W6 and the 10 remaining `tech_debt` items |

**The organising lesson.** v2.0's sharpest finding was not a missing control but a *present* one
that could not fail against the input that mattered — and the audit found two more of that class the
same day (`MODULE_NAME_BY_STREAM` read by no code path; `_REASON_PREFIX_BY_STREAM` crediting a
cross-check that does not exist). Several requirements below therefore ask not just for a fix but
for the *continuous* check that would have caught it.

## v2.1 Requirements

### Envelope Boundary Agreement — closes GAP-1, W-2

- [x] **BOUNDARY-01**: The coverage matrix and the certification gate agree on what a well-formed
      envelope is. For every field either module reads, degrading that field (absent, empty,
      wrong-typed) produces a refusal from **both** or acceptance by both — never acceptance by one
      and refusal by the other. The four known divergences (`identity`, `citations`,
      `anchor_status` member types, `stream_recorded_state` entry count) are closed in whichever
      direction is correct for each, with the choice stated
- [x] **BOUNDARY-02**: `BLOCKING_RECORDED_STATUS`'s check-4 arm is reachable for all three streams,
      or its unreachability for ruby and cpp3 is enforced by a check rather than contained by two
      `==` pins and a comment. The D9-05 verdict-token sweep that forced the empty tuples is not
      weakened to achieve this
- [x] **BOUNDARY-03**: A test drives every field the gate reads through absence and emptiness, not
      only through wrong values — the discipline v2.0's Finding 1 identified as missing. Its
      non-vacuity control proves the sweep fires

### Controls That Actually Enforce — closes WARNING-1, GAP-2

- [x] **CONTROL-01**: `stream_portfolio_reader._REASON_PREFIX_BY_STREAM` is genuinely cross-checked
      against the adapters' own constants, so a typo in one prefix turns a test red. Its comment
      describes what the check actually does. The table gates `_verify_envelope_provenance` in
      production, so this is a live control, not documentation hygiene
- [x] **CONTROL-02**: IDENT-03's production wiring is resolved in exactly one direction and stated
      once: either `evaluate_claim` acquires a production caller, or its test-tier-only consumption
      is recorded as the deliberate design in a single place, with the protection that *does* run in
      production named. `09-CONTEXT.md:391-394` and `09-02-PLAN.md:110-118` no longer contradict
      each other
- [x] **CONTROL-03**: A continuous check proves that every module-level constant a `portfolio_*` or
      `stream_*` module documents as cross-checked, duplicated-then-verified, or otherwise enforced
      is read by at least one code path or asserted by at least one test. This is the CR-03 /
      WARNING-1 class made executable rather than found twice by hand

### Lint Enforcement — closes WR-07, and v1.0's W6

- [x] **LINT-01**: `ruff` enforces the `line-length = 100` this project declares. E501 is selected,
      and a test or documented command proves the setting is live rather than inert
- [x] **LINT-02**: The over-length lines E501 surfaces are corrected, scoped to files this milestone
      touches plus the Phase 9 surface. The protected-worktree rule holds throughout — no repo-wide
      `ruff check --fix`, no bulk reformat of Wave 2D paths
- [x] **LINT-03**: v1.0's W6 is discharged or re-dispositioned with a stated reason. The v1.0 audit
      recorded it as *"NOT DISCHARGED, AND IT GREW"*, re-measured at 47 files — that measurement is
      re-derived against the live tree before anything is claimed about it

### Governance Coverage — closes Phase 7's gap, W-3, and the frontmatter gap

- [x] **GOV-01**: Phase 7 has a `SECURITY.md`, produced the same way Phases 1–6 and 8–9 were, so
      every phase in the project carries one. Its register is verified for enforcing-check
      *existence* as Phase 9's was. (Register produced by plan 13-01, committed `659863d850`.
      Per D13-01 this requirement has two halves; the independent verification half — the
      resolver gate and written record — lands in plans 13-02/13-03. Not checked complete until
      both halves land.)
- [x] **GOV-02**: The two plan acceptance criteria carrying arithmetically wrong `-k` collection
      counts (09-05 Task 2, 09-07 Task 1) state the correct counts. The test names are **not**
      changed — threat row T-9-p cites them verbatim
- [x] **GOV-03**: Every v2.0 plan SUMMARY declares the requirement IDs it completed in its
      `requirements-completed` frontmatter, so that field becomes a usable coverage signal. Only 5
      of 14 REQ-IDs are currently named and Phase 8 declares none. *(Dated note, 2026-09-07, plan
      13-06: the underscore-joined spelling this bullet previously used above was a
      transcription slip and was never the field on disk — the hyphen form,
      `requirements-completed`, is carried by every SUMMARY across six phases including all of
      Phases 10-12. This corrects only the spelling; the "Only 5 of 14 REQ-IDs ... declares
      none" clause is a statement of the state at requirement-definition time, 2026-09-03, and
      is left exactly as written — that state is now closed by plans 13-05/13-06; see
      `13-COVERAGE-RECORD.md`.)*
- [x] **GOV-04**: An updated, explicitly non-binding CERT-03 certification recommendation is
      prepared and the question is put, re-measured against the repaired gate and the current suite.
      **No ruling is authored, inferred, or recorded.** The 2026-09-03 decline stands as recorded
      and is not re-opened

      *(Two notes, 2026-09-07, in the same shape as GOV-03's above — original text left exactly as
      written. **First**, the sentence "No ruling is authored, inferred, or recorded" is a
      requirement-definition-time constraint on the **agent**: GOV-04 delivers the recommendation and
      puts the question, and an agent may never author the answer. It is not a claim that no ruling
      exists. A ruling was in fact genuinely given by the developer at plan 13-09's blocking
      checkpoint on 2026-09-07, is recorded verbatim in `13-09-SUMMARY.md`, and classifies `RULED`.
      That ruling stands and is not re-opened. **Second**, this checkbox was flipped to `[x]` by the
      `requirements.mark-complete` SDK call during plan 13-10 and has been reverted to `[ ]`:
      Phase 13's `13-VERIFICATION.md` reads `gaps_found`, SC4 carries a disclosed warning, and plans
      13-11..13-14 are still outstanding. Per this project's convention — the same one plan 12-18
      operated under — re-verification decides completion, not any single plan. Note the asymmetry
      this correction removes: GOV-03 was **fully** verified and is still `[ ]`, so leaving GOV-04
      `[x]` would have marked the weaker of the two complete and the stronger incomplete.)*

### v1.0 Debt Triage — closes the 10 remaining items

- [x] **DEBT-01**: The v1.0 `tech_debt` block's 10 remaining items are re-derived against the live
      tree and each classified as *already closed incidentally*, *still true and actionable*, or
      *still true and correctly accepted*. The v1.0 audit's prose is deliberately not retro-edited,
      so it cannot be trusted as a current statement of what is open
- [x] **DEBT-02**: Every item DEBT-01 classifies as still-true-and-actionable is either discharged
      with its own enforcing check, or re-dispositioned to `accept` with a written rationale. No item
      is left in the ambiguous state that made DEBT-01 necessary

      *(Ticked 2026-09-08 by plan 14-11 Task 2, by hand -- not by `requirements.mark-complete`.
      That SDK helper ticked this same box prematurely twice earlier in this phase, on plan 14-06
      and again on plan 14-09, and both times was reverted with a dated correction (preserved
      below); this tick is made deliberately in this plan specifically to be distinguishable from
      those two in kind, not merely in outcome. It follows from four named, individually-commanded
      evidence conditions, all four run and recorded verbatim in `14-11-SUMMARY.md`: (1) zero rows
      in `14-DEBT-CLOSURE.md` carry `requires-developer-disposition` -- the `Counter` probe over
      the amended document's own parse reports `Counter({'already-closed-deliberately': 9,
      'discharged': 8, 'accept': 2})`, no pending key at all; (2)
      `pytest -k "cites_a_resolvable_test"` against
      `tests/test_governance_coverage_phase_fourteen_debt_closure.py` reports `1 passed`; (3)
      `pytest -k "nonempty_rationale"` against the same file reports `1 passed`; (4)
      `pytest --collect-only -k "validate_evidence_record"` against
      `tests/test_aa4_evidence_contract.py` collects `3` tests (at least 2 required). All four
      conditions held, so this box is ticked from evidence, not from the plans having finished.
      `.planning/ROADMAP.md`'s Phase 14 checkbox is deliberately left unticked by this same plan --
      phase completion is `/gsd:verify-work`'s determination, never this plan's.)*

      *(Preserved: earlier reverted auto-ticks, for the record. Not yet complete after plan 14-06:
      plans 14-01 through 14-06 together discharge V1-02 (W1), V1-03 (W2), and V1-04/V1-05
      (W3/W4) -- three of ten still-true-and-actionable items. `ROADMAP.md`'s Phase 14 plan list
      still named plan `14-07-PLAN.md` (the final 19-row disposition record) as outstanding
      DEBT-02 work. `requirements.mark-complete` ticked this box automatically again on this plan
      (14-06), exactly as it did on plan 14-05 -- corrected per the same known SDK behavior of
      checking a multi-plan requirement box on the first contributing plan rather than the last.
      Still not complete after plan 14-09: 14-07's own final disposition record left V1-12
      outstanding; plan 14-08 discharged it. Plans 14-09 through 14-11 (waves 9-11) are a
      second, distinct gap-closure pass -- not new `tech_debt` items, but findings against the
      phase's own governance gates (`14-REVIEW.md`). Plan 14-09 closed CR-01 (a fence-aware
      `_checkpoint_sections`, plus the negative control its own suite lacked) and WR-02
      (documented and tested as an accepted, fail-closed residual); `requirements.mark-complete`
      ticked this box again on this plan (14-09), the same known SDK behavior noted above --
      corrected rather than left standing, since `STATE.md`'s own position record still read
      "DEBT-02 not complete" and that correction agreed with it.)*

  *(Corrected 2026-09-08: this section's earlier count, and the source-table row above
  naming it, were accurate when authored 2026-09-03: eleven items remained then. Phase 12
  discharged v1.0's W6 under its own named requirement LINT-03 on 2026-09-06, and the count
  was never back-propagated. The live count is 10 today, not that earlier figure —
  recorded here rather than silently amended, per
  `.planning/phases/14-v1-0-debt-triage/14-DEBT-TRIAGE.md`, plan `14-01`'s own triage record
  and this correction's cited evidence.)*

**Coverage:** 15 requirements across 5 categories.

### Authorised work carrying no requirement ID — Phase 13.1 (recorded 2026-09-09)

**The count above is 15 and stays 15. Phase 13.1 is deliberately not a sixteenth requirement.** This
section exists so that a reader who notices an executed v2.1 phase absent from every list above
finds the reason stated, rather than having to infer it or conclude something was lost.

Phase 13.1 (Anchor Durability) executed two plans on 2026-09-07, created two annotated Git tags and
migrated `schemas/stream_manifest.json` — the only repository mutation in this milestone. It
implements none of the fifteen requirements, and could not have: it exists because the developer
volunteered an authorisation alongside their CERT-03 ruling on 2026-09-07, exercising the human
decision D7-02 had explicitly reserved. That postdates this milestone's 2026-09-03 scoping. The work
traces to a **dated decision**, not to a planned requirement.

A retroactive `ANCH-01` was considered and deliberately declined. An agent had fabricated exactly
that ID in `13.1-01-PLAN.md`'s frontmatter, and plan `13.1-02` removed it as a named deliverable
because no such requirement existed. Creating it now would reverse that correction, falsify both
SUMMARYs' accurate `requirements-completed: []` declarations, and restate the milestone's count as
sixteen across roughly ten documents — all to make an org-chart tidier than the history. What
actually happened is that authorised work occurred outside the requirement structure, and that is
what these records say.

Traceability therefore runs through `ROADMAP.md` § Phase 13.1 and
`.planning/phases/13.1-anchor-durability/13.1-D7-02-SUPERSESSION-RECORD.md`, not through this file.
The phase's known residuals — no `13.1-VERIFICATION.md`, no `13.1-VALIDATION.md`, no companion
`13.1-02-PLAN.md`, and no gate able to distinguish a genuine authorisation from an agent-created tag
— are disclosed in the ROADMAP section rather than repaired here.

## Future Requirements

### D9 Request Package — deferred behind v2.1

- **D9-01..03**: Assemble the artifact set a fresh one-run authorization request requires, bound to
  a reconstructed and verified target tuple, with submission remaining a human governance action.
  Deferred because all four of its prerequisites — a fresh attributable authorization, a distinct
  reviewer identity, the reconstructed target tuple, and a provisioned secure-edit helper — are
  outside this repository's power to change. Neither v2.0 nor v2.1 moves it.

## Out of Scope

Every v1.0 and v2.0 exclusion carries forward unchanged. These are the ones this milestone's shape
makes it newly tempting to cross:

- **Ruling on CERT-03** — GOV-04 prepares the recommendation and puts the question. An agent may
  prepare; it may not rule, and it may not record a ruling that was not given. The 2026-09-03
  decline is a genuine, terminal governance record
- **Re-presenting D7-02's anchor exposure** — presented 2026-09-02 and declined. Terminal under
  D3-29/D4-15 semantics. Phase 9 shipped gates specifically against re-presenting a closed
  judgement, and this milestone does not weaken them. The exposure remains recorded as a standing
  hazard in `ROADMAP.md`
- **Re-opening D4-15 or D5-13** — same reasoning, both declined 2026-08-31
- **Creating an anchor ref for the Ruby or C++ commits** — the repair D7-02 declined. It is a
  repository mutation, and the layer's identity is that it creates nothing

  *(Superseded 2026-09-07, recorded 2026-09-09. This entry is left in place because it correctly
  states what was out of scope when this milestone was scoped on 2026-09-03. It was overtaken: on
  2026-09-07 the developer **authorised** creating the anchors, volunteering the decision alongside
  their CERT-03 ruling, and Phase 13.1 created `evidence/ruby-rb6g18-final-closure` and
  `evidence/cpp3-roadmap-closeout` under that authorisation. So the work happened, and it happened
  legitimately — but it happened under a fresh human authorisation rather than under this milestone's
  scope, which is why this line reads as contradicted rather than as violated. No v2.1 phase
  re-presented the declined question. D7-02's constraint on the **layer** is untouched: nothing in
  `src/` changed and the layer still creates no refs. Phase 13.1 is separately recorded in the v2.1
  milestone audit as having executed outside the requirement structure — it carries no REQ-ID and no
  ROADMAP entry, which remains an open gap. See
  `.planning/phases/13.1-anchor-durability/13.1-D7-02-SUPERSESSION-RECORD.md`.)*
- **Repo-wide lint or format** — LINT-02 is explicitly scoped. `ruff check --fix` across `src`/
  `tests`, or any bulk reformat reaching the 249 untracked Wave 2D paths, is prohibited (T-1-11)
- **Widening any Phase 6/7/8 gate to accommodate this milestone's work** — the non-widening pins
  those phases shipped stay green; copy-and-scope rather than widen, as Phase 9 did
- **Any live run, evidence acquisition, result persistence, GitHub App use, workflow dispatch,
  push, merge, or binding activation** — the standing scope constraint, carried into every future
  milestone until a fresh human authorization changes it
- **Re-deriving, re-running, or re-certifying any stream result** — the layer references. Ruby and
  C++ stay closed and byte-identical
- **Wave 2D evaluator registry work** — unrelated pre-existing workstream in this same worktree

## Traceability

| Requirement | Phase | Status |
|---|---|---|
| BOUNDARY-01 | Phase 10 | Complete |
| BOUNDARY-02 | Phase 10 | Complete |
| BOUNDARY-03 | Phase 10 | Complete |
| CONTROL-01 | Phase 11 | Complete |
| CONTROL-02 | Phase 11 | Complete |
| CONTROL-03 | Phase 11 | Complete |
| LINT-01 | Phase 12 | Complete |
| LINT-02 | Phase 12 | Complete |
| LINT-03 | Phase 12 | Complete |
| GOV-01 | Phase 13 | Complete |
| GOV-02 | Phase 13 | Complete |
| GOV-03 | Phase 13 | Complete |
| GOV-04 | Phase 13 | Complete |
| DEBT-01 | Phase 14 | Complete |
| DEBT-02 | Phase 14 | Complete |

*Filled by the roadmap, 2026-09-03. All 15 requirements mapped to exactly one phase; "Planned" reflects that no plan has executed yet.*

*Corrected 2026-09-09: the DEBT-01 and DEBT-02 rows read `Planned` while their checkboxes above read
`[x]` — a contradiction the v2.1 milestone audit recorded as a stale record. Both rows now read
`Complete`, and the correction is made **only because verification now stands behind them**. Until
2026-09-09 the checkboxes rested on plan evidence alone: `14-VERIFICATION.md` recorded `gaps_found`
at 8/10 and was 11 commits stale, so the audit scored both requirements `unsatisfied` — explicitly
"unverified, not disproven". The re-verification over the post-`14-14` tree records `status: passed`,
10/10 must-haves, closing GE-01 and GE-02. Both were reproduced closed against the live modules by
re-driving their original failure shapes rather than by re-running green suites: the fixture that
previously returned `[True, True, True, False]` for an over-indented fence closer now returns
`[True, True, True, True]` in both governance-gate modules, `line.strip()` is gone from both fence
paths, and `_fenced_line_mask_with_openers` — the hand-duplicated copy GE-02 named — no longer
exists in either. These two rows were edited by hand, not by `requirements.mark-complete`, which
ticked DEBT-02's checkbox prematurely three times during this phase (plans 14-05, 14-06 and 14-09),
each revert preserved in place above.*
