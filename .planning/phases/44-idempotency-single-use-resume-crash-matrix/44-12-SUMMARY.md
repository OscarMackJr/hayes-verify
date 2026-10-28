---
phase: 44-idempotency-single-use-resume-crash-matrix
plan: 12
subsystem: run-service tests
tags: [gap-closure, WR44-04, WR44-05, IN44-01, R44-30, R44-31, R44-37, R44-46, test-only]
requires: ["44-11"]
provides:
  - "tests/test_run_service_crash_matrix.py::test_each_row_dispatches_its_action_and_consumes_at_most_once"
  - "tests/test_run_service_crash_matrix.py::test_the_dispatch_record_fires_on_a_misrouted_action"
  - "tests/test_run_service_crash_matrix.py::test_the_consumption_check_fires_on_a_real_second_consumed_event"
  - "tests/test_run_service_crash_matrix.py::test_every_recovery_write_boundary_has_two_rows"
  - "tests/test_run_service_crash_matrix.py::test_the_recovery_completeness_check_fires_when_a_row_is_dropped"
  - "tests/test_run_service_crash_matrix.py::test_the_recovery_completeness_check_fires_when_a_publish_is_added"
  - "tests/test_run_service_crash_matrix.py::test_the_recovery_rows_are_spelled_by_hand"
  - "tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows"
affects:
  - tests/test_run_service_crash_matrix.py
  - tests/suite_estimates.json
key-files:
  modified:
    - tests/test_run_service_crash_matrix.py
    - tests/suite_estimates.json
decisions: []
metrics:
  tasks: 3
  completed: 2026-10-28
---

# Phase 44 Plan 12: crash-matrix consumption from the run log, observed dispatch, and the recovery rows (summary)

WR44-04, IN44-01 and WR44-05 are closed, test-only and additively.

- Every one of the 24 `ROWS` is now also checked two ways:
  - against the action the entry itself dispatched, recorded from `_existing_run`'s own call to
    `recovery.decide`;
  - against the CONSUMED events in the run log, which can show a second consumption. The ledger
    count cannot, because ledger files are keyed by authorization id.
- Both new checks fire on states the real system produces:
  - a mis-routed dispatch with the same end state, exit and stopped_at;
  - a real second `*-CONSUMED.json`, written by the real store once `_step_legal` is disarmed in
    memory.
- A hand-written `RECOVERY_ROWS` table (rows 25-40) covers both sides of every publish of a BLOCKED
  seal (`drift`) and of a recovery seal (`interrupted`). Its completeness is derived from the two
  paths' observed publishes, and both completeness controls fire.
- Separately, R44-46 reworded the two stale single-handler docstrings in the same file.

## Baseline

