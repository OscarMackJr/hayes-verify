---
phase: 27-certification-the-closing-review-gate
plan: 08
subsystem: governance
tags: [checkpoint, review-packet, demo1a, certify-02]

# Dependency graph
requires:
  - phase: 27-certification-the-closing-review-gate (27-05/06/07)
    provides: "docs/demo1a/DEMO_1A_CERTIFICATION.json, docs/demo1a/DEMO_1A_CERTIFYING_
      MEASUREMENT.json (3 failed, 3980 passed, 1 skipped) and 27-CHECKPOINT-DEMO1B-GATE.md's
      unruled 13-item skeleton, which this plan's packet quotes and never edits"
provides:
  - "27-REVIEW-PACKET.md: the developer's review packet for Phase 27's single blocking
    checkpoint -- opens 'Prepared by an agent. It rules on nothing.', presents all 13 items
    exactly as they will be asked (header, question, pinned option labels and descriptions),
    names no candidate target, and carries the two agent-drafted AUTHZ/SCOPE placeholders,
    unadopted"
  - "tests/test_demo1a_certification_gate_record.py: 30 tests total (19 carried from 27-07 plus
    11 new), plus QUESTIONS, OPTION_DESCRIPTIONS, question_text, phase_twenty_seven_threat_rows
    and _packet_fidelity_problems -- the pure helpers 27-09's orchestrator-only question-asking
    step reads from"
