# Phase 36 -- D36-01 Criteria Blocking Gate Checkpoint Record

**What this record is (D36-01).** This is the committed ruling record for Phase 36's blocking checkpoint: the developer's ruling on the per-control criteria and the unruled values of the Phase 36 evaluators. It holds 25 items, each ruled on its own: CRITERION_009, CRITERION_010, CRITERION_011, CRITERION_012, CRITERION_013, CRITERION_014, CRITERION_015, CRITERION_017, CRITERION_018, CRITERION_019, CRITERION_020, CRITERION_021, CRITERION_022, CRITERION_039, CRITERION_042, CRITERION_079, then REVIEW_COUNT_010, REVIEW_COUNT_039, TAG_PATTERN_013, SAMPLE_SIZE_014, LINK_MINIMUM_014, READING_013, READING_014, READING_039, PATTERN_042.

**Written by an agent; every unasked or unruled field is unruled on purpose.** Every field below reading `NOT YET ASKED` or `NOT YET RULED` was left that way deliberately by the executor that wrote this skeleton. Nothing here is a developer ruling, an approval, an inference or a default. This checkpoint has not been performed until a ruling is recorded, and an unruled item is the correct, honest state of this record until then (CLAUDE.md Section Human checkpoints: "If a checkpoint has not been performed, the correct record is that it has not been performed.").

**Only the orchestrator writes a ruling field, and only verbatim.** The orchestrator, never a subagent, asks the items through its own `AskUserQuestion` calls in the main session, in 7 calls of at most four items. After each answer, the orchestrator alone writes that item's question as asked, its options offered in order, and its `### Developer Ruling` body, exactly as `AskUserQuestion` returned it, with no paraphrase, normalisation or translation. A free-text answer, including a condition, is recorded as the option `Other`, with the text in the notes, and the item stays not ruled. No agent may author, infer, pre-fill, relay or record a ruling on this record's behalf.

**Committed alone, before any tracking write.** Once ruled, this record is committed by itself, with an explicit path, before `.planning/STATE.md`, `.planning/ROADMAP.md` or `.planning/REQUIREMENTS.md` are touched and before anything downstream consumes it.

**A partial ruling closes only what it covers.** An item the developer does not answer stays `NOT YET ASKED` and `NOT YET RULED`. The 25 items are independent: a ruling on one never implies a ruling on another.

**Not asked (D36-04).** EMS-CTRL-033, EMS-CTRL-030, EMS-CTRL-052, EMS-CTRL-062 and EMS-CTRL-075 are not asked.

**Never auto-approvable.** This checkpoint carries `gate="blocking"` and is never satisfied by agent-authored text. It is never auto-approved, whatever `workflow.auto_advance`, `workflow._auto_chain_active` or `workflow.human_verify_mode` says, and not by D36-17 or the standing unattended ruling of 2026-09-17: both stop *at* this gate. An executor that reaches the checkpoint task halts and returns; it does not call `AskUserQuestion` and it does not write to this file.

**Where the material lives.** The frozen design record is `docs/demo3/PER_CONTROL_DESIGN_RECORD.json`, sha256 `275c8f5c6bc46accb520a036e7145a3381853841756a79343dcf76928d8d8d60`. Everything the developer reviews, and every question exactly as it will be asked, is in `.planning/phases/36-collectors-evaluators-21-controls/36-REVIEW-PACKET.md`, referenced item by item below. This record carries no duplicate of that material; it carries only each item's question, options and ruling.

## CRITERION_009 — Whether EMS-CTRL-009's proposed criterion is admitted

**Presented in:** 36-REVIEW-PACKET.md § CRITERION_009

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## CRITERION_010 — Whether EMS-CTRL-010's proposed criterion is admitted

**Presented in:** 36-REVIEW-PACKET.md § CRITERION_010

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## CRITERION_011 — Whether EMS-CTRL-011's proposed criterion is admitted

**Presented in:** 36-REVIEW-PACKET.md § CRITERION_011

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## CRITERION_012 — Whether EMS-CTRL-012's proposed criterion is admitted

**Presented in:** 36-REVIEW-PACKET.md § CRITERION_012

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## CRITERION_013 — Whether EMS-CTRL-013's proposed criterion is admitted

**Presented in:** 36-REVIEW-PACKET.md § CRITERION_013

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## CRITERION_014 — Whether EMS-CTRL-014's proposed criterion is admitted

**Presented in:** 36-REVIEW-PACKET.md § CRITERION_014

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## CRITERION_015 — Whether EMS-CTRL-015's proposed criterion is admitted

**Presented in:** 36-REVIEW-PACKET.md § CRITERION_015

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## CRITERION_017 — Whether EMS-CTRL-017's proposed criterion is admitted

**Presented in:** 36-REVIEW-PACKET.md § CRITERION_017

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## CRITERION_018 — Whether EMS-CTRL-018's proposed criterion is admitted

**Presented in:** 36-REVIEW-PACKET.md § CRITERION_018

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## CRITERION_019 — Whether EMS-CTRL-019's proposed criterion is admitted

**Presented in:** 36-REVIEW-PACKET.md § CRITERION_019

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## CRITERION_020 — Whether EMS-CTRL-020's proposed criterion is admitted

**Presented in:** 36-REVIEW-PACKET.md § CRITERION_020

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## CRITERION_021 — Whether EMS-CTRL-021's proposed criterion is admitted

**Presented in:** 36-REVIEW-PACKET.md § CRITERION_021

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## CRITERION_022 — Whether EMS-CTRL-022's proposed criterion is admitted

**Presented in:** 36-REVIEW-PACKET.md § CRITERION_022

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## CRITERION_039 — Whether EMS-CTRL-039's proposed criterion is admitted

**Presented in:** 36-REVIEW-PACKET.md § CRITERION_039

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## CRITERION_042 — Whether EMS-CTRL-042's proposed criterion is admitted

**Presented in:** 36-REVIEW-PACKET.md § CRITERION_042

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## CRITERION_079 — Whether EMS-CTRL-079's proposed criterion is admitted

**Presented in:** 36-REVIEW-PACKET.md § CRITERION_079

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## REVIEW_COUNT_010 — Minimum approving review count for EMS-CTRL-010

**Presented in:** 36-REVIEW-PACKET.md § REVIEW_COUNT_010

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## REVIEW_COUNT_039 — Minimum environment reviewer count for EMS-CTRL-039

**Presented in:** 36-REVIEW-PACKET.md § REVIEW_COUNT_039

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## TAG_PATTERN_013 — Tag pattern EMS-CTRL-013's tag-target rulesets name

**Presented in:** 36-REVIEW-PACKET.md § TAG_PATTERN_013

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## SAMPLE_SIZE_014 — Pull request sample size for EMS-CTRL-014

**Presented in:** 36-REVIEW-PACKET.md § SAMPLE_SIZE_014

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## LINK_MINIMUM_014 — Minimum linked issues per sampled pull request

**Presented in:** 36-REVIEW-PACKET.md § LINK_MINIMUM_014

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## READING_013 — How EMS-CTRL-013's tag patterns combine

**Presented in:** 36-REVIEW-PACKET.md § READING_013

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## READING_014 — How EMS-CTRL-014's sampled pull requests combine

**Presented in:** 36-REVIEW-PACKET.md § READING_014

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## READING_039 — How EMS-CTRL-039's environments combine

**Presented in:** 36-REVIEW-PACKET.md § READING_039

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## PATTERN_042 — Literal EMS-CTRL-042's workflow text must contain

**Presented in:** 36-REVIEW-PACKET.md § PATTERN_042

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED
