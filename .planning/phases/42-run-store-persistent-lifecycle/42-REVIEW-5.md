---
phase: 42-run-store-persistent-lifecycle
reviewed: 2026-10-19T15:48:46Z
depth: standard
round: 5
scope: "git diff cc69c40027..eac963013e -- tests/test_run_service_store_gates.py (42-06), read against src/hayes_verify/run_service_store.py"
files_reviewed: 2
files_reviewed_list:
  - tests/test_run_service_store_gates.py
  - src/hayes_verify/run_service_store.py
findings:
  critical: 0
  warning: 3
  info: 3
  total: 6
status: issues_found
---

# Phase 42: Code Review Report, round 5

**Reviewed:** 2026-10-19T15:48:46Z
**Depth:** standard
**Files Reviewed:** 2
**Status:** issues_found

## Summary

This round reviews commit eac963013e (42-06). It is measured against the developer's round-4 ruling
in `42-RULINGS-REVIEW-4.md`: Q1 "Close plain forms, accept the rest (Recommended)", clarified by Q2
"One direct binding OK (Recommended)". Following that ruling, the T-42-52 accept forms are not filed.
These are runtime rebinding of dispatch tuples, match/default shadowing, module `__getattr__`, block
aliases, starred `getattr`, and a renamed `open` / `Path.open`.

How the claims were checked:
- Every claim below was reproduced with `./.venv/Scripts/python.exe`.
- Each probe used the real store text with `def _extra(path, fd, other):` appended. Plants were
  written under the session scratchpad, outside the repository.
- Each probe was run through the gates module's own `record_mutation_problems`, and also through
  `closure_problems(..., STORE_TOPS)`.
- `hayes_verify` was asserted to resolve inside this repository (T-1-28).
- The probe scripts are `r5_probe.py`, `r5_probe2.py`, `r5_legs.py`, `r5_mutant.py`, `r5_enum.py`
  and `r5_enum2.py`.

### What holds

- **Additivity.** `git diff --numstat` reads `255 0`. The only edit to existing code is three
  appended `problems.extend(...)` lines. No pre-R4 plant gains an R4 message: I checked every older
  `MUTATION_PLANTS` entry for the R4 prefixes and none appeared. Nothing outside the gates file
  calls `record_mutation_problems`.
- **Real store.** `record_mutation_problems(STORE_MODULE) == []`.
- **Gates file.** `pytest -q -p tests.aa4_suite_netblock tests/test_run_service_store_gates.py`
  gave `69 passed in 3.19s`, EXIT=0, in one process with no `--basetemp`.
- **Rule (a) works as worded.** These all fire:
  - `from os import path, system` gives `os import outside the allowlist: system`;
  - the parenthesised multi-line form;
  - the in-function form.
- **Rule (b) works for attributes and from-imports.** I enumerated every attribute, one hop deep, of
  every `STORE_TOPS` module on 3.12.10:
  - none binds the os module under a name other than `os` or `_os`;
  - no off-allowlist os function is re-exported under another name, apart from
    `ntpath._nt_readlink`, which is read-only.
- **Rule (c) works for methods, re-aliasing, `dict(...)`, `{**...}`, `return`, `lambda`, AnnAssign
  and AugAssign.** Each one fires.
- **RED is genuine.** With all three flags cleared, every one of the 14 plants reads `[]`. That
  matches the summary's "14 failed … reading `[]`".
- **Each rule is load-bearing.** Clearing only its own flag sends every plant of that rule to `[]`.
  This holds for all 14 plants, not just the 8 that the leg samples.

### Deviation 1 (`vars(x)` / `locals(x)` with an argument fails)

This goes beyond the ruled text, in the stricter direction.
- Q1 words the rule as "namespaces only as `globals()[...]`", and Q2 as "`globals()` used other than
  as a subscript or a single direct binding". Neither says anything about a call with an argument.
