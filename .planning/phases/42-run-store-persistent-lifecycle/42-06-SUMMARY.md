---
phase: 42-run-store-persistent-lifecycle
plan: 06
subsystem: run-service store gates
tags: [gap-closure, R4-WR42-01, R4-WR42-02, R4-WR42-03, ruling-R4-Q1, ruling-R4-Q2]
requires: [42-05]
provides:
  - SC3 no-delete gate refuses `from os import` names outside OS_ATTRIBUTE_ALLOWLIST (R4 (a))
  - SC3 no-delete gate refuses any attribute or from-import named `os`/`_os` (R4 (b))
  - SC3 no-delete gate allows a namespace only as one direct binding plus subscript use (R4 (c), clarified Q2)
  - module docstring records the accepted static-gate limit (T-42-52)
affects: [tests/test_run_service_store_gates.py]
key-files:
  modified:
    - tests/test_run_service_store_gates.py
decisions:
  - "`vars(x)` / `locals(x)` with an argument fails as another object's namespace: the mechanism for the `vars(tempfile)['_os']` plant, which (c)'s subscript-use wording alone would admit"
metrics:
  completed: 2026-10-19
  tasks: 1
  commits: 1
---

# Phase 42 Plan 06: Round-4 ruling (plain forms closed) Summary

