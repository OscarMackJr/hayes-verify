---
phase: 44-idempotency-single-use-resume-crash-matrix
plan: 15
subsystem: run-service tests
tags: [gap-closure, SC5, IDEM-06, R44-51, test-only]
requires: ["44-14"]
provides:
  - "tests/test_run_service_crash_matrix.py::test_every_seal_write_boundary_has_two_rows"
  - "tests/test_run_service_crash_matrix.py::test_the_seal_completeness_check_fires_when_a_row_is_dropped"
  - "tests/test_run_service_crash_matrix.py::test_the_seal_completeness_check_fires_when_the_seal_gains_a_publish (5)"
  - "tests/test_run_service_crash_matrix.py::test_the_seal_rows_are_spelled_by_hand"
  - "tests/test_run_service_crash_matrix.py::test_seal_matrix_rows (18)"
  - "tests/test_run_service_crash_matrix.py::test_every_fresh_failed_seal_write_boundary_has_two_rows"
  - "tests/test_run_service_crash_matrix.py::test_the_fresh_failed_completeness_check_fires_when_a_row_is_dropped"
  - "tests/test_run_service_crash_matrix.py::test_the_fresh_failed_completeness_check_fires_when_the_seal_gains_a_publish (5)"
  - "tests/test_run_service_crash_matrix.py::test_the_fresh_failed_rows_are_spelled_by_hand"
  - "tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows (20)"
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

# Phase 44 Plan 15: crash-matrix rows for the six R44-51 seal paths (summary)

R44-51 (the SC5 / IDEM-06 gap) is covered test-only and additively.

- The six seal paths that R44-51 named now each have hand-written rows, a completeness check
  derived from the seal's observed publishes, and a phantom-publish control:
  - the input-check BLOCKED seal;
  - the resume-authorization BLOCKED seal;
  - SEAL_BLOCKED_SPENT;
  - the ledger-race BLOCKED seal;
  - the FINISH_SEAL branch, as its own source;
  - the fresh FAILED seal.
- `SEAL_ROWS` (rows 45-62) covers the first five paths.
- `FRESH_FAILED_ROWS` (rows 63-82) covers the fresh FAILED seal. It is read as its five call sites
  in `_run_opened`: the demo3 refusal over a changed tree, the demo3 assembly refusal, the
  post-build bound-file/binding mismatch, the package-publish refusal, and the R43-04 handler. This
  is the planner's reading, not a ruling.
- Each of the ten sources has its own phantom-publish control. The control plants a publish into
  that source only, in memory, and the new check reports both phantom rows. In the same leg, every
  earlier check reads `[]`. Restored, the new check reads `[]`.

## Scope: what is and is not closed

- T-44-53c and T-44-55c remain unruled planner rows. This plan supersedes their coverage only by
  the tests it created. It does not close, accept or rule them.
- Two seal paths were found at planning outside R44-51's six. Neither is ruled, and neither is
  covered here (T-44-66):
  - the VERIFY_PACKAGE_THEN_SEAL branch's FAILED-interrupted arm, which is the
    `_seal(**interrupted, **sealing)` after `_verified_rebuild` returns None;
  - RESUME's continuation through `_run_opened` to its seal.
- The full suite was not run by this plan. Whether it is rerun is a separate question under R44-51
  (T-44-59c). It is not ruled, and this plan does not cover it.
- The review round and the re-verification that R44-51 requires have not been done by this plan.
- No src file was edited, so no DEMO-0 sweep was run. R44-49: the module docstring was not edited.

## Start state

- HEAD at start: `cbde1d0759` (the plan commit). `git log --format=%h 5eea41db10..HEAD` listed
  only `cbde1d0759`, and that commit adds only `44-15-PLAN.md`.
- N0 = 268 (`git status --porcelain | wc -l`). Test processes running: `0`.
- Every pre-registered sha256 reproduced (S4):
  - `tests/test_run_service_crash_matrix.py` (1865 lines):
    `6528b185501fe41ae0f95964c8ac7142318e7ae41a4b308d4c4d815138fb7e9d`;
  - `tests/suite_estimates.json`:
    `d706b6bdb98e0edafdbd4d9edb2fd7eec9b0cd831e7634da57fe5c258e3516dd`;
  - `src/hayes_verify/run_service_entry.py`:
    `72e529d2261edd020b7382520814ac044e0ed6b0ad5dee18b9d3c462f1017a88`.
