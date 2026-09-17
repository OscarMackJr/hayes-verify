# Phase 21: Contracts & the Contracts Review Gate - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md — this log preserves the alternatives considered.

**Date:** 2026-09-17
**Phase:** 21-contracts-the-contracts-review-gate
**Areas discussed:** Outcome vocabulary, Contract linkage, Review checkpoint shape, Decision-record latitude

**Relay path.** Every question was asked through the orchestrator's own `AskUserQuestion` in the main
session; no subagent relayed any question or answer. "(Recommended)" marks the orchestrator's own
recommendation. The developer selected all four areas and chose "Next area" after each, then "I'm ready
for context". No free-text notes were given.

---

## Outcome vocabulary

**Per-control outcome token names**

| Option | Description | Selected |
|--------|-------------|----------|
| Reuse DEMO-0 tokens (Recommended) | PASS, FAIL, UNSUPPORTED, HUMAN_REVIEW_REQUIRED, AUTHORITY_GAP; RESULT-01's 'HUMAN_REVIEW' read as this token | ✓ |
| New DEMO-1A names | Fresh vocabulary with a written mapping to DEMO-0's | |

**Does NOT_APPLICABLE belong in the outcome enum?**

| Option | Description | Selected |
|--------|-------------|----------|
| Yes, with a cited rule (Recommended) | Outcome, but schema requires an EMS applicability rule citation | ✓ |
| No, out of scope instead | Excluded from scope before evaluation, listed separately | |

**Missing or conflicting authority: one outcome or two?**

| Option | Description | Selected |
|--------|-------------|----------|
| One outcome + reason code (Recommended) | AUTHORITY_GAP with a required closed reason code | ✓ |
| Two distinct outcomes | AUTHORITY_MISSING and AUTHORITY_CONFLICT | |

**Run-level terminal status (RESULT-03)**

| Option | Description | Selected |
|--------|-------------|----------|
| Closed run-status enum (Recommended) | Dedicated no-control-resolved value required by schema conditional; no success-shaped word | ✓ |
| Reuse DEMO-0's BLOCKED | BLOCKED with a required reason code | |
| You decide | Leave to research and planning | |

---

## Contract linkage

**How the package holds the target contract and profile**

| Option | Description | Selected |
|--------|-------------|----------|
| Embed copy + digest (Recommended) | Embedded copies plus canonical-JSON sha256; self-contained replay | ✓ |
| Reference by digest only | Identifiers and digests only; files needed alongside | |

**Schema organisation**

| Option | Description | Selected |
|--------|-------------|----------|
| Three files, shared $defs (Recommended) | Common schema via $ref for enum, SHA pattern, citations | ✓ |
| Three fully standalone files | Duplicated shapes with an equality test | |

**What enforces 'unapproved profile cannot be consumed'**

| Option | Description | Selected |
|--------|-------------|----------|
| Schema + loader refusal (Recommended) | Required approval block and a named-reason refusal, each with a negative control | ✓ |
| Schema only | Required approval block only | |

**What the approval record can point at**

| Option | Description | Selected |
|--------|-------------|----------|
| Cite a committed ruling file (Recommended) | Path + commit of a verbatim ruling record, checked by test; fixture approvals never pass as real | ✓ |
| Free-form approver fields | Name, date, free-text ruling | |

---

## Review checkpoint shape

**How many blocking checkpoints**

| Option | Description | Selected |
|--------|-------------|----------|
| One final checkpoint (Recommended) | One gate, separate AskUserQuestion items, each recorded verbatim | ✓ |
| Staged checkpoints | One per contract, then the decision record | |

**How the 289 judgements are put to the developer**

| Option | Description | Selected |
|--------|-------------|----------|
| Tiered: all 53 + summary (Recommended) | 41 adapt + 12 blocked in full; 236 as grouped summary with per-row flagging; ruling states its coverage | ✓ |
| All 289 rows in full | Every rationale read before ruling | |
| Only the 53 that matter | 236 remain unreviewed as a disclosed limit | |

**On rejection or amendment**

| Option | Description | Selected |
|--------|-------------|----------|
| Revise in-phase, re-ask (Recommended) | Gap-closure plans revise rejected parts; new blocking checkpoint on those only | ✓ |
| Record and stop | Record verbatim, halt; replanning decided separately | |

**How 'predates the ruling' is measured**

| Option | Description | Selected |
|--------|-------------|----------|
| Git ancestry (Recommended) | Ruling commit must be an ancestor of every Phase 22-27 commit; planted negative control | ✓ |
| Commit timestamps | Compare first-commit dates | |

---

## Decision-record latitude

**What each CONTRACT-04 item presents**

| Option | Description | Selected |
|--------|-------------|----------|
| Options + one recommendation (Recommended) | Alternatives, measured facts, one labelled agent recommendation | ✓ |
| Single proposal per item | One value to approve or reject | |

**EMS pin framing (HEAD 62a8955, feature branch, no exact tag, 116 dirty)**

| Option | Description | Selected |
|--------|-------------|----------|
| Measure fresh, disclose all (Recommended) | Propose exact HEAD with branch/tag/dirty facts; tagged-release request as an alternative | ✓ |
| Require a tagged commit | Only tag-reachable commits; otherwise an EMS governance request and unresolved pin | |

**origin/main reuse as a decision item**

| Option | Description | Selected |
|--------|-------------|----------|
| Yes, a sixth item (Recommended) | Which adapt rows shape the contracts, shape-only with provenance | ✓ |
| No, five items only | Leave adoption to Phases 22+ | |

**Credential-sweep coverage of the golden location**

| Option | Description | Selected |
|--------|-------------|----------|
| Prove it on a fixture (Recommended) | Named test with planted-marker negative control on a schema-valid fixture package | ✓ |
| Record only | Proving test lands with the package writer in Phase 26 | |

---

## Claude's Discretion

- Exact run-status token names and AUTHORITY_GAP reason codes (within D21-03/D21-04)
- Common schema file name and $defs layout
- Run-identity format
- Evidence-source class vocabulary shape
- Plan and wave split

## Deferred Ideas

None.
