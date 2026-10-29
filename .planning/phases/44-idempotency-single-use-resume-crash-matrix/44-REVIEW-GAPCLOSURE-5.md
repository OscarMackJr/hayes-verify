---
phase: 44-idempotency-single-use-resume-crash-matrix
reviewed: 2026-10-29
depth: deep
scope: git diff e83ae30b62 637a32ca87 -- tests (gap plan 44-17, commits 841058425b and 6f50c68df5)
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

# Phase 44: Gap-Closure Code Review 5 (plan 44-17)

**Reviewed:** 2026-10-29
**Depth:** deep
**Files reviewed:** 2. `src/hayes_verify/run_service_entry.py` and `run_service_store.py` are
unchanged; I read them as the code under test.
**Status:** issues_found (0 Critical, 3 Warning, 5 Info)

## Summary

I reviewed `git diff e83ae30b62 637a32ca87 -- tests`:
- `tests/test_run_service_crash_matrix.py`: +434/-0, appended after line 4790.
- `tests/suite_estimates.json`: only the crash-matrix entry changed, to `299 passed in 202.44s`.

I also reviewed the executor's scratch evidence: `44-17-red-1.py`, `44-17-red-2.py` and
`44-17-shard-ceiling.py`.

**I found no Critical.** Every independent plant that actually fired was caught:
- Phantom publishes, through the real store, in all nine checked sealing sources.
- A phantom publish in the next invocation.
- Every case-tree write variant made during sealing.

**The JR44-01 tautology is gone.** The new hook measures the tree before anything restores it. It
compares the tree with a hand-written entitlement and hand-mirrored fault bytes, not with anything
the hook set itself.

**What remains** is mostly controls that claim more than they enforce:
- The import-time bound check still dispatches through live globals (KR44-01).
- Five one-line `_seal` spellings pass both new JR44-02 tests (KR44-02).
- The shard projection subtracts its baseline from a figure recorded before the crash matrix existed
  (KR44-03).

### Disposition of JR44-01..06

| Finding | Closed? | Basis |
|---|---|---|
| JR44-01 | **Yes** | `_unfault_check_then_restore` (`:4925-4941`) reads the tree (`:4932`), records it (`:4933-4935`) and asserts `_tree_change_problems(...) == []` (`:4937`), all before `_unfault_restore_and_check` (`:4938`). The comparison is against `FAULT_TREE_ENTITLEMENT` (`:4834`, literal) and `_fault_written_bytes` (`:4847`, which mirrors the two writers by hand). Both checked tables use the hook (`:4944-4955`). All 20 + 22 rows are parametrized (`:5021`, `:5066`). Probe F1 and the variants K1-K4 fail at `:4937` (below). |
| JR44-02 | **Partly** | B1-B4 now fail. N2, N4, N5 and N6 (bytes key, `exec` of a literal, `.lower()`, f-string) pass both the reference test and the old pin, and S4/S5 pass the sweep. The record calls the residue "beyond any static check", but entry has exactly one non-constant `globals()` key (**KR44-02**). |
| JR44-03 | **Yes** | `:5194` pins `(87,)`, `:5197-5198` pin row 87's identity and column, and `:5202` pins the raw problem exactly. Red-2 (vii) and (viii) reproduce. |
| JR44-04 | **Partly** | C1 now fails (red-1 (vi)). The import-time capture covers only the outer function, and a stand-in for `_bound_files_pinned` or `_RUN_BOUND_FILE_CHECKS` leaves `:4940` vacuous (**KR44-01**). Transitive-module leaks and in-place mutation pass (**KR44-05**). |
| JR44-05 | **Yes** | `:5207-5223` observes all three sources under each of the ten plants. Red-2 (ix) reproduces each line. |
| JR44-06 | **Conclusion holds; reasoning is partly wrong** | See **KR44-07**. |

### Independent plants (no 44-15/16/17 matcher; published through `store._publish_exclusive` resolved at call time)

Every store write goes through `_publish_exclusive`. `run_service_store.py:562, 610, 649, 769, 822`
are its only publish sites, so the recording and crashing seams see every publish.

