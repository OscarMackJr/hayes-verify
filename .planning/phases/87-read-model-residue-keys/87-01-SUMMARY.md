---
phase: 87-read-model-residue-keys
plan: 01
subsystem: demo5-read-model
tags: [RCKEY-01, RCKEY-02, coded-refusal, read-model-residue, Q4]
requires: [85-02]
provides:
  - "src/hayes_verify/demo5_read_model.py: eleven fixed READ_RECORDS_UNREADABLE details in _records_shape_problem, presence only"
  - "tests/test_demo5_read_model.py: MISSING_KEY_PLANTS at 16 entries, MISSING_ACCOUNTING_ROW_KEYS and MISSING_PACKAGE_CONTROL_KEYS tables, three new _missing_key_plant branches"
affects: [88, 89, 90, 91]
tech-stack:
  added: []
  patterns:
    - "every-row presence check any(\"<key>\" not in row for row in ...) returning a literal fixed detail, ahead of _check_binding"
key-files:
  created:
    - .planning/phases/87-read-model-residue-keys/87-01-SUMMARY.md
  modified:
    - src/hayes_verify/demo5_read_model.py
    - tests/test_demo5_read_model.py
key-decisions:
  - "two new test tables MISSING_ACCOUNTING_ROW_KEYS and MISSING_PACKAGE_CONTROL_KEYS for the plant builder (agent pick (Q8), not a ruling)"
  - "no edit to either load-bearing leg; both iterate MISSING_KEY_PLANTS and so cover all 16 plants (agent pick (Q8), not a ruling)"
  - "tests/test_lint_line_length_regression.py added to the D87-08 verify set (agent pick (Q8), not a ruling)"
  - "the dangling walk scripts/suite_dangling_walk.py run after the set (agent pick (Q8), not a ruling)"
  - "the post run of tests/test_planning_record_frontmatter.py after the SUMMARY commit (agent pick (Q8), not a ruling)"
requirements-completed: [RCKEY-01, RCKEY-02]
duration: 20min
completed: 2026-12-16
---

# Phase 87 Plan 01: Coded refusals for the 11 read-model residue keys Summary

The demo5 read model now refuses a run record that lacks any of the 11 residue keys with
`READ_RECORDS_UNREADABLE` and a fixed literal detail. The keys are the terminal `reason_code`, `stopped_at`,
`cause_code` and `known_limitations`; an accounting row's `accounting_state`, `outcome`, `unresolved_condition` and
`reason_code`; a package control's `evaluator_output` and `cited_records`; and the package's `fixture_statement`.
Before the fix each escaped `_build` as an uncoded `KeyError`. All 11 plants were RED by their own AssertionError on
a test-only commit before the source was touched. The residue beyond the 11 is carried by name (§ Carried).

## Commits

| Task | Commit | Message |
|------|--------|---------|
| 1 (RED) | 40a64434e8 | test(87-01): eleven residue-key plants, RED (RCKEY-01; D87-03, D87-07) |
| 2 (fix) | fb4a0975d8 | fix(87-01): coded refusals for the 11 read-model residue keys (RCKEY-01; D87-01, D87-02, D87-03, D87-04) |
| SUMMARY | this commit | docs(87-01): summary |

BASE (HEAD at dispatch) = 1b86c5fd0e4d0969877186f2c8fd6e09ee8c8ae7 (`C:/temp/v80-p87/87-01-base.txt`). The plan
file's sha256 was confirmed as `0f7b3449b8af889c5888bdee8a56b76e484c71f5d0542884b14b11a827e14bc5` before Task 1.

## Decisions applied (verbatim from 87-CONTEXT.md)

- **D87-01:** The six row-level keys are required on **every row**:
  - accounting `accounting_state`, `outcome`, `unresolved_condition` and `reason_code`;
  - package-control `evaluator_output` and `cited_records`.

  Each uses the form `any("<key>" not in row for row in ...)`, the same as the existing `control_id` checks. Both
  writers always emit these keys on every row (`run_service_terminal.py:191,300-326`;
  `demo3_fixture_run.py:465-475`), so no record a writer produces is newly refused. A check is **not** limited to the
  rows or states where the key is read.
- **D87-02:** The checks test **presence only**. A present but wrong-typed value is out of scope; it is carried under
  D87-06.
