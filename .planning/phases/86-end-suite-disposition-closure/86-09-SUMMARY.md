---
phase: 86-end-suite-disposition-closure
plan: 09
subsystem: planning-records
tags: [CDEND-01, CHECK86, CR-02, gap-closure, red-first]
requires: [86-08]
provides:
  - ".planning/phases/86-end-suite-disposition-closure/86-PREREG-CHECK.py.txt (CHECK86): --check-record and --freeze --pass 2 re-derive every exemption list at the record's add commit through the seam (P86.derived); pass-2 reds bind to an Accept run ruling"
affects: [86-REVIEW round 2 (86-REVIEW-R2.md)]
tech-stack:
  added: []
  patterns:
    - "derive_lists(at, gitf, c72) reads each source with gitf['show'](at, rel); an absent or unparseable source is one problem text and its key is left out"
    - "derived_problems(rec, at, gitf) is called last in record_problems, so no earlier problem moves"
key-files:
  created:
    - .planning/phases/86-end-suite-disposition-closure/86-09-SUMMARY.md
  modified:
    - .planning/phases/86-end-suite-disposition-closure/86-PREREG-CHECK.py.txt
key-decisions:
  - "Pass-2 reds bind to one Accept section of 86-RUN-RULINGS.md on the same node, read at the add commit (planner pick, not a ruling)"
  - "rederive and fix_items deleted (planner pick, not a ruling)"
  - "Self-test fixture: b1/b2 carry format-faithful synthetic sources built from the record's own lists (planner pick, not a ruling)"
requirements-completed: []
requirements-contributed: [CDEND-01]
duration: 25min
completed: 2026-12-14T16:46:00Z
---

# Phase 86 Plan 09: CHECK86 gap fix CR-02 (record re-derivation) Summary

CHECK86's record gate (`--check-record`, and `--freeze --pass 2`, which calls the same `record_problems`) now
re-derives every list that `--classify` treats as an exemption. Each list is read from its named committed source
at the record's add commit through the git seam. A self-declared entry, a dropped entry, a mismatch or an absent or
unreadable source is `P86.derived`. Pass-2-scoped reds must be bound to a developer Accept run ruling on the same
node. The fix was written RED first. All 91 cases from C86-G2 still print `ok` under unchanged names and wants.

## Commits and hashes

| Name | Commit | Content |
|------|--------|---------|
| C86-G3 | `080bc2f13678174dfdba4bbabab6259077f8cb1f` | CHECK86 alone; sha256 `9061f5e048c899549c093922dcd2cf50700618dd72de70143c3832452478bb5e` |
| SUMMARY | this commit | `86-09-SUMMARY.md` alone |

Base: `01759eb2260ebfcbe0c102b04b3dec96299fb1d0`, N0 266, plan sha256 `ef350862...011a543` EQUAL, CHECK86 at C86-G2
`8acb9f63...e1d0f` EQUAL, END72 `b4c00c46...cbf3a2` EQUAL, SIT86 `147d6a5a...c3857` EQUAL, `FROZEN=0`, process 0,
`NOREC 0` (`C:/temp/v72-p86/86-09-start.txt`).

## Fix table (CR-02, routed by R86-V02 "Gap plan in Ph 86 (Recommended)")

| Finding | List | Source read at AT | Rule | Cases |
|---------|------|-------------------|------|-------|
| CR-02 | `known_skips` | `scripts/suite_shard_tools.py`, `known_skips = {...}` by `ast.literal_eval` | sorted list equal | 1 |
| CR-02 | `expected_red_timeout_only` | `76-03-SUMMARY.md` `### Known env-bound timeouts` | node list equal; each entry id `DEMO0-TIMEOUT`, ruling `R80-13`, signature `subprocess.TimeoutExpired` | 2, 5 |
| CR-02 | `expected_absent` | `72-WREG-EXPECTED.txt` `# GONE <node> ## ... renamed to <fn> by` | `(node, renamed_to)` pairs equal | 3 |
| CR-02 | `watch` | `79-PREREG.json` `watch` | node list equal | 4 |
| CR-02 | `expected_gone79` | `final79(79-WREG-BASELINE.txt)`; the test file at AT | node in the baseline; `removed_by` 40-hex; `def <fn>(` no longer present | 6, 7, 8 (9 clean) |
| CR-02 | `predictions.gone79` | the record's `expected_gone79` | equal to its length | 10 |
| CR-02 | `predictions.param_ids` | the record's `expected_pass` | equal to the nodes containing `[` | 11 |
| CR-02 | any of the five sources | absent at AT | one problem text, key left out | 12 |
| CR-02 | pass-2 `expected_red` (well-formed reason) | `86-RUN-RULINGS.md` via `parse_run_rulings` | source is RUN_RULINGS; no parser problem names the id; exactly one section with that id, kind Accept, same node | 13, 15, 16 (14 clean) |

Case names, in order: `derived: self-declared known_skips entry`, `derived: self-declared timeout-only red`,
`derived: self-declared expected_absent`, `derived: self-declared watch entry`, `derived: a registered timeout-only
red dropped from the record`, `derived: gone79 node not in the 79 baseline`, `derived: gone79 removed_by is not a
commit id`, `derived: gone79 function still defined at the add commit`, `derived: a gone79 entry that meets every
rule is clean`, `derived: predictions.gone79 differs from expected_gone79`, `derived: predictions.param_ids differs
from the parametrised expected_pass nodes`, `derived: a source absent at the add commit`, `derived: self-declared
pass-2 red with no run ruling`, `derived: a pass-2 red bound to an Accept run ruling is clean`, `derived: a pass-2
red bound to a Fix run ruling`, `derived: a pass-2 red whose source is not the run rulings`.

## RED and GREEN

Before (`86-09-before-selftest.txt`, exit 0): `SELF-TEST 91/91`; 91 names in `86-09-old-cases.txt`.

RED (`86-09-selftest-red.txt`, exit 1), written before any derivation code, error count 0, `OLD 91 RED_MISSING []`:

```
FAIL derived: self-declared known_skips entry: got [] want ['P86.derived']
FAIL derived: self-declared timeout-only red: got [] want ['P86.derived']
FAIL derived: self-declared expected_absent: got [] want ['P86.derived']
FAIL derived: self-declared watch entry: got [] want ['P86.derived']
FAIL derived: a registered timeout-only red dropped from the record: got [] want ['P86.derived']
FAIL derived: gone79 node not in the 79 baseline: got [] want ['P86.derived']
FAIL derived: gone79 removed_by is not a commit id: got [] want ['P86.derived']
FAIL derived: gone79 function still defined at the add commit: got [] want ['P86.derived']
FAIL derived: predictions.gone79 differs from expected_gone79: got [] want ['P86.derived']
FAIL derived: predictions.param_ids differs from the parametrised expected_pass nodes: got [] want ['P86.derived']
FAIL derived: a source absent at the add commit: got [] want ['P86.derived']
FAIL derived: self-declared pass-2 red with no run ruling: got [] want ['P86.derived']
FAIL derived: a pass-2 red bound to a Fix run ruling: got [] want ['P86.derived']
FAIL derived: a pass-2 red whose source is not the run rulings: got [] want ['P86.derived']
FAIL no case fires P86.derived
SELF-TEST 92/107
```

GREEN (`86-09-selftest.txt`, exit 0): `SELF-TEST 107/107`, `^FAIL` count 0, `GREEN_MISSING []`.
`pass-2: pass-2 expected red without a reason` keeps its single want `["P86.reason_missing"]`.

## Reviewer probe p3 (`C:/temp/v72-p86/review86/p3_check86.py`)

Before (after 86-08, `86-08-post-p3.txt`): PROBE-A..E `ok` (CR-02 unreported), PROBE-F/F2/G/H/H2 `FAIL`, PROBE-I
`ok`, `SELF-TEST 97/102`.

After (`86-09-post-p3.txt`): PROBE-A, B, C, D, E, F, F2, G, H and H2 `FAIL` (reported); PROBE-I `ok`;
`SELF-TEST 108/118`.

## Real-value leg (`86-09-real.txt`, exit 0)

```
REAL TMO 2 ABS 3 SKIPS 1 WATCH 1 BASE79 9997 PROBS 0
EQUAL_83 True
REAL_DERIVED_PROBLEMS 0
```

## Load-bearing legs (`86-09-disarm.txt`, in memory only)

