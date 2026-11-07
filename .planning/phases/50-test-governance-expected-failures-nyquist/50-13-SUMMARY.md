---
phase: 50-test-governance-expected-failures-nyquist
plan: 13
subsystem: test-governance
tags: [CR50-C1, R50-14, HTST-04, gap-closure]
requires: [50-12]
provides: [rule (c) evaluation-scope resolution, the five CR50-C1 must-fail plants, their load-bearing leg]
affects: [tests/test_run_service_store_gates.py]
tech-stack:
  added: []
  patterns: [in-memory disarm through monkeypatch, importlib-loaded RED legs]
key-files:
  created: []
  modified:
    - tests/test_run_service_store_gates.py
decisions:
  - "Agent reading, not a ruling: the store side of rule (c) (a namespace call assigned under a global/nonlocal declaration) is left unchanged and fails closed as 'bound more than once' (T-50-98 accept)"
metrics:
  completed: 2026-11-06
  tasks: 2
  files: 1
status: complete -- both tasks by the executor; SUMMARY not committed (the orchestrator commits it)
---

# Phase 50 Plan 13: rule (c) evaluation scope (CR50-C1, R50-14) Summary

Rule (c) of `tests/test_run_service_store_gates.py` now judges a load in a parameter default, a
lambda default, a decorator or an annotation in the enclosing scope, and treats `global` /
`nonlocal` as the outer binding. The five CR50-C1 plants are must-fail cases, the four R50-03
plants keep their results, and the new flag `NAMESPACE_EVALUATION_SCOPE_ARMED` is shown
load-bearing in memory. This summary rules on nothing.

## Baseline

- `P0` = `fb25374067`, `N0` = 268 (both measured at Task 1 start).
- S1: `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`.
- Backup `$SP/p50-13-store-gates.bak`, sha256
  `6fdcdba22fe4f61f89ef567363ff122f2a4c9704d4774eee4c3f70d429c41fec` (equal to the P0 file).

## Commit

- `949ade9e77` `fix(50-13): rule (c) evaluates defaults and decorators in the enclosing scope and
  resolves global/nonlocal outward (CR50-C1, R50-14)`.
- `git show --name-status --format= HEAD`: `M	tests/test_run_service_store_gates.py` (only).
- Diff stat: 255 insertions, 5 deletions. After commit, porcelain `268`;
  `git diff --quiet -- pyproject.toml src schemas contracts .gitignore` gives `EXIT=0`.
- S7: `sha256sum CLAUDE.md` gives `0555b210993a59cbdf2af2c248f449beafb569dac78bc742e3285ca30a7d3ee2`.
  `CLAUDE.md` and `tests/demo3_run_request_draft.py` both read ` M`, unstaged.

## Runs (final summary line, seconds)

| Run | File | Final line | Registered |
|-----|------|------------|------------|
| walker baseline at P0 | `$SP/r50-13-walkers-p0.txt` | `45 passed in 46.49s` | 45 |
| genuine RED | `$SP/r50-13-red-pre.txt` | `1 failed in 0.73s` | FAILED on `default` |
| GREEN, store_gates | `$SP/r50-13-t2.txt` | `109 passed in 2.48s` | 109 |
| importers (19 + 7 + 8) | `$SP/r50-13-importers.txt` | `34 passed in 3.55s` | 34 |
| walkers after commit | `$SP/r50-13-walkers.txt` | `45 passed in 41.74s` | 45 |

None of these runs has a FAILED or ERROR line, except the RED, where that is the point.
`$SP/r50-13-t2.txt` has PASSED lines for both new tests and for
`test_a_namespace_name_is_resolved_in_its_binding_scope`,
`test_the_namespace_scope_rule_is_load_bearing`, `test_the_round_five_rules_are_load_bearing` and
`test_the_helpers_are_imported_not_copied`.

**S13 floor** after the commit: `[('shard-1', 8), ('shard-2', 757), ('shard-3', 751),
('shard-4', 896), ('shard-5', 806), ('shard-6', 1671)]`. Shard-2 is 757 and shard-6 is 1671, as
registered.

## Genuine RED (Task 1, `$SP/r50-13-red-pre.txt`)

```
E           AssertionError: default
E           assert [] == ['namespace u...e: namespace']
E             Right contains one more item: 'namespace used other than as a subscript value: namespace'
tests\test_run_service_store_gates.py:2003: AssertionError
FAILED tests/test_run_service_store_gates.py::test_a_namespace_load_in_a_default_decorator_or_declared_scope_is_policed
1 failed in 0.73s
```

No ERROR, `ImportError` or `AttributeError` appears. This is HEAD's rule (c) itself; nothing was
disarmed.

