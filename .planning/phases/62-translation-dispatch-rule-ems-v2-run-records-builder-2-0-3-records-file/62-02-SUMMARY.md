---
phase: 62-translation-dispatch-rule-ems-v2-run-records-builder-2-0-3-records-file
plan: 02
subsystem: governance / WREG-01 baseline
tags: [wreg-01, baseline, d62-05, orchestrator-run]
requires: [62-01]
provides: [62-WREG-BASELINE-RUN.txt]
affects: [62-05 comparison, 62-DISPATCH-CHECK D8, POST_BUILDER checks of 62-03/62-04]
key-files:
  created:
    - .planning/phases/62-translation-dispatch-rule-ems-v2-run-records-builder-2-0-3-records-file/62-WREG-BASELINE-RUN.txt
  modified: []
requirements-completed: []
duration: ~55 min (runs A+B+C 14:01:41Z-14:53:21Z)
completed: 2026-11-23
---

Dispatch rule: .planning/v6.5-DISPATCH-RULE.md (orchestrator-run; no executor dispatched)

# Phase 62 Plan 02: WREG-01 baseline Summary

**WREG-01 baseline committed alone as EV62-B before any v6.5 file outside `.planning/`: run A 1797 passed, run B 425
passed, run C 3 failed / 1148 passed -- the three red nodes all read the live sibling EMS clone and are recorded as
measured, not repaired.**

`requirements-completed: []` -- WREG-01 is verified in Phase 64.

## Identifiers

- P0: `a49979cc621ade33c599c12b5ef26377111f53be`
- PLAN_BASE (= run commit): `09c6665017692b1ea8746c93ab30ab191a18d001`
- EV62-B: `22583c655c902958531e072b019cfea02a898823` (adds exactly `62-WREG-BASELINE-RUN.txt`; parent PLAN_BASE)
- Record sha256: `2706dbe6a91a8d681b82aaa6730015c7581c808bda4b868e553b0e1396c9fe8d` (399483 bytes, LF, no CR)

## Runs (verbatim from the record)

| Run | window_utc | exit | final | kernel_power_506_507 |
|-----|------------|------|-------|----------------------|
| A (48 files, D62-05 minimum) | 2026-11-23T14:01:41Z 2026-11-23T14:11:01Z | `# pytest_exit: 0` | `# final: 1797 passed in 559.57s (0:09:19)` | none |
| B (19 files, sweep watchlist) | 2026-11-23T14:11:55Z 2026-11-23T14:20:51Z | `# pytest_exit: 0` | `# final: 425 passed in 535.04s (0:08:55)` | none |
| C (31 files, demo0 family) | 2026-11-23T14:22:33Z 2026-11-23T14:53:21Z | `# pytest_exit: 1` | `# final: 3 failed, 1148 passed in 1847.68s (0:30:47)` | none |

Counts in the record: PASSED 3370, FAILED 3, ERROR 0, SKIPPED 0.

Runs B and C are an agent choice (the planner's), not a ruling; run A is the D62-05 minimum.

## WREG quiet-diff codes (measured at PLAN_BASE, before run A)

- `# wreg_pinned_quiet_head: 0`
- `# wreg_pinned_quiet_worktree: 0`
- `# d62_03_untouched_quiet_head: 0`
- `# pinned_count: 45`

## Dispatch check at EV62-B

```
PLANS 5
INFO D8 not yet applicable
PROBLEMS 0
```

Task 1 checks (HEAD unchanged, no Phase 62 product path, no non-.planning diff from BASE, porcelain/names/diff sha256
unchanged across the runs) and the Task 2 verify one-liner (`TASK2_OK`) passed.

## Dirty worktree at run time

The runs read the developer's uncommitted bytes: 9 modified paths, `git diff` sha256
`d84eeab91bacc574086da89d0c26ea5f2bf07af9e7c552eebf88ca1a666b8e62` (equal to the planner's pre-registered value),
including `CLAUDE.md` and `tests/demo3_run_request_draft.py`. Porcelain 268 lines before and after. Not repaired (T-1-11).

## Red at baseline

Each node verbatim, as measured. It is the reference WREG-01 compares against; it is not fixed; it is put to the
developer before plan 62-03 starts.

1. `FAILED tests/test_demo0_source_classifier.py::test_a_candidate_source_cannot_be_the_authority_that_raises_demo_eligible`
   -- `AssertionError: registry/real_repository_onboarding_pilot_authority.json classified 'UNRESOLVED', expected
   CANDIDATE -- D15-10's fixture is no longer a candidate source, this test's premise no longer holds`. NOT among the
   pre-registered red candidates; PASSED in `.planning/phases/50-test-governance-expected-failures-nyquist/50-08-RUN-NODES.txt:932`.
   It classifies two files in the live sibling EMS clone; their git state there has changed.
2. `FAILED tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value` -- pre-registered
   candidate (reads the live EMS HEAD; among the nine known-failed ids of SUITE-MEASURE-PHASE-55.json).
3. `FAILED tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected` -- pre-registered candidate (same).

### Developer ruling on the red at baseline (R62-B1)

Asked 2026-11-23 at the orchestrator's own AskUserQuestion (header "Baseline red"), after EV62-B and before 62-03.
Selected label, verbatim: "Accept as reference (Recommended)". Offered description, verbatim: "All three stay in the
baseline as the measured reference. 62-05 compares node by node, so they only become findings if their outcome
changes. Proceed to 62-03." It covers exactly the three nodes above and nothing else.

## Deviations

- Git Bash crashed at start-up (exit 5, `add_item ... errno 1`, nothing ran) several times; each was re-issued. The
  run-C pre-launch process count (`62-02-C-pcount.txt`, 0) was measured with PowerShell
  `Get-CimInstance Win32_Process` (python processes whose command line contains `venv`) instead of `ps -W`, because
  Bash was crashing at that moment. Kernel-Power reads used PowerShell `Get-WinEvent` from each run's start time
  onward, as the plan states.
- The 62-01 dispatch originally omitted P0/PLAN_BASE/SCRATCH (recorded in 62-01-SUMMARY.md); not applicable here.

## Self-Check: PASSED
