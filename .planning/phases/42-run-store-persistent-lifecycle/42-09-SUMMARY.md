---
phase: 42-run-store-persistent-lifecycle
plan: 09
subsystem: run-service store gates
tags: [gap-closure, round-6-ruling, SC3, LIFE-04]
requires: [42-08]
provides:
  - rule (g) the store may import only at module level; any import in a class or function body (sync or async) fails, allowlisted names included (R6-WR42-01, R6-WR42-02)
  - "'open' joins EXACT_MUTATING_NAMES, so a literal getattr/namespace key or dispatch-row entry 'open' fails (R6-WR42-03)"
  - eight committed plants and the in-memory round-six load-bearing leg
affects: [tests/test_run_service_store_gates.py]
key-files:
  modified:
    - tests/test_run_service_store_gates.py
decisions:
  - "O-1: rule (g) is its own entry point (module_level_import_problems), not wired into record_mutation_problems; wiring it would break three exact-equality assertions in the 42-08 leg"
  - "O-2: 'open' is added by changing the one EXACT_MUTATING_NAMES definition line, not via a separate set"
  - "The round-six leg asserts armed == [expected] exactly, cleared == [], and restored == [expected] for each check"
metrics:
  completed: 2026-10-19
  tasks: 3
  commits: 1
---

# Phase 42 Plan 09: module-level imports only (rule g) and exact name 'open' (round-6 ruling) Summary

This applies the round-6 ruling, "Close all 3 test-only, then close (Recommended)"
(`42-RULINGS-REVIEW-6.md`), using tests only. Rule (g) says any `import` or `from ... import`
whose nearest enclosing class or function is a class body, or a sync or async function body,
fails. That closes R6-WR42-01 and R6-WR42-02. `open` joins the literal getattr exact-name list,
which closes R6-WR42-03. Nothing under `src/`, `schemas/` or `.gitignore` changed, and no other
file changed.

## Baseline

- N0 (`git status --porcelain | wc -l`, full, before any edit): **268**.
- `git diff --cached --name-only` was empty, and `git diff --quiet -- src schemas .gitignore` exited 0.
- Gate file raw bytes before: LF 1818, CRLF 0. After: LF 1992, CRLF 0.
- CLAUDE.md (pre-modified in the tree) had sha256 `0555b210...3d7ee2` at baseline, and the same
  at commit. `.planning/STATE.md` had sha256 `b84a16ca...4021859` at baseline and at commit, so the
  context-monitor hook did not rewrite it.
- After the commit: **268**. With this SUMMARY: 269 if uncommitted, 268 once committed.

## Commit

| Task | Commit | `git show --name-status HEAD` | `git show --numstat HEAD` |
|------|--------|-------------------------------|---------------------------|
| 1-3 (one commit, as planned) | `ea5e11cf93` | `M	tests/test_run_service_store_gates.py` | `175	1	tests/test_run_service_store_gates.py` |

`git show -U0 HEAD`'s single removed line is the old definition (T-42-60):

```
-EXACT_MUTATING_NAMES: Final[frozenset[str]] = BANNED_CALLS | {_UNLINK, _REMOVE_TEMPORARY}
```

Its replacement is `... | {_UNLINK, _REMOVE_TEMPORARY, _OPEN}` (97 columns), under one new comment line
citing R6-WR42-03.

## RED (Task 1, plants and an empty rule (g) contract, before any scan or `_OPEN` in the set)

The plan's `-k` expression, `"class_body_import or function_body_import or getattr_path_open_w"`,
gave `7 failed, 95 deselected`. "function_body_import" is not a substring of
`function_body_from_tempfile_import_mkstemp`, so that plant was deselected; see Deviations. The
same run with `or function_body_from` added gave this result line, verbatim:

```
8 failed, 94 deselected in 1.08s
```

Every failure was an assertion, not a collection, import or name error:

```
E       assert "exact mutating lookup: 'open'" in []
E       assert 'import in a class body: tempfile' in []
E       assert 'import in a class body: tempfile as t' in []
E       assert 'import in a class body: pathlib as p' in []
E       assert 'import in a class body: os as o' in []
E       assert 'import in a function body: os' in []
E       assert 'import in a function body: tempfile.mkstemp' in []
E       assert 'import in a function body: os' in []
```

