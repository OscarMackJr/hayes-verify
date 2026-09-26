# Phase 27 -- DEMO-1B Closing Review Gate Checkpoint Record

**What this record is (CERTIFY-02).** This is the committed ruling record for Phase 27's single
blocking checkpoint: the closing review gate the v4.0 milestone-start rulings named (Q1: two
authority domains, with the review gate between them; Q2: a target named only at this gate; Q5:
v4.0 is DEMO-1A, v4.1 is DEMO-1B). D27-01 selected "Ask at 27's checkpoint (Recommended)": Phase 27
runs unattended up to this one blocking `checkpoint:human-verify` checkpoint, where the
orchestrator asks each item below as its own question and records each answer verbatim, in the
Phase 21 / 23 pattern.

**Written by an agent; every unasked or unruled field is unruled on purpose.** Every field below
reading `NOT YET ASKED` or `NOT YET RULED` was left that way deliberately by the executor that
wrote this skeleton. Nothing here is a developer ruling, an approval, a rejection, an inference or
a default. An unruled item is the correct, honest state of this record until the checkpoint is
actually performed (CLAUDE.md Section Human checkpoints: "If a checkpoint has not been performed,
the correct record is that it has not been performed.").

**Only the orchestrator writes a ruling field, and only verbatim.** The orchestrator -- never a
subagent -- asks each item through its own `AskUserQuestion` call in the main session. After each
answer, the orchestrator alone writes that item's question as asked, its options offered in order,
and its `### Developer Ruling` body, exactly as `AskUserQuestion` returned it, with no paraphrase,
normalisation or translation. A free-text answer is recorded as the option `Other`, with the text
in the notes. No agent may author, infer, pre-fill, relay or record a ruling on this record's
behalf (CLAUDE.md Section Human checkpoints).

**Committed alone, before any tracking write.** This record is committed by itself, with an
explicit path, before `.planning/STATE.md`, `.planning/ROADMAP.md` or `.planning/REQUIREMENTS.md`
are touched and before anything downstream consumes it.

**A partial ruling closes only what it covers (D27-02, D27-03).** An item the developer does not
answer stays `NOT YET ASKED` and `NOT YET RULED`, and carries into v4.1, which cannot open until
every one is ruled. There are no pre-declared stop rules: whatever a rejection of one item means
for the others is a separate question the orchestrator asks later, and every remaining item is
still asked, independently. A rejection of a load-bearing item is recorded verbatim; the record is
not edited to remove or soften it.

**CERT is its own item, separate from every DEMO-1B item (D27-04).** Rejecting the DEMO-1A
certification package does not block recording the other answers, and no other item's answer
implies anything about CERT.

**Never auto-approvable.** This checkpoint carries `gate="blocking"` and is never satisfied by
agent-authored text. It is never auto-approved, whatever `workflow.auto_advance`,
`workflow._auto_chain_active` or `workflow.human_review_mode` says, and whatever the standing
unattended ruling (2026-09-17: run continuously, stop only at blocking gates) says -- that ruling
stops *at* this gate. An executor that reaches the checkpoint task halts and returns; it does not
call `AskUserQuestion` and it does not write to this file.

**Where the material lives.** Everything the developer reviews -- the certification package, the
target-tuple criteria, the profile and evidence-class options with their measured consequences, the
agent-drafted single-use authorization and CLAUDE.md Scope-amendment text, the Phase 23 open items,
and every question exactly as it will be asked -- is in
`.planning/phases/27-certification-the-closing-review-gate/27-REVIEW-PACKET.md`, referenced item by
item below. This record carries no duplicate of that material; it carries only each item's
question, options and ruling.

## CERT — Acceptance of the DEMO-1A certification package

**Presented in:** 27-REVIEW-PACKET.md § CERT

**Question as asked:** Do you accept the DEMO-1A certification package (docs/demo1a/DEMO_1A_CERTIFICATION.json, its generated view, and the certifying measurement docs/demo1a/DEMO_1A_CERTIFYING_MEASUREMENT.json) as a record of the verified build? It certifies the build, never any target's compliance. Your answer here does not change how any other item is asked or recorded. (27-REVIEW-PACKET.md § CERT)

**Options offered, in order:** `Accept as build record`; `Reject`

### Developer Ruling

**Option selected (verbatim):** "Accept as build record"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-09-25; not relayed through any subagent.

## TARGET — DEMO-1B target repository

**Presented in:** 27-REVIEW-PACKET.md § TARGET

**Question as asked:** Which repository is DEMO-1B's single target? § TARGET states the criteria it must meet. To name one, choose Other and type it: it is recorded verbatim, and no agent verifies, looks up, resolves or contacts it. (27-REVIEW-PACKET.md § TARGET)

**Options offered, in order:** `Leave unnamed for now`; `Type it via Other`

### Developer Ruling

**Option selected (verbatim):** "Other"
**Free-text notes (verbatim):** "https://github.com/oscarmackjr-twg/RiskMVP"
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-09-25. The first call (TARGET, SHA, OWNER together) was declined by the developer to ask a clarifying question, answered in the main session; the re-asked call returned the label `Type it via Other` with no typed value; a follow-up AskUserQuestion the same day returned the typed value recorded above, so it is recorded as `Other` with that text. Not relayed through any subagent.

## SHA — DEMO-1B exact commit SHA

**Presented in:** 27-REVIEW-PACKET.md § SHA

**Question as asked:** Which exact commit of that repository does DEMO-1B assess? The criterion is a full 40-hex commit SHA. To give it, choose Other and type it: it is recorded verbatim and never resolved against any repository. (27-REVIEW-PACKET.md § SHA)

**Options offered, in order:** `Leave unnamed for now`; `Type it via Other`

### Developer Ruling

**Option selected (verbatim):** "Other"
**Free-text notes (verbatim):** "42aa362c76980a934fbaa470e603b48c7ef4b0b7"
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-09-25. The first call (TARGET, SHA, OWNER together) was declined by the developer to ask a clarifying question, answered in the main session; the re-asked call returned the label `Type it via Other` with no typed value; a follow-up AskUserQuestion the same day returned the typed value recorded above, so it is recorded as `Other` with that text. Not relayed through any subagent.

## OWNER — Evidence of the target owner's approval

**Presented in:** 27-REVIEW-PACKET.md § OWNER

**Question as asked:** What evidence shows the target's owner approved the DEMO-1B run? § OWNER states what counts. To give it, choose Other and type it: it is recorded verbatim and never verified or followed up by an agent. (27-REVIEW-PACKET.md § OWNER)

**Options offered, in order:** `Leave unnamed for now`; `Type it via Other`

### Developer Ruling

**Option selected (verbatim):** "Other"
**Free-text notes (verbatim):** "Developer is the sole owner and committer; approval is this ruling. Dated."
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-09-25. The first call (TARGET, SHA, OWNER together) was declined by the developer to ask a clarifying question, answered in the main session; the re-asked call returned the label `Type it via Other` with no typed value; a follow-up AskUserQuestion the same day returned the typed value recorded above, so it is recorded as `Other` with that text. Not relayed through any subagent.

## PROFILE — DEMO-1B supported-control profile

**Presented in:** 27-REVIEW-PACKET.md § PROFILE

**Question as asked:** Which supported-control profile should DEMO-1B run? Each option's excluded controls, and how they would resolve, are in § PROFILE, measured from the approved profile and the fixture golden. No option carries a preference. (27-REVIEW-PACKET.md § PROFILE)

**Options offered, in order:** `Full profile: 21 controls`; `Repo + platform: 17`; `Repository only: 15`

### Developer Ruling

**Option selected (verbatim):** "Full profile: 21 controls"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-09-25; not relayed through any subagent.

## CLASSES — DEMO-1B evidence-source classes

**Presented in:** 27-REVIEW-PACKET.md § CLASSES

**Question as asked:** Which evidence-source classes may DEMO-1B acquire? § CLASSES cites, per class, what acquisition exists in this codebase and what is not verified about a read-only GitHub API run. No option carries a preference. (27-REVIEW-PACKET.md § CLASSES)

**Options offered, in order:** `All six classes`; `Repository + platform`; `Repository only`

### Developer Ruling

**Option selected (verbatim):** "All six classes"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-09-25; not relayed through any subagent.

## AUTHZ — Single-use authorization (agent draft)

**Presented in:** 27-REVIEW-PACKET.md § AUTHZ

**Question as asked:** Do you adopt the agent-drafted single-use authorization in § AUTHZ? Adopting it is your act. If the target repository, commit SHA and owner approval are not all named at this gate, an adopted authorization is recorded as incomplete and is not valid until a later ruling binds them (D27-09). For Adopt with edits, give your edited wording; it is recorded verbatim. (27-REVIEW-PACKET.md § AUTHZ)

**Options offered, in order:** `Adopt as drafted`; `Adopt with edits`; `Not adopt now`

### Developer Ruling

**Option selected (verbatim):** "Adopt as drafted"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-09-25; not relayed through any subagent.

## SCOPE — CLAUDE.md Scope amendment (agent draft)

**Presented in:** 27-REVIEW-PACKET.md § SCOPE

**Question as asked:** Do you adopt the agent-drafted CLAUDE.md Scope amendment in § SCOPE, for v4.1's opening? CLAUDE.md is not edited in v4.0, whatever you choose. For Adopt with edits, give your edited wording; it is recorded verbatim. (27-REVIEW-PACKET.md § SCOPE)

**Options offered, in order:** `Adopt as drafted`; `Adopt with edits`; `Not adopt now`

### Developer Ruling

**Option selected (verbatim):** "Adopt as drafted"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-09-25; not relayed through any subagent.

## P23-5 — Phase 23 open item 5: the EMS authority request register

**Presented in:** 27-REVIEW-PACKET.md § P23-5

**Question as asked:** Not a DEMO-1B precondition. Should the EMS authority request register (docs/demo1a/DEMO_1A_EMS_AUTHORITY_REQUESTS.md) be sent, and if so, to whom? Hayes wrote it; sending it is not Hayes's act. (27-REVIEW-PACKET.md § P23-5)

**Options offered, in order:** `Do not send now`; `Send: recipient in Other`

### Developer Ruling

**Option selected (verbatim):** "Send: recipient in Other"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-09-25. It returned this label with no recipient; a follow-up AskUserQuestion for the recipient was interrupted by the developer before any answer, so no recipient is recorded. Not relayed through any subagent.

## P23-6A — Phase 23 open item 6: drawing on origin/main rows

**Presented in:** 27-REVIEW-PACKET.md § P23-6A

**Question as asked:** Not a DEMO-1B precondition. May any later phase draw on an origin/main row? No v4.0 phase has drawn on one. (27-REVIEW-PACKET.md § P23-6A)

**Options offered, in order:** `None may be drawn on`; `Ask per row when needed`

### Developer Ruling

**Option selected (verbatim):** "Ask per row when needed"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-09-25; not relayed through any subagent.

## P23-6B — Phase 23 open item 6: retiring RECORDED_EMS_PIN

**Presented in:** 27-REVIEW-PACKET.md § P23-6B

**Question as asked:** Not a DEMO-1B precondition. Should RECORDED_EMS_PIN be retired in favour of one milestone-wide pin record? (27-REVIEW-PACKET.md § P23-6B)

**Options offered, in order:** `Keep RECORDED_EMS_PIN`; `Retire for one pin record`

### Developer Ruling

**Option selected (verbatim):** "Keep RECORDED_EMS_PIN"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-09-25; not relayed through any subagent.

## P23-7 — Phase 23 open item 7: risk acceptances rated high or above

**Presented in:** 27-REVIEW-PACKET.md § P23-7

**Question as asked:** Not a DEMO-1B precondition. Do you accept the risk acceptances rated high or above that are listed in § P23-7? The list: T-27-67. (27-REVIEW-PACKET.md § P23-7)

**Options offered, in order:** `Accept as listed`; `Reject as listed`

### Developer Ruling

**Option selected (verbatim):** "Accept as listed"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-09-25; not relayed through any subagent.

## UNFIXED-DI-25-03b — Certifying-suite failure DI-25-03b not fixable within the rules

**Presented in:** 27-REVIEW-PACKET.md § UNFIXED-DI-25-03b

**Question as asked:** The certifying run still fails tests/test_lint_line_length_regression.py::test_the_gate_surface_and_the_ruff_config_reach_agree (DI-25-03b), which Phase 27 could not fix within the rules: editing or moving `.claude/hooks/` is outside every Phase 27 file set (H6) and `guard.py` is the hook that enforces CLAUDE.md here; untracking the hooks changes the repository's governance tooling; admitting a second non-`scripts/` residual would relax an existing test and the developer-ruled accepted residual (`12-LINT-MEASUREMENT.md`, 2026-09-06) How is it handled? (27-REVIEW-PACKET.md § UNFIXED-DI-25-03b)

**Options offered, in order:** `Carry open as disclosed`; `Authorize a v4.1 fix`

### Developer Ruling

**Option selected (verbatim):** "Other"
**Free-text notes (verbatim):** "Resolved 2026-09-25 outside all Phase 27 file sets by developer chore commits 8e99dd42f6 (reflow; ruff E501 clean), 95e2d99b2f (relocation to scripts/claude_hooks/, the only permitted ungated .py location) and 074858bff6 (preflight module count 19). No test relaxed; no residual admitted; 12-LINT-MEASUREMENT.md unchanged. tests/test_lint_line_length_regression.py: 8 passed. Hook registration in the developer's user-level Claude settings re-pointed; registration remains outside the repository. Certifying run to be repeated at 074858bff6."
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-09-25; the developer interrupted that call before selecting an option and typed this answer directly in the main session the same day, recorded as `Other` with the text verbatim. Not relayed through any subagent.

## Disposition derivation (orchestrator, mechanical)

**Purpose.** Once the rulings above are recorded, the orchestrator computes each item's
disposition through `derive_dispositions` (`tests/test_demo1a_certification_gate_record.py`), a
mechanical derivation from the rulings above, never a ruling: it decides nothing, it adds nothing
to what was selected, and it never infers approval of an item that was not asked or not ruled.

**Mechanical derivation, not a ruling.** Values printed by `derive_dispositions` over the rulings above on 2026-09-25. It decides nothing and infers nothing; every item was ruled, so no item carries into v4.1 as NOT YET RULED.

| Item | Selected option (verbatim) | Disposition (mechanical) |
|------|----------------------------|--------------------------|
| CERT | Accept as build record | ACCEPTED |
| TARGET | Other | NAMED |
| SHA | Other | NAMED; SHA_SHAPE_MATCH |
| OWNER | Other | NAMED |
| PROFILE | Full profile: 21 controls | SELECTED: Full profile: 21 controls |
| CLASSES | All six classes | SELECTED: All six classes |
| AUTHZ | Adopt as drafted | ADOPTED AS DRAFTED |
| SCOPE | Adopt as drafted | ADOPTED AS DRAFTED |
| P23-5 | Send: recipient in Other | SELECTED: Send: recipient in Other |
| P23-6A | Ask per row when needed | SELECTED: Ask per row when needed |
| P23-6B | Keep RECORDED_EMS_PIN | SELECTED: Keep RECORDED_EMS_PIN |
| P23-7 | Accept as listed | SELECTED: Accept as listed |
| UNFIXED-DI-25-03b | Other | OTHER (Resolved 2026-09-25 outside all Phase 27 file sets by developer chore commits 8e99dd42f6 (reflow; ruff E501 clean), 95e2d99b2f (relocation to scripts/claude_hooks/, the only permitted ungated .py location) and 074858bff6 (preflight module count 19). No test relaxed; no residual admitted; 12-LINT-MEASUREMENT.md unchanged. tests/test_lint_line_length_regression.py: 8 passed. Hook registration in the developer's user-level Claude settings re-pointed; registration remains outside the repository. Certifying run to be repeated at 074858bff6.) |
