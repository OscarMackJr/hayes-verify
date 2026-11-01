---
phase: 46-closing-gate-review-packet-blocking-ruling
plan: 04
subsystem: closing-gate
tags: [SGATE-02, SC3, D46-03, D46-08, D46-09, freeze-commit-K]
requires:
  - 46-03 (record grammar, rehearsal, unruled skeleton in tests/v6_closing_gate.py)
provides:
  - tests/v6_closing_gate.py (OPENING_COMMIT, CLAUDE_COMMITTED_SHA256, CLAUDE_COMMITTED_BYTES, TRANSPORT_PATH, TRANSPORT_SHA256, FREEZE_LINE_RE, FREEZE_LINE_REPEATED, freeze_commit)
  - tests/test_v6_closing_gate.py (43 tests: the 37 from 46-03, 4 SC3 tests, 2 no-action tests)
affects: [46-08]
tech-stack:
  added: []
  patterns: [blob comparison at named commits via demo1a_git_reader, K read from one whole ledger line with HEAD standing in, RED over first drafts with checks absent, in-memory monkeypatch legs]
key-files:
  created: []
  modified:
    - tests/v6_closing_gate.py
    - tests/test_v6_closing_gate.py
    - .planning/phases/46-closing-gate-review-packet-blocking-ruling/46-RED-OBSERVATIONS.md
decisions:
  - "PLANTED_COMMIT = cf5e3de3f1f4c62e1c7ee2c79b17f68feede2d43, the parent of de26f2aedd (the last commit before ba327723bc that changed CLAUDE.md); EXIT=1 confirmed."
  - "_blob_at walks the tree with modes 40000 / 100644 and raises KeyError on a missing path; _pin_problems turns that into an 'absent at K' problem, so a K without the transport file fails on an assertion, not an exception."
  - "RECORD_FIELD_LABELS pinned from measurement: 7 labels (3 in the skeleton, 4 more from the rehearsed forms)."
metrics:
  duration: about 45 min
  completed: 2026-11-01
---

# Phase 46 Plan 04: SC3 pins over committed trees and the no-action test Summary

CLAUDE.md and the transport allowlist are now compared as blobs at the v6.0 opening commit
`ba327723bc` and at the freeze commit K. K comes from the ledger's single `Freeze commit K` line once
46-08 records it; until then HEAD stands in. The CLAUDE.md check covers the full sha256 and the
9477-byte size. A planted commit proves the check catches a change. A separate mechanical test
shows that no answer value or record field can read as starting a run, editing CLAUDE.md or
changing the allowlist.

## Tasks

| Task | Name | Commit | Files |
|------|------|--------|-------|
| 1 | K reader, CLAUDE.md and transport pins over committed trees | b9a2582024 | tests/v6_closing_gate.py, tests/test_v6_closing_gate.py, 46-RED-OBSERVATIONS.md |
| 2 | No answer value starts a run, edits CLAUDE.md or changes the allowlist | 9299da13a6 | tests/test_v6_closing_gate.py, 46-RED-OBSERVATIONS.md |

Every change adds lines and removes none (numstat: module 30/0; tests 124/0 then 103/0; ledger 81/0 then 40/0).

## Measured vs pinned

| Figure | Pinned by plan | Measured | Match |
|--------|----------------|----------|-------|
| `git show ba327723bc:CLAUDE.md` sha256 | 615e609a...da9cb1 | 615e609ad7988ff89000081dc6da6c028e11bd17071fd6fa88b7f0e433da9cb1 | yes |
| same, bytes | 9477 | 9477 | yes |
| transport blob at ba327723bc sha256 | 47b45c97...4fa0e6f0 | 47b45c976ae3b31bd66c49e6a5890949a2578a172c0fc064529893ec4fa0e6f0 | yes |
| C | (measure) | de26f2aedd0b7a595b0aa0d4c909744db2a4c687 | - |
| PLANTED_COMMIT | (measure) | cf5e3de3f1f4c62e1c7ee2c79b17f68feede2d43 (CLAUDE.md 7646 B; transport absent) | EXIT=1 |
| Task 1 final line | 43 passed | 43 passed in 7.39s | yes |
| Task 2 final line | 43 passed | 43 passed in 3.11s | yes |

## RED / GREEN

- Task 1 RED: in the module draft, `freeze_commit` was an unanchored search with no refusal of a
  repeated line. In the test draft, `_freeze_commit_for_test` returned PLANTED_COMMIT. Result:
  `4 failed, 39 passed in 6.01s`, each test failing on its own assertion. GREEN: `43 passed in 7.39s`.
- Task 2 RED: in the draft, `_action_problems` returned `[]`. Result: `2 failed, 41 passed in 3.11s`.
  GREEN: `43 passed in 3.11s`.
- Final run at HEAD 9299da13a6, Task 1 verify command (this file plus the 2 existing transport
  pins): `45 passed in 7.08s`.
- `tests/test_lint_line_length_regression.py`: 8 passed after Task 1. Together with
  `tests/test_aa4_suite_credential_sweep.py` after Task 2: `37 passed in 4.53s`.

## Verification

- `grep -c "open(.CLAUDE.md\|Path(.CLAUDE.md\|ROOT / .CLAUDE.md"` prints 0 for both files.
- S9: `_reach_offenders` returns `{}`. Longest line is 100 columns; no tab, no CR, one trailing LF.
- S13 after each task: `sha256sum CLAUDE.md` printed 0555b210...3ee2. `CLAUDE.md` and
  `tests/demo3_run_request_draft.py` both still show ` M`.
  `git diff --quiet ba327723bc HEAD -- CLAUDE.md` gave EXIT=0.
- Porcelain count: N0 = 268 at dispatch, 268 re-measured, 268 after each commit.
- The ledger has 0 lines beginning `**Freeze commit K:**`.

## Deviations from Plan

None. One addition beyond the plan: the transport test also asserts that `_pin_problems` reports
"absent" at PLANTED_COMMIT.

## Deferred / for the orchestrator

- The `tests/suite_estimates.json` row for `tests/test_v6_closing_gate.py` still reads
  `5 passed in 0.41s`. The file now runs 43 tests. That file is not in this plan's
  `files_modified`, so it was not edited.

## Self-Check: PASSED

- b9a2582024 and 9299da13a6 present in `git log`; all three modified files exist.
