---
phase: 36-collectors-evaluators-21-controls
plan: 13
subsystem: testing
tags: [gap-closure, PG-CR-02, PG-WR-01, PG-WR-02, read-path-absent]
requires: [36-12]
provides: [_tag_includes_of, _presence_of, _reviewer_totals_of behind _read_fact]
key-files:
  modified:
    - src/hayes_verify/demo3_control_collectors.py
    - tests/test_demo3_pregate_refusals.py
    - tests/test_demo3_control_collectors.py
    - .planning/phases/36-collectors-evaluators-21-controls/36-RED-OBSERVATIONS.md
requirements-completed: [EVAL-01, EVAL-02]
---

# Phase 36 Plan 13: PG-CR-02, PG-WR-01, PG-WR-02 read-shape refusals Summary

Controls 013, 020, 021, 039 and 079 now read a reply of the published shape only: a tag-target ruleset is
never dropped, a presence boolean is read only from the published empty values, and a reviewers entry counts
only when it is an object carrying a reviewer object; anything else is READ_PATH_ABSENT, hence UNSUPPORTED with
EVIDENCE_MALFORMED.

## Commits (N0 = 266)
- `0783ef3b25` src, 013: `demo3_control_collectors.py` (M).
- `4c713520b1` tests, 013: test file, ledger (M, M).
- `55ccd91b0f` src, presence: `demo3_control_collectors.py`, `tests/test_demo3_control_collectors.py` (M, M).
- `1153c64a65` tests, presence: test file, ledger (M, M).
- `5ce315ca5a` src, 039: `demo3_control_collectors.py` (M).
- `8ca18fadc3` tests, 039: test file, ledger (M, M).
- `8f2e1132f1` ledger alone (line-length line, 1 added, 0 removed).
Final sha256 of the collectors module: `aee697ba69f24efe643c4fdd70e1acb9af026605f2dfdf636e7162b5c1974de3`.

## Measured against the pre-registered tables
All three RED-A runs failed at exactly the pre-registered row, pass and value; every After cell of the three
tables was reproduced (the new tests assert them): 013, 14 rows under EVERY and ANY; presence, 29 rows; 039,
12 rows. The clean tally (10 PASS, 6 HUMAN_REVIEW_REQUIRED, 5 recorded reasons) and the 16 mismatch cases are
unchanged (the Phase 36 set was green at every src commit).
- RED-A 013: `(('good_and_tag_without_conditions', 'EVERY'), ('PASS', ('CRITERION_MATCHED',)), ...)`, `1 failed in 0.21s`.
- RED-A presence: pass one at `('EMS-CTRL-020', {})`, `('FAIL', ('ARTIFACT_NOT_OBSERVED',))`, `1 failed in 0.17s`.
- RED-A 039: `('reviewers_null_members', ('PASS', ('CRITERION_MATCHED',)), ...)`, `1 failed in 0.17s`.
- RED-B (in memory, `$SP/red_plugin.py`): `tag_includes` `1 failed in 0.14s` at the same label; `presence`
  `1 failed in 0.28s` at the 020 `{}` row; `reviewer_totals` `1 failed in 0.18s` at `reviewers_null_members`.

## Runs (verbatim final summary lines)
- Phase 36 set before each src commit: `646 passed in 380.47s (0:06:20)`, `647 passed in 348.68s (0:05:48)`,
  `648 passed in 351.74s (0:05:51)`.
- Boundaries after each src commit: `23 passed in 3.16s`, `23 passed in 2.57s`, `23 passed in 2.40s`.
- Line-length gate: `8 passed in 2.55s`, `2.12s`, `3.19s`, `2.24s`, `2.26s`, `2.82s`.
- Final: new file `174 passed in 2.73s`; shard partition `11 passed in 1.03s`; ruff on every edited `.py` file
  `All checks passed!`. `test_review_packet_is_the_renderers_output` is green (inside the Phase 36 set).

## Orchestrator decisions (plan check, iteration 1; not developer rulings)
- Presence reads 020, 021, 079: refuse on any shape but an explicit null (or an empty `packages` list). Unverified,
  carried forward: whether real replies carry `files.security` (079) or `conditions` on each ruleset member (013);
  if not, those controls refuse on real data. Carried to Phase 37, Phase 38 and the developer; not resolved by
  loosening the read.
- Control 039: a repeated well-formed reviewer entry still counts per entry (PASS stays reachable with one reviewer
  listed twice); malformed entries refuse. No pinned question is reworded.

## Deviations from Plan
- Task 3's test asserts outcome and codes first, then the observed fact, then the slot problems. The plan lists
  the fact first but pre-registers RED-A as "showing PASS", which only the outcome-first order can show.
- Task 1 edited two docstring lines of `tests/test_demo3_pregate_refusals.py` (module docstring now names the
  three findings; 2 removed lines, no assertion) and added `import json`.
- Each src commit was preceded by a pre-commit run of the Phase 36 set (as in 36-12) on a byte-identical tree.
No stop, no denial, no finding.

## Known Stubs
None.

## Threat Flags
None. No new endpoint, file access, auth path or schema change. The change narrows what the collectors read as an
observation; no live acquisition was performed.

## Self-Check
Commits listed above exist; S5 `EXIT=0` and conftest check `0` after every commit; `git diff --quiet` of record,
schema, `docs/demo3`, packet and `tests/demo3_criteria_gate.py` against K `EXIT=0`; no test process alive.
