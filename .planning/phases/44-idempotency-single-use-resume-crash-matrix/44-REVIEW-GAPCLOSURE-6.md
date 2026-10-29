---
phase: 44-idempotency-single-use-resume-crash-matrix
reviewed: 2026-10-29
depth: deep
scope: git diff b6e267f605 6eed8afdf0 -- tests (gap plan 44-18, commits 3e376c09d7, feacb84adb, c2decfedab)
files_reviewed: 2
files_reviewed_list:
  - tests/test_run_service_crash_matrix.py
  - tests/suite_estimates.json
findings:
  critical: 0
  warning: 3
  info: 4
  total: 7
status: issues_found
---

# Phase 44: Gap-Closure Code Review 6 (plan 44-18)

**Reviewed:** 2026-10-29
**Depth:** deep
**Files reviewed:** 2. The src run-service modules are unchanged; I read them as the code under
test. I also read the 92 other `src` files the sweep scans.
**Status:** issues_found (0 Critical, 3 Warning, 4 Info)

## Summary

**Scope.** I reviewed `git diff b6e267f605 6eed8afdf0 -- tests`:
- `tests/test_run_service_crash_matrix.py`: +1100/-0, appended after line 5224.
- `tests/suite_estimates.json`: only the crash-matrix entry changed, to `416 passed in 188.17s`.

I also reviewed the executor's scratch evidence: `44-18-red-1/2/3.py`, `44-18-copy-check.py` and
`44-18-shard-ceiling.py`.

**I found no Critical.**
- No plant missed a publish that the suite as a whole should catch.
- No new check is vacuous as the matrix runs: each fails when its condition is broken. A
  leaked stdlib stand-in can still blind them; T-44-84 discloses that class (LR44-04).
- The probes put 270 writes into the case tree (file, directory and changed bound file) inside
  every invocation of 34 rows, across all four checked drivers and all six tables. **Each one
  failed** at the line that owns that window (probe P).

**What 44-18 closes.**
- 44-17's surviving probes K6-K10 now fail. K1-K5 still fail, and K0, the restored leg, still
  passes.
- The windows bracket correctly:
  - the next-tree line sees only the next invocation;
  - the pristine line sees every earlier invocation (rows 1-62);
  - for rows 63-104 the sealing hook sees the sealing invocation before it restores, and the
    pristine line sees the start runs.
- `PRISTINE_CASE_TREE` is not a tautology: it is read once at import, and no driver writes it.
- KR44-03's projection is sound.

**What remains** is mostly controls that claim more than they enforce.
- The src allowlist pins a site in an **untracked** Wave 2D file. On a clean checkout of HEAD it
  finds 27 sites against 28 pinned, so it fails (**LR44-01**).
- Nine further spellings reach `entry._seal` and pass every static test:
  - six reach the builtins through `sys.modules["builtins"]` or a `"__builtins__"` string key
    (L2-L5 in entry, L8-L9 in recovery), which T-44-88 claims to cover (**LR44-02**);
  - one goes through the allowlisted dispatcher `_first_refusal` itself (**LR44-03**);
  - two go through `pickle` and `string.Formatter`, which are the disclosed residue (LR44-02).

### Disposition of KR44-01..08 and R44-65..67

