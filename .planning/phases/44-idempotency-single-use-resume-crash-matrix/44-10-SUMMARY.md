---
phase: 44-idempotency-single-use-resume-crash-matrix
plan: 10
subsystem: run-service entry (recovery, FINISH_SEAL)
tags: [idempotency, gap-closure, CR44-01, IDEM-06, IDEM-02, D44-08, D44-14, R44-25, R44-26, T-44-40, T-44-41, T-44-42]
requires:
  - src/hayes_verify/run_service_entry.py (`_finishable`, the FINISH_SEAL handler, `_on_disk_state`)
  - tests/test_run_service_resume.py (`_residue`, `_next`, `_record_publishes`, `_mtimes`, `OTHER_PACKAGE_BYTES`)
provides:
  - "`_finishable` with the package digest condition: FINISH_SEAL never appends a final event over a package the terminal record does not cite"
  - tests/test_run_service_resume.py (`_unmatched`, the named refusal test, its in-memory load-bearing control)
affects:
  - Phase 44 close (re-review of this fix, written to a new report path; verification)
tech-stack:
  added: []
  patterns: [in-memory disarm through the monkeypatch fixture's setattr, then undo, in one load-bearing test]
key-files:
  created: []
  modified:
    - src/hayes_verify/run_service_entry.py
    - tests/test_run_service_resume.py
    - tests/suite_estimates.json
decisions:
  - "The `_finishable` docstring cites (D44-08) only, not CR44-01, so the fix adds no token absent from the HEAD copy (R44-26)"
metrics:
  completed: 2026-10-28
  tasks: 2
  files: 3
---

# Phase 44 Plan 10: FINISH_SEAL refuses a terminal record beside a package it does not cite (CR44-01) Summary

This closes CR44-01 with one fix commit. `_finishable` now applies the same digest condition that
`_on_disk_state` uses for `seal_intact` (D44-08). FINISH_SEAL used to append `0007-SEALED.json` and
exit 0 over a `package.json` whose sha256 the terminal record did not cite. Now the first call over
that residue already answers `RUN_EXISTS` + `STORE_LOG_NOT_INTACT`, exit 33, writes nothing, and
leaves the store byte-identical. Every later call gives the same answer. No Warning or Info finding
was touched (R44-25).

## Baseline and commits

- **N0 = 268.** No venv python was running at the start, and HEAD was `b609f8a694`.
- **S15 stop and resumption.** The token check at Task 1 step 4 first printed `NEW_TOKENS ['CR44']`,
  which is an S15 stop (DS-17). The developer ruled R44-26 ("Drop CR44-01 from docstring
  (Recommended)"), and it was committed alone at `8503676e85`. Work resumed at step 4 from that HEAD.
- **Fix commit: `024fe80430`**, parent `8503676e85`. Message: `fix(44-10): FINISH_SEAL refuses a
  terminal record beside a package it does not cite (CR44-01, R44-25, D44-14, D44-08)`.
  - `git show --name-status --format= HEAD` lists exactly `M src/hayes_verify/run_service_entry.py`,
    `M tests/suite_estimates.json` and `M tests/test_run_service_resume.py`. Porcelain is 268.
  - `git diff --quiet -- pyproject.toml contracts .gitignore` gives EXIT=0.
  - Estimate for the resume file: `31 passed in 17.76s` became `33 passed in 8.23s`.
- **Now.** With this SUMMARY written, porcelain is 269 (N0 + 1, this uncommitted file).

## RED evidence (against unmodified src)

`$SP/44-10-red.txt`, summary line `2 failed in 0.84s`. Both failures are assertion failures on the
envelope:
- `test_a_terminal_record_beside_an_unmatched_package_is_refused_not_finished`:
  `assert 'RUN_OPENED' == 'RUN_EXISTS'` at `tests\test_run_service_resume.py:986`. The envelope
  carried `package_sha256: '94826fc0...e2a3'` and `reason_code: None`.
- `test_the_finish_digest_check_is_load_bearing`, refused leg: `assert None ==
  'STORE_LOG_NOT_INTACT'` at `:1027`. This was expected before the fix.

pytest truncated the envelope, so a read-only scratch script (`$SP/44-10-red-observe.py`, output
`$SP/44-10-red-observe.txt`) observed the same residue against the same src. It imports the test
helpers and writes only under `$SP`. It confirmed the pre-registered ground truth:
- first call: `submission 'RUN_OPENED'`, `terminal_state 'SEALED'`, exit 0, last event
  `0007-SEALED.json`;
- later call: `RUN_EXISTS STORE_LOG_NOT_INTACT None`, exit 33. This is the permanent breakage
  CR44-01 describes.

## The load-bearing leg (in memory)

`test_the_finish_digest_check_is_load_bearing` passes after the fix. A second read-only scratch
script (`$SP/44-10-legs-observe.py`, output `$SP/44-10-legs.txt`) printed each leg's envelope. It
rebinds `entry._finishable` in memory to the same pre-fix body and restores it in a `finally`:

| Leg | Submission | reason_code | terminal_state | Exit | Last event | Store unchanged |
|---|---|---|---|---|---|---|
| ARMED (fixed) | RUN_EXISTS | STORE_LOG_NOT_INTACT | None | 33 | `0006-EVALUATING.json` | True |
| DISARMED (pre-fix body) | RUN_OPENED | None | SEALED | 0 | `0007-SEALED.json` | False |
| DISARMED, later call | RUN_EXISTS | STORE_LOG_NOT_INTACT | None | 33 | — | — |
| RESTORED | RUN_EXISTS | STORE_LOG_NOT_INTACT | None | 33 | `0006-EVALUATING.json` | True |

No tracked file was edited on disk to disarm anything, and nothing was moved away.
`grep -c "with .* as monkeypatch" tests/test_run_service_resume.py` prints `0`.

## Summary lines (verbatim)

| Run | File | Summary line |
|---|---|---|
| RED, two new tests, unmodified src | `$SP/44-10-red.txt` | `2 failed in 0.84s` |
| GREEN, two new tests | `$SP/44-10-green.txt` | `2 passed in 0.89s` |
| S9 sweep node | `$SP/44-10-sweep.txt` | `1 passed in 18.93s` |
| resume file, single | `$SP/44-10-resume-single.txt` | `33 passed in 8.23s` |
| Task 1 verify | `$SP/44-10-a.txt` | `92 passed in 28.24s` |
| line-length regression (after commit) | `$SP/44-10-line-length.txt` | `8 passed in 6.11s` |
| Task 2 gate (a), phase subset and governance nodes | `$SP/44-10-gate-a.txt` | `673 passed in 320.32s (0:05:20)` |

- `$SP` = `C:/Users/OMack/AppData/Local/Temp/claude/C--temp-standars-hayes-verify/8ecafd3a-2725-4cf0-9f58-ed8b72df3aae/scratchpad`.
- Gate (a) matches its pre-registered figure, `673 passed` (671 + 2), with 0 failed and 0 errors.
- **Token check** (`$SP/44-10-tokens.py`, after R44-26): `ADDED_LINES 10`, `NEW_TOKENS []`.
- **Frozen paths** (Task 2 (b)): `git -C C:/temp/standars/hayes-verify diff --quiet -- pyproject.toml
  contracts .gitignore schemas; echo EXIT=$?` printed `EXIT=0`.
- **Other Task 1 acceptance:**
  - `git diff --quiet` on `tests/test_run_service_crash_matrix.py`,
    `src/hayes_verify/run_service_recovery.py` and `src/hayes_verify/run_service_terminal.py` gave
    EXIT=0, so `ROWS`, the decision table and `seal_problems` are untouched.
  - The test diff has 0 removed lines (append only).
  - `ruff check` and `ruff format --check` on the two Python files both exited 0.
- **DEMO-0 sweep not run**, on the plan's stated ground: no new src module, and `NEW_TOKENS []`. The
  full suite was not run.

## Deviations from Plan

1. **[Developer-ruled, R44-26] The docstring wording differs from step 3.** Step 3 asked for
   "(D44-08, CR44-01)" in `_finishable`'s docstring. That introduced the token `CR44`, which is
   absent from the HEAD copy, so step 4's check printed `NEW_TOKENS ['CR44']`, an S15 stop. The
   executor stopped and committed nothing. R44-26 ruled "Drop CR44-01 from docstring (Recommended)"
   (`8503676e85`). The docstring now cites `(D44-08)` only, and the re-run check printed
   `NEW_TOKENS []`. The test banner and test docstrings were outside the ruling and stay as written;
   the token check reads only the src file.
2. **[Evidence] Two read-only scratch observation scripts**, `$SP/44-10-red-observe.py` and
   `$SP/44-10-legs-observe.py`. pytest truncated the envelope in the RED output. These scripts print
   the full envelope, the exit code and the last event name for the RED residue and for each
   load-bearing leg. They write only under `$SP`, edit no tracked file, and their in-memory rebind is
   restored in a `finally`. They supplement the named tests and replace none of them.
3. **[Process] One foreground read before a completion notice.** I read the sweep output file once
   before its notice arrived. It was still empty, so I waited for the notice and judged the run from
   the summary line afterwards. No sleep, and no concurrent pytest.

No edit was reverted. The runtime and the guard denied nothing.

## Threat surface

There is no new surface beyond the plan's threat model. Every mitigation it names exists and passes:

| Threat | Enforcing check |
|---|---|
| T-44-40 | `test_a_terminal_record_beside_an_unmatched_package_is_refused_not_finished` |
| T-44-41 | its second-call leg (same exit-33 envelope, store byte-identical) |
| T-44-42 | `test_the_finish_digest_check_is_load_bearing` (disarmed SEALED exit 0, restored exit 33) |
| T-44-43 | `test_crash_matrix_rows` and `test_a_terminal_record_without_its_final_event_is_finished`, in the Task 1 verify; crash-matrix diff EXIT=0 |
| T-44-24b | `NEW_TOKENS []` (after R44-26) |
| T-44-31b | Task 2 (b) EXIT=0 |
| T-44-44 | sweep node `1 passed`, also in gate (a); grep count 0 |
| T-44-32b | `test_suite_shard_six_tools.py` in gate (a) |
| T-44-20 | every command used `./.venv/Scripts/python.exe` |
| T-44-21 | porcelain 268 after the commit and after the gates; name-status lists exactly the three paths |

## Known Stubs

None.

## Self-Check: PASSED

- `git log` contains `024fe80430`, and `tests/test_run_service_resume.py` defines both named tests.
- Porcelain is 269 = N0 + 1, this uncommitted SUMMARY.md.
