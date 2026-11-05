---
phase: 49-contract-store-terminal-retained-hardening
plan: 03
subsystem: run-service entry gates and replay tests
tags: [D49-08, B-01, B-02, C-01, C-03, D-01, D-02, D-03, D-04, R49-02, HTRM-02, GC43B-IN-01, GC43B-IN-02, GC43C-IN-01, GC43C-IN-03, GC43D-IN-01, GC43D-IN-02, GC43D-IN-03, GC43D-IN-04]
requires: [49-02]
provides:
  - "the entry location gate also reads ImportFrom aliases and +-folded getattr/__import__ strings, by name (R49-02); 0 new hits at HEAD"
  - "the self-referential setitem leg replaced by an 8-pair plant matrix (D49-08 B-02, the only removed assertion)"
  - "leg 5 of the bindings test pins the non-dict, non-str and emptied-table branches"
  - "leg 6 of the R43-26 test runs all five residuals and shows demo3's refusal through _Counting"
affects: []
tech-stack:
  added: []
  patterns: ["in-memory RED via pytest.MonkeyPatch() undone in finally, run from a scratch script"]
key-files:
  created: []
  modified:
    - tests/test_run_service_entry_gates.py
    - tests/test_run_service_entry.py
    - tests/test_run_service_replay.py
decisions: []
metrics:
  completed: 2026-11-05
  tasks: 2
  files: 3
---

# Phase 49 Plan 03: Entry test self-evidence (D49-08) Summary

The entry location gate now sees a location name in two more spellings: an `ImportFrom` alias, and
a `getattr` / `__import__` string argument that folds across `+` to a `LOCATION_NAMES` member. Its
docstring says it reads names "by name" (R49-02). At HEAD the gate reports exactly the 15 measured
sites and 8 pairs, so both `MEASURED_` constants are byte-unchanged. The self-referential `setitem`
leg is replaced by a plant matrix over all 8 `MEASURED_LOCATION_READS` pairs.

In `test_the_document_bindings_check_is_load_bearing`, leg 5 now plants a non-dict binding, a
non-str sha256 and an emptied `PINNED_BOUND_FILE_SHA256S`. The leg-2 comment of
`test_the_bound_file_recheck_is_load_bearing` now says what that leg proves. In the R43-26 test,
leg 6 runs all five residuals and asserts through `_Counting` that demo3 refused with each
residual's cause. Leg 5 also asserts `_bound_files_unchanged`, and the docstring names T-43-95.

**No stop occurred.** Every measured figure matches 49-PREREGISTRATION.md § D and this plan's
pre-registered figures, and no test failed. F-items made: none (R49-01). The only removed
assertions are B-02's two. No file under `src/` or `schemas/` changed.

## Baseline

- `P0` = `b40d35b0eb`, equal to the dispatch.
- `N0` = `268` (`git status --porcelain | wc -l`), equal to the dispatch. Venv python processes
  before start: `0`.
- Backups in `$SP` (sha256 equal to the P0 file in each case):
  - `test_run_service_entry_gates.py.bak` `b9ba6b4a1a1a4f514c55a57ca4753d4d8cedb1c699da9f314082f24bc3e916d9`
  - `test_run_service_entry.py.bak` `65f64eee7dc51c4898fe225c214e6b2a413ed8be97d95443391bf7fe5357d570`
  - `test_run_service_replay.py.bak` `1838f683ed706b8c6793e22f7bbb007b379a5bb9124ecf779a545e04abc042e6`

`$SP` = `C:\Users\OMack\AppData\Local\Temp\claude\C--temp-standars-hayes-verify\f94c4009-e147-462f-8f4a-cafd953e9b5c\scratchpad\49-03`.

## Commits

| Task | Commit | Message | `git show --name-status --format= HEAD` |
|---|---|---|---|
| 1 | `1892a827bb` | test(49-03): the location gate reads aliases and folded getattr strings by name; plant every pinned pair (D49-08 B-01, B-02; R49-02) | `M tests/test_run_service_entry_gates.py` |
| 2 | `26977ec75d` | test(49-03): pin the bindings guard branches, every residual and demo3's refusal (D49-08 C-01, C-03, D-01..D-04) | `M tests/test_run_service_entry.py`, `M tests/test_run_service_replay.py` |

