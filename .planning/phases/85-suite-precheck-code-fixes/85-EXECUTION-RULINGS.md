# Phase 85 execution rulings

These are developer rulings given during 85-07 execution, after its executor hit a STOP in Task 2 (the rehearsal for
orchestrator agent pick 4). Task 1 was committed at c06cee9061; the Task 2 fix was held uncommitted in
`C:/temp/v72-p85/85-07-fix.diff`. Each question was asked through the orchestrator's own AskUserQuestion, in the main
session, with no subagent between question and answer. "(Recommended)" marks the orchestrator's recommendation, never
a ruling.

## R85-E1 -- WR-02 regex scope (header "WR-02 scope")

**Question as asked:** Plan 85-07 stopped. The new WR-02 rule refuses any frontmatter line containing 'partial' or 'not complete'. My pick 4 applied it to every frontmatter line. In the old pinned records it hits two lines in 82-01-SUMMARY.md that only name a '.partial' temp file, not unfinished work. That file is already flagged for another reason, and no current record is affected. How wide should the rule be?

**Options offered, in order:**
- `Every line, accept (Recommended)` -- "Keep the review's literal fix on every frontmatter line. Record the 82-01 hit as a known residual in a file already flagged. Future SUMMARYs must avoid the word, as 85-06 did. Strictest form."
- `Narrow + prose plant` -- "Apply the regex only to requirements* and status lines. Add a plant showing that ordinary prose such as '.partial' stays quiet. Less strict: a free-text 'not complete' note under another key would pass."

**Selection (verbatim):** "Every line, accept (Recommended)"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent

**Orchestrator evidence, reproduced before the question:** the frontmatter of
`.planning/phases/82-driver-run-service-test-hardening/82-01-SUMMARY.md` has two lines matching
`(?i)not complete|partial`, at its lines 7 and 32, both naming the D82-01 `.partial` temp file.

## R85-E2 -- rehearsal acceptance (header "Rehearsal")

**Question as asked:** The 85-07 plan accepts the trial run only if its full output is identical before and after the fix. Any fix that adds messages fails that, and the output went from 56 to 131 PINNED messages. The outcome lines are identical: HEAD has 0 problems, every rule flags the same files, and the judged counts and unjudged list match. What should the acceptance test be?

**Options offered, in order:**
- `Outcome lines (Recommended)` -- "Accept when the outcome lines match: HEAD problems 0, each rule's file set, the judged counts and the unjudged list. Record the 56 -> 131 message growth as the intended effect of WR-02. T-85-64 then rests on that set comparison."
- `Full output, replan` -- "Keep the full-output identity test. 85-07 cannot pass as written, so go back and replan it with a different rehearsal design."

**Selection (verbatim):** "Outcome lines (Recommended)"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent

**Orchestrator evidence, reproduced before the question:** `C:/temp/v72-p85/85-07-rehearse-before.txt` and
`-after.txt` both print `HEAD problems 0`, with `PINNED problem count 56` before and `131` after;
`diff 85-07-rehearse-before-sets.txt 85-07-rehearse-after-sets.txt` is empty (SETS_SAME).

## R85-E3 -- review findings (header "R85-E3")

**Question as asked:** The Phase 85 code review (85-REVIEW.md, 8c57e24b42) found 0 Critical, 4 Warning and 8 Info. I reproduced two Warnings myself: the new shard precheck says PRECHECK_OK when git fails. WR-01: a failing `git status` with N0 0. WR-02: a failing rev-parse with an empty frozen sha. Phase 86 will pass N0 266 and a real sha, so it would still fail closed there. WR-03 is a driver path whose empty-dir check can escape as a traceback that prints the path (reproduced by the reviewer). WR-04 is a read-model test that doesn't pin each missing key's own text. A fix there adds an assertion. How should Phase 85 proceed?

**Options offered, in order:**
- `Gap plan now (Recommended)` -- "Before verification, /gsd-plan-phase 85 --gaps fixes WR-01..04 plus the precheck Info items IN-01/IN-02, RED first and additively. The other Info items (IN-03..08) carry to Phase 86's table. Precedent: R84-E1/E2."
- `Verify now, carry to 86` -- "Verify Phase 85 as built. All 12 findings carry to Phase 86 as rows, so ROWS 50 becomes 62 (changes D85-04's figure). Phase 86 would fix the precheck before its suite run."
- `Fix WR-01/02 only, then verify` -- "A small gap plan for the two reproduced precheck fail-opens (plus IN-01/02 in the same file). WR-03, WR-04 and the other Info items carry to Phase 86 (ROWS 50 -> 58)."

**Selection (verbatim):** "Gap plan now (Recommended)"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent

**Orchestrator evidence, reproduced before the question:** `C:/temp/v72-p85/review/orch-repro.py` printed `PRECHECK_OK`
and returned 0 for both the WR-02 case (`main(["", "0"])`, rev-parse rc 128) and the WR-01 case (head `abc`, status
rc 128, N0 0). WR-03, WR-04 and the Info items were not reproduced by the orchestrator.

**Orchestrator note (not part of the ruling):** the selected option carries IN-03..08 (six items) to Phase 86's table,
which implies a row count above D85-04's `ROWS 50`. The question did not name that figure, so the new count is not
ruled here; it is to be put to the developer before the ROADMAP Phase 86 SC3 figure or CDEND-03's wording changes.

## R85-C1 -- gap re-review items and the Phase 86 row count (header "ROWS / CR85G")

Asked after Phase 85 verified 5/5 (85-VERIFICATION.md, 6d91203ace) and the gap re-review (85-REVIEW-GAPS.md,
b25d91e04b, 0C/0W/6I). This answers the question R85-E3's orchestrator note left open.

**Question as asked:** Phase 85 has verified 5/5 and is ready to close. The gap re-review (85-REVIEW-GAPS.md) found 6 new info-level items, CR85G-IN-01..06. Examples: a precheck crash without a PRECHECK_FAIL line on an undecodable ps byte, an N0 of 4,301+ digits crashing int(), and a one-space formatting change at suite_precheck.py:128. Separately, R85-E3 already carries CR85-IN-03..08 to Phase 86's table, which takes it past D85-04's ROWS 50. What should happen to CR85G-IN-01..06, and what is Phase 86's row count?

**Options offered, in order:**
- `Carry all, ROWS 62 (Recommended)` -- "Close Phase 85 now. CR85-IN-03..08 and CR85G-IN-01..06 all go to Phase 86's table as rows: 50 + 6 + 6 = 62. ROADMAP Phase 86 SC3 and CDEND-03 change from 50 to 62."
- `Fix CR85G now, ROWS 56` -- "Plan and run another gap plan (85-11) to fix CR85G-IN-01..06 before closing Phase 85. Only CR85-IN-03..08 go to Phase 86: 50 + 6 = 56."
- `Fix CR85G-IN-01/02 now, ROWS 60` -- "Plan and run a small gap plan for the two precheck crash paths only. CR85-IN-03..08 and CR85G-IN-03..06 go to Phase 86: 50 + 6 + 4 = 60."

**Selection (verbatim):** "Carry all, ROWS 62 (Recommended)"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent

**Orchestrator note (not part of the ruling):** the 85-VERIFICATION.md open items not named in this question (the
CR84G2-WR-03 mutant kill evidenced only by a scratch script, the 85-VALIDATION.md draft status, the stale
suite_estimates precheck row) are not ruled here.