```
DISARM D1 KILLED ['derived: self-declared known_skips entry']
DISARM D2 KILLED ['derived: self-declared timeout-only red', 'derived: a registered timeout-only red dropped from the record']
DISARM D3 KILLED ['derived: self-declared expected_absent']
DISARM D4 KILLED ['derived: self-declared watch entry']
DISARM D5 KILLED ['derived: gone79 node not in the 79 baseline']
DISARM D6 KILLED ['derived: gone79 removed_by is not a commit id']
DISARM D7 KILLED ['derived: gone79 function still defined at the add commit']
DISARM D8 KILLED ['derived: predictions.gone79 differs from expected_gone79']
DISARM D9 KILLED ['derived: predictions.param_ids differs from the parametrised expected_pass nodes']
DISARM D10 KILLED ['derived: a source absent at the add commit']
DISARM D11 KILLED ['derived: self-declared pass-2 red with no run ruling', 'derived: a pass-2 red bound to a Fix run ruling', 'derived: a pass-2 red whose source is not the run rulings']
```

Line check: `LONG 0 TAB 0 CR 0`; `def rederive|fix_items` count 0.

## Gate at C86-G3 (`86-09-gate-*.txt`)

| Command | Exit | Line |
|---------|------|------|
| CHECK86 `--self-test` | 0 | `SELF-TEST 107/107` |
| CHECK86 `--check-record PH/86-PREREG.json` | 2 | `REFUSED ... is added by 0 commits, needs exactly 1` (fail-closed; no committed record) |
| END72 `--self-test` | 0 | `SELF-TEST 87/87` |
| END72 `--rehearse` | 0 | `REHEARSE_OK` |
| SIT86 `--self-test` | 0 | `SELF-TEST 80/80` |
| SIT86 `--check-record ... --rev 25d5251c83...` | 0 | `UNRULED 0`, `PROBLEMS 0` |

Credential sweep (`86-09-keysweep.txt`): `EXIT=0`, `1 passed`.

## Planner picks (not rulings)

- The pass-2 run-ruling binding: a pass-2 red is expected only through one Accept section of `86-RUN-RULINGS.md` on the
  same node, read at the add commit. Planner pick (not a ruling).
- The deletion of `rederive`/`fix_items` (v7.1-only, working-tree and subprocess readers). Planner pick (not a
  ruling). `Src`, `section_text` and `derive_red` are kept; `check_record` still compares pass-1 reds with
  `derive_red`.
- The fixture change in `b1`/`b2`: both return their dicts plus `**src1`, synthetic sources built from the record's
  own lists. Planner pick (not a ruling).

## Disclosed limits (ruled)

Ruled by the developer, R86-G02 "Accept limits, disclose (Recommended)" (`PH/86-GAP-RULINGS.md`). These are ruled,
disclosed limits that the round-2 review routes again:

- The new79 arithmetic is not re-derived. The v7.2 record has no `whole_collected` key; NEW79 is a
  measured-versus-registered count at `--classify`, not an exemption.
- The shard field of exemption entries is not judged.

## Deviations from Plan

1. **[Rule 1 - Bug] Lost space in the `outside = ...` line.** The case-insertion edit dropped the space after
   `outside =` (`outside ="C:/..."`). It was harmless to Python, and the RED run (`SELF-TEST 92/107`) ran with it, but
   it broke the reviewer probe's anchor. It was restored by an Edit before the GREEN run of record and the probe run.
   Found in Task 2; committed in C86-G3.
2. **Absent run rulings give one text.** The first GREEN run gave case 13 two `P86.derived` texts (the absent-file
   text plus a per-entry text). Per § Design decisions ("absent: one text"), the per-entry binding is skipped when
   the run-rulings file is absent at AT. No want changed.
3. **Case 14-16 blobs are bytes.** The table writes `{RUN_RULINGS: ruling_md(...)}`; the cases pass
   `ruling_md(...).encode()` so the seam returns bytes as the real `git show` does.

No STOP rule fired.

Not touched: WR-05, IN-01..IN-08 (PROBE-I stays ok), 86-REVIEW-SIT IN-01..06

## Finding-to-plan map (gap round)

| Finding | Plan |
|---------|------|
| CR-01 | 86-07 |
| WR-04 | 86-07 |
| WR-01 | 86-08 |
| WR-02 | 86-08 |
| WR-03 | 86-08 |
| CR-02 | 86-09 |

## Self-Check: PASSED

- C86-G3 `080bc2f136` present in `git log`; CHECK86 sha256 `9061f5e0...78bb5e` recorded in `86-09-start.txt`.
- All `C:/temp/v72-p86/86-09-*` outputs named above exist.
