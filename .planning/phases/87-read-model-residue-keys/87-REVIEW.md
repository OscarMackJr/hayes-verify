---
phase: 87-read-model-residue-keys
reviewed: 2026-12-16T15:59:29Z
depth: standard
files_reviewed: 2
files_reviewed_list:
  - src/hayes_verify/demo5_read_model.py
  - tests/test_demo5_read_model.py
findings:
  critical: 0
  warning: 1
  info: 4
  total: 5
status: issues_found
---

# Phase 87: Code Review Report

**Reviewed:** 2026-12-16T15:59:29Z
**Depth:** standard
**Files Reviewed:** 2
**Status:** issues_found

## Summary

Scope: the phase diff `1b86c5fd0e..HEAD`, which adds 22 lines to `_records_shape_problem` and 55 lines to the test file.

The 11 presence checks are correct. Each guard runs after the type checks it depends on:
- `terminal` is a dict, and `control_accounting` and `package["controls"]` are lists of dicts, so `in` cannot raise.
- Every package-side check is guarded by `package is not None`.
- The order matches D87-04: terminal, then accounting, then package, all before the events check.
- Each detail is a unique literal with no value and no path (D87-03). The two `reason_code` details differ by prefix.
- No import or module constant was added (purity pins are safe).

Writer compatibility, checked read-only:
- `run_service_terminal.py:180-191,300-326` and `demo3_fixture_run.py:459-475` emit all 11 keys on every row.
- The sealed v6.7 store records at `C:/temp/v67-run/store/runs/SVC-51a5…/` were also checked: terminal, 21 accounting rows, 21 package controls and `fixture_statement` all carry every key.
- So the pinned real render (excluded from the verify set by D78-10) should not change under these checks.

The Carried section of 87-01-SUMMARY.md matches the code at HEAD: lines 307, 326, 366, 378, 448, 449, 459, 460 and 561 all hold the named reads.

The one substantive defect is a test gap. No test enforces D87-01's every-row strictness, so a regression to a row-0-only check would pass the whole suite.

## Narrative Findings (AI reviewer)

## Warnings

### WR-01: D87-01 "required on every row" is not enforced by any test; a row-0-only mutant survives

**File:** `tests/test_demo5_read_model.py:1568-1579` (plants); `src/hayes_verify/demo5_read_model.py:213-226` (checks)
**Issue:** Every row-level plant deletes the key from index `[0]` only:
- `del planted["control_accounting"][0][...]`
- `del planted_package["controls"][0][...]`

The plan (87-01-PLAN.md:167) argues "row 0 / control 0 only is enough because the fix is every-row (D87-01)". That reasoning is circular: it assumes the property the tests should prove.

Concretely, the mutant below passes `test_a_missing_run_record_key_refuses_with_a_code`, `test_the_missing_key_refusals_are_load_bearing` and `test_the_missing_key_details_are_load_bearing` for all six row-level keys:

```python
if "accounting_state" not in terminal["control_accounting"][0]:
```

The same is true of `any(... for row in terminal["control_accounting"][:1])`, or of an `if ...: break` short-circuit. Any of these would bring back the uncoded `KeyError` for a malformed later row. The two pre-existing `control_id` row checks have the same gap.

D87-01 is a locked decision. Under the CLAUDE.md rule that a property needs a named enforcing test, it currently has none.

**Fix:** Add a last-row variant of each row-level plant, or parametrize the index, so that a check limited to row 0 fails. For example:

```python
MISSING_ROW_INDEXES: Final[tuple[int, ...]] = (0, -1)

@pytest.mark.parametrize("index", MISSING_ROW_INDEXES)
@pytest.mark.parametrize("plant", (*MISSING_ACCOUNTING_ROW_KEYS, *MISSING_PACKAGE_CONTROL_KEYS,
                                   "accounting_row_no_control_id", "package_control_no_control_id"))
def test_a_missing_row_key_refuses_on_any_row(plain, plant, index): ...
```

Have `_missing_key_plant` accept the index, and assert that `plain` has more than one row and control, so that `-1` is not `0`.

## Info

### IN-01: Stale docstring and section header after the scope widened

**File:** `tests/test_demo5_read_model.py:1561` (and the section comment at `:1494-1499`)
**Issue:** `_missing_key_plant` still says "one key the binding check reads removed". Most of the 11 new keys are not read by the binding check. They are read in stage 3 (run section) and stage 5 (rows) of `build_results`, and `cited_records` is read in labels.
**Fix:** Reword the docstring to "one run-record key the read model reads removed", and add a Phase 87 line to the section header.

### IN-02: The plant builder is now half table-driven, half branch-driven

**File:** `tests/test_demo5_read_model.py:1568-1597`
**Issue:** The new tables `MISSING_ACCOUNTING_ROW_KEYS` and `MISSING_PACKAGE_CONTROL_KEYS` duplicate the logic of the older `accounting_row_no_control_id` and `package_control_no_control_id` branches, which stay as separate hand-written branches. The result is four near-identical deep-copy/delete/assert blocks.
**Fix:** Fold the two `control_id` plants into the new tables (`"accounting_row_no_control_id": "control_id"`, `"package_control_no_control_id": "control_id"`) and delete the two trailing branches. Keep the final `assert` as a guard against unknown plant ids.

### IN-03: New checks move a tampered-and-keyless record from NOT_BOUND to UNREADABLE

**File:** `src/hayes_verify/demo5_read_model.py:203-228` (with `:525-534`)
**Issue:** `_records_shape_problem` runs before `_check_binding`. Before this phase, a package lacking `fixture_statement` (or a control lacking `cited_records`) whose bytes no longer match `terminal.package_sha256` was refused `READ_RECORDS_NOT_BOUND` at stage 2. It is now refused `READ_RECORDS_UNREADABLE`.

This is the same precedence that Phase 85 established for its five keys, so it is consistent. But it widens the class of tampered inputs that are reported as "unreadable" rather than "not bound". No test or decision record names the shift (T-87-06 covers only existing malformed-record tests).
**Fix:** No code change required. Record the precedence consequence in the phase record, or have a later phase pin with a test that a key-missing and unbound package gets the intended code.

### IN-04: Short variable name `c` breaks local naming consistency

**File:** `src/hayes_verify/demo5_read_model.py:223,225`
**Issue:** The neighbouring line 221 uses `control`, but the two new package-control checks use `c`, presumably to fit the line length.
**Fix:** Optional. Use `control` and wrap the condition, matching line 221.

---

_Reviewed: 2026-12-16T15:59:29Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
