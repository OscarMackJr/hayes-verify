---
phase: 84-records-recurrence-check-disposition-sitting
plan: 03
subsystem: planning-records
tags: [CDDISP-01, CDDISP-02, sitting, blocking-checkpoint]
requires:
  - phase: 84-02
    provides: "84-SITTING-PACKET.md and 84-SITTING-CHECK.py.txt at C84-K 4494856c24"
provides:
  - "84-SITTING-RULINGS.md: 16 developer rulings R84-01..R84-16, recorded verbatim (C84-S 93e438c85c)"
affects: [84-04, 85, 86]
tech-stack:
  added: []
  patterns:
    - "sitting held by the orchestrator in the main session; scratch record until the last answer, then committed alone"
key-files:
  created:
    - .planning/phases/84-records-recurrence-check-disposition-sitting/84-SITTING-RULINGS.md
    - .planning/phases/84-records-recurrence-check-disposition-sitting/84-03-SUMMARY.md
  modified: []
key-decisions:
  - "Every selection came from the developer through the orchestrator's own AskUserQuestion"
requirements-completed: []
requirements-contributed: [CDDISP-01, CDDISP-02]
completed: 2026-12-12
---

# Phase 84 Plan 03: the disposition sitting

The orchestrator held the Phase 84 sitting inline in the main session. It was never dispatched to an executor or any
other subagent. The developer answered all 16 questions: the 15 items, plus the extra ask P84-16 CHECK83-PIN (D84-09).
They came in four AskUserQuestion calls of four questions each, multiSelect false, with each packet entry's two
options in order. Every selection was the developer's own, returned by the orchestrator's AskUserQuestion. No
selection was written, inferred or completed by an agent. "(Recommended)" marked the research proposal only.

## Commits

- C84-S `93e438c85c` docs(84-03): sitting rulings R84-01..R84-16 recorded verbatim (CDDISP-01, CDDISP-02). Its
  name-status is the single line `A .planning/phases/84-records-recurrence-check-disposition-sitting/84-SITTING-RULINGS.md`.
- This SUMMARY, in its own commit.

## Pre-sitting checks (Task 1, `$SP/84-03-pre.txt`)

- `AUTO False False`
- C84K `4494856c24`: ancestry count `1`, `KDIFF=0`
- Process count `0`
- `--check-packet`: `ENTRIES 16`, `ROWS 15`, `ASKS 1`, `PROBLEMS 0`
- `--questions`: `QUESTIONS 16`, 4 `CALL` lines
- SIT84 `--self-test`: exit 0, `SELF-TEST 33/33`. DEBT72 `--self-test`: exit 0, `SELF-TEST 23/23`.
- `STATE_DIFF=0`
- N_S = 266
- Scratch preamble sha256 `f6e055ecaf033a41bda3296867e20938d0105def0345905a74d6e8612643b062`, with 0 `## R84-` headings.

## The sitting (Task 2)

| Call | Packet rows | Selections |
|---|---|---|
| 1 | P84-01..04 (AUD71-1, AUD71-2, AUD71-3, AUD71-4) | Accept (Recommended) x4 |
| 2 | P84-05..08 (AUD71-7a, 7b, 7c, 7d) | Accept (Recommended) x4 |
| 3 | P84-09..12 (AUD71-7e, 7f, 7g, CR83-IN-03) | Accept (Recommended) x4 |
| 4 | P84-13..16 (CR83G-IN-02, V79-W1, V79-W2, CHECK83-PIN) | Accept (Recommended) x4 |

- No free-text answers. No follow-up sections.
- Prefix log: `PREFIX call 1 524 OK`, `PREFIX call 2 4778 OK`, `PREFIX call 3 9165 OK`, `PREFIX call 4 13049 OK`. OK
  count 4, MISMATCH count 0.
- CALL 1 check: `ROWS 4`, `ASKS 0`, `UNRULED 12`, and every PROBLEM line is `S.unruled`.
- Verify: `SECTIONS 16 SELECTIONS 16 RELAY 16`; the per-number loop printed `16 1`.

## Checks (Task 3)

Scratch `--check-record` (exit 0) and repository `--check-record` (exit 0) printed the same tally:

```
ITEMS 16
ROWS 15
ASKS 1
ACCEPT 16
DECLINE 0
ROUTE85 0
ROUTE86 0
SECTIONS 16
UNRULED 0
PROBLEMS 0
```

- `cmp` of the scratch and repository copies: `COPY_EQUAL`.
- `--routes` (exit 0) printed no `ROUTE` lines and `ROUTES 0`, which equals `DECLINE 0`. Nothing routes to Phase 85
  or 86 from this sitting.

## Deviations (process only; no selection affected)

1. **Sections were rendered by script, not retyped with the Write tool.** Each call's sections were appended by
   `C:/temp/v72-p84/84-03-render.py`. It took the question, header and option text unchanged from that call's payload
   in `$SP/84-03-questions.txt`. It took the selections from `$SP/84-03-answers-<k>.json`, which the orchestrator
   transcribed from the AskUserQuestion result. The plan asked for full-file Write-tool rewrites. Rendering from the
   payload removes retyping of question and option text. The prefix sha256 guard ran on every call, as planned.
2. **The repository copy was made as a byte copy, not with the Write tool.** It was written with a venv Python
   `write_bytes` of the scratch bytes, then confirmed with `cmp`.
3. **One `--routes` call was rerun.** The first omitted `--packet` and printed usage, exit 2. The rerun with `--packet`
   is the one recorded above.

## Disclosure carried from 84-02

The P84-16 evidence quotes CHECK83 `--check-record` at HEAD as `PROBLEMS 7`, as measured. The planner expected 6,
and D84-09 says 1. The packet's Errata explains the difference. 84-CONTEXT.md is not edited.
