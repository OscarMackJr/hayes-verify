---
phase: 12-lint-enforcement
plan: 02
subsystem: linting
tags: [ruff, e501, aa4, hand-reflow, citation-repair]

# Dependency graph
requires:
  - phase: 12-lint-enforcement
    plan: 01
    provides: "E501 selected via [tool.ruff.lint] extend-select; 234-violation baseline recorded in 12-LINT-MEASUREMENT.md"
provides:
  - "36 of the AA4 lint-surface group's 130 E501 violations corrected by hand across four src/ modules"
  - "Repository-wide running total dropped from 234 to 198, independently confirmed"
  - "Two module.py:NNN citations in aa4_run_orchestration.py, invalidated by this plan's own reflow, repaired to symbol form"
affects: [12-03, 12-04, 12-05]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Bracket-structure reflow: break existing call args / dict literals / def signatures / boolean conditions across the parens/braces already present, never introducing new structure"
    - "Provider-exception tuple-return template ({..}, CODE) -> multi-line (\n    {..},\n    CODE,\n) reused identically across three modules (aa4_run_orchestration, aa4_live_runtime, aa4_github_app_launcher)"
    - "Prose citation repair: when a task's own reflow demonstrably shifts a module.py:NNN citation's target, convert that one citation to symbol form (function/constant name) rather than leaving a now-false line number"

key-files:
  modified:
    - src/hayes_verify/aa4_run_orchestration.py
    - src/hayes_verify/aa4_run_record_sink.py
    - src/hayes_verify/aa4_live_runtime.py
    - src/hayes_verify/aa4_github_app_launcher.py

key-decisions:
  - "Only the two citations this plan's own edits demonstrably moved were repaired (T-12-9's narrow, in-scope slice); the untouched aa4_live_runtime.py:84-130 citation was checked and confirmed still accurate, and left alone"
  - "The plan's literal grep -rn 'noqa' acceptance criterion is over-broad: it also matches eight pre-existing BLE001 suppressions (predating this phase, D-05's 'classify, never propagate' convention) already accounted for by the shipped test_the_only_ruff_suppression_is_the_documented_one's _PRE_EXISTING_RUFF_SUPPRESSIONS pin. No new suppression of any form was added; the real gate (that named test) was re-run and passes"

requirements-completed: [LINT-02]

# Metrics
duration: ~35min
completed: 2026-09-05
---

# Phase 12 Plan 02: AA4 Reflow Batch 1 (aa4_run_orchestration, aa4_run_record_sink, aa4_live_runtime, aa4_github_app_launcher) Summary

**All 36 E501 violations across the four `aa4_*.py` src modules corrected by hand via bracket-structure
reflows and tuple-return splits, with two self-invalidated line-number citations repaired to symbol
form; repository-wide running total confirmed at exactly 198.**

## Performance

- **Duration:** ~35 min
- **Tasks:** 2 completed
- **Files modified:** 4 (`aa4_run_orchestration.py`, `aa4_run_record_sink.py`, `aa4_live_runtime.py`,
  `aa4_github_app_launcher.py`)

## Accomplishments

- **Task 1** — Reflowed all 24 violations in `aa4_run_orchestration.py` and both violations in
  `aa4_run_record_sink.py`. Techniques used: call-argument breaks across existing parens (3 sites),
  boolean-condition breaks (1 site), dict-literal-entry breaks (2 blocks, 8 entries), a `def`
  signature-shape `next()` call break, a tuple-return break, and one docstring-prose rewrap (the
  `enforced by` + backtick test-citation pair in `aa4_run_record_sink.py`, moved onto its own
  continuation line rather than reworded).
- **Task 2** — Reflowed all 6 violations in `aa4_live_runtime.py` and all 4 in
  `aa4_github_app_launcher.py`, reusing the same provider-exception tuple-return template Task 1
  established (`return (\n    {...},\n    CODE,\n)`), plus a boolean-condition break, a comparison-
  expression parenthesization, a dict-literal break, and a `frozenset(...)` generator-expression
  break at module scope.
