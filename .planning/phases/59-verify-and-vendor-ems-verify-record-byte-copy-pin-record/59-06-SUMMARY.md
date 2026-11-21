---
phase: 59-verify-and-vendor-ems-verify-record-byte-copy-pin-record
plan: 06
subsystem: records
tags: [regression-phase-end, pytest-run, evidence, EREG-01, SC4, SC5, Q11]
provides: ["59-EREG-COMPARE.py.txt (EV59-K)", "59-EREG-PHASE-END-RUN.txt + 59-EREG-RESULT.md (EV59-E)", "59-EREG-RULINGS.md (EV59-Q)"]
affects: [60, 61]
key-files: {created: [59-EREG-COMPARE.py.txt, 59-EREG-PHASE-END-RUN.txt, 59-EREG-RESULT.md, 59-EREG-RULINGS.md, 59-06-SUMMARY.md], modified: []}
key-decisions: ["no finding, so no question was asked"]
requirements-completed: []
duration: 25min
completed: 2026-11-21
---

Dispatch rule: .planning/v6.4-DISPATCH-RULE.md (orchestrator-run; no executor dispatched)

# Phase 59 Plan 06: EREG-01 phase-end comparison Summary

**Runs A, B and C each ran once at EV59-K, in the background, unpiped and alone, and all exited 0. The committed
comparison against the baseline printed `CHANGES 0` for runs A and B, and run C (the two new v6.4 test files) passed
33 of 33. SC4 holds with the one ruled R59-01 exception, and the dispatch check prints `PROBLEMS 0`. There is no
finding, so no question was asked.** EREG-01 is verified in Phase 61, so `requirements-completed` is empty.

## Figures

- **PLAN_BASE:** `1cf86c06800f8139893cf53fdce6255c638c3603`.
- **EV59-K (the comparison, alone):** `8afa7803ffee2b24274079d688491d584d455123`. It is the run commit for all three
  runs. Its `--self-test` printed `SELF-TEST 6/6`, and the baseline compared with itself gave `CHANGES 0`.
- **EV59-E (transcript and result):** `31f0771a676c9163d6d424363d5151b072819868`.
- **EV59-Q (rulings record):** `68c894454323c72d4d19424a22ad42d1c6e0c507`, which reads "No outcome change against the
  baseline; no question was asked."
- **Run A** (the ten EREG-01 files):
  - Window (UTC): `2026-11-21T01:47:17Z` to `2026-11-21T01:57:53Z`.
  - `PYTEST_EXIT=0`; final line `1089 passed in 635.30s (0:10:35)`.
  - Kernel-Power 506/507: `2026-11-21T01:57:02Z Id=507 | 2026-11-21T01:48:07Z Id=506`. A Modern Standby entry and
    exit fell inside the window. They are recorded as measured; every node passed and the node set equals the baseline.
- **Run B** (the watchlist; an agent choice, not a ruling):
  - Window (UTC): `2026-11-21T01:58:18Z` to `2026-11-21T02:02:58Z`.
  - `PYTEST_EXIT=0`; final line `348 passed in 279.89s (0:04:39)`.
  - Kernel-Power: `none`.
- **Run C** (`tests/test_ems_v2_verify_record.py` and `tests/test_ems_v2_pin_copy.py`):
  - Window (UTC): `2026-11-21T02:03:13Z` to `2026-11-21T02:03:20Z`.
  - `PYTEST_EXIT=0`; final line `33 passed in 6.77s`.
  - Kernel-Power: `none`.
- **Comparison**, verbatim:

  ```
  UNCOMPARED C PASSED=33
  RUNS A B
  CHANGES 0
  ```
- **SC4**, verbatim:
  - The MDRT diff since `2237ab9d23` prints `M	tests/suite_shards.json`, the R59-01 exception.
  - The added paths are:

    ```
    docs/ems_v2/EMS_2_0_3_PIN_RECORD.md
    docs/ems_v2/ems_v2_applicability_authority_2_0_3.json
    docs/ems_v2/ems_v2_applicability_authority_2_0_3.json.git-blob
    tests/test_ems_v2_pin_copy.py
    tests/test_ems_v2_verify_record.py
    ```
- **Dispatch check at HEAD (EV59-K)**, verbatim: `PLANS 6`, then `PROBLEMS 0`. It was re-run inside the Task 3 verify at
  EV59-E, again `PROBLEMS 0`.
- **Task verifies:** `TASK1_OK`, `TASK2_OK`, `TASK3_OK`, `TASK4_OK`.

## Findings and rulings

None. With no FINDING line in `59-EREG-RESULT.md`, Task 4 asked no question and wrote the rulings record.

## Deviation

**The plan-start snapshot was taken late.** The orchestrator took it after writing `59-EREG-COMPARE.py.txt`, so the
snapshot held that file as untracked.

- It was retaken immediately after EV59-K and before any run.
- Every later comparison in this plan uses the retaken snapshot. EV59-K's content and its parent (PLAN_BASE) are
  unaffected.
- No run was repeated and no file was changed to make a check pass.
