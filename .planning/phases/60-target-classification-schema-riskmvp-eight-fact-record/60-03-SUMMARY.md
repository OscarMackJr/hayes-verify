---
phase: 60-target-classification-schema-riskmvp-eight-fact-record
plan: 03
subsystem: ems-v2-target-classification
tags: [efact-02, sc2, ruling-record, renderer, parser, rehearsal]
requires: [60-01, 60-02]
provides: [60-EFACT02-RULING.md skeleton, record_answer, apply_answer, write_ask_files, parse_ruling, RULING_RULES R1-R7]
key-files:
  created:
    - .planning/phases/60-target-classification-schema-riskmvp-eight-fact-record/60-EFACT02-RULING.md
  modified:
    - tests/test_ems_v2_target_classification.py
requirements: [EFACT-02]
---

Dispatch rule: .planning/v6.4-DISPATCH-RULE.md

# Phase 60 Plan 03: Ruling record skeleton, renderer, parser and rehearsal Summary

The ruling record is committed as the skeleton (every fact NOT YET ASKED and NOT YET RULED, state UNASKED).
`record_answer` is the only writer of an answered section, `parse_ruling` and rules R1-R7 read the record in
every state, and a 20-case rehearsal over forms built by that same renderer passes before any value is asked.
No fact value is written anywhere in the committed record; nothing was ruled.

## Commits

- EV60-C `69e776bfdf6c1ac093a6c258063f86c9756d13a6`: test(60-03): EFACT-02 ruling record skeleton (UNASKED),
  verbatim renderer, parser rules R1-R7, 20-case rehearsal. Name-status: A `60-EFACT02-RULING.md`, M
  `tests/test_ems_v2_target_classification.py`. No deletions.
- This SUMMARY is committed alone afterwards.

## RED evidence

In memory (scratch script, no file touched): every `RULING_RULES` body replaced by `lambda parsed: []`, then each
of the seven legs called with a `pytest.MonkeyPatch()`. All seven failed on the armed assertion
`assert _has_tag(ruling_problems(mutant), tag)` inside `_assert_rule_load_bearing` (R1 fact headings, R2 section
lines, R3 selected state, R4 options block, R5 findings, R6 question as asked, R7 provenance); none was an
ImportError or collection error, and each unmutated control passed first. With the real rule bodies the seven legs
and `test_the_ruling_rules_table_is_exactly_r1_to_r7` PASSED (8 passed).

## Runs

- Task 1: lint clean, `LEGS 7`, no `skip` text, `RENDER_OK` (skeleton UNASKED with no problem; one answered fact
  PARTIAL; an Other whose text is literally `KNOWN_TRUE` leaves the fact None and adds `### Finding F60-06-1`;
  three bad labels and a re-answer raise ValueError).
- Pre-commit run (TC + TQ, the two committed-blob tests deselected): `PYTEST_EXIT=0`, `68 passed, 2 deselected`,
  no FAILED/ERROR/SKIPPED; the process count before it was 0.
- SWEEP run (SWEEP_FILES then TC, background, unpiped): `PYTEST_EXIT=0`, `179 passed in 52.88s`; no FAILED or
  ERROR line, so STOP_NEW_RED_FINDING does not arise; 52 TC nodes PASSED, including
  `test_the_ruling_on_disk_is_the_committed_blob` and `test_the_schema_on_disk_is_the_committed_blob`.
- Dispatch check `--end 69e776bfdf`: `PLANS 16`, `PROBLEMS 0`.
- Porcelain count 268 before and after (269 between the TC edit and the commit); before/after `-uall` snapshots and
  `git diff | sha256sum` (`d84eeab9...e62`) equal.

## Rehearsal (20 pre-registered ids, all PASSED, built by `record_answer` from `skeleton_text()`)

skeleton, one_F60-01, one_F60-02, one_F60-03, one_F60-04, one_F60-05, one_F60-06, one_F60-07, one_F60-08,
all_known_true, all_known_false, all_unknown, mixed, other_only, other_then_state, notes_with_state,
duplicate_section, missing_section, edited_question, recommended_label. Rehearsal values are synthetic, live only in
memory and were never written to the ruling record. Other PASSED tests: the free-text-never-maps test (six texts,
plus a text containing backtick runs and a `## Findings` line), refuse-to-overwrite, refuse-an-unknown-label,
partial-fills-only-named-facts, ask-files-equal-the-sheet, committed-record-no-problems,
committed-record-not-INVALID, committed-blob.

## Decisions and notes

- `write_ask_files` writes the `questions.question_for` form (options as `{label, description}` objects), because
  the plan's test compares the JSON to `question_for`; `apply_answer` accepts that form and `[label, description]`
  pairs alike.
- `record_answer` refuses empty notes for a state (notes are `none` or the verbatim text).
- R7 is a presence check only (T-60-27, accepted); authorship rests on the plan 60-06 human checkpoint.

## Deviations from Plan

None - plan executed as written. Ruff FURB188 wanted `removesuffix` in `apply_answer`; fixed by hand before the
commit.

## Known Stubs

None.

## Self-Check: PASSED

The committed ruling record equals `skeleton_text()` byte for byte, has no CR, eight `NOT YET RULED` selected lines,
and reads UNASKED. EV60-C exists and lists exactly the two paths.
