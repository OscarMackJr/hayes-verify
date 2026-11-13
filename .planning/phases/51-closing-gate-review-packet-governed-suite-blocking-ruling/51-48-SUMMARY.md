---
phase: 51-closing-gate-review-packet-governed-suite-blocking-ruling
plan: 48
subsystem: closing-gate build check
tags: [gap-closure, CR5129R4-I5, R51-180, R51-187, R51-190]
requires: [51-47]
provides: [existing_outputs without the dead symlink clause, R51-187 source case and its in-memory leg]
affects: [51-49, 51-50, 51-29-REVIEW-R5]
key-files:
  modified:
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-31-BUILD-CHECK.py.txt
  created:
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-48-SUMMARY.md
decisions: []
metrics:
  tasks: 1
  completed: 2026-11-13
---

# Phase 51 Plan 48: build check existing_outputs drops its dead symlink clause Summary

`existing_outputs` in `51-31-BUILD-CHECK.py.txt` now returns exactly the entries whose
`Path(out).exists()` is True, with no `is_symlink` clause and a docstring that makes no symlink
claim (CR5129R4-I5, R51-180 `Fix before F (gap plan)`, R51-187 `Drop the clause`). One source case
and one in-memory leg were added under R51-190 `Within the rulings`; the self-test went from 31 to
33. No behaviour changed.

## Commits

- P0 (HEAD at dispatch, 51-48's base): `e59b42f2b0676ffa8a4c0e998cbad428ebf1dd49`
- Fix commit: `2c41cacec11b89c5b03f3e7b9fea418fd45718bc`
  `fix(51-48): build check existing_outputs drops its dead symlink clause and its docstring claims no symlink refusal (R51-187, R51-190)`

R5's base B is this plan's P0, `e59b42f2b0676ffa8a4c0e998cbad428ebf1dd49`. 51-50's amend check
(`--base`, R51-191) and the R5 hand-off use it.

Build-check commit: 2c41cacec11b89c5b03f3e7b9fea418fd45718bc
Build-check self-test: SELF-TEST 33 passed

## Measured record (G10 ground truth reproduced)

- Before the edit: 836 lines, LF, 0 CR, sha256
  `07986c843e65bea942cdff621f5db9cf934ec5ca0afbb1ccad27bec28d9d275e` (matches G10; also the
  sha256 of the hand-revert backup).
- Old self-test final line: `SELF-TEST 31 passed`
- RED (block comment, `symlink_claims` and r1 only; 850 lines), exit 1, no `Traceback`:
  - `FAILED: existing_outputs neither tests for nor claims symlinks (R51-187)` (the only `FAILED:`)
  - `SELF-TEST 31 passed, 1 failed`
- GREEN (the two § Exact bytes lines plus `old_existing_outputs` and g1; 861 lines, widest line 98
  columns, LF, ASCII, 0 CR), exit 0: `SELF-TEST 33 passed`
- KEPT: `KEPT 31 []` (includes the three 51-45 existing-output cases, T-51-422)

## Acceptance checks

- Verify `--self-test`: `SELF-TEST 33 passed`, exit 0.
- AST one-liner: `FN 1 False True`.
- `grep -c 'existing_outputs('`: `3`; `grep -c 'present = existing_outputs(outs)'`: `1`.
- `git diff P0 -- 51-31-BUILD-CHECK.py.txt`: hunks read. It removes exactly two lines, the old
  docstring line and the old return line of `existing_outputs`; it adds the two-line docstring and
  new return line, and the `# 51-48 cases (R51-187, R51-190).` block directly before
  `    for label, ok in results:`.
- ruff (this file only, no `--fix`): `All checks passed!`
- `git show --name-status --format=` of the fix commit: `M` 51-31-BUILD-CHECK.py.txt only.
- Porcelain: N0 268; 268 after the fix commit; 268 after the SUMMARY commit.

## Deviations from Plan

- Scratch file names: the dispatch required an `x48-` prefix on scratch files, so the plan's
  `$SP/p51-48-old-build-check.py.txt`, `$SP/r51-48-old-selftest.txt`, `$SP/r51-48-red.txt` and
  `$SP/r51-48-green.txt` were written as `$SP/x48-p51-48-old-build-check.py.txt`,
  `$SP/x48-r51-48-old-selftest.txt`, `$SP/x48-r51-48-red.txt` and `$SP/x48-r51-48-green.txt`.
  Content and checks are unchanged.

Otherwise the plan was executed exactly as written. No pytest was run; no ROADMAP, STATE or
REQUIREMENTS edit (tracked by hand by the orchestrator).

## Known Stubs

None.
