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
