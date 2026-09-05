---
phase: 11-controls-that-actually-enforce
plan: 04
subsystem: testing
tags: [ast, static-analysis, blast-radius, decision-record, pytest]

# Dependency graph
requires:
  - phase: 11-02
    provides: "The gate file's discovery pin, constant-plus-claim-text analyser, frozen ten-stem vocabulary, and # enforced-by: marker parser"
  - phase: 11-03
    provides: "Marker resolution (_marker_resolution_failure) and the constant-name reference walk (_constant_is_referenced_by), used here only to cite the WARNING-1 regression test by name, not re-run against real markers"
provides:
  - "11-CLAIM-INVENTORY.md: the phase's durable measurement record -- 115 module-level constants / 12 unmarked claim-phrase hits, measured with the shipped analyser against the still-uncleaned tree at commit b8018fbe54"
  - "A third independent confirmation of the 115/12 blast radius (planning research, plan 11-02's own execution, this plan's re-run), each reaching the identical number and the identical twelve file:line/constant identities"
  - "A dispositioned, rationale-carrying row per hit (MARKER / REWORD / REWORD + MARKER / STRENGTHEN-THEN-MARKER), each naming the plan that applies it (11-05, 11-06, or 11-07)"
  - "The disclosed pinned/checked vocabulary exclusion, measured at +7 hits (12 -> 19) rather than left silent"
  - "Both 11-VALIDATION.md historical regression questions answered in writing, each citing the settling test"
affects: [11-05, 11-06, 11-07, 11-08]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Measure with the shipped control, never a re-implementation -- imports test_portfolio_enforced_claim_gate directly and drives its own _swept_module_files/_module_level_constants/_claim_phrases_in/_enforced_by_markers_in helpers rather than a fresh AST walk"
    - "Split a single-file deliverable into two atomic task commits by writing the Task-1 subset first, committing, then restoring the full content for Task 2 -- avoids a git-add-p partial-stage workaround while still giving each task its own commit"

key-files:
  created:
    - .planning/phases/11-controls-that-actually-enforce/11-CLAIM-INVENTORY.md
  modified: []

key-decisions:
  - "Per-hit disposition transcribed from the plan's own pre-decided table (11-04-PLAN.md Task 2 action text), not re-derived, since the plan states these were 'decided at plan time from measured evidence' and instructs the executor to record a contradiction rather than improvise a substitute if its own measurement disagrees. This plan's own re-measurement produced the identical 12 file:line/constant pairs, so no contradiction was found and every row was transcribed as specified."
  - "Row 8 (CITED_FIELD_PATHS) recorded with a distinct 'Claim is' verdict noting the direct reference-walk probe reports NO-REFERENCE as a design fact carried over from planning, not re-executed live in this plan -- 11-04 measures unmarked claims only; running the reference walk against real markers is 11-07's enforcing sweep, which does not exist yet"
  - "Fixed a line-wrap defect in the Historical Regression Cases answer (2) during self-check: the required literal phrase 'known, accepted limit' had wrapped across a markdown line break inside a bold span, which would have failed a literal-substring acceptance check even though the rendered prose reads correctly. Rewrapped so the phrase is contiguous on one line."

patterns-established:
  - "Blast-radius measurement as its own plan with its own findings record (11-CONTEXT.md § Deferred Ideas' own instruction), run before any retrofit plan touches the swept modules -- the phase's 'observed to fire on the real tree' evidence"

requirements-completed: []
# CONTROL-03 spans plans 11-02 through 11-07 (ROADMAP.md); this plan produces the phase's
# measurement and decision record but applies no fix to src/. Per this plan's own non-negotiable
# environment invariant #7, no REQUIREMENTS.md checkbox is ticked here -- confirmed unticked
# (`- [ ] **CONTROL-03**` at .planning/REQUIREMENTS.md:57) after this plan's commits.

# Metrics
duration: ~40min
completed: 2026-09-05
---

# Phase 11 Plan 04: CONTROL-03 Retrofit Blast Radius — Claim Inventory Summary

