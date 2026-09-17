---
status: complete
phase: 20-read-only-reconciliation-of-origin-main
source: [20-VERIFICATION.md]
started: 2026-09-16T00:00:00Z
updated: 2026-09-17T12:00:00Z
---

# Phase 20 — Human Verification

Persisted from `20-VERIFICATION.md` (`status: human_needed`, 4/4 must-haves verified) by
`/gsd-execute-phase 20`'s verification branch on 2026-09-16.

**Neither item below is a gap in what Phase 20 was scoped to deliver, and neither was newly
discovered by the verifier.** Both are disclosed as open in the phase's own artifacts. They are
persisted here so that Phase 21 cannot begin by silently treating them as settled — which is the
specific risk the `human_needed` status guards against.

**An agent may not rule on either of these.** CLAUDE.md § Human checkpoints: a `checkpoint:human-verify`
is never satisfied by agent-authored text, is never auto-approvable regardless of
`workflow.auto_advance`, and a partial ruling closes only the part ruled on. If a ruling has not been
performed, the correct record is that it has not been performed.

## Current Test

[testing complete]

## Tests

### 1. Substantive correctness of the 289 judgements against the DEMO-1 charter

**Test:** Read the 289 judgements in `docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.md` § 7 (or the
JSON) against `.planning/v4.0-MILESTONE-START-RULINGS.md` and confirm each technical-state judgement
— `reuse` / `adapt` / `reference-only` / `not-relevant` / `blocked-pending-authority` — is
substantively right for the DEMO-1 charter, not merely well-formed.

**Expected:** The developer either approves the judgements as written, or flags specific rows for
correction, at Phase 21's blocking contracts review.

**Why human:** CLAUDE.md § Human checkpoints and D20-07 both hold that whether a judgement is *right*
against the charter is a judgement no test can settle. The record is honest about this rather than
papering over it: `judgement_review_state: AGENT_AUTHORED_NOT_REVIEWED_BY_DEVELOPER` is a schema
`const`, guarded by `test_no_judgement_text_claims_a_developer_ruling`, and since plan 20-11 each of
the three narrative statements must disclose its own agent authorship. No test in the tree checks, or
could check, substantive correctness.

**Scale, so the size of the ask is not understated:** 289 rows, each carrying a rationale (289
distinct, minimum length 474 characters), a `commit:path:blob` citation and a charter clause. This is
real reading, not a rubber stamp. It is explicitly deferred by design to Phase 21 — it does not need
to happen before Phase 20 is considered closed.

result: pass -- ruled at the Phase 21 contracts review

**Ruling record (2026-09-17).** Recorded in
`.planning/phases/21-contracts-the-contracts-review-gate/21-CHECKPOINT-CONTRACTS-REVIEW.md` at
commit `683372fbed4ded42150f82d294af25c9ad0c803a`. The rulings were obtained through the
orchestrator's own `AskUserQuestion` in the main session, per the record's own provenance line,
quoted once here rather than once per item: "Asked by the orchestrator's own AskUserQuestion in
the main session on 2026-09-17; not relayed through any subagent." Each item below is copied
verbatim from the record at that commit.

