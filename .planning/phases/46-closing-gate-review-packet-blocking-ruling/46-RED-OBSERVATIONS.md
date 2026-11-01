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

## 46-02 Task 1

RED. Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_v6_closing_gate.py`,
over a first draft of `tests/v6_closing_gate.py` with four checks absent: the header without the
two SGATE-02 / D46-03 statements, `checkpoint_state` without the misplaced-ruling-line reading,
`record_problems` without the carriage-return check, `write_skeleton` without its refusal.
Each test failed on its own assertion:

```
>           assert header.count(statement) == 1, statement
E           AssertionError: No answer starts or prepares a run, edits CLAUDE.md or changes the transport allowlist.
E           assert 0 == 1
>       assert g.checkpoint_state(in_header) == "PERFORMED"
E       AssertionError: assert 'NOT_PERFORMED' == 'PERFORMED'
>           assert problem in g.record_problems(form), label
E           AssertionError: a carriage return
E           assert 'record: carriage return present' in []
>       with pytest.raises(g.RulingPresentError):
E       Failed: DID NOT RAISE <class 'v6_closing_gate.RulingPresentError'>
FAILED tests/test_v6_closing_gate.py::test_the_skeleton_header_carries_every_pinned_statement
FAILED tests/test_v6_closing_gate.py::test_checkpoint_state_is_not_performed_until_a_ruling_exists
FAILED tests/test_v6_closing_gate.py::test_a_damaged_record_reads_malformed
FAILED tests/test_v6_closing_gate.py::test_the_skeleton_writer_refuses_to_overwrite_a_ruling
4 failed, 6 passed in 0.66s
```

An earlier RED run over the same draft failed the state test sooner, on a real defect: the header
named the ruling heading in backticks, so the skeleton held `### Developer Ruling` 15 times, not
14. The header now says "the body under its Developer Ruling heading". That run:

```
E       AssertionError: assert 15 == 14
4 failed, 6 passed in 0.70s
```

The import check (`test_the_gate_module_imports_nothing_network_capable`) was already clean over
the module. Its RED is the same `import_problems` call over a copy of the module with
`import urllib.request` appended under a temporary root, asserted `== []` by a scratchpad script
run with `./.venv/Scripts/python.exe`:

```
AssertionError: ['v6_closing_gate.py: network-capable import urllib']
```

The test keeps that planted copy as its own negative control.

GREEN. Same command, final module:

```
10 passed in 0.58s
```

Acceptance one-liner: `[] NOT_PERFORMED 14 False`.
