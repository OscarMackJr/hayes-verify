---
phase: 31-one-run-go-no-go-checkpoint-the-authorized-run
plan: 01
subsystem: demo1b one-run authorization
tags: [ONERUN-03, D31-01, D31-02, D31-03, SEC-23-01, consumption-record]
requires: [Phase 30 demo1b_github_transport REPOSITORY_HOST/OWNER/NAME]
provides:
  - src/hayes_verify/demo1b_run.py (consumption record, refusals, both started points)
  - tests/test_demo1b_consumption_record.py (15 tests)
  - _SANCTIONED_DEMO1B_ENVIRONMENT_READERS carve-out
affects: [31-02 (adds main and widens the carve-out), 31-04, 31-06]
tech-stack:
  added: []
  patterns: [mkstemp O_CREAT|O_EXCL + fsync + os.link exclusive publish, AST fail-closed sweep]
key-files:
  created:
    - src/hayes_verify/demo1b_run.py
    - tests/test_demo1b_consumption_record.py
    - .planning/phases/31-one-run-go-no-go-checkpoint-the-authorized-run/31-RED-OBSERVATIONS.md
  modified:
    - tests/test_demo1a_profile_boundaries.py
    - tests/test_demo1b_phase30_governance.py
decisions:
  - "Rule (c) of the real-record sweep scopes a demo1b_run main call to its innermost enclosing def, which must take redirected_run_paths"
  - "The second-start test asserts the refusal has no __cause__, so it fails when the start check is disarmed and only the os.link backstop still refuses"
metrics:
  duration: "about 1 h 25 m (32.5 min of it the backgrounded tests/test_demo0_*.py run)"
  completed: 2026-09-30
  tasks: 2
  files: 5
---

# Phase 31 Plan 01: Consumption record, refusals and started points Summary

`demo1b_run.py` now holds the pinned `.planning` consumption record. It is published only through
mkstemp, fsync and `os.link`, and nothing overwrites it. The module also refuses a second start and
refuses a start once the v4.1-close marker exists. The two pre-built "started" points are separate
functions (`consume_before_any_request`, `consuming_fetch`), and `STARTED_POINT` is pinned at `None`.
SEC-23-01 went from 43 to 44, and the import row, environment carve-out and test-helper pin landed
in the same commit as the module. An AST sweep shows that no test file can reach the real record,
the real marker or the run command.

## Commits

| Task | Commit | Files |
|------|--------|-------|
| 1 | `6a6d54f67d` feat(31-01): add demo1b_run consumption record, refusals and both started points | demo1b_run.py, test_demo1b_consumption_record.py, test_demo1a_profile_boundaries.py, test_demo1b_phase30_governance.py, 31-RED-OBSERVATIONS.md |
| 2 | `8633d37d0f` test(31-01): prove no test can write the real consumption record or start the run | test_demo1b_consumption_record.py, 31-RED-OBSERVATIONS.md |

## Pre-registered figures against measured values

| Figure | Pre-registered | Measured |
|--------|----------------|----------|
| `test_demo1b_consumption_record.py` collected after Task 1 | 13 | 13 (`13 passed`) |
| `test_demo1b_consumption_record.py` collected after Task 2 | 15 | 15 (`15 passed in 2.10s`) |
| `test_demo1b_phase30_governance.py` collected | 9 | 9 |
| SEC-23-01 outside-glob count | 44 | 44 |
| `demo1b_run.py` in outside set | True | True |
| Routing exemptions | 9 | 9 |
| Legacy floor `len(outside - new_since_phase_23)` | 35 | 35 (assertion unchanged, green) |
| Glob count | 19 | 19 |
| `_environment_or_log_problems(demo1b_run.py)` | `["disallowed import: 'os'"]` | `["disallowed import: 'os'"]` |
| Import row plain / from / hayes | {json, os, re, tempfile} / {__future__, collections.abc, pathlib, typing, hayes_verify} / transport {REPOSITORY_HOST, REPOSITORY_OWNER, REPOSITORY_NAME} | identical, measured from the module's AST |
| Test-helper pin for the new test file | `frozenset()` | `frozenset()` |
| `grep -c "^STARTED_POINT: Final\[str \| None\] = None$"` | 1 | 1 |
| `grep -c "def consume_before_any_request\|def consuming_fetch"` | 2 | 2 |
| Needle grep on the test file | 0 | 0 |
| P31-H9 diff commands | EXIT=0 x3; only the two permitted test files | EXIT=0 x3; `tests/test_demo1a_profile_boundaries.py`, `tests/test_demo1b_phase30_governance.py` |
| Porcelain after each commit | 265 | 265, 265 |

## Summary lines (verbatim)

- Baseline before any edit (governance, profile boundaries, lint): `39 passed in 4.53s`
- Task 1 verify: `53 passed in 4.38s`
- Whole-source sweeps (aa4 lint/offline/purity/record-sink, stream governance/identity): `117 passed in 11.41s`
- `tests/test_demo0_*.py` (Phase 15 token-collision check, backgrounded): `1119 passed in 1951.33s (0:32:31)`
- Task 2 verify: `32 passed in 4.27s`
- `tests/test_demo1b_consumption_record.py`: `15 passed in 2.10s`
- `ruff check` on each edited file: `All checks passed!`

## RED evidence

All 16 per-check REDs are in `31-RED-OBSERVATIONS.md`: 12 for Task 1 (marker branch, record-exists
branch, the `FileExistsError` branch, the `OSError` branch, the temp-file unlink, write-before-delegate,
no-delegate-on-failure, the 44 bump, carve-out equality, and the three carve-out plants) and 4 for
Task 2 (rules a to d). Each RED is a specific assertion failure. None is an ImportError or a
collection error, and every restore was `cmp`-silent. The ImportError from before the module existed
is recorded only as the ledger opener.

## Deviations from Plan

1. **[Rule 2] The second-start test also checks `__cause__ is None`.** Without this check, disarming
   the record-exists branch would still raise `CONSUMPTION_RECORD_ALREADY_EXISTS`, this time from
   the `os.link` backstop, so the RED for that check could not be observed. This asserts more than
   the behavior line lists. No existing assertion changed.
2. **An extra helper in the governance file.** The new carve-out test reads the real surface through
   `_real_demo1b_source_surface_sources()`, a pure helper added beside the planned
   `_environment_offenders`. The helper is additive and changes no assertion. The four existing
   positive-control asserts are byte-identical, and `git diff` shows that the only removed lines are
   the inline offender loop that the plan asked to factor out.
3. **RED harness incident (T1-03).** The automated restore anchor for the `FileExistsError` disarm
   was not unique, so the driver refused to apply the restore. I restored the file by hand with the
   Edit tool, and `cmp` against the scratch copy was silent. I then made the anchor unique and
   re-ran the check. No git undo command was used.
4. **Formatting.** `ruff format --check` would join one string in the test file. The lint contract
   is `ruff check` together with the line-length regression test, and both are green. I did not run
   the formatter.

## Known Stubs

`STARTED_POINT = None` is intentional. The developer's go/no-go ruling sets it (31-06 Task 1). There
is no `main` yet; 31-02 adds it.

## Threat Flags

None. The module adds no network, environment or print surface. Its only new filesystem write is
the record publish, and T-31-01..05 cover it.

## Self-Check: PASSED

- FOUND: src/hayes_verify/demo1b_run.py, tests/test_demo1b_consumption_record.py, 31-RED-OBSERVATIONS.md
- FOUND commits: 6a6d54f67d, 8633d37d0f
- The real `.planning/v4.1-DEMO1B-CONSUMPTION.json`, `.planning/v4.1-MILESTONE-AUDIT.md` and the run directory do not exist.
- No tracking file was edited, and no gsd-sdk state./roadmap./requirements. helper was called.