| Item | Closed? | Basis |
|---|---|---|
| KR44-01 | **Yes, for its threat** | K8's `_bound_files_pinned` and `_RUN_BOUND_FILE_CHECKS` stand-ins (probe A) and red-1's `_first_refusal` stand-in now fail at the chain line `:5573`. K8's control, `_bound_files_unchanged`, still fails first at 44-17's `:4940`. The independent digest line `:5574` catches an in-place `__code__` swap over a changed tree (V1b). Residue: the identity-only pins and a shared, unpinned `Path.open` (**LR44-04**). |
| KR44-02 | **Partly** | N2-N6, S4 and S5 fail. L2-L5, L8 and L9 (builtins by another spelling) and L1 (the allowlisted dispatcher) pass (**LR44-02**, **LR44-03**). On tracked files alone, the sweep fails (**LR44-01**). |
| KR44-03 | **Yes** | `44-18-shard-ceiling.py` anchors on `424281070e` (1957.07 s, estimate 33.63). It asserts `git diff --name-only 424281070e HEAD -- tests src pyproject.toml` lists only the crash matrix and the estimates file, and it takes the largest run. `SHARD CEILING: PASS`, projected 2118.18 s. |
| KR44-04 | **Yes** | K6 fails at `:5571`. An empty directory in the next invocation fails at `:5647`. |
| KR44-05 | **Yes, within its stated types** | K9 fails at `:5575`, K10 at `:5573`. A class-attribute leak passes (V3, **LR44-04**). The 16-module closure is complete for today's src: no reached module imports inside a function body (grep). |
| KR44-06 | **Yes** | `:5732` compares the pre-restore record with `start` plus literal fault bytes, and `:5717`/`:5719` pin the start's file and directory sets. Red-1 (ix) reproduces. |
| KR44-07, -08 | **Yes (record)** | Both corrections are in `44-18-SUMMARY.md` and are accurate. |
| R44-65 | **Yes** | `:5634-5647`. K7 (file and directory) fails at `:5647` on rows 83, 45 and 79, and in every sampled seal, fresh and extra row (probe P). |
| R44-66 | **Yes** | `:6106-6119`, `:6180-6195`, `:6247-6261`. Every last-invocation write fails at the next-tree line on rows 1, 2, 10, 21-26, 34-36, 40-44 (probe P). The copies drop three `published == []` lines (**LR44-05**). |
| R44-67 | **Yes** | Every write in every earlier invocation fails at the pristine line (`:5635`, `:6107`, `:6181`, `:6248`), or earlier in the sealing hook for rows 63-104 (probe P). |

### Independent plants (no 44-18 matcher; `entry.run` and `recovery.decide` stand-ins held on a second MonkeyPatch)

**Probe P (write legs).** For each sampled row, a stand-in for `entry.run` wrote inside
invocation k, for every k the test makes:
- a stray file at the end of the invocation, also after a `SimulatedCrash`;
- an empty directory at its start;
- a changed `DESIGN_RULING_RECORD.json` at its end.

The rows sampled were 1, 2, 10, 21-26, 34-36, 40-44, the first row of every SEAL, FRESH and EXTRA
path, and 84-86.

| Window | Catching line (count of legs) |
|---|---|
| earlier invocations, rows 1-62 and the start runs of 63-104 | pristine line `:5635` (43), `:6107` (21), `:6181` (36), `:6248` (24) |
| sealing invocation, rows 63-104 | `:4937` (24), `:5571` (12), and 44-16's `:3607` (8: a changed bound file before the fault) |
| next invocation | `:5647` (51), `:6119` (21), `:6195` (18), `:6261` (12) |

**No write leg returned.**

**Probe Q (phantom keyed on the dispatched action).** For every action that rows 1-44 dispatch, I
published `lr44-phantom.json` through `store._publish_exclusive`, resolved at call time:

| Action | Caught by |
|---|---|
| `FINISH_SEAL` | the seal and extra completeness tests |
| `RESUME` | the recovery, seal and extra completeness tests |
| `SEAL_FAILED_INTERRUPTED` | the recovery completeness test |
| `VERIFY_PACKAGE_THEN_SEAL` | the verify and extra completeness tests |
| `RETURN_DUPLICATE` | **only** the original row tests' `published == []` (`:628`, `:1534`) on rows 22, 34 and 40. The 44-18 copies of those rows return (LR44-05). |

### Re-run of the executor's RED scripts

I copied `44-18-red-1.py`, `-2.py` and `-3.py` to `lr44-red-1/2/3.py`, changing only the store
prefix (`diff` shows only the docstring, `mkdtemp` and `glob` lines). I then re-ran them in memory,
one at a time. Each `diff` against the executor's `.txt` shows one line only: the executor's
wrapper appended a trailing `exit=0`, which the script itself does not print. Every leg line is
identical:
- `RED VERDICT: PASS 46/46`
- `RED VERDICT: PASS 31/31`
- `RED VERDICT: PASS 21/21`

**The verdict tables cannot pass vacuously.**
- A failing leg must match the exception type, the function name and the line prefix.
- Lines that recur are told apart by the function name: the chain line appears in the hook and the
  pin test; the pristine and next-tree lines appear in all four drivers.
- A leg not run is a failure (`[not run]`).
- A leg that returns passes only where `EXPECTED` names it `OK`: the restored legs and the
  controls against 44-15/16/17's unchanged tests.

**What the RED legs do not show.**
- Red-3 (iii) plants its pristine stray from the test's crashing seam, so it lands in the start
  or crashed run.
- No leg shows the pristine line catching a write in the crashed **sealing** invocation of rows
  45-62, or in a start run of rows 63-104. Probe P covers both:
  - rows 45, 49, 53 and 61 at invocation 2, and row 57 (race, no start) at invocation 1, fail at
    `:5635`;
  - rows 83-104 at invocation 1 fail at `:5635`, or at 44-16's `:3607` for a changed bound file.
- No committed test keeps any of these lines live (LR44-06).

### Hygiene

- `git diff b6e267f605 HEAD -- tests/test_run_service_crash_matrix.py | grep -c '^-[^-]'` prints
  `0`.
- `grep -c "with .* as monkeypatch"` prints `0`.
- `git diff --quiet -- src schemas contracts pyproject.toml .gitignore
  tests/test_run_service_crash_matrix.py tests/suite_estimates.json` exits `0`.
- Porcelain reads `269`: 268 plus this file.
- Every probe ended with:
  - `tracked files untouched: True`;
  - `module state changes vs probe start: []` (the new `_module_state` over all 16 modules);
  - `scratch stores left: []`.
- **State.** No new test writes the real consumption record. Every store is under `tmp_path`, and
  both sweeps only read. `FAULT_SNAPSHOT` now also holds deep copies of the containers of all 16
  modules until the next fault clears it. That is harmless, and nothing reads it stale: the
  KR44-06 test guards it with `FAULT_SNAPSHOT["path"] == path`.
- **The case files** in the working tree equal their HEAD blobs (`git hash-object --no-filters`
  against `git rev-parse HEAD:<path>` for all five). So `PRISTINE_CASE_TREE` is the tracked bytes
  today, as R44-67 says. It is anchored to the src pins only through a separate node,
  `test_the_bound_file_chain_is_pinned_at_import`.
- **The src tripwire.** As a deliberate tripwire over tracked src, I judge it acceptable, and its
  assertion message says what to do. As committed, though, it also pins untracked Wave 2D code
  (LR44-01).
- **Runtime.** The executor recorded 194.74, 168.52 and 188.17 s. The 44 new rows-1-44 nodes
  re-drive rows the originals already drive, which R44-66 requires. Nothing new is slow without a
  reason.

## Warnings

### LR44-01: The src allowlist pins a site in an untracked Wave 2D file, so the sweep fails on a clean checkout of HEAD and trips on work outside Phase 44 (WARNING)

**File:**
- `tests/test_run_service_crash_matrix.py:5950-5955`: the
  `("hayes_verify/evaluator_registry.py", "EvaluatorRegistry", "call", ...)` entry;
- `:6053` (`source_root.rglob("*.py")`) and `:6063` (the equality);
- `44-18-SUMMARY.md` ("92 files scanned"; "Repo-wide tripwire");
- `44-18-PLAN.md:558`.

**Issue.**
- `src/hayes_verify/evaluator_registry.py` and the ten files under
  `src/hayes_verify/evaluator_families/` are **untracked**. `git status --porcelain -- src` lists
  them as `??`.
- `rglob` scans 93 `.py` files, of which `git ls-files` tracks only 82. So 11 of the "92 files
  scanned" are not in the repository.
- The 28th pinned site exists only in the untracked file. A checkout of HEAD has 27 sites, so
  `:6063` fails there, and `ci.yml` (`pytest -q`) would go red.
- In this worktree, any Wave 2D edit to those 11 files that adds a site fails a Phase 44 test, and
  so does removing `evaluator_registry.py`.
- Neither the plan nor the SUMMARY says that a pinned site, and 11 scanned files, are untracked.
  The tripwire disclosure ("any later src change") reads as if it covered tracked src only.

