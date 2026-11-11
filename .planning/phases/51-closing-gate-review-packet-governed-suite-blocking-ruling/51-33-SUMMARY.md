---
phase: 51-closing-gate-review-packet-governed-suite-blocking-ruling
plan: 33
subsystem: demo0-mutation-kill-harness
tags: [gap-closure, m19-34, killer-leg-retry, tdd]
requires: [51-32]
provides: [_run_leg harness-wide killer-leg retry, _is_environmental_timeout, _KillerLegTimeoutPersisted]
affects: [51-34, 51-29]
key-files:
  created: []
  modified:
    - tests/test_demo0_summary_mutation_kills.py
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-RED-OBSERVATIONS.md
requirements-completed: []
duration: about 6 min (executor)
completed: 2026-11-11
---

# Phase 51 Plan 33: killer legs retried on an environmental timeout (R51-106 fix 3, R51-107, R51-108) Summary

Both tasks and the code commit by a gsd-executor; this SUMMARY and the tracking by the orchestrator.

- P0 `7af153b41d17c658418c22e83477205689e80996`; N0 268. First command:
  `FIX3 RULINGS True {'Fix 3 place': [['Harness-wide']], 'Fix 3 key': [['Raw and walk refusal']]}`.
- RED: `2 failed in 0.42s`; in both tests the M19-34 fake's first unmutated leg escaped the generic
  test at `:947` with no retry (a raw `subprocess.TimeoutExpired`, and the AssertionError carrying
  `WALK_GIT_TIMEOUT`); no import, attribute, name or collection error.
- GREEN (8 new ids, `[M19-01]`, `[M19-13]`, `[M19-23]`, `[M19-35]`, ledger and restore tests):
  `14 passed in 0.92s`; Task 2 verify `9 passed in 0.39s`; consumption sweep `1 passed in 23.31s`;
  line length `8 passed in 2.57s`; ruff `All checks passed!`; mutation-kill file collects `56`
  (the plan's prediction).
- Code (tests only): `KILLER_LEG_TIMEOUT_ATTEMPTS = 3`; `_KillerLegTimeoutPersisted(RuntimeError)`;
  `_is_environmental_timeout(exc)` = a raw `TimeoutExpired` or `m.WALK_GIT_TIMEOUT in str(exc)`, with no
  `'TimeoutExpired: '` text key (R51-108); `_run_leg(leg)` catches `Exception` only, re-raises anything
  else at once, and after the last attempt raises `_KillerLegTimeoutPersisted`, which is never an
  AssertionError, so a persisting timeout is never a kill and never a pass.
- R51-107 Harness-wide: removed lines (`HEAD~1 HEAD`) are exactly the six `killer()` calls of
  `test_every_declared_mutant_is_killed_by_its_named_control`, now `_run_leg(killer)` with their
  comments kept; numstat `242 6`; orchestrator re-check of removed lines: `6`.
- Commit `cb591b8e9bb37fc98d1ea2c74dcc28988ad04af7`: `M 51-RED-OBSERVATIONS.md`,
  `M tests/test_demo0_summary_mutation_kills.py`; porcelain 268; no change under src, schemas or
  scripts; S7 holds.
- Tests: 8 added (`def test_` 10 -> 18), including three in-memory legs (retry, key, error kind).
- The full mutation-kill file was not run here; it is 51-34 Run A (orchestrator).

## Disclosed, not closed (R51-108)

A demo0_git_reader timeout surfaces as the IN-05 text `TimeoutExpired: ` inside another refusal (for
example `HAYES_REPOSITORY_UNRESOLVED`). It is neither a raw TimeoutExpired nor the WALK_GIT_TIMEOUT
refusal, so `_run_leg` does not retry it; `test_a_genuine_killer_failure_is_never_retried` pins this.
Under `Harness-wide`, such a refusal could still be read as a kill in an inert mutated leg of
M19-19..M19-28, M19-32, M19-33 or M19-34. This is T-51-171, accepted.

## Deviations

None in code or scope. Notes: the ledger's Task 2 removed-line check ran against `HEAD` before the
commit (same output as the post-commit `HEAD~1 HEAD` form); the three legs disarm through
`monkeypatch.setitem(globals(), ...)` in the test file, as 51-32's leg does; small private helpers
were appended with the tests; no import added.

Ruling citations: R51-106, R51-107, R51-108 by their own ids; never R51-99 for R51-100..R51-104.

## Next

51-34 (orchestrator: Run A full mutation-kill file, Run B companion set, Run C collected count; then
the R51-109 and R51-111 line-neutral amendments), by explicit id.
