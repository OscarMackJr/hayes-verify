---
phase: 59-verify-and-vendor-ems-verify-record-byte-copy-pin-record
plan: 08
subsystem: records-checks
tags: [gap-closure, code-review-r2, WR59R2-01..05, R59E-04, R59E-05, R59E-06, R59E-07]
gap_closure: true
provides: ["59-DISPATCH-CHECK 99/99, 59-EREG-COMPARE 29/29 (--runs/--uncompared), tests 51 + 55 = 106"]
affects: [60, 61]
key-files: {created: [59-08-SUMMARY.md], modified: [59-DISPATCH-CHECK.py.txt, 59-EREG-COMPARE.py.txt, tests/test_ems_v2_verify_record.py, tests/test_ems_v2_pin_copy.py]}
key-decisions: ["R59E-05 re-target to absent names", "R59E-06 Q4 judged on its D1 part", "R59E-07 guard mask within R59E-05"]
requirements-completed: []
completed: 2026-11-21
---

Dispatch rule: .planning/v6.4-DISPATCH-RULE.md

# Phase 59 Plan 08: gap closure of WR59R2-01..05 Summary

**The five round-2 warnings are closed additively, under R59E-04 "Gap-close all 5, no further review (Recommended)".
Every gate holds on the real tree:
- dispatch check `PROBLEMS 0` at HEAD and at the seven historical ends;
- self-tests 99/99, 29/29 and 25/25 (COPY-PRECHECK byte-identical);
- the two test files 106 passed;
- POST_ROW_FILES 268 passed, 0 red;
- run B 348 passed, no node change.**

`requirements-completed` is empty: this plan strengthens checks behind EGOV-01, EVER-01, EPIN-01 and EREG-01 but
completes none of them.

No round-3 review (R59E-04).

## Commits

- **PLAN_BASE = P0:** `133ea53f39f53edd34a7f8ee0ff05823827a1b5e`.
- **C1** `64eaa56b6a5a33ad07b6c886703a6b56c157bd72`: 59-DISPATCH-CHECK (segment E1).
- **C2** `820eb1778a9508e6811711a85b1af68321840e87`: 59-EREG-COMPARE (segment E2).
- **C3** `15b33041ba14a41aba2b785774bdd0aa3e248e5d`: tests/test_ems_v2_verify_record.py (E3).
- **C4** `b226fb18aebca1ec3212dee0340003a90d0f97f6`: tests/test_ems_v2_pin_copy.py (E3).
- **C5:** this SUMMARY (T6, orchestrator).

## Tolerated ruling commits

The orchestrator confirms that the commit below is its own. It is the verbatim record of R59E-06 and R59E-07, made at
the C1->C2 boundary, single-parent, touching only 59-RULINGS-EXECUTE.md, with 37 additions and 0 deletions:

- tolerated ruling commit 7b375d88adfcd01a41f5a2658628dbbf82da3472

## Disposition