**Evidence (probe B, verbatim).**
```
src .py on disk: 93 tracked: 82
untracked src .py scanned by the sweep: ['src/hayes_verify/evaluator_families/__init__.py', ... (10 files) ..., 'src/hayes_verify/evaluator_registry.py']
tracked-only sweep equals SRC_DYNAMIC_NAME_ACCESS: False
pinned but absent from tracked files: [('hayes_verify/evaluator_registry.py', 'EvaluatorRegistry', 'call', 'importlib.import_module(binding.module_name)')]
tracked count 27 pinned count 28
```

**Fix (additive).**
- Add `TRACKED_SRC_DYNAMIC_NAME_ACCESS` (the 27 tracked tuples).
- Add `test_no_tracked_src_module_has_unlisted_dynamic_name_access`. It should scan only
  `git ls-files -z -- src` (`*.py`, not the entry module) and assert equality with the new
  constant.
- Record in the 44-18 record that the existing sweep also covers 11 untracked Wave 2D files.
- Put to the developer whether that dependency on untracked state is acceptable (it cannot be
  removed without editing the existing test).

### LR44-02: The builtins reached through `sys.modules["builtins"]` or a `"__builtins__"` string key resolve to `_seal` and pass both allowlist tests; T-44-88 claims `builtins.*` is covered (WARNING)

**File:**
- `tests/test_run_service_crash_matrix.py:5988`: dynamic builtins matched only as bare names;
- `:5994`: `globals` only when bare;
- `:6018-6026`: `builtins`/`__builtins__` matched as a name, attribute or import alias, never as a
  string key;
- `44-18-PLAN.md` T-44-88 ("`builtins.*`", "a computed `getattr`, `vars` ... in another module");
- `44-18-SUMMARY.md` ("closes ... the further spellings measured").

**Issue.**
- `sys` is already imported by entry (`run_service_entry.py:145`). `sys.modules["builtins"]` is a
  constant-keyed subscript, and `.globals`, `.vars` and `.eval` as attributes match no rule.
- `globals()["__builtins__"]` is a constant-keyed `globals()` call, so it is not flagged. It then
  yields `getattr` through a string key, and no name `getattr` ever appears in the source.
- Each spelling below was evaluated in entry's own namespace, and each resolves to `entry._seal`:
  - **L2:** `globals()["__builtins__"]["getattr"](sys.modules[__name__], "_se" + "al")`;
  - **L3:** `sys.modules["builtins"].globals()["_se" + "al"]`;
  - **L4:** `sys.modules["builtins"].vars(sys.modules[__name__])["_se" + "al"]`;
  - **L5:** `sys.modules["builtins"].eval("_se" + "al")`.
- These are the listed builtins "called or used as values", which is the rule's own stated scope.

**Evidence (probe B, verbatim, abbreviated per spelling).**
```
L2 __builtins__ as a string key, then getattr: resolves to entry._seal: True
L2 ... vs 44-18 entry allowlist: returned
L2 ... vs 44-17 reference: returned
L2 ... vs 44-17 pin: returned
L3 builtins module via sys.modules, .globals(): resolves to entry._seal: True   (all three: returned)
L4 builtins module via sys.modules, .vars(): resolves to entry._seal: True      (all three: returned)
L5 builtins module via sys.modules, .eval(): resolves to entry._seal: True      (all three: returned)
L8 sys.modules builtins .vars on entry, in recovery vs 44-18 sweep: returned
L9 __builtins__ string key getattr on entry, in recovery vs 44-18 sweep: returned
```
L6 (`pickle.loads` of a `GLOBAL` opcode) and L7 (`string.Formatter().get_field`) also resolve to
`_seal` and pass. They are the residue the SUMMARY discloses ("any other callable or native code"),
so I do not count them here.

**Fix (additive).** Add a second rule, `_dynamic_name_access_2`, and new entry and sweep tests with
their own allowlists. The rule should flag:
- any `ast.Attribute` whose `attr` is in `{"globals", "vars", "eval", "exec", "locals",
  "__import__", "getattr", "setattr", "delattr", "hasattr"}`, whatever its base. Leave `compile`
  out so `re.compile` stays clean; measure the false positives first;
- any string `ast.Constant` equal to `"builtins"`, `"__builtins__"` or a `DYNAMIC_BUILTIN_NAMES`
  member;
- any subscript of `sys.modules`;
- `pickle`/`marshal`/`copyreg` imports and `string.Formatter`, which closes the L6/L7 residue
  cheaply.

