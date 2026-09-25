# Phase 27 -- DEMO-1B Closing Review Gate Checkpoint Record

**What this record is (CERTIFY-02).** This is the committed ruling record for Phase 27's single
blocking checkpoint: the closing review gate the v4.0 milestone-start rulings named (Q1: two
authority domains, with the review gate between them; Q2: a target named only at this gate; Q5:
v4.0 is DEMO-1A, v4.1 is DEMO-1B). D27-01 selected "Ask at 27's checkpoint (Recommended)": Phase 27
runs unattended up to this one blocking `checkpoint:human-verify` checkpoint, where the
orchestrator asks each item below as its own question and records each answer verbatim, in the
Phase 21 / 23 pattern.

**Written by an agent; every unasked or unruled field is unruled on purpose.** Every field below
reading `NOT YET ASKED` or `NOT YET RULED` was left that way deliberately by the executor that
wrote this skeleton. Nothing here is a developer ruling, an approval, a rejection, an inference or
a default. An unruled item is the correct, honest state of this record until the checkpoint is
actually performed (CLAUDE.md Section Human checkpoints: "If a checkpoint has not been performed,
the correct record is that it has not been performed.").

**Only the orchestrator writes a ruling field, and only verbatim.** The orchestrator -- never a
subagent -- asks each item through its own `AskUserQuestion` call in the main session. After each
answer, the orchestrator alone writes that item's question as asked, its options offered in order,
and its `### Developer Ruling` body, exactly as `AskUserQuestion` returned it, with no paraphrase,
normalisation or translation. A free-text answer is recorded as the option `Other`, with the text
in the notes. No agent may author, infer, pre-fill, relay or record a ruling on this record's
behalf (CLAUDE.md Section Human checkpoints).

**Committed alone, before any tracking write.** This record is committed by itself, with an
explicit path, before `.planning/STATE.md`, `.planning/ROADMAP.md` or `.planning/REQUIREMENTS.md`
are touched and before anything downstream consumes it.

**A partial ruling closes only what it covers (D27-02, D27-03).** An item the developer does not
answer stays `NOT YET ASKED` and `NOT YET RULED`, and carries into v4.1, which cannot open until
every one is ruled. There are no pre-declared stop rules: whatever a rejection of one item means
for the others is a separate question the orchestrator asks later, and every remaining item is
still asked, independently. A rejection of a load-bearing item is recorded verbatim; the record is
not edited to remove or soften it.

**CERT is its own item, separate from every DEMO-1B item (D27-04).** Rejecting the DEMO-1A
certification package does not block recording the other answers, and no other item's answer
implies anything about CERT.

**Never auto-approvable.** This checkpoint carries `gate="blocking"` and is never satisfied by
agent-authored text. It is never auto-approved, whatever `workflow.auto_advance`,
`workflow._auto_chain_active` or `workflow.human_review_mode` says, and whatever the standing
unattended ruling (2026-09-17: run continuously, stop only at blocking gates) says -- that ruling
stops *at* this gate. An executor that reaches the checkpoint task halts and returns; it does not
call `AskUserQuestion` and it does not write to this file.

**Where the material lives.** Everything the developer reviews -- the certification package, the
target-tuple criteria, the profile and evidence-class options with their measured consequences, the
agent-drafted single-use authorization and CLAUDE.md Scope-amendment text, the Phase 23 open items,
and every question exactly as it will be asked -- is in
`.planning/phases/27-certification-the-closing-review-gate/27-REVIEW-PACKET.md`, referenced item by
item below. This record carries no duplicate of that material; it carries only each item's
question, options and ruling.

## CERT — Acceptance of the DEMO-1A certification package

**Presented in:** 27-REVIEW-PACKET.md § CERT

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## TARGET — DEMO-1B target repository

**Presented in:** 27-REVIEW-PACKET.md § TARGET

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## SHA — DEMO-1B exact commit SHA

**Presented in:** 27-REVIEW-PACKET.md § SHA

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## OWNER — Evidence of the target owner's approval

**Presented in:** 27-REVIEW-PACKET.md § OWNER

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## PROFILE — DEMO-1B supported-control profile

**Presented in:** 27-REVIEW-PACKET.md § PROFILE

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## CLASSES — DEMO-1B evidence-source classes

**Presented in:** 27-REVIEW-PACKET.md § CLASSES

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## AUTHZ — Single-use authorization (agent draft)

**Presented in:** 27-REVIEW-PACKET.md § AUTHZ

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## SCOPE — CLAUDE.md Scope amendment (agent draft)

**Presented in:** 27-REVIEW-PACKET.md § SCOPE

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## P23-5 — Phase 23 open item 5: the EMS authority request register

**Presented in:** 27-REVIEW-PACKET.md § P23-5

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## P23-6A — Phase 23 open item 6: drawing on origin/main rows

**Presented in:** 27-REVIEW-PACKET.md § P23-6A

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## P23-6B — Phase 23 open item 6: retiring RECORDED_EMS_PIN

**Presented in:** 27-REVIEW-PACKET.md § P23-6B

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## P23-7 — Phase 23 open item 7: risk acceptances rated high or above

**Presented in:** 27-REVIEW-PACKET.md § P23-7

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## UNFIXED-DI-25-03b — Certifying-suite failure DI-25-03b not fixable within the rules

**Presented in:** 27-REVIEW-PACKET.md § UNFIXED-DI-25-03b

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## Disposition derivation (orchestrator, mechanical)

**Purpose.** Once the rulings above are recorded, the orchestrator computes each item's
disposition through `derive_dispositions` (`tests/test_demo1a_certification_gate_record.py`), a
mechanical derivation from the rulings above, never a ruling: it decides nothing, it adds nothing
to what was selected, and it never infers approval of an item that was not asked or not ruled.

NOT YET DERIVED
