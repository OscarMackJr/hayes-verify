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

**Question as asked:** REQUEST (D38-01): Is a new run authorization to be requested, and for which candidate run? Run A is the run as things stand: 21 of 21 controls refused with EMS_NOT_APPLICABLE_RULE_ABSENT; live_reachable 0 of 21. Run B is conditional on an EMS answer to the W1 request and is not requestable as a run until EMS publishes its rule; its outcome is not known, and the pre-registered live_reachable count stays 0 of 21 until EMS answers. Neither run can start in v5.0: no live entry exists for the demo3 layer. No answer here starts a run, edits CLAUDE.md, changes the transport allowlist or sends the W1 request. 38-REVIEW-PACKET.md § REQUEST sets the two runs side by side. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the item stays not ruled.

**Options offered, in order:** `Run A`; `Run B`; `Neither run`; `Not ruling now`

### Developer Ruling

**Option selected (verbatim):** "Run A"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-12; not relayed through any subagent.

## TARGET — The repository a requested run would target

**Presented in:** 38-REVIEW-PACKET.md § TARGET

**Question as asked:** TARGET (D38-05): Which repository would a requested run target? The proposal is https://github.com/oscarmackjr-twg/RiskMVP, copied from the CLAUDE.md v4.1 Scope amendment and the v4.1 consumption record. No agent has looked it up, resolved it, contacted it or verified it. The built transport paths of List A are pinned to oscarmackjr-twg/RiskMVP; another repository is not served by List A. Another repository typed under Other is recorded verbatim and unverified. 38-REVIEW-PACKET.md § TARGET shows the sources. No option carries a preference. Text typed under Other is recorded verbatim as your answer to this item.

**Options offered, in order:** `Confirm the proposal`; `Not ruling now`

### Developer Ruling

**Option selected (verbatim):** "Confirm the proposal"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-12; not relayed through any subagent.

## SHA — The commit a requested run would pin

**Presented in:** 38-REVIEW-PACKET.md § SHA

**Question as asked:** SHA (D38-06): Which commit would a requested run pin? The proposal is 42aa362c76980a934fbaa470e603b48c7ef4b0b7, the only commit with a committed record behind it. It was pinned on 2026-09-27, and no agent has checked whether it is still the commit you would want. A different 40-hex SHA typed under Other is recorded verbatim and unverified. 38-REVIEW-PACKET.md § SHA shows the sources. No option carries a preference. Text typed under Other is recorded verbatim as your answer to this item.

**Options offered, in order:** `Confirm the proposal`; `Not ruling now`

### Developer Ruling

**Option selected (verbatim):** "Confirm the proposal"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-12; not relayed through any subagent.

## OWNER — The owner-approval statement

**Presented in:** 38-REVIEW-PACKET.md § OWNER

**Question as asked:** OWNER (D38-07): Do you give an owner-approval statement for the target of a requested run? The v4.1 approval was for one run, is consumed and cannot be reused, and no draft holds words of approval before you give them. A statement typed under Other is recorded verbatim; code binds it into the draft's owner slot inside the ruling record only. 38-REVIEW-PACKET.md § OWNER shows the slot. No option carries a preference. Text typed under Other is recorded verbatim as your answer to this item.

**Options offered, in order:** `Decline to give approval`; `Not ruling now`

### Developer Ruling

**Option selected (verbatim):** "Decline to give approval"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-12; not relayed through any subagent.

## SCOPE — Whether the draft Scope amendment's wording is adopted

**Presented in:** 38-REVIEW-PACKET.md § SCOPE

**Question as asked:** SCOPE (D38-13): Is the wording of the draft CLAUDE.md Scope amendment adopted? The draft is headed AGENT DRAFT -- NOT ADOPTED. No answer applies it to CLAUDE.md; applying an adopted amendment belongs to a later milestone's opening. To adopt it with edits, type the edits or the edited wording under Other. 38-REVIEW-PACKET.md § SCOPE shows the full draft. No option carries a preference. Text typed under Other is recorded verbatim as your answer to this item.

**Options offered, in order:** `Adopt as drafted`; `Do not adopt now`; `Not ruling now`

### Developer Ruling

**Option selected (verbatim):** "Adopt as drafted"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-12; not relayed through any subagent.

## W1 — Whether the W1 request is sent to EMS

**Presented in:** 38-REVIEW-PACKET.md § W1

**Question as asked:** W1 (D38-13): Will the W1 request, docs/demo3/W1_NOT_APPLICABLE_RULE_REQUEST.json, be sent to EMS? It is recorded as NOT_TRANSMITTED. Sending is your own act; no agent sends anything. This item is not a precondition of the run decision. A recipient or a condition typed under Other is recorded verbatim. 38-REVIEW-PACKET.md § W1 shows the request. No option carries a preference. Text typed under Other is recorded verbatim as your answer to this item.