## In-memory legs (`$SP/p50-13-red.py`)

Output (`$SP/r50-13-legs.txt`; unpiped exit `EXIT=0`):

```
LEG flag disarm FAILED default restore PASSED
  detail flag: disarm [FAILED default | FAILED default] restore [PASSED | PASSED]
LEG evaluation disarm FAILED default restore PASSED
  detail evaluation: disarm [FAILED default] restore [PASSED]
LEG declaration disarm FAILED global restore PASSED
  detail declaration: disarm [FAILED global] restore [PASSED]
LEGS 3/3
```

The `flag` leg's two disarmed calls are the must-fail test and the load-bearing test, and the
second fails on its first armed assertion (label `default`).

Script text:

```python
"""p50-13 in-memory RED legs (S18, S29). Loads the edited store-gates test module from disk with
importlib, rebinds one name on the module object per leg, and never writes a tracked file."""

from __future__ import annotations

import importlib.util
import sys
import tempfile
from pathlib import Path

REPO = Path(r"C:\temp\standars\hayes-verify")
SP = Path(__file__).resolve().parent
sys.path.insert(0, str(REPO / "src"))
sys.path.insert(0, str(REPO / "tests"))
sys.path.insert(0, str(REPO))

import pytest  # noqa: E402

NAME = "p50_13_store_gates"
spec = importlib.util.spec_from_file_location(NAME, REPO / "tests" / "test_run_service_store_gates.py")
assert spec is not None and spec.loader is not None
module = importlib.util.module_from_spec(spec)
sys.modules[NAME] = module
spec.loader.exec_module(module)


def must_fail() -> None:
    tmp = Path(tempfile.mkdtemp(prefix="p50-13-tmp-", dir=SP))
    module.test_a_namespace_load_in_a_default_decorator_or_declared_scope_is_policed(tmp)


def load_bearing() -> None:
    patch = pytest.MonkeyPatch()
    try:
        module.test_the_namespace_evaluation_scope_rule_is_load_bearing(patch)
    finally:
        patch.undo()


def outcome(call) -> tuple[str, str]:
    try:
        call()
    except AssertionError as error:
        return "FAILED", str(error).splitlines()[0] if str(error) else ""
    except Exception as error:  # S29: anything else is not RED
        return "ERROR", f"{type(error).__name__}: {error}"
    return "PASSED", ""


def leg(name: str, attribute: str, replacement, calls, expected_messages) -> bool:
    original = getattr(module, attribute)
    setattr(module, attribute, replacement)
    try:
        disarmed = [outcome(call) for call in calls]
    finally:
        setattr(module, attribute, original)
    restored = [outcome(call) for call in calls]
    ok = all(
        state == "FAILED" and (want is None or message == want)
        for (state, message), want in zip(disarmed, expected_messages)
    ) and all(state == "PASSED" for state, _ in restored)
    messages = " | ".join(f"{state} {message}" for state, message in disarmed)
    restores = " | ".join(state for state, _ in restored)
    if ok:
        print(f"LEG {name} disarm FAILED {disarmed[0][1]} restore PASSED")
    print(f"  detail {name}: disarm [{messages}] restore [{restores}]")
    return ok


results = [
    leg(
        "flag",
        "NAMESPACE_EVALUATION_SCOPE_ARMED",
        False,
        (must_fail, load_bearing),
        ("default", None),
    ),
    leg("evaluation", "_evaluation_scope", module._binding_scope, (must_fail,), ("default",)),
    leg("declaration", "_declaration", lambda name, scope: None, (must_fail,), ("global",)),
]
print(f"LEGS {sum(results)}/3")
sys.exit(0 if all(results) else 1)
```

## Removed lines (`git diff -U0 P0 HEAD -- tests/test_run_service_store_gates.py | grep '^-[^-]'`)

```
-    """How many times `name` is bound in `scope`'s own body, by any binding form. The count
-    stops at a nested function or lambda, which is its own binding scope (R50-03; docstring
-    rewritten under R50-08)."""
-    """R50-03: the scope a load of `name` at `node` resolves to: the innermost enclosing binding
-    scope that binds `name` in its own body, or the module."""
```

These are the two docstrings of ledger rows 3b and 4b. `... | grep -c assert` prints `0`. The S11
pinned-prose check (`git grep -nF` of five 30-plus-character substrings of the old docstrings,
over `tests scripts`) found only this file.

## What changed (Q8 ledger rows 1-6)

1. `NAMESPACE_EVALUATION_SCOPE_ARMED: Final = True`, right after
   `NAMESPACE_SCOPE_RESOLUTION_ARMED`, with a comment that cites CR50-C1 and R50-14.
