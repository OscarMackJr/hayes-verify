---
phase: 44-idempotency-single-use-resume-crash-matrix
plan: 04
subsystem: run-service entry
tags: [idempotency, duplicate, ledger, IDEM-02, IDEM-03, D44-03, D44-05, D44-06, D44-07, D44-08, D44-17, R44-01, R44-10, R44-14]
requires:
  - src/hayes_verify/run_service_recovery.py (decide, LEDGER_*, RETURN_DUPLICATE, REFUSE_NOT_INTACT; 44-03)
  - src/hayes_verify/run_service_store.py (read_consumption, read_consumed_ids, LEDGER_REFUSAL_CODES; 44-02)
provides:
  - src/hayes_verify/run_service_entry.py (_on_disk_state, _existing_run, SUBMISSION_RUN_EXISTS, the main() ledger read)
  - tests/test_run_service_duplicate.py (SC2 duplicate tests)
affects:
  - plans 44-05 and 44-07 (replace the `return None` hand-over action by action)
tech-stack:
  added: []
  patterns: [read-only existing-run probe looked up through globals(), decision reduced to the seven recovery keys]
key-files:
  created:
    - tests/test_run_service_duplicate.py
  modified:
    - src/hayes_verify/run_service_entry.py
    - tests/test_run_service_entry.py
    - tests/test_run_service_entry_gates.py
    - tests/test_run_service_command.py
    - tests/suite_shards.json
    - tests/suite_estimates.json
decisions:
  - "Planner choices applied as written: RUN_EXISTS token in the entry; root refusal from the probe is _envelope(reason_code=code), any other store refusal carries RUN_EXISTS and the run id"
metrics:
  completed: 2026-10-25
  tasks: 2
  files: 7
---

# Phase 44 Plan 04: Duplicate path and the command's ledger read Summary

A request that passes stage 1 and whose run is already on disk is now answered from the stored
files before anything is evaluated or written: an intact sealed run returns its stored outcome under
`RUN_EXISTS` with its original exit (0, 30 or 31); a tampered run is `STORE_LOG_NOT_INTACT`, exit 33.
The `-m` command passes the store's own ledger (`store.read_consumed_ids`) instead of `frozenset()`.

## Baseline and commits

- N0 = **268**, measured first at HEAD `efb074169b` (no venv python running; invariant EXIT=0).
- Commit A: **`6e01d0b164`** `feat(44-04): duplicate path before evaluation and the command reads the
  ledger (D44-03, D44-05..D44-08, D44-17, R44-01, R44-10)`. Name-status: `M
  src/hayes_verify/run_service_entry.py`, `M tests/suite_estimates.json`, `M
  tests/test_run_service_command.py`, `M tests/test_run_service_entry.py`, `M
  tests/test_run_service_entry_gates.py`. Porcelain after: 268. `git diff --quiet -- pyproject.toml
  contracts .gitignore` EXIT=0 (also with `src schemas`). conftest/`__init__` check `0`. No deletions.
- Commit B: **`3d6c0a77ee`** `test(44-04): a duplicate returns the existing record and leaves the
  store byte-identical (IDEM-02, SC2)`. Name-status: `M tests/suite_estimates.json`, `M
  tests/suite_shards.json`, `A tests/test_run_service_duplicate.py`. Porcelain after: 268. Invariant
  EXIT=0 (also with `src schemas`). conftest/`__init__` check `0`.
- After this SUMMARY is written: porcelain 269 (N0 + 1, this uncommitted file).

## Pre-registered ground truth, confirmed at HEAD before editing

| Figure | Registered | Measured |
|---|---|---|
| `grep -c '"STORE_RECORD_EXISTS"' tests/test_run_service_entry.py` | 5 | 5 |
| collected: entry / command / entry-gates | 37 / 15 / 14 | 37 / 15 / 14 (`$SP/44-04-collect-before.txt`) |
| TERMINAL_SHA256 of the clean run | `f92ab076...7874` | same (asserted in the re-pointed site 1 and in the new file) |

## Summary lines (verbatim)

