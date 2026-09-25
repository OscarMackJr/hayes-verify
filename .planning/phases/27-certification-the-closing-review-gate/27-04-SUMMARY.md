---
phase: 27-certification-the-closing-review-gate
plan: 04
subsystem: testing

# Dependency graph
requires:
  - phase: 27-certification-the-closing-review-gate (27-01/02/03)
    provides: DI-25-01/02/03/04 gap closures and the widened 34-member declared-paths set that
      already names this plan's two new files
provides:
  - "tests/test_demo1a_phase27_governance.py: T-27-20/21/22's executable checks (unbound
    interpreter/bare runner sweep, no-test-deleted, pyproject.toml/DEMO-0/.gitattributes
    byte-unchanged), each with a fired negative control -- CERTIFY-03's written-record clauses"
  - "tests/test_demo1a_certification_replay.py: CERTIFICATION_REPLAY_SCENARIOS,
    run_certification_replay and main -- a fresh, reproducible, fixture-only replay of the three
    Phase 26 goldens at the certifying commit (D27-15), proven in-suite"
affects: [27-05, 27-06, 27-09]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "git ls-tree -r -z <revision> -- tests + git cat-file blob, never the working tree, to
      compare a tracked-test-function population across two revisions"
    - "ast.parse over blob bytes, walking only tree.body (top-level) and one level into
      ast.ClassDef bodies (class-level), deliberately excluding nested function defs, to collect
      test_* function names"
    - "A driver function that resolves the module under test's own callable
      (entrypoint.replay_sealed_package) through the module attribute at call time, so a
      monkeypatch-based negative control in a sibling test file is observed without any seam
      parameter"

key-files:
  created:
    - tests/test_demo1a_phase27_governance.py
    - tests/test_demo1a_certification_replay.py
  modified:
    - .planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md

key-decisions:
  - "Task 1's document sweep scope is exactly design decision 4's four suffixes
    (PLAN/SUMMARY/RED-OBSERVATIONS/REVIEW-PACKET), matched by a single compiled regex applied to
    a non-recursive `27-*.md` glob -- no exemption set, unlike the Phase 26 governance file's
    content-addressed one, because design decision 4 declares zero exemptions for this scope."
  - "The missing-test-function check reads git objects only (ls-tree + cat-file blob), never the
    working tree, so a local checkout state can never change the answer; it counts only top-level
    and class-level test_* functions (ast.walk would also catch nested defs, which the plan's own
    behavior block explicitly excludes)."
  - "The replay driver's non-reproduction negative control (Task 2) alters `known_limitations`
    rather than only a control result's `rationale`, so it discriminates on the refusal golden too
    (its `control_results` is empty)."
  - "Task 3's driver imports every golden-module helper by name from its own defining module
    (never a module-alias indirection), matching the plan's own import-provenance instruction."

requirements-completed: [CERTIFY-01, CERTIFY-03]

# Metrics
duration: ~20min
completed: 2026-09-25
---

# Phase 27 Plan 04: Governance checks and the certification replay driver Summary

**Two new test files: a Phase 27 document/test-population sweep enforcing CERTIFY-03's four
"unchanged" clauses (T-27-20/21/22), and a fixture-only replay driver
(`run_certification_replay`/`main`) that reproduces all three Phase 26 goldens fresh, at the
certifying commit, without touching the real `evidence/` run root.**

## Performance

- **Duration:** ~20 min
- **Started:** 2026-09-25T18:35:00Z (approx., first baseline measurement)
- **Completed:** 2026-09-25T18:55:45Z
- **Tasks:** 3 (Task 1: governance checks; Task 2: replay driver RED; Task 3: replay driver GREEN)
- **Files modified:** 3 (2 test files created, 1 ledger appended across all three tasks)

## Accomplishments

- `tests/test_demo1a_phase27_governance.py` (8 tests, all passing): the `27-*.md` document sweep
  for an unbound interpreter or bare test-runner invocation (T-27-20), with a fired negative
  control; the no-test-function-deleted check, reading tracked `tests/**/*.py` at
  `PHASE_TWENTY_SEVEN_START_REVISION` and at HEAD through git objects only, with a fired negative
  control (T-27-21); and the three byte/tree-unchanged checks for `pyproject.toml`, every DEMO-0
  artifact, and `.gitattributes` since the phase start (T-27-22).
