---
phase: 42-run-store-persistent-lifecycle
plan: 04
subsystem: run-service store
tags: [gap-closure, R2-WR42-01, R2-WR42-02, R2-WR42-03, R2-WR42-04]
requires: [42-03]
provides:
  - SC3 no-delete gate sees `from os|shutil import <mutating> [as alias]` and `os.renames`
  - private `_write_manifest`; `submit_request` is the only public manifest publisher
  - manifest schema pins `ems_authority_pin.authority_blob`
affects: [src/hayes_verify/run_service_store.py, schemas/run_service_manifest.schema.json]
key-files:
  modified:
    - tests/test_run_service_store_gates.py
    - src/hayes_verify/run_service_store.py
    - tests/test_run_service_store.py
    - tests/test_run_service_store_records.py
    - schemas/run_service_manifest.schema.json
    - tests/test_run_service_chain.py
decisions:
  - "R2-WR42-02 disarm leg is a committed in-memory test (module flag cleared through the monkeypatch fixture)"
metrics:
  completed: 2026-10-19
  tasks: 3
  commits: 3
requirements-completed: [LIFE-02]
---

# Phase 42 Plan 04: Round-2 rulings R2-WR42-01..04 Summary

The no-delete AST gate now catches `from os import unlink as kill` and `os.renames`. `write_manifest`
is private as `_write_manifest`, so `submit_request` is its only public caller. The link-check TOCTOU
is documented as accepted threat T-42-44. The manifest schema now pins `authority_blob` with a
`const`. Two agreement tests cover the schema and the hand check.

## Baseline

- N0 (`git status --porcelain | wc -l`, before Task 1): **268**
- After each commit: 268 (Task 1), 268 (Task 2), 268 (Task 3). After this SUMMARY is written,
  269: the extra path is this uncommitted SUMMARY, which the orchestrator commits.
- After each commit, `git diff --quiet -- pyproject.toml src schemas contracts .gitignore` gave
  EXIT=0. No conftest/`__init__` exists: the count printed 0.
- Process check: `ps -W | grep -i venv | grep -ic "pytho[n]"` read 1 before every run. That
  process is PID 156660,
  `.venv\Scripts\python.exe scripts/claude_hooks/guard.py`, created 2026-10-18 21:58. It is a
  stale guard-hook process, not a test run.

## Commits

| Task | Commit | Files (`git show --name-status`) |
|------|--------|----------------------------------|
| 1 R2-WR42-02 | 27958f8ea6 | M tests/test_run_service_store_gates.py |
| 2 R2-WR42-03 + R2-WR42-01 | da5c1cb18e | M src/hayes_verify/run_service_store.py; M tests/test_run_service_store.py; M tests/test_run_service_store_records.py |
| 3 R2-WR42-04 | ffc3e4c6e9 | M schemas/run_service_manifest.schema.json; M tests/test_run_service_chain.py |

## RED evidence (verbatim pytest lines)

**Task 1.** I ran both new plant ids after adding the plants and before the gate change.
Result: `2 failed in 3.55s`.

```
E       AssertionError: ('from_os_import_unlink_as_kill', [])
E       assert 'mutating import: os.unlink as kill' in []
E       AssertionError: ('os_renames', [])
E       assert 'banned call: renames' in []
```

**Task 2.** I copied the HEAD-equal backup of the store back onto disk for the run. Before the run,
`git diff --quiet` returned 0 and the backup's sha256 was 674f3276…bc130, equal to
`git show HEAD:` of the file. Afterwards I copied the edited file back; its sha256 was
72381ca7…41b1 before and after. Result: `2 failed in 0.32s`.

```
>       assert not hasattr(store, "write_manifest")
E       AssertionError: assert not True
E        +  where True = hasattr(store, 'write_manifest')
```

This is the valid RED, for `test_write_manifest_is_not_public`.
`test_the_private_manifest_writer_keeps_required_root_arguments` failed only with
`AttributeError: module 'hayes_verify.run_service_store' has no attribute '_write_manifest'`. That
is an absence, **not a valid RED**, and I do not claim it as one.

**Task 3.** I ran the tests before the schema edit. Result: `1 failed, 1 passed in 0.29s`.

