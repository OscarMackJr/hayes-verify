---
phase: 50-test-governance-expected-failures-nyquist
plan: 16
subsystem: test-governance
tags: [R50-28, CR50R3-W2, HNYQ-01]
requires: [50-15]
provides: [the SC5 check refuses a failed git diff]
key-files:
  modified:
    - .planning/phases/50-test-governance-expected-failures-nyquist/50-SC5-RECONFIRM-CHECK.py.txt
status: complete -- executed inline by the orchestrator (one planning file, no code)
requirements-completed: [HNYQ-01]
---

# Phase 50 Plan 16: SC5 check refuses a failed git diff

Status: COMPLETE. The orchestrator executed this plan inline and wrote this summary; it rules on
nothing.

## Baseline

P0 = `137021dae0` (the plan commit), N0 = 268. The SC5 check at P0 printed `MAPPED 86`,
`ROWS ON CHANGED FILES 15`, `ROWS ON RERUN FILES 38`, `PROBLEMS 0` and `SELF-TEST 9/9`, as
pre-registered. Backup: session scratchpad `p50-16-sc5.bak`, sha256 `82c3caacdb3d07ad...`. It was
not needed.

## Commit

`418bf1eaee` `fix(50-16): SC5 re-confirmation refuses a failed git diff, self-test s10 (CR50R3-W2,
R50-28)` lists only `M 50-SC5-RECONFIRM-CHECK.py.txt` (32 added, 6 removed). Porcelain printed 268
afterwards. S7: CLAUDE.md sha256 starts `0555b210`, and both ` M` lines are unstaged.
`git diff --quiet P0 HEAD -- tests src scripts schemas .planning/phases/4[0-6]-*` gives EXIT=0.

## The change

- `real_inputs()` now keeps the exit code of `git diff --name-only BASELINE_COMMIT HEAD -- tests`
  and raises `SystemExit("REFUSED git diff --name-only exited <code>")` when it is non-zero.
- New self-test case `s10` rebinds the module's `git` in memory, so that a `diff` call returns
  `(128, b"")`. It passes only if `real_inputs()` refuses with `REFUSED git diff`, and it restores
  `git` in a `finally`.
- The docstring now names s10, and `--self-test` reports out of 10.

## Checks (unpiped)

- No argument: `MAPPED 86`, `ROWS ON CHANGED FILES 15`, `ROWS ON RERUN FILES 38`, `PROBLEMS 0`,
  EXIT=0. Real inputs give the same verdict as before.
- `--self-test`: `s10 ok refusal: REFUSED git diff on a non-zero exit` and `SELF-TEST 10/10`.
- RED, in memory (scratchpad `p50-16-red.py`): the source was compiled with the two refusal lines
  removed, and that gave `disarmed s10 -> MISSED`; the real source gave `armed s10 -> ok`.
- Bytes: CR 0, tab 0, longest line 97.

No test, src or scripts file changed, so no test re-run was needed (R50-28).

## Carried to the Phase 51 gate (R50-28, R50-30)

- CR50R3-W1 -- no test checks that the R50-26 class-body rule stays quiet where it should. A mutant
  that also fires inside methods or functions (round-3 mutant M1), or that adds a `continue` (M9),
  passes all tests. It would refuse legal code, so it fails closed. Source: `50-REVIEW-R3.md`.
- CR50R3-I1 -- the AnnAssign, AugAssign and NamedExpr arms of `_bound_in_class_body`, and its
  `binding.value is call` check, are untested (mutants M3 and M4 survive). They are also redundant,
  because P0's fall-through already refuses those shapes.
- CR50R3-I2 -- the "namespace bound in a class body" label is wrong in both directions for a walrus
  in a class decorator or base, and in a method decorator. Every such shape still fails closed.
- CR50R3-I3 -- the SC5 check compares each test file's own bytes, not the files it imports. This
  matches R50-21's ruled wording, and 50-15 did not change the names those importers use.
- R50-30-SCRATCH-ROWS -- threat rows T-50-114, T-50-115 and T-50-122 (50-15) name
  session-scratchpad scripts as their enforcing check, and 50-13 and 50-14 used the same pattern for
  some rows. The checks ran and their outputs are quoted in the SUMMARYs, but a later reader cannot
  re-run them. This is a CLAUDE.md compliance finding. Future dispatch prompts must ask planners to
  commit any script a `mitigate` row relies on.

Phase 50's planned work ends here.
