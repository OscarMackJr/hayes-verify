---
phase: 50
round: 2
reviewed: 2026-11-06T00:00:00Z
depth: deep
base: fb25374067
head: 8124de744b
commits_reviewed:
  - 949ade9e77
  - 29317a1491
  - 3ee98944ca
  - 10a6bd4ad3
files_reviewed: 5
files_reviewed_list:
  - tests/test_run_service_store_gates.py
  - scripts/suite_shard_tools.py
  - tests/test_suite_shard_six_tools.py
  - tests/test_run_service_pins.py
  - tests/test_run_service_crash_matrix.py
findings:
  critical: 2
  warning: 1
  info: 2
  total: 5
status: issues_found
---

# Phase 50: Code Review Report, round 2 (gap fixes 50-13 and 50-14)

**Reviewed:** 2026-11-06
**Depth:** deep (every finding executed in memory with `./.venv/Scripts/python.exe -I`)
**Files Reviewed:** 5 (`git diff fb25374067 HEAD -- <files>`)
**Status:** issues_found

## Summary

I re-ran the round-1 failure scenarios against HEAD, and all four are closed as they were stated:

| Round-1 finding | Re-run at HEAD | Closed? |
|---|---|---|
| CR50-C1 | All five round-1 plants, plus the `ns_probe.py` / `ns_probe2.py` variants (`"o" + "s"`, `.values()`, `.copy()`), now report from rule (c) and from the whole `record_mutation_problems` gate. With `NAMESPACE_EVALUATION_SCOPE_ARMED` cleared, each gives `[]`. | Yes, for the plants as written |
| CR50-W1 | Both limbs of "the failed ids" read `V61_EXPECTED_FAILED_IDS`. No other `EXPECTED_FAILED_IDS` reference is left on the measure-record path (`:595`, `:894`, `:896`). The new test drives pass 1 and then pass 2 with a 12-id live list. With the old constant (13 ids, the same set today), pass 2 would compare 12 against 13 and refuse. | Yes |
| CR50-W2 | `CRLF_ALLOWLIST_PINNED` is an independent literal. It equals today's `git ls-files --eol -- src` set of `i/lf w/crlf` paths (all 7). It does not reference the allowlist. | Yes (pin only, per R50-17) |
| CR50-W3 | All five named variants give exactly one site each. Clearing each constant on its own removes exactly its own samples: `DEBUGGER_MODULES` removes the two `pdb` strings, `BREAKPOINT_NAME` removes `builtins.breakpoint` and the `getattr` string, and `BREAKPOINT_HOOK_NAME` removes `sys.breakpointhook`. Every `FRAME_INTROSPECTION_SAMPLES` entry still gives one site. | Yes, for the five |

**Q4, weakened assertions.** None. The diff deletes only docstring and comment lines and the two `EXPECTED_FAILED_IDS` tokens. Every existing `assert` survives unchanged.

**Q3, load-bearing.** The new tests are not vacuous: each new must-fail list goes to `[]` under its own disarm, and back after `undo`. The W2 pin's three extra assertions (length, distinctness, sort order) follow from the equality and add nothing (IN-02).

**Q2, new fail-open.** Yes, two. 50-13 fixed only the *starting* scope of a load. The outward walk still climbs by AST parent (`_binding_scope`). So a lambda nested inside a default or a decorator still resolves into the decorated function's own scope (CR50R2-C1). PEP 695 type parameters were also left out of the "evaluated outside the function" set (CR50R2-C2). R50-03 introduced both shapes and round 1 missed them. P0 reported both, so this is the same regression class as CR50-C1, and the CR50-C1 plant set does not cover it. The W3 widening has a remaining asymmetry that R50-18 does not carry (CR50R2-W1).

Out of scope and not raised again, as instructed: CR50-I1..I5; R50-17 stale-entry detection; R50-18's `from sys import breakpointhook`, `from builtins import breakpoint` and variable-held names; and the disclosed reading on keyword defaults and annotations.

## Narrative Findings (AI reviewer)

## Critical Issues

### CR50R2-C1: a lambda inside a default or a decorator still resolves into the decorated function, so rule (c) returns `[]` (CR50-C1 only partly closed)

**File:** `tests/test_run_service_store_gates.py:766-781`. The faulty calls are at `:770` and `:777`.

**Issue:** `_evaluated_resolving_scope` takes its *first* scope from `_evaluation_scope`, which handles defaults, decorators and annotations correctly. When that first scope binds nothing, it moves outward with `enclosing = _binding_scope(scope, parents)`, which is the nearest AST ancestor `FunctionDef`/`Lambda`/`Module`. For a lambda that sits in a def's `args.defaults`, `args.kw_defaults` or `decorator_list`, that AST ancestor is the def itself. Python, though, evaluates the lambda's body with the def's *enclosing* scope as its parent. When the def binds the same name, for example `namespace = 0` in its body or a `namespace` parameter, the load resolves to the def. The def is not in `bound["namespace"]`, so the load is skipped.

The module's bind count is still 1, because a lambda binds nothing, so "bound more than once" does not fire either. This is the exact mechanism CR50-C1 described ("wrong scope for defaults and decorators"), one nesting level down.

Measured (armed / R50-03 / P0, then the whole `record_mutation_problems` gate on `_CLEAN_STORE` plus the plant):

| plant | armed (HEAD) | R50-03 | P0 | gate |
|---|---|---|---|---|
| `namespace = globals()` / `def g(f=lambda: namespace.get("o" + "s")):` / `    namespace = 0` | `[]` | `[]` | bound more than once, `attribute of a namespace: get` | `[]` |
| `namespace = globals()` / `@(lambda fn: namespace.get("o" + "s"))` / `def g(): namespace = 0` | `[]` | `[]` | three problems | `[]` |
| `def g(*, f=lambda: namespace.copy()): namespace = 0` | `[]` | `[]` | bound more than once, `copy` | `[]` |
| `def g(namespace=None, f=lambda: namespace.get("os")): ...` | `[]` | `[]` | two problems | `[]` |
| `h = lambda namespace=0, f=lambda: namespace.get("os"): f` | `[]` | `[]` | two problems | `[]` |

The runtime check (`r2-runtime.py`) executes the first two plants with `exec`, and each returns the `os` module from the globals dict.

**Failure scenario:** a store module adds `def _h(f=lambda: namespace.get("o" + "s")): namespace = 0; ...` after `namespace = globals()`. It reaches `os` through the globals dict, and the record-mutation gate reports nothing.

`NAMESPACE_CR50_C1_PLANTS` (`:2056`) has no nested-scope plant, so `test_a_namespace_load_in_a_default_decorator_or_declared_scope_is_policed` and `test_the_namespace_evaluation_scope_rule_is_load_bearing` stay green. The disclosed reading on keyword defaults and annotations does not cover this. The hole is the outward walk, not where the first scope starts, and it fires for positional defaults and decorators too.

**Fix:** climb by evaluation scope, not by AST parent, in both places. I verified this in memory (`r2-fixcheck.py`): all five plants above then report `attribute of a namespace: ...`. All five `NAMESPACE_CR50_C1_PLANTS` and the four R50-03 plants give exactly what they give at HEAD.

```python
def _evaluated_resolving_scope(name, node, parents):
    scope = _evaluation_scope(node, parents)
    while not isinstance(scope, ast.Module):
        if _declaration(name, scope) == "global":
            while not isinstance(scope, ast.Module):
                scope = _evaluation_scope(scope, parents)
            return scope
        if _bindings_of(name, scope) != 0:
            break
        enclosing = _evaluation_scope(scope, parents)   # was _binding_scope
        if enclosing is scope:
            break
        scope = enclosing
    return scope
```

Add the lambda-in-default and lambda-in-decorator shapes to `NAMESPACE_CR50_C1_PLANTS` as must-fail cases. With the flag cleared they give `[]` (R50-03), so the existing load-bearing test covers them unchanged.

### CR50R2-C2: a PEP 695 type-parameter bound is judged inside the function, so rule (c) returns `[]`

**File:** `tests/test_run_service_store_gates.py:740-757` (`_evaluation_scope`), together with `:668-679` (`_enclosing_parts`)

**Issue:** the venv is Python 3.12.10. In `def g[T: <expr>]()`, Python evaluates `<expr>` lazily in an annotation scope whose parent is g's *enclosing* scope, not g. `_evaluation_scope` treats only `args`, `decorator_list` and `returns` as evaluated outside the function. A load under `current.type_params` therefore returns g. If g binds the name, the load is skipped. `_enclosing_parts` also leaves out `type_params`, so the count side does not see it either.

Measured: the plant `namespace = globals()` / `def g[T: namespace.get("os")]():` / `    namespace = 0` / `    return namespace` gives armed `[]`, R50-03 `[]`, and P0 three problems. The whole gate gives `[]`. The runtime check (`r2-runtime.py`) executes it, and `g.__type_params__[0].__bound__` is the `os` module.

**Failure scenario:** a store module defines `def _h[T: namespace.get("o" + "s")](): namespace = 0` and reads `_h.__type_params__[0].__bound__`. It gets `os`, and no rule reports it. This is the same signature-part class as CR50-C1, and R50-03 introduced it too. It is less likely in practice than CR50R2-C1, but it is equally fail-open.

