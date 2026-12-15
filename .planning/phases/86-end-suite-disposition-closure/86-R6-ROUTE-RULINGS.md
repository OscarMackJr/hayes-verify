---
phase: 86-end-suite-disposition-closure
review: 86-REVIEW-R6.md (0df8d9a0e8)
ruled: 2026-12-15
---

# Phase 86 round-6 review route rulings (86-R6-ROUTE-RULINGS.md; named outside the REVIEW* record family)

The developer gave this ruling on 2026-12-15 as a typed chat reply. It answers the route question the orchestrator
asked about 86-REVIEW-R6.md. The selection below is copied verbatim. The orchestrator wrote only the question and
the recommendation, and it did not rule on anything.

Before asking, the orchestrator reproduced R6-WR-01 and R6-IN-01 by re-running the reviewer's probe
`C:/temp/v72-p86/review86r6/r6_check86.py` to `C:/temp/v72-p86/review86r6/orch-rerun.out`. The output was
byte-identical to the reviewer's saved `r6_check86.out`. It shows mutants X1, X2 and X3 each
`SURVIVED ['SELF-TEST 151/151']`, X4 `KILLED ['SELF-TEST 148/151']`, and R7 `SURVIVED ['SELF-TEST 151/151']`.

## R86-R6-V01 R6-WR-01, R6-IN-01 and R6-IN-02

Question as asked: "Should R6-WR-01 and R6-IN-01 go to gap plan 86-16 with R6-IN-02 carried, or do you want a
different routing?"

Recommendation as offered: "Gap plan 86-16 for R6-WR-01 and R6-IN-01, since the fix is small and follows the 86-15
pattern, and to carry R6-IN-02."

Selection: "Gap plan 86-16 for WR-01 and IN-01, carry IN-02"

Effect: R6-WR-01 (`run_classify`'s default run-rulings reader is pinned by no case; X1 and X3 survive) and R6-IN-01
(U8 shows the seam is called, not that the disk is never read; X2 survives) go to gap plan 86-16. R6-IN-02 is
carried.

## Not ruled

No question was asked about the overstated 86-15 threat rows T-86-181 and T-86-182; 86-16 addresses them only
insofar as it closes R6-WR-01 and R6-IN-01, and 86-15-PLAN.md is not edited. Mutant R7 stays as disclosed.
R5-IN-02, R5-IN-03, R5-IN-04, R4-IN-03, R4-IN-04, the 86-13 agent picks (A1 sub-id, A1 new pin, A2 and A4),
R3-IN-01/02/03/05, 86-REVIEW.md IN-01..IN-08 and 86-REVIEW-R2.md R2-IN-01/R2-IN-03 stay carried or open as before.
R86-G01, R86-G02, R86-R2-G01, R86-R4-V01..V04 and R86-R5-V01..V03 stand.
