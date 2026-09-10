---
phase: 15-authority-resolution-discovery
plan: 14
subsystem: testing
tags: [component-discovery, phase-governance, gap-closure, wr-09, wr-12, auth-01, auth-02, auth-03, auth-04]

# Dependency graph
requires:
  - phase: 15-authority-resolution-discovery
    provides: "plan 15-06's component discovery module and its own test file, and the T-15-18 interpreter-binding gate this plan widens"
provides:
  - "Component discovery: a read failure (unreadable file, non-UTF-8 file, unreadable folded-sibling candidate) or an empty resolver search space always reports unresolved, never absent, and never raises past discover_component"
  - "The interpreter-binding gate additionally catches the short launcher word, leading option flags ahead of a module/script argument, and any interpreter reached through a path other than the repository-relative venv segment -- while still accepting every spelling that segment's own documents use"
  - "test_every_phase_fifteen_plan_is_reached_by_the_scanner independently proves every 15-*-SUMMARY.md is reached, not only plans and tests"
  - "SEARCH_SPACE_EMPTY: a module constant replacing every bare vacuous-derivation guard that used to raise uncaught under an optimized run"
affects: [16-phase-16-planning, any-future-consumer-of-demo0_component_discovery-or-test_demo0-phase-governance]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Propagate-then-catch-once: per-file read helpers no longer swallow read/decode failures locally; every failure propagates to the one discover_component boundary that converts it to unresolved, so no call site can silently re-introduce the WR-09 defect"
    - "Explicit SEARCH_SPACE_EMPTY sentinel replacing bare truthiness guards, so the empty-search-space condition survives an optimized run instead of depending on assertions being enabled"
    - "Prefix-anchored bound check: the interpreter-binding gate now matches the text immediately before the token against a fixed repository-relative segment, rather than accepting any directory named the same way"

key-files:
  created: []
  modified:
    - src/hayes_verify/demo0_component_discovery.py
    - tests/test_demo0_component_discovery.py
    - tests/test_demo0_phase_governance.py
    - .planning/phases/15-authority-resolution-discovery/15-GAP-RED-OBSERVATIONS.md

key-decisions:
  - "Resolver-level except clauses standardized on (OSError, ValueError) rather than mixing (OSError, json.JSONDecodeError) in some resolvers and (OSError, UnicodeDecodeError) in others -- json.JSONDecodeError and UnicodeDecodeError are both ValueError subclasses, so one clause covers every read/decode/parse failure a resolver can raise, and discover_component's own outer catch uses the identical pair"
  - "The folded-sibling check's own read failure returns unresolved directly (naming the sibling path) instead of continuing to a later sibling candidate -- the current single-sibling shape never exercises more than one candidate, and returning immediately keeps the error message unambiguous about which file failed"
  - "The SEARCH_SPACE_EMPTY constant's own explanatory comment was reworded during Task 1 to avoid the bare code-syntax word this repository's enforced-claim gate treats as a claim token; the mechanism is described by its shape (an exception-raising truthiness check) rather than by quoting the literal keyword"

requirements-completed: [AUTH-01, AUTH-02, AUTH-03, AUTH-04]

# Metrics
duration: 20min
completed: 2026-09-10
---

# Phase 15 Plan 14: WR-09/WR-12 Gap Closure Summary

**Component discovery now converts every read failure and every empty resolver search space into an explicit `unresolved` result instead of `absent` or an uncaught exception, and the interpreter-binding gate now catches the short launcher word, leading option flags, and any interpreter reached through a path other than the repository-relative venv segment.**

## Performance

- **Duration:** ~20 min (measured from the prior plan's completion commit to this plan's second task commit, 13:46:06 -> 13:58:26 local; includes investigation, RED capture, fix, re-measurement and this document)
- **Started:** 2026-09-10T17:46:06Z
- **Completed:** 2026-09-10T17:58:26Z
- **Tasks:** 2/2 completed
- **Files modified:** 3 source/test files, 1 RED-observations doc (append-only)

## Accomplishments

