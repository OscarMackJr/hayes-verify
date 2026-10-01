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

**Question as asked:** Do you give a go for the one authorized DEMO-1B run, which you start yourself with the exact command in § Command? § Prediction, § Preflight, § Token and § Conclusions present the pre-registered prediction, the preflight result, every token permission and what the run can and cannot conclude. No option carries a preference. To attach a condition, choose Other and type it; it is recorded verbatim, and nothing runs until it is resolved. (31-GO-NO-GO-PACKET.md § GO_NO_GO)

**Options offered, in order:** `Go`; `No-go`

### Developer Ruling

**Option selected (verbatim):** "Go"

**Free-text notes (verbatim):** none

**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-01; not relayed through any subagent.

## STARTED — What counts as "started" for authorization consumption (ONERUN-02, ONERUN-03)

**Presented in:** 31-GO-NO-GO-PACKET.md § STARTED

**Question as asked:** What counts as "started": the instant the one-run authorization is consumed and the dated consumption record is written? Both options are already built and tested in src/hayes_verify/demo1b_run.py; your answer selects one by setting one pinned line after this gate. No option carries a preference. To name another point, choose Other and type it; no code exists for it, so the run does not proceed until that point is planned and gated. This item is asked and recorded whatever you ruled on GO_NO_GO. (31-GO-NO-GO-PACKET.md § STARTED)

**Options offered, in order:** `Before any request`; `At first request`

### Developer Ruling

**Option selected (verbatim):** "Before any request"

**Free-text notes (verbatim):** none

**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-01; not relayed through any subagent.

## ID_LOOKUP — The developer's own repository-id lookup and the Scope amendment

**Presented in:** 31-GO-NO-GO-PACKET.md § ID_LOOKUP

**Question as asked:** Before this phase you ran gh api repos/oscarmackjr-twg/RiskMVP --jq .id yourself, in your own environment, and supplied the repository id 1147623580 (.planning/v4.1-RISKMVP-REPOSITORY-ID.md). That lookup is recorded as not ruled against CLAUDE.md § Scope amendment. Was it within the Scope amendment? No option carries a preference. Your answer does not change how GO_NO_GO or STARTED is asked or recorded. (31-GO-NO-GO-PACKET.md § ID_LOOKUP)

**Options offered, in order:** `Within amendment`; `Outside amendment`; `Not ruling now`

### Developer Ruling

**Option selected (verbatim):** "Within amendment"

**Free-text notes (verbatim):** none

**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-01; not relayed through any subagent.
