# Phase 16: Control Support Matrix - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md — this log preserves the alternatives considered.

**Date:** 2026-09-11
**Phase:** 16-control-support-matrix
**Areas discussed:** Published evaluator surface, PROVISIONAL catalog status, Conditions with no target, State & reason precedence

---

## Published evaluator surface

**Q: For § 7 conditions 4/5, what must be PUBLISHED for a row to pass?**

| Option | Description | Selected |
|--------|-------------|----------|
| Row + code both committed | Committed v1_5 row AND tracked evaluator/collector code; likely 0 eligible | ✓ |
| Committed registry row suffices | v1_5 IMPLEMENTED row passes; untracked code noted | |
| Split: row passes, code gates state | Row satisfies 'defined'; untracked code forces PARTIAL | |

**Q: v1_5 header IMPLEMENTED=3 vs 24 IMPLEMENTED rows?**

| Option | Description | Selected |
|--------|-------------|----------|
| Rows govern; contradiction blocks | Computed finding; blocks rows resting on it | ✓ |
| Rows govern; record as note | No eligibility effect | |
| Whole source UNRESOLVED | Block every row citing v1_5 | |

**Q: CTRL-05's 'tracked rules files' don't exist — how to record?**

| Option | Description | Selected |
|--------|-------------|----------|
| Record as measured absence | Derived from git ls-files in the artifact | ✓ |
| Amend REQUIREMENTS.md too | Dated measured amendment to CTRL-05 | |

**Q: Candidate delta depth?**

| Option | Description | Selected |
|--------|-------------|----------|
| Full shadow classification | Same classifier, candidate sources admitted, separately labelled | ✓ |
| Field-level diff only | Which fields would change, no candidate verdict | |
| Row-level flag + source list | Cheapest | |

**User's choice:** all recommended options.

---

## PROVISIONAL catalog status

**Q: What does PROVISIONAL do to eligibility?**

| Option | Description | Selected |
|--------|-------------|----------|
| Fails #2, not #1 | PROVISIONAL qualifies scope classification → applicability | ✓ |
| Fails #1 for all 80 | Identity not 'known' | |
| Recorded only | No eligibility effect | |

**Q: Catalog vs scope registry disagree on scope/evidence_authority?**

| Option | Description | Selected |
|--------|-------------|----------|
| Disagreement fails #3 | Name both paths and values; no silent pick | ✓ |
| APPROVED scope registry wins | Catalog supplies name only | |
| Catalog wins (primary) | D15-05 primacy for all fields | |

**Q: Use the catalog vs scope.json name comparison?**

| Option | Description | Selected |
|--------|-------------|----------|
| Mismatch fails #1 per row | Makes #1 checkable | ✓ |
| Record only | Notes only | |
| Don't use it | ID set suffices | |

**User's choice:** all recommended options.
**Notes:** Measured afterwards at the pin — 0 name mismatches, 14 scope/evidence_authority
disagreements, PROVISIONAL × 80, APPROVED × 80.

---

## Conditions with no target

**Q: How are the ten conditions represented per row?**

| Option | Description | Selected |
|--------|-------------|----------|
| Ten-key map, tri-state | DEMONSTRATED / NOT_DEMONSTRATED / FAILED + evidence | ✓ |
| Ten-key map, boolean | true/false | |
| blocking_reason only | Text only | |

**Q: § 7 #6 with no target class?**

| Option | Description | Selected |
|--------|-------------|----------|
| NOT_DEMONSTRATED: class undefined | Fixed reason; no class assumed | ✓ |
| Assume a generic class | Stated working class | |
| Drop #6 from the gate | Gate on nine | |

**Q: § 7 #2 — AA3 archive applicability authority acceptable?**

| Option | Description | Selected |
|--------|-------------|----------|
| Cite it; semantic fit is a reason | Archive-scoped semantics recorded in #2's evidence | ✓ |
| Accept as sufficient | Only PROVISIONAL fails #2 | |
| Reject: wrong semantics | #2 FAILED | |

**Q: § 7 #7–#10 — what demonstrates them?**

| Option | Description | Selected |
|--------|-------------|----------|
| A named committed test | Tracked test cited by name | ✓ |
| Agent code inspection | file:line finding | |
| Not demonstrable in DEMO-0 | NOT_DEMONSTRATED by definition | |

**User's choice:** all recommended options.

---

## State & reason precedence

**Q: How is the single machine_support_state chosen?**

| Option | Description | Selected |
|--------|-------------|----------|
| One ordered constant | Pinned precedence tuple, most fundamental gap first | ✓ |
| Map from registry state | Seed from implementation_state, then downgrade | |

**Q: What defines MACHINE_READY?**

| Option | Description | Selected |
|--------|-------------|----------|
| Machine-side subset | #3, #4, #5, #7, #8, #9 all DEMONSTRATED | ✓ |
| All ten conditions | MACHINE_READY ⇔ demo_eligible | |

**Q: HUMAN_REVIEW_REQUIRED vs § 12 Human Review?**

| Option | Description | Selected |
|--------|-------------|----------|
| Keep; define it narrowly | Documented, test-pinned shared-token exception | ✓ |
| Never emit it; use UNSUPPORTED | Written deviation from spec vocabulary | |

**Q: How are the seven § 12 concepts represented?**

| Option | Description | Selected |
|--------|-------------|----------|
| Seven fields, disjoint vocabularies | Explicit NOT_PRODUCED/NOT_PERFORMED for run-dependent ones | ✓ |
| Nested lifecycle object | Seven-key object per row | |
| Only the four DEMO-0 can know | Omit three — fails SC5 | |

**User's choice:** all recommended options.

---

## Claude's Discretion

- `blocking_reason` rendering: every non-DEMONSTRATED condition, condition order, deterministic.
- Exact vocabulary tokens for the non-Machine-Support § 12 fields, within the disjointness rule.
- Schema placement and candidate-block nesting.
- Full-suite run budget (carried from Phase 15).

## Deferred Ideas

- Amending REQUIREMENTS.md CTRL-05 wording — declined.
- Assuming a working target class for #6 — declined.
- Publishing the untracked Hayes candidate set — out of scope.