- **WR-09 closed.** `_defines_symbol` no longer swallows a read failure into `False`; every resolver's own read/parse except-clause widened to `(OSError, ValueError)`, which covers a malformed-JSON failure and a non-UTF-8 decode failure with one clause; `discover_component`'s own outer catch widened to match; the folded-sibling check's second read of the sibling candidate returns `unresolved` naming that path instead of silently continuing past the failure into `absent`; every `assert files, "..."` / `assert all_files, "..."` vacuous-derivation guard (seven call sites) replaced with an explicit `SEARCH_SPACE_EMPTY`-prefixed `search_error` return, so the guard survives an optimized run.
- **WR-12 closed.** The interpreter token now also matches the short launcher word. The bound-prefix check was narrowed from "any `Scripts/`-suffixed directory" to only the repository-relative venv segment (bare, or `./`-/`.\`-prefixed), so a sibling worktree's own venv or an unrelated system install is no longer credited as bound. The argument-shape check now admits leading option flags (a value-consuming pair, or any other short flag) ahead of the module/script argument, so an unbuffered-output flag ahead of a module invocation, or an isolation-mode flag ahead of a script path, are both caught.
- **Reach proof strengthened (OF-4).** `test_every_phase_fifteen_plan_is_reached_by_the_scanner` now independently derives the summaries glob and asserts every summary is scanned, not folded silently into the combined `_scanned_files()` return. A monkeypatch probe (recorded in the RED-observations doc, not committed as test code) confirmed this leg is not vacuous: with `_scanned_files` made to omit summaries, the new assertion fires and names all thirteen `15-*-SUMMARY.md` files then on disk.
- **Real-tree tally unchanged.** `discover_all_components` against the actual repository still reports `{'found': 15, 'folded-into-sibling': 1, 'absent': 1}` before and after Task 1's fix -- component 3 (onboarding/current-policy applicability) folded into orchestration, component 9 (AA4 live evaluator) genuinely absent.
- **Widened gate re-measured against the current surface, not only the plan-time snapshot.** At execution time the phase surface had grown to 38 files (17 `15-*-PLAN.md`, 13 `15-*-SUMMARY.md`, 8 `tests/test_demo0_*.py`) from the planner's own 26-file measurement, because four gap-closure summaries (15-10 through 15-13) had landed since planning. The widened rules still report zero offenders across every one of those 38 files, including all nine historical `15-01`..`15-09` documents, which were never edited.

## Task Commits

Each task was committed atomically:

1. **Task 1: WR-09 -- discovery read failures are unresolved, never absent, never a crash** - `eab610b4` (fix)
2. **Task 2: WR-12 -- widen the interpreter-binding detector, bind only the repository-relative venv, prove summaries are reached** - `f44af869` (fix)

**Plan metadata:** (this commit) `docs(15-14): complete WR-09/WR-12 gap-closure plan`

_Both tasks followed RED-first: the four Task 1 regression tests and the Task 2 flags test were each observed failing on a behavioural assertion (a wrong status string, an uncaught exception, or an unflagged offender) against the unfixed code before any source change, captured verbatim in `15-GAP-RED-OBSERVATIONS.md` under `## Plan 15-14`._

## Files Created/Modified

- `src/hayes_verify/demo0_component_discovery.py` - `_defines_symbol` propagates read failures; every resolver's read/parse except-clause widened; `discover_component`'s outer catch widened; the folded-sibling check returns `unresolved` on a read failure instead of continuing past it; a `SEARCH_SPACE_EMPTY` constant and seven explicit empty-search-space returns replace bare assert guards; module docstring lists the four new tests
- `tests/test_demo0_component_discovery.py` - four new RED-observed regression tests for WR-09 (unreadable symbol file, non-UTF-8 file via two legs, unreadable folded sibling, empty search space); the existing non-vacuity test's docstring updated to name the explicit `SEARCH_SPACE_EMPTY` return rather than internal asserts
- `tests/test_demo0_phase_governance.py` - `_INTERPRETER_TOKEN` widened to include the short launcher word; `_BOUND_PREFIX` (renamed from `_BOUND_PREFIX_SUFFIX`) narrowed to the repository-relative venv segment only; `_ARGUMENT_SHAPE` widened to admit leading option flags; two new RED-observed tests (the seven reviewer-measured unflagged forms, and the repository-relative-venv false-positive control); the reach test strengthened with an independent summaries leg; module docstring and the named T-15-18 gate function's docstring restate the PLAN + SUMMARY + test scope and the widened forms in words
- `.planning/phases/15-authority-resolution-discovery/15-GAP-RED-OBSERVATIONS.md` - `## Plan 15-14` appended with both tasks' verbatim RED captures, the per-form unflagged-offender probe, the reach-test non-vacuity probe, and the 38-file/0-offender re-measurement

## Decisions Made

See `key-decisions` in the frontmatter above: the standardized `(OSError, ValueError)` except-clause shape, the folded-sibling check's immediate-return behavior on a read failure, and the enforced-claim-gate-driven rewording of the `SEARCH_SPACE_EMPTY` constant's own comment.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] Enforced-claim gate flagged the new SEARCH_SPACE_EMPTY constant's own comment**
- **Found during:** Task 1, post-implementation gate sweep
- **Issue:** `tests/test_portfolio_enforced_claim_gate.py::test_every_claimed_module_level_constant_names_a_test_that_reads_it` failed: the comment above `SEARCH_SPACE_EMPTY` quoted the literal code-syntax word this repository's claim-phrase vocabulary treats as an enforcement claim, with no `# enforced-by:` marker.
- **Fix:** Reworded the comment to describe the replaced mechanism by its shape (an exception-raising truthiness check) instead of quoting the reserved word, per that gate's own remediation guidance (add a marker, or reword the claim, never loosen the vocabulary).
- **Files modified:** `src/hayes_verify/demo0_component_discovery.py`
- **Verification:** `./.venv/Scripts/python.exe -m pytest -q tests/test_portfolio_enforced_claim_gate.py --basetemp=.pytest-temp` exits 0 (14 passed)
- **Committed in:** `eab610b4` (Task 1 commit)