- **D87-03:** The details follow the existing Phase 85 form. Each is a literal string with no value and no path
  (D85-08):
  - `the terminal record lacks reason_code`, `... lacks stopped_at`, `... lacks cause_code`,
    `... lacks known_limitations`
  - `an accounting row lacks accounting_state`, `... lacks outcome`, `... lacks unresolved_condition`,
    `... lacks reason_code`
  - `a package control lacks evaluator_output`, `a package control lacks cited_records`
  - `the package lacks fixture_statement`

  Each detail must be unique among the source's string constants (the test checks `_source_strings()`). The two
  `reason_code` details differ by their prefix.
- **D87-04:** The checks are **grouped by record**:
  - the terminal keys go after the `terminal_state` check;
  - the accounting keys go after the accounting-row `control_id` check;
  - the package-control keys go after the package-control `control_id` check;
  - `fixture_statement` goes with the package-side checks.

  Within each group the keys follow the RCKEY-01 list order. Every package-side check is guarded by
  `package is not None`. The precedence stays terminal, then accounting, then package, as it is today.
- **D87-05:** The residue beyond the 11 is listed by name, with file:line, in the plan SUMMARY under "Carried". The
  phase VERIFICATION checks that list one-to-one against `.planning/research/v8.0/RESEARCH.md` § 3. There is no
  separate carry file and no test that pins the residue. The § 3 list is:
  - the `evaluator_output` sub-keys `control_result`, `unresolved_condition`, `mismatch_detail`, `input_problem` and
    `applicability_source`;
  - a non-last event's `entered_state`;
  - a cited entry's `evidence_record_id` (`demo5_labels.py:278`);
  - `demo5_report.run_inputs` indexing a missing manifest or terminal (`demo5_report.py:609-610`).
- **D87-06:** The carried list also names one class that § 3 does not: a residue key that is **present but
  wrong-typed** still escapes uncoded (from D87-02). The VERIFICATION treats it as a disclosed addition to § 3, not a
  mismatch.
- **D87-07:** **One plan, with the RED task first**, as 85-02 did:
  - Task 1 extends `MISSING_KEY_PLANTS`, `EXPECTED_MISSING_KEY_DETAIL` (and `MISSING_TERMINAL_KEYS` or an equivalent
    table) and `_missing_key_plant` with the 11 plants. It runs them, records each of the 11 failing by its own
    `AssertionError`, and commits.
  - Task 2 adds the 11 checks and shows all of them green.

  RED-before-fix is a hard acceptance criterion with a check per plant. ImportError, a collection error, or an uncoded
  `KeyError` escaping the test do not count as RED. Record the RED evidence by hand, because the TDD gate cannot parse
  pytest.
- **D87-08:** The verify set is research's set as is:
  - `tests/test_demo5_read_model.py`
  - `tests/test_demo5_purity.py`
  - `tests/test_demo1a_profile_boundaries.py`
  - `tests/test_demo5_report*.py`
  - the two consumption-record sweeps over test code:
    `tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record` and
    `tests/test_v67_consumption_record.py::test_no_test_writes_the_real_v67_record`

  `tests/test_demo5_real_render.py::test_the_real_render_matches_the_pinned_sha256` stays out (D78-10), and the end
  suite (Phase 91) confirms it.

## The eleven fixed details (literal string constants in the read-model source)

Terminal group, after `the terminal record lacks terminal_state`:

- `"the terminal record lacks reason_code"`
- `"the terminal record lacks stopped_at"`
- `"the terminal record lacks cause_code"`
- `"the terminal record lacks known_limitations"`

Accounting group, after `an accounting row lacks control_id`, each an every-row `any(...)` check:

- `"an accounting row lacks accounting_state"`
- `"an accounting row lacks outcome"`
- `"an accounting row lacks unresolved_condition"`
- `"an accounting row lacks reason_code"`

Package group, after `a package control lacks control_id`, each guarded by `package is not None`:

- `"a package control lacks evaluator_output"` (every control, loop variable `c`)
- `"a package control lacks cited_records"` (every control, loop variable `c`)
- `"the package lacks fixture_statement"`

All 11 sit before the events check (`an event record is not an object`). No import, module-level constant or refusal
code was added; `_MANIFEST_KEYS` is unchanged; no type check (D87-02). Source numstat `22	0`.

## Pre-registered figures, checked

All matched; none was measured first.

| Figure | Pre-registered | Seen |
|---|---|---|
| `tests/test_demo5_read_model.py` collected at BASE | 63 | `63 tests collected` (`87-01-collect0.txt`) |
| read model collected after Task 1 | 74 | 74 (13 failed + 61 passed) |
| Task 1 RED run | exit `1`, `13 failed, 61 passed` | exit `1`, `13 failed, 61 passed in 5.73s` |
| read model + purity after Task 2 | `88 passed` | `88 passed in 8.45s` |
| source numstat | `22	0` | `22	0` |
| N0 (porcelain at dispatch) | 266 | 266 |

