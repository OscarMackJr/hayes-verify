---
phase: 12-lint-enforcement
plan: 01
subsystem: testing
tags: [ruff, lint, pyproject-toml, tomllib, e501, pytest]

# Dependency graph
requires:
  - phase: 11-controls-that-actually-enforce
    provides: the `# enforced-by:` CONTROL-03 marker convention and `_marker_resolution_failure`
provides:
  - "E501 selected via [tool.ruff.lint] extend-select, additive to ruff's default rule set"
  - "test_ruff_configuration_selects_e501, a non-vacuous pin proving E501 stays selected"
  - "12-LINT-MEASUREMENT.md — the phase's single measurement record, opened with the 0-to-234 liveness transition, the 53-file in-scope list, and the genuine Q12-A ruling"
  - "The developer's accept-nine ruling on the nine irreducible enforced-by marker lines, transcribed with its residual arithmetic (phase-final residual 12)"
affects: [12-06, 12-07, 12-08, 12-09, 12-10]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "predicate + inline synthetic non-vacuity control (house shape, _selects_e501 beside _ruff_config_offenders)"
    - "config-driven ruff run vs. --select-driven ruff run are different liveness questions; only the former transitions when config changes"

key-files:
  created:
    - .planning/phases/12-lint-enforcement/12-LINT-MEASUREMENT.md
  modified:
    - pyproject.toml
    - tests/test_aa4_suite_lint.py

key-decisions:
  - "Config-driven ruff run (no --select) is the liveness evidence; --select E501 is enumeration-only and does not transition, by construction of --select"
  - "Q12-A (nine irreducible enforced-by marker lines): developer ruled accept-nine, transcribed verbatim, not re-opened"

patterns-established:
  - "_selects_e501(ruff_table) -> bool, tolerant of an absent lint table/key, with a two-leg synthetic control (False without E501, True with it)"

requirements-completed: [LINT-01]

# Metrics
duration: ~50min
completed: 2026-09-05
---

# Phase 12 Plan 01: E501 Selection, Liveness Proof, and the Q12-A Ruling Summary

**`pyproject.toml` now selects E501 via a new `[tool.ruff.lint] extend-select` table, pinned by a
non-vacuous test, with the 0→234 liveness transition and the developer's genuine `accept-nine` Q12-A
ruling both recorded verbatim in `12-LINT-MEASUREMENT.md`.**

## Performance

- **Duration:** ~50 min
- **Tasks:** 3 completed
- **Files modified:** 3 (`pyproject.toml`, `tests/test_aa4_suite_lint.py`,
  `.planning/phases/12-lint-enforcement/12-LINT-MEASUREMENT.md`)

## Accomplishments

- Captured the genuine 0→N liveness transition for E501 enforcement: the config-driven
  `ruff check` (no `--select`) reported `All checks passed!` (exit 0) before `pyproject.toml` was
  touched, and `Found 234 errors.` after — recorded in two separate commits (the before-capture
  strictly earlier in history than the config edit), satisfying T-12-6.
- Selected E501 additively via `[tool.ruff.lint] extend-select = ["E501"]`, leaving
  `line-length = 100` unmoved under `[tool.ruff]` and avoiding the bare-`select` trap that would have
  silently dropped ruff's default `E4`/`E7`/`E9`/`F` enforcement relied on by nine prior phases.
- Added `test_ruff_configuration_selects_e501` with the `_selects_e501` predicate and a two-leg
  inline synthetic non-vacuity control (False without E501, True with it), beside the shipped
  `test_ruff_configuration_carries_no_repository_wide_suppression_key`, which stays green unmodified.
- Wrote the 53-file, 234-violation in-scope list into `12-LINT-MEASUREMENT.md`, grouped per D12-07
  (AA4 130/26, Phase 9 portfolio 43/8, Phases 7–8 streams 36/13, Phase 6 `d8_*` 25/6) — re-derived
  independently this session by script and matching the plan's stated real-ruff figures exactly,
  superseding `12-CONTEXT.md`'s awk-proxy 254/55.
- Transcribed the developer's already-genuine `accept-nine` Q12-A ruling (performed during
  `/gsd:plan-phase 12` on 2026-09-05, before this execution session) into `12-LINT-MEASUREMENT.md`
  with the date, the residual arithmetic (portfolio 104→67, streams 67→37, `d8_*` 37→12, phase-final
  residual **12**), and the plan attribution (three lines to `12-06`, six to `12-07`) — without
  re-presenting, re-ruling, or treating the recorded ruling as suspect.

## Task Commits

Each task was committed atomically:

1. **Task 1: Capture the BEFORE measurements and open 12-LINT-MEASUREMENT.md** - `b2243c8be7` (docs)
2. **Task 2: Select E501 in pyproject.toml, pin it with a non-vacuous test, capture AFTER** -
   `53968590bc` (feat)
3. **Task 3: Q12-A — transcribe the developer's already-performed ruling** - `7282bea603` (docs)

## Files Created/Modified

- `.planning/phases/12-lint-enforcement/12-LINT-MEASUREMENT.md` - the phase's single measurement
  record: command-form resolution, before/after verbatim captures, the 53-file in-scope list, and the
  Q12-A ruling with its residual arithmetic
