---
phase: 45-live-entry-on-recorded-responses-closing-re-measurement
plan: 09
subsystem: run-service
tags: [retained-set, replay, acceptance, gap-closure, load-bearing-tests]
requires:
  - phase: 45-live-entry-on-recorded-responses-closing-re-measurement
    provides: 45-08 gap commit 8eb1c66549, 45-REVIEW-2.md, R45-05, the orchestrator record after re-review 2
provides:
  - CR45R2-C1 closed (every FAILED class of a retained run replays clean only over its bound set; BLOCKED unguarded)
  - CR45R2-W1 closed (alias check reads records and supplied, slot-check normalisation)
  - CR45R2-W2 closed (a set that serves no record is RETAINED_RESPONSE_UNBOUND; orchestrator selection)
  - CR45R2-W3 closed (uncoded read error is RETAINED_SET_UNREADABLE; a set given for a null binding is REPLAY_CORPUS_MISMATCH; orchestrator selection)
affects: [45-06, 45-07]
tech-stack:
  added: []
  patterns: [in-memory disarm legs on a second pytest.MonkeyPatch(), dispatch disarm via a SimpleNamespace copy of lifecycle]
key-files:
  created: [tests/test_run_service_retained_gaps_two.py]
  modified:
    - src/hayes_verify/run_service_retained.py
    - src/hayes_verify/run_service_entry.py
    - tests/suite_shards.json
    - tests/suite_estimates.json
requirements-completed: [LIVE-02, LIVE-03]
duration: single session
completed: 2026-11-01
---

# Phase 45 Plan 09: Second-round review gap closure Summary

Replay of a FAILED retained run is `REPLAY_CORPUS_MISMATCH` over any set but the bound one whatever its reason class, the retained-alias refusal no longer depends on one spelling of a label, a set that serves nothing is refused, and a malformed set is a finding rather than a traceback, with no new code, count or pin.

## Commit

- `c89ef03c78` fix(45-09): every FAILED replay of a retained run needs its bound set; alias variants, empty and malformed sets refused (CR45R2-C1, W1, W2, W3)
  - `git show --name-status HEAD`: M `run_service_entry.py`, M `run_service_retained.py`, M `suite_estimates.json`, M `suite_shards.json`, A `test_run_service_retained_gaps_two.py` (exactly the five paths).

N0 = 268 at HEAD fa371b65c0; `git status --porcelain | wc -l` = 268 after the commit and after every run. `git diff --quiet -- pyproject.toml contracts .gitignore` EXIT=0. No existing test file edited: `git diff --quiet HEAD~1 HEAD -- <the nine listed test files>` EXIT=0.

## What changed

- `run_service_retained.py`: new `_source_names_retained` (prefix without case, `/`-split lower-cased segments, as `demo3_fixture_run.source_slot_problems`); `carries_retained_alias` reads `records` and `supplied`; new `_set_serves_a_record` (refuses `RETAINED_RESPONSE_UNBOUND`, "the set serves no record"); the verifier body moved unchanged into `_verified_view`, and `verify_retained_set` converts `_READ_ERRORS` into `RETAINED_SET_UNREADABLE`.
- `run_service_entry.py`: `_replay_retained_matches` returns `retained_set_directory is None` for a null binding; `replay` FAILED branch refuses `REPLAY_CORPUS_MISMATCH` before the reason-class dispatch; the ASSEMBLY+retained branch keeps only the stored-cause binding. BLOCKED branches unchanged.
- Counts: `RETAINED_CAUSE_CODES` 14, `REPLAY_FINDING_CODES` 13 (printed 14 13). Scratch AST count on `run_service_entry.py`: HEAD seal_sites 14 except_Exception 2; NOW seal_sites 14 except_Exception 2; top-level names equal to HEAD's.

## Summary lines (verbatim)

- RED at HEAD (src written back to the `git show HEAD:` bytes, then restored; sha256 `eaffa38c...6f200` retained, `c69e5b5a...902b` entry, equal before and after): `23 failed in 5.85s` for the first, parametrised form of the file. After folding the W1 plants into loops to match the planned 15 nodes the same checks run. RED assertions: W1 variants sealed (`package_sha256` `41e0e0e0...`, `4dcf03b3...`, `8aab0ee2...`, `802670e7...`, `cbb2c0c6...`) instead of refusing; C1 `AssertionError: ('other', ())` for each class; BLOCKED disarmed leg `AssertionError: ()` (HEAD has no guard to route to); W3 `TypeError: string indices must be integers, not 'str'`; W2 and the read-error test failed on the missing refusal. No RED was an ImportError or an absent name.
- Task 1 and 2 verify (retained gaps_two, gaps, retained, refusals, closure, recovery, replay, resume, ledger, run before the W1 loop fold): `158 passed in 88.05s (0:01:28)`.
- gaps_two alone: `15 passed in 4.40s` (estimate 4.4 in `tests/suite_estimates.json`).
- Run (a), every `tests/test_run_service_*.py`, one process, after the commit: `1339 passed in 476.94s (0:07:56)`.
- Run (b), lint line-length, shard partition, completeness, six-tools, demo1a boundaries, demo2 confinement, demo1b phase30 governance, consumption-record sweep: `94 passed in 70.82s (0:01:10)`.
- Run (c), observation-log run over the eight other `tests/test_run_service_retained*.py` files: `86 passed in 73.70s (0:01:13)`. Compare, verbatim:

