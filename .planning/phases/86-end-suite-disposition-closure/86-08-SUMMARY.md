---
phase: 86-end-suite-disposition-closure
plan: 08
subsystem: planning-records
tags: [CDEND-01, CHECK86, WR-01, WR-02, WR-03, gap-closure, red-first]
requires: [86-07]
provides:
  - ".planning/phases/86-end-suite-disposition-closure/86-PREREG-CHECK.py.txt (CHECK86): R86 run-ruling headings parsed, unknown `## R<digits>-` headings and repeated ruling ids reported, pass-2 path rule reads both sides of a rename"
affects: [86-09 (CR-02 pass-2 red binding reads R86 Accept rulings through this parser), 86-REVIEW round 2]
tech-stack:
  added: []
  patterns:
    - "RUN_HEAD_RE = ^## (R8[36]-E\\d\\d[a-z]?) -- ; a section ends at the next `## ` line; ids collected before any section is judged"
    - "GITF name_status runs git show --name-status --no-renames; touched paths are every tab field after the status"
key-files:
  created:
    - .planning/phases/86-end-suite-disposition-closure/86-08-SUMMARY.md
  modified:
    - .planning/phases/86-end-suite-disposition-closure/86-PREREG-CHECK.py.txt
key-decisions:
  - "R83 and R86 run-ruling headings are both accepted: the existing self-test cases are numbered R83, Phase 86 files use R86 (planner pick, not a ruling)"
  - "A repeated ruling id skips every section carrying it, not only the later ones (planner pick, not a ruling)"
requirements-completed: []
requirements-contributed: [CDEND-01]
duration: 20min
completed: 2026-12-14T16:40:00Z
---

# Phase 86 Plan 08: CHECK86 gap fixes WR-01, WR-02 and WR-03 Summary

CHECK86 now reads Phase 86 run rulings (`## R86-E.. -- `) and reports any other `## R<digits>-` heading. It reports a
ruling id that heads more than one section and uses neither section, so `--check-rerun` can no longer let the last
one win. The pass-2 freeze path rule now sees both sides of a rename: the seam runs `--no-renames`, and every
tab-separated path field is checked. All three fixes were written RED first. All 83 cases from 5efaa0aeae still
print `ok` under their unchanged names.

## Commits and hashes

| Name | Commit | Content |
|------|--------|---------|
| C86-G2 | 2b8e5a696dca1b6bdfb16e438eff85d9de2958df | CHECK86 alone (`M .planning/phases/86-end-suite-disposition-closure/86-PREREG-CHECK.py.txt`) |

- CHECK86 sha256 at C86-G2: `8acb9f637b854cc2082998a6cb08fc2bf41679e81b952775d1040b17f6bd1e0f`
  (at 5efaa0aeae it was `29cb87e36e928177b75ad3ceca76f63b1d2476fc6878d1ebc3035412c9d4c31e`).
- Step 0 (`C:/temp/v72-p86/86-08-start.txt`): PLAN_BASE 458ac2fe2c, N0 266, PLAN / END72 / SIT86 / CHECK86 sha256 all
  EQUAL, FROZEN=0, PROCESS 0.

## Fix table

| Finding | Rule | Cases | Disarm |
|---------|------|-------|--------|
| WR-01 (R86-V03) | `RUN_HEAD_RE` accepts `R8[36]-E`; any other `## R<digits>-` heading is `run-rulings: heading is not a run-ruling heading: ...` (P86.ruling_malformed downstream) | a `run rulings: an R86-E section is parsed`, b `run rulings: an unknown R heading is reported`, c `classify: an R86 Accept on a new red is not a finding`, d `rerun: the R86 rulings built through the parser equal the literal cases` | D1 KILLED a, c, d; D2 KILLED b |
| WR-02 (R86-V03) | `run-rulings: <id> heading seen more than once`; every section with that id is skipped | e `run rulings: one id on two sections is reported and neither is used`, f `rerun: a repeated ruling id does not let the last one win` | D3 KILLED e, f |
| WR-03 (R86-V04) | `GITF["name_status"]` runs `--no-renames`; `record_problems` and `run_freeze_pass2` check `x.split("\t")[1:]` | g `pass-2: a rename out of tests/ into an allowed path`, h `freeze --pass 2: refused over a rename out of tests/`; real seam over e3a31e3737 prints `NS_R 0`, `NS_D 1`, `NS_A 1` | D4 KILLED g; D5 SURVIVED (see Deviations); D4+D5 KILLED g, h |

## RED (before any rule code)

`C:/temp/v72-p86/86-08-selftest-red.txt`, EXIT=1, 0 ImportError/SyntaxError/NameError/Traceback, `OLD 83 RED_MISSING []`:

```
FAIL run rulings: an R86-E section is parsed: got [] want ['R86-E01=Accept:tests/t_x.py::test_new_red']
FAIL run rulings: an unknown R heading is reported: got [] want ['not refused']
FAIL classify: an R86 Accept on a new red is not a finding: got ['P86.red_unregistered'] want []
FAIL rerun: the R86 rulings built through the parser equal the literal cases: got ['differs'] want ['equal']
FAIL run rulings: one id on two sections is reported and neither is used: got ['R83-E01', 'R83-E01'] want ['run-rulings: R83-E01 heading seen more than once']
FAIL rerun: a repeated ruling id does not let the last one win: got [] want ['P86.rerun_mismatch']
FAIL pass-2: a rename out of tests/ into an allowed path: got [] want ['P86.pass2_paths']
FAIL freeze --pass 2: refused over a rename out of tests/: got ['FREEZE_OK'] want ['NOT_OK']
SELF-TEST 83/91
```

