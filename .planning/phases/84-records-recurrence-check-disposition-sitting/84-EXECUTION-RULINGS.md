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
