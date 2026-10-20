---
phase: 42-run-store-persistent-lifecycle
plan: 08
subsystem: run-service store gates
tags: [gap-closure, re-verification-ruling-Q1, re-verification-ruling-Q2, SC3]
requires: [42-07]
provides:
  - SC3 no-delete gate gives tempfile ({mkstemp}) and pathlib ({Path}) the os attribute allowlist (ruling Q1)
  - rule (f) a literal namespace or getattr key `tempfile`/`pathlib` fails (ruling Q2)
  - fifteen committed plants (the seven ruled forms plus one per rule branch) and an in-memory load-bearing leg
affects: [tests/test_run_service_store_gates.py]
key-files:
  modified:
    - tests/test_run_service_store_gates.py
decisions:
  - "Five new flags, one per rule (d1, d2, d3, e, f), so each rule can be cleared on its own and is shown to be the only thing catching its plants"
  - "The load-bearing leg asserts armed == [expected] exactly (stronger than 'contains'), matching the pre-registration"
  - "Message names the module, not the alias, for d1/d2/e (`tempfile._shutil` for `t._shutil`), per the plan's expected strings; d3 names the loaded name"
metrics:
  completed: 2026-10-19
  tasks: 3
  commits: 1
---

# Phase 42 Plan 08: tempfile/pathlib attribute allowlist (re-verification rulings Q1/Q2) Summary

This applies the re-verification ruling Q1, "Allowlist, test-only (Recommended)", using tests only.
Any attribute, literal `getattr` key or `from`-import the store takes from `tempfile` other than
`mkstemp`, or from `pathlib` other than `Path`, now fails. The same goes for a star import, and for
a bound name loaded other than as an attribute's value or as a literal-key `getattr` first argument.
Ruling Q2, "Plan + rule f; accept O-2 (Recommended)", adds rule (f): a literal namespace or
`getattr` key `tempfile`/`pathlib` fails. Nothing under `src/`, `schemas/` or `.gitignore` changed.

## Baseline

- N0 (`git status --porcelain | wc -l`, full, before any edit): **268**.
- `git diff --cached --name-only` was empty, and `git diff --quiet -- src schemas .gitignore` exited 0.
- Gate file raw bytes before: LF 1518, CRLF 0. After: LF 1818, CRLF 0.
- CLAUDE.md (pre-modified in the tree) had sha256 `0555b210...` at baseline, and the same at commit.
- After the commit: **268**. With this uncommitted SUMMARY: 269.

## Commit

| Task | Commit | `git show --name-status HEAD` | `git show --numstat HEAD` |
|------|--------|-------------------------------|---------------------------|
| 1-3 (one commit, as planned) | `222a867a2a` | `M	tests/test_run_service_store_gates.py` | `300	0	tests/test_run_service_store_gates.py` |

0 deleted lines (T-42-56).

## RED (Task 1, plants only, before any rule existed)

Command: the plan's Task 1 `-k` selection. Result line, verbatim:

```
15 failed, 78 deselected in 1.01s
```

Every failure was an assertion, not a collection, import or name error:

```
E       assert 'module attribute outside the allowlist: tempfile._shutil' in []          (tempfile_shutil_copyfile)
E       assert 'module attribute outside the allowlist: tempfile._shutil' in []          (tempfile_shutil_move)
E       assert 'module import outside the allowlist: tempfile._shutil' in []             (from_tempfile_import_shutil_copy2)
E       assert 'module attribute outside the allowlist: tempfile._shutil' in []          (getattr_tempfile_shutil_copyfile)
E       assert 'module attribute outside the allowlist: tempfile.TemporaryDirectory' in [] (tempfile_temporarydirectory_rmtree)
E       assert 'module attribute outside the allowlist: pathlib.io' in []                (import_pathlib_io_fileio_w)
E       assert 'module attribute outside the allowlist: tempfile._io' in []              (tempfile_io_fileio_w)
E       assert 'module attribute outside the allowlist: tempfile._shutil' in []          (import_tempfile_as_t_shutil)
E       assert 'module attribute outside the allowlist: pathlib.io' in []                (import_pathlib_dotted_io_fileio_w)
E       assert "module loaded other than as an attribute's value: tempfile" in []        (tempfile_module_bound_to_a_name)
E       assert 'module import outside the allowlist: pathlib.io' in []                   (from_pathlib_import_io_fileio_w)
E       assert 'module import outside the allowlist: tempfile.*' in []                   (from_tempfile_import_star)
E       assert "module reached by a literal lookup key: 'tempfile'" in []                (globals_subscript_tempfile)
E       assert "module reached by a literal lookup key: 'tempfile'" in []                (namespace_name_subscript_tempfile)
E       assert "module reached by a literal lookup key: 'pathlib'" in []                 (getattr_key_pathlib)
```

(Each line is verbatim; the plant id in brackets comes from the paired `AssertionError: ('<id>', [])` line.)
The `tdd-red-evidence` gate cannot parse pytest, so this is recorded as real pytest output and no
TAP was synthesized.

## GREEN (Task 2)

- Gates file alone: `94 passed in 1.80s`, the pre-registered 78 + 15 + 1.
- Gates file plus `tests/test_lint_line_length_regression.py`: `102 passed in 3.64s`, EXIT=0.
- `test_the_store_offers_no_delete_and_no_overwrite` and
  `test_the_no_delete_gate_passes_a_clean_synthetic_store` passed. These are the real store and
  `_CLEAN_STORE`, and both read `[]`.
