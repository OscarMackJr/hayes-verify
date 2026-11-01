---
phase: 46-closing-gate-review-packet-blocking-ruling
plan: 02
subsystem: closing-gate
tags: [SGATE-02, gate, record-grammar, D46-03, D46-04]
requires:
  - 46-01 (pinned items and texts in tests/v6_closing_gate.py)
provides:
  - tests/v6_closing_gate.py (HEADER_STATEMENTS, render_checkpoint_skeleton, record_problems, checkpoint_state, asked_item_problems, agent_authored_checkpoint_text, checkpoint_header, ruled_selection, free_text_notes, decoded_notes, selection_kind, ruled_value, apply_answers, AnswerRefusedError, RulingPresentError, write_skeleton, MULTI_SELECT_BODY_PROBLEM, MULTI_SELECT_REFUSAL; encode_notes / decode_notes / NotesNotRepresentableError / NOT_REPRESENTABLE / NOTES_ENCODING / write_lf re-exported from g38)
  - tests/test_v6_closing_gate.py (ten new tests; 15 in the file)
affects: [46-03]
tech-stack:
  added: []
  patterns: [Phase 38 grammar transplanted with names adapted, notes encoding imported not copied, in-memory monkeypatch disarm leg, RED over a first draft with the check absent]
key-files:
  created: []
  modified:
    - tests/v6_closing_gate.py
    - tests/test_v6_closing_gate.py
    - .planning/phases/46-closing-gate-review-packet-blocking-ruling/46-RED-OBSERVATIONS.md
decisions:
  - "A leading U+00A0 typed under Other is refused by apply_answers with AnswerRefusedError whose __cause__ is g38's NotesNotRepresentableError (Phase 38 behaviour kept exactly); the test asserts both the encoder's error and the cause."
  - "Until 46-03, a NEXT ruling body other than the sentinel is reported as MULTI_SELECT_BODY_PROBLEM, and apply_answers refuses NEXT with MULTI_SELECT_REFUSAL."
  - "The header names the ruling heading in words, not as `### Developer Ruling`, so the skeleton holds that heading exactly 14 times."
metrics:
  duration: about 45 min
  completed: 2026-11-01
---

# Phase 46 Plan 02: Single-select record grammar Summary

The closing gate's single-select record grammar now lives in `tests/v6_closing_gate.py`. It is Phase
38's grammar, transplanted with names adapted. That covers the skeleton and its Phase 46 header,
the item blocks and ruling bodies, the misplaced-ruling-line reading, the asked-item checks, the
MALFORMED state, `record_problems`, `write_skeleton` and `apply_answers`. The notes encoding is
imported from g38, not copied. NEXT is refused (multi-select, plan 46-03) and accepts only the
sentinel. No record file is written to disk.

## Commits

| Task | Commit | Subject |
|------|--------|---------|
| 1 | 148a9b8999 | feat(46-02): single-select record skeleton, header, record check and state for the closing gate |
| 2 | ecd3c09f41 | feat(46-02): apply_answers for single-select gate items with the notes round trip and every refusal |

N0 = 268 measured first. The orchestrator also measured 268. The count was 268 after each commit.
Each commit lists exactly its three files (`git show --name-status`).

## Evidence

- **Task 1 RED.** The tests ran over a first draft of the module with four checks absent: the two
  SGATE-02 / D46-03 header statements, the misplaced-line reading in `checkpoint_state`, the CR
  check in `record_problems`, and the `write_skeleton` refusal. Result: `4 failed, 6 passed in
  0.66s`, each failure on its own assertion. The import check was clean already. Its RED is the
  same `import_problems` call over a planted copy with `import urllib.request`:
  `AssertionError: ['v6_closing_gate.py: network-capable import urllib']`. The test keeps that copy
  as its own negative control.
- **Task 1 GREEN.** `10 passed in 0.58s`. The acceptance one-liner prints `[] NOT_PERFORMED 14 False`.
- **Task 2 RED.** First draft: `apply_answers` returned its input unchanged. Result: `5 failed, 10
  passed in 0.74s`, each on its own assertion. A second, narrower draft removed only the NEXT
  multi-select refusal. Node `test_apply_answers_refuses_what_it_cannot_store` then failed with
  `DID NOT RAISE` on `answers = {'NEXT': (...)}`: `1 failed in 0.45s`.
- **Task 2 GREEN.** `15 passed in 0.79s`. The final module's sha256 is `1e8d2c4a...772c6`, restored
  from the scratchpad copy and compared before the run.
- **Load-bearing leg, in memory.** `_is_unruled` is disarmed to always-True with the `monkeypatch`
  fixture parameter. The ruled item is then overwritten. After `undo()` it is refused again.
