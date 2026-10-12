---
phase: 38-closing-gate-run-request-blocking-ruling
plan: 05
subsystem: gate
tags: [GATE-02, checkpoint-grammar, pinned-questions]
requires: [38-01, 38-03, 38-04]
provides:
  - tests/demo3_run_request_gate.py (eleven items, pinned questions, BACKSLASH_ESCAPED_V1 notes encoding, parser, apply_answers)
  - tests/test_demo3_run_request_gate.py (20 tests)
key-files:
  created: [tests/demo3_run_request_gate.py, tests/test_demo3_run_request_gate.py]
  modified: [tests/suite_shards.json, .planning/phases/38-closing-gate-run-request-blocking-ruling/38-RED-OBSERVATIONS.md]
metrics:
  tasks: 2
---

# Phase 38 Plan 05: Run-request gate module Summary

Eleven GATE-02 items in three ask calls (4, 4, 3), each question, header, title, label and
description a pinned constant; a checkpoint grammar that stores a typed answer exactly through a
one-line escaped form, or records it as NOT REPRESENTABLE. No ruling is recorded or authored; no
checkpoint record is written.

## Commits

- f08527d098 feat(38-05): module, 8 tests, shard-2 entry (Task 1)
- d1b15b1e9f docs(38-05): task 1 ledger
- f68abc27e1 test(38-05): grammar tests (Task 2)
- 3957e26e1f docs(38-05): task 2 ledger

## QUESTIONS_DIGEST and measured strings

QUESTIONS_DIGEST (sha256 of the sorted-key compact JSON of ITEM_IDS, ITEM_HEADERS, QUESTIONS,
OFFERED_OPTIONS, OPTION_DESCRIPTIONS): `71b0b29320ad196bdf905fa3827ee33668aabebc4f2d589e05a9b5118a4f3e4c`.

Strings read from `docs/demo3/RUN_AUTHORIZATION_REQUEST.json` at import, all equal to the
pre-registrations:
- RUN_A.expected_outcome: `21 of 21 controls refused with EMS_NOT_APPLICABLE_RULE_ABSENT; live_reachable 0 of 21.`
- RUN_B pre-registered live_reachable count `0`, control total `21`.
- repository `https://github.com/oscarmackjr-twg/RiskMVP`, owner/name `oscarmackjr-twg/RiskMVP`.
- commit `42aa362c76980a934fbaa470e603b48c7ef4b0b7`, pinned on `2026-09-27`.
- W1 path `docs/demo3/W1_NOT_APPLICABLE_RULE_REQUEST.json`, status `NOT_TRANSMITTED`.
- CR37-W7 fix commit `a20fab42f41f9c2e47c26690ba0f03828361bbc0` (confirmed with `git log`:
  `fix(38-01): live_reachable counts no applicability stop (CR37-W7)`); question cites `a20fab42f4`.

## Observed acceptance output

- Verify, `-rA`: 20 passed in 1.32s (Task 1 alone: `8 passed in 0.50s`); every behavior-block node on a PASSED line.
- Item command: `11 [4, 4, 3] ('Run A', 'Run B', 'Neither run', 'Not ruling now') 11 True ['REQUEST']`
- Neutrality command: `None None False`
- Round-trip command: `True False BACKSLASH_ESCAPED_V1`
- Background run (gate, criteria gate, design gate, shard partition, consumption record, line-length regression): `95 passed in 253.53s (0:04:13)`.
- `git diff --quiet c91b635b3a HEAD -- src docs CLAUDE.md tests/demo3_design_gate.py tests/demo3_criteria_gate.py tests/demo3_ruling_builder.py tests/demo3_criteria_builder.py tests/test_demo3_pregate_refusals.py`: EXIT=0.
- `git diff --name-only c91b635b3a HEAD -- .planning`: the ledger and `38-05-PLAN.md` (the latter is the orchestrator's reword commit f6c99fef04, not mine).
- Baselines after every commit: porcelain 267; `git diff --quiet -- pyproject.toml src schemas contracts .gitignore` EXIT=0; conftest/`tests/__init__.py` count 0.
- ruff on both Python files: `All checks passed!`; `_reach_offenders` on both: `{}`; no line over 100 columns.
- Final porcelain count: 268 with this SUMMARY uncommitted (N0 267 + 1).

## Deviations from Plan

1. **Stop on the OWNER description and orchestrator reword.** The first pinned OWNER option
   description (`... no owner approval is given.`) contains the AUTHORIZING_TERMS member
   `approval is given`. I stopped and reported it. The orchestrator changed the pinned text in the
   plan (f6c99fef04) to `Recorded as a ruling that you give no owner approval. The draft's owner slot
   stays unbound.`; the module and tests use the new text.
2. **Added assertion by orchestrator instruction after the stop.** The pinned-question test also
   asserts `authorizing_text_problems` (from `demo3_run_request_builder`) is empty for every
   question, label and description, with a planted control: the old sentence is reported as
   `term present: approval is given`. The builder is imported in the test file only; the gate module
   imports it too (as the plan's import list directs).
3. **On-disk disarm denied; in-memory substitution (dispatch rule 3).** Task 1 disarm (1) was
   performed on disk (observed `AssertionError` on the OWNER question; restored, sha256 equal). Its
   summary line was not captured, and the re-run to capture it was denied by the runtime:
   `Permission for this action was denied by the Claude Code auto mode classifier. Reason: [Security
   Test Removal].` It was not retried. Task 1 disarm (2) and all three Task 2 disarms were replaced
   by five in-memory `..._is_load_bearing` tests (details in `38-RED-OBSERVATIONS.md`). Two of them
   (quote escape, free text onto option) check generators, so their sense is inverted: the mutant is
   caught rather than a planted input missed. Floors raised: 8 passed for Task 1, 20 for Task 2.
4. **Module committed in full in Task 1.** The parser and `apply_answers` were written together, so
   Task 1's commit holds the whole module and Task 2's commit holds the tests only. Task 2 still
   shows the plan's files-changed set for `.planning` (ledger only).
5. **`_is_unruled` helper** extracted from `apply_answers` so the overwrite guard can be blinded in
   memory without rewriting the function.
6. **`apply_answers` extra refusals** beyond the plan's list: a flagged-not-representable item whose
   text is in fact representable, a flag on an item with no answer, a block with no question or
   options line, and a duplicated heading. All are refusals; none edits an answer.

## Threat Flags

None. No network-capable import, no endpoint, no file written outside the test and ledger files;
no checkpoint record exists. T-38-55 (accept): every ruled form is an in-memory test input dated
2026-01-01 and worded `TEST INPUT -- not a developer statement`.

## Known Stubs

None.

## Self-Check: PASSED

Created files present: tests/demo3_run_request_gate.py, tests/test_demo3_run_request_gate.py.
Commits f08527d098, d1b15b1e9f, f68abc27e1, 3957e26e1f present in `git log`. No test process left
running.