```
NODES 62 62
LINES 192 192
DIFF_NODES 0
```

## Pre-registered values as measured

All C1 rows (four classes by bound, other, none, empty: `()` then three `REPLAY_CORPUS_MISMATCH`), the stored causes (None, `STORE_WRITE_FAILED`, None, None), the guard disarm (other `()`, empty `()`, restored MISMATCH), the five W1 plants refused with the disarm sealing `41e0e0e0280e6ea6d9d035f7843fa3a79d0a1df656f53681b9d8902a85479ed0`, the zero-binding set digest `08276b06...481f` refused `RETAINED_RESPONSE_UNBOUND` and verifying when disarmed, the malformed set `RETAINED_SET_UNREADABLE` (`TypeError` when `_READ_ERRORS` is `()`), the fixture-only replay (none `()`; good, malformed, missing directory MISMATCH; disarm gives `REPLAY_PACKAGE_UNREBUILDABLE`), the FAILED fixture-only replay (none `()`, good and malformed MISMATCH), and the BLOCKED run (`SVC_RESUME_INPUT_CHANGED`, cause `RETAINED_SET_SHA256`, binds `97cf9d45...5180`, replay over the changed set `()`, dispatch-disarmed MISMATCH, restored `()`) equal their pre-registered values; each is asserted in `tests/test_run_service_retained_gaps_two.py`.

## Deviations from Plan

**1. [Rule 1 - Bug] Case-insensitive directory collision in the W1 variant builder.** `Retained` and `RETAINED` variant directories collide on this filesystem. The helper now prefixes a running index. Test-only, in the new file.

**2. [Plan reading] Node count.** The plan expects 15 new nodes (1339 = 1324 + 15). The W1 plants are looped inside the two W1 tests, not parametrised, so the count is 15. RED was first measured on the parametrised draft.

**3. Plain name lookup.** `carries_retained_alias` calls `_source_names_retained` as a plain module global (resolved at call time, the disarm point), not through `globals()`; the plan says "module-global lookup at call time", which this is.

## Dispositions and carried items

- CR45R2-W2 and CR45R2-W3 are orchestrator selections under the standing delegation, not developer rulings. CR45R2-C1 and W1 complete R45-05's text per the orchestrator record after re-review 2.
- Carried and not touched: CR45R2-I1..I3 and CR45-W2 (T-45-74, accepted).
- R45-03 disclosure: the corpus under every set is the Phase 30 synthetic corpus `tests/fixtures/demo1b/transport/recorded_responses.json`, authored for fixture use only and never a live capture. `RETAINED_GITHUB_RESPONSE` means retained through the transport fetch seam, and is never "obtained from GitHub". No live run, acquisition, push or merge occurred.

## Threat coverage

T-45-63 `test_every_failed_class_of_a_retained_run_needs_its_bound_set` (4 nodes) and `test_the_failed_replay_guard_is_load_bearing`; T-45-64 `test_a_blocked_retained_replay_is_not_guarded`; T-45-65 the three W1 tests; T-45-66 `test_a_set_that_serves_no_record_is_refused` and `test_set_serves_a_record_is_load_bearing`; T-45-67 four tests of Tasks 1 and 2; T-45-68 the refusal test sees `RETAINED_RESPONSE_UNBOUND` through the wrapper, and the unedited refusals file passed; T-45-69 counts above and the crash-matrix and ledger tests inside run (a); T-45-70 and T-45-71 as shown above. All tests exist and ran.

## Known Stubs

None.

## Self-Check: PASSED

- `tests/test_run_service_retained_gaps_two.py` present and committed in `c89ef03c78`; `git show --name-status HEAD` lists exactly five paths; porcelain 268.
- 6 `_is_load_bearing` test names, 11 `pytest.MonkeyPatch()` occurrences, 0 `with ... as monkeypatch`, 0 unqualified "from github" lines.