The whole gate file at that point read `8 failed, 94 passed in 4.66s`, so every pre-existing test
still passed.

## GREEN (Task 2)

- Gate file plus `tests/test_lint_line_length_regression.py`: `113 passed in 8.23s` (pre-registered 113).
- Gate file alone: `105 passed in 3.10s` (pre-registered 105 = 94 + 1 + 7 + 2 + 1).

## Leg evidence: per-check disarm, in memory only

`test_the_round_six_rules_are_load_bearing(tmp_path, monkeypatch)` passes. "Reads" means
`record_mutation_problems(p) + module_level_import_problems(p)`. Every disarm goes through the
`monkeypatch` fixture parameter on `sys.modules[__name__]`. There is no `with ... as monkeypatch:`,
no on-disk edit and no moved module.

- **Rule (g).** All seven plants, looked up by name, read exactly `[expected]` while armed. With
  `MODULE_LEVEL_IMPORT_RULE_ARMED` set False alone, each reads `[]`. Set back to True, each reads
  `[expected]` again.
- **WR-03.** `getattr_path_open_w` reads exactly `["exact mutating lookup: 'open'"]`. With
  `EXACT_MUTATING_NAMES` set to the captured original minus `_OPEN`, it reads `[]`. Once the
  captured original object is restored, it reads `[expected]` again.

The scratch delta audit reproduced the same per-check results independently (below).

## Delta audit (Task 2 step 6)

Script `C:\Users\OMack\AppData\Local\Temp\claude\C--temp-standars-hayes-verify\b4fefe68-3295-4cb0-9cc3-63e0160e61e8\scratchpad\exec09\audit09.py`,
run with `./.venv/Scripts/python.exe -B -I`, EXIT=0. Output, verbatim:

```
T-1-28 gates: C:\temp\standars\hayes-verify\tests\test_run_service_store_gates.py
T-1-28 hayes_verify: C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py
MUTATION_PLANTS: 79 MODULE_LEVEL_IMPORT_PLANTS: 7
--- 'open' delta over MUTATION_PLANTS (without vs with)
DELTA getattr_path_open_w [] -> ["exact mutating lookup: 'open'"]
changed: 1 ['getattr_path_open_w'] lost: 0
--- rule (g) over MUTATION_PLANTS
G-HIT import_os_as_o_system ['import in a function body: os as o']
G-HIT import_os_path_as_p_os_system ['import in a function body: os.path as p']
G-HIT pathlib_os_system ['import in a function body: pathlib']
G-HIT import_pathlib_io_fileio_w ['import in a function body: pathlib']
G-HIT import_tempfile_as_t_shutil ['import in a function body: tempfile as t']
G-HIT import_pathlib_dotted_io_fileio_w ['import in a function body: pathlib._local']
rule (g) non-empty on existing plants: 6
--- rule (g) and record gate over MODULE_LEVEL_IMPORT_PLANTS
class_body_import_tempfile_shutil_copyfile record: [] armed: ['import in a class body: tempfile'] cleared: [] restored: ['import in a class body: tempfile'] OK
class_body_import_tempfile_as_t_shutil_move record: [] armed: ['import in a class body: tempfile as t'] cleared: [] restored: ['import in a class body: tempfile as t'] OK
class_body_import_pathlib_as_p_fileio_w record: [] armed: ['import in a class body: pathlib as p'] cleared: [] restored: ['import in a class body: pathlib as p'] OK
class_body_import_os_as_o_system record: [] armed: ['import in a class body: os as o'] cleared: [] restored: ['import in a class body: os as o'] OK
function_body_import_os record: [] armed: ['import in a function body: os'] cleared: [] restored: ['import in a function body: os'] OK
function_body_from_tempfile_import_mkstemp record: [] armed: ['import in a function body: tempfile.mkstemp'] cleared: [] restored: ['import in a function body: tempfile.mkstemp'] OK
async_function_body_import_os record: [] armed: ['import in a function body: os'] cleared: [] restored: ['import in a function body: os'] OK
--- WR-03 plant per-check disarm
armed: ["exact mutating lookup: 'open'"] cleared: [] restored: ["exact mutating lookup: 'open'"] OK
--- real store and _CLEAN_STORE
without open store record: [] clean record: []
with open store record: [] clean record: []
store rule (g): [] clean rule (g): []
```

