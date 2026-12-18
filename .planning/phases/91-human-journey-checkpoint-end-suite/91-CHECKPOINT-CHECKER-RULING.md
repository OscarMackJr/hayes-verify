# Phase 91 record-checker ruling

The orchestrator asked this question on 2026-12-18, in the main session, through its own AskUserQuestion call (multiSelect false), during plan 91-03 Task 2, after the record checker refused the Journey follow-up section of the uncommitted journey record. No subagent asked, relayed or answered it. The question and the option labels and descriptions are copied verbatim as asked, and the selection verbatim as the tool returned it. It rules only on the checker's follow-up suffix that it names.

## R91-C01 -- Checker (header "Checker")

**Question as asked:** R91-C01: The journey record checker (91-JOURNEY-CHECK.py.txt) refuses the Journey follow-up section. The follow-up was asked because your first Journey answer, "We faied at S01", was free text. The checker's only re-ask suffix is "(re-ask after NN-NN)", which names a plan, and this follow-up came after no plan. Plan 91-03 says a record form the checker doesn't accept is reported to you, not fixed by editing the checker ad hoc. How should I proceed? Agent recommendation (not a ruling): option 1.

**Options offered, in order:**
- "Extend checker, RED first" -- "Add a follow-up suffix such as \"(follow-up to R91-W02)\" to the checker, valid only straight after a free-text answer to the same question. New self-test cases fail first, and the checker change is committed alone. Then the record is committed as written."
- "Label it re-ask after 91-03" -- "Use the existing suffix \"(re-ask after 91-03)\" with no checker change. The suffix is not strictly accurate, since the follow-up came during 91-03, not after it. The record's preamble would say so."
- "Record only the label answer" -- "Drop the free-text section from the record's sections and quote \"We faied at S01\" verbatim in the preamble instead. No checker change, but the first Journey ask is no longer its own section."

**Selection (verbatim):** "Extend checker, RED first"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent
