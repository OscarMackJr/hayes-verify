---
phase: 44-idempotency-single-use-resume-crash-matrix
plan: 14
subsystem: run-service tests
tags: [gap-closure, GR44-01, GR44-02, WR44-05, R44-47, R44-48, test-only]
requires: ["44-12"]
provides:
  - "tests/test_run_service_crash_matrix.py::test_every_verify_seal_write_boundary_has_two_rows"
  - "tests/test_run_service_crash_matrix.py::test_the_verify_completeness_check_fires_when_a_row_is_dropped"
  - "tests/test_run_service_crash_matrix.py::test_the_verify_completeness_check_fires_when_the_seal_gains_a_publish"
  - "tests/test_run_service_crash_matrix.py::test_the_verify_rows_are_spelled_by_hand"
  - "tests/test_run_service_crash_matrix.py::test_verify_matrix_rows"
  - "tests/test_run_service_ledger.py::test_the_shared_tail_keeps_one_exception_handler (one added assertion)"
affects:
  - tests/test_run_service_crash_matrix.py
  - tests/test_run_service_ledger.py
  - tests/suite_estimates.json
key-files:
  modified:
    - tests/test_run_service_crash_matrix.py
    - tests/test_run_service_ledger.py
    - tests/suite_estimates.json
decisions: []
metrics:
  tasks: 3
  completed: 2026-10-28
---

# Phase 44 Plan 14: VERIFY_PACKAGE_THEN_SEAL seal rows and the handler location pin (summary)

GR44-01 is closed under R44-47 and GR44-02 under R44-48, test-only and additively.

- `VERIFY_ROWS` (rows 41-44) is a hand-written table covering both sides of the two publishes made
  by the VERIFY_PACKAGE_THEN_SEAL recovery seal (`terminal.json`, then `0007-SEALED.json`), starting
  from row 18's residue. Its completeness test derives the required set from the seal's observed
  publishes, never from the table.
- The phantom-publish control plants probe P1's exact change in memory: `entry._verified_rebuild`
  delegates, then publishes `phantom.json` into the run directory through the real
  `store._publish_exclusive`. The new check reports both phantom rows missing. In the same leg, the
  existing clean-run and recovery checks read `[]`. Restored, the new check reads `[]`.
- `test_the_shared_tail_keeps_one_exception_handler` gains exactly one assertion line, pinning
  `_verified_rebuild` to exactly 1 `except Exception` handler. On an in-memory copy of the entry
  source with that handler moved into `_existing_run` (probe P3), the test passed before the line
  was added and fails at the new line after it. The tracked src file was never edited.

## Scope: what is and is not closed

- WR44-05 is now closed for the drift, interrupted and VERIFY_PACKAGE_THEN_SEAL paths.
- WR44-05 is **not** closed in full. The input-check, resume-authorization and ledger-race BLOCKED
  seals, SEAL_BLOCKED_SPENT, the FINISH_SEAL branch as its own source and the fresh FAILED seal have
  not been ruled and are not covered. R44-47's Scope paragraph does not rule on them. They rest only
  on 44-12's planner-authored T-44-53c accept row, which no developer ruling made. This SUMMARY
  claims no coverage of them and rules on nothing.
- R44-49 (GR44-03..06, accepted as known) needed no code change. The crash-matrix module docstring
  was not edited.
- The full suite was not run by this plan (R44-50: the orchestrator runs it once, after this plan
  and before gsd-verifier). No DEMO-0 sweep was run (no src edit).

## Start state

- HEAD at start: `cb0c2bcf57` (the plan commit). The plan's pre-registration was measured at
  `d89924c98a`; the only commit between the two is the plan itself.
- N0 = 268 (`git status --porcelain | wc -l`). No pytest process running (`0`).
- Backups with sha256 (S4), all in `$SP`:
  - `44-14-bak-crash_matrix.py` `b8878dd3586121b9a222a95aedc3d38e27ab60481eb22b638cca65d83266ce60`
  - `44-14-bak-suite_estimates.json` `788efe56267391b7eae55d010fa886dfc35067fb16c986509d5254323c8086dd`
  - `44-14-bak-ledger.py` `9b2a438cd76c41764c3749914638065b927b8b66a571a76244a28c6b840d1041`

