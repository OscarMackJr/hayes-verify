---
phase: 15-authority-resolution-discovery
plan: 01
subsystem: infra
tags: [git, subprocess-hardening, dual-repository, authority-resolution]

# Dependency graph
requires: []
provides:
  - "src/hayes_verify/demo0_git_reader.py -- six-verb hardened read-only dual-repository git reader"
  - "resolve_repository_identity(*, repository_root, recorded_pin=None) -- the single call every later Phase 15 plan uses to resolve a repository's commit/branch/tag/dirty-count"
  - "commit_drift_from_pin, computed live per D15-04, never refused and never silently substituted"
affects: [15-02, 15-03, 15-04, 15-05, 15-06, 15-07, 15-08, 15-09]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Copy-and-scope hardened git reader (D15-03): verb allowlist checked before subprocess.run, argv-injection fence, no module-level default repository root"
    - "Classify-never-raise, dict-with-named-provider_error-field on every public resolver"
    - "Dedicated exit-code-aware wrapper for check-ignore's three-way (0/1/>=2) result, isolated from the generic rc!=0-is-error pattern"

key-files:
  created:
    - src/hayes_verify/demo0_git_reader.py
    - tests/test_demo0_git_reader.py
  modified: []

key-decisions:
  - "D15-18's describe substitution for the RESEARCH-recommended tag verb, recorded in the module docstring's ADDED/DROPPED verb list, with tag_command emitted alongside latest_tag so the record names which command produced it"
  - "dirty_path_count_raw recorded as authoritative per the plan's own <verification> rationale; both raw and filtered counts always emitted with the exact filtered_path_patterns"
  - "commit_drift_from_pin computed from two live values on every call, never a literal -- proven in both directions by test_commit_drift_from_pin_is_computed_not_a_literal"

patterns-established:
  - "Six-verb allowlist for cross-repository read-only git access: status, describe, rev-parse, cat-file, ls-files, check-ignore -- distinct from and non-widening of stream_git_object_provider.py's four-verb allowlist"

requirements-completed: [AUTH-01]

# Metrics
duration: ~25min
completed: 2026-09-10
---

# Phase 15 Plan 01: Hardened Dual-Repository Git Reader Summary

**Six-verb read-only git reader (`status`/`describe`/`rev-parse`/`cat-file`/`ls-files`/`check-ignore`) resolving commit, branch, latest tag, and both raw/filtered dirty-path counts live against any caller-supplied repository root, with `commit_drift_from_pin` computed fresh on every call.**

## Performance

- **Duration:** ~25 min (start time not separately recorded; estimate from session shape)
- **Completed:** 2026-09-10T12:33:00Z
- **Tasks:** 2 / 2
- **Files created:** 2

## Accomplishments

- `src/hayes_verify/demo0_git_reader.py` exists, imports cleanly, and exposes exactly the six
  declared verbs, none of them a write verb (verified `==` against `_WRITE_VERBS`, an 18-name
  local set never imported from the module under test).
