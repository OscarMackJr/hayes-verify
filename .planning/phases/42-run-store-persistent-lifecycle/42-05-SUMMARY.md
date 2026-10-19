---
phase: 42-run-store-persistent-lifecycle
plan: 05
subsystem: run-service store gates
tags: [gap-closure, R3-WR42-01, R3-WR42-02, R3-WR42-03, R3-WR42-04]
requires: [42-04]
provides:
  - SC3 no-delete gate carries the ruled os attribute allowlist (Q1)
  - SC3 no-delete gate carries the literal-lookup rule with exact names (Q2, clarified Q4)
  - only `submit_request` reaches `_write_manifest`, transitively, by test (Q3)
affects: [tests/test_run_service_store_gates.py, tests/test_run_service_store.py]
key-files:
  modified:
    - tests/test_run_service_store_gates.py
    - tests/test_run_service_store.py
decisions:
  - "Task 2 first stopped as blocked (`_root_unlinked` in `_ROOT_CHECKS` fails a substring check); the developer ruled Q4 'Exact names, test-only' (dd7d089d28) and Task 2 was then implemented as ruled"
metrics:
  completed: 2026-10-19
  tasks: 3
  commits: 3
---

# Phase 42 Plan 05: Round-3 rulings Summary

All three round-3 rulings are applied, with tests only:

- **R3-WR42-01 and R3-WR42-04 (Q1).** The no-delete gate holds the ruled os attribute allowlist.
- **R3-WR42-02 (Q2, clarified Q4).** The gate also enforces literal lookups: a key is a string
  literal or a dispatch-loop target over module-level tuples, and every looked-up name is judged
  by exact match.
- **R3-WR42-03 (Q3).** A new test proves that only `submit_request` reaches `_write_manifest`.

Nothing under `src/` or `schemas/` changed.

## Baseline

- N0 (`git status --porcelain | wc -l`, before Task 1) was **268**. It was 268 after the Task 1
  commit and 268 after the Task 3 commit. After the Task 2 commit it was 269, and the one extra
  path is this uncommitted SUMMARY.
- `git diff --quiet -- src schemas` gave EXIT=0 after every commit.
- `git diff --numstat` showed 0 deleted lines in every commit (140/0, 84/0 and 289/0).
  - No existing assertion or MUTATION_PLANTS entry was edited.
  - `test_write_manifest_is_not_public` is untouched.
  - The WR42-03 substring check in `dynamic_mutation_problems` is unchanged.
  - The only other edits are two additive sentences in the gates file's module docstring.

## Commits

| Task | Commit | Files (`git show --name-status`) |
|------|--------|----------------------------------|
| 1 R3-WR42-01/04 (Q1) | 01a5249078 | M tests/test_run_service_store_gates.py |
| 3 R3-WR42-03 (Q3) | 0902739d30 | M tests/test_run_service_store.py |
| 2 R3-WR42-02 (Q2, clarified Q4) | 874185cc18 | M tests/test_run_service_store_gates.py |

## RED evidence (verbatim)

**Task 1.** The 11 new plant ids ran before `os_attribute_problems` existed. Result:
`11 failed, 32 deselected in 1.03s`, all of them assertion failures.

```
E       assert 'os attribute outside the allowlist: os.remove' in []
E       assert 'banned attribute: write_text' in []
E       assert 'os attribute outside the allowlist: os.remove' in []
E       assert 'banned attribute: remove' in []
E       assert 'star import from os' in []
E       assert 'os attribute outside the allowlist: os.system' in []
E       assert 'os attribute outside the allowlist: os.popen' in []
E       assert 'os attribute outside the allowlist: os.spawnl' in []
E       assert 'os attribute outside the allowlist: o.system' in []
E       assert "os loaded other than as an attribute's value: os" in ['banned call: remove']
E       assert 'os attribute outside the allowlist: os.open' in ['write-mode open: <dynamic>']
```

**Task 2.** The 9 new plant ids ran before `literal_lookup_problems` existed. Result:
`9 failed, 44 deselected in 1.88s`, all of them assertion failures, each reading `[]`.