Add RED legs L2-L5, L8 and L9. Correct T-44-88's "`builtins.*`" claim in the record.

### LR44-03: The allowlisted `_first_refusal` is a general name dispatcher, and a new call to it with a computed predicate name reaches `_seal` past every static test (WARNING)

**File:**
- `tests/test_run_service_crash_matrix.py:5846-5848` (`ENTRY_DYNAMIC_NAME_ACCESS`);
- `src/hayes_verify/run_service_entry.py:439-444` (`namespace = globals()`, then
  `namespace[predicate_name](*arguments)`);
- its seven call sites `:419, 1158, 1160, 1492, 1494, 1582, 1584`.

**Issue.**
- The allowlist pins the `globals()` call inside `_first_refusal`, not what flows into it.
  `_first_refusal` calls whatever global its `checks` tuple names.
- A new one-line call `_first_refusal((("X", "_SEAL".lower()),), *a)` adds no flagged node. The
  call is ordinary, and the key is computed, so the 44-17 `"_seal"`-literal count does not see it.
- So this spelling calls `_seal` without changing any pinned site. KR44-02's premise was that
  entry's single dynamic lookup can be allowlisted. That holds only if the lookup's inputs are
  pinned too.
- The same holds for each of the 27 `namespace = globals()` dispatchers in other modules, though
  none of them can reach entry's `_seal`.

**Evidence (probe B, verbatim).**
```
L1 allowlisted dispatcher _first_refusal with a computed predicate name: _first_refusal indexes globals() by the passed name; '_SEAL'.lower() in globals: True
L1 allowlisted dispatcher _first_refusal with a computed predicate name vs 44-18 entry allowlist: returned
L1 allowlisted dispatcher _first_refusal with a computed predicate name vs 44-17 reference: returned
L1 allowlisted dispatcher _first_refusal with a computed predicate name vs 44-17 pin: returned
```

**Fix (additive).** Add `test_every_first_refusal_call_names_a_pinned_check_table`. It should
assert three things:
- every `ast.Call` whose `func` is `Name("_first_refusal")` has as its first argument a `Name` in
  `{"_PINNED_CHECKS", "_BOUND_FILE_CHECKS", "_INPUT_CHECKS", "_RUN_BOUND_FILE_CHECKS"}`. There
  are seven such calls today; pin the count;
- `_first_refusal` is never loaded except as a call's `func`;
- each of the four tables is a module-level tuple of 2-tuples of string literals, with a pinned
  predicate-name set that excludes `_seal`.

Add RED leg L1.

## Info

### LR44-04: The chain pins are identity-only, and every tree measurement shares one unpinned `Path.open`; a class-attribute leak passes the content snapshot; rows 1-62 never check the chain (INFO)

**File:**
- `tests/test_run_service_crash_matrix.py:5266-5268` and `:5381-5396` (identity pins);
- `:5272-5285` (`STDLIB_CHAIN_GLOBALS`);
- `:5399-5412` (digest) and `:5524-5534` (`_case_tree_entries`), which both read through
  `Path.read_bytes`, and in Python 3.12 `read_bytes` calls `self.open`;
- `:5416` (`_STATE_CONTAINER_TYPES`);
- `:5615-5675` and `:6079-6287` (no chain line in any driver).

**Issue.**
- **V1a.** An in-place `_bound_files_pinned.__code__` swap keeps identity, so the chain line and
  the state line both pass. When the tree had also changed, the independent digest line `:5574`
  caught it (V1b). The digest line, not the identity pins, is what enforces T-44-84.
- **V2.** Before the fault, I changed the case's criteria file on disk and leaked a `Path.open`
  stand-in that serves the tracked bytes. Every check passed:
  - the hook's tree lines;
  - the digest line;
  - the pristine line;
  - the next-tree line.

  The pristine line passed although the tree on disk was not pristine. T-44-84 places "stdlib
  internals below those entry points" outside the mitigation, so this is disclosed. But
  `WindowsPath.open` and `WindowsPath.stat` are the very next lookups after the pinned `read_bytes`
  and `is_file`, on the same pinned class.
