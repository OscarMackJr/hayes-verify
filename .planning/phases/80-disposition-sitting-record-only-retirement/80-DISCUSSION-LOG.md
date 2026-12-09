# Phase 80: Disposition Sitting & Record-Only Retirement - Discussion Log

> **Audit trail only.** Do not use this file as input to planning, research or execution agents.
> 80-CONTEXT.md holds the decisions; this log keeps the alternatives that were considered.

**Date:** 2026-12-09
**Phase:** 80-disposition-sitting-record-only-retirement
**Areas discussed:** Sitting shape; Baseline findings + W1/W2; Records and checks; Evidence before asking.
The developer selected all four.

**Relay path:** the orchestrator asked every question through its own `AskUserQuestion` in the main session. All were
`multiSelect` false, except the area selection. No subagent sat between any question and its answer. "(Recommended)"
marks the orchestrator's recommendation.

---

## Sitting shape

| Question | Options offered, in order | Selected |
|----------|---------------------------|----------|
| Granularity | One per row (Recommended); Group, then per row; Grouped only | One per row (Recommended) |
| Options per row | Accept / Decline+follow-on (Recommended); Accept / Decline only; Accept / Decline / Re-scope | Accept / Decline+follow-on (Recommended) |
| Recommendation marking | Mark research's proposal (Recommended); No recommendation | Mark research's proposal (Recommended) |
| Continue? | Next area; More questions | Next area |

## Baseline findings + W1/W2

| Question | Options offered, in order | Selected |
|----------|---------------------------|----------|
| Findings | Fix-in-82 vs registered red (Recommended); Same, no recommendation; Fix only, ask the route | Fix-in-82 vs registered red (Recommended) |
| W1/W2 | Disclose, no ruling (Recommended); Put both to the sitting | Disclose, no ruling (Recommended) |
| R72-E23 | Close by measurement (Recommended); Only the pre-emptive reshard | Close by measurement (Recommended) |
| Continue? | Next area; More questions | Next area |

## Records and checks

| Question | Options offered, in order | Selected |
|----------|---------------------------|----------|
| Records | Two records (Recommended); One combined record | Two records (Recommended) |
| Checks | .py.txt + self-test (Recommended); New pytest tests | .py.txt + self-test (Recommended) |
| Recurrence | Leave out, note deferred (Recommended); Add in Phase 80; Add as a test in Phase 82 | Leave out, note deferred (Recommended) |
| Continue? | Next area; More questions | Next area |

## Evidence before asking

| Question | Options offered, in order | Selected |
|----------|---------------------------|----------|
| Re-measure | Every row at HEAD (Recommended); CLREC extents only | Every row at HEAD (Recommended) |
| Packet | Committed packet (Recommended); Inline in each question | Committed packet (Recommended) |
| Plans | Three plans (Recommended); Two plans | Three plans (Recommended) |
| Continue? | Next area; More questions | Next area |

## Close

| Question | Options offered, in order | Selected |
|----------|---------------------------|----------|
| Done | I'm ready for context; Explore more gray areas | I'm ready for context |

No free-text notes were given.

## Claude's Discretion

- File names of the records, the packet and the checks.
- The order of the sitting.
- The one-line reasons attached to the Recommended marks.
- The wording of the IN-07 and real-render pin questions, within D80-02.

## Deferred Ideas

- A SUMMARY requirements-key recurrence check (D80-09).
