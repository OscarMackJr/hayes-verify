# Phase 80 planning rulings (2026-12-09)

The orchestrator asked these two questions in the main session through its own `AskUserQuestion`, in one call,
`multiSelect` false. They were asked after plan-checker round 1 and planner revision 1, and before any plan was
committed. "(Recommended)" marks the orchestrator's recommendation.

These rulings set which Decline options the sitting offers. They rule on no row: each row is still ruled only at the
80-02 sitting.

**Measured by the orchestrator before asking:**
- REQUIREMENTS.md CLREC-01 records AUD67-5 as follows. The 71-09 script is "absent from the tree and not reproducible".
  71-VERIFICATION.md records `PROBLEMS 1`. The fix is covered by `tests/test_demo1a_profile_boundaries.py`.

## R80-P1 -- Decline path for record-only rows (header "Decline path")

**Question as asked:** Phase 80 planning: if you decline one of the record-only rows at the sitting (the 10 CLREC items, OA-78D2 or OA-78D3), what should that decline commit Phase 82 to? The revised plan says a new correction record (.planning/v7.1-RECORD-DEBT-CORRECTIONS.json, outside phases 65-78) with a named test. The planner warns this comes close to Q4's rejected 'backfill' option, although no cited file is edited.

**Options offered, in order:**
- `Correction record (Recommended)` -- "Decline -> Phase 82 writes the new correction record outside phases 65-78 under CLREC-02, enforced by test_the_record_debt_corrections_cover_every_declined_item. Meets CLDISP-02 (a FIX with a named test) without touching cited files."
- `Accept-only for these rows` -- "These rows are offered without a fix alternative. Each question still records your ruling, but declining isn't an option. This departs from D80-02 and CLDISP-02 for these rows, and the departure is recorded."
- `Decide row by row at sitting` -- "Keep the correction-record option, but word each Decline so it states plainly that it records corrected values (Q4-adjacent). You weigh it per row at the sitting."

**Option selected (verbatim):** "Correction record (Recommended)"

**Free-text notes (verbatim):** none

## R80-P2 -- AUD67-5 Decline option (header "AUD67-5")

**Question as asked:** Phase 80 planning: AUD67-5 (the 71-09 script is absent and can't be reproduced; 71-VERIFICATION records PROBLEMS 1, and the fix is covered by tests/test_demo1a_profile_boundaries.py). The planner judges that no real FIX fits. What should its Decline option say?

**Options offered, in order:**
- `Pin existing test (Recommended)` -- "Decline -> Phase 82: tests/test_demo1a_profile_boundaries.py goes into Phase 82's last verify set as the named check that the defect stays fixed. The missing script is recorded as not reproducible."
- `Rebuild the check` -- "Decline -> Phase 82: write a new committed .py.txt check that re-derives the AUD67-5 figure from the tree, plus a named test. More work, and it may not reproduce the original."
- `Accept-only for AUD67-5` -- "No decline option for this row. The record states why no fix fits."

**Option selected (verbatim):** "Pin existing test (Recommended)"

**Free-text notes (verbatim):** none

**Effect (only what R80-P1 and R80-P2 named):**
- Rows P80-01..10, 21 and 22 offer, as their Decline option, the Phase 82 correction record under CLREC-02, with its
  named test. AUD67-5 is the exception, under R80-P2.
- AUD67-5's Decline option is: Phase 82 puts `tests/test_demo1a_profile_boundaries.py` in its last verify set, and the
  missing 71-09 script is recorded as not reproducible.
- No other row's option is changed by these rulings.
