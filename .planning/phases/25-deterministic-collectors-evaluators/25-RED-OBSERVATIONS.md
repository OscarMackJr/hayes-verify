# Phase 25 RED observations

This file is Phase 25's record of every negative control observed failing before its production
code existed or while its check was neutralised: for each task that adds one, the command, the
test runner's own summary line, and one failing assertion verbatim.

The file is append-only (standing constraint per D25-06 / every Phase 25 plan). A later task adds a
dated `## 25-NN Task M -- <test names>` section at the end and never edits an earlier one; each
commit's `git diff --numstat HEAD~1 -- <this file>` deleted-lines column reads `0`.

## 25-01 Task 1 -- test_the_import_set_check_fires_on_a_planted_stray_import

Date: 2026-09-22. Executor: gsd-executor for plan 25-01, HEAD `6cdda0cb1b017b6ea43dca4ccab72399d085d3af` before the task.

`test_the_import_set_check_fires_on_a_planted_stray_import` was added to
`tests/test_demo1a_control_collectors.py`, first with no `pytest.raises` wrapper around its call to
`_assert_collector_import_set`, so it asserted the planted copy (the real module source plus one
appended stray import of `hayes_verify.demo1a_git_reader`) was allowlisted -- then run against the
tree as written.

Command:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_control_collectors.py -k "test_the_import_set_check_fires_on_a_planted_stray_import"

The runner's own summary line:

    1 failed, 4 deselected in 0.12s

The failing assertion, verbatim:

    >       assert direct == COLLECTOR_EXPECTED_FIRST_PARTY_IMPORTS, sorted(direct)
    E       AssertionError: ['hayes_verify.demo1a_evidence_acquisition', 'hayes_verify.demo1a_git_reader']
    E       assert {'hayes_verif...a_git_reader'} == frozenset({'h...acquisition'})
    E
    E         Extra items in the left set:
    E         'hayes_verify.demo1a_git_reader'

After the call was wrapped in `pytest.raises(AssertionError, match="demo1a_git_reader")`, the same
command read:

    1 passed, 4 deselected in 0.10s

## 25-01 Task 1 -- test_every_shipped_demo1a_module_is_reached_by_the_scanner (15 -> 16)

Date: 2026-09-22. Executor: gsd-executor for plan 25-01, HEAD `6cdda0cb1b017b6ea43dca4ccab72399d085d3af` before the task.

`src/hayes_verify/demo1a_control_collectors.py` was created as a skeleton (imports, `MODULE_NAME`,
`SCHEMA_VERSION`, `MODE` and a partial docstring only) while
`test_every_shipped_demo1a_module_is_reached_by_the_scanner` still pinned the module count at 15
and did not yet name `demo1a_control_collectors.py` in `expected_modules`, then run against the
tree as written.

Command:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_phase_governance.py -k test_every_shipped_demo1a_module_is_reached_by_the_scanner

The runner's own summary line:

    1 failed, 7 deselected in 0.15s

The failing assertion, verbatim:

    >       assert len(module_paths) == 15, sorted(p.name for p in module_paths)
    E       AssertionError: ['demo1a_adoption_manifest.py', 'demo1a_applicability_resolution.py', 'demo1a_checkpoint_ancestry.py', 'demo1a_contracts.py', 'demo1a_control_collectors.py', 'demo1a_evidence_acquisition.py', ...]
    E       assert 16 == 15
    E        +  where 16 = len([WindowsPath('C:/temp/standars/hayes-verify/src/hayes_verify/demo1a_adoption_manifest.py'), WindowsPath('C:/temp/stand...rol_collectors.py'), WindowsPath('C:/temp/standars/hayes-verify/src/hayes_verify/demo1a_evidence_acquisition.py'), ...])

After `expected_modules` gained `"demo1a_control_collectors.py"` and the pin was widened from `15`
to `16` (with the docstring's enumeration correspondingly widened), the same command read:

    1 passed, 7 deselected in 0.13s
