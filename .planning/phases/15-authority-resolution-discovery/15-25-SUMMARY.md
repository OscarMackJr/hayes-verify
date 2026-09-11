---
phase: 15-authority-resolution-discovery
plan: 25
subsystem: testing
tags: [governance-gate, interpreter-binding, regex, pytest, phase-governance]

# Dependency graph
requires:
  - phase: 15-authority-resolution-discovery (15-24)
    provides: closed GC-WR-04/GC-IN-05/GC-IN-06, and the first developer ruling on 15-RESEARCH.md's ten bare-runner commands
provides:
  - A GC-WR-08-closing interpreter-binding gate (tests/test_demo0_phase_governance.py) that catches case-insensitive/windowless interpreter forms, a bare test-runner console script or its uv wrapper as a command's first word, and a relative venv interpreter invalidated by an earlier directory change on the same line
  - A widened scan surface (every 15-*.md phase document except the two review documents), with a fence exemption that never applies to plans or summaries
  - An exact six-line historical pin (file, line, sha256) for genuine pre-existing bare-runner mentions in five already-committed SUMMARY documents, per developer ruling
  - 15-RESEARCH.md's ten validation-table bare-runner commands corrected to the repository-bound venv interpreter form, per a separate developer ruling
affects: [15-26, 15-27, any future phase-15 gap-closure plan touching tests/test_demo0_phase_governance.py]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Accept-and-pin historical exemption (file, line, content-hash triple) for a widened gate's genuine pre-existing hits in files that must not be edited -- same shape as Phase 12's Q12-A ruling"
    - "Scannable-text indirection (_scannable_text) separating full-strength scanning (plans/summaries/source) from fenced-block-blanked scanning (everything else), so widening scan scope never weakens existing coverage"

key-files:
  created: []
  modified:
    - tests/test_demo0_phase_governance.py
    - .planning/phases/15-authority-resolution-discovery/15-GAP-RED-OBSERVATIONS.md
    - .planning/phases/15-authority-resolution-discovery/15-RESEARCH.md

key-decisions:
  - "Developer ruling 2026-09-10 (first entry): correct 15-RESEARCH.md's 10 bare-runner validation commands in place to the repository-bound venv interpreter form, with a dated correction note; table substance unchanged."
  - "Developer ruling 2026-09-10 (second entry, reached after this plan stopped and returned once): pin, don't edit, the 6 genuine historical bare-runner hits the widened detector found in 5 already-committed 15-*-SUMMARY.md documents -- exact (file, line, sha256) triple, same accept-and-pin shape as Phase 12's Q12-A ruling."

requirements-completed: [AUTH-01, AUTH-02, AUTH-03, AUTH-04]

# Metrics
duration: ~45min (across one stop-and-return and one resume)
completed: 2026-09-10
---

# Phase 15 Plan 25: GC-WR-08 Interpreter-Binding Gate Widening Summary

**Widened the interpreter-binding gate's detector (case/windowless/bare-runner/uv/cd-invalidation) and its scan surface (every `15-*.md` document), closing GC-WR-08 with an exact six-line historical pin and a ten-line `15-RESEARCH.md` correction, both under separate developer rulings.**

## Performance

- **Duration:** ~45 min of active execution, split by one stop-and-return (genuine historical hits discovered mid-Task-1) and one resume (second developer ruling)
- **Completed:** 2026-09-10
- **Tasks:** 2 (both `tdd="true"`)
- **Files modified:** 3

## Accomplishments

- `_INTERPRETER_TOKEN` now matches case-insensitively and admits the windowless (`pythonw`) suffix
- New bare-runner-as-first-word rule catches the test-runner console script and its `uv run` wrapper opening a command, at line start, after a backtick, after an `<automated>` tag, or after a chain separator
- New `_DIRECTORY_CHANGE` rule invalidates the relative-venv bound-prefix reading when an earlier `cd` shares the same line
- `_scanned_files()` widened from `15-*-PLAN.md`/`15-*-SUMMARY.md`/`tests/test_demo0_*.py` to every `15-*.md` phase document except the two review documents that quote offenders by design; `_scannable_text` blanks fenced blocks in every non-plan/non-summary document while keeping plans and summaries fully scanned
- Six genuine historical bare-runner mentions across five `15-*-SUMMARY.md` documents (files this plan may never edit) are pinned by exact `(document, line, sha256)` triple, with a dedicated non-vacuity test and two neutralised-control REDs proving the pin cannot silently widen
- `15-RESEARCH.md`'s ten bare-runner validation commands corrected to the repository-bound `./.venv/Scripts/python.exe -m pytest` form, with a dated, in-words correction note
- Gate is green over the entire current tree (11 governance tests, combined `tests/test_demo0_*.py` + gates: 206 passed) without editing any of `15-01`..`15-24` PLAN/SUMMARY, `15-REVIEW.md`, or `15-REVIEW-GAPCLOSURE.md`

