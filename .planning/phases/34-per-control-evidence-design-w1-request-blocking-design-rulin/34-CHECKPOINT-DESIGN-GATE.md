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

**Question as asked:** SEAM (DESIGN-03): May Phase 36 evaluators be exercised on fixtures with applicability supplied through a test-only seam (EVAL-03)? Under real EMS authority at pin 62a8955d all 21 controls refuse at applicability (W1-02). 34-REVIEW-PACKET.md § SEAM shows the counts the derivation computes for each option. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the fork stays not ruled.

**Options offered, in order:** `Admit the seam`; `Do not admit`; `Not ruling now`

### Developer Ruling

**Option selected (verbatim):** "Admit the seam"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-04; not relayed through any subagent.

## CRITERIA_SOURCE — Whether criteria are developer-ruled or Hayes-proposed

**Presented in:** 34-REVIEW-PACKET.md § CRITERIA_SOURCE

**Question as asked:** CRITERIA_SOURCE (DESIGN-03): Are per-control criteria to be developer-ruled, or are the criteria the design record proposes admitted as Hayes proposals? At pin 62a8955d the EMS catalog carries no description for any of the 21 controls. Thresholds the record lists as unruled stay unruled under either option. 34-REVIEW-PACKET.md § CRITERIA_SOURCE shows the counts the derivation computes for each option. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the fork stays not ruled.

**Options offered, in order:** `Developer-ruled`; `Hayes proposals`; `Not ruling now`

### Developer Ruling

**Option selected (verbatim):** "Developer-ruled"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-04; not relayed through any subagent.

## NO_CRITERION_OUTCOME — What a control with no admitted criterion emits

**Presented in:** 34-REVIEW-PACKET.md § NO_CRITERION_OUTCOME

**Question as asked:** NO_CRITERION_OUTCOME (DESIGN-03): What does a control with no admitted criterion emit? Every approved-profile row carries when_authority_absent UNSUPPORTED, and the existing demo1a evaluators fall back to UNSUPPORTED with EVALUATION_CRITERION_UNDECLARED. This fork does not change either count in this phase; it determines what Phase 36 emits for such a control. 34-REVIEW-PACKET.md § NO_CRITERION_OUTCOME shows the computed figures. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the fork stays not ruled.

**Options offered, in order:** `Emit UNSUPPORTED`; `Emit AUTHORITY_GAP`; `Not ruling now`

### Developer Ruling

**Option selected (verbatim):** "Emit UNSUPPORTED"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-04; not relayed through any subagent.

## VOCABULARY — The admissible outcome vocabulary

**Presented in:** 34-REVIEW-PACKET.md § VOCABULARY

**Question as asked:** VOCABULARY (DESIGN-03, topic four, first of its two questions): Which outcome vocabulary may Phase 36 evaluators emit? Every approved-profile row has human_review_triggers []. Whether presence-only controls count is the next question, PRESENCE_ONLY, recorded separately. 34-REVIEW-PACKET.md § VOCABULARY shows the counts the derivation computes for each option. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the fork stays not ruled.

**Options offered, in order:** `Six-token set`; `No-PASS set`; `Not ruling now`

### Developer Ruling

**Option selected (verbatim):** "Six-token set"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-04; not relayed through any subagent.

## PRESENCE_ONLY — Whether presence-only controls count

**Presented in:** 34-REVIEW-PACKET.md § PRESENCE_ONLY

**Question as asked:** PRESENCE_ONLY (DESIGN-03, topic four, second of its two questions): Do controls whose proposed criterion observes artifact or text presence only count as fixture-evaluable? The design record tags those rows PRESENCE_ONLY by rule (comparison kind ARTIFACT_PRESENT or TEXT_PATTERN_PRESENT). Presence is not treated as effectiveness under either option. 34-REVIEW-PACKET.md § PRESENCE_ONLY lists the rows and shows the counts the derivation computes for each option. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the fork stays not ruled.

**Options offered, in order:** `Count them`; `Do not count`; `Not ruling now`

### Developer Ruling

**Option selected (verbatim):** "Count them"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-04; not relayed through any subagent.

## EMS_ACQUISITION — How EMS-class evidence is acquired

**Presented in:** 34-REVIEW-PACKET.md § EMS_ACQUISITION

**Question as asked:** EMS_ACQUISITION (DESIGN-03): How is EMS-class evidence (EMS-CTRL-075) to be acquired in Phase 35? No fixture may carry a fabricated EMS-issued record (ACQ-04). This fork does not change either count in this phase; it determines the form of the Phase 35 EMS-class seam. 34-REVIEW-PACKET.md § EMS_ACQUISITION shows the computed figures. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the fork stays not ruled.

**Options offered, in order:** `Supplied artifact`; `Service call`; `Not ruling now`

### Developer Ruling

**Option selected (verbatim):** "Supplied artifact"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-04; not relayed through any subagent.

## CTRL_033 — CTRL-033: by design or a narrower claim

**Presented in:** 34-REVIEW-PACKET.md § CTRL_033

**Question as asked:** CTRL_033 (DESIGN-03): Is EMS-CTRL-033 UNSUPPORTED by design in this milestone, or is it assessed on a narrower claim? Rebuild-and-compare is outside the read-only, fixture-only scope (REQUIREMENTS.md § Future Requirements). 34-REVIEW-PACKET.md § CTRL_033 shows the design record's row for EMS-CTRL-033 and the counts the derivation computes for each option. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the fork stays not ruled.

**Options offered, in order:** `By design`; `Narrower claim`; `Not ruling now`

### Developer Ruling

**Option selected (verbatim):** "By design"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-04; not relayed through any subagent.
