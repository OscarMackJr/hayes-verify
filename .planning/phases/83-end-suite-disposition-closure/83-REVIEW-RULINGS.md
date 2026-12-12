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

## R83-V02 -- CR83-WR-05, OA-SYNTH half (gap plan 83-11)

**Question as asked:** "Phase 83 gap plan 83-11, CR83-WR-05 OA-SYNTH half (R83-V02). The review's literal fix is that a CLOSED OA-SYNTH row must name a ruling or a test. The real, correct v7.1 table's OA-SYNTH row has neither: it cites only commits f925311a6a and e904ffacef, and REQUIREMENTS says no ruling is asked for it. So the literal rule would print PROBLEMS 1 on the committed table. How should ENDCHK treat OA-SYNTH?"

**Options offered, in order:**
- "Evidence rule (Recommended)" -- "CLOSED requires exactly f925311a6a and e904ffacef in exact hex, each commit must change its named file (PROJECT.md / REQUIREMENTS.md), and tests and ruling must be '-'. The planner's accept row T-83-115 becomes a mitigation citing this ruling. The real table stays PROBLEMS 0."
- "Literal ruling-or-test" -- "Require a named ruling or test, as the review wrote it. The hardened check then reports PROBLEMS 1 on the committed table, which needs a further ruling (on the table or the row) before the phase can close."
- "Carry OA-SYNTH to audit" -- "Fix only the SITCHECK sha256 pin half of WR-05 now; record the OA-SYNTH half as open for the milestone audit alongside the CHECK83 items."

**Selection (verbatim):** "Evidence rule (Recommended)"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R83-V03 -- CR83-WR-02, optional commit-touches-test half (gap plan 83-11)

**Question as asked:** "Phase 83 gap plan 83-11, CR83-WR-02 optional half (R83-V03). The plan adopts WR-02's required fix: commit cells must be 10-40 lowercase hex, so HEAD and other revision expressions are refused. The real table's 104 commit cells all pass. The review also offered an optional extra: each FIXED row's commit must touch the file of one of its named tests. That would need agent-chosen exceptions (OA-D7810, OA-SUITE, rows citing a ruling commit). Adopt the optional half?"

**Options offered, in order:**
- "Hex rule only (Recommended)" -- "Adopt only the exact-hex requirement. The commit-touches-test binding is left out and recorded as not adopted, by this ruling."
- "Add commit-touches-test" -- "Also require each FIXED row's commit to touch one of its named tests' files. The planner must enumerate the exceptions in the plan, and they come back to you before dispatch."
- "Carry it to audit" -- "Hex rule now; record the optional half as an open item for the milestone audit."

**Selection (verbatim):** "Hex rule only (Recommended)"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent
