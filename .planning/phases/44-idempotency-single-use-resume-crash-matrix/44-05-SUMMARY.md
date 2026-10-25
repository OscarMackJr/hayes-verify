---
phase: 44-idempotency-single-use-resume-crash-matrix
plan: 05
subsystem: run-service entry
tags: [idempotency, resume, recovery, IDEM-04, IDEM-05, IDEM-06, D44-13, D44-14, D44-19, R44-01, R44-05, R44-08, R44-12, R44-13]
requires:
  - src/hayes_verify/run_service_recovery.py (SEAL_FAILED_INTERRUPTED, VERIFY_PACKAGE_THEN_SEAL, FINISH_SEAL; 44-03)
  - src/hayes_verify/run_service_entry.py (_on_disk_state, _existing_run; 44-04)
provides:
  - src/hayes_verify/run_service_terminal.py (SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION in FAILED_CODES and STATE_OF_CODE)
  - src/hayes_verify/run_service_entry.py (_rebuild_document, _finishable, the three post-consumption handlers)
  - tests/test_run_service_resume.py (_residue and the eleven post-consumption tests)
affects:
  - plan 44-07 (RESUME and SEAL_BLOCKED_SPENT still hand over with `return None`; the pre-consumption section of tests/test_run_service_resume.py)
  - plans 44-08 and 44-09 (real crash residues, row by row)
tech-stack:
  added: []
  patterns: [recovery handlers inside one StoreRefusedError try, uncounted rebuild seam looked up through globals()]
key-files:
  created:
    - tests/test_run_service_resume.py
  modified:
    - src/hayes_verify/run_service_terminal.py
    - schemas/run_service_terminal_record.schema.json
    - src/hayes_verify/run_service_entry.py
    - tests/test_run_service_terminal.py
    - tests/test_run_service_entry.py
    - tests/test_run_service_replay.py
    - tests/test_run_service_ledger.py
    - tests/suite_shards.json
    - tests/suite_estimates.json
decisions:
  - "Planner choices applied as written: the code name, RUN_OPENED for recovery outcomes, _finishable over seal_problems, and the VERIFY_PACKAGE_THEN_SEAL match rule"
  - "A not-finishable FINISH_SEAL answers RUN_EXISTS + STORE_LOG_NOT_INTACT (exit 33), the same envelope as D44-08's REFUSE_NOT_INTACT (the plan named the code and exit, not the token)"
metrics:
  completed: 2026-10-25
  tasks: 3
  files: 10
---

# Phase 44 Plan 05: Post-consumption recovery Summary

When a request whose run was consumed but never sealed comes in again, that next invocation now
gives the run its terminal outcome. A run with no durable terminal record or package is sealed
FAILED `SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION` with a null cause. If the crash fell between the
ledger record and CONSUMED, CONSUMED is appended first. A durable package is re-verified by one
uncounted rebuild and sealed SEALED, or FAILED interrupted when it does not match. A durable
terminal record is finished with the final event that cites it. In none of these cases does the
invocation acquire again, write a ledger record or write a second package.

## Baseline and commits

- N0 = **268**, measured first at HEAD `dee0d59711`. No venv python was running, and the invariant
  check gave EXIT=0.
- Commit A: **`30299caff8`** `feat(44-05): the next invocation seals a consumed unsealed run or
  finishes it from what is durable (D44-13, D44-14, R44-01, R44-05, R44-08)`.
  - Name-status: `M` for `schemas/run_service_terminal_record.schema.json`,
    `src/hayes_verify/run_service_entry.py`, `src/hayes_verify/run_service_terminal.py`,
    `tests/suite_estimates.json`, `tests/test_run_service_entry.py`,
    `tests/test_run_service_ledger.py`, `tests/test_run_service_replay.py` and
    `tests/test_run_service_terminal.py`. That is exactly the eight files.
  - After the commit: porcelain 268. `git diff --quiet -- pyproject.toml src schemas contracts
    .gitignore` gave EXIT=0. The conftest/`__init__` check printed `0`. Nothing was deleted.
- Commit B: **`c15098c983`** `test(44-05): a consumed run is never resumed and every durable residue
  gets its outcome (IDEM-05, D44-13, D44-14)`.
  - Name-status: `M tests/suite_estimates.json`, `M tests/suite_shards.json`,
    `A tests/test_run_service_resume.py`.
  - After the commit: porcelain 268, invariant EXIT=0, conftest/`__init__` check `0`.
