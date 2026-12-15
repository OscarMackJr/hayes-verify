---
phase: 86-end-suite-disposition-closure
review: 86-REVIEW-R6.md (0df8d9a0e8)
supersedes_routing_of: 86-R6-ROUTE-RULINGS.md R86-R6-V01 (4b5c6dba67)
ruled: 2026-12-15
---

# Phase 86 round-1 stopping rule and round-6 re-routing (86-R6-STOP-RULINGS.md; named outside the REVIEW* record family)

The developer gave this ruling on 2026-12-15 as a typed chat reply. It answers the orchestrator's question after the
developer asked whether the milestone was "on a path to closure or are we looping". The selection below is copied
verbatim. The orchestrator wrote only the question, the options and the recommendation, and it did not rule.
86-R6-ROUTE-RULINGS.md is not edited. Its routing of R6-WR-01 and R6-IN-01 to gap plan 86-16 is superseded here.

Context as the orchestrator stated it: round 1 grew from 6 plans to 15 executed plans over six review rounds. The
critical count went 2, 2, 0, 0, 0, 0 and the warning count 5, 3, 2, 2, 2, 1. R4-WR-01, R5-WR-02 and R6-WR-01 are one
recurring class: the seam is tested, the production default is not. Round 2 (CDEND-02 and the 62-row table) is
unplanned.

Question as asked: "Do you want a stopping rule, and if so, (a) keep 86-16 or (b) stop it and plan round 2?"

Rule as offered: "From here on, a review finding in round 1 gets a gap plan only if it is Critical or makes a
checker fail open on a real record. Everything else is disclosed and carried into the disposition table."

Recommendation as offered: (b), "because the gap R6-WR-01 describes only affects how malformed rulings are counted,
and the run rulings don't exist yet."

Selection: "Adopt the stopping rule, stop 86-16 and plan round 2"

## R86-STOP-01 Round-1 stopping rule

From this ruling on, a review finding about the round-1 checkers (CHECK86, END72, SIT86) gets a gap plan only if it
is Critical or makes a checker fail open on a real record. Every other such finding is disclosed and carried into
the disposition table.

## R86-R6-V02 R6-WR-01 and R6-IN-01 re-routed

Gap plan 86-16 is stopped. Its planner was stopped before it wrote any file: no 86-16-PLAN.md exists, its scratch
directory `C:/temp/v72-p86/plan86-16/` was never created, and CHECK86 is unchanged at
`be7cd22765d3baac04fd69e296d660cf66f73b3ca119c89d95362258f8754c82` (SELF-TEST 151/151, C86-G10 599d5b5880).
R6-WR-01 and R6-IN-01 are disclosed and carried into the disposition table, with R6-IN-02 (carried by R86-R6-V01).
Mutants X1, X2 and X3 of `C:/temp/v72-p86/review86r6/r6_check86.py` survive at SELF-TEST 151/151, as disclosed.
Threat rows T-86-181 and T-86-182 of 86-15-PLAN.md stay overstated as 86-REVIEW-R6.md records. 86-15-PLAN.md is not
edited.

## Next

Round 2 of Phase 86 (D86-11) is planned next.

## Not ruled

Nothing else is changed. Every other carried or open item stays as before. R86-G01, R86-G02, R86-R2-G01,
R86-R4-V01..V04 and R86-R5-V01..V03 stand, and so does R86-R6-V01's carry of R6-IN-02.
