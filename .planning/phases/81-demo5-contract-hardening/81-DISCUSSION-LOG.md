# Phase 81: demo5 Contract Hardening - Discussion Log

> **Audit trail only.** Do not use this file as input to planning, research or execution agents.
> 81-CONTEXT.md holds the decisions; this log keeps the alternatives that were considered.

**Date:** 2026-12-09
**Phase:** 81-demo5-contract-hardening
**Areas discussed:** Refusal codes; Real-data trip policy; IN-03 override form; Plan split and order. The developer
selected all four.

**Relay path:** the orchestrator asked every question through its own `AskUserQuestion` in the main session. All were
`multiSelect` false, except the area selection. No subagent sat between any question and its answer.
"(Recommended)" marks the orchestrator's recommendation.

---

## Refusal codes

| Question | Options offered, in order | Selected |
|----------|---------------------------|----------|
| Codes | Minimal new codes (Recommended); One new code per rule; Planner decides per row | Minimal new codes (Recommended) |

## Real-data trip policy

| Question | Options offered, in order | Selected |
|----------|---------------------------|----------|
| Trap 7 | STOP and ask (Recommended); Narrow the fix, disclose | STOP and ask (Recommended) |
| Pin timing | Last set + early probe (Recommended); Last verify set only | Last set + early probe (Recommended) |

## IN-03 override form

| Question | Options offered, in order | Selected |
|----------|---------------------------|----------|
| IN-03 | Make them private (Recommended); Keep public, check $id | Make them private (Recommended) |

## Plan split and order

| Question | Options offered, in order | Selected |
|----------|---------------------------|----------|
| Plans | 3 plans by requirement (Recommended); 2 plans; Planner decides | 3 plans by requirement (Recommended) |
| Test files | Existing files only (Recommended); Allow new files | Existing files only (Recommended) |

## Claude's Discretion

- The wording of the *(proposed)* docstring tests.
- The form of `test_one_content_digest_formula`.
- The CR77-IN-06 pattern. It stays bound by D81-05.

## Deferred Ideas

None.
