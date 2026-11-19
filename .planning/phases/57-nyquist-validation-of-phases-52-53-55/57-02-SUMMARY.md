---
phase: 57-nyquist-validation-of-phases-52-53-55
plan: 02
subsystem: records
tags: [nyquist, records-only, LNYQ-01]
requires: [57-01]
provides:
  - 57-NYQUIST-CHECK.py.txt (row check over 53- and 55-VALIDATION.md, self-test 16/16)
key-files:
  created:
    - .planning/phases/57-nyquist-validation-of-phases-52-53-55/57-NYQUIST-CHECK.py.txt
completed: 2026-11-19
---

Dispatch rule: .planning/v6.3-DISPATCH-RULE.md

# Phase 57 Plan 02: Nyquist row check Summary

Records-only: the committed row check (LNYQ-01 SC2; D57-01, D57-02, D57-03) written before any evidence or map exists. It pins all 37 rows of 53-VALIDATION.md and 55-VALIDATION.md by blob, line and class, parses the transcripts of plan 57-03, and renders the map of plan 57-04.

## Commits

- C3a `b6b542d891c4ef2f4d138a2c16d2037d1c9b95f4`: core (pinned data, loaders, evidence parsing, verdicts, `--nodes`, `--dirty-reach`, default check). One `A` line.
- C3b `f60a64c68e9dfd1edcfec6543cd8e06f958ba1ee`: `render_map`, `--map`, rule M, self-test s12. One `M` line.

## Measurements

- P0 6f4eb03f151ade1bac46043c5bc6393a3e9d3be6; PLAN_BASE f5b408bdbd0628083fb6f9059c7956be702fe6f6; N0 268; `git diff --name-only | wc -l` 9.
- C3a self-test: `s0 baseline ok`, fourteen `sN armed caught disarmed missed restored caught` lines (s1-s11, s13-s15), `SELF-TEST 15/15`, exit 0; disarm/restore count 14.
- `--nodes --end HEAD`: `REFS 38 NODES 31 LONG 2`, exit 0, CR 0.
- Pre-evidence at C3a: `PROBLEM E1 evidence: 57-RUN-NODES.txt is not committed at b6b542d891`, `PROBLEMS 1`, exit 1; `--dirty-reach` the same.
- C3b self-test: `SELF-TEST 16/16`, exit 0; disarm/restore count 15 (s12 added).
- Pre-evidence at C3b: `PROBLEM E1 ... at f60a64c68e`, `PROBLEMS 1`, exit 1. `--map` refusal: `NOTHING WRITTEN`, exit 1, MAP_ABSENT=1.
- UPSTREAM=0, P54_UNCHANGED=0, PATHS=0, SCOPE=0, SNAPSHOT=0, porcelain 268, tracked-modified 9.

## Notes (not deviations)

- Phase 54 helpers imported by runpy behaved as assumed. `_header` strips only three header lines, so the script reads the two worktree lines itself after calling it.
- The RECORD_RUNS line format is `RUN <repo-relative path> ARGS <args> -> EXIT <n> LAST <last>`, with the full path beginning `.planning/phases/` (the plan pinned paths relative to that directory); plan 57-03 must write that form. Rule L1 matches legs by (path, args) in pinned order.
- Rule V returns the row verdicts and is disarmed in the self-test by returning the clean world's verdicts; all other rules return problem lists and are disarmed by `[]`; rule M returns (problems, pending).

## Deviations from Plan

None.

## Known Stubs

None.

## Self-Check: PASSED