**Ran the shipped CONTROL-03 analyser against the eight still-uncleaned production modules and got the identical 115-constant/12-hit blast radius planning research and plan 11-02 each independently measured — then recorded a rationale-carrying disposition for every hit, the vocabulary this plan deliberately excludes, and both of the phase's historical regression questions in writing.**

## Performance

- **Duration:** ~40 min
- **Started:** 2026-09-05T00:57:00Z (approx, per session start)
- **Completed:** 2026-09-05T01:10:18Z
- **Tasks:** 2
- **Files modified:** 1 (`.planning/phases/11-controls-that-actually-enforce/11-CLAIM-INVENTORY.md`, created)

## Accomplishments

- Imported `tests/test_portfolio_enforced_claim_gate.py` and drove its own shipped helpers
  (`_swept_module_files`, `_module_level_constants`, `_claim_phrases_in`,
  `_enforced_by_markers_in`) against the real tree at commit `b8018fbe54` — never an ad-hoc
  reimplementation, satisfying T-11-04-a directly
- Reproduced **115 module-level constants, 12 unmarked claim-phrase hits, 0 already-marked** —
  the **third** independent measurement to reach this exact number (planning research measured it
  first; plan 11-02 reproduced it "on its first run with no vocabulary tuning"; this plan reproduces
  it again, one wave later, with the identical twelve `file:line`/constant identities each time)
- Measured the deliberately excluded `pinned`/`checked` vocabulary stems' cost directly: widening
  the shipped ten-stem ban to twelve raises the hit count from 12 to **19** (+7), each additional
  hit enumerated by file:line and constant name rather than only stated as a total
- Recorded a disposition (`MARKER`, `REWORD`, `REWORD + MARKER`, or `STRENGTHEN-THEN-MARKER`) and
  rationale for all twelve hits, naming the plan (`11-05`, `11-06`, or `11-07`) that applies each one
- Answered both of `11-VALIDATION.md`'s historical regression questions in writing: WARNING-1 would
  have been caught (by the reference walk, not resolution alone — cite
  `test_the_reference_walk_catches_the_warning_one_historical_citation`); the
  `MODULE_NAME_BY_STREAM` read-by-no-code-path shape would not, recorded as a **known, accepted
  limit** of D11-09 rather than a gap, with the specific historical instance separately noted as
  already closed by `09-REVIEW.md`'s CR-03 fix

## Task Commits

1. **Task 1: Measure the blast radius with the shipped analyser** — `d833415298` (test) — writes
   the `## Measurement` and `## Not Measured` sections
2. **Task 2: Record every hit's disposition, the excluded vocabulary, and the two regression
   answers** — `0b12148460` (docs) — adds `## Per-Hit Disposition`,
   `## Deliberately Excluded Vocabulary`, `## Historical Regression Cases`, and the closing trailer

**Plan metadata:** committed separately below, alongside STATE.md/ROADMAP.md updates

## Files Created/Modified

- `.planning/phases/11-controls-that-actually-enforce/11-CLAIM-INVENTORY.md` — created. Frontmatter
  (`phase: 11`, `slug: controls-that-actually-enforce`, `measured: 2026-09-05`,
  `measured_against_commit: b8018fbe54b927cb40874e54dd1bf6e15b417bdb`,
  `analyser: tests/test_portfolio_enforced_claim_gate.py`), five sections
  (`## Measurement`, `## Not Measured`, `## Per-Hit Disposition`, `## Deliberately Excluded
  Vocabulary`, `## Historical Regression Cases`), and a closing trailer in the
  `10-BOUNDARY-DECISIONS.md` house form.

## Decisions Made

