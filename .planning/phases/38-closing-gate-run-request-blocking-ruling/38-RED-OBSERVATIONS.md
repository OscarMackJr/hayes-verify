# Phase 38 RED / GREEN observations

This ledger is append-only and LF-only. It holds verbatim RED and GREEN summary lines and the
disarm-and-restore record. It holds no developer ruling.

Start: N0 = 267 (git status --porcelain | wc -l), H0 = 19dcf96036.

## 38-01 Task 1 -- RED

Command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo3_live_reachable_rule.py`

Summary line: `3 failed, 2 passed in 0.85s`

FAILED tests/test_demo3_live_reachable_rule.py::test_no_applicability_stop_is_counted_as_live_reachable
- AssertionError: assert {'reason': 'A...'value': True} == {'reason': 'A...value': False}

FAILED tests/test_demo3_live_reachable_rule.py::test_a_planted_malformed_stop_leaves_the_live_reachable_count_at_zero
- AssertionError: assert 1 == 0

FAILED tests/test_demo3_live_reachable_rule.py::test_the_stop_rule_is_load_bearing
- AssertionError: assert True is False

Passing: test_the_existing_reason_rows_still_hold, test_a_planted_malformed_stop_halts_the_writer_before_any_write.

`_reach_offenders` on the new file: `{}`. The new test file is uncommitted at this point (no commit is red).

## 38-01 Task 2 -- GREEN

Fix commit: a20fab42f41f9c2e47c26690ba0f03828361bbc0 (builder, new test file, tests/suite_shards.json).

1. `tests/test_demo3_live_reachable_rule.py` with `-rA`: `5 passed in 0.67s`; all five Task 1 node ids on PASSED lines.
2. comparison, goldens, file_hygiene, shard_partition, consumption_record files: `71 passed in 154.18s (0:02:34)`.
3. `git diff --quiet` on FIXTURE_RUN_COMPARISON .json/.md/.schema.json: EXIT=0. sha256 json `63c1234309362989051ed1f973794082ba6776960079c7b5d538fc5b08a55dcf`; md `20a3ba11ec5c617ad115a7599e2b9162689ccf7fd70104328113bddb0ad4080a`; schema `040a0318f4028880e14575d6a6a6136ec4af00e5b7b1089ddfb7e211a6e2db62`.
4. ruff on the two edited files: `All checks passed!`
5. `tests/test_lint_line_length_regression.py` after commit: `8 passed in 8.20s`.
6. reason_vocabulary intersect APPLICABILITY_CODES[:3]: `[]`.

## 38-01 Task 2 -- disarm and restore

- Backup sha256 of the builder: 4a73728b117c6ea65b8721e753641759b9e4c3c79bc4ef93a08c004538075e0c
- Disarm: `stops = []`. Node `test_no_applicability_stop_is_counted_as_live_reachable`: `1 failed in 0.29s`
  - AssertionError: assert {'reason': 'A...'value': True} == {'reason': 'A...value': False}
- Restored sha256: 4a73728b117c6ea65b8721e753641759b9e4c3c79bc4ef93a08c004538075e0c (equal to backup)
- `git diff --quiet -- tests/demo3_fixture_run_comparison_builder.py`: EXIT=0
- Re-run of the node: `1 passed in 0.23s`