These checks held after both commits:
- the porcelain count was `268`;
- `git diff --quiet HEAD -- .planning/STATE.md` gave `STATE_EXIT=0` before each commit;
- template rule 9: `git diff --quiet -- pyproject.toml src schemas contracts .gitignore` gave
  `EXIT=0`, and `ls conftest.py tests/conftest.py tests/__init__.py 2>&1 | grep -vc "No such file"`
  printed `0`;
- S7: `sha256sum CLAUDE.md` printed `0555b210993a59cbdf2af2c248f449beafb569dac78bc742e3285ca30a7d3ee2`,
  and both `CLAUDE.md` and `tests/demo3_run_request_draft.py` showed ` M`.

Neither S7 file was ever staged, and neither commit deleted a file. Writing this SUMMARY (left
untracked for the orchestrator) brings the porcelain count to 269 = N0 + 1.

## Task 1: the location gate (B-01, B-02)

### (A) Measurement before any edit: `$SP/p49-03-locgate.py`

The script asserts by path that `hayes_verify` resolves to this repository's `src` (T-1-28), and it
imports `LOCATION_NAMES`, `MEASURED_CLOSURE` and `first_party_closure_paths` from the gate file. It
walks the closure and asserts that the 17 non-entry modules equal `MEASURED_CLOSURE`. The scan runs
over all 18 modules, the entry included, which is a superset of the 17. For each module it collects:
- every `ast.ImportFrom` alias whose name is in `LOCATION_NAMES`;
- every bare-name `getattr` call's second argument and every `__import__` call's first argument,
  folded by `fold`, which reads a str `Constant`, or an `Add` `BinOp` of two foldable operands, and
  gives None for anything else, with no `eval`.

It exits non-zero unless the result is `[]`, `[]`, `3`. Output, `$SP/p49-03-locgate.txt`, exit 0:

```
closure modules: 18 non-entry: 17
[]
[]
3
any-string detail: [('hayes_verify.demo1a_assessment_package_writer', 'st_reparse_tag', 160), ('hayes_verify.demo1a_assessment_package_writer', 'winerror', 189), ('hayes_verify.run_service_store', 'st_reparse_tag', 178)]
MATCHES_PREREGISTRATION
```

This equals 49-PREREGISTRATION.md § D: 0 alias hits, 0 folded hits, and 3 any-string calls
(`st_reparse_tag` ×2, `winerror` ×1), which are not hits under R49-02.

### (B)-(D) Edits

- `_folded_string` and `_indirect_location_nodes(tree, names)` were added. They are used only by
  `module_location_reads` and `module_location_sites`. `_named_reads` and
  `environment_variable_reads` are byte-unchanged.
- The module docstring's SC5 bullet gained the "by name" qualification. Nothing in `tests/` pins
  the old text (grep, S11).
- A new test was added: `test_the_location_gate_reports_aliased_and_dynamic_spellings`. It has
  three plants:
  - the `from os.path import realpath` plant and the `getattr(Path("b"), "abs" + "olute")()` plant
    each grow the store copy's sites by exactly `(module, name, planted_line)`, with `_named_reads`
    equal to the clean copy's;
  - the `getattr(_x, "st_reparse_tag")` plant gains no site.
- `test_the_location_site_gate_is_load_bearing` lost its `monkeypatch` parameter, which became
  unused, and gained a docstring and the 8-pair matrix (`assert ran == 8`).

### B-02: every removed line (`git diff -U0 P0 HEAD -- tests/test_run_service_entry_gates.py`, the `-` lines)

```
-  `(module, name)` pairs (GC43-WR-02).
-    return _named_reads(paths, LOCATION_NAMES)
-def test_the_location_site_gate_is_load_bearing(monkeypatch, tmp_path: Path) -> None:
-
-    def collapsed(paths: dict[str, Path]) -> list[tuple[str, str, int]]:
-        return sorted({(module, found, 0) for module, found in module_location_reads(paths)})
-
-    monkeypatch.setitem(globals(), "module_location_sites", collapsed)
-    assert module_location_sites(planted) == module_location_sites(clean)
-    monkeypatch.undo()
-    assert module_location_sites(planted) != module_location_sites(clean)
```

Three of these lines are not removals of content:
- the first is the docstring line, re-emitted with the qualification appended;
- the second is the old one-line body of `module_location_reads`, replaced by the widened body;
- the third is the `def` line, re-emitted without `monkeypatch`.

The rest is the authorized setitem leg, with its two blank lines. The line
`assert module_location_sites(clean) == measured` that followed the leg is kept.

### Task 1 acceptance