- **J1 — The 41 adapt judgements, read in full.**
**Question as asked:** Having read the 41 adapt judgements in full (§ J1), how do you rule on them?
**Option selected (verbatim):** "Approve all as written"
**Free-text notes (verbatim):** none
**Rows covered:** the 41 rows listed in 21-REVIEW-PACKET.md § J1 — every row whose `rows[].outcome.final_state` is `adapt`. No row is left unruled by this item.
- **J2 — The 12 blocked-pending-authority judgements, read in full.**
**Question as asked:** Having read the 12 blocked-pending-authority judgements in full (§ J2), how do you rule on them?
**Option selected (verbatim):** "Approve all as written"
**Free-text notes (verbatim):** none
**Rows covered:** the 12 rows listed in 21-REVIEW-PACKET.md § J2 — every row whose `rows[].outcome.final_state` is `blocked-pending-authority`. No row is left unruled by this item.
- **J3 — The 225 reference-only judgements, grouped summary.**
**Question as asked:** How do you rule on the 225 reference-only judgements from the grouped summary (§ J3)?
**Option selected (verbatim):** "Approve as summarized"
**Free-text notes (verbatim):** none
**Rows covered:** the 225 rows listed in 21-REVIEW-PACKET.md § J3 — every row whose `rows[].outcome.final_state` is `reference-only`, approved from the grouped summary rather than from each rationale read in full. No row is left unruled by this item.
- **J4 — The 11 not-relevant judgements, grouped summary.**
**Question as asked:** How do you rule on the 11 not-relevant judgements from the grouped summary (§ J4)?
**Option selected (verbatim):** "Approve as summarized"
**Free-text notes (verbatim):** none
**Rows covered:** the 11 rows listed in 21-REVIEW-PACKET.md § J4 — every row whose `rows[].outcome.final_state` is `not-relevant`, approved from the grouped summary rather than from each rationale read in full. No row is left unruled by this item.
- **J5 — The reconciliation record's judgement_review_state.**
**Question as asked:** Phase 20's record pins judgement_review_state to AGENT_AUTHORED_NOT_REVIEWED_BY_DEVELOPER. Should that change as a result of this review? (§ J5)
**Option selected (verbatim):** "Leave it unchanged (Recommended)"
**Free-text notes (verbatim):** none

**Scope of this ruling.** The rest of this paragraph is this executor's own statement of what the
quotes above establish, not itself a quote from the record. J1 (the 41 adapt rows) and J2 (the 12
blocked-pending-authority rows) are the tiers the developer reviewed read in full, row by row; J3
(the 225 reference-only rows) and J4 (the 11 not-relevant rows) are the tiers reviewed from the
grouped summary in `21-REVIEW-PACKET.md`, not read row by row. All four judgement tiers' selected
options quoted above are each tier's approving option, so no row in any tier is flagged for
correction or left unreviewed by this ruling; there is no non-approving tier here and therefore no
row to name as unreviewed or flagged. `judgement_review_state` in
`docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json` is unchanged by this ruling and by Phase 21
generally -- it stays the schema `const` `AGENT_AUTHORED_NOT_REVIEWED_BY_DEVELOPER`. J5 put the
question of changing it directly to the developer, whose quoted selection above was "Leave it
unchanged (Recommended)" -- so the constant is not touched by this or any Phase 21 plan. None of
the above re-opens this file's item 2: item 2's own ruling record (2026-09-17, above in this same
file) covered only the Phase-20-local-checkpoint question and the D20-20 widening-cost question,
and its ruled text is left byte-identical by this edit.

### 2. Two questions never put to the developer

**Test:** Rule on each of the following, separately:

- **(a)** Whether the 289 judgements should have gone through a Phase-20-local
  `checkpoint:human-verify` before being treated as the closed input Phase 21 depends on. The planner
  deliberately omitted one, reasoning that Phase 21's blocking contracts review already consumes
  these findings; the record instead pins `judgement_review_state` as above. The question appears as
  a research question at `20-RESEARCH.md:759` and is resolved nowhere in the phase's closing
  documents.
- **(b)** Whether D20-20's widening cost is the right trade for closing T-20-38 — 158 additionally
  scanned files, 4,171,765 bytes hashed per build, nine of them untracked non-population Wave 2D
  files now read and hashed — versus the narrower alternative (Option B), which D20-19 records as a
  fully compliant close rather than a lesser one.

**Expected:** A developer ruling on each, recorded verbatim.

