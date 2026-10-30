---
phase: 44-idempotency-single-use-resume-crash-matrix
reviewed: 2026-10-29T23:40:00Z
depth: deep
scope: git diff 9e544c0db8 5b8129b822 -- tests (gap plan 44-19, commits eba96ec105 A, fca00948ae B, 576895ea3d C, 5b8129b822 D)
files_reviewed: 2
files_reviewed_list:
  - tests/test_run_service_crash_matrix.py
  - tests/suite_estimates.json
findings:
  critical: 0
  warning: 3
  info: 5
  total: 8
status: issues_found
---

# Phase 44: Gap-Closure Code Review 7 (plan 44-19)

**Reviewed:** 2026-10-29
**Depth:** deep
**Files reviewed:** 2. The src modules are unchanged. I read them as the code under test.
**Status:** issues_found (0 Critical, 3 Warning, 5 Info)

## Summary

**Scope.** I reviewed `git diff 9e544c0db8 5b8129b822 -- tests`:
- `tests/test_run_service_crash_matrix.py`: +1252/-8.
- `tests/suite_estimates.json`: only the crash-matrix entry changed, to `542 passed in 217.24s`.

I also reviewed `44-19-PLAN.md` (the threat register in its last `<threat_model>` block), `44-19-SUMMARY.md`,
`44-REVIEW-GAPCLOSURE-6.md`, R44-68..R44-74, and the executor's scratch evidence (`redharness4419.py`,
`44-19-red-1..4.py/.txt`, `44-19-clean-checkout.py`).

**I found no Critical.**
- No probe found a publish or write that the suite as a whole misses when nothing is leaked.
- The new controls are not tautologies as committed. In particular:
  - the phantom control observes the driver's list and is not compared with itself (red-3 B2 blinds the driver and it fails);
  - the window check runs on mutated ASTs.

**What remains.** Three ruled claims are wider than what their tests enforce:
- **MR44-01 (LR44-03 not fully closed).** A constant-keyed `globals()["_PINNED_CHECKS"] = ...` store rebinds a check
  table to `_seal` and passes every static test. T-44-97 names "a rebinding of one of its tables" as mitigated.
- **MR44-02 (LR44-02 not fully closed).** `getattr(sys, "modules")["built" + "ins"]` reaches the builtins module and
  then `_seal` past both the 44-18 and the 44-19 rules. This is the `sys.modules`/`"builtins"` class that T-44-96
  names. Further callables (`pkgutil.resolve_name`, `pydoc.locate`, `inspect.getmembers_static`) also reach `_seal`
  from entry or from another tracked module.