```
E       assert 'non-literal lookup key: fname' in []
E       assert "exact mutating lookup: '_remove_temporary'" in []
E       assert 'dispatch argument is not a module-level tuple: _dispatch' in []
E       assert 'non-literal lookup key: name' in []
E       assert 'non-literal lookup key: Call' in []
E       assert 'non-literal lookup key: JoinedStr' in []
E       assert 'lookup function bound or passed: getattr' in []
E       assert 'lookup function bound or passed: globals' in []
E       assert '__dict__ access' in []
```

**Task 3.** These ran against a stub `public_names_reaching` that returned the old def-only
result. Result: `3 failed, 1 passed, 29 deselected in 0.85s`. The real-store test passed, and all
three plants failed:

```
E       AssertionError: ('public_alias', ['submit_request'])
E       AssertionError: ('public_lambda', ['submit_request'])
E       AssertionError: ('public_def_through_private_relay', ['submit_request'])
```

## Load-bearing legs (in memory only)

Both legs disarm through the `monkeypatch` fixture parameter, not a `with ... as monkeypatch:`
block. No tracked file was mutated on disk.

- **Task 1.** `test_the_os_allowlist_rule_is_load_bearing`.
  - Armed: `os_remove_bound_to_a_name`, `os_system_shell_delete` and `from_os_import_star` each
    report their expected problem.
  - Disarmed: the test sets `OS_ATTRIBUTE_RULE_ARMED = False`, and none of the three reports a
    problem with any of the four rule prefixes.
- **Task 2.** `test_the_literal_lookup_rule_is_load_bearing`.
  - Armed: `globals_loop_over_a_local_tuple`, `module_checks_tuple_naming_remove_temporary` and
    `getattr_computed_name_non_os` each report their expected problem.
  - Disarmed: the test sets `LITERAL_LOOKUP_RULE_ARMED = False`, and none of the three reports a
    problem with any of the rule prefixes.
- **Task 3.** The disarm evidence is the stub RED above.

## Task 2: blocker and ruling

As first written, Task 2 could not pass on the real store. The store's `_ROOT_CHECKS` entry
`"_root_unlinked"` (store line 84) contains `unlink` as a substring. A read-only probe found it:
scratchpad `x05_q2_probe.py`, output `_ROOT_CHECKS: literal: '_root_unlinked' hits=['unlink']`.

I stopped without editing `src/`. The developer then ruled Q4 "Exact names, test-only"
(`42-RULINGS-REVIEW-3.md` § Q4, commit dd7d089d28). Under that ruling, a dispatched or looked-up
string fails only when it equals `_remove_temporary`, `unlink` or a `BANNED_CALLS` name exactly.

How the rule is implemented (`literal_lookup_problems`, called from `record_mutation_problems`):

- **Lookup keys.** A `getattr` second argument, or a subscript of `globals()`, `vars()` or
  `locals()` (or of a name bound to one), is accepted when it is either:
  - a string literal, judged by exact name; or
  - a loop target over a parameter of its own function, where that target is bound once and the
    parameter is never reassigned.
- **Call sites of a dispatch function.** Every in-module call site must pass a module-level name
  bound once to a tuple literal. Calls by name and by literal namespace lookup both count, which
  covers the store's `globals()["_first_refusal"]` at line 330.
  - The looked-up element of each row must be a string literal, judged by exact name. The other
    elements of the row are unconstrained.
  - A dispatch function with no in-module call site fails, and so does one referenced other than
    as a callee.
- **Other forms.** Any `__dict__` access fails, and so does `getattr`, `globals`, `vars` or
  `locals` loaded other than as a callee.

The real store reads `[]`. Its `_first_refusal` dispatch over `_ROOT_CHECKS`, `_APPEND_CHECKS` and
`_JOURNAL_CHECKS` resolves through the loop-target path. Each of its `namespace[...]` and
`getattr(..., "st_reparse_tag", 0)` lookups is a literal.

Probe after Task 2 (scratchpad `x05_q2_forms.py`): every R3-WR42-02 form is now red, and the real
store reads `[]`.

