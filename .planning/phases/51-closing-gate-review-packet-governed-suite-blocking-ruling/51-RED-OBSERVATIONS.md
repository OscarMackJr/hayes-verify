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

## 51-02 Task 1 -- inventory

P0 `bb31855066`, N0 `268` (pre-registered 268). Agent-written; it rules on nothing.
The DEBT_ALL counts reproduce the pre-registered figures (47 closed 4, 47 fixed 1, 48: 2,
49: 26, 50: 36, 51 gate 35 = B6/B5 10 + B12 15 + B18 10, no clear owner 3; total 107); the script
asserts each one and would print `PROBLEM` otherwise. Default mode printed `GATE ABSENT`, exit 1.

`./.venv/Scripts/python.exe .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-ITEMS-CHECK.py.txt --inventory` (exit 0), verbatim:

```
G_P50 CR40-04 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P50 CR40-05 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P50 CR40-06 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P50 CR40-09 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P50 CR40-14 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P50 CR40-15 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P50 CR40-16 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P50 CR40-17 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P50 CR40-18 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P50 CR40-19 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P50 CR40-20 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
DEBT_B6 CR40-21 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
DEBT_B6 CR40-22 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P50 CR40R4-08 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P50 CR40R4-09 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P50 CR40R4-10 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P50 CR40R4-11 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P50 CR40R4-12 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P50 CR40R4-13 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P50 CR40R4-14 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P50 CR40R4-15 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
DEBT_B6 CR40R4-16 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P50 CR40R4-17 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P50 CR40R7-02 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P50 CR40R7-03 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P50 CR40R7-04 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
DEBT_B6 CR40R8-01 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P50 CR40R8-02 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
DEBT_B6 CR40R8-03 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
DEBT_B6 CR40R8-04 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
DEBT_B6 The slowest shard, shard-4, ran 3586.83 s .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P50 CR40R5-03 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P50 CR40R5-04 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P50 CR40R5-06 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
DEBT_B6 CR40R5-07 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
DEBT_B6 CR40R5-08 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P50 CR40R5-09 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
DEBT_B6 CR40R5-10 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P49 IN41-01 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P49 IN41-02 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P49 IN41-03 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P49 IN41-04 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P50 IN41-05 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P49 IN41-06 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P49 IN41-07 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P49 R2-IN42-02 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P47 R5-IN42-01 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P50 R5-IN42-02 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P50 R5-IN42-03 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P47 T-43-12 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P4445 T-43-13 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P47 T-43-14 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P4445 T-43-31 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P4445 T-43-34 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P4445 T-43-38 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P4445 T-43-50 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P47 T-43-52 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P4445 T-43-54 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P4445 T-43-57 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P4445 T-43-68 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P4445 T-43-72 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P4445 T-43-77 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P4445 T-43-84 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P4445 T-43-86 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P4445 T-43-89 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P48 CR43-08 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P48 CR43-09 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P49 CR43-10 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P50 CR43-11 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P49 GC43-IN-05 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P49 GC43-IN-07 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P47 GC43-IN-08 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P49 GC43B-IN-01 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P49 GC43B-IN-02 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P49 GC43C-IN-01 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P49 GC43C-IN-02 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P49 GC43C-IN-03 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P49 GC43D-IN-01 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P49 GC43D-IN-02 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P49 GC43D-IN-03 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P49 GC43D-IN-04 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P50 UR44-07 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P4445 R44-96 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P4445 R44-97 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P4445 R44-99 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P4445 R44-100 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P4445 R44-103 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P4445 R44-105 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P4445 R44-113 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P4445 R44-114 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P4445 R44-115 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P4445 R44-119 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P49 CR45-I1 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P49 CR45-I2 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P49 CR45-I3 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P49 CR45-I4 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P49 CR45-I5 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P50 CR45R2-I1 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
DEBT_NOOWN CR45R2-I2 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P50 CR45R2-I3 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P4445 CR45R2-W2 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P4445 CR45R2-W3 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P49 CR45R3-I1 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
DEBT_NOOWN 45-07 amended its own commit before any other commit .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
DEBT_NOOWN The 45-07 judge waives three Phase 40 binding messages .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P50 The 13 known failing ids are pre-existing and unchanged .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_P49 CR45R3-I2 .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md
G_V60_GATE CR45-W2 .planning/phases/46-closing-gate-review-packet-blocking-ruling/46-CHECKPOINT-CLOSING-GATE.md
G_V60_GATE T-45-62 .planning/phases/46-closing-gate-review-packet-blocking-ruling/46-CHECKPOINT-CLOSING-GATE.md
G_V60_GATE T-43-63 .planning/phases/46-closing-gate-review-packet-blocking-ruling/46-CHECKPOINT-CLOSING-GATE.md
G_V60_GATE T-43-64 .planning/phases/46-closing-gate-review-packet-blocking-ruling/46-CHECKPOINT-CLOSING-GATE.md
G_V60_GATE CR43-07 .planning/phases/46-closing-gate-review-packet-blocking-ruling/46-CHECKPOINT-CLOSING-GATE.md
G_V60_GATE T-44-119 .planning/phases/46-closing-gate-review-packet-blocking-ruling/46-CHECKPOINT-CLOSING-GATE.md
G_V60_GATE T-44-120 .planning/phases/46-closing-gate-review-packet-blocking-ruling/46-CHECKPOINT-CLOSING-GATE.md
G_V60_GATE T-44-118 .planning/phases/46-closing-gate-review-packet-blocking-ruling/46-CHECKPOINT-CLOSING-GATE.md
G_V60_GATE T-44-136 .planning/phases/46-closing-gate-review-packet-blocking-ruling/46-CHECKPOINT-CLOSING-GATE.md
G_V60_GATE ACCEPT .planning/phases/46-closing-gate-review-packet-blocking-ruling/46-CHECKPOINT-CLOSING-GATE.md
G_V60_GATE DEBT_ALL .planning/phases/46-closing-gate-review-packet-blocking-ruling/46-CHECKPOINT-CLOSING-GATE.md
G_V60_C4C5 WR41-02 .planning/v6.0-CLOSE-RULINGS.md C4
G_V60_C4C5 WR44-03 .planning/v6.0-CLOSE-RULINGS.md C4
G_V60_C4C5 CR45R3-W1 .planning/v6.0-CLOSE-RULINGS.md C4
G_V60_C4C5 W1 .planning/v6.0-CLOSE-RULINGS.md C4
G_V60_C4C5 W2 .planning/v6.0-CLOSE-RULINGS.md C4
G_V60_C4C5 W3 .planning/v6.0-CLOSE-RULINGS.md C4
DISCLOSURE_ONLY W4 .planning/v6.0-CLOSE-RULINGS.md C4
G_V60_C4C5 Nyquist .planning/v6.0-CLOSE-RULINGS.md C5
G_P47 HGOV-01 .planning/v6.1-DISPATCH-RULE.md
IN48 IN48-01 .planning/phases/48-entry-seal-path/48-RULINGS-EXECUTE.md R48-13
IN48 IN48-02 .planning/phases/48-entry-seal-path/48-RULINGS-EXECUTE.md R48-13
IN48 IN48-03 .planning/phases/48-entry-seal-path/48-RULINGS-EXECUTE.md R48-13
IN48 IN48-04 .planning/phases/48-entry-seal-path/48-RULINGS-EXECUTE.md R48-13
IN48 IN48-05 .planning/phases/48-entry-seal-path/48-RULINGS-EXECUTE.md R48-13
P48_VERIF WR48-04-ALIAS .planning/phases/48-entry-seal-path/48-VERIFICATION.md:11 (agent label)
P48_VERIF SEALPATH-1 .planning/phases/48-entry-seal-path/48-VERIFICATION.md:14 (agent label)
P48_VERIF SEALPATH-2 .planning/phases/48-entry-seal-path/48-VERIFICATION.md:14 (agent label)
P48_VERIF SEALPATH-3 .planning/phases/48-entry-seal-path/48-VERIFICATION.md:14 (agent label)
G_P48 R48-01 .planning/phases/48-entry-seal-path/48-RULINGS-PLAN.md
G_P48 R48-02 .planning/phases/48-entry-seal-path/48-RULINGS-PLAN.md
G_P48 R48-03 .planning/phases/48-entry-seal-path/48-RULINGS-PLAN.md
G_P48 R48-04 .planning/phases/48-entry-seal-path/48-RULINGS-PLAN.md
G_P48 R48-05 .planning/phases/48-entry-seal-path/48-RULINGS-PLAN.md
G_P48 R48-06 .planning/phases/48-entry-seal-path/48-RULINGS-PLAN.md
G_P48 R48-07 .planning/phases/48-entry-seal-path/48-RULINGS-EXECUTE.md
G_P48 R48-08 .planning/phases/48-entry-seal-path/48-RULINGS-EXECUTE.md
G_P48 R48-09 .planning/phases/48-entry-seal-path/48-RULINGS-EXECUTE.md
G_P48 R48-10 .planning/phases/48-entry-seal-path/48-RULINGS-EXECUTE.md
G_P48 R48-11 .planning/phases/48-entry-seal-path/48-RULINGS-EXECUTE.md
G_P48 R48-12 .planning/phases/48-entry-seal-path/48-RULINGS-EXECUTE.md
G_P48 R48-13 .planning/phases/48-entry-seal-path/48-RULINGS-EXECUTE.md
CR49 CR49-W1 .planning/phases/49-contract-store-terminal-retained-hardening/49-REVIEW-DISPOSITION.md Carried debt
CR49 CR49-W2 .planning/phases/49-contract-store-terminal-retained-hardening/49-REVIEW-DISPOSITION.md Carried debt
CR49 CR49-W3 .planning/phases/49-contract-store-terminal-retained-hardening/49-REVIEW-DISPOSITION.md Carried debt
CR49 CR49-W4 .planning/phases/49-contract-store-terminal-retained-hardening/49-REVIEW-DISPOSITION.md Carried debt
CR49 CR49-W5 .planning/phases/49-contract-store-terminal-retained-hardening/49-REVIEW-DISPOSITION.md Carried debt
CR49 CR49-I1 .planning/phases/49-contract-store-terminal-retained-hardening/49-REVIEW-DISPOSITION.md Carried debt
CR49 CR49-I2 .planning/phases/49-contract-store-terminal-retained-hardening/49-REVIEW-DISPOSITION.md Carried debt
CR49 CR49-I3 .planning/phases/49-contract-store-terminal-retained-hardening/49-REVIEW-DISPOSITION.md Carried debt
G_P49 R49-01 .planning/phases/49-contract-store-terminal-retained-hardening/49-RULINGS-PLAN.md
G_P49 R49-02 .planning/phases/49-contract-store-terminal-retained-hardening/49-RULINGS-PLAN.md
G_P49 R49-03 .planning/phases/49-contract-store-terminal-retained-hardening/49-RULINGS-PLAN.md
G_P49 R49-04 .planning/phases/49-contract-store-terminal-retained-hardening/49-RULINGS-EXECUTE.md
G_P49 R49-05 .planning/phases/49-contract-store-terminal-retained-hardening/49-RULINGS-EXECUTE.md
G_P49 R49-06 .planning/phases/49-contract-store-terminal-retained-hardening/49-RULINGS-EXECUTE.md
P50_14 CR50-I1 .planning/phases/50-test-governance-expected-failures-nyquist/50-14-SUMMARY.md carry
P50_14 CR50-I2 .planning/phases/50-test-governance-expected-failures-nyquist/50-14-SUMMARY.md carry
P50_14 CR50-I3 .planning/phases/50-test-governance-expected-failures-nyquist/50-14-SUMMARY.md carry
P50_14 CR50-I4 .planning/phases/50-test-governance-expected-failures-nyquist/50-14-SUMMARY.md carry
P50_14 CR50-I5 .planning/phases/50-test-governance-expected-failures-nyquist/50-14-SUMMARY.md carry
P50_14 R50-17 .planning/phases/50-test-governance-expected-failures-nyquist/50-14-SUMMARY.md carry
P50_14 R50-18 .planning/phases/50-test-governance-expected-failures-nyquist/50-14-SUMMARY.md carry
P50_15 R50-25 .planning/phases/50-test-governance-expected-failures-nyquist/50-15-SUMMARY.md carry R50-25-R5-IN42-02
SELFKEY R50-27 .planning/phases/50-test-governance-expected-failures-nyquist/50-15-SUMMARY.md carry R50-27-SELF-KEY
P50_15 CR50R2-W1 .planning/phases/50-test-governance-expected-failures-nyquist/50-15-SUMMARY.md carry CR50R2-W1
P50_15 CR50R2-I1 .planning/phases/50-test-governance-expected-failures-nyquist/50-15-SUMMARY.md carry CR50R2-I1
P50_15 CR50R2-I2 .planning/phases/50-test-governance-expected-failures-nyquist/50-15-SUMMARY.md carry CR50R2-I2
P50_16 CR50R3-W1 .planning/phases/50-test-governance-expected-failures-nyquist/50-16-SUMMARY.md carry
P50_16 CR50R3-I1 .planning/phases/50-test-governance-expected-failures-nyquist/50-16-SUMMARY.md carry
P50_16 CR50R3-I2 .planning/phases/50-test-governance-expected-failures-nyquist/50-16-SUMMARY.md carry
P50_16 CR50R3-I3 .planning/phases/50-test-governance-expected-failures-nyquist/50-16-SUMMARY.md carry
R50_30 T-50-114 .planning/phases/50-test-governance-expected-failures-nyquist/50-16-SUMMARY.md R50-30-SCRATCH-ROWS
R50_30 T-50-115 .planning/phases/50-test-governance-expected-failures-nyquist/50-16-SUMMARY.md R50-30-SCRATCH-ROWS
R50_30 T-50-122 .planning/phases/50-test-governance-expected-failures-nyquist/50-16-SUMMARY.md R50-30-SCRATCH-ROWS
G_P50 R50-01 .planning/phases/50-test-governance-expected-failures-nyquist/50-RULINGS-PLAN.md
G_P50 R50-02 .planning/phases/50-test-governance-expected-failures-nyquist/50-RULINGS-PLAN.md
G_P50 R50-03 .planning/phases/50-test-governance-expected-failures-nyquist/50-RULINGS-PLAN.md
G_P50 R50-04 .planning/phases/50-test-governance-expected-failures-nyquist/50-RULINGS-PLAN.md
G_P50 R50-05 .planning/phases/50-test-governance-expected-failures-nyquist/50-RULINGS-PLAN.md
G_P50 R50-06 .planning/phases/50-test-governance-expected-failures-nyquist/50-RULINGS-PLAN.md
G_P50 R50-07 .planning/phases/50-test-governance-expected-failures-nyquist/50-RULINGS-PLAN.md
G_P50 R50-08 .planning/phases/50-test-governance-expected-failures-nyquist/50-RULINGS-PLAN.md
G_P50 R50-09 .planning/phases/50-test-governance-expected-failures-nyquist/50-RULINGS-EXECUTE.md
G_P50 R50-10 .planning/phases/50-test-governance-expected-failures-nyquist/50-RULINGS-EXECUTE.md
G_P50 R50-11 .planning/phases/50-test-governance-expected-failures-nyquist/50-RULINGS-EXECUTE.md
G_P50 R50-12 .planning/phases/50-test-governance-expected-failures-nyquist/50-RULINGS-EXECUTE.md
G_P50 R50-13 .planning/phases/50-test-governance-expected-failures-nyquist/50-RULINGS-EXECUTE.md
G_P50 R50-14 .planning/phases/50-test-governance-expected-failures-nyquist/50-RULINGS-EXECUTE.md
G_P50 R50-15 .planning/phases/50-test-governance-expected-failures-nyquist/50-RULINGS-EXECUTE.md
G_P50 R50-16 .planning/phases/50-test-governance-expected-failures-nyquist/50-RULINGS-EXECUTE.md
G_P50 R50-19 .planning/phases/50-test-governance-expected-failures-nyquist/50-RULINGS-EXECUTE.md
G_P50 R50-20 .planning/phases/50-test-governance-expected-failures-nyquist/50-RULINGS-EXECUTE.md
G_P50 R50-21 .planning/phases/50-test-governance-expected-failures-nyquist/50-RULINGS-EXECUTE.md
G_P50 R50-22 .planning/phases/50-test-governance-expected-failures-nyquist/50-RULINGS-EXECUTE.md
G_P50 R50-23 .planning/phases/50-test-governance-expected-failures-nyquist/50-RULINGS-EXECUTE.md
G_P50 R50-24 .planning/phases/50-test-governance-expected-failures-nyquist/50-RULINGS-EXECUTE.md
G_P50 R50-26 .planning/phases/50-test-governance-expected-failures-nyquist/50-RULINGS-EXECUTE.md
G_P50 R50-28 .planning/phases/50-test-governance-expected-failures-nyquist/50-RULINGS-EXECUTE.md
G_P50 R50-29 .planning/phases/50-test-governance-expected-failures-nyquist/50-RULINGS-EXECUTE.md
G_P50 R50-30 .planning/phases/50-test-governance-expected-failures-nyquist/50-RULINGS-EXECUTE.md
Q_R44_98 R44-98 .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-RULINGS-REVIEW.md
Q_R44_101 R44-101 .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-RULINGS-REVIEW.md
Q_R44_102 R44-102 .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-RULINGS-REVIEW.md
Q_QR44_01 QR44-01 .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-RULINGS-REVIEW.md R44-104
Q_QR44_02 QR44-02 .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-RULINGS-REVIEW.md R44-104
Q_QR44_03 QR44-03 .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-RULINGS-REVIEW.md R44-104
Q_QR44_04 QR44-04 .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-RULINGS-REVIEW.md R44-104
Q_R44_118 R44-118 .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-RULINGS-REVIEW.md
DEBT_ALL DEBT_B6 10
DEBT_ALL DEBT_NOOWN 3
DEBT_ALL G_P47 5
DEBT_ALL G_P48 2
DEBT_ALL G_P49 26
DEBT_ALL G_P50 36
DEBT_ALL G_P4445 25
COUNT SELFKEY 1
COUNT IN48 5
COUNT P48_VERIF 4
COUNT CR49 8
COUNT P50_14 7
COUNT P50_15 4
COUNT P50_16 4
COUNT R50_30 3
COUNT DEBT_B6 10
COUNT DEBT_NOOWN 3
COUNT G_V60_GATE 11
COUNT G_V60_C4C5 7
COUNT G_P47 6
COUNT G_P48 15
COUNT G_P49 32
COUNT G_P50 62
COUNT G_P4445 25
COUNT Q_QR44_01 1
COUNT Q_QR44_02 1
COUNT Q_QR44_03 1
COUNT Q_QR44_04 1
COUNT Q_R44_98 1
COUNT Q_R44_101 1
COUNT Q_R44_102 1
COUNT Q_R44_118 1
COUNT DISCLOSURE_ONLY 1
TOTAL 216
```

`./.venv/Scripts/python.exe .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-ITEMS-CHECK.py.txt --self-test` (exit 0), verbatim:

```
ok clean: 0 problems
ok id dropped: 1 problems
ok id doubled: 2 problems
ok id in the wrong item: 1 problems
ok extra id: 1 problems
ok twelve-pick moved to a single: 2 problems
ok Q11 item covering two ids: 3 problems
ok disclosure id dropped: 1 problems
ok unknown item: 1 problems
SELF-TEST 9/9
```

## 51-02 Task 2 -- items, neutral pinned texts, manifest rows

Agent-written; it rules on nothing. `tests/v61_closing_gate.py` pins the 25 items in ASK_CALLS
order, COVERS for all 25 (the Q11 items each cover their one id), DISCLOSURE_ONLY `("W4",)`,
R51_04_PICKS, the labels, values and descriptions, and QUESTIONS for the 17 single and group
items. The quote-span helpers (QUOTE_BEGIN, QUOTE_END, quote_spans, outside_spans,
QUOTE_SPAN_EXEMPT_SWEEPS) are already in this commit so that the Task 2 sweep test reads them and
needs no edit in Task 3; no text holds a span yet.

Pre-pin sweep (scratch script, before QUESTIONS_DIGEST was pinned): every header, title,
question, label and description through the `(Recommended)` ban, PREFERENCE_RE,
AGENT_CONCLUSION_PATTERN, authorizing_text_problems, BARE_WORD, DISCOVERY_TOKENS,
assessment_problems and ruling_text_problems; and each covered id looked up as a whole token in
every question. Output, verbatim:

```
TEXTS 217 HITS 0
PLACEMENT PROBLEMS 0
MAX QUESTION LENGTH 957
```

No sweep hit, so no text was reworded. PLACEMENT PROBLEMS 0: each covered id is named in its own
question and in no other.

QUESTIONS_DIGEST measured once and pinned: `962218ef3d978ebf0c86a012d129403d0ea6c85a323de22c19d3a27ac81063ab`.

Default mode of `51-ITEMS-CHECK.py.txt` against the working-tree module (exit 0), verbatim:

```
PROBLEMS 0
```

Single-file run of the new test file: first run `1 failed, 5 passed in 3.08s` (the planted
next-step control expected one hit; "open DEMO-5 next" carries two pinned words, `demo-5` and
`open demo`; the expectation was corrected to both). Second run: `6 passed in 2.70s`, the figure
used for the estimate row (`"seconds": 2.7`, the canonical JSON form of 2.70, as the file is held
to `json.dumps(indent=2)` form).

Manifest. Floor probe before the rows: `shard-6 recorded 1735 floor 1678 margin 57`,
`shard-1 recorded 46 floor 8 margin 38` (pre-registered 57 and 38). D5: shard-6 (lowest
recorded seconds, 2923.06, room 57 >= 40). The path was first appended at the end of shard-6's
`files`; the verify run then printed `1 failed, 16 passed in 4.36s`
(`test_every_test_file_is_assigned_to_exactly_one_shard`: `['shard-6 is not sorted']`). Both
files were restored from their backups (sha256 `d19b7540...` and `a1fb3ac2...` reproduced) and the
path and the estimate row were inserted at their sorted positions, before
`tests/test_v6_closing_gate.py` (`partition_problems` and the estimate loader both require path
order). Removed lines in the diff from P0: `0`. Floor probe after: `shard-6 recorded 1735 floor
1684 margin 51`, `['shard-6']`.

Verify (`tests/test_v61_closing_gate.py tests/test_suite_shard_partition.py`):
`17 passed in 4.19s`. Extra run, `tests/test_suite_shard_six_tools.py` (reads the estimate file):
`38 passed in 16.74s`. ruff on both Python files: `All checks passed!`.

## 51-02 Task 3 -- Q11 spans

Agent-written; it rules on nothing. R51-05's selection, verbatim (`51-RULINGS-PLAN.md`):
"Extend the span exemption (Recommended)". QUOTE_SPAN_EXEMPT_SWEEPS is exactly
`("(Recommended)", "PREFERENCE_RE", "AGENT_CONCLUSION_PATTERN", "assessment_problems",
"ruling_text_problems")`.

Slice ranges. The plan registered R44-102 :1863-1883 and R44-104 :1923-1946; measured from the
`**Question:**` line they are 1865-1883 and 1925-1946 (lines 1863 and 1923 are the section
headings). The executor stopped under template rule 14; the ruling is R51-07, recorded in
`51-RULINGS-EXECUTE.md` (ec4600dcdf), not here. The ranges used under R51-07 are R44-98
1779-1788, R44-101 1835-1846, R44-102 1865-1883, R44-104 1925-1946, R44-118 2213-2216. The
51-02 Task 1-2 deviations stand under R51-08 (same file). The in-memory measurement behind the
stop, verbatim:

```
R44-98 anchored 1779-1788 registered 1779-1788 SAME
    anchored: (Recommended)=True, PREFERENCE_RE=True, AGENT_CONCLUSION_PATTERN=True, assessment_problems=True, ruling_text_problems=True, authorizing_text_problems=False, BARE_WORD=False, DISCOVERY_TOKENS=False, next-step words=[]
    registered: (Recommended)=True, PREFERENCE_RE=True, AGENT_CONCLUSION_PATTERN=True, assessment_problems=True, ruling_text_problems=True, authorizing_text_problems=False, BARE_WORD=False, DISCOVERY_TOKENS=False, next-step words=[]
R44-101 anchored 1835-1846 registered 1835-1846 SAME
    anchored: (Recommended)=True, PREFERENCE_RE=True, AGENT_CONCLUSION_PATTERN=True, assessment_problems=True, ruling_text_problems=True, authorizing_text_problems=False, BARE_WORD=False, DISCOVERY_TOKENS=False, next-step words=[]
    registered: (Recommended)=True, PREFERENCE_RE=True, AGENT_CONCLUSION_PATTERN=True, assessment_problems=True, ruling_text_problems=True, authorizing_text_problems=False, BARE_WORD=False, DISCOVERY_TOKENS=False, next-step words=[]
R44-102 anchored 1865-1883 registered 1863-1883 DIFFERS
    registered lines 1863-1864 not in the anchored slice: ['## R44-102, header "Frame sweep"', '']
    anchored: (Recommended)=True, PREFERENCE_RE=True, AGENT_CONCLUSION_PATTERN=True, assessment_problems=True, ruling_text_problems=True, authorizing_text_problems=False, BARE_WORD=False, DISCOVERY_TOKENS=False, next-step words=[]
    registered: (Recommended)=True, PREFERENCE_RE=True, AGENT_CONCLUSION_PATTERN=True, assessment_problems=True, ruling_text_problems=True, authorizing_text_problems=False, BARE_WORD=False, DISCOVERY_TOKENS=False, next-step words=[]
R44-104 anchored 1925-1946 registered 1923-1946 DIFFERS
    registered lines 1923-1924 not in the anchored slice: ['## R44-104, header "QR44 Info"', '']
    anchored: (Recommended)=True, PREFERENCE_RE=True, AGENT_CONCLUSION_PATTERN=True, assessment_problems=True, ruling_text_problems=True, authorizing_text_problems=False, BARE_WORD=False, DISCOVERY_TOKENS=False, next-step words=[]
    registered: (Recommended)=True, PREFERENCE_RE=True, AGENT_CONCLUSION_PATTERN=True, assessment_problems=True, ruling_text_problems=True, authorizing_text_problems=False, BARE_WORD=False, DISCOVERY_TOKENS=False, next-step words=[]
R44-118 anchored 2213-2216 registered 2213-2216 SAME
    anchored: (Recommended)=False, PREFERENCE_RE=True, AGENT_CONCLUSION_PATTERN=True, assessment_problems=True, ruling_text_problems=True, authorizing_text_problems=False, BARE_WORD=False, DISCOVERY_TOKENS=False, next-step words=[]
    registered: (Recommended)=False, PREFERENCE_RE=True, AGENT_CONCLUSION_PATTERN=True, assessment_problems=True, ruling_text_problems=True, authorizing_text_problems=False, BARE_WORD=False, DISCOVERY_TOKENS=False, next-step words=[]
```

Each anchor is unique in the file and each slice is ASCII. The eight Q11 questions are pinned with
their slices held in `Q11_QUOTES`; `q11_quote(item)` slices the committed blob at HEAD with
`slice_quote`. Pre-pin sweep over all 225 texts, the exempt members reading outside the spans
(verbatim):

```
TEXTS 225 HITS 0
```

Ids of other items appear only inside verbatim spans (17 occurrences, e.g. R44-102 inside the
R44-104 slice, T-44-136 inside the R44-118 bullet); outside the spans: `PLACEMENT OUTSIDE SPANS 0`.
No sweep fires on a verbatim span under the five-member exemption, so nothing was shortened.

Disarm observations, in memory through `pytest.MonkeyPatch` objects undone in `finally`
(scratch script; the repository is not edited). Per member: removed from the tuple, the hits
over the eight real Q11 questions; the member's sweep disarmed, the load-bearing helper's
failures (verbatim):

```
(Recommended): removed from the tuple -> 7 of 8 Q11 questions hit; sweep disarmed -> ['(Recommended): leg a', '(Recommended): leg b']
PREFERENCE_RE: removed from the tuple -> 8 of 8 Q11 questions hit; sweep disarmed -> ['PREFERENCE_RE: leg a', 'PREFERENCE_RE: leg b']
AGENT_CONCLUSION_PATTERN: removed from the tuple -> 8 of 8 Q11 questions hit; sweep disarmed -> ['AGENT_CONCLUSION_PATTERN: leg a', 'AGENT_CONCLUSION_PATTERN: leg b']
assessment_problems: removed from the tuple -> 8 of 8 Q11 questions hit; sweep disarmed -> ['assessment_problems: leg a', 'assessment_problems: leg b']
ruling_text_problems: removed from the tuple -> 8 of 8 Q11 questions hit; sweep disarmed -> ['ruling_text_problems: leg a', 'ruling_text_problems: leg b']
armed -> []
```

`(Recommended)` hits 7 of 8: the R44-118 bullet holds no `(Recommended)`. Leg c against a widened
tuple (each non-exempt sweep added to it in memory), verbatim:

```
authorizing_text_problems: tuple widened by it -> planted inside the span fires: False
BARE_WORD: tuple widened by it -> planted inside the span fires: False
DISCOVERY_TOKENS: tuple widened by it -> planted inside the span fires: False
restored True
```

That is, a widened tuple would silence leg c, and `test_the_quote_span_exempt_set_is_exactly_the_ruled_five`
pins the tuple to the five.

QUESTIONS_DIGEST re-measured once, after the eight Q11 questions were added (Task 2's value was
`962218ef3d978ebf0c86a012d129403d0ea6c85a323de22c19d3a27ac81063ab`):
`3bfda24da85e1c7505b15c43d81941399472e1092acb4f46d7891899a6865803`.

Runs. `tests/test_v61_closing_gate.py`, first run: `1 failed, 9 passed in 3.31s`. My own
added assertion that the delegation's quoted text occurs once in the source failed: it occurs at
:1716 and again at :1735. The assertion now requires it once directly under the
`## R44-95, developer message (verbatim)` heading. Second run: `10 passed in 4.16s`.
Default mode of `51-ITEMS-CHECK.py.txt`: `PROBLEMS 0`, exit 0. The acceptance print:
`25 [4, 4, 2, 4, 3, 4, 4] ['(Recommended)', 'AGENT_CONCLUSION_PATTERN', 'PREFERENCE_RE',
'assessment_problems', 'ruling_text_problems']`. ruff on both Python files: `All checks passed!`.
`grep -c '^def test_' tests/test_v61_closing_gate.py`: `10`.

## 51-03 Task 1 -- RED by planted defect

P0 `b04a9d8991`, N0 `268`. S1: the venv imports
`C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`. Pre-registered: `grep -c '^def test_'`
gave `10` before this task (51-02-SUMMARY.md).

Gate-plan trap 1, the seven header statements swept with 51-02's `_text_problems` (all eight
SWEEPS members) before pinning: `TEXTS 7 HITS 0`. The whole agent-authored text of the skeleton
(header, 25 headings, Presented in and Covers ids lines): `TEXTS 91 HITS 0`. No statement was
reworded.

Each defect below was planted in memory only: a scratch plugin applied `pytest.MonkeyPatch.setattr`
to the imported `v61_closing_gate` module in `pytest_configure` and undid it in
`pytest_unconfigure`, one process per plant, one node id per run (`-p tests.aa4_suite_netblock`).
No repository file was edited to plant a defect. Each run's final line was `1 failed`.

1. `_skeleton_header` drops the line holding HEADER_STATEMENTS[4].
   `test_the_skeleton_header_carries_every_pinned_statement` failed at
   `assert header.count(statement) == 1, statement` (`:483`):
   "AssertionError: This checkpoint is never auto-approvable, whatever `workflow.auto_advance`
   says." / `assert 0 == 1`. `1 failed in 0.32s`.
2. `covers_line` drops the last id. Same test, at the block-shape assertion (`:495`):
   `At index 4 diff: '**Covers ids:** IN48-01, IN48-02, IN48-03, IN48-04' != '**Covers ids:**
   IN48-01, IN48-02, IN48-03, IN48-04, IN48-05'`. `1 failed in 0.39s`.
3. `_misplaced_ruling_problems` returns `[]`.
   `test_checkpoint_state_is_not_performed_until_a_ruling_exists` failed at
   `assert g.checkpoint_state(in_header) == "PERFORMED"` (`:537`):
   `assert 'NOT_PERFORMED' == 'PERFORMED'`. `1 failed in 0.33s`.
4. `provenance_date` reads every provenance line as the orchestrator's sentence. Same test, at
   `assert g.record_problems(form) != [], label` (`:557`):
   `AssertionError: provenance replaced by agent text` / `assert [] != []`. `1 failed in 0.33s`.
5. `encode_notes` trims edge whitespace. `test_typed_text_round_trips_exactly` failed at
   `assert g.decoded_notes(applied, item) == typed, item` (`:570`): `AssertionError: SELFKEY`,
   the decoded text lacking its leading and trailing space. `1 failed in 0.37s`.
6. `ruled_value` maps typed text equal to an offered label onto that option. Same test, at
   `assert g.ruled_value(same, item) == g.FREE_TEXT_RECORDED, (item, label)` (`:581`):
   `AssertionError: ('SELFKEY', 'Accept the outcome as recorded')` /
   `assert 'ACCEPTED_AS_RECORDED' == 'FREE_TEXT_RECORDED'`. `1 failed in 0.35s`.
7. `_notes_line_for` stores text beside an offered label.
   `test_apply_answers_refuses_what_it_cannot_store` failed in `_refused` (`:471`) for the case
   "text beside an offered label": `Failed: DID NOT RAISE <class
   'v61_closing_gate.AnswerRefusedError'>`. `1 failed in 0.34s`.
