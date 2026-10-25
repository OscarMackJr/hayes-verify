---
phase: 44-idempotency-single-use-resume-crash-matrix
plan: 06
subsystem: run-service
tags: [checkpoint, DS-4, pinned-assertions]
requires: [44-05]
provides: [DS-4 ruling confirmed against HEAD before 44-07]
affects: [44-07]
key-files:
  created: []
  modified: []
key-decisions:
  - "R44-11 (developer, 44-RULINGS-PLAN.md, b79f7459a9): Authorize the three edits (Recommended)"
requirements-completed: []
duration: ~2 min (Task 1)
completed: 2026-10-24
---

# Phase 44 Plan 06: DS-4 checkpoint Summary

**DS-4 was already ruled by the developer (R44-11). Task 1 re-verified the three pinned sites at HEAD `910bb21f8e`, and each still reads as the plan quotes it. No repository file changed.**

## Task 1 — re-verification at HEAD

The executor ran Task 1 at HEAD `910bb21f8e`, after 44-04 and 44-05 had edited both test files. The
orchestrator then re-ran every grep itself and got identical output. N0 = 268 before and after.

```
$ grep -n 'if row\[2\] == "BLOCKED":' tests/test_run_service_entry.py
1251:        if row[2] == "BLOCKED":
$ grep -n "causes = {" tests/test_run_service_terminal.py
262:    causes = {
$ grep -c '"cause_code:set"' tests/test_run_service_terminal.py
1
$ grep -n "reason_code=terminal.SVC_FIXTURE_CORPUS_MISMATCH" tests/test_run_service_terminal.py
136:        reason_code=terminal.SVC_FIXTURE_CORPUS_MISMATCH,
$ grep -c "assert len(mutations) == 46" tests/test_run_service_terminal.py
1
```

Where each hit sits:

- `tests/test_run_service_entry.py:1251` is inside `test_the_causes_are_copied_untouched` (:1240);
  the next line, :1252, is `assert cause is None, row[0]`.
- `tests/test_run_service_terminal.py:262` is inside
  `test_blocked_and_failed_differ_by_a_field_and_carry_reason_and_stopped_at` (:261); its two FAILED
  entries are at :263 and :264.
- `tests/test_run_service_terminal.py:400` is `HAND_STRICTER`, which has four members.
- `_blocked` is at :132, with the reason at :136. The single `"cause_code:set"` is at :374, in
  `_blocked_mutations`. `assert len(mutations) == 46` is at :415.

Neither 44-04 (`6e01d0b164`) nor 44-05 (`30299caff8`) changed any of the three sites. The plan
quotes content, not line numbers, so nothing differs from its quoted values.

Task 1 verify: `git diff --quiet -- tests/test_run_service_entry.py tests/test_run_service_terminal.py` → `EXIT=0`.

The question file was written to the session scratchpad as `44-06-DS4-question.md`. It is input
material only and holds no answer.

## Task 2 — checkpoint:decision (DS-4)

**Performed by the developer before this plan was dispatched.** The orchestrator asked DS-4 in the
/gsd-plan-phase 44 session, with one AskUserQuestion call of one question, and recorded the selection
verbatim in `44-RULINGS-PLAN.md` § R44-11. The record was committed alone at `b79f7459a9`.

> **Selection (verbatim):** "Authorize the three edits (Recommended)"

The ruling authorizes all three sites, so plan 44-07 may proceed as written. No agent asked, answered
or recorded this ruling during execution.

## Deviations

- The executor ran Task 1 only. Task 2 was satisfied by the existing record, as the plan's objective
  provides.
- The executor did not write this SUMMARY: the orchestrator wrote it, from the executor's findings and
  its own re-run of the greps.

## Self-Check: PASSED

The five greps return the values the action names, the porcelain count equals N0 (268), and the
R44-11 record is present (`grep -c '^## R44-11, header "DS-4 causes" (verbatim)'` prints 1).
