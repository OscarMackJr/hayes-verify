---
phase: 39-address-tech-debt-33-38
plan: 10
subsystem: governance
tags: [checkpoint, human-verify, debt-acceptance]
requires: [39-09]
provides:
  - "the performed debt acceptance checkpoint record, committed alone at R39"
key-files:
  created: []
  modified:
    - .planning/phases/39-address-tech-debt-33-38/39-RED-OBSERVATIONS.md
    - .planning/phases/39-address-tech-debt-33-38/39-CHECKPOINT-DEBT-ACCEPTANCE.md
requirements: [TD-04]
completed: 2026-10-12
---

# Phase 39 Plan 10: Debt Acceptance Checkpoint Summary

The blocking checkpoint was performed by the developer on 2026-10-12. This summary is written by
the orchestrator, by hand, after the ruling commit. It restates no answer beyond the selected
labels; the committed record is the source.

## Commits

| Name | Commit | Holds |
|------|--------|-------|
| K39 | `43d27c59ee919251b61a872d1ea064da244d5ec1` | the freeze point: hand tracking after 39-01..39-09 and three review rounds |
| Task 1 | `3069507ff4b5ca8eaaa5c277c19de6a3379b84ec` | the ledger section `## 39-10 Task 1 -- the checkpoint is reached and not performed` |
| R39 | `ac4940634d5f80a7b71095f336d69a8ca6329503` | only `39-CHECKPOINT-DEBT-ACCEPTANCE.md` |

## Task 1 -- pre-gate confirmation (executor, from the ledger)

- HEAD was K39; N0 was 265.
- Preconditions: `39-09-SUMMARY.md` tracked; `git diff --quiet -- tests <record> <disposition>`
  printed `EXIT=0`; the CLAUDE.md porcelain count was 0.
- `tests/test_demo3_debt_checkpoint.py` and `tests/test_demo3_debt_records.py`:
  `128 passed in 55.64s`.
- The verify one-liner printed
  `([], 'NOT PERFORMED', 7, [], ['NOT YET ASKED', ... seven times])` and exited 0.
- `T` equalled K39 and `git rev-list --count "$K39..$T"` printed 0.
- `QUESTIONS_DIGEST` was `12438817f8cfed53a5fa0f2160921b201db3d1135af1ad7811739ab0b1d8d641`; the
  unruled record's blob id was `92635f63a6ffd0295045f02ae3dabaca35fd4792`.
- The executor returned `## CHECKPOINT REACHED`. It asked nothing, wrote no answer and wrote no
  summary.

## Task 2 -- Checkpoint Status

**PERFORMED by the developer on 2026-10-12.** Seven of seven groups were asked, at the
orchestrator's own AskUserQuestion in the main session, in two calls (G1 to G4, then G5 to G7),
`multiSelect` false, each with the question and the two option labels and descriptions of the
committed record. No subagent asked, relayed or recorded anything. The developer selected an
offered label for every group; no text was typed under Other, so no follow-up block exists.

Selections as the dialog returned them, and as the record at R39 holds them:

| Group | Header | Selection |
|-------|--------|-----------|
| G1 | Suite | "Accept" |
| G2 | Bookkeeping | "Not ruling now" |
| G3 | Fixture-only | "Accept" |
| G4 | Residual | "Accept" |
| G5 | Test checks | "Accept" |
| G6 | Decisions | "Accept" |
| G7 | Known nine | "Accept" |

How the record was written and checked:

- Each answer was written by `record_answer` of `tests/test_demo3_debt_checkpoint.py`, as bytes,
  after each call. After call 1 the record read `PARTLY PERFORMED`; after call 2, `PERFORMED`.
- Before the commit: `all_problems` was `[]`; the record held 0 CR bytes; the Task 2 verify
  command read `128 passed in 53.77s`, the same passed count as Task 1.
- The K39-to-R39 proof, immediately before the commit:
  `git log --format= --name-only "$K39..HEAD" | sort -u` printed exactly the ledger's path, and
  `git rev-list --count "$K39..$T"` printed 0.
- At R39: `git show --name-status --format= HEAD` lists exactly the checkpoint record; the commit
  has one parent; the CLAUDE.md porcelain count is 0;
  `git diff --quiet "$K39" HEAD -- src tests docs <disposition record> <Phase 38 directory>`
  exits 0; the porcelain count is 265.
- The record's blob at R39 is `46569f8b78434006376a821465ca6483f4040300`, sha256
  `cfd53fe593e085ed03e1847c2ccfa32b5e1bb957249d688b9395cea87055d96c`.

From R39 on the record is not edited, re-ruled or "re-verified" (CLAUDE.md, Never re-open a
genuinely-performed checkpoint).

### Orchestrator inferences, labelled as such

These are the orchestrator's readings of what the selections mean for routing. None is a
developer statement.

- 24 rows are covered by an "Accept": G1's three, G3's three, G4's eight, G5's eight, G6's one
  and G7's one. This is what `accepted_rows` returns over the record; plan 39-11 moves those rows
  to `ruled` from the blob at R39, not from this summary.
- G2's five rows (TD34-01, TD36-04, TD38-10, TDMS-02, TDMS-03) stay NOT YET RULED and carry
  forward by name (D39-20). "Not ruling now" is not a request for a fix.
- No row was pulled out for a fix, so no gap plan follows from this gate.
- No answer starts a run, edits CLAUDE.md or re-opens a GATE-02 answer.

## Before the gate: review rounds (orchestrator)

Plans 39-01 to 39-09 were reviewed before K39, as this plan requires.

| Round | File | Commit | Critical | Warning | Info |
|-------|------|--------|----------|---------|------|
| 1 | `39-REVIEW.md` | `685774fd51` | 7 | 9 | 11 |
| 2 | `39-REVIEW-R2.md` | `8b03519d1c` | 2 | 3 | 7 |
| 3 | `39-REVIEW-R3.md` | `5e27e94437` | 0 | 4 | 3 |

Every Critical was reproduced by the orchestrator's own re-run of the reviewer's probes and closed
by a fix commit with a planted control (`432593e0fd` to `e38be055fb`). One of them, CR39R2-C1, was
closed by a line-neutral edit to this plan at `ca5fe2645d`: answers are written only through
`record_answer`, in a counted fence.

## Deviations and decisions

Orchestrator decisions, none of them a developer ruling:

- **Counted fence (CR39-C3).** Typed text is stored with its line count on the notes line. No
  text was typed at this gate, so the form was not exercised on a real answer.
- **A CR byte in typed text** would have been refused and the block left NOT YET ASKED. It did not
  arise.
- **Typed text by file (CR39R3-W4).** Typed text would have been passed through a scratch file,
  never inlined in a shell command. It did not arise.

Carried, not fixed: CR39R2-W2 (a hand-edited line count in a stored note; plan 39-11 binds the
on-disk record to its blob at R39), CR39-W6 in part, CR39R3-W3 (the disposition record's tally
line; plans 39-11 and 39-12 add a current tally line), CR39-I1 and the remaining Info items of
the three reviews.

## Threat Flags

None. No file under `src/`, `docs/`, `schemas/` or `contracts/` changed; no network or target
contact was made; no credential was used; no run was prepared or started.

## Self-Check: PASSED

- R39 exists, is in HEAD's history, has one parent and changes only the checkpoint record.
- The checkpoint record at HEAD is byte-identical to its blob at R39.
- The ledger commit is the only commit between K39 and R39.
