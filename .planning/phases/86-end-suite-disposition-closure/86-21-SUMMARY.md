---
phase: 86-end-suite-disposition-closure
plan: 21
subsystem: planning-records
tags: [CDEND-03, CDEND-02, D86-03, D86-08, D86-09, D86-10, R86-P2-01, disposition-table, round-2]
requires: [86-20]
provides:
  - ".planning/v7.2-DISPOSITION.md: the v7.2 disposition table (sections A-D judged by END72, ROWS 62 EXTRA 6 PROBLEMS 0) with the uncounted section E of carried review findings"
affects: [phase 86 verification; CDEND-03 tick by the orchestrator]
tech-stack:
  added: []
  patterns: [table sections A-D written by END72's own render; section E proved by a scratch check with in-memory negative controls]
key-files:
  created:
    - .planning/v7.2-DISPOSITION.md
    - .planning/phases/86-end-suite-disposition-closure/86-21-SUMMARY.md
  modified: []
key-decisions:
  - "ACCEPTED row commits are the commit that added the ruling file: 93e438c85c (84-SITTING-RULINGS.md), 25d5251c83 (86-SITTING-RULINGS.md) (agent pick (not a ruling))"
  - "Section E id prefixes CR86- / CR86S- and the E2 inclusions follow the plan's pre-registered list (agent pick (not a ruling), planner's)"
  - "SHARD3-CEILING commits written as 10-character abbreviations 3186ef00ca (FROZEN_R), 1f9bb9e0db (C86-M) (agent pick (not a ruling))"
requirements-completed: []
requirements-contributed: [CDEND-02, CDEND-03]
duration: 45min
completed: 2026-12-15
---

# Phase 86 Plan 21: v7.2 disposition table Summary

The v7.2 disposition table, `.planning/v7.2-DISPOSITION.md`, is committed alone as C86-T
`7ba5036991e813322645094d05cedfc0cd88853a` (sha256 `95997b1a7baeb2934b4eb5a83d08d63ee1450408ca29a03bc15b56b3a18f8d56`).
The frozen END72 judges it `ROWS 62`, `EXTRA 6`, `PROBLEMS 0`, with 56 NODEPASS lines. Its uncounted section E lists 43
carried findings, and the section-E check prints `ECHECK_OK`. CDEND-03 is contributed here. The orchestrator ticks it
after phase verification; this plan does not.

## Step 0 (`C:/temp/v72-p86/86-21-start.txt`)

PLAN_BASE dbeca1ed4a, N0 266, PLAN_SHA 849067fe...a52a63b, PINS SAME, FROZEN 0, PROC 0, C86R 2d751be9e0, NODES_HEAD 1,
NOTABLE 1, PASS2 yes, QR2A_LINE 1, QR2A 1f9bb9e0db9a42e376ac6201a4e0e438fe20deb9, CEIL_LINE 1, CEIL confirm,
C86M_ANC 1, `STEP0 OK`.

## Derivation (Task 1, `$SP/86-21-rows.txt`)

```
A 32 FIXED 17 ACCEPTED 15
B 18
C 12 ACCEPTED 12
D 6
SEL_VERBATIM 27/27
SUBJECT_OK 27/27
COMMITS_RESOLVE
CHECK_TOUCH
NODES_PASSED 56
CEILING_ROW confirm 3186ef00ca, 1f9bb9e0db
ROWS_OK
REVIEW_IDS 56
IN_E 29
CLOSED 27
UNACCOUNTED 0
E_LIST 43
EXIT=0
```

E_LIST 43 is the pre-registered 40 plus the orchestrator's three E3 ids, R2C-I-a, R2C-I-b and R2C-I-d. Their ids and
route cells are the orchestrator's agent pick (not a ruling). `$SP/86-21-closed.tsv` cites a route or gap ruling and a
later review's closure line for each of the 27 closed headings. For four 86-REVIEW-SIT.md items (CR-01, CR-02, WR-01,
WR-02) there is no ruling: they were fixed in SIT86 at 53d05ba9d8 "no ruling needed", per 86-02-SUMMARY.md:73. WR-03
cites the 86-02 route selection "Ask as written (Recommended)" at 86-02-SUMMARY.md:70. Listing those five as closed
items is an agent pick (not a ruling). The plan expected 27 closed, and that count holds.

## END72 `--check` (Task 2)