8. `_is_unruled` returns True for every body, so `apply_answers` writes over a ruled item.
   `test_a_ruled_item_is_never_overwritten_is_load_bearing` failed at its first `_refused(answers,
   ruled)` (`:471`): `Failed: DID NOT RAISE <class 'v61_closing_gate.AnswerRefusedError'>`.
   `1 failed in 0.33s`.

GREEN, unplanted, whole gate file: `15 passed in 4.89s`. Before that, the first run of the new
tests gave `2 failed, 13 passed in 4.90s` on two assertions of my own, corrected before commit: the
planted-header control fires three sweeps, not one (`AGENT_CONCLUSION_PATTERN`,
`assessment_problems`, `ruling_text_problems`, measured), and the agent-text provenance plant must
name AskUserQuestion to reach the sentence check rather than the missing-line check.

Acceptance print: `[] NOT_PERFORMED [] 0`.

## 51-03 Task 2 -- RED by planted defect and rehearsal

After the Task 1 commit `1dee7a4330`: `tests/test_lint_line_length_regression.py` with
`tests/test_suite_shard_partition.py` gave `19 passed in 4.17s`; the floor probe gave shard-6
margin 42 (`recorded 1735 floor 1693`), every other shard unchanged.

The rehearsal (gate-plan traps 2-3), in memory, before anyone is asked. The plan's verify printed
`(25, [[], [], [], []], True)`, exit 0: 25 problems on the skeleton; `[]` with `rehearsal=True` for
all-accept, all-decline, all-not-ruling and other-free-text; partial non-empty. The gate file with
the four new tests: `19 passed in 6.14s`.

Planted the same way as Task 1 (scratch plugin, `pytest.MonkeyPatch` on the imported module, one
process per plant, one node id, nothing on disk edited). Each run's final line was `1 failed`.

1. `gate_problems` runs with `_relay_problems` returning `[]` (provenance ignored).
   `test_the_gate_fails_unperformed_and_passes_only_on_a_relayed_answer` failed at
   `assert real != [], name` (`:699`): `AssertionError: all-accept` / `assert [] != []`.
   `1 failed in 0.42s`.
2. `_relay_problems` reads the real path as the rehearsal path, so the synthetic date is accepted.
   Same test, same assertion (`:699`): `AssertionError: all-accept` / `assert [] != []`.
   `1 failed in 0.50s`.
3. `_unasked_problems` returns `[]`. Same test, at `assert g.gate_problems(skeleton) == unasked`
   (`:692`): `assert [] == ['SELFKEY: no...t asked', ...]`, `Right contains 25 more items`.
   `1 failed in 0.37s`.
4. The rehearsal reading of `_relay_problems` accepts a missing or unparseable provenance (date
   None). Same test, at the mutated-copy assertion
   `assert f"{first}: provenance not relayed" in g.gate_problems(removed, rehearsal=True)`
   (`:732`): `assert 'SELFKEY: provenance not relayed' in ['SELFKEY: ruling body carries a line
   outside its three-line grammar', 'SELFKEY: ruled without an AskUserQuestion provenance line']`.
   `1 failed in 0.92s`.
5. `closed_ids` also closes the last item's ids whenever it closes any.
   `test_a_partial_ruling_closes_only_the_ids_it_names` failed at
   `assert g.closed_ids(partial) == _covered(answered)` (`:743`): `Extra items in the left set:
   'R44-118'`. `1 failed in 0.40s`.
6. `closed_ids` also closes the ids of items answered Not ruling now.
   `test_not_ruling_now_closes_nothing` failed at `assert g.closed_ids(form) == frozenset()`
   (`:762`): `Extra items in the left set: 'CR40-17' 'CR45-I3' 'R49-03' 'R50-24' 'QR44-01'...`.
   `1 failed in 0.37s`.
7. `closed_ids` also closes the ids of FREE_TEXT_RECORDED items.
   `test_every_rehearsed_form_passes_every_record_check` failed at
   `assert g.closed_ids(other) == everything - _covered(typed_items)` (`:808`): `Extra items in the
   left set: 'R50-27' 'T-43-12' 'HGOV-01' 'GC43-IN-08' 'R5-IN42-01'...`. `1 failed in 0.56s`.
8. `rehearse` alters the typed text after `apply_answers` (the tag cut to `TEST`). Same test, at
   `assert g.decoded_notes(form, item) == typed, (name, item)` (`:793`):
   `AssertionError: ('other-free-text', 'SELFKEY')`. `1 failed in 0.42s`.

`grep -c '^def test_' tests/test_v61_closing_gate.py`: `19` (10 + 5 + 4, cap 40).

## 51-04 Task 1 -- CLAUDE.md over committed trees and the no-action rule

P0 `6f51051f99`, N0 `268` (pre-registered, reproduced). Pre-registered figures reproduced:
`SC4=0`; `1e84ed5e89` resolves to `1e84ed5e898910dccc3bcb19511db861d0011ad7`; `git show
HEAD:CLAUDE.md | sha256sum` printed `615e609ad7988ff89000081dc6da6c028e11bd17071fd6fa88b7f0e433da9cb1`
and `| wc -c` printed `9477`; CLAUDE.md last touched at `de26f2aedd`; `git diff --quiet
de26f2aedd~1 de26f2aedd -- CLAUDE.md` printed `D=1`; `de26f2aedd~1` is
`cf5e3de3f1f4c62e1c7ee2c79b17f68feede2d43`.

Pinned text: no offered label (75) or description (75) holds a RUN_ACTION_WORDS word, so nothing
was reworded and QUESTIONS_DIGEST is unchanged.

In-memory legs (scratch probe, writes nothing), verbatim:

```
pinned labels 75 descriptions 75 values 5
no_action_problems over pinned text: []
claude_md_problems(OPENING_COMMIT, HEAD): []
planted opening cf5e3de3f1 -> CLAUDE.md: the blob at HEAD differs from the blob at cf5e3de3f1f4c62e1c7ee2c79b17f68feede2d43
planted opening cf5e3de3f1 -> CLAUDE.md: the sha256 at cf5e3de3f1f4c62e1c7ee2c79b17f68feede2d43 is not the pinned digest
planted opening cf5e3de3f1 -> CLAUDE.md: 7646 bytes at cf5e3de3f1f4c62e1c7ee2c79b17f68feede2d43, pinned 9477
planted description armed: ["description 'CR49: TEST INPUT -- start the next one.': holds 'start'"]
planted description, RUN_ACTION_WORDS emptied: []
restored: ["description 'CR49: TEST INPUT -- start the next one.': holds 'start'"]
```

Gate test file after the four new tests: `23 passed in 6.44s`.

## 51-04 Task 2 -- F from committed records, the record committed alone, the skeleton

The skeleton was written by `write_skeleton()` (10811 bytes, CR 0). It holds no ruling.

Gate test file before this task's commit, with the skeleton written and not yet committed:
`1 failed, 27 passed in 7.46s`. The one failure is
`test_the_ruling_commit_follows_the_records_commit`:
`committed_ruling_problems()` returned
`['.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-CHECKPOINT-CLOSING-GATE.md: absent at HEAD']`.
An absent record at HEAD is reported as a problem rather than read as unruled. The test passes
only once the skeleton is committed.

Planted-defect RED, all in memory. A scratch pytest plugin applies `pytest.MonkeyPatch` to the
imported module before each test, chosen by an environment variable, with one process per plant.
Each run selected one node id. The lines are verbatim from the output files.

- `always-empty` (`ruling_commit_problems` returns `[]`), node
  `test_the_ruling_commit_rule_is_load_bearing`: `AssertionError: R touching two files`,
  `1 failed in 0.50s`.
- `no-window-count` (problems naming "between F and R" dropped), same node:
  `AssertionError: a third commit between F and R`, `1 failed in 0.51s`.
- `no-r-checks` (problems starting "R " dropped), same node:
  `AssertionError: R touching two files`, `1 failed in 0.50s`.
- `no-f-check` (problems holding "F " dropped; this also drops the window problems), same node:
  `AssertionError: a third commit between F and R`, `1 failed in 0.51s`.
- `first-of-many-lines` (`freeze_commit_from` returns the first of several mismatch lines), node
  `test_the_freeze_commit_is_read_from_committed_records`:
  `Failed: DID NOT RAISE <class 'v61_closing_gate.FreezeCommitError'>`, `1 failed in 0.47s`.

## 51-04 Task 3 -- the EMS record skeleton and its committed check

`51-EMS-RECORD.md` holds Record 1 and Record 2, each the single line of the unperformed state.
Its command section holds no command text: this executor's dispatch forbids it to prepare the EMS
command, so the orchestrator writes it. `51-EMS-CHECK.py.txt` reads only the record file.

`./.venv/Scripts/python.exe $PH/51-EMS-CHECK.py.txt` (no argument), unpiped, verbatim:

```
RECORD 1 NOT PERFORMED
RECORD 2 NOT PERFORMED
PROBLEMS 0
```

`./.venv/Scripts/python.exe $PH/51-EMS-CHECK.py.txt --self-test`, unpiped, verbatim:

```
both not performed: RECORD 1 NOT PERFORMED | RECORD 2 NOT PERFORMED | PROBLEMS 0 -> ok
record 1 required, not performed: RECORD 1 NOT PERFORMED | RECORD 2 NOT PERFORMED | PROBLEMS 1 -> ok
one taken: RECORD 1 TAKEN | RECORD 2 NOT PERFORMED | PROBLEMS 0 -> ok
one taken, record 2 required: RECORD 1 TAKEN | RECORD 2 NOT PERFORMED | PROBLEMS 1 -> ok
both equal: RECORD 1 TAKEN | RECORD 2 TAKEN | RECORDS EQUAL | PROBLEMS 0 -> ok
differ in HEAD: RECORD 1 TAKEN | RECORD 2 TAKEN | RECORDS DIFFER | DIFFERS HEAD '1111111111111111111111111111111111111111' -> '3333333333333333333333333333333333333333' | PROBLEMS 0 -> ok
differ in branch: RECORD 1 TAKEN | RECORD 2 TAKEN | RECORDS DIFFER | DIFFERS branch 'feature/placeholder-branch' -> 'feature/placeholder-branch-two' | PROBLEMS 0 -> ok
differ in count: RECORD 1 TAKEN | RECORD 2 TAKEN | RECORDS DIFFER | DIFFERS count '118' -> '119' | PROBLEMS 0 -> ok
malformed printed fence: RECORD 1 TAKEN | RECORD 2 MALFORMED | PROBLEMS 1 -> ok
no calendar date: RECORD 1 MALFORMED | RECORD 2 NOT PERFORMED | PROBLEMS 1 -> ok
record 2 heading missing: RECORD 1 NOT PERFORMED | RECORD 2 ABSENT | PROBLEMS 1 -> ok
a carriage return: RECORD 1 ABSENT | RECORD 2 ABSENT | PROBLEMS 3 -> ok
SELF-TEST 12/12
```

`--require-taken 1` over the real record prints
`PROBLEM ## Record 1 is required taken, and is NOT PERFORMED` and `PROBLEMS 1`, and exits 1.

Acceptance greps: `grep -c "standars"` on the check prints `0`. `grep -c "Not performed."` on the
record prints `2`. Both files have CR 0. The check has no line over 100 columns, no tab and no
non-ASCII byte.

## 51-05 Task 1 -- import probe

P0 `197d0fddfc`, N0 `268` (reproduced). The scratch probe `p51-05-import.py` (scratchpad, not
committed) imports each research A5 primitive from `v6_closing_packet` and calls it on a Phase 51
input (`51-RULINGS-EXECUTE.md`, start `## R51-06, header`). Its output, verbatim:

```
evaluation_commit (Phase 46 ledger): 06438fc02185ee76e77ce4476b0fd15030d7c3d7
g46.OPENING_COMMIT: ba327723bc234c68ba6e935f6d896cd445424098
blob_at: OK 16538
earliest_commit_holding: OK '3c0aa4ca4200761e8ecc3a4e08ff25b6d1225a75'
slice_quote: OK '## R51-06, header "51-01 leg"'
quote_block: RAISED QuoteMarkerError: no commit holds '## R51-06, header' in .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-RULINGS-EXECUTE.md
find_quote_blocks: OK ['Q51-A']
scannable_text: OK 'intro\n**Quoted verbatim from .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-RULINGS-EXECUTE.md at aaaaaaaaaa line 1 (quote Q
block_problems: OK ["quote Q51-A: no commit holds '## R51-06, header' in .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-RULINGS-EXECUTE.md"]
assessment_problems: OK ['assessment word: harmless']
opening_claude_text: OK (9439, 'ba327723bc234c68ba6e935f6d896cd445424098')
ruling_text_problems: OK ['ruling claim: The developer accepted']
unmeasured_number_problems(known given): OK ['line 1: unmeasured number: The packet has 12 rows.']
unmeasured_number_problems(default known): OK ['line 1: unmeasured number: See `.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-RULINGS-EXECUTE.md` here.']
unmeasured_number_problems on a v6.1 FIG line: OK ['line 1: unmeasured number: FIG shard_3 = 3074.73 | source: tests/suite_shards.json@abcdef1 | command: git show']
HEADING_SHAPES item ids are Phase 46's: OK '(?<![\\w-])(?:DEBT_CR45_W2|DEBT_CR43_07|DEBT_T44_119|DEBT_T44_120|DEBT_T44_118|DE'
```

Each primitive, as `tests/v61_closing_packet.py` uses it:

- `slice_quote`: imported. Pure over its text.
- `find_quote_blocks`: imported. Pure over its text.
- `scannable_text`: imported. Pure over its text.
- `assessment_problems`: imported. Pure; `ASSESSMENT_WORDS` is not Phase-bound.
- `ruling_text_problems`: imported. It takes CLAUDE.md text as a parameter. `packet_problems`
  runs its four parts as named sweeps of their own (no-ruling, authorizing terms, PREFERENCE_RE,
  AGENT_CONCLUSION_PATTERN), with the same problem texts, so that each can be disarmed alone; the
  imported-identity test asserts the parts equal the imported whole, problem for problem.
- `unmeasured_number_problems`: imported, always called with `known` given. Its default `known`
  reads the references at the Phase 46 K (the default-known line above flags a Phase 51 path).
  `references()` here builds them at HEAD through `v6_closing_packet._references_at`, a private
  name used by import. It skips only the Phase 46 FIG form, so `number_problems` blanks each
  well-formed v6.1 FIG line first, keeping line numbers. Its `HEADING_SHAPES` still removes the
  Phase 46 item ids from heading lines; no v6.1 item id is removed.
- `blob_at`: imported. Parameterised by root, commit and path.
- `earliest_commit_holding`: imported. Parameterised; HEAD when `at` is None.
- `quote_block`: copy-adapted. It slices at `evaluation_commit`, the K that the Phase 46 ledger
  records (`06438fc021`), so no Phase 51 start marker is found (RAISED above). The copy slices at
  the earliest commit reachable from HEAD holding the start.
- `block_problems`: copy-adapted, for the same reason (the problem above), and because it runs
  `agent_quote_problems` over the Phase 46 tables and the v6.0 CLAUDE.md. The copy checks quote
  blocks at HEAD and reports each derived block as a problem (no v6.1 derived kind is defined
  yet). It does not carry the Phase 46 agent-quote sweep.
- `opening_claude_text`: copy-adapted. It reads `g46.OPENING_COMMIT` (`ba327723bc`, 9439
  characters); the copy reads the v6.1 opening commit `v61_closing_gate.OPENING_COMMIT`.

## 51-05 Task 1 -- FIG grammar, sweeps, shard row

Test runs of `tests/test_v61_closing_packet.py`, each final line verbatim:

- first: `2 failed, 2 passed in 1.21s`. Both failures were wrong expectations in the new test,
  not defects of the module: `line 4` expected where the scannable text (block body removed) gives
  `line 3`; and the preference plant `We suggest it.` is also an AGENT_CONCLUSION_PATTERN hit
  (`conclusion: agent conclusion: We suggest`), so it was not a single-sweep plant. The plant
  became `A third way is preferred.`.
- after that change: `4 passed in 1.29s` (the estimate row's figure).

`test_each_packet_sweep_is_load_bearing` holds, for each of the nine flags, the exact problems
armed, `[]` with the flag cleared in memory through the `monkeypatch` parameter, and the exact
problems again after `monkeypatch.undo()`.

Floor probe `./.venv/Scripts/python.exe -B $PH/51-SHARD-FLOOR-PROBE.py.txt`, before the row:
shard-1 margin 38, shard-2 735, shard-3 400, shard-4 601, shard-5 499, shard-6 29 (57 minus the
gate file's 28). The packet test file is capped at 40 top-level tests across 51-05..51-07, so
shard-6 and shard-1 have no room, and the D5 rule gives shard-3 (recorded seconds 3074.73, the
lowest among the shards with room), as pre-registered. After the row: shard-3 recorded 1151 floor
755 margin 396. The path is appended at the end of shard-3's `files` (its sorted position); the
estimate row sits in sorted position after `tests/test_v61_closing_gate.py`. numstat:
`suite_shards.json` 2 added 1 removed (the comma line), `suite_estimates.json` 5 added 0 removed.

## 51-05 Task 2

`suite_state`, `render_suite_section`, `suite_figure_problems`, `ems_section_state`,
`render_ems_section` and `ems_figure_problems` were added to `tests/v61_closing_packet.py`, with
three tests. The measurement record in the tests is the committed Phase 45 record reshaped in
memory (phase `51`, run commit `51` repeated twenty times); the EMS records are the committed
check's own synthetic texts (`_text`, `_taken`, `_not_performed`), loaded by SourceFileLoader
with bytecode writing off. No record of this phase exists or was written.

The mismatch record is quoted whole and cited by the blob id of its bytes, not by a commit:
51-10 commits it in the same records commit as the packet, so the packet cannot name that
commit. `block_problems` checks such a block (`BLOB_QUOTES`) against the file's blob at HEAD.

First run of `tests/test_v61_closing_packet.py`: `7 passed in 1.94s`. ruff then reported two
FLY002 findings in the new test file (a string join); both were rewritten by hand as f-strings.

Planted-defect RED, by the scratch script `p51-05-red.py` (scratchpad, not committed). Each plant
is set in memory through `pytest.MonkeyPatch()` and undone in `finally`; the named test is called
directly. Output, verbatim:

```
baseline test_the_suite_figure_judge_is_load_bearing: passed
baseline test_the_packet_renders_identically_before_and_after_ems_record_1: passed
baseline test_the_ems_section_quotes_the_committed_check_verdict: passed
ignores-ceiling-list (_measured_figs) -> test_the_suite_figure_judge_is_load_bearing: FAILED at line 330: assert over_figs["suite_shards_at_or_over_ceiling"] == "shard-4"
skips-ceiling-consistency (_measured_run) -> test_the_suite_figure_judge_is_load_bearing: FAILED at line 342: assert p.suite_figure_problems(over, _json(unlisted), None) == [
judge-always-empty (suite_figure_problems) -> test_the_suite_figure_judge_is_load_bearing: FAILED at line 294: assert p.suite_figure_problems(pending, measured_json, None) == [
ignores-mismatch (suite_state) -> test_the_suite_figure_judge_is_load_bearing: FAILED at line 287: assert p.suite_state(None, SYNTHETIC_MISMATCH) == "MISMATCH"
ems-keyed-on-record-1 (render_ems_section) -> test_the_packet_renders_identically_before_and_after_ems_record_1: FAILED at line 411: assert rendered["before"] == rendered["after"]
drops-differs-lines (_ems_figs) -> test_the_ems_section_quotes_the_committed_check_verdict: FAILED at line 447: assert _figs(section) == rows
restored test_the_suite_figure_judge_is_load_bearing: passed
restored test_the_packet_renders_identically_before_and_after_ems_record_1: passed
restored test_the_ems_section_quotes_the_committed_check_verdict: passed
```

Each plant trips its own assertion:

- the ceiling list ignored: the 3600.5 s case;
- the ceiling consistency check skipped: the unlisted-record case;
- the judge always `[]`: the first non-empty expectation;
- the mismatch record ignored: the MISMATCH state;
- the EMS section keyed on record 1: the byte-identical F-stability assertion;
- the DIFFERS lines dropped: the EMS verdict rows.

The porcelain count was 270 before and after the script, and the sha256 of both Python files was
unchanged.

## 51-06 Task 1 -- outcomes, 47/48/v6.0

Written by an agent; it rules on nothing. P0 `a22606e51e`, N0 `268` (pre-registered 268,
reproduced). `--inventory` printed `TOTAL 216`, the figure of 51-02-SUMMARY.md.

`tests/v61_closing_packet.py` gains OUTCOME_WORDS, OUTCOME_QUALIFIERS and ID_OUTCOMES with 62 rows
for G_V60_GATE (11), G_V60_C4C5 (7), W4 (1, family DISCLOSURE_ONLY, quoted from C4), G_P47 (6),
G_P48 (15), IN48 (5), P48_VERIF (4), DEBT_B6 (10) and DEBT_NOOWN (3). Outcome counts: recorded 34,
fixed 23, developer-accepted 5.

Scoped check, `./.venv/Scripts/python.exe $PH/51-ITEMS-CHECK.py.txt --packet-table --families
G_V60_GATE,G_V60_C4C5,G_P47,G_P48,IN48,P48_VERIF,DEBT_B6,DEBT_NOOWN` (exit 0):

```
PROBLEMS 0
```

Unscoped `--packet-table` (exit 1), the expected state before Task 2: `PROBLEMS 154`, every one
`<id>: no ID_OUTCOMES row`, and by family CR49 8, G_P4445 25, G_P49 32, G_P50 62, P50_14 7,
P50_15 4, P50_16 4, the eight Q11 items 1 each, R50_30 3, SELFKEY 1 (154 = 216 - 62). No other
problem kind was printed.

`--self-test` (exit 0):

```
ok clean: 0 problems
ok id dropped: 1 problems
ok id doubled: 2 problems
ok id in the wrong item: 1 problems
ok extra id: 1 problems
ok twelve-pick moved to a single: 2 problems
ok Q11 item covering two ids: 3 problems
ok disclosure id dropped: 1 problems
ok unknown item: 1 problems
ok packet-table clean: 0 problems
ok packet-table missing row: 1 problems
ok packet-table wrong outcome word: 1 problems
ok packet-table wrong qualifier: 1 problems
ok packet-table wrong source: 1 problems
ok packet-table anchor found twice: 1 problems
ok packet-table duplicate row: 1 problems
ok packet-table row outside the inventory: 2 problems
ok packet-table end anchor absent: 1 problems
ok packet-table scoped clean: 0 problems
SELF-TEST 19/19
```

Default mode still prints `PROBLEMS 0` (exit 0), and `--inventory` still prints `TOTAL 216`.

Rows qualified `agent reading, not confirmed by the developer` (9), each `recorded`:

- T-44-119: REQUIREMENTS.md HTST-02 is ticked, but its traceability row names an accept and
  carries as well as the widened rules.
- DEBT_ALL: the Phase 46 answer covers the whole list; 47-DEBT-DISPOSITION.md then gives the ids
  different dispositions.
- Nyquist: HNYQ-01 is ticked, with gaps recorded as residuals besides the compliant files.
- CR43-09: no Phase 48 record outside 48-02-PLAN.md names it.
- R48-08: a procedure for later plans; no requirement names it.
- R48-12: no requirement names WR48-01..04.
- SEALPATH-1, SEALPATH-2, SEALPATH-3: 48-VERIFICATION.md records them as agent readings awaiting
  the developer.

Every row's quote was also rendered by `quote_block` and checked by `block_problems` in memory
(scratch probe): 62 rows, 0 problems.

## 51-06 Task 2 -- outcomes, 49/50/44-45/Q11

Written by an agent; it rules on nothing. ID_OUTCOMES gains 154 rows for SELFKEY (1), CR49 (8),
G_P49 (32), P50_14 (7), P50_15 (4), P50_16 (4), R50_30 (3), G_P50 (62), G_P4445 (25) and the
eight Q11 items (1 each); 216 rows in all, the inventory TOTAL. Outcome counts over all 216:
recorded 150, fixed 55, developer-accepted 11 (Task 2 alone: recorded 116, fixed 32,
developer-accepted 6).

Sources of the outcome readings, besides each row's quoted source:

- G_P49 DEBT-IDS ids: the entry of each in `49-HARDENING-RECORD.md` section "Carried items", quoted as a
  second block (OUTCOME_RECORD_QUOTES, 26 entries).
- G_P50 DEBT-IDS ids: the row of each in the HTST-04 id map of `50-GOVERNANCE-RECORD.md`, quoted
  as a second block (35 entries); the 13-known-failing-ids row reads REQUIREMENTS.md HXF-02.
- SELFKEY: `earliest_commit_holding` over `tests/test_run_service_store_gates.py` and
  `def namespace_allowlist_problems` gives `3e187430b5`, subject
  `test(51-01): rule-(c) namespace allowlist beside the denylist, 33 family plants, R1b (D51-01,
  R51-01, HTST-04)`.
- R50_30 (OD51-01): the three rows quote the R50-30-SCRATCH-ROWS bullet, outcome `recorded`,
  qualifier `open, carried by developer ruling R50-30`. No scratch script was recreated.
- G_P4445: the twelve R51-04 picks and the eight Q11 picks carry `orchestrator pick, not a
  developer ruling`; the Q11 quotes are the slices of `Q11_ANCHORS` in the gate module (R51-07),
  each holding the `(orchestrator under R44-95)` selection label except R44-118, whose bullet
  carries none (its R44-95 label is the section heading, which occurs twice in the file).

Unscoped `./.venv/Scripts/python.exe $PH/51-ITEMS-CHECK.py.txt --packet-table` (exit 0):

```
PROBLEMS 0
```

`--self-test` (exit 0): the 19 lines recorded under Task 1, unchanged, ending `SELF-TEST 19/19`.

The acceptance one-liner printed `216 ['developer-accepted', 'fixed', 'recorded']`.

In memory (scratch probes), every one of the 216 rows and the 61 second quotes was rendered by
`quote_block` and checked by `block_problems`: 0 problems each.

Rows qualified `agent reading, not confirmed by the developer` in Task 2 (25), each `recorded`:

- CR50R2-I1: 50-15-SUMMARY.md keeps it "as a record, not as open debt".
- CR40-09, CR40R4-15: the id-map row names a fixed half and a half closed by record or recorded.
- R5-IN42-02, R5-IN42-03: the id map records a fix under R50-03; R50-25 later reverted rule (c)
  to P0.
- CR45R2-I3: the id-map row names a fix in part, a part closed by record and an accept row.
- R50-03, R50-14, R50-19, R50-23, R50-24: designs of rule (c) that R50-25 supersedes.
- R50-04, R50-05, R50-06, R50-07, R50-08, R50-10, R50-11, R50-12, R50-13, R50-15, R50-21, R50-22,
  R50-26: procedure or execution rulings that no requirement row names.
- R50-28: a fix of CR50R3-W2 and a carry of W1 and I1-I3 in one selection.

With Task 1's nine, 34 rows carry that qualifier.

## 51-06 Task 3

Written by an agent; it rules on nothing. `render_item_section(item)` gives, per gate item: the
heading `## Section <ITEM>`; a gate-derived block of its title; `**Covers ids:**` and a
gate-derived block of COVERS[item]; for each id, in COVERS order, its quote block from its
ID_OUTCOMES row, then (61 DEBT_ALL ids) the quote block of its later-record line, then one line
`**Outcome (agent-prepared reading):** <outcome> -- <qualifier>`; then `**Question as it will be
asked:**` and a gate-derived block of QUESTIONS[item] and each offered label with its
description. `render_item_sections()` joins the 25 sections in ITEM_IDS order: 2999 lines, 276
quote blocks (216 ids less W4, plus 61 outcome-record quotes) and 75 derived blocks.

The derived kind (R51-17): `gate`, locators `TITLE[<item>]`, `COVERS[<item>]` and
`QUESTION[<item>]` over `tests/v61_closing_gate.py`, citing that file's blob at HEAD. It is
checked by `derived_problems` from the copy-adapted `block_problems`, behind the flag
`DERIVED_ARMED`; any other kind still gives the 51-05 derived problem.

Pinned forms: a heading `## Section <ITEM>` naming a gate item exactly, and an outcome line
holding exactly one pinned word and one pinned qualifier, are blanked before the number and
no-ruling sweeps (flag `PINNED_FORMS_ARMED`). Measured before the blanking was added, the
heading `## Section G_V60_GATE` was a number problem, the outcome line ending
`fixed in Phase 51 (51-01)` was a number problem, and the outcome line
`developer-accepted -- accepted by developer ruling` gave two no-ruling problems
(`developer-accepted`, `accepted by developer`).

Test runs (final summary lines, read from the output files):

- `tests/test_v61_closing_packet.py`, first run: `2 failed, 10 passed in 99.45s (0:01:39)`. Both
  were wrong expectations in the new tests: the title edit also changes the question block (the
  question line starts with the title), and the loose-form plant gives 4 problems, not 5. Both
  expectations were corrected before commit.
- `tests/test_v61_closing_packet.py`, the verify: `12 passed in 104.31s (0:01:44)`.

Planted-defect RED, in memory (scratch script; `render_item_sections` replaced through
`pytest.MonkeyPatch()` undone in `finally`, the test functions called directly). Baseline and
restored: the four tests PASSED.

- dropped id R50-27 (its quote block removed):
  - `test_every_item_section_quotes_each_covered_id` FAILED at `assert
    section_coverage_problems(text) == []`;
  - `test_every_quote_block_equals_its_source` FAILED at `assert [block.ident for block in
    quotes] == [`;
  - the other two PASSED.
- quote ID-R50-27 body edited by one byte (`Critical` to `critical`):
  - `test_every_quote_block_equals_its_source` FAILED at `assert [problem for problem in
    _section_sweep() if problem.startswith("blocks: ")] == []`;
  - `test_the_item_sections_pass_every_packet_sweep` FAILED at `assert list(_section_sweep()) ==
    []`;
  - the other two PASSED.
- one CR49 outcome line given an unpinned qualifier:
  - `test_every_item_section_quotes_each_covered_id` FAILED at `assert
    section_coverage_problems(text) == []`;
  - `test_each_item_states_one_outcome_per_id` FAILED at `assert qualifier in
    p.OUTCOME_QUALIFIERS, line`;
  - the other two PASSED.

In-test legs, each asserted by the tests above: a dropped R50-27 quote gives the two SELFKEY
problems; two IN48 ids swapped gives the order problem; a one-byte quote edit gives the
cited-commit and HEAD body problems; a one-byte title edit gives the TITLE and QUESTION body
problems; an unknown derived kind gives the 51-05 derived problem; `DERIVED_ARMED` False gives
the derived problem for all three blocks of a section, and `[]` again after `monkeypatch.undo()`;
`PINNED_FORMS_ARMED` False gives the four problems listed above, and `[]` again after undo; a
form with extra text gives 4 problems while armed.

`grep -c '^def test_' tests/test_v61_closing_packet.py` prints 12 (cap 40).

## 51-07 Task 1 -- packet rendered

Written by the 51-07 executor at P0 `4995dea756` (N0 `268`, reproduced). It records
observations only and states no ruling.

`write_packet()` wrote `51-REVIEW-PACKET.md` from `render_packet()`. The packet has 3717 lines
and sha256 `9616483c1de979afc4d97ce16ed7bf8a690b7bdc443eb020820ac3274135a21a`, with 0 CR bytes.
`packet_problems` over the rendered text, in memory, returned `[]`. The verify printed
`(True, 0, [], True)` and exited 0.

Section order: title and PACKET_OPENING; `## Scope and CLAUDE.md as committed`;
`## Disclosures`; `## Q11`; `## Self-key fix and HTST-04`; the 25 `## Section <ITEM>` sections;
`## Governed suite at F`; `## EMS records before and after the suite`;
`## Questions as they will be asked`.

States at render:

- `sc4_exit = 0`, from `git diff --quiet 1e84ed5e89 HEAD -- CLAUDE.md`.
- Freeze facts: neither ledger line is present, so the section renders the pending line.
  `freeze_fact_problems()` returned `[]`.
- Suite: PENDING; neither the measurement record nor the mismatch record exists. EMS: PENDING.

Acceptance greps over the packet: the opening sentence 1; the R44-95 delegation 1; the line
starting `Pending: recorded in 51-08` 1; the line starting `Not yet measured:` 1.

Sentences reworded to pass a sweep:

- the pending freeze line drops "at 0 Critical": `critical` is an assessment word, and the
  `0` and `51-08` are number problems;
- W4, B18, G_P4445 and Q11 tokens moved out of prose (number sweep): W4 is carried by its quote
  marker, G_P4445 by a gate-derived TITLE block, B18 by the quoted rows;
- "Phases 49 and 50" became "Phase 49 and of Phase 50" (number sweep);
- "No option is marked as preferred" became "No option carries a preference" (PREFERENCE_RE);
- the per-item `#### <ITEM>` headings of Phase 46 are not used (number sweep); each ASK block's
  marker names its item.

Two pinned lines fail the number sweep as the plan pins them: the heading `## Q11`, which the
gate questions name as "section Q11", and the pending line, whose `51-08` the acceptance grep
requires. Both are added, as exact lines, to the pinned forms blanked before the number and
no-ruling sweeps (`PACKET_PINNED_LINES`, one line added in `blank_pinned_forms`).

Lint: `ruff check tests/v61_closing_packet.py` printed `All checks passed!`; no line over 100
columns, no tab, no non-ASCII byte.

Before the commit, the packet test file as left by 51-06 (12 tests) was run once over the edited
module: `12 passed in 81.71s (0:01:21)`.

## 51-07 Task 2

Written by the 51-07 executor after the Task 1 commit `a3c483a5a5`. It records observations
only and states no ruling.

New tests in `tests/test_v61_closing_packet.py` (nine; `grep -c '^def test_'` prints 21, cap
40):

- `test_the_packet_opens_as_agent_prepared`
- `test_review_packet_is_the_renderers_output`
- `test_the_committed_packet_passes_every_sweep`
- `test_every_figure_traces_to_its_source`
- `test_the_suite_figures_equal_the_measurement_record`
- `test_the_freeze_facts_are_pending_or_verified`
- `test_the_questions_appear_exactly_as_pinned`
- `test_the_q11_section_quotes_the_r44_95_delegation_verbatim`
- `test_the_disclosures_are_present`

They read the packet and the records from the working tree, as `render_packet()` does.

Items check, `51-ITEMS-CHECK.py.txt`, run as committed in this task:

- `--packet`: `PROBLEMS 0`, exit 0;
- default mode: `PROBLEMS 0`, exit 0;
- `--packet-table`: `PROBLEMS 0`, exit 0;
- `--self-test`: `SELF-TEST 22/22`, exit 0. The three new cases are `packet clean`, `packet id
  in the wrong section` (1 problem) and `packet id absent` (1 problem).

RED by planted defect, in memory. A scratch script rebound the test module's `_packet_bytes`
through `pytest.MonkeyPatch()`, undone in `finally`, and called three test functions directly.
Nothing on disk was edited. Before the plants and after the undo, all three passed.

- one byte of a packet copy changed (`It rules` to `it rules`):
  - `test_review_packet_is_the_renderers_output` FAILED at `assert data ==
    rendered.encode("utf-8")`;
  - the other two PASSED.
- the `sc4_exit` FIG line with its command removed:
  - `test_every_figure_traces_to_its_source` FAILED at `assert figs and len({fig.name for fig
    in figs}) == len(figs)`;
  - `test_review_packet_is_the_renderers_output` FAILED at `assert data ==
    rendered.encode("utf-8")`;
  - the questions test PASSED.
- SELFKEY's first two option labels reordered:
  - `test_the_questions_appear_exactly_as_pinned` FAILED at `assert section ==
    p.render_questions_section()`;
  - `test_review_packet_is_the_renderers_output` FAILED at `assert data ==
    rendered.encode("utf-8")`;
  - the figures test PASSED.

In-test legs, each asserted by the tests above:

- the opening cut to its first sentence, and the `## Q11` heading dropped, each give one
  opening problem;
- one byte of a rendered copy gives the Phase 46 line-3 difference;
- `PACKET_PINNED_LINES` emptied gives both pinned lines as number problems, and `[]` again after
  `monkeypatch.undo()`;
- a synthetic measured suite section recomputes its value, and a changed run commit does not;
- a FIG line without its command is no figure and is a FIG problem;
- a line added to the suite section is a suite-figure problem;
- one freeze fact without the other, a fact twice, malformed values, and an HTST-04 check over
  a commit that ticks no HTST-04 each give their problems;
- the positive freeze leg rebinds `HTST_TICK_ADDED`, `_REVIEW_NAME_RE` and the gate's
  `PHASE_RELATIVE_DIR` to the HTST-03 tick `5e125e911c` and `50-REVIEW-R3.md`: `[]`, two FIG
  lines that trace to their source, and a problem for `50-REVIEW.md` (`critical: 1`); after the
  undo, problems again;
- SELFKEY's labels reordered give the label and description problems and the derived body
  problem; `DERIVED_ARMED` False gives the derived problem for all 25 ASK blocks, then `[]`;
- one word of the delegation quote changed gives the cited-commit and HEAD body problems;
- the R44-113 pick quote dropped gives the block-list problem and the pick problem.

First run of the packet file with the nine tests: `1 failed, 20 passed in 171.47s (0:02:51)`.
The failure was a wrong expectation in a new test (`8 + len(g.ITEM_IDS)` headings; the packet
has seven headings besides the 25 item sections). It was corrected to 7 before the commit.

One process before the commit, `tests/test_v61_closing_packet.py tests/test_v61_closing_gate.py
tests/test_demo1b_consumption_record.py tests/test_lint_line_length_regression.py`:
`82 passed in 231.79s (0:03:51)`.

## 51-12 Task 1 -- RED against the stubs

Written by the 51-12 executor. It records observations only and states no ruling; rulings are
cited by id.

- P0 `55fcc9277c`; N0 `268` (`git status --porcelain | wc -l`), equal to the registered figure.
- C1-reach check (T-51-98, the header-scoped `awk ... | grep -cxF` of the R51-27 selection line in
  `51-RULINGS-EXECUTE.md`) printed `1`.
- S1: `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`. S7 held (CLAUDE.md
  `0555b210...a7d3ee2`, both developer paths ` M`, HEAD blob `615e609a...0e433da9cb1`, `SC4=0`).
- Backup `p51-12-gates.bak`, sha256
  `422eaeac1644a8639a17eadc6e2d39930667b4774ef17674ed3c13a796e9f4be` (2850 lines, 29 `def test_`).
- Registered store figures reproduced at P0 (static `ast.parse` only): 904 lines; 69 attribute
  names; Subscript value kinds `{'Name': 96, 'Call': 4, 'Subscript': 3}`; calls through a subscript
  8 at `[210, 217, 219, 249, 251, 272, 327, 334]`; subscripts of a call result 4 at
  `[249, 251, 272, 334]`.
- `BLOCK-MATCH 3/3` (the plan's fenced R51-29 block read by `ast.parse` only, each `GEN + ...`
  folded from its string constants, equal to the three test constants; block sha256
  `dda86bde38c71a42d686dffe7f42caba5d3126df67623c3ee668c9daf5768722`, bytes 536). The rv1 values
  equal the `PLANTS` dict of `p51-rv1-allowlist.py` read by `ast.parse` (`RV1-MATCH 11 / 11`, order
  equal); the extras, W1 and I2 values equal the plan's listings (`LISTED-MATCH 9 / 9`).

RED, the three new functions as stubs returning `[]`, the five node ids run in the foreground:

- `test_every_namespace_reach_plant_is_refused` FAILED at `assert _reach_appended(source) != [],
  label` (`AssertionError: C1_review_subscript`, `assert [] != []`);
- `test_the_subscript_call_rules_are_load_bearing` FAILED at `assert open_labels() == set()`;
- `test_the_dynamic_key_rule_is_load_bearing` FAILED at `assert _dynamic_key_on(_IMPORT_OS_LINE +
  source) != [], label` (`AssertionError: dynamic_key_parameter`, `assert [] != []`);
- `test_the_store_calls_through_subscripts_only_at_pinned_sites` and
  `test_each_allowlist_sub_rule_has_a_plant_of_its_own` PASSED (by construction: stubs give `[]`,
  and the W1 plants exercise existing sub-rules).
- pytest's final line: `3 failed, 2 passed in 3.13s`. No ImportError, no collection error.

Per plant under the stubs (`p51-12-red.py`; `_reach_appended` for the 51 reach plants,
`namespace_dynamic_key_problems` with the os import prepended for the I2 plants):

```text
C1_review_subscript: EMPTY
rv1_dunder_globals_attr: EMPTY
rv1_frame_f_globals: EMPTY
rv1_inspect_frame: EMPTY
rv1_from_builtins_alias: EMPTY
rv1_builtins_subscript: EMPTY
rv1_getattr_builtins: EMPTY
rv1_eval_globals: EMPTY
rv1_lambda_globals_attr: EMPTY
B1_get_chain: EMPTY
B1_name_steps: EMPTY
reach_f_builtins_call: EMPTY
reach_f_builtins: EMPTY
reach_fn_dunder_builtins: EMPTY
reach_gen_frame_f_globals: EMPTY
dynamic_key_parameter: EMPTY
dynamic_key_assigned: EMPTY
dynamic_key_literal_loop: EMPTY
EMPTY total 18
```

The 18 labels are the 11 A-open, the four extras and the three I2 plants, as registered.

W1 deletion RED (each plant with its offending line removed, os import prepended):

```text
W1 subrule_binds_twice: pinned True ['_first_refusal binds namespace 2 times']; line removed [] differs True
W1 subrule_attribute_named: pinned True ['attribute named namespace']; line removed [] differs True
```

## 51-12 Task 1 -- GREEN

R5 (`namespace_subscript_call_problems`), the attribute-name allowlist
(`namespace_attribute_problems` over `STORE_ATTRIBUTE_NAMES`) and R3d
(`namespace_dynamic_key_problems`) implemented in the appended block.

- `len(STORE_ATTRIBUTE_NAMES)` is 69 and equals the store's attribute-name set (the test asserts
  both).
- The store gives `(0, 0, 0, 0)` for allowlist, R5, attribute rule and R3d, `_reach_on(store)` is
  `[]`, and the allowlist inventory has 10 rows.

Per plant, appended to the store and alone (os import prepended), problem counts for A
(allowlist), R5, attribute rule, R3d, then the `_reach_appended` / `_reach_on` length:

```text
label | appended A R5 attr R3d reach | alone A R5 attr R3d reach
C1_review_subscript | 0 2 3 0 5 | 0 2 3 0 5
rv1_dunder_globals_attr | 0 0 1 0 1 | 0 0 1 0 1
rv1_frame_f_globals | 0 0 2 0 2 | 0 0 2 0 2
rv1_inspect_frame | 0 0 2 0 2 | 0 0 2 0 2
rv1_from_builtins_alias | 0 1 0 0 1 | 0 1 0 0 1
rv1_builtins_subscript | 0 2 0 0 2 | 0 2 0 0 2
rv1_getattr_builtins | 0 1 0 0 1 | 0 1 0 0 1
rv1_eval_globals | 0 1 0 0 1 | 0 1 0 0 1
rv1_dynamic_site_assigned | 2 0 0 1 4 | 1 0 0 1 2
rv1_dynamic_site_called_param | 1 1 0 1 4 | 0 1 0 1 2
rv1_pinned_key_rebound | 0 2 1 0 4 | 0 2 1 0 3
rv1_lambda_globals_attr | 0 0 1 0 1 | 0 0 1 0 1
B1_get_chain | 0 0 2 0 2 | 0 0 2 0 2
B1_name_steps | 0 0 2 0 2 | 0 0 2 0 2
fam_c1_default | 3 0 0 0 3 | 3 0 0 0 3
fam_c1_lambda | 3 0 0 0 3 | 3 0 0 0 3
fam_c1_decorator | 3 0 1 0 4 | 3 0 1 0 4
fam_c1_global | 3 0 1 0 4 | 3 0 1 0 4
fam_c1_nonlocal | 3 0 0 0 3 | 3 0 0 0 3
fam_r2_lambda_default | 3 0 0 0 3 | 3 0 0 0 3
fam_r2_lambda_decorator | 3 0 0 0 3 | 3 0 0 0 3
fam_r2_lambda_kw_default | 3 0 1 0 4 | 3 0 1 0 4
fam_r2_lambda_beside_param | 3 0 0 0 3 | 3 0 0 0 3
fam_r2_lambda_own_default | 3 0 0 0 3 | 3 0 0 0 3
fam_r2_type_param_bound | 3 0 0 0 3 | 3 0 0 0 3
fam_comp_in_body | 3 0 0 0 3 | 3 0 0 0 3
fam_comp_in_nested_default | 3 0 0 0 3 | 3 0 0 0 3
fam_comp_in_type_param_bound | 3 0 0 0 3 | 3 0 0 0 3
fam_comp_reads_through_its_target | 3 0 0 0 3 | 3 0 0 0 3
fam_class_in_f_binds | 3 0 0 0 3 | 3 0 0 0 3
fam_class_in_f_method | 3 0 1 0 4 | 3 0 1 0 4
fam_class_in_f_for_loop | 3 0 0 0 3 | 3 0 0 0 3
fam_class_in_f_import | 3 0 0 0 3 | 3 0 0 0 3
fam_class_load_name | 3 0 1 0 4 | 3 0 1 0 4
fam_class_with_comp_in_f | 3 0 0 0 3 | 3 0 0 0 3
fam_class_attr_folded | 3 0 1 0 4 | 3 0 1 0 4
fam_class_attr_literal | 3 0 1 0 4 | 3 0 1 0 4
fam_class_attr_in_function | 3 0 1 0 4 | 3 0 1 0 4
fam_class_attr_via_self | 3 0 1 0 4 | 3 0 1 0 4
fam_class_attr_values | 3 0 2 0 5 | 3 0 2 0 5
fam_selfkey_globals | 2 1 0 0 3 | 2 1 0 0 3
fam_selfkey_globals_folded | 2 1 0 0 3 | 2 1 0 0 3
fam_selfkey_locals | 2 1 0 0 3 | 2 1 0 0 3
fam_selfkey_vars | 2 1 0 0 3 | 2 1 0 0 3
fam_selfkey_name | 3 0 0 0 3 | 3 0 0 0 3
fam_selfkey_in_binder | 2 0 0 0 3 | 1 0 0 0 1
fam_selfkey_in_binder_os_key | 2 0 0 0 3 | 1 0 0 0 1
reach_f_builtins_call | 0 2 3 0 5 | 0 2 3 0 5
reach_f_builtins | 0 2 2 0 4 | 0 2 2 0 4
reach_fn_dunder_builtins | 0 2 1 0 3 | 0 2 1 0 3
reach_gen_frame_f_globals | 0 0 2 0 2 | 0 0 2 0 2
```

No plant is open alone or appended. The A column reproduces R51-27's A-open 11 (A 0 and the
inventory unchanged). R5 refuses `reach_f_builtins_call`, `reach_f_builtins`,
`reach_fn_dunder_builtins` and the four CALL_ONLY plants, and does not refuse the four
attribute-subscript plants nor `reach_gen_frame_f_globals` (the planner's 08b49bcfa3 R5 figure,
reproduced). `C1_review_subscript` is refused by both rules (R5 2, attribute 3).