## Commits

| Commit | Message | name-status | numstat |
|--------|---------|-------------|---------|
| `70e65cac16` | `test(44-14): hand-written rows for the VERIFY_PACKAGE_THEN_SEAL recovery seal's publishes, with completeness and a phantom-publish control (GR44-01, R44-47)` | `M tests/suite_estimates.json`, `M tests/test_run_service_crash_matrix.py` | `2 2 tests/suite_estimates.json`, `324 0 tests/test_run_service_crash_matrix.py` |
| `4b578f661d` | `test(44-14): pin the second except-Exception handler to _verified_rebuild (GR44-02, R44-48)` | `M tests/test_run_service_ledger.py` | `1 0 tests/test_run_service_ledger.py` |
| (this SUMMARY) | `docs(44-14): add plan summary (2/2 edit tasks; gate (a) 735 passed)` | `A .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-14-SUMMARY.md` | - |

After each commit: porcelain 268; `git diff --quiet -- pyproject.toml src contracts .gitignore
schemas; echo EXIT=$?` printed `EXIT=0`; `ls conftest.py tests/conftest.py tests/__init__.py 2>&1 |
grep -vc "No such file"` printed `0`.

## Task 1 (R44-47, GR44-01): commit A `70e65cac16`

Appended after the last line of `test_recovery_matrix_rows`, under the banner "Gap closure 44-14:
the VERIFY_PACKAGE_THEN_SEAL recovery seal's publishes (R44-47)":

- constants `VERIFY_START = (9, "after")`, `FIRST_VERIFY_ROW = 41`, `EXPECTED_VERIFY_BOUNDARIES`,
  `VERIFY_TERMINAL_SHA256`, `VERIFY_RESEALED_SHA256`, `VERIFY_PACKAGE_SHA256` and
  `VERIFY_THIRD_PUBLISHES`, all `Final` and spelled literally;
- `VERIFY_ROWS`, four literal 12-column tuples in `RECOVERY_ROWS`'s column order;
- helpers `observed_verify_boundaries`, `_verify_key`, `verify_matrix_problems` and
  `drive_verify_row`;
- the five tests listed in `provides` (four single tests and one parametrized over 4 rows: 8 nodes).

Existing pure helpers were reused unchanged. No import was added.

Append-only checks on the commit:

- `git diff HEAD~1 HEAD -- tests/test_run_service_crash_matrix.py | grep -c "^-[^-]"` printed `0`;
- `... | grep -c "^@@"` printed `1`;
- HEAD~1's bytes (60370) are a prefix of HEAD's (73853), checked in Python with `startswith`:
  `prefix True`;
- `grep -c "with .* as monkeypatch" tests/test_run_service_crash_matrix.py` printed `0`;
- `grep -v '^ *#' tests/test_run_service_crash_matrix.py | grep -c "^VERIFY_ROWS: Final"` printed
  `1`.

Lint, this file only: `ruff check` printed `All checks passed!`; `ruff format --check` printed
`1 file already formatted`. Formatting was done on the scratch copy `$SP/44-14-candidate.py` (one
`any(...)` line was wrapped there); the committed prefix was checked unchanged before the copy in.

### RED / GREEN (Task 1)

The new rows and completeness test characterise unchanged src, so they were GREEN on first run. The
RED was shown in memory by `$SP/44-14-p1-check.py` (output `$SP/44-14-p1-check.txt`), using P1's
exact plant on `entry._verified_rebuild` through a `pytest.MonkeyPatch()` bound to `mp`, undone in
`finally`. Its stores lived under `$SP` with the prefix `44-14-p1c-` and were removed. Verbatim:

```
(i) plant installed
(i) new test under plant: AssertionError in test_every_verify_seal_write_boundary_has_two_rows at line 1751: assert observed == EXPECTED_VERIFY_BOUNDARIES
(i) verify_matrix_problems on planted list: ['missing row 1 phantom.json after', 'missing row 1 phantom.json before', 'missing row 2 terminal.json after', 'missing row 2 terminal.json before', 'missing row 3 0007-SEALED.json after', 'missing row 3 0007-SEALED.json before', 'unexpected row 1 terminal.json before', 'unexpected row 1 terminal.json after', 'unexpected row 2 0007-SEALED.json before', 'unexpected row 2 0007-SEALED.json after']
(ii) old clean-run test under plant: returned without error
(ii) old recovery test under plant: returned without error
(iii) no plant; entry._verified_rebuild is real: True
(iii) new test without plant: returned without error
finally: entry._verified_rebuild is real: True
finally: store._publish_exclusive is real: True
finally: temps left: []
```

