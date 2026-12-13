---
phase: 85-suite-precheck-code-fixes
plan: 02
subsystem: demo5-read-model
tags: [CDFIX-02, AUD71-6, CR83-IN-01, coded-refusal, recursion-guard, shard-1]
requires: [85-01]
provides:
  - "src/hayes_verify/demo5_read_model.py: five fixed READ_RECORDS_UNREADABLE details in _records_shape_problem; _parse_consumption catches (ValueError, RecursionError)"
  - "tests/test_demo5_read_model.py: MISSING_KEY_PLANTS parametrised test, deep-consumption case-b test, two in-memory load-bearing tests"
affects: [86]
tech-stack:
  added: []
  patterns:
    - "missing-key check as a literal fixed detail in the shape check, ahead of _check_binding"
    - "non-raising _outcome helper for a test whose fixed outcome is a result, not an exception"
key-files:
  created:
    - .planning/phases/85-suite-precheck-code-fixes/85-02-SUMMARY.md
  modified:
    - src/hayes_verify/demo5_read_model.py
    - tests/test_demo5_read_model.py
key-decisions:
  - "the five detail strings as worded below (agent pick, not a ruling)"
  - "the package-control check sits after the three terminal checks and the accounting-row check (agent pick, not a ruling)"
requirements-completed: [CDFIX-02]
duration: 25min
completed: 2026-12-12
---

# Phase 85 Plan 02: Coded refusals for missing run-record keys and a case-b deep consumption record Summary

The demo5 read model now refuses a terminal missing `manifest_sha256`, `package_sha256` or `terminal_state`, an
accounting row missing `control_id`, and (SEALED run) a package control missing `control_id` with
`READ_RECORDS_UNREADABLE` and a fixed detail. Before the fix each escaped as an uncoded `KeyError`. A consumption
record nested past the recursion limit now gives the case-b outcome, the same as non-JSON bytes. Before the fix it
escaped as an uncoded `RecursionError`. All six plants were RED by their own AssertionError before the fix.

## Commits

| Task | Commit | Message |
|------|--------|---------|
| 1 (RED) | e82dd68e32 | test(85-02): missing-key and deep-consumption plants, RED (CDFIX-02; D85-10) |
| 2 (fix + disarm legs) | e50e3cd215 | fix(85-02): coded refusals for missing run-record keys, deep consumption is case b (CDFIX-02; D85-08, D85-09, D85-10) |
| SUMMARY | this commit | docs(85-02): summary |

BASE (HEAD at dispatch) = 45da4fca7233b83ec120056bea3dcd1cb8357847 (`C:/temp/v72-p85/85-02-base.txt`).

## Decisions applied (verbatim)

- **D85-08. Reuse `READ_RECORDS_UNREADABLE`.** The missing-key checks extend `_records_shape_problem`, and each
  missing key gets its own fixed detail with no path in the message (CR81/GI-01 pattern). No new refusal code enters
  the vocabulary.
- **D85-09. Deep nesting in the consumption record is treated like non-JSON bytes.** `_parse_consumption` catches
  `(ValueError, RecursionError)` and passes the bytes on, so deep nesting gives the same "case b" outcome as
  unreadable bytes. This mirrors `_loads` (CR81-WR-01).
- **D85-10. Five plants, in memory.** The plants are `manifest_sha256`, `package_sha256`, `terminal_state`,
  `control_id` and deep nesting. `control_id` has two legs, the accounting row and the package row, in one
  parametrised test. All are built from the existing fixture builders in memory, and each is RED first by its own
  assertion, never by ImportError or KeyError collection. `tests/test_demo5_purity.py` stays green.

## The five fixed details (literal string constants in the read-model source)

- `"the terminal record lacks manifest_sha256"`
- `"the terminal record lacks package_sha256"`
- `"the terminal record lacks terminal_state"`
- `"an accounting row lacks control_id"`
- `"a package control lacks control_id"` (only when `package is not None`)

They come straight after the existing terminal block in `_records_shape_problem`, so the shape check rejects these
records before `_check_binding` reads the keys. No import, constant or refusal code was added. The src-diff grep for
added `import`/`from`/constant lines printed `0`.

## Pre-registered figures, checked

All matched. `tests/test_demo5_read_model.py` collected 54 before the change (shard-1, `tests/suite_shards.json`).
The source shape matched exactly: `_records_shape_problem` :178-208 with its terminal block at :191-196,
`_parse_consumption` :225-232, and `_loads` :163-171 catching `(ValueError, RecursionError)`. The helper lines
matched: `_code_of` :222, `_raised_by` :1179, `UNREADABLE_PREFIX` :1431, `_source_strings` :1434,
`test_the_unreadable_rules_are_load_bearing` :1494 and `test_a_deeply_nested_run_record_is_refused_unreadable` :1656.
`test_malformed_inputs_refuse_with_a_code` has its `@pytest.mark.parametrize` decorator at :1481 and its `def` at
:1482. RESEARCH cites the same span as `:1481-1491`, so this was read as a match.

