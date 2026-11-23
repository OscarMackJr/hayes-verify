---
phase: 62-translation-dispatch-rule-ems-v2-run-records-builder-2-0-3-records-file
plan: 01
subsystem: governance
tags: [dispatch-rule, wgov-01, seam, self-test]
requires: []
provides:
  - .planning/v6.5-DISPATCH-RULE.md (the v6.5 dispatch rule)
  - 62-DISPATCH-CHECK.py.txt (legs D1-D9, --end, strict --self-test)
affects: [62-02, 62-03, 62-04, 62-05, 63, 64]
tech-stack:
  added: []
  patterns: [verbatim ruling quotes copied by script from git bytes, strict armed/disarmed/restored self-test]
key-files:
  created:
    - .planning/v6.5-DISPATCH-RULE.md
    - .planning/phases/62-translation-dispatch-rule-ems-v2-run-records-builder-2-0-3-records-file/62-DISPATCH-CHECK.py.txt
  modified: []
decisions:
  - "No new decision. The rule records Q2, Q7, R62-01..03, D62-01 and D62-03 and adds none; the base f46c390cc9 is the planner's (plan 62-01 § Common)."
metrics:
  completed: 2026-11-23
  tasks: 2
  files: 2
---

# Phase 62 Plan 01: v6.5 dispatch rule and dispatch check Summary

Dispatch rule: .planning/v6.5-DISPATCH-RULE.md

This plan wrote the v6.5 dispatch rule. The rule quotes Q2, Q7, R62-01, R62-02 and R62-03 verbatim, copied by script
from the bytes of `git show HEAD:`. It also records the D62-01 and D62-03 amendment blocks byte-for-byte and states the
seam, the R62-01 exception, the R62-02 edit, the new-path globs and the section format. Committed with it is a
stdlib-only check, `62-DISPATCH-CHECK.py.txt`, with legs D1-D9. Its strict self-test passes 89/89 with COVERAGE OK.

## Commits

- C62-1 `0dd8e0c735eccd6ff9711ea12ba71a4c6025b885`: `docs(62-01): v6.5 dispatch rule (Q2, Q7, R62-01..03 verbatim; D62-01/D62-03 amendments) and 62-DISPATCH-CHECK D1-D9 with strict self-test (WGOV-01)`.
  It adds exactly `.planning/v6.5-DISPATCH-RULE.md` (sha256 `5ff61be187f9ebfa200913bc00925f89afc73b969963e3c3e8a91dddd61acd54`)
  and `62-DISPATCH-CHECK.py.txt` (sha256 `b58cbed4e8e2333cc878d388ea37baa74c70b7448abcb93cb36387c8f069883a`).
- This SUMMARY is committed alone after C62-1.

Variables: P0 = PLAN_BASE = `a49979cc621ade33c599c12b5ef26377111f53be`. `git rev-list HEAD | grep -cx 5c527224099ec18b63c4705446340c25ed5d0bf9` printed 1.
SCRATCH = `C:/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/5cc7d8dd-fec1-4739-b1c0-06fc57b4fd7d/scratchpad/p62`.
The dispatch prompt left these out; the orchestrator supplied them in an addendum (see Deviations).

## Task 1: the rule

