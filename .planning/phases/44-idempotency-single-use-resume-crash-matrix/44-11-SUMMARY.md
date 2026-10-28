---
phase: 44-idempotency-single-use-resume-crash-matrix
plan: 11
subsystem: run-service entry (recovery: FINISH_SEAL, duplicate, ledger read, RESUME, VERIFY_PACKAGE_THEN_SEAL)
tags: [idempotency, gap-closure, GC44-01, WR44-07, WR44-02, WR44-01, IDEM-06, IDEM-05, IDEM-03, IDEM-02, D44-08, D44-14, R43-04, R44-27, R44-28, R44-33, R44-36, R44-43, R44-44, R44-45, T-44-45, T-44-46, T-44-47, T-44-48]
requires:
  - src/hayes_verify/run_service_entry.py (`_on_disk_state`, `_finishable`, `_existing_run`, `_run_opened`)
  - tests/test_run_service_resume.py (`_residue`, `_next`, `_record_publishes`, `_mtimes`, `_unconsumed`, `_unmatched`, `_inconsistent`, `_assert_interrupted`)
provides:
  - "`_sealed_consistent`: the one seal predicate; `_on_disk_state` and `_finishable` reach it through globals() (R44-36)"
  - "`_ledger_class`: a ledger record naming this run but binding another manifest's sha256 refuses STORE_LEDGER_NOT_INTACT, exit 33 (R44-33, R44-44)"
  - "RESUME with an unreadable fixture answers SVC_FIXTURE_MANIFEST_UNREADABLE, exit 35, nothing written (R44-28)"
  - "`_verified_rebuild`: an uncoded error on VERIFY_PACKAGE_THEN_SEAL seals FAILED interrupted instead of escaping run() (R44-27, R44-43)"
  - tests/test_run_service_resume.py (seven tests, three with in-memory load-bearing legs)
affects:
  - Phase 44 close (re-review of the fix commits to a new report path; verification)
  - 44-12 (R44-46: the stale crash-matrix docstrings at :10 and :229 are folded into it)
tech-stack:
  added: []
  patterns: [shared predicate reached through globals() so one in-memory disarm reaches every caller]
key-files:
  created: []
  modified:
    - src/hayes_verify/run_service_entry.py
    - tests/test_run_service_resume.py
    - tests/suite_estimates.json
    - tests/test_run_service_entry_gates.py
    - tests/test_run_service_ledger.py
decisions:
  - "Q2 (R44-44, q2-a): the misbound ledger record raises store.StoreRefusedError(STORE_LEDGER_NOT_INTACT), answered by `_existing_run`'s existing handler as RUN_EXISTS with the run id, exit 33"
  - "Q1 (R44-43, q1-a): a second `except Exception` in `_verified_rebuild` returns None, so the run seals FAILED SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION; store refusals propagate; a BaseException is never caught"
  - "R44-45: the module-wide handler count at tests/test_run_service_ledger.py:635 is re-pinned 1 -> 2"
metrics:
  completed: 2026-10-28
  tasks: 4
  files: 5
---

# Phase 44 Plan 11: one seal predicate, ledger manifest binding, resume fixture refusal, no uncoded rebuild escape Summary

This plan closes four findings, each ruled "Fix in gap plan": GC44-01 (R44-36), WR44-07 (R44-33),
WR44-02 (R44-28) and WR44-01 (R44-27). Changes:
- The seal predicate now exists once, in `_sealed_consistent`. FINISH_SEAL and the duplicate's
  `seal_intact` both reach it through `globals()`.
- A ledger record that names this run but binds another manifest's sha256 is refused:
  `STORE_LEDGER_NOT_INTACT`, exit 33, nothing written.
- An unreadable fixture directory on RESUME answers the fresh path's exit 35 and writes nothing,
  so the run is not burned.
- An uncoded error from the VERIFY_PACKAGE_THEN_SEAL rebuild, comparison or SEALED-record build
  now seals the consumed run FAILED interrupted instead of escaping `run()`.

