# Phase 32 -- DEMO-1 Acceptance Blocking Gate Checkpoint Record

**What this record is (ACCEPT-03, D32-13..D32-17; ROADMAP Phase 32 criterion 3).** This is the
committed ruling record for Phase 32's single blocking checkpoint: the developer's acceptance
ruling on the one sealed DEMO-1B package. It asks three independent items -- whether every control
in the declared assessment scope is accounted for (ACCOUNTED), whether every machine conclusion is
traceable to authoritative EMS semantics and retained evidence (TRACEABLE), and whether the package
meets the DEMO-1 charter's acceptance criterion (ACCEPTANCE) -- each on its own, in the Phase 21 /
23 / 27 / 28 / 29 / 31 pattern.

**Written by an agent; every unasked or unruled field is unruled on purpose.** Every field below
reading `NOT YET ASKED` or `NOT YET RULED` was left that way deliberately by the executor that
wrote this skeleton. Nothing here is a developer ruling, an approval, an inference or a default.
An unruled item is the correct, honest state of this record until the checkpoint is actually
performed (CLAUDE.md Section Human checkpoints: "If a checkpoint has not been performed, the
correct record is that it has not been performed.").

**Only the orchestrator writes a ruling field, and only verbatim.** The orchestrator -- never a
subagent -- asks each item through its own `AskUserQuestion` call in the main session, one call
per item. After each answer, the orchestrator alone writes that item's question as asked, its
options offered in order, and its `### Developer Ruling` body, exactly as `AskUserQuestion`
returned it, with no paraphrase, normalisation or translation. A free-text answer, including a
condition, is recorded as the option `Other`, with the text in the notes. No agent may author,
infer, pre-fill, relay or record a ruling on this record's behalf (CLAUDE.md Section Human
checkpoints).

**Committed alone, before any tracking write.** Once ruled, this record is committed by itself,
with an explicit path, before `.planning/STATE.md`, `.planning/ROADMAP.md` or
`.planning/REQUIREMENTS.md` are touched, before the JSON acceptance record is written, and before
anything downstream consumes it.

**A partial ruling closes only what it covers.** An item the developer does not answer stays
`NOT YET ASKED` and `NOT YET RULED`. ACCOUNTED, TRACEABLE and ACCEPTANCE are independent items:
each is asked in its own `AskUserQuestion` call and recorded whatever the developer rules on the
others. A ruling on ACCOUNTED or TRACEABLE never implies a ruling on ACCEPTANCE, and ACCEPTANCE is
never inferred from either.

**Never auto-approvable.** This checkpoint carries `gate="blocking"` and is never satisfied by
agent-authored text. It is never auto-approved, whatever `workflow.auto_advance`,
`workflow._auto_chain_active` or `workflow.human_verify_mode` says, and not by D32-17 or the
standing unattended ruling of 2026-09-17 (run continuously, stop only at blocking gates) -- both
stop *at* this gate. An executor that reaches the checkpoint task halts and returns; it does not
call `AskUserQuestion` and it does not write to this file.

**What a ruling here is.** A ruling here is the developer's ruling on the run package. It is never
a conclusion about the target repository. Exit code 0, a byte-identical replay and a sealed package
are not acceptance; only the developer's ruling on ACCEPTANCE is.

**Where the material lives.** Everything the developer reviews, and every question exactly as it
will be asked, is in
`.planning/phases/32-demo-1-acceptance-certification/32-ACCEPTANCE-REVIEW-PACKET.md`, referenced
item by item below. This record carries no duplicate of that material; it carries only each item's
question, options and ruling.

## ACCOUNTED — Whether every control in the declared assessment scope is accounted for (ACCEPT-03; the charter criterion's first limb)

**Presented in:** 32-ACCEPTANCE-REVIEW-PACKET.md § ACCOUNTED

**Question as asked:** The DEMO-1 charter's acceptance criterion has two limbs. This item asks the first only. For the one sealed DEMO-1B package (sha256 7b236e26df7a2133622d3bc790a22f87a14101793748175e33d7907994d48e7e): is every control in the declared assessment scope accounted for? § ACCOUNTED presents, as measured, the 21 control results, the per-state counts and the comparison with the pre-registered prediction. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim. Your answer here decides nothing about TRACEABLE or ACCEPTANCE. (32-ACCEPTANCE-REVIEW-PACKET.md § ACCOUNTED)

**Options offered, in order:** `Meets`; `Does not meet`; `Not ruling now`

### Developer Ruling

**Option selected (verbatim):** "Meets"

**Free-text notes (verbatim):** none

**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-03; not relayed through any subagent.

## TRACEABLE — Whether every machine conclusion is traceable to authoritative EMS semantics and retained evidence (ACCEPT-03; the charter criterion's second limb)

**Presented in:** 32-ACCEPTANCE-REVIEW-PACKET.md § TRACEABLE

**Question as asked:** This item asks the second limb only. For the same sealed package: is every machine conclusion traceable to authoritative EMS semantics and retained evidence? § TRACEABLE presents, as measured, each control's condition codes and applicability-rule citation, the evidence records and which controls cite them, the retained-request ledger, the certifying replay record and the disclosures. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim. Your answer here decides nothing about ACCOUNTED or ACCEPTANCE. (32-ACCEPTANCE-REVIEW-PACKET.md § TRACEABLE)

**Options offered, in order:** `Meets`; `Does not meet`; `Not ruling now`

### Developer Ruling

**Option selected (verbatim):** "Meets"

**Free-text notes (verbatim):** none

**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-03; not relayed through any subagent.

## ACCEPTANCE — Whether the one sealed DEMO-1B package meets the DEMO-1 charter's acceptance criterion (ACCEPT-03)

**Presented in:** 32-ACCEPTANCE-REVIEW-PACKET.md § ACCEPTANCE

**Question as asked:** Does the one sealed DEMO-1B package meet the DEMO-1 charter's acceptance criterion: that an independently selected external codebase can be assessed end-to-end with every control in the declared assessment scope accounted for and every machine conclusion traceable to authoritative EMS semantics and retained evidence? This is your ruling on the run package; it is not a conclusion about the target repository. Exit code 0, a byte-identical replay and a sealed package are not acceptance, and nothing is inferred from your answers on ACCOUNTED or TRACEABLE. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the phase stays open until you resolve it. (32-ACCEPTANCE-REVIEW-PACKET.md § ACCEPTANCE)

**Options offered, in order:** `Meets`; `Does not meet`; `Not ruling now`

### Developer Ruling

**Option selected (verbatim):** "Meets"

**Free-text notes (verbatim):** none

**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-03; not relayed through any subagent.
