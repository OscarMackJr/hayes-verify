---
phase: 69-run-package-final-suite-gates-owner-approval-and-go-no-go
plan: 11
subsystem: final governed suite (DREG-01, SC3), shard manifest
tags: [DREG-01, SC3, D69-03, D69-04, CR68-IN-08, R69-07, R69-14, R69-15]
requires: [69-10 C69-X/C69-K, 69-15 C69-SG/C69-P, 69-16 C69-SG2/C69-FT/C69-FS]
provides: [C69-FR 69-WREG-FINAL.txt, C69-C 69-COMPARE.md, C69-S6 shard-6 seconds]
affects: [69-12 owner approval, 69-13 go/no-go]
key-files:
  created:
    - .planning/phases/69-run-package-final-suite-gates-owner-approval-and-go-no-go/69-WREG-FINAL.txt
    - .planning/phases/69-run-package-final-suite-gates-owner-approval-and-go-no-go/69-COMPARE.md
  modified:
    - tests/suite_shards.json
decisions:
  - "Agent pick (not a ruling): the .f3 rename scheme of 69-16-SUMMARY.md § For 69-11 (57 renames, nothing deleted)"
  - "Agent pick (not a ruling): new 69-11-classify-r3.sh, byte-identical to 69-11-classify.sh except --collected ...,3485 (R69-15 (2))"
  - "Agent pick (not a ruling): merge and judge driven by a session-scratchpad wrapper passing the 71 options unchanged"
metrics:
  completed: 2026-12-04
  duration: "about 2 h 45 min (06:00Z..08:45Z), of which the six shards took 2 h 28 min"
---

# Phase 69 Plan 11: final six-shard governed suite Summary

All six shards ran clean at FROZEN `f82ae03ab0`, with Kernel-Power events 0 and no re-run. CLASS69 gave
`FINDINGS 1 (R69-07: the one pre-registered GONE node)` with `R6907_OK`. The 69-16 rename node is the single
`NO_BASELINE_PASS` line. The BASE65 judge gave `REAL_OK` with the 71 unchanged options. Shard-6 `seconds` was
re-measured from 2923.06 to 2180.23.

## Fixed values

- FROZEN = `f82ae03ab0d720686e0618b8dfb08e07c66a580e` (`docs(69-16): summary`), the expected value.
- P0 = `dfa8c9f310c532a2a9a57a08f8d0cd2007057e61`; PLANS_COMMIT = `31ebd7586039d989c4fc22150be1a9bc2d353d2d`.
- C69-X = `8f1422634498d1d61519e68d56e8240271612ca4` (69-WREG-EXPECTED.txt `e0f0de5b...7df7`) and C69-K =
  `a132b9e4a697dd3f486d2f5f168e50bfef25c2da` (CLASS69 `8417c01e...2c8a`), both unchanged.
- 69-11-PLAN.md sha256 `aaba2d8d5307f7737ad3d698dd24964666cf6540d74ded976c73ed4256ce6257`, not edited.
- Rulings in force: R69-07..R69-16.
- Start checks:
  - Ancestry: P0, PLANS_COMMIT, C69-X and C69-K each 1.
  - Commit-window foreign count 0.
  - Porcelain 268 lines, PORC_SAME. origin/main `ee9aa255451591e1e64c611b2ffbcb6e60e43ede`. SCRIPTS_SAME.
  - AC standby and display timeout `0x00000000`. Read only; nothing changed (R69-08).
  - All 16 pinned SCRATCH scripts and lists matched the 69-11-PAUSED.md table.
  - The six `69-11-shardfiles-<n>.txt` lists equal the FROZEN manifest.
- Admission (R69-11 (3), R69-15 (3)) passed exactly:
  - The log lists five hashes, newest first: C69-FS `eed37552e7`, C69-FT `fc14832f24`, C69-SG2 `70500b321c`, C69-P
    `fe4b2e2abe`, C69-SG `bb7c59943a`.
  - The diff lists four paths: `src/hayes_verify/riskmvp_fetch.py`, `tests/suite_shards.json`,
    `tests/test_riskmvp_fetch.py`, `tests/test_v66_gate_records.py`.

## Pre-run housekeeping (R69-15 (3))

- No `.f3` file existed beforehand.
- 57 SCRATCH files were renamed by inserting `.f3`. That is the 54 per-shard files, `69-11-frozen.txt`,
  `69-11-run-log.txt`, and `69-11-suite_shards.json.before.bytes` -> `69-11-suite_shards.json.f3.before.bytes`.
- The list, with each file's sha256, is `$SCRATCH/69-11-f3-renames.txt` (sha256 `b5099fe6...0eb2`).
- `.cut`, `.f1` and `.f2` files were not touched.
- `69-11-suite_shards.json.before.bytes` was re-taken from FROZEN (`61b335e8...7dc`, as required).
- `69-11-frozen.txt` was rewritten for the new FROZEN (`22f26e1a...fb9`).
- `69-11-classify-r3.sh` (`e7644fe9...1f1b`) differs from `69-11-classify.sh` (`d8a115e0...057d`) in one byte, line 15:
  `args+=(--collected 57,1534,1656,1498,1305,3484)` -> `...,3485)`. The diff is `69-11-classify-r3.diff`
  (`03c01e60...d327`).