WR44-03 stays deferred (R44-29). No other finding was touched.

## Task 1 rulings (verbatim)

Task 1 (`checkpoint:decision`, `gate="blocking"`) was performed by the developer at the
orchestrator's own AskUserQuestion. It is recorded in `44-RULINGS-REVIEW.md` and committed at
`0efce740ac`. The executor recorded N0 and HEAD for Task 1 and changed nothing.

- **R44-43 (Q1), selection verbatim:** "q1-a: FAILED interrupted, 2nd handler"
- **R44-44 (Q2), selection verbatim:** "q2-a: STORE_LEDGER_NOT_INTACT"

Ruling given after the gate (a) stop (see Deviations 1). It is recorded in `44-RULINGS-REVIEW.md`
and committed alone at `6ce529fd00`:

- **R44-45 ("DS-18 pin"), selection verbatim:** "Re-pin :635 from 1 to 2 (Recommended)"

## Baseline and commits

- **N0 = 268.** HEAD was `0efce740ac` at the start, and no venv python was running.
- **Fix commit 1: `14316ecdf2`.** Message: `fix(44-11): one seal predicate, ledger manifest
  binding, resume fixture refusal (GC44-01 R44-36, WR44-07 R44-33, WR44-02 R44-28)`.
  - Name-status lists exactly `M src/hayes_verify/run_service_entry.py`,
    `M tests/suite_estimates.json` and `M tests/test_run_service_resume.py`.
  - Porcelain 268. The frozen-path diff gives EXIT=0. The resume test diff has 0 removed lines.
    The diff of recovery, terminal, store and crash matrix gives EXIT=0.
- **Fix commit 2: `f2dab219dd`.** Message: `fix(44-11): an uncoded rebuild error seals the
  consumed run instead of escaping run() (WR44-01, R44-27, R44-43)`.
  - Name-status lists the same three paths plus `M tests/test_run_service_entry_gates.py`.
  - The entry-gates diff is exactly one removed and one added line, the `"exception": 1` -> `2`
    literal. Porcelain 268.
- **Re-pin commit: `07335f34aa`** (R44-45). Message: `test(44-11): re-pin the module handler count
  1->2 for the second handler (R44-43, R44-45)`.
  - Name-status lists exactly `M tests/test_run_service_ledger.py`.
  - `git diff --numstat` showed `1 1`, the `== 1` -> `== 2` literal at `:635`. Lines 636-637 are
    unchanged. Porcelain 268.
- **Ruling commits by the orchestrator:** `0efce740ac` (R44-43, R44-44) and `6ce529fd00` (R44-45,
  R44-46).

## RED evidence (against unmodified src)

- **Task 2** (`$SP/44-11-red-2.txt`): `4 failed, 1 passed in 4.71s`, matching the pre-registration.
  The one that passes is `test_finishable_equals_the_post_append_seal_intact`, the regression
  guard. Each failure is an assertion on the envelope:
  - `test_finish_and_duplicate_share_one_seal_predicate`, disarmed leg (`:1125`):
    `assert 'RUN_OPENED' == 'RUN_EXISTS'`.
  - `test_a_ledger_record_with_another_manifest_digest_is_not_intact`, EVALUATING leg:
    `assert 'RUN_OPENED' == 'RUN_EXISTS'` (R11 sealed FAILED interrupted).
  - `test_the_ledger_manifest_check_is_load_bearing`, refused leg:
    `assert 'SVC_RUN_INTE...R_CONSUMPTION' == 'STORE_LEDGER_NOT_INTACT'`.
  - `test_resume_with_an_unreadable_fixture_directory_is_refused_35_writing_nothing`,
    `fixture-empty` leg: `assert 'SVC_RESUME_INPUT_CHANGED' == 'SVC_FIXTURE_...ST_UNREADABLE'`
    (sealed BLOCKED, the authorization burned).
