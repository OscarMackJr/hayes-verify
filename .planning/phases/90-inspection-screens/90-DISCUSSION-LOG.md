# Phase 90: Inspection Screens - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md. This log keeps the alternatives that were considered.

**Date:** 2026-12-17
**Phase:** 90-inspection-screens
**Areas discussed:** Carried CR89G fixes, Run addressing & navigation, Control Detail depth, Export behaviour

**Relay path.** The orchestrator asked every question in the main session through its own `AskUserQuestion`. No
subagent sat between any question and its answer. Questions were batched up to four per call, one call per area.
`multiSelect` was true only for the area selection and the Info-item selection. "(Recommended)" marks the
orchestrator's recommendation.

---

## Area selection

The developer selected all four areas offered.

## Carried CR89G fixes

| Question | Options | Selected |
|----------|---------|----------|
| WR-01 (POST with cookie, no Origin, accepted) | Require + rewrite (Recommended): every POST needs Origin = own origin or Sec-Fetch-Site: same-origin, coded 403 otherwise; T-89-81 rewritten to accept only non-browser replay and the planted-cookie DoS / Rewrite row only | Require + rewrite |
| WR-02 (two cookie-parser mutants survive) | Add the cases (Recommended) / Accept the survivors | Add the cases |
| IN-02 (invisible or bidi-control approver) | Refuse Cc/Cf (Recommended) / Accept as a pick | Refuse Cc/Cf |
| Info items to fix (multi) | IN-05 Target 500; Server edge INs (CR89-IN-01..04); Core record INs (CR89-IN-07..10); Cookie INs only (CR89G-IN-01/03, document only) | All four |

## Run addressing & navigation

| Question | Options | Selected |
|----------|---------|----------|
| Run URLs | /runs/<run_id> + index (Recommended) / Review-scoped | /runs/<run_id> + index |
| Review→run after restart | From the store ledger (Recommended) / New console record | From the store ledger |
| Phase 89 result page | Redirect to Run Status (Recommended) / Keep both | Redirect to Run Status |
| Unsealed run | Events + coded notice (Recommended) / Coded refusal only | Events + coded notice |

## Control Detail depth

| Question | Options | Selected |
|----------|---------|----------|
| Depth | Row + resolved citations (Recommended) / Row + citation list | Row + resolved citations |
| Display of resolved values | Pretty JSON, capped (Recommended) / Raw bytes, uncapped | Pretty JSON, capped |
| Refusal view | Code + fixed explanation (Recommended) / Code + refusal detail | Code + fixed explanation |

## Export behaviour

| Question | Options | Selected |
|----------|---------|----------|
| Export form | Export page + 2 downloads (Recommended) / Two links on Results | Export page + 2 downloads |
| claim_mismatches non-empty | Refuse report, allow JSON (Recommended) / Refuse both | Refuse report, allow JSON |
| Results JSON bytes | build_results, canonical (Recommended) / Pretty for reading | build_results, canonical |

## Close

"Ready for context" was selected over "Explore more" (the offered topics were refusal planting in tests and the runs
index layout). Both are agent picks in CONTEXT.md.

## Claude's Discretion

Module split, plan order after the carried-findings plan, test names and shards, the display cap, the explanation
texts, the Run Status layout, the planting method per refusal class, and the CR89-IN-03 `--port` rule.

## Deferred Ideas

- CR89-IN-05, IN-06 and IN-11, and CR89G-IN-04, are carried to the v8.0 close. They were not offered in the Info
  selection.
- CR89-IN-13, the browser journey and the governed suite go to Phase 91.
