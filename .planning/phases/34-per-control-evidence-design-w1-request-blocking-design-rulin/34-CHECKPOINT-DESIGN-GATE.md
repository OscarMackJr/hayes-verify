# Phase 34 -- DESIGN-03 Blocking Gate Checkpoint Record

**What this record is (DESIGN-03, D34-20).** This is the committed ruling record for Phase 34's blocking checkpoint: the developer's ruling on the seven design forks of the per-control evidence design. D34-20 locked six topics; they map to seven items, each ruled on its own: SEAM, CRITERIA_SOURCE, NO_CRITERION_OUTCOME, VOCABULARY, PRESENCE_ONLY, EMS_ACQUISITION and CTRL_033.

**Written by an agent; every unasked or unruled field is unruled on purpose.** Every field below reading `NOT YET ASKED` or `NOT YET RULED` was left that way deliberately by the executor that wrote this skeleton. Nothing here is a developer ruling, an approval, an inference or a default. This checkpoint has not been performed until a ruling is recorded, and an unruled item is the correct, honest state of this record until then (CLAUDE.md Section Human checkpoints: "If a checkpoint has not been performed, the correct record is that it has not been performed.").

**Only the orchestrator writes a ruling field, and only verbatim.** The orchestrator, never a subagent, asks the items through its own `AskUserQuestion` calls in the main session, in two calls of at most four items. After each answer, the orchestrator alone writes that item's question as asked, its options offered in order, and its `### Developer Ruling` body, exactly as `AskUserQuestion` returned it, with no paraphrase, normalisation or translation. A free-text answer, including a condition, is recorded as the option `Other`, with the text in the notes, and the fork stays not ruled. No agent may author, infer, pre-fill, relay or record a ruling on this record's behalf.

**Committed alone, before any tracking write.** Once ruled, this record is committed by itself, with an explicit path, before `.planning/STATE.md`, `.planning/ROADMAP.md` or `.planning/REQUIREMENTS.md` are touched and before anything downstream consumes it.

**A partial ruling closes only what it covers.** An item the developer does not answer stays `NOT YET ASKED` and `NOT YET RULED`. The seven items are independent: a ruling on one never implies a ruling on another.

**Topic four.** D34-20 locked six question topics. Topic four (VOCABULARY / PRESENCE_ONLY) is asked as two questions, each answered and recorded separately, so seven items are asked in two calls.

**Never auto-approvable.** This checkpoint carries `gate="blocking"` and is never satisfied by agent-authored text. It is never auto-approved, whatever `workflow.auto_advance`, `workflow._auto_chain_active` or `workflow.human_verify_mode` says, and not by D34-21 or the standing unattended ruling of 2026-09-17: both stop *at* this gate. An executor that reaches the checkpoint task halts and returns; it does not call `AskUserQuestion` and it does not write to this file.

**Where the material lives.** The frozen design record is `docs/demo3/PER_CONTROL_DESIGN_RECORD.json`, sha256 `275c8f5c6bc46accb520a036e7145a3381853841756a79343dcf76928d8d8d60`. Everything the developer reviews, and every question exactly as it will be asked, is in `.planning/phases/34-per-control-evidence-design-w1-request-blocking-design-rulin/34-REVIEW-PACKET.md`, referenced item by item below. This record carries no duplicate of that material; it carries only each item's question, options and ruling.

## SEAM — Whether a test-only applicability seam is admitted

**Presented in:** 34-REVIEW-PACKET.md § SEAM

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## CRITERIA_SOURCE — Whether criteria are developer-ruled or Hayes-proposed

**Presented in:** 34-REVIEW-PACKET.md § CRITERIA_SOURCE

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## NO_CRITERION_OUTCOME — What a control with no admitted criterion emits

**Presented in:** 34-REVIEW-PACKET.md § NO_CRITERION_OUTCOME

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## VOCABULARY — The admissible outcome vocabulary

**Presented in:** 34-REVIEW-PACKET.md § VOCABULARY

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## PRESENCE_ONLY — Whether presence-only controls count

**Presented in:** 34-REVIEW-PACKET.md § PRESENCE_ONLY

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## EMS_ACQUISITION — How EMS-class evidence is acquired

**Presented in:** 34-REVIEW-PACKET.md § EMS_ACQUISITION

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## CTRL_033 — CTRL-033: by design or a narrower claim

**Presented in:** 34-REVIEW-PACKET.md § CTRL_033

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED
