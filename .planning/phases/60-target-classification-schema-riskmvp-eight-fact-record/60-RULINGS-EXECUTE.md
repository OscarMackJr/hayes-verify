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

## R60E-02, R60E-03, R60E-04 -- relay path

The orchestrator asked these three questions through its own `AskUserQuestion` in the main session on 2026-11-21, in
one call of three questions, each `multiSelect` false, with no subagent between the questions and the answers. The
option marked "(Recommended)" in each is the orchestrator's recommendation. The questions, options and answers below
are copied exactly as the tool showed and returned them.

## R60E-02 -- The re-review findings

**Question as asked:** R60E-02 (plan 60-11). The re-review 60-REVIEW-R2.md (b696652e6f) found 0 Critical, 4 Warnings and 5 Info. WR60-01 and WR60-03..06 are closed; WR60-02 is partly open. New Warnings, all failing closed: WR60R2-01, a typed answer of exactly "none", or an empty answer, raises an error and stops the checkpoint instead of being recorded. WR60R2-02, apply_answer strips a trailing newline from the selected file but not the answer file, so a newline-terminated answer turns every click into a finding (I reproduced this myself: a KNOWN_TRUE click left production unanswered). WR60R2-03, the finding record still says no control's result depends on the four undefined facts. WR60R2-04, the S7 load-bearing test still passes with its RULE_PUBLISHED sub-check deleted. How should these four Warnings be handled before the eight-fact checkpoint?

**Header:** R60E-02

**Options offered, in order:**
- `Gap-close all four Warnings (Recommended)` -- "Plan and run gap plans for WR60R2-01..04, re-review to a new file, then the checkpoint. Info items stay as information."
- `Carry the Warnings` -- "Record WR60R2-01..04 as disclosed debt and go to the eight-fact checkpoint as things stand; the orchestrator then writes answer files with no trailing newline."

**Option selected (verbatim):** "Gap-close all four Warnings (Recommended)"

**Free-text notes (verbatim):** none

## R60E-03 -- The finding record's effect clause (WR60R2-03)

**Question as asked:** R60E-03 (WR60R2-03). The committed finding record 60-FINDING-UNDEFINED-FACTS.md line 13 reads: "v2 gives `owner`, `tier`, `service_criticality` and `data_classification` the three states but no meaning, so no control's result depends on them." The last clause came from the agent-written summary of your D60-01 answer, not from the option you selected ("Finding, then ask state"). Every v2 control also lists all eight facts as prerequisites with classification_unknown_treatment APPLICABILITY_UNRESOLVED, which that clause does not mention. What should the finding record say?

**Header:** R60E-03

**Options offered, in order:**
- `Remove that clause (Recommended)` -- "Line 13 ends at "but no meaning."; the record keeps only the verbatim copy quotes and states no effect of its own."
- `Keep it as written` -- "Line 13 stays unchanged."

**Option selected (verbatim):** "Remove that clause (Recommended)"

**Free-text notes (verbatim):** none

## R60E-04 -- A typed "none" or empty answer at the checkpoint (WR60R2-01)

**Question as asked:** R60E-04 (WR60R2-01). At the eight-fact checkpoint, if you type free text instead of clicking a state, and that text is exactly "none" or is empty, how should it be handled? Either way, no state is recorded for that fact.

**Header:** R60E-04

**Options offered, in order:**
- `Record verbatim, re-ask (Recommended)` -- "A typed "none" is recorded verbatim as a finding (D60-05) and the fact is asked again; an empty answer records nothing and the fact is asked again."
- `Re-ask, record nothing` -- "Neither a typed "none" nor an empty answer is recorded; the fact is simply asked again."

**Option selected (verbatim):** "Record verbatim, re-ask (Recommended)"

**Free-text notes (verbatim):** none

## Scope of R60E-02..04 as read by the orchestrator, stated so it can be corrected

- The gap plans close WR60R2-01, WR60R2-02, WR60R2-03 and WR60R2-04 from `60-REVIEW-R2.md`, and no other ID.
  IN60R2-01..05 stay as information.
- WR60R2-03 is closed as R60E-03 rules. Line 13 of `60-FINDING-UNDEFINED-FACTS.md` ends at "but no meaning.", and the
  generator that writes the finding is changed to match.
- WR60R2-01 is closed as R60E-04 rules:
  - a typed "none" is recorded verbatim as a finding and the fact stays unanswered;
  - an empty answer records nothing and the fact stays unanswered;
  - either way the fact is asked again, and neither raises.
- A further re-review writes to a new file, `60-REVIEW-R3.md`, with the prefixes `CR60R3-`, `WR60R3-` and `IN60R3-`.
  The 60-06 Task 1 gate is re-planned to read it.
- No fact value has been asked or ruled. The eight-fact checkpoint (plan 60-06) has not been performed.

## R60E-05 -- The re-review findings (R3)

The orchestrator asked this through its own `AskUserQuestion` in the main session on 2026-11-21. It was asked alone,
with `multiSelect` false and no subagent between the question and the answer. The option marked "(Recommended)" is the
orchestrator's recommendation. The question, options and answer are copied below exactly as the tool showed and
returned them.

**Question as asked:** R60E-05 (plan 60-13). The re-review 60-REVIEW-R3.md (a0c83272f4) found 0 Critical, 1 Warning and 5 Info. WR60R2-01..04 are all closed. The one Warning, WR60R3-01, is in plan text, not code: the 60-06 pre-checkpoint gate never reads R3's warning count, and its "critical: 0" check matches any line of R3, not just the frontmatter. So a wrong agent-written gate line in 60-13-SUMMARY would pass. I confirmed both points in the 60-06 verify text. The line I actually committed reads STOP_R3_WARNINGS_TO_DEVELOPER, which is correct. How should WR60R3-01 be handled before the eight-fact checkpoint?

**Header:** R60E-05

**Options offered, in order:**
- `Gap-close by plan edit (Recommended)` -- "Line-neutral edit to the 60-06 Task 1 verify: read critical and warning from R3's frontmatter only and require them to match the 60-13 gate line; re-check it with the reviewer's gate simulation cases; no code changes, so no further code re-review. Then the checkpoint."
- `Carry the Warning` -- "Record WR60R3-01 as disclosed debt and go to the eight-fact checkpoint with the 60-06 gate as written."

**Option selected (verbatim):** "Gap-close by plan edit (Recommended)"

**Free-text notes (verbatim):** none

## Scope of R60E-05 as read by the orchestrator, stated so it can be corrected

- WR60R3-01 is closed by a line-neutral edit to the 60-06 Task 1 verify, plus its action and acceptance lines:
  - `critical` and `warning` are read from R3's frontmatter only;
  - R3_CLEAN requires 0 and 0;
  - the STOP_R3_WARNINGS line requires critical 0, warning above 0, and an R60E-05 selection that either begins
    `"Carry` or is exactly `"Gap-close by plan edit (Recommended)"` with warning exactly 1 (the one ruled Warning).
- The edit is re-checked against the reviewer's gate-simulation cases (SCRATCH `60-13-review/gate_sim.py`). No code
  changes, so there is no further code re-review, as the selected option states.
- IN60R3-01..05 stay as information.
- No fact value has been asked or ruled. The eight-fact checkpoint (plan 60-06) has not been performed.
