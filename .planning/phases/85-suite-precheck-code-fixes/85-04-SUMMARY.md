---
phase: 85-suite-precheck-code-fixes
plan: 04
subsystem: v7.2-record-debt-check
tags: [CDFIX-04, DEBT72, WR-05, WR-06, WR-07, IN-05, self-test]
requires: [85-03]
provides:
  - ".planning/v7.2-RECORD-DEBT-CHECK.py.txt: offered labels anywhere are D.selection_copy (WR-05); state derived only from an exact offered label (WR-06); V71 FILES from the HEAD tree (WR-07); --check-record ... --rev <commit> over committed blobs (IN-05, DEBT72 half)"
  - "six new --self-test cases; SELF-TEST 30/30"
affects: [85-05, 86]
tech-stack:
  added: []
  patterns:
    - "measure(git_fn=None) seam so the WR-07 plant fails by value, not by TypeError"
    - "--rev reads record and sitting with git cat-file blob <commit>:<path>; unreadable blob prints REFUSED blob and returns 2"
key-files:
  created:
    - .planning/phases/85-suite-precheck-code-fixes/85-04-SUMMARY.md
  modified:
    - .planning/v7.2-RECORD-DEBT-CHECK.py.txt
key-decisions:
  - "WR-07 counts the already-filtered HEAD tree list `paths` (from tree_paths(head, .planning/phases), phase in 79-83, direct child) with fnmatchcase *KIND*.md, as a set"
  - "WR-06 takes the review's first fix (exact label match), not the alternative of invoking SIT84"
requirements-completed: []
requirements-contributed: [CDFIX-04]
duration: 20min
completed: 2026-12-12
---

# Phase 85 Plan 04: DEBT72 fixes for WR-05, WR-06, WR-07 and the DEBT72 half of IN-05 Summary

`.planning/v7.2-RECORD-DEBT-CHECK.py.txt` (DEBT72) is fixed in place and additively for four 84-REVIEW findings
(D85-01, D85-02). Each fix has a named in-memory `--self-test` plant, which printed a `FAIL` line with no traceback
before the fix. The 24 existing cases are unchanged and pass both before and after. The ruled record still judges
`PROBLEMS 0`. SIT84's half of IN-05 is left to 85-05.

## Finding rows (raw material for Phase 86's table, D85-04)

| Finding | Fix | Fixing commit | RED commit | Named plant (self-test case) |
|---|---|---|---|---|
| WR-05 | an offered label (`LABELS`: `Accept (Recommended)`, `Decline -> Phase 85`, `Decline -> Phase 86`) anywhere in the record is `D.selection_copy` | 76a3b480e0 | f2bb0e870f | `WR-05 unquoted label`, `WR-05 backticked label` |
| WR-06 | the state is derived only from `sel == "Accept (Recommended)"` (RETIRED) or `sel == "Decline -> Phase 85"` (OPEN); any other selection is `D.state` | 76a3b480e0 | f2bb0e870f | `WR-06 inexact selection` |
| WR-07 | V71 `FILES` is counted from the HEAD tree list, never `git ls-files` (the index) | 76a3b480e0 | f2bb0e870f | `WR-07 V71 from the HEAD tree` |
| IN-05 (DEBT72 half) | `--check-record <record> --sitting <sitting> --rev <commit>` reads both through `git cat-file blob` | 76a3b480e0 | f2bb0e870f | `IN-05 --rev reads committed blobs` (regression guard: `interpreter guard, --rev mode`) |

## RED and GREEN (verbatim)

RED (`$SP/85-04-red.txt`, exit 1, `grep -c Traceback` 0, `ok` count 25):

