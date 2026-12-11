---
phase: 83-end-suite-disposition-closure
plan: 01
subsystem: planning / disposition sitting
tags: [sitting-packet, read-only-check, D83-01, D83-02, D83-06, D83-07]
requirements: [CLEND-02]  # contributes; not complete (freezes the section B id list only)
requires: []
provides:
  - 83-SITTING-PACKET.md (33 entries P83-01..33, frozen 37-line section B id list)
  - 83-SITTING-CHECK.py.txt (SIT83: --check-packet, --questions, --check-record, --tally, --self-test)
affects: [83-02 sitting, round-2 END-DISPOSITION check]
key-files:
  created:
    - .planning/phases/83-end-suite-disposition-closure/83-SITTING-PACKET.md
    - .planning/phases/83-end-suite-disposition-closure/83-SITTING-CHECK.py.txt
decisions: []
metrics:
  completed: 2026-12-11
---

# Phase 83 Plan 01: Sitting packet and read-only sitting check Summary

The 33 sitting items were re-derived from their sources and measured at HEAD. Two findings were reproduced by probe.
The agent-written packet (33 entries plus the frozen 37-id section B list) and the stdlib-only SIT83 check were then
committed together, alone, as C83-K, before any question is asked. This plan rules on nothing and ticks no
requirement.

## Commit

- PLAN_BASE f8539d984b6bb4b8f83d61ca57c44d1dd3c874ae (P0_OK); plan sha256 31fafb6d86a6615713e8ec97c5bcd8826e76e9fee11d83d326e4f81006874305
- N0 266; SRC_DIFF=0
- C83K fcf2da3ac234a877843850c8403266fcbe5229d3. `git show --name-status --format= HEAD` shows exactly two `A` lines (the packet and the check); `.py$` count 0
- sha256: 83-SITTING-PACKET.md b80a9ddf114e89affce43d1d6014ce27e2cd36f076a4f2cfb26eb0d6665aff90; 83-SITTING-CHECK.py.txt 88db3ba59ce8e8a5eb189e95c0390658ad2ff8219df3e58f840e11c8907ab6cb
- N_AFTER 266, measured after C83-K and before this SUMMARY was written. Baseline checks: `git diff --quiet -- pyproject.toml src schemas contracts .gitignore` EXIT=0; conftest/`__init__` count 0

## Verify figures

Task 1 (scratch `C:/temp/v71-p83`):
- SRC 81-REVIEW 12, SRC 82-REVIEW 10, SRC 82-REVIEW-K 2, SRC 82-REVIEW-GAPS 6, IDS 33; IDS_EQUAL. R82-E3 covers CR82G-WR-01 only, R82-E4 covers CR82G-IN-01..05 only, and the R82-E2 Effect names K-1 and K-2.
- ITEM lines 33, MISSING 0. Every anchor line and status matches the pre-registered table: UNCHANGED 23, CHANGED 10 (P83-13, 14, 15, 16, 18, 19, 21, 22, 23, 31).
- EXTRA: PARTIAL_IN_TESTS 0, SHARD1_COLLECTED 311, DRIVER_DEFS 9, ALLOWLIST_IN_DRIVER_FILE 0.
- Probe EXIT=0: `PROBE CR82G-WR-01 PLAIN 1`, `VERBATIM 0`, `UNC 0`, `PROBE CR81-WR-01 LOADS_DEEP RecursionError`, and `PROBE HAYES_VERIFY_FILE C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`.
- Collisions: 33 `HITS 0`; NAMES 33; DUPLICATES 0; PINFILE HITS 0 on 11/11 files; EXISTS 0 count 0. Porcelain count 266.

Task 2:
- Headings 33. OPTION lines 66: 10 open `Fix in Phase 83 (Recommended)` and 23 open `Accept (Recommended)`.
- FIX lines 33, RECOMMENDED lines 33, BID lines 37, marker line 1.
- `## R83-`/Selection count 0; MOVED 0; banned words in option lines 0.
- The P83-25 EVIDENCE line names `localhost` (count 1) and `\\?\` (count 1). No line holds a CR.

Task 3:
- `--check-packet`: EXIT=0, `PACKET 33 BIDS 37 REC FIX 10 ACCEPT 23`, `PROBLEMS 0`.
- `--questions`: EXIT=0, 9 CALL lines, `QUESTIONS 33`.
- `--self-test`: EXIT=0, `SELF-TEST 25/25`, `^FAIL` count 0. The 25 cases are: packet clean; forms A, B, C, D, P; form P giving only S.unruled; 15 plants covering all 13 sub-ids (S.packet_shape has 3); the --tally refusal over P; --tally over A (`TALLY FIX 10 ACCEPT 23`); and the interpreter guard across all 5 modes.
- Rehearsal EXIT=0:
  - `FORM A ITEMS 33 FIX 10 ACCEPT 23 SECTIONS 33 UNRULED 0 PROBLEMS 0`
  - `FORM B ITEMS 33 FIX 23 ACCEPT 10 SECTIONS 33 UNRULED 0 PROBLEMS 0`
  - `FORM C ITEMS 33 FIX 20 ACCEPT 13 SECTIONS 33 UNRULED 0 PROBLEMS 0`
  - `FORM D ITEMS 33 FIX 10 ACCEPT 23 SECTIONS 34 UNRULED 0 PROBLEMS 0`
  - `FORM P ITEMS 4 FIX 3 ACCEPT 1 SECTIONS 4 UNRULED 29 PROBLEMS 29` (sub-ids only `S.unruled`)
- `LONG 0 TAB 0 CR 0`.
- Key sweep (background, no basetemp): `EXIT=0`, `1 passed in 7.85s`. GOV_FILES_DIFF=0.

## RED evidence

`$SP/83-01-red.txt`: `--self-test` exited 1 with `SELF-TEST 8/25`. `record_problems` and `tally_lines` were stubs
that returned empty results. The 17 failing cases were all named failures, with no crash: form A, B, C, D, P; form P:
only S.unruled; S.unruled, S.section_id, S.selection_count, S.not_offered, S.agent_marker, S.relay, S.counts,
S.options_drift, S.bytes; --tally refuses over form P; --tally over form A. The record logic was then completed, and
the self-test reached 25/25.

## Agent picks (each an agent pick, not a ruling)

- `$SP` = `C:/temp/v71-p83`: agent pick (not a ruling).
- The P83 order (P83-01..33 as in the plan's table): agent pick (not a ruling).
- The id `CHECKER-W-1`: agent pick (not a ruling).
- The 33 recommendations (FIX on P83-01, 02, 03, 13, 14, 15, 16, 17, 23, 25; ACCEPT on the other 23): agent pick (not a ruling).
- The 33 (proposed) Fix test names: agent pick (not a ruling).

## Deviations from Plan

- After the RED run, the form cases of the self-test were tightened. At RED they compared the six figures as a
  sorted list. They now compare them as one ordered string, so a swap of FIX and ACCEPT cannot pass. Only test
  strength changed; no figure changed.
- At one point Git Bash crashed at start-up (exit 5, add_item), so nothing ran. The process-count check was
  relaunched and printed 0.
- Otherwise the plan was executed as written. There was no runtime denial and no STOP.

## Known Stubs

None. The RED-phase stubs were replaced before C83-K.

## Self-Check: PASSED

The packet and check are both in C83K fcf2da3ac2. Every scratch file is in `C:/temp/v71-p83`. This SUMMARY is
uncommitted; the orchestrator commits it.