- **MR44-03 (LR44-04 V2's sibling).** The read-path pins cover how the tree reader *reads*. They do not cover how it
  *enumerates*. A leaked `os.scandir` or `WindowsPath.rglob` filter hides a stray file from the pristine line, the
  next-tree line and every post-undo line. T-44-100's residual excludes only internals "below open and stat".

### Disposition of LR44-01..07

| Item | Closed? | Basis |
|---|---|---|
| LR44-01 | **Yes, for its stated defect** | `_tracked_src_python_files` cannot pass vacuously: `check=True` (a non-zero exit raises), a missing `git` raises `FileNotFoundError`, and an empty listing fails `assert entry_path in resolved` or 44-18's `siblings <= set(scanned)`. Commit D is exactly R44-72's edit. The executor's clean-checkout script reads 81 files with 0 untracked, `git diff --quiet HEAD` passes over them, and `ls-files` equals `ls-tree` (82 = 82). Residue: see MR44-04 and MR44-05. |
| LR44-02 | **Partly** | L2-L5, L8 and L9 now fail (red-1). Every leg of M2-M6 below passes both rules (**MR44-02**). |
| LR44-03 | **Partly** | L1, L1b and L1c fail (red-1). M1, a constant-keyed `globals()` store, passes (**MR44-01**). |
| LR44-04 | **Yes for V1a, V2 and V3** | Red-2 V1a, V2 and V3, and red-3 P-open, P-stat and C1 each fail at the named line. The enumeration path is open (**MR44-03**). Leaks through the test's own `monkeypatch` are disclosed. |
| LR44-05 | **Yes** | The `published == []` lines are restored for rows 22, 34 and 40, and red-3 Q fails on them. The hand-written tables fail on the phantom for rows 1, 2, 10, 21, 25, 26, 35 and 36 (red-3 P). The committed control is not a tautology (B2). See MR44-07 and MR44-08 for weaknesses. |
| LR44-06 | **Yes** | `_window_copy_problems` pins placement: one `before_next`, then exactly the window statements up to the last `_run`, and `WINDOW_CLOSE` right after it. The committed negative control mutates real ASTs (a moved window, a changed constant). Red-1 W1 and W2 reproduce. |
| LR44-07 | **Yes** | `PATH_CLASS`, `PATH_CLASS_AT_IMPORT` and `test_the_path_class_pins_follow_the_platform` are in place. Commit D's line is platform-aware but weaker than the line it replaced (**MR44-06**). |

### Commit D (R44-72, R44-74)

`git diff 576895ea3d 5b8129b822` has 3 hunks:
- the flavour line (1 removed, 1 added);
- the `evaluator_registry.py` tuple (6 removed);
- the `rglob` loop (1 removed, 1 added).

That is 8 removed and 2 added, and nothing else changed.
- `git diff 9e544c0db8 576895ea3d -- tests/test_run_service_crash_matrix.py | grep -c '^-[^-]'` prints `0`, so A-C
  are additive.
- The executor's disclosure is accurate: the `2 8` figure holds against commit C, not against P. Against P the
  total is `1252 8`.

On Windows the new line `type(Path()) is _platform_path_class()` still means something, but less than before (MR44-06).

### Executor deviations (brief item 4)

- **The edit-script assertion relaxation was correct.** The second `rglob("*.py")` loop is 44-17's
  `test_no_other_src_module_refers_to_the_seal` (`:5172`), which R44-72 did not permit editing.
- **That sweep is a residual of LR44-01's "trips on Wave 2D work" half.** It cannot fail a clean checkout, because it
  pins no site. I record it as Info and an open question (MR44-04).

### RED-script sampling (brief item 5)

`redharness4419.py` puts every disarm on a second `MonkeyPatch` (`held`) that the test never sees. It undoes `mp`,
then `held`, only after the outcome is recorded, so the test's own `monkeypatch.undo()` cannot cancel a disarm.

What I checked:
- **Red-2 and red-3 leaks.** The P-class, P-code, P-open, P-stat and C1 leaks are direct assignments, recorded first
  on `held`. They therefore survive the test's undo and are caught by the post-undo lines, which is the property
  under test.
- **Red-1 T2 and red-4 E1.** These print `fired []`. That is correct: they show the untracked file is never read.
- **Red-1 L1c.** It uses `global _PINNED_CHECKS` (a `Name` store). It does not exercise the subscript-store spelling
  (MR44-01).
- **No leg is cancelled by an undo.**
- **One gap: the controls ran legs only against tests, never against the whole file.** That is acceptable here,
  because gate (a) shows `1188 passed`.

---

## Warnings

### MR44-01: A constant-keyed `globals()` store rebinds a `_first_refusal` check table to `_seal` and passes every static test (WARNING)

**File:**
- `tests/test_run_service_crash_matrix.py:6710-6738`: the table checks count only `ast.Name` stores;
- `:5988`: 44-18's rule exempts every constant-keyed `globals()` call, store as well as load;
- `44-19-PLAN.md` T-44-97 ("a rebinding of one of its tables").

**Issue.**
- These lines, added to entry inside any function that runs before `main`'s `_first_refusal(_PINNED_CHECKS, data)`,
  make that existing, pinned call dispatch to `_seal`:

  ```python
  def _mr44_rebind() -> None:
      globals()['_PINNED_CHECKS'] = (('X', '_se' + 'al'),)
  ```
- Why the tests pass:
  - The call text is unchanged, so `FIRST_REFUSAL_CALLS` still matches.
  - The table store is a `Subscript`, not a `Name`, so `len(stores) == 1` still holds.
  - The `vars(entry)[name]` live check runs at test time, so it sees the import-time table.
  - 44-18's rule skips `globals()` when it is subscripted by a string literal.
  - `_builtins_reach` matches `globals` only as an attribute.
- Red-1 L1c covered only the `global _PINNED_CHECKS` spelling.

**Evidence (`mr44-probe-a.txt`, verbatim).**
```
M1 rebound table predicate resolves to entry seal: True
LEG M1 constant-keyed globals() store rebinding _PINNED_CHECKS vs 44-17 pin: returned; fired ['read'] (0.0s)
LEG M1 constant-keyed globals() store rebinding _PINNED_CHECKS vs 44-17 call sites: returned; fired ['read'] (0.0s)
LEG M1 constant-keyed globals() store rebinding _PINNED_CHECKS vs 44-18 entry allowlist: returned; fired ['read'] (0.0s)
LEG M1 constant-keyed globals() store rebinding _PINNED_CHECKS vs 44-19 builtins entry: returned; fired ['read'] (0.0s)
LEG M1 constant-keyed globals() store rebinding _PINNED_CHECKS vs 44-19 first_refusal: returned; fired ['read'] (0.0s)
```

**Fix (additive).** Add a test that fails on a write to the entry module's namespace other than an ordinary
module-level binding:

```python
def test_the_entry_module_never_stores_through_its_namespace() -> None:
    tree = ast.parse(Path(entry.__file__).read_text(encoding="utf-8"))
    stores = [
        ast.unparse(node)
        for node in ast.walk(tree)
        if isinstance(node, ast.Subscript)
        and isinstance(node.ctx, (ast.Store, ast.Del))
        and isinstance(node.value, ast.Call)
        and isinstance(node.value.func, ast.Name)
        and node.value.func.id == "globals"
    ]
    assert stores == []
```

Also make the four table checks count `globals()[<name>]` stores and `global <name>` declarations. Add M1 as a RED
leg, and correct T-44-97 in the record.

### MR44-02: `getattr(sys, "modules")` with a concatenated key reaches the builtins past both rules; further callables reach `_seal` from entry and from another tracked module (WARNING)

**File:**
- `tests/test_run_service_crash_matrix.py:6586-6600`: `.modules` is matched only as an attribute, and strings only
  by exact equality;
- `:5810-5818`: `getattr` with a literal name is exempt;
- `:5836`: `NAMESPACE_NAMES` holds `getmembers` but not `getmembers_static`;
- `44-19-PLAN.md` T-44-96; `44-19-SUMMARY.md` (the "T-44-88 correction of record").

**Issue.**
- The record now says the rules cover the builtins reached by `sys.modules` or a `"builtins"` string.
- **M6** reaches both without matching anything:
  - `getattr(sys, 'modules')` is a `getattr` with a literal name, which no rule flags. There is no `.modules`
    attribute.
  - `['built' + 'ins']` is a `BinOp` of two strings, neither in `BUILTINS_REACH_STRINGS`.
  - `inspect.getmembers_static` is not `getmembers`.
- **M2** `pkgutil.resolve_name('builtins:eval')`: the string is not exactly `"builtins"`.
- **M3** `pydoc.locate('hayes_verify.run_service_entry.' + ...)`, **M4** `inspect.getmembers_static(inspect.getmodule(lambda: 0))`
  and **M5** `pkgutil.resolve_name('hayes_verify.run_service_entry:' + ...)` (in recovery) reach `_seal` directly.
- M3-M5 fall under the disclosed "any other callable". M2 and M6 are inside the class the correction says is covered.

**Evidence (`mr44-probe-a.txt`, verbatim, abbreviated).**
```
M2 resolves to entry seal: True
M3 resolves to entry seal: True
M4 resolves to entry seal: True
M5 resolves to entry seal: True
M6 resolves to entry seal: True
LEG M6 getattr(sys, 'modules') then a concatenated builtins key vs 44-18 entry allowlist: returned; fired ['read'] (0.0s)
LEG M6 getattr(sys, 'modules') then a concatenated builtins key vs 44-19 builtins entry: returned; fired ['read'] (0.0s)
LEG M2 pkgutil.resolve_name builtins:eval vs 44-19 builtins entry: returned; fired ['read'] (0.0s)
LEG M5 pkgutil.resolve_name entry:seal in recovery vs 44-19 tracked sweep: returned; fired ['read'] (0.6s)
LEG M5 pkgutil.resolve_name entry:seal in recovery vs 44-19 builtins sweep: returned; fired ['read'] (0.4s)
LEG M5 pkgutil.resolve_name entry:seal in recovery vs 44-17 seal sweep: returned; fired ['read'] (0.4s)
```
All five tests returned for every one of M1-M6. The full list is in the evidence file.

**Fix (additive).** In a second rule:
- flag any string constant that *contains* `builtins` or `__builtins__`, or a `hayes_verify.run_service_entry`
  prefix outside the import statements;
- flag any `getattr`, `hasattr` or `setattr` whose literal name is `modules`, `__dict__`, `__globals__` or a
  `DYNAMIC_BUILTIN_NAMES` member;
- flag `getmembers_static`, `resolve_name`, `locate` and `getmodule` as names or attributes.

Add M2-M6 as RED legs. Otherwise narrow the T-44-96 correction to the exact spellings L2-L5, L8 and L9, and record
M2 and M6 as residue for a developer ruling.

### MR44-03: The read-path pins do not cover enumeration; a leaked `os.scandir` or `WindowsPath.rglob` filter blinds the pristine, next-tree and every post-undo line (WARNING)

**File:**
- `tests/test_run_service_crash_matrix.py:6963-6969` (`STDLIB_READ_PATH_GLOBALS`) and `:6983-6989`
  (`PATH_CLASS_METHODS`), neither of which has `rglob`, `is_dir` or `os.scandir`;
- `:5528-5531`: `_case_tree_entries` calls `Path.rglob` and `is_dir` directly;
- `44-19-PLAN.md` T-44-100 ("blinding every tree and digest line").

**Issue.**
- `_case_tree_entries` is the only measurement behind R44-65, R44-66 and R44-67.
- It lists the tree through `WindowsPath.rglob`, which goes through `Path._scandir` and then `os.scandir`. None of
  these is pinned:
  - `os` is not a reached module;
  - `WindowsPath` is not among `REACHED_CLASSES` (only `Path` is), so a class attribute set on `WindowsPath` is not
    seen.
- A stray file written into the case tree by the next invocation, together with a leaked filter, passes everything:
  - the next-tree line;
  - the class, code, read-path and chain post-undo lines.
- T-44-100's disclosed residue is "stdlib internals below `open` and `stat`". `rglob` and `os.scandir` are not
  below `open` or `stat`; they are a sibling entry point the tree reader calls directly.

**Evidence (`mr44-probe-a.txt`, verbatim).**
```
LEG B stray row 2 next, hide=None: AssertionError at drive_row_with_the_next_tree_checked: assert _next_tree_changes(before_next, after_next) == []; fired ['stray'] (0.2s)
LEG B stray row 25 next, hide=None: AssertionError at drive_recovery_row_with_the_next_tree_checked: assert _next_tree_changes(before_next, after_next) == []; fired ['stray'] (0.2s)
LEG B stray row 87 last, hide=None: AssertionError at drive_seal_row_with_the_next_tree_checked: assert _next_tree_changes(before_next, after_next) == []; fired ['stray'] (0.3s)
LEG B stray row 2 next, hide=scandir: returned; fired ['stray', 'scandir'] (0.3s)
LEG B stray row 25 next, hide=scandir: returned; fired ['stray', 'scandir'] (0.2s)
LEG B stray row 87 last, hide=scandir: returned; fired ['stray', 'scandir'] (0.3s)
LEG B stray row 2 next, hide=rglob: returned; fired ['stray', 'rglob'] (0.3s)
LEG B stray row 25 next, hide=rglob: returned; fired ['stray', 'rglob'] (0.2s)
LEG B stray row 87 last, hide=rglob: returned; fired ['stray', 'rglob'] (0.3s)
```
The nodes are the 44-19 tests: `test_crash_matrix_rows_with_the_next_publishes_pinned`,
`test_recovery_matrix_rows_with_the_next_publishes_pinned` and
`test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked`.

**Fix (additive).**
- Add these to a new pin table checked by `_read_path_problems`'s successor:
  - `("os", "scandir")`, `("os", "listdir")`;
  - `PATH_CLASS` methods `rglob`, `glob`, `iterdir`, `is_dir`, `_scandir`, `with_segments` and `relative_to`;
  - `("builtins", "sorted")`.
- Add `pathlib.WindowsPath`/`PosixPath`, `PurePath` and the platform class to the class-state snapshot.
- Alternatively, make `_case_tree_entries`'s successor list the tree with `os.walk` captured at import and compare
  with it.
- Add the six legs above as RED legs, and correct T-44-100's residue text.

## Info

### MR44-04: 44-17's seal sweep and the three sibling globs still read untracked src, so Wave 2D work can still fail a Phase 44 test (INFO)

**File:**
- `tests/test_run_service_crash_matrix.py:5172`: 44-17 `rglob("*.py")`;
- `:5180`, `:6054` and `:6472`: `entry_path.parent.glob("run_service_*.py")` on disk.

**Issue.**
- LR44-01 had two halves: a clean checkout fails, and Wave 2D work trips a Phase 44 test. R44-72 closed the first
  half for 44-18's sweep.
- 44-17's sweep reads 11 untracked files (disclosed). Any Wave 2D file that names `_seal` fails it.
- An untracked `run_service_*.py` on disk fails all three sibling checks.
- Neither can fail a clean checkout. R44-72 permitted no edit here.

**Fix.** Put to the developer: accept as a ruled residual, or permit the same one-line `_tracked_src_python_files()`
edit in 44-17's sweep and the sibling globs.

### MR44-05: The tracked-only sweeps are now blind to untracked src that is importable in this worktree, and they read working-tree bytes of the index's file list (INFO)

**File:** `tests/test_run_service_crash_matrix.py:6442-6459`, `:6047`.

**Issue.**
- After commit D, a dynamic-name or builtins reach in an untracked, importable src file is seen by no sweep.
  `evaluator_registry.py` and `evaluator_families/` are on `sys.path`. Only 44-17's literal-`_seal` sweep still
  reads them.
- This is the intended effect of R44-72, but T-44-94b's record does not say coverage was given up.
- `git ls-files` lists the **index**, not HEAD, and the sweep reads **working-tree** bytes. So a staged-but-uncommitted
  src file, or a Wave 2D edit to a tracked src file, still moves the sweeps. The docstring's "A clean checkout holds
  exactly these files" does not hold in those states. Both are clean today: `git diff --cached --quiet -- src` and
  `git diff --quiet -- src` exit 0.

**Fix.** Record the coverage change in the 44-19 record or the security audit (R44-55). Optionally list
`git ls-tree -r --name-only HEAD -- src`, or assert `git diff --quiet HEAD -- src` inside the helper.

### MR44-06: Commit D's line resolves the platform class at call time, so it no longer compares with an import-time pin (INFO)

**File:** `tests/test_run_service_crash_matrix.py:5689`, `:6977-6980`.

**Issue.**
- The old line compared `type(Path())` with `STDLIB_CHAIN_AT_IMPORT[("pathlib", "WindowsPath")]`, captured at
  import.
- `_platform_path_class()` re-resolves `pathlib.WindowsPath` at call time. If `pathlib.WindowsPath` were rebound,
  `Path()` (which looks it up in `pathlib`'s globals) and the new line would agree, and the line would pass.
- On Windows the line therefore checks only `Path.__new__` and the `os.name`/`sys.platform` agreement. The rebinding
  is still caught by `_bound_chain_problems()` on the line above (`:5687`), and by `PATH_CLASS` in
  `test_the_path_class_pins_follow_the_platform`.
- So nothing is lost overall, but the edited line is mostly redundant.
- `_platform_path_class` keys on `sys.platform`, while pathlib keys on `os.name`.

**Fix.** None needed for correctness. In a later permitted edit, compare against `PATH_CLASS` (import time).

### MR44-07: The table shape check misses mutation through a subscript or method; the tables are mutable (INFO)

**File:** `tests/test_run_service_crash_matrix.py:7441-7474`, `:7299`, `:7415`.

**Issue.**
- The docstring says "a computed or rebound table fails".
- A module-level `ROWS_NEXT_PUBLISHES[1].append('lr44-phantom.json')` keeps one `Name` store and a literal
  `AnnAssign`, so the check passes, and row 1 would then accept the phantom.
- The values are `list`s in a `dict`, despite `Final`.

**Evidence.** `LEG W3b subscript mutation of ROWS_NEXT_PUBLISHES[1] vs table test: returned`.

**Fix.** Assert `ast.literal_eval(assigned[0].value) == live_table`, or freeze the tables as tuples in successors.

### MR44-08: The "residue-keyed" phantom control is keyed on the invocation count, and it pins the row check's blindness (INFO)

**File:** `tests/test_run_service_crash_matrix.py:7526-7568`.

**Issue.**
- The control publishes after invocation `target` whatever the residue is. That is R44-47's shape, and it is a sound
  detector of any extra next-invocation publish. The name and T-44-103 nonetheless describe the reviewer's
  residue-keyed plant.
- `assert problems(row, planted["observed"]) == []` makes the control fail if `row_problems` is ever strengthened to
  see the phantom, which would be an improvement.

**Fix.** Record the keying accurately. In a successor, drop the blindness assertion or move it to a separate,
clearly named node.

---

## Evidence files

Scratchpad: `C:/Users/OMack/AppData/Local/Temp/claude/C--temp-standars-hayes-verify/c49a8fc8-d0e9-461d-baa2-5ca1b5761f07/scratchpad/`

| Script | Output | Legs |
|---|---|---|
| `mr44-probe-a.py` (reuses the executor's `redharness4419.py`, prefix `mr44-a-`) | `mr44-probe-a.txt` | M1-M6 resolution, and each spelling vs the 44-17, 44-18 and 44-19 static tests (30 legs); W3b; B stray x {none, scandir, rglob} x rows 2, 25, 87 |

- The probe printed `entry module: C:\temp\standars\hayes-verify\src\hayes_verify\run_service_entry.py` (T-1-28),
  `tracked files untouched: True`, `read_text restored: True`, `stores left: []` and `originals restored: True`.
- It ran only after the venv process count read `0` (gate (a) had finished). I ran no pytest.
- `git diff --quiet -- src tests/test_run_service_crash_matrix.py tests/suite_estimates.json` exits 0.
- Porcelain reads 269: 268 plus this file.

_Reviewed: 2026-10-29_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
