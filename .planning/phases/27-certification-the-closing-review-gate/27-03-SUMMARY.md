---
phase: 27-certification-the-closing-review-gate
plan: 03
subsystem: testing
tags: [pytest, git-ls-tree, supersession-record, demo1a, reconciliation, ancestry]

# Dependency graph
requires:
  - phase: 27-certification-the-closing-review-gate
    plan: 02
    provides: DI-25-03a closed, DI-25-03b/DI-26-01/DI-26-02 recorded; DI-26-04 left as 27-03's own
      remedy
provides:
  - D27-17's eight new Phase 27 paths declared before any of them exists;
    PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS widened 26 -> 34, all four cardinality-pin
    literals moved together
  - DI-26-04 closed by a dated supersession record (D27-11): a fresh 289-row measurement taken
    after the last `.gitattributes` edit, naming its cause, leaving the Phase 20 record's own
    literals (BRANCH_MEASUREMENT_COMMIT, PRESENCE_COUNTS) untouched
  - The moved-path test's two-leg form, reading the dated record rather than any re-pinned literal
affects: [27-04, 27-05, 27-06, 27-07]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Dated supersession record, never a silent re-pin: a new JSON record under docs/demo1a/
      names its own measured_on date, its superseded/superseding commits and its cause, while the
      original record's literals stay exactly as measured (D20-13's supersession rule applied to
      D27-11)."
    - "A declared-path set widened once, in one edit, before any of the new paths exists --
      membership is never evidence a file exists."

key-files:
  created:
    - docs/demo1a/DEMO_1A_RECONCILIATION_SUPERSESSION.json
  modified:
    - src/hayes_verify/demo1a_profile_ancestry.py
    - tests/test_demo1a_profile_ancestry.py
    - tests/test_demo1a_reconciliation.py
    - .planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md

key-decisions:
  - "D27-17 implemented by design decision 2 (27-03-PLAN.md): the eight Phase 27 paths outside
    its planning directory are declared in one edit, before any of them exists; Phase 27's own
    planning-directory paths are deliberately not added, since doing so would fail
    test_the_phase_24_declared_paths_carry_no_escaping_shape."
  - "D27-11 implemented by design decision 4: the supersession's superseding_measurement_commit
    is HEAD at the moment of Task 3's measurement (Task 2's own commit), written down rather than
    inferred; the one moved tracked path is exactly .gitattributes."

patterns-established: []

requirements-completed: [CERTIFY-03, CERTIFY-01]

# Metrics
duration: ~46min
completed: 2026-09-25
---

# Phase 27 Plan 03: Declared-path widening and the dated RECON supersession Summary

**Widened `PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS` from 26 to 34 members (D27-17) and
closed DI-26-04 by writing `docs/demo1a/DEMO_1A_RECONCILIATION_SUPERSESSION.json`, a dated
re-measurement of the 289-path RECON population taken at commit `c237996abe39e005c0d4d686a07113ddf75cec84`
(after the last `.gitattributes` edit, `e492d4e979`), naming `.gitattributes` as the sole moved
path and leaving the Phase 20 record's own literals untouched.**

## Performance

- **Duration:** ~46 min
- **Started:** 2026-09-25T17:40:00Z (approx.)
- **Completed:** 2026-09-25T18:26:07Z
- **Tasks:** 3
- **Files modified:** 5 (4 source/test files, plus the ledger appended three times; one new JSON
  record created)

## Accomplishments

- `PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS` widened from 26 to 34 members: the eight new
  Phase 27 paths outside its planning directory (`docs/demo1a/DEMO_1A_RECONCILIATION_SUPERSESSION.json`,
  `tests/test_demo1a_phase27_governance.py`, `tests/test_demo1a_certification_replay.py`,
  `tests/test_demo1a_certification.py`, `docs/demo1a/DEMO_1A_CERTIFICATION.json`,
  `docs/demo1a/DEMO_1A_CERTIFICATION.md`, `docs/demo1a/DEMO_1A_CERTIFYING_MEASUREMENT.json`,
  `tests/test_demo1a_certification_gate_record.py`) declared before any of them exists. All four
  cardinality-pin literals (three named test pins plus a fourth, previously-unnamed positive
  control) moved from 26 to 34 together. DI-26-03's stale docstring sentence corrected in passing.
  GREEN: `80 passed` across `test_demo1a_profile_ancestry.py`, `test_demo1a_checkpoint_ancestry.py`,
  `test_demo1a_phase_governance.py`, `test_demo1a_profile_boundaries.py`.
- Five new tests added to `tests/test_demo1a_reconciliation.py` proving the supersession record's
  shape, ancestry (postdates `e492d4e979`) and freshness (re-derives every row from git and the
  builder rather than being typed), plus a pure in-memory negative control for the moved-path
  check. RED: `5 failed, 129 passed` (134 collected), exactly the modified moved-path test and the
  four new tests that depend on the record's presence; the fifth (pure) test passed immediately.
- `docs/demo1a/DEMO_1A_RECONCILIATION_SUPERSESSION.json` written by a bound-interpreter scratch
  script: 289 rows, `moved_paths == [".gitattributes"]` (`cfbe71d54975b36b7ebb60883211d02b94f3e517`
  -> `f609b4c5940caafbe6a980dc168ed77bf43b1c2f`), `presence_class_counts` matching the Phase 20
  pins exactly (`ABSENT 219, TRACKED_DIFF 19, TRACKED_SAME 3, UNTRACKED_SAME 38, UNTRACKED_DIFF
  10`). GREEN: `tests/test_demo1a_reconciliation.py` alone reads `134 passed`; the plan's full
  four-file verify command (`test_demo1a_reconciliation.py`, `test_demo1a_demo0_byte_unchanged.py`,
  `test_demo1a_phase26_governance.py`, `test_aa4_suite_credential_sweep.py`) reads `239 passed`, 0
  failed.
- `git diff --quiet HEAD~1 HEAD -- docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json
  src/hayes_verify/demo1a_reconciliation.py .gitattributes` printed `EXIT=0`: none of the three
  protected files was touched by either of this plan's last two commits. The Phase 20 record's own
  `BRANCH_MEASUREMENT_COMMIT` and `PRESENCE_COUNTS` literals are byte-identical to before this
  plan.

## Task Commits

Each task was committed atomically:

1. **Task 1: Declare Phase 27's eight new paths; cardinality pins moved 26 to 34** - `2f28cce2d8` (feat)
2. **Task 2: RED - supersession tests, moved-path test pointed at the dated record** - `c237996abe` (test)
3. **Task 3: GREEN - the supersession record written, DI-26-04 closed** - `53ff17b7b3` (docs)

**Plan metadata:** this commit (docs: complete plan) - see final commit below.

## Files Created/Modified

- `src/hayes_verify/demo1a_profile_ancestry.py` - `PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS`
  widened to 34 members; `_require_cardinality` literal moved to `34`; comment and docstring
  updated (DI-26-03).
- `tests/test_demo1a_profile_ancestry.py` - three named cardinality pins, plus a fourth
  (previously-unnamed) positive-control literal inside
  `test_the_cardinality_pin_fires_on_a_planted_short_set`, all moved from 26 to 34.
- `tests/test_demo1a_reconciliation.py` - `SUPERSESSION_RECORD_PATH`, `LAST_GITATTRIBUTES_EDIT_COMMIT`,
  `_moved_tracked_paths`, `_supersession`; five new tests; the moved-path test's two-leg form; one
  docstring sentence naming the first dated supersession.
- `docs/demo1a/DEMO_1A_RECONCILIATION_SUPERSESSION.json` (new) - the dated re-measurement of the
  289-path population, 289 rows, `moved_paths`, `presence_class_counts`, cause and authority.
- `.planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md` - three new
  sections (`## 27-03 Task 1`, `## 27-03 Task 2`, `## 27-03 Task 3`), each with dated baselines,
  runner lines, and the `DISPOSITION DI-26-03` / `DISPOSITION DI-26-04` lines.

## Decisions Made

- Design decision 2 (`27-03-PLAN.md`, D27-17): the eight Phase 27 paths outside its planning
  directory are declared in one edit, before any of them exists; the phase's own
  planning-directory paths are deliberately not added (disclosed reading, T-27-19, accepted low).
- Design decision 4 (`27-03-PLAN.md`, D27-11): the superseding measurement commit is HEAD at the
  moment of Task 3's own measurement (Task 2's commit), written down rather than inferred. The
  Phase 20 record's literals and `BRANCH_MEASUREMENT_COMMIT` stay exactly as measured -- this is a
  supersession by record, never a re-pin.
- No `.gitattributes` edit anywhere in this plan (design decision 1, `27-03-PLAN.md`): confirmed
  by `git diff --quiet HEAD -- .gitattributes` and by `git log -1 --format=%H -- .gitattributes`
  still reading `e492d4e979bd8262ee28e87f2cead69458b61e0a` after all three commits.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] A fourth, previously-unnamed `26` literal also had to move to `34`**
