---
phase: 51-closing-gate-review-packet-governed-suite-blocking-ruling
plan: 31
subsystem: demo0-summary-walk
tags: [gap-closure, m19-34, walk-timeout, tdd]
requires: [51-27]
provides: [_run_walk_git bounded re-issue, WALK_GIT_TIMEOUT named refusal, _walk_root_confirmed]
affects: [51-32, 51-33, 51-34, 51-29]
key-files:
  created:
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-31-BUILD-CHECK.py.txt
  modified:
    - src/hayes_verify/demo0_summary.py
    - tests/test_demo0_summary.py
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-RED-OBSERVATIONS.md
requirements-completed: []
duration: about 25 min
completed: 2026-11-11
---

# Phase 51 Plan 31: walk git timeouts re-issued, then a named refusal (R51-106 fixes 1 and 2, R51-110) Summary

Tasks 1-2 by a gsd-executor (uncommitted); Task 3, the precondition build and the commit by the
orchestrator.

- P0 `ab00030fca731266d179877f94fdc8ce2335611c`; N0 268. First command:
  `FIX2 SCOPE RULING True [['Walk incl. root check']]`.
- RED: `4 failed in 1.23s`, each on the escaping `subprocess.TimeoutExpired` raised by the fake (no
  import, attribute, name or collection error).
- GREEN (8 node ids): `8 passed in 1.77s`. Pins (sanctioned-reader, Phase 15 discovery, claim-gate,
  crash-matrix, consumption sweep; 7 nodes): `7 passed in 37.14s`. Line length: `8 passed in 4.52s`.
  Ruff on the two files: `All checks passed!`. BUILD-CHECK `--self-test`: `SELF-TEST 5 passed`.
- Code (section E.1 of `demo0_summary.py`): `WALK_GIT_TIMEOUT`, `WALK_GIT_TIMEOUT_ATTEMPTS = 3`,
  `_WALK_GIT_TIMEOUT_ERRORS = (stream_git_object_provider.subprocess.TimeoutExpired,)`,
  `_run_walk_git` (bounded re-issue, then `Demo0SummaryRefusedError` naming WALK_GIT_TIMEOUT) and
  `_walk_root_confirmed` (R51-110: converts a root-check timeout to the refusal, no re-issue). Exactly
  three src lines removed (the two call lines and `if not repository_root_confirmed(...)`); `main`
  unchanged (it already returns 6); no new import; `import subprocess` count 0.
- Provider untouched: `stream_git_object_provider.py` sha256 `d4645052c96529f13f664aca3019f4c66dcee74f1c58a567d9f3daf972cf706f`.
- Builds at one HEAD (P0): before (nothing edited) exit 0 in 207 s; after (fix applied, uncommitted)
  `BUILD 0 209.30`; `--compare`: `BUILD EQUAL True`, `COMMITTED SUMMARY e25c85e54d570d48d0c4ed705643b1c3eb866471340845e6be2b2bc9feaee2a3 True`, exit 0.
- Real walk through the new helpers: `1 passed in 207.44s (0:03:27)`.
- Commit `a9a5948c53f4912932cb77f8a57aabc4d408d00b`: `A 51-31-BUILD-CHECK.py.txt`, `M 51-RED-OBSERVATIONS.md`,
  `M src/hayes_verify/demo0_summary.py`, `M tests/test_demo0_summary.py`; porcelain 268 after;
  `git diff --quiet HEAD -- generated/demo/demo_0_summary.json src/hayes_verify/stream_git_object_provider.py` exit 0.
- Tests: 7 added (`def test_` 44 -> 51), none removed or changed.

## Residuals (disclosed)

- T-51-142 (R51-110): a TimeoutExpired from `anchor_status` in `measure_pushes`
  (`stream_git_object_provider.py:479`, `:491`) can still escape `main` as a traceback.
- T-51-143: between this commit and 51-33's, a walk timeout in an inert M19-34 mutated leg would reach
  the harness as an AssertionError carrying WALK_GIT_TIMEOUT and read as a kill; no mutation-kill run
  is measured in that window (51-34 Run A follows 51-33).

## Deviations

1. `_walk_root_confirmed` raises the refusal `from exc` (the TimeoutExpired stays chained); behaviour
   unchanged.
2. BUILD-CHECK `--self-test` has five checks (the plan named three; added: the differing key is named,
   an outside path is accepted).
3. Test helpers `_RecordingWalkGit`, `_rev_parse_times_out`, `_WALK_TIMEOUT`, `_WALK_COMMIT_BODY` added
   with the tests.
4. The Task 3 ledger quote shows the shell `time` output's tabs as single spaces (stated in the ledger).

Ruling citations: R51-106, R51-110 by their own ids; never R51-99 for R51-100..R51-104.

## Next

51-32 (memo of `_default_walk`, R51-106 fix 4), by explicit id; `--gaps-only` only after 51-34 Task 2.