The round-4 ruling is applied with tests only (`42-RULINGS-REVIEW-4.md`, Q1 "Close plain forms,
accept the rest", clarified by Q2 "One direct binding OK"). The no-delete gate now has three new
rules. Each rule has its own module flag, and each is called from `record_mutation_problems`.
There are 14 new plants, all red, and one in-memory load-bearing leg. Nothing under `src/` or
`schemas/` changed.

## Baseline

- N0 (`git status --porcelain | wc -l`, before any edit) was **268**.
- After the commit it was **268**. With this uncommitted SUMMARY it is 269.
- `git diff --quiet -- src schemas` exited 0 before and after the commit.
- `git diff --numstat` for the commit: `255 0 tests/test_run_service_store_gates.py`, so 0 lines
  were deleted.
  - No existing assertion was edited, and neither was any MUTATION_PLANTS entry.
  - No existing helper body changed. The only change to existing code is three appended
    `problems.extend(...)` lines in `record_mutation_problems`.
  - The module docstring gained two additive paragraphs: the R4 rules and the T-42-52 accepted
    limit. The stale "twenty-one" count (R4-IN42-02) was left alone, because editing it is not
    additive.

## Commit

| Task | Commit | `git show --name-status` |
|------|--------|--------------------------|
| 1 R4 (a)(b)(c) | eac963013e | M tests/test_run_service_store_gates.py |

## Rules

- **(a) `from_os_import_problems`** (`FROM_OS_IMPORT_RULE_ARMED`). Covers `ImportFrom` with
  `module == "os"`. Any name outside `OS_ATTRIBUTE_ALLOWLIST` fails as
  `os import outside the allowlist: <name>[ as <alias>]`. `*` is skipped because the existing
  star rule already handles it.
- **(b) `os_reexport_problems`** (`OS_REEXPORT_RULE_ARMED`). Two forms fail:
  - any `ast.Attribute` whose attr is `os` or `_os` fails as
    `os module reached as an attribute: <attr>`;
  - any `ImportFrom` of the name `os` or `_os`, from any module, fails as
    `os module imported by name: <module>.<name>`.
- **(c) `namespace_binding_problems`** (`NAMESPACE_BINDING_RULE_ARMED`). A `globals()`,
  `vars()` or `locals()` call is accepted in only two places: as a subscript value, or as the
  value of a single-target plain `name = <call>` assignment.
  - Any other use of the call fails:
    - an attribute of it fails as `attribute of a namespace: <attr>`;
    - anything else fails as `namespace call used other than as a subscript or one direct
      binding: <fn>`. This covers AnnAssign, walrus and multi-target assignment.
  - The bound name must be bound exactly once in its function, lambda or module scope. Every
    binding form counts. A second binding fails as `namespace name bound more than once: <name>`.
  - Every load of the bound name must be a subscript value. An attribute of it fails as
    `attribute of a namespace: <attr>`. Any other load fails as `namespace used other than as a
    subscript value: <name>`; this covers re-aliasing and passing it as an argument.
  - A namespace call with an argument fails as `namespace call with an argument: <fn>`.

The real store reads `record_mutation_problems(STORE_MODULE) == []`.
- Its two `namespace = globals()` bindings (lines 202 and 321) are single direct bindings, and
  every load of `namespace` is a subscript value.
- `globals()[...]` at 245, 247, 268 and 330 are subscript values.

Extra probe (scratchpad `x06_probe.py`, appended to the real store text):

| Form | Result |
|------|--------|
| `n = globals()` twice | bound more than once |
| `n: dict = globals()` | refused |
| `a = b = globals()` | refused |
| walrus | refused |
| `print(n)` | refused |
| `n.items()` | refused |
| `n = globals(); n['_identity_of'](path)` | `[]` |

## RED evidence (verbatim)

The 14 plants were added before any rule existed, and their ids were run with `-k`. Result:
`14 failed, 54 deselected in 3.00s`. Every failure was an assertion failure reading `[]`:

```
E       assert 'os import outside the allowlist: system as s' in []
E       assert 'os import outside the allowlist: popen as p' in []
E       assert 'os import outside the allowlist: open as o' in []
E       assert 'os module reached as an attribute: os' in []
E       assert 'os module reached as an attribute: _os' in []
E       assert 'os module reached as an attribute: _os' in []
E       assert 'os module imported by name: tempfile._os' in []
E       assert 'os module reached as an attribute: os' in []
E       assert 'os module reached as an attribute: os' in []
E       assert 'attribute of a namespace: get' in []
E       assert 'attribute of a namespace: copy' in []
E       assert 'namespace used other than as a subscript value: g' in []
E       assert 'attribute of a namespace: update' in []
E       assert 'namespace call with an argument: vars' in []
```

Plant ids, in order:
- `from_os_import_system_as_s`
- `from_os_import_popen_as_p`
- `from_os_import_open_as_o`
- `os_path_os_system`
- `tempfile_os_system`
- `tempfile_os_startfile`
- `from_tempfile_import_os_as_t`
- `import_os_path_as_p_os_system`
- `pathlib_os_system`
- `globals_get_remove_temporary`
- `globals_copy_bound_to_a_name`
- `namespace_name_re_aliased`
- `globals_update`
- `vars_of_tempfile_os`

## Load-bearing leg (in memory only)

`test_the_round_four_rules_are_load_bearing` uses the `monkeypatch` fixture parameter. It clears
each of the three flags in turn and re-arms it before the next one. For each flag it checks two
things:
- armed, each chosen plant reads its expected problem;
- disarmed, none of that rule's prefixes appears.

Nothing was mutated on disk. Direct evidence (scratchpad `x06_legs.py`):

```
FROM_OS_IMPORT_RULE_ARMED from_os_import_system_as_s: armed=['os import outside the allowlist: system as s'] disarmed=[]
FROM_OS_IMPORT_RULE_ARMED from_os_import_open_as_o: armed=['os import outside the allowlist: open as o'] disarmed=[]
OS_REEXPORT_RULE_ARMED tempfile_os_system: armed=['os module reached as an attribute: _os'] disarmed=[]
OS_REEXPORT_RULE_ARMED os_path_os_system: armed=['os module reached as an attribute: os'] disarmed=[]
OS_REEXPORT_RULE_ARMED from_tempfile_import_os_as_t: armed=['os module imported by name: tempfile._os'] disarmed=[]
NAMESPACE_BINDING_RULE_ARMED globals_get_remove_temporary: armed=['attribute of a namespace: get'] disarmed=[]
NAMESPACE_BINDING_RULE_ARMED namespace_name_re_aliased: armed=['namespace used other than as a subscript value: g'] disarmed=[]
NAMESPACE_BINDING_RULE_ARMED vars_of_tempfile_os: armed=['namespace call with an argument: vars'] disarmed=[]
```

With only its own flag cleared, each of these plants reads `[]`. So each new rule is the only
check that catches its plants.

## Verification

- Task verify (gates file plus the line-length gate): `77 passed in 5.46s`.
- Ruff, run only on the edited file:
  - `ruff check` first reported 6 SIM114 findings in the new `_bindings_of`. They were fixed by
    hand: the binding forms were factored into `_bound_names`. `--fix` was not used.
  - It then reported "All checks passed!", and `ruff format --check` reported "1 file already
    formatted".
- Final run, in the background, with output written to scratchpad `x06-final.txt`:
  - Command: `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock
    tests/test_run_service_*.py tests/test_demo1a_profile_boundaries.py
    tests/test_demo1b_consumption_record.py tests/test_lint_line_length_regression.py`
  - Result: **`323 passed in 68.07s (0:01:08)`**, EXIT=0, with 0 FAILED/ERROR lines.
  - 323 is 42-05's 308 plus 15: the 14 plants and the leg.
  - `test_the_store_offers_no_delete_and_no_overwrite` and
    `test_the_round_four_rules_are_load_bearing` both appear as PASSED.

## Deviations from Plan

1. **Mechanism for `vars(tempfile)['_os']`.** The must_haves list this plant as red under (c),
   but under (c)'s wording `vars(tempfile)` is a subscript value and would pass.
   - It is made red by refusing a namespace call that has an argument. `vars(x)` is `x`'s
     `__dict__`, which the existing rule already refuses.
   - The store never calls `vars` or `locals`.
   - Two alternatives were not implemented, because they go beyond the ruling's text: a
     literal-key check for `'_os'`, and a check of `getattr(..., '_os')`.
2. **Binding count is per scope, and includes nested scopes.** "Never re-bound" is counted in
   the function, lambda or module that holds the assignment, across every binding form,
   including nested defs inside it. This is stricter than Python's scoping. The store's two
   bindings live in different functions, and each counts once.
3. **(a) applies only to `module == "os"`.** `from os.path import ...` is not ruled. Its `os`
   form is caught by (b).

## Known Stubs

None.

## Threat Flags

None. The T-42-48, T-42-49 and T-42-50 rows of `42-06-PLAN.md` name tests that now exist and
pass:
- the 42-06 plants of `test_the_no_delete_gate_fires_on_planted_modules`;
- `test_the_round_four_rules_are_load_bearing`;
- `test_the_store_offers_no_delete_and_no_overwrite`.

T-42-52 is an `accept`, and the gates module docstring records it.

## Self-Check: PASSED

- `tests/test_run_service_store_gates.py`: FOUND.
- `eac963013e`: FOUND (`git log --oneline -1`).