affects: [27-09]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Two-tier packet grammar: a compact '### <Id>' entry per item under '## Questions as they
      will be asked' (verbatim header/question/options, machine-comparable) plus a fuller
      '## <Id> ...' material section carrying the same item's supporting detail -- the same
      heading token in two different levels, disambiguated by document order (material always
      overwrites compact when a caller wants 'wherever this item's content lives')"
    - "PROFILE/CLASSES option descriptions are generated, not pinned literals: excluded-control
      ids are derived from the approved profile's own evidence_source_classes, never typed, so
      a profile edit would change the packet's next generation rather than silently drifting
      from it"
    - "phase_twenty_seven_threat_rows() parses the LAST <threat_model> block of every 27-NN-
      PLAN.md and asserts >=40 rows before any caller trusts it -- the P23-7 high/critical-accept
      list is derived, never typed, matching the orchestrator's own pre-registration exactly
      (68 rows; 62 mitigate / 6 accept; [T-27-67] alone at high/critical)"

key-files:
  created:
    - .planning/phases/27-certification-the-closing-review-gate/27-REVIEW-PACKET.md
  modified:
    - tests/test_demo1a_certification_gate_record.py
    - .planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md

key-decisions:
  - "QUESTIONS['PROFILE'] and QUESTIONS['CLASSES'] were reworded from the plan's own pinned
    'No option is recommended.' to 'No option carries a preference.': the literal text conflicts
    with this same plan's own test 30, which bans the substring 'recommend' anywhere in the
    Questions section. The substitute preserves D27-05's no-recommendation guarantee without the
    banned word."
  - "The subset sentence (design decision 2) states, from reading demo1a_profile_approval_gate.
    py's approval chain directly, that a 17- or 15-control PROFILE selection does not itself
    produce a new approved-profile document -- the approved profile's controls are pinned to the
    digest Phase 23's M2 ruling carried for R1 (21 controls); a subset selection scopes which of
    those 21 results DEMO-1B's run declares in scope."
  - "P23-6A/P23-6B/P23-5 material content is illustrative prose citing the register/pin location,
    not independently test-pinned beyond the 'Not a DEMO-1B precondition.' marker every item
    carries -- consistent with the plan's own Claude's Discretion note on prose content."

requirements-completed: [CERTIFY-02]

# Metrics
duration: ~90min
completed: 2026-09-25
---

# Phase 27 Plan 08: The Review Packet, Generated From the Certification, Measurement and Approved Profile Summary

**`27-REVIEW-PACKET.md`, an agent-prepared, rules-on-nothing packet presenting all 13 DEMO-1B
checkpoint items (12 pinned plus the one derived `UNFIXED-DI-25-03b` item) exactly as they will
be asked, with every excluded-control id, threat-derived P23-7 list, and certifying-summary quote
generated from the committed records by a bound-interpreter scratch script -- proven by 11 new
test-pinned fidelity checks (30 total in the file).**

## Performance

- **Duration:** ~90 min
- **Started:** 2026-09-25 (HEAD `f94e9e076b`, the orchestrator's own hand-written tracking commit
  after 27-07)
- **Completed:** 2026-09-25
- **Tasks:** 2 (Task 1: RED -- the packet's fidelity checks; Task 2: GREEN -- the packet itself)
- **Files modified:** 3 (1 new packet file, 1 test file across both tasks, 1 ledger appended
  across both tasks)

## Accomplishments

- `tests/test_demo1a_certification_gate_record.py` grew from 19 to 30 tests. New pure helpers:
  `QUESTIONS`, `OPTION_DESCRIPTIONS`/`UNFIXED_OPTION_DESCRIPTIONS`, `option_descriptions` (the
  PROFILE/CLASSES legs generated from the approved profile and the fixture golden), `question_text`
  (every `{p23_7_sentence}`/`{node_id}`/`{reason}` brace filled from the records, never typed),
  `phase_twenty_seven_threat_rows` (parses the **last** `<threat_model>` block of every
  `27-0N-PLAN.md`, asserts >=40 rows), `_packet_sections`/`_question_item_sections`/
  `_questions_block` (the packet's own two-tier heading grammar), and `_packet_fidelity_problems`
  (the single function every fidelity test either calls directly or exercises through the real
  packet).
- Ground truth measured independently before trusting the derivation: 68 threat rows across the
  nine plans (7+6+6+8+8+7+9+9+8), 6 `accept`, exactly one (`T-27-67`, 27-09, `high`) rated high or
  critical -- matching the orchestrator's pre-registration bit for bit.
- `27-REVIEW-PACKET.md` (27,519 bytes, 0 CR bytes): opens "Prepared by an agent. It rules on
  nothing."; presents all 13 items' header/question/options verbatim from the test module's own
  constants; names none of the five forbidden target-name fragments; the AUTHZ/SCOPE sections are
  each headed "AGENT DRAFT -- NOT ADOPTED" and bind all five `<... as ruled>` placeholders; every
  Phase 23 open item (P23-5/6A/6B/7) opens "Not a DEMO-1B precondition."; the CERT section quotes
  the certifying summary line (`3 failed, 3980 passed, 1 skipped in 4063.47s (1:07:43)`) verbatim
  and never the word "green"; the Questions section carries no `(?i)recommend` match and the whole
  packet carries no `%`.
- `30 passed` on the plan's own file; `50 passed` across the full `<verify>` command
  (certification-gate-record + phase27-governance + certification).

## Task Commits

Each task was committed atomically:

1. **Task 1: RED -- the packet's fidelity checks** - `46db3b92ea` (test)
2. **Task 2: GREEN -- the review packet, generated from the committed records** - `2cdebf0c93`
   (docs)

**SUMMARY commit:** committed separately, with an explicit path (this plan's objective withholds
STATE.md/ROADMAP.md/REQUIREMENTS.md updates and any `gsd-sdk`/`gsd-tools` state/roadmap/
requirements/phase helper call -- tracking is written by hand by the orchestrator).

## Files Created/Modified

- `.planning/phases/27-certification-the-closing-review-gate/27-REVIEW-PACKET.md` - the review
  packet itself
- `tests/test_demo1a_certification_gate_record.py` - 11 new tests (20-30) plus the packet-fidelity
  helpers; one wording fix to `QUESTIONS['PROFILE']`/`QUESTIONS['CLASSES']` (deviation below)
- `.planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md` - two appended
  sections (Task 1 RED, Task 2 GREEN), each with baselines, verbatim runner summary lines, and
  disclosed deviations

## Decisions Made

No developer ruling was needed or sought. This plan implements planner design decisions 1-4 from
`27-08-PLAN.md` itself (the pinned questions and option-description shapes; the two generated
sentences; the threat-row derivation), all already authorized by D27-01 through D27-10. The
checkpoint's own items are **not** asked here -- this plan writes the packet the developer rules
from, and its fidelity checks. Asking the questions and recording any developer ruling belongs to
27-09, performed by the orchestrator alone, never by an executor.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] `QUESTIONS['PROFILE']`/`QUESTIONS['CLASSES']`'s pinned wording contradicted
this same plan's own test 30**
- **Found during:** Task 2, first packet generation and GREEN run
- **Issue:** `27-08-PLAN.md`'s design decision 1 pins the PROFILE and CLASSES question text
  verbatim, ending "No option is recommended." Test 30
  (`test_the_questions_section_carries_no_recommendation_and_no_percent_sign`, this same plan's
  own Task 1 behaviour item) asserts the whole "Questions as they will be asked" section matches
  no `(?i)recommend` anywhere -- and that is exactly where the pinned PROFILE/CLASSES text lives.
  Measured directly: the first real packet run read `1 failed, 29 passed`, the sole failure
  naming the match `'recommend'`.
- **Fix:** Reworded the trailing clause in both `QUESTIONS` entries to "No option carries a
  preference." -- identical meaning, no `recommend` substring, no change to any other word, test,
  or assertion.
- **Files modified:** `tests/test_demo1a_certification_gate_record.py`
- **Commit:** `2cdebf0c93` (Task 2, before the final GREEN run)

---

**Total deviations:** 1 auto-fixed (1 bug)
**Impact on plan:** The fix is a two-word wording change with identical meaning; no scope creep,
no weakened assertion, no changed test count (30 remains 30).

## Issues Encountered

None beyond the deviation above.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

`27-REVIEW-PACKET.md` and `27-CHECKPOINT-DEMO1B-GATE.md` are both committed and ready for 27-09,
where the orchestrator alone asks each of the 13 items through its own `AskUserQuestion` and
records the developer's verbatim rulings. This plan rules on and recommends nothing; no item is
answered, and no target is named.

---
*Phase: 27-certification-the-closing-review-gate*
*Completed: 2026-09-25*

## Self-Check: PASSED

- FOUND: `.planning/phases/27-certification-the-closing-review-gate/27-08-SUMMARY.md`
- FOUND: `.planning/phases/27-certification-the-closing-review-gate/27-REVIEW-PACKET.md`
- FOUND commit `46db3b92ea` (Task 1)
- FOUND commit `2cdebf0c93` (Task 2)