- Backups are in `$SP`. `44-15-bak-*` carry the sha256 values above. `44-15-bak2-*`, taken before
  Task 2, are `c1f4706f0ee039276060459ac659ec453d4fffecbf94e581e047f66b624c486c` (crash matrix) and
  `87026b20b60f3e44a0c9190877a00001a13329b231970f9e6639519c5b8a5423` (estimates).

## Commits

| Commit | Message | name-status | numstat |
|--------|---------|-------------|---------|
| `f6a79b9cf2` | `test(44-15): hand-written rows for the input-check, resume-authorization, ledger-race and spent BLOCKED seals and the FINISH_SEAL branch, with completeness and phantom-publish controls (SC5, R44-51)` | `M tests/suite_estimates.json`, `M tests/test_run_service_crash_matrix.py` | `2 2 tests/suite_estimates.json`, `811 0 tests/test_run_service_crash_matrix.py` |
| `22d632b7b8` | `test(44-15): hand-written rows for the five FAILED seal call sites of _run_opened, with completeness and phantom-publish controls (SC5, R44-51)` | `M tests/suite_estimates.json`, `M tests/test_run_service_crash_matrix.py` | `2 2 tests/suite_estimates.json`, `651 0 tests/test_run_service_crash_matrix.py` |
| (this SUMMARY) | `docs(44-15): add plan summary (2/2 edit tasks; gate (a) 789 passed)` | `A .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-15-SUMMARY.md` | - |

After each edit commit:
- porcelain read `268`;
- `git diff --quiet -- pyproject.toml src contracts .gitignore schemas; echo EXIT=$?` printed
  `EXIT=0`.

Append-only checks:
- Commit A: `git diff HEAD~1 HEAD -- tests/test_run_service_crash_matrix.py | grep -c "^-[^-]"`
  printed `0`, and the hunk count was `1`. HEAD~1's 73853 bytes are a raw-byte prefix (`startswith`
  True).
- Commit B: removed lines `0`, hunks `1`. HEAD~1's 101969 bytes are a raw-byte prefix of HEAD's
  122613 bytes.
- Across the plan: `git diff HEAD~2 HEAD` gave removed `0` and hunks `1`. `git show
  HEAD~2:tests/test_run_service_crash_matrix.py | sha256sum` printed
  `6528b185501fe41ae0f95964c8ac7142318e7ae41a4b308d4c4d815138fb7e9d`, and those bytes are a prefix
  of HEAD's file.
- `grep -c "with .* as monkeypatch"` printed `0`.
- `grep -v '^ *#' ... | grep -c "^SEAL_ROWS: Final"` printed `1`, and
  `grep -c "^FRESH_FAILED_ROWS: Final"` printed `1`.

Lint covered this file only. `ruff check` printed `All checks passed!` and `ruff format --check`
printed `1 file already formatted`, after each task. Formatting was done on the scratch copies
`$SP/44-15-candidate.py` and `$SP/44-15-candidate2.py`. The committed prefix was checked unchanged
on raw bytes before each copy-in.

## Task 1: commit A `f6a79b9cf2`

The append follows the last line of `test_verify_matrix_rows`, under the banner "Gap closure 44-15:
the remaining BLOCKED-seal sources and the FINISH_SEAL branch (R44-51)". It adds:
- the `Final` literal constants;
- `SEAL_ROWS`: 18 literal 12-column tuples;
- `_plant_other_ledger`, `_seal_set_up` and `SEAL_TABLE`;
- the generic helpers `_seal_case`, `_seal_arguments`, `_run_sealing`, `observed_seal_boundaries`,
  `_seal_key`, `seal_matrix_problems`, `drive_seal_row`, `seal_row_problems` and
  `install_seal_phantom`;
- 26 test nodes.

No import was added, and no existing helper was edited.

### RED (Task 1), `$SP/44-15-red-1.txt`, verbatim