- **Found during:** Task 1, first GREEN verification attempt
- **Issue:** The plan's Task 1 `<behavior>`/`<action>` name exactly three test pins (`== 26`,
  grep-discoverable) as the surface to edit. A first GREEN run of the four-file verify command
  found a fourth occurrence: `test_the_cardinality_pin_fires_on_a_planted_short_set` (about line
  711) builds a `real` tuple of `(name, set, expected_count)` triples and asserts
  `ancestry._require_cardinality(name, paths, expected) is None` as a positive control alongside
  its two planted-failure legs. Its own literal for
  `PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS` was still `26`, so once the module moved to
  34 members this positive control raised `PathSetCardinalityError` -- a genuine, caused-by-this-
  task red (`1 failed, 79 passed in 352.87s`).
- **Fix:** The literal `26` at that one call site was changed to `34`, matching the module's own
  change. No other line in the function was touched; its two planted-failure legs (asserting
  against the unrelated, unchanged 4-member `PHASE_TWENTY_TWO_DEMO1A_PATHS` set) are untouched.
- **Files modified:** `tests/test_demo1a_profile_ancestry.py` (same file the plan's own Task 1
  already names).
- **Verification:** Clean re-run, `80 passed in 359.43s (0:05:59)`, 0 failed.
- **Committed in:** `2f28cce2d8` (Task 1 commit; both the fix and the discarded first attempt's
  figure are recorded in the ledger's Task 1 section as the deviation).

---

**Total deviations:** 1 auto-fixed (Rule 1, bug -- directly caused by this task's own edit, in
scope of the same file the plan already names).
**Impact on plan:** No test was relaxed, widened or deleted. The fix is the identical, single
change (26 -> 34) already being made everywhere else in the task, applied to a fourth call site
the plan's own grep-based accounting missed. No scope creep.

## Issues Encountered

- The user-level `sweep.py` PostToolUse hook (`.claude/hooks/sweep.py`) fired on every Edit to
  `tests/test_demo1a_reconciliation.py`, reporting "banned discovery token" hits for
  `applicability_state`, `run_evaluation`, `EvaluatorRegistry`, `collect_repository_evidence` and
  `live_evaluat`. This is a pre-existing false positive: those five tokens are literal fixture
  data in `_PHASE_FIFTEEN_TOKENS` (defined in this file since before this plan, used by
  `test_no_demo1a_module_carries_a_phase_fifteen_signature_token` to prove no *other* `demo1a_*`
  module carries them). Confirmed by `git show HEAD:tests/test_demo1a_reconciliation.py | grep
  -c ...` before this plan's first edit: the tokens were already present (6 occurrences) at the
  commit this plan started from. The hook scans the whole file's bytes on every edit rather than
  the diff, so it will keep firing on any future edit to this file regardless of content. No file
  was reverted or altered because of it; each edit's actual content was verified independently
  (ruff, line-length, CR-byte and diff checks) and the edits stand as intended.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- The Phase 27 declared-path set is at 34 and matches all four pins; 27-04 through 27-07's own
  new files are already named in it (design decision 2), so those plans do not need to widen the
  set again for their own files.
- DI-26-04 is closed with a dated, cited supersession record; DI-26-03 is corrected. Together with
  27-01's DI-25-01/DI-25-02 closures and 27-02's DI-25-03a closure, the eight Phase 26 close-run
  failures now stand at: DI-25-01 (x2) closed, DI-25-02 closed, DI-25-03a closed, DI-25-03b
  `UNFIXED_WITHIN_RULES` (routed to 27-05/27-07 as a checkpoint item by derivation), DI-26-01/
  DI-26-02 `V3_0_ACCEPTED_RESIDUAL` (already ruled, not a gap-closure target), DI-26-04 closed.
  Only DI-25-03b remains for a later plan to route into the checkpoint packet.
- The last `.gitattributes` edit in history is still `e492d4e979bd8262ee28e87f2cead69458b61e0a`
  (confirmed unchanged after this plan's three commits); D27-17's ordering constraint (no
  `.gitattributes` edit anywhere in Phase 27) still holds for 27-04 onward.
- Porcelain count returned to the `265` baseline after each of this plan's three commits; no
  `.venv` interpreter process was left running; `evidence/` is absent.

---
*Phase: 27-certification-the-closing-review-gate*
*Completed: 2026-09-25*

## Self-Check: PASSED

All six claimed files found on disk (`docs/demo1a/DEMO_1A_RECONCILIATION_SUPERSESSION.json`,
`src/hayes_verify/demo1a_profile_ancestry.py`, `tests/test_demo1a_profile_ancestry.py`,
`tests/test_demo1a_reconciliation.py`, `27-RED-OBSERVATIONS.md`, this file). All three task commit
hashes (`2f28cce2d8`, `c237996abe`, `53ff17b7b3`) found in `git log --oneline --all`.
