---
phase: 13-governance-coverage
plan: 10
subsystem: testing
tags: [governance-gate, checkpoint-classifier, pytest, ruff, gap-closure]

# Dependency graph
requires:
  - phase: 13-governance-coverage
    provides: "13-09-SUMMARY.md's genuine CERT-03 ruling, and 13-REVIEW.md's CR-01/CR-02/CR-03/WR-10/WR-11/IN-02/IN-05/IN-06 findings against tests/test_governance_coverage_certification_recommendation.py"
provides:
  - "A repaired four-state checkpoint classifier (_summary_state) whose PARTIAL branch enforces non-emptiness on both markers, matching its RULED and NOT PERFORMED branches"
  - "A line-anchored, field-marker-bounded _has_nonempty_line_after that a narrative marker mention can no longer satisfy"
  - "A section-1 row parser (_section_one_rows) that reports malformed rows (missing Bound command column, or entirely blank) instead of discarding them"
  - "A named, docstring-explained control pinning WR-10's deliberate fail-closed inversion"
  - "A checkpoint-plan set assertion by membership rather than exact-set equality (WR-11)"
  - "One name (PHASE_THIRTEEN_DIR) for the phase directory, IN-06's whitespace-token comparison, and IN-05's parameter annotations"
affects: ["13-11", "13-12", "13-13", "13-14"]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Governance-record classifiers must be observed RED against the unrepaired predicate before the fix is believed (this plan's own standard, applied to every finding it closes)"
    - "A field-marker line (VERBATIM_MARKER/PARTIAL_MARKER/NOT_PERFORMED_MARKER) now bounds a response paragraph the same way a Markdown heading does, so one field's response scan cannot walk into a different field's own marker line"

key-files:
  created: []
  modified:
    - "tests/test_governance_coverage_certification_recommendation.py"

key-decisions:
  - "Deviated from 13-REVIEW.md's literal CR-01 suggested fix: driving the review's own suggested code (CR-01's four-step PARTIAL branch plus CR-02's line-anchored _has_nonempty_line_after) against CR-01's own regression control (partial_empty) still classified PARTIAL, not DEFECT, because a blank line between VERBATIM_MARKER and PARTIAL_MARKER let the scan walk forward and find PARTIAL_MARKER's own line as 'non-blank content.' Added a field-marker boundary to _has_nonempty_line_after (stop at PARTIAL_MARKER/NOT_PERFORMED_MARKER's own line, not only at a Markdown heading) so the plan's own acceptance criterion (both Step A documents classify DEFECT) is actually met."
  - "IN-02's PHASE_DIR removal produced a substring-count check whose literal command (t.count('PHASE_DIR') == t.count('PHASE_THIRTEEN_DIR')) does not hold as stated -- 'PHASE_DIR' is not a substring of 'PHASE_THIRTEEN_DIR' ('PHASE_' is followed by 'THIRTEEN_DIR', not 'DIR', at that position). The substantive check (zero bare PHASE_DIR occurrences) was measured and holds; recorded here rather than silently reconciled."

requirements-completed: [GOV-04]

# Metrics
duration: ~30min
completed: 2026-09-07
---

# Phase 13 Plan 10: CR-01/CR-02/CR-03 classifier repair + WR-10/WR-11/IN-02/IN-05/IN-06 Summary

**Closed three CRITICAL fail-opens in the Phase 13 checkpoint classifier (an empty PARTIAL/RULED
ruling could pass, and a section-1 row missing its Bound command column was silently dropped) plus
five same-file hygiene findings, every fix backed by an observed-RED capture against the unrepaired
predicate.**

## Performance

- **Duration:** ~30 min
- **Completed:** 2026-09-07T23:10Z (last task commit `ec464ab29a`)
- **Tasks:** 3 (all `type="auto"`)
- **Files modified:** 1 (`tests/test_governance_coverage_certification_recommendation.py`)

## Accomplishments

- CR-01 closed: `_summary_state`'s PARTIAL branch now returns `DEFECT` unless `PARTIAL_MARKER` is
  present **and** both `VERBATIM_MARKER` and `NOT_PERFORMED_MARKER` are each followed by a
  non-empty response — matching what the DEFECT bullet already claimed.
- CR-02 closed: `_has_nonempty_line_after` now scans from the marker's own line-anchored occurrence
  (the same occurrence `_marker_line_present` keys on), so an earlier narrative, inline mention of
  the marker can no longer satisfy the emptiness check for a later, empty, line-anchored one.
- CR-03 closed: `_section_one_rows` now collects malformed rows (fewer than three cells, or every
  cell blank) into a `malformed` list and raises `AssertionError` naming every offending line,
  instead of silently discarding them; `_is_table_separator_row` itself now requires at least one
  non-blank cell so an all-blank row is no longer vacuously absorbed as a separator.
- WR-10 pinned: new
  `test_a_developer_response_quoting_the_not_performed_marker_classifies_defect` proves, in both
  directions, that a genuine approval quoting `RULING NOT PERFORMED` classifies `DEFECT`
  (fail-closed) while the same response with the quoted phrase removed classifies `RULED`. Its
  docstring states the four required things: this is fail-closed not a fail-open, the scan stays
  deliberately unanchored (anchoring it would make a genuine *decline* harder to assert), this
  control pins rather than removes the behaviour, and no real record is affected today.
- WR-11 de-pinned: `test_phase_thirteen_contains_at_least_one_checkpoint_plan` now asserts
  `"13-09-PLAN.md" in [...]` rather than `== ["13-09-PLAN.md"]`; the duplicate exact-set assertion
  was removed from the detector test, which now checks only non-vacuity of the pre-monkeypatch
  derived set.
- IN-02 corrected: the `PHASE_DIR = PHASE_THIRTEEN_DIR` alias is gone; `PHASE_THIRTEEN_DIR` is the
  only name, used by `_checkpoint_plans`, `_phase_thirteen_governance_record_documents`, and the
  test's `monkeypatch.setattr` target — confirmed by a standalone measurement that one
  monkeypatched value now redirects both functions together.
- IN-05 corrected: `tmp_path: Path, monkeypatch: pytest.MonkeyPatch` annotated.
- IN-06 corrected: `_row_names_a_bound_command` now compares the cell's first whitespace-delimited
  token against `_ALLOWED_BOUND_COMMAND_TOKENS` (`"./.venv/Scripts/python.exe"`, `"git"`, no
  trailing space needed), rejecting a mangled `./.venv/Scripts/python.exeX` cell a prefix match
  would have accepted.
- Test count: 8 → 9 (the one new WR-10 control). All eight prior functions unchanged by name.
- Real documents unaffected: `13-CERTIFICATION-RECOMMENDATION.md`'s section 1 still parses to
  **12** rows, all accepted; `13-09-SUMMARY.md` still classifies `RULED` under the repaired
  classifier — a regression check on the *code*, with the CERT-03 checkpoint neither re-opened,
  re-ruled, nor re-verified.

## Task Commits

Each task was committed atomically:

1. **Task 1: CR-01 and CR-02 — an empty ruling can never classify as a performed one** -
   `9cf95c90ad` (fix)
2. **Task 2: CR-03 — a section-1 row that drops its Bound command column is reported, not
   discarded** - `b359d4177f` (fix)
3. **Task 3: WR-10's named control, WR-11's de-pin, and the three same-file INFO corrections** -
   `ec464ab29a` (fix)

_No planning document was edited by this plan; `git diff --stat -- .planning/` returned no output
after every task._

## Files Created/Modified

- `tests/test_governance_coverage_certification_recommendation.py` — the four-state checkpoint
  classifier, the section-1 row parser, and their controls, repaired and extended per CR-01/CR-02/
  CR-03/WR-10/WR-11/IN-02/IN-05/IN-06.

## Observed-RED Captures (required per CLAUDE.md and this plan's own standard)

**CR-01**, pre-fix (`_summary_state(partial_empty)`, exact construction from `13-REVIEW.md` §
CR-01 — `RULING_HEADING`, blank, `VERBATIM_MARKER`, blank, `PARTIAL_MARKER`,
`NOT_PERFORMED_MARKER` + `" for the remainder"`):

```
'PARTIAL'
```

**CR-02**, pre-fix (narrative-then-empty section — a prose sentence naming `VERBATIM_MARKER`
inline, then the marker line-anchored with nothing after it, then a later `## Verification`
heading with content):

```
_marker_line_present     -> True
_has_nonempty_line_after -> True
_summary_state            -> 'RULED'
```

**CR-03**, pre-fix (`_section_one_rows` on a synthetic section 1 of six good rows, one
column-dropping row (`F-UNATTRIBUTED`, two cells), and one all-blank row):

```
rows parsed: 6 ['F0', 'F1', 'F2', 'F3', 'F4', 'F5']
```

Both the column-dropping row and the all-blank row vanished silently — no unattributed row was
reported.

## Post-fix Captures, Both Directions

```
CR-01 post-fix _summary_state(partial_empty)          -> DEFECT
CR-02 post-fix _summary_state(narrative_then_empty)     -> DEFECT
partial_text (shipped, non-empty PARTIAL)              -> PARTIAL   (unchanged)
ruled_text (shipped, non-empty RULED)                   -> RULED    (unchanged)
13-09-SUMMARY.md (real record)                          -> RULED    (regression check on the code
                                                                     only — CERT-03's checkpoint was
                                                                     not re-opened, re-ruled, or
                                                                     re-verified by this plan)
```

```
CR-03 post-fix _section_one_rows(synthetic doc) -> raises AssertionError:
  "section 1 holds malformed table row(s): ['| F-UNATTRIBUTED | measured earlier |', '|  |  |  |']"
CR-03 post-fix on the real 13-CERTIFICATION-RECOMMENDATION.md -> 12 rows, no raise
```

```
WR-10 quoting response ("don't record this as RULING NOT PERFORMED, I'm approving it") -> DEFECT
WR-10 non-quoting response ("don't decline this, I'm approving it")                     -> RULED
Live-record measurement: NOT_PERFORMED_MARKER in 13-09-SUMMARY.md's ruling section -> False
(WR-10's inversion is not live against any real record)
```

```
Derived checkpoint-plan set, all five gap-closure plan files (13-10..13-14) on disk:
['13-09-PLAN.md']
```

## Decisions Made

- **Deviation from 13-REVIEW.md's literal CR-01 fix (see `key-decisions` above and the docstring
  of `_has_nonempty_line_after`).** The review's suggested code for CR-01 (the four-step PARTIAL
  branch) and CR-02 (the line-anchored `_has_nonempty_line_after`), applied together exactly as
  written, do **not** make CR-01's own `partial_empty` regression document classify `DEFECT` — the
  blank line the fixture places between `VERBATIM_MARKER` and `PARTIAL_MARKER` lets the scan walk
  forward past the blank line and find `PARTIAL_MARKER`'s own line as "a non-blank line follows,"
  satisfying the emptiness check on content that was never a response. This was measured directly:
  driving the review's fix without a field-marker boundary still returned `'PARTIAL'` for
  `partial_empty`. Rather than accept a fix that fails the plan's own acceptance criterion, added a
  field-marker boundary to `_has_nonempty_line_after` — the scan now stops at the next line opening
  a *different* member of `_RULING_SECTION_FIELD_MARKERS` (`VERBATIM_MARKER`, `PARTIAL_MARKER`,
  `NOT_PERFORMED_MARKER`), the same way it already stopped at a Markdown heading. Verified this
  does not disturb the real record's `RULED` classification (no other field marker's line is
  reachable during a scan that starts and ends within a single field in the real document) nor the
  shipped `ruled_text`/`not_performed_text`/`partial_text` positive controls, all of which have
  their response text on the line immediately following the marker or on the marker's own line, so
  the boundary is never reached before real content is found.
