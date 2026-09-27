# Phase 28 -- W1 Blocking Gate Checkpoint Record

**What this record is (DIAG-04; D28-13).** This is the committed ruling record for Phase 28's
single blocking checkpoint: the W1 diagnosis gate the v4.1 start rulings named (Q1: "Diagnose
first, then gate"). D28-13 selected "Phase 21/23/27 pattern (Recommended)": Phase 28 runs
unattended up to this one blocking `checkpoint:human-verify` checkpoint, where the orchestrator
asks each item below as its own question and records each answer verbatim, in the Phase 21 / 23 /
27 pattern.

**Written by an agent; every unasked or unruled field is unruled on purpose.** Every field below
reading `NOT YET ASKED` or `NOT YET RULED` was left that way deliberately by the executor that
wrote this skeleton. Nothing here is a developer ruling, an approval, a rejection, an inference or
a default. An unruled item is the correct, honest state of this record until the checkpoint is
actually performed (CLAUDE.md Section Human checkpoints: "If a checkpoint has not been performed,
the correct record is that it has not been performed.").

**Only the orchestrator writes a ruling field, and only verbatim.** The orchestrator -- never a
subagent -- asks each item through its own `AskUserQuestion` call in the main session, one call
per item. After each answer, the orchestrator alone writes that item's question as asked, its
options offered in order, and its `### Developer Ruling` body, exactly as `AskUserQuestion`
returned it, with no paraphrase, normalisation or translation. A free-text answer is recorded as
the option `Other`, with the text in the notes. No agent may author, infer, pre-fill, relay or
record a ruling on this record's behalf (CLAUDE.md Section Human checkpoints).

**Committed alone, before any tracking write.** This record is committed by itself, with an
explicit path, before `.planning/STATE.md`, `.planning/ROADMAP.md` or `.planning/REQUIREMENTS.md`
are touched and before anything downstream consumes it.

**A partial ruling closes only what it covers (D28-12).** An item the developer does not answer
stays `NOT YET ASKED` and `NOT YET RULED`. TRANSPORT and CRITERION are independent items: the
pass-criterion item (CRITERION) is asked and recorded whatever the developer rules on TRANSPORT,
and a ruling on one item never implies anything about the other.

**Never auto-approvable.** This checkpoint carries `gate="blocking"` and is never satisfied by
agent-authored text. It is never auto-approved, whatever `workflow.auto_advance`,
`workflow._auto_chain_active` or `workflow.human_verify_mode` says, and not by D28-14, and
whatever the standing unattended ruling (2026-09-17: run continuously, stop only at blocking
gates) says -- that ruling stops *at* this gate. An executor that reaches the checkpoint task
halts and returns; it does not call `AskUserQuestion` and it does not write to this file.

**Where the material lives.** Everything the developer reviews -- the W1 diagnosis, the
pre-registered prediction, each option's measured consequence, and every question exactly as it
will be asked -- is in
`.planning/phases/28-w1-diagnosis-blocking-ruling/28-REVIEW-PACKET.md`, referenced item by item
below. This record carries no duplicate of that material; it carries only each item's question,
options and ruling.

## TRANSPORT — Whether v4.1 proceeds to the live transport

**Presented in:** 28-REVIEW-PACKET.md § TRANSPORT

**Question as asked:** Should v4.1 proceed to the live transport (Phases 29-31)? § TRANSPORT gives the diagnosis, the pre-registered prediction and each option's measured consequence. No option carries a preference. Your answer does not change how the other item is asked or recorded. (28-REVIEW-PACKET.md § TRANSPORT)

**Options offered, in order:** `Proceed to transport`; `Hold for new EMS pin`; `End v4.1 at W1`

### Developer Ruling

**Option selected (verbatim):** "Proceed to transport"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-09-27; not relayed through any subagent.

## CRITERION — Whether declaring a per-control pass criterion is within Hayes's own authority

**Presented in:** 28-REVIEW-PACKET.md § CRITERION

**Question as asked:** Is declaring a per-control pass criterion within Hayes's own authority? § CRITERION states what exists today and each option's consequence. No option carries a preference. This item is asked and recorded whatever you ruled on TRANSPORT (D28-12). (28-REVIEW-PACKET.md § CRITERION)

**Options offered, in order:** `Within Hayes's authority`; `Only as a request to EMS`; `Not Hayes's authority`

### Developer Ruling

**Option selected (verbatim):** "Only as a request to EMS"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-09-27; not relayed through any subagent.
