---
phase: 59-verify-and-vendor-ems-verify-record-byte-copy-pin-record
plan: 01
subsystem: governance
tags: [dispatch-rule, egov-01, sc4, r59-01, r59-03, self-test]
requires: []
provides:
  - .planning/v6.4-DISPATCH-RULE.md (Q9, Q11, R59-01, R59-03 verbatim; permitted paths; section format)
  - 59-DISPATCH-CHECK.py.txt legs D1-D8 with --end and --self-test 18/18
affects: [59-02, 59-03, 59-04, 59-05, 59-06, phase 60, phase 61]
tech-stack:
  added: []
  patterns: [load-facts-then-pure-legs, armed/disarmed/restored in-memory self-test]
key-files:
  created:
    - .planning/v6.4-DISPATCH-RULE.md
    - .planning/phases/59-verify-and-vendor-ems-verify-record-byte-copy-pin-record/59-DISPATCH-CHECK.py.txt
  modified: []
decisions:
  - "D7 also asserts each ems_v2 row is at its sorted position in its shard (local neighbour order), in addition to the legs the plan lists; a strengthening under R59-03, never a loosening"
  - "D8 'oldest such add commit' is chosen as the add commit with the smallest rev-list ancestor set"
metrics:
  duration: ~25 min
  completed: 2026-11-20
---

Dispatch rule: .planning/v6.4-DISPATCH-RULE.md

# Phase 59 Plan 01: v6.4 dispatch rule and 59-DISPATCH-CHECK Summary

The v6.4 dispatch rule quotes start rulings Q9 and Q11 and planning rulings R59-01 and R59-03 byte-for-byte from
the committed rulings files. A stdlib check (legs D1-D8) enforces the rule's text, every v6.4 PLAN.md's
permitted-paths section, ROADMAP 59-SC4 (new files only since 2237ab9d23c4115551ed270b0f9a3774a4490020), the
R59-01/R59-03 manifest-row form, and the Phase 59 order. It proves every leg load-bearing in memory: SELF-TEST 18/18.

## Commits

- C59-1 `c7fb8fe14d35913d99980c19befb2275213e44de`: `docs(59-01): v6.4 dispatch rule (Q9, Q11, R59-01 verbatim) and 59-DISPATCH-CHECK D1-D8, self-test 18/18 (EGOV-01)`
  - `A .planning/phases/59-verify-and-vendor-ems-verify-record-byte-copy-pin-record/59-DISPATCH-CHECK.py.txt`
  - `A .planning/v6.4-DISPATCH-RULE.md`
- This SUMMARY is committed alone after C59-1.

## Task 1: the rule

Written by the scratch script `59-01-write-rule.py` (outside the repository). It reads both rulings files with
`git show HEAD:<path>` as bytes, copies each question line, selected label, option description and the R59-03
correction paragraph without retyping, asserts no CR, and writes with temp+`os.replace`. sha256 of the written file:
`c66afa9e190ddf964e916f917cba09460fcb579771076b20fe8ff867ef259cd2`. Task 1 verify printed `TASK1_OK`.

## Task 2: the check, verbatim outputs at `--end c7fb8fe14d35913d99980c19befb2275213e44de`

```
PLANS 6
INFO D8 not yet applicable
PROBLEMS 0
```

```
m1 armed disarmed restored
m2 armed disarmed restored
m3 armed disarmed restored
m4 armed disarmed restored
m5 armed disarmed restored
m6 armed disarmed restored
m7 armed disarmed restored
m8 armed disarmed restored
m9 armed disarmed restored
m10 armed disarmed restored
m11 armed disarmed restored
m12 armed disarmed restored
m13 armed disarmed restored
m14 armed disarmed restored
m15 armed disarmed restored
m16 armed disarmed restored
m17 armed disarmed restored
m18 armed disarmed restored
SELF-TEST 18/18
```

Both runs exited 0, and so did the working-tree run before the commit. `--end` with no value prints usage and exits 2.
The check has no CR, no tab, no basetemp string and no merge-base call. The SC4 MDRT diff from the base to HEAD is
empty. A scratch probe, run in memory only, confirmed the reason each D7 case is caught. The m13 control (sorted
insert, seconds intact) gives no D7 problem. m13 is caught by the object and byte comparisons, m14 by the
same-commit fact, and m18 by the shard. A row at the end of shard-3 fails the byte form, as R59-03's correction expects.

## P0 / HEAD

HEAD at the start was PLAN_BASE `454021ab5258f0418cc843eafd35e113e2a7a7d2`, not P0
`7ebf3f52fbf1b309ddb0c543f07fb04b3d0aaaf9`. That commit is P0's child and changes only tracking files.
`git diff --quiet $P0 HEAD -- .planning/phases/59-verify-and-vendor-ems-verify-record-byte-copy-pin-record/` exited 0,
so the PLAN files at HEAD are the PLAN files at P0. No check needed HEAD == P0 itself.

## Deviations from Plan

1. **[Rule 2 - strengthening] D7 sorted-position assertion.** D7 also checks that each ems_v2 row's neighbours in its
   shard sort around it (R59-03 "at its sorted position"). The plan's listed legs do not check this. It is extra
   strictness and accepts the plan's own control (m13 without the seconds change). The planner measured that Phase 59's
   two rows sort to index 39 of shard-3, so they satisfy it.
2. **D7 no-row case.** If there are no ems_v2 rows and the manifest bytes still differ from the base, that is a D7
   problem. The plan says "No EMS rows: no D7 problem", which holds whenever the manifest is unchanged. A manifest that
   changed with no ems_v2 row is reported, not passed.
3. **Scratch prefix.** Scratch files use the plan's `59-01-` prefix, because the plan's verify one-liners name
   `59-01-porc-before.txt` and similar. The dispatch prompt asked for `p59e01_`. All of them sit under SCRATCH,
   outside the repository.

## Known Stubs

None.

## Threat surface

No new surface beyond the plan's threat model. The check reads git and writes nothing.

## Self-Check: PASSED

Both created files exist. Commit c7fb8fe14d35913d99980c19befb2275213e44de exists and adds exactly those two paths.
