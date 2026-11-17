---
phase: 48-entry-seal-path
plan: 01
subsystem: run-service entry seal path
status: complete
tags: [hseal, d48-01, d48-02, d48-03, d48-04, d48-06, r48-07]
requires: []
provides:
  - "_pre_publish_problem and the Design B _run_opened (D48-01, D48-02, D48-03 half 1)"
  - "main's guard: SVC_COMMAND_RAISED_UNEXPECTEDLY, EXIT_COMMAND_RAISED = 36 (D48-03 half 2)"
  - "run() ledger union (D48-06)"
  - "the single HSEAL-07 crash-matrix pin commit aea8725498"
affects:
  - tests/test_run_service_duplicate.py (R48-07 set-up change)
key-files:
  created: []
  modified:
    - src/hayes_verify/run_service_entry.py
    - tests/test_run_service_duplicate.py
    - tests/test_run_service_retained_seal.py
    - tests/test_run_service_entry.py
    - tests/test_run_service_entry_gates.py
    - tests/test_run_service_ledger.py
    - tests/test_run_service_command.py
    - tests/test_run_service_single_use.py
    - tests/test_run_service_resume.py
    - tests/test_run_service_crash_matrix.py
decisions:
  - "R48-07 (developer): F5-style stale-read stand-in for the duplicate load-bearing leg; no assertion change"
metrics:
  completed: 2026-11-04
  tasks_completed: 3
  tasks_total: 3
requirements-completed: [HSEAL-02, HSEAL-05, HSEAL-06]
---

# Phase 48 Plan 01: Entry Seal Path Summary

The fresh-run seal path now checks the package's binding before publish. This is a
`_pre_publish_problem` raise into the existing ASSEMBLY_REFUSED seal (D48-01, D48-02), so there is
no new site and no new cause code. With Design B, the coded seals sit in a sibling handler or the
`else:` clause (D48-03 half 1, R48-04). `main`'s guard answers an escaping exception with one
envelope, SVC_COMMAND_RAISED_UNEXPECTEDLY, exit 36 (D48-03 half 2). `run()` unions a frozenset
`consumed_ids` with a fresh ledger read (D48-06). Every `tests/test_run_service_*.py` reads 1363
passed, 0 failed. An agent wrote this record; it rules on nothing.

The plan stopped once, at Task 1 (D), and resumed under the developer's ruling R48-07 (see
Deviations).

## N0 and baseline

- `N0` = 268. After every commit the porcelain count was 268 plus this uncommitted SUMMARY, so 269.
  The SUMMARY is the orchestrator's to commit.
- After each commit:
  - `git diff --quiet -- pyproject.toml src schemas contracts .gitignore` printed `EXIT=0`;
  - the conftest/`__init__` count was 0;
  - STATE.md, ROADMAP.md and REQUIREMENTS.md had no diff;
  - `sha256sum CLAUDE.md` printed `0555b210993a59cbdf2af2c248f449beafb569dac78bc742e3285ca30a7d3ee2`;
  - `CLAUDE.md` and `tests/demo3_run_request_draft.py` both showed ` M` and were never staged.
- `git diff --quiet 4fb4473fe3 HEAD -- schemas docs pyproject.toml .gitignore tests/suite_shards.json`
  printed `EXIT=0`.
- The interpreter check (T-48-10) printed `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`.

## Commits

| Commit | Subject | Files |
|---|---|---|
| `3df70246c3` | fix(48-01): seal the fresh run's binding refusal before publish, keep coded causes, guard main (D48-01..04, D48-06) | `src/hayes_verify/run_service_entry.py` |
| (`255c72dee5`, the orchestrator's) | docs(48): record the developer's ruling R48-07 | `48-RULINGS-EXECUTE.md` |
| `2cb1f71102` | test(48-01): stale-read stand-in for the duplicate load-bearing leg (R48-07) | `tests/test_run_service_duplicate.py` |
| `9d0cf6312e` | test(48-01): pin the pre-publish refusal, coded-cause preservation and the single envelope (HSEAL-01..03, F1-F3) | the 5 Task 2 files |
| `aea8725498` | test(48-01): move the seal pin once, guard T-44-136, pin the ledger union (HSEAL-05..07, F4, F5, F9) | the 3 Task 3 files. **This is the HSEAL-07 pin commit.** |

Pin-commit check: a grep over each 48-01 commit's crash-matrix diff for the pin-table lines found
0 in `3df70246c3`, `2cb1f71102` and `9d0cf6312e`, and 18 in `aea8725498`. The
`== pinned == expected == 14` check occurs once and is unchanged.

## Rehearsal (Task 1 (A)), before any repository edit

`$SP/exec4801-build-copy.py` made 14 exact-once replacements over the HEAD bytes, giving
`$SP/plan48-01-entry.py`. That copy was then written byte-for-byte to the repository file (sha256
`a401c1b027d298f12b3da79aa4ea148f3489ed7ef6dedd03ba53e908a2a4602e`).
`$SP/plan48-01-rehearse-before.txt`:

```
== src/hayes_verify/run_service_entry.py
   lines=1964 cr=0 tabs=0
r1 _existing_run: ['terminal.SVC_RESUME_AUTHORIZATION_REFUSED', 'terminal.SVC_RESUME_INPUT_CHANGED', 'terminal.SVC_RESUME_AUTHORIZATION_REFUSED', 'None', None, None]
r1 _run_opened: ['code', 'terminal.SVC_RESUME_AUTHORIZATION_REFUSED', 'terminal.SVC_BOUND_FILES_CHANGED_DURING_RUN', 'terminal.SVC_FIXTURE_ASSEMBLY_REFUSED', 'terminal.SVC_BOUND_FILES_CHANGED_DURING_RUN', 'terminal.SVC_PACKAGE_PUBLISH_REFUSED', 'None', 'terminal.SVC_RUN_RAISED_UNEXPECTEDLY']
r1 total: 14
r2 handler_profile: {'exception': 2, 'base': 0, 'bare': 0}
r3 exit values: (0, 30, 31, 32, 33, 34, 35)
r4 except Exception: {'module': 2, '_run_opened': 1, 'run': 0, '_verified_rebuild': 1, 'main': 0}
r5 coded seals in Exception-try bodies: ['_run_opened:2', '_run_opened:3', '_run_opened:4', '_run_opened:5', '_run_opened:6']
r6 max line length: 100
r7 compiles: True
r8 discovery hits: []
r8 outcome hits: []
== .../scratchpad/plan48-01-entry.py
   lines=2026 cr=0 tabs=0
r1 _existing_run: ['terminal.SVC_RESUME_AUTHORIZATION_REFUSED', 'terminal.SVC_RESUME_INPUT_CHANGED', 'terminal.SVC_RESUME_AUTHORIZATION_REFUSED', 'None', None, None]
r1 _run_opened: ['code', 'terminal.SVC_RESUME_AUTHORIZATION_REFUSED', 'terminal.SVC_BOUND_FILES_CHANGED_DURING_RUN', 'terminal.SVC_FIXTURE_ASSEMBLY_REFUSED', 'terminal.SVC_RUN_RAISED_UNEXPECTEDLY', 'terminal.SVC_BOUND_FILES_CHANGED_DURING_RUN', 'terminal.SVC_PACKAGE_PUBLISH_REFUSED', 'None']
r1 total: 14
r2 handler_profile: {'exception': 3, 'base': 0, 'bare': 0}
r3 exit values: (0, 30, 31, 32, 33, 34, 35, 36)
r4 except Exception: {'module': 3, '_run_opened': 1, 'run': 0, '_verified_rebuild': 1, 'main': 1}
r5 coded seals in Exception-try bodies: []
r6 max line length: 100
r7 compiles: True
r8 discovery hits: []
r8 outcome hits: []
```

Every figure equals its expected value. The rehearsal over the committed repository file
(`plan48-01-rehearse-after.txt`, re-run at the end) prints the copy's r1-r5 exactly; the digests
of both outputs are identical.

Further Task 1 checks:
- `ruff check` on the src file: clean.
- `grep -c SVC_COMMAND_RAISED_UNEXPECTEDLY` printed 5.
- `globals()["_pre_publish_problem"]` occurs on one line, :1559, inside `_run_opened`.
- `is_success_shaped` is False for the code, the code is 31 characters long, and `exit_code_of`
  maps it to 36.

## Pre-registered vs observed red sets

**Task 1 (D), at `3df70246c3`.**
- Superset re-derivation (`plan48-01-redset.py` over P0's crash matrix): 122 test functions, 8
  ordinal readers, 36 `_run_sealing` drivers, 1 T5, union 40. Compared with the plan's list:
  `NAMES_IDENTICAL`.
- Observed: `58 failed, 1281 passed in 700.51s`.
  - Outside the crash matrix, the 8 predicted ids failed, plus one unpredicted id:
    `tests/test_run_service_duplicate.py::test_the_duplicate_check_is_load_bearing`, at :393.
    That was the STOP, resolved by R48-07.
  - In the crash matrix, 49 nodes in 12 functions failed, all inside the 40. Both must-be-red
    functions failed.

Crash-matrix failing nodes by category, with each first assertion:

| Category | Nodes | First assertion |
|---|---|---|
| F4 (T5) | 1 | `sealed = _run(...)` raises `KeyError: 'planted uncoded error'` (the fresh run now escapes) |
| F9 (pin) | 1 | `test_every_seal_call_site_is_pinned_and_named`: `EXPECTED_SEAL_CALL_SITES` mismatch |
| F5 (race journals) | 33 | `('race', ['000001-SVC_AUTHORIZATION_ALREADY_CONSUMED.json'])` (:2402); rows 57-60 in 4 row tests, 16 nodes: `DID NOT RAISE SimulatedCrash` (:2456); the completeness and sibling tests: race boundary mismatch (:3652) |
| F5/F9 | 14 | the sited-plant tests: race mismatch (:3689), or `[] == ['race']` / `['raised']` (no phantom at the old ordinal; :3680, :4604); the extra completeness test (4 nodes) |

**Resume prediction (`$SP/exec4801-predicted-resume.txt`), registered at `255c72dee5` before any
edit; every figure matched:**

| Run | Predicted | Observed |
|---|---|---|
| duplicate file after the R48-07 edit (`exec4801-dup.txt`) | 13 passed | `13 passed in 14.55s` |
| Task 2 five files (`r48-01-t2.txt`) | 111 passed (9/45/16/21/20) | `111 passed in 34.82s`; per file 9/45/16/21/20 |
| crash matrix alone (`r48-01-cm.txt`) | 691 passed | `691 passed in 294.14s (0:04:54)` |
| Task 3 three files (`r48-01-t3.txt`) | 744 passed | `744 passed in 315.60s (0:05:15)` |
| all run-service files (`r48-01-all.txt`) | 1363 passed | `1363 passed in 3337.48s (0:55:37)` |

`tests/test_run_service_pins.py` passes in the all-run (6 PASSED, 0 failed), so the 45 certified
files are byte-unchanged.

## Every pytest summary line

| Run | Final line |
|---|---|
| Task 1 (D) red set | `58 failed, 1281 passed in 700.51s (0:11:40)` |
| R48-07 duplicate file | `13 passed in 14.55s` |
| Task 2 five files | `111 passed in 34.82s` |
| Task 2 RED legs (scratch, expected to fail) | `3 failed in 10.61s` |
| line length after Task 2 | `8 passed in 5.60s` |
| crash matrix alone | `691 passed in 294.14s (0:04:54)` |
| Task 3 RED legs (scratch, expected to fail) | `5 failed in 13.10s` |
| Task 3 three files | `744 passed in 315.60s (0:05:15)` |
| all run-service files | `1363 passed in 3337.48s (0:55:37)` |
| line length after Task 3 | `8 passed in 3.18s` |

The all-run took 3337 s against 700 s for the red run over the same files plus 24 items. This is
recorded as an observation. Nothing else was running (`ps` count 0 before launch).

## RED evidence for each new load-bearing leg (S9; in memory, never on disk)

Each disarm was applied with the *armed* assertion in place, from scratch test files outside the
repository (`$SP/exec4801_red_legs.py`, `$SP/exec4801_red_legs_t3.py`). Each failed for its own
reason:

| Leg | Disarm | Failure |
|---|---|---|
| `test_the_pre_publish_binding_check_is_load_bearing` | `_pre_publish_problem` returns None | `assert [WindowsPath('.../runs/SVC-fce1.../package.jso...')] == []` (the package is back) |
| `test_the_coded_seal_placement_rule_is_load_bearing` | `else:` folded into the broad try body | `assert ['_run_opened:5', ..., '_run_opened:7'] == []` |
| `test_the_command_guard_is_load_bearing` | `main` compiled without its guard | `KeyError: 'planted second failure'` propagates (after `RuntimeError: planted uncoded error`) |
| `test_the_ledger_union_is_load_bearing` | stale `store.read_consumed_ids` | envelope `SVC_RESUME_AUTHORIZATION_REFUSED`, not `REQUEST_JOURNALED` |
| `test_each_moved_run_opened_seal_site_is_load_bearing` [raised, bound_changed, package_refused, resume] | site at ordinal 4/5/6/7 returns a bare envelope | `unexpected row raised 1 terminal.json before` (and the same for bound_changed and package_refused, and `resume 6 terminal.json before`) |

## F-items made (R48-02), with renames

- **F1:** `test_the_next_invocation_after_an_outer_record_refusal_is_not_intact` renamed to
  `test_the_next_invocation_after_an_outer_record_refusal_is_a_failed_duplicate`. It now asserts
  RUN_EXISTS, FAILED, ASSEMBLY_REFUSED, exit 31, and store bytes unchanged. `NOT_INTACT` was
  removed as unused, and the module docstring's residue bullet was replaced. The old name greps 0;
  the new name greps 1.
- **F2:** in `test_a_sealed_builder_refusal_leaves_no_package_beside_a_failed_record`, only the
  disarmed leg changed. It now asserts:
  - `pytest.raises(ValueError)`;
  - `package.json` equals the golden bytes;
  - no `terminal.json`;
  - the last event is `0006-EVALUATING.json`.
- **F3:** `test_run_service_ledger.py:635` changed from `== 2` to `== 3`. The diff from P0 is
  exactly that one line.
- **F4:** T5 renamed to `test_a_fault_after_the_package_publish_never_seals_raised` and rewritten
  per research § 7:
  - the fresh run escapes with KeyError, with no terminal record, the last event EVALUATING and
    the package present;
  - the next invocation is SEALED, exit 0, and publishes `["terminal.json", "0007-SEALED.json"]`,
    with the package unchanged;
  - a duplicate is RUN_EXISTS, SEALED, exit 0, with nothing written;
  - `D48_04_NEXT_CRASHES` = `(1, "after")`, `(2, "before")`. Each crash leg finishes by appending
    exactly `["0007-SEALED.json"]` and ends with the store byte-identical to the uncrashed one.

  `R44_110_RAISED`, `R44_110_CRASHES` and `R44_110_PUBLISHES` were removed; a grep found no other
  reader. The old name greps 0; the new name greps 1.
- **F5:** stale-read stand-ins, set-up only:
  - `single_use` sc3 test (a `pytest.MonkeyPatch()` undone in `finally`);
  - the two `resume` race tests (via `_stale_run`);
  - crash matrix `_run_sealing`, for `empty_consumed` paths, with `REAL_READ_CONSUMED_IDS` restored
    in `finally`.

  `git diff -U0 P0 HEAD -- <file> | grep '^-.*assert' | wc -l` prints 0 for both `resume` and
  `single_use`.
- **F9:** `EXPECTED_SEAL_CALL_SITES["_run_opened"]`, `SEAL_CALL_SITE_SOURCES`, `SEAL_PLANT_SITES`
  (raised 4, bound_changed 5, package_refused 6) and `EXTRA_SEAL_PLANT_SITES["resume"]` (7) were
  set to the Design B target. The total stays 14, and the `_existing_run` list and every plant key
  are unchanged.
- **Table changes (D48-03):** the exit table grows to 8 entries (`entry.py` synthetic case,
  `EXIT_COMMAND_RAISED`, `entry_codes`). `ENTRY_EXIT_VALUES` gains 36, the disjointness set gains
  36, and the handler profile goes from 2 to 3.

## Items added (24) and the shard-6 floor

- **Task 2 (14):**
  - retained_seal 4: `test_a_retained_binding_refusal_leaves_no_package_beside_its_record`,
    `test_the_pre_publish_binding_check_is_load_bearing`,
    `test_a_fixture_only_package_whose_corpus_differs_is_failed_before_publish`,
    `test_a_fixture_only_binding_refusal_replays_as_stop_differs`;
  - entry 5: `test_a_failure_in_each_coded_seal_is_never_recoded_raised` × 5;
  - entry_gates 2: `test_no_coded_seal_sits_in_a_try_body_that_catches_exception`,
    `test_the_coded_seal_placement_rule_is_load_bearing`;
  - command 3: `test_a_failure_escaping_run_prints_one_envelope` × 2,
    `test_the_command_guard_is_load_bearing`.
- **Task 3 (10):**
  - single_use 3: `test_a_stale_consumed_set_journals_a_spent_authorization`,
    `test_the_ledger_union_is_load_bearing`,
    `test_a_ledger_refusal_in_run_answers_33_and_writes_nothing`;
  - resume 3: `test_a_failure_in_each_existing_run_seal_is_never_recoded_raised` × 3;
  - crash matrix 4: `test_each_moved_run_opened_seal_site_is_load_bearing` × 4.
- Every one has a PASSED line.
- Shard-6 AST floor: **1616**, within the bounds of at most 1626 and at most 1735 (recorded 1735,
  so the headroom is 119).
- R48-06 is pinned: the replay findings equal `(REPLAY_STOP_DIFFERS,)`.

## Deviations

1. **[R48-07, developer ruling] Duplicate load-bearing leg.**
   - The Task 1 (D) red-set run failed
     `tests/test_run_service_duplicate.py::test_the_duplicate_check_is_load_bearing`, which the
     prediction did not contain. Its disarmed leg reruns a stale `consumed_ids=frozenset()`; under
     D48-06 that is journaled `SVC_AUTHORIZATION_ALREADY_CONSUMED` instead of refused
     `STORE_RECORD_EXISTS`.
   - The executor stopped, and the developer ruled R48-07 "F5-style stand-in (Recommended)"
     (`48-RULINGS-EXECUTE.md`, committed `255c72dee5`).
   - Made in `2cb1f71102`, alone:
     - the disarmed `_run` is wrapped in a stale `store.read_consumed_ids` stand-in for that call
       only;
     - no assertion changed (`git diff -U0 ... | grep -c '^-.*assert'` printed 0; numstat 8 added,
       1 removed);
     - the file now passes, 13 passed.
   - The commit is separate, so the Task 2 and Task 3 commits each still list exactly their planned
     files.
2. **Pointer drift.** The plan's line pointers into the HEAD file were 1-2 lines off (for example
   `envelope = run(` at :1947). The file was byte-identical to P0, and every structural figure
   matched.
3. **Edit method.** The rehearsed copy's bytes, and the prepared Task 2 and 3 scripts, were applied
   instead of individual Edit calls, so the committed text is exactly the rehearsed and dry-run
   text. Both scripts were re-dry-run on fresh copies at `255c72dee5` before being applied (every
   replacement matched once, no line over 100, ruff clean).
4. **`main` guard comment.** The plan's noqa text would exceed 100 columns. It is split into a
   comment line above `try:` and `# noqa: BLE001 -- D48-03: one envelope, never a traceback`.
5. **Moved-site leg wording.** The plan says the disarmed rows name "a missing `terminal.json`
   row". `seal_matrix_problems` reports an unpublished boundary as
   `unexpected row <path> <i> terminal.json <side>`, so the test asserts that some problem names
   `terminal.json`. The resume leg asserts that the clean run's publishes equal
   `EXPECTED_BOUNDARIES[:9]`, so they stop before `terminal.json`.
6. **One stray shell.** A command with a stray `cat > /dev/null` blocked on stdin before the Task 3
   script ran. Its own processes were ended, `git diff --numstat` confirmed no file had changed,
   and the step was re-run.

## Known Stubs

None.

## Threat Flags

None beyond the plan's register. The only new I/O is D48-06's `store.read_consumed_ids` call
(T-48-05).

## Script: `$SP/plan48-01-rehearse.py` (sha256 63cd01bd0d1ae9d805b4a1a96e0b1d0b5348501a838407a66e7512b4ff6b0a77)

```python
"""Plan 48-01 rehearsal: measure an entry-module text by AST (r1-r7, plus r8 token sweeps).

Usage (from the repository root):
    ./.venv/Scripts/python.exe <this file> <entry.py> [<entry.py> ...]

r1  `globals()["_seal"]` call sites per top-level function, source order, unparsed reason_code
    (the logic of `_seal_call_sites` in tests/test_run_service_crash_matrix.py), and the total
r2  `handler_profile` (imported from tests.test_run_service_entry_gates)
r3  the `exit_bindings` value tuple (imported from the same module)
r4  `except Exception` handler counts (the logic of `_exception_handlers` in
    tests/test_run_service_ledger.py): module, `_run_opened`, `run`, `_verified_rebuild`, `main`
r5  the coded-seal placement rule: every `_seal` call whose reason_code is not
    `terminal.SVC_RUN_RAISED_UNEXPECTEDLY` lying anywhere in the body of an `ast.Try` that has a
    handler catching the name `Exception`, as `function:ordinal`
r6  the maximum physical line length
r7  `compile()` succeeds
r8  discovery/outcome token hits (imported sweeps of the entry gates module)
"""

from __future__ import annotations

import ast
import sys
from pathlib import Path

sys.path.insert(0, str(Path.cwd()))
sys.path.insert(0, str(Path.cwd() / "tests"))

from tests.test_run_service_entry_gates import (  # noqa: E402
    discovery_token_hits,
    exit_bindings,
    handler_profile,
    outcome_token_hits,
)

RAISED = "terminal.SVC_RUN_RAISED_UNEXPECTEDLY"


def _is_seal_call(node: ast.AST) -> bool:
    return (
        isinstance(node, ast.Call)
        and isinstance(node.func, ast.Subscript)
        and isinstance(node.func.value, ast.Call)
        and isinstance(node.func.value.func, ast.Name)
        and node.func.value.func.id == "globals"
        and isinstance(node.func.slice, ast.Constant)
        and node.func.slice.value == "_seal"
    )


def _reason(call: ast.Call) -> str | None:
    reason = None
    for keyword in call.keywords:
        if keyword.arg == "reason_code":
            reason = ast.unparse(keyword.value)
    return reason


def _seal_calls(function: ast.AST) -> list[ast.Call]:
    calls = [node for node in ast.walk(function) if _is_seal_call(node)]
    calls.sort(key=lambda call: (call.lineno, call.col_offset))
    return calls


def seal_sites(tree: ast.Module) -> dict[str, list[str | None]]:
    sites: dict[str, list[str | None]] = {}
    for node in tree.body:
        if isinstance(node, ast.FunctionDef):
            calls = _seal_calls(node)
            if calls:
                sites[node.name] = [_reason(call) for call in calls]
    return sites


def _catches_exception(handler: ast.ExceptHandler) -> bool:
    caught = handler.type
    nodes = caught.elts if isinstance(caught, ast.Tuple) else [caught]
    return any(isinstance(node, ast.Name) and node.id == "Exception" for node in nodes)


def coded_seals_in_exception_try_bodies(tree: ast.Module) -> list[str]:
    found: set[str] = set()
    for function in tree.body:
        if not isinstance(function, ast.FunctionDef):
            continue
        ordinals = {id(call): index for index, call in enumerate(_seal_calls(function))}
        for node in ast.walk(function):
            if not isinstance(node, ast.Try):
                continue
            if not any(_catches_exception(handler) for handler in node.handlers):
                continue
            for statement in node.body:
                for inner in ast.walk(statement):
                    if _is_seal_call(inner) and _reason(inner) != RAISED:
                        found.add(f"{function.name}:{ordinals[id(inner)]}")
    return sorted(found, key=lambda item: (item.split(":")[0], int(item.split(":")[1])))


def _exception_handlers(node: ast.AST) -> list[ast.ExceptHandler]:
    return [
        inner
        for inner in ast.walk(node)
        if isinstance(inner, ast.ExceptHandler)
        and isinstance(inner.type, ast.Name)
        and inner.type.id == "Exception"
    ]


def measure(path: Path) -> None:
    raw = path.read_bytes()
    text = raw.decode("utf-8")
    tree = ast.parse(text)
    print(f"== {path.as_posix()}")
    print(f"   lines={text.count(chr(10))} cr={raw.count(b'\r')} tabs={text.count(chr(9))}")
    sites = seal_sites(tree)
    total = 0
    for name, reasons in sites.items():
        total += len(reasons)
        print(f"r1 {name}: {reasons}")
    print(f"r1 total: {total}")
    print(f"r2 handler_profile: {handler_profile(path)}")
    print(f"r3 exit values: {tuple(value for _name, value in exit_bindings(path))}")
    functions = {node.name: node for node in tree.body if isinstance(node, ast.FunctionDef)}
    counts = {"module": len(_exception_handlers(tree))}
    for name in ("_run_opened", "run", "_verified_rebuild", "main"):
        counts[name] = len(_exception_handlers(functions[name]))
    print(f"r4 except Exception: {counts}")
    print(f"r5 coded seals in Exception-try bodies: {coded_seals_in_exception_try_bodies(tree)}")
    print(f"r6 max line length: {max(len(line) for line in text.split(chr(10)))}")
    try:
        compile(text, str(path), "exec")
        compiled = True
    except SyntaxError:
        compiled = False
    print(f"r7 compiles: {compiled}")
    print(f"r8 discovery hits: {discovery_token_hits([path])}")
    print(f"r8 outcome hits: {outcome_token_hits([path])}")


if __name__ == "__main__":
    for argument in sys.argv[1:]:
        measure(Path(argument))
```

## Script: `$SP/plan48-01-redset.py` (sha256 a79cd8b7634da52ccbb9ec4f68a76d34425b7f709eaf4f8b0cd7a455e365e7cb)

```python
"""Plan 48-01 Task 1 (D): re-derive the crash-matrix red superset over a crash-matrix text.

Usage: ./.venv/Scripts/python.exe <this file> <crash_matrix.py>
(feed it `git show 4fb4473fe3:tests/test_run_service_crash_matrix.py` saved to a scratch file)

Static rule (48-01-PLAN.md, Pre-registered ground truth, W3): a module-level `test_` function is
in the superset when its transitive closure over module-level names reaches one of the ordinal
readers' tables (EXPECTED_SEAL_CALL_SITES, SEAL_CALL_SITE_SOURCES, SEAL_PLANT_SITES,
EXTRA_SEAL_PLANT_SITES; F9) or `_run_sealing` (F5), or it is T5 (F4). Edges: every `ast.Name`
id inside a module-level def (decorators included) or a module-level assignment that names
another module-level binding.
"""

from __future__ import annotations

import ast
import sys
from pathlib import Path

ORDINAL_TABLES = (
    "EXPECTED_SEAL_CALL_SITES",
    "SEAL_CALL_SITE_SOURCES",
    "SEAL_PLANT_SITES",
    "EXTRA_SEAL_PLANT_SITES",
)
DRIVER = "_run_sealing"
T5 = "test_a_raised_seal_beside_its_package_finishes_under_r44_110"


def bindings(tree: ast.Module) -> dict[str, list[ast.AST]]:
    found: dict[str, list[ast.AST]] = {}
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            found.setdefault(node.name, []).append(node)
        elif isinstance(node, ast.Assign):
            for target in node.targets:
                for name in ast.walk(target):
                    if isinstance(name, ast.Name):
                        found.setdefault(name.id, []).append(node)
        elif isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
            found.setdefault(node.target.id, []).append(node)
    return found


def closure(start: str, edges: dict[str, set[str]]) -> set[str]:
    seen = {start}
    stack = [start]
    while stack:
        for name in edges.get(stack.pop(), ()):
            if name not in seen:
                seen.add(name)
                stack.append(name)
    return seen


def main() -> None:
    tree = ast.parse(Path(sys.argv[1]).read_text(encoding="utf-8"))
    defined = bindings(tree)
    edges: dict[str, set[str]] = {}
    for name, nodes in defined.items():
        used: set[str] = set()
        for node in nodes:
            used |= {
                inner.id
                for inner in ast.walk(node)
                if isinstance(inner, ast.Name) and inner.id in defined and inner.id != name
            }
        edges[name] = used
    tests = [
        node.name
        for node in tree.body
        if isinstance(node, ast.FunctionDef) and node.name.startswith("test_")
    ]
    ordinal, driver, t5 = set(), set(), set()
    for test in tests:
        reach = closure(test, edges)
        if reach & set(ORDINAL_TABLES):
            ordinal.add(test)
        if DRIVER in reach:
            driver.add(test)
        if test == T5:
            t5.add(test)
    union = ordinal | driver | t5
    print(f"test functions: {len(tests)}")
    print(f"ordinal readers (F9): {len(ordinal)}")
    print(f"_run_sealing drivers (F5): {len(driver)}")
    print(f"T5 (F4): {len(t5)}")
    print(f"union: {len(union)}")
    for test in sorted(union):
        tags = [tag for tag, group in (("F4", t5), ("F5", driver), ("F9", ordinal)) if test in group]
        print(f"{test} {'/'.join(tags)}")


if __name__ == "__main__":
    main()
```

## Self-Check

- FOUND: commits 3df70246c3, 2cb1f71102, 9d0cf6312e, aea8725498 (`git log --oneline`).
- FOUND: every modified file listed in key-files.
- Every run's final line is quoted above, read from its output file.

## Self-Check: PASSED
