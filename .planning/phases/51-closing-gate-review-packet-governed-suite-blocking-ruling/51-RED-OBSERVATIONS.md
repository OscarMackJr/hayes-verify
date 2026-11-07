# Phase 51 -- RED and gate ledger

Append-only, LF-only. Each section is written by the plan it names.

## 51-01 Task 1 -- RED against the stub

- P0: `2fba8776f0`
- N0: `268` (pre-registered 268; reproduced at the plan's first command)
- S1: `./.venv/Scripts/python.exe -c "import hayes_verify; print(hayes_verify.__file__)"` printed
  `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`
- Stub: `namespace_allowlist_problems` returned `([], [])`; the block was appended after line 2495
  (byte-prefix check `True 0`; `git diff -U0 HEAD -- tests/test_run_service_store_gates.py | grep -c
  '^-[^-]'` printed `0`).

Command (foreground, one process, `-p tests.aa4_suite_netblock`):
`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock <the four node ids>`

Failing node ids, each for its own assertion (no ImportError, no collection error):

- `tests/test_run_service_store_gates.py::test_the_store_uses_exactly_the_pinned_namespace_shapes`
  -- `assert inventory == list(STORE_NAMESPACE_SHAPES)`: `Right contains 10 more items, first extra
  item: ('_first_refusal', 'bind', 'namespace', 325)`
- `tests/test_run_service_store_gates.py::test_every_namespace_escape_family_is_refused_by_the_allowlist`
  -- family counts assertion passed; `AssertionError: c1_default`, `assert [] != []`
- `tests/test_run_service_store_gates.py::test_the_namespace_allowlist_is_load_bearing`
  -- `AssertionError: c1_default`, `assert [] != []`
- `tests/test_run_service_store_gates.py::test_the_namespace_attribute_rule_is_load_bearing`
  -- `AssertionError: builtins_globals`, `assert [] != []`

pytest's final line: `4 failed in 0.59s`

Per-plant result under the stub, each source with the os import line prepended (scratch script
`p51-01-red.py`, the gate file loaded as a module in memory; output verbatim):

```
- [1 defaults and decorators] c1_default: EMPTY
- [1 defaults and decorators] c1_lambda: EMPTY
- [1 defaults and decorators] c1_decorator: EMPTY
- [1 defaults and decorators] c1_global: EMPTY
- [1 defaults and decorators] c1_nonlocal: EMPTY
- [2 lambdas and PEP 695] r2_lambda_default: EMPTY
- [2 lambdas and PEP 695] r2_lambda_decorator: EMPTY
- [2 lambdas and PEP 695] r2_lambda_kw_default: EMPTY
- [2 lambdas and PEP 695] r2_lambda_beside_param: EMPTY
- [2 lambdas and PEP 695] r2_lambda_own_default: EMPTY
- [2 lambdas and PEP 695] r2_type_param_bound: EMPTY
- [3 comprehension targets] comp_in_body: EMPTY
- [3 comprehension targets] comp_in_nested_default: EMPTY
- [3 comprehension targets] comp_in_type_param_bound: EMPTY
- [3 comprehension targets] comp_reads_through_its_target: EMPTY
- [4 class bodies] class_in_f_binds: EMPTY
- [4 class bodies] class_in_f_method: EMPTY
- [4 class bodies] class_in_f_for_loop: EMPTY
- [4 class bodies] class_in_f_import: EMPTY
- [4 class bodies] class_load_name: EMPTY
- [4 class bodies] class_with_comp_in_f: EMPTY
- [5 class attributes] class_attr_folded: EMPTY
- [5 class attributes] class_attr_literal: EMPTY
- [5 class attributes] class_attr_in_function: EMPTY
- [5 class attributes] class_attr_via_self: EMPTY
- [5 class attributes] class_attr_values: EMPTY
- [6 self-key] selfkey_globals: EMPTY
- [6 self-key] selfkey_globals_folded: EMPTY
- [6 self-key] selfkey_locals: EMPTY
- [6 self-key] selfkey_vars: EMPTY
- [6 self-key] selfkey_name: EMPTY
- [6 self-key] selfkey_in_binder: EMPTY
- [6 self-key] selfkey_in_binder_os_key: EMPTY
- [attribute] builtins_globals: EMPTY
- [attribute] sys_modules_dict: EMPTY
- [extra-shape] alias_function: EMPTY
- [extra-shape] walrus_bind: EMPTY
- [extra-shape] annassign: EMPTY
- [extra-shape] tuple_target: EMPTY
- [extra-shape] bind_in_if: EMPTY
- [extra-shape] second_bind_other_fn: EMPTY
- [extra-shape] star_args: EMPTY
- [extra-shape] for_target: EMPTY
- [extra-shape] with_target: EMPTY
- [extra-shape] class_named_namespace: EMPTY
- [extra-shape] def_named_namespace: EMPTY
- [extra-shape] type_param_named_namespace: EMPTY
plants: 47
```

Plant-text check (scratch script `p51-01-bytes.py`): `NAMESPACE_SELF_KEY_PLANTS` equals the
probe's `SELF_KEY` dict, values and order; each of the nine extra texts equals the probe's `EXTRA`
text with its leading os import line removed; each attribute plant, with the os import line
prepended, equals the probe text with its combined import split into two lines. All `True`.

Executor disclosure (Rule 1, new test only): the plan's key-pin leg names the probe's
`selfkey_in_binder_os_key` text. Measured in memory against the research prototype (scratch script
`p51-01-keyleg.py`), that text stays non-empty with the key set widened by `"os"`
(`['namespace name used outside the allowlisted shapes: namespace']`), because its lookup is not
called (R3). The called form `namespace["os"]()` inside `_first_refusal` gives `[]` widened and
the same one problem armed. That form is `NAMESPACE_KEY_PIN_PLANT` (research 1.6 `KEY_PIN_PLANT`);
the self-key plant is kept byte for byte and stays in family 6.

## 51-01 Task 2 -- GREEN

`namespace_allowlist_problems` stub body replaced (rules R1, R1b, R2, R3, R4); the file was
rebuilt as the P0 bytes followed by the appended block, so nothing at or above line 2495 changed.

- Four new node ids: `4 passed in 0.52s`
- Whole file `tests/test_run_service_store_gates.py` (background): `113 passed in 2.50s`
- `./.venv/Scripts/python.exe -m ruff check tests/test_run_service_store_gates.py`:
  `All checks passed!`
- `tests/test_lint_line_length_regression.py` (background, before commit): `8 passed in 2.61s`
- `./.venv/Scripts/python.exe -B $PH/51-SHARD-FLOOR-PROBE.py.txt`:

```
shard-1 recorded 46 floor 8 margin 38
shard-2 recorded 1493 floor 758 margin 735
shard-3 recorded 1151 floor 751 margin 400
shard-4 recorded 1497 floor 896 margin 601
shard-5 recorded 1305 floor 806 margin 499
shard-6 recorded 1735 floor 1678 margin 57
['shard-6']
```

- Byte-prefix check against HEAD `2fba8776f0` (P0): `True 0`;
  `git diff -U0 HEAD -- tests/test_run_service_store_gates.py | grep -c '^-[^-]'`: `0`;
  callers of `namespace_allowlist_problems` at or above line 2495: `0`.
- Per-plant result with the implementation (scratch script `p51-01-red.py`): all 47 non-empty.
  Families 1-5: 3 problems each; self-key 2, 2, 2, 2, 3, 1, 1; attribute 1, 2; extra-shape 1, 3,
  3, 3, 3, 3, 1, 1, 1, 1, 1, 1. Families 1-6 and the nine probe extras reproduce research 1.4(c)
  and 1.4(d) exactly.
- The store module gives problems `[]` and an inventory equal to the ten-row
  `STORE_NAMESPACE_SHAPES` pin (the first new test passes; no pin was widened).
