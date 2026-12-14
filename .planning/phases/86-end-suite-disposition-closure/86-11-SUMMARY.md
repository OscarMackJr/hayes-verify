---
phase: 86-end-suite-disposition-closure
plan: 11
subsystem: planning-records
tags: [CDEND-01, CHECK86, R2-CR-02, R2-IN-02, gap-closure, red-first]
requires: [86-10]
provides:
  - ".planning/phases/86-end-suite-disposition-closure/86-PREREG-CHECK.py.txt (CHECK86): every expected_red scope bound in every record kind (record gate, RR comparison, --classify); one shared pass-2 path helper pass2_touched"
affects: [86-12, 86-REVIEW round 3]
tech-stack:
  added: []
  patterns:
    - "record_problems: a pass-1 record's expected_red entry whose scope is not pass-1 is P86.record"
    - "check_record(path, at, gitf, derive=None): compares every entry that is not a pass-2 red of a pass-2 record"
    - "classify83: red_scopes per record kind; a disallowed entry is skipped and judged as an unlisted node"
    - "pass2_touched(ns_lines): the one pass-2 path rule, used by record_problems and run_freeze_pass2"
key-files:
  created:
    - .planning/phases/86-end-suite-disposition-closure/86-11-SUMMARY.md
  modified:
    - .planning/phases/86-end-suite-disposition-closure/86-PREREG-CHECK.py.txt
key-decisions:
  - "check_record takes a derive seam so the RR comparison is testable without a git call (planner pick, not a ruling)"
  - "classify83 skips an expected_red entry whose scope the record kind does not allow; the red then falls to P86.red_unregistered or P86.new_not_passed (planner pick, not a ruling)"
  - "the reviewer's alternative (drop the record-kind condition in derived_problems) is not taken (planner pick, not a ruling)"
requirements-completed: []
requirements-contributed: [CDEND-01]
duration: 20min
completed: 2026-12-14T17:58:00Z
---

# Phase 86 Plan 11: CHECK86 round-2 gap fixes (R2-CR-02, R2-IN-02) Summary

A pass-1 pre-registration can no longer exempt a red by giving it a scope other than `pass-1`. The record gate
reports it as `P86.record`. `--check-record` now includes it in the RR + R71-E1 comparison, and `--classify` stops
treating it as an exemption, so the red becomes `P86.red_unregistered`. The pass-2 path rule now lives in one helper,
`pass2_touched`, which both call sites use, so one disarm covers both. The fix was written RED first. All 107 cases
from C86-G3 still print `ok` under the same names and wants.

## Commits and hashes

| Name | Commit | Content |
|------|--------|---------|
| C86-G5 | d6c068d5be91cef6abb337f3efa24711f869af46 | CHECK86 only (`M .planning/phases/86-end-suite-disposition-closure/86-PREREG-CHECK.py.txt`) |
| SUMMARY | this commit | 86-11-SUMMARY.md only |

- CHECK86 sha256 before (C86-G3 bytes, unchanged through 86-10): `9061f5e048c899549c093922dcd2cf50700618dd72de70143c3832452478bb5e`
- CHECK86 sha256 after (C86-G5): `9c8aa7c111a4badea289ebd0b96f4f19be6bcdcb5568e6cc8431c98320b5cb4f`
- Step 0 (`C:/temp/v72-p86/86-11-start.txt`): PLAN_BASE 0e7803a9bb, N0 266, PLAN_SHA
  `73faaaea9ccf255111c9c694c780cda9c6f2b02541531e3fb0f143c344fc10dd`; CHECK86, END72
  (`31032086...e37e8f`, C86-G4) and SIT86 all `EQUAL`; FROZEN 0, STATE 0, PROCESS 0, NOREC 0, ANCHOR 1,
  PRE_R2_SAME True.

## Fix table

