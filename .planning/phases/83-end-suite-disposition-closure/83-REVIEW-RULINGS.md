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

## R83-V04 -- route for the CR83G re-review findings (83-REVIEW-2.md)

**Question as asked:** "The re-review of the hardened END check (83-REVIEW-2.md, committed 633f2e3ca7) found 0 critical, 3 warning and 2 info. WR-01: an R83-T row-type ruling with no selection line passes silently, but only if the row's ruling cell is also changed to '-'. I checked it, and on the real table emptying the selection alone is caught. WR-02: CLASS72 is still hashed and then re-read by runpy, the same defect WR-05 fixed for SITCHECK. WR-03: no self-test proves the executed bytes equal the hashed bytes. IN-01: the closed_evidence tests/ruling clauses have no isolated plant. IN-02: the SIT_C regex coupling. The real table still reads PROBLEMS 0. Which route do you want for these 5 findings?"

**Options offered, in order:**
- "Carry to audit (Recommended)" -- "Record all 5 CR83G items as carried to the v7.1 milestone audit, next to the 10 CR83 items R83-V01 already carried. Then run the verifier and the hand tracking. No new plan."
- "Gap plan 83-12 for WRs" -- "Plan another gap plan that fixes WR-01..03 RED-first (ENDCHK only), carry IN-01/02, then re-review to 83-REVIEW-3.md, then the verifier."
- "Gap plan for all five" -- "Plan another gap plan that fixes all 5 CR83G items, then re-review and run the verifier."

**Selection (verbatim):** "Carry to audit (Recommended)"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R83-V05 -- route for the CR83 info findings CR83-IN-01..05 (83-REVIEW.md)

**Question as asked:** "Phase 83 passed verification 3/3 (83-VERIFICATION.md, status passed). One record gap remains. The five info findings of the first review, CR83-IN-01..05, were never ruled. The option you picked for R83-V01 named CR-03/04 and the CHECK83 warnings, but none of the info items, yet plan 83-11 says they were carried by R83-V01. The items are: IN-01, a RecursionError gap in _parse_consumption (already disclosed); IN-02, the render driver can print path-bearing tracebacks before the render; IN-03, an error line names the private helper _limitation_hits; IN-04, ENDCHK silently resolves duplicate ids; IN-05, CHECK83 counts any failure on an expected-red node as PRE. How should CR83-IN-01..05 be disposed?"

**Options offered, in order:**
- "Carry to audit (Recommended)" -- "Record a new ruling, R83-V05, carrying CR83-IN-01..05 to the v7.1 milestone audit, as with the CR83G items. Then commit VERIFICATION and do the hand tracking (CLEND-01/02 ticked). No new plan."
- "Gap plan for IN-04 only" -- "Fix IN-04 (ENDCHK duplicate ids) RED-first in a gap plan 83-12, since ENDCHK is live; carry IN-01/02/03/05. Then re-review, re-verify, then tracking."
- "Hold the phase open" -- "Do not tick CLEND-01/02 yet; leave the five items for a later discussion before Phase 83 closes."

**Selection (verbatim):** "Carry to audit (Recommended)"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent
