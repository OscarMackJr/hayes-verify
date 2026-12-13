---
phase: 85-suite-precheck-code-fixes
plan: 05
subsystem: 84-sitting-check
tags: [CDFIX-04, SIT84, WR-03, WR-04, IN-03, IN-05, self-test]
requires: [85-04]
provides:
  - ".planning/phases/84-records-recurrence-check-disposition-sitting/84-SITTING-CHECK.py.txt: Question-as-asked compared with the packet QUESTION (WR-03, new sub-id S.question); packet problems prepended and decline by option index 2 (WR-04); base heading header compared with the packet HEADER (IN-03); --check-record ... --rev <commit> over committed blobs (IN-05, SIT84 half)"
  - "seven new --self-test cases; SELF-TEST 46/46"
affects: [86]
tech-stack:
  added: []
  patterns:
    - "--rev reads sitting record and packet with git cat-file blob <commit>:<path> (argument list, cwd ROOT); unreadable blob prints REFUSED blob and returns 2"
key-files:
  created:
    - .planning/phases/85-suite-precheck-code-fixes/85-05-SUMMARY.md
  modified:
    - .planning/phases/84-records-recurrence-check-disposition-sitting/84-SITTING-CHECK.py.txt
key-decisions:
  - "WR-03 uses the new sub-id S.question, appended to SUBIDS (agent pick, research A5; no existing member edited)"
  - "the WR-04 plant relabels P84-01's OPTION 2 line inside the P84-01 entry slice, because the bare label occurs in many entries and once() needs a unique match"
requirements-completed: []
requirements-contributed: [CDFIX-04]
duration: 25min
completed: 2026-12-12
---

# Phase 85 Plan 05: SIT84 fixes for WR-03, WR-04, IN-03 and the SIT84 half of IN-05 Summary

SIT84 (`84-SITTING-CHECK.py.txt`) is fixed in place and additively for four 84-REVIEW findings (D85-01, D85-02).
Each fix has a named in-memory `--self-test` plant that printed a `FAIL` line with no traceback before the fix. The 39
existing cases are unchanged and pass before and after. The ruled sitting record and packet still judge `PROBLEMS 0`.
IN-05 is now finished: its DEBT72 half landed in 85-04 (76a3b480e0), its SIT84 half here.

## Finding rows (raw material for Phase 86's table, D85-04)

| Finding | Fix | Fixing commit | RED commit | Named plant (self-test case) |
|---|---|---|---|---|
| WR-03 | `parse_sitting` collects `**Question as asked:** ` lines; `record_problems` reports `S.question` unless exactly one equals the packet entry's QUESTION (base and follow-up sections) | 482c3fa490 | ffbcc3f7ab | `WR-03 question rewritten`, `WR-03 question deleted` |
| WR-04 | `record_problems` starts with `packet_problems(packet_text)[0]`; a decline is option index 2 in `record_problems`, `tally` and `routes_lines` | 482c3fa490 | ffbcc3f7ab | `WR-04 record over a relabelled packet`, `WR-04 routes over a relabelled packet` |
| IN-03 | a base heading's `header "..."` must equal the packet entry's HEADER (replaces the 1-12 character regex); a missing entry stays `S.section_id` | 482c3fa490 | ffbcc3f7ab | `IN-03 header drift` |
| IN-05 (SIT84 half; finished) | `--check-record <sitting> --packet <packet> --rev <commit>` reads both files by `git cat-file blob`; unreadable blob prints `REFUSED blob <path> at <commit>`, exit 2; USAGE and header comment updated | 482c3fa490 | ffbcc3f7ab | `IN-05 --rev reads committed blobs`; regression guard `interpreter guard, --rev mode` |

## Agent pick

- `S.question` is a new `SUBIDS` member (research A5). It is an agent pick, not a developer ruling. It was appended;
  the existing 14 members and their order are unchanged.

## RED and GREEN (verbatim)

RED, `$SP/85-05-red.txt`, exit 1, `Traceback` count 0, `ok` count 40:

```
FAIL WR-03 question rewritten: got [] want ['S.question']
FAIL WR-03 question deleted: got [] want ['S.question']
FAIL WR-04 record over a relabelled packet: got [] want ['packet-checked']
FAIL WR-04 routes over a relabelled packet: got ['ROUTES 0', 'rc 0'] want ['REFUSED the record check is not clean', 'rc 1']
FAIL IN-03 header drift: got [] want ['S.section_id']
FAIL IN-05 --rev reads committed blobs: got ['rc44 2', 'rc93 2', 'usage: --check-packet', 'usage: --check-packet <packet> | ...
SELF-TEST 40/46
```

GREEN, `$SP/85-05-green.txt`, exit 0, `Traceback` count 0, `FAIL` count 0: `SELF-TEST 46/46`.

## Figures as observed (pre-registered values; every one matched)

| Figure | Observed |
|---|---|
| `--self-test` before (BASE 5a377853f4) | `SELF-TEST 39/39`, exit 0 |
| RED | `SELF-TEST 40/46`, six FAIL lines (the first six new cases), 0 Traceback |
| `--self-test` after | `SELF-TEST 46/46`, exit 0 |
| `--check-record` 84-SITTING-RULINGS.md + 84-SITTING-PACKET.md, before and after | `ITEMS 16 ROWS 15 ASKS 1 ACCEPT 16 DECLINE 0 ROUTE85 0 ROUTE86 0 SECTIONS 16 UNRULED 0 PROBLEMS 0`, exit 0 |
| `--check-packet` | `ENTRIES 16 ROWS 15 ASKS 1 PROBLEMS 0`, exit 0 |
| `--routes` | `ROUTES 0`, exit 0 |
| `--rev 93e438c85c` | the same ten lines, `PROBLEMS 0`, exit 0 (`git diff --quiet 93e438c85c HEAD` over both files exits 0) |
| `--rev 4494856c24` | `REFUSED blob .planning/phases/84-records-recurrence-check-disposition-sitting/84-SITTING-RULINGS.md at 4494856c24`, exit 2 (packet blob exists, sitting record does not) |
| Committed record vs packet (`$SP/85-05-qh.txt`) | `SECTIONS 16 QLINES 16 QMATCH 16 HMATCH 16` |
| DEBT72 `--check-record` v7.2-RECORD-DEBT-RULINGS.md `--sitting` 84-SITTING-RULINGS.md | `RETIRED 4 OPEN 0`, `ITEMS 4`, `PROBLEMS 0`, exit 0 |
| Harness | `case(nm, got, want)`; SUBIDS fired-check loop at :605-609 (BASE), unchanged |
| Removed-case grep (`^-\s*case\(` vs BASE) | 0 |
| Porcelain | 266 after each commit |

## Deviations from Plan

1. **Lint cleanup in the fix commit.** `ruff check` on the edited file flagged three issues the fix introduced (an
   E501 header comment line, an unused unpacked `v` in `routes_lines` after the decline test moved to `idx`, and
   FURB188 on the `./` strip). All three were fixed in the same commit. The file now passes `ruff check`. No behaviour
   changed.
2. **WR-04 plant construction.** The plan names `once(<packet text>, <P84-01's option-2 label>, ...)`. The label
   `Decline -> Phase 85` occurs in many entries, so `once` would return None. The plant applies `once` to P84-01's
   `- OPTION 2: ` line inside the P84-01 entry slice, which is the same relabelling the plan describes. Its
   precondition (`packet_problems(bad)[0]` non-empty) is checked and passed.
3. **Small hardening in `--rev`.** A `<commit>` value that starts with `-` is refused as `REFUSED blob` (exit 2), so it
   is never handed to `git` as an option.

None of these touches an existing self-test case or SUBIDS member. There were no STOPs.

## Self-Check: PASSED

- ffbcc3f7ab (RED) and 482c3fa490 (fix) are in `git log`; the checker and this SUMMARY are on disk.