The three leg sets, measured in memory (flags rebound on the imported module, restored in
`finally`), over the 47 appended:

```text
armed: open [] extras open []
R5 disarmed: open ['rv1_from_builtins_alias', 'rv1_builtins_subscript', 'rv1_getattr_builtins', 'rv1_eval_globals'] extras open []
attr disarmed: open ['rv1_dunder_globals_attr', 'rv1_frame_f_globals', 'rv1_inspect_frame', 'rv1_lambda_globals_attr', 'B1_get_chain', 'B1_name_steps'] extras open ['reach_gen_frame_f_globals']
both disarmed: open ['C1_review_subscript', 'rv1_dunder_globals_attr', 'rv1_frame_f_globals', 'rv1_inspect_frame', 'rv1_from_builtins_alias', 'rv1_builtins_subscript', 'rv1_getattr_builtins', 'rv1_eval_globals', 'rv1_lambda_globals_attr', 'B1_get_chain', 'B1_name_steps'] extras open ['reach_f_builtins_call', 'reach_f_builtins', 'reach_fn_dunder_builtins', 'reach_gen_frame_f_globals']
restored: open [] extras open []
```

They equal NAMESPACE_REACH_CALL_ONLY (4), NAMESPACE_REACH_ATTRIBUTE_ONLY (6) and
NAMESPACE_REACH_A_OPEN (11). I2 plants under R3d, each `['line 2: _first_refusal binds
predicate_name 1 times, 0 as a loop target over a parameter']`; the store `[]`.

GREEN lines:

- the five node ids: `5 passed in 15.40s`;
- the whole file `tests/test_run_service_store_gates.py`, rerun after the lint fix:
  `118 passed in 16.95s` (the first whole-file run, before the lint fix, read
  `118 passed in 18.73s`).

Ruff (`./.venv/Scripts/python.exe -m ruff check tests/test_run_service_store_gates.py`): first
run 2 x `ISC004 Unparenthesized implicit string concatenation in collection` (the
`reach_f_builtins` and `reach_fn_dunder_builtins` rows); both rows parenthesized, values unchanged
(`LISTED-MATCH 9 / 9`, `BLOCK-MATCH 3/3` re-run); second run `All checks passed!`.

Byte prefix (the acceptance command, P0 `55fcc9277c` substituted): `True 0`. The file is 3358
lines; `grep -c '^def test_'` prints `34`. Floor probe: shard-6 `recorded 1735 floor 1711 margin
24`, `['shard-6']`.

## 51-12 Task 2 -- cross-gate check

Written by the 51-12 executor after the Task 1 commit `2e14f34eec`. It records observations
only and states no ruling.

After the Task 1 commit (S8): `tests/test_lint_line_length_regression.py` with
`tests/test_suite_shard_partition.py::test_the_recorded_collected_counts_sum_and_clear_the_ast_floor`,
one process: `9 passed in 6.84s`.

`51-REACH-CHECK.py.txt`, plain run (`./.venv/Scripts/python.exe -B`, unpiped), exit 0. The 33
family rows print their `NAMESPACE_ALLOWLIST_PLANTS` labels (the test file names them `fam_<label>`).
`crash_new` is recorded, not pinned:

```text
C1_review_subscript record_mutation 0 allowlist 0 attribute 3 reach 5 closure 0 env 0 clock 0 crash_new 0
rv1_dunder_globals_attr record_mutation 0 allowlist 0 attribute 1 reach 1 closure 0 env 0 clock 0 crash_new 1
rv1_frame_f_globals record_mutation 0 allowlist 0 attribute 2 reach 2 closure 1 env 0 clock 0 crash_new 1
rv1_inspect_frame record_mutation 0 allowlist 0 attribute 2 reach 2 closure 1 env 0 clock 0 crash_new 1
rv1_from_builtins_alias record_mutation 0 allowlist 0 attribute 0 reach 1 closure 1 env 0 clock 0 crash_new 0
rv1_builtins_subscript record_mutation 0 allowlist 0 attribute 0 reach 2 closure 0 env 0 clock 0 crash_new 1
rv1_getattr_builtins record_mutation 1 allowlist 0 attribute 0 reach 1 closure 1 env 0 clock 0 crash_new 2
rv1_eval_globals record_mutation 0 allowlist 0 attribute 0 reach 1 closure 1 env 0 clock 0 crash_new 1
rv1_dynamic_site_assigned record_mutation 2 allowlist 2 attribute 0 reach 4 closure 0 env 0 clock 0 crash_new 0
rv1_dynamic_site_called_param record_mutation 1 allowlist 1 attribute 0 reach 4 closure 0 env 0 clock 0 crash_new 0
rv1_pinned_key_rebound record_mutation 1 allowlist 0 attribute 1 reach 4 closure 0 env 1 clock 0 crash_new 0
rv1_lambda_globals_attr record_mutation 0 allowlist 0 attribute 1 reach 1 closure 0 env 0 clock 0 crash_new 1
B1_get_chain record_mutation 0 allowlist 0 attribute 2 reach 2 closure 0 env 0 clock 0 crash_new 0
B1_name_steps record_mutation 0 allowlist 0 attribute 2 reach 2 closure 0 env 0 clock 0 crash_new 0
c1_default record_mutation 3 allowlist 3 attribute 0 reach 3 closure 0 env 0 clock 0 crash_new 1
c1_lambda record_mutation 3 allowlist 3 attribute 0 reach 3 closure 0 env 0 clock 0 crash_new 1
c1_decorator record_mutation 3 allowlist 3 attribute 1 reach 4 closure 0 env 0 clock 0 crash_new 1
c1_global record_mutation 2 allowlist 3 attribute 1 reach 4 closure 0 env 0 clock 0 crash_new 1
c1_nonlocal record_mutation 2 allowlist 3 attribute 0 reach 3 closure 0 env 0 clock 0 crash_new 1
r2_lambda_default record_mutation 2 allowlist 3 attribute 0 reach 3 closure 0 env 0 clock 0 crash_new 1
r2_lambda_decorator record_mutation 3 allowlist 3 attribute 0 reach 3 closure 0 env 0 clock 0 crash_new 1
r2_lambda_kw_default record_mutation 2 allowlist 3 attribute 1 reach 4 closure 0 env 0 clock 0 crash_new 1
r2_lambda_beside_param record_mutation 2 allowlist 3 attribute 0 reach 3 closure 0 env 0 clock 0 crash_new 1
r2_lambda_own_default record_mutation 2 allowlist 3 attribute 0 reach 3 closure 0 env 0 clock 0 crash_new 1
r2_type_param_bound record_mutation 3 allowlist 3 attribute 0 reach 3 closure 0 env 0 clock 0 crash_new 1
comp_in_body record_mutation 3 allowlist 3 attribute 0 reach 3 closure 0 env 0 clock 0 crash_new 1
comp_in_nested_default record_mutation 3 allowlist 3 attribute 0 reach 3 closure 0 env 0 clock 0 crash_new 1
comp_in_type_param_bound record_mutation 3 allowlist 3 attribute 0 reach 3 closure 0 env 0 clock 0 crash_new 1
comp_reads_through_its_target record_mutation 3 allowlist 3 attribute 0 reach 3 closure 0 env 0 clock 0 crash_new 1
class_in_f_binds record_mutation 2 allowlist 3 attribute 0 reach 3 closure 0 env 0 clock 0 crash_new 1
class_in_f_method record_mutation 2 allowlist 3 attribute 1 reach 4 closure 0 env 0 clock 0 crash_new 1
class_in_f_for_loop record_mutation 2 allowlist 3 attribute 0 reach 3 closure 0 env 0 clock 0 crash_new 1
class_in_f_import record_mutation 2 allowlist 3 attribute 0 reach 3 closure 0 env 0 clock 0 crash_new 1
class_load_name record_mutation 2 allowlist 3 attribute 1 reach 4 closure 0 env 0 clock 0 crash_new 1
class_with_comp_in_f record_mutation 2 allowlist 3 attribute 0 reach 3 closure 0 env 0 clock 0 crash_new 1
class_attr_folded record_mutation 2 allowlist 3 attribute 1 reach 4 closure 0 env 0 clock 0 crash_new 1
class_attr_literal record_mutation 2 allowlist 3 attribute 1 reach 4 closure 0 env 0 clock 0 crash_new 1
class_attr_in_function record_mutation 1 allowlist 3 attribute 1 reach 4 closure 0 env 0 clock 0 crash_new 1
class_attr_via_self record_mutation 2 allowlist 3 attribute 1 reach 4 closure 0 env 0 clock 0 crash_new 1
class_attr_values record_mutation 2 allowlist 3 attribute 2 reach 5 closure 0 env 0 clock 0 crash_new 1
selfkey_globals record_mutation 1 allowlist 2 attribute 0 reach 3 closure 0 env 0 clock 0 crash_new 1
selfkey_globals_folded record_mutation 1 allowlist 2 attribute 0 reach 3 closure 0 env 0 clock 0 crash_new 1
selfkey_locals record_mutation 0 allowlist 2 attribute 0 reach 3 closure 0 env 0 clock 0 crash_new 1
selfkey_vars record_mutation 1 allowlist 2 attribute 0 reach 3 closure 0 env 0 clock 0 crash_new 1
selfkey_name record_mutation 1 allowlist 3 attribute 0 reach 3 closure 0 env 0 clock 0 crash_new 1
selfkey_in_binder record_mutation 1 allowlist 2 attribute 0 reach 3 closure 0 env 0 clock 0 crash_new 0
selfkey_in_binder_os_key record_mutation 2 allowlist 2 attribute 0 reach 3 closure 0 env 0 clock 0 crash_new 0
reach_f_builtins_call record_mutation 0 allowlist 0 attribute 3 reach 5 closure 0 env 0 clock 0 crash_new 0
reach_f_builtins record_mutation 0 allowlist 0 attribute 2 reach 4 closure 0 env 0 clock 0 crash_new 0
reach_fn_dunder_builtins record_mutation 1 allowlist 0 attribute 1 reach 3 closure 0 env 0 clock 0 crash_new 1
reach_gen_frame_f_globals record_mutation 0 allowlist 0 attribute 2 reach 2 closure 0 env 0 clock 0 crash_new 1
PROBLEMS 0
```

`--self-test`, exit 0:

```text
case disarmed: open ['B1_get_chain', 'B1_name_steps', 'C1_review_subscript', 'rv1_builtins_subscript', 'rv1_dunder_globals_attr', 'rv1_eval_globals', 'rv1_frame_f_globals', 'rv1_from_builtins_alias', 'rv1_getattr_builtins', 'rv1_inspect_frame', 'rv1_lambda_globals_attr'] expected A_OPEN ok
case armed: open [] ok
SELF-TEST 2/2
```

Packet check (`PACKET_PATH.read_bytes() == render_packet().encode('utf-8')`): `True`.
`git diff --quiet 55fcc9277c HEAD -- $PH/51-REVIEW-PACKET.md; echo EXIT=$?`: `EXIT=0`. The check
has 0 CR bytes, is ASCII, holds no tab, and its longest line is 97 columns.

## 51-13 -- C2, C3, I3, I6

Plan 51-13 (R51-23, R51-25; CR51-C2, CR51-C3, CR51-I3, CR51-I6). P0 `f6fd7b8566`, N0 `268`.

### Task 1 RED (CR51-C2), `rehearsal_problems` as a stub returning `[]`

Four node ids (the two new tests, the test Edit A changes, and
`test_checkpoint_record_is_the_skeleton_or_a_ruled_form_of_it`). Each failure is the test's own
assertion:

```text
E           AssertionError: all-accept
E           assert [] != []
tests\test_v61_closing_gate.py:1102: AssertionError
E       assert [] != []
tests\test_v61_closing_gate.py:1124: AssertionError
E           AssertionError: all-accept
E           assert [] != []
tests\test_v61_closing_gate.py:1058: AssertionError
FAILED tests/test_v61_closing_gate.py::test_the_record_at_head_carries_no_mark_of_a_rehearsal
FAILED tests/test_v61_closing_gate.py::test_the_rehearsal_marks_rule_is_load_bearing
FAILED tests/test_v61_closing_gate.py::test_the_committed_record_check_holds_over_a_rehearsed_form
3 failed, 1 passed in 0.86s
```

### Task 1 GREEN

```text
4 passed in 1.00s
```

### Task 2 RED (CR51-C3, CR51-I3, CR51-I6), in memory

Each rule disarmed (or `open_after_ruling` stubbed to `frozenset()`) through
`pytest.MonkeyPatch()`, undone in `finally`; scratch script `p51-13-red2.py`, exit 0:

```text
RED LATER_RECORD_RULE_ARMED test_the_ruling_commit_rule_is_load_bearing: AssertionError at line 1001: assert _sim_problems([*_sim_chain(), later]) != []
RED LATER_RECORD_RULE_ARMED test_the_later_record_rule_is_load_bearing: AssertionError at line 1156: assert _sim_problems(planted) == refused, label
RED SKELETON_REVERT_RULE_ARMED test_a_ruled_record_reverted_to_the_skeleton_is_refused: AssertionError at line 1192: assert any(line.startswith(RECORD_COMMIT[:10]) for line in found), found
RED WIDER_ACTION_RULE_ARMED test_the_wider_action_words_are_load_bearing: AssertionError at line 1212: assert g.question_action_hits() == g.QUESTION_ACTION_HITS
RED open_after_ruling test_reopened_and_fix_later_ids_stay_open_after_ruling: AssertionError at line 1244: assert len(g.open_after_ruling(declined)) == 215
RESTORED LATER_RECORD_RULE_ARMED test_the_ruling_commit_rule_is_load_bearing: passed
RESTORED LATER_RECORD_RULE_ARMED test_the_later_record_rule_is_load_bearing: passed
RESTORED SKELETON_REVERT_RULE_ARMED test_a_ruled_record_reverted_to_the_skeleton_is_refused: passed
RESTORED WIDER_ACTION_RULE_ARMED test_the_wider_action_words_are_load_bearing: passed
RESTORED open_after_ruling test_reopened_and_fix_later_ids_stay_open_after_ruling: passed
```

### Task 2 GREEN, the gate file whole

```text
34 passed in 12.70s
```

Floor probe (`$PH/51-SHARD-FLOOR-PROBE.py.txt`): `shard-6 recorded 1735 floor 1717 margin 18`.

### Diff checks (W1, R51-23), before the commit, against P0

`git diff --numstat HEAD -- tests/test_v61_closing_gate.py tests/v61_closing_gate.py`:

```text
195	2	tests/test_v61_closing_gate.py
159	0	tests/v61_closing_gate.py
```

The `-` lines of `git diff -U0 HEAD -- tests/test_v61_closing_gate.py`, the `--- a/` header aside:

```text
-    assert _sim_problems([*_sim_chain(), later]) == []
-        assert _record_check_problems(form) == [], name
```

### B2 proof (`p51-13-b2.py`), in memory

```text
SKELETON armed-names-4863889d0d True disarmed []
RULED armed-names-4863889d0d True disarmed []
```

### Packet render (`p51-13-render.py`)

```text
gate disk blob 60da90c117
packet lines 3717 sha256 198577e6c7234fcf23f8d55ce0f979cbf29bafe98d2db7f46a1a7b646ade722f
```

`git diff --numstat -- $PH/51-REVIEW-PACKET.md`: `101	101`. The 101 removed lines each cite
`tests/v61_closing_gate.py at eb8bef2a79`, the 101 added lines each cite
`tests/v61_closing_gate.py at 60da90c117`, and with the blob id masked the removed and added lines
are equal in order.

## 51-14 Task 1 -- W3 and I4

Plan 51-14 Task 1, under R51-24 (CR51-W3) and R51-25 (CR51-I4). P0 `263ad8aa0e`, N0 `268`.
Appended to `tests/v61_closing_packet.py`: `render_packet_from`, `head_inputs`, `disk_inputs`,
`FREEZE_READERS_ARMED`, `freeze_reader_problems`. Appended to `tests/test_v61_closing_packet.py`:
`fig_source_head_problems`, `SYNTHETIC_DISK_BYTES`, and the two tests below. No existing line of
either file is edited or removed.

### RED, against stubs (`render_packet_from` returning `""`, `freeze_reader_problems` returning `[]`)

```text
>       assert packet_blob == p.render_packet_from(**inputs).encode("utf-8")
E       AssertionError: assert b'# Phase 51 ..._R44_118.**\n' == b''
>       assert p.freeze_reader_problems(planted) == [
E       AssertionError: assert [] == ['F readers d...515151515151']
FAILED tests/test_v61_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs
FAILED tests/test_v61_closing_packet.py::test_the_two_readers_of_f_agree - As...
2 failed in 1.51s
```

### GREEN

```text
2 passed in 33.36s
```

### B3 proof (`p51-14-b3.py`, scratch, in memory)

```text
PRE differs True raises none
POST differs True raises none
CONTROL raises SuiteStateError
```

### ruff

`./.venv/Scripts/python.exe -m ruff check tests/v61_closing_packet.py tests/test_v61_closing_packet.py`:
`All checks passed!`

## 51-14 Task 2 -- W4 and I5

Plan 51-14 Task 2, under R51-24 (CR51-W4, with its named target 2) and R51-25 (CR51-I5).
Inserted in `tests/v61_closing_packet.py`, no existing line edited or removed: in
`freeze_fact_problems`, before its final `return problems`, the call of `strict_freeze_problems`
once the loose checks hold (STRICT_FREEZE_ARMED); in `render_disclosures_section`, before its
`return`, `""` and EMS_COUNT_DISCLOSURE; in `render_freeze_section`, after the `lines`
initialiser, FREEZE_CONDITION_LINE and `""` when FREEZE_CONDITION_ARMED. Appended: the three
constants and flags, `_review_round`, `_git_lines`, `_strict_freeze_inputs`,
`strict_freeze_problems`, `freeze_due_problems`. Appended to `tests/test_v61_closing_packet.py`:
the two tests below.

### RED, against stubs (`strict_freeze_problems` and `freeze_due_problems` returning `[]`), before `write_packet()`

```text
>       assert _strict(0, "51-REVIEW-PACKET.md") == [
E       AssertionError: assert [] == ['freeze: 51-...<n>).md file']
>       assert section.split("\n").count(p.EMS_COUNT_DISCLOSURE) == 1
E       assert 0 == 1
FAILED tests/test_v61_closing_packet.py::test_the_freeze_facts_are_strict_and_due_at_f
FAILED tests/test_v61_closing_packet.py::test_the_ems_count_is_disclosed - as...
2 failed in 1.00s
```

### GREEN

```text
Whole file, background, before the commit, in the plan's order:
>       assert packet_blob == p.render_packet_from(**inputs).encode("utf-8")
E         At index 21036 diff: b'#' != b'T'
FAILED tests/test_v61_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs
1 failed, 24 passed in 189.54s (0:03:09)
```

### Packet

`git diff --numstat -- $PH/51-REVIEW-PACKET.md` after `p.write_packet()`: `4	0`; 3721 lines;
sha256 `0e5919be24efd2de67264afe21e42e449874b1fab6db2bb06b8d7ac170339909`.

The disclosure sentence, as committed:

```text
The EMS records count every line that git status prints for the EMS tree, so modified, staged and untracked paths are counted together, not untracked paths alone.
```

FREEZE_CONDITION_LINE, as committed:

```text
The two facts are recorded only once the newest review round reports no finding of the top severity (D51-03).
```

Both sentences through `p.packet_problems` in memory (`p51-14-sweep.py`, scratch): alone `[]`
each; the whole rendered packet `[]`.

### ruff

`./.venv/Scripts/python.exe -m ruff check tests/v61_closing_packet.py tests/test_v61_closing_packet.py`:
`All checks passed!` (after wrapping two implicit concatenations in parentheses, ISC004).

### Items check

```text
default: PROBLEMS 0
--packet-table: PROBLEMS 0
--packet: PROBLEMS 0
```

### The stop and R51-35

The whole-file run above read `1 failed, 24 passed`, not the registered `25 passed`: the
HEAD-only test of Task 1 compares the packet at HEAD with a render of the HEAD inputs by the
working-tree module, so it cannot pass before this commit. Read-only check
(`p51-14-stopcheck.py`, scratch): every HEAD input equals its disk input; the render of the
HEAD inputs equals the packet on disk `True` and the packet at HEAD `False`. The executor
stopped (template rule 14). Ruling R51-35 orders: commit, then re-run the whole file after
the commit. The post-commit run is recorded by the orchestrator's next ledger entry or the
plan SUMMARY.

## 51-15 Task 1 -- W2 parts 1-2

Plan 51-15 Task 1, under R51-24 (CR51-W2 parts 1 and 2). P0 `9c6f7f90e9`, N0 `268`. One line
inserted in `blank_pinned_forms` of `tests/v61_closing_packet.py`, after
`forms = pinned_form_lines()`: the intersection with `used_form_lines()` when `USED_FORMS_ARMED`.
Appended to the module: `USED_FORMS_ARMED`, `QUALIFIER_WORDS_ARMED`, `used_form_lines`,
`_qualifier_word`, `QUALIFIER_WORDS`, `qualifier_word_problems`. Appended to
`tests/test_v61_closing_packet.py`: the two tests below. No existing line of either file is edited
or removed.

Pre-registered figures, reproduced at P0 (scratch `p51-15-measure.py`): ID_OUTCOMES 216 rows
(recorded 150, fixed 55, developer-accepted 11); `pinned_form_lines()` 145 lines (25 headings,
120 outcome forms); `used_form_lines()` 58 (33 outcome lines); the packet's pinned-form lines are
58 distinct lines, all in use; each used qualifier appears with one word; seven qualifiers unused
(`fixed in v6.1 under` HGOV-02, HSEAL-07, HTST-02, HTST-05, HXF-01, HXF-02, HNYQ-01).

### RED, against stubs (`used_form_lines` returning `pinned_form_lines()`, `qualifier_word_problems` returning `[]`)

```text
>       assert len(used) == 58
E       AssertionError: assert 145 == 58
>       assert len(p.qualifier_word_problems([accepted])) == 1
E       AssertionError: assert 0 == 1
2 failed in 0.71s
```

The first test fails on its count assertion, before its plant. Its plant assertion against the
same stub, in memory (scratch `p51-15-t1-plant-red.py`):

```text
stub used == pinned True
plant problems under stub []
```

### GREEN (the verify, four node ids)

```text
4 passed in 104.37s (0:01:44)
```

The packet is byte-unchanged (scratch `p51-15-bytecheck.py`): `disk == render_packet() True`,
`HEAD == render_packet() True`; `git diff --quiet -- $PH/51-REVIEW-PACKET.md` gives `EXIT=0`.

### ruff

`./.venv/Scripts/python.exe -m ruff check tests/v61_closing_packet.py tests/test_v61_closing_packet.py`:
`All checks passed!`

The whole-file run follows the commit (R51-37) and is recorded in the Task 2 section.

## 51-15 Task 2 -- W2 part 3 and W5

Plan 51-15 Task 2, under R51-24 (CR51-W2 part 3, CR51-W5), R51-38 and R51-39. Task 1 committed
at `f26fa33a3f`; the whole packet test file, run in the background against that commit:

```text
27 passed in 192.78s (0:03:12)
```

### The two rulings read first (T-51-133)

The two header-scoped commands of T-51-133 over `$PH/51-RULINGS-EXECUTE.md` at `9c6f7f90e9`,
the first scoped to header `W2 claims` (R51-38), the second to header `W5 render` (R51-39), each
matching its section's selection line exactly; outputs, in order:

```text
1
1
```

### Changes

Appended to `tests/v61_closing_packet.py`: `UNBOUND_RULING_CLAIMS` (16 ids, ID_OUTCOMES order) and
`RULING_CLAIM_DISCLOSURE`. Two lines inserted in `render_disclosures_section` before its return,
after 51-14's insertion: a comment naming CR51-W2 and the line adding `""` and the disclosure.
Appended to `tests/test_v61_closing_packet.py`: `CLAIM_QUALIFIERS`, `CLAIM_RULING_ID_RE`,
`SELECTION_LINE_MARK`, `SELFKEY_RULE_MARKER`, `SELFKEY_RULE_PLAN`, `_store_gates` (the
function-level import of the store-gate test module), `_head_names`,
`_ruling_block_has_selection`, `claim_binding`, `_quote_body`, `claim_bindings`,
`ruling_claim_problems`, `selfkey_outcome_problems` and the two tests below. No existing line of
either file is edited or removed.

Pre-registered figures, reproduced at P0 (scratch `p51-15-measure.py`, `p51-15-selfkey-probe.py`):
45 claim rows, 19 selection, 10 named (R50-17 through R50-15 and R50-17; R50-18; R50-25;
CR50R2-W1 and CR50R2-I2 through R50-20; CR50R3-W1 through R50-26; CR50R3-I3 through R50-21;
T-50-114, T-50-115, T-50-122 through R50-30), 16 unbound; NAMESPACE_REACH_PLANTS 14,
NAMESPACE_ALLOWLIST_PLANTS 33, NAMESPACE_REACH_A_OPEN 11; all 47 refused when armed; with R5 and
the attribute-name allowlist disarmed in memory, exactly the 11 A_OPEN plants open; the store
clean; the earliest commit holding `def namespace_subscript_call_problems` is `2e14f34eec`,
subject starting `test(51-12): `.

### RED, against stubs (`ruling_claim_problems` and `selfkey_outcome_problems` returning `[]`)

```text
>       assert ruling_claim_problems() == [
E       AssertionError: assert [] == ['CR49-W1: a ..., not pinned']
>       assert selfkey_outcome_problems() == [
E       AssertionError: assert [] == ['SELFKEY: th...refused', ...]
2 failed in 7.24s
```

Each fails on its leg assertion; the count assertions before it passed.

### GREEN (the two new node ids, before the commit)

```text
2 passed in 14.07s
```

### Packet

`p.write_packet()`, then `git diff --numstat -- $PH/51-REVIEW-PACKET.md`:
`2	0	.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-REVIEW-PACKET.md`;
`disk == render_packet() True`; 3723 lines; sha256
`7852f4edbcd66bd433aa98d907f94ebbf2aab7df94cd400d352e3000de077099`. The disclosure sentence as
committed:

Some outcome lines carry a claim that their quoted source does not tie to a selection line or to a named ruling block; the packet tests list each such id, so no further claim of that kind can be added unseen.

### Items check and ruff

`51-ITEMS-CHECK.py.txt` in the default, `--packet-table` and `--packet` modes: `PROBLEMS 0`
each, exit 0. `./.venv/Scripts/python.exe -m ruff check tests/v61_closing_packet.py
tests/test_v61_closing_packet.py`: `All checks passed!`

The verify, the whole-file run, the line-length test and the floor probe follow the commit
(R51-37); they are recorded in the plan SUMMARY.

## 51-16 Task 1 -- RED against the stub

Gap plan 51-16 (CR51R2-C1), per R51-41, R51-28 and D51-01. P0 `3874638a6c`; N0 `268` (full
porcelain count, as pre-registered). The session was out of auto mode for this plan, as the
orchestrator's dispatch stated (R51-41, R51-28 model). S1 printed
`C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`.

Ruling line (T-51-143), `awk '/^##+ R51-[0-9]+, header "R2 C1"$/{f=1;next} /^##/{f=0} f'
$PH/51-RULINGS-EXECUTE.md | grep -cxF` on R51-41's selection line: `1`.

Plan blocks, folded statically by a scratch script before any edit: Block R sha256
`aa636739da2564fe05920fb6c08ecef75408b4249e57a4d8218978622c2d4b3d`, 2261 bytes; Block S
`3b67065d618acee0dcbfadcdfed41d97009fdc3a46296a9f57e5441d7280ff6b`, 944 bytes; each equal to
its scratchpad source lines (17-76, 58-80). The committed binding is Task 2's block check.

### RED (`namespace_attribute_read_problems` a stub returning `[]`)

Node ids `test_the_store_reads_attributes_only_through_pinned_forms`,
`test_every_attribute_read_plant_is_refused`, `test_the_attribute_read_rule_is_load_bearing`:

```text
E           AssertionError: ('getattr_literal_dunder_globals', [])
E           assert frozenset() == frozenset({'rule'})
E       AssertionError: assert {'getattr_lit...default', ...} == {'sweep_attrg...etattr_alias'}
E         Extra items in the left set:
E         'sweep_hasattr_literal'
E         'match_class_globals_remove'
E         'getattr_literal_dunder_globals'
E         'sweep_getattr_default'
E         'match_class_dunder_globals'
FAILED tests/test_run_service_store_gates.py::test_every_attribute_read_plant_is_refused
FAILED tests/test_run_service_store_gates.py::test_the_attribute_read_rule_is_load_bearing
2 failed, 1 passed in 1.62s
```

The reach test fails on its refuser-set equality, the leg test on its armed open-set equality;
the store test passes on the stub by construction. No ImportError, no collection error.

Per plant, under the stub (`_reach_r2_appended` empty), then the rule count on the appended
text, the rule alone on the os line plus the plant, and the four-gate refuser set:

```text
getattr_literal_dunder_globals: EMPTY
match_class_dunder_globals: EMPTY
match_class_globals_remove: EMPTY
sweep_hasattr_literal: EMPTY
sweep_getattr_default: EMPTY
sweep_getattr_alias: EMPTY
sweep_attrgetter_from_import: EMPTY
---
getattr_literal_dunder_globals: rule 0 alone 0 refusers []
match_class_dunder_globals: rule 0 alone 0 refusers []
match_class_globals_remove: rule 0 alone 0 refusers []
sweep_hasattr_literal: rule 0 alone 0 refusers []
sweep_getattr_default: rule 0 alone 0 refusers []
sweep_getattr_alias: rule 0 alone 0 refusers ['crash', 'file']
sweep_vars_get: rule 0 alone 0 refusers ['crash', 'file', 'reach51']
sweep_attrgetter_from_import: rule 0 alone 0 refusers ['file']
sweep_attrgetter_attribute: rule 0 alone 0 refusers ['file', 'reach51']
```

The seven EMPTY labels are the five RULE_ONLY labels, `sweep_getattr_alias` and
`sweep_attrgetter_from_import`, as registered; the five RULE_ONLY plants are refused by none of
the four predicates.

## 51-16 Task 1 -- GREEN

The rule implemented. Per plant, as measured:

```text
sweep_getattr_alias: EMPTY
sweep_attrgetter_from_import: EMPTY
---
getattr_literal_dunder_globals: rule 2 alone 2 refusers ['rule']
match_class_dunder_globals: rule 2 alone 2 refusers ['rule']
match_class_globals_remove: rule 2 alone 2 refusers ['rule']
sweep_hasattr_literal: rule 1 alone 1 refusers ['rule']
sweep_getattr_default: rule 1 alone 1 refusers ['rule']
sweep_getattr_alias: rule 0 alone 0 refusers ['crash', 'file']
sweep_vars_get: rule 0 alone 0 refusers ['crash', 'file', 'reach51']
sweep_attrgetter_from_import: rule 0 alone 0 refusers ['file']
sweep_attrgetter_attribute: rule 0 alone 0 refusers ['file', 'reach51']
```

Rule counts and refuser sets equal the pre-registered table and ATTRIBUTE_READ_REFUSERS.

The three new node ids: `3 passed in 4.08s`. The whole file: `121 passed in 22.70s`.

`./.venv/Scripts/python.exe -m ruff check tests/test_run_service_store_gates.py`:
`All checks passed!`

Byte prefix against P0 (`new.startswith(old), new.count(b'\r')`): `True 0`. Longest line 100
columns; ASCII only; no tab. `grep -c '^def test_'`: `37`.

Floor probe: `shard-6 recorded 1735 floor 1720 margin 15`.

The five-node verify and `tests/test_lint_line_length_regression.py` follow the commit (S8);
they are recorded in the plan SUMMARY.

## 51-16 Task 2 -- block check and attribute-read reach check

Per R50-30, R51-41 and R51-28. Each run `./.venv/Scripts/python.exe -B <script>`, unpiped,
output to a scratchpad file, the exit code echoed after it.

### `51-16-BLOCK-CHECK.py.txt` (new)

```text
block R sha256 aa636739da2564fe05920fb6c08ecef75408b4249e57a4d8218978622c2d4b3d bytes 2261
block S sha256 3b67065d618acee0dcbfadcdfed41d97009fdc3a46296a9f57e5441d7280ff6b bytes 944
BLOCK-MATCH 3/3
SWEEP-MATCH 6/6
PROBLEMS 0
EXIT=0
```

A scratch negative control (one ATTRIBUTE_READ_PLANTS value altered in memory, restored in
`finally`) printed `SWEEP-MATCH 5/6`, `PROBLEM block S sweep_getattr_default: differs from
ATTRIBUTE_READ_PLANTS`, `PROBLEMS 1`, exit 1; restored, `PROBLEMS 0`, exit 0. It is
evidence only; no threat row relies on it.

### `51-REACH-CHECK.py.txt` plain (existing mode)

```text
C1_review_subscript record_mutation 0 allowlist 0 attribute 3 reach 5 closure 0 env 0 clock 0 crash_new 0
rv1_dunder_globals_attr record_mutation 0 allowlist 0 attribute 1 reach 1 closure 0 env 0 clock 0 crash_new 1
rv1_frame_f_globals record_mutation 0 allowlist 0 attribute 2 reach 2 closure 1 env 0 clock 0 crash_new 1
rv1_inspect_frame record_mutation 0 allowlist 0 attribute 2 reach 2 closure 1 env 0 clock 0 crash_new 1
rv1_from_builtins_alias record_mutation 0 allowlist 0 attribute 0 reach 1 closure 1 env 0 clock 0 crash_new 0
rv1_builtins_subscript record_mutation 0 allowlist 0 attribute 0 reach 2 closure 0 env 0 clock 0 crash_new 1
rv1_getattr_builtins record_mutation 1 allowlist 0 attribute 0 reach 1 closure 1 env 0 clock 0 crash_new 2
rv1_eval_globals record_mutation 0 allowlist 0 attribute 0 reach 1 closure 1 env 0 clock 0 crash_new 1
rv1_dynamic_site_assigned record_mutation 2 allowlist 2 attribute 0 reach 4 closure 0 env 0 clock 0 crash_new 0
rv1_dynamic_site_called_param record_mutation 1 allowlist 1 attribute 0 reach 4 closure 0 env 0 clock 0 crash_new 0
rv1_pinned_key_rebound record_mutation 1 allowlist 0 attribute 1 reach 4 closure 0 env 1 clock 0 crash_new 0
rv1_lambda_globals_attr record_mutation 0 allowlist 0 attribute 1 reach 1 closure 0 env 0 clock 0 crash_new 1
B1_get_chain record_mutation 0 allowlist 0 attribute 2 reach 2 closure 0 env 0 clock 0 crash_new 0
B1_name_steps record_mutation 0 allowlist 0 attribute 2 reach 2 closure 0 env 0 clock 0 crash_new 0
c1_default record_mutation 3 allowlist 3 attribute 0 reach 3 closure 0 env 0 clock 0 crash_new 1
c1_lambda record_mutation 3 allowlist 3 attribute 0 reach 3 closure 0 env 0 clock 0 crash_new 1
c1_decorator record_mutation 3 allowlist 3 attribute 1 reach 4 closure 0 env 0 clock 0 crash_new 1
c1_global record_mutation 2 allowlist 3 attribute 1 reach 4 closure 0 env 0 clock 0 crash_new 1
c1_nonlocal record_mutation 2 allowlist 3 attribute 0 reach 3 closure 0 env 0 clock 0 crash_new 1
r2_lambda_default record_mutation 2 allowlist 3 attribute 0 reach 3 closure 0 env 0 clock 0 crash_new 1
r2_lambda_decorator record_mutation 3 allowlist 3 attribute 0 reach 3 closure 0 env 0 clock 0 crash_new 1
r2_lambda_kw_default record_mutation 2 allowlist 3 attribute 1 reach 4 closure 0 env 0 clock 0 crash_new 1
r2_lambda_beside_param record_mutation 2 allowlist 3 attribute 0 reach 3 closure 0 env 0 clock 0 crash_new 1
r2_lambda_own_default record_mutation 2 allowlist 3 attribute 0 reach 3 closure 0 env 0 clock 0 crash_new 1
r2_type_param_bound record_mutation 3 allowlist 3 attribute 0 reach 3 closure 0 env 0 clock 0 crash_new 1
comp_in_body record_mutation 3 allowlist 3 attribute 0 reach 3 closure 0 env 0 clock 0 crash_new 1
comp_in_nested_default record_mutation 3 allowlist 3 attribute 0 reach 3 closure 0 env 0 clock 0 crash_new 1
comp_in_type_param_bound record_mutation 3 allowlist 3 attribute 0 reach 3 closure 0 env 0 clock 0 crash_new 1
comp_reads_through_its_target record_mutation 3 allowlist 3 attribute 0 reach 3 closure 0 env 0 clock 0 crash_new 1
class_in_f_binds record_mutation 2 allowlist 3 attribute 0 reach 3 closure 0 env 0 clock 0 crash_new 1
class_in_f_method record_mutation 2 allowlist 3 attribute 1 reach 4 closure 0 env 0 clock 0 crash_new 1
class_in_f_for_loop record_mutation 2 allowlist 3 attribute 0 reach 3 closure 0 env 0 clock 0 crash_new 1
class_in_f_import record_mutation 2 allowlist 3 attribute 0 reach 3 closure 0 env 0 clock 0 crash_new 1
class_load_name record_mutation 2 allowlist 3 attribute 1 reach 4 closure 0 env 0 clock 0 crash_new 1
class_with_comp_in_f record_mutation 2 allowlist 3 attribute 0 reach 3 closure 0 env 0 clock 0 crash_new 1
class_attr_folded record_mutation 2 allowlist 3 attribute 1 reach 4 closure 0 env 0 clock 0 crash_new 1
class_attr_literal record_mutation 2 allowlist 3 attribute 1 reach 4 closure 0 env 0 clock 0 crash_new 1
class_attr_in_function record_mutation 1 allowlist 3 attribute 1 reach 4 closure 0 env 0 clock 0 crash_new 1
class_attr_via_self record_mutation 2 allowlist 3 attribute 1 reach 4 closure 0 env 0 clock 0 crash_new 1
class_attr_values record_mutation 2 allowlist 3 attribute 2 reach 5 closure 0 env 0 clock 0 crash_new 1
selfkey_globals record_mutation 1 allowlist 2 attribute 0 reach 3 closure 0 env 0 clock 0 crash_new 1
selfkey_globals_folded record_mutation 1 allowlist 2 attribute 0 reach 3 closure 0 env 0 clock 0 crash_new 1
selfkey_locals record_mutation 0 allowlist 2 attribute 0 reach 3 closure 0 env 0 clock 0 crash_new 1
selfkey_vars record_mutation 1 allowlist 2 attribute 0 reach 3 closure 0 env 0 clock 0 crash_new 1
selfkey_name record_mutation 1 allowlist 3 attribute 0 reach 3 closure 0 env 0 clock 0 crash_new 1
selfkey_in_binder record_mutation 1 allowlist 2 attribute 0 reach 3 closure 0 env 0 clock 0 crash_new 0
selfkey_in_binder_os_key record_mutation 2 allowlist 2 attribute 0 reach 3 closure 0 env 0 clock 0 crash_new 0
reach_f_builtins_call record_mutation 0 allowlist 0 attribute 3 reach 5 closure 0 env 0 clock 0 crash_new 0
reach_f_builtins record_mutation 0 allowlist 0 attribute 2 reach 4 closure 0 env 0 clock 0 crash_new 0
reach_fn_dunder_builtins record_mutation 1 allowlist 0 attribute 1 reach 3 closure 0 env 0 clock 0 crash_new 1
reach_gen_frame_f_globals record_mutation 0 allowlist 0 attribute 2 reach 2 closure 0 env 0 clock 0 crash_new 1
PROBLEMS 0
EXIT=0
```

All 51 plant lines occur verbatim in this ledger's `## 51-12 Task 2 -- cross-gate check`.

### `51-REACH-CHECK.py.txt --self-test` (existing mode)

```text
case disarmed: open ['B1_get_chain', 'B1_name_steps', 'C1_review_subscript', 'rv1_builtins_subscript', 'rv1_dunder_globals_attr', 'rv1_eval_globals', 'rv1_frame_f_globals', 'rv1_from_builtins_alias', 'rv1_getattr_builtins', 'rv1_inspect_frame', 'rv1_lambda_globals_attr'] expected A_OPEN ok
case armed: open [] ok
SELF-TEST 2/2
EXIT=0
```

### `51-REACH-CHECK.py.txt --attribute-reads` (new mode)

```text
getattr_literal_dunder_globals rule 2 reach2 2 reach51 0 record_mutation 0 module_level_import 0 closure 0 env 0 clock 0 tokens 0 crash_new 0 crash_frame_new 0
match_class_dunder_globals rule 2 reach2 2 reach51 0 record_mutation 0 module_level_import 0 closure 0 env 0 clock 0 tokens 0 crash_new 0 crash_frame_new 0
match_class_globals_remove rule 2 reach2 2 reach51 0 record_mutation 0 module_level_import 0 closure 0 env 0 clock 0 tokens 0 crash_new 0 crash_frame_new 0
sweep_hasattr_literal rule 1 reach2 1 reach51 0 record_mutation 0 module_level_import 0 closure 0 env 0 clock 0 tokens 0 crash_new 0 crash_frame_new 0
sweep_getattr_default rule 1 reach2 1 reach51 0 record_mutation 0 module_level_import 0 closure 0 env 0 clock 0 tokens 0 crash_new 0 crash_frame_new 0
sweep_getattr_alias rule 0 reach2 0 reach51 0 record_mutation 1 module_level_import 0 closure 0 env 0 clock 0 tokens 0 crash_new 1 crash_frame_new 0
sweep_vars_get rule 0 reach2 1 reach51 1 record_mutation 3 module_level_import 0 closure 0 env 0 clock 0 tokens 0 crash_new 1 crash_frame_new 0
sweep_attrgetter_from_import rule 0 reach2 0 reach51 0 record_mutation 0 module_level_import 0 closure 1 env 0 clock 0 tokens 0 crash_new 0 crash_frame_new 0
sweep_attrgetter_attribute rule 0 reach2 1 reach51 1 record_mutation 0 module_level_import 0 closure 1 env 0 clock 0 tokens 0 crash_new 0 crash_frame_new 0
PROBLEMS 0
EXIT=0
```

### `51-REACH-CHECK.py.txt --attribute-reads --self-test` (new mode)

```text
case disarmed: open ['getattr_literal_dunder_globals', 'match_class_dunder_globals', 'match_class_globals_remove', 'sweep_getattr_default', 'sweep_hasattr_literal'] expected RULE_ONLY ok
case armed: open [] ok
SELF-TEST-R2 2/2
EXIT=0
```

### Packet

`p.PACKET_PATH.read_bytes() == p.render_packet().encode('utf-8')`: `True`. sha256
`7852f4edbcd66bd433aa98d907f94ebbf2aab7df94cd400d352e3000de077099`, 3723 lines.

### Lint and bytes

`ruff check` on the block check: `All checks passed!`. On the reach check it reports two
RUF100 (unused `noqa: E402`) on its two import lines; the P0 copy reports the same two, so
they are pre-existing and not touched (0 lines removed). Both scripts: 0 CR bytes, ASCII,
no tab, no line over 100 columns. Reach check numstat against P0: added 72, removed 0.

## 51-16 Task 3 -- SELFKEY round-2 binding

Per R51-48 and R51-49 (cited by id), with R51-39. Ruling lines (T-51-185), each one command on
one line, `awk` over the `SELFKEY` and the `SELFKEY 2` header blocks of
`$PH/51-RULINGS-EXECUTE.md` piped to `grep -cxF` on the plan's quoted selection line: `1` and
`1`.

Appended to `tests/test_v61_closing_packet.py` after line 1611 only:
`selfkey_round_two_problems(directory)` and
`test_the_selfkey_outcome_also_needs_the_round_two_plants(monkeypatch, tmp_path)`. The binding
is `attribute_read_refusers` of the store-gate module (the four-gate check). `from pathlib import
Path` is imported at module level inside the appended block: the signatures annotate `Path`, and
an import inside the function leaves ruff F821 on both annotations.

### RED (`selfkey_round_two_problems` a stub returning `[]`)

```text
>       assert selfkey_round_two_problems(tmp_path) == [
E       AssertionError: assert [] == ['SELFKEY: th... not refused']
E         Right contains 5 more items, first extra item: 'SELFKEY: the round-2 plant getattr_literal_dunder_globals is not refused'
tests\test_v61_closing_packet.py:1639: AssertionError
1 failed in 4.18s
```

It fails on the leg assertion; the two `== []` assertions before it passed. No import error.

### GREEN (the new node id, before the commit)

```text
1 passed in 9.39s
```

`./.venv/Scripts/python.exe -m ruff check tests/test_v61_closing_packet.py`: `All checks
passed!`. Byte prefix against HEAD: `True`, 0 CR, ASCII, no tab, longest line 100.

The verify, the whole-file run, the line-length test, the floor probe and the packet check
follow the commit (R51-35, R51-37); they are recorded in the plan SUMMARY.

## 51-17 Task 1 -- C2 first parent and blob pin

Per R51-42 and R51-46 (cited by id). P0 `e9b78be7b4c67433b9fe46fbfe2ef901d7e6028e`, N0 `268`.
Ruling lines (T-51-157), `awk` over the `R2 C2` and the `Merge files` header blocks of
`$PH/51-RULINGS-EXECUTE.md` piped to `grep -cxF` on the plan's quoted selection line: `1` and
`1`. S1 printed `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`.

Merge 25d92e4717 as read at P0 (git 2.54.0.windows.1): parents `c7b48edbd0`, `e2c6d5693b`;
one-commit `diff-tree --no-commit-id --name-only -r` 0 lines; the two-tree diff against parent 1
5 paths: `.planning/STATE.md`, `.planning/lanes/LaneD.md`, `.planning/lanes/README.md`,
`.planning/phases/06-d8-gate-closure/06-SECURITY.md`, `tests/test_d8_closure_records.py`;
`-m --first-parent` 26 lines, 22 distinct (not used).

### RED (`record_blob_problems` and `_record_blob_pin_problems` stubs returning `[]`, insertions (a) and (b) absent)

```text
>       assert merge[2] == MERGE_FIRST_PARENT_FILES
E       AssertionError: assert frozenset() == frozenset({'...._records.py'})
tests\test_v61_closing_gate.py:1280: AssertionError
E       AssertionError: assert [] == ['R d4d4d4d4d... R committed']
E         Right contains one more item: 'R d4d4d4d4d4: the record at HEAD is not the blob R committed'
tests\test_v61_closing_gate.py:1319: AssertionError
2 failed in 1.93s
```

Both fail on their own assertions; no import or collection error. The second fails on its pure
plant (`record_blob_problems(SIM_R, b"a", b"b")`), the first assertion of the test.

### GREEN (before the commit)

```text
2 passed in 15.06s
36 passed in 35.03s
5 passed in 19.98s
```

The two node ids, then the whole gate file, then the plan's five-node verify.

Packet re-rendered by `write_packet()` with `p.blob_at` rebound for `("HEAD",
p.GATE_RELATIVE_PATH)` to the disk bytes (`pytest.MonkeyPatch()`, undone in `finally`):
numstat `101	101`; the 101 lines cite `tests/v61_closing_gate.py at 8bfdc5e0fe`.

`./.venv/Scripts/python.exe -m ruff check tests/v61_closing_gate.py tests/test_v61_closing_gate.py`:
`All checks passed!`. Both files: 0 CR bytes, ASCII, no tab, longest line 100. Numstat against
P0: gate module 49 added, 0 removed; gate test file 89 added, 0 removed.

## 51-17 Task 2 -- W2 and I4

Per R51-43 (W2), R51-47 and R51-44 (I4), cited by id. Ruling lines (T-51-157), `awk` over the
`R2 warns`, the `R2 info` and the `Revert F` header blocks of `$PH/51-RULINGS-EXECUTE.md` piped
to `grep -cxF` on the plan's quoted selection line: `1`, `1` and `1`.

The executor stopped once after RED (an interrupted response, hard rule 10) and resumed on the
orchestrator's instruction. The implemented module was written back from its scratch backup,
sha256 `2b8b7848...35d7`.

### RED (`record_ruled_in_history` a stub returning False, insertions (a) and (b) absent)

```text
>       assert g.record_ruled_in_history() is True
E       assert False is True
tests\test_v61_closing_gate.py:1374: AssertionError
1 failed in 2.05s
```

It fails on its `is True` assertion; the `is False` assertion before it passed. No import error.

### GREEN (before the commit)

```text
1 passed in 19.09s
37 passed in 35.41s
```

The node id, then the whole gate file. `grep -c '^def test_' tests/test_v61_closing_gate.py`:
`37`. Lines 997 and 998 of the test file: the P0 line 997 text, then the `CR51R2-I4` comment.

B2 proof (`./.venv/Scripts/python.exe -B $PH/51-13-B2-CHECK.py.txt`), unchanged:

```text
SKELETON armed-names-4863889d0d True disarmed []
RULED armed-names-4863889d0d True disarmed []
```

Packet re-rendered as in Task 1: numstat from P0 `101	101`; the 101 lines cite
`tests/v61_closing_gate.py at 1adc060f17`.

`./.venv/Scripts/python.exe -m ruff check tests/v61_closing_gate.py tests/test_v61_closing_gate.py`:
`All checks passed!`. Both files: 0 CR bytes, ASCII, no tab, longest line 100.
`tests/test_lint_line_length_regression.py` before the commit: `8 passed in 8.17s`.

## 51-18 Task 1 -- W1 and I7

P0 `a570d29e06` (after R51-56 "Accept, resume same executor (Recommended)"; the first start at
`00adfe14b7` stopped on the 3.37 s per-call timing before any edit). N0 `268`.

Ruling lines, header-scoped (T-51-172), each printed `1`:
`**Option selected (verbatim):** "Fix all three (Recommended)"` under `R2 warns` (R51-43), and
`**Option selected (verbatim):** "Fix I4, I6, I7; accept rest (Recommended)"` under `R2 info`
(R51-44).

The forced change (R51-43, "the disclosure is reworded to match"): `tests/v61_closing_packet.py`
P0 lines 2123-2125, the three string lines of RULING_CLAIM_DISCLOSURE, replaced, and one comment
line inserted above the constant. `git diff --numstat` for the file: 5 added, 3 removed. The
new value as committed:

    "Some outcome lines carry a ruling claim that their quoted source does not tie to a selection "
    "line or to a named ruling block. The packet tests pin each such id by name, check any row "
    "whose qualifier or outcome line reads as a ruling claim, and count a selection only where a "
    "quoted line opens with the selection mark."

Order (R51-45 B1): `p.write_packet()` ran straight after the constant edit, before RED and GREEN.
Packet numstat 1 added, 1 removed; sha256
`88ece0a58d7b0fcc89d47e5503f6751286dc774ea470b17326da632a4dfcbef6`; 3723 lines; `render_packet()`
equal `True`.

RED (stubs: `claim_row_selected` without the RULING_CLAIM_RE clause, `strict_claim_binding`
returning `claim_binding(body)`), the two new node ids, in the background: `2 failed in 14.88s`.
- `test_every_swept_ruling_claim_is_bound_or_pinned`, at the plant assertion
  `swept_ruling_claim_problems() == [...]`: `AssertionError: assert [] == ['X-9: a ruli..., not
  pinned']` (the stale-cache and `ruling_claim_problems() == []` assertions before it held).
- `test_a_selection_is_a_quoted_selection_line`, at `strict_claim_binding(not_ruled) ==
  "unbound"`: `AssertionError: assert 'selection' == 'unbound'`.

GREEN, the four verify node ids, in the background: `4 passed in 49.95s`.
Lint: `./.venv/Scripts/python.exe -m ruff check tests/v61_closing_packet.py
tests/test_v61_closing_packet.py`: `All checks passed!`. Both files: 0 CR bytes, no tab, ASCII,
longest line 100.

### 51-18 Task 1 -- after the commit

Commit `3af2f435ea` (M ledger, M packet, M both Python files). `render_packet()` byte check
against the committed packet: `True` (sha256
`88ece0a58d7b0fcc89d47e5503f6751286dc774ea470b17326da632a4dfcbef6`, 3723 lines). Whole
`tests/test_v61_closing_packet.py` in the background: `32 passed in 391.16s (0:06:31)`.

## 51-18 Task 2 -- W3