See `key-decisions` in frontmatter. In short: the twelve per-hit dispositions came from the plan's
own pre-decided table rather than being re-derived from scratch, per the plan's explicit
instruction that these were "decided at plan time from measured evidence" and that this plan's job
is to transcribe them (or report a contradiction, which this measurement did not find — every
`file:line`/constant pair this run produced matches a row the plan's table already names). One
self-check catch during writing: the required literal phrase "known, accepted limit" in the second
regression answer had wrapped across a markdown line break inside a bold span, which reads
correctly when rendered but would fail a literal-substring check; fixed before committing Task 2.

## Deviations from Plan

None requiring a Rule 1/2/3 fix to code or test logic — this plan changes no code, only writes one
markdown file, exactly as scoped. One editorial self-correction (the "known, accepted limit"
line-wrap, described above) was made to the document before its Task 2 commit, not after — it is
recorded here for transparency but is not a deviation from the plan's substance, only from a first
draft's line-wrapping.

## Issues Encountered

None. The shipped analyser reproduced the expected 115/12 figures on the first run, with the same
twelve `file:line`/constant identities 11-RESEARCH.md's Part C table and `11-02-SUMMARY.md` both
already recorded — no tuning, no vocabulary adjustment, no discrepancy to investigate.

## Non-Vacuity Controls Observed to Fire (this session, verbatim commands and results)

- **Real-tree blast-radius probe** (the command recorded verbatim in
  `11-CLAIM-INVENTORY.md` § Measurement):
  `./.venv/Scripts/python.exe -c "...print('modules', len(files)); print('constants', len(cs)); print('hits', len(hits)); print('already_marked', len(marked))..."`
  → **`modules 8` / `constants 115` / `hits 12` / `already_marked 0`**, plus all twelve
  `file:line`/constant/matched-phrase rows, matching 11-RESEARCH.md and 11-02-SUMMARY.md exactly
- **Vocabulary-exclusion probe** (the command recorded verbatim in
  `11-CLAIM-INVENTORY.md` § Deliberately Excluded Vocabulary):
  `./.venv/Scripts/python.exe -c "...print('shipped', len(shipped)); print('widened', len(wide)); print('added', len(added))..."`
  → **`shipped 12` / `widened 19` / `added 7`**, plus the seven additional file:line/constant rows
- **Both tasks' `MISSING []` verify probes** — Task 1's four-section check and Task 2's five-section
  check both exit 0 with `MISSING []`, confirmed both immediately after each write and again
  post-commit
- **Bare-`python` sweep:** `grep -nE "(^|[^/])\bpython[ .]" 11-CLAIM-INVENTORY.md | grep -v venv` →
  no output (grep exit 1)
- **No source file changed:** `git status --porcelain=v1 -- src/` and `-- tests/` show only
  pre-existing untracked Wave 2D paths (`??`), zero `M` (modified-tracked) entries in either
  directory, both before and after this plan's commits
- **Full suite (run once, per stall-avoidance guidance):** `pytest -q` → **`1278 passed, 0 failed`**
  in `391.22s` — identical to `11-03-SUMMARY.md`'s own full-suite count, confirming this
  documentation-only plan changed no test behavior
- **Protected-worktree invariant:** 7 modified tracked / 249 untracked confirmed at session start;
  250 untracked while `11-CLAIM-INVENTORY.md` was new-but-uncommitted (expected, transient); back to
  **7 modified tracked / 249 untracked** after both task commits landed
- **Interpreter binding:** every command in this session used `./.venv/Scripts/python.exe`; no bare
  `python` was run

## User Setup Required

None — no external service configuration required.

## Next Phase Readiness

- The phase's measurement and decision record now exists before any of plans 11-05, 11-06, or
  11-07 touches a comment in `src/`. Each of those plans can cite this document's row numbers
  directly for its own disposition, per T-11-04-d.
- Row 8 (`CITED_FIELD_PATHS`) needs 11-07 to add a direct assertion on the constant to
  `test_module_constants_match_the_manifest_pinned_values` before marking it — flagged in this
  document's own Per-Hit Disposition row, not left implicit.
- No blockers identified for 11-05, 11-06, or 11-07.

---
*Phase: 11-controls-that-actually-enforce*
*Completed: 2026-09-05*

## Self-Check: PASSED

- `FOUND: .planning/phases/11-controls-that-actually-enforce/11-04-SUMMARY.md`
- `FOUND: .planning/phases/11-controls-that-actually-enforce/11-CLAIM-INVENTORY.md`
- `FOUND: d833415298` (Task 1 commit)
- `FOUND: 0b12148460` (Task 2 commit)