## Shards (all counted, no re-run)

| Shard | Exit | Summary line | KP read | TimeoutExpired |
|---|---|---|---|---|
| 1 | 0 | `57 passed in 464.67s (0:07:44)` | `read ok events 0` | 0 |
| 2 | 1 | `2 failed, 1532 passed in 895.49s (0:14:55)` | `read ok events 0` | 0 |
| 3 | 1 | `4 failed, 1652 passed in 3025.80s (0:50:25)` | `read ok events 0` | 0 |
| 4 | 0 | `1498 passed in 1359.03s (0:22:39)` | `read ok events 0` | 0 |
| 5 | 1 | `1 failed, 1304 passed in 912.05s (0:15:12)` | `read ok events 0` | 0 |
| 6 | 1 | `3 failed, 3481 passed, 1 skipped in 2180.23s (0:36:20)` | `read ok events 0` | 0 |

- Every shard printed `PRECHECK_OK` first, and every `.err` file is empty.
- HEAD stayed FROZEN throughout.
- The ten reds are exactly the PRIOR set:
  - shard 2: R66-C02, R66-C03
  - shard 3: R66-C04, R66-C09..C11
  - shard 5: R66-C12
  - shard 6: R66-C01, R66-C05, R66-C06
- All three STOP-listed fetch nodes PASSED.

## Classify, R69-07, judge

- `69-11-class.exit` 1. Last line `FINDINGS 1`.
- `COUNTS CARRIED=0 KEEPOLD=0 ACCEPTED=145 NAMED=8 PRIOR=10 ASK_IF_RED=0 BASELINED=9371 NO_BASELINE_PASS=1
  NO_BASELINE_RED=0 NO_BASELINE_OTHER=0`.
- The only finding is `FINDING BASELINED tests/test_run_service_entry_sources.py::test_each_pin_is_checked_in_its_own_place
  baseline PASSED -> run ABSENT [CLASS.baselined]`.
- The new node is on exactly one line: `CLASS NO_BASELINE_PASS
  tests/test_riskmvp_fetch.py::test_the_output_rename_retries_only_a_permission_error_within_the_ruled_waits PASSED`.
- `69-11-r6907.py` printed `R6907_OK`.
- Merge: `MERGED 6 groups NODES 9535 SUMMARY 10 failed, 9524 passed, 1 skipped in 8837.27s`, `MERGE_OK`.
- Judge: `NODES BASE65 9395 RUN 9535 NEW 141 FLIPS 5 DESELECTED 1`, `REAL_OK`, exit 0, 0 DIFF.

## Commits

| Id | Hash | Subject |
|---|---|---|
| C69-FR | `8c2197345ec11cee72f4777897d0cd59fd6a7bbf` | `docs(69-11): final-suite node record (DREG-01)` |
| C69-C | `f03b4a4b5a723d97793351406c717cff6050614c` | `docs(69-11): final-suite comparison with BASE65 (DREG-01, SC3)` |
| C69-S6 | `bea58be31c64e4dc0d8649c73485deac7342ba81` | `test(69-11): re-measure shard-6 seconds (CR68-IN-08, D69-04)` |

69-WREG-FINAL.txt: 9535 nodes, 6 `# command:` lines, sha256 `0d66dff1...282c`.

## Shard-6 seconds (CR68-IN-08, D69-04)

- Old 2923.06, new 2180.23, taken from the counted shard-6 summary line. That is under 3600.
- A bytes script edited only that value. The `tests/suite_shards.json` sha256 went from `61b335e8...7dc` to
  `3d35e0c4...40b5`, at 16477 B. The diff since FROZEN shows 2 changed lines.
- `tests/test_suite_shard_*.py` (7 files) ran in the background: `97 passed in 60.69s`, `PYTEST_EXIT=0`.

## After checks

- `PORC_SAME` (268), `REFS_SAME` (origin/main `ee9aa255451591e1e64c611b2ffbcb6e60e43ede`) and `SCRIPTS_SAME`.
- Commit-window foreign count 0.
- `git diff --name-only FROZEN HEAD -- . ':!.planning'` prints only `tests/suite_shards.json`.

## Deviations from Plan

- **R69-07 replaces FINDINGS 0.** This is ruled, not a deviation. 69-COMPARE.md records
  `FINDINGS 1 (R69-07: the one pre-registered GONE node)` where the plan says `FINDINGS 0`. The classifier exit is 1,
  not the plan's 0.
- **Classify invocation.** `69-11-classify-r3.sh` was used under R69-15 (2), not `69-11-classify.sh`.
  Agent pick (not a ruling).
- **Variable guard on background commands.** The background shard, shard-test and poll commands set only `S`/`SCRATCH`,
  not all four 69 § Common variables. Every check and verify one-liner set all four. The pytest commands do not use
  P0, PLANS_COMMIT or PH69. Disclosure only.

Nothing else deviated. No STOP occurred.

## Known Stubs

None.

## Self-Check: PASSED

- 69-WREG-FINAL.txt, 69-COMPARE.md and tests/suite_shards.json exist at the digests above.
- C69-FR, C69-C and C69-S6 are in `git log` in that order after FROZEN.
