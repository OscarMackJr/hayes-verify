---
phase: 48-entry-seal-path
plan: 02
subsystem: run-service entry seal path
status: complete
tags: [hseal-04, d48-05, d48-07, r48-01, r48-08, r48-09, r48-10]
requires: [48-01]
key-files:
  created: []
  modified:
    - src/hayes_verify/run_service_entry.py
    - tests/test_run_service_resume.py
    - tests/test_run_service_retained_recovery.py
    - tests/test_run_service_retained_gaps.py
    - tests/test_run_service_entry_gates.py
    - tests/test_run_service_ledger.py
decisions:
  - "R48-08 (developer): checks naming a guarded literal go in scratchpad script files, rest of v6.1"
  - "R48-09 (developer): an uncoded error in the VERIFY pre-check falls through to the rebuild"
  - "R48-10 (developer): the fall-through as rehearsed; handler-count pins 3 -> 4 (two assertions)"
metrics:
  completed: 2026-11-04
  tasks_completed: 3
  tasks_total: 3
---

# Phase 48 Plan 02: VERIFY Input Binding and the Read-List Gate Summary

VERIFY_PACKAGE_THEN_SEAL now refuses inputs that do not bind to the manifest, and leaves the
consumed run open (D48-05 under R48-01, HSEAL-04):
- bound-file drift refuses with 34 `SVC_BOUND_FILE_DIGEST_MISMATCH`;
- a missing or wrong fixture dir, a different corpus, and an omitted, other or mismatched retained
  set refuse with 35 `SVC_FIXTURE_MANIFEST_UNREADABLE`.

Only a manifest-bound rebuild that differs, or unbound applicability records, still seal FAILED
interrupted. An uncoded error inside the new pre-check falls through to the existing rebuild
(R48-09, R48-10). The module docstring names the retained index read, and a gate pins every file
the module reads itself (D48-07, CR43-09).

Every `tests/test_run_service_*.py` reads `1374 passed`, 0 failed. There is no new code, exit or
seal site, and no crash-matrix edit. An agent wrote this record. It rules on nothing.

The plan stopped twice and resumed under developer rulings (see Deviations).

## N0 and P1

- `N0` = 268. `P1` = `218b002b9f`.
- After every commit the porcelain count was 268, plus this uncommitted SUMMARY, so 269.
- After each commit:
  - `git diff --quiet -- pyproject.toml src schemas contracts .gitignore` printed `EXIT=0`;
  - the conftest/`__init__` count was 0;
  - `git diff --quiet HEAD -- .planning/STATE.md` printed `EXIT=0`.
- `sha256sum CLAUDE.md` printed `0555b210993a59cbdf2af2c248f449beafb569dac78bc742e3285ca30a7d3ee2`.
  `CLAUDE.md` and `tests/demo3_run_request_draft.py` both show ` M` and were never staged.
- `git diff --quiet 4fb4473fe3 HEAD -- schemas docs pyproject.toml .gitignore tests/suite_shards.json`
  printed `EXIT=0`.
- `git diff --quiet 218b002b9f HEAD -- tests/test_run_service_crash_matrix.py` printed `EXIT=0`.
- The interpreter check (T-48-19) printed `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`.

## Commits