- **Citation repair (T-12-9's narrow, in-scope slice).** Re-read `aa4_run_orchestration.py`'s two
  citations into the modules Task 2 reflowed. `aa4_github_app_launcher.py`'s `PRIMARY_REASON_PRECEDENCE`
  tuple shifted from lines 70-89 to 72-91 because of this task's own line-41 `frozenset(...)` reflow
  (+2 lines) — the citation at `aa4_run_orchestration.py:305` was converted to symbol form, naming
  `PRIMARY_REASON_PRECEDENCE` instead of the line range. `aa4_live_runtime.py`'s `_all_chars_in` moved
  from line 363 to 366 because of this task's own earlier line-343 reflow (+3 lines) — the citation at
  `aa4_run_orchestration.py:431` ("in the style of `aa4_live_runtime.py:363-402`") was converted to
  symbol form, naming `_all_chars_in` and its well-formedness-predicate family directly. The third
  citation into `aa4_live_runtime.py` (`:84-130`, the `PRIMARY_REASON_PRECEDENCE` tier-split comment)
  was checked and confirmed unmoved — every edit this plan made to `aa4_live_runtime.py` landed at or
  after line 340, well after that range — and was left as-is, consistent with T-12-9's accepted
  residual for citations this plan's own edits did not move.
- **Running total confirmed exactly 198** via
  `git ls-files -- 'src/*.py' 'tests/*.py' | xargs ./.venv/Scripts/python.exe -m ruff check --no-cache`
  — 234 minus this plan's 36, with no violation missed and none newly introduced.

## Task Commits

Each task was committed atomically, staged by explicit path only:

1. **Task 1: Reflow aa4_run_orchestration.py (24) and aa4_run_record_sink.py (2)** - `a1ace5148b` (fix)
2. **Task 2: Reflow aa4_live_runtime.py (6) and aa4_github_app_launcher.py (4); repair two citations** -
   `7577e1b129` (fix)

## Files Modified

- `src/hayes_verify/aa4_run_orchestration.py` - 24 E501 violations reflowed; two prose citations into
  the launcher/live-runtime modules converted to symbol form (Task 2's own-edit repair)
- `src/hayes_verify/aa4_run_record_sink.py` - 2 E501 violations reflowed (docstring prose rewrap)
- `src/hayes_verify/aa4_live_runtime.py` - 6 E501 violations reflowed
- `src/hayes_verify/aa4_github_app_launcher.py` - 4 E501 violations reflowed

## Decisions Made

- **Citation-repair scope bounded to what this plan's own edits moved** (this plan's own, applying
  D12-18's discretion and Task 2's explicit instruction): only `aa4_run_orchestration.py:305`
  (launcher) and `:431` (live-runtime `_all_chars_in`) were touched; `:307` (`aa4_live_runtime.py:84-130`)
  and `:308` (`aa4_real_evidence.py:56-111`, an untouched module) were checked and left alone.
- **The plan's `grep -rn 'noqa'` acceptance criterion is over-broad, not violated in substance**
  (this plan's own finding, recorded for the plan-checker/future reader): both target file pairs
  already carry pre-existing `# noqa: BLE001` lines (D-05's "classify, never propagate" convention,
  predating this phase). These are enumerated in the shipped `_PRE_EXISTING_RUFF_SUPPRESSIONS` set that
  `test_the_only_ruff_suppression_is_the_documented_one` pins, and that test was re-run and passes. No
  `# noqa: E501` or any other new suppression was added anywhere.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 3 - blocking, in-scope per Task 2's own instructions] Two line-number citations in
`aa4_run_orchestration.py` were invalidated by this plan's own reflow edits**
- **Found during:** Task 2, after reflowing `aa4_live_runtime.py` and `aa4_github_app_launcher.py`
- **Issue:** `aa4_run_orchestration.py:305` cited `aa4_github_app_launcher.py:70-89`; that range moved
  to `72-91` because of this task's own line-41 `frozenset(...)` reflow. `aa4_run_orchestration.py:431`
  cited `aa4_live_runtime.py:363-402`; that range moved to `366-405` because of this task's own
  line-343 reflow. Both were measured stale by direct comparison of the cited content's current
  location against the cited line numbers.
- **Fix:** Converted both citations to symbol form (naming `PRIMARY_REASON_PRECEDENCE` and
  `_all_chars_in` respectively) instead of a line number, per D12-18/D11-04 and Task 2's explicit
  in-scope instruction. No citation this plan did not itself invalidate was touched.
- **Files modified:** `src/hayes_verify/aa4_run_orchestration.py` (part of Task 2's own commit,
  disclosed there per the plan's own instruction that this is "the same file Task 1 owns and the same
  plan, so there is no cross-plan ownership conflict")
- **Commit:** `7577e1b129`

No other deviations. No `# noqa` of any form was added (D12-08 respected); no formatter or `--fix`
was invoked at any point (D12-10 respected); every ruff invocation named explicit tracked paths or
was `git ls-files`-driven.

## Issues Encountered

None beyond the citation-staleness finding documented above, which was anticipated by the plan itself
and resolved exactly as instructed.

## User Setup Required

None — no external service configuration required.

## Next Phase Readiness

- Repository-wide E501 running total is **198**, confirmed by direct re-measurement — the correct
  starting point for plan `12-03`'s next reflow batch.
- All four AA4 `src/` modules named in D12-07's group are E501-clean; the AA4 lint-surface group's
  remaining 94 violations (130 - 36) live in the AA4 `tests/` files, assigned to later plans in this
  phase per the phase's own plan sequence.
- The structural-map golden (`test_structural_map_matches_the_golden_byte_for_byte`) is unmoved,
  confirming no reason-code, fixture-path, or marker string constant changed value under any split in
  this plan.
- Worktree preserved: Wave 2D baseline unchanged at 24 untracked `.py` paths under `src/`/`tests/`.

---
*Phase: 12-lint-enforcement*
*Completed: 2026-09-05*

## Self-Check: PASSED

- FOUND: `src/hayes_verify/aa4_run_orchestration.py` (E501-clean, confirmed by ruff)
- FOUND: `src/hayes_verify/aa4_run_record_sink.py` (E501-clean, confirmed by ruff)
- FOUND: `src/hayes_verify/aa4_live_runtime.py` (E501-clean, confirmed by ruff)
- FOUND: `src/hayes_verify/aa4_github_app_launcher.py` (E501-clean, confirmed by ruff)
- FOUND commit `a1ace5148b` (Task 1)
- FOUND commit `7577e1b129` (Task 2)