- **Task 3** (`$SP/44-11-red-3.txt`): `2 failed in 1.71s`. Both failures are
  `AssertionError: ('raised', "KeyError('planted rebuild KeyError')")`,
  `assert 'raised' == 'envelope'`, naming the escaped KeyError.
- **Ground truth before Task 2** (`$SP/44-11-digest-check.txt`):
  - `entry._acceptance_digest(MISMATCH_DIRECTORY)` is `e57ba703…921f`: 64 hex
    (`MISMATCH_IS_64_HEX True`), differing from the clean digest `37ef4b68…3f31`
    (`DIFFERS_FROM_CLEAN True`).
  - So `test_resume_refuses_a_changed_binding[fixture_corpus_sha256]` still seals BLOCKED, and it
    passed in both verify runs.

## The load-bearing legs (in memory)

Every disarm is `monkeypatch.setattr` through the fixture parameter, followed by
`monkeypatch.undo()`. Two read-only scratch scripts also printed each leg's envelope:
`$SP/44-11-legs2-observe.py` (output `$SP/44-11-legs2.txt`) and `$SP/44-11-legs3-observe.py`
(output `$SP/44-11-legs3.txt`). They rebind in memory and restore in a `finally`.
- No tracked file was edited to disarm.
- `grep -c "with .* as monkeypatch" tests/test_run_service_resume.py` prints `0`.

**`test_finish_and_duplicate_share_one_seal_predicate`** (`entry._sealed_consistent` rebound to
`lambda **_k: False`):

| Leg | Finish of a fresh finishable residue | Duplicate of the armed leg's finished run |
|---|---|---|
| ARMED | RUN_OPENED, SEALED, exit 0 | RUN_EXISTS, SEALED, exit 0 |
| DISARMED | RUN_EXISTS, STORE_LOG_NOT_INTACT, None, exit 33; last event `0006-EVALUATING.json` | RUN_EXISTS, STORE_LOG_NOT_INTACT, None, exit 33 |
| RESTORED | RUN_OPENED, SEALED, exit 0 | RUN_EXISTS, SEALED, exit 0 |

**`test_the_ledger_manifest_check_is_load_bearing`** (`entry._ledger_class` rebound to the
test-local pre-fix classification):

| Leg | Submission | reason_code | terminal_state | Exit | Last event |
|---|---|---|---|---|---|
| REFUSED | RUN_EXISTS | STORE_LEDGER_NOT_INTACT | None | 33 | `0006-EVALUATING.json` |
| DISARMED | RUN_OPENED | SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION | FAILED | 31 | `0007-FAILED.json` |
| RESTORED | RUN_EXISTS | STORE_LEDGER_NOT_INTACT | None | 33 | store unchanged |

**`test_the_rebuild_error_guard_is_load_bearing`** (KeyError planted in `_rebuild_document`;
`entry._verified_rebuild` rebound to the test-local pre-fix logic):

| Leg | Outcome | terminal | Last event |
|---|---|---|---|
| REFUSED | RUN_OPENED, SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION, FAILED, exit 31 | present | `0007-FAILED.json` |
| DISARMED | raised `KeyError('planted rebuild KeyError')` | None | `0006-EVALUATING.json` |
| DISARMED, later call | raised `KeyError('planted rebuild KeyError')` again | None | `0006-EVALUATING.json` |
| RESTORED | RUN_OPENED, SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION, FAILED, exit 31 | present | `0007-FAILED.json` |

**`test_an_uncoded_rebuild_error_is_sealed_not_raised`**, observed per planted error:
- KeyError, OSError, TypeError, AttributeError (in `_rebuild_document`), and ValueError (from
  `terminal_record_for` for SEALED only, reached through the new `_sealed_record_for` pre-check).
  Each gave:
  - RUN_OPENED, SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION, FAILED, exit 31;
  - last event `0007-FAILED.json`, `stopped_at` EVALUATING, golden `package.json` kept;
  - checker `('TERMINAL_PACKAGE_PRESENCE_MISMATCH',)`.
  The later call at `LATER_STILL` gave RUN_EXISTS, STORE_LOG_NOT_INTACT, None, exit 33, and wrote
  nothing.
