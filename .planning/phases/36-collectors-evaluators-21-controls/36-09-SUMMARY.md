---
phase: 36-collectors-evaluators-21-controls
plan: 09
subsystem: evaluators-criteria
tags: [D36-01, D36-03, D36-05, D36-07, criteria-record]
requires: [36-08]
provides: [docs/demo3/CRITERIA_RULING_RECORD.json, docs/demo3/CRITERIA_RULING_RECORD.schema.json, tests/demo3_criteria_builder.py]
requirements: [EVAL-01]
key-files:
  created:
    - tests/demo3_criteria_builder.py
    - docs/demo3/CRITERIA_RULING_RECORD.json
    - docs/demo3/CRITERIA_RULING_RECORD.schema.json
    - tests/test_demo3_criteria_ruling_record.py
  modified:
    - tests/suite_shards.json
    - .planning/phases/36-collectors-evaluators-21-controls/36-RED-OBSERVATIONS.md
---

# Phase 36 Plan 09: Ruled-criteria record Summary

The D36-01 ruling at R is built by code into a closed JSON record bound to R and the packet at K3, with a closed schema and twelve tests.

## Pre-flight
- checkpoint state printed `PERFORMED`; `git log -1` for the record path = R = `268fca792c965df699d1f0ba7608faec8b421757`; `git show --name-status` of R lists exactly the record (`M`).
- `git diff --quiet R HEAD -- <record>` EXIT=0 before and after; K3 `1e27cfa3ee64f31d2134df396e3d5bd64db1ea63` is an ancestor of R (`grep -cx` = 1). N0 = 266.

## Commits
- `e211803658` feat: builder, record, schema (3 files, all A).
- `5976aacf96` test: test file (A), `tests/suite_shards.json` (M, shard-3 row).
- `5f1361ba00` docs: ledger `36-RED-OBSERVATIONS.md` (31 added, 0 removed).

## Built record (copied from the builder's output)
sha256 record `91659faecbc2c177258b270265cc82ec19e8d63014606ed81b1a3408852822b6`; schema `c7a64fefd65e0c3bdbe0a133f1fa9a9b0c6562ab04fe66d464946675ebc36808`; `$id` `https://hayes-verify.example/demo3/criteria_ruling.schema.json`.

Ruled items (25): all of CRITERION_009 .. CRITERION_079 (16) selected "Admit as proposed" -> ADMITTED; REVIEW_COUNT_010 "1" -> 1; REVIEW_COUNT_039 "1" -> 1; TAG_PATTERN_013 "refs/tags/*"; SAMPLE_SIZE_014 "5" -> 5; LINK_MINIMUM_014 "1" -> 1; READING_013 "Every entry" -> EVERY; READING_014 "Every pull request" -> EVERY; READING_039 "Every environment" -> EVERY; PATTERN_042 "checkov". Open items: none. Every notes field reads `none`.

| Control | decision | ruled_values |
|---|---|---|
| 009, 011, 012, 015, 017, 018, 019, 020, 021, 022, 079 | ADMITTED | {} |
| 010 | ADMITTED | REVIEW_COUNT 1 |
| 013 | ADMITTED | TAG_PATTERN refs/tags/*, AGGREGATION EVERY |
| 014 | ADMITTED | SAMPLE_SIZE 5, LINK_MINIMUM 1, AGGREGATION EVERY |
| 039 | ADMITTED | REVIEW_COUNT 1, AGGREGATION EVERY |
| 042 | ADMITTED | PATTERN checkov |

Agrees with the checkpoint record's 25 `Option selected (verbatim)` lines (grep-compared); `criterion_availability_code` is None for all 16.

## Verification
- Test file: `12 passed in 2.19s`; 12 `def test_` at top level. Companion: criteria_ruling_record + criteria_gate + w1_reach + shard_partition `44 passed in 112.87s`; layer_hygiene + synthetic_criteria_sweep `7 passed in 2.11s`; line-length regression `8 passed in 4.77s`.
- REDs (in memory, see ledger `## 36-09 Task 2`): digest disarm -> binds test failed; label-map rebind -> label-map test failed; `checkpoint_state` rebind -> refusal test failed with DID NOT RAISE.
- Checkpoint record diff vs R EXIT=0; `git diff --quiet 92205c05f7 HEAD -- src` EXIT=0; S5 EXIT=0; conftest check 0; no test process alive; `SYNTHETIC_ONLY_` count in the record 0.

## Deviations from Plan
- The plan's on-disk disarms were done in memory through a `$SP` plugin (override rule 8 / plan-specific rule C); no tracked file was edited for any RED.
- The label-map RED rebinds `LABEL_TO_VALUE` for the test process; the builder maps a value only for `OFFERED_OPTION`, so the test asserts the map itself (`Other` absent, `mapped_value` NOT_RULED) alongside the record. Recorded in the ledger.
- `ruff format --check` would reflow two lines of the test file (not part of the lint contract; `ruff check` and the line-length regression are green).

## Known Stubs
None.

## Threat Flags
None. The new files read only the git object database through the existing reader and write nothing outside the three named docs/tests paths; no network or credential surface.

## Self-Check: PASSED
All created files exist; three commits present.