```
FAIL WR-05 unquoted label: got [] want ['D.selection_copy']
FAIL WR-05 backticked label: got [] want ['D.selection_copy']
FAIL WR-06 inexact selection: got [] want ['D.state']
FAIL WR-07 V71 from the HEAD tree: got ['FIGURE V71 FILES 99 DIFF_EXIT 0 FROZEN_EXIT 0'] want ['FIGURE V71 FILES 38 DIFF_EXIT 0 FROZEN_EXIT 0']
FAIL IN-05 --rev reads committed blobs: got ['rc 2', 'usage: --measure | --check-draft <record.md> | --check-record <record.md> --sitting <sitting.md> | --self-test'] want [...]
SELF-TEST 25/30
```

(The last FAIL line is cut at `want` here. The full line is in `$SP/85-04-red.txt`.)

GREEN (`$SP/85-04-green.txt`, exit 0, `grep -c Traceback` 0, `ok` count 30): `SELF-TEST 30/30`.

## Pre-registered figures, as observed

| Figure | Pre-registered | Observed before | Observed after |
|---|---|---|---|
| `--self-test` | 24/24 before, 30/30 after | `SELF-TEST 24/24` | `SELF-TEST 30/30` |
| RED run | 25/30, 5 FAIL, 0 Traceback | `SELF-TEST 25/30`, 5 FAIL, 0 Traceback | - |
| `--check-record` ruled record + sitting | RETIRED 4 OPEN 0 / ITEMS 4 / PROBLEMS 0, exit 0 | same, exit 0 | same, exit 0 |
| `--measure` V71 line | `FIGURE V71 FILES 38 DIFF_EXIT 0 FROZEN_EXIT 0` | same | same (the whole `--measure` output is byte-identical apart from line endings: `diff --strip-trailing-cr` is empty) |
| `--rev 93e438c85c` | four `PROBLEM D.state AUD71-<n> state 'UNRULED -- pending R84-0<n>' for selection 'Accept (Recommended)'`, RETIRED 0 OPEN 0, ITEMS 4, PROBLEMS 4, exit 1 | the same seven lines and exit 1, from scratch copies of the two blobs judged by the old checker (`$SP/85-04-pre-rev93.txt`) | the same seven lines, exit 1 (`$SP/85-04-rev93.txt`) |
| `--rev 1d6ed5a44f` | both blobs equal HEAD's; RETIRED 4 OPEN 0 / ITEMS 4 / PROBLEMS 0, exit 0 | the blob ids are equal to HEAD's (record 2a78cc293a, sitting 2f6fbf1221) | RETIRED 4 OPEN 0 / ITEMS 4 / PROBLEMS 0, exit 0 |
| Labels | acc/dec at self_test :471-472; the ruled record and the a80ff30636 draft hold neither `Accept` nor `Decline`; the R84-01..04 selections are exactly `"Accept (Recommended)"` | confirmed (grep counts 0 and 0; every `Selection (verbatim)` line in 84-SITTING-RULINGS.md reads `"Accept (Recommended)"`) | - |

Extra probe: `--rev 0000000000` prints `REFUSED blob .planning/v7.2-RECORD-DEBT-RULINGS.md at 0000000000` and returns 2.

Gates: `FROZEN84=0`. The removed-`case(` grep over `git diff -U0 <BASE> HEAD` prints `0`. Porcelain is 266 (PORC0)
after each commit. BASE is 1c3ebcb0f7 (`$SP/85-04-base.txt`).

## Deviations from Plan

**1. [Process] A stray `cat > /dev/null` blocked the fix-application command**
- **Found during:** Task 2
- **Issue:** The command that applied the edits started with a stray `cat > /dev/null`, which waited on stdin. The
  command then moved to the background.
- **Fix:** I stopped my own `cat` process (pid 870) by its pid. The Python edit script then ran as written and printed
  `ok`. I audited the resulting diff in full before running anything. The file content is unaffected.

No other deviations. No STOP was hit.

## Known Stubs

None.

## Self-Check: PASSED

- FOUND: .planning/v7.2-RECORD-DEBT-CHECK.py.txt; commits f2bb0e870f (RED) and 76a3b480e0 (fix) are in `git log`.