The scratch script `$SCRATCH/62-01-write-rule.py` read the three sources with `git show HEAD:` as bytes and asserted
they held no CR. It copied the question paragraph, selected label, offered description, R62-01's `**Not decided by this
ruling.**` paragraph and both D62 blocks unchanged. It wrote LF UTF-8 through temp + `os.replace`. The Task 1 verify
one-liner printed `TASK1_OK`.

For R62-01, whose `**Question as asked (verbatim):**` runs over four source lines, the whole paragraph is copied, so
the first line (the line D1 compares) is a raw substring of it.

## Task 2: the check, at `--end 0dd8e0c735eccd6ff9711ea12ba71a4c6025b885`

```
PLANS 5
INFO D8 not yet applicable
PROBLEMS 0
```

Exit 0. The working-tree run before the commit printed the same three lines.

`--self-test` output (verbatim, exit 0):

```
ABSENT .planning/phases/62-translation-dispatch-rule-ems-v2-run-records-builder-2-0-3-records-file/62-06-PLAN.md .planning/phases/63.1-inserted/63.1-01-PLAN.md .planning/phases/63-x/63-RULINGS-PLAN.md
s1 D1.section armed disarmed restored
s2 D1.section armed disarmed restored
s3 D1.qline armed disarmed restored
s4 D1.qline armed disarmed restored
s5 D1.selline armed disarmed restored
s6 D1.label armed disarmed restored
s7 D1.bullet armed disarmed restored
s8 D1.question armed disarmed restored
s9 D1.question armed disarmed restored
s10 D1.selected armed disarmed restored
s11 D1.selected armed disarmed restored
s12 D1.desc armed disarmed restored
s13 D1.desc armed disarmed restored
s14 D1.pin armed disarmed restored
s15 D1.rev armed disarmed restored
s16 D1.blob armed disarmed restored
s17 D1.amend_block armed disarmed restored
s18 D1.amend_pin armed disarmed restored
s19 D1.amend_quote armed disarmed restored
s20 D1.amend_pin armed disarmed restored
s21 D2.scope armed disarmed restored
s22 D2.heading armed disarmed restored
s23 D2.seam armed disarmed restored
s24 D2.seam armed disarmed restored
s25 D2.glob armed disarmed restored
s26 D2.glob armed disarmed restored
s27 D2.glob armed disarmed restored
s28 D2.glob armed disarmed restored
s29 D2.manifest armed disarmed restored
s30 D2.base armed disarmed restored
s31 D2.stop armed disarmed restored
s32 D2.rulepath armed disarmed restored
s33 D2.agent armed disarmed restored
s34 D2.amend armed disarmed restored
s35 D2.amend armed disarmed restored
s36 D3.min armed disarmed restored
s37 D3.census armed disarmed restored
s38 D3.census armed disarmed restored
s39 D3.census armed disarmed restored
s40 D3.census armed disarmed restored
s41 D3.census armed disarmed restored
s42 D4.heading armed disarmed restored
s43 D4.fewer armed disarmed restored
s44 D4.extra armed disarmed restored
s45 D4.prefix armed disarmed restored
s46 D4.remainder armed disarmed restored
s47 D4.scripts armed disarmed restored
s48 D4.form armed disarmed restored
s49 D4.form armed disarmed restored
s50 D4.form armed disarmed restored
s51 D4.under armed disarmed restored
s52 D4.seam_absent armed disarmed restored
s53 D4.new_glob armed disarmed restored
s54 D4.new_glob armed disarmed restored
s55 D4.unknown armed disarmed restored
s56 D4.unknown armed disarmed restored
s57 D4.new armed disarmed restored
s58 D4.fmparse armed disarmed restored
s59 D4.fm armed disarmed restored
s60 D4.cite armed disarmed restored
s61 D5.mdrt armed disarmed restored
s62 D5.mdrt armed disarmed restored
s63 D5.new_glob armed disarmed restored
s64 D5.quiet armed disarmed restored
s65 D5.pinned armed disarmed restored
s66 D6.cr armed disarmed restored
s67 D7.parse armed disarmed restored
s68 D7.shape armed disarmed restored
s69 D7.removed armed disarmed restored
s70 D7.newrow armed disarmed restored
s71 D7.base_diff armed disarmed restored
s72 D7.object armed disarmed restored
s73 D7.rowline armed disarmed restored
s74 D7.lines armed disarmed restored
s75 D7.shard armed disarmed restored
s76 D7.sorted armed disarmed restored
s77 D7.facts armed disarmed restored
s78 D7.in_tree armed disarmed restored
s79 D7.add_commit armed disarmed restored
s80 D7.at_add armed disarmed restored
s81 D7.at_parent armed disarmed restored
s82 D8.noadd armed disarmed restored
s83 D8.baseline armed disarmed restored
s84 D9.existing armed disarmed restored
s85 D9.existing armed disarmed restored
s86 D9.new_glob armed disarmed restored
s87 D9.listed armed disarmed restored
s88 D9.at_add armed disarmed restored
s89 D9.at_mod armed disarmed restored
control-A OK sha256 e3fe58a6c18a242da390521da7ae3da1278b5cb9006833ea97b97273740134c7 indexes [43, 44]
control-B OK ems_v2 rows at base 7
census-control OK
COVERAGE OK sub-rules=69 mutated=68 unreachable=1
SELF-TEST 89/89
```

The pre-registered values held. The five ruled-section sha256 pins (D1.pin) and the two amendment-block pins
(D1.amend_pin) pass in the baseline run. Control A reproduced the planner's sha256 `e3fe58a6...34c7` at shard-3
indexes 43 and 44. Control B accepts the base manifest with its seven v6.4 rows (Pitfall 3). The one unreachable sid is
`D4.manifest_line`, for the same reason as IN59-01.

How it differs from the 59 check:
- D1 also checks the two amendment blocks (amend_block, amend_pin and amend_quote).
- D2 adds the `seam` and `amend` sub-rules.
- D4 replaces the Q9 logic with seam_absent, new_glob and new.
- D5 adds `pinned`, the WREG-01 `git diff --quiet` over the pinned set.
- D7 strips only the rows absent at the base, and adds `removed` and `newrow`.
- D8 covers adds and modifies, reads the baseline record's add commit, and drops v6.4's `verify` sub-rule.
- D9 adds `at_mod`.
- The 59 check's legacy m1-m18 loop and its source-recompiling probe mutants (s76, s77, s81) were not carried over.
  Every sid has a strict mutant instead.

## Deviations from Plan

1. **[Rule 3 - Blocking] The dispatch prompt left out P0, PLAN_BASE and SCRATCH.** Before the orchestrator's addendum
   arrived I had used P0 = PLAN_BASE = HEAD (`a49979cc62...`, the commit landing the five PLAN files) and the bare
   scratchpad directory, and taken the before-snapshots there. The addendum gave the same P0 and PLAN_BASE and named
   SCRATCH `.../scratchpad/p62`. I re-took the snapshots there before changing any file; `cmp` showed them identical to
   the first pair. Every later command used the addendum's values.
2. **[Rule 1 - Bug] One self-test expectation I set myself was wrong (s32).** The first self-test run printed
   `s32 FAIL armed sids ['D1.amend_quote', 'D2.rulepath'], expected ['D2.rulepath']`. The rule path
   `.planning/v6.5-DISPATCH-RULE.md` also appears inside the quoted D62-03 block, so removing it from the rule breaks
   that quote as well. I corrected the expected multiset to `["D2.rulepath", "D1.amend_quote"]` and added a comment
   saying why. No check logic was loosened, and disarming D2.rulepath still drops exactly that sid. The value was mine,
   not a planner pin, and it was fixed before C62-1 (C62-1 contains the corrected file).
3. **TDD form (`tdd="true"` on Task 2).** The plan commits the rule and the check together as C62-1, so there is no
   separate `test(...)` RED commit. The RED/GREEN evidence for each sub-rule is the in-memory armed → disarmed →
   restored triple above. No ImportError or missing name stands in for a RED.

## Verification

- The Task 1 one-liner printed `TASK1_OK`.
- The Task 2 one-liner's steps each passed:
  - C62-1 adds exactly the two paths.
  - `PLANS 5` / `INFO D8 not yet applicable` / `PROBLEMS 0`, exit 0.
  - SELF-TEST 89/89 (at least 60), `COVERAGE OK`, 0 `FAIL`.
  - Each required mutant line is present: D1.amend_quote, D1.amend_pin, D4.new, D4.new_glob, D5.pinned, D7.removed,
    D7.newrow, D8.baseline, D9.at_mod.
  - The control sha256 is in the check.
  - The check contains no CR, no tab, no basetemp string, and no ancestry-command string outside comments.
  - `git diff --name-only f46c390cc9ff84dcc0f3632525f55a8a33dd0f8c HEAD -- . ':(exclude).planning/'` printed nothing.
- `--end` with no value prints the usage line and exits 2.
- STATE.md, ROADMAP.md and REQUIREMENTS.md were not touched. No gsd-sdk tracking helper was called. No pytest was run
  (the plan names none for 62-01).

## Known Stubs

None.

## Self-Check: PASSED

- FOUND: `.planning/v6.5-DISPATCH-RULE.md`, `62-DISPATCH-CHECK.py.txt` (both in C62-1).
- FOUND: commit `0dd8e0c735eccd6ff9711ea12ba71a4c6025b885`.
