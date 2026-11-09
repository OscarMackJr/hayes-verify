---
phase: 51-closing-gate-review-packet-governed-suite-blocking-ruling
plan: 20
subsystem: closing-gate tests (HGATE-04, HGATE-01)
tags: [gap-closure, code-review-round-4, CR51R4-W1, CR51R4-W2, CR51R4-I3, R51-67, R51-69]
requires: [51-19]
provides:
  - "tests/v61_closing_gate.py: SKELETON_PIN_ARMED, SKELETON_BLOB_IDS, skeleton_blob_id; pin clause in record_touched_in_history; I3 correction comment"
  - "tests/test_v61_closing_gate.py: SKELETON_PIN_CHECK_ARMED, three problem texts, skeleton_pin_problems, two tests"
  - "tests/test_v61_closing_packet.py: OWN_RULING_HEADING_ARMED, opens_own_ruling_heading, anchored-opening clause in _ruling_blocks, one test"
  - "$PH/51-20-REHEARSAL.py.txt"
affects: [51-08]
key-files:
  created:
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-20-REHEARSAL.py.txt
  modified:
    - tests/test_v61_closing_packet.py
    - tests/v61_closing_gate.py
    - tests/test_v61_closing_gate.py
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-REVIEW-PACKET.md
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-RED-OBSERVATIONS.md
decisions: []
metrics:
  completed: 2026-11-09
  tasks: 2
---

# Phase 51 Plan 20: Code review round 4 gap closure (CR51R4-W1, W2, I3) Summary

The skeleton record's accepted blob is now pinned by git blob id, so a legitimate re-render is no
longer read as a ruling. The pin is exact, it never unrules a ruled form, and a test checks it. A
ruling block now opens only at a heading that names the ruling as its own. All changes are
additive, under R51-67.

## Position

- P0 `fed1463946`, N0 `268`. S1 printed `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`.
- Authority lines (T-51-222), each printed `1`, before each task: `grep -cxF '## R51-67, code
  review round 4 dispositions (agent pick under the unattended instruction)'` and the two `awk`
  lines (`fix CR51R4-W1, W2 and`; `I3 in gap plan 51-20, additively. ...`).
- Commits:
  - `baca732b76` test(51-20): a ruling block opens only at a heading that names the ruling as its
    own (R51-67, CR51R4-W2). Files: M ledger, M `tests/test_v61_closing_packet.py`.
  - `e38061fee1` test(51-20): a pinned accepted skeleton blob is not a ruled form; the pin is
    checked; I3 correction (R51-67, CR51R4-W1, CR51R4-I3). Files: A `51-20-REHEARSAL.py.txt`,
    M ledger, M `51-REVIEW-PACKET.md`, M `tests/test_v61_closing_gate.py`, M
    `tests/v61_closing_gate.py`.

## Task 1 -- W2

- RED (stub returning True, the clause as comment lines only): `1 failed in 1.77s`, first
  assertion `AssertionError: ('## R51-59..R51-60, code review round 3 dispositions', 'R51-59')`.
- GREEN (4 verify node ids, background): `4 passed in 62.89s (0:01:02)`; after the lint fix,
  `4 passed in 59.92s`.
- Measured: armed openings for R51-59, R51-60, R50-07 and R44-95 as pre-registered. CR51R3-I1 via
  R51-59 is `unbound`, and via R51-60 True. The related split is 19/8/18 with problems `[]`, both
  armed and disarmed. The plant gives seven bindings armed `named, unbound, named, unbound, named,
  unbound, named` and seven `named` disarmed, with heading lists as pre-registered.
- Post-commit: whole packet test file `36 passed in 455.05s (0:07:35)`; line-length test
  `8 passed in 8.27s`; shard-3 `margin 364`.

## Task 2 -- W1, I3

- RED (empty-pin stub): `2 failed in 3.95s`. A1 failed with `assert
  '78ce3f1d16fc702c13e7116d41394fac60c14123' in frozenset()`. B0 failed with `Left contains one
  more item: "HEAD: the record is today's skeleton, but its blob is not pinned"`.
- Re-render: `git diff --numstat -- $PH/51-REVIEW-PACKET.md` printed `101	101`. All 101 removed
  lines cite `tests/v61_closing_gate.py at 8ea9841b26 by gate:`, and all 101 added lines cite
  `at 2785fc5cc3`.
- GREEN (5 verify node ids, background): `5 passed in 43.12s`. Whole gate test file: `40 passed in
  51.91s`.
- B2 self-check: `ok 'SKELETON armed-names-4863889d0d True disarmed []'`, `ok 'RULED
  armed-names-4863889d0d True disarmed []'`, `SELF-CHECK OK`, exit 0.
- 51-19 rehearsal: its four HEAD lines and four SIM lines `passed`, `SIM freeze f1f1f1f1f1
  committed [] ruled True`, `REHEARSAL OK`, exit 0.
- 51-20 rehearsal, exit 0, verbatim:

