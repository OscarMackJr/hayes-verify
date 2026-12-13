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