- **V3.** A fault that sets a class attribute on `store.StoreRefusedError` and never removes it
  passes. Class `__dict__`s are not among the `_STATE_CONTAINER_TYPES`.
- `_bound_chain_problems` runs only in the state-checked hook (rows 63-104) and the entitlement
  test. Rows 1-62's drivers never call it.

**Evidence (probe A, verbatim).**
```
V1a __code__ swap of _bound_files_pinned at fault, no tree change, new fresh row 79: returned (0.6s); fired ['code']
V1a __code__ swap of _bound_files_pinned at fault, no tree change, new extra row 87: returned (0.9s); fired ['code']
V1b __code__ swap pre-fault + changed criteria, new extra row 87: AssertionError at _unfault_check_state_then_restore:5574: assert _bound_files_match_import_pins(root) is True; fired ['code+write']
V2 Path.open redirect pre-fault + criteria changed on disk, new extra row 87: returned (0.9s); fired ['changed', 'open']
V2 Path.open redirect pre-fault + criteria changed on disk, new extra row 83: returned (1.0s); fired ['changed', 'open']
V3 class attribute leak by the fault, new fresh row 79: returned (0.5s); fired ['class']
```

**Fix (additive).**
- Add a new pin table `STDLIB_READ_PATH_GLOBALS` with `("pathlib", "WindowsPath.open")`,
  `("pathlib", "WindowsPath.stat")`, `("builtins", "open")`, `("io", "open")` and
  `("os", "stat")`.
- Capture `(f.__code__, f.__defaults__, f.__kwdefaults__)` for every function value in
  `BOUND_CHAIN_AT_IMPORT`.
- Capture `dict(vars(cls))` for every class bound in `RUN_SERVICE_REACH`.
- Check all three in a new row-level assertion after `monkeypatch.undo()` in the 44-18 row tests'
  successors, and add one at `before_next` for rows 1-62.
- Name V1a, V2 and V3 as RED legs.

### LR44-05: The 44-18 copies for rows 22, 34 and 40 drop the originals' `published == []`, which is the only check on a `RETURN_DUPLICATE` phantom; rows 1-40 pin no next publishes (INFO)

**File:**
- `tests/test_run_service_crash_matrix.py:6290-6311`, against the originals `:627-628` and
  `:1533-1534`;
- the driver returns `published` at `:6148` and `:6218`.

**Issue.**
- The new row tests for rows 1-40 assert `row_problems`/`recovery_row_problems` and the module
  state only. They never read the `published` list their drivers return.
- A `RETURN_DUPLICATE`-keyed phantom passes every completeness test. Only the originals' rows 22,
  34 and 40 catch it, and the 44-18 copies of those rows pass. **No publish is missed**, because
  the originals still run.
- More generally, rows 1-40 pin no next publishes. A phantom keyed on the residue rather than the
  path survives both the original and the new tests on rows 1, 2, 10, 21, 25, 26, 35 and 36
  (probe P). Every path-keyed phantom is caught by a completeness test (probe Q).
- This predates 44-18. It is GR44-01's class, and R44-47 closed it for VERIFY only. I record it
  because it was asked for, not as a 44-18 regression.

**Evidence (probe Q, verbatim).**
```
row 22: original fired 1: AssertionError at test_crash_matrix_rows:628: assert driven["published"] == [] | 44-18 fired 1: returned
row 34: original fired 1: AssertionError at test_recovery_matrix_rows:1534: assert driven["published"] == [] | 44-18 fired 1: returned
row 40: original fired 1: AssertionError at test_recovery_matrix_rows:1534: assert driven["published"] == [] | 44-18 fired 1: returned
```

**Fix.**
- Additive and in scope: give a successor of the three tests `published == []` for rows 22, 34
  and 40.
- Literal `ROWS_NEXT_PUBLISHES` and `RECOVERY_NEXT_PUBLISHES` tables for rows 1-40 would close the
  residue-keyed class. That is new scope, so put it to the developer rather than plan it.

### LR44-06: The copy check does not pin where the window opens, and its negative control is a length change; the invariant lives only in an out-of-tree script (INFO)

**File:**
- `$SP/44-18-copy-check.py`, `MATCHERS` and `stripped()` (any positions in order) and the
  negative control (`copy_body[:-1]`);
