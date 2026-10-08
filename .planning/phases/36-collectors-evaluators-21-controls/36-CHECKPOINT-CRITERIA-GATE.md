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

**Question as asked:** CRITERION_009 (D36-02): Is the proposed criterion for EMS-CTRL-009 admitted? Proposal: Administrator enforcement is observed as enabled on the default branch. Comparison: FIELD_EQUALS on enforce_admins.enabled, expected true, read as the JSON boolean true. 36-REVIEW-PACKET.md § CRITERION_009 states how Hayes reads it, the evidence slots it needs and what each answer changes. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the item stays not ruled.

**Options offered, in order:** `Admit as proposed`; `Do not admit`; `Not ruling now`

### Developer Ruling

**Option selected (verbatim):** "Admit as proposed"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-08; not relayed through any subagent.

## CRITERION_010 — Whether EMS-CTRL-010's proposed criterion is admitted

**Presented in:** 36-REVIEW-PACKET.md § CRITERION_010

**Question as asked:** CRITERION_010 (D36-02): Is the proposed criterion for EMS-CTRL-010 admitted? Proposal: The review count is compared to a threshold the developer has not ruled. Comparison: FIELD_AT_LEAST on required_pull_request_reviews.required_approving_review_count, at least the value asked separately as REVIEW_COUNT_010. 36-REVIEW-PACKET.md § CRITERION_010 states how Hayes reads it, the evidence slots it needs and what each answer changes. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the item stays not ruled.

**Options offered, in order:** `Admit as proposed`; `Do not admit`; `Not ruling now`

### Developer Ruling

**Option selected (verbatim):** "Admit as proposed"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-08; not relayed through any subagent.

## CRITERION_011 — Whether EMS-CTRL-011's proposed criterion is admitted

**Presented in:** 36-REVIEW-PACKET.md § CRITERION_011

**Question as asked:** CRITERION_011 (D36-02): Is the proposed criterion for EMS-CTRL-011 admitted? Proposal: A CODEOWNERS file is observed; presence alone is bound to that fact. Comparison: ARTIFACT_PRESENT on CODEOWNERS blob path at the pinned SHA, presence only; a match routes to human review and never to PASS (PRESENCE_ONLY ruling). 36-REVIEW-PACKET.md § CRITERION_011 states how Hayes reads it, the evidence slots it needs and what each answer changes. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the item stays not ruled.

**Options offered, in order:** `Admit as proposed`; `Do not admit`; `Not ruling now`

### Developer Ruling

**Option selected (verbatim):** "Admit as proposed"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-08; not relayed through any subagent.

## CRITERION_012 — Whether EMS-CTRL-012's proposed criterion is admitted

**Presented in:** 36-REVIEW-PACKET.md § CRITERION_012

**Question as asked:** CRITERION_012 (D36-02): Is the proposed criterion for EMS-CTRL-012 admitted? Proposal: Required signatures are observed as enabled on the default branch. Comparison: FIELD_EQUALS on required_signatures.enabled, expected true, read as the JSON boolean true. 36-REVIEW-PACKET.md § CRITERION_012 states how Hayes reads it, the evidence slots it needs and what each answer changes. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the item stays not ruled.

**Options offered, in order:** `Admit as proposed`; `Do not admit`; `Not ruling now`

### Developer Ruling

**Option selected (verbatim):** "Admit as proposed"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-08; not relayed through any subagent.

## CRITERION_013 — Whether EMS-CTRL-013's proposed criterion is admitted

**Presented in:** 36-REVIEW-PACKET.md § CRITERION_013

**Question as asked:** CRITERION_013 (D36-02): Is the proposed criterion for EMS-CTRL-013 admitted? Proposal: Ruleset tag patterns are compared to a set the developer has not ruled. Comparison: FIELD_IN_SET on rulesets[].target and rulesets[].conditions.ref_name.include, in the set asked separately as TAG_PATTERN_013 and READING_013. 36-REVIEW-PACKET.md § CRITERION_013 states how Hayes reads it, the evidence slots it needs and what each answer changes. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the item stays not ruled.

**Options offered, in order:** `Admit as proposed`; `Do not admit`; `Not ruling now`

