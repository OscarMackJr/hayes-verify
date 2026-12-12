# Phase 84 execution rulings

These are developer rulings given after 84-01..04 executed and after the code review `84-REVIEW.md` (f6179207ad),
before any verification. Each was asked through the orchestrator's own AskUserQuestion, in the main session, with
no subagent between question and answer. "(Recommended)" marks the orchestrator's recommendation, never a ruling.

## R84-E1 -- review findings (header "R84-E1")

**Question as asked:** Phase 84's code review (84-REVIEW.md, f6179207ad) found 7 critical fail-opens in the new checks. CR-01 I confirmed myself: the record-debt check's --self-test prints SELF-TEST 9/23 (exit 1) at HEAD, because it reads the working-tree record as the draft, and 84-04 replaced that record with the ruled version. 84-VALIDATION.md records 23/23. CR-02..07 are rule gaps in the recurrence test and sitting check, each shown in memory by the reviewer: draft/quoted statuses, unjudged secondary files, .000Z midnight instants, relay lines and follow-ups not tied to their section. How should Phase 84 proceed?

**Options offered, in order:**
- `Gap plan now (Recommended)` -- "Stop before verification; next /gsd-plan-phase 84 --gaps closes CR-01..07 (fixes additive, with in-memory plants) and corrects the VALIDATION claim, then verify. Precedent: 82-04 closed CR82-CR-01/02 the same way. WR/IN findings go to Phase 85."
- `Verify now, carry to 85` -- "Run the verifier on Phase 84 as built, record the CR-01 VALIDATION discrepancy as a gap or disclosure, and carry all 19 findings to Phase 85 as fix items."
- `Fix CR-01 only, then verify` -- "Gap plan for CR-01 alone (self-test reads the draft from a80ff30636) plus the VALIDATION correction; CR-02..07 and WR/IN carried to Phase 85."

**Selection (verbatim):** "Gap plan now (Recommended)"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent

**Orchestrator evidence for CR-01, reproduced before the question:** `./.venv/Scripts/python.exe -B
.planning/v7.2-RECORD-DEBT-CHECK.py.txt --self-test` at f6179207ad printed `SELF-TEST 9/23` and exited 1. CR-02..07
were not reproduced by the orchestrator. They rest on the reviewer's in-memory probes
(`C:/temp/v72-p84/review-probe.py`, `review-probe2.py`).

## R84-E2 -- gap-plan review findings (header "R84-E2")

Asked 2026-12-12 after gap plan 84-05 executed (5152d86529) and its review `84-REVIEW-GAPS.md` was committed
(96baee3596), before any verification.

**Question as asked:** The review of gap plan 84-05 (84-REVIEW-GAPS.md, 96baee3596) found six of the seven CRs closed. The seventh, CR-05, is only partly closed (CR84G-CR-01, critical): is_midnight checks the clock in the value's own offset, so UTC midnight written as 2026-12-09T19:00:00-05:00 gets no problem from R-INST. I reproduced it: is_midnight returns False. It also found CR84G-WR-01: the floor test still has an old line that counts the text "status: passed" and disagrees with the fixed rule. It fails closed, but it could turn 84-VERIFICATION red, and editing it changes an existing assertion, which T-84-58 forbids without a ruling. CR84G-IN-01 is informational. All gates are green at HEAD: DEBT72 24/24, SIT84 39/39, recurrence test 10 passed. How should Phase 84 proceed?

**Options offered, in order:**
- `Gap plan 84-06 now (Recommended)` -- "Stop before verification. Next, /gsd-plan-phase 84 --gaps closes CR84G-CR-01 additively: it also tests the UTC instant and adds an inst-midnight-utc-in-offset plant. The plan also replaces the WR-01 text-count line with a coarse_verification count; this ruling authorises that one assertion change. Then verify. IN-01 goes to Phase 85."
- `Gap plan for CR84G-CR-01 only` -- "Gap plan 84-06 fixes only the UTC-offset midnight. WR-01 and IN-01 are carried to Phase 85; the floor test stays fail-closed. Then verify."
- `Verify now, carry all to 85` -- "Run the verifier on Phase 84 as it stands, disclose CR84G-CR-01 as a residual gap in CR-05, and carry all three CR84G findings to Phase 85 as fix items."

**Selection (verbatim):** "Gap plan 84-06 now (Recommended)"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent

**Orchestrator evidence for CR84G-CR-01, reproduced before the question:** at 5152d86529,
`C:/temp/v72-p84/84-05-orch-cr84g.py` printed `2026-12-09T19:00:00-05:00 False False` (is_midnight,
PLACEHOLDER_SUFFIXES). CR84G-WR-01 was not reproduced by the orchestrator. After the review commit, the recurrence test
printed `10 passed` (`C:/temp/v72-p84/84-05-postreview.txt`, exit 0).