```text
HEAD test_a_pinned_skeleton_form_is_not_held_as_ruled passed
HEAD test_every_pinned_skeleton_blob_is_an_unruled_form_of_the_record passed
HEAD test_a_ruling_block_opens_only_at_its_own_heading passed
SIM freeze f1f1f1f1f1 committed [] ruled True
SIM test_a_pinned_skeleton_form_is_not_held_as_ruled passed
SIM test_every_pinned_skeleton_blob_is_an_unruled_form_of_the_record passed
RULED record PERFORMED
RULED test_a_ruling_block_opens_only_at_its_own_heading passed
GROWN rulings +14 own ['### R51-59, header "R3 warns"'] coarse 3 pair unbound split {'selection': 19, 'named': 8, 'unbound': 18} problems []
GROWN test_a_ruling_block_opens_only_at_its_own_heading passed
REHEARSAL OK
```

- Post-commit:
  - Byte check `True`. Packet sha256
    `62611e58ebd2ea4733d30cf6b1992a693fe57772fd184c3a608dfd4160ee4eb6`, 3723 lines.
  - Whole packet test file `36 passed in 495.75s (0:08:15)`. **T = 495.75 s** (for 51-08).
  - Items check `PROBLEMS 0` in the default, `--packet-table` and `--packet` modes, each exit 0
    when run unpiped.
  - B3 self-check: `ok 'PRE differs True raises none'`, `ok 'POST differs True raises none'`,
    `ok 'CONTROL raises SuiteStateError'`, `SELF-CHECK OK`, exit 0.
  - Line-length test `8 passed in 7.33s`.
  - Floor probe: shard-6 `recorded 1735 floor 1730 margin 5`, shard-3 `margin 364`. Shards 1, 2,
    4 and 5 are at 38, 735, 601 and 499.

## Verification (P0..HEAD numstat)

| File | Added | Removed | Hunks |
|---|---|---|---|
| tests/test_v61_closing_packet.py | 143 | 0 | 2 |
| tests/v61_closing_gate.py | 24 | 0 | 3 |
| tests/test_v61_closing_gate.py | 185 | 0 | 1 |
| $PH/51-RED-OBSERVATIONS.md | 99 | 0 | |
| $PH/51-REVIEW-PACKET.md | 101 | 101 | |
| $PH/51-20-REHEARSAL.py.txt | 203 | 0 (new) | |

- `git diff --quiet P0 HEAD -- src scripts tests/v61_closing_packet.py tests/suite_shards.json
  tests/suite_estimates.json` and the four existing `.py.txt` proofs printed `EXIT=0`.
- In `tests/v61_closing_gate.py`, `CR51R4-I3` appears once, at line 2010. The pinned id appears
  once, and it equals `git rev-parse 4863889d0d:<record>`.
- S7: CLAUDE.md sha256 is `0555b210993a59cbdf2af2c248f449beafb569dac78bc742e3285ca30a7d3ee2`. The
  HEAD blob's sha256 is `615e609a...`, and `SC4=0`.
- Porcelain was 268 after each commit. With this SUMMARY written and uncommitted it is 269.

## Deviations from Plan (reported, not ruled on)

1. Task 1: the first lint run after GREEN reported `FLY002` on the plant's `"\n".join([...])`. The
   literal list was rewritten as a `plant_lines` tuple joined by `"\n"`, which gives the same text.
   The four GREEN node ids were then run again: `4 passed in 59.92s`.
2. Rehearsal success condition: the plan says the script exits 0 only when "the six test lines
   read `passed`". With the GROWN leg (R51-69) the expected output has seven test lines, so the
   script requires all seven, plus the SIM, RULED and GROWN lines.
3. Task 2 post-commit step 3: the first items-check run was piped through `tail`, so the exit code
   printed was tail's. All three modes were run again unpiped, and each exited 0 with `PROBLEMS 0`.
4. Tool deviation: the A2-A4 and B1-B3 "planted" readers use a shared helper, `_record_reader`, in
   the test file. With `None`, it reads the real blob at RECORD_COMMIT; otherwise it serves the plant
   there. Elsewhere it serves the given bytes. This is the same pattern as 51-19's `planted`. The
   plants come from a helper, `_skeleton_pin_plants`, built before any rebinding.
5. The packet test-file time T was 495.75 s, above the 200-450 s estimate. Timings are not stop
   figures.

No guard, permission or classifier denial occurred.

## Residuals for review round 5 (not built)

- **Q1:** rewording the premise of `RULED_ONCE_FREEZE_PROBLEM` and `REVERT_PAST_F_PROBLEM` to "a
  non-skeleton form" would change existing constant lines and needs a developer ruling. The I3
  comment at line 2010-2011 states the meaning instead.
- **Q2:** `_ruling_block_has_selection` still opens a block at any `## ` line that holds the id. It
  is reachable only through `ruling_claim_problems` and `swept_ruling_claim_problems`.
- **Q3:** five `## ` headings with `### ` sub-blocks of other ids (45-RULINGS-EXECUTE.md lines 55
  and 138; 48-RULINGS-EXECUTE.md lines 34 and 102). There, the opening id's block still runs over
  its siblings' sub-blocks. This concerns block ends, not openings.

## Known Stubs

None.

## Self-Check: PASSED

The commits `baca732b76` and `e38061fee1` are present in the log. `51-20-REHEARSAL.py.txt` is
present and committed.