- Every pre-existing leg passed unedited: the R2 leg, both R3 legs, R4 and R5.

## Load-bearing leg (per-flag disarm, in memory, through the `monkeypatch` fixture parameter)

`test_the_module_allowlist_rules_are_load_bearing` PASSED. The delta audit reproduced it
independently by setting the module attributes in memory:

```
DISARM MODULE_ATTRIBUTE_RULE_ARMED: 7 plants, cleared all [] and armed all [expected]: True
DISARM MODULE_GETATTR_KEY_RULE_ARMED: 1 plants, cleared all [] and armed all [expected]: True
DISARM MODULE_LOADED_RULE_ARMED: 1 plants, cleared all [] and armed all [expected]: True
DISARM MODULE_FROM_IMPORT_RULE_ARMED: 3 plants, cleared all [] and armed all [expected]: True
DISARM MODULE_LOOKUP_KEY_RULE_ARMED: 3 plants, cleared all [] and armed all [expected]: True
```

The leg contains no `with ... as monkeypatch:` and no on-disk disarm, and no ImportError or moved
module was used as a RED.

## Delta audit (Task 2 step 6)

Script: `C:\Users\OMack\AppData\Local\Temp\claude\C--temp-standars-hayes-verify\b4fefe68-3295-4cb0-9cc3-63e0160e61e8\scratchpad\exec08\delta_audit.py`,
run with `./.venv/Scripts/python.exe -B -I`. Output, verbatim (the NEW lines are abridged here to
their verdicts; each read `cleared=[] armed=[<expected>] OK`):

```
T-1-28 gates: C:\temp\standars\hayes-verify\tests\test_run_service_store_gates.py
T-1-28 hayes_verify: C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py
plants: 78 (new 15)
GAIN getattr_join_non_os: +["module loaded other than as an attribute's value: tempfile"] -[] (expected kept: True)
GAIN getattr_fstring_non_os: +["module loaded other than as an attribute's value: tempfile"] -[] (expected kept: True)
GAIN getattr_bound_to_a_name_non_os: +["module loaded other than as an attribute's value: tempfile"] -[] (expected kept: True)
GAIN dunder_dict_non_os: +['module attribute outside the allowlist: tempfile.__dict__'] -[] (expected kept: True)
GAIN vars_of_tempfile_os: +["module loaded other than as an attribute's value: tempfile"] -[] (expected kept: True)
NEW <15 plants>: OK x15
real store: []
_CLEAN_STORE: []
SUMMARY gainers=5 lost=0 new_bad=0
```

These are exactly the five pre-registered gainers. No plant lost a problem. Their expected strings
are unchanged.

## Lint

- `./.venv/Scripts/python.exe -m ruff check tests/test_run_service_store_gates.py`: `All checks passed!`
- `./.venv/Scripts/python.exe -m ruff format --check tests/test_run_service_store_gates.py`: `1 file already formatted`
- `tests/test_lint_line_length_regression.py` passed in both the GREEN run and the phase run (see Deviations).

## Phase-file run (Task 3, background)

Before launch, no pytest process was running. The only venv Python was the long-lived `guard.py`
hook. The command was the plan's Task 3 command. Result, verbatim:

```
348 passed in 50.61s
EXIT=0
```

This matches the pre-registered 332 + 16 = 348. There were 0 FAILED/ERROR lines.
`test_the_store_offers_no_delete_and_no_overwrite`, `test_the_round_five_rules_are_load_bearing`
and `test_the_module_allowlist_rules_are_load_bearing` each appear as PASSED. The full suite was
not run, per the developer ruling.

## O-2: accepted, not caught

Per ruling Q2 in `42-RULINGS-VERIFICATION.md` ("Plan + rule f; accept O-2 (Recommended)"), the
five O-2 forms are **accepted under the restated T-42-52. The gate does not catch them**, and no
plant claims it does:

- `json.codecs.sys.modules['shutil']`
- `re.enum.sys.modules['shutil']`
- `tempfile.mkstemp.__globals__['_shutil']`
- `Path.__init__.__globals__['io'].FileIO(p, 'w')`
- `import os as o` followed by `globals()['o'].system(...)`

Their kind is accepted under the same row: reaching a module through `sys.modules`, `__globals__`
or another dunder chain, and an aliased key. The restatement is a threat-register row only, and this
plan changed no code for it.

## Deviations from Plan

**1. [Rule 1 - Bug] Over-length plant line wrapped before commit.** In the first GREEN run,
`test_no_tracked_python_file_carries_an_over_length_line` failed on my own Task 1 plant
`from_tempfile_import_star` (101 columns), against the plan's 100-column instruction. I wrapped the
line by hand with Edit; the plant text is unchanged. Ruff passed on the file, which again shows that
ruff passing is not the lint contract. This was found and fixed before the commit, so the commit
contains only the wrapped form.

**2. Rule (e) guard style.** The first draft had `assert module is not None`. Before any test ran,
I replaced it with an explicit `if module is None ... continue` guard, per the plan's instruction
to use no `assert` on input shapes.

Otherwise the plan was executed as written: all edits are additive (0 deleted lines), and no
existing assertion, plant, helper body or leg was edited.

## Threat surface

No new surface: the change is test-only. T-42-53..T-42-56 are mitigated by the named tests above.
T-42-52 is an accept row (ruling Q2).

## Self-Check: PASSED

- `tests/test_run_service_store_gates.py` contains `def test_the_module_allowlist_rules_are_load_bearing`.
- Commit `222a867a2a` exists on HEAD.