- However, `vars(x)` *is* `x.__dict__`, which the R3 Q2 rule already refuses ("Any `__dict__` access
  fails"). The 42-06 plan's own must_haves also required `vars(tempfile)['_os']` to be red.
- So the deviation adds no new policy, only a second spelling of an already-ruled refusal. The store
  never calls `vars` or `locals`.
- I judge it acceptable. It does have a cost: it refuses the legitimate `vars(other)['x']`, which
  reads `['namespace call with an argument: vars']`. It is also not stated in T-42-50 or in the
  module docstring (R5-IN42-01).

## Warnings

### R5-WR42-01: rule (b) misses an attribute named `_os`/`os` that is taken by literal `getattr`, which the ruling's words "any attribute named `os`/`_os` fails" cover

**File:** `tests/test_run_service_store_gates.py:560-574` (`os_reexport_problems` matches only
`ast.Attribute` nodes and `ImportFrom` aliases)

**Issue:** The Q1 option text reads "any attribute named `os`/`_os` fails". `getattr(m, '_os')` takes
the attribute named `_os`, and it is a plain getattr with a literal key. That is exactly the form R3
Q2 "Literal lookups only" allows, so it is not the "starred `getattr`" that T-42-52 accepts. The
executor chose not to cover it, calling it "beyond the ruling's text" (42-06-SUMMARY deviation 1,
last bullet), but the text names attributes, not attribute *syntax*. T-42-49 restates the component
as "an attribute named `os`/`_os`", so the row also claims coverage the gate does not have.
Reproduced:

| Input (appended body) | record | closure |
|---|---|---|
| `getattr(tempfile, '_os').system('del ' + path)` | `[]` | `[]` |
| `getattr(os.path, 'os').system('del ' + path)` | `[]` | `[]` |

**Fix:** In `os_reexport_problems`, also fail a `getattr` call whose second argument folds to
`os`/`_os`. Add one plant and add it to the `OS_REEXPORT_RULE_ARMED` leg.

```python
if (
    isinstance(node, ast.Call)
    and isinstance(node.func, ast.Name)
    and node.func.id == "getattr"
    and len(node.args) >= 2
    and _folded_string(node.args[1]) in _OS_MODULE_NAMES
):
    problems.append(f"os module reached as an attribute: {_folded_string(node.args[1])}")
```

If the developer reads the ruling as covering attribute syntax only, the alternative is to narrow the
wording of T-42-49 to "an `ast.Attribute` named `os`/`_os`". One of the two has to change.

### R5-WR42-02: T-42-49 as restated by 42-06 still claims more than is enforced, because "os module loaded as a value" and "any name bound to the os module" each have a plain miss

**File:** `.planning/phases/42-run-store-persistent-lifecycle/42-06-PLAN.md` T-42-49;
`tests/test_run_service_store_gates.py:319-327` (`_os_bound_names` matches only `alias.name == "os"`)
and `:356-359` (the "os loaded" check sees only `ast.Name` loads)

**Issue:** Ruling Q1 required "T-42-48..51 reworded to say exactly what is enforced". The restated
T-42-49 component covers "an `os` attribute outside the seven-name allowlist on any name bound to the
os module, the os module loaded as a value". Two plain forms fall inside those words, and neither is
enforced:

| Input | record | closure |
|---|---|---|
| store's `import os` → `import os.path` (a very common idiom; it binds `os` to the os module), body `os.system('del ' + path)` | `[]` | `[]` |
| `globals()['os'].system('del ' + path)` | `[]` | `[]` |
| `n = globals()` + `n['os'].system('del ' + path)` | `[]` | `[]` |
| `vars()['os'].system('del ' + path)` | `[]` | `[]` |

The first row is a gap in the R3 rule, not in the 42-06 code. It is filed here because 42-06's row
restatement is what claims coverage for it. The namespace rows satisfy rule (c) as worded, since
they are a subscript of a direct call. They still load the os module as a value.

**Fix:** Pick one of these:
- **Gate.** In `_os_bound_names`, also bind `os` for `import os.<sub>` with no `asname`, so that
  `alias.name.split(".")[0] == "os"`. In `literal_lookup_problems` or `os_reexport_problems`, fail a
  namespace subscript whose literal key is `os`/`_os`. Add a plant for each.
- **Row.** Restate T-42-49 as "an attribute of a name bound by `import os [as X]`, or that name
  loaded as a bare `Name`". This is the enforced scope.

### R5-WR42-03: two of rule (c)'s five refusals have no committed plant, and an in-memory mutant deleting either one leaves every test green

**File:** `tests/test_run_service_store_gates.py:638-645` (the "bound more than once" branch and the
"used other than as a subscript or one direct binding" fall-through); `:1038-1110` (R4 plants);
`:1216-1237` (`_ROUND_FOUR_LEGS`)

**Issue:** The plants only cover the messages `attribute of a namespace`, `namespace used other than
as a subscript value` and `namespace call with an argument`. No `MUTATION_PLANTS` entry expects
`namespace name bound more than once:` or `namespace call used other than as a subscript or one
direct binding:`. The leg lists both prefixes, but none of its plants produces either one.

The summary's evidence for them (`n = globals()` twice, `n: dict = globals()`, `a = b = globals()`,
walrus) comes from the scratchpad `x06_probe.py` only, and was never committed. Even so, T-42-50
names "the 42-06 Task 1 (c) cases of `test_the_no_delete_gate_fires_on_planted_modules`" as what
enforces "a namespace bound other than once directly". CLAUDE.md names this as the failure class:
the named check does not exercise the component.