**2. [Rule 1 - Bug] The widened detector flagged its own explanatory comment on first widen**
- **Found during:** Task 2 Step D, whole-file run over the real surface
- **Issue:** After widening `_ARGUMENT_SHAPE`, the whole-governance-file run failed: the comment explaining the widening had quoted two of the reviewer's own offender examples contiguously (an interpreter word directly followed by an unbuffered-output flag and a module flag on one line, and a second example on the next line) -- exactly the shape `_bare_python_invocations` exists to catch, tripped by this file's own self-scan (`_scanned_files()` includes `test_demo0_*.py`, which includes this file).
- **Fix:** Reworded the comment to paraphrase the two example forms in words (an unbuffered-output flag ahead of the module flag; an isolation-mode flag ahead of a script path) instead of quoting them contiguously, consistent with the file's own "Self-scanning discipline" paragraph and this plan's own standing rule to paraphrase, never quote.
- **Files modified:** `tests/test_demo0_phase_governance.py`
- **Verification:** `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_phase_governance.py --basetemp=.pytest-temp` exits 0 (6 passed), 0 offenders over the 38-file surface
- **Committed in:** `f44af869` (Task 2 commit)

---

**Total deviations:** 2 auto-fixed (both Rule 1, both self-referential gate trips caused by this plan's own explanatory prose, not by the production logic)
**Impact on plan:** Neither deviation changed the production fix or widened/narrowed either gate's coverage. No scope creep.

## Issues Encountered

None beyond the two auto-fixed deviations above.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- WR-09 and WR-12 are both closed with observed-RED regression tests naming the enforcing check, per this repository's threat-model rule that a mitigation must name what enforces it.
- The interpreter-binding gate's own reach is now independently proven over summaries as well as plans and tests (OF-4), closing a gap the reviewer's own audit found by going looking for the mechanism.
- Remaining `15-REVIEW.md` findings (WR-10, WR-11 already closed by 15-13, and any findings assigned to later gap-closure plans) are out of this plan's scope; see `15-REVIEW.md` for the full disposition table.
- Baseline worktree state unchanged: the same seven pre-existing Wave 2D files remain modified-but-untouched by this plan (fingerprint hash `e3f9c8934335cc865d929552b411ff96fc5b343e`, unchanged across both tasks since neither task ever wrote to those paths); `../ems`'s `.git/index` was never read or written by this plan.

---
*Phase: 15-authority-resolution-discovery*
*Completed: 2026-09-10*
