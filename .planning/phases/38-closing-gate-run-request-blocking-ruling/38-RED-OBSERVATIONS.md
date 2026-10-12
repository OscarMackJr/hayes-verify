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