### Developer Ruling

**Option selected (verbatim):** "Admit as proposed"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-08; not relayed through any subagent.

## CRITERION_014 — Whether EMS-CTRL-014's proposed criterion is admitted

**Presented in:** 36-REVIEW-PACKET.md § CRITERION_014

**Question as asked:** CRITERION_014 (D36-02): Is the proposed criterion for EMS-CTRL-014 admitted? Proposal: Linkage is compared over a sample size the developer has not ruled. Comparison: FIELD_AT_LEAST on closingIssuesReferences.totalCount over a pull request sample, at least the value asked separately as SAMPLE_SIZE_014, LINK_MINIMUM_014 and READING_014. 36-REVIEW-PACKET.md § CRITERION_014 states how Hayes reads it, the evidence slots it needs and what each answer changes. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the item stays not ruled.

**Options offered, in order:** `Admit as proposed`; `Do not admit`; `Not ruling now`

### Developer Ruling

**Option selected (verbatim):** "Admit as proposed"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-08; not relayed through any subagent.

## CRITERION_015 — Whether EMS-CTRL-015's proposed criterion is admitted

**Presented in:** 36-REVIEW-PACKET.md § CRITERION_015

**Question as asked:** CRITERION_015 (D36-02): Is the proposed criterion for EMS-CTRL-015 admitted? Proposal: The repository is observed as marked a template; no wider meaning. Comparison: FIELD_EQUALS on is_template, expected true, read as the JSON boolean true. 36-REVIEW-PACKET.md § CRITERION_015 states how Hayes reads it, the evidence slots it needs and what each answer changes. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the item stays not ruled.

**Options offered, in order:** `Admit as proposed`; `Do not admit`; `Not ruling now`

### Developer Ruling

**Option selected (verbatim):** "Admit as proposed"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-08; not relayed through any subagent.

## CRITERION_017 — Whether EMS-CTRL-017's proposed criterion is admitted

**Presented in:** 36-REVIEW-PACKET.md § CRITERION_017

**Question as asked:** CRITERION_017 (D36-02): Is the proposed criterion for EMS-CTRL-017 admitted? Proposal: A standard document is observed; its content adequacy is not judged. Comparison: ARTIFACT_PRESENT on declared standard document path at the pinned SHA, presence only; a match routes to human review and never to PASS (PRESENCE_ONLY ruling). 36-REVIEW-PACKET.md § CRITERION_017 states how Hayes reads it, the evidence slots it needs and what each answer changes. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the item stays not ruled.

**Options offered, in order:** `Admit as proposed`; `Do not admit`; `Not ruling now`

### Developer Ruling

**Option selected (verbatim):** "Admit as proposed"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-08; not relayed through any subagent.

## CRITERION_018 — Whether EMS-CTRL-018's proposed criterion is admitted

**Presented in:** 36-REVIEW-PACKET.md § CRITERION_018

**Question as asked:** CRITERION_018 (D36-02): Is the proposed criterion for EMS-CTRL-018 admitted? Proposal: Secret scanning is observed as enabled; an absent block is a read error. Comparison: FIELD_EQUALS on security_and_analysis.secret_scanning.status, expected enabled, read as the JSON string enabled. 36-REVIEW-PACKET.md § CRITERION_018 states how Hayes reads it, the evidence slots it needs and what each answer changes. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the item stays not ruled.

**Options offered, in order:** `Admit as proposed`; `Do not admit`; `Not ruling now`

### Developer Ruling

**Option selected (verbatim):** "Admit as proposed"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-08; not relayed through any subagent.

## CRITERION_019 — Whether EMS-CTRL-019's proposed criterion is admitted

**Presented in:** 36-REVIEW-PACKET.md § CRITERION_019

**Question as asked:** CRITERION_019 (D36-02): Is the proposed criterion for EMS-CTRL-019 admitted? Proposal: Vulnerability alerts are observed as enabled by the endpoint status. Comparison: FIELD_EQUALS on HTTP status of the vulnerability-alerts endpoint, expected 204, read as the JSON integer 204. 36-REVIEW-PACKET.md § CRITERION_019 states how Hayes reads it, the evidence slots it needs and what each answer changes. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the item stays not ruled.

