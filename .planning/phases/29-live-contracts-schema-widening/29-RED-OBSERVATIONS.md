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

## 29-01 Task 2 -- the live target negative controls were RED against a weakened schema

**Context.** `tests/fixtures/demo1b/contracts/live_target_contract.valid.json` and
`tests/test_demo1b_live_target_contract_schema.py` (all 24 functions, 59 collected) were written
in full. `schemas/demo1b_live_target_contract.schema.json` was then written **weakened on disk**
(never committed in this state): `repository_host`, `repository_owner` and `repository_name` each
reduced to `{"type": "string"}`; `commit_sha` reduced to only its `$ref` (the tuple `allOf` const
branch dropped); and `repository`'s `"additionalProperties": false` line omitted. The root and
every other object node (`owner_approval`, `run_authorization`) kept their real constraints.

**RED command (2026-09-28), run against the weakened schema:**

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    tests/test_demo1b_live_target_contract_schema.py tests/test_demo1b_contracts.py
```

**RED summary line, verbatim (read from pytest's own output, never from a piped exit code):**

```
22 failed, 45 passed in 1.91s
```

**One failing assertion, verbatim.** A `commit_sha` naming a branch was accepted once the
tuple-const `allOf` branch was dropped from `commit_sha`:

```
    def test_a_branch_or_ref_beside_or_instead_of_the_sha_is_rejected(mutate) -> None:
        document = _valid()
        mutate(document)
        errors = c.live_target_contract_errors(document)
>       assert errors, "branch or ref accepted"
E       AssertionError: branch or ref accepted
E       assert []

tests\test_demo1b_live_target_contract_schema.py:574: AssertionError
```

The full failing set matched the plan's own pre-registration: every parametrized case of
`test_a_live_target_contract_with_any_other_tuple_value_is_rejected` for `repository_host`,
`repository_owner`, `repository_name` (all cases) and the lowercase-hex `commit_sha` case (7
cases, as pre-registered "at least 7"); the matching `test_each_tuple_const_is_load_bearing`
cases; `test_a_url_spelled_repository_is_rejected`; three of four
`test_a_trailing_newline_in_a_tuple_value_is_rejected` cases (`repository_host`,
`repository_owner`, `repository_name` -- `commit_sha`'s own `minLength`/`maxLength` in the shared
`$defs` closes that one independently of this weakening); the `branch`-key case of
`test_a_branch_or_ref_beside_or_instead_of_the_sha_is_rejected`;
`test_every_object_level_rejects_an_undeclared_key` and
`test_the_undeclared_key_ban_is_load_bearing[path1]` (the `repository` level only -- the root
level, deliberately left unweakened, passed both);
`test_every_object_schema_declares_additional_properties_false` and
`test_the_additional_properties_sweep_fires_on_a_planted_open_object`. Two further tests also
went RED as a direct, expected consequence of the same weakening rather than being separately
pre-registered: `test_every_pinned_value_equals_the_phase_27_gate_record_at_the_ruling_commit`
and `test_the_pinned_value_check_fires_on_a_tampered_record_or_schema`, both because
`_pinned_value_problems` reads the same three repository consts and the `commit_sha` tuple const
the weakening removed (`"schema: missing pointer HOST_POINTER"` etc.).

**GREEN.** After the schema was rewritten to the full shape (three repository consts restored,
`commit_sha`'s tuple `allOf` branch restored, `repository`'s `"additionalProperties": false`
restored), the same command reported:

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    tests/test_demo1b_live_target_contract_schema.py tests/test_demo1b_contracts.py
```

```
67 passed in 1.51s
```