- A test-local `BaseException` subclass (`_PlantedHalt`) propagated, and `terminal` stayed None
  (R43-04, D44-16).

## Summary lines (verbatim)

`$SP` = `C:/Users/OMack/AppData/Local/Temp/claude/C--temp-standars-hayes-verify/8ecafd3a-2725-4cf0-9f58-ed8b72df3aae/scratchpad`.

| Run | File | Summary line |
|---|---|---|
| Task 2 RED, five new tests, unmodified src | `$SP/44-11-red-2.txt` | `4 failed, 1 passed in 4.71s` |
| Task 2 GREEN, five new tests | `$SP/44-11-green-2.txt` | `5 passed in 2.75s` |
| S9 sweep node, Task 2 | `$SP/44-11-sweep-2.txt` | `1 passed in 19.27s` |
| resume file, single, Task 2 | `$SP/44-11-resume-2.txt` | `38 passed in 11.87s` |
| Task 2 verify | `$SP/44-11-v2.txt` | `132 passed in 36.42s` |
| line-length regression, after commit 1 | `$SP/44-11-line-length-2.txt` | `8 passed in 2.27s` |
| Task 3 RED, two new tests, unmodified src | `$SP/44-11-red-3.txt` | `2 failed in 1.71s` |
| Task 3 GREEN, two new tests plus the re-pinned entry gate | `$SP/44-11-green-3.txt` | `3 passed in 1.98s` |
| S9 sweep node, Task 3 | `$SP/44-11-sweep-3.txt` | `1 passed in 19.08s` |
| resume file, single, Task 3 | `$SP/44-11-resume-3.txt` | `40 passed in 12.63s` |
| Task 3 verify | `$SP/44-11-v3.txt` | `129 passed in 52.37s` |
| line-length regression, after commit 2 | `$SP/44-11-line-length-3.txt` | `8 passed in 2.63s` |
| Task 4 gate (a), first run (S15 stop) | `$SP/44-11-gate-a.txt` | `1 failed, 679 passed in 316.66s (0:05:16)` |
| R44-45 re-pinned node, alone | `$SP/44-11-ledger-pin.txt` | `1 passed in 0.27s` |
| Task 4 gate (a), re-run | `$SP/44-11-gate-a2.txt` | `680 passed in 420.98s (0:07:00)` |
| purity node | `$SP/44-11-purity.txt` | `1 passed in 0.38s` |
| Task 4 gate (b), DEMO-0 sweep, 2026-10-28T15:37:43Z to 16:52:23Z | `$SP/44-11-gate-b.txt` | `4 failed, 1151 passed in 4478.74s (1:14:38)` |

- **Gate (a)** matches its pre-registered figure, `680 passed` (673 + 7), with 0 failed and 0
  errors, on the re-run after R44-45.
- **Estimates.** The resume entry went from `33 passed in 8.23s` to `38 passed in 11.87s` (commit 1),
  then to `40 passed in 12.63s` (commit 2).
- **Token checks** (`$SP/44-11-tokens.py`, the 44-10 shape plus `FINDING_IDS`):
  - after Task 2 (`$SP/44-11-tokens-2.txt`): `ADDED_LINES 59`,
    `NEW_TOKENS ['STORE_LEDGER_NOT_INTACT', '_ledger_class', '_sealed_consistent']`,
    `FINDING_IDS []`;
  - after Task 3 (`$SP/44-11-tokens-3.txt`): `ADDED_LINES 61`, `NEW_TOKENS ['_verified_rebuild']`,
    `FINDING_IDS []`.
  - The only new token beyond the three helper names is `STORE_LEDGER_NOT_INTACT`. q2-a names it:
    `store.STORE_LEDGER_NOT_INTACT` is spelled in the raise and in two docstrings. The DEMO-0
    sweep is its gate.