**Options offered, in order:** `Admit as proposed`; `Do not admit`; `Not ruling now`

### Developer Ruling

**Option selected (verbatim):** "Admit as proposed"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-08; not relayed through any subagent.

## CRITERION_020 — Whether EMS-CTRL-020's proposed criterion is admitted

**Presented in:** 36-REVIEW-PACKET.md § CRITERION_020

**Question as asked:** CRITERION_020 (D36-02): Is the proposed criterion for EMS-CTRL-020 admitted? Proposal: A license is observed as declared; compatibility is not judged. Comparison: ARTIFACT_PRESENT on license.spdx_id, presence only; a match routes to human review and never to PASS (PRESENCE_ONLY ruling). 36-REVIEW-PACKET.md § CRITERION_020 states how Hayes reads it, the evidence slots it needs and what each answer changes. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the item stays not ruled.

**Options offered, in order:** `Admit as proposed`; `Do not admit`; `Not ruling now`

### Developer Ruling

**Option selected (verbatim):** "Admit as proposed"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-08; not relayed through any subagent.

## CRITERION_021 — Whether EMS-CTRL-021's proposed criterion is admitted

**Presented in:** 36-REVIEW-PACKET.md § CRITERION_021

**Question as asked:** CRITERION_021 (D36-02): Is the proposed criterion for EMS-CTRL-021 admitted? Proposal: A graph-derived SBOM is observed; it is not project SBOM generation. Comparison: ARTIFACT_PRESENT on sbom.packages, presence only; a match routes to human review and never to PASS (PRESENCE_ONLY ruling). 36-REVIEW-PACKET.md § CRITERION_021 states how Hayes reads it, the evidence slots it needs and what each answer changes. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the item stays not ruled.

**Options offered, in order:** `Admit as proposed`; `Do not admit`; `Not ruling now`

### Developer Ruling

**Option selected (verbatim):** "Admit as proposed"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-08; not relayed through any subagent.

## CRITERION_022 — Whether EMS-CTRL-022's proposed criterion is admitted

**Presented in:** 36-REVIEW-PACKET.md § CRITERION_022

**Question as asked:** CRITERION_022 (D36-02): Is the proposed criterion for EMS-CTRL-022 admitted? Proposal: Security updates are observed as enabled; triage is not observable. Comparison: FIELD_EQUALS on security_and_analysis.dependabot_security_updates.status, expected enabled, read as the JSON string enabled. 36-REVIEW-PACKET.md § CRITERION_022 states how Hayes reads it, the evidence slots it needs and what each answer changes. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the item stays not ruled.

**Options offered, in order:** `Admit as proposed`; `Do not admit`; `Not ruling now`

### Developer Ruling

**Option selected (verbatim):** "Admit as proposed"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-08; not relayed through any subagent.

## CRITERION_039 — Whether EMS-CTRL-039's proposed criterion is admitted

**Presented in:** 36-REVIEW-PACKET.md § CRITERION_039

**Question as asked:** CRITERION_039 (D36-02): Is the proposed criterion for EMS-CTRL-039 admitted? Proposal: Environment reviewers are compared to an unruled count. Comparison: FIELD_AT_LEAST on environments[].protection_rules[].reviewers, at least the value asked separately as REVIEW_COUNT_039 and READING_039. 36-REVIEW-PACKET.md § CRITERION_039 states how Hayes reads it, the evidence slots it needs and what each answer changes. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the item stays not ruled.

**Options offered, in order:** `Admit as proposed`; `Do not admit`; `Not ruling now`

### Developer Ruling

**Option selected (verbatim):** "Admit as proposed"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-08; not relayed through any subagent.

## CRITERION_042 — Whether EMS-CTRL-042's proposed criterion is admitted

**Presented in:** 36-REVIEW-PACKET.md § CRITERION_042

**Question as asked:** CRITERION_042 (D36-02): Is the proposed criterion for EMS-CTRL-042 admitted? Proposal: A scanner name is observed in workflow text; only presence is read. Comparison: TEXT_PATTERN_PRESENT on workflow file text at the pinned SHA, presence of a literal asked separately as PATTERN_042; a match routes to human review and never to PASS (PRESENCE_ONLY ruling). 36-REVIEW-PACKET.md § CRITERION_042 states how Hayes reads it, the evidence slots it needs and what each answer changes. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the item stays not ruled.