## Task Commits

1. **Task 1: GC-WR-08 detector -- case variants, windowless interpreter, bare runners, uv, cd-invalidation, six-line historical pin** - `4026e0baa5` (test)
2. **Task 2: GC-WR-08 scope -- every `15-*.md` document, review exemptions, fence exemption never on plans/summaries** - `e39b028af8` (test)
3. **Ruled correction: `15-RESEARCH.md`'s 10 bare-runner commands, repository-bound venv form** - `17b67b468d` (docs) -- its own commit, per the first developer ruling's required sequencing (after Task 2's gate code and classification, before this SUMMARY)

**Plan metadata:** (this commit, made immediately after this file)

_Note: this plan's tasks are TDD (`tdd="true"`), but the RED/GREEN/REFACTOR cycle is committed per-task rather than per-gate step, matching Plan 15-24's own established shape for this phase's gap-closure plans -- both Task commits above bundle their RED capture, the detector/scope widening, and (for Task 1) the pin mechanism in one commit each._

## Files Created/Modified

- `tests/test_demo0_phase_governance.py` -- widened `_INTERPRETER_TOKEN`, new `_COMMAND_START`/`_RUNNER_INVOCATION`/`_RUNNER_ARGUMENT_SHAPE`/`_DIRECTORY_CHANGE`/`_MODULE_FLAG_AT_LINE_END` constants and `_line_has_offending_interpreter`/`_line_has_offending_runner` helpers; `_PINNED_HISTORICAL_RUNNER_LINES` + `_is_pinned_historical_runner_line`; `_DOCUMENT_GLOB`/`_REVIEW_DOCUMENTS_QUOTING_OFFENDERS`, `_is_plan_or_summary`, `_scannable_text`; widened `_scanned_files()`; four new tests (`test_the_detector_flags_case_variants_windowless_bare_runners_and_cd_prefixes`, `test_the_detector_still_ignores_prose_and_the_bound_runner`, `test_the_pinned_historical_runner_lines_are_exact_and_still_offending`, `test_every_phase_fifteen_document_is_reached_by_the_scanner`, `test_fence_exemption_never_applies_to_plans_or_summaries` -- five, not four)
- `.planning/phases/15-authority-resolution-discovery/15-GAP-RED-OBSERVATIONS.md` -- appended `## Plan 15-25` (Task 1 and Task 2 sections: REDs, the deviation fix, the Step C classification table, both neutralised controls); existing content byte-identical, confirmed by prefix comparison against `HEAD` before the append
- `.planning/phases/15-authority-resolution-discovery/15-RESEARCH.md` -- ten command cells/paragraph rewritten to the repository-bound venv interpreter form; dated correction note appended; no other line changed (verified by `git diff`)

## Decisions Made

- **Developer ruling 2026-09-10, first entry** (cited in `STATE.md` § Decisions, `b7c28514b6`): correct `15-RESEARCH.md`'s ten bare-runner validation commands in place, with a dated correction note; table substance unchanged; the gate stays at full strength.
- **Developer ruling 2026-09-10, second entry** (reached mid-execution, after this plan stopped and returned once with the six genuine historical hits): pin, don't edit, those six lines by exact `(document, line, sha256)` triple -- same accept-and-pin shape as Phase 12's Q12-A ruling. Scope is exactly those six lines; any further category (b)/(c) hit would still stop and return (none was found).

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] Fixed a false positive in this plan's own new bare-runner rule**
- **Found during:** Task 1, Step B, immediately after widening
- **Issue:** The first cut of the bare-runner rule additionally flagged `15-11-PLAN.md:94`, `15-12-PLAN.md:75`, `15-13-PLAN.md:83` -- each is a single already-bound command (the repository-relative interpreter with its module flag) that Markdown soft-wraps across two physical lines. The naked line-start branch read the wrapped continuation as a fresh command.
- **Fix:** Added `_MODULE_FLAG_AT_LINE_END` and a continuation guard in `_line_has_offending_runner`: a match at true line start is skipped when the previous physical line ends in a lone module flag.
- **Files modified:** `tests/test_demo0_phase_governance.py`
- **Verification:** All three PLAN.md lines no longer flag; every Task 1 positive leg re-checked and still flags.
- **Committed in:** `4026e0baa5` (Task 1 commit)

