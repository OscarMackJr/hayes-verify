# Phase 6: D8 Gate Closure - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md — this log preserves the alternatives considered.

**Date:** 2026-08-31
**Phase:** 6-d8-gate-closure
**Areas discussed:** Record form & enforcement, The prior-D8-gap list, D4-15 & D5-13 at GATE-02, GATE-05's boundary

*All four offered gray areas were selected for discussion. Six questions were asked; the recommended
option was chosen in every one.*

---

## Record form & enforcement

### Q1 — What form should the D8 closure records take?

| Option | Description | Selected |
|--------|-------------|----------|
| Markdown + pinned artifact | Human-readable review + readiness docs satisfy "reviewer can read"; a committed JSON artifact with schema and golden-comparison gate pins claims that can drift. Reuses the D4-03/D5-15 shape shipped three times here. | ✓ |
| Markdown records only | Two prose documents, no new artifact or gate. Fastest. Risk: CLAUDE.md's own rule — prose asserting a control reads exactly like a control. | |
| Artifact + schema + gate only | Everything machine-checkable, review record generated from the artifact. Strongest enforcement, but GATE-01's "reviewer can read a record" gets thin. | |

**User's choice:** Markdown + pinned artifact
**Notes:** Resolves the tension between GATE-01 (a record a reviewer *reads*) and GATE-03/04 (claims that silently drift). → D6-01

### Q2 — How much of the artifact should be derived from the tree versus written by hand?

| Option | Description | Selected |
|--------|-------------|----------|
| Derive what's derivable, pin the rest | Ledger fields from the authorization record; module scope verdicts from existing purity gates; ruling states from SUMMARYs via the checkpoint classifier. Gap dispositions and the scope judgement pinned by equality. | ✓ |
| Everything hand-written, gate checks structure only | Gate asserts sections exist and are in a permissible state but never re-derives values. Simpler; a stale ledger figure would pass. | |
| Fully derived, no hand-written claims | Strongest anti-drift, but GATE-03's dispositions and GATE-02's confirmation are judgements no generator can produce — they'd have nowhere to live. | |

**User's choice:** Derive what's derivable, pin the rest
**Notes:** → D6-02

### Q3 — Where should the D8 closure records live?

| Option | Description | Selected |
|--------|-------------|----------|
| Repo-proper `docs/` + `schemas/` | Durable and citable by EMS governance without reaching into `.planning/`; consistent with where `aa4_one_run_authorization.json` already lives. | ✓ |
| Inside `.planning/phases/06-.../` | Consistent with GSD, but `.planning/` is process scaffolding — a governance record buried there is harder for an outside reviewer to cite. | |
| Both — planning copy plus repo record | Nothing lost, but two copies of a governance claim is the drift risk the pinning gate exists to prevent. | |

**User's choice:** Repo-proper `docs/` + `schemas/`
**Notes:** `docs/` does not yet exist and no D8 artifact is tracked in this repo — new ground, not an existing convention. → D6-03

---

## The prior-D8-gap list

*Context established before asking: `handoff.md` labels itself non-authoritative; the authoritative D8
reconciliation was merged in PRs #38–#45, which live in the EMS/Bluto history and are not in this repo.*

### Q4 — Which D8 gap enumeration should GATE-03 treat as binding?

| Option | Description | Selected |
|--------|-------------|----------|
| ROADMAP's four, discrepancy recorded | Criterion 3's four gaps are a strict decomposition of handoff.md's three, so nothing is lost. Record the split and the unavailable PR source as a stated limitation. | ✓ |
| handoff.md's three, as the closest source | Closer to the recovered record, but the ROADMAP criterion is what Phase 6 is verified against — a four-item criterion checked against a three-item list invites a mismatch. | |
| Reconstruct from the EMS/Bluto history first | Most faithful, but needs read access to that history, and GitHub App use against the target repository is unauthorized in this milestone. | |

**User's choice:** ROADMAP's four, discrepancy recorded
**Notes:** → D6-04

### Q5 — How should each gap's disposition be recorded?

| Option | Description | Selected |
|--------|-------------|----------|
| Binary verdict + mandatory evidence and residuals | Keeps GATE-03's exact wording, but no verdict stands bare — each cites its enforcing check and names any open residual (WR-02, D4-15) in its own field. | ✓ |
| Three-state: closed / closed-with-residuals / open | Honest middle state, but doesn't match GATE-03's wording — a verifier checking "closed or explicitly still open" would find a third value it can't classify. | |
| Binary verdict only | Matches the criterion word-for-word, but gap 4 would read "closed" with D4-15 invisible — the permissive-outcome pattern this project keeps catching. | |

**User's choice:** Binary verdict + mandatory evidence and residuals
**Notes:** → D6-05