**Why human:** Neither question has been put to or ruled on by the developer. **D20-20 settled the
scope question only** — whether `git_blob_id` may be applied outside the `demo1a_` namespace — and
`20-12-SUMMARY.md` coverage item D7 explicitly records the cost/benefit question as left open, in
terms: *"Neither this executor nor the planner is positioned to rule on that; it is recorded here as
an open judgement rather than answered by inference."* Question (b) is therefore **not** a re-opening
of D20-20; re-opening a genuinely performed ruling is forbidden by CLAUDE.md, and this is the
separate question that ruling did not reach.

Neither question blocks RECON-01..04 as scoped.

result: pass -- both parts ruled by the developer

**Ruling record (2026-09-17).** Obtained via the orchestrator's own `AskUserQuestion` in the main
session, after `/gsd-resume-work`; not relayed from another agent and not inferred. Neither question
carried a recommended option. Selections verbatim:

- **(a)** Option selected: **"No: Phase 21 review suffices"**. Options not selected: "Yes: review
  before Phase 21", "Defer this question". No free-text notes.
- **(b)** Option selected: **"Keep the widening"**. Options not selected: "Narrow it (Option B)",
  "Defer this question". No free-text notes.

**Scope of these rulings.** (a) confirms the planner's omission of a Phase-20-local checkpoint; it is
**not** a ruling on the substantive correctness of any of the 289 judgements, which remains test 1,
still pending, still `AGENT_AUTHORED_NOT_REVIEWED_BY_DEVELOPER`, and must not be treated as settled
before Phase 21's blocking contracts review. (b) accepts the cost of D20-20's widening as shipped by
20-12; it does not re-open or restate D20-20's scope ruling.

## Summary

total: 2
passed: 2
issues: 0
pending: 0
skipped: 0
blocked: 0

## Gaps

None arising from Phase 20's scoped delivery. `20-VERIFICATION.md` records 4/4 must-haves verified,
`20-SECURITY.md` `threats_open: 0` of 150, and `20-VALIDATION.md` `nyquist_compliant: true`.

### Carried disclosures (not gaps, not resolved here)

Preserved from `20-VERIFICATION.md`, `20-VALIDATION.md`, `20-SECURITY.md` and
`20-MUTATION-LEDGER.md` so they survive into Phase 21 rather than being dropped at the phase
boundary:

- `gsd_run check tdd-red-evidence` has no verdict for any of the 16 plans — it parses `node --test`
  TAP, which pytest never emits. **No TAP was synthesized at any point.** A tooling mismatch, not a
  RED defect and not a passed gate; the real RED evidence is quoted verbatim in each SUMMARY.
- `judgement_consistency_refusals` has zero live subjects, because it fires only on `.py` + `reuse`
  and `reuse` is `0`. Manufacturing a `reuse` judgement to give it a subject would corrupt the record
  to exercise a test.
- The milestone-level full suite carries 4 red of 2787 — two wall-clock timeout artifacts that pass
  in isolation, two pre-existing Phase 14 fence-mask failures (developer-accepted residual,
  `deferred-items.md` D2). None is Phase 20's; Phase 20's own ten test files are green at 371 passed.
- `## Threat Flags` is missing from five of the six gap-closure SUMMARYs (20-12..20-16). A
  documentation-completeness gap, not an unmapped threat: the security auditor independently traced
  every new production symbol in all six plans' diffs back to a threat row in the same plan's
  register.
- The mutation ledger's "sixteen mutants" is qualified: **11 genuine kills**, plus 5 (`M20-01..M20-05`)
  that are `kind: input` table pins and kill nothing. Corrected at source by plan 20-16.

### Open governance note for the reader

The ROADMAP Phase 20 phase line and Progress row were ticked `Complete` at `5f77d87c84`, **before**
this verification ran, so that `20-VERIFICATION.md`'s covered digest would be computed over already-
ticked files rather than staling on them — the ordering fault that staled the Phase 15, 16 and 18
reports. That tick records **Phase 20's scoped delivery** (4/4 must-haves verified, security clear,
validation compliant). It does **not** record a ruling on either item above, and must not be read as
one.