| Run | File | Summary line |
|---|---|---|
| single: `tests/test_run_service_command.py` | `$SP/44-04-run_service_command-single.txt` | `17 passed in 17.20s` |
| single: `tests/test_run_service_entry.py` | `$SP/44-04-run_service_entry-single.txt` | `37 passed in 56.89s` |
| single: `tests/test_run_service_entry_gates.py` | `$SP/44-04-run_service_entry_gates-single.txt` | `14 passed in 5.69s` |
| S9 sweep node, after the Task 1 test edits | `$SP/44-04-sweep-1.txt` | `1 passed in 49.83s` |
| Task 1 verify | `$SP/44-04-a.txt` | `140 passed in 130.22s (0:02:10)` |
| new file, first draft run | `$SP/44-04-duplicate-draft.txt` | `13 passed in 14.37s` |
| S9 sweep node, after the new file | `$SP/44-04-sweep-2.txt` | `1 passed in 49.54s` |
| single: `tests/test_run_service_duplicate.py` | `$SP/44-04-duplicate-single.txt` | `13 passed in 10.49s` |
| Task 2 verify | `$SP/44-04-b.txt` | `67 passed in 85.79s (0:01:25)` |
| post-commit gates (line length, shard partition, shard-six tools, untracked pin, consumption sweep) | `$SP/44-04-post.txt` | `46 passed in 90.01s (0:01:30)` |

`$SP` = `C:/Users/OMack/AppData/Local/Temp/claude/C--temp-standars-hayes-verify/f25859e8-61d9-4a63-b574-4e534a5ee723/scratchpad`.

Counts after commit A: command 17 (one replaced, two added), entry 37, entry-gates 14, as
registered. The new file has 11 test functions and collects 13 (the SC2 test is parametrized over
`sealed`, `blocked`, `failed_unusable`).

Estimates (`tests/suite_estimates.json`): command 9.0 -> 17.2 (`17 passed in 17.20s`), entry 30.98
-> 56.89 (`37 passed in 56.89s`), entry-gates 13.19 -> 5.69 (`14 passed in 5.69s`), new
`tests/test_run_service_duplicate.py` 10.49 (`13 passed in 10.49s`). Shard-6 row added in sorted
position (after `test_run_service_consumption.py`); shard-6 `collected` 1735 and `seconds` 2923.06
unchanged (S14).

## Acceptance greps

| Check | Required | Result |
|---|---|---|
| `"STORE_RECORD_EXISTS"` in the entry test file | 3 (5 before) | 3 |
| `"RUN_EXISTS"` in the entry test file | >= 2 | 2 |
| `def test_the_command_passes_an_empty_consumed_set` | 0 | 0 |
| the three new command test defs | 3 | 3 |
| `R44-14` in the entry module | >= 2 | 3 (module, `run()`, `main()` docstrings) |
| `assert len(closure) == 17` | 1 | 1 |
| `"hayes_verify.run_service_recovery",` in entry-gates | 2 | 2 |
| `assert len(sites) == 15` | 1 | 1 |
| `globals()["_existing_run"]` in the entry | 1 | 1 |
| `store.read_consumed_ids(` in the entry | 1 | 1 |
| `consumed_ids=frozenset()` in the entry | 0 | 0 |
| `except Exception` in the entry | 1 | 1 |
| T-43-12/52 test names in `git diff HEAD~1 HEAD` of the entry test file (at commit A) | 0 | 0 |
| `^def test_` in the new file | 11 | 11 |
| `with .* as monkeypatch` in the new file | 0 | 0 |

## Pinned sites actually edited

- `tests/test_run_service_entry.py::test_a_second_seal_is_refused` (D44-17 site 1): removed
  `assert again["reason_code"] == "STORE_RECORD_EXISTS"` and `assert entry.exit_code_of(again) == 33`;
  added `submission == "RUN_EXISTS"`, `terminal_state == "SEALED"`, `run_id == run_id`,
  `terminal_record_sha256 == TERMINAL_SHA256`, exit 0. The listing and terminal-bytes asserts are kept.
- `tests/test_run_service_entry.py::test_the_pre_run_applicability_check_is_load_bearing` (D44-17
  site 2): removed the two `occupied` lines; added `before_occupied = _listing(store_root)`, the
  `RUN_EXISTS` / `BLOCKED` / `SVC_APPLICABILITY_NOT_BOUND` / exit 30 asserts and
  `assert _listing(store_root) == before_occupied`; docstring "then exit 33" and the Leg 3 comment
  re-worded to the duplicate of the BLOCKED run (exit 30, D44-17).
- `tests/test_run_service_command.py` (D44-17 site 3): `test_the_command_passes_an_empty_consumed_set`
  and its banner replaced by `test_the_command_reads_the_consumption_ledger` (its last
  `commit_sha` leg kept verbatim: exit 32 `SVC_AUTHORIZATION_OUT_OF_SCOPE`); added
  `test_a_duplicate_whose_pinned_files_changed_exits_34_and_writes_nothing` (R44-10) and
  `test_a_bad_ledger_answers_33_before_an_unreadable_fixture_manifest` (R44-14 change 2), two private
  helpers `_ledger_record_bytes` and `_plant_malformed_ledger`, and the imports `store` and
  `_target_snapshot`.
