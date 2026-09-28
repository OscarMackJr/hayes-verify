# Phase 29 -- Contracts Review Blocking Gate Checkpoint Record

**What this record is (D29-11; LCONTRACT-01, LCONTRACT-02; ROADMAP Phase 29 criterion 3).** This
is the committed ruling record for Phase 29's single blocking checkpoint: the contract-review gate
the phase context named (D29-11: "The phase ends at a blocking gate with one item per contract, as
in Phase 21."). It asks two independent items -- the live target contract (LCONTRACT-02) and the
live assessment-package schema (LCONTRACT-01) -- each on its own, in the Phase 21 / 23 / 27 / 28
pattern.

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
returned it, with no paraphrase, normalisation or translation. A free-text answer, including an
amendment, is recorded as the option `Other`, with the text in the notes. No agent may author,
infer, pre-fill, relay or record a ruling on this record's behalf (CLAUDE.md Section Human
checkpoints).

**Committed alone, before any tracking write.** This record is committed by itself, with an
explicit path, together with the packet and the gate test file it is proven against, before
`.planning/STATE.md`, `.planning/ROADMAP.md` or `.planning/REQUIREMENTS.md` are touched and before
anything downstream consumes it.

**A partial ruling closes only what it covers.** An item the developer does not answer stays
`NOT YET ASKED` and `NOT YET RULED`. LIVE_TARGET and LIVE_PACKAGE are independent items: LIVE_PACKAGE
is asked and recorded whatever the developer rules on LIVE_TARGET, and a ruling on one item never
implies anything about the other.

**Never auto-approvable.** This checkpoint carries `gate="blocking"` and is never satisfied by
agent-authored text. It is never auto-approved, whatever `workflow.auto_advance`,
`workflow._auto_chain_active` or `workflow.human_verify_mode` says, and not by D29-12 or the
standing unattended ruling of 2026-09-17 (run continuously, stop only at blocking gates) -- that
ruling stops *at* this gate. An executor that reaches the checkpoint task halts and returns; it
does not call `AskUserQuestion` and it does not write to this file.

**Where the material lives.** Everything the developer reviews -- both schemas, both fixtures,
every named test and its observed RED evidence, and every question exactly as it will be asked --
is in `.planning/phases/29-live-contracts-schema-widening/29-REVIEW-PACKET.md`, referenced item by
item below. This record carries no duplicate of that material; it carries only each item's
question, options and ruling.

## LIVE_TARGET — The DEMO-1B live target contract (LCONTRACT-02)

**Presented in:** 29-REVIEW-PACKET.md § LIVE_TARGET

**Question as asked:** Do you approve the DEMO-1B live target contract as committed? § LIVE_TARGET lists every constraint it admits or refuses, each with its named test and observed RED evidence. No option carries a preference. To amend it, choose Other and type the amendment; it is recorded verbatim. Your answer does not change how the other item is asked or recorded. (29-REVIEW-PACKET.md § LIVE_TARGET)

**Options offered, in order:** `Approve`; `Reject`

### Developer Ruling

**Option selected (verbatim):** "Approve"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-09-28; not relayed through any subagent.

## LIVE_PACKAGE — The DEMO-1B live assessment-package schema (LCONTRACT-01)

**Presented in:** 29-REVIEW-PACKET.md § LIVE_PACKAGE

**Question as asked:** Do you approve the DEMO-1B live assessment-package schema as committed? § LIVE_PACKAGE lists every constraint it admits or refuses, each with its named test and observed RED evidence. No option carries a preference. To amend it, choose Other and type the amendment; it is recorded verbatim. This item is asked and recorded whatever you ruled on LIVE_TARGET. (29-REVIEW-PACKET.md § LIVE_PACKAGE)

**Options offered, in order:** `Approve`; `Reject`

### Developer Ruling

**Option selected (verbatim):** "Approve"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-09-28; not relayed through any subagent.
