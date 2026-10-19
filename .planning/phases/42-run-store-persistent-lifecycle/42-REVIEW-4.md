---
phase: 42-run-store-persistent-lifecycle
reviewed: 2026-10-19T13:41:13Z
depth: deep
round: 4
scope: "git diff 5b24f17ee1..874185cc18 (01a5249078, 0902739d30, 874185cc18), test-only, read against src/hayes_verify/run_service_store.py"
files_reviewed: 3
files_reviewed_list:
  - tests/test_run_service_store_gates.py
  - tests/test_run_service_store.py
  - src/hayes_verify/run_service_store.py
findings:
  critical: 0
  warning: 5
  info: 3
  total: 8
status: issues_found
---

# Phase 42: Code Review Report, round 4

**Reviewed:** 2026-10-19T13:41:13Z
**Depth:** deep
**Files Reviewed:** 3
**Status:** issues_found

## Summary

This round reviews 42-05, which applies the developer's round-3 rulings Q1-Q4
(`42-RULINGS-REVIEW-3.md`). All three commits change tests only. `git diff 5b24f17ee1..874185cc18`
touches the two test files and the rulings record, and nothing under `src/` or `schemas/`.

I reproduced every claim below with `./.venv/Scripts/python.exe`. Each probe used real store text
with a function appended, written to a session scratchpad outside the repository, and was run
through:

- the gates file's own `record_mutation_problems`;
- `closure_problems(path, ..., STORE_TOPS)`;
- the store test file's own `public_names_reaching`.

`hayes_verify` was asserted to resolve inside this repository (T-1-28). The probe scripts are
`probe_r4.py`, `probe_r4_runtime.py`, `probe_r4_legs.py` and `probe_r4_fp.py`.

Five gate-silent plants were also executed against scratch victim files. In every case the file
was deleted. Two of these are under WR-03 and three under WR-04. So the gaps are real deletion
routes, not shapes that only look dangerous.

### Ruling conformance

| Ruling | Delivered | Departure |
|---|---|---|
| Q1 "Allowlist os attributes" | `OS_ATTRIBUTE_ALLOWLIST` has the seven names. `os_attribute_problems` covers off-list attributes of an os-bound name, an os-bound name loaded other than as an attribute's value, `BANNED_CALLS` used as an attribute, and star imports. There are 11 plants and a disarm leg. | The option said "One rule closes renaming, map, `__call__`, system, popen and spawn". `from os import system` and every route to `os` through a re-export are still open (R4-WR42-01, R4-WR42-02). The star rule also covers `shutil`, which goes beyond the ruling but is stricter; it is recorded as deviation 3. |
| Q2 "Literal lookups only" + Q4 "Exact names" | `literal_lookup_problems` handles the literal / dispatch-loop key, `EXACT_MUTATING_NAMES`, `__dict__`, and a bound `getattr`/`globals`. There are 9 plants and a disarm leg. | The option said "Any … namespace lookup must use a string literal". Namespace lookups other than `[...]` are not seen (R4-WR42-03). The dispatch tuple can be replaced at run time (R4-WR42-04). The extra dispatch refusals go beyond the ruling but are stricter; they are recorded as deviation 2. |
| Q3 "Strengthen the test" | `public_names_reaching` plus a real-store test and 3 plants. | The option said "Every public name in the store is resolved". Public names bound anywhere other than a top-level def/assign are not resolved (R4-WR42-05). |

### Threat rows and test results

Threat rows T-42-49, T-42-50 and T-42-51 (`42-05-PLAN.md:158-160`): every named test exists and
passes. I ran the two in-scope files with `-p tests.aa4_suite_netblock`. The result was `87 passed
in 5.82s`, EXIT=0. The `-k` subset for the named tests gave `51 passed`, and every test named in
the three rows was PASSED. But each row's named check is narrower than its component (WR-01..05).
The "mitigate" text therefore overstates what the gate enforces, which is the CLAUDE.md failure
mode this project's threat-model rule was written for.

