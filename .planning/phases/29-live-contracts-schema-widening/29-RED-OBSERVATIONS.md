# Phase 29 -- RED Observations

This file collects RED-first evidence for checks in this phase that assert a behavior before the
code or schema constraint that satisfies it exists. Sections are appended in the order the
underlying work happened; earlier sections are historical record and are not edited by later
ones.

Every command below spells `./.venv/Scripts/python.exe`. A bare `python` here analyses a sibling
worktree that shadows `hayes_verify` on the system interpreter (T-1-28, measured), so a bare-`python`
observation would be evidence about the wrong repository.

## 29-01 Task 1 -- the loader tests were RED before the module existed

**Context.** `tests/test_demo1b_contracts.py` was written in full before
`src/hayes_verify/demo1b_contracts.py` existed on disk. The RED run below was observed and
recorded before the module was written.

**RED command (2026-09-28):**

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    tests/test_demo1b_contracts.py
```

**RED summary line, verbatim (read from pytest's own output, never from a piped exit code):**

```
1 error in 0.31s
```

**One quoted error line, verbatim.** Collection failed outright because the module did not yet
exist:

```
tests\test_demo1b_contracts.py:32: in <module>
    from hayes_verify import demo1b_contracts as c
E   ImportError: cannot import name 'demo1b_contracts' from 'hayes_verify' (C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py). Did you mean: 'demo1a_contracts'?
```

**GREEN, partial by design.** After `src/hayes_verify/demo1b_contracts.py` was written, the same
command reported:

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    tests/test_demo1b_contracts.py
```

```
2 failed, 6 passed in 0.21s
```

The two failures are by design (`test_the_loaded_schemas_are_the_demo1a_contracts_read_only_plus_the_demo1b_names`
and `test_the_demo1b_schema_names_are_exactly_the_demo1b_files_on_disk`, both needing
`schemas/demo1b_live_target_contract.schema.json` to exist, which Task 2 creates):

```
E       FileNotFoundError: [Errno 2] No such file or directory: 'C:\\temp\\standars\\hayes-verify\\schemas\\demo1b_live_target_contract.schema.json'
```

The task's own `<verify>` selection, run after the module was written:

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    tests/test_demo1b_contracts.py -k "prefix or outside_the_schema or without_an_id or allowlist"
```

```
6 passed, 2 deselected in 0.17s
```
