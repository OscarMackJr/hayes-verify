# Phase 31 -- Go/No-Go Blocking Gate Checkpoint Record

**What this record is (ONERUN-02, D31-06; ROADMAP Phase 31 criterion 2).** This is the committed
ruling record for Phase 31's single blocking checkpoint: the go/no-go gate before the one DEMO-1B
run that CLAUDE.md § Scope amendment permits. It asks three independent items -- the go/no-go
ruling itself (GO_NO_GO), what counts as "started" for consuming the one-run authorization
(STARTED), and whether the developer's own repository-id lookup was within the Scope amendment
(ID_LOOKUP) -- each on its own, in the Phase 21 / 23 / 27 / 28 / 29 pattern.

**Written by an agent; every unasked or unruled field is unruled on purpose.** Every field below
reading `NOT YET ASKED` or `NOT YET RULED` was left that way deliberately by the executor that
wrote this skeleton. Nothing here is a developer ruling, a go, a no-go, a selected started point,
an inference or a default. An unruled item is the correct, honest state of this record until the
checkpoint is actually performed (CLAUDE.md Section Human checkpoints: "If a checkpoint has not
been performed, the correct record is that it has not been performed.").

**Only the orchestrator writes a ruling field, and only verbatim.** The orchestrator -- never a
subagent -- asks each item through its own `AskUserQuestion` call in the main session, one call
per item. After each answer, the orchestrator alone writes that item's question as asked, its
options offered in order, and its `### Developer Ruling` body, exactly as `AskUserQuestion`
returned it, with no paraphrase, normalisation or translation. A free-text answer, including a
condition or another started point, is recorded as the option `Other`, with the text in the notes.
No agent may author, infer, pre-fill, relay or record a ruling on this record's behalf (CLAUDE.md
Section Human checkpoints).

**Committed alone, before any tracking write.** Once ruled, this record is committed by itself,
with an explicit path, before `.planning/STATE.md`, `.planning/ROADMAP.md` or
`.planning/REQUIREMENTS.md` are touched, before the one pinned line in
`src/hayes_verify/demo1b_run.py` is set, and before anything downstream consumes it.

**A partial ruling closes only what it covers.** An item the developer does not answer stays
`NOT YET ASKED` and `NOT YET RULED`. GO_NO_GO, STARTED and ID_LOOKUP are independent items: each is
asked in its own `AskUserQuestion` call and recorded whatever the developer rules on the others,
and a ruling on one item never implies anything about another.

**Never auto-approvable.** This checkpoint carries `gate="blocking"` and is never satisfied by
agent-authored text. It is never auto-approved, whatever `workflow.auto_advance`,
`workflow._auto_chain_active` or `workflow.human_verify_mode` says, and not by D31-06 or the
standing unattended ruling of 2026-09-17 (run continuously, stop only at blocking gates) -- both
stop *at* this gate. An executor that reaches the checkpoint task halts and returns; it does not
call `AskUserQuestion` and it does not write to this file.

**No live action is taken by this gate.** Recording a ruling here starts nothing. Only the
developer starts the run, afterwards, by running the prepared command with `!` and supplying the
read-only credential in the developer's own environment (CLAUDE.md § Scope amendment, start ruling
Q4). No agent starts the run or holds the token.

**Where the material lives.** Everything the developer reviews -- the pre-registered prediction,
the preflight result, the exact command, every token permission, what the run can and cannot
conclude, and every question exactly as it will be asked -- is in
`.planning/phases/31-one-run-go-no-go-checkpoint-the-authorized-run/31-GO-NO-GO-PACKET.md`,
referenced item by item below. This record carries no duplicate of that material; it carries only
each item's question, options and ruling.

## GO_NO_GO — The go/no-go ruling for the one authorized DEMO-1B run (ONERUN-02)

**Presented in:** 31-GO-NO-GO-PACKET.md § GO_NO_GO

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## STARTED — What counts as "started" for authorization consumption (ONERUN-02, ONERUN-03)

**Presented in:** 31-GO-NO-GO-PACKET.md § STARTED

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## ID_LOOKUP — The developer's own repository-id lookup and the Scope amendment

**Presented in:** 31-GO-NO-GO-PACKET.md § ID_LOOKUP

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED
