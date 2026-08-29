---
phase: 04-run-orchestration
plan: 01
subsystem: testing
tags: [json-schema, jsonschema, pytest, draft2020-12, governed-envelope]

# Dependency graph
requires:
  - phase: 03-real-evidence-acquisition
    provides: schemas/aa4_governed_result.schema.json with the check enum at thirteen values (Phase 1-3 names)
provides:
  - schemas/aa4_governed_result.schema.json's checks[].check enum widened from thirteen to eighteen values, with the five Phase 4 check names (underlying_results, run_authorization, result_aggregation, record_conformance, record_persistence) appended in order
  - test_phase_one_to_three_check_names_survive_the_phase_four_widening (replaces the retired equality-based test_phase_three_check_enum_is_exactly_thirteen_values)
  - test_phase_four_check_names_validate (validates a complete aa4_run_orchestration governed record against the widened schema)
  - test_phase_four_check_enum_is_exactly_eighteen_values (pins the full ordered eighteen-value enum)
  - measured suite baseline for the phase: 421 passed pre-edit
affects: [04-02, 04-03, 04-04, 04-05, 04-06, 04-07, 04-08, 04-09]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Shared D-15 governed envelope widened in the phase's first plan, before any module in the phase emits a record (D3-17, third repetition of this precedent)"
    - "A pre-existing equality assertion broken by a widening is rewritten into subset form in the same task and the same commit as the widening, never left red and never absorbed as expected"

key-files:
  created: []
  modified:
    - schemas/aa4_governed_result.schema.json
    - tests/test_aa4_governed_result_schema.py

key-decisions:
  - "Baseline measured, not assumed: 421 passed pre-edit, matching 04-RESEARCH.md §H's cited measurement exactly"
  - "run_authorization (not authorization) used for the Phase 4 run-level check name, since authorization is already Phase 3's own enum value and a flat shared string set must not carry two meanings under one name (04-RESEARCH.md §E collision hazard)"

patterns-established:
  - "Equality-to-subset test rewrite discipline: when a widening breaks a prior exactly-N-values pin, replace it with an enum[:N] in-order slice assertion plus per-phase subset assertions, and add a fresh exactly-M-values pin for the new width"

requirements-completed: [ORCH-01, ORCH-06]

# Metrics
duration: 25min
completed: 2026-08-29
---

# Phase 4 Plan 01: Widen the shared governed-result envelope for Phase 4 Summary

**Widened `schemas/aa4_governed_result.schema.json`'s `checks[].check` enum from thirteen to eighteen values (five Phase 4 names appended), rewrote the pre-existing exactly-thirteen equality assertion into subset form in the same commit, and pinned the widening with two new tests — suite grew 421 to 423 passed.**

## Performance

- **Duration:** 25 min
- **Started:** 2026-08-29T19:42:34Z
- **Completed:** 2026-08-29T20:07:00Z (approx.)
- **Tasks:** 2 completed
- **Files modified:** 2

## Accomplishments
- The shared D-15 governed envelope's `checks[].check` enum now carries eighteen values: the pre-existing thirteen (Phase 1-3) unchanged and in order, followed by the five Phase 4 check names `underlying_results`, `run_authorization`, `result_aggregation`, `record_conformance`, `record_persistence` in that exact order.
- The pre-existing `test_phase_three_check_enum_is_exactly_thirteen_values` — a green test whose equality assertion becomes false by construction the instant this widening lands — was rewritten into `test_phase_one_to_three_check_names_survive_the_phase_four_widening` in the same task and the same commit as the widening. It now asserts the first thirteen enum entries are unchanged and in order (`enum[:13] == [...]`) plus subset assertions (`<=`) for all three prior phases' check-name sets.
- Two new tests pin the widening going forward: `test_phase_four_check_names_validate` builds and validates a complete `aa4_run_orchestration` `READY_STATIC` record using all five Phase 4 check names against `Draft202012Validator`; `test_phase_four_check_enum_is_exactly_eighteen_values` pins the full ordered eighteen-value enum, the successor to the equality assertion Task 1 retired.
- Verified unchanged: `properties.state.enum == ["READY_STATIC","BLOCKED"]`, `$defs.check.properties.verdict.enum == ["PASS","FAIL"]`, `$defs.provenance.properties` still the five governed keys, root `additionalProperties: false`, and the `allOf`/`if`/`then` state coupling.

## Task Commits

Each task was committed atomically:

1. **Task 1: Record the measured baseline, widen the check enum thirteen -> eighteen, and rewrite the exactly-thirteen equality assertion in the same commit** - `3d689157e0` (feat)
2. **Task 2: Pin the widening with test_phase_four_check_names_validate and a new exact-count assertion** - `607e12392e` (test)

**Plan metadata:** (this commit, following SUMMARY creation)

## Files Created/Modified
- `schemas/aa4_governed_result.schema.json` - `$defs.check.properties.check.enum` widened from thirteen to eighteen values; nothing else in the file changed
- `tests/test_aa4_governed_result_schema.py` - one test rewritten (equality -> subset + in-order-slice), two tests added (full-record validation, exact eighteen-value pin)

## Decisions Made
- Baseline measured at the start of Task 1, not assumed: `./.venv/Scripts/python.exe -m pytest -q` reported **421 passed, 0 failed, 0 errors** before any edit, exactly matching 04-RESEARCH.md §H's cited number.
- `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` measured at exit `0` both before and after all edits — D3-28's config-drift gate holds throughout.
- `run_authorization` (not the bare `authorization`, which is already Phase 3's enum value) chosen for the Phase 4 run-level check name per 04-RESEARCH.md §E's named collision hazard.

## Deviations from Plan

None - plan executed exactly as written.

### Transient, self-resolving verification note (not a deviation, not a regression)

Between committing Task 1's edits and running the plan's full-suite verification, one pre-existing,
unrelated test — `tests/test_aa4_git_object_provider.py::test_worktree_matches_head_true_for_clean_tracked_path`
— failed once, mid-task, before the Task 1 commit was made. That test hardcodes
`schemas/aa4_governed_result.schema.json` as a known-clean tracked path (a canary the Phase 2
git-object-provider suite uses, unrelated to this plan's content) and asserts the working tree
matches `HEAD` for that exact path. Editing that file necessarily makes the working tree diverge
from `HEAD` for the duration between the edit and the commit. Once Task 1's edit was committed,
`HEAD` again matched the working tree for that path and the test passed on every subsequent run
(confirmed: `./.venv/Scripts/python.exe -m pytest -q` reported `421 passed` immediately
post-commit, and `423 passed` after Task 2). No pre-existing test was left red at any task
boundary; this is documented per D3-30's standing instruction to record what was observed rather
than assume it away.

## Issues Encountered

None beyond the transient verification note above, which resolved itself upon commit and required
no code change.

## Baseline and Verification Record (D3-30)

- **Pre-edit full suite:** 421 passed, 0 failed, 0 errors (`./.venv/Scripts/python.exe -m pytest -q`)
- **Post-Task-1 full suite (after commit):** 421 passed, 0 failed, 0 errors
- **Post-Task-2 full suite (after commit):** 423 passed, 0 failed, 0 errors
- **`git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py`:** exit `0`, measured before Task 1 and after Task 2 — unchanged
- **`git status --porcelain` entry count:** 256 before Task 1's edits; 256 after both commits (edits committed, not left dirty; the pre-existing Wave 2D untracked/modified paths are unaffected)
- **`./.venv/Scripts/python.exe scripts/validate_contract_bundle.py --root .`:** `{"status": "PASS", "contract_count": 5, "errors": []}`; nothing under `contracts/` was touched by this plan

## Phase-Boundary Attestation

No live run, live evidence acquisition, result persistence, assessment, GitHub App use against the
target repository, workflow dispatch, push, merge, or binding activation occurred during this plan's
execution. This plan's only artifacts are a JSON Schema enum widening and Python test-file edits,
committed locally on branch `planning/aa4-d8-milestone`. The authorization ledger is unchanged: AA4
executions `0`; `AA4-BLUTO-ONE-RUN-002` expired and unused.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

`schemas/aa4_governed_result.schema.json` now accepts every record `aa4_run_orchestration.py`
(plan 04-05) will emit, from the first record onward — the enum widening lands before any Phase 4
module exists, per D3-17. Plan 04-02 can proceed without a schema-validation surprise three plans
downstream. No blockers.

---
*Phase: 04-run-orchestration*
*Completed: 2026-08-29*

## Self-Check: PASSED

- FOUND: `schemas/aa4_governed_result.schema.json`
- FOUND: `tests/test_aa4_governed_result_schema.py`
- FOUND: `.planning/phases/04-run-orchestration/04-01-SUMMARY.md`
- FOUND: commit `3d689157e0` (Task 1)
- FOUND: commit `607e12392e` (Task 2)