| Finding | Fix | Named check (measured) |
|---|---|---|
| WR59R2-01 | plan_like / D3.census aligned with GSD's own plan detection (`<task[\s>]` with re.I, `##\s*Task\s*\d+`, anywhere in a line); 59-RULINGS-PLAN.md still excluded at all seven ends and HEAD | s72-s75; RED Q1a-Q1d BEFORE NOT_CAUGHT, AFTER CAUGHT |
| WR59R2-02 | D9.at_add: each added path must be in some plan's files_modified at the first parent of its add commit | s78-s81 (s81 on real facts); RED Q2 |
| WR59R2-03 | EREG pinned run set (A,B compared, C uncompared), baseline sha256, refusal of identical inputs (RUNSET leg); `--runs`/`--uncompared` options for later phases | e19-e23; RED R3a-R3d; CLI_DEFAULTS, CLI_RUNS_MISMATCH, CLI_USAGE |
| WR59R2-04 | D1.rev compares the revision each read actually used; D1.blob compares the bytes read with the blob at the checked revision | s76 (the reviewer's probe on real facts at 4bb17d43), s77; RED Q4-D1 and Q4b |
| WR59R2-05 | key-line form, heading variants and a single pin line in the verify record; key-line form in the pin record | 9 + 3 R2 cases with the `_on_r2` coverage and union tests; RED T6a-T6f, P6a-P6c |

## R59E-05 re-targets (ruled changes to existing mutants)

Only the first `census_add` argument changed. The rule and the expected set are unchanged, and the AST guard masks
exactly this argument (R59E-07):
- R59E-05 re-target s41: `.planning/phases/60.1-inserted/60.1-01-PLAN.md` -> `inserted_plan` (first `60.<k>-inserted` dir absent at --end)
- R59E-05 re-target s65: `rulings_60` -> `rulings_absent` (a rulings-named file in a `60-x*` dir absent at --end)
- R59E-05 re-target s66: `PH + "/59-08-PLAN.md"` -> `next_plan` (first `59-NN-PLAN.md` not among the plans or the census)
- R59E-05 re-target s68: `rulings_60` -> `rulings_absent`
- R59E-05 re-target s69: `rulings_60` -> `rulings_absent`
- R59E-05 re-target s70: `rulings_60` -> `rulings_absent`
- R59E-05 re-target s71: `rulings_60` -> `rulings_absent`

The ruling text is "Re-target to absent names (Recommended)". The measured ABSENT line at C1 is
`ABSENT .planning/phases/59-verify-and-vendor-ems-verify-record-byte-copy-pin-record/59-09-PLAN.md .planning/phases/60.1-inserted/60.1-01-PLAN.md .planning/phases/60-x/60-RULINGS-PLAN.md`.

R59E-07 controls, measured in memory before C1:
- s66 text changed: CAUGHT;
- s65 expected set changed: CAUGHT;
- s23 target changed: CAUGHT;
- m5 changed: CAUGHT;
- lost literals: `[]` with the mask, and the two re-target paths without it.

## Gates (segment T6, orchestrator)

- Both test files: `PYTEST_EXIT=0`, `106 passed in 14.14s` (51 + 55).
- POST_ROW_FILES (background): `PYTEST_EXIT=0`, `268 passed in 350.05s (0:05:50)`, 0 FAILED/ERROR (59-05 baseline: 268, 0 red).
- Run B again (background): `PYTEST_EXIT=0`, `348 passed in 294.04s (0:04:54)`; the node comparison:

  ```
  RUNB-BASE 348 RUNB-NEW 348
  RUNB-CHANGES 0
  ```

- The dispatch, COPY-PRECHECK and EREG gates and the seven historical ends are re-run inside the Task 6 verify
  (`59-08-t6-out.txt`).

## RED evidence (in memory; no RED commit)

### 59-08-red-dispatch.txt

```
BEFORE Q1a NOT_CAUGHT
BEFORE Q1b NOT_CAUGHT
BEFORE Q1c NOT_CAUGHT
BEFORE Q1d NOT_CAUGHT
BEFORE Q2 NOT_CAUGHT
BEFORE Q4 CAUGHT
BEFORE Q4b NOT_CAUGHT
BEFORE Q4-D1 NOT_CAUGHT
AFTER Q1a CAUGHT
AFTER Q1b CAUGHT
AFTER Q1c CAUGHT
AFTER Q1d CAUGHT
AFTER Q2 CAUGHT
AFTER Q4 CAUGHT
AFTER Q4b CAUGHT
AFTER Q4-D1 CAUGHT
INFO Q1a BEFORE []
INFO Q1b BEFORE []
INFO Q1c BEFORE []
INFO Q1d BEFORE []
INFO Q2 BEFORE plan 59-08-PLAN.md []
INFO Q4 BEFORE self_test(None) rc=1 last='SELF-TEST 88/89' fails=["s66 FAIL armed sids [], expected ['D3.census']", "COVERAGE FAIL gated vs SUBRULES differ: ['D1.blob', 'D9.at_add']"]
INFO Q4 BEFORE load(4bb17d4313) D1 []
INFO Q4b BEFORE []
INFO Q4-D1 BEFORE load(4bb17d4313) D1 []
INFO Q1a AFTER ['D3: .planning/phases/60-x/60-RULINGS-PLAN.md is a PLAN file under a v6.4 phase directory that PLAN_RE does not match [D3.census]']
INFO Q1b AFTER ['D3: .planning/phases/60-x/60-RULINGS-PLAN.md is a PLAN file under a v6.4 phase directory that PLAN_RE does not match [D3.census]']
INFO Q1c AFTER ['D3: .planning/phases/60-x/60-RULINGS-PLAN.md is a PLAN file under a v6.4 phase directory that PLAN_RE does not match [D3.census]']
INFO Q1d AFTER ['D3: .planning/phases/60-x/60-RULINGS-PLAN.md is a PLAN file under a v6.4 phase directory that PLAN_RE does not match [D3.census]']
INFO Q2 AFTER listed_at load problems []
INFO Q2 AFTER plan 59-08-PLAN.md ["D9: added path 'docs/ems_v2/late_listed.json' is in no v6.4 plan's files_modified at the first parent of its add commit 133ea53f39f53edd34a7f8ee0ff05823827a1b5e [D9.at_add]"]
INFO Q4 AFTER load(4bb17d4313) D1 ["D1: rulings read at 'HEAD', not at the checked revision '4bb17d4313789856ac8ffb3ace0a8f7509944df5' [D1.rev]"]
INFO Q4b AFTER ['D1: .planning/v6.4-MILESTONE-START-RULINGS.md bytes read are blob f989c98a46e4770cb7af6813af1e6b24845a9b41, not the blob 090ca07806c7c4fa7859261a3b08bf862c1fb51c at the checked revision [D1.blob]']
INFO Q4-D1 AFTER load(4bb17d4313) D1 ["D1: rulings read at 'HEAD', not at the checked revision '4bb17d4313789856ac8ffb3ace0a8f7509944df5' [D1.rev]"]
```

### 59-08-red-ereg.txt

```
BEFORE R3a NOT_CAUGHT
BEFORE R3b NOT_CAUGHT
BEFORE R3c NOT_CAUGHT
BEFORE R3d NOT_CAUGHT
AFTER R3a CAUGHT
AFTER R3b CAUGHT
AFTER R3c CAUGHT
AFTER R3d CAUGHT
INFO R3a BEFORE rc=0 sids=[] tail=['UNCOMPARED B PASSED=348', 'UNCOMPARED C PASSED=33', 'RUNS A', 'CHANGES 0']
INFO R3b BEFORE rc=0 sids=[] tail=['RUNS A B C', 'CHANGES 0']
INFO R3c BEFORE rc=0 sids=[] tail=['UNCOMPARED C PASSED=33', 'RUNS A B', 'CHANGES 0']
INFO R3d BEFORE rc=0 sids=[] tail=['RUNS A B', 'CHANGES 0']
INFO R3a AFTER rc=1 sids=['FORMAT.runs', 'FORMAT.runset', 'FORMAT.baseline'] tail=['UNCOMPARED B PASSED=348', 'UNCOMPARED C PASSED=33', 'RUNS A', 'CHANGES 3']
INFO R3b AFTER rc=1 sids=['FORMAT.runs', 'FORMAT.baseline', 'FORMAT.identical'] tail=['FORMAT baseline sha256 a63b7160ccb58dbe7a295ccf05668ccb036f1954e7f417cc1b057149335bc9d9 is not the pinned a6e2926d17e58b3e8c35f8f875f78fabf69751a8860e9616f0f1b2bf0c7d93f7 [FORMAT.baseline]', 'FORMAT the baseline and phase-end records are identical [FORMAT.identical]', 'RUNS A B C', 'CHANGES 3']
INFO R3c AFTER rc=1 sids=['FORMAT.baseline'] tail=['FORMAT baseline sha256 004003fd4f2efed4901aa80f8988252943957b9a081c842f420ca3a2cdd5bb7f is not the pinned a6e2926d17e58b3e8c35f8f875f78fabf69751a8860e9616f0f1b2bf0c7d93f7 [FORMAT.baseline]', 'UNCOMPARED C PASSED=33', 'RUNS A B', 'CHANGES 1']
INFO R3d AFTER rc=1 sids=['FORMAT.identical'] tail=['FORMAT the baseline and phase-end records are identical [FORMAT.identical]', 'RUNS A B', 'CHANGES 1']
INFO e23 armed ["FORMAT compared runs ['A', 'B'] are not the pre-registered ['A'] [FORMAT.runs]"]
INFO e23 FORMAT.runs off []
INFO parse_cli --baseline-sha256 None
```

### 59-08-red-verify.txt

```
BEFORE T6a NOT_CAUGHT
BEFORE T6b NOT_CAUGHT
BEFORE T6c NOT_CAUGHT
BEFORE T6d NOT_CAUGHT
BEFORE T6e NOT_CAUGHT
BEFORE T6f NOT_CAUGHT
AFTER T6a CAUGHT
#   ["V9: line 'step_c_notice_check : FAIL' in ## Results is not a '<key>: <value>' line for a result key"]
AFTER T6b CAUGHT
#   ["V9: line '  step_c_notice_check: FAIL' in ## Results is not a '<key>: <value>' line for a result key"]
AFTER T6c CAUGHT
#   ["V9: line '- step_c_notice_check: FAIL' in ## Results is not a '<key>: <value>' line for a result key"]
AFTER T6d CAUGHT
#   ["V9: line 'step_c_notice_check_rerun: FAIL' in ## Results is not a '<key>: <value>' line for a result key"]
AFTER T6e CAUGHT
#   ["V9: 1 line(s) read '## Results' only once stripped"]
AFTER T6f CAUGHT
#   ["V7: the record has 2 'pin:' lines, not one"]
```

### 59-08-red-pin.txt

```
BEFORE P6a NOT_CAUGHT
BEFORE P6b NOT_CAUGHT
BEFORE P6c NOT_CAUGHT
AFTER P6a CAUGHT
#   ["P4: line 'git_blob : 0000000000000000000000000000000000000000' has a key but is not exactly '<key>: <value>'"]
AFTER P6b CAUGHT
#   ["P4: line '  git_blob: 0000000000000000000000000000000000000000' has a key but is not exactly '<key>: <value>'"]
AFTER P6c CAUGHT
#   ["P4: line '- git_blob: 0000000000000000000000000000000000000000' has a key but is not exactly '<key>: <value>'"]
```

## Deviations and rulings during execution

1. **Q4's before value (R59E-06, "Judge Q4 on its D1 part only (Recommended)").**
   - The pre-registered BEFORE Q4 read CAUGHT. The old self-test failed, but only because s66 breaks with 59-08 in the
     tree (the R59E-05 case) and because its COVERAGE read the edited working file.
   - The D1 part was `D1 []`, which is NOT_CAUGHT.
   - A `Q4-D1` RED line was added; the original Q4 and INFO lines are kept. The Task 2 verify ran with the token `Q4`
     changed to `Q4-D1` in its RED loop, and printed `TASK2_OK`.
2. **The guard mask (R59E-07, "Yes, within R59E-05 (Recommended)").** It also covers the seven entries' target argument
   in the literal-survival check.
3. **Task 1's interim clause.** It expects `COVERAGE FAIL no mutant for ['D1.blob', 'D9.at_add']` and held when Task 1
   finished (`TASK1_OK`). It cannot hold once Task 2 adds those mutants, so it is not re-run.
4. **Executor notes, as reported:**
   - E2 kept the usage line unchanged.
   - E3 parenthesised implicit concatenations in its own new code, for ruff ISC004.
   - E3 loaded the BEFORE bytes at the real path through a bytes-serving loader, for REPO_ROOT.
   - E3 added helper constants `RESULT_C` and `BLOB_LINE`.

## Notes

- **Records that no longer reproduce.** The baseline-against-itself comparison now gives `FORMAT.identical` and
  `CHANGES 1`. The historical `CHANGES 0` results for that comparison no longer reproduce and are not re-run:
  59-06-PLAN.md:121,127 (the 59-06 Task 1 verify), 59-06-SUMMARY.md:28, and the 59-07 Task 3 statement.
- **What D1.rev and D1.blob cover.** D1.rev covers call-site regressions (s76), and D1.blob covers content differences
  (s77). A wrong read inside show_at that returns identical bytes stays undetectable. That is harmless while the D1.pin
  pins match.
- **Accepted residual, T-59-139.** D9.at_add skips a path that has no whole_add entry. `load` builds one for every added
  path, so only hand-built facts can reach that case.
- **Second gate spelling.** The `_on_r2` spelling, with its own SUB_RULES_R2, case table and coverage test, keeps the
  frozen 26/27 and 29/29 coverage assertions. A union test closes the gap between the two spellings. A third spelling
  stays IN59R2-06.
- **Information only.** IN59R2-01..06 stay information.

## STATE.md restores


Every line of `59-08-state-restores.txt`, verbatim. None is RESTORED:

```
UNCHANGED
UNCHANGED
UNCHANGED
UNCHANGED
```