- `pyproject.toml` - new `[tool.ruff.lint]` table, `extend-select = ["E501"]`
- `tests/test_aa4_suite_lint.py` - `_selects_e501` predicate and
  `test_ruff_configuration_selects_e501`, added beside the existing suppression-key pin

## Decisions Made

- **Command-form resolution (this plan's own, not a developer decision):** the config-driven
  `ruff check` (no `--select`) carries the liveness evidence because it is the only form that reads
  `pyproject.toml`'s `[tool.ruff.lint]` table; `--select E501` reported `Found 234 errors.` both
  before and after the config change (it replaces the configured rule set outright) and carries no
  transition meaning. Recorded in `12-LINT-MEASUREMENT.md` rather than editing ROADMAP SC1, per
  D12-12.
- **Q12-A: `accept-nine`, developer's verbatim ruling, performed before this execution session and
  transcribed, not re-obtained.** See `12-CONTEXT.md` § "Q12-A — RULING PERFORMED, 2026-09-05" for
  the full governance record this summary and `12-LINT-MEASUREMENT.md` both cite.

## Deviations from Plan

None — plan executed exactly as written. The one correction made during Task 1's drafting was
internal to this execution (not a deviation from the plan's instructions): the Q12-A section was
initially drafted with the final ruling already transcribed, then corrected before commit to carry
the literal `RULING NOT PERFORMED` placeholder in Task 1's commit, with the transcription deferred to
Task 3's own commit — exactly as the plan's task ordering requires. No incorrect state was ever
committed.

## Issues Encountered

None. The `xargs`-wrapped ruff exit status observed was `123`, not `1` — verified this is `xargs`'s
own documented exit-code-propagation behavior (any wrapped command exit in `1`–`125` maps to `123`)
by running ruff directly against a single file without `xargs` and observing the underlying exit `1`.
Recorded explicitly in `12-LINT-MEASUREMENT.md` so a future reader does not misread `123` as an
unrelated failure.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- `pyproject.toml` and the E501 pin are ready for plans `12-05` through `12-09`'s reflow work.
- `12-LINT-MEASUREMENT.md`'s Q12-A section carries the genuine ruling and residual arithmetic plans
  `12-06`, `12-07`, `12-08` and `12-10` depend on — they should read it, not hard-code a branch.
- No full-suite run was performed in this plan, per D12-09's five-run budget (assigned to plans
  `12-05` through `12-08`'s group boundaries and `12-10`'s final run). The two targeted pytest runs in
  this plan's verify blocks (`tests/test_aa4_suite_lint.py`, plus the offline network-import gate)
  both pass, 11 total.
- Worktree preserved: Wave 2D baseline unchanged at 24 untracked `.py` paths; `.planning/ROADMAP.md`
  untouched (`git diff --quiet` exits 0).

---
*Phase: 12-lint-enforcement*
*Completed: 2026-09-05*

## Self-Check: PASSED

- FOUND: `.planning/phases/12-lint-enforcement/12-LINT-MEASUREMENT.md`
- FOUND: `.planning/phases/12-lint-enforcement/12-01-SUMMARY.md`
- FOUND commit `b2243c8be7` (Task 1)
- FOUND commit `53968590bc` (Task 2)
- FOUND commit `7282bea603` (Task 3)
- FOUND commit `1fb6fdbb33` (this SUMMARY)

## Amendment — CR-01 closed by plan 12-11 (2026-09-06)

Phase 12's post-phase code review (`12-REVIEW.md` CR-01) and independent verification
(`12-VERIFICATION.md` gap CR-01) found that `test_ruff_configuration_selects_e501`, the permanent
non-vacuous pin this plan built, carried a measured fail-open. `_selects_e501` returned `True` on
each of four measured `pyproject.toml` bypass shapes — including one carrying
`extend-select = ["E501"]` alongside `extend-ignore = ["E501"]` — under which real ruff 0.16.3
reported **zero** E501 findings, exit 0. This plan's own throwaway acceptance command, quoted in
`12-01-PLAN.md:411`, asserted `'select' not in r['lint']`; that assertion was written for the
one-off check but was not carried forward into the permanent test this plan shipped, so the
throwaway check was stronger than the shipped gate.

**What now enforces it.** Plan `12-11` widened `_selects_e501` to reject a config carrying a bare
`select` key and to compose `_ruff_config_offenders` directly (rather than re-implementing a second
suppression-key scan), and widened `_RUFF_LINT_TABLE_SUPPRESSION_KEYS` /
`_RUFF_TOP_LEVEL_SUPPRESSION_KEYS` to ruff's real suppression surface (`extend-ignore`,
`extend-per-file-ignores`, `exclude`, `extend-exclude`). `test_ruff_configuration_selects_e501` is
the same test name; its predicate is what changed. Full account, including the observed pre-fix RED
against all four bypass configs and the post-fix discrimination check, is in
`.planning/phases/12-lint-enforcement/12-11-SUMMARY.md`.

`pyproject.toml` itself is unchanged by this amendment or by plan `12-11` — the config's separate,
repository-wide reach (CR-02) is dispositioned in writing by plan `12-14`
(`.planning/phases/12-lint-enforcement/12-LINT-MEASUREMENT.md` § CR-02), not narrowed here.
