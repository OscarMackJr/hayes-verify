---
phase: 83-end-suite-disposition-closure
plan: 10
requirements: [CLEND-02]
---

# Phase 83 Plan 10: the v7.1 disposition table and END check Summary

CLEND-01 and CLEND-02 are ready for verification. They are ticked by hand by the orchestrator after it, never by this plan.

## Commits

- C83-X 04ae4eb0322c9b074d905e933868e7edcb12ed71: `.planning/v7.1-END-DISPOSITION-CHECK.py.txt` (ENDCHK), sha256 e142d17707c34c0115145d7aa1a7b00094d4ceab7fe7b431a6e0f1831d567196.
- C83-T 3cffbdfa5ca0e872125b2929cd9165b86304e6fe: `.planning/v7.1-DISPOSITION.md` (TABLE), sha256 be3f4d190f784f97afa040be514cb7c3ba75e3e6f2f387c2c1022fb69437a99c. HEAD name-status is exactly `A .planning/v7.1-DISPOSITION.md`.

## Task 1 record

- Task 1 was done by a resumed executor after the first executor stopped at Step 0 on a misread context warning.
- Task 1's RED was a one-line in-file stub that disabled the table rules before they were complete. It was run once and then removed before C83-X. The 21 failing case names are in `$SP/83-10-red.txt`.
- Self-test last line: `SELF-TEST 23/23`. Rehearse last line: `REHEARSE_OK` (G 0, F 1 END.test_not_passed, S 1 END.selection_not_verbatim).

## Task 2 results

- Check over TABLE (`$SP/83-10-check.txt`, EXIT=0): `ROWS 65`, `EXTRA 37`, `PROBLEMS 0`. The re-run after the commit also gives EXIT=0 and `PROBLEMS 0`.
- Per-type counts, section A: FIXED 31, ACCEPTED 33, CLOSED 1. Section B: FIXED 14, ACCEPTED 23.
- `CR 0 NONASCII 0`. `GOV_DIFF=0` (CHECK80, CLAUDE.md and .gitignore unchanged).
- OA-SUITE: FIXED by R83-T01, commit C83-R, the 34 CLD5/CLDRV/CLRS tests from PREREG `expected_pass` (the parametrised one as its function name).
- SHARD3-RESHARD: ACCEPTED by R83-T02, citing R80-39 with `Close (Recommended)`, commit 1f7073b217 (the commit the other 32 R80 ACCEPTED rows cite).
- Key sweep: EXIT=0, `1 passed in 1.73s`.
- Porcelain 266 (N0) before this SUMMARY write.

## Deviations

- The first generator run gave `PROBLEMS 10`, all `END.selection_not_verbatim`. The cause was that FIXED rows citing a FIX ruling (R83-01/02/03/13..17/23/25) had a null selection in `83-08-rows.json`, so the generator wrote `-`. The generator was fixed to copy the selection from the cited ruling file by code. ENDCHK was not edited. The table was never committed before the fix.

## Agent picks (not a ruling)

- Table layout: a title line, a provenance paragraph, then the two sections. Header separator row `|---|---|---|---|---|---|`.
- Row order: section A in the 83-08 rows order (section 3 order), section B in packet order.
- SHARD3-RESHARD commit cell: 1f7073b217, the commit the other R80 ACCEPTED rows cite.
