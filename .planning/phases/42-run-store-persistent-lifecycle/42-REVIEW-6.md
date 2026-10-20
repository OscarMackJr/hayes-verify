---
phase: 42-run-store-persistent-lifecycle
reviewed: 2026-10-20T01:03:42Z
depth: standard
files_reviewed: 1
files_reviewed_list:
  - tests/test_run_service_store_gates.py
findings:
  critical: 0
  warning: 3
  info: 3
  total: 6
status: issues_found
---

# Phase 42: Code Review Report (round 6, focused on plan 42-08)

**Reviewed:** 2026-10-20T01:03:42Z
**Depth:** standard (one commit, `222a867a2a`, +300/-0, `tests/test_run_service_store_gates.py`)
**Files Reviewed:** 1
**Status:** issues_found

## Summary

This review covers commit `222a867a2a` (plan 42-08) against two rulings in
`42-RULINGS-VERIFICATION.md`. Q1, "Allowlist, test-only": tempfile is allowed `{mkstemp}` and
pathlib `{Path}`, and "any attribute the store takes from them that isn't on the list fails". Q2 adds
rule (f), and it extends the T-42-52 accept to the five O-2 forms and their kind (sys.modules,
`__globals__` or another dunder chain, an aliased key).

How the claims were checked:
- Every claim was reproduced with `./.venv/Scripts/python.exe -B -I`. The probes imported the
  committed gates module and asserted that it and `hayes_verify` resolve inside this repository
  (T-1-28).
- Each probe form was appended to `_CLEAN_STORE` through the module's own `_appended`, then judged by
  `record_mutation_problems`. `closure_problems` and `first_party_imports` were also run on each.
- Scripts: `...\scratchpad\review6\probe.py`, `legs.py` and `bfs.py`. Plants were written only under
  the scratchpad.
- One pytest process ran (the gates file), with no `--basetemp`.

### What holds

- **Real store and clean store.** `record_mutation_problems(STORE_MODULE) == []`. The gates file
  gives `94 passed in 1.80s`, EXIT=0, which includes
  `test_the_no_delete_gate_passes_a_clean_synthetic_store`.
- **No existing rule weakened.** All 78 `MUTATION_PLANTS` entries (63 old, 15 new) still contain their
  expected problem (`missing expected: []`). Every existing leg passes unedited. The only change to
  existing code paths is five appended `problems.extend(...)` lines. The `os`/`_os` carve-outs in
  d1, d2 and e change only which rule reports a problem, because (b) and the R5 key rule stay armed.
- **Flags are load-bearing, and the leg is not vacuous.**
  - Each new flag is read by exactly one function, checked by AST.
  - I replaced each rule function in memory by one that returns `[]`. The leg's armed `== [expected]`
    check then fails on 7/7, 1/1, 1/1, 3/3 and 3/3 plants. So deleting a wiring line or gutting a
    rule turns the leg red.
  - Removing the d3 getattr exemption gives plant 4
    `['module attribute outside the allowlist: tempfile._shutil', "module loaded other than as an
    attribute's value: tempfile"]`, which the exact-equality check also catches.
  - `_write_plants` raises `KeyError` on a missing plant name, so an emptied row cannot pass silently.
- **Plain forms fire.**
  - These give the expected problems: walrus `(t := tempfile)._shutil`, a default parameter
    `t=tempfile`, `except tempfile._shutil.Error`, `getattr(tempfile, '_shu' + 'til')`, a non-literal
    `getattr(tempfile, n)`, `tempfile.gettempdir()` and `from pathlib import PurePath`.
  - `getattr(tempfile, 'mkstemp')` and `pathlib.Path(p)` correctly read `[]`.
- **Attribute-chain reach.** A BFS over non-dunder module-valued attributes from every store import
  root, plus `Path`'s MRO, found two kinds of chain:
  - routes that go through `tempfile`, `os`/`_os` or `sys`: `tempfile._shutil`/`_io`/`_os`/`_sys`,
    `os.sys`, `typing.sys`, `re.enum.sys` and `Path._flavour` (ntpath, which exposes only `os`,
    `sys`, `stat` and `genericpath`);
  - routes that end in `builtins`/`codecs`, whose `open` the record gate and the closure gate both
    catch.

  No first-party module re-exports `tempfile` or `pathlib`.