- **Gate (b) pre-check.** `$SP/44-11-links.py` (output `$SP/44-11-links.txt`) found `LINKS 274`
  and `DANGLING []` under `.pytest-temp`. `find .pytest-temp -xtype l` counted 0.
- **Gate (b) classification** (`$SP/44-11-classify.py`, reading `EXPECTED_FAILED_IDS` through
  `runpy.run_path`; output `$SP/44-11-classify.txt`):

```
SUMMARY 4 failed, 1151 passed in 4478.74s (1:14:38)
FAILED ['tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected', 'tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value', 'tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected', 'tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist']
EXPECTED_HIT ['tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected', 'tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value', 'tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected', 'tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist']
UNEXPECTED []
ERRORS []
```

  All four failures are in `EXPECTED_FAILED_IDS` (two `test_demo0_summary.py` provenance tests, two
  `test_demo0_terminal_determinism.py` build-equivalence tests). The `test_divergence_is_flagged_and_never_refused`
  git-timeout flake (R44-23/R44-24) did not recur. The gate is met.

- **Frozen paths** (Task 4 (c)): `git -C C:/temp/standars/hayes-verify diff --quiet -- pyproject.toml
  contracts .gitignore schemas; echo EXIT=$?` printed `EXIT=0`.
- **Other acceptance:**
  - `ruff check` and `ruff format --check` were clean on every edited Python file, run per task on
    those files only.
  - Both resume-test diffs have 0 removed lines.
  - `git diff --quiet` on recovery, terminal, store and the crash matrix gave EXIT=0 across both
    fix commits.
- **Not run.** The full suite was not run; that is a separate developer decision.

## Deviations from Plan

1. **[S15 stop, developer-ruled R44-45] Gate (a) first read `1 failed, 679 passed`.**
   - The failing test was `tests/test_run_service_ledger.py::test_the_shared_tail_keeps_one_exception_handler`.
     At `:635` it asserts `len(_exception_handlers(tree)) == 1` over the whole module (44-05,
     `30299caff8`), and it observed `2`.
   - q1-a's second handler caused this. R44-43 had authorized only the `entry_gates.py:544` pin.
     The Task 3 verify command did not include `test_run_service_ledger.py`. Task 2's verify did,
     but the second handler did not exist then.
   - The executor stopped and committed nothing further. Both fix commits were already in.
   - R44-45 ruled "Re-pin :635 from 1 to 2 (Recommended)" (`6ce529fd00`). The single literal was
     changed and committed alone at `07335f34aa`. Lines 636-637 are unchanged.
   - The node then passed alone (`1 passed in 0.27s`), and gate (a) re-read `680 passed`.
   - `tests/test_run_service_ledger.py`'s estimate was not refreshed: its test count does not
     change, the same reasoning the plan gives for the entry-gates file. The re-pin was the only
     edit the ruling authorized.
2. **[Rule 3, lint] `_outcome` takes the call's arguments.** Its signature is
   `_outcome(callable_, *arguments, **keywords)`, not `_outcome(callable_)`. Ruff `B023` rejected
   the loop-variable lambdas. Behaviour is the same: an `Exception` becomes
   `("raised", repr(exc))`, anything else `("envelope", value)`.
3. **[Test helpers]** The appended blocks add `_finishable_residue`, `_durable_package`, `_raising`,
   `_sealed_record_refused`, `_assert_rebuild_error_sealed` and the test-local `_PlantedHalt`,
   beside the plan's `_misbound` and `_outcome`. The plan allows tests "and their helpers". No
   existing line changed.
4. **[Token surface] Docstring wording trimmed.**
   - First drafts added the docstring words `helpers`, `look`, `BaseException`, `One`, `builds`,
     `comparison`, `escape`, `handlers`, `steps` and `too` as new tokens.
   - The wording was changed to existing vocabulary, so the final new tokens are only the three
     helper names and the q2-a code.
   - `_run_opened`'s sentence now reads "An uncoded error is caught in two functions only: this
     tail (R43-04) and `_verified_rebuild` (R44-27, R44-43)."
