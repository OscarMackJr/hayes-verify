# Phase 90 — close rulings

Rulings the developer gave after Phase 90 verification (90-VERIFICATION.md, ed081831a0, status `human_needed`).
Each entry records the question exactly as it was asked and the option the developer selected. No agent ruled
anything in this file.

## R90-C1 — disposition of CR90-WR-01..03 (2026-12-18)

**Context.** The code review (90-REVIEW.md, e1d915d453) found 0 Critical, 3 Warning and 9 Info. All three Warnings
were reproduced by the reviewer and confirmed present at 645649b8ab by the verifier.

**Question asked.** "Phase 90 verification is human_needed: 3/3 success criteria and 87/87 truths pass, but code
review left three open Warnings, all confirmed in the code. WR-01: the Export page is offered for a sealed run whose
results refuse, and both downloads then return 409. WR-02: a run the core classifies as non-fixture is shown under
the 'Fixture run' banner. WR-03: posting a bad approver to an already-approved review shows an empty form and hides
the recorded approver. How should these three be handled?"

**Options offered.**
- Gap plan now, all three (Recommended): plan 90-10 fixes WR-01..03, each with a named test written RED first;
  then re-review and re-verify before closing. This matches R89-C1.
- Carry to Phase 91: close Phase 90 now and record WR-01..03 as carried into Phase 91's discussion. They are not
  fixed before close.
- Accept as is: accept all three with a recorded rationale. No fix, and close Phase 90.

**Ruling.** "Gap plan now, all three (Recommended)".

**Scope.** This ruling covers CR90-WR-01, CR90-WR-02 and CR90-WR-03 only. It does not dispose of any of CR90-IN-01..09.
Those stay undisposed until the developer rules on them; this ruling does not carry, accept or fold them into the gap
plan.

## Sitting 2 — after the 90-10 gap re-review (2026-12-18)

**Context.** Gap plan 90-10 was executed at e365a4d4aa, 07b1f1fac0 and cf8fc872f3. The gap re-review was written to
90-REVIEW-GAPS.md and committed at 9dee4fbbbd. It found 0 Critical, 2 Warning and 3 Info. The reviewer's verdicts:
CR90-WR-01 closed for its scope, CR90-WR-02 partly closed, CR90-WR-03 closed. The four questions below were asked
together in one sitting. Their texts and options are recorded as presented.

### R90-C2 — CR90G-WR-01

**Question asked.** "Plan 90-10's re-review (90-REVIEW-GAPS.md) found new Warning CR90G-WR-01. When only the report
step refuses, the Export page still answers 200 and offers report.md, and the download then answers 409. This
contradicts the 90-CONTEXT idea that a report download is never offered unless every claim re-resolves. How should
CR90G-WR-01 be handled?"

**Options offered.**
- Gap plan 90-11 (Recommended): "A small fix: the Export page also refuses when the report step refuses, with a test
  written RED first. The fix is in the adapter only."
- Accept and disclose: "Record it as an accepted limitation in the verification and close the phase with it open."
- Carry to Phase 91: "Leave it open and carry it to Phase 91 as debt."

**Ruling.** "Gap plan 90-11 (Recommended)".

### R90-C3 — CR90G-WR-02

**Question asked.** "The re-review also found Warning CR90G-WR-02. The runs index (GET /runs) still shows a
non-fixture run's target repository and commit under the fixture-run label. So does Run Status whenever the results
step refuses for another reason, such as an unsealed run or a READ_* code, because the label is never checked. Fixing
it means either running the results step for every row of the index (against D90-05) or changing the label rule
(against D90-10 and RCVIEW-01). How should CR90G-WR-02 be handled?"

**Options offered.**
- Accept and disclose (Recommended): "Record it as an accepted limitation: the label check covers only the screens
  that run the results step. Any fix would re-open D90-05 or D90-10."
- Fix in 90-11 via label check: "The index and Run Status check the run's label on their own, without the full
  results step. This adds a narrow label read to the core, which amends D90-05."
- Carry to Phase 91: "Leave it open and carry it to Phase 91."

**Ruling.** "Accept and disclose (Recommended)".

**Scope.** This ruling accepts CR90G-WR-02 as the question described it: the runs index, and Run Status when the
results step refuses with a code other than `CONSOLE_RUN_NOT_FIXTURE`. The re-review placed the runs-index residue of
CR90-WR-02 under this finding, so this ruling also covers that residue.

### R90-C4 — stopping rule for the gap-review loop

**Question asked.** "The gap-review loop has now raised the same kind of finding twice: a screen offers or shows what
a later step refuses. Should a stopping rule apply from here?"

**Options offered.**
- One more round max (Recommended): "If 90-11 runs, its re-review covers only the 90-11 diff. Anything new below
  Critical is disclosed and carried, not gap-planned, and then the phase verifies and closes."
- No stop rule: "Keep gap-planning Warnings until a re-review is clean."
- Stop now: "No 90-11. Dispose of both Warnings by acceptance or carry, then re-verify and close."

**Ruling.** "One more round max (Recommended)".

### R90-C5 — Info items

**Question asked.** "Still undisposed: CR90G-IN-01..03 from the new review and CR90-IN-01..09 from 90-REVIEW.md.
CR90G-IN-01 is the Run Status refusal page linking to itself. CR90G-IN-02 is the APPROVAL_EXISTS page having no link
to the Authorization page. CR90G-IN-03 is a narrow concurrent-approve form race. How should these Info items be
disposed of?"

**Options offered.**
- Carry all to Ph 91 (Recommended): "Record all 12 Info items as carried to Phase 91 in the close record. No fixes in
  Phase 90."
- Fold G-IN-01/02 into 90-11: "Fix the two small link items in 90-11 if it runs, and carry the rest."
- Accept all: "Accept all of them as they are, with no further work."

**Ruling.** "Carry all to Ph 91 (Recommended)".

**Scope.** This ruling carries CR90-IN-01..09 and CR90G-IN-01..03 to Phase 91. None of them is fixed in Phase 90,
and none is in 90-11.