The misses below are all in binding forms that the name-keyed rules never see.

## Warnings

### R6-WR42-01: A tempfile/pathlib import in a class body escapes all five rules. This is class (a): inside Q1's words, and missed

**File:** `tests/test_run_service_store_gates.py:750-765` (`_module_bound_names`), `:783-801` (d1)

**Issue:** d1, d2 and d3 match only an `ast.Name` whose id is an import-bound name. An `import
tempfile [as t]` inside a class body binds a class attribute. It is then reached as `H.t._shutil`,
an attribute whose value is another `Attribute`, not a `Name`, so no rule sees it. That form is an
attribute the store takes from tempfile, off the list, through a plain attribute chain. It uses no
dunder, no `sys.modules` and no namespace key, so it is outside the Q2 accept as worded. Reproduced:

| Form (appended in `def extra(path, fd, other):`) | record | closure dynamic |
|---|---|---|
| `class H:` / `import tempfile` / `H.tempfile._shutil.copyfile(other, path)` | `[]` | none |
| `class H:` / `import tempfile as t` / `H.t._shutil.move(other, path)` | `[]` | none |
| `class H:` / `import pathlib as p` / `def go(self, q): self.p.io.FileIO(q, 'w')` | `[]` | none |
| control `os.remove(path)` | 3 problems | — |

At runtime, in a scratch directory, the second form's copy variant
(`H.t._shutil.copyfile(other, path)`) replaced a record's bytes: `b'ORIGINAL'` became `b'CLOBBER'`.

An import in a class body is unusual. The developer may judge it to be deliberate obfuscation, but
the R4/Q2 accept wording does not name it.

**Fix (test-only, additive):** add a rule (g) behind its own flag. It fails any `import` of
`tempfile`/`pathlib` (any alias, dotted included) whose nearest binding scope is an `ast.ClassDef`.
Plant `class_body_import_tempfile_as_t` and add a row to `_MODULE_ALLOWLIST_LEGS`:

```python
def module_class_import_problems(tree, parents):
    if not MODULE_CLASS_IMPORT_RULE_ARMED:
        return []
    problems = []
    for node in ast.walk(tree):
        if not isinstance(node, ast.Import):
            continue
        scope = parents.get(node)
        while scope is not None and not isinstance(
            scope, (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda, ast.Module)
        ):
            scope = parents.get(scope)
        if isinstance(scope, ast.ClassDef):
            for alias in node.names:
                if alias.name.split(".")[0] in MODULE_ATTRIBUTE_ALLOWLISTS:
                    problems.append(f"module imported into a class body: {alias.name}")
    return problems
```

### R6-WR42-02: The same class-body hole exists for `os`. This is class (c): outside Q1, outside the accept. Needs a developer decision

**File:** `tests/test_run_service_store_gates.py:348-389` (`_os_bound_names`, `os_attribute_problems`)

**Issue:** This is the os sibling of R6-WR42-01. It sits in R3 Q1's os allowlist class, not in Q1's
tempfile/pathlib class, so this commit is not responsible for it. Reproduced:
`class H:` / `import os as o` / `H.o.system('x')` gives record `[]` and no closure dynamic site.
`class H: import os` followed by `H.os.system(...)` is caught by (b), but the aliased form is not.
No ruling or accept row names it.

**Fix:** if the developer closes it, extend the R6-WR42-01 rule to `os`, with its own plant.

### R6-WR42-03: `getattr(Path(p), 'open')('w')` overwrites a record and no gate sees it. This is class (c): outside Q1, not clearly in T-42-52. Needs a developer decision

**File:** `tests/test_run_service_store_gates.py:916-927` (`open` detection in
`record_mutation_problems`), and `test_aa4_launcher_purity.py:137-140` (closure `FORBIDDEN_CALLS`)

**Issue:** `getattr(Path(path), 'open')('w').close()` gives record `[]`, and the closure gate finds no
dynamic site. `_callee_name` returns None when the callee is itself a `Call`, so neither gate's
`open` check fires. `'open'` is not in `EXACT_MUTATING_NAMES`, so the literal-lookup rule passes it.
The Q1 shape table puts attributes of allowlisted members out of scope, so this is not a 42-08
defect. T-42-52 accepts "a renamed builtin `open` or `Path.open`", but this is a literal-key lookup,
not a rename, and R3 Q4 "Exact names" never put `open` to the developer.

