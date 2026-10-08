---
phase: 36-collectors-evaluators-21-controls
plan: 19
subsystem: testing
tags: [gap-closure, evaluators, criteria-gate, schemas, hygiene, R36-E12]
requires:
  - phase: 36-collectors-evaluators-21-controls (36-18, K3 1e27cfa3ee, R 268fca792c)
    provides: the re-frozen tree, the ruled checkpoint record, the frozen review packet
provides:
  - T-36-33, T-36-145, CR36-W1, CR36-W2, CR36-W3, CR36-W4 closed, each by a named test with in-memory RED legs
affects: [orchestrator suite shards, security re-audit]
key-files:
  modified:
    - src/hayes_verify/demo3_control_evaluators.py
    - tests/demo3_criteria_gate.py
    - tests/demo3_criteria_builder.py
    - tests/demo3_post_criteria_builder.py
    - tests/test_demo3_criteria_ruling_record.py
    - tests/test_demo3_expected_counts_post_criteria.py
    - tests/test_demo3_layer_hygiene.py
    - tests/suite_shards.json
    - docs/demo3/CRITERIA_RULING_RECORD.schema.json
    - docs/demo3/EXPECTED_COUNTS_POST_CRITERIA.schema.json
    - .planning/phases/36-collectors-evaluators-21-controls/36-RED-OBSERVATIONS.md
  created:
    - tests/test_demo3_close_refusals.py
requirements-completed: [EVAL-01, EVAL-02]
duration: several hours across seven executors
completed: 2026-10-08
---

# Phase 36 Plan 19: Review gap closure Summary

Closes six findings under R36-E12. The checkpoint stays as ruled: nothing was asked, ruled or
re-ruled; the checkpoint record and the review packet are byte-equal to their blobs at R and K3.

## Commits (git log 2c197f510f..HEAD)

| Task | Finding | Hash | Content |
|------|---------|------|---------|
| 1 | T-36-33 | debf5ae29d | src: evaluators module refuses a bundle whose `problems` is outside the collector contract |
| 1 | T-36-33 | de0e3e44f2 | test: `tests/test_demo3_close_refusals.py`, shard-3 row |
| 2 | T-36-145 | 94dc1cf456 | `_is_ruling_line` in `tests/demo3_criteria_gate.py` (3 removed lines) |
| 2 | | 6a68b7d8c2 | ledger |
| 3 | CR36-W1 | 1b279feabe | builder refuses notes beside an offered selection |
| 3 | | 80d93fafe9 | ledger |
| 4 | CR36-W2 | 05b4132c1d | criteria schema couples items, criteria, listings; schema rebuilt |
| 4 | | f90fd559b4 | ledger |
| 5 | CR36-W3 | 2911ef2171 | counts schema couples ids, value to reason and counts; schema rebuilt |
| 5 | | 8b6a0dd430 | ledger |
| 6 | CR36-W4 | c1bd7f87d1 | hygiene lists, docs sweep, line 290 from fragments |
| 6 | | 25922d845a | ledger (last commit) |

## Per task: RED-A / GREEN / RED-B

- Task 1 (T-36-33): RED-A row `string_token` EMS-CTRL-009, `('PASS', ('CRITERION_MATCHED',))` against
  `('UNSUPPORTED', ('EVIDENCE_MALFORMED',))`; GREEN `2 passed`; RED-B `problems_shape` and
  `missing_leg` each `1 failed`.
- Task 2 (T-36-145): RED-A row `two_spaces`, `[] == ['CRITERION_009: ruling line outside its ruling
  body']`; GREEN `1 passed`; RED-B `ruling_line_k3` same row.
- Task 3 (CR36-W1): RED-A row `offered_option_with_notes`, `None == 'CheckpointMalformedError'`; GREEN
  13 passed; RED-B `notes_check` same row.
- Task 4 (CR36-W2): RED-A `unasked_with_ruled_value`; GREEN 14 passed; RED-B `no_item_branches`,
  `no_root_coupling`, `no_ask_coupling` each `1 failed`.
- Task 5 (CR36-W3): RED-A `duplicated_control_id`; GREEN 15 passed; RED-B `no_positions`,
  `no_counts`, `no_value_coupling` each `1 failed`.
- Task 6 (CR36-W4): RED-A `test_no_bare_supported_word_in_phase_36_files`, count (34) passed, hits
  `['test_demo3_expected_counts_post_criteria.py: bare word']`, `1 failed in 0.49s`; GREEN hygiene
  file `6 passed in 1.10s`; RED-B `stems_k` `assert (29 == 34)`; RED-B `docs_sweep`
  `AssertionError: SYNTHETIC_ONLY_VALUE_A`. Tree digest unchanged after each RED-B.