**Options offered, in order:** `Admit as proposed`; `Do not admit`; `Not ruling now`

### Developer Ruling

**Option selected (verbatim):** "Admit as proposed"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-08; not relayed through any subagent.

## CRITERION_079 — Whether EMS-CTRL-079's proposed criterion is admitted

**Presented in:** 36-REVIEW-PACKET.md § CRITERION_079

**Question as asked:** CRITERION_079 (D36-02): Is the proposed criterion for EMS-CTRL-079 admitted? Proposal: Health files are observed; a review is a human act and is not read. Comparison: ARTIFACT_PRESENT on files.readme and files.security, presence only; a match routes to human review and never to PASS (PRESENCE_ONLY ruling). 36-REVIEW-PACKET.md § CRITERION_079 states how Hayes reads it, the evidence slots it needs and what each answer changes. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the item stays not ruled.

**Options offered, in order:** `Admit as proposed`; `Do not admit`; `Not ruling now`

### Developer Ruling

**Option selected (verbatim):** "Admit as proposed"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-08; not relayed through any subagent.

## REVIEW_COUNT_010 — Minimum approving review count for EMS-CTRL-010

**Presented in:** 36-REVIEW-PACKET.md § REVIEW_COUNT_010

**Question as asked:** REVIEW_COUNT_010 (D36-03): What minimum required_approving_review_count must EMS-CTRL-010's branch protection reply show? This value is used only if CRITERION_010 is admitted; while it is not ruled, EMS-CTRL-010 emits UNSUPPORTED with THRESHOLD_NOT_DEVELOPER_RULED. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the item stays not ruled.

**Options offered, in order:** `1`; `2`; `3`; `Not ruling now`

### Developer Ruling

**Option selected (verbatim):** "1"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-08; not relayed through any subagent.

## REVIEW_COUNT_039 — Minimum environment reviewer count for EMS-CTRL-039

**Presented in:** 36-REVIEW-PACKET.md § REVIEW_COUNT_039

**Question as asked:** REVIEW_COUNT_039 (D36-03): What minimum reviewer count must an environment show for EMS-CTRL-039? An environment's count is the number of reviewers entries across its protection_rules. This value is used only if CRITERION_039 is admitted; while it is not ruled, EMS-CTRL-039 emits UNSUPPORTED with THRESHOLD_NOT_DEVELOPER_RULED. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the item stays not ruled.

**Options offered, in order:** `1`; `2`; `3`; `Not ruling now`

### Developer Ruling

**Option selected (verbatim):** "1"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-08; not relayed through any subagent.

## TAG_PATTERN_013 — Tag pattern EMS-CTRL-013's tag-target rulesets name

**Presented in:** 36-REVIEW-PACKET.md § TAG_PATTERN_013

**Question as asked:** TAG_PATTERN_013 (D36-03): Which tag pattern must EMS-CTRL-013's tag-target rulesets name? Each conditions.ref_name.include entry of a ruleset whose target is tag is compared with the ruled pattern as an exact string; READING_013 asks how the entries combine. This value is used only if CRITERION_013 is admitted; while it is not ruled, EMS-CTRL-013 emits UNSUPPORTED with THRESHOLD_NOT_DEVELOPER_RULED. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the item stays not ruled.

**Options offered, in order:** `refs/tags/*`; `refs/tags/v*`; `~ALL`; `Not ruling now`

### Developer Ruling

**Option selected (verbatim):** "refs/tags/*"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-08; not relayed through any subagent.

## SAMPLE_SIZE_014 — Pull request sample size for EMS-CTRL-014

**Presented in:** 36-REVIEW-PACKET.md § SAMPLE_SIZE_014

