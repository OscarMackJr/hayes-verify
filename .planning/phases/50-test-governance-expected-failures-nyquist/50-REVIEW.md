---
phase: 50
reviewed: 2026-11-07T00:31:59Z
depth: standard
files_reviewed: 12
files_reviewed_list:
  - scripts/suite_shard_tools.py
  - tests/suite_estimates.json
  - tests/test_demo1b_consumption_record.py
  - tests/test_run_service_command.py
  - tests/test_run_service_crash_matrix.py
  - tests/test_run_service_pins.py
  - tests/test_run_service_retained_gates.py
  - tests/test_run_service_retained_recovery.py
  - tests/test_run_service_store_gates.py
  - tests/test_suite_shard_completeness.py
  - tests/test_suite_shard_signed_list.py
  - tests/test_suite_shard_six_tools.py
findings:
  critical: 1
  warning: 3
  info: 5
  total: 9
status: issues_found
---

# Phase 50: Code Review Report

**Reviewed:** 2026-11-07T00:31:59Z
**Depth:** standard
**Files Reviewed:** 12
**Status:** issues_found

## Summary

Scope was the Phase 50 diff of the 12 listed files only (`git diff 9e2d3eb598~1 HEAD -- <file>`),
with surrounding code read as needed. Nothing was widened by a git-log grep. No pytest was run.
Every finding below was reproduced in memory with `./.venv/Scripts/python.exe`, using scratch scripts
outside the repository that import the test modules and call the gate functions directly. No
repository file other than this report was written.

Summary of results:

- The `V61_EXPECTED_FAILED_IDS` constant equals `EXPECTED_FAILED_IDS` in order (checked: 13 ids,
  13 unique, `==` True). Its comment citations into 50-XF-DIAGNOSIS.md and 50-CHECKPOINT-XF.md
  resolve to the right headings and rulings.
- The R50-13 fragment-home fix is exact. `_carriers(fragment) == frozenset(homes)` pins the home
  set both ways, so it cannot widen silently.
- The `union-check`, `collect-check` and `commit_ok` changes fail closed as claimed.

The main defect is in the R50-03 scope-resolution change to rule (c) (`namespace_binding_problems`).
It resolves a load to the wrong scope in two cases: when the load sits in a parameter default or a
decorator, and when the scope declares `global` or `nonlocal`. This opens real escapes through the
whole `record_mutation_problems` gate, all of which the P0 rule caught. Three warnings follow:

- a latent pass-2 refusal left by an incomplete constant swap in `measure-record`;
- a CRLF allowlist that no test pins;
- `breakpoint` and debugger-import spellings that the D50-06 widening does not catch.

## Critical Issues

### CR50-C1: R50-03 scope resolution fails open on default/decorator loads and on `global`/`nonlocal`

**File:** `tests/test_run_service_store_gates.py:622-629, 649-677, 722-730`

**Issue:** `_resolving_scope` starts from `_binding_scope(node)`. That function returns the nearest
enclosing `FunctionDef`/`Lambda`/`Module` in the AST, and it gets two things wrong:

1. **Wrong scope for defaults and decorators.** A load inside a parameter default or a decorator
   expression has the function itself as its AST parent. Python evaluates those expressions in the
   *enclosing* scope. If that function binds the same name, for example as a parameter, the load
   is judged to resolve to the function. That scope is not in `bound[name]`, so the load is
   skipped.
2. **`global` and `nonlocal` ignored.** `_bindings_of` counts any `Store` in a nested scope, even a
   dead one under `global` or `nonlocal`. A nested function can therefore look like its own binding
   scope while its loads actually reach the namespace dict.

`_bindings_of` also stops at nested functions now. So the module-level count stays at 1, and the
"bound more than once" message no longer fires either. Rule (c)'s own docstring (`:681-686`) states
the invariant: "bound once ... loaded only as the value of a subscript, so no other name is bound
to it". These plants break that invariant and get no report.

Measured, armed vs P0 (`NAMESPACE_SCOPE_RESOLUTION_ARMED=False`), on `namespace_binding_problems`
and on the full `record_mutation_problems` of a planted file:

| plant | armed | P0 |
|---|---|---|
| `namespace = globals()` / `def g(namespace=namespace): return namespace.get("o" + "s")` | `[]` | bound more than once, used other than as a subscript, `attribute of a namespace: get` |
| `f = lambda namespace=namespace: namespace.get("os")` | `[]` | same three |
| `@namespace.get("os").__class__` on a `def` whose body binds `namespace` | `[]` | same three |
| `def g(): global namespace; if False: namespace = 0; return namespace.copy()` | `[]` | bound more than once, `attribute of a namespace: copy` |
| the same with `nonlocal` inside `def f(): namespace = globals()` | `[]` | bound more than once, `attribute of a namespace: get` |

Failure scenario: a store module adds `def _h(namespace=namespace): return namespace.get("o" + "s")`
after `namespace = globals()`. It reaches `os` through the globals dict, and the whole
record-mutation gate (`:942-958`) reports nothing for it. This phase introduced the gap: P0 reported
all five plants. `test_a_namespace_name_is_resolved_in_its_binding_scope` and
`test_the_namespace_scope_rule_is_load_bearing` plant only the in-body shadowing shapes, so they do
not notice.

**Fix:** Resolve the scope the way Python does, and add the five plants above as negative controls.

```python
def _evaluation_scope(node, parents):
    """Like _binding_scope, but a node inside a def's decorator_list / args.defaults /
    args.kw_defaults / returns (or a lambda's defaults) belongs to the *enclosing* scope."""
    child, current = node, parents.get(node)
    while current is not None:
        if isinstance(current, (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda)):
            if child is current.args or child in getattr(current, "decorator_list", ()) \
                    or child is getattr(current, "returns", None):
                child, current = current, parents.get(current)
                continue
            return current
        if isinstance(current, ast.Module):
            return current
        child, current = current, parents.get(current)
    return node

# In _resolving_scope: use _evaluation_scope for the load. Treat any scope holding a
# `global name` / `nonlocal name` statement as NOT binding `name` (skip to the module /
# enclosing scope). Count the `arg` and default sites in _bindings_of against the scope that
# evaluates them.
```

The smaller fail-closed alternative: report any load of a namespace-bound name whose resolving
scope differs from the binding scope while that scope holds a `global`/`nonlocal` for the name, or
binds the name as a parameter.

## Warnings

### CR50-W1: `measure-record`'s prior-record re-check still pins `EXPECTED_FAILED_IDS` while the record now writes `V61_EXPECTED_FAILED_IDS`

**File:** `scripts/suite_shard_tools.py:893-896` (vs `:595` and the `union_problems` default `:457`)

**Issue:** D50-04 made `V61_EXPECTED_FAILED_IDS` the default for `union_problems`, `measure-record`
and `known_failed_ids`. The `--prior-record` re-check still requires
`one["failed_ids"] == sorted(EXPECTED_FAILED_IDS) == old["known_failed_ids"]` and
`sum(failed) == len(EXPECTED_FAILED_IDS)`.

Failure scenario: an id is ruled fixed, so `V61_EXPECTED_FAILED_IDS` drops to 12. Pass 1's record
then holds 12 `failed_ids` and 12 `known_failed_ids`. Every pass 2 then refuses with "the prior run
does not re-check: the failed ids", so the two-pass procedure cannot complete. The defect is latent
today only because all 13 were kept. `test_the_v61_expected_ids_are_the_thirteen_kept_in_order`
checks `measurement_record` by source text and never drives the prior-record path with V61 ≠ 13.

**Fix:** Use `V61_EXPECTED_FAILED_IDS` in both limbs of `"the failed ids"`. Add a test that monkeypatches
the constant to 12 (as `test_the_v61_default_reports_a_fixed_id_that_fails_again` does for
`__defaults__`) and runs pass 1 then pass 2 end to end.

### CR50-W2: `CRLF_WORKING_TREE_ALLOWLIST` is pinned by no test, so it can widen silently

**File:** `tests/test_run_service_pins.py:43-53` (read at `:86`; `tests/test_run_service_crash_matrix.py:8795`)

**Issue:** D50-07 limits CR-stripped matching to "a pinned literal tuple of the 7 measured
`i/lf w/crlf` src files". The tuple is a literal, but no test asserts its value, its length, or
that each entry is still `i/lf w/crlf`:

- both load-bearing tests (`test_the_crlf_allowlist_is_load_bearing`,
  `test_the_head_blob_allowlist_is_load_bearing`) read the live constant;
- each checks only one member (`aa4_live_runtime.py`) and one non-member.

Failure scenario: an edit adds `"src/hayes_verify/run_service_entry.py"`, or any pinned path, to
the tuple. Every test stays green, and a CRLF-only change to that file becomes invisible to both
`pin_problems` and `test_every_swept_src_file_matches_its_head_blob`, which is the T-44-120 hole
D50-07 closed. A stale entry, such as a file later normalised to LF on disk, also stays tolerated
forever.

**Fix:** In the test module, pin the tuple by an independent literal and its length 7. Also add a
measured check: for each entry, the HEAD blob holds no `\r` and the working-tree bytes contain
`\r\n`. Read both through the git reader, which honours the pins-file "no subprocess" rule.

### CR50-W3: the D50-06 widening misses the obvious variants of its own three spellings

**File:** `tests/test_run_service_crash_matrix.py:9110-9113, 9183-9194`

**Issue:** The new rules match only `ast.Name` `breakpoint`, `import`/`from` of `pdb`/`bdb`, and
`.traceback` as an attribute. The string-argument rule's `matched` set (`:9168`) was not widened,
so it does for `traceback` what it does not do for the new names. Measured with
`_frame_introspection`, each of these gives `[]`:

- `builtins.breakpoint()`
- `importlib.import_module("pdb").set_trace()`
- `__import__("pdb").set_trace()`
- `getattr(builtins, "breakpoint")()`
- `sys.breakpointhook()`

The existing `import_module("trace" + "back")` gives one site. The section comment says "any other
spelling stays open". However, D50-06's residual accepts only the variable-held field string
(QR44-04). It does not accept attribute or string-argument spellings of the newly ruled names.

Failure scenario: a tracked src module calls `builtins.breakpoint()` or `__import__("pdb")`, and
`test_no_other_tracked_src_module_introspects_frames` stays green.

**Fix:** Match `breakpoint` (and `breakpointhook`) as an `ast.Attribute` too. Add
`DEBUGGER_MODULES` and `BREAKPOINT_NAME` to the string-argument `matched` set. Add each spelling to
`test_the_widened_frame_rules_are_load_bearing`. If any of this is out of the ruled scope, record it
as an explicit `accept` row instead of the blanket comment.

## Info

### CR50-I1: xfail/xpass reporting is tested only on reason-less lines, and its message names a non-existent "expected set"

**File:** `scripts/suite_shard_tools.py:491-494`, `tests/test_suite_shard_six_tools.py:429-443`

**Issue:** Real `-rA` output prints `XFAIL tests/x.py::t - reason`. `parse_run_output` keeps
`rest.strip()` for XFAIL/XPASS (`:147`), so the reported "id" includes ` - reason`. The run still
fails closed, through extra partition problems, but the test plants only `XFAIL <id>` without a
reason. Also, the message "outside the expected set" implies an allowlist that does not exist,
because every xfail/xpass id is reported.

**Fix:** Use `_split_id` for XFAIL/XPASS. Reword the message to "xfail id: ..." and plant a line
with a reason.

### CR50-I2: `collect-check` does not report a repeated id in the whole list; only `union-check` was given the check

**File:** `scripts/suite_shard_tools.py:683-693`

**Issue:** `collection_partition_problems` uses `set(whole_ids)`, so a whole list holding an id
twice passes `collect-check`. `union-check` gained `duplicates N` (CR40R4-08) and `collect-check`
did not.

**Fix:** Append the same `duplicates N` problem in `_cmd_collect_check`.

### CR50-I3: the read-once test counts only `Path.read_bytes`

**File:** `tests/test_suite_shard_six_tools.py:1445-1470`

**Issue:** A regression that re-reads the collect-only file through `_read`, `read_text` or
`open()` would leave `count == 1`.

**Fix:** Also wrap `Path.read_text` and `builtins.open` for the same path.

### CR50-I4: the measurement-record default is checked by source substring

**File:** `tests/test_suite_shard_six_tools.py:550-557`

**Issue:** `"sorted(V61_EXPECTED_FAILED_IDS)" in inspect.getsource(measurement_record)` also
passes if the text appears only in a comment or docstring. The test also does not cover the
prior-record limb (see CR50-W1).

**Fix:** Call `measurement_record` on a minimal run and assert that `known_failed_ids` equals
`sorted(V61_EXPECTED_FAILED_IDS)` under a monkeypatched constant.

### CR50-I5: same-file absolute line citations in `UNDRIVEN_OUTCOMES` comments

**File:** `tests/test_run_service_command.py:245-256`

**Issue:** The row comments cite `:1130-1137`, `:238`, `:309-312`, `:326` and `:330` of the same
file. They already drifted once in 50-05 (Deviation 5, fixed by `20c2e40361`), and any insertion
above those lines will drift them again.

**Fix:** Cite the test function names instead of line numbers.

---

_Reviewed: 2026-11-07T00:31:59Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