| Form | new problem |
|---|---|
| `globals()` loop over a local tuple naming `_remove_temporary` | `non-literal lookup key: fname` |
| a module-level checks tuple naming `_remove_temporary`, passed to a dispatcher | `exact mutating lookup: '_remove_temporary'` |
| `name = 'un'+'link'; getattr(os, name)` | `non-literal lookup key: name` (plus the Q1 os problem) |
| `look = getattr; look(os, 'unlink')` | `lookup function bound or passed: getattr` (plus the Q1 os problem) |
| `os.__dict__['unlink']` | `__dict__ access` (plus the Q1 os problem) |
| `getattr(os, ''.join([...]))` | `non-literal lookup key: Call` (plus the Q1 os problem) |
| `getattr(os, f"un{'link'}")` | `non-literal lookup key: JoinedStr` (plus the Q1 os problem) |

Plants added under `R3-WR42-02 (ruling Q2, clarified Q4)`:

- `globals_loop_over_a_local_tuple`
- `module_checks_tuple_naming_remove_temporary`
- `dispatch_over_a_local_tuple`
- the non-os forms:
  - `getattr_computed_name_non_os`
  - `getattr_join_non_os`
  - `getattr_fstring_non_os`
  - `getattr_bound_to_a_name_non_os`
  - `globals_bound_to_a_name`
  - `dunder_dict_non_os`

## Verification

After the Task 2 commit, this command ran in the background, with its output written to a
scratchpad file:

`./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_run_service_*.py tests/test_demo1a_profile_boundaries.py tests/test_demo1b_consumption_record.py tests/test_lint_line_length_regression.py`

Result: **`308 passed in 59.46s`**, EXIT=0, with 0 FAILED/ERROR lines.
- 308 is 42-04's 282 plus 26 new tests:
  - Q1: 11 plants and its leg;
  - Q2: 9 plants and its leg;
  - Q3: 1 real-store test and 3 plants.
- Before Task 2, the same command gave `298 passed in 61.68s (0:01:01)`.
- `test_the_store_offers_no_delete_and_no_overwrite`, `test_the_os_allowlist_rule_is_load_bearing`
  and `test_the_literal_lookup_rule_is_load_bearing` all appear as PASSED.

Per-task verify runs, each with the line-length gate:
- Task 1: 52 passed.
- Task 2: 62 passed.
- Task 3: 41 passed.

The ruff check ran only on the edited files. Each gave "All checks passed!" and "1 file already
formatted".

## Deviations from Plan

1. **Task 2 ran last.** It stopped on the `_root_unlinked` conflict, which went to the developer.
   After the Q4 clarification, it was implemented with the exact-name check rather than the plan's
   substring wording. Task 3 ran before it, because it is independent.
2. **Extra dispatch refusals in Task 2.** A dispatch function referenced other than as a callee
   fails, and so does one with no in-module call site. Without these, the "every call site"
   condition could be bypassed by rebinding the function or by leaving it with no call sites. The
   real store passes both checks.
3. **The star-import rule also covers `shutil`.** It checks `MUTATING_IMPORT_MODULES`
   (`os`, `shutil`), so it is stricter than the ruling's `from os import *`. The store imports
   neither.
4. **`os.open` plant.** `os_open_write_flags` is evidence that the allowlist refuses `os.open`.
   It is a consequence of Q1, not a ruling on R3-IN42-01, and the comment in the code says so.
5. **The Task 3 helper also follows string constants.** A string constant that exactly spells a
   module-level name counts as an edge, so `globals()["_write_manifest"]` would be seen. The real
   store still gives `{"submit_request"}`.
6. **Plant problem texts name the bound alias.** They are written as `os.X` and `o.X`, so the
   `import os as o` plant cannot be satisfied by the plain-`os` case.

## Threat Flags

None. Each of T-42-49, T-42-50 and T-42-51 is enforced by named tests that now exist:

- **T-42-49:** `test_the_store_offers_no_delete_and_no_overwrite`, the Q1 plants and
  `test_the_os_allowlist_rule_is_load_bearing`.
- **T-42-50:** the Q2 plants of `test_the_no_delete_gate_fires_on_planted_modules` and
  `test_the_literal_lookup_rule_is_load_bearing`.
- **T-42-51:** `test_only_submit_request_reaches_the_manifest_writer` and
  `test_the_public_reach_check_fires_on_planted_modules`.
