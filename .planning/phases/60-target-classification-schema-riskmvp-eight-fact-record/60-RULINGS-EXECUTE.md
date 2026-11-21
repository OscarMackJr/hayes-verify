# Phase 60 -- execution rulings

The orchestrator asked this through its own `AskUserQuestion` in the main session on 2026-11-21. It was asked alone,
with `multiSelect` false and no subagent between the question and the answer. The option marked "(Recommended)" is
the orchestrator's recommendation, not a ruling. The question, the options and the answer are copied below exactly as
the tool showed and returned them.

## R60E-01 -- The review findings

**Question as asked:** R60E-01 (plan 60-05). The pre-checkpoint review 60-REVIEW.md (3630438b03) found 0 Critical, 6 Warnings and 6 Info items. Warnings: WR60-01, a typed Other answer equal to a label's text is recorded exactly like a click, and the provenance line overstates where the record came from. WR60-02, every one of the 80 controls carries classification_unknown_treatment APPLICABILITY_UNRESOLVED with all eight facts as prerequisites, but no rule or question reads that field, and six UNKNOWN options say "No control's result changes". WR60-03, the S5 value-form leg still passes with S5's value-form check deleted. WR60-04, a notes file of "none" plus a newline makes a spurious finding and lets an Other answer with no text through. WR60-05, a notes finding no section points to still passes R5, and the record renders. WR60-06, the schema patterns accept a trailing newline and a ".." repository path. Reproduced in memory: the reviewer ran a probe for each Warning. I re-ran WR60-02 myself: with every control's field changed to NOT_APPLICABLE, the eight questions are unchanged and copy_problems is empty. The copy's resolution table keys UNKNOWN only to fields a published rule names. How should the Warnings be handled before the eight-fact checkpoint?

**Header:** R60E-01

**Options offered, in order:**
- `Gap-close all Warnings (Recommended)` -- "Plan and run gap plans for WR60-01..06 (with WR60-02 changing what the questions show if needed), re-review to 60-REVIEW-R2.md, then the checkpoint. Info items stay as information."
- `Carry the Warnings` -- "Record WR60-01..06 as disclosed debt and go straight to the eight-fact checkpoint with the questions as they are."

**Option selected (verbatim):** "Gap-close all Warnings (Recommended)"

**Free-text notes (verbatim):** none

## Scope as read by the orchestrator, stated so it can be corrected

- The gap plans close WR60-01, WR60-02, WR60-03, WR60-04, WR60-05 and WR60-06 from `60-REVIEW.md`, and no other ID.
- WR60-02 may change what the eight questions show, because the selected option's text names that. The questions
  stay generated from the vendored copy by code (D60-03). No agent writes the meaning of a state.
- IN60-01..06 stay as information. The ruling does not cover them.
- A re-review writes to `60-REVIEW-R2.md` with the prefix `WR60R2-`. Plan 60-06 does not start until that re-review
  reports `critical: 0` and each ruled ID appears in a committed gap-plan SUMMARY.
- No fact value has been asked or ruled. The eight-fact checkpoint (plan 60-06) has not been performed.