### Ruled Deviations (developer rulings, not auto-fixed)

**2. [Ruled] Six genuine historical hits pinned instead of edited, and this plan stopped and returned once**

This plan's own widened detector found six genuine bare-runner mentions in five `15-*-SUMMARY.md` documents this plan may never edit -- discovered from Task 1's detector widening alone, before Task 2's scope widening ever ran. Per the standing instruction to stop and return on any category (b)/(c) hit, this plan halted mid-Task-1 with no commit, reporting the exact file/line list. The developer's second ruling (above) resolved it: pin by exact hash rather than edit. This is a **ruled deviation from the plan's original acceptance criteria**, which assumed the widened Task 1 detector would exit `0` against the then-current tree without needing any exemption beyond the (not-yet-known) `15-RESEARCH.md` ruling.

**3. [Ruled] `15-RESEARCH.md` edited, superseding the plan's own "no historical document edited" acceptance criterion**

The plan's Task 2 acceptance criterion states `git diff --stat` over the phase directory shows only `15-GAP-RED-OBSERVATIONS.md` before the SUMMARY commit. Per the first developer ruling, `15-RESEARCH.md` was also corrected (ten command spans plus a dated note) as its own commit, `17b67b468d`, between the Task 2 commit and this SUMMARY. The final `git diff --stat` over the phase directory (from before this plan started, `b7c28514b6`, to `HEAD`) shows exactly two files: `15-GAP-RED-OBSERVATIONS.md` (append) and `15-RESEARCH.md` (the ten-line ruled correction plus its note) -- no other historical document was touched.

---

**Total deviations:** 1 auto-fixed (Rule 1, no forbidden file touched) + 2 ruled (developer rulings, both cited above and in `STATE.md` § Decisions)
**Impact on plan:** The auto-fix was a bug in this plan's own new code, fixed before any forbidden file was ever at risk. Both ruled deviations were anticipated by the plan's own design (it explicitly names the stop-and-return protocol and the first ruling) or resolved through the same protocol when a second, unanticipated genuine-hit surface was discovered; neither weakens the gate for any line outside its exact, named exemption.

## Issues Encountered

None beyond the deviations above. One prior stop-and-return (documented as deviation 2) was the correct response to a genuine discovery, not an error to fix.

## User Setup Required

None -- no external service configuration required.

## Next Phase Readiness

- GC-WR-08 is closed in both halves (detector forms, scan scope). The gate is green over every historical document in the current tree without editing any of `15-01`..`15-24` PLAN/SUMMARY, `15-REVIEW.md`, or `15-REVIEW-GAPCLOSURE.md`.
- Plan 15-26 (which the interfaces section notes will add `15-REVIEW-GAPCLOSURE-DISPOSITIONS.md` to the phase directory) is covered automatically by the widened `_DOCUMENT_GLOB` -- it must keep that new document clean of unbound invocations, since nothing exempts it.
- The six-line pin and the two-name review exemption are the only exemptions in the gate; any future genuine hit anywhere else still stops and returns, per `test_every_phase_fifteen_document_is_reached_by_the_scanner`'s exact two-name pin and `test_the_pinned_historical_runner_lines_are_exact_and_still_offending`'s exact six-entry pin.

---
*Phase: 15-authority-resolution-discovery*
*Completed: 2026-09-10*

## Self-Check: PASSED

- Commit `4026e0baa5` (Task 1): FOUND in `git log --oneline --all`
- Commit `e39b028af8` (Task 2): FOUND in `git log --oneline --all`
- Commit `17b67b468d` (ruled correction): FOUND in `git log --oneline --all`
- `tests/test_demo0_phase_governance.py`: FOUND
- `.planning/phases/15-authority-resolution-discovery/15-GAP-RED-OBSERVATIONS.md`: FOUND
- `.planning/phases/15-authority-resolution-discovery/15-RESEARCH.md`: FOUND
- `.planning/phases/15-authority-resolution-discovery/15-25-SUMMARY.md`: FOUND (this file)
