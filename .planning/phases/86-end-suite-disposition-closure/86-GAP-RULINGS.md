---
phase: 86-end-suite-disposition-closure
plans: 86-07-PLAN.md, 86-09-PLAN.md (gap plans, before dispatch)
ruled: 2026-12-14
---

# Phase 86 gap-plan scope rulings (86-GAP-RULINGS.md)

The developer gave these rulings through AskUserQuestion on 2026-12-14. The plan checker (round 1) flagged two planner
`accept` rows, T-86-86 (86-07) and T-86-104 (86-09), as agent picks that narrow a routed finding. The orchestrator wrote
the questions and the recommendations only. Each selection below is copied verbatim.

## R86-G01 CR-01 scope (86-07, T-86-86)

Question: CR-01 (END72) is fixed in 86-07 only when pass 2 re-ran all six shards; a node that a partial pass 2 did not
collect keeps its pass-1 PASSED, and the reviewer's probe A (one `pass-2 shard-1` header) still prints `[]`.

Selection: "All-six only, carry rest (Recommended)"

Effect: the all-six reading is confirmed. The partial re-run case is a disclosed limit; the round-2 review routes it.

## R86-G02 CR-02 scope (86-09, T-86-104)

Question: CR-02 (CHECK86 `--check-record`) re-derives the exemption lists and the gone79 and param_ids predictions; it
does not re-derive new79 and does not judge the per-entry shard field.

Selection: "Accept limits, disclose (Recommended)"

Effect: 86-09 proceeds as planned; its SUMMARY discloses that new79 and the shard field are not re-derived, and the
round-2 review routes them.
