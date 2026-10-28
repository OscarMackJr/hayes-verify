---
phase: 44-idempotency-single-use-resume-crash-matrix
plan: 09
subsystem: run-service tests
tags: [idempotency, crash-matrix, IDEM-06, IDEM-02, IDEM-03, IDEM-05, SC5, D44-14, D44-15, D44-16, D44-17, T-43-12, T-43-52, R44-23, R44-24]
requires:
  - tests/test_run_service_crash_matrix.py (ROWS, SimulatedCrash, crashing_seam from plan 44-08)
  - src/hayes_verify/run_service_entry.py (run, _acquire_document, _existing_run; read only)
  - tests/test_run_service_entry.py (Phase 43 set-ups, imported as entry_tests; byte-unchanged)
provides:
  - tests/test_run_service_crash_matrix.py (seven more tests; the per-row test is parametrized over the 24 rows)
affects:
  - Phase 44 close (code review, regression gate, verification)
tech-stack:
  added: []
  patterns: [counting stand-ins rebound through monkeypatch and delegating to the original, in-memory RED disarm with setattr restore]
key-files:
  created: []
  modified:
    - tests/test_run_service_crash_matrix.py
    - tests/suite_estimates.json
decisions:
  - "Gate (b) is met, disclosed: the one unexpected DEMO-0 failure was a 30 s git timeout; re-run alone it passed (R44-23, R44-24)"
metrics:
  completed: 2026-10-28
  tasks: 2
  files: 2
---

# Phase 44 Plan 09: Every crash row to its next invocation, and the phase gate Summary

One test-only commit with no src change. Each of the 24 rows in plan 44-08's crash matrix is now
crashed at its write boundary by the in-process seam (D44-16) and then invoked again with the
ordinary command (D44-09). For each row the test asserts the residue, the next invocation's action,
the outcome, the exit, `stopped_at`, the acquisitions at the counting seam (next invocation and both
invocations), the rebuilds, and the ledger and journal counts. The test also checks the SC5
invariants: no second consumption, and no accepted run left without its final event and
`seal_problems == ()`. Separate named tests close T-43-12 and T-43-52 on the next invocation. The
Phase 43 tests stay byte-unchanged.

The phase gate is green. Gate (b) has one disclosed deviation, ruled by the developer (R44-24).

## Baseline and commits

- **N0 = 268.** No venv python was running, and the invariant diff
  (`pyproject.toml src schemas contracts .gitignore`) gave EXIT=0.
- **Commit A: `b44ba38f01`**, parent `59d894d757`. Message: `test(44-09): every crash boundary leaves
  a residue whose next invocation ends the run once (IDEM-06, SC5, T-43-12, T-43-52)`.
  - Numstat: `396 0 tests/test_run_service_crash_matrix.py`, `2 2 tests/suite_estimates.json`.
  - `git diff --quiet b44ba38f01~1 b44ba38f01 -- tests/test_run_service_entry.py src` gives EXIT=0.
    Porcelain is 268.
  - Estimate for the crash-matrix file: `5 passed in 2.28s` became `35 passed in 32.48s`
    (5 + 24 + 6).
- **Pause and resumption.** The plan paused after Task 2's gate (b) by R44-23 (`0bd40585ea`,
  `82840ade56`). It resumed 2026-10-28: R44-24 and the deletion of the resume note were committed
  together at `1414b30e4b`.
- **Now.** With this SUMMARY written, porcelain is 269 (N0 + 1, this uncommitted file).

## Tests added (seven definitions, 30 collected)

| Test | Closes |
|---|---|
| `test_crash_matrix_rows` (parametrized, 24 rows) | IDEM-06, SC5, D44-15, T-44-09, T-44-10, T-44-17 |
| `test_the_row_check_fires_on_a_planted_divergence` | T-44-30 |
| `test_no_row_yields_a_second_consumption_or_an_accepted_run_without_an_outcome` | SC5 headline, T-44-09, T-44-10 |
| `test_a_stray_temp_is_ignored_and_never_deleted` | D44-15, T-44-16b |
| `test_finish_and_verify_paths_publish_only_missing_files` | D44-14, T-44-14 |
| `test_t_43_12_a_store_refusal_mid_run_or_while_sealing_is_sealed_by_the_next_invocation` | T-43-12 |
| `test_t_43_52_an_exception_before_consumption_is_resumed_by_the_next_invocation` | T-43-52 |

## Pre-registered ground truth, confirmed

The observed table (`$SP/44-09-row-table.txt`) matches plan 44-08's ROWS in every column, and every
row's problem list is `[]`:

- Rows 1-9 end SEALED, with exit 0 and one acquisition in the next invocation.
- Rows 10-17 end FAILED with exit 31 and zero acquisitions in the next invocation. Their
  `stopped_at` is CONSUMED for rows 10-13, ACQUIRING for 14-15 and EVALUATING for 16-17.
- Rows 18-19 take VERIFY_PACKAGE_THEN_SEAL to SEALED, with one rebuild.
- Rows 20-21 take FINISH_SEAL and row 22 takes RETURN_DUPLICATE. Row 22 publishes nothing in its
  next invocation.
- Rows 23-24 take JOURNAL_REFUSAL with exit 32. They leave one and two journal entries and no
  ledger record.

`test_crash_matrix_rows` asserts these values against ROWS. None was re-derived, and ROWS was not
edited.

## Summary lines (verbatim)

