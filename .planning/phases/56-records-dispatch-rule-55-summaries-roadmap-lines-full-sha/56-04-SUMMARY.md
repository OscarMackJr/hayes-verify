---
phase: 56-records-dispatch-rule-55-summaries-roadmap-lines-full-sha
plan: 04
subsystem: test-governance
tags: [lrec-02, full-sha, disclosure, r56-01]
requires: [56-03]
provides: [56-RECORD.md section LREC-02, 56-DISCLOSURE-CHECK.py.txt]
affects: [57, 58]
key-files:
  created:
    - .planning/phases/56-records-dispatch-rule-55-summaries-roadmap-lines-full-sha/56-DISCLOSURE-CHECK.py.txt
  modified:
    - .planning/phases/56-records-dispatch-rule-55-summaries-roadmap-lines-full-sha/56-RECORD.md
requirements-completed: [LREC-02]
duration: gsd-executor
completed: 2026-11-19
---

# Phase 56 Plan 04: the Phase 54 check commands with the full base sha Summary

Written by the orchestrator from the executor's report, spot-checked by the orchestrator at the time.

Dispatch rule: .planning/v6.3-DISPATCH-RULE.md

- `399c2fe93a` -- `M 56-RECORD.md` (section LREC-02 appended; the LREC-01 section is a byte prefix) and
  `A 56-DISCLOSURE-CHECK.py.txt`. PLAN_BASE = reproduction HEAD = `8563c2d1e2`; N0 = 268, unchanged.
- The eight runs, as measured (`16d6df9c5d` resolves to `16d6df9c5de7176231a848b639c36ba9ccc0facc`):

| Run | Script | Base | End | Exit | Last line |
|---|---|---|---|---|---|
| R1 | 54-NYQUIST-CHECK | short | HEAD | 1 | `PROBLEMS 2` |
| R2 | 54-NYQUIST-CHECK | full | HEAD | 0 | `PROBLEMS 0` |
| R3 | 54-CHECKPOINT-NYQ-CHECK | short | HEAD | 0 | `PROBLEMS 0` |
| R4 | 54-CHECKPOINT-NYQ-CHECK | full | HEAD | 0 | `PROBLEMS 0` |
| R5 | 54-NYQUIST-CHECK | short | E54 | 1 | `PROBLEMS 2` |
| R6 | 54-NYQUIST-CHECK | full | E54 | 0 | `PROBLEMS 0` |
| R7 | 54-CHECKPOINT-NYQ-CHECK | short | E54 | 0 | `PROBLEMS 0` |
| R8 | 54-CHECKPOINT-NYQ-CHECK | full | E54 | 0 | `PROBLEMS 0` |

- R3 printed `PROBLEMS 0`, as at planning; recorded as measured under R56-01 "Record as measured (Recommended)".
- Orchestrator re-run at `399c2fe93a`: the check printed `PROBLEMS 0` (exit 0, eight fresh re-runs equal the record);
  `--self-test` printed `SELF-TEST 6/6` (exit 0); `git diff --quiet 33eb2182dc HEAD -- .planning/v6.2-MILESTONE-AUDIT.md`
  exit 0. Executor: PATHS=0, SCOPE=0, SNAPSHOT=0.

## Deviations

- **Disclosed (executor's report):** the raw run outputs had CRLF endings from Windows stdout; the record holds them
  with LF endings (the record holds no CR) and says so under `### Outputs`; the check compares last lines with
  whitespace stripped.
- **Disclosed (executor's report):** each output block is headed `#### R<n>` before its fence; the plan said only
  "headed `R<n>`".
- **Disclosed (executor's report):** a draft sentence that misdescribed R6 was corrected before the commit; the Q13
  quote was confirmed byte-identical to the rulings file by a one-off script, not by the committed check.

## Threat Flags

None.