- `tests/test_demo1a_certification_replay.py` (4 tests, all passing): `CERTIFICATION_REPLAY_
  SCENARIOS` (the three Phase 26 goldens, sorted by path, each paired with its recipe repository),
  `run_certification_replay` (rebuilds each golden's fixture repository inside `_pinned_fixture_
  commit_clock`, replays it through `entrypoint.replay_sealed_package` with `default_clock`, and
  compares against the golden through `_golden_reproduces`), and `main` (the certifying command's
  own entry point, printing one line of canonical JSON and returning 0/1 by `all_reproduce`).
- Both files pass in-suite with `evidence/` confirmed absent throughout, and neither touches
  `src/`, `tests/fixtures/` or `.gitattributes`.
- The RED phase (Task 2) failed with exactly a `NameError` on one of the three not-yet-defined
  driver names per test, as required; the GREEN phase (Task 3) passed on the first attempt with no
  widened ignored-pointer set and no golden edited.

## Task Commits

Each task was committed atomically:

1. **Task 1: Phase 27 governance checks, each with its negative control** - `72e2316a9d` (test)
2. **Task 2: RED - the replay driver's tests** - `015b447c6f` (test)
3. **Task 3: GREEN - the replay driver and its certifying main()** - `d1488e72d2` (feat)

**SUMMARY commit:** committed separately, with an explicit path (this plan's objective withholds
STATE.md/ROADMAP.md/REQUIREMENTS.md updates and any `gsd-sdk`/`gsd-tools` state/roadmap/
requirements/phase helper call -- tracking is written by hand by the orchestrator).

## Files Created/Modified

- `tests/test_demo1a_phase27_governance.py` - Phase 27's own document sweep and written-record
  checks (T-27-20/21/22); 8 tests
- `tests/test_demo1a_certification_replay.py` - `CERTIFICATION_REPLAY_SCENARIOS`,
  `run_certification_replay`, `main`; 4 tests
- `.planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md` - three
  appended sections (Task 1, Task 2 RED, Task 3 GREEN), each with baselines, the runner summary
  lines verbatim, and disclosures

## Decisions Made

- No new developer ruling was needed or sought. This plan implements planner design decisions
  1-4 from `27-04-PLAN.md` itself (test-code-not-src-module, replay semantics, sealed-output
  location, document-sweep scope), all already authorized by D27-15 and D27-17.
- Task 1's document sweep and missing-test-function checks are read-only, git-object-based, and
  independent of any working-tree checkout state (see key-decisions above).
- Task 2's non-reproduction fake alters `known_limitations`, not a control result's `rationale`,
  so the negative control is valid across all three goldens, including the refusal golden whose
  `control_results` is empty -- a deliberate widening of the plan's own "for example" illustration,
  not a deviation from its intent.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] `ruff`'s import-sort order for the golden module's names is not simple
alphabetical**
- **Found during:** Task 3
- **Issue:** A first attempt ordered the `from test_demo1a_golden_package_sweep_coverage import
  (...)` block alphabetically by name, case-insensitively. `ruff check` (I001) rejected it: ruff's
  isort groups all-uppercase names ahead of lowercase-led ones, each group then sorted
  case-insensitively including the leading underscore.
- **Fix:** Reordered the import block by hand to match ruff's own printed suggestion exactly
  (`_EMS_ROOT, _GOLDEN_REPRODUCTION_IGNORED_POINTERS, EXPECTED_GOLDEN_FILES,
  _golden_fixture_seams, _golden_reproduces, _pinned_fixture_commit_clock,
  _with_golden_known_limitations`). `ruff --fix` was never used (T-1-11, guard-hook-enforced ban).
- **Files modified:** `tests/test_demo1a_certification_replay.py`
- **Verification:** `ruff check tests/test_demo1a_certification_replay.py` reads `All checks
  passed!`; the test file's own behavior is unaffected (import order has no runtime effect).
- **Committed in:** `d1488e72d2` (Task 3 commit)

---

**Total deviations:** 1 auto-fixed (Rule 1, cosmetic/lint-only)
**Impact on plan:** No effect on test behavior, coverage, or any pinned literal. No scope creep.

## Issues Encountered

- Task 2's own `<action>` instructs referencing three not-yet-defined module globals without a
  RED-phase stub (unlike 27-01 Task 1's precedent, which needed one to satisfy an explicit
  ruff-clean acceptance criterion). Task 2's own acceptance criteria name no lint requirement, so
  `ruff check` reporting 5 `F821 Undefined name` findings during RED was expected and disclosed in
  the ledger rather than treated as blocking -- resolved naturally once Task 3 defined all three
  names.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- `tests/test_demo1a_phase27_governance.py` is ready for 27-09's own certifying full-suite run to
  include; its 8 tests are a member of `PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS` already
  (27-03).
- `tests/test_demo1a_certification_replay.py::main` is the certifying command 27-06 runs verbatim
  (`./.venv/Scripts/python.exe tests/test_demo1a_certification_replay.py`) against the real run
  root -- this plan never ran it that way; 27-06 owns that act and its removal window.
- The known DI-25-03b line-length failure (`.claude/hooks/guard.py`,
  `.claude/hooks/sweep.py`, `UNFIXED_WITHIN_RULES`) remains the only expected failure in the
  line-length gate; unchanged by this plan.
- No blocker for 27-05 (which builds the certification record digesting this plan's outputs) or
  27-06 (the certifying full-suite run and real-root replay).

## Self-Check: PASSED

- FOUND: `tests/test_demo1a_phase27_governance.py`
- FOUND: `tests/test_demo1a_certification_replay.py`
- FOUND: commit `72e2316a9d` (`git log --oneline --all | grep 72e2316a9d`)
- FOUND: commit `015b447c6f` (`git log --oneline --all | grep 015b447c6f`)
- FOUND: commit `d1488e72d2` (`git log --oneline --all | grep d1488e72d2`)

---
*Phase: 27-certification-the-closing-review-gate*
*Completed: 2026-09-25*
