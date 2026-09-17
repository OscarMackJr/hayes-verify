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

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## C2 — Supported-control profile (CONTRACT-02)

**Presented in:** 21-REVIEW-PACKET.md § C2

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## C3 — Assessment package (CONTRACT-03)

**Presented in:** 21-REVIEW-PACKET.md § C3

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## R1 — Closed outcome enum (RESULT-01)

**Presented in:** 21-REVIEW-PACKET.md § R1

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## R2 — No evaluated PASS or FAIL without evidence (RESULT-02)

**Presented in:** 21-REVIEW-PACKET.md § R2

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## R3 — No-resolution terminal status (RESULT-03)

**Presented in:** 21-REVIEW-PACKET.md § R3

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## R4 — Authority-gap outcome (RESULT-04)

**Presented in:** 21-REVIEW-PACKET.md § R4

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## R5 — No aggregate score (RESULT-05)

**Presented in:** 21-REVIEW-PACKET.md § R5

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## D1 — EMS commit pin

**Presented in:** 21-REVIEW-PACKET.md § D1

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## D2 — Fixture source marker

**Presented in:** 21-REVIEW-PACKET.md § D2

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## D3 — Volatile-field allowlist

**Presented in:** 21-REVIEW-PACKET.md § D3

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## D4 — Golden and ignored package locations, with sweep coverage

**Presented in:** 21-REVIEW-PACKET.md § D4

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## D5 — Frozen Wave 2D contracts/ bundle reference

**Presented in:** 21-REVIEW-PACKET.md § D5

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## D6 — origin/main reuse for the contracts

**Presented in:** 21-REVIEW-PACKET.md § D6

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## D7 — Canonical JSON form

**Presented in:** 21-REVIEW-PACKET.md § D7

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## J1 — The 41 adapt judgements, read in full

**Presented in:** 21-REVIEW-PACKET.md § J1

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## J2 — The 12 blocked-pending-authority judgements, read in full

**Presented in:** 21-REVIEW-PACKET.md § J2

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## J3 — The 225 reference-only judgements, grouped summary

**Presented in:** 21-REVIEW-PACKET.md § J3

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## J4 — The 11 not-relevant judgements, grouped summary

**Presented in:** 21-REVIEW-PACKET.md § J4

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## J5 — The reconciliation record's judgement_review_state

**Presented in:** 21-REVIEW-PACKET.md § J5

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## Disposition derivation (orchestrator, mechanical)

NOT YET DERIVED

**Purpose.** Once every item above carries a ruling, the orchestrator fills this section with one
line per item comparing that item's selected option against the approving option `21-08-PLAN.md`'s
objective table pins for it -- `APPROVING` or `NOT APPROVING`. This is a mechanical derivation, not a
ruling: it restates a comparison against an already-pinned value, and it never infers approval for an
item that was not itself ruled on.
