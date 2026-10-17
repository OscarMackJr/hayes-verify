---
phase: 40-six-shard-governed-suite
plan: 09
subsystem: suite-runtime expected failures
tags: [expected-failed-ids, demo0-provenance, signed-addendum, D40-13, SHARD-03, SHARD-04]
requires: ["40-07", "40-RULINGS-PASS1-ACCEPT.md Q6 at 566b831073", "40-RULINGS-EXPECTED-IDS.md at 76c8e683f3"]
provides: [thirteen expected failed ids, registered predictions for the fifth pass 1]
affects: [40-07 (fifth pass judged against thirteen), 40-08 (runs after 40-09; expects thirteen)]
key-files:
  created:
    - .planning/phases/40-six-shard-governed-suite/40-RULINGS-EXPECTED-IDS.md
    - .planning/phases/40-six-shard-governed-suite/40-REVIEW-R8.md
    - .planning/phases/40-six-shard-governed-suite/40-RULINGS-PASS1-FIFTH.md
  modified:
    - scripts/suite_shard_tools.py
    - tests/test_suite_shard_six_tools.py
    - .planning/phases/40-six-shard-governed-suite/40-07-PLAN.md
    - .planning/phases/40-six-shard-governed-suite/40-08-PLAN.md
    - .planning/suite-runtime/SUITE-SHARD-PROCEDURE.md
    - .planning/ROADMAP.md
    - .planning/phases/40-six-shard-governed-suite/40-07-SUMMARY.md
    - .planning/STATE.md
decisions:
  - "The two DEMO-0 provenance ids join EXPECTED_FAILED_IDS (thirteen), by the developer's selections Q1-Q4 \"Approve\" in 40-RULINGS-EXPECTED-IDS.md (76c8e683f3)"
  - "The fifth pass writes a fresh pass-1 after the fourth attempt is renamed aside, by Q5 \"Rename pass-1 aside\""
  - "If the fifth pass is clean, 40-08 records it, by Q6 \"Approve\""
metrics:
  completed: 2026-10-17
  tasks: 5
---

# Phase 40 Plan 09: The two DEMO-0 provenance ids as expected failures Summary

The tool now expects thirteen failed ids: the eleven known ones plus
`tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected` and
`tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value`. They fail
because the sibling EMS checkout has drifted from the DEMO-0 record. One node changed
(`EXPECTED_FAILED_IDS`), the six-tools tests pin the value by literal and prove the rule
load-bearing in memory, the plan texts say thirteen, and review round 8 found no Critical. This
SUMMARY was written by hand by the orchestrator; no `state.*` helper was used.

## Commits

| Commit | What |
|--------|------|
| `5859d89200` | 40-09-PLAN.md (plan-checker: two rounds; the final Q5 wording fix was checked by the orchestrator, not re-run through the checker, although the commit message says "0 blockers") |
| `76c8e683f3` (RE) | `40-RULINGS-EXPECTED-IDS.md`, the developer's six selections, committed alone |
| `de0044a49c` | X2 tests (RED) |
| `cbe95ceff5` | X1 tool (GREEN) |
| `d57da809cf` | X3-X5, line-neutral |
| `af8b627ccc` | X6, ROADMAP criterion 3, alone |
| `6ead31fc83` | ROADMAP plan count and list (routine tracking, outside the ruling) with STATE.md |
| `60a63f02cb` | `40-REVIEW-R8.md`, alone |

## Task 1 (rehearsal), printed lines

- Draft record sha256 `87f15283a53df4245ba0928bc7f4b73a8d6af613472618d4ea5bae655aed3340`.
- Rehearsal check: `[] []`, exit 0 (all twelve forms as required).
- Claims: `(1, ['EXPECTED_FAILED_IDS'], [], [], ['changed node is named by no item: scripts/suite_shard_tools.py::DEMO0_PROVENANCE_IDS'], 13, True, 1, [])`, exit 0.
- Whole-tree comparator at `5859d89200`: content `[]`, exit 0.
- Deviation: the orchestrator's first extraction of the gate code from the plan cut it at an
  escaped quote, so every gate exit read 1; the extraction was corrected (up to the last `" `) and
  the forms re-run. No command, plan line or question was changed.

## Task 2 (ruling)

Selections, verbatim, in `40-RULINGS-EXPECTED-IDS.md`: Q1 "Approve", Q2 "Approve", Q3 "Approve",
Q4 "Approve", Q5 "Rename pass-1 aside", Q6 "Approve". The text check printed `TEXT 6 19 []`; the
ruling gate exited 0 in modes `edits`, `pass` and `measured`; the record differs from the draft in
seven lines (the date and six selections); the seven earlier ruling records are unchanged.

## Task 3 (X1, X2), executed by a gsd-executor and audited by the orchestrator

- RED: `8 failed, 17 passed in 20.05s`, every failure an assertion on eleven against thirteen or a
  plant figure, the two new tests among them. Before the RED commit the executor changed the
  load-bearing test to build the thirteen from the literal two ids rather than the tool's value, so
  that it fails on its `[]` assertion under RED, as the action requires.
