---
phase: 75-disclosure-semantics-gate
plan: 04
subsystem: demo5-semantics-gate
tags: [D5SEM-02, checkpoint, ruling-binding, closure]
requires: [75-01, 75-02, 75-03]
provides:
  - COMMITTED_SITTINGS binding of sitting 1 into tests/test_demo5_semantics_checkpoint.py
  - closure test that every draft row and exclusion is ruled in the committed sittings
  - 75-PHASE-RECORD.md naming the ruled table for Phase 76 (D5SEM-03)
affects: [76]
key-files:
  created:
    - .planning/phases/75-disclosure-semantics-gate/75-PHASE-RECORD.md
  modified:
    - tests/test_demo5_semantics_checkpoint.py
decisions:
  - Only one sitting was needed; sitting 1 adopted C1-C9, BULK and EXCL, so no redraft was made
  - Run B leaves out tests/test_v67_outcome_record.py under the developer's ruling R75-01b
metrics:
  completed: 2026-12-06
  tasks: 2 of 3 executed here (Task 1 held by the orchestrator)
---

# Phase 75 Plan 04: Semantics checkpoint bound and closed Summary

Sitting 1 is bound into the tests, and a closure test, with in-memory checks that show it can fail,
proves that all 68 rows (R001-R068) and all 8 exclusions (X01-X08) of draft_version 1 at
`697db716708f` are ruled in a committed developer sitting. No renderer, report or schema code was
committed in Phase 75.

## Task 1: the sitting (orchestrator only)

The orchestrator held Task 1 itself in the main session. This executor asked nothing, relayed
nothing and edited no record. The record is
`.planning/phases/75-disclosure-semantics-gate/75-CHECKPOINT-SEMANTICS-S1.md`, committed alone at
`2e09c94b37`. Its line reads `**Unruled after this sitting:** none`. Before binding, I measured
`record_problems` over its HEAD blob, which gave `[]` (re-asserted by the well-formed test).

## Commits

| Task | Commit | Subject | Files |
|------|--------|---------|-------|
| 2 | `4070ad5ef9ac5b8ae880753fa2cb0570637c42d4` | test(75-04): bind semantics sitting 1 (D5SEM-02) | M tests/test_demo5_semantics_checkpoint.py |
| 3 | `c66763ec5130b8d79d19134a652819b4146bea15` | test(75-04): every semantics row is ruled in the committed sittings (D5SEM-02, D75-12) | M tests/test_demo5_semantics_checkpoint.py |
| 3 | `d38cdaa9ab6797bc837b17b047432a466aadf5ea` | docs(75): phase record | A 75-PHASE-RECORD.md |
| 3 | (this commit) | docs(75-04): summary | A 75-04-SUMMARY.md |

## Task 2: bind and measure

- `COMMITTED_SITTINGS = (PHASE_REL + "/75-CHECKPOINT-SEMANTICS-S1.md",)`, and
  `committed_sitting_texts()` reads each record as a HEAD blob through `v6_closing_packet.blob_at`,
  decoded as UTF-8.
- `test_the_committed_semantics_sittings_are_well_formed`: `record_problems == []` for each record,
  and `sitting_problems == []` over all of them.
- Verify: `exit=0`, `44 passed in 3.53s`; `UNRULED 0 []` (68 rows ruled); `porc=266`.
- Redraft: none. No cluster was in `amendment requested (unconfirmed)`.

## Task 3: closure

- `test_every_draft_row_is_ruled_in_the_committed_sittings`: `ruled_rows(...)[1] == []`, and the
  ruled ids equal every row id of the final draft.
- `test_the_closure_check_is_load_bearing`. Each leg runs in memory only:
  - Dropping the last (and only) record leaves every row and exclusion id unruled.
  - Changing row R001's proposed_category leaves exactly that row unruled.
  - Replacing the EXCL selection with `Leave unruled` (status from `derive_status`) leaves exactly
    X01-X08 unruled.
  - Restoring the original records gives `[]` again.
- Runs:
  - Run A: `A 0 109 passed in 22.72s`.
  - Run B: `B 0 135 passed in 65.94s (0:01:05)`.
- Checks:
  - def grep: `3`.
  - `frozen_exit=0`.
  - demo5 module count: `0`; `docs/demo5` does not exist.
  - `interp_exit=0`.
  - Phase-record marker grep: `0`.
  - `porc=266` after every commit.

## Sittings and redrafts

Only one sitting was needed. It adopted every cluster: C1-C9 ("Adopt as drafted"), BULK ("Adopt
the uncontested rows as drafted") and EXCL ("Adopt the exclusions as drafted"). None had notes, and
not_asked was empty. No redraft was committed, so the final draft is draft_version 1 at
`697db716708f84ed510ffe1a2c0df02198515cfa`.

## Agent picks

- The three-sitting cap of this plan. agent pick (not a ruling).
- A draft redraft would be committed alone before the next sitting. agent pick (not a ruling). It
  was not exercised.
- A cluster answered only with "Leave unruled" would be re-asked unchanged unless the developer's
  words asked for a change. agent pick (not a ruling). It was not exercised.
- Executor-level choices, all agent picks (not rulings):
  - the helper name `committed_sitting_texts`;
  - using R001 as the in-memory changed row;
  - the " (changed)" suffix as the change applied.

## Deviations from Plan

**1. Run B leaves out tests/test_v67_outcome_record.py (R75-01b).**
- The developer's ruling R75-01b, asked by the orchestrator on 2026-12-06, selected "Drop it from
  verify sets".
- Run B was therefore run over four files instead of five. T-75-31 stays covered by Run A's
  `test_the_v67_records_are_byte_unchanged` (which byte-checks 74-OUTCOME.md) and by the two
  consumption sweeps in Run B.
- Before Run B, I grepped its four files for `v67-run`, `V67_STORE` and `store_root`. Only
  `tests/test_v67_consumption_record.py` matched, on `store_root`, which it builds through
  `_case(tmp_path)`. No file reads the v6.7 run store, so no further file was left out.

**2. [Rule 3 - Blocking] A heredoc lost a `\n` escape on the first closure append.**
- The module failed to parse.
- I restored the file by hand from `.before.bytes` with write_bytes, then appended the fragment
  written with the Write tool.
- The fix happened before the commit and is not visible in history.

The bind block was hand-laid to ruff format's layout (the file was format-clean before it). There
were no other deviations.

## Known Stubs

None.

## Self-Check: PASSED

- 75-PHASE-RECORD.md exists, committed in `d38cdaa9ab`.
- Commits `4070ad5ef9`, `c66763ec51` and `d38cdaa9ab` exist on HEAD's history.