## GREEN

`C:/temp/v72-p86/86-08-selftest.txt`: EXIT=0, `SELF-TEST 91/91`, 0 `^FAIL` lines, `GREEN_MISSING []`. File checks:
`LONG 0 TAB 0 CR 0`, ASCII only.

## Reviewer probe p3_check86.py

- Before (`86-08-pre-p3.txt`): `PRE_P3_SAME True 11` against `review86/p3_check86.out`; all 11 PROBE lines `ok`,
  `SELF-TEST 94/94`.
- After (`86-08-post-p3.txt`): `SELF-TEST 97/102`.

```
ok PROBE-A, ok PROBE-B, ok PROBE-C, ok PROBE-D, ok PROBE-E
FAIL PROBE-F pass-2 record: a rename out of tests/ into an allowed path: got ['P86.pass2_paths'] want []
FAIL PROBE-F2 --freeze --pass 2 over the same rename: got ['NOT_OK'] want ['FREEZE_OK']
FAIL PROBE-G one ruling id on two sections: got ['run-rulings: R83-E01 heading seen more than once'] want [...]
FAIL PROBE-H an R86-E01 section is neither parsed nor reported: got ['parsed 1', 'problems 0'] want [...]
FAIL PROBE-H2 classify: the developer's R86 Accept is invisible: got [] want ['P86.red_unregistered']
ok PROBE-I ledger entry without evidence
```

## Disarm legs (in memory only, `C:/temp/v72-p86/86-08-disarm.txt`)

```
DISARM D1 KILLED ['run rulings: an R86-E section is parsed', 'classify: an R86 Accept on a new red is not a finding', 'rerun: the R86 rulings built through the parser equal the literal cases']
DISARM D2 KILLED ['run rulings: an unknown R heading is reported']
DISARM D3 KILLED ['run rulings: one id on two sections is reported and neither is used', 'rerun: a repeated ruling id does not let the last one win']
DISARM D4 KILLED ['pass-2: a rename out of tests/ into an allowed path']
DISARM D5 SURVIVED
DISARM D4+D5 KILLED ['pass-2: a rename out of tests/ into an allowed path', 'freeze --pass 2: refused over a rename out of tests/']
```

## Gate at C86-G2

| Gate | Exit | Line |
|------|------|------|
| CHECK86 `--self-test` | 0 | `SELF-TEST 91/91` |
| CHECK86 `--check-record PH/86-PREREG.json` | 2 | `REFUSED ... 86-PREREG.json is added by 0 commits, needs exactly 1` (no committed record; fail-closed path) |
| END72 `--self-test` | 0 | `SELF-TEST 87/87` |
| SIT86 `--self-test` | 0 | `SELF-TEST 80/80` |
| SIT86 `--check-record ... --rev 25d5251c83` | 0 | `UNRULED 0`, `PROBLEMS 0` |

Credential sweep (`86-08-keysweep.txt`): `EXIT=0`, `1 passed`. FROZEN=0. Porcelain 266 after C86-G2.

## Heading acceptance: R83 and R86

Planner pick (not a ruling): `parse_run_rulings` accepts `## R83-E..` and `## R86-E..` headings. R83 stays because
the existing self-test cases are numbered in that space. Phase 86 run-rulings files use R86. Any other
`## R<digits>-` heading is reported.

## Deviations from Plan

**1. D5 SURVIVED (acceptance criterion "every one of D1..D5 is KILLED" not met as stated).**
- **Found during:** Task 2, disarm legs.
- **Measured:** with only the `run_freeze_pass2` path loop put back to `x.split("\t")[-1]`, case h still prints `ok`.
  `run_freeze_pass2` calls `record_problems` on the same seam, and the fixed rule there already gives
  `P86.pass2_paths`, so FREEZE_OK is withheld. The two copies of the rule cover each other for h.
- **What was done:** nothing in CHECK86 changed for this; no want was changed and no case was added. A supplementary
  in-memory leg `D4+D5` (both loops put back) was added to `86-08-disarm.py` as evidence; it KILLS g and h. D4 alone
  KILLS g. The D5 rule stays as defence in depth for the freeze mode's own `ns_ok` line.
- Not in the plan's STOP list; reported here for the orchestrator to judge.

**2. Credential sweep time.** It passed in 1.14 s, against 78.96 s in 86-07. The result line is `1 passed` with
EXIT=0. The difference is recorded, not explained.

## Not touched

Not touched: CR-02 (86-09), WR-05, IN-01..IN-08 (PROBE-I stays ok), 86-REVIEW-SIT IN-01..06. Also not touched:
SIT86, END72, STATE.md, ROADMAP.md, REQUIREMENTS.md.

## Self-Check: PASSED

- C86-G2 2b8e5a696d exists, name-status `M` CHECK86 only.
- `C:/temp/v72-p86/86-08-{start,before-selftest,old-cases,pre-p3,selftest-red,selftest,post-p3,ns,disarm,keysweep}.txt`
  and the five `86-08-gate-*.txt` files exist.
