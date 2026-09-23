# Phase 26 RED observations

This file is Phase 26's record of every negative control observed failing before its production
code existed or while its check was neutralised: for each task that adds one, the command, the
test runner's own summary line, and one failing assertion verbatim.

The file is append-only, mirroring `25-RED-OBSERVATIONS.md`. A later task adds a dated
`## 26-NN Task M -- <test names>` section at the end and never edits an earlier one; each commit's
`git diff --numstat HEAD~1 -- <this file>` deleted-lines column reads `0`.

## 26-02 Task 1 -- the writer's full control battery, collection RED

Date: 2026-09-23. Executor: gsd-executor for plan 26-02, HEAD `98a6ab1ab8` before the task.

`tests/test_demo1a_assessment_package_writer.py` was created importing
`hayes_verify.demo1a_assessment_package_writer` (which does not exist yet), then run against the
tree as written.

Command:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_assessment_package_writer.py

The runner's own summary line:

    1 error in 0.35s

The collection error, verbatim:

    =================================== ERRORS ====================================
    _______ ERROR collecting tests/test_demo1a_assessment_package_writer.py _______
    ImportError while importing test module 'C:\temp\standars\hayes-verify\tests\test_demo1a_assessment_package_writer.py'.
    Hint: make sure your test modules/packages have valid Python names.
    Traceback:
    C:\Users\OMack\AppData\Local\Programs\Python\Python312\Lib\importlib\__init__.py:90: in import_module
        return _bootstrap._gcd_import(name[level:], package, level)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    tests\test_demo1a_assessment_package_writer.py:27: in <module>
        from hayes_verify import demo1a_assessment_package_writer as writer
    E   ImportError: cannot import name 'demo1a_assessment_package_writer' from 'hayes_verify' (C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py)
    =========================== short test summary info ===========================
    ERROR tests/test_demo1a_assessment_package_writer.py
    !!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!

RED is attributable entirely to the writer module being absent -- no other collection or
assertion failure is present.