- With this SUMMARY written, porcelain is 269 (N0 + 1, this uncommitted file).

## Pre-registered ground truth, confirmed

| Figure | Registered | Measured |
|---|---|---|
| FAILED-code occurrences in the schema before the edit | 22 each | `"SVC_RUN_RAISED_UNEXPECTEDLY"` 22 |
| Count printed by the schema script (`$SP/44-05-schema.py`) | 22 | `occurrences 22`; it asserted that all 22 lists held exactly the four FAILED codes first |
| `grep -c` of the new code in the schema | 22 | 22 |
| `git diff --numstat` of the schema | `44 22` | `44 22` |
| Terminal test file numstat | `3 3` | `3 3` |
| Counts in `test_the_code_table_is_complete_and_shaped` at HEAD | `{"BLOCKED": 4, "FAILED": 4}`, `8 + 6 + 13`, `["FAILED"] * 4` | the same (lines 446, 448, 465) |
| Entry module-level count / collected | `(17, 11, 6)` -> `(18, 12, 6)`; 37 -> 38 | the same; `38 passed` |
| Replay collected | 11 -> 12 | `12 passed` |
| Residue R, V, A + this run's ledger record, re-run later | ends `0004-CONSUMED.json`, `0005-FAILED.json`, `stopped_at` CONSUMED | same (`test_a_crash_between_the_ledger_record_and_consumed_appends_consumed_first`) |
| `TERMINAL_PACKAGE_PRESENCE_MISMATCH` in the entry | 1, as before | 1 now, 1 at `HEAD~2` |

## Summary lines (verbatim)

| Run | File | Summary line |
|---|---|---|
| Task 1 verify (terminal + terminal gates) | `$SP/44-05-t1.txt` | `22 passed in 3.89s` |
| S9 sweep node, after the Task 2 test edits | `$SP/44-05-sweep-1.txt` | `1 passed in 49.05s` |
| single: `tests/test_run_service_entry.py` | `$SP/44-05-run_service_entry-single.txt` | `38 passed in 58.89s` |
| single: `tests/test_run_service_replay.py` | `$SP/44-05-run_service_replay-single.txt` | `12 passed in 13.14s` |
| single: `tests/test_run_service_ledger.py` | `$SP/44-05-run_service_ledger-single.txt` | `21 passed in 2.80s` |
| single: `tests/test_run_service_terminal.py` | `$SP/44-05-run_service_terminal-single.txt` | `14 passed in 1.16s` |
| Task 2 verify (11 files) | `$SP/44-05-a.txt` | `163 passed in 74.99s (0:01:14)` |
| new file, first draft run | `$SP/44-05-resume-draft.txt` | `11 passed in 6.93s` |
| S9 sweep node, after the new file | `$SP/44-05-sweep-2.txt` | `1 passed in 22.63s` |
| single: `tests/test_run_service_resume.py` | `$SP/44-05-resume-single.txt` | `11 passed in 4.74s` |
| Task 3 verify | `$SP/44-05-b.txt` | `49 passed in 34.49s` |
| post-commit gates (line length, shard partition, shard-six tools, untracked pin, consumption sweep) | `$SP/44-05-post.txt` | `46 passed in 45.25s` |

`$SP` = `C:/Users/OMack/AppData/Local/Temp/claude/C--temp-standars-hayes-verify/f25859e8-61d9-4a63-b574-4e534a5ee723/scratchpad`.

These are the six single-file lines; each estimate equals its line:
- entry: 56.89 -> 58.89
- replay: 12.94 -> 13.14
- ledger: 20.76 -> 2.8 (`21 passed in 2.80s`; written as JSON float `2.8`)
- terminal: 0.83 -> 1.16
- new `tests/test_run_service_resume.py`: 4.74

The shard-6 row was added in sorted position, after `test_run_service_request_gates.py`. Shard-6
`collected` (1735) and `seconds` (2923.06) are unchanged (S14).

## Acceptance greps

