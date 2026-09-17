# Phase 21 -- Contracts Review Checkpoint Record

**What this record is (CONTRACT-05, D21-09).** This is the committed ruling record for Phase 21's
single blocking checkpoint: the three DEMO-1A contracts (CONTRACT-01..03), the five result-rule
enforcement items with their observed RED evidence (RESULT-01..05), the seven contracts-decision-record
items (D1-D7, CONTRACT-04), and the 289 origin/main judgements presented in four tiers plus the
`judgement_review_state` question (J1-J5) -- twenty items in total. Every item is its own separately
asked question.

**Written by an agent; every unasked or unruled field is unruled on purpose.** Every field below
reading `NOT YET ASKED` or `NOT YET RULED` was left that way deliberately by the executor that wrote
this skeleton. Nothing here is a developer ruling, an approval, a rejection, or a default. An unruled
item is the correct, honest state of this record until the checkpoint is actually performed
(CLAUDE.md Section Human checkpoints: "If a checkpoint has not been performed, the correct record is
that it has not been performed.").

**Only the orchestrator writes a ruling field, and only verbatim.** The orchestrator -- never a
subagent -- asks each of the twenty items through its own `AskUserQuestion` call in the main session.
After each answer, the orchestrator alone writes that item's `### Developer Ruling` section: the
option selected and any free-text notes exactly as `AskUserQuestion` returned them, with no
paraphrase, normalisation or translation, plus a provenance line naming the date and stating the
answer was not relayed through any subagent. No agent may author, infer, pre-fill, relay or record a
ruling on this record's behalf (CLAUDE.md Section Human checkpoints; D21-09).

**Committed alone, before any tracking write.** This record is committed by itself, with an explicit
path, before `.planning/STATE.md`, `.planning/ROADMAP.md`, `.planning/REQUIREMENTS.md` or
`.planning/phases/20-read-only-reconciliation-of-origin-main/20-UAT.md` are touched. That commit is
the ruling-record commit D21-12's ancestry check pins: every commit touching a Phase 22-27 path must
carry this record's ruling-record commit as a git ancestor.

**A partial ruling closes only what it covers.** Under D21-10 and CLAUDE.md's partial-ruling rule, an
item the developer does not answer stays `NOT YET RULED`, and a ruling on one item never implies a
ruling on any other. For J1-J4 specifically, the ruling states exactly which rows it covers, so
"approve all as written" and "flag some rows for correction, the remainder not yet reviewed" are
recorded differently.

**Approval routing (D21-11).** Every item's pinned approving option is recorded in
`21-08-PLAN.md`'s own objective table, never restated here. Any item whose selected option is not
that pinned approving option routes to D21-11 gap closure: only that item's affected parts are
revised, a new blocking checkpoint asks about exactly those parts, and Phase 22 does not begin until
every item is approving.

**Never auto-approvable.** This checkpoint is never satisfied by agent-authored text and is never
auto-approved, regardless of `workflow.auto_advance`, `workflow._auto_chain_active` or
`workflow.human_verify_mode`. An executor that reaches the checkpoint task halts and returns; it does
not call `AskUserQuestion` and it does not write to this file.

**Where the material lives.** Everything the developer needs to rule on each item -- schema paths,
named tests, RED evidence, decision-record alternatives and measured facts, and the full or grouped
judgement rows -- is in `21-REVIEW-PACKET.md`, referenced item by item below. This record carries no
duplicate of that material; it carries only the question, the options and the ruling for each item.

## C1 — Target contract (CONTRACT-01)

**Presented in:** 21-REVIEW-PACKET.md § C1

**Question as asked:** Do you approve the DEMO-1A target contract (CONTRACT-01) as presented in 21-REVIEW-PACKET.md § C1?

**Options offered, in order:** `Approve`; `Reject`; `Amend`

### Developer Ruling

**Option selected (verbatim):** "Approve"

**Free-text notes (verbatim):** none

**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-09-17; not relayed through any subagent.

## C2 — Supported-control profile (CONTRACT-02)

**Presented in:** 21-REVIEW-PACKET.md § C2

**Question as asked:** Do you approve the supported-control profile contract and its consumption gate (CONTRACT-02) as presented in § C2?

**Options offered, in order:** `Approve`; `Reject`; `Amend`

### Developer Ruling

**Option selected (verbatim):** "Approve"

**Free-text notes (verbatim):** none

**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-09-17; not relayed through any subagent.

## C3 — Assessment package (CONTRACT-03)

**Presented in:** 21-REVIEW-PACKET.md § C3

**Question as asked:** Do you approve the assessment-package contract (CONTRACT-03) as presented in § C3?

**Options offered, in order:** `Approve`; `Reject`; `Amend`

### Developer Ruling

**Option selected (verbatim):** "Approve"

**Free-text notes (verbatim):** none

**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-09-17; not relayed through any subagent.

## R1 — Closed outcome enum (RESULT-01)

**Presented in:** 21-REVIEW-PACKET.md § R1

**Question as asked:** Do you approve the closed outcome enum and its per-outcome requirements, including NOT_APPLICABLE's citation rule (RESULT-01, D21-02), with the RED evidence in § R1?

**Options offered, in order:** `Approve`; `Reject`; `Amend`

### Developer Ruling

**Option selected (verbatim):** "Approve"

**Free-text notes (verbatim):** none

**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-09-17; not relayed through any subagent.

## R2 — No evaluated PASS or FAIL without evidence (RESULT-02)

**Presented in:** 21-REVIEW-PACKET.md § R2

**Question as asked:** Do you approve the rule that an evaluated PASS or FAIL must cite evidence (RESULT-02), with the RED evidence in § R2?

**Options offered, in order:** `Approve`; `Reject`; `Amend`

### Developer Ruling

**Option selected (verbatim):** "Approve"

**Free-text notes (verbatim):** none

**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-09-17; not relayed through any subagent.

## R3 — No-resolution terminal status (RESULT-03)

**Presented in:** 21-REVIEW-PACKET.md § R3

**Question as asked:** Do you approve the no-resolution run status and its success-word ban (RESULT-03), with the RED evidence in § R3?

**Options offered, in order:** `Approve`; `Reject`; `Amend`

### Developer Ruling

**Option selected (verbatim):** "Approve"

**Free-text notes (verbatim):** none

**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-09-17; not relayed through any subagent.

## R4 — Authority-gap outcome (RESULT-04)

**Presented in:** 21-REVIEW-PACKET.md § R4

**Question as asked:** Do you approve the authority-gap outcome and its reason codes (RESULT-04), with the RED evidence in § R4?

**Options offered, in order:** `Approve`; `Reject`; `Amend`

### Developer Ruling

**Option selected (verbatim):** "Approve"

**Free-text notes (verbatim):** none

**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-09-17; not relayed through any subagent.

## R5 — No aggregate score (RESULT-05)

**Presented in:** 21-REVIEW-PACKET.md § R5

**Question as asked:** Do you approve the no-aggregate-score rule and per-state counts (RESULT-05), with the RED evidence in § R5?

**Options offered, in order:** `Approve`; `Reject`; `Amend`

### Developer Ruling

**Option selected (verbatim):** "Approve"

**Free-text notes (verbatim):** none

**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-09-17; not relayed through any subagent.

## D1 — EMS commit pin

**Presented in:** 21-REVIEW-PACKET.md § D1

**Question as asked:** Which EMS commit pin should DEMO-1A use? (21-DECISION-RECORD.md § D1)

**Options offered, in order:** `A1 — Pin re-measured HEAD (Recommended)`; `A2 — Request tagged release`

### Developer Ruling

**Option selected (verbatim):** "A1 — Pin re-measured HEAD (Recommended)"

**Free-text notes (verbatim):** none

**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-09-17; not relayed through any subagent.

## D2 — Fixture source marker

**Presented in:** 21-REVIEW-PACKET.md § D2

**Question as asked:** Which fixture source marker should evidence records carry? (§ D2)

**Options offered, in order:** `A1 — fixture: prefix (Recommended)`; `A2 — Separate marker field`

### Developer Ruling

**Option selected (verbatim):** "A1 — fixture: prefix (Recommended)"

**Free-text notes (verbatim):** none

**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-09-17; not relayed through any subagent.

## D3 — Volatile-field allowlist

**Presented in:** 21-REVIEW-PACKET.md § D3

**Question as asked:** Which volatile-field allowlist form should replay use? (§ D3)

**Options offered, in order:** `A1 — Exact pointer set (Recommended)`; `A2 — Regex masking`; `A3 — No volatile fields`

### Developer Ruling

**Option selected (verbatim):** "A1 — Exact pointer set (Recommended)"

**Free-text notes (verbatim):** none

**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-09-17; not relayed through any subagent.

## D4 — Golden and ignored package locations, with sweep coverage

**Presented in:** 21-REVIEW-PACKET.md § D4

**Question as asked:** Where should golden packages and run output live? (§ D4)

**Options offered, in order:** `A1 — tests/fixtures + evidence/ (Recommended)`; `A2 — docs/ + generated/`

### Developer Ruling

**Option selected (verbatim):** "A1 — tests/fixtures + evidence/ (Recommended)"

**Free-text notes (verbatim):** none

**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-09-17; not relayed through any subagent.

## D5 — Frozen Wave 2D contracts/ bundle reference

**Presented in:** 21-REVIEW-PACKET.md § D5

**Question as asked:** Should the contracts reference a frozen Wave 2D contracts/ bundle? (§ D5)

**Options offered, in order:** `A1 — Reference no bundle (Recommended)`; `A2 — $ref evidence schema`; `A3 — Cite freeze digests`

### Developer Ruling

**Option selected (verbatim):** "A1 — Reference no bundle (Recommended)"

**Free-text notes (verbatim):** none

**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-09-17; not relayed through any subagent.

## D6 — origin/main reuse for the contracts

**Presented in:** 21-REVIEW-PACKET.md § D6

**Question as asked:** How should the contracts draw on origin/main? (§ D6)

**Options offered, in order:** `A1 — Draw on no row (Recommended)`; `A2 — Shape-level references`

### Developer Ruling

**Option selected (verbatim):** "A1 — Draw on no row (Recommended)"

**Free-text notes (verbatim):** none

**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-09-17; not relayed through any subagent.

## D7 — Canonical JSON form

**Presented in:** 21-REVIEW-PACKET.md § D7

**Question as asked:** Which canonical JSON form should digests and replay use? (§ D7)

**Options offered, in order:** `A1 — sort_keys=True form (Recommended)`; `A2 — sort_keys=False form`

### Developer Ruling

**Option selected (verbatim):** "A1 — sort_keys=True form (Recommended)"

**Free-text notes (verbatim):** none

**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-09-17; not relayed through any subagent.

## J1 — The 41 adapt judgements, read in full

**Presented in:** 21-REVIEW-PACKET.md § J1

**Question as asked:** Having read the 41 adapt judgements in full (§ J1), how do you rule on them?

**Options offered, in order:** `Approve all as written`; `Flag rows for correction`; `Not reviewed yet`

### Developer Ruling

**Option selected (verbatim):** "Approve all as written"

**Free-text notes (verbatim):** none

**Rows covered:** the 41 rows listed in 21-REVIEW-PACKET.md § J1 — every row whose `rows[].outcome.final_state` is `adapt`. No row is left unruled by this item.

**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-09-17; not relayed through any subagent.

## J2 — The 12 blocked-pending-authority judgements, read in full

**Presented in:** 21-REVIEW-PACKET.md § J2

**Question as asked:** Having read the 12 blocked-pending-authority judgements in full (§ J2), how do you rule on them?

**Options offered, in order:** `Approve all as written`; `Flag rows for correction`; `Not reviewed yet`

### Developer Ruling

**Option selected (verbatim):** "Approve all as written"

**Free-text notes (verbatim):** none

**Rows covered:** the 12 rows listed in 21-REVIEW-PACKET.md § J2 — every row whose `rows[].outcome.final_state` is `blocked-pending-authority`. No row is left unruled by this item.

**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-09-17; not relayed through any subagent.

## J3 — The 225 reference-only judgements, grouped summary

**Presented in:** 21-REVIEW-PACKET.md § J3

**Question as asked:** How do you rule on the 225 reference-only judgements from the grouped summary (§ J3)?

**Options offered, in order:** `Approve as summarized`; `Flag rows for correction`; `Read in full first`

### Developer Ruling

**Option selected (verbatim):** "Approve as summarized"

**Free-text notes (verbatim):** none

**Rows covered:** the 225 rows listed in 21-REVIEW-PACKET.md § J3 — every row whose `rows[].outcome.final_state` is `reference-only`, approved from the grouped summary rather than from each rationale read in full. No row is left unruled by this item.

**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-09-17; not relayed through any subagent.

## J4 — The 11 not-relevant judgements, grouped summary

**Presented in:** 21-REVIEW-PACKET.md § J4

**Question as asked:** How do you rule on the 11 not-relevant judgements from the grouped summary (§ J4)?

**Options offered, in order:** `Approve as summarized`; `Flag rows for correction`; `Read in full first`

### Developer Ruling

**Option selected (verbatim):** "Approve as summarized"

**Free-text notes (verbatim):** none

**Rows covered:** the 11 rows listed in 21-REVIEW-PACKET.md § J4 — every row whose `rows[].outcome.final_state` is `not-relevant`, approved from the grouped summary rather than from each rationale read in full. No row is left unruled by this item.

**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-09-17; not relayed through any subagent.

## J5 — The reconciliation record's judgement_review_state

**Presented in:** 21-REVIEW-PACKET.md § J5

**Question as asked:** Phase 20's record pins judgement_review_state to AGENT_AUTHORED_NOT_REVIEWED_BY_DEVELOPER. Should that change as a result of this review? (§ J5)

**Options offered, in order:** `Leave it unchanged (Recommended)`; `Change it in a follow-up plan`

### Developer Ruling

**Option selected (verbatim):** "Leave it unchanged (Recommended)"

**Free-text notes (verbatim):** none

**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-09-17; not relayed through any subagent.

## Disposition derivation (orchestrator, mechanical)

Derived 2026-09-17 by the orchestrator, after all twenty items were ruled. Each line compares the
option the developer selected against the approving option pinned in `21-08-PLAN.md`'s objective
table. This is a comparison against an already-pinned value, not a ruling.

| Item | Selected option (verbatim) | Pinned approving option | Disposition |
|------|----------------------------|-------------------------|-------------|
| C1 | "Approve" | `Approve` | APPROVING |
| C2 | "Approve" | `Approve` | APPROVING |
| C3 | "Approve" | `Approve` | APPROVING |
| R1 | "Approve" | `Approve` | APPROVING |
| R2 | "Approve" | `Approve` | APPROVING |
| R3 | "Approve" | `Approve` | APPROVING |
| R4 | "Approve" | `Approve` | APPROVING |
| R5 | "Approve" | `Approve` | APPROVING |
| D1 | "A1 — Pin re-measured HEAD (Recommended)" | `A1 — Pin re-measured HEAD (Recommended)` | APPROVING |
| D2 | "A1 — fixture: prefix (Recommended)" | `A1 — fixture: prefix (Recommended)` | APPROVING |
| D3 | "A1 — Exact pointer set (Recommended)" | `A1 — Exact pointer set (Recommended)` | APPROVING |
| D4 | "A1 — tests/fixtures + evidence/ (Recommended)" | `A1 — tests/fixtures + evidence/ (Recommended)` | APPROVING |
| D5 | "A1 — Reference no bundle (Recommended)" | `A1 — Reference no bundle (Recommended)` | APPROVING |
| D6 | "A1 — Draw on no row (Recommended)" | `A1 — Draw on no row (Recommended)` | APPROVING |
| D7 | "A1 — sort_keys=True form (Recommended)" | `A1 — sort_keys=True form (Recommended)` | APPROVING |
| J1 | "Approve all as written" | `Approve all as written` | APPROVING |
| J2 | "Approve all as written" | `Approve all as written` | APPROVING |
| J3 | "Approve as summarized" | `Approve as summarized` | APPROVING |
| J4 | "Approve as summarized" | `Approve as summarized` | APPROVING |
| J5 | "Leave it unchanged (Recommended)" | `Leave it unchanged (Recommended)` | APPROVING |

Twenty of twenty APPROVING; no item routes to D21-11 gap closure. Every item was answered, so no
section remains NOT YET RULED.

**Ruled outside the twenty, recorded here for completeness, not part of this record's item set.** The
pre-existing line-length-gate failure over `src/hayes_verify/demo1a_reconciliation.py` (introduced by
Phase 20 commit `a73344bc27`, which added a long line without updating the gate's pinned carve-out
identity set) was put to the developer in the same session, alongside J5, with the options
`Carry as disclosed debt`; `Fix the pinned list now`; `Rewrap the source line now`. Selected
verbatim: "Carry as disclosed debt". Free-text notes: none. It stays recorded in
`deferred-items.md` and `.planning/WINDOWS.md` entry 2 as open debt for a later phase, and no Phase
21 plan fixed it. Provenance: asked by the orchestrator's own AskUserQuestion in the main session on
2026-09-17; not relayed through any subagent.

**Purpose.** Once every item above carries a ruling, the orchestrator fills this section with one
line per item comparing that item's selected option against the approving option `21-08-PLAN.md`'s
objective table pins for it -- `APPROVING` or `NOT APPROVING`. This is a mechanical derivation, not a
ruling: it restates a comparison against an already-pinned value, and it never infers approval for an
item that was not itself ruled on.