---

## D4-15 & D5-13 at GATE-02

*Constraint stated before asking, and held regardless of answer: prior decisions forbid merging the two
rulings (`05-06-PLAN.md:110`, `.planning/STATE.md`). A combined checkpoint was therefore never offered.*

### Q6 — How should Phase 6 handle the two outstanding blocking rulings?

| Option | Description | Selected |
|--------|-------------|----------|
| Two separate checkpoints, phase completes either way | Each gets its own prepared non-binding recommendation and its own blocking gate. Unruled → `RULING NOT PERFORMED`, carried into GATE-03 as explicitly still open. Matches D3-29/D4-15 semantics from Phases 3, 4, 5. | ✓ |
| Two separate checkpoints, phase genuinely blocks | Strongest reading of "formally required at GATE-02", but the milestone couldn't close without judgement on two questions already declined once. | |
| No new checkpoint — carry both as still-open | Respects the earlier decision not to rule, but GATE-02 is named as where D4-15 comes due — this defers it with nowhere left to defer to. | |

**User's choice:** Two separate checkpoints, phase completes either way
**Notes:** → D6-06. The 2026-08-30 decline of D5-13 is recorded as acceptance of the absence, not approval; re-presenting is correct, but nothing may read the prior decline as either an approval or a refusal of the substance.

### Q7 — How should the eight-conditions question be handled?

| Option | Description | Selected |
|--------|-------------|----------|
| Recorded determination, not a blocking gate | The review record states whether ROADMAP:175's list reads as exhaustive or illustrative, with reasoning. A question about a closed phase's wording that changes no shipped code. | ✓ |
| Third independent blocking checkpoint | Most faithful to STATE.md calling it open for Phase 6, but three blocking gates raises the odds all three get declined together. | |
| Fold into D5-13's recommendation packet | Natural pairing, but a partial ruling closes only what's ruled — bundling risks one being answered and the other silently assumed. | |

**User's choice:** Recorded determination, not a blocking gate
**Notes:** → D6-07

---

## GATE-05's boundary

### Q8 — How far should GATE-05's content go?

| Option | Description | Selected |
|--------|-------------|----------|
| Prerequisite checklist with status + explicit non-goals | Enumerate each precondition with its current status, plus a named section stating what is deliberately not produced and that the record requests nothing. Identifies without drafting. | ✓ |
| Checklist plus a blank request template | More immediately useful, but a template is the substance of D9-01..03 (deferred), and D6/D7 templates were already merged upstream in PRs #38–#45. | |
| Narrative prose, no structured list | Safest against "without requesting or issuing", but "identifies exactly what would be required" is hard to verify against prose. | |

**User's choice:** Prerequisite checklist with status + explicit non-goals
**Notes:** → D6-08

---

## GATE-04 — restating the ledger

*Asked after inspecting `schemas/aa4_one_run_authorization.json` rather than assuming: the four counters
GATE-04 headlines exist only as free text inside the `note` field, not as structured fields.*

### Q9 — How should GATE-04 restate the ledger counters, given they're prose-only today?

| Option | Description | Selected |
|--------|-------------|----------|
| Derive structured fields, pin counters in the D8 artifact | id/status/window/consumed read live; the four counters pinned in Phase 6's artifact with a gate asserting they still match the note's text. Authorization of record stays byte-unchanged. | ✓ |
| Add structured counter fields to the authorization record | Cleanest data model, but edits an `AUTHORIZATION_OF_RECORD` with its own pinning test — authority this milestone doesn't have. | |
| Quote the note verbatim, no separate pin | Provably faithful to the source, but "restates unchanged" then rests on a string copy no gate compares. | |

**User's choice:** Derive structured fields, pin counters in the D8 artifact
**Notes:** → D6-09

---

## Claude's Discretion

None at the decision level — the recommended option was selected in all nine questions. Downstream
agents retain normal latitude on implementation shape (file and schema names, artifact key structure,
test function names, plan/wave decomposition), subject to the D5-16 name-marker collision rule and the
no-`conftest.py` convention.

## Deferred Ideas

- Adding structured counter fields to `schemas/aa4_one_run_authorization.json` — needs authority this milestone lacks
- A blank one-run request template — D9-01..03, future milestone
- Reconstructing the authoritative D8 reconciliation from the EMS/Bluto history — requires access this milestone forbids
- A third blocking checkpoint for the eight-conditions question — became a recorded determination
- Reconciling the self-contradictory checkpoint text in `01-06-SUMMARY.md` and `01-VERIFICATION.md` — flag in the review record, do not edit as a side effect
- Composing `GitObjectSnapshotProvider` into a live seam — record as a design consequence, do not fix