```
E       AssertionError: {'authority_blob:other': (False, True, False), 'confirmed': (True, True, True)}
E         {'authority_blob:other': (False, True, False)} != {'authority_blob:other': (False, False, False)}
```

The failing leg is the schema leg: it accepts `"1"*40`. The test
`test_the_run_id_digest_binding_is_hand_stricter_than_the_schema` passed before and after the
change. It documents an existing limit, so it has no RED.

## Disarm-leg evidence (in memory only)

- **R2-WR42-02.** `test_the_mutating_import_rule_is_load_bearing` is a new committed test.
  - Armed, the `from_os_import_unlink_as_kill` plant reports `mutating import: os.unlink as kill`.
  - Disarmed, it reports no `mutating import:` problem. The test disarms by setting
    `MUTATING_IMPORT_RULE_ARMED = False` through the `monkeypatch` fixture, which is a parameter,
    not a `with ... as monkeypatch:` form.
  - It passes in the final run. No tracked file was mutated on disk.
- **R2-WR42-04.** The Task 3 RED above is the disarm of the schema `const`: without it, the schema
  leg reads True.
- **R2-WR42-03.** The Task 2 RED is against the HEAD-equal store. That file is the pre-change
  version, not a mutation.

## Verification

From `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_run_service_*.py`
(12 files), plus `tests/test_demo1a_profile_boundaries.py`, `tests/test_demo1b_consumption_record.py`
and `tests/test_lint_line_length_regression.py`:

**`282 passed in 56.66s`**. There were 0 FAILED/ERROR lines.

All of the following appear as PASSED:
- `test_the_store_offers_no_delete_and_no_overwrite`: the real store reads `[]`, as
  pre-registered.
- Both new plant ids.
- `test_the_mutating_import_rule_is_load_bearing`.
- `test_write_manifest_is_not_public`.
- `test_the_private_manifest_writer_keeps_required_root_arguments`.
- `test_the_manifest_schema_pins_the_authority_blob`.
- `test_the_run_id_digest_binding_is_hand_stricter_than_the_schema`.

Per-task verify runs:
- Task 1 gates file: 32 passed.
- Task 2 set: 97 passed.
- Task 3 set: 44 passed.
- Line-length gate: 8 passed after each task.

The ruff check ran only on edited Python files: All checks passed; already formatted.
`grep -n "def write_manifest" src/hayes_verify/run_service_store.py` found nothing.

## Deviations from Plan

1. **Added the disarm test.** Task 1 adds `test_the_mutating_import_rule_is_load_bearing` and the
   module-level flag `MUTATING_IMPORT_RULE_ARMED` to the gates file. The plan allowed "a
   module-level flag", and I committed the disarm leg as a durable in-memory test. It is
   additive: no existing assertion changed.
2. **Added `MUTATING_IMPORT_MODULES`.** It is a named tuple `("os", "shutil")`, with `shutil`
   spelled from fragments, used by the new `mutating_import_problems` helper. The helper is
   called from `record_mutation_problems`. It is additive.
3. **Shortened the schema description.** The `authority_blob` description reads "The confirmed
   blob, pinned as the builder pins it (WR42-04, R2-WR42-04)." I dropped the word "authority" so
   the line fits in 100 columns. The key already names it. Outside the two inserted lines, the
   schema is byte-identical to before.
4. **Test file read `store.__file__`.** `test_write_manifest_is_not_public` gets the store module's
   path through `store.__file__` to parse it, so it is bound to the imported module under the
   venv interpreter.
5. **Changes forced by the Q3 rename:**
   - 4 `store.write_manifest(` call sites in `tests/test_run_service_store.py`.
   - 4 call sites in `tests/test_run_service_store_records.py`.
   - `"write_manifest"` removed from `PUBLIC_FUNCTIONS`.
   - The map key `"write_manifest"` became `"_write_manifest"` in the below-root link test.

   No other existing assertion changed. No existing assertion went red at any point.

## Threat Flags

None. No new surface: T-42-44..48 cover every change.

## Self-Check: PASSED

The commits 27958f8ea6, da5c1cb18e and ffc3e4c6e9 exist on `planning/aa4-d8-milestone`. All six
listed files were modified in them.