The `purity 14` and `read model + purity at BASE 77 passed` figures were not run separately at BASE (the plan's
action measures only the BASE collect count); they are consistent with the post-fix `88 passed` (74 + 14).

Code locators at BASE all matched: `_records_shape_problem` at `src/hayes_verify/demo5_read_model.py:178-218`, the
`terminal_state` check returning at `:202`, the accounting-row `control_id` check at `:204`, the package-control check
at `:206`, events at `:207`; in the test file `MISSING_KEY_PLANTS` `:1501`, `MISSING_TERMINAL_KEYS` `:1508`,
`EXPECTED_MISSING_KEY_DETAIL` `:1513`, `_missing_key_plant` `:1523`, the parametrised test `:1553`, the legs `:1576`
and `:1597`. The two new table names did not exist anywhere under `tests/` before insertion (grep count `0`).

## RED evidence (`C:/temp/v80-p87/87-01-red.txt`, exit `1`; copied in `87-01-red-evidence.txt`)

Summary line: `13 failed, 61 passed in 5.73s`. The forbidden-failure grep (raw `^E   KeyError`, ImportError,
ModuleNotFoundError, NameError, AttributeError, TypeError, collection error, `ERROR`, `DID NOT RAISE`) printed `0`.
`^FAILED ` count `13`; each leg's FAILED count `1`. Test-file numstat `55	0`; source untouched.

Per plant, the FAILED node id and its `E   AssertionError` line, verbatim:

```
FAILED tests/test_demo5_read_model.py::test_a_missing_run_record_key_refuses_with_a_code[terminal_no_reason_code]
E   AssertionError: ('terminal_no_reason_code', "KeyError('reason_code')")
FAILED tests/test_demo5_read_model.py::test_a_missing_run_record_key_refuses_with_a_code[terminal_no_stopped_at]
E   AssertionError: ('terminal_no_stopped_at', "KeyError('stopped_at')")
FAILED tests/test_demo5_read_model.py::test_a_missing_run_record_key_refuses_with_a_code[terminal_no_cause_code]
E   AssertionError: ('terminal_no_cause_code', "KeyError('cause_code')")
FAILED tests/test_demo5_read_model.py::test_a_missing_run_record_key_refuses_with_a_code[terminal_no_known_limitations]
E   AssertionError: ('terminal_no_known_limitations', "KeyError('known_limitations')")
FAILED tests/test_demo5_read_model.py::test_a_missing_run_record_key_refuses_with_a_code[accounting_row_no_accounting_state]
E   AssertionError: ('accounting_row_no_accounting_state', "KeyError('accounting_state')")
FAILED tests/test_demo5_read_model.py::test_a_missing_run_record_key_refuses_with_a_code[accounting_row_no_outcome]
E   AssertionError: ('accounting_row_no_outcome', "KeyError('outcome')")
FAILED tests/test_demo5_read_model.py::test_a_missing_run_record_key_refuses_with_a_code[accounting_row_no_unresolved_condition]
E   AssertionError: ('accounting_row_no_unresolved_condition', "KeyError('unresolved_condition')")
FAILED tests/test_demo5_read_model.py::test_a_missing_run_record_key_refuses_with_a_code[accounting_row_no_reason_code]
E   AssertionError: ('accounting_row_no_reason_code', "KeyError('reason_code')")
FAILED tests/test_demo5_read_model.py::test_a_missing_run_record_key_refuses_with_a_code[package_control_no_evaluator_output]
E   AssertionError: ('package_control_no_evaluator_output', "KeyError('evaluator_output')")
FAILED tests/test_demo5_read_model.py::test_a_missing_run_record_key_refuses_with_a_code[package_control_no_cited_records]
E   AssertionError: ('package_control_no_cited_records', "KeyError('cited_records')")
FAILED tests/test_demo5_read_model.py::test_a_missing_run_record_key_refuses_with_a_code[package_no_fixture_statement]
E   AssertionError: ('package_no_fixture_statement', "KeyError('fixture_statement')")
```

The two load-bearing legs:

```
FAILED tests/test_demo5_read_model.py::test_the_missing_key_refusals_are_load_bearing
E   AssertionError: ('terminal_no_reason_code', "KeyError('reason_code')")
FAILED tests/test_demo5_read_model.py::test_the_missing_key_details_are_load_bearing
E   assert False
```