- HEAD at start was `0a30be93eb`, and N0 = 268.
- 44-11 and 44-13 were both committed (`git log --oneline -5` showed 44-13's `0a30be93eb`,
  `791fcc8406` and `8f22e90d3e` above 44-11's `3a2a92aa98` and `07335f34aa`). So the gate (a) case
  that applied is **727 passed** (680 + 1 + 46).

## Commits

| Commit | Message | name-status | numstat |
|--------|---------|-------------|---------|
| `888a0e00b2` | test(44-12): crash-matrix rows check consumption from the run log and the dispatched action (WR44-04 R44-30, IN44-01 R44-37) | `M tests/suite_estimates.json`, `M tests/test_run_service_crash_matrix.py` | `2 2` estimates, `169 0` crash matrix |
| `b1e86466eb` | test(44-12): hand-written rows for the BLOCKED-seal and recovery-seal publishes, with completeness (WR44-05, R44-31) | `M tests/suite_estimates.json`, `M tests/test_run_service_crash_matrix.py` | `2 2` estimates, `549 0` crash matrix |
| `7e6a549cdb` | test(44-12): reword two stale single-handler docstrings in the crash matrix (R44-43, R44-46) | `M tests/test_run_service_crash_matrix.py` | `2 2` crash matrix |

After each commit:
- the porcelain count was 268;
- `git diff --quiet -- pyproject.toml src schemas contracts .gitignore; echo EXIT=$?` printed
  `EXIT=0`;
- the conftest/`__init__` count was `0`.

The append-only checks held:
- At commit A, `git diff HEAD~1 HEAD -- tests/test_run_service_crash_matrix.py | grep -c "^-[^-]"`
  printed `0`. The diff had two hunks: `@@ -29,6 +29,7 @@`, which is the `import sys` insertion
  and the only line above the appended section, and `@@ -821,3 +822,171 @@`, the append.
- At commit B, `git diff HEAD~2 HEAD -- tests/test_run_service_crash_matrix.py | grep -c "^-[^-]"`
  printed `0`.
- `grep -c "with .* as monkeypatch" tests/test_run_service_crash_matrix.py` printed `0` after every
  edit.

`ruff check` and `ruff format --check` were run on `tests/test_run_service_crash_matrix.py` only,
after each edit. Both were clean each time ("All checks passed!", "1 file already formatted").

## Summary lines (verbatim)

| Run | `$SP` file | Summary line |
|-----|------------|--------------|
| S9 sweep node, Task 1 | (foreground) | `1 passed in 30.68s` |
| crash matrix after Task 1 | `$SP/44-12-cm-1.txt` | `61 passed in 30.24s` |
| line-length regression after commit A | `$SP/44-12-ll-1.txt` | `8 passed in 6.38s` |
| S9 sweep node, Task 2 | (foreground) | `1 passed in 25.34s` |
| crash matrix after Task 2 | `$SP/44-12-cm-2.txt` | `81 passed in 43.54s` |
| line-length regression after commit B | `$SP/44-12-ll-2.txt` | `8 passed in 3.48s` |
| crash matrix after the R44-46 edit | `$SP/44-12-cm-3.txt` | `81 passed in 39.24s` |
| line-length regression after commit C | `$SP/44-12-ll-3.txt` | `8 passed in 3.10s` |
| gate (a) | `$SP/44-12-gate-a.txt` | `727 passed in 511.90s (0:08:31)` |
| purity node | `$SP/44-12-purity.txt` | `1 passed in 0.15s` |
| four control nodes, `-rA` | `$SP/44-12-controls.txt` | `4 passed in 6.79s` |

`$SP` is `C:/Users/OMack/AppData/Local/Temp/claude/C--temp-standars-hayes-verify/8ecafd3a-2725-4cf0-9f58-ed8b72df3aae/scratchpad`.

Gate (b): `git -C C:/temp/standars/hayes-verify diff --quiet -- pyproject.toml contracts .gitignore schemas; echo EXIT=$?`
printed `EXIT=0`. The porcelain count after the gates was 268.

The estimate for `tests/test_run_service_crash_matrix.py` is commit B's measured line,
`81 passed in 43.54s`. Commit C was required to read `2 2` on the crash-matrix file alone, so the
`39.24s` re-run is recorded here and not in the estimates file. The shard-6 `collected` and
`seconds` were not touched.

## Observed control legs

Each leg below is an exact-equality assertion in a test that passed. The four control nodes are
listed `PASSED` in `$SP/44-12-controls.txt`. Every rebinding is done through the `monkeypatch`
parameter's `setattr` and is undone with `monkeypatch.undo()`. No tracked file was edited to disarm
anything.

**Mis-route control** (`test_the_dispatch_record_fires_on_a_misrouted_action`, row 12, with
`misroute=("SEAL_FAILED_INTERRUPTED", "VERIFY_PACKAGE_THEN_SEAL")`):
- Disarmed:
  - `terminal_state` `FAILED`, `exit` 31 and `stopped_at` `CONSUMED` all equal the row;
  - the predicted `action` (`drive_row`'s own call) is `SEAL_FAILED_INTERRUPTED`, equal to the row;
  - the envelope reason is `SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION`;
  - yet `dispatched_action` is `VERIFY_PACKAGE_THEN_SEAL`, which differs from `row[3]`.
- Restored: the same row records `SEAL_FAILED_INTERRUPTED`, and `row_problems == []`.

**Second-consumption control** (`test_the_consumption_check_fires_on_a_real_second_consumed_event`,
row 12's residue):
- Disarmed: `store._step_legal` is rebound to accept, and the real
  `store.append_event(entered_state="CONSUMED")` returns `0005-CONSUMED.json`.
  `consumed_event_names` is `["0004-CONSUMED.json", "0005-CONSUMED.json"]`.
  `consumption_problems` contains `second consumption: 2 CONSUMED events`, while
  `len(store.read_consumed_ids(...)) == 1`.
- Restored, in a fresh row-12 case: the same append raises `StoreRefusedError` with code
  `STORE_TRANSITION_ILLEGAL`. `consumed_event_names` is `["0004-CONSUMED.json"]` and
  `consumption_problems == []`.

**Recovery completeness, dropped row**
(`test_the_recovery_completeness_check_fires_when_a_row_is_dropped`):
- Dropping each of the 16 rows yields exactly its own `missing row <path> <index> <name> <side>`
  problem.
- The full table against `EXPECTED_RECOVERY_BOUNDARIES` yields `[]`.

**Recovery completeness, phantom publish**
(`test_the_recovery_completeness_check_fires_when_a_publish_is_added`):
- Disarmed: `store.publish_terminal_record` is rebound to also publish `phantom.json` beside it. The
  observed publishes then hold `phantom.json` at drift index 5 and at interrupted index 3, and the
  problems include all four of:
  - `missing row drift 5 phantom.json before`
  - `missing row drift 5 phantom.json after`
  - `missing row interrupted 3 phantom.json before`
  - `missing row interrupted 3 phantom.json after`
- Restored: the observed set equals `EXPECTED_RECOVERY_BOUNDARIES`, and the problems are `[]`.

**Per-row ground truth.** All 24 `ROWS` and all 16 `RECOVERY_ROWS` matched their pre-registered
figures (in `61 passed` and `81 passed`):
- Rows 1-22: one CONSUMED event, one run directory (`BASELINE_RUN_ID`) and one ledger record
  (`RSA-PHASE41-TEST-01.json`).
- Rows 23-24: no CONSUMED event, no `runs/` and no ledger record.
- Dispatch: none for rows 1 and 23-24, and exactly one call returning the row's `action` for rows
  2-22.
- `drift` published `0001-RECEIVED.json`, `0002-VALIDATED.json`, `0003-AUTHORIZED.json`,
  `terminal.json` and `0004-BLOCKED.json`. It ended BLOCKED `SVC_RESUME_INPUT_CHANGED`, cause
  `HAYES_CODE_COMMIT`, exit 30.
- `interrupted` published `0004-CONSUMED.json`, `terminal.json` and `0005-FAILED.json`. It ended
  FAILED `SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION`, exit 31.
- Every recovery row matched every one of its 12 columns, with 0 CONSUMED events for drift and 1
  for interrupted, and `consumption_problems == []`.
- Rows 34 and 40 published `[]` in the third invocation.
- No pre-registered figure differed, so there was no S15 stop.

## R44-46 (folded in by ruling)

R44-46, header "Stale :10". The selection, verbatim: **"Fold into 44-12 (Recommended)"**.

The scope it authorizes is rewording the two docstrings line-neutrally, docstring-only, and nothing
else. Both said "the entry's single `except Exception`". Since 44-11 (R44-43), the entry has two
such handlers: `_run_opened`'s and `_verified_rebuild`'s.

- Line 10 of the module docstring now reads: "entry's `except Exception` handlers nor any store
  handler catches."
- The `SimulatedCrash` docstring now reads: "entry's `except Exception` handlers nor any store
  handler catches it." The ruling cites it as `:229`; after commit A's `import sys` insertion it
  sits at `:230`.

The D44-16 citations (lines 9 and 229) are untouched.

The edit is a separate third commit, so that the plan's append-only checks for A and B stay at zero
removed lines. Its `git show --numstat` reads `2	2	tests/test_run_service_crash_matrix.py` and
nothing else.

The AST comparison of HEAD~1 against HEAD (`$SP/44-12-ast-compare.py`, output in
`$SP/44-12-ast-compare-commit.txt`):

```
nodes old=9085 new=9085
structural differences: 0
string-constant differences: 2
  str Constant at line 1: changed (docstring)
  str Constant at line 229: changed (docstring)
```

(Line 1 is the start of the module docstring, and line 229 is the start of the class docstring.)

## Deviations from Plan

1. **[R44-46, ruled] A third commit.** `7e6a549cdb` sits after commit B. So the plan's Task 3
   acceptance "the last commit is commit B" is now read as "the last commit is the R44-46 commit".
   The orchestrator directed this, and gate (a) includes it.
2. **[Additive] Explicit pre-registered figures in the Task 1 per-row test.** Besides the plan's
   three assertions, the test also asserts:
   - for rows 1-22, `runs/` holds exactly `BASELINE_RUN_ID` and the ledger holds exactly
     `RSA-PHASE41-TEST-01.json`;
   - for rows 23-24, there is no `runs/` and no ledger record.

   These are the plan's pre-registered figures, made executable.
3. **[Additive] The recovery envelopes are checked.**
   - `observed_recovery_boundaries` asserts each path's terminal state, reason and exit against a
     literal `RECOVERY_ENVELOPES`, and the terminal record's `cause_code`: `HAYES_CODE_COMMIT` for
     drift, as pre-registered, and `None` for interrupted.
   - The interrupted `None` is not in the plan's ground truth. It comes from the entry's
     `interrupted` dict (`"cause_code": None`), and it held.
   - `test_recovery_matrix_rows` also asserts the CONSUMED event count per path (0 or 1), as the
     ground truth states.
4. **[Implementation detail] Two names the plan does not list.**
   - `NO_DISPATCH_ROWS = (1, 23, 24)` holds `dispatched_action`'s exempt rows. This keeps the
     recovery rows 25-40 on the exactly-one-call branch.
   - `_crashed_case(index, side, tmp_path, monkeypatch)` is used by the second-consumption control
     and by Task 2's `_start`.
5. **[Formatting] Task 2's block was formatted with ruff on a scratch copy.** That copy was
   `$SP/44-12-candidate.py`, formatted with `--line-length 100`, never the repository file. I then
   checked that the committed file was a byte prefix of the candidate, and copied the candidate
   in. `RECOVERY_ROWS` is laid out one element per line, like `ROWS`.
6. **[Delegated] This SUMMARY is committed by the executor.** The orchestrator delegated it, by
   explicit path, alone.

No existing `ROWS` entry, assertion or line was changed by commits A and B. No src, schema,
contract, `.gitignore`, STATE.md, ROADMAP.md or REQUIREMENTS.md file was touched, and no gsd-sdk
helper was called.

## Threat register (enforcement as run)

| Threat | Enforced by (passed) |
|--------|----------------------|
| T-44-51 | `::test_each_row_dispatches_its_action_and_consumes_at_most_once` and `::test_the_consumption_check_fires_on_a_real_second_consumed_event` |
| T-44-52 | `::test_each_row_dispatches_its_action_and_consumes_at_most_once` and `::test_the_dispatch_record_fires_on_a_misrouted_action` |
| T-44-53 | `::test_every_recovery_write_boundary_has_two_rows`, both recovery completeness controls and `::test_recovery_matrix_rows` |
| T-44-53b | `::test_the_recovery_rows_are_spelled_by_hand` (AST: 16 tuples of `Tuple`/`Constant`/`Load` only) |
| T-44-54 | `grep -c "^-[^-]"` printed `0` at A and B; `::test_the_rows_are_spelled_by_hand` passed in gate (a) |
| T-44-44c | the S9 sweep node passed twice and in gate (a); `grep -c "with .* as monkeypatch"` printed `0` |
| T-44-32d | `tests/test_suite_shard_six_tools.py` passed in gate (a) |
| T-44-31d | gate (b) `EXIT=0` |
| T-44-20 | every command used `./.venv/Scripts/python.exe`; the purity node printed `1 passed` |
| T-44-21 | the porcelain count was 268 after every commit and after the gates, and name-status was exact |

## Self-Check: PASSED

- The commits `888a0e00b2`, `b1e86466eb` and `7e6a549cdb` are on `planning/aa4-d8-milestone`.
- `tests/test_run_service_crash_matrix.py` contains `RECOVERY_ROWS`, and all eight success-criteria
  nodes passed in gate (a).