- `tests/test_run_service_entry_gates.py` (R44-01 (b)): `ENTRY_FIRST_PARTY` and `MEASURED_CLOSURE`
  each gained `"hayes_verify.run_service_recovery"`; `assert len(closure) == 16` -> `17`.
  `MEASURED_LOCATION_READS`, `MEASURED_LOCATION_SITES`, `assert len(sites) == 15` untouched.

Removed lines in the two pinned entry files at commit A: exactly the four D44-17 assertion lines, the
two docstring/comment lines and `assert len(closure) == 16`. No other existing assertion went red; no
S15 stop was needed.

## Deviations from Plan

None that changed a ruled figure or assertion. Disclosed choices:

1. **[Discretion] Entry module docstring, "Consumption" paragraph.** The sentence "An identical
   request is refused by the store's STORE_RECORD_EXISTS on its manifest" (kept by 44-02) is no
   longer true for an intact sealed run; it now reads "is answered by the existing-run path below,
   or else refused by the store's STORE_RECORD_EXISTS on its manifest". Within Task 1's allowance
   for the entry module.
2. **[Not edited, flagged] `tests/test_run_service_command.py` module docstring.** Its bullet
   "D43-03 / T-43-14: the command passes an empty `frozenset` of consumed ids, and a second request
   with the same identity is refused by the store" is now stale. The plan's exception (c) names only
   the test, its banner and the two added tests, so I left the module docstring untouched. The
   orchestrator may want it re-worded in a later plan.
3. **[Additive controls in new tests]** `test_a_duplicate_whose_pinned_files_changed_...` ends with a
   control leg (files restored: the probe is reached once and the answer is `RUN_EXISTS`, exit 0,
   store unchanged), proving its recorder is load-bearing. `test_a_request_refused_at_stage_one_...`
   ends with a control leg (a valid request reaches `_on_disk_state` once). Both are additions inside
   tests this plan creates.
4. **[Interpretation] Manifest tamper.** A non-canonical manifest is refused by `store.read_run`
   itself (`STORE_LOG_NOT_INTACT`), which the probe returns as `RUN_EXISTS` + run id + that code, exit
   33 -- the same envelope as `REFUSE_NOT_INTACT`.
5. **[Process] Waiting for background runs.** Every run of a minute or more went through
   `run_in_background` with output in `$SP`, one at a time (`ps` count 0 before each launch). To wait,
   I ran a foreground loop that polled the `$SP` output file for its summary line (`sleep 3`
   between checks). Each completion notice arrived immediately after the loop returned, and no run
   was launched before the previous notice. The summary lines above come from the `$SP` files.

No runtime denial occurred, so there were no R44-17 occurrences. Nothing was disarmed on disk; every
disarm is a `monkeypatch.setattr` through the fixture parameter followed by `monkeypatch.undo()`.
The backups and their sha256 are in `$SP/44-04-bak-*` and `$SP/44-04-bak.sha256`; none was needed.

## TDD gate compliance

Both tasks are `tdd="true"`. The plan orders them as a `feat` commit (A, with the re-pointed and
new command tests) followed by a `test` commit (B, the new SC2 file), so there is no failing
`test(...)` commit before `feat(...)`. The RED legs are in memory:
`test_the_duplicate_check_is_load_bearing` shows `RUN_EXISTS` -> disarmed `STORE_RECORD_EXISTS` 33
with the store byte-identical -> restored `RUN_EXISTS`. In the ledger-read test, rebinding
`store.read_consumed_ids` returns the recorder to the empty set.

## Threat surface

No new surface beyond the plan's threat model. The probe and the ledger read only read: the
mitigations named for T-44-05, T-44-05b, T-44-06, T-44-06b, T-44-04d, T-44-25, T-44-25b and T-44-26
exist and pass, and T-44-18 (accept, R44-14) is pinned by both named tests.

## Known Stubs

The `return None` hand-over in `_existing_run` for START_FRESH, RESUME, SEAL_BLOCKED_SPENT,
SEAL_FAILED_INTERRUPTED, VERIFY_PACKAGE_THEN_SEAL and FINISH_SEAL is intentional. A comment at that
line names plans 44-05 and 44-07.

## Self-Check: PASSED

- `tests/test_run_service_duplicate.py`, `src/hayes_verify/run_service_entry.py` and the four edited
  test/data files exist at `3d6c0a77ee`.
- `git log` contains `6e01d0b164` and `3d6c0a77ee`.
- Porcelain is 269 = N0 + 1 (this uncommitted SUMMARY.md).