- `resolve_repository_identity` live-resolves this repository and the sibling `../ems`
  simultaneously via the plan's own acceptance-criteria commands, returning `provider_error is
  None` and two distinct 40-hex commits for the two roots.
- `commit_drift_from_pin` is proven computed, not a literal, in both directions
  (`test_commit_drift_from_pin_is_computed_not_a_literal`), and `resolve_latest_tag` is proven to
  run `describe --tags --abbrev=0` by argv capture rather than by the value it returns
  (`test_the_latest_tag_field_records_the_describe_command_that_produced_it`) -- D15-18's own
  stated reason this pairing is required (both candidate commands return the same tag against
  `../ems` today).
- `tests/test_demo0_git_reader.py` reports 11 passed, 0 failed.

## Task Commits

1. **Task 1: Write the six-verb hardened dual-repository git reader** - `cd09dd8` (feat)
2. **Task 2: Write the reader's capability-control gates, including the drift non-vacuity leg** - `a7d7cd9` (test)

No separate plan-metadata commit in this run -- STATE.md/ROADMAP.md/REQUIREMENTS.md are
orchestrator-owned per the repository overrides and are not touched by this executor.

## Files Created/Modified

- `src/hayes_verify/demo0_git_reader.py` (460 lines) - six-verb allowlist, the three copied
  capability controls (env rebuild, config overrides, `_run_git`'s pre-argv verb check),
  `resolve_head_commit`/`resolve_branch`/`resolve_latest_tag`/`resolve_dirty_paths`/
  `path_git_state`/`read_blob_bytes_at`/`resolve_repository_identity`, and the dedicated
  `_check_ignore_state` three-way wrapper (15-RESEARCH.md Pitfall 2).
- `tests/test_demo0_git_reader.py` (319 lines, 11 tests) - allowlist equality + disjointness,
  pre-subprocess raise ordering, environment-rebuild denial, full config-override-tuple presence,
  argument-injection fencing (including a leading-dash injected path/commit), the check-ignore
  three-way classifier, live dual-repository resolution, the drift non-vacuity leg, the
  `describe`-not-`tag` argv proof, and the dirty-path dual-count derivation proof.

## Decisions Made

- Followed the plan's literal function/field shapes throughout; no implementation-level decisions
  departed from the plan text. The one judgement call made during test-writing (see Deviations)
  was how to scope the argument-injection-fence assertion so it does not misfire against
  `repository_root_confirmed`'s own unfenced `rev-parse --show-toplevel` call.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug in test, caught before commit] `test_every_path_argument_is_fenced_behind_a_bare_double_dash` initially asserted fencing on every captured `subprocess.run` call**
- **Found during:** Task 2, first test run
- **Issue:** The test drove `path_git_state`/`read_blob_bytes_at`, both of which call
  `repository_root_confirmed` first. That helper's own `rev-parse --show-toplevel` call carries no
  path-shaped argument and so is never fenced by design -- the blanket `argv[-2] == "--"` assertion
  failed against it (`AssertionError: 'rev-parse' == '--'`), a test bug rather than a reader bug.
- **Fix:** Added a `_calls_carrying(captured, needle)` filter so the fencing assertion applies only
  to the captured argvs that actually carry the queried path/spec in their final argument, matching
  the plan's own intent ("every path-shaped argument is preceded by a bare `--`") rather than every
  captured subprocess call regardless of shape.
- **Files modified:** `tests/test_demo0_git_reader.py` (same commit as Task 2, not a separate fix
  commit -- caught before the task's single commit was made).
- **Verification:** `pytest -q tests/test_demo0_git_reader.py` -- 11 passed, 0 failed.
- **Committed in:** `a7d7cd9` (Task 2 commit).

**2. [Rule 7 / repository override 7 - measurement vs. plan-time claim] Task 1's acceptance
criterion `git status --porcelain | grep -c "^ M"` returns `7` does not hold; measured `8`**
- **Found during:** Task 1, acceptance-criteria verification
- **Issue:** The plan's context section measured the Hayes worktree baseline as "7 modified
  tracked, 256 untracked" on 2026-09-09. At execution time the live tree shows 8 modified tracked
  paths: the same 7 pre-existing Wave 2D paths plus `.planning/STATE.md`, which the orchestrator
  itself had already modified (session position/status updates) before this executor was spawned.
  This is not a Wave 2D path and not something this plan touches.
  Repository overrides item 1 forbids this executor from touching `STATE.md`, so the drift is
  outside this plan's power to correct and outside its scope to explain further than record here.
- **Fix:** No code change. Re-derived the intent of the check -- "this task must not add to the
  pre-existing modified-tracked-path baseline" -- and verified that count directly: 8 modified
  tracked paths before Task 1 started, 8 after Task 1, 8 after Task 2. Both new files this plan
  created (`src/hayes_verify/demo0_git_reader.py`, `tests/test_demo0_git_reader.py`) are newly
  **tracked and committed**, not additions to the modified-tracked-path count, and untracked-path
  count stayed at 255 throughout (measured before Task 1: 255; the plan's own 256-at-plan-time
  figure and this session's 255-at-execution-time also differ by one untracked path, not
  attributable to this plan either).
- **Files modified:** None -- disclosure only.
- **Verification:** `git status --porcelain | grep -c "^ M"` = 8 at every checkpoint in this run;
  `git status --porcelain | grep -c "^??"` = 255 at every checkpoint in this run.
- **Committed in:** N/A (no code change; recorded here per repository override 7).

---

**Total deviations:** 2 (1 auto-fixed test bug caught pre-commit under Rule 1; 1 disclosed
plan-vs-measured-tree mismatch under repository override 7, no code change required).
**Impact on plan:** Neither affected scope, correctness, or the plan's stated success criteria.
The modified-tracked-path baseline was unchanged by either task -- only its plan-time literal
value (7) was stale relative to the orchestrator's own prior STATE.md edit.

## Issues Encountered

None beyond the two items above.

## Self-Check

- `src/hayes_verify/demo0_git_reader.py` - FOUND
- `tests/test_demo0_git_reader.py` - FOUND
- Commit `cd09dd8` - present in `git log --oneline --all`
- Commit `a7d7cd9` - present in `git log --oneline --all`

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

`resolve_repository_identity` is ready for every later Phase 15 plan to call against both this
repository and `../ems`. `read_blob_bytes_at` and `path_git_state` are ready for the source
classifier plan (D15-06/D15-07/D15-09/D15-11's four-state classification) to consume as pure-fact
inputs. No blockers identified for Wave 2 of this phase.

---
*Phase: 15-authority-resolution-discovery*
*Plan: 01*
*Completed: 2026-09-10*