- Removed lines containing `assert`: `2`. Lines with `setitem(globals()`: `1`.
- Hunks: `-18`, `-207,0`, `-210`, `-222,0`, `-516`, `-531,8` and `-540,0`. None falls inside the
  `MEASURED_LOCATION_READS` / `MEASURED_LOCATION_SITES` constants (P0 lines 96-124).
- `grep -c "by name"` = `3`. `grep -c "eval("` = `0` at P0 and `0` at HEAD.
- `ruff check tests/test_run_service_entry_gates.py`: `All checks passed!`. No line is over 100
  columns, and the file holds no CR, no tab and no non-ASCII byte.
- `$SP/r49-03-t1.txt`: the gate file plus `tests/test_run_service_retained_closure.py`, which
  imports `module_location_reads`, gave `24 passed in 16.31s`, with 0 failed and 0 errors. These
  tests have PASSED lines:
  - `test_the_location_gate_reports_aliased_and_dynamic_spellings`
  - `test_the_location_site_gate_is_load_bearing`
  - `test_the_entry_closure_reads_no_environment_variable`
- In-memory RED (`$SP/p49-03-red.py`, output `$SP/p49-03-red.txt`): `_indirect_location_nodes` was
  rebound to return `[]` through `pytest.MonkeyPatch()`, undone in `finally`. With the rebinding the
  new test fails at its own `alias` assertion; restored, it passes. Output:
  `armed -> PASS`, `disarmed -> AssertionError: alias`, `RED_OBSERVED`.
- S8: `tests/test_lint_line_length_regression.py` after the commit: `8 passed in 3.05s`.

## Task 2: bindings plants, recheck comment, residual legs

### D-02 measurement: `$SP/r49-03-legs.txt`

Selected by node id:
`tests/test_run_service_replay.py::test_a_bound_file_change_that_makes_demo3_refuse_seals_changed_during_run`
PASSED, `1 passed in 6.11s` (call 5.65s). For each residual, leg 6 asserts the observed values
below. The test passed, so each observed value equals the pre-registered prediction:

| # | residual (file, bytes, seam) | observed `(reason_code, cause_code)` | replay over the pinned tree | `_Counting.refusals` |
|---|---|---|---|---|
| 0 | CRITERIA_RULING_RECORD.json, `{}`, `_read_bound_inputs` | (`SVC_BOUND_FILES_CHANGED_DURING_RUN`, None) | `()` | `["BOUND_INPUT_UNREADABLE"]` |
| 1 | CRITERIA_RULING_RECORD.json, `not json`, `_read_bound_inputs` | (`SVC_BOUND_FILES_CHANGED_DURING_RUN`, None) | `()` | `["BOUND_INPUT_UNREADABLE"]` |
| 2 | PER_CONTROL_DESIGN_RECORD.json, `{}`, `_read_bound_inputs` | (`SVC_BOUND_FILES_CHANGED_DURING_RUN`, None) | `()` | `["BOUND_INPUT_UNREADABLE"]` |
| 3 | transient PermissionError, `_read_bound_inputs` | (`SVC_BOUND_FILES_CHANGED_DURING_RUN`, None) | `()` | `["BOUND_INPUT_UNREADABLE"]` |
| 4 | FIXTURE_RUN_PACKAGE.schema.json, `{"type": "array"}`, `_document_valid` | (`SVC_BOUND_FILES_CHANGED_DURING_RUN`, None) | `()` | `["DOCUMENT_SCHEMA_INVALID"]` |

In the same run, leg 5's new `entry._bound_files_unchanged(repository_root)` assertion held for all
five residuals.

### Task 2 acceptance

- `$SP/r49-03-t2.txt` gave `59 passed in 36.96s`, with 0 failed and 0 errors. These tests have
  PASSED lines:
  - `test_a_bound_file_change_that_makes_demo3_refuse_seals_changed_during_run`
  - `test_the_document_bindings_check_is_load_bearing`
  - `test_the_bound_file_recheck_is_load_bearing`
- Removed lines containing `assert` over the two files (P0..HEAD): `0`. Four lines were removed,
  and none holds an assert:
  - the docstring's last line, re-emitted with the D-04 sentence appended;
  - the `residual_run` `def` line, which gained `counting=None`;
  - the leg-6 `for` line;
  - the leg-6 `residual_run(...)` argument line, now one argument per line.
- `grep -c "T-43-95" tests/test_run_service_replay.py` = `2` (P0: `1`).
- `grep -c 'PINNED_BOUND_FILE_SHA256S", {}' tests/test_run_service_entry.py` = `1`.
- `git grep -n "as monkeypatch"` over both files printed nothing.
- `ruff check` over both files: `All checks passed!`. No line is over 100 columns, and neither file
  holds a CR, a tab or a non-ASCII byte.
- `git diff --quiet P0 HEAD -- src schemas .planning/phases/43-terminal-records-the-run-entry`
  gave `EXIT=0`.
- Nothing in `tests/` pins the edited comment or docstring text: the only grep hits for 30-character
  substrings were the files themselves (S11).

Task 2 has no on-disk or in-memory RED. The C-01 plants pin existing `src` guard branches, and the
only way to disarm those is an on-disk `src` edit, which S9 and the permitted paths rule out. The
D-01 counter assertion is an equality with each residual's named cause.

## Plan-end runs

Runtime note: these durations were measured after the workstation move. They are not comparable
with earlier phases and are not pass/fail figures.

| Run | Output | Final summary line |
|---|---|---|
| every `tests/test_run_service_*.py`, `-rA` | `$SP/r49-03-all.txt` | `1393 passed in 632.05s (0:10:32)` (15:43:18-15:53:51 UTC) |
| `test_the_recorded_collected_counts_sum_and_clear_the_ast_floor` + `tests/test_lint_line_length_regression.py` | `$SP/r49-03-floor.txt` | `9 passed in 5.21s` |
| S13 floor command | - | `1646` |

The run-service set has 0 failed and 0 errors. 1393 is 49-02's reported 1392 plus the one new test.
The floor is 1646, equal to the plan's target: 1645 plus the one new function, at most 1735. No
python process was running at the end.

## HEAD file:line of each D49-08 item (for 49-06's record)

- **B-01 (GC43B-IN-01)**
  - `tests/test_run_service_entry_gates.py:18`: the docstring qualification.
  - `:211` `_folded_string` and `:223` `_indirect_location_nodes`.
  - `:563` `test_the_location_gate_reports_aliased_and_dynamic_spellings`.
- **B-02 (GC43B-IN-02)**: `tests/test_run_service_entry_gates.py:597`
  `test_the_location_site_gate_is_load_bearing`, matrix loop at `:620`.
- **C-01 (GC43C-IN-01)**: `tests/test_run_service_entry.py:1058`
  `test_the_document_bindings_check_is_load_bearing`, plants at `:1160` and `:1169`-`:1170`.
- **C-02 (GC43C-IN-02, recorded by 49-06, not made here)**: the T-43-88 evidence is leg 4 of
  `test_a_bound_file_change_that_makes_demo3_refuse_seals_changed_during_run`, at
  `tests/test_run_service_replay.py:677`.
- **C-03 (GC43C-IN-03)**: `tests/test_run_service_entry.py:1035`-`:1036`, the leg-2 comment of
  `test_the_bound_file_recheck_is_load_bearing` (`:987`).
- **D-01 (GC43D-IN-01)**: `tests/test_run_service_replay.py:710` (`counting=None`) and `:776`
  (`counting.refusals == [cause]`).
- **D-02 (GC43D-IN-02)**: `tests/test_run_service_replay.py:762`, where the leg-6 loop covers all
  five residuals.
- **D-03 (GC43D-IN-03)**: `tests/test_run_service_replay.py:749`.
- **D-04 (GC43D-IN-04)**: `tests/test_run_service_replay.py:611`, the docstring sentence.

## Deviations from Plan

There are three small departures from the plan's letter, and none is a stop:
1. The Task 1 run (`r49-03-t1.txt`) also included `tests/test_run_service_retained_closure.py`.
   That file imports the widened `module_location_reads`, so the run is a superset of the plan's
   verify command.
2. The measurement script scanned all 18 closure modules, the entry included, a superset of the 17
   named in § D, and still printed `[]`, `[]`, `3`.
3. An in-memory RED for Task 1 was added from a scratch script. No repository file was involved.

There were no auto-fixes, and nothing was found outside the permitted paths.

## Known Stubs

None.

## Threat Flags

None. The plan's threat model covers the change: T-49-09, T-49-26, T-49-27 and T-49-28 are
mitigated by the named tests and counts above, and T-49-14 by the floor of 1646.

## Self-Check: PASSED

- The three modified files exist. Commits `1892a827bb` and `26977ec75d` are in `git log`.
- Every scratch output named above is in `$SP`.
