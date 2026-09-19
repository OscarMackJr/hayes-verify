# Phase 23 -- Supported-Control Profile Review Checkpoint Record

**What this record is (PROFILE-02, D23-15).** This is the committed ruling record for Phase 23's
single blocking checkpoint: whether condition 6's ownership by the Phase 27 target gate is accepted,
which membership rule defines the candidate profile, how `control_version` and `profile_version` are
filled, and whether the evidence-source class vocabulary, the `when_authority_absent` and
`human_review_triggers` assignments and the collector and evaluator binding ids are approved --
seven items in total, each its own separately asked question. It answers start ruling Q3's
"proposes a small candidate profile for developer approval". No supported-control profile exists,
and none can be consumed by any later phase, until the developer's ruling is recorded here.

**Written by an agent; every unasked or unruled field is unruled on purpose.** Every field below
reading `NOT YET ASKED` or `NOT YET RULED` was left that way deliberately by the executor that wrote
this skeleton. Nothing here is a developer ruling, an approval, a rejection, an inference or a
default. An unruled item is the correct, honest state of this record until the checkpoint is
actually performed (CLAUDE.md Section Human checkpoints: "If a checkpoint has not been performed,
the correct record is that it has not been performed.").

**Only the orchestrator writes a ruling field, and only verbatim.** The orchestrator -- never a
subagent -- asks each item through its own `AskUserQuestion` call in the main session. After each
answer, the orchestrator alone writes that item's question as asked, its options offered in order,
and its `### Developer Ruling` body: the option selected and any free-text notes exactly as
`AskUserQuestion` returned them, with no paraphrase, normalisation or translation, plus a provenance
line naming the date and stating the answer was not relayed through any subagent. A free-text answer
is recorded as the option `Other`, with the text in the notes. No agent may author, infer, pre-fill,
relay or record a ruling on this record's behalf (CLAUDE.md Section Human checkpoints; D23-15).

**Committed alone, before any tracking write and before anything consumes it.** This record is
committed by itself, with an explicit path, before `.planning/STATE.md`, `.planning/ROADMAP.md` or
`.planning/REQUIREMENTS.md` are touched and before plan 23-08 runs. That commit is the ruling-record
commit 23-08 pins and branches on; nothing reads this record before it exists in history.

**A partial ruling closes only what it covers.** Under CLAUDE.md's partial-ruling rule and D23-09,
an item the developer does not answer stays `NOT YET ASKED` and `NOT YET RULED`, and a ruling on one
item never implies a ruling on any other. The stop rules may end the questions early: a selection of
`Reject: it excludes` at O6, or of an empty rule at M1, makes the candidate empty whatever else
would be ruled, so no further item is asked and the rest stay unasked and unruled. An unruled item
is reported by the Phase 21 parser as `RULING_SECTION_NOT_YET_RULED` and makes
`demo1a_profile_approval_gate.profile_branch` read `PROFILE_NOT_APPROVED`.

**The approving options are pinned elsewhere, never restated here.** Each item's approving option is
pinned in `23-07-PLAN.md`'s own objective table and in
`src/hayes_verify/demo1a_profile_approval_gate.py`'s `APPROVING_OPTIONS`. "Approving" means only
that a profile may be built from that content; it is not a recommendation, and every option is the
developer's to choose. An item whose selected option is not its pinned approving option routes to
gap closure scoped to exactly that item; approved items are not re-asked.

**Never auto-approvable.** This checkpoint carries `gate="blocking"` and is never satisfied by
agent-authored text. It is never auto-approved, whatever `workflow.auto_advance`,
`workflow._auto_chain_active` or `workflow.human_verify_mode` says, and whatever the standing
unattended ruling says -- that ruling stops *at* this gate. An executor that reaches the checkpoint
task halts and returns; it does not call `AskUserQuestion` and it does not write to this file.

**Where the material lives.** Everything the developer reviews -- the condition map at the pin, the
DEMO-0 cross-check, every membership rule with its members, its controls digest and every excluded
control's blocking conditions, the version, class, fallback and binding material, the EMS authority
requests, and the questions exactly as they will be asked -- is in
`.planning/phases/23-supported-control-profile-its-approval-gate/23-REVIEW-PACKET.md`, referenced
item by item below. This record carries no duplicate of that material; it carries only each item's
question, options and ruling.

## O6 — Condition 6 ownership by the Phase 27 target gate

**Presented in:** 23-REVIEW-PACKET.md § O6

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## M1 — Membership rule kind

**Presented in:** 23-REVIEW-PACKET.md § M1

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## M2 — Non-empty membership rule and candidate set

**Presented in:** 23-REVIEW-PACKET.md § M2

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## V1 — control_version and profile_version fill

**Presented in:** 23-REVIEW-PACKET.md § V1

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## E1 — Evidence-source class vocabulary

**Presented in:** 23-REVIEW-PACKET.md § E1

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## F1 — when_authority_absent and human_review_triggers

**Presented in:** 23-REVIEW-PACKET.md § F1

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## B1 — Collector and evaluator binding ids

**Presented in:** 23-REVIEW-PACKET.md § B1

**Question as asked:** NOT YET ASKED

**Options offered, in order:** NOT YET ASKED

### Developer Ruling

NOT YET RULED

## Disposition derivation (orchestrator, mechanical)

**Purpose.** Once the rulings above are recorded, the orchestrator compares each item's selected
option, verbatim, with the approving options pinned in `23-07-PLAN.md` and
`demo1a_profile_approval_gate.APPROVING_OPTIONS`, records the disposition `APPROVING`,
`NOT APPROVING` or `NOT ASKED` for each, and records the output of
`demo1a_profile_approval_gate.profile_branch` over this record's text. This section is a mechanical
derivation from the rulings above, not a ruling: it decides nothing, it adds nothing to what was
selected, and it never infers approval of an item that was not asked or not answered.

NOT YET DERIVED