**Question as asked:** SAMPLE_SIZE_014 (D36-03): How many pull requests form EMS-CTRL-014's sample? The first N pull request nodes of the recorded reply are taken in recorded order; fewer than N recorded is EVIDENCE_INSUFFICIENT. This value is used only if CRITERION_014 is admitted; while it is not ruled, EMS-CTRL-014 emits UNSUPPORTED with THRESHOLD_NOT_DEVELOPER_RULED. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the item stays not ruled.

**Options offered, in order:** `5`; `10`; `25`; `Not ruling now`

### Developer Ruling

**Option selected (verbatim):** "5"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-08; not relayed through any subagent.

## LINK_MINIMUM_014 — Minimum linked issues per sampled pull request

**Presented in:** 36-REVIEW-PACKET.md § LINK_MINIMUM_014

**Question as asked:** LINK_MINIMUM_014 (Open Question 3): What minimum closingIssuesReferences.totalCount must a sampled pull request show for EMS-CTRL-014? The design record lists only SAMPLE_SIZE as unruled, but the comparison also needs this value. It is used only if CRITERION_014 is admitted; while it is not ruled, EMS-CTRL-014 emits UNSUPPORTED with THRESHOLD_NOT_DEVELOPER_RULED. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the item stays not ruled.

**Options offered, in order:** `1`; `2`; `Not ruling now`

### Developer Ruling

**Option selected (verbatim):** "1"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-08; not relayed through any subagent.

## READING_013 — How EMS-CTRL-013's tag patterns combine

**Presented in:** 36-REVIEW-PACKET.md § READING_013

**Question as asked:** READING_013 (Open Question 3): How do the include entries of EMS-CTRL-013's tag-target rulesets combine? The design record states no rule. With no tag-target ruleset the comparison does not match under either option. Used only if CRITERION_013 is admitted; while it is not ruled, EMS-CTRL-013 emits UNSUPPORTED with READING_NOT_DEVELOPER_RULED. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the item stays not ruled.

**Options offered, in order:** `Every entry`; `Any entry`; `Not ruling now`

### Developer Ruling

**Option selected (verbatim):** "Every entry"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-08; not relayed through any subagent.

## READING_014 — How EMS-CTRL-014's sampled pull requests combine

**Presented in:** 36-REVIEW-PACKET.md § READING_014

**Question as asked:** READING_014 (Open Question 3): How do the sampled pull requests of EMS-CTRL-014 combine? The design record states no rule. With an empty sample the comparison does not match under either option. Used only if CRITERION_014 is admitted; while it is not ruled, EMS-CTRL-014 emits UNSUPPORTED with READING_NOT_DEVELOPER_RULED. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the item stays not ruled.

**Options offered, in order:** `Every pull request`; `Any pull request`; `Not ruling now`

### Developer Ruling

**Option selected (verbatim):** "Every pull request"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-08; not relayed through any subagent.

## READING_039 — How EMS-CTRL-039's environments combine

**Presented in:** 36-REVIEW-PACKET.md § READING_039

**Question as asked:** READING_039 (Open Question 3): How do the environments of EMS-CTRL-039 combine? The design record states no rule. With no environment the comparison does not match under either option. Used only if CRITERION_039 is admitted; while it is not ruled, EMS-CTRL-039 emits UNSUPPORTED with READING_NOT_DEVELOPER_RULED. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the item stays not ruled.

**Options offered, in order:** `Every environment`; `Any environment`; `Not ruling now`

### Developer Ruling

**Option selected (verbatim):** "Every environment"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-08; not relayed through any subagent.

## PATTERN_042 — Literal EMS-CTRL-042's workflow text must contain

**Presented in:** 36-REVIEW-PACKET.md § PATTERN_042

**Question as asked:** PATTERN_042 (Open Question 3): Which literal must EMS-CTRL-042's workflow text contain? The design record's expected value, infrastructure scanner name, is a description, not a literal. The ruled literal is matched as an exact, case-sensitive substring. Used only if CRITERION_042 is admitted; while it is not ruled, EMS-CTRL-042 emits UNSUPPORTED with PATTERN_NOT_DEVELOPER_RULED. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the item stays not ruled.

**Options offered, in order:** `checkov`; `tfsec`; `trivy`; `Not ruling now`

### Developer Ruling

**Option selected (verbatim):** "checkov"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-08; not relayed through any subagent.