The refusals leg failed at its restored assertion (`tests\test_demo5_read_model.py:1644`, `assert type(restored) is
read_model.ReadModelRefused`) on the first new plant, after that plant's disarmed `KeyError` assertion had passed. The
details leg failed at `assert all(detail in sources ...)` (`:1658`), because the new details were not yet source
constants. Both are assertion failures. The per-plant verify loop printed `<id> 1 1` for ten ids and
`terminal_no_reason_code 1 2` (its `E   AssertionError` line appears twice: once in its own test, once in the
refusals leg). The five pre-existing plants and every other test in the file still passed (61).

## GREEN and verify sets

- Green (`87-01-green.txt`, exit `0`): `tests/test_demo5_read_model.py tests/test_demo5_purity.py` -> `88 passed in 8.45s`.
- D87-08 set (`87-01-set.txt`, exit `0`): `tests/test_demo5_read_model.py tests/test_demo5_purity.py tests/test_demo1a_profile_boundaries.py tests/test_demo5_report.py tests/test_demo5_report_hygiene.py tests/test_demo5_report_trace.py` plus the two consumption-record sweep node ids and `tests/test_lint_line_length_regression.py` -> `168 passed in 68.80s (0:01:08)`. The output also carries five `RED <name> AssertionError` progress lines (`routing_population`, `untracked_population`, `reader_outcome_pin`, `reader_outcome_alias`, `reader_import`) printed by the existing mutation legs in `tests/test_demo1a_profile_boundaries.py`; they are expected and not failures.
- Real-render pin grep in the set output: `0` (not run, D78-10).
- Walk (`87-01-walk.txt`): `DANGLING 0`.
- ruff on the two edited files: `All checks passed!`.
- Added import/constant grep `0`; removed-assert grep `0`; each of the 11 details `1 1`; package-guard grep `3`;
  `ORDER True`.
- Interpreter: `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`.
- Porcelain after each commit: `266` (N0 `266`).

## Deviations from Plan

None - plan executed exactly as written. The `terminal_no_reason_code 1 2` loop line is within the criterion (N at
least 1), not a deviation.

## Known Stubs

None.

## Carried

RCKEY-02; D87-05, D87-06. These sites still raise an uncoded `KeyError` (or, for the last row, another uncoded
exception) when the named key is missing. They are **carried, not fixed**, under ruling Q4, which admits only the 11
keys above. No test pins them (D87-05). One row per item of `.planning/research/v8.0/RESEARCH.md` § 3, one-to-one,
each cited at its current line at the fix commit fb4a0975d8 (read-model lines after the insertion point moved by 22;
the § 3 line is given in parentheses).

| # | Residue site | Current file:line | § 3 cite |
|---|---|---|---|
| 1 | `evaluator_output` sub-key `control_result` | `demo5_read_model.py:366`, `demo5_read_model.py:378` | (§ 3: :344, :356) |
| 2 | `evaluator_output` sub-key `unresolved_condition` | `demo5_read_model.py:326`, `demo5_read_model.py:459` | (§ 3: :304, :437) |
| 3 | `evaluator_output` sub-key `mismatch_detail` | `demo5_read_model.py:460` | (§ 3: :438) |
| 4 | `evaluator_output` sub-key `input_problem` | `demo5_read_model.py:448` | (§ 3: :426) |
| 5 | `evaluator_output` sub-key `applicability_source` | `demo5_read_model.py:449` | (§ 3: :427) |
| 6 | a non-last event's `entered_state` (only the last event uses `.get`, `demo5_read_model.py:307`, § 3: :285) | `demo5_read_model.py:561` | (§ 3: :539) |
| 7 | a cited entry's `evidence_record_id` in `_cited_ids` | `demo5_labels.py:278` (re-read, unchanged) | (§ 3: :278) |
| 8 | `demo5_report.run_inputs` indexing a missing manifest or terminal (`records[prefix + _MANIFEST]`, `records[prefix + _TERMINAL]`; research assumption A1) | `demo5_report.py:609-610` (re-read, unchanged) | (§ 3: :609-610) |
| 9 | **disclosed addition to § 3 (D87-06):** a present but wrong-typed value of any of the 11 keys still escapes uncoded, because the checks test presence only (D87-02) | the 11 checks in `demo5_read_model.py` `_records_shape_problem` | not in § 3 |

## Self-Check: PASSED

- Commits 40a64434e8 and fb4a0975d8 exist on the branch; each `git show --name-status` printed exactly one path
  (`M	tests/test_demo5_read_model.py`, `M	src/hayes_verify/demo5_read_model.py`), and porcelain stayed `266` after
  each commit.
- The edited files exist; the evidence files are in `C:/temp/v80-p87/87-01-*`.
