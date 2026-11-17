---
phase: 50-test-governance-expected-failures-nyquist
plan: 10
subsystem: test-governance
tags: [D50-14, R50-11, SC4, HXF-02]
requires: [50-09]
provides: [EMS record 2, the record comparison check]
key-files:
  created:
    - .planning/phases/50-test-governance-expected-failures-nyquist/50-EMS-CHECK.py.txt
  modified:
    - .planning/phases/50-test-governance-expected-failures-nyquist/50-EMS-RECORD.md
status: complete -- Task 1 by the executor; Task 2 performed by the developer, recorded by the orchestrator
requirements-completed: [HXF-02]
---

# Phase 50 Plan 10: EMS record #2

Status: COMPLETE. The orchestrator wrote this summary, and it rules on nothing.

## Task 1 -- the comparison check

Commit `4139816e66` `test(50-10): compare EMS records 1 and 2 byte for byte (D50-14, SC4)` holds
only `A 50-EMS-CHECK.py.txt`. `--self-test` prints `SELF-TEST 5/5` (e1..e5). Before the
checkpoint, record mode printed `PROBLEM ## Record 2 is missing`, `RECORDS DIFFER` and
`PROBLEMS 1`, as expected. S10: the check reads only `50-EMS-RECORD.md` and names no sibling path.
Baseline: P0 = `c09b3e1486`, N0 = 268, 0 venv processes, S7 held.

## Task 2 -- the developer's own `!` command (orchestrator section)

Performed 2026-11-06 in the main session, after the D50-15 gate (50-09, `6cba95c0d3`), as R50-11
orders. The developer ran the command shown by the orchestrator as a `!` command. It ran on the
first attempt, with no Git Bash start-up crash. No agent ran it, and no agent tool call named the
EMS tree.

Record 1's printed lines (2026-11-06, before 50-01):

```
953901077f2a04fb3c7e335dfce392ca89950d3e
feature/ems-aa3-archive-applicability-authority
118
```

Record 2's printed lines (2026-11-06, after the gate):

```
953901077f2a04fb3c7e335dfce392ca89950d3e
feature/ems-aa3-archive-applicability-authority
118
```

The record was appended with no earlier byte changed (`git diff` showed 0 removed lines) and
committed alone at `eccc1d20d9`.

Check output (no argument, unpiped):

```
RECORDS EQUAL
PROBLEMS 0
```

EXIT=0. The sibling tree's HEAD, branch and status count are recorded unchanged across every
EMS-reading Phase 50 run (SC4).

## Deviations

- Record 1's command, as the developer ran it, had two spaces after `-C` in its second and third
  parts. Record 2's command has one space. Both are recorded exactly as run. The check compares
  the printed lines, which are byte-identical.

## Commits

- `4139816e66`: the check (Task 1).
- `eccc1d20d9`: record 2 (Task 2).

Next: plan 50-11, the Nyquist pass.