- **IN-02's suggested verification command is imprecise, not wrong in substance.** The acceptance
  criterion's `t.count('PHASE_DIR') == t.count('PHASE_THIRTEEN_DIR')` check assumes `'PHASE_DIR'`
  is a substring of `'PHASE_THIRTEEN_DIR'`; it is not (`PHASE_` is followed by `THIRTEEN_DIR`, not
  `DIR`, at that position — `PHASE_THIRTEEN_DIR` never contains the eight-character run
  `PHASE_DIR`). Measured: `t.count('PHASE_DIR')` is `0`, `t.count('PHASE_THIRTEEN_DIR')` is `11` —
  not equal, but the substantive property IN-02 asks for (the bare alias name is gone entirely) is
  satisfied. Recorded rather than silently reconciled, per this project's standard for a plan's
  suggested check that does not hold as literally stated.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] `_has_nonempty_line_after` needed a field-marker boundary for CR-01's fix to
actually close CR-01**
- **Found during:** Task 1, Step A/B/C (driving the review's suggested CR-01/CR-02 fix against the
  plan's own required acceptance capture)
- **Issue:** Applying 13-REVIEW.md's literal suggested code for CR-01 and CR-02 left
  `_has_nonempty_line_after(section, VERBATIM_MARKER)` returning `True` for the `partial_empty`
  regression document, because the scan (correctly bounded only at a Markdown heading) walked past
  a blank line and found `PARTIAL_MARKER`'s own line as non-blank content. `_summary_state` still
  returned `'PARTIAL'`, not the `'DEFECT'` the plan's Task 1 acceptance criteria require.
- **Fix:** Added `_RULING_SECTION_FIELD_MARKERS` and bounded `_has_nonempty_line_after`'s
  following-lines scan at the next line opening a *different* field marker, in addition to the
  existing Markdown-heading boundary.
- **Files modified:** `tests/test_governance_coverage_certification_recommendation.py`
- **Verification:** `partial_empty` and the CR-02 narrative-then-empty document both classify
  `DEFECT` post-fix; `partial_text`, `ruled_text`, and the real `13-09-SUMMARY.md` are unaffected
  (captured verbatim above).
- **Committed in:** `9cf95c90ad` (Task 1 commit)

---

**Total deviations:** 1 auto-fixed (Rule 1 — bug fix required to meet the plan's own acceptance
criterion), plus 1 recorded-not-fixed observation (IN-02's verification command phrasing).
**Impact on plan:** The deviation strengthens CR-01's closure rather than narrowing it; no scope
creep — the fix stays inside `_has_nonempty_line_after`, the one function CR-02 already touches,
and every shipped control (including the real `13-09-SUMMARY.md` regression check) still passes.

## Issues Encountered

None beyond the deviation recorded above. The Bash tool intermittently failed with a Cygwin
`add_item` mount-table error mid-session (unrelated to this plan's content); each failure resolved
after 1-4 retries and no command was lost or silently skipped.

## User Setup Required

None — no external service configuration required.

## Next Phase Readiness

- CR-01, CR-02, CR-03 (the three CRITICALs `13-REVIEW.md` found in this file) are closed, each
  backed by an observed-RED capture.
- WR-10, WR-11, IN-02, IN-05, IN-06 — the same file's five remaining findings — are corrected or
  pinned.
- `13-REVIEW.md` was not edited (`git diff --quiet -- .planning/phases/13-governance-coverage/13-REVIEW.md`
  exits `0`); its finding IDs remain available for plan `13-14`'s disposition table, including the
  two deviations recorded in this SUMMARY for that table to cite.
- The CERT-03 governance record in `13-09-SUMMARY.md` was not touched, re-opened, re-ruled, or
  re-verified; it still classifies `RULED` under the repaired classifier.
- No full pytest suite run was taken by this plan (targeted, per-file runs only); the phase's one
  remaining full-suite run belongs to plan `13-14` as planned.
- Worktree baseline intact: `git status --porcelain` reports 8 modified tracked paths (7 pre-existing
  Wave 2D paths + this plan's one file) and 250 untracked paths, none newly introduced under
  `tests/` or `src/`.

---
*Phase: 13-governance-coverage*
*Completed: 2026-09-07*

## Self-Check: PASSED

- FOUND: `tests/test_governance_coverage_certification_recommendation.py`
- FOUND: `.planning/phases/13-governance-coverage/13-10-SUMMARY.md`
- FOUND commit: `9cf95c90ad` (Task 1)
- FOUND commit: `b359d4177f` (Task 2)
- FOUND commit: `ec464ab29a` (Task 3)
- FOUND commit: `d201c8d143` (this SUMMARY)