| Leg | Plant | Result |
|---|---|---|
| C1 x7 | phantom after the first `_seal` call returns, armed for one source only: `assembly_changed`, `assembly_refused`, `bound_changed`, `package_refused`, `raised`, `verify_failed`, `resume` | each failed at `:5017` or `:5061` (`observed == EXPECTED_...`) |
| C1 x2 | the same plant for `finish_blocked` and `finish_failed` | returned, but **it never fired**: FINISH_SEAL calls `store.append_event` (`run_service_entry.py:1084`), not `_seal` |
| C3 x2 | phantom after FINISH_SEAL's `store.append_event`, for `finish_blocked` and `finish_failed` | both failed at `:5061`; `fired ['finish_blocked']` and `fired ['finish_failed']` |
| C4 | phantom after the next invocation's `_seal`, row 83 | failed at `:5084` (`driven["published"] == published`) |
| C4 | the same plant on rows 84-86 | returned, `fired []`: those next invocations do not call `_seal` |

**No plant that fired survived. No missed publish was found.**

### JR44-01 variants (probe A)

| Leg | Plant (sealing invocation only) | Result |
|---|---|---|
| K1 | F1 (criteria `+\n`, plus `STRAY-WRITE.txt`), checked rows 83 and 84 and checked extra completeness | each failed at `_unfault_check_then_restore:4937` |
| K2 | delete `DESIGN_RULING_RECORD.json`, row 83 | failed at `:4937` |
| K3 | other case file's bytes, row 85 | failed at `:4937` |
| K4 | the fault's own bytes plus `extra`, `bound_changed` row 71 and `assembly_changed` row 63 | both failed at `:4937` |
| K5 | src write to the criteria file before `build_document`, `assembly_changed` row 63 (the SUMMARY's blind spot I-2) | **failed at `:4937`** (see KR44-08) |
| K6 | create an empty directory under `docs/demo3`, row 83 | **returned** (KR44-04) |
| K7 | stray file written in the next invocation only, row 83 (the SUMMARY's limit I-3) | returned, as disclosed (KR44-04) |
| K0 | restored, row 83 | returned |

### Re-run of the executor's RED scripts

I copied `44-17-red-1.py` and `44-17-red-2.py` to `kr44-red-1.py` and `kr44-red-2.py`, changing
only the store prefix, and re-ran them in memory. `diff` against `44-17-red-1.txt` and
`44-17-red-2.txt` printed nothing for either file:
- `RED VERDICT: PASS 34/34`
- `RED VERDICT: PASS 22/22`

**The verdict tables cannot pass vacuously.**
- A failing leg must match the exception type, the function name and the line prefix.
- Each line prefix occurs exactly once in the file (`grep -c` gave 1 for each of the ten
  single-function prefixes).
- The three observation prefixes recur (5, 5 and 4 times). They are qualified by the function
  `test_each_earlier_sited_plant_..._unchanged`, which contains each of them once.
- A leg that returns counts as a pass only where `EXPECTED` names it `OK`: the restored legs and the
  explicit controls that reproduce JR44-01, JR44-02 and JR44-04 against 44-16's unchanged tests.

### Hygiene

- `git diff e83ae30b62 HEAD -- tests/test_run_service_crash_matrix.py | grep -c '^-[^-]'` prints
  `0`.
- `grep -c "with .* as monkeypatch"` prints `0`.
- Every probe ended with:
  - `tracked files untouched: True`;
  - `binding differences in run-service modules: []`;
  - `pin table unchanged: True`;
  - `scratch stores left: []`.
- No new test writes the real consumption record. Every store is under `tmp_path`, and the src
  sweep only reads.
- `FAULT_SNAPSHOT` keeps the last test's tree bytes and paths in a module global. Every snapshot
  hook clears it first (`:3557`), so nothing stale can be read as current.
- Runtime: 125.55 s to 202.44 s (the executor measured 240.09 s after Task 1). Most of the growth is
  42 rows re-driven under the checked hook, which JR44-01 requires. The avoidable part (KR44-06, about 2 s) is negligible. No new node is slow for no reason.

## Warnings

### KR44-01: The bound-file check "captured at import" still runs through live module globals, so T-44-78b's leaked stand-in is closed for one name only (WARNING)

**File:**
- `tests/test_run_service_crash_matrix.py:4828-4830` (the capture and its comment);
- `:4940` (the hook line);
- `:5010` (the 9-node test);
- `:4984-4986` (identity pin);
- `44-17-PLAN.md` T-44-78b.

**Issue.** `REAL_BOUND_FILES_UNCHANGED` is the import-time `entry._bound_files_unchanged`. Its body,
at `run_service_entry.py:419`, is `_first_refusal(_RUN_BOUND_FILE_CHECKS, repository_root) is
None`. That body resolves all of the following through the module's live globals at call time:
- `_first_refusal` and `_RUN_BOUND_FILE_CHECKS`, as ordinary global lookups;
- the predicate, as `namespace[predicate_name]` (`:440-442`);
- `PINNED_BOUND_FILE_SHA256S`, as `globals()[...]` (`:403`).

A stand-in leaked into any of these before the fault snapshot makes `:4940` return True over a
changed tree. That is exactly the vacuity T-44-78b says the capture prevents. Red-1 (viii) tested
only the one name the capture covers.

**The window.** A pre-fault leak is not seen by any identity check:
- `_wide_checked_set_up` snapshots only around `set_up` (`:4917-4919`);
- `_seal_case` runs `_crashed_case` before `set_up` (`:2342-2349`);
- the wide snapshot is taken at fault time, so it includes the leak.

**Evidence (probe A, verbatim).** Each plant was red-1 (viii)'s shape, a leak in `_crashed_case`
plus a changed criteria file, with only the leaked name changed:
```
K8 pre-fault leak _bound_files_pinned->True + changed criteria, checked row 83: AssertionError at test_extra_seal_matrix_rows_with_the_tree_checked:5078: assert extra_seal_row_problems(row, observed) == [], (
K8 pre-fault leak _RUN_BOUND_FILE_CHECKS=() + changed criteria, checked row 87: AssertionError at test_extra_seal_matrix_rows_with_the_tree_checked:5078: assert extra_seal_row_problems(row, observed) == [], (
K8 control: red (viii) shape (_bound_files_unchanged), checked row 87: AssertionError at _unfault_check_then_restore:4940: assert REAL_BOUND_FILES_UNCHANGED(root) is True
```
With the other stand-ins, the hook's line passed. The row was caught later only because the changed
criteria file changed the next invocation's outcome (`_document_bindings_pinned` digests). The
control named in T-44-78b did not fire.

**Fix (additive).** Make the check independent of every entry global:
```python
PINNED_BOUND_AT_IMPORT: Final[dict[str, str]] = dict(entry.PINNED_BOUND_FILE_SHA256S)

def _bound_files_match_import_pins(root: Path) -> bool:
    return bool(PINNED_BOUND_AT_IMPORT) and all(
        (root / relative).is_file()
        and hashlib.sha256((root / relative).read_bytes()).hexdigest() == digest
        for relative, digest in PINNED_BOUND_AT_IMPORT.items()
    )
```
Then add a new hook, `_unfault_check_restore_and_pin`, that calls `_unfault_check_then_restore` and
then asserts `_bound_files_match_import_pins(root)`. Use it in new table copies, or assert it from a
new parametrized row test over the same rows.

Also widen the identity window. Wrap `_seal_case` so that `dict(vars(m))` for every
`RUN_SERVICE_MODULES` member is taken before `_crashed_case`. Compare it at unfault time, excluding
the names the harness rebinds on purpose (`_acquire_document`, `_rebuild_document`, the
dispatch-recorder names and `store._publish_exclusive`).

Add RED legs with stand-ins for `_bound_files_pinned`, `_first_refusal` and
`_RUN_BOUND_FILE_CHECKS`.

### KR44-02: Five one-line `_seal` spellings pass both JR44-02 tests, and the record calls the residue "beyond any static check" when entry has exactly one dynamic lookup (WARNING)

**File:**
- `tests/test_run_service_crash_matrix.py:5114-5140` (`_seal_references`), `:5143-5162` (the
  reference test) and `:5165-5183` (the sweep);
- `44-17-SUMMARY.md` ("Static limit ... beyond any static check");
- `44-17-PLAN.md`, planner's reading 4 and T-44-79.

**Issue.** The reference test counts names, attributes, aliases, declarations, definitions and the
exact constant `"_seal"`. Any key that is not that literal passes.

The SUMMARY reports the residue to the developer as unclosable by static means. That is not so:
- entry has one non-constant dictionary key: `namespace[predicate_name]` in `_first_refusal`
  (`run_service_entry.py:442`, measured by AST walk);
- entry has no `getattr`, `exec`, `eval` or `compile` call.

A static rule could therefore close every shape below: no `exec`, `eval`, `compile` or `getattr`
anywhere in entry, and every `globals()` or `vars()` subscript uses a constant key, except the one
allowlisted site. A runtime rule could also close every shape on a path the matrix reaches.

**Evidence (probe B, verbatim; source extended in memory through `Path.read_text`).**
```
N1 implicit concatenation vs reference test: AssertionError at ...:5162: assert len(found["strings"]) == pinned == expected == 14, (found, pinned, expected)
N2 bytes key decoded vs reference test: returned
N2 bytes key decoded vs existing pin: returned
N3 binary concatenation vs reference test: returned
N4 exec of a literal vs reference test: returned
N4 exec of a literal vs existing pin: returned
N5 upper-cased key vs reference test: returned
N6 f-string key vs reference test: returned
N7 vars() in a nested def vs reference test: AssertionError at ...:5162: ...
S4 bytes-decoded getattr in recovery vs sweep: returned
S5 dunder dict with computed key in recovery vs sweep: returned
```
B1-B4 fail as the plan says. N3 is the shape the SUMMARY names. N2, N4, N5, N6, S4 and S5 are the
same class, so none of them is a new defect in kind. The problem is that the developer was told no
static check can close them.

**Fix (additive).**
```python
DYNAMIC_LOOKUP_ALLOWLIST: Final[tuple[tuple[str, str], ...]] = (
    ("_first_refusal", "namespace[predicate_name]"),
)

def test_the_entry_module_has_no_dynamic_lookup_but_the_allowlisted_one() -> None:
    tree = ast.parse(Path(entry.__file__).read_text(encoding="utf-8"))
    found = []
    for function in ast.walk(tree):
        if not isinstance(function, (ast.FunctionDef, ast.ClassDef, ast.Module)):
            continue
        for node in ast.walk(function):
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in (
                "exec", "eval", "compile", "getattr", "__import__"
            ):
                found.append(("call", ast.unparse(node)))
            if isinstance(node, ast.Subscript) and not isinstance(node.slice, ast.Constant):
                if isinstance(node.value, (ast.Call, ast.Name, ast.Attribute)):
                    found.append((getattr(function, "name", "<module>"), ast.unparse(node)))
    ...  # assert the set of dynamic dict subscripts is exactly the allowlist
```
Alternatively, add a runtime test. Wrap `entry._seal` and record `(caller co_name, f_lineno)` for
every call across `observed_every_seal_source(...)`, the clean run, recovery and VERIFY. Then assert
each call lies inside a `_seal_call_sites()` span. The sited phantom already uses this frame
mechanism (`:3449-3460`). Add RED legs N2, N4, N5 and N6.

### KR44-03: The shard-ceiling projection subtracts a 125.55 s baseline from a shard figure recorded before the crash matrix existed (WARNING)

**File:**
- `$SP/44-17-shard-ceiling.py:11` (`BASELINE = 125.55`) and `:21` (`projected = recorded +
  (measured - BASELINE)`);
- `44-17-PLAN.md` T-44-82 (names this script as the mitigation);
- `tests/suite_shards.json` (shard-6 `seconds: 2923.06`).

**Issue.**
- `git log -S'2923.06' -- tests/suite_shards.json` gives `f632eedfac` (40-08, 2026-10-17).
- `tests/test_run_service_crash_matrix.py` was first added to shard-6's file list by `bd91dd2bf7`
  (44-08, 2026-10-24).

So 2923.06 contains no crash-matrix time at all. On its own basis, the projection should add the
whole 202.44 s, giving 3125.50, not 76.89 s. It also ignores every other shard-6 file added since
Phase 40: shard-6 grew from 2179 to 2389 ids (`44-FULL-SUITE.md`). The script's `PASS` therefore
does not test what T-44-82 says it tests.

The script also uses the faster of the two measured runs (202.44 s) and ignores 240.09 s.

**The conclusion still holds on sound figures.** `44-FULL-SUITE.md` measured shard-6 at
`1957.07s` at `424281070e`, when the crash-matrix estimate was `33.63` (`git show
424281070e:tests/suite_estimates.json`). 1957.07 + 240.09 − 33.63 = 2163.53, which is under 3600.

**Fix.** Anchor on the latest governed measurement and its contemporaneous estimate, and take the
maximum of the measured runs:
```python
ANCHOR_COMMIT, ANCHOR_SHARD_SECONDS = "424281070e", 1957.07   # 44-FULL-SUITE.md shard-6
anchor_estimate = json.loads(git_show(f"{ANCHOR_COMMIT}:tests/suite_estimates.json"))  # 33.63
measured = max(float(s) for s in re.findall(r"passed in ([\d.]+)s", runs_text))
projected = ANCHOR_SHARD_SECONDS + measured - anchor_estimate
```
State in the record that the recorded `suite_shards.json` figures predate the crash matrix.

## Info

### KR44-04: An empty directory created during sealing, and any write during the next invocation, pass the checked hook (INFO)

**File:** `tests/test_run_service_crash_matrix.py:3542-3548` (`_case_tree_bytes` lists files only),
`:3568-3579` (`_restore_case_tree` removes files only), `:4932-4937`.

**Issue.**
- **K6 (not disclosed).** A directory created by the sealing invocation is neither seen nor
  restored, so it reaches the next invocation.
- **K7.** A stray file written in the next invocation passes. This is the SUMMARY's limit I-3, and
  it is disclosed.

Neither changes any outcome in the matrix today.

**Evidence:**
```
K6 empty directory created in sealing, checked row 83: returned (0.4s)
K7 stray write in next invocation only, checked row 83 (I-3): returned (0.4s)
```

**Fix.** In a new `_case_tree_entries`, record every directory as `relative + "/"` mapped to `None`,
and use it in a new hook beside `_case_tree_bytes`. For I-3, wrap the next `_run` in
`drive_seal_row`'s checked copy with the same before/after measurement against an empty
entitlement.

### KR44-05: The wide snapshot is identity-only over eight modules. A transitive-module leak and an in-place mutation of `entry.PINNED_BOUND_FILE_SHA256S` pass, and the latter persists across tests (INFO)

**File:** `tests/test_run_service_crash_matrix.py:4808-4827`, `:4877-4890`.

**Issue.** `_rebindings_across` compares `vars(module)` values by identity. It cannot see:
- a rebinding in a module the run-service modules call into, for example
  `demo1a_assessment_package_writer`, which `demo3_fixture_run` uses (`:33`);
- an in-place mutation of a mutable module-level table.

`PINNED_BOUND_FILE_SHA256S` is a plain `dict` behind `Final`. If a fault pops a key, the hook
passes, and every later test in the process runs with one bound file unpinned.

**Evidence:**
```
   (transitive leak target: hayes_verify.demo1a_assessment_package_writer._atomic_write_bytes)
K9 transitive-module leak by the fault, checked row 79: returned (0.3s)
K10 in-place pin-table mutation by the fault, checked row 79: returned (0.4s)
```
The probe restored the key itself (`pin table unchanged: True`).

**Fix.**
- Snapshot every `sys.modules` entry whose name starts with `hayes_verify.`.
- Additionally keep `copy.deepcopy` of each dict, list or set module value in `RUN_SERVICE_MODULES`,
  and compare it with `==` in a new hook.
- Add K9 and K10 as RED legs.

### KR44-06: `test_each_fault_changes_only_its_entitled_case_files` repeats the checked completeness tests' measurement, and its one post-restore tree line has JR44-01's shape (INFO)

**File:** `tests/test_run_service_crash_matrix.py:4990-5010`; T-44-77b.

**Issue.** The nine full sealing invocations the test drives are the nine that the two checked
completeness tests (`:5012`, `:5056`) already drive through the same hook. That hook asserts
`_tree_change_problems == []` at `:4937`, so the test's own checks add little:
- `FAULT_SNAPSHOT["changed"] == FAULT_TREE_ENTITLEMENT[path]` (`:5007`) is implied by `:4937`
  whenever the comparator is real. Red-1 (iv) has to stub the comparator to separate them.
- `_case_tree_bytes(repository) == before` (`:5008`) runs after the restore. It checks the restorer,
  not src: the same shape JR44-01 found at `:3606`.
- The start-bytes loop (`:5000-5001`) iterates only the keys of `before`, so a file missing from the
  start is not seen.

T-44-77b credits this test with "the measurement taken before the restore". That measurement is the
hook's.

**Fix.**
- Credit the hook in the record.
- If the test is to add something of its own, assert `set(before) == {the case's expected file
  list}`.
- Its cost is small: the nine nodes took 0.18-0.34 s each, about 2.2 s in all (`kr44-durations.txt`, `13 passed, 286 deselected in 10.29s`).

### KR44-07: JR44-06's "no sound additive trim" conclusion holds, but one stated reason is wrong, and 44-17's own additions repeat work (INFO)

**File:** `44-17-SUMMARY.md` (JR44-06 bullet), `tests/suite_estimates.json:47-48`.

**Issue.**
- **The conclusion is right.** R44-59's Scope ("no existing test is removed or changed") rules out
  every trim of 44-15/44-16 nodes, and a conftest hook or module-level rebinding would change
  existing tests' behaviour without editing their lines.
- **One reason is wrong.** "Caching built starts is also unsound, because each run consumes its
  residue" is not correct. A cached pristine start copied per consumer (`shutil.copytree` of the
  store and repository roots) is sound. It is excluded by the Scope, not by soundness.
- **The new nodes repeat work** despite "designed not to repeat a check": KR44-06 and the
  acknowledged second drive of row 87.
- **The estimate is the faster run.** The committed estimate records the faster of the two measured
  runs (202.44 s against 240.09 s).

**Fix.** Correct the reason in the record, and record the slower run (or both) as the estimate
basis.

### KR44-08: The SUMMARY's blind spot I-2 is narrower than stated (INFO)

**File:** `44-17-SUMMARY.md` (hook limit I-2); `44-17-PLAN.md` planner's reading 1.

**Issue.** I-2 says a src write to the criteria file before `build_document` runs is masked in
`assembly_changed`. In leg K5, such a write, made right after the fault is installed, **failed at
`:4937`**:
- the run's bound-file chain (`run_service_entry.py:1158`) refuses the changed file before
  `build_document` is reached;
- so the fault's `b"{}"` write never happens, and the hook sees the src bytes.

The real blind spot is only a write made after the bound-file check and before the wrapper's own
write. This is a correction of record, not a defect.

**Fix.** Narrow the I-2 wording in any later record.

---

## Evidence files

Scratchpad: `C:/Users/OMack/AppData/Local/Temp/claude/C--temp-standars-hayes-verify/c49a8fc8-d0e9-461d-baa2-5ca1b5761f07/scratchpad/`

| Script | Output | Legs |
|---|---|---|
| `kr44-probe-a.py` | `kr44-probe-a.txt` | K0-K10 (JR44-01 variants, JR44-04) |
| `kr44-probe-b.py` | `kr44-probe-b.txt` | B1-B4, N1-N7, S1, S4, S5 (JR44-02) |
| `kr44-probe-c.py` | `kr44-probe-c.txt` | C1 (per-source plants), C2 (superseded) |
| `kr44-probe-c2.py` | `kr44-probe-c2.txt` | C3 (FINISH_SEAL plants), C4 (next-invocation plant) |
| `kr44-red-1.py`, `kr44-red-2.py` | `kr44-red-1.txt`, `kr44-red-2.txt` | executor RED re-runs; identical to `44-17-red-*.txt` |
| (pytest) | `kr44-durations.txt` | durations of the non-row 44-17 nodes |

Every script prints `entry module: C:\temp\standars\hayes-verify\src\hayes_verify\run_service_entry.py`
(T-1-28). I did not re-run gate (a) or the whole crash matrix.

_Reviewed: 2026-10-29_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