- **Greps.** `grep -c "def encode_notes\|def decode_notes" tests/v6_closing_gate.py` prints `0`.
  `grep -c CHECKPOINT_PATH tests/test_v6_closing_gate.py` prints `0`. `g38\.encode_notes` occurs
  once.
- **Lint and shape.**
  - Ruff is clean on both files.
  - `tests/test_lint_line_length_regression.py` gave `8 passed` after each commit.
  - Max column is 100, LF only, no tab, ASCII, one trailing LF, and `as monkeypatch:` occurs 0
    times.
  - `_reach_offenders` returns `{}`.
- **Shard checks.** The partition, six_tools and completeness checks gave `41 passed in 30.53s`
  after Task 2.
- **Unedited files.** The Phase 38/39 gate files show no change from `068b5237e1`: `EXIT=0`.
- **Ledger.** `## 46-02 Task 1` and `## 46-02 Task 2` were appended. `git diff --numstat` shows 0
  removed lines in both commits, and the file has no CR.
- **S13 after each task.**
  - The CLAUDE.md sha256 is `0555b210...3ee2`.
  - CLAUDE.md and tests/demo3_run_request_draft.py both show ` M`.
  - `git diff --quiet ba327723bc HEAD -- CLAUDE.md` gives `EXIT=0`.
- **Baseline.** The `pyproject.toml src schemas contracts .gitignore` diff gives `EXIT=0`, and the
  conftest/`__init__` count is 0.
- **No record on disk.** `46-CHECKPOINT-CLOSING-GATE.md` does not exist.

## Deviations from Plan

**1. [Rule 1 - Bug] Header text named the ruling heading literally.** The first Task 1 RED run
found it. The header sentence carried `` `### Developer Ruling` ``, so the skeleton held 15
headings, not the 14 the acceptance criterion requires. The header now says "the body under its
Developer Ruling heading". This was fixed before the first commit, and the ledger records both runs.

**2. Function placement across tasks.** `ruled_selection`, `free_text_notes`, `decoded_notes` and
`_notes_token` landed in Task 1, not Task 2, because Task 1's `asked_item_problems` and
`record_problems` call them. `selection_kind`, `ruled_value` and the seven kinds landed in Task 2,
as planned.

**3. NBSP refusal type.** The plan's behavior line says the leading U+00A0 "raises
NotesNotRepresentableError". Its action says "Phase 38's exact signature and behaviour". In Phase
38, `apply_answers` raises `AnswerRefusedError` from the encoder's `NotesNotRepresentableError`. I
kept the Phase 38 behaviour. The test asserts that `g.encode_notes(nbsp)` raises
`NotesNotRepresentableError` and that `apply_answers` raises `AnswerRefusedError` with that error
as `__cause__`. This is a new test, not an edit to an existing assertion, so it is not an S12 stop.
The orchestrator may want to confirm that reading.

**4. Sweep set over the skeleton.** The header test runs the 46-01 `_text_problems` helper over the
agent-authored text. That helper applies all five sweeps (the plan names four) and adds
DISCOVERY_TOKENS. This is a superset, with 0 hits. The planted `This should be read.` is caught by
AGENT_CONCLUSION_PATTERN alone.

**5. Simplification in checkpoint_state.** Phase 38 re-checked `_heading_problem(...) is None` inside
the `all(...)`. That check is redundant after the early MALFORMED return, so it was dropped. The
behaviour is identical.

There were no S12 stops and no runtime denials. No existing assertion and no pinned or certified
file was changed. One heredoc file-append failed to parse (bash quoting) and wrote nothing (sha256
unchanged). The edit was redone with the Edit tool.

## Notes for the orchestrator

- `tests/suite_estimates.json` still has the provisional `test_v6_closing_gate.py` row,
  `5 passed in 0.41s`. The file now holds 15 tests. The shard checks pass, because the row is only
  self-consistent. The row was not touched, since it is not in this plan's `files_modified`.
- The ledger's Task 2 RED block keeps one verbatim console line with U+FFFD, which is how the
  console rendered the section sign. It is the only non-ASCII byte sequence added.

## Known Stubs

- NEXT accepts only the sentinel, and `apply_answers` refuses it (`MULTI_SELECT_REFUSAL`). This is
  intentional, and plan 46-03 adds the multi-select grammar.
- ACCEPT_WHY's condition on ACCEPT is not enforced yet (46-03).

## Self-Check: PASSED

- Commits 148a9b8999 and ecd3c09f41 are in `git log`. Both modified files and the ledger exist.
- No test process is still running (the venv process count is 0).
- This SUMMARY is left uncommitted for the orchestrator. While it is uncommitted, porcelain reads
  N0 + 1 = 269.
