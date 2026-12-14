---
phase: 86-end-suite-disposition-closure
plans: 86-12-PLAN.md (round-2 gap plan, before dispatch)
ruled: 2026-12-14
---

# Phase 86 round-2 gap-plan scope rulings (86-R2-GAP-RULINGS.md)

The developer gave this ruling through AskUserQuestion on 2026-12-14. The planner found that R2-WR-03's suggested fix
(86-REVIEW-R2.md) cannot be applied as written. It binds `--classify --baseline` to `79-WREG-BASELINE.txt` at the
record's `base79` commit. Neither that file nor `83-WREG-END.txt` exists at `4d73c2a404`: the orchestrator checked with
`git cat-file -e`, and it exited 128 for both. The fix also conflicts with v7.2 start ruling Q5 "Once at end
(Recommended)", which made the v7.1 end suite (`PH83/83-WREG-END.txt`, as 86-03-PLAN.md implements it) the baseline.
The orchestrator wrote the question and the recommendation only. The selection below is copied verbatim.

## R86-R2-G01 R2-WR-03 baseline binding (86-12)

Question: Which baseline should CHECK86 `--classify` be bound to?

Selection: "v7.1 end-suite record (Recommended)"

Effect: `--classify` is bound to `83-WREG-END.txt` at the record's add commit, and is REFUSED otherwise. 86-09's
`expected_gone79` check keeps reading `79-WREG-BASELINE.txt`. That two-file difference is a disclosed limit, and both
sides fail closed. 86-12 proceeds as planned.