| Run | File | Summary line |
|---|---|---|
| crash matrix, single | `$SP/44-09-crash-single.txt` | `35 passed in 32.48s` |
| S9 sweep node | `$SP/44-09-sweep.txt` | `1 passed in 36.06s` |
| Task 1 verify | `$SP/44-09-a.txt` | `75 passed in 59.91s` |
| Task 2 gate (a), phase subset and governance nodes | `$SP/44-09-gate-a.txt` | `671 passed in 789.32s (0:13:09)` |
| Task 2 gate (b), DEMO-0 sweep, 2026-10-25T12:49:00Z to 14:44:40Z | `$SP/44-09-gate-b.txt` | `5 failed, 1150 passed in 6929.72s (1:55:29)` |
| R44-23 re-run of the one unexpected node, alone, 2026-10-28T01:21:39Z | `$SP2/44-09-rerun.txt` | `1 passed in 156.31s (0:02:36)` |
| Task 2 (c) | — | `git diff --quiet -- pyproject.toml` EXIT=0 |

- `$SP` = `C:/Users/OMack/AppData/Local/Temp/claude/C--temp-standars-hayes-verify/f25859e8-61d9-4a63-b574-4e534a5ee723/scratchpad`.
- `$SP2` = `C:/Users/OMack/AppData/Local/Temp/claude/C--temp-standars-hayes-verify/8ecafd3a-2725-4cf0-9f58-ed8b72df3aae/scratchpad`,
  the resumption session's scratchpad.

**Gate (b) classification** (`$SP/44-09-demo0-compare.txt`, using EXPECTED_FAILED_IDS read through
`runpy.run_path`):
- `EXPECTED_HIT`: four ids. Two are `test_demo0_summary.py` provenance tests and two are
  `test_demo0_terminal_determinism.py` build-equivalence tests.
- `UNEXPECTED ['tests/test_demo0_summary.py::test_divergence_is_flagged_and_never_refused']`.
- `ERRORS []`.

## Deviations from Plan

1. **[Gate, developer-ruled] Gate (b) printed one UNEXPECTED id, so the plan's literal `UNEXPECTED
   []` acceptance was not met.**
   - The failure was `subprocess.TimeoutExpired` when `git merge-base --is-ancestor 642820d67d…
     85ddb92825…`, run through `stream_git_object_provider._run_git`, passed its 30 s limit during
     the 1 h 55 m sweep.
   - The same node passed in both of 44-03's DEMO-0 runs. Commit A touched neither
     `demo0_summary.py` nor its test file.
   - R44-23 (DS-16) paused work and ruled that the node be re-run alone on return. That re-run
     passed: `1 passed in 156.31s`, exit 0.
   - R44-24, verbatim: "Gate (b) met, disclosed (Recommended)". Gate (b) is met on that ruling.
   - The second option offered, carrying the `_run_git` timeout as an open phase-close item, was
     not selected, so it is not recorded here as an open item. The facts stay as disclosed above,
     including that even the solo node took 2.5 minutes.
2. **[TDD shape] No failing `test(...)` commit comes before an implementation.** As in 44-08, this
   plan pins behavior that plans 44-02..44-07 already built, so every test passed on its first run.
   The RED evidence is held in memory (`$SP/44-09-red-disarm.txt`):
   - `entry._existing_run` is disarmed with `setattr` and restored afterwards. On row 12 the
     problem list reads `ARMED []`, then `DISARMED` with six problems, then `RESTORED []`.
   - The six problems are three column mismatches (terminal_state, exit, stopped_at), the journal
     count, and two SC5 findings (`final_event_last`, `TERMINAL_RUN_UNSEALED`).
   - `test_the_row_check_fires_on_a_planted_divergence` keeps a planted divergence in the suite.
     No tracked file was edited to disarm anything.
3. **[Discretion] FIRST_ROW_AFTER_LEDGER = 10.** This is the first row at or after the ledger
   record's publish (row 10, `RSA-PHASE41-TEST-01.json` after). From it on, the next invocation
   must acquire nothing.
4. **[Lint] `import test_run_service_entry as entry_tests`.** The alias keeps the diff append-only
   under I001.
5. **[Lint] `# fmt: skip` on the T-43 legs tuple**, to keep the hand-aligned literal.
6. **[Discretion] Undo pattern.** Seams are rebound through the `monkeypatch` fixture, and the
   in-memory disarm restores with `setattr`. There is no `with ... as monkeypatch:` in the file
   (grep count 0).
7. **[Process] Waits were bounded.** Neither the R44-17 nor the R44-22 condition arose: no
   one-pytest guard message, and no foreground-sleep block.

## Threat surface

There is no new surface beyond the plan's threat model. Every mitigation it names now exists and
passes:

| Threat | Enforcing check |
|---|---|
| T-44-09, T-44-10 | `test_crash_matrix_rows`, `test_no_row_yields_a_second_consumption_or_an_accepted_run_without_an_outcome` |
| T-43-12 | `test_t_43_12_a_store_refusal_mid_run_or_while_sealing_is_sealed_by_the_next_invocation` |
| T-43-52 | `test_t_43_52_an_exception_before_consumption_is_resumed_by_the_next_invocation` |
| T-44-14 | `test_finish_and_verify_paths_publish_only_missing_files` |
| T-44-16b | `test_a_stray_temp_is_ignored_and_never_deleted` |
| T-44-17 | rows 23-24 through `test_crash_matrix_rows` |
| T-44-30 | `test_the_row_check_fires_on_a_planted_divergence` |
| T-44-24 | gate (b), met per R44-24 |
| T-44-31 | gate (c) EXIT=0 |
| T-44-32 | gate (a): the shard partition and shard-six tools nodes passed |
| T-44-20 | every command used `./.venv/Scripts/python.exe` |
| T-44-21 | porcelain 268 after the commit and after each gate |

## Known Stubs

None.

## Self-Check: PASSED

- `git log` contains `b44ba38f01`, and `tests/test_run_service_crash_matrix.py` has 12 `def test_`.
- Porcelain is 269 = N0 + 1, this uncommitted SUMMARY.md.
