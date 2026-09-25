# Phase 27: Certification & the Closing Review Gate - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md — this log preserves the alternatives considered.

**Date:** 2026-09-25
**Phase:** 27-Certification & the Closing Review Gate
**Areas discussed:** When the gate is ruled, Packet item shape, 8 failures vs CERTIFY-03, Certification form

Every selection below was made by the developer in the orchestrator's own AskUserQuestion, main
session, not relayed through any subagent.

---

## When the gate is ruled

| Option | Description | Selected |
|--------|-------------|----------|
| Ask at 27's checkpoint (Recommended) | Run up to a blocking checkpoint; ask each item and record verbatim; any item may stay NOT YET RULED | ✓ |
| Close v4.0 with gate open | Prepare the packet, record reached-not-performed, close; ask at v4.1's opening | |
| Present, then you choose | Stop with packet ready, then ask whether to rule now or close with gate open | |

| Option | Description | Selected |
|--------|-------------|----------|
| Yes, closes with gaps (Recommended) | Phase complete once the gate is reached and recorded honestly; unruled items carry to v4.1 | ✓ |
| No, 27 waits for all | Phase 27 and v4.0 stay open until every item is ruled | |

| Option | Description | Selected |
|--------|-------------|----------|
| Record it, stop (Recommended) | Record the rejection verbatim; keep asking other items; the implication becomes a separate milestone-level question | ✓ |
| Stop-rule like Phase 23 | Pre-declared stop rules end the checkpoint on certain rejections | |

| Option | Description | Selected |
|--------|-------------|----------|
| Both, separate items (Recommended) | One item accepts/rejects the DEMO-1A certification (build record, not compliance); the DEMO-1B items follow | ✓ |
| DEMO-1B items only | Certification verified by gsd-verifier only | |

**User's choice:** as marked.

---

## Packet item shape

| Option | Description | Selected |
|--------|-------------|----------|
| Measured options (Recommended) | Full 21-control profile vs. a read-only-GitHub-reachable subset, each with excluded controls, no recommendation | ✓ |
| Approve/reject as-is | One yes/no on carrying the Phase 23 profile unchanged | |
| Open field | Free-text profile and classes | |

| Option | Description | Selected |
|--------|-------------|----------|
| Criteria + free text (Recommended) | Packet states target criteria; free-text answer recorded verbatim; agents verify nothing named | ✓ |
| Defer-only option | Only "Not naming a target yet" plus Other | |

| Option | Description | Selected |
|--------|-------------|----------|
| Ask as separate items (Recommended) | Phase 23 open items 5-7 each asked, marked not a DEMO-1B precondition | ✓ |
| List, don't ask | Listed under "not asked here" and carried | |
| Ask only 5 | Ask only about sending the EMS requests | |

| Option | Description | Selected |
|--------|-------------|----------|
| Draft text, you adopt (Recommended) | Agent drafts of authorization and § Scope amendment; adopt / adopt with edits / not now; CLAUDE.md unedited in 27 | ✓ |
| Criteria only | Packet lists required contents; developer writes them | |

| Option | Description | Selected |
|--------|-------------|----------|
| Still asked, bound later (Recommended) | Every item asked independently; authorization without a tuple recorded incomplete | ✓ |
| Skip if no target | Authorization left NOT YET ASKED if no target named | |

**User's choice:** as marked.

---

## 8 failures vs CERTIFY-03

| Option | Description | Selected |
|--------|-------------|----------|
| Gap-close, then measure (Recommended) | Fix what's fixable in rules before the certifying run; unfixables become checkpoint items; no test relaxed | ✓ |
| Measure, attribute, ask | Run as-is; developer rules whether CERTIFY-03 is met | |
| Measure, report unmet | Record CERTIFY-03 unmet; carry to v4.1 | |

| Option | Description | Selected |
|--------|-------------|----------|
| Yes, Phase 27 writes it (Recommended) | Phase 27 writes the dated RECON-01/02 supersession record | ✓ |
| No, carry it | DI-26-04 stays open into v4.1 | |

| Option | Description | Selected |
|--------|-------------|----------|
| Research, then planner picks (Recommended) | Research the autocrlf flip; planner picks a fix within hard limits | ✓ |
| Record only, don't fix | Record as environment drift; put to developer at checkpoint | |

| Option | Description | Selected |
|--------|-------------|----------|
| Record it, rerun that file (Recommended) | Record the full run verbatim; rerun the timed-out file alone; both recorded | ✓ |
| Rerun the full suite | Repeat the whole run until clean | |
| Fix the margin first | Put DI-26-06 into gap closure | |

**Notes:** Before these questions, the orchestrator measured DI-25-01 (HEAD = v3.0 = pinned blob
`9be5952c…`; the working file's LF-normalised bytes hash to it too; repo-local `core.autocrlf=false`)
and told the developer, so the options reflected that the DEMO-0 artifact is unchanged.

---

## Certification form

| Option | Description | Selected |
|--------|-------------|----------|
| docs/demo1a/ JSON + MD, test-pinned (Recommended) | JSON record with digests + generated Markdown; named test pins it | ✓ |
| Planning-directory record | 27-CERTIFICATION.md only, verifier-checked | |

| Option | Description | Selected |
|--------|-------------|----------|
| Fresh run at certification (Recommended) | Re-run the entry point's replay over the three goldens at the certifying commit | ✓ |
| Cite Phase 26's tests | Cite the replay tests and the certifying suite run | |

| Option | Description | Selected |
|--------|-------------|----------|
| Enumerated, each cited (Recommended) | One entry per limitation, each citing its record/test; build-not-compliance statement; no score | ✓ |
| Narrative section | Prose summary | |

| Option | Description | Selected |
|--------|-------------|----------|
| Planner decides by rule (Recommended) | Planner decides pins under stated rules; supersession measured after the last .gitattributes edit | ✓ |
| No new .gitattributes lines | Avoid .gitattributes; pin endings another way | |

**User's choice:** as marked.

---

## Claude's Discretion

- Module/test naming, certification JSON shape, checkpoint-record module reuse.
- Exact checkpoint option labels (test-pinned; no recommendation labels on profile/class options).
- Checkpoint item order.
- Line-ending pins and sweep coverage under D27-17's rule.

## Deferred Ideas

None.