| Finding | Fix | Cases | Disarm |
|---------|-----|-------|--------|
| R2-CR-02 | `record_problems`: P86.record for a pass-1 record's non-pass-1 scope (`... is not allowed in a pass-1 record`) | 1 `record: pass-1 record with a pass-2-scoped red`, 2 `record: pass-1 record with an unknown scope` | D1 KILLED by 1, 2 |
| R2-CR-02 | `check_record`: `got` takes every entry except `two and scope == "pass-2"`; `derive` seam | 3 `check-record: a pass-1 record's pass-2-scoped red enters the RR comparison`, guard 4 `check-record: a pass-2 record's pass-2 red stays out of the RR comparison` | D2 KILLED by 3; D3 KILLED by 4 |
| R2-CR-02 | `classify83`: `red_scopes` skip | 5 `classify: a pass-1 record's pass-2-scoped red is not PRE`, 6 `classify: a pass-1 record's red with an unknown scope is not PRE`, guard 7 `classify: a pass-2 record's pass-2-scoped red is PRE` | D4 KILLED by 5, 6; D5 KILLED by 7 |
| R2-IN-02 | `pass2_touched(ns_lines)`, used by `record_problems` and `run_freeze_pass2` | 8 `pass-2: the touched-path helper reads both sides of a rename`, plus 86-08 `pass-2: a rename out of tests/ into an allowed path` and `freeze --pass 2: refused over a rename out of tests/` | D6 KILLED by all three |

Single copy: `SPLIT_LINES 1 HELPER_CALLS 3`; `D5_86_08_ANCHOR 0`. Format: `LONG 0 TAB 0 CR 0 NONASCII 0`.

## RED and GREEN

RED (`C:/temp/v72-p86/86-11-selftest-red.txt`, the 8 cases in, no fix code; error count 0, `OLD 107 RED_MISSING []`,
`ANCHOR_NOW 1`, porcelain 267):

```
FAIL record: pass-1 record with a pass-2-scoped red: got [] want ['P86.record']
FAIL record: pass-1 record with an unknown scope: got [] want ['P86.record']
FAIL check-record: a pass-1 record's pass-2-scoped red enters the RR comparison: got ['absent derive seam'] want ['PROBLEM P86.record expected_red differs from the RR + R71-E1 derivation']
FAIL check-record: a pass-2 record's pass-2 red stays out of the RR comparison: got ['absent derive seam'] want []
FAIL classify: a pass-1 record's pass-2-scoped red is not PRE: got [] want ['P86.red_unregistered']
FAIL classify: a pass-1 record's red with an unknown scope is not PRE: got [] want ['P86.red_unregistered']
FAIL pass-2: the touched-path helper reads both sides of a rename: got ['absent pass2_touched'] want ['a', 'b', 'c']
SELF-TEST 108/115
```

Case 7 was `ok` (guard). GREEN (`C:/temp/v72-p86/86-11-selftest.txt`): exit 0, `SELF-TEST 115/115`, no `FAIL`, all
107 old names present.

## Reviewer probe, real leg, disarms

- Before: `C:/temp/v72-p86/86-11-pre-r2.txt` byte-equal to `review86r2/r2_check86.out`: `PRE_R2_SAME True`.
- After (`C:/temp/v72-p86/86-11-post-r2.txt`), the changed lines:

```
REAL FAIL Q1 pass-1 record: self-declared red with scope pass-2 (record_problems): got ['P86.record'] want []
REAL FAIL Q1b pass-1 record: same through check_record: got ["PROBLEM P86.record expected_red tests/t_any.py::test_hidden_red scope 'pass-2' is not allowed in a pass-1 record", 'PROBLEM P86.record expected_red differs from the RR + R71-E1 derivation', 'PROBLEMS 2', 'rc 1'] want ['PROBLEMS 0', 'rc 0']
REAL FAIL Q1c classify: the self-declared pass-2-scoped red in a pass-1 record is PRE: got ['P86.red_unregistered'] want []
REAL ok Q1c' classify control: same red unregistered
REAL FAIL Q2 pass-1 record: self-declared red with scope 'whatever': got ['P86.record'] want []
REAL ok Q6 freeze --pass 2 rename, record_problems stubbed to []
REAL SELF-TEST 117/131
```

  The Q3, Q4 (seven lines), Q5 and Q7 lines are unchanged: `PROBE_LINES_OK 17`. The D5 leg then stops on
  `AssertionError` (`assert s != src`), because the `run_freeze_pass2` copy it targets no longer exists. The
  probe's exit is 1, as the plan expects.