- `44-18-PLAN.md` T-44-54c.

**Issue.**
- The check removes the four inserted statements wherever they sit, provided they are in order.
  I moved `drive_row`'s `before_next`/pristine pair to just before `after_next`, that is, after
  the next invocation. The next-tree line then compares two measurements taken after the
  invocation and cannot fail, yet the check still prints `PASS 4/4`.
- The negative control drops a whole statement, which any comparison detects by length alone. A
  one-constant change is detected (V2 below), so the comparison itself is sound.
- The windows are correct today: red-3 (i)/(ii), red-1 (x) and probe P show each line is live.
  But nothing in the tree keeps them so. A later edit to `drive_row`, or to its copy's statement
  order, passes every committed test.

**Evidence (`lr44-copy-probe.txt`, verbatim).**
```
real file: exit 0: ... COPY CHECK: PASS 4/4
V1 window opened after the next invocation in drive_row's copy: exit 0: COPY drive_seal_row: SAME | COPY drive_row: SAME | COPY drive_recovery_row: SAME | COPY drive_verify_row: SAME | COPY CHECK NEGATIVE CONTROL: DIFFERS | COPY CHECK: PASS 4/4
V2 one constant changed in drive_row's copy: exit 1: ... COPY drive_row: DIFFERS 14 | ... COPY CHECK: FAIL pairs=4 same=3 expected=4 failed=['drive_row']
```

**Fix (additive).** Commit the check as a test,
`test_each_checked_driver_is_its_original_plus_the_window`. It should assert the AST equality and
also the placement:
- `before_next` and the pristine assert come immediately before the `recording_seam`/next-`_run`
  block;
- `after_next` and the next-tree assert come immediately after the
  `monkeypatch.setattr(store, "_publish_exclusive", REAL_PUBLISH)` that follows that `_run`.

Use a one-constant mutation as its negative control.

### LR44-07: `test_the_bound_file_chain_is_pinned_at_import` asserts the platform, and the stdlib pins resolve on `WindowsPath` only (INFO)

**File:** `tests/test_run_service_crash_matrix.py:5281-5284`, `:5689`; `.github/workflows/ci.yml`
(`runs-on: ubuntu-latest`, `pytest -q`).

**Issue.**
- On any non-Windows interpreter, `type(Path())` is `PosixPath`, so `:5689` fails.
- There, the pins on `WindowsPath.read_bytes` and the other two methods do not cover the class the
  chain actually instantiates. An override on `PosixPath` would go unseen.
- No push is authorized this milestone, so CI does not run. This is noted for the record only.

**Fix (additive).** In a new pin table, resolve the methods on `_PATH_CLASS = type(Path())`,
captured at import. Either skip the WindowsPath assertion off Windows with a stated reason, or
record that this file is Windows-only.

---

## Evidence files

Scratchpad: `C:/Users/OMack/AppData/Local/Temp/claude/C--temp-standars-hayes-verify/c49a8fc8-d0e9-461d-baa2-5ca1b5761f07/scratchpad/`

| Script | Output | Legs |
|---|---|---|
| `lr44-probe-a.py` | `lr44-probe-a.txt` | K0-K10 against the 44-18 tests; V1a, V1b, V2, V3 |
| `lr44-probe-b.py` | `lr44-probe-b.txt` | L1-L9 against the 44-18 and 44-17 static tests; tracked-only sweep |
| `lr44-probe-p.py` | `lr44-probe-p.txt` | per-invocation writes (270 legs over 90 invocations) and invocation-count phantoms, 34 rows |
| `lr44-probe-q.py` | `lr44-probe-q.txt` | action-keyed phantoms vs every completeness test and rows 1-44 (original and 44-18) |
| `lr44-copy-probe.py` | `lr44-copy-probe.txt` | `44-18-copy-check.py` run unchanged over the real file and two in-memory variants |
| `lr44-red-1/2/3.py` | `lr44-red-1/2/3.txt` | the executor's RED scripts, with only the store prefix changed |

Every dynamic script prints `entry module: C:\temp\standars\hayes-verify\src\hayes_verify\run_service_entry.py`
(T-1-28). I did not re-run gate (a) or the whole crash matrix.

_Reviewed: 2026-10-29_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