```
== (i) completeness, input plant
(i) disarmed: AssertionError at line 2556 in test_every_seal_write_boundary_has_two_rows: assert observed == EXPECTED_SEAL_BOUNDARIES
(i) problems: ['missing row input 1 phantom.json after', 'missing row input 1 phantom.json before', 'missing row input 2 terminal.json after', 'missing row input 2 terminal.json before', 'missing row input 3 0004-BLOCKED.json after', 'missing row input 3 0004-BLOCKED.json before', 'unexpected row input 1 terminal.json before', 'unexpected row input 1 terminal.json after', 'unexpected row input 2 0004-BLOCKED.json before', 'unexpected row input 2 0004-BLOCKED.json after']
(i) restored: returned
== (ii) the old checks are blind under each plant
(ii) input test_every_write_boundary_has_two_rows: returned
(ii) input test_every_recovery_write_boundary_has_two_rows: returned
(ii) input test_every_verify_seal_write_boundary_has_two_rows: returned
(ii) resume_auth test_every_write_boundary_has_two_rows: returned
(ii) resume_auth test_every_recovery_write_boundary_has_two_rows: returned
(ii) resume_auth test_every_verify_seal_write_boundary_has_two_rows: returned
(ii) spent test_every_write_boundary_has_two_rows: returned
(ii) spent test_every_recovery_write_boundary_has_two_rows: returned
(ii) spent test_every_verify_seal_write_boundary_has_two_rows: returned
(ii) race test_every_write_boundary_has_two_rows: returned
(ii) race test_every_recovery_write_boundary_has_two_rows: returned
(ii) race test_every_verify_seal_write_boundary_has_two_rows: returned
(ii) finish test_every_write_boundary_has_two_rows: returned
(ii) finish test_every_recovery_write_boundary_has_two_rows: returned
(ii) finish test_every_verify_seal_write_boundary_has_two_rows: returned
== (iii) dropped-row control
(iii) disarmed: AssertionError at line 2566 in test_the_seal_completeness_check_fires_when_a_row_is_dropped: assert seal_matrix_problems(SEAL_TABLE, dropped, EXPECTED_SEAL_BOUNDARIES) == [
(iii) restored: returned
== (iv) phantom control, input
(iv) disarmed: AssertionError at line 2580 in test_the_seal_completeness_check_fires_when_the_seal_gains_a_publish: assert observed[path] == ["phantom.json", *EXPECTED_SEAL_BOUNDARIES[path]], observed
(iv) restored: returned
== (v) by-hand
(v) disarmed: AssertionError at line 2641 in test_the_seal_rows_are_spelled_by_hand: assert len(values) == 1 and assigned == []
(v) restored: returned
== (vi) row test
(vi) planted row: (45, 'input', 'terminal.json', 'before', 'FINISH_SEAL', 'BLOCKED', 30, 'AUTHORIZED', (0, 0), 0, 0, 0)
(vi) disarmed: AssertionError at line 2656 in test_seal_matrix_rows: assert seal_row_problems(row, observed, expected_problems) == [], observed
(vi) restored: returned
tracked files untouched: True
```

Every disarmed leg failed with a real `AssertionError` at its named line, and every restored call
returned. All fifteen old-check calls in (ii) returned. Every disarm was made in memory through a
`pytest.MonkeyPatch()` bound to `mp`. Stores used the prefix `44-15-red1-` under `$SP` and were
removed.

### Runs (Task 1)

| File | Summary line |
|------|--------------|
| `$SP/44-15-s9-1.txt` (S9 sweep node) | `1 passed in 20.59s` |
| `$SP/44-15-cm-1.txt` (crash matrix alone) | `115 passed in 40.22s` |
| `$SP/44-15-ll-1.txt` (line-length regression, after commit A) | `8 passed in 6.17s` |

In `tests/suite_estimates.json`, only the crash-matrix entry was refreshed: `seconds` to `40.22`,
`summary_line` to `"115 passed in 40.22s"`.

## Task 2: commit B `22d632b7b8`

The append follows Task 1's last test, under the banner "Gap closure 44-15: the five FAILED seal
call sites of `_run_opened` (R44-51)". It adds:
- `REAL_BUILD_DOCUMENT` and `REAL_PUBLISH_PACKAGE`;
- the `Final` literal constants;
- `FRESH_FAILED_ROWS`: 20 literal 12-column tuples;
- `_fresh_failed_set_up`, `_install_fresh_failed_fault`, `_remove_fresh_failed_fault`,
  `_unfault_and_check` and `FRESH_FAILED_TABLE`;