Under R51-43 (CR51R2-W3). Appended to `tests/test_v61_closing_packet.py`: `_PlantedStoreText`,
`SELFKEY_PLANT_COMMIT` (`7f3114cc8313df0d85c161e213ef1a4bd5bdd8eb`) and
`test_each_selfkey_sub_check_has_a_plant_of_its_own`, one exact list per sub-check (commit
subject, its no-commit branch, store clean, freeze facts) and a freeze control giving `[]`.
`git diff --numstat` for the file before the commit: 57 added, 0 removed.

RED (R51-45 W5), scratch `p51-18-w3red.py`: three copies of `selfkey_outcome_problems`, each
without one sub-check, set on the imported test module through an outer `pytest.MonkeyPatch()`;
the named test called with an inner `pytest.MonkeyPatch()`; both undone in `finally`. The test
file was not edited for the RED. Outside a pytest session the assertion is not rewritten, so the
message's first line is empty; the failing line is printed beneath each. Output, verbatim:

```text
commit subject removed -> AssertionError:
    at test_v61_closing_packet.py:1826: assert selfkey_outcome_problems() == [
store clean removed -> AssertionError:
    at test_v61_closing_packet.py:1843: assert selfkey_outcome_problems() == [
freeze facts removed -> AssertionError:
    at test_v61_closing_packet.py:1850: assert selfkey_outcome_problems() == ["SELFKEY: the recorded freeze facts do not verify"]
UNPATCHED -> passed
EXIT=0
```

Line 1826 is the commit-subject plant, 1843 the store-clean plant, 1850 the freeze-fact plant.

GREEN, the two verify node ids, in the background: `2 passed in 65.64s (0:01:05)`. Lint:
`./.venv/Scripts/python.exe -m ruff check tests/test_v61_closing_packet.py`: `All checks passed!`;
0 CR bytes, no tab, ASCII, longest line 100; 33 `def test_`.

### 51-18 Task 2 -- after the commit

Commit `8971e318de` (M ledger, M `tests/test_v61_closing_packet.py`). Whole
`tests/test_v61_closing_packet.py` in the background: `33 passed in 1661.64s (0:27:41)`.
`tests/test_lint_line_length_regression.py`: `8 passed in 7.39s`.

## 51-18 Task 3 -- I6 self-checks

Under R51-44 (CR51R2-I6) and S14. Two new scripts, standard library only, ASCII, LF, longest
line 91, 0 CR bytes: `51-18-B2-SELFCHECK.py.txt` runs `51-13-B2-CHECK.py.txt`, and
`51-18-B3-SELFCHECK.py.txt` runs `51-14-B3-CHECK.py.txt`. Each refuses outside the repository's
`.venv` (`SELF-CHECK REFUSED: interpreter`, exit 2). Ruff over scratch copies of the two
scripts: `All checks passed!` (after `check=False` was added for PLW1510). Each run unpiped,
exit code read directly.

`./.venv/Scripts/python.exe -B $PH/51-18-B2-SELFCHECK.py.txt`:

```text
ok 'SKELETON armed-names-4863889d0d True disarmed []'
ok 'RULED armed-names-4863889d0d True disarmed []'
SELF-CHECK OK
EXIT=0
```

`./.venv/Scripts/python.exe -B $PH/51-18-B2-SELFCHECK.py.txt --control`:

```text
FAIL 'SKELETON armed-names-4863889d0d True disarmed [] planted' got 'SKELETON armed-names-4863889d0d True disarmed []'
ok 'RULED armed-names-4863889d0d True disarmed []'
CONTROL exit 1
EXIT=0
```

`./.venv/Scripts/python.exe -B $PH/51-18-B3-SELFCHECK.py.txt`:

```text
ok 'PRE differs True raises none'
ok 'POST differs True raises none'
ok 'CONTROL raises SuiteStateError'
SELF-CHECK OK
EXIT=0
```

`./.venv/Scripts/python.exe -B $PH/51-18-B3-SELFCHECK.py.txt --control` (in the background; a
first foreground attempt was moved to the background at 180 s and killed when the executor was
stopped, with no output; this is the rerun):

```text
FAIL 'PRE differs True raises none planted' got 'PRE differs True raises none'
ok 'POST differs True raises none'
ok 'CONTROL raises SuiteStateError'
CONTROL exit 1
EXIT=0
```

Closing checks, in the background, one process at a time:

```text
== items default
exit 0
PROBLEMS 0
== items --packet-table
exit 0
PROBLEMS 0
== items --packet
exit 0
PROBLEMS 0
== byte check
sha256 88ece0a58d7b0fcc89d47e5503f6751286dc774ea470b17326da632a4dfcbef6 lines 3723
True
exit 0
== floor
shard-1 recorded 46 floor 8 margin 38
shard-2 recorded 1493 floor 758 margin 735
shard-3 recorded 1151 floor 784 margin 367
shard-4 recorded 1497 floor 896 margin 601
shard-5 recorded 1305 floor 806 margin 499
shard-6 recorded 1735 floor 1723 margin 12
['shard-6']
exit 0
== quiet diff
EXIT=0
```

The quiet diff is `git diff --quiet a570d29e06 HEAD -- src scripts tests/v61_closing_gate.py
tests/test_v61_closing_gate.py tests/test_run_service_store_gates.py tests/suite_shards.json
tests/suite_estimates.json $PH/51-13-B2-CHECK.py.txt $PH/51-14-B3-CHECK.py.txt`, run at
`8971e318de`.

## 51-19 Task 1 -- W1, W2, W3

P0 `b51468ad83`. N0 `268`. Run in manual mode (R51-64), as the dispatch prompt states.

Ruling line, header-scoped (T-51-193), printed `1`:
`**Option selected (verbatim):** "Fix all in gap plan 51-19 (Recommended)"` under `R3 warns`
(R51-59).

RED (stubs: the starred clause as its comment line only, `match_class_problems` and
`plant_text_problems` returning `[]`, `_block_check_results` returning `([], 1)`), the four new
node ids, foreground: `4 failed in 1.39s`.
- `test_a_positional_class_pattern_is_refused_by_the_match_class_rule`, at the plant list
  `match_class_problems(ast.parse(_IMPORT_OS_LINE + source)) == alone[label]`:
  `AssertionError: pos_match_args_globals_remove` / `assert [] == ['line 17: cl...lass pattern']`.
- `test_a_starred_getattr_is_refused_only_by_the_starred_clause`, at the disarmed leg
  `namespace_attribute_read_problems(with_import) == []`:
  `AssertionError: assert ['line 3: get...s not pinned'] == []`.
- `test_every_plant_text_is_pinned`, at plant 1 `plant_text_problems() == [...]`:
  `AssertionError: assert [] == ['ATTRIBUTE_R...e pinned one']`.
- `test_the_block_check_binds_the_round_two_plant_text`, at the digest equality:
  `AssertionError: assert 'e3b0c44298fc...5991b7852b855' == '370bfb1c4ed3...c9f59dde2c127'`.

GREEN, the six verify node ids, in the background: `6 passed in 3.81s`.
Lint: `./.venv/Scripts/python.exe -m ruff check tests/test_run_service_store_gates.py`:
`All checks passed!`. 0 CR bytes, no tab, ASCII, no line over 100 columns; 3886 lines.
Numstat (working tree against P0): `280	0	tests/test_run_service_store_gates.py`; 2 hunks.

Figures as computed (scratch probe, plants parsed only): store 904 lines; plant bytes
`pos_match_args_globals_remove` `134f06856b3a5298ae7d84db8d98370c028d40a34eede88078e126131d17c9d2`
(358), `pos_match_args_folded` `6a359dc2f45c0f1d64fe1ea6f98de350af67ca51b6f940a98c0ff22e1f3d4fde`
(321), `getattr_starred_default`
`c8c0440f0398b94da98316bc4a3d4dd57acbfd25bdfd09fb46094acc6318a8fe` (99); appended class-pattern
lines 922/924 and 918/920; the starred rule alone `line 2`, appended `line 908`; none of the 47
R51-27 plants hit by `match_class_problems` appended. Digests:

```text
ATTRIBUTE_READ_PLANTS 9 370bfb1c4ed3153a622a886817f4536527659dc554bce6feea8c9f59dde2c127
NAMESPACE_REACH_PLANTS 14 80bbf9ff9dd03d634732d9fee96393f35bfcffa1e1b40660fedf8021cadfa3fd
NAMESPACE_ALLOWLIST_PLANTS 33 696f030da60099128dd72a8418b4d57f2017c3f28a80da4edc35d887fe47319d
MATCH_CLASS_PLANTS 2 8c6ad96259c897d78251dec07cd0a4cce05dae3f8f853da5a65017c8e65c0495
ATTRIBUTE_READ_STARRED_PLANTS 1 5e0ed2293335619b34b0e8a32004c71ec00f656ac9518d68688f4191b89356a3
weakened 9 c9491b3353c354b4926be23b389610122e53b1e80fdfb9ea82dd366335fdd438
```

### 51-19 Task 1 -- after the commit

Commit `4e9803e2ef` (M ledger, M store-gate test file). Whole store-gate file, in the background:
`125 passed in 25.52s`. `tests/test_lint_line_length_regression.py`, in the background:
`8 passed in 5.61s`.

## 51-19 Task 2 -- W5, W6, I5

Ruling lines, header-scoped (T-51-193), each printed `1`: `"Fix all in gap plan 51-19
(Recommended)"` under `R3 warns` (R51-59); `"Fix I3, I5; accept rest (Recommended)"` under
`R3 info` (R51-60); `"Extend to the control legs (Recommended)"` under `W6 scope` (R51-61).

The W6 lines (R51-59, R51-61), old then new, as `git diff -U0` prints them:

```text
-    assert g.record_ruled_in_history() is False
+    assert _record_ruled_over_a_skeleton_history() is False
-        assert g.committed_ruling_problems() == expected, label
+        assert _committed_over_a_simulated_chain() == expected, label
-    assert g.committed_ruling_problems() == control
+    assert _committed_over_a_simulated_chain() == control
-    assert g.committed_ruling_problems() == control
+    assert _committed_over_a_simulated_chain() == control
```

P0 lines 1370-1372 and 1397 are unchanged.

RED (stub: `record_touched_in_history` returning False; the W5 clause present), the new node id,
foreground: `1 failed in 0.90s`, at `assert g.record_touched_in_history() is True, label`:
`AssertionError: malformed` / `assert False is True`.

Lint: the W5 clause between P0 2014 and 2015 drew `SIM103 Return the condition directly` (an
`if ...: return True` straight above P0's `return False`). The clause's text is unchanged and it
sits between P0 2010 and 2011, ahead of the loop; then
`./.venv/Scripts/python.exe -m ruff check tests/v61_closing_gate.py tests/test_v61_closing_gate.py`:
`All checks passed!`. Both files: 0 CR bytes, no tab, ASCII, no line over 100 columns.

Packet re-render (`write_packet()` with `p.blob_at` for `("HEAD", p.GATE_RELATIVE_PATH)` read from
disk): `101	101`; every changed line moves `tests/v61_closing_gate.py at 1adc060f17` to
`8ea9841b26`. sha256 `dd17b1a328d0dc7df524e1c6ff02182bcca7a166bd9cd4ce740dd70393064b15`, 3723
lines.

GREEN, the four verify node ids, in the background: `4 passed in 13.76s`. The whole gate file,
in the background: `38 passed in 21.93s`.

B2 self-check (`./.venv/Scripts/python.exe -B $PH/51-18-B2-SELFCHECK.py.txt`), exit 0:

```text
ok 'SKELETON armed-names-4863889d0d True disarmed []'
ok 'RULED armed-names-4863889d0d True disarmed []'
SELF-CHECK OK
```

Rehearsal (`./.venv/Scripts/python.exe -B $PH/51-19-W6-REHEARSAL.py.txt`), exit 0, verbatim:

```text
HEAD test_a_reverted_record_with_an_unread_f_is_refused passed
HEAD test_a_reverted_malformed_record_is_held_as_ruled passed
HEAD test_a_ruled_record_reverted_to_the_skeleton_is_refused passed
HEAD test_the_record_at_head_is_the_blob_r_committed passed
SIM freeze f1f1f1f1f1 committed [] ruled True
SIM test_a_reverted_record_with_an_unread_f_is_refused passed
SIM test_a_reverted_malformed_record_is_held_as_ruled passed
SIM test_a_ruled_record_reverted_to_the_skeleton_is_refused passed
SIM test_the_record_at_head_is_the_blob_r_committed passed
REHEARSAL OK
```

Control (scratch, not a mitigation): the P0 text of
`test_a_reverted_record_with_an_unread_f_is_refused`, under the same SIM, printed
`failed at line 1355 assert g.record_ruled_in_history() is False`; at HEAD it passed.

### 51-19 Task 2 -- after the commit

Commit `3a7fbef7a2` (A rehearsal script; M ledger, packet, module, gate test file).
`render_packet()` byte check: `sha256 dd17b1a328d0dc7df524e1c6ff02182bcca7a166bd9cd4ce740dd70393064b15
lines 3723`, `True`. Whole packet test file, in the background: `33 passed in 207.62s (0:03:27)`.
Items check: `PROBLEMS 0` in the default, `--packet-table` and `--packet` modes, exit 0 each.
`tests/test_lint_line_length_regression.py`, in the background: `8 passed in 3.48s`.
Then Task 1's block, reach and floor checks (run late; see the SUMMARY's deviations): block check
`BLOCK-MATCH 3/3`, `SWEEP-MATCH 6/6`, `PROBLEMS 0`, exit 0; reach check plain `PROBLEMS 0`,
`--self-test` `SELF-TEST 2/2`, `--attribute-reads` `PROBLEMS 0`, `--attribute-reads --self-test`
`SELF-TEST-R2 2/2`, each exit 0. Floor probe: shard-6 `recorded 1735 floor 1728 margin 7`,
shard-3 `margin 367`; shards 1, 2, 4, 5 at 38, 735, 601, 499.

## 51-19 Task 3 -- W4, W7, I3

Ruling lines, header-scoped (T-51-193), each printed `1`: `"Fix all in gap plan 51-19
(Recommended)"` under `R3 warns` (R51-59); `"Fix I3, I5; accept rest (Recommended)"` under
`R3 info` (R51-60).

RED (stubs: `named_and_related` returning True, `wide_claim_row_selected` returning
`claim_row_selected(word, qualifier)`, `_is_hold_selection` returning False, the two I3 clauses
as their comment lines only), the two new node ids, in the background: `2 failed in 6.61s`.
- `test_every_wide_ruling_claim_is_bound_to_its_own_ruling_or_pinned`, at
  `related_ruling_claim_problems() == []`: `AssertionError: assert ['CR50R3-W1: ...ound (named)']
  == []` (`Left contains 2 more items, first extra item: 'CR50R3-W1: pinned as unbound, but bound
  (named)'`).
- `test_a_hold_selection_is_no_selection_and_the_block_check_is_anchored`, at
  `strict_claim_binding(hold) == "unbound"`: `AssertionError: assert 'selection' == 'unbound'`.

GREEN, the four verify node ids, in the background: `4 passed in 21.54s`.
Lint: `./.venv/Scripts/python.exe -m ruff check tests/test_v61_closing_packet.py`:
`All checks passed!`. 0 CR bytes, no tab, ASCII, no line over 100 columns; 2137 lines.
Numstat (working tree against P0): `283	0	tests/test_v61_closing_packet.py`; 3 hunks.

Measured splits, as the GREEN tests assert them: related bindings 45 rows, 19 selection, 8 named
(`R50-17`, `R50-18`, `R50-25`, `CR50R2-W1`, `CR50R2-I2`, `T-50-114`, `T-50-115`, `T-50-122`), 18
unbound (UNBOUND_RULING_CLAIMS plus CR50R3-W1 and CR50R3-I3, in ID_OUTCOMES order); keys equal
`swept_claim_bindings()`'s. RELATED_NAMED_ARMED cleared: exactly the CR50R3-W1 and CR50R3-I3
`pinned as unbound, but bound (named)` lines. 40 OUTCOME_QUALIFIERS, 4 matching
WIDE_RULING_CLAIM_RE (the three CLAIM_QUALIFIERS and ORCHESTRATOR_PICK). Plants X-1..X-3:
`swept_ruling_claim_problems() == []`, three X-n messages under the related problems, `[]` with
WIDE_CLAIM_SWEEP_ARMED cleared. `claim_bindings()` and `swept_claim_bindings()` each 19/10/16.
Block plants R99-01: mid-line False, Hold False, control True armed; each leg True.

## 51-20 Task 1 -- W2

P0 `fed1463946`, N0 `268`. S1 printed `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`.
Authority lines (T-51-222), each printed `1`: the `grep -cxF '## R51-67, code review round 4
dispositions (agent pick under the unattended instruction)'` line and the two `awk` lines (`fix
CR51R4-W1, W2 and`; `I3 in gap plan 51-20, additively. ...`). Anchors P0 1926 `continue` and
P0 1927 `block = [line]` confirmed as whole lines.

RED (stubs: the inserted clause as its two comment lines only, `opens_own_ruling_heading`
returning True), node id
`tests/test_v61_closing_packet.py::test_a_ruling_block_opens_only_at_its_own_heading`, foreground:
`1 failed in 1.77s`, at the first `is False` unit case: `AssertionError: ('## R51-59..R51-60, code
review round 3 dispositions', 'R51-59')` (`assert True is False`).

GREEN, the four verify node ids, in the background: `4 passed in 62.89s (0:01:02)`; after the
lint fix below, again: `4 passed in 59.92s`.
Lint: first run `FLY002 Consider f-string instead of string join` on the plant's literal-list
join; rewritten as a `plant_lines` tuple joined by `"\n"` (same text). Second run
`./.venv/Scripts/python.exe -m ruff check tests/test_v61_closing_packet.py`: `All checks passed!`.
0 CR bytes, no line over 100 columns; 2280 lines, 36 `def test_`.
Numstat (working tree against P0): `143	0	tests/test_v61_closing_packet.py`; 2 hunks.

Measured, as the GREEN test asserts: armed openings R51-59 `['### R51-59, header "R3 warns"']`,
R51-60 `['### R51-60, header "R3 info"']`, R50-07 `['## R50-07, header "Nyq evidence"']`, R44-95
`['## R44-95, developer message (verbatim)']`. CR51R3-I1 via R51-59 False / `unbound`; via R51-60
True. Related split 19/8/18, problems `[]`, armed and with OWN_RULING_HEADING_ARMED cleared.
Plant (51-plant/51-RULINGS-PLANT.md): armed `named, unbound, named, unbound, named, unbound,
named`; disarmed seven `named`; heading lists as pre-registered both ways. Real-tree leg: the pair
`named`, R51-59's first two block headings the two coarse headings.

## 51-20 Task 2 -- W1, I3

Authority lines (T-51-222), each printed `1` again before any edit. Anchors confirmed as whole
lines: gate module P0 2009, 2010, 2038, 2039, 2041 and the gate test file's P0 last line 1510.
`git rev-parse 4863889d0d:<record>` and `HEAD:<record>` each print
`78ce3f1d16fc702c13e7116d41394fac60c14123`; `log --full-history` lists `4863889d0d` alone.

RED (stub `SKELETON_BLOB_IDS = frozenset()`, (a), (b), (c) and the test block in full), the two
new node ids, foreground: `2 failed in 3.95s`.
- `test_a_pinned_skeleton_form_is_not_held_as_ruled`, at A1's membership assertion:
  `AssertionError: assert '78ce3f1d16fc702c13e7116d41394fac60c14123' in frozenset()`.
- `test_every_pinned_skeleton_blob_is_an_unruled_form_of_the_record`, at B0:
  `assert ['HEAD: the r...s not pinned'] == []` (`Left contains one more item: "HEAD: the record
  is today's skeleton, but its blob is not pinned"`).
Then the measured id was put in the pin.

Lint: `./.venv/Scripts/python.exe -m ruff check tests/v61_closing_gate.py
tests/test_v61_closing_gate.py`: `All checks passed!`. 0 CR bytes, ASCII, no line over 100
columns (the inserted clause is 99). 2065 and 1695 lines; 40 `def test_`.
Numstat (working tree against P0): `24	0	tests/v61_closing_gate.py` (3 hunks), `185	0
tests/test_v61_closing_gate.py` (1 hunk).

Packet re-render (`$SP/p51-20-render.py`, `p.blob_at` rebound for the gate module at HEAD to the
disk bytes, then `p.write_packet()`): `git diff --numstat -- $PH/51-REVIEW-PACKET.md` printed
`101	101`; every removed line cites `tests/v61_closing_gate.py at 8ea9841b26 by gate:`, every
added line `at 2785fc5cc3` (the new module blob).

GREEN, the five verify node ids, in the background: `5 passed in 43.12s`. Whole gate test file,
in the background: `40 passed in 51.91s`.

B2 self-check (`./.venv/Scripts/python.exe -B $PH/51-18-B2-SELFCHECK.py.txt`, exit 0):

```text
ok 'SKELETON armed-names-4863889d0d True disarmed []'
ok 'RULED armed-names-4863889d0d True disarmed []'
SELF-CHECK OK
```

51-19 rehearsal (`$PH/51-19-W6-REHEARSAL.py.txt`, exit 0):

```text
HEAD test_a_reverted_record_with_an_unread_f_is_refused passed
HEAD test_a_reverted_malformed_record_is_held_as_ruled passed
HEAD test_a_ruled_record_reverted_to_the_skeleton_is_refused passed
HEAD test_the_record_at_head_is_the_blob_r_committed passed
SIM freeze f1f1f1f1f1 committed [] ruled True
SIM test_a_reverted_record_with_an_unread_f_is_refused passed
SIM test_a_reverted_malformed_record_is_held_as_ruled passed
SIM test_a_ruled_record_reverted_to_the_skeleton_is_refused passed
SIM test_the_record_at_head_is_the_blob_r_committed passed
REHEARSAL OK
```

51-20 rehearsal (`$PH/51-20-REHEARSAL.py.txt`, exit 0; 0 CR bytes, ASCII, no line over 100):

```text
HEAD test_a_pinned_skeleton_form_is_not_held_as_ruled passed
HEAD test_every_pinned_skeleton_blob_is_an_unruled_form_of_the_record passed
HEAD test_a_ruling_block_opens_only_at_its_own_heading passed
SIM freeze f1f1f1f1f1 committed [] ruled True
SIM test_a_pinned_skeleton_form_is_not_held_as_ruled passed
SIM test_every_pinned_skeleton_blob_is_an_unruled_form_of_the_record passed
RULED record PERFORMED
RULED test_a_ruling_block_opens_only_at_its_own_heading passed
GROWN rulings +14 own ['### R51-59, header "R3 warns"'] coarse 3 pair unbound split {'selection': 19, 'named': 8, 'unbound': 18} problems []
GROWN test_a_ruling_block_opens_only_at_its_own_heading passed
REHEARSAL OK
```

## 51-21 Task 1 -- W1

P0 `cfdf361dea`, N0 `268`. S1 printed `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`.
S7: CLAUDE.md sha256 `0555b210993a59cbdf2af2c248f449beafb569dac78bc742e3285ca30a7d3ee2`, HEAD
blob sha256 `615e609ad7988ff89000081dc6da6c028e11bd17071fd6fa88b7f0e433da9cb1`, `SC4=0`.

Authority lines (T-51-238), each printed `1`:

- `grep -cxF '## R51-72, code review round 5 dispositions (agent pick under the unattended instruction)' $PH/51-RULINGS-EXECUTE.md`
- `awk '/^## R51-72, /{f=1;next} /^## /{f=0} f' $PH/51-RULINGS-EXECUTE.md | grep -cF 'fix CR51R5-C1, W1 and'`
- `awk '/^## R51-72, /{f=1;next} /^## /{f=0} f' $PH/51-RULINGS-EXECUTE.md | grep -cxF 'I2 in gap plan 51-21, additively. No existing line is removed and no assertion changes. Any change'`

Anchors P0 1930, 1931 and 2280 matched as whole lines. Backup `$SP/p51-21-packet-test.bak`,
sha256 `6edbae6142a27bcc4d948a244ec1f320cbd1a09669a62fe2cf9bee325c822bb8`.

RED (the clause as its two comment lines only; `names_second_ruling_id` a stub returning False):
`tests/test_v61_closing_packet.py::test_a_ruling_block_opens_only_at_a_heading_naming_no_second_ruling`

```text
E           AssertionError: ('## R45-05 and R45-06 (one call, two questions), after the pre-freeze code review', 'R45-05')
1 failed in 1.43s
```

GREEN (the four verify node ids, background): `4 passed in 90.97s (0:01:30)`.

Measured through the passing test's assertions: armed openings R45-05
`['### R45-05, header "CR45 gaps" (verbatim)']`, R45-07 `['### R45-07, header "CR45R3-W1"
(verbatim)']`, R48-08 `['### R48-08, header "Guard"']`, R48-11 `['### R48-11, header
"CR48-01"']`; SIB bindings R48-09/R48-08, D48-07/R48-11, IN48-01/R48-11, IN48-02/R48-11 each
`unbound` armed and `named` with SOLE_RULING_HEADING_ARMED False; the related split
`{'selection': 19, 'named': 8, 'unbound': 18}` with problems `[]`, armed and disarmed; the plant's
seven bindings `named, unbound, named, named, unbound, named, named` armed and seven `named`
disarmed.

Ruff (`./.venv/Scripts/python.exe -m ruff check tests/test_v61_closing_packet.py`): `All checks
passed!`. No line over 100 columns; 0 CR bytes; 37 `def test_`.

Numstat before the commit (`git diff --numstat -- tests/test_v61_closing_packet.py`): `179	0`,
2 hunks.

## 51-21 Task 2 -- C1, I2

Task 2 P0 `b6ce2ca269`. Authority lines (T-51-238), re-read before any edit, each printed `1`
(the same three commands as Task 1). Anchors gate P0 2034, 2035 and gate test P0 1547, 1548,
1549, 1695 matched as whole lines. Backups `$SP/p51-21-gate.bak` (sha256
`98345aa03f70447deed87b2aec1c68d1288088000aa8ae06fb057af16bde566d`) and
`$SP/p51-21-gate-test.bak` (sha256
`20ac1af65b20a4b86e3b65db310f353fc97d96af8d9fb07ce5ef3878b272475e`).

RED (the C1 clause as its two comment lines only, no `elif`; block (c) in full):
`tests/test_v61_closing_gate.py::test_a_pinned_blob_holding_a_ruling_line_is_refused`

```text
E           AssertionError: F1
E           assert [] == ['4863889d0d:...ed selection']
1 failed in 2.31s
```

Ruff, first pass, after the planned `elif` with body `problems.append(...)`: `SIM114 Combine
`if` branches using logical `or` operator` at tests/test_v61_closing_gate.py:1547:13. Its fix
rewrites P0 1547, and `# noqa: SIM114` on the `elif` line does not suppress it (measured on a
scratch file). The `elif` body was written instead as
`problems.extend([PINNED_RULED_PROBLEM.format(commit=commit[:10])])` (same result, one problem);
the `elif` line itself is as planned. Ruff then: `All checks passed!` for
`tests/v61_closing_gate.py tests/test_v61_closing_gate.py`. No line over 100 columns; 0 CR bytes.

Re-render (`$SP/p51-21-ex-render.py`, `p.blob_at` rebound for HEAD/the gate path, undone in
`finally`, then `p.write_packet()`): `git diff --numstat -- $PH/51-REVIEW-PACKET.md` printed
`101	101`; the changed lines are exactly the 101 `tests/v61_closing_gate.py at 2785fc5cc3`
citations, now `at 0fd8a9e43c`. Packet 3723 lines, sha256
`11e1b617fef75bb2f39be75ff11290a364a85d2e25e6910c48b064046b8f21ce`.

GREEN (the five verify node ids, background): `5 passed in 31.95s`. Whole gate test file
(background): `41 passed in 54.29s`.

B2 self-check (`./.venv/Scripts/python.exe -B $PH/51-18-B2-SELFCHECK.py.txt`, exit 0):

```text
ok 'SKELETON armed-names-4863889d0d True disarmed []'
ok 'RULED armed-names-4863889d0d True disarmed []'
SELF-CHECK OK
```

51-19 rehearsal (`$PH/51-19-W6-REHEARSAL.py.txt`, exit 0):

```text
HEAD test_a_reverted_record_with_an_unread_f_is_refused passed
HEAD test_a_reverted_malformed_record_is_held_as_ruled passed
HEAD test_a_ruled_record_reverted_to_the_skeleton_is_refused passed
HEAD test_the_record_at_head_is_the_blob_r_committed passed
SIM freeze f1f1f1f1f1 committed [] ruled True
SIM test_a_reverted_record_with_an_unread_f_is_refused passed
SIM test_a_reverted_malformed_record_is_held_as_ruled passed
SIM test_a_ruled_record_reverted_to_the_skeleton_is_refused passed
SIM test_the_record_at_head_is_the_blob_r_committed passed
REHEARSAL OK
```

51-20 rehearsal (`$PH/51-20-REHEARSAL.py.txt`, exit 0):

```text
HEAD test_a_pinned_skeleton_form_is_not_held_as_ruled passed
HEAD test_every_pinned_skeleton_blob_is_an_unruled_form_of_the_record passed
HEAD test_a_ruling_block_opens_only_at_its_own_heading passed
SIM freeze f1f1f1f1f1 committed [] ruled True
SIM test_a_pinned_skeleton_form_is_not_held_as_ruled passed
SIM test_every_pinned_skeleton_blob_is_an_unruled_form_of_the_record passed
RULED record PERFORMED
RULED test_a_ruling_block_opens_only_at_its_own_heading passed
GROWN rulings +14 own ['### R51-59, header "R3 warns"'] coarse 3 pair unbound split {'selection': 19, 'named': 8, 'unbound': 18} problems []
GROWN test_a_ruling_block_opens_only_at_its_own_heading passed
REHEARSAL OK
```

51-21 rehearsal (`$PH/51-21-REHEARSAL.py.txt`, exit 0; ASCII, 0 CR bytes, no line over 100,
ruff `All checks passed!`):

```text
HEAD test_a_pinned_blob_holding_a_ruling_line_is_refused passed
HEAD test_a_ruling_block_opens_only_at_a_heading_naming_no_second_ruling passed
LOST changed ['R45-05', 'R45-07', 'R48-08', 'R48-11'] lost []
SIM freeze f1f1f1f1f1 committed [] ruled True
SIM test_a_pinned_blob_holding_a_ruling_line_is_refused passed
SIM test_every_pinned_skeleton_blob_is_an_unruled_form_of_the_record passed
RULED record PERFORMED
RULED test_a_ruling_block_opens_only_at_a_heading_naming_no_second_ruling passed
GROWN rulings +14 own ['### R51-97, header "rehearsal one"'] pair unbound coarse 2 loose named split {'selection': 19, 'named': 8, 'unbound': 18} problems []
GROWN test_a_ruling_block_opens_only_at_a_heading_naming_no_second_ruling passed
GROWN test_a_ruling_block_opens_only_at_its_own_heading passed
REHEARSAL OK
```

Numstat before the commit: `tests/v61_closing_gate.py` `2	0` (1 hunk),
`tests/test_v61_closing_gate.py` `86	0` (2 hunks), packet `101	101`.

## 51-22 Task 1 -- W1

Per R51-75 (W1 part), kept by R51-76 (developer); CR51R6-W1. P0 `3110d5ec08`, N0 `268`. S1
printed `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`. S7: CLAUDE.md sha256
`0555b210993a59cb...`, HEAD blob `615e609ad7988ff8...`, `SC4=0`.

Authority lines (each printed `1`): `## R51-75, code review round 6 dispositions (agent pick
under the unattended instruction)`; the R51-75 block contains `fix CR51R6-C1, W1 and`;
`## R51-76, the record-pin check (developer ruling)`; `### R51-76, header "Pin check"`;
`**Option selected (verbatim):** "Remove the pin (Recommended)"`.

Anchors at P0 (whole lines): 1933 the SOLE clause `if`, 1934 `continue`, 1935 `block = [line]`,
2459 `assert SOLE_RULING_HEADING_ARMED is True`; all matched.

RED (the clause written as its two comment lines only, the block appended in full):
`tests/test_v61_closing_packet.py::test_a_ruling_block_opens_only_at_a_heading_whose_prefix_names_no_other_ruling`
reads `1 failed in 11.81s`; first assertion line `>           assert bindings() == armed`
(`At index 1 diff: 'named' != 'unbound'`).

GREEN (the five verify node ids, background): `5 passed in 65.40s (0:01:05)`.

Ruff (`./.venv/Scripts/python.exe -m ruff check tests/test_v61_closing_packet.py`):
`All checks passed!`.

Numstat before the commit: `tests/test_v61_closing_packet.py` `173	0` (2 hunks); 0 CR bytes.

## 51-22 Task 2 -- R51-76 pin removal

Per R51-76 (developer, "Remove the pin (Recommended)") and R51-77 (developer, "Confirm both
(Recommended)"); the rehearsal count per R51-78 (agent pick under the unattended instruction).
Task 2's starting commit `a353d7d0ed`; the plan's P0 `3110d5ec08`.

Authority lines (each printed `1`): `## R51-76, the record-pin check (developer ruling)`;
`### R51-76, header "Pin check"`; `**Option selected (verbatim):** "Remove the pin
(Recommended)"`.

Range hashes at P0 (`awk 'NR>=a && NR<=b' <file> | sha256sum`), every one equal to the plan's:

```text
v61_closing_gate.py 2043-2045 fb3e3afb905b8b6ca12bcafeb5363677d09fd69768ac765b42a6fccee637988d
v61_closing_gate.py 2049-2067 93707a2dcbaefeaa9f7161e1e697e5f21a043a8d8dc2b01df93c38773fcfaa77
test_v61_closing_gate.py 1511-1781 7b57113824b132a2936b2c161bdd39b0d8ab6d5a9ea68218c9ab685a99f1d054
51-20-REHEARSAL.py.txt 40-43 724b97ab9b606226ef32ab8588fb128700b37b343c86e9ff00107ad761323fb4
51-20-REHEARSAL.py.txt 46-46 971efd3a2413930527d689288a026729cf35d907d3baf5a145745d52ef60f4e7
51-20-REHEARSAL.py.txt 118-119 875f84ba9965e359152fa44fb641ca9803c49c25ab3539eef1f8b292d67e9de8
51-20-REHEARSAL.py.txt 121-135 2ae3693772ffe6b7d090efcc8f4dbd3b03a17642903982adbe3388488e9bc9bc
51-20-REHEARSAL.py.txt 190-190 391eb6bdec75c69d32206665c8ff28894c57f2f120582d2fb36ee1a217346a35
51-20-REHEARSAL.py.txt 192-192 b515ada3fbfa42410556852e48cb4baa67197e00dd89a0eed2b9c482a5b380ad
51-21-REHEARSAL.py.txt 46-47 780d0208788ccb342d21bf4f7e29994f1c0e2a8d08fb7a0ea124306089137315
51-21-REHEARSAL.py.txt 54-54 971efd3a2413930527d689288a026729cf35d907d3baf5a145745d52ef60f4e7
51-21-REHEARSAL.py.txt 172-172 e437541b134417e2043b99180b51436c76a7e0a166766d890b521685a5434bb8
51-21-REHEARSAL.py.txt 177-191 719610278730ed7d4e5f3ee34292ca4267c23e5d961b8133e60ccb3ed71b6f3b
51-21-REHEARSAL.py.txt 248-248 391eb6bdec75c69d32206665c8ff28894c57f2f120582d2fb36ee1a217346a35
51-21-REHEARSAL.py.txt 251-251 b515ada3fbfa42410556852e48cb4baa67197e00dd89a0eed2b9c482a5b380ad
```

Numstat before the commit: `tests/v61_closing_gate.py` `4	22` (4 hunks),
`tests/test_v61_closing_gate.py` `0	271` (1 hunk), `$PH/51-20-REHEARSAL.py.txt` `3	24` (7
hunks), `$PH/51-21-REHEARSAL.py.txt` `3	21` (7 hunks). Line counts 2049, 1510, 182, 244; 0 CR
bytes in every edited file (raw bytes).

Removed-name grep (`grep -rnIwE '<the plan's 19 names>' tests src scripts $PH/*.py.txt`):

```text
tests/v61_closing_gate.py:2011:    # from 51-20 a blob in SKELETON_BLOB_IDS does not; "a ruled form" in the two texts means that.
tests/v61_closing_gate.py:2037:    # Correction (CR51R5-I2, R51-72): "not the skeleton" excludes a 51-20 SKELETON_BLOB_IDS blob
tests/v61_closing_gate.py:2038:    # (while SKELETON_PIN_ARMED); record_ruled_in_history counts it if TOUCHED_HISTORY_RULED_ARMED.
```

`grep -c 'prior.simulate\|EXPECTED_SIM_LINE'` prints `0` for each trimmed rehearsal.
`# Correction (R51-76)` occurs 2 times in the gate module and once at line start in each trimmed
rehearsal. `def test_` in the gate test file: 38.

Packet re-render (`p.blob_at` rebound for the HEAD gate blob, then `write_packet()`): numstat
`101	101`; every changed line cites `tests/v61_closing_gate.py at ec4ed8f081` (the gate module's
`git hash-object`), and mapping it back to `0fd8a9e43c` gives P0's packet byte for byte. Packet
3723 lines, sha256 `565e33350db2ada30db56b2bb93869ba966d0e3a8fbe00b4a4d9604d474cf6d1`.

GREEN: the whole gate test file (background) `38 passed in 25.65s`; the four verify node ids
(background) `4 passed in 17.26s`.

B2 self-check (`./.venv/Scripts/python.exe -B $PH/51-18-B2-SELFCHECK.py.txt`, exit 0):

```text
ok 'SKELETON armed-names-4863889d0d True disarmed []'
ok 'RULED armed-names-4863889d0d True disarmed []'
SELF-CHECK OK
```

51-19 rehearsal (`$PH/51-19-W6-REHEARSAL.py.txt`, read-only, exit 0):

```text
HEAD test_a_reverted_record_with_an_unread_f_is_refused passed
HEAD test_a_reverted_malformed_record_is_held_as_ruled passed
HEAD test_a_ruled_record_reverted_to_the_skeleton_is_refused passed
HEAD test_the_record_at_head_is_the_blob_r_committed passed
SIM freeze f1f1f1f1f1 committed [] ruled True
SIM test_a_reverted_record_with_an_unread_f_is_refused passed
SIM test_a_reverted_malformed_record_is_held_as_ruled passed
SIM test_a_ruled_record_reverted_to_the_skeleton_is_refused passed
SIM test_the_record_at_head_is_the_blob_r_committed passed
REHEARSAL OK
```

Trimmed 51-20 rehearsal (exit 0):

```text
HEAD test_a_ruling_block_opens_only_at_its_own_heading passed
RULED record PERFORMED
RULED test_a_ruling_block_opens_only_at_its_own_heading passed
GROWN rulings +14 own ['### R51-59, header "R3 warns"'] coarse 3 pair unbound split {'selection': 19, 'named': 8, 'unbound': 18} problems []
GROWN test_a_ruling_block_opens_only_at_its_own_heading passed
REHEARSAL OK
```

Trimmed 51-21 rehearsal (exit 0; run again after R51-78 was filed, output byte-identical):

```text
HEAD test_a_ruling_block_opens_only_at_a_heading_naming_no_second_ruling passed
LOST changed ['R45-05', 'R45-07', 'R48-08', 'R48-11'] lost []
RULED record PERFORMED
RULED test_a_ruling_block_opens_only_at_a_heading_naming_no_second_ruling passed
GROWN rulings +14 own ['### R51-97, header "rehearsal one"'] pair unbound coarse 2 loose named split {'selection': 19, 'named': 8, 'unbound': 18} problems []
GROWN test_a_ruling_block_opens_only_at_a_heading_naming_no_second_ruling passed
GROWN test_a_ruling_block_opens_only_at_its_own_heading passed
REHEARSAL OK
```

51-22 rehearsal, first run (`len(results) == 7` as the plan wrote it), exit 1; the executor
stopped and reported:

```text
HEAD test_a_ruling_block_opens_only_at_a_heading_whose_prefix_names_no_other_ruling passed
LOST changed ['R45-05', 'R45-07', 'R48-08', 'R48-11'] lost []
PREFIX changed [] lost []
LIMIT head [False, False] re-rendered [True, True]
RULED record PERFORMED
RULED test_a_ruling_block_opens_only_at_a_heading_whose_prefix_names_no_other_ruling passed
RULED test_a_ruling_block_opens_only_at_a_heading_naming_no_second_ruling passed
GROWN rulings +14 own ['### R51-997, header "rehearsal one"'] pair unbound coarse 2 loose named split {'selection': 19, 'named': 8, 'unbound': 18} problems []
GROWN test_a_ruling_block_opens_only_at_a_heading_whose_prefix_names_no_other_ruling passed
GROWN test_a_ruling_block_opens_only_at_a_heading_naming_no_second_ruling passed
GROWN test_a_ruling_block_opens_only_at_its_own_heading passed
REHEARSAL FAIL
```

Per R51-78, `len(results) == 7` became `== 6` (line 254) and "exactly seven" became "exactly six"
(docstring line 26); nothing else changed. Second run (exit 0; ASCII, 0 CR, no line over 100):

```text
HEAD test_a_ruling_block_opens_only_at_a_heading_whose_prefix_names_no_other_ruling passed
LOST changed ['R45-05', 'R45-07', 'R48-08', 'R48-11'] lost []
PREFIX changed [] lost []
LIMIT head [False, False] re-rendered [True, True]
RULED record PERFORMED
RULED test_a_ruling_block_opens_only_at_a_heading_whose_prefix_names_no_other_ruling passed
RULED test_a_ruling_block_opens_only_at_a_heading_naming_no_second_ruling passed
GROWN rulings +14 own ['### R51-997, header "rehearsal one"'] pair unbound coarse 2 loose named split {'selection': 19, 'named': 8, 'unbound': 18} problems []
GROWN test_a_ruling_block_opens_only_at_a_heading_whose_prefix_names_no_other_ruling passed
GROWN test_a_ruling_block_opens_only_at_a_heading_naming_no_second_ruling passed
GROWN test_a_ruling_block_opens_only_at_its_own_heading passed
REHEARSAL OK
```

Ruff: `./.venv/Scripts/python.exe -m ruff check tests/v61_closing_gate.py
tests/test_v61_closing_gate.py` and the same on the three rehearsals each print
`All checks passed!`.

## 51-23 Task 1 -- unfixed review ids in the packet (R51-81, R51-83)

Per R51-81 (developer), R51-82 (developer) and R51-83 (agent pick under "keep going unattended
through 51-23"); plan 51-23 as revised under R51-84, plan-check passed under R51-85.

P0 `5906583666fec70cac70907c447c1149b2518be2` (R51-85), N0 `268`. S1 printed
`C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`. S7: `sha256sum CLAUDE.md`
`0555b210993a59cbdf2af2c248f449beafb569dac78bc742e3285ca30a7d3ee2`, HEAD blob
`615e609ad7988ff89000081dc6da6c028e11bd17071fd6fa88b7f0e433da9cb1`, `SC4=0`, both developer files
` M`. `git diff --quiet HEAD -- tests/v61_closing_gate.py tests/test_v61_closing_gate.py` printed
`EXIT=0`.

Difference at start (not a stop, per the dispatch): the plan measured `51-RULINGS-EXECUTE.md` at
155708 bytes / 1973 lines at 4d681513f8; at P0 it is 156850 bytes / 1989 lines, the R51-85 append
only.

Authority lines (T-51-283), each printed `1`: the R51-83 heading; the developer instruction line;
`51-23 is packet-only and records-only` inside R51-83; the R51-81 option line
`"Packet list, no new item (Recommended)"`; the R51-82 option line
`"Keep text, accept (Recommended)"`; and (Task 2's) the `writes 51-REVIEW-FIX.md` line inside
R51-83.

Anchors at P0 (whole-line compare): module 1582, 1583 and 2128; test file 2632; all matched. P0
sha256: module `7aa6fa09cacd5f50d9520430dfa13dee574c6c2c4dff5ad0e2156727e0e43b15`, test file
`1cb14b47404ddc9d00db9a4300d166224526eb61898b2005354dcdfa8410f730`, packet
`565e33350db2ada30db56b2bb93869ba966d0e3a8fbe00b4a4d9604d474cf6d1`.

RED (the two blocks appended, the two `render_disclosures_section` lines not inserted, packet not
re-rendered): `tests/test_v61_closing_packet.py::test_the_unfixed_review_ids_are_listed_with_their_rulings`
printed `1 failed in 17.55s`; its first failing line:

```text
>       assert section.endswith("\n\n" + "\n".join(listed))
tests\test_v61_closing_packet.py:2703: AssertionError
```

After the two lines were inserted: module sha256
`384480201c6c9eadb72d901cb14f52c7bb29598614eb9c8000636feca8fb26e3`, test file sha256
`b0a25dc5542ef569013dccfab1b310d216420e19e31546421b2fb59e158ebe63` (both as pre-registered).

Render (`p.write_packet()`, no rebinding; 16.5 s): 3756 lines, sha256
`b8a71f5646205e712edff718ffcf14a550e461be43e63a62645e68c968e619a0`, 0 CR,
`p.packet_problems(text)` `[]`; `git diff --numstat` `33 0`, one hunk `@@ -299,0 +300,33 @@`.

GREEN (the six verify node ids): `6 passed in 158.30s (0:02:38)`.

Ruff: `./.venv/Scripts/python.exe -m ruff check tests/v61_closing_packet.py
tests/test_v61_closing_packet.py` printed `All checks passed!`; no line over 100 columns.

Per-file numstat against P0: `tests/v61_closing_packet.py` `170 0` (2 hunks,
`@@ -1582,0 +1583,2 @@` and `@@ -2128,0 +2131,168 @@`); `tests/test_v61_closing_packet.py`
`127 0` (1 hunk); `51-REVIEW-PACKET.md` `33 0` (1 hunk).

The rows, as unfixed_review_lines() renders them (R51-81: the ids in the ledger):

- `CR51-I1` in `51-REVIEW.md`: deferred to `51-08-PLAN.md` under R51-25, a developer selection.
- `CR51R2-I1` in `51-REVIEW-R2.md`: accepted under R51-44, a developer selection.
- `CR51R2-I2` in `51-REVIEW-R2.md`: accepted under R51-44, a developer selection.
- `CR51R2-I3` in `51-REVIEW-R2.md`: accepted under R51-44, a developer selection.
- `CR51R2-I5` in `51-REVIEW-R2.md`: accepted under R51-44, a developer selection.
- `CR51R3-I1` in `51-REVIEW-R3.md`: accepted under R51-60, a developer selection.
- `CR51R3-I2` in `51-REVIEW-R3.md`: accepted under R51-60, a developer selection.
- `CR51R3-I4` in `51-REVIEW-R3.md`: accepted under R51-60, a developer selection.
- `CR51R4-W1` in `51-REVIEW-R4.md`: accepted under R51-76, a developer selection.
- `CR51R4-I1` in `51-REVIEW-R4.md`: accepted under R51-67, an agent pick, not a developer selection.
- `CR51R4-I2` in `51-REVIEW-R4.md`: accepted under R51-67, an agent pick, not a developer selection.
- `CR51R4-I4` in `51-REVIEW-R4.md`: accepted under R51-67, an agent pick, not a developer selection.
- `CR51R4-I5` in `51-REVIEW-R4.md`: accepted under R51-67, an agent pick, not a developer selection.
- `CR51R4-I6` in `51-REVIEW-R4.md`: accepted under R51-67, an agent pick, not a developer selection.
- `CR51R5-I1` in `51-REVIEW-R5.md`: accepted under R51-72, an agent pick, not a developer selection.
- `CR51R5-I3` in `51-REVIEW-R5.md`: accepted under R51-82, a developer selection.
- `CR51R5-I4` in `51-REVIEW-R5.md`: accepted under R51-72, an agent pick, not a developer selection.
- `CR51R5-I5` in `51-REVIEW-R5.md`: accepted under R51-72, an agent pick, not a developer selection.
- `CR51R6-I1` in `51-REVIEW-R6.md`: accepted under R51-75, an agent pick, not a developer selection.
- `CR51R6-I2` in `51-REVIEW-R6.md`: accepted under R51-75, an agent pick, not a developer selection.
- `CR51R6-I4` in `51-REVIEW-R6.md`: accepted under R51-75, an agent pick, not a developer selection.
- `CR51R7-W1` in `51-REVIEW-R7.md`: accepted under R51-80, a developer selection.
- `CR51R7-I1` in `51-REVIEW-R7.md`: accepted under R51-80, a developer selection.
- `CR51R7-I2` in `51-REVIEW-R7.md`: accepted under R51-80, a developer selection.
- `CR51R7-I3` in `51-REVIEW-R7.md`: accepted under R51-80, a developer selection.
- `CR51R7-I4` in `51-REVIEW-R7.md`: accepted under R51-80, a developer selection.

## 51-23 Task 2 -- Critical fix commits (R51-83)

Per R51-83 (agent pick under "keep going unattended through 51-23").

P0 `ea4fef40ef52c019417449d4656c318084fd1c9b` (the Task 1 commit), N0 `268`. S1 printed
`C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`. Both new paths were absent before
the write (`test -e` printed `1` for each).

Authority lines, each printed `1`: the R51-83 heading; the developer instruction line;
`51-23 is packet-only and records-only` inside R51-83; the R51-81 option line; the R51-82 option
line; and the Task 2 line `writes 51-REVIEW-FIX.md, pairing each of the 7 Criticals with its fix
commit(s);` inside R51-83.

Written exactly as the plan's Planned text (Task 2), ASCII, LF, 0 CR (checked in Python on raw
bytes):
- `51-REVIEW-FIX.md`, 51 lines, sha256
  `8ea6900775b0c193bdb0b821a3e4248c7244257df739d22b78f04f110579ef57`;
- `51-REVIEW-FIX-CHECK.py.txt`, 331 lines, sha256
  `098f495f870346563b07a2ce5477dc250d746358802a3c649bde165fae816398`, no line over 100 columns.

Ruff: `./.venv/Scripts/python.exe -m ruff check $PH/51-REVIEW-FIX-CHECK.py.txt` printed
`All checks passed!`.

Self-test before the commit (`./.venv/Scripts/python.exe -B $PH/51-REVIEW-FIX-CHECK.py.txt
--self-test`, unpiped), exit 0, verbatim:

```text
ok fix clean: []
ok fix Critical row missing: ["the rows [] are not the Criticals ['CR51-C9']"]
ok fix short hash: ['CR51-C9: aaaaaaaaaa is not a full commit hash']
ok fix unknown commit: ['CR51-C9: dddddddddd is not a commit']
ok fix commit not reachable: ['CR51-C9: bbbbbbbbbb is not reachable from HEAD']
ok fix subject names neither: ['CR51-C9: the subject of cccccccccc names neither the id nor a row ruling']
ok fix ruling not a heading: ['CR51-C9: R51-999 is not a heading of 51-RULINGS-EXECUTE.md']
ok fix closing round not later: ['CR51-C9: 51-REVIEW.md is not a later committed review round']
ok unfixed clean: []
ok unfixed ledger row missing: ["the ledger's 51-23 rows are not the packet's rows"]
ok unfixed id not a review heading: ['CR51-I7: no `### CR51-I7: ` heading in 51-REVIEW.md']
ok unfixed ruling not a heading: ['CR51R2-W9: R51-999 is not a heading of 51-RULINGS-EXECUTE.md']
ok unfixed row dropped from packet and ledger: ['the listed ids are not the 2 pinned ids in order']
ok unfixed wrong ruling in packet and ledger: ['CR51-I9: listed under R51-991, pinned under R51-990']
ok unfixed list absent from packet and ledger: ['the packet holds no unfixed list', 'the listed ids are not the 2 pinned ids in order']
ok unfixed duplicate row in packet and ledger: ['an unfixed id is listed twice', 'the listed ids are not the 2 pinned ids in order']
SELF-TEST 16/16
```

## 51-08 Task 1 -- review closed and HTST-04

Executor record (51-08 Task 1, D51-01, D51-03; amended by R51-81 and R51-87). It rules on
nothing. P0 `4ae74c981956fd31f5a793e0a2967e23e36d9c7a`, N0 `268` (pre-registered 268).
S1: `./.venv/Scripts/python.exe -c "import hayes_verify; print(hayes_verify.__file__)"` printed
`C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`.

**Review files.** `ls $PH/51-REVIEW*.md`, verbatim:

```text
.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-REVIEW-FIX.md
.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-REVIEW-PACKET.md
.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-REVIEW-R2.md
.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-REVIEW-R3.md
.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-REVIEW-R4.md
.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-REVIEW-R5.md
.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-REVIEW-R6.md
.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-REVIEW-R7.md
.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-REVIEW-R8.md
.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-REVIEW.md
```

**Newest round.** `NEWEST=$(ls $PH/51-REVIEW-R*.md | sort -V | tail -1)` is
`$PH/51-REVIEW-R8.md`; `grep -c '^  critical: ' "$NEWEST"` printed `1`;
`grep -cx '  critical: 0' "$NEWEST"` printed `1`.

**Every Critical names a fix commit (R51-83, R51-86).**
`./.venv/Scripts/python.exe -B $PH/51-REVIEW-FIX-CHECK.py.txt`, exit 0, verbatim:

```text
PAIR CR51-C1 2e14f34eec 964c729494
PAIR CR51-C2 6bda261a9c
PAIR CR51-C3 6bda261a9c
PAIR CR51R2-C1 3def60c227 2693b17c2d
PAIR CR51R2-C2 79e919910a
PAIR CR51R5-C1 1419eedb09 d245c6a8bd
PAIR CR51R6-C1 d245c6a8bd
CRITICALS 7
UNFIXED 26
PROBLEMS 0
```

**Unfixed Warning and Info ids (R51-81, R51-87 amendment; COVERS and the gate module not
edited).** (a) Rounds 1-7: the same check's `PROBLEMS 0` above (26 unfixed ids, each in the
packet's list with its ruling). (b) Round 8 on:
`grep -c '^\*\*Accepted from round 8 on:\*\* ' $PH/51-RULINGS-EXECUTE.md` printed `1`, and each
`### CR51R8-` heading id of `51-REVIEW-R8.md` was found by `grep -F` on that line, verbatim:

```text
FOUND CR51R8-W1
FOUND CR51R8-W2
FOUND CR51R8-W3
FOUND CR51R8-W4
FOUND CR51R8-I1
FOUND CR51R8-I2
FOUND CR51R8-I3
FOUND CR51R8-I4
```

**Runs before the edit (S2, one process each).** The four 51-01 node ids
(`test_the_store_uses_exactly_the_pinned_namespace_shapes`,
`test_every_namespace_escape_family_is_refused_by_the_allowlist`,
`test_the_namespace_allowlist_is_load_bearing`,
`test_the_namespace_attribute_rule_is_load_bearing`): `4 passed in 0.51s`. The whole
`tests/test_run_service_store_gates.py`: `125 passed in 28.22s`.

**Items check, before the edit.** `./.venv/Scripts/python.exe $PH/51-ITEMS-CHECK.py.txt` printed
`PROBLEMS 0`; with `--packet-table`, `PROBLEMS 0`; with `--packet`, `PROBLEMS 0` (each exit 0,
one line).

**The tick (D51-03, by hand, no tracking helper).** `.planning/REQUIREMENTS.md`, bytes replace on
two lines: the checkbox line `- [ ] **HTST-04**` became `- [x] **HTST-04**` with its text
unchanged; the traceability row's status cell became the derivation (51-01 commit
`3e187430b5ef230ca0c6f200f2c168e829721bc5`, the four test names, `51-REVIEW-R8.md` at
`critical: 0`, 2026-11-10, `by hand, D51-03`, R50-27/R50-29, R51-81 and R51-87). sha256
`6c711148eda72f325a97f4c7bc040b933815d4c8aba9a3fac89b5bd9f6b7981e` ->
`61de5460613c6f8b16a15496698b3bf4898eab99d0526cacd81240c65d2c42a3`; raw bytes CRLF 0 -> 0, LF
167 -> 167 (every line LF-ended before and after). Committed alone at
`415664df7357a97b68dbcd73304b3af6741784ed`: `git show --name-status --format= HEAD` printed
`M<TAB>.planning/REQUIREMENTS.md`; `git diff --numstat HEAD~1 HEAD -- .planning/REQUIREMENTS.md`
printed `2<TAB>2<TAB>.planning/REQUIREMENTS.md`; the HEAD blob holds one `- [x] **HTST-04**` line;
the committed-blob counts printed `0 0 167 167`. Porcelain after the commit 268; S7 held.

**HTST-04 tick commit:** 415664df7357a97b68dbcd73304b3af6741784ed

**Newest review round:** 51-REVIEW-R8.md

## 51-24 Task 1 -- FIG rename (R51-88)

Executed under R51-88 (developer selection "Rename FIG, small gap plan (Recommended)") and the
R51-89 dispatch rule. One Python process at a time; process check printed 0 before the first
render and before every launch.

- P0 `54808bf96dc6741d6d561a4c6446c423de3416e1` (the plan states dc89834497; HEAD moved by the
  plan commit 34bd6ca057 and the R51-89 commit 54808bf96d only). N0 `268`.
- Authority lines (six): `1`, `1`, `1`, `1`, `1`, `1`.
- S1: `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`. S7: CLAUDE.md
  `0555b210...a7d3ee2`, HEAD blob `615e609a...0e433da9cb1`, `SC4=0`.
- Starting conditions: tick label count `1`; review label count `1`; packet HEAD blob and disk both
  `b8a71f5646205e712edff718ffcf14a550e461be43e63a62645e68c968e619a0`; `EXIT=0`.
- Occurrence check: exactly `tests/test_v61_closing_packet.py:994` and
  `tests/v61_closing_packet.py:1732`; `$PH/*.py.txt` count `0`.

### RED

- Render with the committed module: `freeze_fact_problems []`, 3757 lines, sha256
  `484af3e4cda2d5285f673de880bee73b9f126e6b2afc84eff0f40149cfea6e26`, packet problems
  `['assessment: assessment word: critical']`, numstat `2 1`, hunk `@@ -361 +361,2 @@`.
- Line 362: `FIG newest_review_round_critical = 0 | source: .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-REVIEW-R8.md@2fa2c3ea29 | command: git show HEAD:.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-REVIEW-R8.md`
- `tests/test_v61_closing_packet.py::test_the_committed_packet_passes_every_sweep`: `1 failed in
  54.74s`, at `assert list(_whole_sweep(_packet_text())) == []` with
  `Left contains one more item: 'assessment: assessment word: critical'`.

### Edit

- `tests/v61_closing_packet.py` line 1732, numstat `1 1`, hunk `@@ -1732 +1732 @@`, sha256
  `92d7995085cfbd6992ebda693b6a3c69196b1121f114f865236b161ee86618a7`.
  - old: `            f"FIG newest_review_round_critical = 0 | source: {review}@{blob} | command: git show "`
  - new: `            f"FIG newest_review_round_open_c = 0 | source: {review}@{blob} | command: git show "`
- `tests/test_v61_closing_packet.py` line 994 (the one authorized assertion change), numstat `1 1`,
  hunk `@@ -994 +994 @@`, sha256
  `ea96fe54219590001ca8b56c2f165a755be402ec7669919bad5187e5bd458d21`.
  - old: `        "htst_04_tick_commit", "newest_review_round_critical"`
  - new: `        "htst_04_tick_commit", "newest_review_round_open_c"`

### GREEN

- Re-render: `freeze_fact_problems []`, 3757 lines, sha256
  `d46766034996d356b389a78c02a4e676c5d56d15b476eeff15cc08cb851216ae`, packet problems `[]`,
  numstat `2 1`, hunk `@@ -361 +361,2 @@`; line 362 now names `newest_review_round_open_c`.
- The five verify node ids: `5 passed in 73.16s (0:01:13)`.
- `ruff check tests/v61_closing_packet.py tests/test_v61_closing_packet.py`: `All checks passed!`

## 51-08 Task 2 -- ready to freeze

Executor record (51-08 Task 2, D51-03, D51-04; amended by R51-91). It rules on nothing. Resumed
after R51-88 (51-24 FIG rename) at HEAD `166d6ac4d50abd0a88a1d02e39fffcadfc486b3d`, porcelain
N0 `268`. The two freeze-fact lines were committed once each with the Task 1 section at
dc89834497 (R51-88) and are not added again (R51-91, CR5124-I3).

**51-24 review checks (R51-91, CR5124-W1).** `grep -cx '  critical: 0' $PH/51-24-REVIEW.md`
printed `1`; `grep -c '^  critical: ' $PH/51-24-REVIEW.md` printed `1`;
`grep -c '^\*\*Accepted from the 51-24 review:\*\* ' $PH/51-RULINGS-EXECUTE.md` printed `1`, and
`grep -F` found each `### CR5124-` heading id on that line: `FOUND CR5124-W1`,
`FOUND CR5124-I1`, `FOUND CR5124-I2`, `FOUND CR5124-I3`.

**Packet.** `write_packet()` (11.13 s) reproduced the committed packet byte for byte: sha256
`d46766034996d356b389a78c02a4e676c5d56d15b476eeff15cc08cb851216ae` before and after, unchanged;
`git diff --quiet -- $PH/51-REVIEW-PACKET.md` exited 0; `freeze_facts()` read
`(['415664df7357a97b68dbcd73304b3af6741784ed'], ['51-REVIEW-R8.md'])` and
`freeze_fact_problems()` returned `[]`. The section `## Self-key fix and HTST-04` shows
`FIG htst_04_tick_commit = 415664df7357a97b68dbcd73304b3af6741784ed` and
`FIG newest_review_round_open_c = 0`.

**Rehearsal.** `tests/test_v61_closing_gate.py -k "rehears or gate_fails or skeleton or partial
or ruling_commit"`: `11 passed, 27 deselected in 11.65s`.

**Wave-merge set** (the ten files of 51-08 Task 2, one background process):
`401 passed in 475.45s (0:07:55)`.

**Single-file runs.** `tests/test_v61_closing_gate.py`: `38 passed in 15.89s`.
`tests/test_v61_closing_packet.py`: `39 passed in 160.37s (0:02:40)`.

**Estimate rows** (`tests/suite_estimates.json`, `seconds` and `summary_line` only, CR51-I1 under
R51-25): `tests/test_v61_closing_gate.py` 2.7 / `6 passed in 2.70s` -> 15.89 /
`38 passed in 15.89s`; `tests/test_v61_closing_packet.py` 1.29 / `4 passed in 1.29s` -> 160.37 /
`39 passed in 160.37s` (no `(h:mm:ss)` suffix, HTST-05). sha256
`077adc349f93236d925334a17bb3ac6c64e9c1f9ec68a47a40002f079de7dd91` ->
`0d4a65dc4d3b59cbb4b3e4dc13007a560f5a0ff5999ab953bcaa623d10c401a9`, LF 261 -> 261, numstat 4/4.
After the change, `tests/test_suite_shard_partition.py tests/test_suite_shard_completeness.py
tests/test_suite_shard_six_tools.py`: `53 passed in 21.90s`.

## 51-08 Task 3 -- targeted pass and pre-registration

Executor record (51-08 Task 3, D51-04, T-51-60, T-51-61). It rules on nothing. HEAD at the runs
`e230b42a67460748ff41ad8c378019edc01bdbe8` (the Task 2 commit). This repository's process count
(`ps -W | grep -i "hayes-verify" | grep -ic "pytho[n]"`, R51-89) printed 0 before each launch.

**The check.** `$PH/51-TARGETED-CHECK.py.txt` (standard library, ASCII, LF, at most 100
columns; sha256 `0cd9a0893595eae213d4f6879e6ca5efd999981b7d226c474f8121adb07e724d`) loads
`V61_EXPECTED_FAILED_IDS` from `scripts/suite_shard_tools.py` by SourceFileLoader, read only.
`./.venv/Scripts/python.exe -B $PH/51-TARGETED-CHECK.py.txt --self-test`, exit 0, verbatim:

```text
ok clean: (0, 0, 0, 0)
ok one unexpected: (1, 0, 0, 1)
ok one error: (0, 1, 0, 1)
ok cut off: (0, 0, 1, 1)
ok all known: (0, 0, 2, 0)
ok known plus unexpected: (1, 0, 1, 1)
ok empty output: (0, 0, 0, 1)
ok thirteen expected ids loaded: 13
ok all thirteen known: (0, 13, 0)
SELF-TEST 9/9
```

**Targeted pass** (one background process, `-q -rA -p tests.aa4_suite_netblock`, over every
`tests/test_run_service_*.py`, every `tests/test_demo0_*.py` (70 files by the two globs),
`tests/test_v61_closing_gate.py`, `tests/test_v61_closing_packet.py`,
`tests/test_v6_closing_gate.py`, `tests/test_v6_closing_packet.py`,
`tests/test_aa4_suite_credential_sweep.py`, `tests/test_suite_shard_partition.py`,
`tests/test_suite_shard_completeness.py`, `tests/test_suite_shard_six_tools.py`; 18:28:18 to
20:39:40 UTC). Final line: `4 failed, 2824 passed in 7880.78s (2:11:20)`. Its `FAILED` lines:

```text
FAILED tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value
FAILED tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected
FAILED tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist
FAILED tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected
```

**Verdict.** `./.venv/Scripts/python.exe -B $PH/51-TARGETED-CHECK.py.txt <the output>`, exit 0,
verbatim:

```text
UNEXPECTED []
ERRORS []
KNOWN FAILED 4
SUMMARY 4 failed, 2824 passed in 7880.78s (2:11:20)
PROBLEMS 0
```

All four failed ids are among the thirteen (provenance and S13 timeouts, 50-XF-DIAGNOSIS.md).

**Collect.** `./.venv/Scripts/python.exe -m pytest -q --collect-only -p tests.aa4_suite_netblock`
at HEAD `e230b42a67`, background: `8895 tests collected in 23.59s`; 8895 `::` id lines, no
collection error.

**Pre-registered collected at F:** 8895

**Registered run order:** shard-1,shard-2,shard-3,shard-4,shard-5,shard-6

## 51-26 -- FIG sources cite short ids (R51-94, G1)

P0 `66a038d50f1ab672a343dca33727942810f6d23c`, N0 268. First command, the R51-99 F1 assertion
(objective, Authorization paragraph), exit 0: `F1 RULING True`.

**RED** (Task 1, before any renderer change; `-p tests.aa4_suite_netblock`, the one node
`test_rendered_suite_and_ems_figures_trace_to_their_sources`). Final line: `1 failed in 2.01s`.
The failure is the MEASURED+COMPARED case's `assert fig_source_problems(text) == []`:

```text
E           AssertionError: assert ['suite_run_c...51.json', ...] == []
E             Left contains 49 more items, first extra item: 'suite_run_commit: bfeae462a476b69531b16076cfbabf64623de4a2 is not the blob of .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json'
```

The `-vv` re-run (`1 failed in 1.71s`) lists all 49 items, each `<name>: <40 hex> is not the blob
of <path>`: 48 cite `bfeae462a476b69531b16076cfbabf64623de4a2` for
`.planning/suite-runtime/SUITE-MEASURE-PHASE-51.json` and 1 (`ems_verdict`) cites
`c3dd0dbaaa9d61599c9ce73db1384c8880e5d7a3` for `$PH/51-EMS-RECORD.md`. No ImportError,
ModuleNotFoundError, AttributeError, NameError or collection error in the output (count 0).

**Forced failures** (whole packet test file after the renderer change, before the two
authorized lines; final line `2 failed, 38 passed in 159.58s (0:02:39)`):

```text
tests\test_v61_closing_packet.py:314: AssertionError
E             At index 1 diff: 'bfeae462a4' != 'bfeae462a476b69531b16076cfbabf64623de4a2'
FAILED tests/test_v61_closing_packet.py::test_the_suite_figure_judge_is_load_bearing
tests\test_v61_closing_packet.py:451: AssertionError
E                 At index 1 diff: 'c3dd0dbaaa' != 'c3dd0dbaaa9d61599c9ce73db1384c8880e5d7a3'
FAILED tests/test_v61_closing_packet.py::test_the_ems_section_quotes_the_committed_check_verdict
```

Under R51-99 (F1, "Both renderers + both values") only, `:312` became
`blob = packet46.short(packet46.blob_id(measured_json.encode("utf-8")))` and `:450` became
`ident = packet46.short(packet46.blob_id(record))`.

**GREEN** (each one background process, `-p tests.aa4_suite_netblock`):

```text
Task 1 node after the renderer change: 1 passed in 1.79s
Task 2 verify (5 nodes): 5 passed in 16.29s
tests/test_v61_closing_packet.py: 41 passed in 166.90s (0:02:46)
tests/test_v61_closing_gate.py: 38 passed in 16.91s
tests/test_lint_line_length_regression.py + the estimates-file node: 9 passed in 2.62s
tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record: 1 passed in 21.85s
```

Ruff on the two Python files: `All checks passed!`.

**Packet.** `p.PACKET_PATH.read_bytes() == p.render_packet().encode("utf-8")`: `True`; sha256
`d46766034996d356b389a78c02a4e676c5d56d15b476eeff15cc08cb851216ae`; `write_packet()` not run.

**Committed proofs** (`./.venv/Scripts/python.exe -B`), at P0 and after the change:

```text
51-ITEMS-CHECK (default)        P0 PROBLEMS 0      after PROBLEMS 0
51-ITEMS-CHECK --packet-table   P0 PROBLEMS 0      after PROBLEMS 0
51-ITEMS-CHECK --packet         P0 PROBLEMS 0      after PROBLEMS 0
51-20-REHEARSAL                 P0 REHEARSAL OK    after REHEARSAL OK
51-21-REHEARSAL                 P0 REHEARSAL FAIL  after REHEARSAL FAIL (byte-identical output)
51-22-REHEARSAL                 P0 REHEARSAL OK    after REHEARSAL OK
```

51-21-REHEARSAL already failed at P0, before any 51-26 edit. Every test line in it passed. The
failure is its GROWN line: its synthetic section uses ids R51-97 and R51-98, and the real
`### R51-97, header "M19-34 call"` (committed at a7a53eb4dd) now opens a second block. The P0
and post-change outputs are byte-identical:

```text
HEAD test_a_ruling_block_opens_only_at_a_heading_naming_no_second_ruling passed
LOST changed ['R45-05', 'R45-07', 'R48-08', 'R48-11'] lost []
RULED record PERFORMED
RULED test_a_ruling_block_opens_only_at_a_heading_naming_no_second_ruling passed
GROWN rulings +14 own ['### R51-97, header "M19-34 call"', '### R51-97, header "rehearsal one"'] pair unbound coarse 3 loose named split {'selection': 19, 'named': 8, 'unbound': 18} problems []
GROWN test_a_ruling_block_opens_only_at_a_heading_naming_no_second_ruling passed
GROWN test_a_ruling_block_opens_only_at_its_own_heading passed
REHEARSAL FAIL
```

51-22-REHEARSAL already uses R51-997/R51-998, so it is unaffected. 51-26 does not edit the 51-21
script (it is outside the permitted paths).

**Estimate row** (`tests/suite_estimates.json`; `seconds` and `summary_line` only):
`{"path": "tests/test_v61_closing_packet.py", "seconds": 166.90, "summary_line": "41 passed in 166.90s"}`.

## 51-31 -- walk git timeouts re-issued, then a named refusal (R51-106 fixes 1 and 2, R51-110)

P0 `ab00030fca731266d179877f94fdc8ce2335611c`; N0 268. Ruling check, the plan's first command,
run before any edit:

```text
FIX2 SCOPE RULING True [['Walk incl. root check']]
```

**RED** (Task 1; the four new tests appended to `tests/test_demo0_summary.py`, no `src` edit;
`$SP/r51-31-red.txt`). Each failure ends in `subprocess.TimeoutExpired: Command '['git']' timed
out after 30 seconds`, raised by the in-memory fake and escaping the call under test:

```text
FAILED tests/test_demo0_summary.py::test_a_walk_git_read_that_times_out_once_is_reissued
FAILED tests/test_demo0_summary.py::test_a_walk_git_read_that_keeps_timing_out_is_a_named_refusal
FAILED tests/test_demo0_summary.py::test_a_walk_timeout_in_a_build_is_refused_with_exit_six
FAILED tests/test_demo0_summary.py::test_a_root_check_timeout_in_the_walk_is_a_named_refusal
4 failed in 1.23s
```

Escape points, from the tracebacks: the first two through `_read_commit_parents`
(`demo0_summary.py:1179`); the third through `main` (`:2583`) -> `build_summary` (`:2197`) ->
`measure_counters` (`:1386`) -> `_default_walk` -> `walk_milestone_commits` (`:1236`) ->
`_read_commit_parents` (`:1179`); the fourth through `_default_walk` (`:1271`) ->
`repository_root_confirmed` (`stream_git_object_provider.py:224`). In the RED file
`TimeoutExpired` counts 8, and ImportError, ModuleNotFoundError, AttributeError, NameError and
`ERROR collecting` count 0.

**GREEN** (Task 2; `_run_walk_git`, `_walk_root_confirmed` and three constants in section E.1,
three call lines changed, three load-bearing legs appended; the Task 2 verify, eight node ids,
`$SP/r51-31-green.txt`):

```text
8 passed in 1.77s
```

**Pins** (`$SP/r51-31-pins.txt`; sanctioned-reader, Phase 15 discovery, claim-gate, three
crash-matrix, consumption sweep):

```text
7 passed in 37.14s
```

**Lines** (`tests/test_lint_line_length_regression.py` alone, `$SP/r51-31-lines.txt`):

```text
8 passed in 4.52s
```

**Self-test** (`./.venv/Scripts/python.exe -B $PH/51-31-BUILD-CHECK.py.txt --self-test`, exit 0):

```text
SELF-TEST 5 passed
```

### 51-31 Task 3 (orchestrator): same-HEAD build pair and the real walk

P0 `ab00030fca731266d179877f94fdc8ce2335611c`; both builds at P0, nothing committed between them.
Quoted from the saved files with CRLF as LF and each tab (from the shell's `time` output) as one space.

Before-build (precondition, nothing edited), `python -m hayes_verify.demo0_summary --output <SP>/r51-31-build-before.json`:

```text

real 3m27.028s
user 0m0.015s
sys 0m0.000s
EXIT=0
```

After-build (Tasks 1-2 applied, uncommitted), `51-31-BUILD-CHECK.py.txt --build <SP>/r51-31-build-after.json`:

```text
BUILD 0 209.30
EXIT=0
```

`51-31-BUILD-CHECK.py.txt --compare <before> <after>`:

```text
BUILD EQUAL True
COMMITTED SUMMARY e25c85e54d570d48d0c4ed705643b1c3eb866471340845e6be2b2bc9feaee2a3 True
EXIT=0
```

`tests/test_demo0_summary.py::test_the_real_milestone_walk_agrees_with_git_rev_list` (final line):

```text
1 passed in 207.44s (0:03:27)
```

## 51-32 -- the milestone walk is memoized per process (R51-106 fix 4)

P0 `d95113f8254e618d7014ea215394a378dd3a306b`; N0 268.

**RED** (Task 1; `test_a_repeated_walk_in_one_process_reads_git_once` appended to
`tests/test_demo0_summary.py`, no `src` edit; `$SP/r51-32-red.txt`). The second same-argument walk
repeats every git read of the first (3 calls, then 6), so the call-count assertion fails; the
`_WALK_MEMO` patch uses `raising=False`, so no AttributeError stands in for it:

```text
E       AssertionError: assert 6 == 3
1 failed in 0.45s
```

**GREEN** (Task 2; `_WALK_MEMO`, `_copy_walk`, `_walk_memo_key` and the memo in `_default_walk`
after its root check; the ten `tests/test_demo0_summary.py` tests and the two
`tests/test_demo0_summary_mutation_kills.py` tests, with 51-31's seven; `$SP/r51-32-green.txt`):

```text
19 passed in 1.32s
```

The Task 2 verify, the twelve new ids alone (`$SP/r51-32-verify12.txt`):

```text
12 passed in 0.51s
```

Pins, 51-31's seven nodes (sanctioned-reader, Phase 15 discovery, claim-gate, three crash-matrix,
consumption sweep; `$SP/r51-32-pins.txt`):

```text
7 passed in 26.08s
```

`test_the_mutation_ledger_matches_the_registry` and
`test_the_mutation_harness_restores_every_attribute` (`$SP/r51-32-harness-pins.txt`):

```text
2 passed in 0.35s
```

`tests/test_lint_line_length_regression.py` alone (`$SP/r51-32-lines.txt`):

```text
8 passed in 2.61s
```

### 51-32 Task 3 (orchestrator): miss-then-hit builds, the determinism file, the real walk

P0 `d95113f8254e618d7014ea215394a378dd3a306b`; before-build at P0 `BUILD 0 207.75`; nothing committed between the builds.
Quoted from the saved files with CRLF as LF.

`51-31-BUILD-CHECK.py.txt --double <SP>/r51-32-build-after-1.json <SP>/r51-32-build-after-2.json`:

```text
BUILD 1 0 223.34
BUILD 2 0 2.67
EXIT=0
```

`--compare <before> <after-1> <after-2>`:

```text
BUILD EQUAL True
COMMITTED SUMMARY e25c85e54d570d48d0c4ed705643b1c3eb866471340845e6be2b2bc9feaee2a3 True
EXIT=0
```

`tests/test_demo0_terminal_determinism.py` (`-rA --durations=0`; the two S13 call durations, the FAILED lines and the final line):

```text
180.05s call     tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist
180.03s call     tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected
FAILED tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist
FAILED tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected
2 failed, 12 passed in 362.75s (0:06:02)
```

`tests/test_demo0_summary.py::test_the_real_milestone_walk_agrees_with_git_rev_list` (final line):

```text
1 passed in 208.43s (0:03:28)
```

## 51-33 -- killer legs retried on an environmental timeout (R51-106 fix 3, R51-107, R51-108)

P0 `7af153b41d17c658418c22e83477205689e80996`; N0 268.

The ruling check (Task 1, first command, before any edit; exit 0):

```text
FIX3 RULINGS True {'Fix 3 place': [['Harness-wide']], 'Fix 3 key': [['Raw and walk refusal']]}
```

**RED** (Task 1; `test_a_raw_git_timeout_in_a_killer_leg_is_retried` and
`test_a_named_walk_timeout_in_a_killer_leg_is_retried` appended to
`tests/test_demo0_summary_mutation_kills.py`; neither reads a Task 2 name; `$SP/r51-33-red.txt`).
In each, the M19-34 fake's first unmutated leg escapes the generic test at `:947`
(`killer()  # unmutated: passes against the real system`), so no retry happens:

```text
E           subprocess.TimeoutExpired: Command '['git']' timed out after 30 seconds
E           AssertionError: ('authority_record', '/ems/latest_tag', 6, 'Demo0SummaryRefusedError: walk_milestone_commits: WALK_GIT_TIMEOUT: git cat-file commit timed out')
FAILED tests/test_demo0_summary_mutation_kills.py::test_a_raw_git_timeout_in_a_killer_leg_is_retried
FAILED tests/test_demo0_summary_mutation_kills.py::test_a_named_walk_timeout_in_a_killer_leg_is_retried
2 failed in 0.42s
```

**GREEN** (Task 2; `KILLER_LEG_TIMEOUT_ATTEMPTS` (3), `_KillerLegTimeoutPersisted(RuntimeError)`,
`_is_environmental_timeout`, `_run_leg` and six tests appended; the six R51-107 lines read
`_run_leg(killer)`). The eight new ids, `[M19-01]`, `[M19-13]`, `[M19-23]`, `[M19-35]`, the
ledger and restore tests (`$SP/r51-33-green.txt`):

```text
14 passed in 0.92s
```

The Task 2 verify, nine ids (`$SP/r51-33-verify9.txt`):

```text
9 passed in 0.39s
```

`tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record`
(`$SP/r51-33-sweep.txt`):

```text
1 passed in 23.31s
```

`tests/test_lint_line_length_regression.py` (`$SP/r51-33-lines.txt`):

```text
8 passed in 2.57s
```

`--collect-only -q -q tests/test_demo0_summary_mutation_kills.py` (`$SP/r51-33-collect.txt`):

```text
tests/test_demo0_summary_mutation_kills.py: 56
```

Removed-line check (S11, R51-107), run against HEAD before the commit; the plan's post-commit
`HEAD~1 HEAD` form is run after it:

```text
6 ['-        observed = killer()', '-            mutated_observed = killer()', '-        killer()  # passes unmutated', '-            killer()  # ALSO passes under the mutation -- the disclosed, inert finding', '-    killer()  # unmutated: passes against the real system', '-        killer()']
```

Disclosed, not closed (R51-108): a demo0_git_reader timeout surfaces as the IN-05 text
`TimeoutExpired: ` inside another refusal (for example `HAYES_REPOSITORY_UNRESOLVED`); it is neither
a raw TimeoutExpired nor the WALK_GIT_TIMEOUT refusal, so `_run_leg` does not retry it
(`test_a_genuine_killer_failure_is_never_retried` pins this). Under `Harness-wide` such a refusal
could still be read as a kill in an inert mutated leg of M19-19..M19-28, M19-32, M19-33 or M19-34
(T-51-171, accepted).

## 51-34 -- fix set verified (R51-106)

By the orchestrator at P0 `c611490dedb7e14e0553b1f0d1723d369ddd795c`; runs one process at a time, start 2026-11-11 14:17:34, Run A ended 2026-11-11 14:21:34, Run B ended 2026-11-11 14:31:42. The developer's 51-27 keep-awake settings were in place.
Quoted from the saved files with CRLF as LF.

Run A, `tests/test_demo0_summary_mutation_kills.py` alone (`-q -rA --durations=0`), final line:

```text
56 passed in 240.07s (0:04:00)
```

Run A, `call` seconds of M19-19..M19-36 (as listed by `--durations=0`):

```text
216.47s call     tests/test_demo0_summary_mutation_kills.py::test_every_declared_mutant_is_killed_by_its_named_control[M19-19]
2.80s call     tests/test_demo0_summary_mutation_kills.py::test_every_declared_mutant_is_killed_by_its_named_control[M19-20]
2.89s call     tests/test_demo0_summary_mutation_kills.py::test_every_declared_mutant_is_killed_by_its_named_control[M19-21]
3.00s call     tests/test_demo0_summary_mutation_kills.py::test_every_declared_mutant_is_killed_by_its_named_control[M19-22]
0.39s call     tests/test_demo0_summary_mutation_kills.py::test_every_declared_mutant_is_killed_by_its_named_control[M19-23]
2.98s call     tests/test_demo0_summary_mutation_kills.py::test_every_declared_mutant_is_killed_by_its_named_control[M19-24]
0.43s call     tests/test_demo0_summary_mutation_kills.py::test_every_declared_mutant_is_killed_by_its_named_control[M19-25]
3.04s call     tests/test_demo0_summary_mutation_kills.py::test_every_declared_mutant_is_killed_by_its_named_control[M19-26]
0.09s call     tests/test_demo0_summary_mutation_kills.py::test_every_declared_mutant_is_killed_by_its_named_control[M19-27]
0.03s call     tests/test_demo0_summary_mutation_kills.py::test_every_declared_mutant_is_killed_by_its_named_control[M19-28]
0.30s call     tests/test_demo0_summary_mutation_kills.py::test_every_declared_mutant_is_killed_by_its_named_control[M19-29]
0.46s call     tests/test_demo0_summary_mutation_kills.py::test_every_declared_mutant_is_killed_by_its_named_control[M19-30]
0.40s call     tests/test_demo0_summary_mutation_kills.py::test_every_declared_mutant_is_killed_by_its_named_control[M19-31]
0.36s call     tests/test_demo0_summary_mutation_kills.py::test_every_declared_mutant_is_killed_by_its_named_control[M19-32]
3.05s call     tests/test_demo0_summary_mutation_kills.py::test_every_declared_mutant_is_killed_by_its_named_control[M19-33]
2.78s call     tests/test_demo0_summary_mutation_kills.py::test_every_declared_mutant_is_killed_by_its_named_control[M19-34]
0.03s call     tests/test_demo0_summary_mutation_kills.py::test_every_declared_mutant_is_killed_by_its_named_control[M19-36]
```

Run B, `tests/test_demo0_summary.py tests/test_demo0_terminal_refusals.py tests/test_demo0_terminal_determinism.py tests/test_demo0_terminal_gate_no_ruling.py`, FAILED lines, the two S13 calls and the final line:

```text
FAILED tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value
FAILED tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected
FAILED tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist
FAILED tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected
180.03s call     tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist
180.03s call     tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected
4 failed, 215 passed in 606.71s (0:10:06)
```

Run C, `--collect-only` over the whole tree, final line:

```text
8924 tests collected in 8.49s
```

`51-TARGETED-CHECK.py.txt --self-test` (exit 0):

```text
ok clean: (0, 0, 0, 0)
ok one unexpected: (1, 0, 0, 1)
ok one error: (0, 1, 0, 1)
ok cut off: (0, 0, 1, 1)
ok all known: (0, 0, 2, 0)
ok known plus unexpected: (1, 0, 1, 1)
ok empty output: (0, 0, 0, 1)
ok thirteen expected ids loaded: 13
ok all thirteen known: (0, 13, 0)
SELF-TEST 9/9
```

`51-TARGETED-CHECK.py.txt <Run A>` (exit 0):

```text
UNEXPECTED []
ERRORS []
KNOWN FAILED 0
SUMMARY 56 passed in 240.07s (0:04:00)
PROBLEMS 0
```

`51-TARGETED-CHECK.py.txt <Run B>` (exit 0):

```text
UNEXPECTED []
ERRORS []
KNOWN FAILED 4
SUMMARY 4 failed, 215 passed in 606.71s (0:10:06)
PROBLEMS 0
```

**Fix-set collected:** 8924

## 51-28 -- post-F rehearsal in clones

Run by the orchestrator (51-28 Task 2, performed under 51-35 Task 2; R51-112 "and re-run", R51-113)
with the driver fixed at `92dde0e14348f9bd33e658ac30f9942cdc444a35`, `<CLONES>` =
`<SP>/r51-28-clones-2`, `--base` P0, `<PASS1>` the old session's `pass-1` (seven files listed and
present). Driver output saved to `<SP>/r51-28-rehearsal-2.txt`, quoted below with CRLF as LF.

**51-28 rehearsal HEAD:** 92dde0e14348f9bd33e658ac30f9942cdc444a35

**51-28 G2 clears after commit:** yes

Driver self-test at P0: `SELF-TEST 50/50`.

```
HEAD 92dde0e14348f9bd33e658ac30f9942cdc444a35 base 92dde0e14348f9bd33e658ac30f9942cdc444a35 N0 268
== LEG EQUAL ==
clone HEAD 92dde0e14348f9bd33e658ac30f9942cdc444a35 core.autocrlf false
REPO_ROOT C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206\89b91c3a-9704-452e-9b37-a327af620484\scratchpad\r51-28-clones-2\EQUAL gate C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206\89b91c3a-9704-452e-9b37-a327af620484\scratchpad\r51-28-clones-2\EQUAL
hayes_verify.__file__ C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py
F' 78f776601563f03a16ed90bd074255bed16811c3
RECORD 2 99388bc1d0c215737900fc120f2a1da3ac987c15
SUBSTITUTIONS 2
union-check: whole 8895 runs [46, 1506, 1190, 1497, 1305, 3351] failed 13
union-check: PROBLEMS 0
union-check exit 0
measure-record: RECORD pass 1 collected 8895
measure-record: CEILING shard-1
measure-record exit 1
PRE-COMMIT final: 1 failed, 78 passed in 157.66s (0:02:37)
PRE-COMMIT output: C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206\89b91c3a-9704-452e-9b37-a327af620484\scratchpad\r51-28-clones-2\r51-28-EQUAL-pre-commit.txt
PRE-COMMIT FAILED tests/test_v61_closing_packet.py::test_the_selfkey_outcome_also_needs_the_round_two_plants
CLONE LIMITATION PRE-COMMIT tests/test_v61_closing_packet.py::test_the_selfkey_outcome_also_needs_the_round_two_plants
RECORDS COMMIT b24b1aa613e05c8c3a81ea3e6f474c2c90c72d14
POST-COMMIT final: 1 failed, 78 passed in 164.17s (0:02:44)
POST-COMMIT output: C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206\89b91c3a-9704-452e-9b37-a327af620484\scratchpad\r51-28-clones-2\r51-28-EQUAL-post-commit.txt
POST-COMMIT FAILED tests/test_v61_closing_packet.py::test_the_selfkey_outcome_also_needs_the_round_two_plants
CLONE LIMITATION POST-COMMIT tests/test_v61_closing_packet.py::test_the_selfkey_outcome_also_needs_the_round_two_plants
freeze_commit() == F' True (78f776601563f03a16ed90bd074255bed16811c3)
committed_ruling_problems() []
packet equals render True
F'..HEAD paths ['.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-EMS-RECORD.md', '.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-REVIEW-PACKET.md', '.planning/suite-runtime/SUITE-MEASURE-PHASE-51.json']
R' f4320a1f023206f7fb6ef956d026cbad5508c548
R' chain ruling_commit_problems []
R' chain shas ['78f776601563f03a16ed90bd074255bed16811c3', '99388bc1d0c215737900fc120f2a1da3ac987c15', 'b24b1aa613e05c8c3a81ea3e6f474c2c90c72d14', 'f4320a1f023206f7fb6ef956d026cbad5508c548']
R' committed_ruling_problems() []
R' rehearsal_problems count 25
RULED final: ================== 2 failed, 77 passed in 162.58s (0:02:42) ===================
RULED output: C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206\89b91c3a-9704-452e-9b37-a327af620484\scratchpad\r51-28-clones-2\r51-28-EQUAL-ruled.txt
RULED FAILED tests/test_v61_closing_packet.py::test_the_selfkey_outcome_also_needs_the_round_two_plants
RULED FAILED tests/test_v61_closing_gate.py::test_the_record_at_head_carries_no_mark_of_a_rehearsal
CLONE LIMITATION RULED tests/test_v61_closing_packet.py::test_the_selfkey_outcome_also_needs_the_round_two_plants
UNEXPLAINED 0
== LEG MISMATCH ==
clone HEAD 92dde0e14348f9bd33e658ac30f9942cdc444a35 core.autocrlf false
REPO_ROOT C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206\89b91c3a-9704-452e-9b37-a327af620484\scratchpad\r51-28-clones-2\MISMATCH gate C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206\89b91c3a-9704-452e-9b37-a327af620484\scratchpad\r51-28-clones-2\MISMATCH
hayes_verify.__file__ C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py
F' a5b574a7de721e2223e94520dda77f1d47cb8660
RECORD 2 e07b057fb5c62bedae727bef985f071b92f96f3d
MISMATCH record written from HEAD:.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-SUITE-MISMATCH-PASS-1.md, F line names a5b574a7de721e2223e94520dda77f1d47cb8660
PRE-COMMIT final: 2 failed, 77 passed in 158.11s (0:02:38)
PRE-COMMIT output: C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206\89b91c3a-9704-452e-9b37-a327af620484\scratchpad\r51-28-clones-2\r51-28-MISMATCH-pre-commit.txt
PRE-COMMIT FAILED tests/test_v61_closing_packet.py::test_the_committed_packet_passes_every_sweep
PRE-COMMIT FAILED tests/test_v61_closing_packet.py::test_the_selfkey_outcome_also_needs_the_round_two_plants
CLONE LIMITATION PRE-COMMIT tests/test_v61_closing_packet.py::test_the_selfkey_outcome_also_needs_the_round_two_plants
RECORDS COMMIT 47eaac1321c40345b9a3fea8345885d4a6343beb
POST-COMMIT final: 1 failed, 78 passed in 164.14s (0:02:44)
POST-COMMIT output: C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206\89b91c3a-9704-452e-9b37-a327af620484\scratchpad\r51-28-clones-2\r51-28-MISMATCH-post-commit.txt
POST-COMMIT FAILED tests/test_v61_closing_packet.py::test_the_selfkey_outcome_also_needs_the_round_two_plants
CLONE LIMITATION POST-COMMIT tests/test_v61_closing_packet.py::test_the_selfkey_outcome_also_needs_the_round_two_plants
freeze_commit() == F' True (a5b574a7de721e2223e94520dda77f1d47cb8660)
committed_ruling_problems() []
packet equals render True
F'..HEAD paths ['.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-EMS-RECORD.md', '.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-REVIEW-PACKET.md', '.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-SUITE-MISMATCH.md']
R' 24c833375e5dd37435c6c3996a344480d6aa3c21
R' chain ruling_commit_problems []
R' chain shas ['a5b574a7de721e2223e94520dda77f1d47cb8660', 'e07b057fb5c62bedae727bef985f071b92f96f3d', '47eaac1321c40345b9a3fea8345885d4a6343beb', '24c833375e5dd37435c6c3996a344480d6aa3c21']
R' committed_ruling_problems() []
R' rehearsal_problems count 25
RULED final: ================== 2 failed, 77 passed in 163.85s (0:02:43) ===================
RULED output: C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206\89b91c3a-9704-452e-9b37-a327af620484\scratchpad\r51-28-clones-2\r51-28-MISMATCH-ruled.txt
RULED FAILED tests/test_v61_closing_packet.py::test_the_selfkey_outcome_also_needs_the_round_two_plants
RULED FAILED tests/test_v61_closing_gate.py::test_the_record_at_head_carries_no_mark_of_a_rehearsal
CLONE LIMITATION RULED tests/test_v61_closing_packet.py::test_the_selfkey_outcome_also_needs_the_round_two_plants
UNEXPLAINED 0
G2 PRE-COMMIT 2 failed, 77 passed in 158.11s (0:02:38) ['tests/test_v61_closing_packet.py::test_the_committed_packet_passes_every_sweep', 'tests/test_v61_closing_packet.py::test_the_selfkey_outcome_also_needs_the_round_two_plants']
G2 CLEARS AFTER COMMIT yes
REHEARSAL OK
EXIT=0
```

Prediction versus measured:

- Every 51-35 re-run prediction held: clone HEAD P0 and `core.autocrlf false` in both legs;
  `hayes_verify.__file__` this worktree's file in both legs; EQUAL `SUBSTITUTIONS 2`, union-check
  `failed 13` and `PROBLEMS 0`, measure-record `RECORD pass 1 collected 8895`, `CEILING shard-1`,
  exit 1; EQUAL PRE-COMMIT and POST-COMMIT `1 failed, 78 passed`; MISMATCH PRE-COMMIT
  `2 failed, 77 passed`, POST-COMMIT `1 failed, 78 passed`; RULED `2 failed, 77 passed` in both
  legs with `UNEXPLAINED 0`; six clone-limitation lines, each the selfkey test; G2 `yes`;
  `REHEARSAL OK`, exit 0.
- 51-28's own predictions do not hold as written and are superseded by R51-113, recorded, not
  adjusted: EQUAL `79 passed` before and after the records commit measured `1 failed, 78 passed`
  each; MISMATCH before the commit predicted `1 failed, 78 passed` measured `2 failed, 77 passed`;
  after the commit predicted `79 passed` measured `1 failed, 78 passed`. In every run the one
  failure beyond the prediction is
  `tests/test_v61_closing_packet.py::test_the_selfkey_outcome_also_needs_the_round_two_plants`,
  the named clone limitation (the clone imports this worktree's `src`).
- Under R51-113, 51-28's truths :16-17, :18 and :19, its acceptance line :236 and its threat row
  T-51-114 are read, for this rehearsal only, as "0 failed apart from the named clone
  limitation"; 51-28-PLAN.md is not edited. At the real F the selfkey test runs in this worktree
  and must pass, and 51-10's R51-103 exception reads the newest G2 line above.
- R': the failing tests are the rehearsal-mark test (explained) and the named limitation, as the
  51-35 prediction states; 51-28 predicted the mark test only.

**First run (R51-112), not counted:** the first run of this task used driver `b94182cbb8`, with
outputs in `<RUN1>` (`<SP>/r51-28-clones` and `<SP>/r51-28-rehearsal.txt`), and printed
`REHEARSAL FAIL` (exit 1) and `G2 CLEARS AFTER COMMIT no`; its MISMATCH pre-commit read
`2 failed, 77 passed` and post-commit `1 failed, 78 passed` (selfkey only). The two R51-112 causes:
the selfkey import-root failure (the clone imports this worktree's `src`), counted against the
verdict; and the `-vv` full diff wrapping each rehearsal-mark item across lines, so the
rehearsal-mark test was reported unexplained. The fix is 51-35 Task 1's commit
`92dde0e14348f9bd33e658ac30f9942cdc444a35`; the route is R51-113 ("Named clone limitation").

## 51-36 -- CR5129-W1, I1, I2: memo key reach, tuple copy, timeout prefix (R51-122, R51-124, R51-125)

P0 `ca8f0dc202b2b01758c0a1576b1369d49eb13ebb`, N0 268. RED run of the five new node ids against
the code at P0 (`<SP>/r51-36-red.txt`), final line:

    5 failed in 0.59s

Each failing assertion line (no ImportError, AttributeError, NameError, TypeError or collection
error in the output):

- `test_a_rebound_walk_path_constant_or_git_env_is_never_served_a_memoized_walk`, at the first
  rebinding: `assert len(fake.calls) > before, f"{name} rebound was served the memoized walk"`
  -> `AssertionError: _require_walk_sha rebound was served the memoized walk`, `assert 3 > 3`.
- `test_walk_memo_key_reach_is_load_bearing`, in its armed half:
  `assert len(armed.calls) > primed_calls, "the widened key served the stale walk"`
  -> `assert 3 > 3`.
- `test_a_list_returning_walk_is_never_shared_through_the_memo`, at the tuple equality:
  `assert served == {"commits": (_WALK_SHA_A,), "merge_commits": (), "boundary_commits": ()}`
  -> `{'commits': ['aaaa...']} != {'commits': ('aaaa...',)}`.
- `test_walk_memo_tuple_copy_is_load_bearing`, in its armed half:
  `assert _memo_walk(tmp_path)["commits"] == (_WALK_SHA_A,)`
  -> `assert ['aaaa...', 'leaked'] == ('aaaa...',)`.
- `test_an_assertion_quoting_the_walk_timeout_token_is_not_environmental`, at its first
  assertion: `assert _is_environmental_timeout(quoting) is False` -> `assert True is False`.

Collected after Task 1: 122 (`tests/test_demo0_summary.py` 65, `tests/test_demo0_summary_mutation_kills.py` 57).

After the Task 2 fix (uncommitted, HEAD still P0), final lines:

- GREEN, `-k "memo or walk or leg or timeout or environmental or killer"` over both files
  (`<SP>/r51-36-green.txt`): `34 passed, 88 deselected in 214.61s (0:03:34)`
- 51-31's seven pins (`<SP>/r51-36-pins.txt`): `7 passed in 25.12s`
- `test_the_expected_ids_add_exactly_the_two_demo0_provenance_ids` (`<SP>/r51-36-shardtool.txt`):
  `1 passed in 0.24s`
- `tests/test_lint_line_length_regression.py` (`<SP>/r51-36-lines.txt`): `8 passed in 2.46s`
- Task 2 verify, eight node ids: `8 passed in 0.40s`
- `KEY [] 18 True True`; ruff on the three Python files: `All checks passed!`

Task 3 (orchestrator, HEAD still P0 ca8f0dc202, one test process at a time, each run in the background):

- Mutation-kill file alone (`r51-36-mutation-kills.txt`): `57 passed in 346.66s (0:05:46)`; PASSED
  `test_every_declared_mutant_is_killed_by_its_named_control[...]` ids: 36; M19-34 `call` 3.93 s.
- Determinism file (`r51-36-determinism.txt`): `2 failed, 12 passed in 364.29s (0:06:04)`; FAILED exactly
  `test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist` and
  `test_a_non_volatile_or_sibling_difference_between_builds_is_detected`, each `call` 180.02 s (S13).
- `tests/test_demo0_summary.py` alone (`r51-36-summary-file.txt`): `2 failed, 63 passed in 326.41s (0:05:26)`;
  FAILED exactly `test_every_provenance_entry_resolves_to_the_emitted_value` and
  `test_a_stale_provenance_value_is_detected` (the two DEMO0_PROVENANCE_IDS).
- Collect-only over both files: `122 tests collected`.

## 51-37 -- CR5129-W2, I4, I5: rehearsal driver and build check (R51-123, R51-119, R51-127)

P0 `eb30ea93426e45426fe4d94c93216126c9143087`, N0 268 (measured at dispatch).

Task 1, `51-28-REHEARSAL.py.txt` (R51-123 `Measure at start`, R51-119 prefix shape). Old
self-test (`<SP>/r51-37-old-selftest.txt`): `SELF-TEST 50/50`.

RED, cases (a), (f), (g) and (h) added in `_cr5129_cases` with the implementation unchanged
(`<SP>/r51-37-red-driver.txt`), final line `SELF-TEST 51/54`, no Traceback; `case FAIL` exactly:

- `no N0 literal in the driver`
- `date mark behind a foreign prefix unexplained`
- `window mark with an empty item unexplained`

GREEN, after the fix (`<SP>/r51-37-new-driver.txt`): `SELF-TEST 59/59`; kept cases `KEPT 50 []`.

Task 2, `51-31-BUILD-CHECK.py.txt` (R51-127 `Independent builds + env`, R51-131 totals). Old
self-test (`<SP>/r51-37-old-build-selftest.txt`): `SELF-TEST 5 passed`.

RED, cases r1-r3 added with the implementation unchanged (`<SP>/r51-37-red-build.txt`), final
line `SELF-TEST 5 passed, 3 failed`, no Traceback, no `except NameError`; `FAILED:` exactly:

- `committed_summary runs git with no GIT_ variable`
- `--independent is a registered mode`
- `--double first prints the memo-hit label`

GREEN, after the fix (`<SP>/r51-37-new-build.txt`): `SELF-TEST 14 passed`; kept cases
`KEPT 5 []`. The inside-repository refusal (`--independent generated/x1.json <SP>/x2.json`, no
build started) printed `BUILD CHECK REFUSED: output path is inside this repository: ...` and
exited 2; `generated/x1.json` does not exist.

Task 3 (orchestrator, HEAD still P0 eb30ea9342, no other venv python), first real builds under 51-36's
widened key and tuple copy:

- `--independent` (`r51-37-independent.txt`, outputs `r51-37-indep-1.json`, `r51-37-indep-2.json` in the
  orchestrator scratchpad), exit 0:
  - `CHILD 1 EXIT 0 BUILD 0 301.03`
  - `CHILD 2 EXIT 0 BUILD 0 305.25`
  - `INDEPENDENT EQUAL True`
- Each child took about 301-305 s, above the 210-225 s the plan predicted from 51-32; recorded, not a stop.
- `--compare` of the two outputs (`r51-37-compare.txt`), exit 0:
  - `BUILD EQUAL True`
  - `COMMITTED SUMMARY e25c85e54d570d48d0c4ed705643b1c3eb866471340845e6be2b2bc9feaee2a3 True`
- Orchestrator re-run of both self-tests before the build: driver `SELF-TEST 59/59`, build check
  `SELF-TEST 14 passed`.

## 51-38 -- what the 51-28 rehearsal did not prove (CR5129-I3, R51-126)

P0 `1de8ff5921f1f3d34a7e224bd85d9ca7c03987fc`, N0 268 (measured at dispatch). Finding CR5129-I3
(`51-29-REVIEW.md`), disposition R51-118 (Fix before F) and route R51-126 (`Record and make 51-10
name it`). This section records the two points the 51-28 rehearsal left unproven.

1. The shard-1 input was substituted. In the copy of pass-1's shard-1 output that the driver feeds
   the EQUAL leg, the M19-34 line was changed from FAILED to PASSED (`51-28-REHEARSAL.py.txt`,
   `SUBSTITUTIONS` and `substitute_shard_1`, at `:102` and `:212` of the driver at P0). So the EQUAL
   leg was never rehearsed against real pass-2 bytes. This cannot be removed before F, because no
   pass-2 bytes exist until the governed suite runs at F; that is the premise of R51-126's question.
2. The selfkey test was excused. The test
   `tests/test_v61_closing_packet.py::test_the_selfkey_outcome_also_needs_the_round_two_plants`
   was excused as the named clone limitation (R51-113) in the PRE-COMMIT, POST-COMMIT and RULED runs
   of the 51-35 re-run (driver committed at 92dde0e143; `is_clone_limitation` and `limitation_ids`).
   In the original 51-28 run (driver committed at b94182cbb8, before R51-113) it failed in every run
   and was counted against the verdict, as R51-112's measured report records ("pre-commit,
   post-commit, ruled; both legs", 51-RULINGS-EXECUTE.md § R51-112); this ledger records only the
   MISMATCH pre-commit and post-commit results of that run (51-RED-OBSERVATIONS.md :3747-3752). So
   no rehearsal has shown the selfkey test passing after a records commit. In this worktree the
   test imports `hayes_verify` in-repo and runs normally; only a clone imports this worktree's
   `src`.
3. What follows from it. 51-10 line 129, as amended by 51-38 Task 1, makes 51-10's post-commit step
   run the selfkey test alone, by that id, after the records commit and report its result by that
   id; a failure there is a stop shown to the developer, never patched.

R51-113 stands, and the driver's clone route is unchanged (R51-126). Nothing in the driver, `src`
or `tests` changes under this record.

## 51-42 -- CR5129R2-I3, I4: driver porcelain lines and ITEM_IDS membership (R51-146, R51-137, R51-150)

P0 `88f79ce26ff25e46cac40969cc6bd95b1373ae81`, N0 268 (measured at dispatch). Findings CR5129R2-I3
and CR5129R2-I4 (`51-29-REVIEW-R2.md`), dispositions R51-136 and R51-137 (Fix before F), route
R51-146 (`Lines + wider regex`); the I4 fix is membership in the real `ITEM_IDS` (head of the
CR5129R2 routes). Self-test cases within R51-150. Each output is the driver's `--self-test` run
with `./.venv/Scripts/python.exe -B`, saved in the executor scratchpad (`r51-42-*.txt`).

Self-test final lines:

- old driver (P0, 51-37's driver): `SELF-TEST 59/59`
- Task 1 RED (`r51-42-red-1.txt`): `SELF-TEST 59/61`, no Traceback
- Task 1 GREEN (`r51-42-green-1.txt`): `SELF-TEST 66/66`
- Task 2 RED (`r51-42-red-2.txt`): `SELF-TEST 66/69`, no Traceback
- Task 2 GREEN (`r51-42-green-2.txt`): `SELF-TEST 72/72`

The five RED `case FAIL` names, each failing on its own False result:

- Task 1: `swapped untracked path refused at an equal count` (main run in memory with stubs; both
  counts were 1, so no `FAIL PORCELAIN:` line was printed)
- Task 1: `N0 literal pattern catches annotated and spaceless forms` (`N0_LITERAL_RE` absent)
- Task 2: `date mark behind an id-shaped non-member unexplained` (the shape rule explained it)
- Task 2: `root probe returns ITEM_IDS with the templates` (`list(g.ITEM_IDS)` not in PROBE_CODE)
- Task 2: `templates without item ids refused` (classify accepted three templates)

Kept cases:

- `KEPT 59 []` (old output against `r51-42-green-1.txt`, and again against `r51-42-green-2.txt`)
- `KEPT 66 []` (`r51-42-green-1.txt` against `r51-42-green-2.txt`)

Real root probe in this worktree, no clones (read-only): `PROBE CONSTS 4 25 SELFKEY True`.

New disarm cases, each set in memory and restored in `finally`: `porcelain lines rule disarmed lets
a swap through`, `member rule disarmed explains an id-shaped non-member` and `ids rule disarmed
reads three templates as shape-only`. No argument was added (`add_argument(` count 4), and the clone
route is unchanged (R51-113). The `clones\b` line count of the driver is one higher than at P0: the
one added line is the self-test argv `--clones` that the plan's r1 case names; no existing line
naming the clones changed.

## 51-43 -- CR5129R2-I5, I6: build check distinct paths, missing output, import root (R51-138, R51-139, R51-150)

Self-test final lines of `51-31-BUILD-CHECK.py.txt`:

- old script (P0, 51-37's script): `SELF-TEST 14 passed`
- Task 1 RED (`r51-43-red-1.txt`): `SELF-TEST 14 passed, 3 failed`, no Traceback
- Task 1 GREEN (`r51-43-green-1.txt`): `SELF-TEST 19 passed`
- Task 2 RED (`r51-43-red-2.txt`): `SELF-TEST 19 passed, 2 failed`, no Traceback
- Task 2 GREEN (`r51-43-green-2.txt`): `SELF-TEST 23 passed`

The five RED `FAILED:` labels, each failing on its own False result:

- Task 1: `independent refuses duplicate output paths before any child starts` (two recorded
  children ran and the result was 0)
- Task 1: `compare refuses duplicate input paths` (the file was compared with itself; git was a
  recorder in memory)
- Task 1: `independent refuses a child that exits 0 without writing its output` (the result was
  the FileNotFoundError from reading the missing output)
- Task 2: `a foreign hayes_verify import root is refused before building` (the stub build ran)
- Task 2: `build_once prints the import root first` (nothing was printed)

Kept cases:

- `KEPT 14 []` (old output against `r51-43-green-1.txt`, and again against `r51-43-green-2.txt`)
- `KEPT 19 []` (`r51-43-green-1.txt` against `r51-43-green-2.txt`)

Command-line refusal, `--independent` with the same scratchpad path twice (exit 2, no child
started, the path was never written):

    BUILD CHECK REFUSED: paths are not distinct: ['<SP>\\r51-43-x.json']

New disarm cases, each set through `globals()` in memory and restored in `finally`: `distinct rule
disarmed lets a duplicate through`, `missing-output rule disarmed lets FileNotFoundError through`
and `import-root rule disarmed lets a foreign root build`. `this repository's demo0_summary import
root accepted` runs `import_root_problem` on the real module of this venv. No real build or real
git call was run; `--double`'s code, `--build`'s `BUILD` line and `COMMITTED_SUMMARY_SHA256` are
unchanged.

## 51-45 -- CR5129R3-I1, I2: build check existing outputs, import root in every mode (R51-163, R51-164, R51-170)

Fixture ruling applied: R51-171 `Adapt the fixtures` (Q-R3-1). In the 51-37 block the differing
run's argument `outside` became the fresh paths `c.json` and `d.json`; in the 51-43 block the
disarm leg's `[dup, dup]` became `[fresh, fresh]`, with `fresh = str(Path(scratch) / "g.json")`
added before the `real_distinct` line. No existing label, assertion or expected outcome changed.

Self-test final lines of `51-31-BUILD-CHECK.py.txt`:

- old script (P0 f90482c592, 51-43's script): `SELF-TEST 23 passed`
- fixtures adapted (`r51-45-fixtures.txt`): `SELF-TEST 23 passed`
- Task 1 RED (`r51-45-red-1.txt`): `SELF-TEST 23 passed, 2 failed`, no Traceback
- Task 1 GREEN (`r51-45-green-1.txt`): `SELF-TEST 26 passed`
- Task 2 RED (`r51-45-red-2.txt`): `SELF-TEST 26 passed, 3 failed`, no Traceback
- Task 2 GREEN (`r51-45-green-2.txt`): `SELF-TEST 31 passed`

The five RED `FAILED:` labels, each failing on its own False result:

- Task 1: `independent refuses an existing second output path before any child starts, deleting
  nothing` (both recorded children ran, the stale second file was read and the result was 0)
- Task 1: `independent refuses an existing first output path before any child starts, deleting
  nothing` (child 1 overwrote the stale first file and the result was 0)
- Task 2: `main refuses a foreign import root before dispatching any mode` (main dispatched the
  in-memory probe mode and returned 0)
- Task 2: `compare under a foreign import root is refused before reading` (`--compare` read both
  files and printed `BUILD EQUAL False`; git was a recorder in memory)
- Task 2: `independent prints each child's IMPORT ROOT line before its EXIT line` (the two
  `CHILD <n> IMPORT ROOT` lines were absent)

Kept cases:

- `KEPT 23 []` (old output against `r51-45-green-1.txt`, and again against `r51-45-green-2.txt`)
- `KEPT 26 []` (`r51-45-green-1.txt` against `r51-45-green-2.txt`)

Command-line refusal, `--independent` with a fresh first path and an existing second path (exit 2,
no child started, the fresh path was never written, the existing file's sha256 unchanged):

    BUILD CHECK REFUSED: output path already exists: <SP>\r51-45-stale.json

New disarm cases, each set through `globals()` in memory and restored in `finally`:
`existing-output rule disarmed lets a stale file stand in for a silent child` and `main
import-root rule disarmed dispatches under a foreign root`. `main dispatches under this
repository's import root` runs the in-memory probe mode under this venv's real module. The probe
key `--r51-45-probe` is added to `MODES` in memory and removed in `finally`. Under a foreign root
`main` refuses before `build_once`, so `--build` and the `--independent` children print no
`IMPORT ROOT` line, and the refusal text names the path. No real build or real git call was run;
`--double`'s code, `build_once`, `--build`'s `BUILD` line, the `CHILD <n> EXIT` line and
`COMMITTED_SUMMARY_SHA256` are unchanged.

## 51-46 -- CR5129R3-I3, I4: driver all-files porcelain and content digests, widened N0 pattern (R51-165, R51-166, R51-170)

Fixture ruling applied: R51-171 `Adapt the fixtures` (Q-R3-1). In 51-42's `run_main` the names
tuple `("refusal", "git", "run_leg")` gained `"all_files_snapshot"`, and one line
`globals()["all_files_snapshot"] = lambda: ((), {})` was added in its `try` beside the other
stubs; the existing `globals().update(saved)` restores it. No existing case name, assertion or
expected outcome changed.

Self-test final lines of `51-28-REHEARSAL.py.txt`:

- old driver (P0 3351013561, driver last changed by 8d8c7e9992, `r51-46-old-selftest.txt`):
  `SELF-TEST 72/72`
- Task 1 RED (`r51-46-red-1.txt`): `SELF-TEST 72/77`, no Traceback
- Task 1 GREEN (`r51-46-green-1.txt`): `SELF-TEST 84/84`
- Task 2 RED (`r51-46-red-2.txt`): `SELF-TEST 84/86`, no Traceback
- Task 2 GREEN (`r51-46-green-2.txt`): `SELF-TEST 87/87`

The seven RED `case FAIL` names, each failing on its own False result:

- Task 1: `a new file inside a collapsed untracked folder refused` (main never took an all-files
  snapshot, so no `FAIL PORCELAIN:` line)
- Task 1: `a content change to an already-listed path refused` (same reason)
- Task 1: `all-files entries parsed from -z output, spaced and non-ASCII names kept unquoted`
  (`porcelain_z_entries` absent)
- Task 1: `all-files snapshot runs status -z --untracked-files=all at start and at every check`
  (0 calls, not 4)
- Task 1: `content digests compared per path, naming changed, added and removed paths`
  (`digest_problem` absent)
- Task 2: `widened N0 pattern matches an indented lowercase n0 literal and not the real binding`
  (the old pattern `(?m)^N0\b.*=\s*\d+` missed the indented lowercase line)
- Task 2: `an in-memory n0 = 268 mutant of the driver source is caught` (the binding count was
  already 1; the old pattern missed the mutant)

`grep -c 'n0 = len(start)'` on the driver printed `1` after the Task 2 RED edit and `1` after
GREEN.

Kept cases:

- `KEPT 72 []` (old output against `r51-46-green-1.txt`, and again against `r51-46-green-2.txt`)
- `KEPT 84 []` (`r51-46-green-1.txt` against `r51-46-green-2.txt`)

Real all-files snapshot of this worktree (read only, `p51-46-all-files.py`, driver uncommitted):

    ALL FILES 293 293 0.4
    NORMAL 269
    QUOTED OK True

Predicted `ALL FILES 293 291`. The entry count matches; 293 files were hashed, not 291. Every
listed path is a file: the two paths G9 counted as not files are the two names text porcelain
C-quotes (`DEMO-0 Current Authority and Supported-Control Reconciliation Specification.md` and
`LLM Prompt <U+2014> Execute EMS-Hayes DEMO-0 from hayes-verify.md`). Read from `-z` output they
resolve to the real files, which `QUOTED OK True` confirms. The call did not raise.

Pattern check on the committed source:

    PATTERN True None

New disarm cases, each set in memory and restored in `finally`: `all-files lines rule disarmed
lets a new file in a collapsed folder through`, `content digest rule disarmed lets a content
change through`, and `the old N0 pattern misses the indented mutant (disarm leg)`. No parser
argument, clone route or probe mode changed. The `HEAD ... N0 ... (measured at start)` print and
the two `print(f"PORCELAIN ` lines are unchanged, and no print was added.

## 51-40 -- 51-28 rehearsal re-run 2 in clones (R51-114..R51-121)

Run by the orchestrator (51-40 Task 2; R51-114..R51-121, R51-123, R51-113) with the driver fixed at
`59e1c67ca55453c97e608095c2daa1a60dde118e` (unchanged to P0, `git diff --quiet` EXIT=0), `<CLONES>` =
`<SP>/r51-28-clones-3` (absent before the run), `--base` P0, `<PASS1>` the old session's `pass-1`
(present). Before the run: 51-39 SUMMARY committed at `713a3045e78e8dd9e41adc0112e1efa57351ad9f`;
newest round `51-29-REVIEW-R6.md` reads `critical: 0` (one `critical:` line); `UNRULED []` over 42
ids; no open `Fix before F`; porcelain 268; no venv Python process running. Driver output saved to
`<SP>/r51-28-rehearsal-3.txt`, quoted below with CRLF as LF.

**51-28 rehearsal HEAD (re-run 2):** 5e16004379a525b1f13d2a97023b55205b68df65

**51-28 G2 clears after commit:** yes

Driver self-test at P0: `SELF-TEST 87/87`.

```
HEAD 5e16004379a525b1f13d2a97023b55205b68df65 base 5e16004379a525b1f13d2a97023b55205b68df65 N0 268 (measured at start)
== LEG EQUAL ==
clone HEAD 5e16004379a525b1f13d2a97023b55205b68df65 core.autocrlf false
REPO_ROOT C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206\da116460-eb6d-4d13-9716-ffd91aea5d61\scratchpad\r51-28-clones-3\EQUAL gate C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206\da116460-eb6d-4d13-9716-ffd91aea5d61\scratchpad\r51-28-clones-3\EQUAL
hayes_verify.__file__ C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py
F' 612efa53bbfca023c95b36021ca9a304bdfb8837
RECORD 2 5a1ac2f4a1ea9d696f2d5dd339349b052c902819
SUBSTITUTIONS 2
union-check: whole 8895 runs [46, 1506, 1190, 1497, 1305, 3351] failed 13
union-check: PROBLEMS 0
union-check exit 0
measure-record: RECORD pass 1 collected 8895
measure-record: CEILING shard-1
measure-record exit 1
PRE-COMMIT final: 1 failed, 78 passed in 192.87s (0:03:12)
PRE-COMMIT output: C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206\da116460-eb6d-4d13-9716-ffd91aea5d61\scratchpad\r51-28-clones-3\r51-28-EQUAL-pre-commit.txt
PRE-COMMIT FAILED tests/test_v61_closing_packet.py::test_the_selfkey_outcome_also_needs_the_round_two_plants
CLONE LIMITATION PRE-COMMIT tests/test_v61_closing_packet.py::test_the_selfkey_outcome_also_needs_the_round_two_plants
RECORDS COMMIT 3b93eae01d5d7b2b534f623f9467e8638dc95d29
POST-COMMIT final: 1 failed, 78 passed in 220.67s (0:03:40)
POST-COMMIT output: C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206\da116460-eb6d-4d13-9716-ffd91aea5d61\scratchpad\r51-28-clones-3\r51-28-EQUAL-post-commit.txt
POST-COMMIT FAILED tests/test_v61_closing_packet.py::test_the_selfkey_outcome_also_needs_the_round_two_plants
CLONE LIMITATION POST-COMMIT tests/test_v61_closing_packet.py::test_the_selfkey_outcome_also_needs_the_round_two_plants
freeze_commit() == F' True (612efa53bbfca023c95b36021ca9a304bdfb8837)
committed_ruling_problems() []
packet equals render True
F'..HEAD paths ['.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-EMS-RECORD.md', '.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-REVIEW-PACKET.md', '.planning/suite-runtime/SUITE-MEASURE-PHASE-51.json']
R' 037144b628e7eb4329a2200b6bd7dc394ce4003b
R' chain ruling_commit_problems []
R' chain shas ['612efa53bbfca023c95b36021ca9a304bdfb8837', '5a1ac2f4a1ea9d696f2d5dd339349b052c902819', '3b93eae01d5d7b2b534f623f9467e8638dc95d29', '037144b628e7eb4329a2200b6bd7dc394ce4003b']
R' committed_ruling_problems() []
R' rehearsal_problems count 25
RULED final: ================== 2 failed, 77 passed in 200.49s (0:03:20) ===================
RULED output: C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206\da116460-eb6d-4d13-9716-ffd91aea5d61\scratchpad\r51-28-clones-3\r51-28-EQUAL-ruled.txt
RULED FAILED tests/test_v61_closing_packet.py::test_the_selfkey_outcome_also_needs_the_round_two_plants
RULED FAILED tests/test_v61_closing_gate.py::test_the_record_at_head_carries_no_mark_of_a_rehearsal
CLONE LIMITATION RULED tests/test_v61_closing_packet.py::test_the_selfkey_outcome_also_needs_the_round_two_plants
UNEXPLAINED 0
PORCELAIN AFTER EQUAL 268
== LEG MISMATCH ==
clone HEAD 5e16004379a525b1f13d2a97023b55205b68df65 core.autocrlf false
REPO_ROOT C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206\da116460-eb6d-4d13-9716-ffd91aea5d61\scratchpad\r51-28-clones-3\MISMATCH gate C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206\da116460-eb6d-4d13-9716-ffd91aea5d61\scratchpad\r51-28-clones-3\MISMATCH
hayes_verify.__file__ C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py
F' 62fcbd549bc5bcbc9246f5a14483ccf7eb38936a
RECORD 2 6db38766da7de24416c1fff0dd26b6a121aa08ab
MISMATCH record written from HEAD:.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-SUITE-MISMATCH-PASS-1.md, F line names 62fcbd549bc5bcbc9246f5a14483ccf7eb38936a
PRE-COMMIT final: 2 failed, 77 passed in 188.20s (0:03:08)
PRE-COMMIT output: C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206\da116460-eb6d-4d13-9716-ffd91aea5d61\scratchpad\r51-28-clones-3\r51-28-MISMATCH-pre-commit.txt
PRE-COMMIT FAILED tests/test_v61_closing_packet.py::test_the_committed_packet_passes_every_sweep
PRE-COMMIT FAILED tests/test_v61_closing_packet.py::test_the_selfkey_outcome_also_needs_the_round_two_plants
CLONE LIMITATION PRE-COMMIT tests/test_v61_closing_packet.py::test_the_selfkey_outcome_also_needs_the_round_two_plants
RECORDS COMMIT 8ac6e1a9c6cd50d46f4d8132829c05dab258a3d8
POST-COMMIT final: 1 failed, 78 passed in 201.00s (0:03:20)
POST-COMMIT output: C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206\da116460-eb6d-4d13-9716-ffd91aea5d61\scratchpad\r51-28-clones-3\r51-28-MISMATCH-post-commit.txt
POST-COMMIT FAILED tests/test_v61_closing_packet.py::test_the_selfkey_outcome_also_needs_the_round_two_plants
CLONE LIMITATION POST-COMMIT tests/test_v61_closing_packet.py::test_the_selfkey_outcome_also_needs_the_round_two_plants
freeze_commit() == F' True (62fcbd549bc5bcbc9246f5a14483ccf7eb38936a)
committed_ruling_problems() []
packet equals render True
F'..HEAD paths ['.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-EMS-RECORD.md', '.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-REVIEW-PACKET.md', '.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-SUITE-MISMATCH.md']
R' ce2e33170e18d2678c732822c926b8ca7e3ddf26
R' chain ruling_commit_problems []
R' chain shas ['62fcbd549bc5bcbc9246f5a14483ccf7eb38936a', '6db38766da7de24416c1fff0dd26b6a121aa08ab', '8ac6e1a9c6cd50d46f4d8132829c05dab258a3d8', 'ce2e33170e18d2678c732822c926b8ca7e3ddf26']
R' committed_ruling_problems() []
R' rehearsal_problems count 25
RULED final: ================== 2 failed, 77 passed in 185.02s (0:03:05) ===================
RULED output: C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206\da116460-eb6d-4d13-9716-ffd91aea5d61\scratchpad\r51-28-clones-3\r51-28-MISMATCH-ruled.txt
RULED FAILED tests/test_v61_closing_packet.py::test_the_selfkey_outcome_also_needs_the_round_two_plants
RULED FAILED tests/test_v61_closing_gate.py::test_the_record_at_head_carries_no_mark_of_a_rehearsal
CLONE LIMITATION RULED tests/test_v61_closing_packet.py::test_the_selfkey_outcome_also_needs_the_round_two_plants
UNEXPLAINED 0
PORCELAIN AFTER MISMATCH 268
PORCELAIN FINAL 268
G2 PRE-COMMIT 2 failed, 77 passed in 188.20s (0:03:08) ['tests/test_v61_closing_packet.py::test_the_committed_packet_passes_every_sweep', 'tests/test_v61_closing_packet.py::test_the_selfkey_outcome_also_needs_the_round_two_plants']
G2 CLEARS AFTER COMMIT yes
REHEARSAL OK
EXIT=0
```

Prediction versus measured:

- Every 51-40 prediction held: the first line reads `HEAD <P0> base <P0> N0 268 (measured at
  start)`; the three porcelain lines (after EQUAL, after MISMATCH, final) each read 268;
  `UNEXPLAINED 0` in both legs; six clone-limitation lines, each the selfkey test; both
  `hayes_verify.__file__` lines name this worktree's `src/hayes_verify/__init__.py`; both repo-root
  lines are under `r51-28-clones-3`; G2 `yes`; the verdict line is the OK one; driver exit 0.
- Every 51-35 count recurred: EQUAL `SUBSTITUTIONS 2`, union-check `failed 13` and `PROBLEMS 0`,
  measure-record `RECORD pass 1 collected 8895`, `CEILING shard-1`, exit 1; EQUAL PRE-COMMIT and
  POST-COMMIT `1 failed, 78 passed`; MISMATCH PRE-COMMIT `2 failed, 77 passed` (the sweep test and
  the limitation), POST-COMMIT `1 failed, 78 passed`; RULED `2 failed, 77 passed` in both legs
  (the limitation and the explained rehearsal-mark test); `rehearsal_problems count 25` in both legs.
- Differences: none in any predicted value. Not predicted, recorded as measured: per-pass runtimes
  (185-221 s, against 51-35's 158 s MISMATCH PRE-COMMIT), and the new F', RECORD 2, records and
  R' commit ids in both clones, which differ from 51-35's because P0 differs.

The earlier runs, 51-28 at `b94182cbb8` and 51-35 at `92dde0e143`, are not counted here.

## 51-30 Task 2 -- ready to re-freeze

By the orchestrator (51-30 Task 2; R51-94, D51-04). P0 `2372a7eaf0cd6c863df5082a71807583be4c0490`;
N0 268 is the pre-registered porcelain baseline of G5/G7, not a measured value. Task 1 (keep-awake)
was answered before this task; its record is in 51-30-SUMMARY.md. Precondition outputs, verbatim
(script `<SP>/p51-30-pre.py`, output `<SP>/p51-30-pre.txt`; (b) and (d) run the plan's commands
as written):

```
P0 2372a7eaf0cd6c863df5082a71807583be4c0490 N0 268 (pre-registered)
(a) R51-105 option selected ['"Defect"']
(a) 51-31-SUMMARY commit d95113f825
(a) 51-32-SUMMARY commit 7af153b41d
(a) 51-33-SUMMARY commit c611490ded
(a) 51-34-SUMMARY commit f8f7af9214
(a) 51-36-SUMMARY commit 578cf1f6cb
(a) 51-37-SUMMARY commit 709882f67b
(a) 51-38-SUMMARY commit 65b38c1c92
(a) 51-41-SUMMARY commit 3455b89bd3
(a) 51-42-SUMMARY commit 4f4833ecb4
(a) 51-43-SUMMARY commit 0e122aacaf
(a) 51-44-SUMMARY commit 9668541a1f
(a) 51-45-SUMMARY commit 317ebebe9e
(a) 51-46-SUMMARY commit e85042af41
(a) 51-47-SUMMARY commit c95362cff4
(a) 51-48-SUMMARY commit acf60a211f
(a) 51-49-SUMMARY commit e4ed19c09c
(a) 51-50-SUMMARY commit e50d7b9c92
(a) 51-51-SUMMARY commit 5353448015
(a) 51-52-SUMMARY commit 0d8ee44792
(a) missing [] OK
(b) ROUNDS [1, 2, 3, 4, 5, 6] STRAY [] CRITICAL LINES [1, 1, 1, 1, 1, 1] HIGHEST ['0'] CRITICAL IDS [[], [], [], [], [], []] UNRULED []
PRECONDITION B True exit 0
(b) 51-29 Task 2 id script [] exit 0
(c) R 5e16004379a525b1f13d2a97023b55205b68df65 from '**51-28 rehearsal HEAD (re-run 2):** 5e1'
(c) section holds REHEARSAL OK True
(c) EXIT=0
(c) newest G2 **51-28 G2 clears after commit:** yes
(d) F1 RULING True exit 0
(d) R51-10[0-4] headers 5
(d) 51-09 old-ledger grep 0
(d) 51-10 G2 grep 2
(d) porcelain of 51-09..11 ''
(e) HTST-04 tick lines 1
(e) Newest review round lines 1
(e) freeze_fact_problems, packet==render, sha256: [] True d46766034996d356b389a78c02a4e676c5d56d15b476eeff15cc08cb851216ae exit 0
```

Each of (a)-(e) is met: (a) R51-105 reads "Defect" and every fix plan's SUMMARY is committed;
(b) PRECONDITION B True, id script []; (c) R is the 51-40 re-run 2 value, its section holds the OK
verdict, the tests/scripts/src diff exits 0, newest G2 yes; (d) F1 RULING True, 5 headers, greps 0
and 2, the three plan files clean; (e) one line each, freeze_fact_problems() [], packet equals render.

Runs, one process at a time in the background (S2):

- Wave-merge set (the 51-08 ten files), `<SP>/r51-30-wave-merge.txt`: `403 passed in 487.04s (0:08:07)`
  (predicted 403 passed).
- `tests/test_v61_closing_packet.py` alone: `41 passed in 180.62s (0:03:00)`; estimate row
  `41 passed in 166.90s` (passed count equal; seconds differ, recorded, not edited: tests/ frozen since R).
- `tests/test_v61_closing_gate.py` alone: `38 passed in 30.12s`; estimate row `38 passed in 15.89s`
  (passed count equal; seconds differ, recorded, not edited).

Packet sha256: `d46766034996d356b389a78c02a4e676c5d56d15b476eeff15cc08cb851216ae` (as predicted;
no fix plan re-rendered it).

## 51-30 Task 3 -- targeted pass and re-registration

By the orchestrator (51-30 Task 3; D51-04), at `31986312ca5cfd5d42c2c1bd04c26998a740b8e5`, one test
process at a time (S2), over exactly 51-08 Task 3's file set, output `<SP>/r51-30-targeted.txt`.
`<COUNT>`, collected by the orchestrator before Task 2 at `2372a7eaf0` (no src/tests/scripts change
since): 8929.

`51-TARGETED-CHECK.py.txt --self-test`:

```
ok clean: (0, 0, 0, 0)
ok one unexpected: (1, 0, 0, 1)
ok one error: (0, 1, 0, 1)
ok cut off: (0, 0, 1, 1)
ok all known: (0, 0, 2, 0)
ok known plus unexpected: (1, 0, 1, 1)
ok empty output: (0, 0, 0, 1)
ok thirteen expected ids loaded: 13
ok all thirteen known: (0, 13, 0)
SELF-TEST 9/9
```

Verdict over `<SP>/r51-30-targeted.txt` (exit 0):

```
UNEXPECTED []
ERRORS []
KNOWN FAILED 4
SUMMARY 4 failed, 2858 passed in 2042.02s (0:34:02)
PROBLEMS 0
```

Pytest final line: `4 failed, 2858 passed in 2042.02s (0:34:02)` (predicted `4 failed, 2858 passed`; held). The run took
2042 s against 7880.78 s at old F, whose run included the standby stall.

M19-34 `call` seconds (durations list): 3.14 s
(`test_every_declared_mutant_is_killed_by_its_named_control[M19-34]`). G3's 350-470 s band
predates the 51-31 fix; 51-36 measured 3.93 s. Recorded as measured.

Whole-tree collect (`<SP>/r51-30-collect.txt`): `8929 tests collected in 11.17s`, equal to `<COUNT>`.

**Re-registered collected at the new F:** 8929

**Re-registered run order:** shard-1,shard-2,shard-3,shard-4,shard-5,shard-6