- (i) A real `AssertionError` at the `observed == EXPECTED_VERIFY_BOUNDARIES` line of
  `test_every_verify_seal_write_boundary_has_two_rows`. The problems list contains both
  `missing row 1 phantom.json before` and `missing row 1 phantom.json after`.
- (ii) Both existing completeness tests returned under the plant: the old checks are blind, as P1
  measured.
- (iii) Without the plant, the new test returned without error.

The in-file control `test_the_verify_completeness_check_fires_when_the_seal_gains_a_publish`
asserts the same legs (disarmed observation `["phantom.json", "terminal.json", "0007-SEALED.json"]`,
both phantom lines reported, old clean-run and recovery checks `[]` with the plant installed,
restored leg `[]`), and passes in `$SP/44-14-cm-1.txt`.

### Rows 41-44 against the pre-registration

All four `test_verify_matrix_rows` nodes pass, each asserting every column, the third-invocation
publishes, both digests, consumption and residue literally as pre-registered. No row or figure was
edited to fit; no S15 trigger arose.

### Runs (Task 1)

| File | Summary line |
|------|--------------|
| `$SP/44-14-sweep-1.txt` (S9 sweep node) | `1 passed in 25.16s` |
| `$SP/44-14-cm-1.txt` (crash matrix alone) | `89 passed in 33.63s` |
| `$SP/44-14-ll-1.txt` (line-length regression, after commit A) | `8 passed in 2.86s` |

`tests/suite_estimates.json`: only the crash-matrix entry was refreshed, to `seconds` `33.63` and
`summary_line` `"89 passed in 33.63s"`. The ledger entry and shard-6 figures are unchanged.

## Task 2 (R44-48, GR44-02): commit B `4b578f661d`

Inserted exactly one LF-terminated line after
`    assert _exception_handlers(functions["run"]) == []`, the last line of
`test_the_shared_tail_keeps_one_exception_handler`:

```
    assert len(_exception_handlers(functions["_verified_rebuild"])) == 1
```

- `git show --numstat --format= HEAD` printed `1	0	tests/test_run_service_ledger.py`.
- `git show --format= HEAD -- tests/test_run_service_ledger.py | grep -c "^-[^-]"` printed `0`;
  `... | grep "^+[^+]"` printed exactly the line above.
- Lint, this file only: `ruff check` `All checks passed!`; `ruff format --check`
  `1 file already formatted`.

### In-memory proof (probe P3)

`$SP/44-14-handler-probe.py` reads the entry source into a string, asserts each anchor occurs once,
builds the moved string (the `_verified_rebuild` handler becomes `except KeyError:` / `return None`;
`except Exception:` / `return not_intact` is added after `_existing_run`'s outer
`StoreRefusedError` block), and serves each string to the real test through an in-memory
`Path.read_text` rebinding, undone in `finally`. It writes no file.

`$SP/44-14-handler-before.txt` (before the insertion), verbatim:

```
entry file: C:\temp\standars\hayes-verify\src\hayes_verify\run_service_entry.py
anchor counts (handler, outer block): 1 1
counts real : {'module': 2, '_run_opened': 1, 'run': 0, '_verified_rebuild': 1, '_existing_run': 0}
counts moved: {'module': 2, '_run_opened': 1, 'run': 0, '_verified_rebuild': 0, '_existing_run': 1}
real test on real source : passed
real test on moved source: passed
Path.read_text restored  : True
tracked source untouched : True
```

`$SP/44-14-handler-after.txt` (after the insertion), verbatim:

