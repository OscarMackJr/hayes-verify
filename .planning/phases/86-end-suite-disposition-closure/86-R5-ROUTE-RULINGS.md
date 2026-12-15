---
phase: 86-end-suite-disposition-closure
review: 86-REVIEW-R5.md (eb3e34402c)
ruled: 2026-12-15
---

# Phase 86 round-5 review route rulings (86-R5-ROUTE-RULINGS.md; named outside the REVIEW* record family)

The developer gave these rulings through AskUserQuestion on 2026-12-15. They answer the route questions about
86-REVIEW-R5.md. Each selection below is copied verbatim. The orchestrator wrote only the questions and the
recommendations, and it did not rule on anything.

Before asking, the orchestrator reproduced R5-WR-01 and R5-WR-02 by re-running the reviewer's probe
`C:/temp/v72-p86/review86r5/r5_check86.py` to `C:/temp/v72-p86/orch-r5-check86.out`. The output equalled the
reviewer's saved output once timings were normalized. It shows mutants R1, R2, R4, R5, R6, R7 and R9 each
`SURVIVED ['SELF-TEST 141/141']`, and `CHECK86_SHA_UNCHANGED True 5f29661b...03e3`.

## R86-R5-V01 R5-WR-01 (CHECK86: the revision at which --freeze --pass 2 and --classify judge the derivation pins is pinned by no case)

Selection: "Gap plan 86-15 (Recommended)"

Recommendation as offered: "Add cases whose test inputs differ by commit and that keep the `at <rev>` part of each
REFUSED line; mutants R1/R2/R9 must be KILLED."

## R86-R5-V02 R5-WR-02 (CHECK86: that the default pin table is SOURCE_PINS is pinned by no case)

Selection: "Same gap plan (Recommended)"

Recommendation as offered: "Add a case that runs the default path and checks the table it actually uses; mutants
R4/R5/R6 must be KILLED."

## R86-R5-V03 R5-IN-01, R5-IN-02, R5-IN-03 and R5-IN-04

Selection: "IN-01 to gap, carry rest (Recommended)"

Recommendation as offered: "IN-01 makes the header text false once the file exists, and the fix is cheap; IN-02/03/04
are carried."

## Not ruled

No question was asked about mutant R7 (the default 83 pin is shown only by the real-value run). The plan disclosed it
and the 86-14 SUMMARY records it. It stays as disclosed. R4-IN-03, R4-IN-04, the 86-13 agent picks (A1 sub-id, A1 new
pin, A2 and A4), R3-IN-01/02/03/05, 86-REVIEW.md IN-01..IN-08 and 86-REVIEW-R2.md R2-IN-01/R2-IN-03 stay carried or
open as before. R86-G01, R86-G02, R86-R2-G01 and R86-R4-V01..V04 stand.
