---
phase: 51-closing-gate-review-packet-governed-suite-blocking-ruling
plan: 46
subsystem: closing-gate rehearsal driver
tags: [gap-closure, CR5129R3-I3, CR5129R3-I4, rehearsal, porcelain, tdd]
requires: [51-45]
provides: [all-files porcelain and content-digest guard in 51-28-REHEARSAL, widened N0 literal pattern]
affects: [51-47, 51-40]
key-files:
  modified:
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-28-REHEARSAL.py.txt
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-RED-OBSERVATIONS.md
decisions:
  - "R51-171 Adapt the fixtures applied: run_main's names tuple gains all_files_snapshot plus one stub line; nothing else in existing fixtures changed"
  - "The all-files snapshot is re-taken inside check_porcelain after the existing count print, so a snapshot failure is a FAIL PORCELAIN reason and never a new PORCELAIN line"
metrics:
  completed: 2026-11-12
  tasks: 2
  files: 2
---

# Phase 51 Plan 46: Driver all-files porcelain and content digests, widened N0 pattern Summary

The rehearsal driver now snapshots `git status --porcelain -z --untracked-files=all` and a sha256 of
every listed file at start, and requires both unchanged after each leg and at FINAL (R51-165). Its
N0 literal pattern is `(?mi)^\s*n0\b.*=\s*\d+` (R51-166). The 51-40 output it prints is unchanged.

P0: 33510135611e3d6adc88e3fedcd7e97d837baf9b (51-45 done).
Fix commit: 59e1c67ca55453c97e608095c2daa1a60dde118e (driver and ledger, subject `fix(51-46): ...`).

## Tasks

| Task | Name | Commit |
| ---- | ---- | ------ |
| 1 | All-files porcelain entries and content digests kept from start (CR5129R3-I3, R51-165) | 59e1c67ca5 (one commit with Task 2, as planned) |
| 2 | N0 literal pattern sees the indented lowercase binding (CR5129R3-I4, R51-166); ledger | 59e1c67ca5 |

## Self-test final lines

- old driver (P0, last changed by 8d8c7e9992): `SELF-TEST 72/72`
- Task 1 RED: `SELF-TEST 72/77`, no Traceback; `case FAIL` exactly for the five Task 1 cases
- Task 1 GREEN: `SELF-TEST 84/84`
- Task 2 RED: `SELF-TEST 84/86`, no Traceback; `case FAIL` exactly for the two Task 2 cases
- Task 2 GREEN: `SELF-TEST 87/87`

Kept: `KEPT 72 []` (old against green-1, and old against green-2); `KEPT 84 []` (green-1 against
green-2).

Real all-files snapshot (read only, driver uncommitted at the time):

    ALL FILES 293 293 0.4
    NORMAL 269
    QUOTED OK True

Predicted `ALL FILES 293 291`. The entry count matches. 293 files were hashed, not 291: the two
paths G9 counted as not files are the two C-quoted names, which the `-z` parse resolves to the real
files. The call did not raise.

Pattern check: `PATTERN True None`.

Driver greps: `add_argument(` 4; `print(f"PORCELAIN ` 2; `def all_files_snapshot` 1;
`all_files_snapshot()` 3; `"--untracked-files=all"` 2; the HEAD/N0 print line 1;
`n0 = len(start)` 1 (after the Task 2 RED edit and after GREEN). ruff: `All checks passed!`.

## Fixture ruling

R51-171 `Adapt the fixtures` (Q-R3-1) applied: in `run_main` the tuple `("refusal", "git",
"run_leg")` gained `"all_files_snapshot"`, and one line `globals()["all_files_snapshot"] = lambda:
((), {})` was added in its `try`. No existing case name, assertion or expected outcome changed.

## Porcelain counts

Start 268; after Task 1 269 (driver ` M`, the only difference from the start list); before the fix
commit 270 (driver and ledger); after the fix commit 268. After this SUMMARY's commit: 268.

## Hand-off note for 51-40

The driver now fails on any content change or new file among the `--untracked-files=all` paths
during the run. Nothing may write in this worktree while 51-40 Task 2 runs: no IDE writing under
`.vs/`, no hook rewriting `.planning/STATE.md` or `.planning/state.json`, nothing rewriting
`.gsd/dispatch-isolation-sentinel.json`.

## For 51-47 (R51-168)

Driver commit: 59e1c67ca55453c97e608095c2daa1a60dde118e
Driver self-test: SELF-TEST 87/87

## Deviations from Plan

1. Formatting only, no behaviour change. Two RED-step lines exceeded 100 columns. Four case labels
   then tripped ruff ISC004 (unparenthesized implicit concatenation). They were wrapped in
   parentheses before ruff passed, with the label strings unchanged (KEPT and the RED names
   confirm it).
2. The Edit tool wrote the `—` escape in r3's expected path as a literal U+2014 character. The
   string value was the same, so the RED and GREEN results are unaffected. It was rewritten
   byte-wise to the ASCII escape before the Task 1 GREEN run was recorded. The committed driver has
   0 non-ASCII bytes and 0 CR.

No Q8 stop arose.

## Self-Check: PASSED

- driver and ledger modified in 59e1c67ca5 (`git show --name-status` lists exactly the two `M`)
- committed driver `--self-test` prints `SELF-TEST 87/87`