```
entry file: C:\temp\standars\hayes-verify\src\hayes_verify\run_service_entry.py
anchor counts (handler, outer block): 1 1
counts real : {'module': 2, '_run_opened': 1, 'run': 0, '_verified_rebuild': 1, '_existing_run': 0}
counts moved: {'module': 2, '_run_opened': 1, 'run': 0, '_verified_rebuild': 0, '_existing_run': 1}
real test on real source : passed
real test on moved source: AssertionError at line 638: assert len(_exception_handlers(functions["_verified_rebuild"])) == 1
Path.read_text restored  : True
tracked source untouched : True
```

This is the RED: a real assertion failure at the new line 638, on a string, with the three old
assertions above it passing. `git diff --quiet -- src; echo` printed `0`.

### Runs (Task 2)

| File | Summary line |
|------|--------------|
| `$SP/44-14-sweep-2.txt` (S9 sweep node) | `1 passed in 22.82s` |
| `$SP/44-14-ledger-1.txt` (ledger file alone) | `21 passed in 2.45s` |
| `$SP/44-14-ll-2.txt` (line-length regression, after commit B) | `8 passed in 2.49s` |

The ledger estimate was not refreshed: its count is unchanged.

## Task 3: gates

No repository file was edited between the start of gate (a) and the end of the purity run.
Before gate (a): porcelain `268`, test processes `0`.

| Gate | File | Summary line |
|------|------|--------------|
| (a) phase subset, as listed in `44-10-PLAN.md` Task 2 run (a) | `$SP/44-14-gate-a.txt` | `735 passed in 377.90s (0:06:17)` |
| purity node, separately after (a) | `$SP/44-14-purity.txt` | `1 passed in 0.12s` |

- Gate (a) matches the pre-registered **735 passed** (727 + 8), with 0 failed and 0 errors
  (`grep -c "failed\|error"` on the file printed `0`).
- (b) `git -C C:/temp/standars/hayes-verify diff --quiet -- pyproject.toml src contracts .gitignore
  schemas; echo EXIT=$?` printed `EXIT=0`. Porcelain after the gates: `268`.

## Threat register

- T-44-55, T-44-55b, T-44-58: the named tests exist and pass in `$SP/44-14-cm-1.txt` and gate (a).
- T-44-56, T-44-57: the added assertion and `$SP/44-14-handler-after.txt`; src diff exit 0.
- T-44-54b: append-only checks above; numstat `1 0` for the ledger.
- T-44-44e: sweep node passed after each test-file edit; the `with ... as monkeypatch` grep is `0`.
- T-44-55c and T-44-59 are `accept` rows; nothing in this plan rules on them.

## Deviations from Plan

No pre-registered figure differed, and no S15 trigger arose. Minor departures, none changing an
existing line:

1. HEAD at start was `cb0c2bcf57` rather than the `d89924c98a` that Task 1 step 1 names. The plan
   was written at `d89924c98a` and committed as `cb0c2bcf57`, so this is the expected HEAD (the
   dispatch named it).
2. `observed_verify_boundaries` also asserts `envelope["submission"] == "RUN_OPENED"`. That figure
   is pre-registered ("the envelope is `submission` `RUN_OPENED`") but the action list does not
   name it among the asserted fields.
3. Extra scratch outputs not named by the plan: `$SP/44-14-sweep-1.txt`, `$SP/44-14-sweep-2.txt`
   (the S9 sweep node runs), `$SP/44-14-append-block.py` and `$SP/44-14-build-candidate.py` (used to
   build the candidate file), and `$SP/44-14-SUMMARY-draft.md`. The P1 check's temporary stores
   used the prefix `44-14-p1c-` and were removed.
4. The harness's tool policy refused one `sleep 40; cat <file>` wait command (it requires an
   until-loop for waits). It was replaced by an until-loop. It was not a runtime denial of any
   repository operation.
5. `EXECUTOR-DISPATCH-TEMPLATE.md` rule 1 says the orchestrator commits a SUMMARY. This plan's Task 3
   and the dispatch prompt both direct the executor to commit it alone, by explicit path, and that
   was followed.

## Self-Check

Before this SUMMARY's commit:

- `git log` shows `70e65cac16` and `4b578f661d`;
- the five new crash-matrix tests and the one added ledger assertion are present in the tree;
- the scratch evidence files named above exist in `$SP`.

## Self-Check: PASSED
