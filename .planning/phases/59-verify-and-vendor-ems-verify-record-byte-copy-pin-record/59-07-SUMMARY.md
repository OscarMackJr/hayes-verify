---
phase: 59-verify-and-vendor-ems-verify-record-byte-copy-pin-record
plan: 07
subsystem: records-checks
tags: [gap-closure, code-review, WR59-01..09, R59E-01, R59E-02, R59E-03]
gap_closure: true
provides: ["strengthened 59-DISPATCH-CHECK (89/89), 59-COPY-PRECHECK (25/25), 59-EREG-COMPARE (24/24); tests/test_ems_v2_verify_record.py (41 nodes), tests/test_ems_v2_pin_copy.py (51 nodes)"]
affects: [60, 61]
key-files: {created: [59-07-SUMMARY.md], modified: [59-DISPATCH-CHECK.py.txt, 59-COPY-PRECHECK.py.txt, 59-EREG-COMPARE.py.txt, tests/test_ems_v2_verify_record.py, tests/test_ems_v2_pin_copy.py]}
key-decisions: ["R59E-02 P4a recorded as measured", "R59E-03 CR-stripped comparison for the Task 3 multi-line clause"]
requirements-completed: []
completed: 2026-11-21
---

Dispatch rule: .planning/v6.4-DISPATCH-RULE.md

# Phase 59 Plan 07: gap closure of WR59-01..09 Summary

**The nine review warnings are closed additively in the three committed checks and the two v6.4 tests (R59E-01, "Gap-close all 9 warnings (Recommended)"). Every existing gate holds on the real tree:
- dispatch check `PROBLEMS 0` at HEAD and at the five recorded historical ends;
- copy precheck `PROBLEMS 0`;
- EREG `CHANGES 0`;
- both test files 92 passed;
- POST_ROW_FILES 268 passed, 0 red;
- run B 348 passed, no node change.**

`requirements-completed` is empty, because this plan only strengthens the checks behind requirements EGOV-01, EVER-01,
EPIN-01 and EREG-01; it does not complete one.

## Ruling and commits

- **R59E-01** (59-RULINGS-EXECUTE.md, 5aa0e4add0): "Gap-close all 9 warnings (Recommended)".
- **PLAN_BASE = P0:** `eaa8fd8b2b2d954ae7f07129cccb3ce8f8b3cec5`.
- **C1** `629263298bfa17b3c54129a6953167c945b82362`: 59-DISPATCH-CHECK (segment E1).
- **R59E-02 ruling commit** `993e11c298abbdcc8b3b0d9559393f8d2166331b`: 59-RULINGS-EXECUTE.md only, committed by the
  orchestrator between C1 and C2.
- **C2** `8054ae97180682c8ccca0ca16698f2ed82460076`: 59-COPY-PRECHECK (segment E2).
- **C3** `e84c75c5b577f1606a3222e1e4919b23b7119c3e`: 59-EREG-COMPARE (segment E2).
- **C4** `8f4e0b48b8a85ad555ba109633d29be4c2492dd2`: tests/test_ems_v2_verify_record.py (segment E3).
- **C5** `a770dd7509d012656652350f7c6d74f2ff3489e3`: tests/test_ems_v2_pin_copy.py (segment E3).
- **C6:** this SUMMARY (segment T6, orchestrator).

## Disposition

| Finding | Fix | Named check (measured) |
|---|---|---|
| WR59-01 | D9 whole-tree diff outside .planning/, added paths checked against the plans' files_modified, R59-01 manifest exception kept | dispatch self-test s62-s64; real tree `PROBLEMS 0` |
| WR59-02 | D4.extra: no line beyond the six prefix lines | s36; RED P1 BEFORE NOT_CAUGHT, AFTER CAUGHT |
| WR59-03 | D4.form: `..`, absolute, backslash and non-normalised paths rejected; cat-file "missing" told apart from other failures (IN59-09) | s37; RED P2 |
| WR59-04 | D3.census over every `*PLAN.md` under 59/60/61(.n) dirs, judged by plan_like; no numeric pin | s23, s41, s65, s66, s68-s71 and the census control; RED P6; history ends `PROBLEMS 0` |
| WR59-05 | D1.pin (ruled-section sha256 pins, read at the checked revision) and D1.rev | s8, s9; RED P7 |
| WR59-06 | sub-rule gating and strict armed/disarmed/restored triples in all three checks | `SELF-TEST 89/89`, `25/25`, `24/24` and their COVERAGE lines; RED P3, P4b-e, P5, K7a/b, CD0 |
| WR59-07 | per-sub-rule load-bearing cases in both test files, plus coverage tests | 27 + 29 cases; 41 and 51 nodes; RED T4, T5, VD0, R1-R4, PD0 |
| WR59-08 | EREG FORMAT on no runs, no nodes, an unknown header, or a `# final:` disagreeing with the counts; new FINAL leg | e1-e18; RED E1-E4, E6, ED0 |
| WR59-09 | duplicate keys and second sections in the verify record are problems | the second-Results test and the T1/T2 cases; RED T1, T2 |