### Load-bearing legs and RED

The legs are genuine. With both `OS_ATTRIBUTE_RULE_ARMED` and `LITERAL_LOOKUP_RULE_ARMED` cleared
in memory, 18 of the 20 new plants read `record=[]`. The other two (R4-IN42-02) are still caught by
older rules. Every RED line in 42-05-SUMMARY is a real `assert … in [...]` failure. Two Task 1 RED
lines show non-empty lists, because older rules already fired on those plants; they are still
assertion failures. The Task 3 stub RED cannot be re-run from the tree, because the stub was never
committed. It is consistent with R3-WR42-03's reproduction that the old def-only check passed all
three plants.

### Severity

All findings are WARNING, which matches the R3 classification of the same classes. The real store
reads `record_mutation_problems(...) == []` and `public_names_reaching(...) == {"submit_request"}`,
and none of the forms below is present in `src/`. The defect is that the gates and threat rows
claim coverage they do not have.

## Warnings

### R4-WR42-01: `from os import <non-banned name>` evades the Q1 allowlist; the ruled "system, popen" forms are still open

**File:** `tests/test_run_service_store_gates.py:305-346` (`_os_bound_names`, `os_attribute_problems`); `:281-302` (`mutating_import_problems` flags only `_is_mutating_name` names)

**Issue:** The allowlist judges only `X.attr` where `X` is bound by `import os [as X]`.
`from os import system` binds `os.system` without ever making an attribute node. It is not a star
import, and `mutating_import_problems` passes it because `system` is neither banned nor a
mutating part. The Q1 option text says the rule closes "system, popen and spawn". Reproduced (the
header line goes before the store text, and the body is appended as `def _extra(path, fd, other):`):

| Input | record | closure |
|---|---|---|
| `from os import system as s` + `s('del ' + path)` | `[]` | `[]` |
| `from os import popen as p` + `p(path)` | `[]` | `[]` |
| `from os import open as o` + `os.close(o(path, 1))` | `[]` | `[]` |

The last row is also a new `os.open` route that neither the record nor the closure gate sees: the
callee is `o`, not `open`.

**Fix:** In `os_attribute_problems`, report every `from os import X [as Y]` (and `from os.path
import …`, see WR-02) whose `X` is not in `OS_ATTRIBUTE_ALLOWLIST`, as `os import outside the
allowlist: X`. Add plants for `from os import system as s` and `from os import open as o`, and add
one to the disarm leg.

```python
if isinstance(node, ast.ImportFrom) and node.module == "os":
    for alias in node.names:
        if alias.name != "*" and alias.name not in OS_ATTRIBUTE_ALLOWLIST:
            problems.append(f"os import outside the allowlist: {alias.name}")
```

### R4-WR42-02: `os` is reachable through re-exports that the allowlist never sees (`os.path.os`, `tempfile._os`, `pathlib.os`)

**File:** `tests/test_run_service_store_gates.py:305-313` (`_os_bound_names` binds only
`alias.name == "os"`); `:331-339` (only an attribute whose `.value` is an os-bound `Name` is
checked)

**Issue:** On this interpreter (3.12.10), `os.path.os is os`, `tempfile._os is os` and `pathlib.os
is os` are all `True`, and `hasattr(os, "startfile")` is `True`. `os.path` is on the allowlist.
Anything chained past it, or reached through `tempfile`/`pathlib`, both of which are in
`STORE_TOPS`, is never judged. Reproduced, with each body appended as `_extra`:

| Input | record | closure |
|---|---|---|
| `os.path.os.system('del ' + path)` | `[]` | `[]` |
| `tempfile._os.system('del ' + path)` | `[]` | `[]` |
| `tempfile._os.startfile(path, 'delete')` | `[]` | `[]` |
| header `from tempfile import _os as t` + `t.system('del ' + path)` | `[]` | `[]` |
| `import os.path as p` + `p.os.system('del ' + path)` | `[]` | `[]` |
| `import pathlib` + `pathlib.os.system('del ' + path)` | `[]` | `[]` |
| `vars(tempfile)['_os'].system('del ' + path)` | `[]` | `[]` |
| `getattr(tempfile._os, 'system')('del ' + path)` | `[]` | `[]` |

These are the R3-WR42-04 shell delete under another spelling of `os`, which is the class Q1 ruled
closed. An off-list name such as `remove` is still caught by the separate "banned attribute" rule.
`system`, `popen`, `spawn*`, `exec*` and `startfile` are caught only by the allowlist, and the
allowlist is bypassed here.

**Fix:**
- Treat `import os.path [as p]` as binding an os-path name.
- Check every attribute of `os.path` (and of an os-path-bound name) against an `os.path`
  allowlist. The store uses only `realpath`, `islink` and `lexists`.
- Report any attribute or `from`-import named `os` or `_os` on any module, and any literal
  `getattr`/namespace key equal to `os` or `_os`.
- Add plants for `os.path.os.system`, `tempfile._os.system` and `from tempfile import _os`.

### R4-WR42-03: Namespace lookups that are not `ns[...]` are unchecked, so the Q2 "literal lookups only" rule is bypassed by `.get`, a copy, or a second alias

**File:** `tests/test_run_service_store_gates.py:349-364` (`_namespace_bound_names`,
`_is_namespace_lookup`: only a `Subscript` of `globals()` or of a name assigned directly from it);
`:503-507` (`getattr` judged only when `len(node.args) >= 2`)

**Issue:** Q2 reads "A getattr or namespace lookup must use a string literal". The rule recognises
one lookup shape, a subscript. Reproduced:

| Input (appended as `_extra`) | record | closure | executed against a scratch file |
|---|---|---|---|
| `globals().get('_remove_' + 'temporary')(path)` | `[]` | `[]` | file deleted |
| `ns = globals().copy()` + `ns['_remove_' + 'temporary'](path)` | `[]` | `[]` | file deleted |
| `g = globals()` / `h = g` / `h['_remove_' + 'temporary'](path)` | `[]` | `[]` | not run |
| `getattr(*(tempfile._os, 'un' + 'link'))(path)` | `[]` | `[]` | not run |

In the last row, `node.args` is a single `Starred`, so the key is never read. The `unlink` site
count does not see it either, because the callee is a `Call`, not an `Attribute`.

**Fix:**
- Report any load of a namespace call result, or of a namespace-bound name, that is not the
  `.value` of a `Subscript`. That covers `.get`, `.copy`, `.items`, `.values`, `.pop`, `.update`,
  `.setdefault`, re-aliasing, and passing it as an argument.
- Report any `getattr` call whose arguments contain a `Starred`, or that has keywords.
- Add each row above as a plant.

### R4-WR42-04: A dispatch tuple accepted as "module-level" can be replaced at run time, by namespace store or by shadowing

**File:** `tests/test_run_service_store_gates.py:377-399` (`_module_tuple` counts only `ast.Name`
stores); `:450-460` (call-site argument resolved by name only)

**Issue:** `_module_tuple` accepts a name when it has one module-level `Assign` and one
`Name(Store)` node. It does not look at the other ways a name can be bound, or at whether the
call-site `Name` actually resolves to module scope. Reproduced against the real store's own
`_JOURNAL_CHECKS` and `_first_refusal`:

| Input (appended as `_extra`) | record | closure | executed against a scratch file |
|---|---|---|---|
| `globals()['_JOURNAL_CHECKS'] = (('X', '_remove_' + 'temporary'),)` + `_first_refusal(_JOURNAL_CHECKS, path)` | `[]` | `[]` | file deleted |
| `def inner(_JOURNAL_CHECKS=(('X', '_remove_' + 'temporary'),)): return _first_refusal(_JOURNAL_CHECKS, path)` + `inner()` | `[]` | `[]` | file deleted |
| `match (('X', '_remove_' + 'temporary'),):` / `case _JOURNAL_CHECKS: _first_refusal(_JOURNAL_CHECKS, path)` | `[]` | `[]` | file deleted |

The literal key `'_JOURNAL_CHECKS'` in the first row is not in `EXACT_MUTATING_NAMES`, so the
namespace store passes as a literal lookup. The old substring rule folds only lookup keys, never
assigned values.

**Fix:**
- In `_module_tuple`, also refuse a name that has any of these bindings: an `ast.arg` (in a def
  or a lambda), `MatchAs`/`MatchStar` with that name, `MatchMapping.rest`, `ExceptHandler.name`,
  an import `alias.asname`/`alias.name`, a `Global`/`Nonlocal` declaration.