This matches the pre-registration:
- Only `getattr_path_open_w` changes, and nothing is lost: 0 of the 78 pre-existing plants change.
- Rule (g) reads non-empty on exactly the six pre-registered existing plants.
- Each of the seven new plants reads exactly `[expected]`.
- The real store and `_CLEAN_STORE` read `[]` under both gates.

## Lint (Task 3)

```
./.venv/Scripts/python.exe -m ruff check tests/test_run_service_store_gates.py         -> All checks passed!
./.venv/Scripts/python.exe -m ruff format --check tests/test_run_service_store_gates.py -> 1 file already formatted
```

The line-length regression file passed in both the GREEN run and the phase run.

## Phase-file run (background)

Run of `tests/test_run_service_*.py`, `tests/test_demo1a_profile_boundaries.py`,
`tests/test_demo1b_consumption_record.py` and `tests/test_lint_line_length_regression.py`, launched
after confirming that no other test process was running:

```
359 passed in 134.78s (0:02:14)
EXIT=0
```

There were 0 FAILED/ERROR lines (pre-registered 359 = 348 + 11). `test_the_store_offers_no_delete_and_no_overwrite`,
`test_the_store_imports_only_at_module_level`, `test_the_module_allowlist_rules_are_load_bearing`
and `test_the_round_six_rules_are_load_bearing` each appear as PASSED. The full suite was not
run (developer ruling).

## What this plan states

- **Rule (g) is its own entry point (O-1).** `module_level_import_problems` is not wired into
  `record_mutation_problems`. Three 42-08 plants (`import_pathlib_io_fileio_w`,
  `import_tempfile_as_t_shutil`, `import_pathlib_dotted_io_fileio_w`) carry a function-body import.
  Wiring rule (g) in would make each read two problems, which breaks the exact `== [expected]`
  assertions of `test_the_module_allowlist_rules_are_load_bearing`, and this plan may not edit
  them. Instead, `test_the_store_imports_only_at_module_level` gates the real store by name.
- **R6-IN42-01..03 are left as recorded.** This plan adds no allowlist pin and no per-scope keying.
  In particular, a module-level `import pathlib.<sub> as P` is still untracked: rule (g) catches
  only nested imports.
- **Renamed `open` stays accepted under T-42-52, per T-42-59.** A rebinding (`w = Path.open`,
  `o = open`, then a write through `w`/`o`) is still beyond the gate, and code review guards it.
  The literal-key form is now caught (T-42-58).
- `BANNED_CALLS`, `literal_lookup_problems` and `_dispatch_problems` are untouched. A
  dispatch-tuple row `open` now fails too, because `_dispatch_problems` reads the same set (O-2).

## Deviations from Plan

**1. [Rule 3 - Blocking] The RED `-k` expression missed one plant.**
- **Found during:** Task 1.
- **Issue:** The plan's `-k "class_body_import or function_body_import or getattr_path_open_w"`
  does not match `function_body_from_tempfile_import_mkstemp`, a plant id the plan itself
  prescribes. It gave `7 failed, 95 deselected` against a done criterion of `8 failed, 94 deselected`.
- **Fix:** Reran with `or function_body_from` added, which gave `8 failed, 94 deselected`. No plant id
  was renamed. The whole-file run (`8 failed, 94 passed`) confirms the count independently.
- **Files modified:** none beyond the plan.

**2. Line-length fix before RED.** The async plant first went to 103 columns on one line. I split
it into `+` continuations, in the same shape as the other plants, before the RED run that counts.

**3. Small additive helper.** The leg uses a new helper, `_round_six_reads(path)`, which is
`record_mutation_problems + module_level_import_problems` and is the plan's definition of
"reads". It is new code; no existing helper was edited, and `_write_plants` is unchanged.

There were no other deviations. No existing assertion, plant, leg, helper body or comment was edited.

## Self-Check: PASSED

- FOUND: `tests/test_run_service_store_gates.py` contains `def test_the_round_six_rules_are_load_bearing`.
- FOUND: commit `ea5e11cf93`, which touches only the gate file with 1 deletion.
- Porcelain after the commit: 268, which equals N0.