| Check | Required | Result |
|---|---|---|
| `"SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION"` in the schema | 22 | 22 |
| `LEDGER_LIMITATION`, `CAUSED_CODES` or `KNOWN_LIMITATIONS` in the terminal module diff | 0 | 0 |
| `"FAILED": 5` / `9 + 6 + 13` in the terminal test | 1 / 1 | 1 / 1 |
| `(18, 12, 6)` assert in the entry test | 1 | 1 |
| `"failed_run_interrupted"` in the entry test | 2 | 2 |
| `globals()["_rebuild_document"]` in the entry | 1 | 1 |
| `terminal.SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION` in the entry | >= 1 | 1 |
| `except Exception` in the entry | 1 | 1 |
| T-43-12/52 names, `SEAL_FINDINGS_OF_CASE` or `TERMINAL_SHA256` among the entry test's changed lines (commit A) | 0 | 0 |
| `git diff --quiet HEAD~1 HEAD -- docs/run_service/TERMINAL_RECORD_GOLDEN.json` (commit A) | EXIT=0 | EXIT=0 |
| `LEDGER_LIMITATION` among the terminal module's changed lines (commit A) | 0 | 0 |
| `^def test_` in the new file | 11 | 11 |
| `with .* as monkeypatch` in the new file | 0 | 0 |

## Pinned sites actually edited, with the ruling each cites

- `src/hayes_verify/run_service_terminal.py` (D44-19, R44-01 (c)):
  - added the constant, the last `FAILED_CODES` entry and the last `STATE_OF_CODE` entry;
  - changed the comment "eight entries" to "nine entries";
  - added one docstring bullet, wrapped onto two physical lines for the 100-column limit.
- `schemas/run_service_terminal_record.schema.json` (R44-01 (c)): the scratch script appended the
  code last in `oneOf[2]`'s root `reason_code.enum` and in each of the 21 `prefixItems` enums.
  Nothing else changed.
- `tests/test_run_service_terminal.py::test_the_code_table_is_complete_and_shaped` (D44-19, R44-01
  (c)): exactly the three count edits.
- `tests/test_run_service_entry.py` (R44-01 (a)):
  - the MATRIX row after `failed_bound_files_changed`;
  - `(17, 11, 6)` -> `(18, 12, 6)`;
  - one additive `_drive` branch, `failed_run_interrupted`. It calls `store.submit_request` with an
    empty consumed set, `NOW`, `HAYES_COMMIT` and the clean corpus digest, then publishes this
    run's ledger record with `store.publish_consumption`.
  - Numstat `36 1`. The one removed line is the old count assert.
- `src/hayes_verify/run_service_entry.py` `replay` (R44-01 (d)): the comment of the FAILED `else`
  branch now names the new code. No code line of `replay` changed.
- `tests/test_run_service_replay.py` (R44-01 (d)): added
  `test_an_interrupted_failed_run_replays_from_its_stored_record` and the import of `_drive` it
  uses. Numstat `30 0`.
- `tests/test_run_service_ledger.py::test_the_acquisition_seam_is_the_one_counted_build` (plan
  exception (g)): the AST caller set now reads `{"_acquire_document", "_rebuild_document",
  "replay"}`. Numstat `5 1`.

`LEDGER_LIMITATION`, its schema consts, `docs/run_service/TERMINAL_RECORD_GOLDEN.json` and every
`TERMINAL_SHA256` constant are byte-unchanged (R44-02). No other existing assertion went red, so
no S15 stop was needed.

## Deviations from Plan

None changed a ruled figure or assertion. The choices below are disclosed:

1. **[Discretion] Submission token of a not-finishable FINISH_SEAL.** The plan gives
   `STORE_LOG_NOT_INTACT`, exit 33, nothing written, but no token. I used `RUN_EXISTS`, the same
   envelope D44-08's `REFUSE_NOT_INTACT` returns. The objective's `RUN_OPENED` envelope is used
   only for the `StoreRefusedError` handler and for outcomes actually sealed or finished. A
   manifest that does not parse at this point gives the same `RUN_EXISTS` not-intact envelope.
   This is unreachable once the chain is intact.
2. **[Discretion] `_residue` has two extra keyword-only parameters,** `reason_code=None` and
   `stopped_at=None` (it defaults to the last state of `events`). The FAILED
   `SVC_RUN_RAISED_UNEXPECTEDLY` finish case and the inconsistent-record case cannot be built
   without them. The six parameters the plan names behave as written.
3. **[Discretion] Entry docstrings beyond the plan-named paragraph.** The paragraph ending "left
   to Phase 44's crash matrix" was replaced as directed. Two other passages would have become
   false, so I updated them inside exception (d):
   - the "Existing runs" paragraph, whose hand-over sentence now names only plan 44-07;
   - the `_existing_run` docstring, which gained a recovery paragraph and now says "Up to here
     this function calls no store writer".