5. **[Out of scope, R44-46] Stale crash-matrix docstrings.** `tests/test_run_service_crash_matrix.py:10` and
   `:229` still say "the entry's single `except Exception`". They were not edited. R44-46 folds
   them into 44-12.
6. **[Evidence] Read-only observation scripts**, all under `$SP` with the `44-11-` prefix:
   - `44-11-digest-check.py`, `44-11-legs2-observe.py` and `44-11-legs3-observe.py`: these write
     only under `$SP` and restore every rebind in a `finally`.
   - `44-11-tokens.py`, `44-11-links.py` and `44-11-classify.py`.
7. **[Process]**
   - While runs were alive, the executor polled the venv-python process count many times, and once
     read the size of the first gate (a) output file. No foreground sleep was used, no two pytest
     runs overlapped, and every result was judged from its summary line.
   - During gate (b), from about 16:34 to 16:40Z, the venv-python count read 2. Two
     `.venv/Scripts/python` processes were listed. The executor launched nothing in that window; the
     second process is attributed to the sweep's own subprocess-build tests
     (`test_demo0_terminal_determinism.py`).
   - Gate (b) took 1:14:38, not the roughly 2 h estimate.
   - The plan says the orchestrator commits this SUMMARY. The dispatch prompt and the R44-45 resume
     message tell the executor to commit it alone, so it was committed alone.

No edit was reverted. The guard and the runtime denied nothing.

## Threat surface

There is no new surface beyond the plan's threat model.

| Threat | Enforcing check |
|---|---|
| T-44-45 | `test_an_uncoded_rebuild_error_is_sealed_not_raised`, `test_the_rebuild_error_guard_is_load_bearing` |
| T-44-45b | the `_PlantedHalt` leg; `test_crash_matrix_rows` in the Task 3 verify; the entry gate's `"base": 0` |
| T-44-45c | accept: under q1-a only non-`Exception` classes escape (AttributeError is sealed, as the leg shows) |
| T-44-45d | accept (R44-29 deferred; widened by R44-43) |
| T-44-46 | `test_resume_with_an_unreadable_fixture_directory_is_refused_35_writing_nothing` |
| T-44-46b | `test_resume_refuses_a_changed_binding[fixture_corpus_sha256]`, in both verify runs |
| T-44-47 | `test_a_ledger_record_with_another_manifest_digest_is_not_intact`, `test_the_ledger_manifest_check_is_load_bearing` |
| T-44-48 | `test_finish_and_duplicate_share_one_seal_predicate`, `test_finishable_equals_the_post_append_seal_intact` |
| T-44-43b | `test_a_terminal_record_without_its_final_event_is_finished`, `test_a_durable_package_is_verified_by_rebuilding_and_sealed`, `test_crash_matrix_rows` |
| T-44-50 | the R44-43, R44-44 and R44-45 selections are quoted verbatim above |
| T-44-24c | gate (b) classification above |
| T-44-24d | `FINDING_IDS []` after both tasks |
| T-44-31c | Task 4 (c) EXIT=0 |
| T-44-44b | sweep node `1 passed` twice, and again in gate (a); the grep count is 0 |
| T-44-32c | `test_suite_shard_six_tools.py` in gate (a) |
| T-44-20 | every command used `./.venv/Scripts/python.exe`; purity node `1 passed` |
| T-44-21 | porcelain 268 after every commit and after the gates; name-status exact |

## Known Stubs

None.

## Self-Check: PASSED

- `git log` contains `14316ecdf2`, `f2dab219dd` and `07335f34aa`.
- `tests/test_run_service_resume.py` defines all seven named tests.
- `src/hayes_verify/run_service_entry.py` defines `_sealed_consistent`, `_ledger_class` and
  `_verified_rebuild`.
- Porcelain was 269 = N0 + 1, this uncommitted SUMMARY.md, before its commit.
