---
phase: 46-closing-gate-review-packet-blocking-ruling
plan: 01
subsystem: closing-gate
tags: [SGATE-02, gate, pinned-text, R46-01, R46-03]
requires: []
provides:
  - tests/v6_closing_gate.py (ITEM_IDS, ASK_CALLS, CONDITIONAL_ITEMS, MULTI_SELECT_ITEMS, MULTI_SELECT, DEBT_ITEMS, DEBT_IDS, ITEM_HEADERS, ITEM_TITLES, OFFERED_OPTIONS, LABEL_TO_VALUE, INTENT_VALUES, OPTION_DESCRIPTIONS, QUESTIONS)
  - tests/test_v6_closing_gate.py (five tests; QUESTIONS_DIGEST df1f70d67d8d9b74561d2b930837ca7769959ad8826e21d89494c0cba8aeb68b)
affects: [46-02, 46-03]
tech-stack:
  added: []
  patterns: [pinned text by sha256 digest, in-memory monkeypatch disarm legs]
key-files:
  created:
    - tests/v6_closing_gate.py
    - tests/test_v6_closing_gate.py
    - .planning/phases/46-closing-gate-review-packet-blocking-ruling/46-RED-OBSERVATIONS.md
  modified:
    - tests/suite_shards.json
    - tests/suite_estimates.json
decisions:
  - "The digest rows are the ordered (item, header, title, question, labels, descriptions, multiSelect) lists, as the plan states."
  - "The sweeps also run over headers and titles, not only questions, labels and descriptions (a superset of the plan's set; 0 hits)."
metrics:
  duration: about 40 min
  completed: 2026-11-01
---

# Phase 46 Plan 01: Pinned gate items and texts Summary

The fourteen Phase 46 gate items (NEXT as a four-label multi-select and NEXT_NONE per R46-01, ACCEPT
plus its conditional ACCEPT_WHY, the nine R46-03 debt items, DEBT_ALL) are fixed character for
character in `tests/v6_closing_gate.py`. All five sweeps run over every text, and the texts are
pinned by sha256 digest. The new test file got its shard-6 row and estimate row in its first commit.

## Commits

| Task | Commit | Subject |
|------|--------|---------|
| 1 | 40eeeb21cf | feat(46-01): pin the fourteen closing-gate items and texts with the pinned-text test |
| 2 | 4b4733a610 | test(46-01): Phase 38/39 gate files proven unedited from 068b5237e1; estimate row confirmed |

N0 = 268 measured first (the orchestrator measured 268 too; the plan says "about 269"). The count was 268 after each commit.

## Evidence

- RED: `test_questions_are_pinned_neutral_and_within_tool_limits` failed on its digest assertion
  with `QUESTIONS_DIGEST = "0" * 64`: `1 failed, 4 passed in 0.53s`. Every sweep assertion above the
  digest line passed, so no pinned text trips a sweep.
- The digest was measured separately with `./.venv/Scripts/python.exe`:
  `df1f70d67d8d9b74561d2b930837ca7769959ad8826e21d89494c0cba8aeb68b`.
- GREEN: `5 passed in 0.40s` (Task 1). Task 2's single-file run gave `5 passed in 0.41s`, and the
  estimate row now holds that line.
- Shard checks (partition, six_tools, completeness): `46 passed in 34.74s` before the Task 1 commit
  (with the gate file). Task 2: `41 passed in 30.71s`.
- `tests/test_lint_line_length_regression.py` after the Task 1 commit: `8 passed in 4.76s`. Ruff
  check is clean on both new files. `_reach_offenders` returns `{}`. The longest lines are 98 and 99
  columns. Both files are LF, ASCII, with no tab, and `as monkeypatch:` occurs 0 times.
- Load-bearing legs, all in memory through the `monkeypatch` fixture parameter:
  - NEXT_EXCEPTION set to `()` makes the check report `["NEXT"]`.
  - LABEL_PROMISE_WORDS set to `()` silences the planted `Type a reason`.
  - Removing each of the five sweeps from SWEEPS silences that sweep's planted text, and undo
    restores it.
  - The planted `Owner approval` label is reported.
- T-46-06: `git diff --quiet 068b5237e1 HEAD -- <Phase 38/39 gate files>` gives `EXIT=0`. The
  matching porcelain is only ` M tests/demo3_run_request_draft.py`.
- T-46-09: the `hayes_verify` package resolves inside this repository (`True`).
- S13 at the end of each task:
  - CLAUDE.md sha256 is `0555b210...3ee2`.
  - Both CLAUDE.md and tests/demo3_run_request_draft.py show ` M`.
  - `git diff --quiet ba327723bc HEAD -- CLAUDE.md` gives `EXIT=0`.
- Baseline: the `pyproject.toml src schemas contracts .gitignore` diff gives `EXIT=0`, and the
  conftest/`__init__` count is 0.

## Deviations from Plan

**1. [Rule 3 - Blocking] One line removed from the shard manifest, because JSON needs a trailing comma.**
`tests/test_v6_closing_gate.py` sorts after `tests/test_suite_shard_six_measurement.py`. That was the
last entry of shard-6, and the sorted order is enforced. So the old last line gained a comma.
`git show --numstat` for `tests/suite_shards.json` therefore reads `2 1`, not the `1 0` the
acceptance criterion states. The removed line differs from its replacement only by the comma. No
`collected` or `seconds` value changed. The estimates file read `5 0` as planned.

**2. [Rule 3 - Lint] Imports trimmed to the ones used.**
The plan's header list included `hashlib`, `json` and `demo3_design_gate as g34`. This module uses
none of them, so they were dropped: ruff F401 would refuse them, and PREFERENCE_RE /
AGENT_CONCLUSION_PATTERN are re-exported from g38, which takes them from g34. Plans 46-02 and 46-03
can import them when they use them. `NOT_YET_RULED_SENTINEL` and `RULING_SECTION_HEADING_PATTERN`
are imported as planned. Ruff PLC0414 refuses the `X as X` re-export form, so they are bound as
`NOT_YET_RULED` and `RULING_HEADING_RE`.

**3. Task 2's estimate commit shows 2 removed lines in `tests/suite_estimates.json`.** This is the
planned update of that row's `seconds` and `summary_line` (0.40 to 0.41). The ledger shows 0 removed
lines in both commits.

There were no S12 stops and no runtime denials. No existing test assertion and no pinned or
certified file was changed.

## Known Stubs

None. There is no record grammar yet, by design (plans 46-02 and 46-03).

## Self-Check: PASSED

- All three created files exist. Both commits (40eeeb21cf, 4b4733a610) are in `git log`.
- No test process is still running (the venv process count is 0).
- This SUMMARY is left uncommitted for the orchestrator. While it is uncommitted, porcelain reads
  N0 + 1 = 269.