- `REAL_SAME`: `C:/temp/v72-p86/86-11-real.txt` is byte-equal to `86-09-real.txt` (`REAL TMO 2 ABS 3 SKIPS 1 WATCH 1
  BASE79 9997 PROBS 0`, `EQUAL_83 True`, `REAL_DERIVED_PROBLEMS 0`).
- Disarms (`C:/temp/v72-p86/86-11-disarm.txt`, in memory only):

```
DISARM D1 KILLED ['record: pass-1 record with a pass-2-scoped red', 'record: pass-1 record with an unknown scope']
DISARM D2 KILLED ["check-record: a pass-1 record's pass-2-scoped red enters the RR comparison"]
DISARM D3 KILLED ["check-record: a pass-2 record's pass-2 red stays out of the RR comparison"]
DISARM D4 KILLED ["classify: a pass-1 record's pass-2-scoped red is not PRE", "classify: a pass-1 record's red with an unknown scope is not PRE"]
DISARM D5 KILLED ["classify: a pass-2 record's pass-2-scoped red is PRE"]
DISARM D6 KILLED ['pass-2: a rename out of tests/ into an allowed path', 'freeze --pass 2: refused over a rename out of tests/', 'pass-2: the touched-path helper reads both sides of a rename']
D5_86_08_ANCHOR 0
```

## Gate at C86-G5

| Command | Exit | Line |
|---------|------|------|
| CHECK86 `--self-test` | 0 | `SELF-TEST 115/115` |
| CHECK86 `--check-record PH/86-PREREG.json` | 2 | `REFUSED ... is added by 0 commits` (fail-closed) |
| END72 `--self-test` | 0 | `SELF-TEST 98/98` |
| END72 `--rehearse` | 0 | `REHEARSE_OK` |
| SIT86 `--self-test` | 0 | `SELF-TEST 80/80` |
| SIT86 `--check-record ... --rev 25d5251c83` | 0 | `UNRULED 0`, `PROBLEMS 0` |

Credential sweep `test_no_real_credential_or_key_material_in_the_repository`: `EXIT=0`, `1 passed`.
Recurrence test (`tests/test_planning_record_frontmatter.py`): run after this commit, to
`C:/temp/v72-p86/86-11-post.txt`.

## T-86-96 annotation

T-86-96 (86-08-PLAN.md) states 'Disarms D4 and D5 `KILLED`'. That was false as written: D5 SURVIVED (86-08-SUMMARY.md
deviation 1; 86-REVIEW-R2.md R2-IN-02), because `run_freeze_pass2` also called `record_problems` on the same seam.
Since C86-G5 there is one helper, `pass2_touched`; the D5 copy does not exist, and the helper disarm (86-11 D6) is
KILLED by both 86-08 rename cases. 86-08-PLAN.md is not edited.

## Planner picks and limits

- The `derive` seam of `check_record` (planner pick (not a ruling)).
- The `red_scopes` skip in `classify83`: a skipped red falls to `P86.red_unregistered`/`P86.new_not_passed`
  (planner pick (not a ruling)).
- Not taking the reviewer's alternative, dropping the record-kind condition in `derived_problems` (planner pick (not
  a ruling)).
- R86-G02 stands as ruled (new79 and the shard field are not re-derived).
- Orchestrator pick (not a ruling): the context stop was applied at 85% on the monitor, against a baseline that
  starts near 65%. It was not reached.

## Deviations from Plan

- To keep the key-link pattern `not allowed in a pass-1 record` on one source line under the 100-column limit, the
  record_problems message is built from a local `why` string. The output text is exactly the § Design decisions
  text, and probe Q1b's pre-registered got matches byte for byte.

Otherwise none. No STOP rule fired.

## Not touched

R2-WR-03 (86-12), R2-IN-01 and R2-IN-03 (carried; probe Q4/Q5 unchanged), 86-REVIEW.md IN-01..IN-08 (open; PROBE-I
unchanged), END72, SIT86. STATE.md, ROADMAP.md and REQUIREMENTS.md are not touched. No requirement is ticked.

## Self-Check: PASSED

C86-G5 d6c068d5be is in the log, and CHECK86 on disk hashes to
`9c8aa7c111a4badea289ebd0b96f4f19be6bcdcb5568e6cc8431c98320b5cb4f`. Every `C:/temp/v72-p86/86-11-*` output named
above exists.