- Refuse any namespace `Subscript` in `Store` or `Del` context, and any `globals().update(...)`
  (WR-03's rule covers the latter).
- Add the three rows as plants.

### R4-WR42-05: `public_names_reaching` resolves only top-level defs and assignments, so a public route bound anywhere else passes

**File:** `tests/test_run_service_store.py:385-398` (`_module_bindings` iterates `tree.body` and
reads only `FunctionDef`/`AsyncFunctionDef`/`ClassDef`/`Assign`/`AnnAssign`); `:419` (every
`_`-prefixed name, including `__getattr__`, is skipped as a start)

**Issue:** Q3 reads "Every public name in the store is resolved through aliases, lambdas and
calls". Reproduced: each text was appended to the real store, and `public_names_reaching(tree,
"_write_manifest")` was called on it.

| Appended | result | record gate |
|---|---|---|
| `def __getattr__(name): return _write_manifest` (`store.publish_manifest` resolves) | `['submit_request']` | `[]` |
| `if True:` / `publish_manifest = _write_manifest` | `['submit_request']` | `[]` |
| `try:` / `publish_manifest = _write_manifest` / `except Exception: pass` | `['submit_request']` | `[]` |
| `(publish_manifest := _write_manifest)` | `['submit_request']` | `[]` |
| `for publish_manifest in (_write_manifest,): pass` | `['submit_request']` | `[]` |
| `globals().update(publish_manifest=_write_manifest)` | `['submit_request']` | `[]` |
| `def publish_manifest(manifest, **roots): return globals().get('_write' + '_manifest')(manifest, **roots)` | `['submit_request']` | `[]` |

Each of these reopens the R2-WR42-03 squat, which `test_only_submit_request_reaches_the_manifest_writer`
claims to close for T-42-51. Not findings, already caught:

- `globals()['publish_manifest'] = _write_manifest` gives `['ROOT_REFUSAL_CODES',
  'append_event', 'globals', 'read_journal', 'read_run', 'store_root_refusal',
  'submit_request']`. It is caught only by accident, because the target's `globals` Name becomes
  a "binding".
- `globals()['_write' + '_manifest'](...)` inside a public def gives `['submit_request']` here,
  but the record gate reports `['non-literal lookup key: BinOp']`.

**Fix:**
- Collect bindings from every module-scope statement, recursing into
  `If`/`Try`/`TryStar`/`For`/`While`/`With`/`Match` bodies but not into def, class or lambda
  bodies. Include `For` targets, `NamedExpr` targets, `AugAssign` and `globals().update`
  keywords.
- Treat `__getattr__` and `__dir__` as public starts.
- Add one plant per row. The `.get` row closes once WR-03 is fixed.
- Optionally, add the runtime cross-check from R3-WR42-03's fix: for each public callable `n` of
  the imported store, `getattr(store, n) is not store._write_manifest`.

## Info

### R4-IN42-01: The retained WR42-03 substring rule contradicts Q4's "fails only if it exactly equals" for literal keys

**File:** `tests/test_run_service_store_gates.py:231-262` (`dynamic_mutation_problems`, unchanged)

**Issue:** Q4 reads "A dispatched or looked-up string fails only if it exactly equals
`_remove_temporary`, `unlink`, or a BANNED_CALLS name". Appending `globals()['_root_unlinked'](path,
path)` gives `record=["dynamic lookup of a mutating name: '_root_unlinked'"]`. The store's dispatch
passes only because its key is a variable, which the substring rule ignores. Keeping the old rule
follows from the plan's "additive only" truth and from the WR42-03 ruling. 42-05-SUMMARY records
the old rule as unchanged, but it does not record that the gate's net behaviour on a literal key
is stricter than Q4's wording.

**Fix:** Record this in the rulings or SUMMARY. If a literal lookup of `_root_unlinked` is ever
needed, ask the developer under its own question. Do not change the old rule in passing.

### R4-IN42-02: Two Q1 plants are not evidence for the new rule, and a plant count in the docstring is stale

**File:** `tests/test_run_service_store_gates.py:826` (`os_module_bound_to_a_name`), `:899`
(`os_open_write_flags`), `:11`

**Issue:** With both new rules cleared, `os_module_bound_to_a_name` still reads `['banned call:
remove']` and `os_open_write_flags` still reads `['write-mode open: <dynamic>']`. Their expected
strings come from the new rule, so the parametrized test is correct. But neither plant shows a
form that only the new rule refuses. The module docstring still says "twenty-one planted controls
in all" (line 11), before the two new sentences. The total is now 41.

**Fix:** Change `os_module_bound_to_a_name` to `m = os; m.sys` + `tem(path)` so that only the
allowlist sees it. Reword line 11 so it does not state a stale total.

### R4-IN42-03: False-positive breadth of the Q1 and Q2 rules (a consequence of the rulings, noted, not overweighted)

**File:** `tests/test_run_service_store_gates.py:103-105`, `:335-336`, `:509-524`

**Issue:** Reproduced, each appended as `def _extra(path):`:

| Body | record |
|---|---|
| `return os.fspath(path)` | `['os attribute outside the allowlist: os.fspath']` |
| `return isinstance(path, os.PathLike)` | `['os attribute outside the allowlist: os.PathLike']` |
| `return [e.name for e in os.scandir(path)]` | `['os attribute outside the allowlist: os.scandir']` |
| `return list(map(str.replace, [path], ['a'], ['b']))` | `['banned attribute: replace']` |
| `field = 'st_size'` / `return getattr(os.lstat(path), field)` | `['non-literal lookup key: field']` |

Each is the ruled behaviour: a seven-name allowlist, and banned names refused "in any context".
A future read-only store edit using these forms needs an allowlist change, and under the
project's rules that is a ruling, not a fix.

**Fix:** None required. If the allowlist is extended later, extend it by name with a plant. Do
not widen it to read-only categories.

## Out-of-class observations (not findings)

These were reproduced. They fall outside the classes Q1-Q3 ruled on, or were already accepted:

| Input (appended as `_extra`) | record | closure |
|---|---|---|
| `w = Path.open` / `w(Path(path), 'w').close()` | `[]` | `[]` |
| `o = open` / `o(path, 'w').close()` | `[]` | `[]` |

Both truncate a record through a renamed `open`. `open` is not in `BANNED_CALLS`, and
`FORBIDDEN_CALLS` matches callee names, so `o`/`w` escape both gates. T-42-49's component wording
("renamed or referenced os/Path function") arguably covers `Path.open`. The Q1 mechanism ("any
banned name used as an attribute") does not, because `open` was never a banned name. This is for
the developer to place. I have not filed it as a ruling departure.

TOCTOU and T-42-44 were not re-raised.

---

_Reviewed: 2026-10-19T13:41:13Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