- 28 test nodes.

No Task 1 helper was edited. All of them are called with `FRESH_FAILED_TABLE`.

### RED (Task 2), `$SP/44-15-red-2.txt`, verbatim

```
== (i) completeness, raised plant
(i) disarmed: AssertionError at line 3199 in test_every_fresh_failed_seal_write_boundary_has_two_rows: assert observed == EXPECTED_FRESH_FAILED_BOUNDARIES
(i) problems: ['missing row raised 1 phantom.json after', 'missing row raised 1 phantom.json before', 'missing row raised 2 terminal.json after', 'missing row raised 2 terminal.json before', 'missing row raised 3 0007-FAILED.json after', 'missing row raised 3 0007-FAILED.json before', 'unexpected row raised 1 terminal.json before', 'unexpected row raised 1 terminal.json after', 'unexpected row raised 2 0007-FAILED.json before', 'unexpected row raised 2 0007-FAILED.json after']
(i) restored: returned
== (ii) the four earlier completeness tests are blind under each plant
(ii) assembly_changed test_every_write_boundary_has_two_rows: returned
(ii) assembly_changed test_every_recovery_write_boundary_has_two_rows: returned
(ii) assembly_changed test_every_verify_seal_write_boundary_has_two_rows: returned
(ii) assembly_changed test_every_seal_write_boundary_has_two_rows: returned
(ii) assembly_refused test_every_write_boundary_has_two_rows: returned
(ii) assembly_refused test_every_recovery_write_boundary_has_two_rows: returned
(ii) assembly_refused test_every_verify_seal_write_boundary_has_two_rows: returned
(ii) assembly_refused test_every_seal_write_boundary_has_two_rows: returned
(ii) bound_changed test_every_write_boundary_has_two_rows: returned
(ii) bound_changed test_every_recovery_write_boundary_has_two_rows: returned
(ii) bound_changed test_every_verify_seal_write_boundary_has_two_rows: returned
(ii) bound_changed test_every_seal_write_boundary_has_two_rows: returned
(ii) package_refused test_every_write_boundary_has_two_rows: returned
(ii) package_refused test_every_recovery_write_boundary_has_two_rows: returned
(ii) package_refused test_every_verify_seal_write_boundary_has_two_rows: returned
(ii) package_refused test_every_seal_write_boundary_has_two_rows: returned
(ii) raised test_every_write_boundary_has_two_rows: returned
(ii) raised test_every_recovery_write_boundary_has_two_rows: returned
(ii) raised test_every_verify_seal_write_boundary_has_two_rows: returned
(ii) raised test_every_seal_write_boundary_has_two_rows: returned
== (iii) dropped-row control
(iii) disarmed: AssertionError at line 3210 in test_the_fresh_failed_completeness_check_fires_when_a_row_is_dropped: assert seal_matrix_problems(FRESH_FAILED_TABLE, dropped, expected) == [
(iii) restored: returned
== (iv) phantom control, raised
(iv) disarmed: AssertionError at line 3224 in test_the_fresh_failed_completeness_check_fires_when_the_seal_gains_a_publish: assert observed[path] == ["phantom.json", *EXPECTED_FRESH_FAILED_BOUNDARIES[path]], observed
(iv) restored: returned
== (v) by-hand
(v) disarmed: AssertionError at line 3289 in test_the_fresh_failed_rows_are_spelled_by_hand: assert len(values) == 1 and assigned == []
(v) restored: returned
== (vi) row test
(vi) planted row: (63, 'assembly_changed', 'terminal.json', 'before', 'FINISH_SEAL', 'FAILED', 31, 'EVALUATING', (0, 1), 0, 1, 0)
(vi) disarmed: AssertionError at line 3307 in test_fresh_failed_matrix_rows: assert seal_row_problems(row, observed, []) == [], observed
(vi) restored: returned
== (vii) fault leak
(vii) disarmed: AssertionError at line 3174 in _unfault_and_check: assert fixture_run.build_document is REAL_BUILD_DOCUMENT
(vii) after undo, originals back: True
(vii) restored: returned
tracked files untouched: True
```

