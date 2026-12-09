---
phase: 80-disposition-sitting-record-only-retirement
plan: 01
subsystem: planning-governance
tags: [v7.1, sitting-packet, record-only-debt, read-only-check, CLREC-01, CLDISP-01]
requirements: [CLREC-01, CLDISP-01, CLDISP-02]
dependency_graph:
  requires: [79 baseline (79-BASELINE-FINDINGS.md, 79-RUN-RECORD.md, 79-WREG-BASELINE.txt), RESEARCH.md v7.1 § 3/§ 4]
  provides: [80-SITTING-PACKET.md, DEBTCHECK, SITCHECK]
  affects: [80-02 sitting (orchestrator), 80-03 records]
tech-stack:
  added: []
  patterns: [.py.txt read-only check with in-memory --self-test (CHECK79 pattern), answered-form rehearsal in memory]
key-files:
  created:
    - .planning/phases/80-disposition-sitting-record-only-retirement/80-SITTING-PACKET.md
    - .planning/v7.1-RECORD-DEBT-CHECK.py.txt
    - .planning/v7.1-DISPOSITION-CHECK.py.txt
  modified: []
decisions:
  - "$SP = C:/temp/v71-p80 -- agent pick (not a ruling)"
  - "P80 order as the plan's 40-entry table -- agent pick (not a ruling)"
  - "the 19 (proposed) test names -- agent pick (not a ruling)"
  - "P80-40 Recommended = Phase 81 last verify -- agent pick (not a ruling)"
metrics:
  started: 2026-12-09T21:27:41Z
  completed: 2026-12-09T21:40:00Z
  tasks: 3
  files: 3
---

# Phase 80 Plan 01: Sitting packet and the two read-only checks -- Summary

Agent-written 40-entry sitting packet (32 CLDISP-01 rows + 8 extra asks, each re-measured at HEAD) committed
alone with DEBTCHECK (CLREC-01 extents, 45 figures equal to the pre-registered values) and SITCHECK (packet and
sitting-record check, rehearsed over answered forms A/B/C with the pre-registered ROUTES 4/35/19), before any
sitting question. This plan rules on nothing; every "(Recommended)" is the agent's recommendation only.

## Identity

- PLAN_BASE = P0 = `83068575da08089083decaa9a201c4bb65d46e75` (`P0_OK`); plan sha256
  `9bc098f14f88744eb86fba97dffa26b598ff5fb3b6187d19d1b05a4902cf4a38` (equals the dispatch value).
- N0 = 266 (porcelain count at Step 0 and again after C80-K).
- **C80-K = `b2b2398a91ca789998b0a528f133b1870ca31634`** -- the only commit of this plan; exactly three `A` lines.
- sha256 of the committed files (raw bytes):
  - `80-SITTING-PACKET.md` `3c9c7e009c4d14f0f86fdbad31e045804887dba0c8a14479591d50b9919971ca`
  - `.planning/v7.1-RECORD-DEBT-CHECK.py.txt` `ebd9e47438c4b672ca9eb74f8ec275e639be41d1706e724e7396ae5f5c2dff67`
  - `.planning/v7.1-DISPOSITION-CHECK.py.txt` `f2327d9458d59bed4cd027079057438d08137aa6a1efff0f8eb09b100ca5b983`

## Verify figures

**Task 1 (DEBTCHECK)**
- `P0_OK` count 1; measure `EXIT=0`, last line `FIGURES 45`, `MEASURE_EQUAL` (diff against the hand-written
  `$SP/80-01-expected-figures.txt` empty).
- Self-test `EXIT=0`, `SELF-TEST 16/16`, `^FAIL` count 0 (2 controls, 8 sub-id plants, the no-selection-copy plant,
  4 bucket cases, the interpreter guard across 3 modes).
- `LONG 0 TAB 0 CR 0`; `PHASES_DIFF=0`.
- Draft debt record at `C:/temp/v71-p80/80-DEBT-RECORD-DRAFT.md` (outside the repository).

**Task 2 (re-measure and packet)**
- Entry headings 40; option lines 80; RECOMMENDED lines 40; ROUTE lines 39; PIN lines 2; marker line 1;
  `## R80-` count 0; `ROUTE ... 83` 0; `Decline -> Phase 83` 0.
- Four finding nodes (one background process): `EXIT=1`, `4 failed in 1.97s`.
- Re-measure (`$SP/80-01-remeasure.txt`): `MISSING` count 0; every cited file of P80-01..38 and P80-40 `DIFF 0`;
  AUD70-3 `WREG PASSED 718 OTHER 0`.