## RED evidence (`C:/temp/v72-p85/85-02-red.txt`, exit `1`)

Summary line: `6 failed, 54 deselected in 14.76s`. The raw-exception/collection grep printed `0`. The `E` lines,
verbatim:

```
E   AssertionError: ('terminal_no_manifest_sha256', "KeyError('manifest_sha256')")
E   AssertionError: ('terminal_no_package_sha256', "KeyError('package_sha256')")
E   AssertionError: ('terminal_no_terminal_state', "KeyError('terminal_state')")
E   AssertionError: ('accounting_row_no_control_id', "KeyError('control_id')")
E   AssertionError: ('package_control_no_control_id', "KeyError('control_id')")
E   AssertionError: RecursionError
```

```
FAILED tests/test_demo5_read_model.py::test_a_missing_run_record_key_refuses_with_a_code[terminal_no_manifest_sha256]
FAILED tests/test_demo5_read_model.py::test_a_missing_run_record_key_refuses_with_a_code[terminal_no_package_sha256]
FAILED tests/test_demo5_read_model.py::test_a_missing_run_record_key_refuses_with_a_code[terminal_no_terminal_state]
FAILED tests/test_demo5_read_model.py::test_a_missing_run_record_key_refuses_with_a_code[accounting_row_no_control_id]
FAILED tests/test_demo5_read_model.py::test_a_missing_run_record_key_refuses_with_a_code[package_control_no_control_id]
FAILED tests/test_demo5_read_model.py::test_a_deeply_nested_consumption_record_gives_case_b
```

## GREEN and verify sets

- Green (`85-02-green.txt`, exit `0`): `tests/test_demo5_read_model.py tests/test_demo5_purity.py
  tests/test_demo1a_profile_boundaries.py` -> `106 passed in 14.05s`. The read-model file collects 62
  (54 + 5 + 1 + 2). The output also carries the `RED reader_* AssertionError` progress lines that the existing
  mutation legs in `tests/test_demo1a_profile_boundaries.py` print. They are expected and not failures.
- Light (`85-02-light.txt`, exit `0`): `22 passed in 45.28s`.
- Walk (`85-02-walk.txt`): `DANGLING 0`.
- ruff on the two edited files: `All checks passed!`.
- Removed-assert count `0`. The `except (ValueError, RecursionError):` count is `2` (`_loads`, `_parse_consumption`).
- Interpreter: `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`.
- The real-render pin test was not run (D78-10).

## Load-bearing legs (in memory, `monkeypatch` as a parameter only)

- `test_the_missing_key_refusals_are_load_bearing`: with `_records_shape_problem` swapped for a no-op, each of the five
  plants raises `KeyError`. After `monkeypatch.undo()` each one refuses `READ_RECORDS_UNREADABLE`.
- `test_the_deep_consumption_guard_is_load_bearing`: with `_parse_consumption` swapped for the ValueError-only form,
  deep nesting gives `RecursionError`. After undo the outcome is the case-b results, equal to the `b"not json"`
  reference label.

## Residue (not in scope; Phase 86 must not claim the read model is fully shape-checked)

These keys still raise an uncoded `KeyError` when missing: `terminal["reason_code"]`, `["stopped_at"]`,
`["cause_code"]` and `["known_limitations"]`; an accounting row's `accounting_state`, `outcome`,
`unresolved_condition` and `reason_code`; a package control's `evaluator_output` and `cited_records`; and
`package["fixture_statement"]` (85-RESEARCH § CDFIX-02, "Other uncoded KeyErrors that remain"). CDFIX-02 names only
the keys fixed here.

## Deviations from Plan

1. **Verify-grep suffix mismatch (known host behaviour, not a STOP).** The Task 1 grep for
   `^FAILED ... - (AssertionError|assert)` printed `0`, because pytest's short-summary `FAILED <node>` lines carry no
   ` - AssertionError` suffix on this host (85-01 saw the same). The evidence that the RED is by assertion is the six
   `E   AssertionError` lines above (`grep -c "^E   AssertionError"` = `6`), together with the forbidden-error grep
   printing `0` and the summary `6 failed`.
2. **Test-file helpers.** The plan did not name `MISSING_TERMINAL_KEYS`, `DEEP_CONSUMPTION` or a local `_outcome`
   helper (a copy of the `_outcome` pattern in `tests/test_demo5_real_render_driver.py:99`). They were added to the
   test file so the plants and both deep-nesting tests share one definition. Nothing was added to the src module.
3. **Process-check observation.** One process check before the first collect-only run printed `1`. An immediate
   re-check printed `0` with no venv Python listed, and every check before a pytest run printed `0`.

`ruff format --check` on the test file reports a reformat at :943. That code predates this plan and was not touched.
The format check is not in the lint contract.

## Known Stubs

None.

## Self-Check: PASSED

- Commits e82dd68e32 and e50e3cd215 exist on the branch. Each `git show --name-status` matched the plan, and
  porcelain stayed `266` after each commit.
- The edited files exist, and the evidence files are in `C:/temp/v72-p85/85-02-*`.