**Fix:** if closed, fail a literal `getattr`/namespace key `'open'` in `literal_lookup_problems`.
Equivalently, treat a call whose callee is a literal-key `getattr` as a call to that key, so the
existing write-mode check applies. Add a plant for it.

## Info

### R6-IN42-01: `import pathlib.<sub> as P` and `from pathlib.<sub> import ...` are untracked (O-3, implementer's choice). This is latent on 3.13+

**File:** `tests/test_run_service_store_gates.py:750-765`, `:843-863`

**Issue:** `import pathlib._local as P` followed by `P.io.FileIO(path, 'w')` gives record `[]`. On the
pinned 3.12.10 it cannot run: `ModuleNotFoundError: 'pathlib' is not a package`. On 3.13, pathlib is
a package whose `_local` imports `io`, so the form would become a live route. The plan records this
as O-3, an implementer's choice, not a ruling.

**Fix:** fail any `import tempfile.<sub> as X` / `import pathlib.<sub> as X`, and any
`from tempfile.<sub>`/`from pathlib.<sub> import`, as off the allowlist.

### R6-IN42-02: The new allowlists are not pinned by any test

**File:** `tests/test_run_service_store_gates.py:145-150`

**Issue:** 42-08's must-have says the lists are "exactly `{mkstemp}`" and "exactly `{Path}`". No test
asserts that. Widening by a name that no plant covers (for example `TEMPFILE_ATTRIBUTE_ALLOWLIST |
{"SpooledTemporaryFile"}`) keeps all 94 tests green. Widening by a dangerous name (`_shutil`, `_io`,
`io`, `TemporaryDirectory`) does turn plants red. `OS_ATTRIBUTE_ALLOWLIST` has the same gap.
`MODULE_ATTRIBUTE_ALLOWLISTS` is a mutable `dict`, not a mapping proxy.

**Fix:** add `assert TEMPFILE_ATTRIBUTE_ALLOWLIST == {"mkstemp"}` and
`assert PATHLIB_ATTRIBUTE_ALLOWLIST == {"Path"}` to `test_the_module_allowlist_rules_are_load_bearing`,
or add a dedicated pin test.

### R6-IN42-03: False positives on reasonable future store code

**File:** `tests/test_run_service_store_gates.py:750-765`, `:783-801`, `:866-886`

**Issue:** None of these fire on the current store. Reproduced:
- `from pathlib import PurePath` gives `module import outside the allowlist: pathlib.PurePath`. The
  same applies to `PureWindowsPath`, which is pure parsing and plausible next to the store's
  `.drive` checks. This is by the allowlist's design.
- `_module_bound_names` is one dict keyed by name across all scopes. Suppose `import tempfile as t`
  with `t.mkstemp()` is in one function and `import pathlib as t` with `t.Path(p)` in another. That
  gives `module attribute outside the allowlist: pathlib.mkstemp`, a spurious problem with a
  misleading message.
- Rule (f) fires on a `getattr` key `'tempfile'` of any object (`getattr(other, 'tempfile')`), for
  example a config attribute. This mirrors the R5 os key rule.

**Fix:** none required. If wanted, key `_module_bound_names` per binding scope. All three are
conservative (fail-closed).

## Noted, not filed (inside the T-42-52 accept as restated by Q2, or caught by another gate)

Each was reproduced and read record `[]`:
- `tempfile.mkstemp.__globals__['_shutil'].copyfile(other, path)`: a `__globals__` chain (an O-2 form).
- `Path._flavour.sys.modules['shutil'].copyfile(other, path)`: a `sys.modules` route (O-2 kind).
- `import tempfile as t` followed by `globals()['t']._shutil.copyfile(...)`: an aliased key (O-2 kind).
- Plant `getattr_key_pathlib` itself goes through `sys.modules[__name__]`. The plant is correct
  because (f) catches the `'pathlib'` key, but the `sys.modules` step is accepted, not caught.
- `from hayes_verify import run_service_store as me` followed by `me.tempfile._shutil.copyfile(...)`:
  record `[]`. On the real store, `test_the_store_first_party_imports_are_exactly_the_allowlist` fails
  it (`extra_first_party=['hayes_verify.run_service_store']`). It is a self-alias, so the second gate
  covers it.

---

_Reviewed: 2026-10-20T01:03:42Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
