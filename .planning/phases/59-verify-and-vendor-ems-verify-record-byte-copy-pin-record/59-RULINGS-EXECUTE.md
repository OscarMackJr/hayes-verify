# Phase 59 -- execution rulings (2026-11-21)

## What this record is

After the six Phase 59 plans ran, the code review `59-REVIEW.md` (committed alone at 0f69800767) reported 0 Critical, 9
Warning (WR59-01..09) and 10 Info (IN59-01..10). Before asking, the orchestrator reproduced WR59-02, WR59-03 and WR59-06
with the reviewer's in-memory probe, `scratchpad/rev59/probe_dispatch.py`:

- **WR59-02:** a seventh permission line is ignored (`P1 seventh line: []`).
- **WR59-03:** a `docs/ems_v2/../../src/...` path passes D4 (`P2 dot-dot path ... D4: []`).
- **WR59-06:** with sub-rules removed from D2, D4, D5 and D7, the self-test still prints `SELF-TEST 18/18`.

**Relay path.** The question was asked through the orchestrator's own `AskUserQuestion` in the main session on
2026-11-21, alone, `multiSelect` false. No subagent sat between the question and its answer. The option marked
"(Recommended)" was the orchestrator's recommendation. This file records it verbatim and is committed alone.

---

## R59E-01 -- The review findings

**Question as asked:** R59E-01: the Phase 59 code review (59-REVIEW.md, 0f69800767) found 0 Critical, 9 Warning and 10 Info. Nothing passes wrongly on today's committed state; these are gaps in what the checks would catch later. Warnings WR59-01..05 and 08..09 are fail-open paths. The worst, WR59-03: a plan listing `docs/ems_v2/../../src/...` passes D4, which I reproduced. WR59-06 and 07 are self-tests that prove less than they claim: the dispatch self-test still reads 18/18 with parts of D2, D4, D5 and D7 removed, which I also reproduced. Phases 60 and 61 rely on these checks. How should the findings be handled?

**Options offered, in order:**

- `Gap-close all 9 warnings (Recommended)` -- "A gap plan, 59-07, fixes WR59-01..09 additively in the three .py.txt checks and the two test files, using the same in-memory legs. It adds sub-rule mutants so that each sub-check is shown to matter. Then one re-review, to a new file 59-REVIEW-R2.md. The Info items stay as information."
- `Fail-open only, no re-review` -- "Fix WR59-01..05, 08 and 09 in 59-07. Carry the self-test strength gaps (WR59-06/07) and every Info item as known debt. No second review."
- `Carry everything` -- "Close Phase 59 as is. All 19 findings go to the milestone audit as known gaps."

**Option selected (verbatim):** "Gap-close all 9 warnings (Recommended)"

**Free-text notes (verbatim):** none

## Scope as read by the orchestrator, stated so it can be corrected

- **The gap plan.** 59-07 has `gap_closure: true` and fixes WR59-01..09 additively. It edits only:
  - the three committed checks (`59-DISPATCH-CHECK.py.txt`, `59-COPY-PRECHECK.py.txt`, `59-EREG-COMPARE.py.txt`);
  - the two v6.4 tests (`tests/test_ems_v2_verify_record.py`, `tests/test_ems_v2_pin_copy.py`).

  Both test paths are Q9 paths. No manifest row changes, because no new test file is added.
- **What the fixes add.** Sub-rule mutants are added so each sub-check is shown to matter. They stay in memory, armed
  then disarmed then restored.
- **After the fixes.** There is one re-review, written to a new file `59-REVIEW-R2.md` with a distinct ID prefix, so
  59-REVIEW.md is never overwritten. IN59-01..10 stay as information unless a fix touches them.
- **What does not change.** No existing assertion that a finding does not name is changed. Any forced change to one goes
  to the developer.

---

## R59E-02 -- P4a in the 59-07 RED evidence

Asked through the orchestrator's own `AskUserQuestion` in the main session on 2026-11-21, alone, `multiSelect` false. Before asking, the orchestrator re-read `$SCRATCH/59-07-red-dispatch.txt` (BEFORE P4a CAUGHT; every other BEFORE line NOT_CAUGHT; every AFTER line CAUGHT) and re-ran the C1 self-test (`SELF-TEST 89/89`).

**Question as asked:** R59E-02: segment E1 of gap plan 59-07 is committed (C1 629263298b; dispatch self-test 89/89, PROBLEMS 0 at HEAD and at all five historical ends). But the Task 2 verify stops at RED_P4a. The plan pre-registered that the reviewer's probe P4a (Q9 matching forced true) would be NOT_CAUGHT before the fix. Measured, the old check already caught it: mutant m11 fails, SELF-TEST 17/18. The reviewer's own probe output said the same: 'P4a q9_match->True: (1, SELF-TEST 17/18)'. So the expectation was the planner's error, not a gap in the check. The other ten probes went from NOT_CAUGHT before to CAUGHT after. As information, the executor split P4a: its D4 half alone was NOT_CAUGHT before and is CAUGHT after (by s30). How should this be recorded?

**Options offered, in order:**

- `Record as measured, go on (Recommended)` -- "The 59-07 SUMMARY records P4a as 'BEFORE CAUGHT (m11), AFTER CAUGHT', states that the pre-registered expectation was wrong, and notes the D4-only split. Segment E2 then continues from C1. The plan, the probe and the verify are not edited."
- `Add a D4-only P4a, then go on` -- "Also add the D4-only half of P4a to the committed RED evidence as P4a-d4 (NOT_CAUGHT before, CAUGHT after), recorded in the SUMMARY, then continue with E2."
- `Stop here` -- "Stop 59-07 after C1 and decide later."

**Option selected (verbatim):** "Record as measured, go on (Recommended)"

**Free-text notes (verbatim):** none

**Scope as read by the orchestrator.** The Task 2 verify's RED_P4a stop is closed by this ruling only for P4a. Every other part of the Task 2 verify must still pass as written. The orchestrator runs the Task 2 verify with the P4a check alone set aside, and records that run in the 59-07 SUMMARY.
