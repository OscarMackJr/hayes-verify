# Phase 21 -- RED Observations

This file collects RED-first evidence for checks in this phase that assert a behavior before the
code or schema constraint that satisfies it is believed. Sections are appended in the order the
underlying work happened; earlier sections are historical record and are not edited by later
ones.

Every command below spells `./.venv/Scripts/python.exe`. A bare `python` here analyses a sibling
worktree that shadows `hayes_verify` on the system interpreter (T-1-28, measured), so a bare-`python`
observation would be evidence about the wrong repository.

## 21-01 Task 1 -- the branch-name negative control was RED before `commit_sha` was constrained

**Context.** `tests/test_demo1a_target_contract_schema.py` (its first four tests) and
`src/hayes_verify/demo1a_contracts.py` were written together with
`schemas/demo1a_contract_defs.schema.json`'s `$defs.commit_sha` shipped, on disk, temporarily
reduced to `{"type": "string"}` -- no `pattern`, no `minLength`, no `maxLength`. Neither file was
committed in this state; the RED run below was observed and recorded, then `commit_sha` was given
its real constraints (`pattern: "^[0-9a-f]{40}$"`, `minLength: 40`, `maxLength: 40`) before Task
1's commit.

**RED command (2026-09-17):**

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    tests/test_demo1a_target_contract_schema.py
```

**RED summary line, verbatim (read from pytest's own output, never from a piped exit code):**

```
3 failed, 3 passed in 0.19s
```

**One failing assertion, verbatim.** The branch-rejection control accepted `"main"` as a
`commit_sha` because the only constraint left on the weakened definition was `"type": "string"`:

```
    @pytest.mark.parametrize("branch_name", ["main", "feature/demo1a", "refs/heads/main"])
    def test_a_target_contract_naming_a_branch_is_rejected(branch_name: str) -> None:
        document = _valid()
        document["repository"]["commit_sha"] = branch_name
        errors = c.target_contract_errors(document)
>       assert errors, f"branch name accepted: {branch_name!r}"
E       AssertionError: branch name accepted: 'main'
E       assert []

tests\test_demo1a_target_contract_schema.py:75: AssertionError
```

All three parametrized cases (`main`, `feature/demo1a`, `refs/heads/main`) failed identically; the
positive control, the load-bearing leg (already validating against the deliberately weakened
schema, so it passed trivially at this point) and the canonical-JSON test were unaffected, giving
`3 failed, 3 passed`. `commit_sha` was then restored to its real constraints and the same command
reported `6 passed in 0.13s`.

## 21-01 Task 2 -- the undeclared-key controls were RED before `additionalProperties: false` was restored

**Context.** With Task 1 committed, Task 2 appended the remaining CONTRACT-01 edge tests, the
every-object-level undeclared-key controls (T-21-03) and their load-bearing leg, the `$ref`
resolution proof, and the shared-`$defs` uniqueness sweep to
`tests/test_demo1a_target_contract_schema.py`. `schemas/demo1a_target_contract.schema.json`'s
`repository` object then had its `"additionalProperties": false` line removed by hand (a working
edit, never committed), the full test module was run, and the removal was then reverted by hand --
confirmed by `git diff --quiet -- schemas/demo1a_target_contract.schema.json; echo "EXIT=$?"`
printing `EXIT=0` before any commit.

**RED command (2026-09-17):**

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    tests/test_demo1a_target_contract_schema.py
```

**RED summary line, verbatim (read from pytest's own output, never from a piped exit code):**

```
3 failed, 21 passed in 0.22s
```

**One failing assertion, verbatim.** A `branch` field placed beside a valid `commit_sha` was
accepted once `repository.additionalProperties` was removed:

```
    def test_a_branch_field_beside_the_sha_is_rejected() -> None:
        document = _valid()
        document["repository"]["branch"] = "main"
        errors = c.target_contract_errors(document)
>       assert errors, "undeclared branch field accepted beside a valid SHA"
E       AssertionError: undeclared branch field accepted beside a valid SHA
E       assert []

tests\test_demo1a_target_contract_schema.py:240: AssertionError
```

The other two failures under the same weakened schema were
`test_every_object_level_rejects_an_undeclared_key` (accepted an injected key at the `repository`
node) and `test_every_object_schema_declares_additional_properties_false` (found the `repository`
schema node carrying no `additionalProperties` key at all). All twenty-one other tests, including
every CONTRACT-01 SHA-shape control from both tasks, were unaffected by the weakened
`repository` object and passed. After the hand-revert, the same command reported
`24 passed in 0.16s`.