Legs (i)-(vii) each failed with a real `AssertionError` at the named line, and every restored call
returned. All twenty old-check calls in (ii) returned. Leg (vii) failed in `_unfault_and_check`,
not elsewhere. Stores used the prefix `44-15-red2-` and were removed.

### Runs (Task 2)

| File | Summary line |
|------|--------------|
| `$SP/44-15-s9-2.txt` (S9 sweep node) | `1 passed in 19.58s` |
| `$SP/44-15-cm-2.txt` (crash matrix alone) | `143 passed in 53.76s` |
| `$SP/44-15-ll-2.txt` (line-length regression, after commit B) | `8 passed in 2.28s` |

In `tests/suite_estimates.json`, only the crash-matrix entry was refreshed, to `53.76` /
`"143 passed in 53.76s"`. `tests/suite_shards.json` was not edited.

## Task 3: gates

No repository file was edited between the start of gate (a) and the end of the purity run. Before
gate (a), the porcelain read `268` and test processes read `0`.

| Gate | File | Summary line |
|------|------|--------------|
| (a) phase subset, as in `44-14-PLAN.md` Task 3 (a) | `$SP/44-15-gate-a.txt` | `789 passed in 404.29s (0:06:44)` |
| consumption-record file, after (a) | `$SP/44-15-cr.txt` | `25 passed in 35.76s` |
| purity node | `$SP/44-15-purity.txt` | `1 passed in 0.10s` |

- Gate (a) matches the pre-registered **789 passed** (735 + 26 + 28), with 0 failed and 0 errors.
  `grep -ci "failed\|error"` on the file printed `0`.
- (b) `git -C C:/temp/standars/hayes-verify diff --quiet -- pyproject.toml src contracts .gitignore
  schemas; echo EXIT=$?` printed `EXIT=0`.
- The porcelain after the gates read `268`.

## Threat register

- T-44-60, T-44-60b, T-44-61, T-44-61b: the named tests exist and pass in `$SP/44-15-cm-2.txt` and
  gate (a).
- T-44-62: every control asserts its literal `["phantom.json", ...]` observation. Both RED files show
  only `AssertionError` at the named lines, with tracked files untouched `True`.
- T-44-63: `test_seal_matrix_rows` asserts the one-item `ledger names another run` list and
  `consumed_events == []` on rows 53-60. RED leg (vi) shows the row check is live.
- T-44-64: `_unfault_and_check` runs in every FAILED sealing invocation. RED leg (vii) shows it
  fails when the restore is stubbed out.
- T-44-54c: see the append-only checks above.
- T-44-44f: the S9 node passed after each edit, and the whole consumption-record file passed (25).
- T-44-32g: covered by gate (a).
- T-44-31g: EXIT=0.
- T-44-20: covered by the purity node.
- T-44-21: porcelain read 268 throughout.
- T-44-66 and T-44-59c are `accept` rows the planner wrote, not rulings. The items they describe are
  listed above as found, not ruled and not covered.

## Deviations from Plan

No pre-registered figure differed, and no S15 trigger fired. These are minor departures; none of
them changes an existing line:

1. The Task 2 banner title reads "Gap closure 44-15: the five FAILED seal call sites of
   `_run_opened` (R44-51)". The plan's wording, with ", the fresh FAILED seal" inside the
   parentheses, is 101 columns. The banner body's first sentence names "the fresh FAILED seal"
   instead.
2. `SEAL_CONSUMPTION`'s `ledger names another run: SVC-0...0` literal is split into adjacent
   literals inside parentheses, as the standing rules require. The first unparenthesised draft
   failed ruff ISC004. It was fixed before commit A.
3. In the FAILED row test, the `package_sha256 None` assertion is written as `is None`. It is
   equivalent to the sealing value for every FAILED path.
4. Extra scratch files that the plan does not name:
   - `$SP/44-15-append-1.txt`, `$SP/44-15-append-2.txt` (the appended blocks);
   - `$SP/44-15-candidate2.py`;
   - `$SP/44-15-s9-1.txt`, `$SP/44-15-s9-2.txt` (the S9 node runs).

## Self-Check

Before this SUMMARY's commit:
- `git log` shows `f6a79b9cf2` and `22d632b7b8`;
- the ten new crash-matrix tests (54 nodes) are in the tree and passed in gate (a);
- the scratch evidence files named above exist in `$SP`.

## Self-Check: PASSED
