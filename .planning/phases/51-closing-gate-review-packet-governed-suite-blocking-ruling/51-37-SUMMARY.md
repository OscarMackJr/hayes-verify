---
phase: 51-closing-gate-review-packet-governed-suite-blocking-ruling
plan: 37
subsystem: rehearsal-driver-and-build-check
tags: [gap-closure, cr5129, rehearsal, build-check, tdd]
requires: [51-36]
provides: [porcelain measured at start and re-checked after each leg, item-prefix mark match, --independent two-process build comparison, GIT_-free git environment]
affects: [51-38, 51-39, 51-40]
key-files:
  created: []
  modified:
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-28-REHEARSAL.py.txt
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-31-BUILD-CHECK.py.txt
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-RED-OBSERVATIONS.md
requirements-completed: []
duration: about 25 min
completed: 2026-11-11
---

# Phase 51 Plan 37: CR5129-W2, I4, I5 -- rehearsal driver and build check Summary

Tasks 1-2 by a gsd-executor (uncommitted); Task 3 and the commits by the orchestrator. Routes:
R51-123 `Measure at start`, R51-119 (prefix shape), R51-127 `Independent builds + env`; self-test
cases within the rulings (R51-131).

- P0 `eb30ea93426e45426fe4d94c93216126c9143087`; N0 268; no venv python at dispatch.
- Driver (`51-28-REHEARSAL.py.txt`):
  - RED `SELF-TEST 51/54`, `case FAIL` exactly `no N0 literal in the driver`, `date mark behind a
    foreign prefix unexplained`, `window mark with an empty item unexplained`; no Traceback.
  - GREEN `SELF-TEST 59/59`; `KEPT 50 []`; ruff `All checks passed!`.
  - `N0 = 268` removed; `count_porcelain`, `porcelain_now`, `porcelain_problem`; the count is measured
    in `main` after `refusal` (a git failure there prints `REHEARSAL REFUSED` and returns 2, so the
    old refusal moved rather than disappeared), printed on the HEAD line `(measured at start)`, and
    re-checked as `PORCELAIN AFTER EQUAL`, `PORCELAIN AFTER MISMATCH`, `PORCELAIN FINAL`; any change
    or unreadable git is a `PORCELAIN:` reason and the verdict is `REHEARSAL FAIL`.
  - `_ITEM_ID_RE` and `_mark_explained`: a template mark is explained only when the text before its
    fixed suffix is an item id; `RULES_ARMED` gains `porcelain_unchanged` and `explained_prefix`
    (in-memory disarm cases).
  - Greps: `^N0 = ` 0; `add_argument(` 4 (as at P0, no argument added); `porcelain_problem(` 5;
    `clones\b` 31 (as at P0, clone route unchanged, R51-113 stands).
- Build check (`51-31-BUILD-CHECK.py.txt`):
  - RED `SELF-TEST 5 passed, 3 failed`, `FAILED:` exactly r1 `committed_summary runs git with no GIT_
    variable`, r2 `--independent is a registered mode`, r3 `--double first prints the memo-hit label`;
    no Traceback; `except NameError` count 0.
  - GREEN `SELF-TEST 14 passed`; `KEPT 5 []`; ruff `All checks passed!`.
  - `_git_env` (every `GIT_*` removed) passed to `committed_summary` and both children
    (`env=_git_env()` count 2); `child_build_argv`; `mode_independent` registered as `--independent`;
    `--double` first prints `MEMO-HIT CHECK: ...`.
  - Inside-repository refusal: `BUILD CHECK REFUSED: output path is inside this repository: ...\generated\x1.json`,
    exit 2, no file created.
- Task 3 (first real builds under 51-36's key and copy):
  - `--independent`: `CHILD 1 EXIT 0 BUILD 0 301.03`, `CHILD 2 EXIT 0 BUILD 0 305.25`,
    `INDEPENDENT EQUAL True`, exit 0 (each child about 301-305 s, above the plan's 210-225 s estimate).
  - `--compare`: `BUILD EQUAL True`, `COMMITTED SUMMARY e25c85e54d570d48d0c4ed705643b1c3eb866471340845e6be2b2bc9feaee2a3 True`.
- Commit `21086c21b71791055d4e35b99483964d554c9124` (the two scripts and the ledger, explicit paths);
  porcelain 271 before, 268 after. `git diff --quiet HEAD -- generated/demo/demo_0_summary.json src`
  exits 0.

## Deviations

- Child build time 301-305 s against the estimated 210-225 s: recorded, not a stop.
- The plan's last acceptance names `git diff --quiet HEAD -- ... src tests scripts`; `tests` and
  `scripts` carry the developer's pre-existing ` M` paths (protected worktree), so that command exits 1
  by construction. Checked instead: the summary and `src` exit 0, and `git status` lists no `tests` or
  `scripts` path beyond the ones modified at dispatch.

## Next

51-38 by explicit id (R51-128, R51-129). After 51-38 is committed the orchestrator writes and commits
`51-29-SUMMARY.md` and checks it before the first `--gaps-only`.
