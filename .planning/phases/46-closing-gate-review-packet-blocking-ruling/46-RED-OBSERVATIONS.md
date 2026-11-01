# Phase 46 -- RED and GREEN observations

Append-only, LF-only. Pytest output verbatim. No line here is a developer ruling.

## 46-01 Task 1

RED. Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_v6_closing_gate.py`,
with `QUESTIONS_DIGEST = "0" * 64` in the test file.

Failing node `tests/test_v6_closing_gate.py::test_questions_are_pinned_neutral_and_within_tool_limits`,
on its digest assertion (every sweep assertion above it passed):

```
>       assert questions_digest() == QUESTIONS_DIGEST
E       AssertionError: assert 'df1f70d67d8d...4c0cba8aeb68b' == '000000000000...0000000000000'
tests\test_v6_closing_gate.py:190: AssertionError
FAILED tests/test_v6_closing_gate.py::test_questions_are_pinned_neutral_and_within_tool_limits
1 failed, 4 passed in 0.53s
```

Digest measured separately with `./.venv/Scripts/python.exe` over the ordered (item, header, title,
question, labels, descriptions, multiSelect) rows, `sort_keys=True`, separators `(",", ":")`:
`df1f70d67d8d9b74561d2b930837ca7769959ad8826e21d89494c0cba8aeb68b`. Its first 12 and last 13 hex digits
equal the truncated value the RED run printed. Pinned as `QUESTIONS_DIGEST`.

GREEN. Same command, after the pin and the lint fix to `tests/v6_closing_gate.py` (final file):

```
5 passed in 0.40s
```

Shard checks before the Task 1 commit. Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_v6_closing_gate.py tests/test_suite_shard_partition.py tests/test_suite_shard_six_tools.py tests/test_suite_shard_completeness.py`, with the shard-6 row and the provisional estimate row in place:

```
46 passed in 34.74s
```

## 46-01 Task 2

T-46-06, explicit base `068b5237e1` (the commit that created this plan). Command:
`git diff --quiet 068b5237e1 HEAD -- 'tests/demo3_run_request_*.py' 'tests/test_demo3_run_request_*.py' 'tests/test_demo3_debt_*.py' tests/demo3_design_gate.py tests/demo3_criteria_gate.py; echo EXIT=$?`

```
EXIT=0
```

Command:
`git status --porcelain -- 'tests/demo3_run_request_*.py' 'tests/test_demo3_run_request_*.py' 'tests/test_demo3_debt_*.py' tests/demo3_design_gate.py tests/demo3_criteria_gate.py`

```
 M tests/demo3_run_request_draft.py
```

Single-file run. Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_v6_closing_gate.py`

```
5 passed in 0.41s
```

It differs from the provisional row (`5 passed in 0.40s`), so that row's `seconds` and
`summary_line` were updated to 0.41 and the line above.

Shard checks. Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_suite_shard_partition.py tests/test_suite_shard_six_tools.py tests/test_suite_shard_completeness.py`

```
41 passed in 30.71s
```