- Collisions: `HITS 0` 21, `NAME` 21, `NAMES 21`, `DUPLICATES 0`.
- **MOVED count 1** (expected 0; not a STOP under the plan, listed here):
  - **P80-39 R72-E23** -- `tests/suite_shards.json` `DIFF 1`: changed at 56115cdeb7 (C79-M), shard-3 `seconds`
    3074.73 -> 3584.91 (the Phase 79 measurement). RESEARCH.md § 3 F cited the pre-Phase-79 value. The plan's
    Fixed values note covered only the 32 rows ("no file a row ... cites for the 32 rows is that file"); this is
    an extra ask. The packet entry is flagged `STATUS AT HEAD: MOVED` and its evidence uses the measured
    3584.91 s, which is also the figure in D80-06's Close option.

**Task 3 (SITCHECK, rehearsal, commit, sweep)**
- check-packet `EXIT=0`, `PACKET 40 ROWS 32`, `PROBLEMS 0`; questions `QUESTIONS 40`, `CALL` count 10.
- SITCHECK self-test `EXIT=0`, `SELF-TEST 23/23`, `^FAIL` count 0 (3 forms, the follow-up case, the banned-word
  free-text case, 15 sub-id plants plus a second S.oasynth plant and a packet control, the interpreter guard
  across 5 modes).
- Rehearsal `EXIT=0`, exactly:
  `FORM A ROWS 32 ASKS 8 ROUTES 4 BYPHASE 81 0 82 4 82.1 0 PROBLEMS 0`,
  `FORM B ROWS 32 ASKS 8 ROUTES 35 BYPHASE 81 9 82 25 82.1 1 PROBLEMS 0`,
  `FORM C ROWS 32 ASKS 8 ROUTES 19 BYPHASE 81 5 82 14 82.1 0 PROBLEMS 0`, `DEBT A PROBLEMS 0`, `DEBT B PROBLEMS 0`.
- SITCHECK `LONG 0 TAB 0 CR 0`; HEAD name-status three `A` lines; `.py$` count 0; porcelain 266 = N0;
  rule 9: `EXIT=0` and conftest count 0; `PHASES_DIFF=0`.
- Credential sweep: see § Credential sweep.

## Credential sweep

`tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository`, run once in
the background after C80-K (process check 0 before launch): `EXIT=0`, `1 passed in 51.46s`. After it, the process
check printed 0 and the porcelain count was 267 = N0 + 1 (this uncommitted SUMMARY).

## Agent picks (not rulings)

- `$SP` = `C:/temp/v71-p80` -- agent pick (not a ruling).
- The P80 order (the plan's table order) -- agent pick (not a ruling).
- The 19 (proposed) test names -- agent pick (not a ruling); none collides.
- The P80-40 recommendation (Phase 81 last verify) -- agent pick (not a ruling).
- Every "(Recommended)" mark and its one-line reason -- the agent's recommendation (D80-03), never a ruling.
- `DUPLICATES 0` was counted from the table's name-to-row mapping (only the correction-record test is shared,
  by the 11 R80-P1 rows); the 21 `HITS` figures came from `git grep -c "def <name>(" -- tests`.

## Deviations from Plan

None in behaviour. Notes:
- The re-measure script's first pass reported 5 `MISSING` lines caused by over-strict identifier strings in the
  scratch script (e.g. `REPOSITORY_ROOT = ...` where the line reads `REPOSITORY_ROOT: Final[Path] = ...`; the
  78-VERIFICATION disclosures are numbered items, not "Disclosure N" headings). The identifiers were corrected in
  the scratch script only and the pass re-run: 0 MISSING. No repository file was involved.
- One MOVED entry (P80-39), above.

## Known Stubs

None. The debt record draft's `**State:**` placeholders live only in `$SP` and are set by 80-03 from the rulings.

## Files outside the repository (`C:/temp/v71-p80`)

`80-01-start.txt`, `80-01-measure.txt(.exit)`, `80-01-expected-figures.txt`, `80-01-debt-selftest.txt(.exit)`,
`80-DEBT-RECORD-DRAFT.md`, `80-01-remeasure.py`, `80-01-remeasure.txt`, `80-01-collisions.txt`,
`80-01-findings.txt(.exit)`, `80-01-check-packet.txt(.exit)`, `80-01-questions.txt(.exit)`,
`80-01-sit-selftest.txt(.exit)`, `80-01-rehearse.py`, `80-01-rehearsal.txt(.exit)`, `80-01-commit-msg.txt`,
`80-01-keysweep.txt`, `80-01-keysweep.exit`.

## Self-Check

## Self-Check: PASSED

- FOUND: the three committed files and `C:/temp/v71-p80/80-DEBT-RECORD-DRAFT.md`.
- FOUND: commit `b2b2398a91` (C80-K).