**Options offered, in order:** `I will send it`; `Do not send`; `Not ruling now`

### Developer Ruling

**Option selected (verbatim):** "I will send it"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-12; not relayed through any subagent.

## CARRIED_RESHARD — The 3600 s re-sharding threshold

**Presented in:** 38-REVIEW-PACKET.md § CARRIED_RESHARD

**Question as asked:** CARRIED_RESHARD (D38-14): Does the open item on the 3600 s re-sharding threshold stand as it is? All three suite shards were over the threshold at the Phase 37 close, and re-sharding has been an open developer decision since Phase 34. This item is not a precondition of the run decision. An instruction typed under Other overrules it and is recorded verbatim. 38-REVIEW-PACKET.md § CARRIED_RESHARD quotes the source. No option carries a preference. Text typed under Other is recorded verbatim as your answer to this item.

**Options offered, in order:** `Let stand`; `Not ruling now`

### Developer Ruling

**Option selected (verbatim):** "Let stand"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-12; not relayed through any subagent.

## CARRIED_CODE — Reuse of OUTPUT_UNDER_PROTECTED_TREE for a not-local output

**Presented in:** 38-REVIEW-PACKET.md § CARRIED_CODE

**Question as asked:** CARRIED_CODE (D38-14): Does the orchestrator's decision in gap plan 37-10 stand, to reuse the refusal code OUTPUT_UNDER_PROTECTED_TREE for an output location that is not local? It was made without a developer instruction. This item is not a precondition of the run decision. An instruction typed under Other overrules it and is recorded verbatim. 38-REVIEW-PACKET.md § CARRIED_CODE quotes the source. No option carries a preference. Text typed under Other is recorded verbatim as your answer to this item.

**Options offered, in order:** `Let stand`; `Not ruling now`

### Developer Ruling

**Option selected (verbatim):** "Let stand"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-12; not relayed through any subagent.

## CARRIED_CRLF — The stdout test admitting one final carriage return

**Presented in:** 38-REVIEW-PACKET.md § CARRIED_CRLF

**Question as asked:** CARRIED_CRLF (D38-14): Does the orchestrator's decision in plan 37-07 stand, that the stdout test admits the one carriage return of a final CRLF on Windows and the launcher is unchanged? It was made without a developer instruction. This item is not a precondition of the run decision. An instruction typed under Other overrules it and is recorded verbatim. 38-REVIEW-PACKET.md § CARRIED_CRLF quotes the source. No option carries a preference. Text typed under Other is recorded verbatim as your answer to this item.

**Options offered, in order:** `Let stand`; `Not ruling now`

### Developer Ruling

**Option selected (verbatim):** "Let stand"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-12; not relayed through any subagent.

## CARRIED_WARNINGS — The Warnings of 37-REVIEW.md carried as disclosed debt

**Presented in:** 38-REVIEW-PACKET.md § CARRIED_WARNINGS

**Question as asked:** CARRIED_WARNINGS (D38-14): Does the orchestrator's decision stand, to leave the Warnings of 37-REVIEW.md out of the Phase 37 gap plan and carry them as disclosed debt? Eight were carried, CR37-W1 to CR37-W8. Plan 38-01 tightened the rule CR37-W7 describes, at commit a20fab42f4, so this question names only the seven others: CR37-W1, CR37-W2, CR37-W3, CR37-W4, CR37-W5, CR37-W6 and CR37-W8. It was made without a developer instruction. This item is not a precondition of the run decision. An instruction typed under Other overrules it and is recorded verbatim. 38-REVIEW-PACKET.md § CARRIED_WARNINGS quotes the source. No option carries a preference. Text typed under Other is recorded verbatim as your answer to this item.

**Options offered, in order:** `Let stand`; `Not ruling now`

### Developer Ruling

**Option selected (verbatim):** "Let stand"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-12; not relayed through any subagent.

## CARRIED_REPAIR — The Phase 37 test file repaired at phase close

**Presented in:** 38-REVIEW-PACKET.md § CARRIED_REPAIR

**Question as asked:** CARRIED_REPAIR (D38-14): Does the orchestrator's decision stand, to repair a Phase 37 test file at phase close, commit 5436f413a3, by renaming two with-targets so that the v4.1 consumption-record sweep passes? It was made without a developer instruction. This item is not a precondition of the run decision. An instruction typed under Other overrules it and is recorded verbatim. 38-REVIEW-PACKET.md § CARRIED_REPAIR quotes the source. No option carries a preference. Text typed under Other is recorded verbatim as your answer to this item.

**Options offered, in order:** `Let stand`; `Not ruling now`

### Developer Ruling

**Option selected (verbatim):** "Let stand"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-12; not relayed through any subagent.
