---
phase: 60-target-classification-schema-riskmvp-eight-fact-record
plan: 10
type: execute
gap_closure: true
requirements: [EFACT-01, EFACT-02]
completed: 2026-11-21
---

Dispatch rule: .planning/v6.4-DISPATCH-RULE.md

# Phase 60 Plan 10: Gap closure for WR60-01, WR60-04, WR60-05, WR60-06 Summary

Closes: WR60-01, WR60-04, WR60-05, WR60-06 (R60E-01)

The schema now refuses a trailing newline and a dot-led path segment; `apply_answer` takes the tool's answer string
as a fifth file and records a state only when the selected label equals it; a notes file that is not exactly `none` or
text and an empty Other are refused; a notes finding no section references fails R5. No fact was asked or ruled; the
committed ruling record is still the UNASKED skeleton.

PLAN_BASE = cce797b05aec34dff41905e5efcd35ceb95730b4. P0 = ef074ab0f4ee86854c8cd9be971b824a39994404.

## Commits

- EV60-J `147ea67e8910914bde4057b1f8247cf47978a9f0` (WR60-06). name-status:
  `M schemas/ems_v2_target_classification.schema.json`, `M tests/test_ems_v2_target_classification.py`.
  Schema blob before (PLAN_BASE, the bytes 60-02-SUMMARY records): `ac5e6e418a8713d2865809b00ba29d2f28d80417`;
  after (EV60-J, supersedes them): `d6d320b4506a0b0e0670d8ea31f6d17bbd6e01a6`. Numstat 5 added, 3 removed (the three
  members rewritten). `commit` gains `maxLength: 40`; `repository` gains a `not` LF guard and segments that cannot start
  with a dot; `ruling_record` gains a `not` LF guard. No `\Z` anchor.
- EV60-K `83e09da89d70284817d6cd01af0f1c166d61b9d2` (WR60-01, WR60-04, WR60-05). name-status:
  `M tests/test_ems_v2_target_classification.py`.
- SUMMARY: this file, committed alone.

## apply_answer, five files

`apply_answer(fact, ask_path, selected_path, notes_path, answer_path, *, ruling_file=None)`. Plan 60-06 now writes, per
question, the ask file `60-06-ask-F60-0N.json`, and `selected`, `notes` and `answer` files (the answer file holds the
tool's answer string exactly as returned). T1 (a selected label that is not exactly the answer string) never raises: it
prints `T1 {fact}: recorded as a finding` and records the answer string verbatim as an Other finding, the fact staying
unanswered. T2 (an Other with an empty/whitespace/`none` answer) and T3 (notes that strip to `none` or to nothing without
being exactly `none`) raise ValueError and write nothing. Residual (T-60-102, accepted): typed text equal to a label that
the tool does not report as typed reads as a click; plan 60-06 discloses it.

## RED evidence (in memory; no ImportError)

- EV60-J: `60-10-red-schema.py` against the unedited schema: both
  `test_the_schema_rejects_a_trailing_newline_and_a_dot_segment` (`AssertionError('commit plus LF')`) and
  `test_the_schema_constraints_are_load_bearing` (`AssertionError('commit maxLength removed')`) raised (reviewer P1:
  0 errors).
- EV60-K, rule bodies `return []`: the three T legs raised AssertionError; the WR60-01 apply test raised AssertionError
  (case (c) records production from `known false`, the reviewer's P3 mapping form); the WR60-04 test raised
  `DID NOT RAISE ValueError` (P2); the orphan test and the R5 half leg raised AssertionError (P8: COMPLETE and
  rendered). Repeated with the real bodies and every TRANSCRIPTION_RULES entry and `_r5_unreferenced` set to `[]` in
  memory: the same seven tests fail. P1 is the schema probe above. Output in the scratchpad `60-10-red.txt`.

## Runs

- EV60-J pre-commit (blob test deselected): PYTEST_EXIT=0, `100 passed, 1 deselected`. Post-commit, nothing deselected:
  PYTEST_EXIT=0, `101 passed`, `test_the_schema_on_disk_is_the_committed_blob` PASSED. SWEEP 1 (SWEEP_FILES + TC + TQ):
  PYTEST_EXIT=0, `228 passed in 54.85s`.
- EV60-K (TC + TQ + shard partition): PYTEST_EXIT=0, `121 passed`, no FAILED/ERROR/SKIPPED. SWEEP 2: PYTEST_EXIT=0,
  `237 passed in 54.08s`, no red node. Process counts all 0.
- Tests: TC 43 -> 53 test functions, `_is_load_bearing` legs 10 -> 14; 20 ruling-rehearsal and 11 coupling-rehearsal
  nodes PASSED; SCHEMA_MUTANTS 5 -> 9.
- AST gate EV60-J: changed `['SCHEMA_MUTANTS']`. EV60-K: `AST_OK changed ['PROVENANCE', 'SCHEMA_MUTANTS', '_rule_r5',
  'apply_answer']`; no removed `assert` line in either diff.
- Dispatch check: `--end 147ea67e89` `PLANS 19`, `PROBLEMS 0`; `--end 83e09da89d` `PLANS 19`, `PROBLEMS 0`.
- `APPLY_OK`, `TASK2_OK`: five-file signature, the two no-problem transcriptions, committed ruling still UNASKED.

## Deviations from Plan

None. Notes: one E501 line and one ISC004 in new code were rewrapped before the commits. A T1 mismatch whose answer
string is empty or `none` is refused by record_answer's own Other-text check (a ValueError, nothing written), not by T2,
because T2 is specified on `selected == Other` only.

## Self-Check

The ruling record and TQ are unchanged since PLAN_BASE; `docs/ems_v2/ems_v2_target_classification_riskmvp_42aa362c.json`
is absent; no fact was asked.
