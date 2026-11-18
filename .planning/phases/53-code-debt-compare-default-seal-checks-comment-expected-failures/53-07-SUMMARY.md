---
phase: 53-code-debt-compare-default-seal-checks-comment-expected-failures
plan: 07
subsystem: governance-records
tags: [kxf-01, shard-3, ems-record, developer-rulings]
requires: [53-06]
provides: [shard-3 re-measure (run 3 used), EMS Record 2, three developer rulings]
affects: [53-08, 55]
key-files:
  created:
    - .planning/phases/53-code-debt-compare-default-seal-checks-comment-expected-failures/53-SHARD3-MEASURE.md
  modified:
    - .planning/phases/53-code-debt-compare-default-seal-checks-comment-expected-failures/53-EMS-RECORD.md
requirements-completed: []
duration: orchestrator in session, about 6 h wall clock (three shard-3 runs, standby)
completed: 2026-11-17
---

# Phase 53 Plan 07: shard-3 re-measured and the EMS bracket closed (KXF-01, SC4) Summary

Run by the orchestrator (never an executor). Did not go as pre-registered; every step is recorded as measured.

- **Run 1** (`6e471cd1a6`, HEAD 7a5671a976): `5 failed, 1187 passed in 2601.51s (0:43:21)` -- differs: the four
  pre-registered ids plus `test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist` (V61 #11),
  an assertion failure at `:147` (builds unequal; pytest's diff showed `ems_commit`), not a timeout. Phase stopped.
- **EMS Record 2** (`ff80a0d2cc`, from the developer's `!`): `7ffec8e19e53750a42970051d2459ac3c1a61438` / same
  branch / `118` -- differs from Record 1 (`EMS_EQUAL False`). `4c88c05d41` corrects a repository-HEAD hash the
  orchestrator had completed by hand instead of reading.
- **Developer rulings** (orchestrator's own AskUserQuestion, verbatim): EMS difference "Disclose and continue"
  (`37d86385cf`); shard-3 "Re-run shard-3 once" (`1281e57c58`); run 2 "Stop; rule a 3rd run (Recommended)"
  (`154bbb3fb7`).
- **Run 2** (HEAD 1281e57c58): invalidated by repeated Modern Standby (15:59-19:30); stopped under the ruling; its
  post-stop final line `121 failed, 1059 passed, 12 errors` is recorded as not a result (`05aa5a4e81`, with run 1's
  30 s standby disclosed).
- **Run 3** (HEAD 05aa5a4e81, after the developer's "go   no helper"): `4 failed, 1188 passed in 2000.29s (0:33:20)`,
  exactly the four pre-registered ids, no Kernel-Power events, snapshots equal -- **matches** (`82e7521548`). Plan
  53-08 uses run 3.
- `0db7ee4b37` -- disclosure: the orchestrator had swapped the #10/#11 labels (V61 order: #10 `a_non_volatile...`,
  #11 `two_seeded...`); the full test names were always right; ruling sections not edited.
- Porcelain 268 throughout; no repository edit during any run.

## Deviations

- Three shard-3 runs instead of one, each by developer ruling; three ruling sections; two orchestrator errors
  corrected by follow-up commits (hash, numbering).

## Threat Flags

- EMS HEAD moved during the phase (c04763d97e -> 7ffec8e19e); ruled "Disclose and continue", carried to Phase 55.
- Standby invalidates long runs; run 3 was taken only after the developer confirmed the machine would stay awake.