**Fix:** in `_evaluation_scope`, add `or any(child is entry for entry in getattr(current, "type_params", ()))` to the skip-outward condition. In `_enclosing_parts`, add each `type_params` entry's `bound` and `default_value` (3.13) when not `None`. Add the plant above as a must-fail case. Alternatively, record an explicit `accept` row that names it.

## Warnings

### CR50R2-W1: the W3 string-argument widening leaves out `breakpointhook`, although the attribute rule includes it; `__breakpointhook__` is caught by neither

**File:** `tests/test_run_service_crash_matrix.py:9170-9173`, `:9203`; residual blanket text at `:9083` and `:9221`

**Issue:** the attribute rule matches `breakpoints = {BREAKPOINT_NAME, BREAKPOINT_HOOK_NAME}`. The string-argument `matched` set adds only `(*DEBUGGER_MODULES, BREAKPOINT_NAME)`. This recreates, for `breakpointhook`, the attribute-versus-string asymmetry that round 1 raised for `breakpoint`. Measured with `_frame_introspection`, each of these gives `[]`:

- `getattr(sys, "breakpointhook")()`
- `getattr(sys, "breakpoint" + "hook")()`
- `sys.__breakpointhook__()`, the saved default hook, which starts `pdb`
- `getattr(sys, "__breakpointhook__")()`

By contrast, `getattr(builtins, "break" + "point")()` gives one site. R50-18 carries only the two `from`-imports and variable-held names, so these spellings are neither ruled `accept` nor caught. The comment "any other spelling stays open" is the blanket text round 1 said does not count as an acceptance.

**Failure scenario:** a tracked src module calls `getattr(sys, "breakpointhook")()`. `test_no_other_tracked_src_module_introspects_frames` stays green, even though `sys.breakpointhook()` with the same effect is caught.

**Fix:** use `matched = listed | {FRAME_INTROSPECTION_MODULE} | {n for n in (*DEBUGGER_MODULES, *breakpoints) if n}`. Add `"__breakpointhook__"` to the attribute and string sets, through a constant that the load-bearing test clears. Add `getattr(sys, "breakpointhook")()` and `sys.__breakpointhook__()` to `DEBUGGER_VARIANT_SAMPLES`. If that is out of the ruled scope, ask for an explicit `accept` ruling rather than relying on the blanket comment.

## Info

### CR50R2-I1: under R50-14, a single namespace binding in a `global`-declaring scope is reported as "bound more than once"

**File:** `tests/test_run_service_store_gates.py:720-737`, as read at `:856-862`

**Issue:** `_evaluated_bindings_of` returns 0 for a scope that declares the name `global`. So `def setup(): global namespace; namespace = globals()` gives `!= 1` and the message `namespace name bound more than once: namespace` for a name bound exactly once. The result is fail-closed, so this is not a hole. Under R50-03 the count was 2 (`Global` plus the store), so the message was at least numerically true. The load in a sibling `def use(): return namespace.get("os")` is then skipped, because it resolves to the module and the module is not in `bound`. The plant is reported only through the misleading message.

**Fix:** when the binding scope declares the name `global`/`nonlocal`, record the module (or the binding outer function) in `bound`, and emit a dedicated message, for example `namespace name declared global at its binding`.

### CR50R2-I2: three of the four W2 pin assertions follow from the first

**File:** `tests/test_run_service_pins.py:253-256`

**Issue:** `CRLF_WORKING_TREE_ALLOWLIST == CRLF_ALLOWLIST_PINNED` already fixes the length (7), distinctness and sort order, because the pinned literal is itself 7 distinct sorted paths. The `len`, `set` and `sorted` lines can fail only if the pinned literal is edited too. In that case only a literal `7` stands between a same-commit edit of both tuples and a green test. The pin also sits 190 lines below the allowlist in the same file, so one edit can change both. This is as R50-15 and R50-17 ruled, so it is recorded only for the Phase 51 stale-entry work.

**Fix:** none required. When the R50-17 debt is taken up, derive the measured set from the git reader rather than from a second literal.

---

Probes, all in the scratchpad, all in memory, no file outside the scratchpad written, no pytest run:
`C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206\e629c1a8-5374-4189-8641-3b762d71e575\scratchpad\r2-probe.py`,
`C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206\e629c1a8-5374-4189-8641-3b762d71e575\scratchpad\r2-runtime.py`,
`C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206\e629c1a8-5374-4189-8641-3b762d71e575\scratchpad\r2-fixcheck.py`,
`C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206\e629c1a8-5374-4189-8641-3b762d71e575\scratchpad\r2-frame.py`.

_Reviewed: 2026-11-06_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
