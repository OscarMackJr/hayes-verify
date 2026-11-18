---
phase: 54-nyquist-validation-of-phases-48-51
plan: 02
subsystem: tests
tags: [knyq-01, gap-tests, load-bearing]
requires: [54-01]
provides: [N1/N1L store line pins at the 49-02 commit, N2/N2L Phase 51 record]
affects: [54-04, 55]
key-files:
  created: []
  modified:
    - tests/test_run_service_store_gates.py
    - tests/test_suite_shard_six_tools.py
requirements-completed: []
duration: gsd-executor, about 6 min
completed: 2026-11-18
---

# Phase 54 Plan 02: two gap tests with load-bearing companions (D54-02, R54-05) Summary

Written by the orchestrator after 54-08; facts from the executor's report, re-checked by the orchestrator.

- PLAN_BASE `1c29567700`.
- `58c4b44f74` -- `tests/test_run_service_store_gates.py` +56/-0, one hunk:
  `test_the_49_02_commit_kept_the_three_cited_store_lines` (reads `run_service_store.py` lines 167/200/317 at
  `efe8c02366` and its parent through a function-local import of the git reader) and
  `test_the_cited_store_line_check_is_load_bearing` (in-memory `monkeypatch.setitem` disarm,
  `pytest.raises(AssertionError, match=...)`). `2 passed in 20.37s`; collected 125 -> 127.
- `b3eb34fd2f` -- `tests/test_suite_shard_six_tools.py` +70/-0, one hunk:
  `test_the_phase_51_record_holds_six_shards_at_one_commit_and_the_thirteen` and
  `test_the_phase_51_record_check_is_load_bearing`. `2 passed in 0.56s`; collected 40 -> 42.
- Gates (background): `15 passed in 70.92s (0:01:10)` (the four tests, the partition pair, the consumption-record
  sweep, the line-length regression gate). AST floors 783 (shard-2) / 1732 (shard-6) against recorded 1493 / 1735
  (shard-6 headroom now 3). `tests/suite_shards.json` blob unchanged (`4ba61aed...`); ruff clean on both files.
- Orchestrator re-check: numstat 56/0 and 70/0; src, schemas, suite_shards.json, .gitignore unchanged; porcelain 268.

## Deviations

- `tests/test_suite_shard_six_tools.py` has no module-level `import pytest`; N2L imports it inside its own body
  (append-only kept, no E402, no new noqa), matching N1's function-local import.

## Threat Flags

None.
