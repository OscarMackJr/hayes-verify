# Phase 38 -- GATE-02 Run-Request Blocking Gate Checkpoint Record

**What this record is (GATE-02).** This is the committed ruling record for Phase 38's blocking checkpoint: the developer's ruling on whether a new run authorization is requested, and on the items around that decision. It holds 11 items, each ruled on its own: REQUEST, TARGET, SHA, OWNER, SCOPE, W1, CARRIED_RESHARD, CARRIED_CODE, CARRIED_CRLF, CARRIED_WARNINGS, CARRIED_REPAIR. The ruling is only a decision whether to request a new authorization. No answer starts a run, edits CLAUDE.md, changes the transport allowlist or sends the W1 request.

**Written by an agent; every unasked or unruled field is unruled on purpose.** Every field below reading `NOT YET ASKED` or `NOT YET RULED` was left that way deliberately by the executor that wrote this skeleton. Nothing here is a developer ruling, an approval, an inference or a default. This checkpoint has not been performed until a ruling is recorded, and an unruled item is the correct, honest state of this record until then (CLAUDE.md Section Human checkpoints: "If a checkpoint has not been performed, the correct record is that it has not been performed.").

**Only the orchestrator writes a ruling field, and only verbatim.** The orchestrator, never a subagent, asks the items through its own `AskUserQuestion` calls in the main session, in 3 calls of at most four items. After each answer, the orchestrator alone writes that item's question as asked, its options offered in order, and its `### Developer Ruling` body, exactly as `AskUserQuestion` returned it, with no paraphrase, normalisation or translation. On REQUEST, text typed under Other is recorded verbatim and the item stays not ruled. On every other item, text typed under Other is recorded verbatim as the developer's answer and is never mapped onto an offered option. Typed text is stored on one line in the escaped form BACKSLASH_ESCAPED_V1; text that cannot be stored is recorded as NOT REPRESENTABLE and is never edited. No agent may author, infer, pre-fill, relay or record a ruling on this record's behalf.

**Committed alone, before any tracking write.** Once ruled, this record is committed by itself, with an explicit path, before `.planning/STATE.md`, `.planning/ROADMAP.md` or `.planning/REQUIREMENTS.md` are touched and before anything downstream consumes it.

**A partial ruling closes only what it covers.** An item the developer does not answer stays `NOT YET ASKED` and `NOT YET RULED`. The 11 items are independent: a ruling on one never implies a ruling on another.

**Never auto-approvable.** This checkpoint carries `gate="blocking"` and is never satisfied by agent-authored text. It is never auto-approved, whatever `workflow.auto_advance`, `workflow._auto_chain_active` or `workflow.human_verify_mode` says, and not by D38-17 or the standing unattended ruling of 2026-09-17: both stop *at* this gate. An executor that reaches the checkpoint task halts and returns; it does not call `AskUserQuestion` and it does not write to this file.

**Where the material lives.** The run authorization request record is `docs/demo3/RUN_AUTHORIZATION_REQUEST.json`, sha256 `7571ec3cc64d0d558117f4164a2d27a130e4756f003ce778dcac3899ff2d9cf0`. The draft Scope amendment is `docs/demo3/RUN_AUTHORIZATION_DRAFT_AMENDMENT.md`, sha256 `031b91d33b1613bafb1bd09434951b62064c6611453c643f60111dd0ff3630ae`. Everything the developer reviews, and every question exactly as it will be asked, is in `.planning/phases/38-closing-gate-run-request-blocking-ruling/38-REVIEW-PACKET.md`, referenced item by item below. This record carries no duplicate of that material; it carries only each item's question, options and ruling.

## REQUEST — Whether a new run authorization is requested, and for which run

**Presented in:** 38-REVIEW-PACKET.md § REQUEST

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## TARGET — The repository a requested run would target

**Presented in:** 38-REVIEW-PACKET.md § TARGET

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## SHA — The commit a requested run would pin

**Presented in:** 38-REVIEW-PACKET.md § SHA

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## OWNER — The owner-approval statement

**Presented in:** 38-REVIEW-PACKET.md § OWNER

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## SCOPE — Whether the draft Scope amendment's wording is adopted

**Presented in:** 38-REVIEW-PACKET.md § SCOPE

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## W1 — Whether the W1 request is sent to EMS

**Presented in:** 38-REVIEW-PACKET.md § W1

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## CARRIED_RESHARD — The 3600 s re-sharding threshold

**Presented in:** 38-REVIEW-PACKET.md § CARRIED_RESHARD

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## CARRIED_CODE — Reuse of OUTPUT_UNDER_PROTECTED_TREE for a not-local output

**Presented in:** 38-REVIEW-PACKET.md § CARRIED_CODE

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## CARRIED_CRLF — The stdout test admitting one final carriage return

**Presented in:** 38-REVIEW-PACKET.md § CARRIED_CRLF

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## CARRIED_WARNINGS — The Warnings of 37-REVIEW.md carried as disclosed debt

**Presented in:** 38-REVIEW-PACKET.md § CARRIED_WARNINGS

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## CARRIED_REPAIR — The Phase 37 test file repaired at phase close

**Presented in:** 38-REVIEW-PACKET.md § CARRIED_REPAIR

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED
