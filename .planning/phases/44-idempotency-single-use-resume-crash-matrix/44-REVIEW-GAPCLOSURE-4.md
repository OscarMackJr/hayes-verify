---
phase: 44-idempotency-single-use-resume-crash-matrix
reviewed: 2026-10-29T16:07:27Z
depth: deep
scope: git diff 78cc3f3303 640f0b5046 -- tests (gap plan 44-16, commits 94100db86c and e737b21e81)
files_reviewed: 3
files_reviewed_list:
  - tests/test_run_service_crash_matrix.py
  - tests/suite_estimates.json
  - src/hayes_verify/run_service_entry.py
findings:
  critical: 1
  warning: 2
  info: 3
  total: 6
status: issues_found
---

# Phase 44: Gap-Closure Code Review 4 (plan 44-16)

**Reviewed:** 2026-10-29T16:07:27Z
**Depth:** deep
**Files Reviewed:** 3. The diff touches two files. `run_service_entry.py` is unchanged and was read
as the code under test.
**Status:** issues_found (1 Critical)

## Summary

I reviewed `git diff 78cc3f3303 640f0b5046 -- tests`:
- `tests/test_run_service_crash_matrix.py`: +1463/-0, one hunk, lines 3330-4790.
- `tests/suite_estimates.json`: only the crash-matrix entry changed, to `232 passed in 125.55s`.

The third commit in the range, `640f0b5046`, adds only `44-16-SUMMARY.md`.

I traced every new helper against these parts of `run_service_entry.py`:
- the 14 `globals()["_seal"](...)` sites (`:1019-1279`);
- `_finishable` (`:783`) and its single caller (`:1083`);
- `_verified_rebuild`'s caller (`:1098-1115`);
- RESUME's hand-off to `_run_opened` (`:1051`).

No other module in `src/hayes_verify` references `_seal`.

### Disposition of HR44-01..04

| Finding | Closed? | Basis |
|---|---|---|
| HR44-01 | **Yes** | The sited plant adds the caller's line, checked against an AST span, and for `resume` the frame-2 name. Under it, `resume_auth_consumed` reads `["terminal.json", "0004-BLOCKED.json"]` (`:3727`), and `test_each_sited_seal_plant_fires_at_its_own_call_site_only[spent]` observes the crosstalk input (`:3681`). Red-1 legs (ii) and (iii) reproduce. |
| HR44-02 | **Partly** | The binding half is fixed: `_rebindings_since` is an identity diff against a snapshot taken before the fault, not against the remover's own targets. Red-1 (v) and red-2 (x) reproduce. The tree half is a new tautology, and on `EXTRA_SEAL_TABLE` it erases evidence (**JR44-01**). The snapshot covers three modules only (JR44-04). |
| HR44-03 | **Yes** | `finish_blocked` and `finish_failed` are sources of their own. My independent plants A3 (a publish after `_finishable` over a non-SEALED record) and A4 (a dropped BLOCKED/FAILED final event) both fail at `test_every_extra_seal_write_boundary_has_two_rows:4525`. |
| HR44-04 | **Yes** | Sibling exclusivity among the ten 44-15 sources is asserted (`:3643`). The `finish` plant's firing at the two new FINISH_SEAL sources is pinned (`:4735`). Red-1 (i) reproduces. The "rows' problems read `[]`" half adds nothing (JR44-05). |

### R44-53 rows 83-104

**The required set is observed, not taken from the table.**
- `seal_matrix_problems` builds `required` from `observed` (`:2424-2429`).
- `observed` is compared with the literal `EXPECTED_EXTRA_SEAL_BOUNDARIES` (`:4525`).
- Every source has prefix 0, so every publish of the sealing invocation is in scope.

**Independent plants.** These used no 44-15/44-16 matcher, published through `store._publish_exclusive` resolved at call time, and ran against `test_every_extra_seal_write_boundary_has_two_rows`:

| Leg | Plant | Result |
|---|---|---|
| A1 | `verify_failed` branch body: publish when `_verified_rebuild` returns None | failed at `:4525` |
| A2 | RESUME branch body: publish before `_run_opened` | failed at `observed_seal_boundaries:2404` (the envelope changed) |
| A3 | FINISH_SEAL over a non-SEALED record | failed at `:4525` |
| A4 | FINISH_SEAL drops its BLOCKED/FAILED final event | failed at `:4525` |
| A5 | publish after every `_existing_run`/`_run_opened` FAILED or SEALED seal | failed at `:4525` |

None of these plants survived. **No missed publish was found.** The phantom controls plant through the real store seam, and the exclusivity tests show each plant fires in its own source only.

The call-site pin uses AST spans and pins no line number. It is blind, though, to any `_seal` call that is not spelled `globals()["_seal"](...)` inside a top-level `def` (**JR44-02**).

### The SC5 exception

**The exemption is tight.** The pure checks on `extra_seal_row_problems` (legs D1-D7) show:
- **D1, D4:** rows 84 and 86 read `[]` as they stand today.
- **D2, D6:** a second finding, or a different finding, surfaces both the observed string and `exempted problem not observed: ...`.
- **D3:** a ledger of 2 on row 84 is reported.
- **D5:** row 86 with its final event not last is reported.
- **D7:** row 83 carrying the R44-13 finding is reported.

**Row 86's exemption stays inside what R44-13 ruled:**
- exit 33 comes from the row column;
- `STORE_LOG_NOT_INTACT` and "writes nothing" come from `EXTRA_SEAL_NEXT[86] == ([], None, None, "STORE_LOG_NOT_INTACT")`;
- the single `TERMINAL_PACKAGE_PRESENCE_MISMATCH` finding is matched by exact string.

**One gap.** `test_sc5_is_not_met_for_rows_84_and_85_under_r44_56` claims the exemption "cannot quietly grow", but a third SC5 exemption, `EXTRA_ACQUIRING_ROWS`, sits outside every named constant, and no test pins it (**JR44-03**).

### The hidden second MonkeyPatch

**This does not weaken the checks.** Several tests call `monkeypatch.undo()` before their checked line, so a disarm made on the test's own MonkeyPatch is undone before that line runs:
- **E1:** `SC5_UNRULED_EXCEPTION_ROWS = ()` set on the test's own MonkeyPatch: row 84 returned.
- **E2:** the same disarm held on a second MonkeyPatch: row 84 failed at `:4652`.

A real regression is an edit to the source. `undo()` cannot revert a source edit, so holding the disarm outside the test is the faithful model of a regression, not a weaker one. Every held leg in the executor's scripts targets a constant or helper that a real edit would change in the same way.

### Re-run of the executor's RED scripts

I copied `44-16-red-1.py` and `44-16-red-2.py` to `jr44-red-1.py` and `jr44-red-2.py`, changing only the store prefix, and re-ran them. `diff` against `44-16-red-1.txt` and `44-16-red-2.txt` printed nothing for either file, so both outputs reproduce byte for byte.

### Hygiene

- `grep -c "with .* as monkeypatch"` prints `0`.
- `git diff 78cc3f3303 HEAD -- tests/test_run_service_crash_matrix.py | grep -c '^-[^-]'` prints `0`.
- `git diff --quiet 78cc3f3303 HEAD -- src schemas contracts pyproject.toml .gitignore` exits 0.
- `git diff --quiet HEAD -- src schemas contracts pyproject.toml .gitignore tests/test_run_service_crash_matrix.py tests/suite_estimates.json` exits 0.
- Porcelain reads 269: the 268 baseline plus this file.
- Every probe ended with:
  - `tracked files untouched: True`;
  - no binding differences in `entry`, `store`, `fixture_run` or `recovery`;
  - `scratch stores left: []`.
- Every rebinding went through `pytest.MonkeyPatch()`.

### Evidence

Scratchpad: `C:/Users/OMack/AppData/Local/Temp/claude/C--temp-standars-hayes-verify/c49a8fc8-d0e9-461d-baa2-5ca1b5761f07/scratchpad/`

| Script | Output | Legs |
|---|---|---|
| `jr44-probe.py` | `jr44-probe-DB.txt` | D, B |
| `jr44-probe.py` | `jr44-probe-ACE.txt` | A, C, E |
| `jr44-probe-f.py` | `jr44-probe-F.txt` | F1 and node timings |
| `jr44-red-1.py`, `jr44-red-2.py` | `jr44-red-1.txt`, `jr44-red-2.txt` | executor RED re-runs |

Every script prints `entry module: C:\temp\standars\hayes-verify\src\hayes_verify\run_service_entry.py` (T-1-28). I did not re-run gate (a) or the whole crash matrix.

## Critical Issues

### JR44-01: The restoring hook's tree check cannot fail, and on `EXTRA_SEAL_TABLE` the hook erases any write the sealing invocation makes to the case repository before anything can see it (CRITICAL)

**File:**
- `tests/test_run_service_crash_matrix.py:3598-3607` (`_unfault_restore_and_check`; the restore is at `:3603`, the check at `:3606`);
- `:4489-4490` (`EXTRA_SEAL_TABLE` uses `_snapshot_then` / `_unfault_restore_and_check`);
- `:3797-3802` (the second half of `test_only_the_criteria_writing_faults_leave_the_case_tree_changed`);
- `44-16-PLAN.md` T-44-69.

**Issue.**

1. **The check cannot fail.** `:3606`, `assert _case_tree_bytes(root) == FAULT_SNAPSHOT["tree"]`, runs straight after `_restore_case_tree()` (`:3603`) has written exactly those bytes back. Against the real restorer it cannot fail. It fails only when the restorer itself is stubbed, which is what red-1 leg (iv) does. HR44-02 found the same shape in `_unfault_and_check`, which asserted only what its own remover had just set.
2. **`:3801-3802` is the same tautology one level up.** It measures the tree after the same restoring hook has run.
3. **On `EXTRA_SEAL_TABLE` the restore hides evidence instead of undoing a fault.** None of the four new faults writes the case tree. `_install_extra_seal_fault` rebinds only `fixture_run.build_document`, for `verify_failed`. So on this table, every byte that `_restore_case_tree` puts back was written by the sealing invocation itself, that is, by src.
   - Before 44-16, a src write to the target repository during these seals would have reached the next invocation. Row 83's rebuild would, for example, see `_bound_files_unchanged` False.
   - Now the hook silently reverts the write. It then passes its own check and every row.

T-44-69's "each fault must be gone, on disk, before the next invocation" holds. But the mechanism cannot tell a fault's write from a run-service write, and the one assertion that touches the tree cannot fail.

**Evidence (leg F1, verbatim).** I wrapped `entry._verified_rebuild` in memory. The wrapper fires only in the sealing invocation, while `fixture_run.build_document is cm._raise_planted_uncoded_error`. It appends `b"\n"` to `docs/demo3/CRITERIA_RULING_RECORD.json` and creates `docs/demo3/STRAY-WRITE.txt` in the case repository, which stands in for a src regression. I also wrapped `cm._restore_case_tree` to record the difference it erases.
```
(F1) sealing-only repository write, row 83: returned (0.5s)
(F1)   tree differences the hook erased before its check: [['docs/demo3/CRITERIA_RULING_RECORD.json', 'docs/demo3/STRAY-WRITE.txt']]
(F1) sealing-only repository write, row 84: returned (0.3s)
(F1)   tree differences the hook erased before its check: [['docs/demo3/CRITERIA_RULING_RECORD.json', 'docs/demo3/STRAY-WRITE.txt']]
(F1) sealing-only repository write, row 85: returned (0.3s)
(F1) sealing-only repository write, row 86: returned (0.3s)
(F1) sealing-only repository write, extra completeness: returned (1.0s)
(F1)   tree differences the hook erased before its check: [['docs/demo3/CRITERIA_RULING_RECORD.json', 'docs/demo3/STRAY-WRITE.txt'], [], [], []]
```
In leg C2, the same writer fired in every invocation, not only in the sealing one. Row 83 then failed (`:4652`), because its next invocation saw the change. That confirms the restore is the only thing hiding the write in F1.

**Severity.** I rate this Critical under the stated rule ("a check that cannot fail"). Line `:3606` cannot fail against the real restorer, and F1 shows a real-shaped regression passing every new row. HR44-02 was rated Warning for the same shape in 44-15. The difference here is that the restore also removes evidence that the non-restoring hook would have let through.

**Fix (additive, test-only).**
- Measure before restoring, and compare with what the fault is entitled to change.
- Record the path in a new snapshot wrapper.
- Use the checked hook in new table copies. The existing hooks and tables stay as they are.

```python
FAULT_TREE_ENTITLEMENT: Final[dict[str, list[str]]] = {
    **FRESH_FAILED_TREE_CHANGES,
    "verify_failed": [], "resume": [], "finish_blocked": [], "finish_failed": [],
}

def _snapshot_path_then(install):
    snapshot = _snapshot_then(install)
    def fault(path, roots, monkeypatch):
        snapshot(path, roots, monkeypatch)
        FAULT_SNAPSHOT["path"] = path
    return fault

def _unfault_check_then_restore(monkeypatch):
    root = Path(FAULT_SNAPSHOT["repository_root"])
    now, before = _case_tree_bytes(root), FAULT_SNAPSHOT["tree"]
    changed = sorted(k for k in set(now) | set(before) if now.get(k) != before.get(k))
    assert changed == FAULT_TREE_ENTITLEMENT[FAULT_SNAPSHOT["path"]], changed
    _unfault_restore_and_check(monkeypatch)

EXTRA_SEAL_CHECKED_TABLE: Final[dict] = {
    **EXTRA_SEAL_TABLE,
    "fault": _snapshot_path_then(_install_extra_seal_fault),
    "unfault": _unfault_check_then_restore,
}
```

Then:
- Add `test_extra_seal_matrix_rows_with_the_tree_checked`, parametrized over `EXTRA_SEAL_ROWS`, driving `EXTRA_SEAL_CHECKED_TABLE`. The same hook can be applied to a `FRESH_FAILED_CHECKED_TABLE`.
- Give it a RED leg: the F1 writer must fail at the `changed == ...` line.

## Warnings

### JR44-02: The call-site pin sees only `globals()["_seal"](...)` inside top-level `def`s. A bare, aliased, `.get`-based or class-method seal call passes it (WARNING)

**File:**
- `tests/test_run_service_crash_matrix.py:3346-3378` (`_seal_call_sites`; the matcher is `:3356-3366`, and `tree.body` is filtered to `ast.FunctionDef` at `:3353-3355`);
- `:4674-4697` (`test_every_seal_call_site_is_pinned_and_named`);
- `44-16-PLAN.md` T-44-67, which cites this test as "the AST site map".

**Issue.** The docstring says "Every `_seal` call site of the entry module, found by AST, is pinned and has a named source". What is actually enforced is narrower: only `ast.Call` nodes whose `func` is the subscript `globals()["_seal"]`, inside a top-level `FunctionDef`, are counted.

A new seal call that is invisible to the pin may also be reached by no source. In that case, nothing shows that it lacks rows. The sited plants would still fire at such a call, because they rebind `entry._seal`, but no `SEAL_CALL_SITE_SOURCES` entry would demand a source for it.

**Evidence (leg B, verbatim).** `Path.read_text` was rebound in memory for the entry file only, returning the real source plus one appended definition:
```
(B0) control: a new top-level globals()['_seal'] call: AssertionError at test_every_seal_call_site_is_pinned_and_named:4678: assert set(SEAL_CALL_SITE_SOURCES) == {
(B1) a new bare _seal(...) call: returned
(B2) a new globals().get('_seal')(...) call: returned
(B3) a new globals()['_seal'] call inside a class method: returned
(B4) an alias bound once, then called: returned
```

**Fix (additive).** Add a test that counts every reference to `_seal` in the whole module, and asserts that the only ones are the definition and the 14 pinned subscripts:
```python
def test_the_seal_is_referenced_only_at_the_pinned_call_sites() -> None:
    tree = ast.parse(Path(entry.__file__).read_text(encoding="utf-8"))
    names = [n for n in ast.walk(tree) if isinstance(n, ast.Name) and n.id == "_seal"]
    attributes = [n for n in ast.walk(tree) if isinstance(n, ast.Attribute) and n.attr == "_seal"]
    strings = [n for n in ast.walk(tree) if isinstance(n, ast.Constant) and n.value == "_seal"]
    pinned = sum(len(found) for found in _seal_call_sites().values())
    assert names == [] and attributes == []
    assert len(strings) == pinned == 14
```
Then add a sweep of `src/hayes_verify/*.py` asserting no other module names `_seal`, and RED legs B1-B4 against it.

### JR44-03: `EXTRA_ACQUIRING_ROWS` is a third SC5 exemption. No ruling names it, no test pins it, and it removes problems by prefix (WARNING)

**File:**
- `tests/test_run_service_crash_matrix.py:4082-4084` (the constant);
- `:4502-4503` (`startswith("SC5 acq_next")` removal);
- `:4757-4790` (`test_sc5_is_not_met_for_rows_84_and_85_under_r44_56`, which pins only the R44-56 and R44-13 constants);
- `44-16-PLAN.md:152-153` ("Nothing else in the plan exempts a row");
- `44-16-PLAN.md` T-44-76 ("the SC5 exemption ... quietly grows (another row, or another SC5 check, exempted)").

**Issue.**
- Row 87 is exempted from the `SC5 acq_next` check by a constant outside R44-56 and R44-13.
- No test asserts `EXTRA_ACQUIRING_ROWS == (87,)`, nor the exact raw problem row 87 has before the exemption is applied.
- If the constant grows, and a row's acquisition column is edited to match, the SC5 failure disappears with no red test anywhere.

The behaviour it allows does match the original matrix's precedent: `row_problems` applies `SC5 acq_next` only from `FIRST_ROW_AFTER_LEDGER` (`:508`). Row 87 crashed before the ledger record, and `acq_total <= 1` is still enforced. So the substance is defensible. The defect is that T-44-76 and the SC5 test claim that no exemption other than the two named constants exists, and this one is neither named nor pinned.

**Evidence (legs D8-D11, verbatim).**
```
(D8) row 87 as today: []
(D10) EXTRA_ACQUIRING_ROWS grown to (87, 88), row 88 column edited to (1, 1), observed acq_next 1: []
(D11) EXTRA_ACQUIRING_ROWS grown, SC5 exception test: returned
(D11) EXTRA_ACQUIRING_ROWS grown, by-hand test: returned
```

**Fix (additive).** Add to a new test, or as a new test beside the SC5 test:
```python
assert EXTRA_ACQUIRING_ROWS == (87,)
driven = drive_seal_row(EXTRA_SEAL_TABLE, rows[87], tmp_path, monkeypatch); monkeypatch.undo()
raw = recovery_row_problems(rows[87], {**driven["observed"], "consumption_problems": []})
assert raw == ["SC5 acq_next: 1 acquisitions in recovery"], raw
```
In the plan's threat register, list it as the pre-ledger case (precedent `:508`), not as "nothing else exempts a row".

## Info

### JR44-04: The HR44-02 snapshot covers `entry`, `store` and `fixture_run` only. A leaked rebinding in any other module `entry` calls into passes (INFO)

**File:** `tests/test_run_service_crash_matrix.py:3539` (`SNAPSHOT_MODULES`), `:3562` (the bound-file check is captured from whatever `entry._bound_files_unchanged` is at fault time), `:3538` (`FAULT_SNAPSHOT` is a module-global that persists across tests).

**Issue.** `entry` also calls into `chain`, `lifecycle`, `recovery`, `request_contract` and `terminal` (`run_service_entry.py:149-155`). A fault that leaks a rebinding in one of them reaches the next invocation unseen.

The current faults touch only `fixture_run` and `store`, so nothing is wrong today. But the plan's T-44-69 phrase "in memory beyond the remover's own two targets" holds only for three modules.

**Evidence (leg C1, verbatim).** The fault was rebound in memory to the real one, plus a leaked, never-undone `recovery.missing_accept_states` wrapper:
```
(C1) fault leaks recovery.missing_accept_states, row 79 restored: returned
```

**Fix.** Add a new tuple: every `hayes_verify` module object bound in `vars(entry)`, plus `entry`. Use it in a new `_module_rebindings_all()` called from a new hook. Take `_bound_files_unchanged` from the module dict saved at import time (`REAL_BOUND = entry._bound_files_unchanged`), not from the live binding.

### JR44-05: In the sibling and sited exclusivity tests, the "rows' problems read `[]`" check is implied by the equality just before it. The earlier sited plants are never observed against the clean, recovery and VERIFY sources (INFO)

**File:** `tests/test_run_service_crash_matrix.py:3650-3654`, `:3687-3691`, `:3662-3695`.

**Issue.**
- In each sibling loop, `observed[sibling] == sibling_table["boundaries"][sibling]` has already been asserted. Given that, `seal_matrix_problems(..., sibling_observed) == []` only repeats 44-15's completeness test on literals. It cannot fail independently, so "its rows' problems read `[]`" (must_haves, HR44-04) adds no check.
- The four new sited plants are checked against the clean, recovery and VERIFY observations (`:4559-4571`). The ten earlier sited plants are not. Their 5-tuples make this harmless today.

**Fix.** Either drop the claim from the SUMMARY's wording, or replace it with something real: drive one row per sibling under the plant. Add a parametrized leg running `observed_boundaries`, `observed_recovery_boundaries` and `observed_verify_boundaries` under each earlier sited plant.

### JR44-06: About half of the 72 s runtime growth repeats work (INFO)

**File:** `tests/test_run_service_crash_matrix.py:3627-3727`, `:4541-4596`, `:4721-4754`, `:4757-4790`.

Single-node wall times from `jr44-probe-F.txt` (outside pytest, so relative weights only):

| Node | Time |
|---|---|
| `sibling[input]` | 4.7 s |
| `sited[input]` | 6.2 s |
| `gains[resume]` | 12.2 s |
| `earlier-vs-extra[input]` | 2.6 s |
| `finish-states` | 17.2 s |
| `sc5` | 2.2 s |
| one restored row | 0.7 s |

Work that adds no check:
- `test_the_spent_plant_key_..._does_not`'s sited half repeats `sited[spent]`'s crosstalk assertion.
- `test_sc5_is_not_met_...` re-drives rows 84-86, which `test_extra_seal_matrix_rows` already drives.
- `test_every_fresh_failed_..._over_a_restored_case_tree` repeats 44-15's completeness test, with only the hook changed.
- The sibling and sited tests each rebuild all ten starts per parameter (20 times). A module-scoped cache of built starts is not possible, because each run consumes its residue. A single parametrized test that installs both plants in turn on the same freshly built starts would halve the builds.

None of this is a correctness problem. Shard 6 is still about 1570 s under its 3600 s ceiling, by the SUMMARY's estimate.

---

_Reviewed: 2026-10-29T16:07:27Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