I reproduced it with in-memory mutants in `r5_mutant.py`, run over every `MUTATION_PLANTS` entry plus
the real store:

| Mutant | plants missing their expected problem | store |
|---|---|---|
| none | `[]` | `[]` |
| `_bindings_of` returns 1 (bound-once check off) | `[]` | `[]` |
| fall-through message dropped | `[]` | `[]` |

Here is what each disarmed branch was guarding:

| Input | Armed | Mutant |
|---|---|---|
| `n: dict = globals()` + `n.get('_remove_' + 'temporary')(path)` | `['namespace call used other than as a subscript or one direct binding: globals']` | `[]` (fall-through mutant) |
| `n = globals()` twice, then `n['_remove_' + 'temporary'](path)` | `…, 'namespace name bound more than once: n', …` | that message gone (bound-once mutant) |

The second row is still caught by older rules. The first row is not: if the fall-through is removed,
the AnnAssign `.get` route goes quiet and nothing notices.

**Fix:** Add two plants, with a `_ROUND_FOUR_LEGS` entry for each:
- `("namespace_annotated_binding", _appended("    n: dict = globals()\n    n.get('x')\n"), "namespace call used other than as a subscript or one direct binding: globals")`
- `("namespace_bound_twice", _appended("    n = globals()\n    n = globals()\n    n['x']\n"), "namespace name bound more than once: n")`

## Info

### R5-IN42-01: deviation 1 (refusing a namespace call that has an argument) is enforced but not stated in T-42-50 or the module docstring

**File:** `tests/test_run_service_store_gates.py:624-625`; module docstring `:14-16`; `42-06-PLAN.md`
T-42-50

**Issue:** Both the docstring and the T-42-50 row give the rule as "bound once, directly, and used
only as a subscript value, with no method taken". `vars(x)[...]` fails under neither of those; it
fails only under the extra argument rule. The row understates what is enforced, which is the
harmless direction, but it still does not "say exactly what is enforced". Input
`return vars(other)['x']` gives `['namespace call with an argument: vars']`.

**Fix:** In the next row restatement, add "a `vars`/`locals` call with an argument (another object's
`__dict__`)".

### R5-IN42-02: the set of namespace-bound names is module-wide, so an unrelated name in another scope is policed

**File:** `tests/test_run_service_store_gates.py:618-656` (`bound` is a single set across the tree,
and the second loop checks every `Load` anywhere)

**Issue:** The rule fails in the stricter direction, so nothing gets through. But the store binds
`namespace` twice. Any later helper with a parameter or local named `namespace` that takes a method
will fail with no namespace involved. Input
`def g2(namespace): return namespace.get('x')` (nested in `_extra`) gives
`['attribute of a namespace: get']`.

**Fix:** Resolve each load to its binding scope with the existing `_binding_scope`, and police only
loads in the scope that holds the `name = globals()` binding.

### R5-IN42-03: a name bound twice is reported once per binding

**File:** `tests/test_run_service_store_gates.py:638-641`

**Issue:** `n = globals()` twice gives `'namespace name bound more than once: n'` twice, because each
of the two calls runs the scope count. The output is noisy but correct.

**Fix:** Only report when `name not in bound` before `bound.add(name)`.

## Noted, not filed (outside the ruled classes, or inside the T-42-52 accept)

These are listed so that the developer sees them. They carry no severity against 42-06.

- **`tempfile._shutil`.** `tempfile._shutil.copyfile(other, path)` and `tempfile._shutil.move(other,
  path)` both give record `[]` and closure `[]`. This re-exports shutil, not os, so it is outside (b)
  as ruled. It is still a plain overwrite route that neither gate sees.
- **Nested subscripts.** `globals()['__builtins__'][<non-literal>](...)` gives `[]`, because a
  second-level subscript key is never judged. This is deliberate obfuscation.
- **Subscript stores.** `globals()['_ROOT_CHECKS'] = ()` gives `[]`. This is runtime rebinding of a
  dispatch tuple, which T-42-52 accepts.

---

_Reviewed: 2026-10-19T15:48:46Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