## Self-test totals at C5

- **Dispatch check:** `COVERAGE OK sub-rules=58 mutated=57 unreachable=1`, `SELF-TEST 89/89`.
- **COPY-PRECHECK:** `COVERAGE OK sub-rules=13 mutated=13 unreachable=0`, `SELF-TEST 25/25`.
- **EREG-COMPARE:** `COVERAGE OK sub-rules=17 mutated=17 unreachable=0`, `SELF-TEST 24/24`.

## Gates at C5 (segment T6, orchestrator)

- Dispatch check `--end HEAD`:

  ```
  PLANS 7
  PROBLEMS 0
  ```

- Dispatch check at the five recorded historical ends:
  - `4bb17d4313789856ac8ffb3ace0a8f7509944df5`: `PLANS 6` ... `PROBLEMS 0`
  - `795b89251c533b47b0be2078ac3ad66b2fe8a535`: `PLANS 6` ... `PROBLEMS 0`
  - `b550b895233c569e1c0987eb8eb8ec8aefa472ca`: `PLANS 6` ... `PROBLEMS 0`
  - `544f0117793e12b113454f1cd929e1c619be5766`: `PLANS 6` ... `PROBLEMS 0`
  - `31f0771a676c9163d6d424363d5151b072819868`: `PLANS 6` ... `PROBLEMS 0`
- COPY-PRECHECK on the copy: `PROBLEMS 0`. EREG-COMPARE, baseline against phase-end: `CHANGES 0`.
- SC4 MDRT diff since 2237ab9d23: exactly `M	tests/suite_shards.json`. Since PLAN_BASE, the manifest, pyproject.toml, CLAUDE.md, .gitignore, ROADMAP, STATE and REQUIREMENTS are unchanged.
- Both test files: `PYTEST_EXIT=0`, `92 passed in 10.77s`. That is 41 + 51 = 92 nodes.
- POST_ROW_FILES (background): `PYTEST_EXIT=0`, `268 passed in 351.72s (0:05:51)`, with 0 FAILED or ERROR lines. This matches the 59-05 baseline of 268 passed and 0 red.
- Run B again (background): `PYTEST_EXIT=0`, `348 passed in 286.65s (0:04:46)`.
- The node comparison:

  ```
  RUNB-BASE 348 RUNB-NEW 348
  RUNB-CHANGES 0
  ```

- Process counts before each run (F, R, B): all `0`.

## RED evidence (in memory; no RED commit)

### 59-07-red-dispatch.txt

```
BEFORE P1 NOT_CAUGHT
BEFORE P2 NOT_CAUGHT
BEFORE P3 NOT_CAUGHT
BEFORE P4a CAUGHT
BEFORE P4b NOT_CAUGHT
BEFORE P4c NOT_CAUGHT
BEFORE P4d NOT_CAUGHT
BEFORE P4e NOT_CAUGHT
BEFORE P5 NOT_CAUGHT
BEFORE P6 NOT_CAUGHT
BEFORE P7 NOT_CAUGHT
AFTER P1 CAUGHT
AFTER P2 CAUGHT
AFTER P3 CAUGHT
AFTER P4a CAUGHT
AFTER P4b CAUGHT
AFTER P4c CAUGHT
AFTER P4d CAUGHT
AFTER P4e CAUGHT
AFTER P5 CAUGHT
AFTER P6 CAUGHT
AFTER P7 CAUGHT
```

### 59-07-red-copy.txt

```
BEFORE K7a NOT_CAUGHT
BEFORE K7b NOT_CAUGHT
BEFORE CD0 NOT_CAUGHT
AFTER K7a CAUGHT
AFTER K7b CAUGHT
AFTER CD0 CAUGHT
```

### 59-07-red-ereg.txt

```
BEFORE E1 NOT_CAUGHT
BEFORE E2 NOT_CAUGHT
BEFORE E3 NOT_CAUGHT
BEFORE E4 NOT_CAUGHT
BEFORE E6 NOT_CAUGHT
BEFORE ED0 NOT_CAUGHT
AFTER E1 CAUGHT
AFTER E2 CAUGHT
AFTER E3 CAUGHT
AFTER E4 CAUGHT
AFTER E6 CAUGHT
AFTER ED0 CAUGHT
INFO E5 [] []
```