2. New helpers `_signature_args`, `_enclosing_parts`, `_own_nodes`, `_declaration`, `_own_count`,
   `_evaluated_bindings_of`, `_evaluation_scope` and `_evaluated_resolving_scope`, placed between
   `_bound_names` and `_bindings_of`. `_evaluation_scope` compares children by identity (`is`).
3. `_bindings_of`: one inserted branch, `if NAMESPACE_EVALUATION_SCOPE_ARMED: return
   _evaluated_bindings_of(name, scope)`, after the P0 line. The R50-03 walk is byte-unchanged.
   3b: the docstring is rewritten to state both counts.
4. `_resolving_scope`: one inserted branch at the top of the body. The R50-03 lines are
   byte-unchanged. 4b: the docstring is rewritten.
5. `NAMESPACE_CR50_C1_PLANTS`, five rows exactly as the plan's § Pre-registered ground truth gives
   them.
6. `test_a_namespace_load_in_a_default_decorator_or_declared_scope_is_policed(tmp_path)` and
   `test_the_namespace_evaluation_scope_rule_is_load_bearing(monkeypatch)`.

`namespace_binding_problems`, `_binding_scope`, `_bound_names`, the R50-03 plants and every
existing test are unchanged. The flag is defined once, and `as monkeypatch` occurs 0 times. No
`def ` followed by any of the seven helper names was formed, and
`test_the_helpers_are_imported_not_copied` passes. `ruff check` on the file passes. S8 holds: 0 CR,
0 tab, 0 non-ASCII, no line over 100 columns.

## Agent readings (not rulings)

- **Store side.** `namespace_binding_problems` is byte-unchanged (§ Fix design). A namespace call
  assigned under a `global` or `nonlocal` declaration therefore reads "namespace name bound more
  than once". Its scope's evaluated count is 0, so it fails closed. R50-14 names loads ("scope
  resolution"), and no committed case is added for this shape (T-50-98, accept).
- **Wider than the ruling's wording (plan-check W1).** R50-14 names defaults and decorators.
  Following § Fix design, `_enclosing_parts` and `_evaluation_scope` also move keyword defaults
  and argument/return annotations to the enclosing scope. No committed must-fail case covers a
  keyword default or an annotation; the five plants cover a positional default, a lambda default,
  a decorator, `global` and `nonlocal`.

## Deviations from Plan

1. **[Rule 3 - process] Baseline re-run at clean P0.** I edited the file (Task 1's additions)
   while the first walker baseline was still running. That broke "before any edit". The tainted
   run (`45 passed in 63.23s`) is kept apart as `$SP/r50-13-walkers-p0-contaminated.txt` and not
   used. I saved the edit to `$SP/p50-13-task1-edit.py.txt`, wrote the backup's bytes back (S32;
   sha256 `6fdcdba2...1fec` confirmed, `git diff --quiet` EXIT=0, porcelain 268), and ran the
   baseline again at P0 (`45 passed in 46.49s`, the figure above). Then I wrote the saved edit back
   (sha256 `d42b6ac1...`; insertions only, `grep -c '^-[^-]'` = 0) before the RED.
2. **[Rule 1 - lint] ISC004 on the new plant constant.** `ruff check` reported ISC004 (implicit
   concatenation in a collection) for the five `NAMESPACE_CR50_C1_PLANTS` sources. This was after
   the RED and before the commit. I wrapped each source in parentheses with
   `$SP/p50-13-wrap.py`, which asserts that the `ast.literal_eval` value of the tuple is identical
   before and after. So the RED ran on a byte-different but value-identical form of the constant.
   No committed line was touched.
3. **Porcelain 269 while uncommitted.** Before the commit, porcelain read 269. The extra line was
   this plan's own ` M tests/test_run_service_store_gates.py`. It read 268 after the commit.

No stop condition was met. Every measured figure equals its pre-registered figure.

## Carried

CR50-W1..W3 are closed by plan 50-14 (R50-15). CR50-I1..I5 are carried to the Phase 51 gate under
R50-16, and 50-14's SUMMARY lists them in full.

## Threat register

T-50-92..97 and T-50-99 are enforced by the named checks above: the RED, the `evaluation` /
`declaration` / `flag` legs, the 109 / 34 / 45 runs, the `grep -c 'assert'` = 0 diff check, and
S7 plus porcelain. T-50-98 and T-50-SC are accepted, as the plan has them.

Next: plan 50-14.

## Self-Check: PASSED

- `tests/test_run_service_store_gates.py` contains `NAMESPACE_EVALUATION_SCOPE_ARMED`;
  commit `949ade9e77` exists on `planning/aa4-d8-milestone`.
