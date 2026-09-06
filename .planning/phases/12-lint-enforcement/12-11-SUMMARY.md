---
phase: 12-lint-enforcement
plan: 11
subsystem: testing
tags: [ruff, lint, pyproject-toml, tomllib, fail-open-closure]

# Dependency graph
requires:
  - phase: 12-lint-enforcement
    provides: "tests/test_aa4_suite_lint.py's original _selects_e501/_ruff_config_offenders pair (12-01), and 12-VERIFICATION.md/12-REVIEW.md's CR-01 finding"
provides:
  - "_selects_e501 that answers 'is E501 in force', not 'is E501 named' -- rejects a bare select key and any _ruff_config_offenders hit"
  - "_RUFF_LINT_TABLE_SUPPRESSION_KEYS / _RUFF_TOP_LEVEL_SUPPRESSION_KEYS widened to extend-ignore, extend-per-file-ignores, exclude, extend-exclude"
  - "Two-directional inline controls in both consumer tests proving the widened predicates discriminate the four measured CR-01 bypass configs"
affects: [12-14]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "A predicate claiming 'X is enforced' must compose the neutralising-key check (_ruff_config_offenders) rather than reading only the positive-selection key"

key-files:
  created: []
  modified:
    - tests/test_aa4_suite_lint.py

key-decisions:
  - "_selects_e501 composes _ruff_config_offenders directly rather than duplicating its suppression-key list, so the two predicates cannot drift apart on what counts as a suppression"
  - "pyproject.toml left untouched per the 2026-09-06 developer ruling; the repo-wide config reach is dispositioned in writing (plan 12-14), not narrowed here"

requirements-completed: [LINT-01]

duration: 20min
completed: 2026-09-06
---

# Phase 12 Plan 11: Close CR-01's E501 fail-open Summary

**Widened `_selects_e501` and both suppression-key tuples in `tests/test_aa4_suite_lint.py` so no `pyproject.toml` under which ruff 0.16.3 reports zero E501 findings can leave `test_ruff_configuration_selects_e501` green.**

## Performance

- **Duration:** ~20 min
- **Completed:** 2026-09-06T13:47:39Z
- **Tasks:** 2 completed (Task 2 verification-only, no file changes)
- **Files modified:** 1

## Accomplishments

- Closed CR-01: `_selects_e501` now rejects a bare `select` key at either level and any key
  `_ruff_config_offenders` reports, not just the presence of `"E501"` in `extend-select`.
- Widened `_RUFF_LINT_TABLE_SUPPRESSION_KEYS` and `_RUFF_TOP_LEVEL_SUPPRESSION_KEYS` to ruff's real
  suppression surface (`extend-ignore`, `extend-per-file-ignores`, `exclude`, `extend-exclude`),
  preserving `"ignore"` as the first lint-table element for `test_ruff_configuration_carries_no_
  repository_wide_suppression_key`'s order-sensitive control.
- Observed the pre-fix fail-open on all four measured bypass configs before editing anything, and
  confirmed the widened predicates reject all of them while the real `pyproject.toml` still passes.
- Confirmed the fix against real ruff 0.16.3 on a throwaway config outside the repository: ruff
  reports zero E501 findings under the neutralised config, and the post-fix `_selects_e501` now
  agrees, returning `False` on the same parsed config.
- `pyproject.toml` is untouched (`git diff --quiet -- pyproject.toml` exits 0).

## Task Commits

1. **Task 1: Observe the fail-open, then close it in both predicates** - `de92baba21` (fix)
2. **Task 2: Prove the widened gate against real ruff, and lint the edited file** - no commit
   (verification-only; produced no file changes, evidence captured below and in this SUMMARY)

**Plan metadata:** committed alongside STATE.md/ROADMAP.md updates (see final commit below)

## Files Created/Modified

- `tests/test_aa4_suite_lint.py` - `_selects_e501` rewritten to compose `_ruff_config_offenders` and
  reject a bare `select` key; both suppression-key tuples widened; four new inline controls added
  across the two consumer tests

## Decisions Made

- `_selects_e501` calls `_ruff_config_offenders` directly instead of re-implementing a second
  suppression-key scan, so the two predicates cannot silently diverge on what counts as a
  suppression key in the future.
- No change to `pyproject.toml` in this plan, per the 2026-09-06 developer ruling that the config's
  repo-wide reach is dispositioned in writing by plan 12-14, not narrowed by this one.

## Verbatim Captures

### Task 1 Step A — pre-fix predicates observed failing (RED), captured before any edit

Command:
```
./.venv/Scripts/python.exe -c "
import sys
sys.path.insert(0, 'tests')
from test_aa4_suite_lint import _selects_e501, _ruff_config_offenders

configs = [
    {'lint': {'extend-select': ['E501'], 'extend-ignore': ['E501']}},
    {'lint': {'select': [], 'extend-select': ['E501']}},
    {'lint': {'extend-select': ['E501'], 'exclude': ['tests']}},
    {'select': [], 'lint': {'extend-select': ['E501']}},
]
for c in configs:
    print(c)
    print('  _selects_e501 =>', _selects_e501(c))
    print('  _ruff_config_offenders =>', _ruff_config_offenders(c))
"
```

Verbatim output (pre-fix, shipped predicates):
```
{'lint': {'extend-select': ['E501'], 'extend-ignore': ['E501']}}
  _selects_e501 => True
  _ruff_config_offenders => []
{'lint': {'select': [], 'extend-select': ['E501']}}
  _selects_e501 => True
  _ruff_config_offenders => []
{'lint': {'extend-select': ['E501'], 'exclude': ['tests']}}
  _selects_e501 => True
  _ruff_config_offenders => []
{'select': [], 'lint': {'extend-select': ['E501']}}
  _selects_e501 => True
  _ruff_config_offenders => []
```

All four bypass configs returned `True`/`[]` under the pre-fix predicates — the exact CR-01 defect,
observed directly, not merely quoted from `12-REVIEW.md`.

### Post-fix discrimination check (both directions)

```
{'lint': {'extend-select': ['E501'], 'extend-ignore': ['E501']}} => False
{'lint': {'select': [], 'extend-select': ['E501']}} => False
{'select': [], 'lint': {'extend-select': ['E501']}} => False
{'line-length': 100, 'lint': {'extend-select': ['E501']}} => True
```

All three neutralised configs now return `False`; the real, unneutralised shape still returns `True`.

### Task 2 — real-ruff liveness measurement (human-run, one-off; not a re-run test)

Throwaway files written to the session scratchpad, outside the repository, never `git add`ed:

`throwaway_ruff.toml`:
```
line-length = 100

[lint]
extend-select = ["E501"]
extend-ignore = ["E501"]
```

`throwaway_overlength.py` (one line, 106 characters):
```
x = "this line is intentionally far longer than one hundred characters to trigger E501 if it fires at all"
```

Command (human-run, one-off measurement — no test re-executes this):
```
./.venv/Scripts/python.exe -m ruff check --config <throwaway_ruff.toml> --no-cache <throwaway_overlength.py>
```

Verbatim output:
```
All checks passed!
```
Exit status: `0`. `ruff --version` observed this session: `ruff 0.16.3`.

Then, driving the post-Task-1 `_selects_e501` against the same config parsed with `tomllib`
(test-tier, reproducible by anyone reading this file — not a live network call):
```
parsed config: {'line-length': 100, 'lint': {'extend-select': ['E501'], 'extend-ignore': ['E501']}}
_selects_e501 => False
```

The pair is the liveness evidence CR-01 required: real ruff and the widened predicate now agree
that this config does not enforce E501, where the shipped predicate previously disagreed with ruff.

### Task 2 — lint of the edited file (command a human/CI would run; test-tier equivalent is
`test_no_tracked_python_file_carries_an_over_length_line`)

```
./.venv/Scripts/python.exe -m ruff check --no-cache tests/test_aa4_suite_lint.py
```
Output: `All checks passed!`

### Task 2 — regression gate (test-tier; this is the re-run test)

```
./.venv/Scripts/python.exe -m pytest tests/test_aa4_suite_lint.py tests/test_lint_line_length_regression.py -q
```
Output: `16 passed`

### Task 2 — worktree cleanliness check

```
git status --porcelain -- 'src/*.py' 'tests/*.py' | grep -c '^??'
```
Output: `24` (unchanged baseline; no throwaway file entered the repository).

## Deviations from Plan

None — plan executed exactly as written. Task 2 produced no file changes (it is a verification and
measurement task), so it carries no separate commit; its evidence is captured above.

## Issues Encountered

None.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- CR-01 closed. `pyproject.toml` unchanged; its repo-wide suppression-key reach remains dispositioned
  in writing, carried forward to plan `12-14` for `12-LINT-MEASUREMENT.md`.
- Both verbatim captures above (Task 1 Step A, Task 2's real-ruff probe) are written in a form plan
  `12-14` can lift directly.
- CR-02 remains open per `12-VERIFICATION.md`/`12-REVIEW.md` and is scoped to a separate plan
  (12-12 per the phase's gap-closure plan set).

---
*Phase: 12-lint-enforcement*
*Completed: 2026-09-06*

## Self-Check: PASSED

- FOUND: `.planning/phases/12-lint-enforcement/12-11-SUMMARY.md`
- FOUND: `de92baba21` (Task 1 commit)
- FOUND: `b8d997cc31` (SUMMARY commit)
