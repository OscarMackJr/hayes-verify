---
phase: 38-closing-gate-run-request-blocking-ruling
plan: 01
subsystem: demo3-comparison-builder
tags: [live_reachable, applicability-stop, CR37-W7, D38-04]
requirements: [GATE-01]
key-files:
  modified:
    - tests/demo3_fixture_run_comparison_builder.py
    - tests/suite_shards.json
  created:
    - tests/test_demo3_live_reachable_rule.py
    - .planning/phases/38-closing-gate-run-request-blocking-ruling/38-RED-OBSERVATIONS.md
---

# Phase 38 Plan 01: live_reachable stop rule Summary

`observed_reason` now counts a result as live_reachable only when it is stamped EMS_AUTHORITY, was
invoked, and carries no member of `evaluators.APPLICABILITY_CODES`; the comparison record, view and
schema are byte-identical (live_reachable stays 0 of 21).

N0 = 267, H0 = 19dcf96036.

CR37-W7 fix commit: a20fab42f41f9c2e47c26690ba0f03828361bbc0

## Commits

- Task 1 (RED ledger): 5d1154a264 (adds 38-RED-OBSERVATIONS.md)
- Task 2 fix: a20fab42f41f9c2e47c26690ba0f03828361bbc0 (builder, new test file, suite_shards.json)
- Task 2 ledger (GREEN, disarm/restore): ea61e97843f848e19c4c448fb5234d2118c2353a (20 added, 0 removed)

## Observations (verbatim summary lines)

- RED: `3 failed, 2 passed in 0.85s`; failing nodes exactly the three pre-registered ones, each on
  its own AssertionError.
- GREEN new file with -rA: `5 passed in 0.67s`.
- Comparison/goldens/hygiene/shard-partition/consumption-record: `71 passed in 154.18s (0:02:34)`.
- Line-length regression after commit: `8 passed in 8.20s`.
- ruff on the two edited files: `All checks passed!`.
- Comparison files: `git diff --quiet` EXIT=0; sha256 json
  `63c1234309362989051ed1f973794082ba6776960079c7b5d538fc5b08a55dcf` (equals pre-registered), md
  `20a3ba11ec5c617ad115a7599e2b9162689ccf7fd70104328113bddb0ad4080a`, schema
  `040a0318f4028880e14575d6a6a6136ec4af00e5b7b1089ddfb7e211a6e2db62`.
- Disarm (`stops = []`): `1 failed in 0.29s` with AssertionError; restored sha256 equals backup
  `4a73728b117c6ea65b8721e753641759b9e4c3c79bc4ef93a08c004538075e0c`; `git diff --quiet` EXIT=0;
  re-run `1 passed in 0.23s`.
- `git diff --stat 19dcf96036 HEAD -- tests`: exactly the builder, suite_shards.json, new test file.
- `git diff --quiet 19dcf96036 HEAD -- docs src schemas tests/test_demo3_fixture_run_comparison.py
  .gitignore pyproject.toml CLAUDE.md` EXIT=0. reason_vocabulary intersect stop codes: `[]`.
- `_reach_offenders` on the new file: `{}`.

## Deviations from Plan

One correction by the orchestrator after the executor returned. The executor's
`test_a_planted_malformed_stop_halts_the_writer_before_any_write` planted a malformed stop AND a
genuine reach on a second control, on the stated ground that a malformed stop alone would no longer
halt the writer. The orchestrator measured the opposite: with the stop alone, `b.write_outputs`
raises `PostCriteriaDifferenceError` and writes nothing, under the tightened rule. The extra reach
made the test prove less than threat row T-38-05 cites it for, so it was removed; the test now
plants the stop alone. The slow mismatch run is stubbed through the `monkeypatch` def parameter
because the halt precedes any write.

No developer-stop trigger occurred. Porcelain count was N0 (267) after every commit; with this
uncommitted SUMMARY it is N0+1 = 268.

## Known Stubs

None.

## Threat Flags

None. No new network, auth, file-access or schema surface; nothing under docs/, src/ or schemas/ changed.

## Self-Check

PASSED: test file, ledger and SUMMARY exist; commits a20fab42f4 and ea61e97843 exist; no test
process left running.