## Pre-registered assertion edits made

- `tests/test_demo3_expected_counts_post_criteria.py`: lines 256 and 258 compared to
  `sorted(pb.REASON_VOCABULARY[state])`, one assertion added (Task 5); line 290 literal built from
  fragments (Task 6). Removed lines: 3.
- `tests/test_demo3_layer_hygiene.py`: 3 helper stems and 5 test stems inserted, `_RECORD_DOCS`,
  `_src_and_docs_files`, counts 21 to 34 (twice) and 4 to 9. Removed lines: 4. Two tests added:
  `test_no_synthetic_criterion_value_under_docs_demo3`,
  `test_the_docs_sweep_fires_on_a_planted_file`.
- `tests/suite_shards.json`: one row inserted (Task 1), 0 removed.

## Digests

Schemas (rebuilt by code, reproduced byte-for-byte in Task 6):
`CRITERIA_RULING_RECORD.schema.json` 110d7ac99df59cd796039bc8a9da68b089a9a4bef1766636db4f4e4e4a62c446;
`EXPECTED_COUNTS_POST_CRITERIA.schema.json` 6cec9e84fcbcf36f498aab47efb037dfb70b0feb8c9e5c6d63a50a19a53f0c5a
(61098 bytes; the plan's 47 kB was an estimate, recorded as a fact).
Records unchanged: `CRITERIA_RULING_RECORD.json` 91659faecbc2c177258b270265cc82ec19e8d63014606ed81b1a3408852822b6;
`EXPECTED_COUNTS_POST_CRITERIA.json` 8c42d50442c146652993365d0a17957def9438c69a471d28f5202c5daaea3229;
`EXPECTED_COUNTS_POST_CRITERIA.md` d3eec72d882db51bfc71176010743c13b72c4e3364cbfb56706941f8fe149182.

## Runs (final summary lines)

- Task 1 seventeen files: `970 passed in 975.50s`; Task 2: `971 passed in 1002.17s`; Task 4:
  `973 passed in 953.42s`; Task 5 (plus reach, line-length): `987 passed in 1080.77s`.
- Task 6 closing (1) seventeen files: `976 passed in 1033.84s (0:17:13)`.
- Task 6 closing (2) ten-file pin sample: `142 passed in 681.32s (0:11:21)`; known-failure check
  EXIT=0 (planted-unknown exits 1, planted-known exits 0).
- Line-length gate after Task 6 commit: `8 passed in 2.26s`.
- Not run, by plan: `tests/test_demo0_*.py` and the three suite shards. The orchestrator runs the
  shards and the security re-audit after this plan; T-36-180 accepts this.

## Frozen-item checks at close

A2 (checkpoint record vs R) EXIT=0; A3 (packet vs K3) EXIT=0; `git diff --quiet HEAD -- docs/demo3`
EXIT=0; `git diff --stat 298025a83e HEAD -- src` lists the evaluators module alone (15 insertions);
11 paths changed across src, tests, docs; last commit ledger-only with 0 removed lines; porcelain
266 at the last commit.

## Planner decisions (not developer rulings)

New tests live in a new file because the six packet-covered files are frozen (A3); the malformed
position uses `EVIDENCE_MALFORMED`; an absent `problems` key, non-string member and out-of-contract
string are refused too (strikeable); a ruling line is a label with no letter before it in any case,
a list number counting as decoration; CR36-W1 is a refusal with `CheckpointMalformedError`; schema
shapes by `if`/`then`/`else` and `anyOf` root coupling; `REASON_VOCABULARY` read from the design
modules; the new file's hygiene entry made once in Task 6. Authority is R36-E12.

## For the re-auditor

T-36-33 is closed at the chain's malformed position (`EVIDENCE_MALFORMED`, `input_problem` None) by
`test_a_bundle_whose_problems_is_not_a_list_is_refused`, superseding row T-36-162. T-36-145 is closed
by `test_a_ruling_line_is_reported_whatever_precedes_its_label`, superseding row T-36-165. The
residual placements are those T-36-182 accepts.

## Execution history

Task 1 took two executors because the first ran out of context; then one executor per task
(Tasks 2 to 6). Process slips are recorded in the ledger. The 36-RED-OBSERVATIONS.md ledger has
sections `## 36-19 Task 1` to `## 36-19 Task 6` plus the closing-regression section.

## Deviations from Plan

None. The `S5` check named in Task 6 acceptance was not located in the task text and was not run
separately; the removed-line, frozen-item and porcelain checks above were.

## Threat Flags

None. Only tests, a builder, two schemas and one src guard were touched; no network, auth or file
access surface was added.