Before the commit (`$SP/86-21-end72.txt`) and after it (`$SP/86-21-end72-post.txt`), each run gave EXIT=0 and:

```
ROWS 62
EXTRA 6
PROBLEMS 0
```

NODEPASS count 56, and 56 lines end in ` PASSED`. That equals the ledger's 56 TEST nodes (A 23, B 21, D 12).

## Section-E check (`$SP/86-21-echeck.py`, created by Task 2)

```
E_IDS 43
E_MISSING 0
E_EXTRA 0
E_SOURCE 0
E_RULING 0
E_CELL 0
E_HEADING 0
UNACCOUNTED 0
ECHECK_OK
NEG_MISSING_FIRES
NEG_HEADING_FIRES
NEG_CELL_FIRES
NEG_RULING_FIRES
EXIT=0
```

The negative controls ran in memory only. NEG_RULING_FIRES was run only after asserting that no `## R86-ZZ-99` heading
exists in any committed `86-*RULINGS.md` (`ZZ99_ABSENT`).

## D86-03 notes as written

1. CR84G2-WR-03 cites its committed plant (85-08 RED f4e1b050c0, fix d07c465c69); its mutant-kill evidence is the
   scratch `C:/temp/v72-p85/85-08-mutant.py` only.
2. The `tests/suite_estimates.json` precheck row: the estimates cut removed it, with every timed file's entry, at
   FROZEN_R; C86-M restored the FROZEN1 bytes (R86-P2-Q2A), so the row again reads 26 passed; the file now holds 36;
   disclosed in 86-RUN-RECORD.md; the end suite does not depend on it

## Rulings applied (not agent picks)

- SHARD3-CEILING's commits are FROZEN_R 3186ef00ca and C86-M 1f9bb9e0db. Its FIXED evidence is the A1 confirmation,
  restated in `## Notes (R86-P2-03)` (R86-P2-03 "A1 confirm run (Recommended)"; R86-P2-Q2A "A1: measured manifest
  (Recommended)").
- R2P-01 is carried in section E under R86-P2-05 "Carry, disclose (Recommended)".
- Section E's shape follows R86-P2-01 "Notes section (Recommended)". The table puts `## Notes (D86-03)` and
  `## Notes (R86-P2-03)` after section D and before section E, as the plan specifies.

## Disclosure (carried, not ruled)

From `PH/86-R2C-RULINGS.md` § Not ruled, checker info I-a: after a D86-06 touched-shards pass 2, the run record's lines
read `not applied (no pass 2)`, and SHARD3-CEILING's commits leave out FROZEN2. It is listed in section E as R2C-I-a.

## Gates (Task 3)

```
86-21-gate-check86-selftest.exit EXIT=0 SELF-TEST 151/151
86-21-gate-end72-rehearse.exit EXIT=0 REHEARSE_OK
86-21-gate-end72-selftest.exit EXIT=0 SELF-TEST 106/106
86-21-gate-frozen.exit EXIT=0 FROZEN=0
86-21-gate-pins.exit EXIT=0 PINS_SAME
86-21-gate-sit86-selftest.exit EXIT=0 SELF-TEST 80/80
86-21-gate-sit86-tally.exit EXIT=0 TALLY FIX 0 ACCEPT 12 PLACEMENT LEFT-OUT
```

Key sweep `EXIT=0`, `1 passed in 3.00s` (process check 0 first).

## Deviations from Plan

- The Step 0 values were written by a scratch script, `$SP/86-21-step0.py`. The pre-registered section E list is in a
  shared scratch module, `$SP/86-21-elist.py`, which the rows, table and echeck scripts all read. Both are scratch-only.
- Neither END72 nor CHECK86 was edited, and no row was shaped to pass.

## Self-Check: PASSED

The table and this SUMMARY exist, and C86-T 7ba5036991 resolves.

## Correction (R86-R7-V02, 2026-12-15)

Appended after review 86-REVIEW-R7.md R7-WR-01; the text above is not edited. The first bullet of "Rulings applied
(not agent picks)" overstates its rulings. R86-P2-03 rules SHARD3-CEILING's FIXED evidence (the A1 confirmation) and
R86-P2-Q2A rules how the manifest closes. No ruling names the row's Commit(s) cell: writing it as FROZEN_R 3186ef00ca
and C86-M 1f9bb9e0db is an agent pick, as this SUMMARY's frontmatter already says.
