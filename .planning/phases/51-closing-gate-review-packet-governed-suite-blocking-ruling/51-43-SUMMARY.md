---
phase: 51-closing-gate-review-packet-governed-suite-blocking-ruling
plan: 43
subsystem: closing-gate build check
tags: [build-check, distinct-paths, import-root, self-test, gap-closure]
requires: ["51-42"]
provides: ["distinct-path and missing-output refusals (R51-138)", "import-root check in build_once (R51-139)"]
affects: ["51-29 round R3 review (51-29-REVIEW-R3.md)"]
key-files:
  modified:
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-31-BUILD-CHECK.py.txt
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-RED-OBSERVATIONS.md
  created:
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-43-SUMMARY.md
decisions:
  - "the missing-output refusal joins the missing paths with ', ' so the message carries each path verbatim (a list repr would double the backslashes)"
  - "the plan-mandated `except Exception` in the new self-test helpers carries `# noqa: BLE001` so ruff passes"
metrics:
  completed: 2026-11-12
  tasks: 2
  files: 2
---

# Phase 51 Plan 43: Build check distinct paths, missing output, import root Summary

`--independent` and `--compare` now refuse paths that resolve to the same file before any child
starts or any file is read. An `--independent` child that exits 0 without writing its output is a
refusal naming the path. Every `build_once` prints `IMPORT ROOT <resolved demo0_summary.__file__>`
and refuses a root outside `ROOT / "src"`. These close CR5129R2-I5 (R51-138) and CR5129R2-I6
(R51-139); the cases are within R51-150.

Build-check commit: 8462270809253f9e851c15221d4106d19cfcc66c
Build-check self-test: SELF-TEST 23 passed

## Commits

- P0 `248441f7f3accafe21dc79d2a7bb226edeecd7ed` (51-42 tracked), N0 268.
- `8462270809253f9e851c15221d4106d19cfcc66c` fix(51-43): build check refuses duplicate paths, a
  silent child and a foreign hayes_verify import root (R51-138, R51-139, R51-150). Name-status: `M`
  51-31-BUILD-CHECK.py.txt, `M` 51-RED-OBSERVATIONS.md.
- This SUMMARY, committed alone.

## Self-test final lines

- old script (P0): `SELF-TEST 14 passed`
- Task 1 RED: `SELF-TEST 14 passed, 3 failed`, no Traceback. The FAILED labels:
  - `independent refuses duplicate output paths before any child starts`
  - `compare refuses duplicate input paths`
  - `independent refuses a child that exits 0 without writing its output`
- Task 1 GREEN: `SELF-TEST 19 passed`
- Task 2 RED: `SELF-TEST 19 passed, 2 failed`, no Traceback. The FAILED labels:
  - `a foreign hayes_verify import root is refused before building`
  - `build_once prints the import root first`
- Task 2 GREEN: `SELF-TEST 23 passed`

Kept: `KEPT 14 []` (old against green-1, and again against green-2); `KEPT 19 []` (green-1
against green-2).

Command-line refusal (exit 2; no child started, and the path was never written):

    BUILD CHECK REFUSED: paths are not distinct: ['<SP>\\r51-43-x.json']

## Checks

- ruff on the script: `All checks passed!`. LF only, ASCII, no tab, longest line 97 columns.
- `except NameError` count 0. `import_root_problem(` count 3. `IMPORT ROOT` count 3.
  `COMMITTED_SUMMARY_SHA256 = "e25c85e5..."` count 1.
- The ledger has one `## 51-43 -- CR5129R2-I5, I6` heading. The two `**51-28 ...` counts are 1 and
  1, the same as in the backup. The appended bytes have no line starting with `**`,
  `CLONE LIMITATION`, `PORCELAIN ` or `REHEARSAL`.
- The diff against P0 removes one line, `mode_compare`'s read. `mode_build`, `mode_double`, the
  `BUILD` print and `COMMITTED_SUMMARY_SHA256` are unchanged.
- Porcelain: 268 at start, 269 after Task 1, 270 before the commit, 268 after it.
- S7 held at the end of each task.

## Deviations from Plan

1. **[Rule 3 - lint] `# noqa: BLE001` on the three `except Exception` lines.** The plan requires the
   new helpers to catch `Exception` (`run_independent_any`, r2, and r4/r5's `stub_build`), and ruff
   reported BLE001 on them. The plan also requires `All checks passed!`. A line-local noqa with
   its reason satisfies both, and behaviour is unchanged.
2. **The missing-output message.** The plan's form is `Refused(f"a child exited 0 without writing
   {missing}")`. Here `missing` is the missing paths joined with `", "`, not a list. A list's repr
   doubles Windows backslashes, so r3's check that the text names the second path could not match.
3. **The r4/r5 helper.** r4, r5 and g4 share one in-memory helper, `stub_build`. It swaps
   `d0.__file__` and `d0.main` and restores both in `finally`. The case labels and assertions are
   as planned.

No Q8 stop was hit. No real build or real git call ran: r2's git is a recorder, and the
`--independent` CLI check refused before any child started.

## Self-Check: PASSED
