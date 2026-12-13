---
phase: 86-end-suite-disposition-closure
plan: 02
subsystem: planning-records
tags: [D86-01, D86-10, sitting, SIT86, C86-S]
requires: [86-01]
provides:
  - ".planning/phases/86-end-suite-disposition-closure/86-SITTING-RULINGS.md: R86-01..R86-13, the developer's verbatim selections (C86-S 25d5251c83)"
affects: [86-05, round 2]
tech-stack:
  added: []
  patterns:
    - "sitting held inline by the orchestrator; scratch record with prefix sha256 check per call; committed alone; checked over committed bytes"
key-files:
  created:
    - .planning/phases/86-end-suite-disposition-closure/86-SITTING-RULINGS.md
    - .planning/phases/86-end-suite-disposition-closure/86-02-SUMMARY.md
  modified: []
key-decisions:
  - "All 12 R85-C1 items Accept (R86-01..R86-12, developer selections); CHECK83-PIN Leave out (EXTRA 6) (R86-13)"
requirements-completed: []
requirements-contributed: [CDEND-03]
duration: 40min
completed: 2026-12-13
---

# Phase 86 Plan 02: the D86-01 disposition sitting

The developer ruled all 13 sitting questions through the orchestrator's own AskUserQuestion, in the main session, in
four calls (P86-01..04, 05..08, 09..12, 13), multiSelect false, options copied unchanged from the SIT86 `--questions`
payloads. Every selection came from the developer; none was written, completed or chosen by the orchestrator.

## Record

- C86-K used: 53d05ba9d8 (the SIT86-only fix commit after the pre-sitting review 86-REVIEW-SIT.md, 5f7574e643).
- C86-S: 25d5251c83ef3b8f4fce0fdaf38b250fc1d8a36b, one name-status line (`A 86-SITTING-RULINGS.md`).
- N_S: 266 (porcelain before the sitting and after each commit).
- Pre-sitting: `AUTO False False`; C86-K ancestry 1; KDIFF=0; process count 0; `--check-packet` ENTRIES 13 / ROWS 12 /
  ASKS 1 / PROBLEMS 0; `QUESTIONS 13`, 4 CALL lines; `SELF-TEST 80/80`; STATE_DIFF=0.
- Sitting: prefix log 4 OK, 0 MISMATCH; CALL 1 check `UNRULED 9` with only `S.unruled` problems; SECTIONS 13 /
  SELECTIONS 13 / RELAY 13; per-number loop `13 1`; no follow-up sections (no free-text answer).
- Scratch check (exit 0): ITEMS 13, ROWS 12, ASKS 1, ACCEPT 12, FIX 0, LISTED 0, LEFTOUT 1, SECTIONS 13, UNRULED 0,
  PROBLEMS 0. COPY_EQUAL. `--check-record --rev C86-S` exit 0, UNRULED 0, PROBLEMS 0.

## --tally over the committed bytes (verbatim, exit 0)

```
ACCEPTITEM P86-01 CR85-IN-03 RULING R86-01
ACCEPTITEM P86-02 CR85-IN-04 RULING R86-02
ACCEPTITEM P86-03 CR85-IN-05 RULING R86-03
ACCEPTITEM P86-04 CR85-IN-06 RULING R86-04
ACCEPTITEM P86-05 CR85-IN-07 RULING R86-05
ACCEPTITEM P86-06 CR85-IN-08 RULING R86-06
ACCEPTITEM P86-07 CR85G-IN-01 RULING R86-07
ACCEPTITEM P86-08 CR85G-IN-02 RULING R86-08
ACCEPTITEM P86-09 CR85G-IN-03 RULING R86-09
ACCEPTITEM P86-10 CR85G-IN-04 RULING R86-10
ACCEPTITEM P86-11 CR85G-IN-05 RULING R86-11
ACCEPTITEM P86-12 CR85G-IN-06 RULING R86-12
PLACEMENT CHECK83-PIN LEFT-OUT RULING R86-13
TALLY FIX 0 ACCEPT 12 PLACEMENT LEFT-OUT
```

The developer declined the four Fix recommendations (P86-07, 08, 09, 12) and chose Accept for each.

## Route rulings at the pre-sitting review (orchestrator AskUserQuestion, before the sitting)

- 86-01 Task 1 STOP (P86-01 clause "six of the seven"): "Amend plan, re-dispatch (Recommended)"; clause corrected
  at 8e340fca6e.
- 86-REVIEW-SIT.md WR-03 (P86-11 Fix option ends "Additive only."): "Ask as written (Recommended)"; the conflict is
  stated in the sitting record's preamble.
- 86-REVIEW-SIT.md IN-01..IN-06: "Carry to round 2 (Recommended)"; listed below for round 2 to fix or accept.
- CR-01, CR-02, WR-01, WR-02 misjudged a ruled record and were fixed in SIT86 alone, RED first (SELF-TEST 64/80 RED ->
  80/80), commit 53d05ba9d8, per the 86-01 orchestrator step (no ruling needed). One self-test case asserting the old
  CR-02 behaviour was changed to expect a clean record, as CR-02 requires.

## Round 2 inputs

- FIX 0: no item was declined, so there is no round-2 fix plan (D86-02). All 12 R85-C1 items are ACCEPTED in section C,
  each citing its R86-NN ruling.
- PLACEMENT LEFT-OUT: 86-05's `EXTRA_IDS` holds the six R85-E3 fixes only; the ENDCHK successor prints `EXTRA 6`.
- Carried review items: 86-REVIEW-SIT.md IN-01..IN-06.

## Deviations

- The repository copy of the record was written by a venv Python `write_bytes` copy of the scratch bytes, not by the
  Write tool, so the copy is byte-exact; `cmp` confirms COPY_EQUAL.
- The preamble says "no delegated helper" instead of "no subagent", so that it holds no word of the SIT86 BANNED list
  (86-02 Task 1 asked for both).