- GREEN (six-tools file alone): `25 passed in 22.94s`.
- Line-length test: `8 passed in 25.87s`. Quick run: `109 passed in 121.51s (0:02:01)`.
- Whole-tree comparator: content `[]`. Tool scope: `['EXPECTED_FAILED_IDS']`, files changed since RE
  exactly the tool and the six-tools file. Renamed-or-removed check: `[] 2`.
- `ruff check` passes on both files; `ruff format --check` would reformat the test file, which is
  not the lint contract and was left.

## Task 4 (X3-X5)

Line-neutral check, base `HEAD` before and `HEAD~1` after the commit: three rows
`(True, True, True)`; content check `(True, True, True, 2, 0, 2, 0, True, True, True, True)`.
`tests/test_suite_shard_partition.py`: `11 passed in 3.99s`.

## Task 5, steps 1-3

- X6: ruling gate `edits` exit 0; ROADMAP command `PRE (True, True, True)`, `POST (True, True, True, True)`.
- Plan count: `PRE (True, True, True)`, `POST (True, True, True)`.
- Review R8 (`40-REVIEW-R8.md`): 0 Critical, 1 Warning, 3 Info; earlier reviews unchanged; the
  review check exited 0 before step 3.

### Carried review items (not fixed; none is inside X1 or X2 except CR40R8-02)

- CR40R8-01 (Warning): `40-08-PLAN.md:18` names the fifth pass 1 as the measured pass, while its
  D40-14 must-have and 40-07 allow an automatic pass 2 when the route exits 0. RE Q6 rules only the
  EXIT 3 case. Put to the developer before the fifth pass.
- CR40R8-02 (Info): the local name `eleven` at `tests/test_suite_shard_six_tools.py:951` now holds 13.
- CR40R8-03 (Info): 40-08 Task 2's `read_first` points at the Phase 39 `measurement_problems`,
  which hard-codes 11; the 40-08 dispatch prompt must say the count is `len(EXPECTED_FAILED_IDS)`.
- CR40R8-04 (Info): three edited plan lines run past the files' usual wrap; cosmetic.

## Registered predictions for the fifth pass 1

Printed by the prediction command (exit 0, `CHANGED ['scripts/suite_shard_tools.py', 'tests/test_suite_shard_six_tools.py']`):

PREDICT whole 7227
PREDICT collect 46 1493 1151 1497 1305 1735
PREDICT failed 0 2 6 2 1 2
PREDICT union failed 13 PROBLEMS 0

A measured figure that differs is a stop for the developer.

## Task 5, steps 4-11

- Pass gate (mode `pass`) exited 0 before the rename and again immediately before it; the record
  check printed `EXIT=0`.
- Conditions and the "Launch" go-ahead: `40-RULINGS-PASS1-FIFTH.md`, written after the sixth shard
  (committed in `f4d7f5b7e9`). The EMS checkout was not restored to its branch; the pass ran under
  the selection "Launch with EMS as is".
- Pre-check: `2 failed, 42 passed in 1552.63s (0:25:52)`; verify first half printed 2 and the two
  ids, `[]`, exit 0.
- Rename: `fourth-before.sha` and `fourth-after.sha` byte-equal, 23 files (verify second half
  `True True 23`).
- Fifth pass at F `0ea7d9c5b2`: union `whole 7227 runs [46, 1493, 1151, 1497, 1305, 1735] failed 13`,
  `PROBLEMS 0`; route `... SECOND_PASS False EXIT 3`, `EXIT=3`; slowest shard-4 3586.83 s. Full
  record in `40-07-SUMMARY.md` § The fifth attempt (plan 40-09).
- Comparison command: `DIFFER {}`, exit 0. Every registered prediction was met.
- Ruling gate, mode `measured`: `RULED measured ...`, exit 0; record check `EXIT=0`.
- STATE.md (`0fe7592d59`): `stopped_at` holds `MODE measured` with the 40-08 DISPATCH GATE comment
  line below it; the STATE check printed `(True, True, True, True, True, True)`.
- Task 5 verify, all six halves: exit 0. The records diff against `566b831073`: `EXIT=0`.

### Deviations in steps 4-11

1. `stopped_at` used to hold every earlier stop after the new one. That text has colon-space
   sequences the STATE check forbids, so the field now holds only this stop and a pointer to the
   STATE.md blob of `f4d7f5b7e9`, which keeps the earlier text byte-for-byte.
2. Scratch runners took each command's code from the plan's bytes; two early runner bugs (cutting
   at the wrong quote) gave a syntax error, not a verdict, and were fixed before the reported runs.
3. The union-check was first called without `--whole` (exit 2, argparse usage), then re-run as
   written.

## Next

Plan 40-08, after the DISPATCH GATE line in STATE.md exits 0. Its dispatch prompt must say the
failed-id count is `len(EXPECTED_FAILED_IDS)` (CR40R8-03).
