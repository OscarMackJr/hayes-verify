---
phase: 38-closing-gate-run-request-blocking-ruling
plan: 10
subsystem: governance
tags: [gate-02, human-checkpoint, ruling-record]
requires:
  - phase: 38-09
    provides: the Phase 38 file hygiene sweep and the pre-gate targeted run
provides:
  - the GATE-02 checkpoint record, ruled by the developer on all eleven items
  - the ruling commit R that plan 38-11 binds the ruling record to
key-files:
  created: []
  modified:
    - .planning/phases/38-closing-gate-run-request-blocking-ruling/38-CHECKPOINT-RUN-REQUEST-GATE.md
    - .planning/phases/38-closing-gate-run-request-blocking-ruling/38-RED-OBSERVATIONS.md
requirements-completed: []
completed: 2026-10-12
---

# Phase 38 Plan 10: The GATE-02 Checkpoint Summary

GATE-02 was performed by the developer on 2026-10-12. All eleven items were asked by the
orchestrator's own AskUserQuestion in the main session and each answer is recorded as returned. This
summary was written by the orchestrator after the ruling commit. It restates the record; the record
is the authority.

## Commits

| Role | Commit | Holds |
|------|--------|-------|
| K, the freeze commit | `565dd1c750a6e01cd3d2d1096b522492d717193d` | tracking for 38-01 to 38-09; everything reviewed |
| Task 1 ledger | `be787d6991b6f224cb2e8943036983674f27986a` | `38-RED-OBSERVATIONS.md` only, 16 added, 0 removed |
| R, the ruling commit | `d667f67bdae58ed821e0758f7c6423d7d730e7a7` | `38-CHECKPOINT-RUN-REQUEST-GATE.md` only; one parent |

Checkpoint record sha256 at R: `6655ae5c1ad4f661938700bc9b1a0982b9bc69b0ccd85ad718b1694de33d6eae`.
Before the first answer it was `108b06ee0ba55eeb6e45ae74fe9d6344edb33fcd7e19e016dfca994e2e14d5c0`,
equal to the skeleton renderer's output.

## Task 1 -- pre-gate confirmation (executor)

From the ledger section `## 38-10 Task 1 -- the gate is reached and not performed`:

- N0 267; K as above; `38-09-SUMMARY.md` tracked; nothing reviewed modified in the working tree.
- Targeted run over seven files: `140 passed in 56.79s`.
- Verify command printed `([], 'NOT_PERFORMED', [None x 11], [None x 11], True, False)`, exit 0.
- No ruling record, ruling schema or ruling-record test existed (`EXIT=1` three times).
- Tracking: T equal to K, `git rev-list --count "$K..$T"` printed `0`.
- `QUESTIONS_DIGEST` `71b0b29320ad196bdf905fa3827ee33668aabebc4f2d589e05a9b5118a4f3e4c`.

The executor asked nothing, recorded nothing and returned `## CHECKPOINT REACHED`.

## Task 2 -- Checkpoint Status

**PERFORMED.** Eleven of eleven items asked; eleven answered with an offered label; none answered
with typed text; none left unasked.

Before asking, the orchestrator printed the pinned questions from `tests/demo3_run_request_gate.py`
and checked by script that every question, label and description occurs character for character in
`38-REVIEW-PACKET.md` (no difference found). The questions were passed to AskUserQuestion with the
section sign as the character U+00A7; the console had shown it as a replacement glyph.

Selections, verbatim as AskUserQuestion returned them:

| Call | Item | Option selected (verbatim) |
|------|------|----------------------------|
| 1 | REQUEST | `Run A` |
| 1 | TARGET | `Confirm the proposal` |
| 1 | SHA | `Confirm the proposal` |
| 1 | OWNER | `Decline to give approval` |
| 2 | SCOPE | `Adopt as drafted` |
| 2 | W1 | `I will send it` |
| 2 | CARRIED_RESHARD | `Let stand` |
| 2 | CARRIED_CODE | `Let stand` |
| 3 | CARRIED_CRLF | `Let stand` |
| 3 | CARRIED_WARNINGS | `Let stand` |
| 3 | CARRIED_REPAIR | `Let stand` |

Each call's answers were written by code (`g.apply_answers`, then `g.write_lf`) from a JSON file in
the session scratchpad, first in a dry run that left the record untouched. After each write
`g.record_problems` returned `[]`, the record held no CR byte, every selection read back equal to
the label returned, and items not yet asked still read NOT YET ASKED and NOT YET RULED.

**What the answers do not do.** The ruling is only a decision whether to request a new
authorization. No run was prepared or started, CLAUDE.md was not edited, the transport allowlist was
not changed and the W1 request was not sent by any agent. `Adopt as drafted` adopts the draft's
wording; applying it to CLAUDE.md belongs to a later milestone's opening. `I will send it` records
the developer's own intended act.

### One stop before R, shown to the developer

After the third call was written and before the commit, the plan's verify run read
`1 failed, 71 passed in 46.99s`. The failing node was
`tests/test_demo3_run_request_ruling_builder.py::test_the_binding_check_refuses_a_commit_that_is_not_the_ruling_commit`.
Its last assertion compares the sha256 of the record on disk with the blob at HEAD; with the answers
written and not yet committed these differ by construction.

The orchestrator stopped, reported the failure and its reading of it, and asked a procedural
question (not a GATE-02 item). The developer's selection, verbatim: `Commit, then re-run (Recommended)`.
The K-to-R proof was then run, R was committed, and the same run read `72 passed in 47.81s`.
Neither the record nor the test was edited.

*Orchestrator inference, labelled as such:* the test assumes the record on disk is already
committed, and the plan runs it between writing and committing. That ordering is a defect in the
plan's step order or in the test, carried as disclosed debt; it is not a defect in the record.

### K-to-R proof, run immediately before R

- `git log --format= --name-only "$K..HEAD" | sort -u` printed exactly
  `.planning/phases/38-closing-gate-run-request-blocking-ruling/38-RED-OBSERVATIONS.md`.
- `git rev-list --count "$K..$T"` printed `0`, with T equal to K.
- `git diff --quiet "$K" HEAD -- src tests docs/demo3 <packet>` printed `EXIT=0`.
- CLAUDE.md porcelain count `0`; `docs/demo3/RUN_REQUEST_RULING_RECORD.json` absent (`EXIT=1`).

At R: `git show --name-status --format= HEAD` listed exactly the checkpoint record; the porcelain
count was 267; the reviewed pathspec was unchanged since K.

## Deviations from Plan

1. The verify run failed once before R, as described above; resolved by the developer's procedural
   selection, with no edit to the record or the test.
2. The orchestrator used a recorder script (`gate_apply.py`, session scratchpad) that adds checks the
   plan does not require: a screen of typed text for the unbuildable classes of CR38-W8 and
   CR38R2-C1, and an in-memory build of the ruling record validated against its schema before any
   write. No typed text was given, so the screen was not exercised.
3. Tracking for plan 38-10 is written together with plan 38-11's, after this summary.

## Next

Plan 38-11, performed branch with REQUEST ruled: the ruling record is built by code from the blob at
R and bound to R. From R on, the checkpoint record is never edited, re-ruled or re-verified
(CLAUDE.md, Never re-open a genuinely-performed checkpoint).
