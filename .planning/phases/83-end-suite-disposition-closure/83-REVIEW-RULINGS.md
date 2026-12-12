# Phase 83 review-route ruling

Recorded verbatim from the developer's answer after the Phase 83 code review (83-REVIEW.md, 7fa55d3f29).

## R83-V01 -- route for the CR83 critical findings

**Question as asked:** "The Phase 83 code review (83-REVIEW.md, 7fa55d3f29) found 4 critical fail-opens, none of them in product code. CR83-CR-01 and CR-02 are in the new END disposition check: a row can cite another row's ruling and still pass (reproduced: PROBLEMS 0). CR83-CR-03 and CR-04 are in CHECK83, which is frozen and already used: --classify accepts a rulings file from any path, and --check-rerun accepts an empty ruling list. The committed v7.1 table itself is correct, and the pass-1 result used the committed rulings. There are also 5 warnings, the closest relative being WR-02 (ENDCHK accepts `HEAD` as a commit). How should Phase 83 proceed?"

**Options offered, in order:**
- "Gap plan for ENDCHK; carry CHECK83 (Recommended)" -- "/gsd-plan-phase 83 --gaps hardens the live CLEND-02 check: CR-01, CR-02, WR-02 and WR-05, each RED first. Then the table is re-checked and the review re-run to a new REVIEW path. CR-03/04 and the CHECK83 warnings are carried to the milestone audit, because CHECK83 is frozen, its result of record stands, and it guards no future run."
- "Gap plans for all four criticals" -- "The same as above, plus a CHECK83 hardening plan for CR-03/04 and WR-01/03/04. This edits a frozen, already-used checker, and its FROZEN1 blob pin then no longer matches HEAD."
- "Carry everything to the audit" -- "No gap plan. Go straight to the verifier and hand tracking, with all 14 findings recorded as open for the milestone audit and close rulings."

**Selection (verbatim):** "Gap plan for ENDCHK; carry CHECK83 (Recommended)"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent
