---
phase: 57-nyquist-validation-of-phases-52-53-55
plan: 07
subsystem: records-check
tags: [nyquist, gap-closure, CR57-01, CR57-02, CR57-03, CR57-06, LNYQ-01]
requirements: [LNYQ-01]
key-files:
  modified:
    - .planning/phases/57-nyquist-validation-of-phases-52-53-55/57-NYQUIST-CHECK.py.txt
  created:
    - .planning/phases/57-nyquist-validation-of-phases-52-53-55/57-07-SUMMARY.md
---

Dispatch rule: .planning/v6.3-DISPATCH-RULE.md

# Phase 57 Plan 07: gap closure of CR57-01, -02, -03 and -06 in 57-NYQUIST-CHECK.py.txt

Rules E3 and T6, guard MW and self-test cases s16-s28 were added to the Nyquist check, additively. No existing line was removed.

## Variables

- P0 = PLAN_BASE = a9092b9dc1bfdec576747e6fa72bafeb6b4cc317
- N0 = porcelain 268; tracked-modified 9
- C7a = 87a9f55687d966493b1cbc698febd056b8a9a15d (rules E3 and T6, cases s16-s23)
- C7b = 89a2513e57e3c8c5031f62dcfd79322a4e7d71d5 (guard MW, cases s24-s28)

## Findings closed

CR57-01 (rule E3), CR57-02 (rule T6), CR57-03 (guard MW) and CR57-06 (cases s24-s27 for rules E, L1, TOT, T5) are closed by C7a and C7b. CR57-08..16 stay open (information, not in scope).

## Repro lines, before (pre-fix) and after (post-fix)

Pre-fix (repro_nyq.py, sha256 pins matched):

- R1a transcript at --end holds FAILED for test_the_entry_digest_check_re -> ['MAPPED'] PROBLEMS 0
- R1b transcript absent at --end: None -> PROBLEMS 0
- R2 final line: ['# final: 7 failed, 3 passed in 10.00s'] -> ROWS 37 MAPPED 17 MEASURED 4 MIXED 3 RESIDUAL 13 GAPS 16 PROBLEMS 0
- R3 run_map exit 0 target now sentinel? False (preceded by one WROTE line)
- R7 (repro_cp.py nyqself): SELF-TEST 16/16

Post-fix:

- R1a ... -> ['MAPPED'] PROBLEMS 1
- R1b transcript absent at --end: None -> PROBLEMS 1
- R2 ... GAPS 16 PROBLEMS 1
- two `PROBLEM MW ` lines, one `NOTHING WRITTEN`, no `WROTE` line
- R3 run_map exit 1 target now sentinel? True
- R7: SELF-TEST 25/29, with `s24 FAIL armed s25 FAIL armed s26 FAIL armed s27 FAIL armed`

Counts: `PROBLEMS 1$` 3, `PROBLEM MW ` 2, `NOTHING WRITTEN` 1, `WROTE` 0, R3 `exit 1 ... True` 1.

## Which rule fired (plan-checker warning 2)

From `$SCRATCH/57-07-repro-after.txt` (script 57-07-problem-lines.py, `output_lines` over the R1a, R1b and R2 worlds). `grep -c` gives 1 for each of R1a E3, R1b E3 and R2 T6. Verbatim:

- R1a PROBLEM E3 evidence: 57-RUN-NODES.txt at 3f14ecc8cc differs from EV a30b9a2880 (edited or deleted after EV)
- R1b PROBLEM E3 evidence: 57-RUN-NODES.txt at 3f14ecc8cc differs from EV a30b9a2880 (edited or deleted after EV)
- R2 PROBLEM T6 57-RUN-NODES.txt: the '# final:' line does not reconcile with its status lines: passed 3 in the final line, 36 status lines; failed 7 in the final line, 0 status lines

No other rule fired.

## Plan-checker warning 1 (rule T6, missing `passed` key)

`rule_T6` reads `got.get("passed", 0)`, as it does for `failed`, `skipped`, `xfailed` and `xpassed`. A final line such as `1 failed in 3s` therefore compares passed 0 against the PASSED line count. Case s19 covers `1 failed, n passed` with no FAILED line; no dedicated case covers the absent-`passed` form.

## Self-test last lines

- pre: SELF-TEST 16/16
- after C7a: SELF-TEST 24/24
- after C7b: SELF-TEST 29/29

New case lines, s16-s28 (13 of them), each `sNN armed caught disarmed missed restored caught`. `s0 baseline ok` is unchanged, and the FAIL count is 0.

## Checks

- DEFAULT_SAME: `cmp` of the default output (`--base d37e54d481... --end HEAD`) against the pre-edit output exits 0 after C7a and after C7b. Both print `ROWS 37 MAPPED 17 MEASURED 4 MIXED 3 RESIDUAL 13 GAPS 16` and `PROBLEMS 0`.
- Removed lines from PLAN_BASE: C7a 0, C7b 0. CR bytes 0.
- PATHS=0, MAP=0, TRANSCRIPTS=0, RECORD=0, PH_CLEAN=0, SCOPE=0.
- Dispatch check: DISPATCH_EXIT=0, `PLANS 12`, `PROBLEMS 0`.
- SNAPSHOT=0, porcelain 268, tracked-modified 9.

## Deviations from plan

None. The two plan-checker warnings were applied as additive detail inside the planned rules (see above).

One observation. In s26 the added FAILED line also makes rule T6 fire, because the final line then disagrees with the status lines. The case counts only `TOT ` problems, so s26 is unaffected, and so is its disarm/restore pair.

## Known stubs

None.

## Self-Check: PASSED

C7a, C7b, the check file and the scratch outputs exist. The default output matches before and after.