### 59-07-red-verify.txt

```
BEFORE T1 NOT_CAUGHT
BEFORE T2 NOT_CAUGHT
BEFORE T4 NOT_CAUGHT
BEFORE T5 NOT_CAUGHT
BEFORE VD0 NOT_CAUGHT
AFTER T1 CAUGHT
AFTER T2 CAUGHT
AFTER T4 CAUGHT
AFTER T5 CAUGHT
AFTER VD0 CAUGHT
```

### 59-07-red-pin.txt

```
BEFORE R1 NOT_CAUGHT
BEFORE R2 NOT_CAUGHT
BEFORE R3 NOT_CAUGHT
BEFORE R4 NOT_CAUGHT
BEFORE PD0 NOT_CAUGHT
AFTER R1 CAUGHT
AFTER R2 CAUGHT
AFTER R3 CAUGHT
AFTER R4 CAUGHT
AFTER PD0 CAUGHT
```

## Deviations

1. **P4a (R59E-02, "Record as measured, go on (Recommended)").** The plan pre-registered P4a as NOT_CAUGHT before the fix.
   - Measured, the old check already caught it: mutant m11, `SELF-TEST 17/18`. The reviewer's own probe showed the same.
   - It is recorded as `BEFORE P4a CAUGHT`, `AFTER P4a CAUGHT`. The pre-registered expectation was wrong; the check was
     not.
   - Information only: the D4 half of P4a was NOT_CAUGHT before and is CAUGHT after, by s30.
   - The Task 2 verify was run with only P4a taken out of its loop, and printed `TASK2_OK`.
2. **Chain (orchestrator-caused).** The R59E-02 ruling commit `993e11c298` sits between C1 and C2.
   - The Task 3 verify ran with exactly one clause replaced: `C2^ = C1` became `C2^ = R`, `R^ = C1`, with R touching
     only 59-RULINGS-EXECUTE.md.
   - In the Task 6 verify, the "exactly six paths since PLAN_BASE" clause ran with that same file added as a seventh
     expected path.
   - Both substitutions are saved and diffed in SCRATCH.
3. **The CRLF clause (R59E-03, "Compare with CRs stripped (Recommended)").** Python's stdout on Windows is CRLF.
   - The Task 3 clause comparing EREG-COMPARE's three output lines with a multi-line printf therefore cannot match. With
     the CRs stripped, the output equals the expected lines (measured with od).
   - The clause ran as `tr -d '\r' < <file>`, and the Task 3 verify printed `TASK3_OK`. A first attempt wrote a raw CR
     byte, which Git Bash ignores; it was regenerated with the escape.
   - The question also said Task 6 had the identical clause. That was wrong. Task 6's one multi-line printf builds the
     sorted path list from git's LF output, so no CR substitution was needed there.
   - R59E-03 was committed alone after this SUMMARY, so that no commit would sit between C3 and C4.
4. **Executor notes from segments E1-E3, as reported:**
   - E1 fixed a literal U+FEFF that the Edit tool wrote, before commit.
   - E2 adds an `M-TABLE SELF-TEST 9/9` or `6/6` tally line, so the guarded plan-base literals and Compares survive.
   - E3 put four literal gates on single lines, so the coverage regex sees them.
   - Every mutant and case gave its pre-registered sid set; none was rebuilt.

## Info status

- **Touched:** IN59-07's third bullet (K7 check-ignore and autocrlf mutants), IN59-09 (cat-file "missing" told apart
  from other failures) and IN59-04's O3 ordering branch.
- **Kept as information:** IN59-01 (D4.manifest_line, unreachable, shown in COVERAGE), IN59-02 (V4.abbrev, unmutated),
  IN59-03, IN59-04's sidecar O-rule, IN59-05, IN59-06 (skip reasons; probe E5 is INFO only), IN59-07's first two
  bullets, IN59-08 and IN59-10.

## Record note

The historical `SELF-TEST 18/18`, `9/9` and `6/6` lines in the 59-01..06 records will not reproduce with the new
self-tests (89/89, 25/25, 24/24). No test reads them. The plain dispatch check at the recorded ends does reproduce, as
measured above. D1.rev fires only on synthetic data, because `load` always reads the rulings at the checked revision.

## STATE.md restores


Every line of `59-07-state-restores.txt`, verbatim. None is RESTORED, so there is no displaced-bytes path:

```
UNCHANGED
UNCHANGED
UNCHANGED
UNCHANGED
UNCHANGED
```

## Re-review

Re-review to 59-REVIEW-R2.md (R59E-01) is the orchestrator's next step; not run here.
