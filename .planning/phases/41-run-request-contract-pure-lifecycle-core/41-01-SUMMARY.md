---
phase: 41-run-request-contract-pure-lifecycle-core
plan: 01
subsystem: certified-code pins
tags: [pins, D41-15, P41-02, SVC-05, shard-6]
requires: []
provides:
  - "tests/test_run_service_pins.py: D41-15 blob-map pin over 45 certified files at ba327723bc"
affects: [tests/suite_shards.json, tests/suite_estimates.json]
tech-stack:
  added: []
  patterns: ["byte-pin by blob map through demo1a_git_reader (RESEARCH Pattern 5)"]
key-files:
  created: [tests/test_run_service_pins.py]
  modified: [tests/suite_shards.json, tests/suite_estimates.json]
decisions:
  - "Pinned set enumerated by glob over files directly in src/hayes_verify plus two named paths; 45 is asserted, not derived"
  - "CRLF normalised to LF in working bytes only when the committed blob holds no CR"
requirements: [SVC-05]
metrics:
  completed: 2026-10-17
  tasks: 2
  files: 3
---

# Phase 41 Plan 01: Certified-code blob pins Summary

D41-15/P41-02 pin: `tests/test_run_service_pins.py` proves the 45 pinned files (five `src/hayes_verify`
globs, the AA4 sealed-record schema and the fixture package launcher) have their
`ba327723bc234c68ba6e935f6d896cd445424098` blobs in the working tree, with a completeness leg and an
in-memory planted-drift leg, registered on shard-6 with its estimate in one commit.

## Baseline

- N0 (`git status --porcelain | wc -l`, first step): **268**
- Orchestrator pre-registered count 45: reproduced by `test_the_pinned_set_is_enumerated_by_glob_and_is_not_vacuous`
  (`len == 45`) and `test_the_glob_set_equals_the_set_at_the_v6_opening_commit` (disk set == commit set).
  No drift; no developer stop triggered.

## Commit

- `0d70e257aa` test(41-01): D41-15/P41-02 certified-code blob pins at the v6.0 opening commit, on shard-6 with its estimate
  - `git show --name-status --format= HEAD`: `M tests/suite_estimates.json`, `M tests/suite_shards.json`, `A tests/test_run_service_pins.py`
  - `git diff --numstat HEAD~1 HEAD`: `5 0 tests/suite_estimates.json`, `1 0 tests/suite_shards.json`
  - `git ls-files --eol tests/test_run_service_pins.py`: `i/lf w/lf`

## Test runs (summary lines verbatim)

| Run | Command scope | Summary line |
|-----|---------------|--------------|
| Task 1 verify | `tests/test_run_service_pins.py` | `6 passed in 4.42s` |
| Single-file run for the estimate | `tests/test_run_service_pins.py` | `6 passed in 5.23s` |
| Pre-commit | `tests/test_suite_shard_partition.py tests/test_suite_shard_six_tools.py tests/test_run_service_pins.py` | `42 passed in 17.42s` |
| Post-commit (a) | `test_demo3_debt_suite_measurement.py::test_the_manifest_untracked_files_are_pinned` + partition + six-tools + pins | `43 passed in 19.84s` |
| Post-commit (b) | `test_lint_line_length_regression.py` + `test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record` + `test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository` | `10 passed in 104.83s (0:01:44)` |

Estimate entry added: `{"path": "tests/test_run_service_pins.py", "seconds": 5.23, "summary_line": "6 passed in 5.23s"}`.

## Acceptance checks

- `grep -c "^def test_"` -> `6`; `grep -cE "\b[0-9a-f]{40}\b"` -> `1`; `grep -c "subprocess"` -> `0`
- `ruff check tests/test_run_service_pins.py` -> `All checks passed!`
- D41-15 `git diff --stat ba327723bc... HEAD -- <five globs> schemas/aa4_sealed_run_record.schema.json src/hayes_verify/fixture_package_launcher.py` -> prints nothing
- shard-6 membership/sort check -> `True True`
- Rule-9 baseline after commit: porcelain `268` (= N0); `git diff --quiet -- pyproject.toml src schemas contracts .gitignore` -> `EXIT=0`; conftest/`__init__` count -> `0`

## Planted-drift (RED) evidence

In-memory only: a scratchpad script imported the test module, rebound `pin_problems` /
`completeness_problems` on the module object to disarmed variants, called
`test_a_planted_drift_is_reported`, then restored. No tracked file was edited.

```
LEG pin_problems -> []: RED at line 154: assert pin_problems(pinned, committed, changed_byte) == [
LEG normalise CRLF everywhere: RED at line 146: assert pin_problems(pinned, committed, clean) == []
LEG never normalise CRLF: RED at line 150: assert pin_problems(pinned, committed, crlf_only) == []
LEG completeness_problems -> []: RED at line 172: assert completeness_problems(at_commit | {added_path}, at_commit) == [
restored: GREEN
```

The test itself asserts: a changed byte on an LF blob, a CR change on a CR blob and a missing
working entry are each reported by path; a CRLF-only rewrite of an LF blob is not; an added and a
removed path are each reported by name by `completeness_problems`.

## Threat register coverage

T-41-09, T-41-12, T-41-18, T-41-26 enforced by the four named tests in the new file; T-41-14 by the
`git show --name-status` audit above; T-41-16 by post-commit run (a); T-41-17 backstop by run (b).

## Deviations from Plan

None - plan executed exactly as written. Note: the plan's output section says the orchestrator
commits this SUMMARY; the dispatch prompt instructed the executor to commit it, so it is committed
by explicit path.

## Known Stubs

None.

## Self-Check: PASSED

- FOUND: tests/test_run_service_pins.py
- FOUND: commit 0d70e257aa
- STATE.md / ROADMAP.md / REQUIREMENTS.md untouched; no state/roadmap/requirements/phase helper called