| Commit | Subject | Files |
|---|---|---|
| `7e9c323622` | fix(48-02): refuse unbound VERIFY inputs and leave the run open; name the retained index read (D48-05, D48-07) | `src/hayes_verify/run_service_entry.py` |
| (`4537ae3d60`, `f41307dce2`, the orchestrator's) | the R48-08/R48-09 and R48-10 records | `48-RULINGS-EXECUTE.md` |
| `182b767b33` | fix(48-02): an uncoded error in the VERIFY input pre-check falls through to the rebuild (R48-09, R48-10) | `src/hayes_verify/run_service_entry.py` |
| `f1fe2d4639` | test(48-02): the handler-count pins 3 -> 4 and the pre-check fall-through test (R48-09, R48-10) | `tests/test_run_service_entry_gates.py`, `tests/test_run_service_ledger.py`, `tests/test_run_service_resume.py` |
| `5adf641ca3` | test(48-02): one test per unbound VERIFY input, the FAILED cases that stay (HSEAL-04, F6-F8) | `tests/test_run_service_resume.py`, `tests/test_run_service_retained_gaps.py`, `tests/test_run_service_retained_recovery.py` |
| `251b770797` | test(48-02): pin the entry's own file reads to its docstring (D48-07, CR43-09) | `tests/test_run_service_entry_gates.py` |

The R48-10 pin edits and their test were committed **separately** from Task 2's F6-F8 commit.

## Rehearsals

**Task 1.**
- `$SP/plan48-01-rehearse.py` was present, with sha256 `63cd01bd...6b0a77`, equal to 48-01's
  record. Over P1 (2026 lines) it printed 48-01's recorded post-edit figures exactly:
  - r1 `_existing_run` 6, total 14;
  - r2 exception 3;
  - r3 `(0, 30, 31, 32, 33, 34, 35, 36)`;
  - r4 module 3, `_run_opened` 1, `run` 0, `_verified_rebuild` 1, `main` 1;
  - r5 `[]`;
  - r6 100;
  - r7 True;
  - r8 `[]` / `[]`.
- The copy `$SP/plan48-02-entry.py` (built by `$SP/exec4802-build-copy.py`, 6 exact-once edits,
  2084 lines) printed identical figures.
- `$SP/plan48-02-reads.py` found four owners over both HEAD and the copy: `_bound_files_pinned`,
  `_expected_package_corpus`, `_read_json_file` and `_read_pinned_bytes`. At HEAD the phrase
  "index file (`retained.INDEX_NAME`)" was ABSENT. In the copy all four phrases are present.
- The committed file's sha256 equals the copy's: `247966ac...e5ead9a1`.

**R48-09 / R48-10.**
- `$SP/exec4802-build-r4809.py` over `7e9c323622` gives `$SP/exec4802-r4810-entry.py`, 2089 lines,
  byte-identical to the rehearsed `exec4802-r4809-entry.py` (sha256 `9d69515a...27d7bf62`).
- Every figure is unchanged except:
  - r2 exception goes from 3 to 4;
  - r4 module goes from 3 to 4.
  The other r4 counts stay `_run_opened` 1, `run` 0, `_verified_rebuild` 1, `main` 1.
- The committed file (`182b767b33`) has the same bytes, and the same figures at the end.

**Task 1 acceptance checks.**
- `grep -c 'globals()\["_verify_inputs_refusal"\]'` printed 1.
- `grep -c retained.INDEX_NAME` went from 1 to 2.
- The SVC_ name-set check printed `True 6 6`, `EXIT=0`, after both src commits.
- `ruff check` on the file was clean.
- A grep of `tests/` for 30-character substrings of every edited docstring sentence found no pin.

## Pre-registered vs observed red sets

| Run | Registered | Observed |
|---|---|---|
| After `7e9c323622` (`$SP/plan48-02-predicted.txt`, sha256 `c16c4908...`) | F6, F7, F8 | exactly those 3: `3 failed, 1360 passed in 553.64s (0:09:13)` |
| After `182b767b33` (`$SP/plan48-02-predicted-r4810.txt`, sha256 `5c25f64a...`) | F6, F7, F8 + `test_run_service_entry_gates.py::test_the_entry_catches_exception_once_and_never_base_exception` + `test_run_service_ledger.py::test_the_shared_tail_keeps_one_exception_handler` | exactly those 5 (a diff of the sorted lists was empty): `5 failed, 1358 passed in 551.12s (0:09:11)` |
| All run-service files after Task 3 (`$SP/exec4802-predicted-all.txt`) | 1374 passed, 0 failed | `1374 passed in 543.51s (0:09:03)` |

In the first red run, F6-F8 each failed on the new refusal envelope (`reason_code`
SVC_FIXTURE_MANIFEST_UNREADABLE):
- F6: `assert None == 'RUN_OPENED'`;
- F7: `assert None == 'FAILED'`;
- F8: `assert None == 'FAILED'`.

In the all-run, the crash matrix had 691 PASSED and `tests/test_run_service_pins.py` had 6 PASSED.

## Every pytest summary line

| Run | Final line |
|---|---|
| Red set after `7e9c323622` (`r48-02-red.txt`) | `3 failed, 1360 passed in 553.64s (0:09:13)` |
| Red set after `182b767b33` (`r48-02-red2.txt`) | `5 failed, 1358 passed in 551.12s (0:09:11)` |
| The two pins and the R48-09 test, before commit (`exec4802-r4810-nodes.txt`) | `3 passed in 11.28s` |
| Task 2, three files (`r48-02-t2.txt`) | `73 passed in 25.59s` |
| Task 2 / R48-09 RED legs (scratch, expected to fail) | `2 failed in 5.30s` |
| Line length after Task 2 | `8 passed in 2.81s` |
| Entry gates file (`r48-02-t3.txt`) | `18 passed in 1.75s` |
| Task 3 RED legs (scratch, expected to fail) | `2 failed` |
| All run-service files (`r48-02-all.txt`) | `1374 passed in 543.51s (0:09:03)` |
| Line length after Task 3 | `8 passed in 3.16s` |

## RED evidence (in memory, never on disk)

Each disarm was applied with the armed assertion in place, from the scratch files
`$SP/exec4802_red_legs_t2.py` and `$SP/exec4802_red_legs_t3.py`, which live outside the
repository. Each failed for its own reason:

| Leg | Disarm | Failure |
|---|---|---|
| `test_the_verify_input_binding_check_is_load_bearing` | `_verify_inputs_refusal` returns None | `assert 'SVC_RUN_INTE...R_CONSUMPTION' == 'SVC_FIXTURE_...ST_UNREADABLE'` (FAILED interrupted in place of 35) |
| `test_an_uncoded_error_in_the_verify_input_check_falls_through_and_seals_failed` | `_existing_run` as committed at `7e9c323622` (no wrapper), compiled into a copy of the namespace | `test_run_service_resume._PlantedPreCheckError: planted uncoded error` escapes `run()` |
| `test_the_read_list_gate_is_load_bearing`, plant 1 | `_planted` read function appended | `Extra items in the left set: '_planted'` |
| `test_the_read_list_gate_is_load_bearing`, plant 2 | the retained-index phrase removed | `Left contains one more item: 'index file (\`retained.INDEX_NAME\`)'` |

## F-items made (R48-02), and the R48-10 assertions

- **F6.** `test_a_durable_package_that_does_not_rebuild_seals_failed` is renamed
  `test_a_durable_package_that_differs_seals_failed_and_unbound_inputs_refuse`. The old name greps
  0 and the new one greps 1.
  - Leg 1 (`OTHER_PACKAGE_BYTES`) is unchanged.
  - Leg 2 (golden over `_planted_unusable_corpus`) asserts: `SVC_FIXTURE_MANIFEST_UNREADABLE`,
    exit 35, `rebuilt == [0]`, no terminal record and no `terminal.json`, the package bytes
    unchanged, and exactly one `package.json`.
- **F7.** The VERIFY-without-the-set part asserts `terminal_state is None`,
  `SVC_FIXTURE_MANIFEST_UNREADABLE` and exit 35. `_acquire_document == 0` is unchanged. Nothing else
  is added to that test.
- **F8.** The refused and restored legs each assert `terminal_state is None`,
  `SVC_FIXTURE_MANIFEST_UNREADABLE` and exit 35. The disarmed leg is unchanged and reads SEALED.
  `git diff -U0` shows only those assertion lines (4 removed, 6 added).
- **R48-10.**
  - `tests/test_run_service_entry_gates.py:596`: `handler_profile` exception changes from 3 to 4.
  - `tests/test_run_service_ledger.py:635`: `== 3` changes to `== 4`. That is the file's only
    diff from P1: 1 line removed, 1 added.

Docstring bullets that would have become false were updated in the two files Task 2 edits:
- the resume module docstring gains a D48-05 bullet;
- the retained_recovery bullet on T-45-28 now describes the refusal.

## Items added (11) and the shard-6 floor

- **R48-09 (1):** resume `test_an_uncoded_error_in_the_verify_input_check_falls_through_and_seals_failed`.
- **Task 2 (8):**
  - resume 7:
    - `test_verify_over_a_missing_fixture_directory_refuses_and_leaves_the_run_open`;
    - `test_verify_over_a_wrong_fixture_directory_refuses_and_leaves_the_run_open`;
    - `test_verify_over_a_different_corpus_refuses_and_leaves_the_run_open`;
    - `test_verify_over_bound_file_drift_refuses_at_34_and_leaves_the_run_open`;
    - `test_verify_over_a_bound_rebuild_that_differs_still_seals_failed`;
    - `test_verify_over_unbound_applicability_records_still_seals_failed`;
    - `test_the_verify_input_binding_check_is_load_bearing`.
  - retained_recovery 1: `test_verify_with_another_retained_set_refuses_and_leaves_the_run_open`.
- **Task 3 (2):** entry_gates `test_the_module_docstring_names_every_file_the_entry_reads` and
  `test_the_read_list_gate_is_load_bearing`.
- Every one has a PASSED line.
- The all-run count is 1363 + 11 = 1374, as registered.
- Shard-6 AST floor, measured by `$SP/exec4802-floor.py`: **1627**. That is 48-01's 1616 + 11, at
  most 1636, against a recorded 1735, so the headroom is 108.

## Deviations

1. **[Stop 1, R48-08, developer ruling] Guard denial.**
   - After the Task 1 commit, the guard hook denied a read-only search over 48-01's scratch files,
     because its pattern contained the interpreter's bare name.
   - The executor stopped, after the live red run finished.
   - R48-08 "Script files, rest of v6.1 (Recommended)": checks that name a guarded literal go in a
     scratchpad script file. There were no further denials.
2. **[R48-09, developer ruling] Pre-check error.**
   - The executor flagged that an uncoded error inside the pre-check escaped `run()` (exit 36).
   - R48-09 "Fall through to rebuild (Recommended)".
3. **[Stop 2, R48-10, developer ruling] Handler pins.**
   - The rehearsal showed the fall-through needs a fourth `except Exception` handler. That forces
     `test_run_service_entry_gates.py:596` and `test_run_service_ledger.py:635`, which R48-09's "no
     existing assertion change" excluded.
   - The executor stopped with no edit.
   - R48-10 "Fall through, pins 3 to 4 (Recommended)" authorized exactly those two changes, and
     `tests/test_run_service_ledger.py` for that one line.
4. **R48-09 test plant site.**
   - The plant is on `_fixture_manifest`, not directly on `_acceptance_digest`. It raises inside
     the pre-check (through `_acceptance_digest`) and again inside the rebuild
     (`_stage_two_arguments`), so the run seals FAILED interrupted, as it did at P1. The test pins
     `raised == [2]` and `rebuilt == [1]`.
   - A plant directly on `_acceptance_digest` over a golden package would fall through and seal
     SEALED, not the FAILED the ruling names.
5. **Edit method.** Every repository edit was applied from a prepared, dry-run script or a
   rehearsed copy, as in 48-01, not with individual Edit calls. Each script asserts that every
   replacement matches exactly once, and refuses a line over 100 columns.
6. **Rehearsal output compare.** Git Bash `diff` showed CR-only differences between the before and
   after outputs. A CR-stripped byte compare was identical.

## Known Stubs

None.

## Threat Flags

None beyond the plan's register.

## Self-Check

- FOUND: commits `7e9c323622`, `182b767b33`, `f1fe2d4639`, `5adf641ca3` and `251b770797`
  (`git log --oneline`).
- Every run's final line is quoted above, read from its output file.

## Self-Check: PASSED
