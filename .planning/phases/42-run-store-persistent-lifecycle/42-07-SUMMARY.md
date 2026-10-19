---
phase: 42-run-store-persistent-lifecycle
plan: 07
subsystem: run-service store gates
tags: [gap-closure, R5-WR42-01, R5-WR42-02, R5-WR42-03, ruling-R5-Q1]
requires: [42-06]
provides:
  - SC3 no-delete gate refuses a literal `getattr` or namespace-subscript key of `os`/`_os` (R5 Q1, rule (b))
  - SC3 no-delete gate treats `import os.<sub>` (no `as`) as binding `os` under the os allowlist (R5 Q1)
  - committed plants for rule (c)'s bound-more-than-once and fall-through refusals (R5-WR42-03)
affects: [tests/test_run_service_store_gates.py]
key-files:
  modified:
    - tests/test_run_service_store_gates.py
decisions:
  - "Two new flags (OS_LOOKUP_KEY_RULE_ARMED, OS_DOTTED_IMPORT_RULE_ARMED) rather than reusing OS_REEXPORT_RULE_ARMED, so each new check is shown to be the only thing catching its plant"
  - "The dotted-import binding is a new rule beside `_os_bound_names`, not an edit of it, to keep the commit additive (0 deleted lines)"
metrics:
  completed: 2026-10-19
  tasks: 1
  commits: 1
---

# Phase 42 Plan 07: Round-5 ruling (os lookup keys, import os.path) Summary

Ruling R5 Q1 "Close them, test-only (Recommended)" is applied with tests only. Rule (b) now also
fails a literal lookup key of `os`/`_os`. A name bound only by `import os.<sub>` is policed by the os
allowlist. Rule (c)'s two unplanted refusals now have committed plants. Nothing under `src/` or
`schemas/` changed.

## Baseline

- N0 (`git status --porcelain | wc -l`, before any edit): **268**.
- After the commit: **268**. With this uncommitted SUMMARY: 269.
- `git diff --quiet -- src schemas` exited 0 before and after the commit.

## Commit

| Task | Commit | `git show --name-status` | numstat |
|------|--------|--------------------------|---------|
| 1 R5 Q1 + R5-WR42-03 | 2121faf558 | M tests/test_run_service_store_gates.py | `207 0` |

- No line was deleted.
- No existing assertion, MUTATION_PLANTS entry or helper body was edited.
- `record_mutation_problems` gained two appended `problems.extend(...)` lines.
- The module docstring gained four additive lines, which also state the 42-06 argument refusal (R5-IN42-01).

## Rules added

- **`os_lookup_key_problems`** (`OS_LOOKUP_KEY_RULE_ARMED`). It fails a lookup key that folds to `os` or `_os`, as `os module reached by a literal lookup key: '<key>'`. Two key positions are checked:
  - a `getattr` second argument;
  - the key of a subscript of a `globals()`/`vars()`/`locals()` call, or of a name bound to one by `n = globals()` (`_namespace_bound_names`).
- **`os_dotted_import_problems`** (`OS_DOTTED_IMPORT_RULE_ARMED`). `import os.<sub>` with no `as` binds `os`. A name bound that way, and not also by `import os [as X]`, is checked two ways:
  - every attribute must be in `OS_ATTRIBUTE_ALLOWLIST`, or it fails as `dotted os import outside the allowlist: os.<attr>`;
  - it may be loaded only as an attribute's value, or it fails as `dotted os import loaded other than as an attribute's value: os`.
  - A name already bound by `import os` is left to the existing `os_attribute_problems`, so nothing is reported twice.

The real store reads `record_mutation_problems(STORE_MODULE) == []`. It uses `import os`, has no `getattr` or namespace key of `os`/`_os`, and has no `import os.<sub>`.

## Plants (8)

| id | expected |
|----|----------|
| `getattr_tempfile_os_system` | `os module reached by a literal lookup key: '_os'` |
| `getattr_os_path_os_system` | `os module reached by a literal lookup key: 'os'` |
| `globals_subscript_os_system` | `os module reached by a literal lookup key: 'os'` |
| `namespace_name_subscript_os_system` | `os module reached by a literal lookup key: 'os'` |
| `import_os_path_os_system` | `dotted os import outside the allowlist: os.system` |
| `import_os_path_os_bound_to_a_name` | `dotted os import loaded other than as an attribute's value: os` |
| `namespace_annotated_binding` | `namespace call used other than as a subscript or one direct binding: globals` |
| `namespace_bound_twice` | `namespace name bound more than once: n` |

- The two `import_os_path_*` plants swap the clean store's own `import os` line for `import os.path`. They use `_swapped`, which asserts the line occurs exactly once.
- All mutating text is spelled from fragments.

## RED evidence (verbatim)

The 8 plants were added before either rule existed and were run with `-k`. Result: `6 failed, 2 passed, 69 deselected in 1.63s`. Every failure is an assertion failure reading `[]`:

```
E       assert "os module reached by a literal lookup key: '_os'" in []
E       assert "os module reached by a literal lookup key: 'os'" in []
E       assert "os module reached by a literal lookup key: 'os'" in []
E       assert "os module reached by a literal lookup key: 'os'" in []
E       assert 'dotted os import outside the allowlist: os.system' in []
E       assert "dotted os import loaded other than as an attribute's value: os" in []
```

The 2 that passed are the rule-(c) plants. Their branches already existed (R4 Q1/Q2), so they cannot be RED. Their evidence is the per-branch leg below.

## Load-bearing leg (in memory only)

`test_the_round_five_rules_are_load_bearing` uses only the `monkeypatch` fixture parameter.

1. Each R5 flag is cleared in turn, with every other rule armed. Armed, each plant reads its expected problem. Disarmed, each reads exactly `[]`.
2. For rule (c), the test first asserts that the annotated plant reads exactly `[expected]` and the twice plant reads exactly `{expected}`. It then applies two branch mutants:
   - with `_bindings_of` forced to 1, the twice plant reads `[]` and the annotated plant keeps its problem;
   - with the fall-through message filtered out of `namespace_binding_problems`, the annotated plant reads `[]` and the twice plant keeps its problem.

Direct evidence (scratchpad `x07_legs.py`, output in `x07-legs.txt`) clears each of the eight `*_RULE_ARMED` flags alone. It reports which flags, when cleared, drop the plant's expected problem:

```
store: []
getattr_tempfile_os_system: flags_whose_clearing_drops_expected=['OS_LOOKUP_KEY_RULE_ARMED']
getattr_os_path_os_system: ... ['OS_LOOKUP_KEY_RULE_ARMED']
globals_subscript_os_system: ... ['OS_LOOKUP_KEY_RULE_ARMED']
namespace_name_subscript_os_system: ... ['OS_LOOKUP_KEY_RULE_ARMED']
import_os_path_os_system: ... ['OS_DOTTED_IMPORT_RULE_ARMED']
import_os_path_os_bound_to_a_name: ... ['OS_DOTTED_IMPORT_RULE_ARMED']
namespace_annotated_binding: ... ['NAMESPACE_BINDING_RULE_ARMED']
namespace_bound_twice: ... ['NAMESPACE_BINDING_RULE_ARMED']
OS_LOOKUP_KEY_RULE_ARMED cleared: the four key plants read []; the two dotted plants keep theirs
OS_DOTTED_IMPORT_RULE_ARMED cleared: the two dotted plants read []; the four key plants keep theirs
mutant bound-once off: {'namespace_annotated_binding': True, 'namespace_bound_twice': False}
mutant fall-through off: {'namespace_annotated_binding': False, 'namespace_bound_twice': True}
plants missing expected: []
```

So each new rule-(c) plant goes red only through its own branch's mutant.

## Verification

- Task verify (the gates file plus the line-length gate): `86 passed in 34.22s`. That is 42-06's 77, plus 8 plants and 1 leg.
- Ruff, on the edited file only: "All checks passed!". `ruff format --check`: "1 file already formatted".
- Final run, in the background, output in scratchpad `x07-final.txt`:
  - Command: `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_run_service_*.py tests/test_demo1a_profile_boundaries.py tests/test_demo1b_consumption_record.py tests/test_lint_line_length_regression.py`
  - Result: **`332 passed in 73.08s (0:01:13)`**, EXIT=0, with 0 FAILED/ERROR lines.
  - 332 is 42-06's 323 plus 9: the 8 plants and the leg.
  - `test_the_store_offers_no_delete_and_no_overwrite` and `test_the_round_five_rules_are_load_bearing` both appear as PASSED.

## Deviations from Plan

1. **Two new flags, not `OS_REEXPORT_RULE_ARMED`.** The plan allowed either. A separate flag lets the leg show that the key check alone catches each key plant: disarmed, each reads `[]`.
2. **An extra plant for the loaded-as-value branch.** `import_os_path_os_bound_to_a_name` covers the dotted rule's second branch, so that no branch is left without a plant (the R5-WR42-03 lesson).
3. **The pre-R5 plant `vars_of_tempfile_os` now also reads `os module reached by a literal lookup key: '_os'`.** Its expected `namespace call with an argument: vars` is still present, and the R4 leg's prefixes do not match the new message, so nothing went red. This is the ruled scope, since the plant is a namespace-call subscript with key `_os`. It is the only older plant that gains an R5 message.
4. **The fall-through mutant filters by message.** No in-memory flag can remove just that one `append` without editing the R4 code. The filter drops the message text that only that branch produces. This matches the reviewer's `r5_mutant.py` construction.

Not addressed (no ruling): R5-IN42-02 (the namespace-bound set is module-wide) and R5-IN42-03 (a name bound twice is reported once per binding; still visible in the twice plant's output).

## Threat Flags

None. T-42-49 and T-42-50 as restated in `42-07-PLAN.md` name tests that now exist:
- the 42-07 cases of `test_the_no_delete_gate_fires_on_planted_modules`;
- `test_the_round_five_rules_are_load_bearing`.

## Known Stubs

None.

## Self-Check: PASSED

- `tests/test_run_service_store_gates.py`: FOUND.
- `2121faf558`: FOUND (`git log --oneline -1`).