4. **[Additive] A second leg in the recovery store-refusal test.** A residue at CONSUMED with
   `append_event` refused publishes the terminal record, then the final event is refused (exit 33,
   checker `("TERMINAL_RECORD_ORPHANED",)`). The next invocation finishes it FAILED interrupted.
   This leg covers the "terminal published, final event refused" shape alongside the AUTHORIZED
   leg the plan describes.
5. **[Flag, not changed] `_finishable` judges package presence, not the package digest.** As the
   plan defines it, `_finishable` is True exactly when `seal_problems` is `()`. `seal_problems`
   checks only package presence. So a durable terminal record whose `package_sha256` differs from
   a present `package.json` would be finished. The duplicate probe's `seal_intact` does compare
   that digest, so a later duplicate reads `STORE_LOG_NOT_INTACT`. I kept the plan's definition.
   The orchestrator may want plan 44-08 or 44-09 to cover this residue.
6. **[Flag, not edited] Stale docstrings outside this plan's exceptions.**
   - `tests/test_run_service_duplicate.py`'s module docstring still says "here every such run is
     still handed to the Phase 43 fresh path".
   - The `tests/test_run_service_command.py` bullet that 44-04 noted is also still stale.
   - Neither is named by this plan, so both are untouched.
7. **[Process] One non-test venv python ran during a test run.** While the entry single-file run
   was in flight, I ran the venv interpreter once to text-patch a scratch file in `$SP`. That was
   not a test process, and it read and wrote no repository file. I redid the patch with the Edit
   tool. The run it overlapped ended `38 passed in 58.89s`. No other overlap occurred: every test
   launch was preceded by a `ps` count of 0, and each background run was waited on through to its
   summary line.

No runtime denial occurred, so there were no R44-17 occurrences. Nothing was disarmed on disk. The
one disarm, `entry._finishable` -> True in `test_the_finish_check_is_load_bearing`, is a
`monkeypatch.setattr` through the fixture parameter followed by `monkeypatch.undo()`. That test
runs refused -> disarmed (event appended, checker `("TERMINAL_STOPPED_AT_MISMATCH",)`) -> restored
(refused, store byte-identical). Backups and their sha256 are in `$SP/44-05-bak-*`,
`$SP/44-05-bak2-*` and `$SP/44-05-bak.sha256`. None was needed. The WIP note is
`$SP/44-05-wip.md`.

## TDD gate compliance

Tasks 2 and 3 are `tdd="true"`. The plan orders them as a `feat` commit (A, with the ruled pin
edits and the replay test) followed by a `test` commit (B, the new file), so no failing `test(...)`
commit comes before `feat(...)`. The RED leg is in memory: `test_the_finish_check_is_load_bearing`.

## Threat surface

There is no new surface beyond the plan's threat model. Each mitigation the plan names is a test
that now exists and passes:

| Threat | Test |
|---|---|
| T-44-09 | `test_resume_after_consumption_seals_failed_interrupted_without_acquiring`, `test_a_crash_between_the_ledger_record_and_consumed_appends_consumed_first` |
| T-44-19 | `test_a_legacy_consumed_run_without_a_ledger_record_seals_failed_and_writes_no_ledger_record` |
| T-44-14 | `test_no_recovery_path_writes_a_second_package_or_rewrites_a_record`, `test_a_durable_package_is_verified_by_rebuilding_and_sealed` |
| T-44-14b | `test_a_durable_package_that_does_not_rebuild_seals_failed` |
| T-44-14c | `test_an_inconsistent_terminal_record_is_refused_not_finished`, `test_the_finish_check_is_load_bearing` |
| T-44-10b | `test_a_recovery_store_refusal_is_exit_33_and_left_for_the_next_invocation` |
| T-44-25c | the code-table test, the entry-gates stop-code test, and the import-time MATRIX assert |
| T-44-34 | the `ledger=None` leg of `test_a_durable_package_is_verified_by_rebuilding_and_sealed` |

T-44-33 (accept, R44-13) is pinned by
`test_a_duplicate_of_a_failed_interrupted_run_beside_an_unmatched_package_is_not_intact`. See
disclosure 5 for the package-digest residue.

## Known Stubs

`_existing_run` still returns None for START_FRESH, RESUME and SEAL_BLOCKED_SPENT. This is
intentional: the comment at that line names plan 44-07.

## Self-Check: PASSED

- `tests/test_run_service_resume.py` exists at `c15098c983`. The nine other modified files exist
  at `30299caff8` / `c15098c983`.
- `git log` contains `30299caff8` and `c15098c983`.
- Porcelain is 269 = N0 + 1, this uncommitted SUMMARY.md.
