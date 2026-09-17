---
phase: 21-contracts-the-contracts-review-gate
plan: 05
subsystem: contracts
tags: [credential-sweep, d21-16, d21-16a, t-1-28, demo1a, governance, throwaway-repository]

# Dependency graph
requires:
  - phase: 21-contracts-the-contracts-review-gate
    plan: 03
    provides: "the CONTRACT-03 assessment-package schema and demo1a_contracts.assessment_package_problems,
      whose committed valid fixture this plan's canonical-JSON copy is derived from"
  - phase: 21-contracts-the-contracts-review-gate
    plan: 02
    provides: "test_demo1a_profile_consumption_gate._init_throwaway, reused here to build the
      throwaway repository the planted-marker negative controls run inside"
provides:
  - "tests/fixtures/demo1a/golden/phase21-sweep-coverage/package.json: the schema-valid golden
    fixture at the proposed golden location, measured on the repository-wide credential sweep's
    own scanned surface -- the fact the 21-07 decision-record location item (D4) cites"
  - "tests/test_demo1a_golden_package_sweep_coverage.py: D21-16/D21-16a coverage proof binding to
    tests/test_aa4_suite_credential_sweep.py's repository-wide sweep (never the Phase-1 sweep),
    with a planted-marker positive control and an ignored-run-root negative/boundary control, both
    run in throwaway repositories"
  - "tests/test_demo1a_phase21_governance.py: the T-1-28 interpreter-binding sweep over every
    21-*.md document, superseding Repository override 17's manual one-liner"
affects: [21-06-remaining-contract-plans, 21-07-decision-record, 26-package-writer-and-entry-point]

# Actuals (#2632) -- pairs with the plan's `estimate` to calibrate future estimates.
actuals:
  tokens: 9560
  tasks: 2
  commits: 2
  plan_head_before: e30452673b2da1e094030e7ce2d2fc54d3d9b347

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "REPO_ROOT monkeypatch against the real sweep module (test_aa4_suite_credential_sweep,
      imported by alias, never by from-import) is the seam that proves a claim about the real
      sweep's coverage without re-implementing any of its predicates -- _run_git_ls_files and
      _scan_surface_collecting_skips both read the module-global REPO_ROOT, so patching it and
      calling the real test function exercises the exact code path."
    - "A negative control that could raise AssertionError for the wrong reason (the throwaway
      repository's tiny surface never matches _PINNED_UNREADABLE_PATHS, so the real sweep's later
      skipped-set assertion also fails) is disarmed by asserting the offender-message substring,
      not just catching the exception -- the same discipline both the positive and the boundary
      control in this plan apply."

key-files:
  created:
    - tests/fixtures/demo1a/golden/phase21-sweep-coverage/package.json
    - tests/test_demo1a_golden_package_sweep_coverage.py
    - tests/test_demo1a_phase21_governance.py
  modified:
    - .planning/phases/21-contracts-the-contracts-review-gate/21-RED-OBSERVATIONS.md

key-decisions:
  - "D21-16a's ruling was implemented exactly as amended: the coverage test binds to
    tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository,
    never to tests/test_aa4_launcher_purity.py::test_no_key_material_in_repository or its
    PHASE_FILES_OWNED tuple. Both Phase-1 files stayed byte-unchanged for both tasks, confirmed by
    git diff --quiet in every acceptance check."
  - "The RED-OBSERVATIONS.md entry for Task 2 quotes the clean, second failing assertion
    (test_the_excluded_research_document_offends_only_on_its_pinned_lines's assert len(...) == 1)
    rather than the bare-python test's own failure message. The bare-python failure's own message
    necessarily reproduces 21-RESEARCH.md's offending line text verbatim (that is what the test
    reported), and RED-OBSERVATIONS.md is itself a 21-*.md document reached by this plan's own new
    governance sweep -- quoting it verbatim would have made the RED record itself fail the gate it
    documents, once committed. Recorded as a deviation below."
  - "test_a_marker_under_the_ignored_run_root_is_off_the_sweep_surface catches AssertionError with
    a bare try/except rather than pytest.raises, because the throwaway repository's skipped-path
    set never equals the nine-entry _PINNED_UNREADABLE_PATHS tuple either way -- the real sweep
    function is expected to raise regardless of the offender-message outcome, and the test's only
    claim is about what the message does or does not contain when it does."

patterns-established:
  - "Pattern 5 (D21-16/D21-16a): prove sweep coverage of a new fixture location by monkeypatching
    the real sweep module's REPO_ROOT inside a throwaway repository carrying a copy of this
    repository's own .gitignore, then calling the real test function under
    pytest.raises(AssertionError) and asserting the offender-message substring plus the specific
    planted path -- never a bare pytest.raises, and never a reimplementation of the sweep's own
    predicates. Phase 26's package writer and any later plan adding a new fixture-package location
    should reuse this shape rather than re-deriving it."

requirements-completed: [CONTRACT-04]

coverage:
  - id: D1
    description: "The credential-sweep coverage claim binds to
      tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository,
      never to tests/test_aa4_launcher_purity.py::test_no_key_material_in_repository or its
      PHASE_FILES_OWNED tuple, both of which stay byte-unchanged (D21-16, D21-16a)"
    requirement: "CONTRACT-04"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_golden_package_sweep_coverage.py::test_every_golden_package_file_is_on_the_credential_sweep_surface"
        status: pass
      - kind: judgment
        ref: "git diff --quiet -- tests/test_aa4_launcher_purity.py tests/test_aa4_suite_credential_sweep.py; echo EXIT=$?"
        status: pass
    human_judgment: false
  - id: D2
    description: "Every file under the golden root is on the sweep's derived surface, is neither a
      pinned exclusion nor a pinned unreadable path, and is read without a skip; the golden file
      set equals the pinned tuple exactly"
    requirement: "CONTRACT-04"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_golden_package_sweep_coverage.py::test_the_golden_package_root_holds_exactly_the_pinned_fixture_files"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_golden_package_sweep_coverage.py::test_every_golden_package_file_is_on_the_credential_sweep_surface"
        status: pass
    human_judgment: false
  - id: D3
    description: "A planted token-shaped marker under the golden root of a throwaway repository
      makes the real sweep fail with its offender message naming the planted path, while the
      unmarked golden copy beside it is not named"
    requirement: "CONTRACT-04"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_golden_package_sweep_coverage.py::test_a_marker_planted_in_the_golden_directory_fails_the_repository_wide_sweep"
        status: pass
    human_judgment: false
  - id: D4
    description: "The same marker under the ignored run root (evidence/demo1a_runs/) is absent
      from the sweep's derived surface and produces no offender message -- the boundary that makes
      the golden-location coverage claim meaningful, and a disclosure that ignored run output sits
      outside the sweep"
    requirement: "CONTRACT-04"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_golden_package_sweep_coverage.py::test_a_marker_under_the_ignored_run_root_is_off_the_sweep_surface"
        status: pass
    human_judgment: false
  - id: D5
    description: "The golden coverage fixture is a schema-valid, semantically valid assessment
      package with no problems, and is never the output of a run"
    requirement: "CONTRACT-04"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_golden_package_sweep_coverage.py::test_the_golden_fixture_package_is_schema_valid"
        status: pass
    human_judgment: false
  - id: D6
    description: "Every 21-*.md document is swept for an unbound interpreter or test-runner
      instruction, with 21-RESEARCH.md excluded only on its one pre-registered line (equality),
      all nine plan files reached, and the sweep observed firing on an injected line"
    requirement: "CONTRACT-04"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_phase21_governance.py::test_no_phase_twenty_one_document_invokes_a_bare_python"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_phase21_governance.py::test_every_phase_twenty_one_plan_is_reached_by_the_scanner"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_phase21_governance.py::test_the_scanner_reach_check_fires_on_a_withheld_plan"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_phase21_governance.py::test_the_excluded_research_document_offends_only_on_its_pinned_lines"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_phase21_governance.py::test_the_bare_python_sweep_fires_on_an_injected_line"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_phase21_governance.py::test_the_bound_interpreter_is_not_flagged"
        status: pass
    human_judgment: false

duration: ~45 min (dominated by two full tests/test_demo1a_*.py plan-end regression runs)
completed: 2026-09-17
status: complete
---

# Phase 21 Plan 05: Golden Package Sweep Coverage & Phase 21 Governance Summary

**Proved (not asserted) that the repository-wide credential sweep reaches the proposed golden
package location with a planted-marker positive control and an ignored-run-root boundary control,
both run against the real sweep module in throwaway repositories; and put every Phase 21 document
under a named interpreter-binding sweep, superseding Repository override 17's manual one-liner.**

## Performance

- **Duration:** ~45 min, dominated by two full `tests/test_demo1a_*.py` plan-end regression runs
  (517.43s/8m37s with one self-inflicted failure, then 502.39s/8m22s clean after the fix), both
  backgrounded per override 5/6
- **Started:** ~2026-09-17T18:10Z (estimated; `record_start_time` was not captured as a discrete
  variable this session, matching 21-04's own disclosure)
- **Completed:** 2026-09-17T18:55Z
- **Tasks:** 2
- **Files modified:** 4 (3 created, 1 modified)

## Accomplishments

- `tests/fixtures/demo1a/golden/phase21-sweep-coverage/package.json`: the canonical-JSON bytes of
  the 21-03 valid assessment-package fixture, placed at the proposed golden location -- byte-equal
  to its source, confirmed schema- and semantically-valid with zero problems.
- `tests/test_demo1a_golden_package_sweep_coverage.py`: five named tests. The membership and
  pinned-file-set tests prove the golden location is on `sweep._scanned_surface()` and outside both
  pinned exclusion/unreadable sets. The planted-marker test builds a throwaway repository carrying
  this repository's own `.gitignore`, monkeypatches the real sweep module's `REPO_ROOT`, and calls
  the real `test_no_real_credential_or_key_material_in_the_repository()` under
  `pytest.raises(AssertionError)`, asserting the offender-message substring and the planted path --
  and that the unmarked golden copy beside it is *not* named. The boundary test plants the same
  marker under the ignored `evidence/demo1a_runs/` root instead and asserts it never reaches the
  derived surface at all, so the coverage claim is meaningful rather than trivially true.
- `tests/test_demo1a_phase21_governance.py`: six named tests sweeping every `21-*.md` document
  under this phase's directory for T-1-28 interpreter-binding violations, importing the shared
  detectors from `test_demo0_phase_governance` by basename. All nine plan files are reached;
  `21-RESEARCH.md`'s one pre-registered false-positive line (220) is pinned by equality; the sweep
  is observed firing on an injected, fragment-assembled offender line; and the bound spelling is
  proven not flagged.
- Two RED-first cycles quoted in `21-RED-OBSERVATIONS.md`: Task 1's `4 failed in 1.00s` (the golden
  fixture moved to the scratchpad and back, never deleted or git-touched), and Task 2's
  `2 failed, 9 passed in 1.08s` (`_EXCLUDED_DOCUMENTS` temporarily emptied by hand on the
  not-yet-committed governance module, observing `21-RESEARCH.md`'s pinned line as an offender).
- Both closed-surface files (`tests/test_aa4_launcher_purity.py`,
  `tests/test_aa4_suite_credential_sweep.py`) stayed byte-unchanged across both tasks, confirmed by
  `git diff --quiet` in every acceptance check.

## Task Commits

Each task was committed atomically:

1. **Task 1: Tracer -- golden fixture package, its place on the repository-wide sweep surface, and
   a planted marker failing the real sweep in a throwaway repository** - `e6263c181a` (feat)
2. **Task 2: The ignored-run-root boundary leg, the Phase 21 interpreter sweep, and the RED
   record** - `dcf9cd9460` (test)

**Plan metadata:** `pending` (docs: complete plan -- this SUMMARY; per Repository override 10,
STATE.md/ROADMAP.md/REQUIREMENTS.md are untouched and no `state.*`/`roadmap.*`/`requirements.*`/
`phase.complete` helper was called)

## Files Created/Modified

- `tests/fixtures/demo1a/golden/phase21-sweep-coverage/package.json` - the golden fixture,
  canonical-JSON bytes of 21-03's valid package fixture
- `tests/test_demo1a_golden_package_sweep_coverage.py` - five named tests (D21-16/D21-16a
  coverage, planted-marker positive control, ignored-run-root boundary control), created in
  Task 1, extended in Task 2
- `tests/test_demo1a_phase21_governance.py` - six named tests, the T-1-28 sweep over every
  `21-*.md` document, created in Task 2
- `.planning/phases/21-contracts-the-contracts-review-gate/21-RED-OBSERVATIONS.md` - two RED runs
  appended (`21-05 Task 1`, `21-05 Task 2`)

## Decisions Made

- **D21-16a's binding implemented literally.** The coverage test imports
  `test_aa4_suite_credential_sweep` by alias (`import ... as sweep`), never
  `from test_aa4_suite_credential_sweep import ...`, so the real module's tests are never
  re-collected under a second name -- and calls the real
  `test_no_real_credential_or_key_material_in_the_repository()` function directly rather than
  reimplementing any of its predicates.
- **The offender-message substring is asserted, never a bare exception.** Both the positive
  planted-marker test and the boundary test account for the fact that a throwaway repository's tiny
  surface never satisfies the real sweep's later `skipped_set == _PINNED_UNREADABLE_PATHS`
  assertion either -- so `pytest.raises(AssertionError)` alone would prove nothing. The positive
  test asserts the offender-message prefix and the planted path are present, and the golden path is
  absent; the boundary test asserts the offender-message prefix is absent when the marker sits
  under the ignored run root.
- **The Task 2 RED record quotes the clean failing assertion, not the offending one (see Deviations
  below).**

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] A single-token over-length line in the new coverage test file**
- **Found during:** Task 2, running override 8's lint step
  (`tests/test_lint_line_length_regression.py`).
- **Issue:** The module docstring's own citation of the real sweep function's full dotted path
  (`` `tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository` ``)
  was a single unsplittable backtick-quoted token 101 columns wide, which would have silently
  widened the line-length regression gate's pinned single-token carve-out identity set beyond the
  one pre-existing, unrelated entry (`src/hayes_verify/demo1a_reconciliation.py`) the
  `<known_preexisting_failure>` block names.
- **Fix:** Split the citation into two shorter backtick-quoted tokens
  (`` `tests/test_aa4_suite_credential_sweep.py` ``'s own `` `test_no_real_credential_or_key_material_in_the_repository` ``)
  joined by prose, each under 100 columns, so the sentence wraps normally instead of forming one
  unsplittable token.
- **Files modified:** `tests/test_demo1a_golden_package_sweep_coverage.py`
- **Verification:** `ruff check` clean; `test_lint_line_length_regression.py` measured
  `1 failed, 7 passed` with the drift message naming only `demo1a_reconciliation.py` in `arrived`
  and nothing in `left` -- exactly the `<known_preexisting_failure>` block's acceptance criterion.
- **Committed in:** `e6263c181a` (Task 1 commit)
- **Disposition:** Resolved, not deferred -- a genuine drift this plan's own new file would have
  introduced into a shared gate.

**2. [Rule 1 - Bug] The Task 2 RED-OBSERVATIONS.md entry would have tripped this plan's own new
governance sweep**
- **Found during:** Task 2, the plan-end `tests/test_demo1a_*.py` regression run (first attempt).
- **Issue:** Override 18 requires quoting "one failing assertion verbatim" for each RED record.
  The first draft quoted `test_no_phase_twenty_one_document_invokes_a_bare_python`'s own
  `AssertionError`, whose message necessarily reproduces `21-RESEARCH.md`'s offending line 220 text
  verbatim (that is literally what the test reported). Because `21-RED-OBSERVATIONS.md` is itself a
  `21-*.md` document, and this plan's own new `test_demo1a_phase21_governance.py` sweeps every
  `21-*.md` document under the phase directory (`21-RESEARCH.md` is the *only* pinned exclusion),
  committing that quote made the plan-end regression fail on the RED record's own committed text --
  `561 passed, 1 failed` on the first full run.
- **Fix:** Re-pointed the Task 2 RED-OBSERVATIONS.md entry at the *second* failing assertion from
  the same RED run (`test_the_excluded_research_document_offends_only_on_its_pinned_lines`'s
  `assert len(_EXCLUDED_DOCUMENTS) == 1`), which reproduces nothing offender-shaped, and
  paraphrased the bare-python failure's own existence and cause in prose instead of quoting it --
  the same discipline `test_demo0_phase_governance.py`'s own docstring applies to its analogous
  false-positive paragraph. Override 18's letter ("one failing assertion verbatim") is satisfied by
  either of the two assertions that failed in the same RED run; the clean one was chosen.
- **Files modified:** `.planning/phases/21-contracts-the-contracts-review-gate/21-RED-OBSERVATIONS.md`
- **Verification:** The full `tests/test_demo1a_*.py` plan-end regression re-run reported
  `562 passed in 502.39s` with zero failures; a direct check of the two imported detectors against
  the committed `21-RED-OBSERVATIONS.md` bytes returned an empty offender list.
- **Committed in:** `dcf9cd9460` (Task 2 commit) -- caught and fixed before commit, never
  committed in the offending state.
- **Disposition:** Resolved, not deferred. This is a genuine, generalizable finding for later
  plans: any RED record quoting a bare-python-sweep failure's own message must quote a *different*
  failing assertion from the same run, or paraphrase, never quote that one verbatim.

### Out-of-scope discovery (already logged by prior plans, not re-logged)

`test_lint_line_length_regression.py::test_no_tracked_python_file_carries_an_over_length_line`
continues to fail with the identical drift message prior plans recorded
(`.planning/phases/21-contracts-the-contracts-review-gate/deferred-items.md`,
`.planning/WINDOWS.md` entry 2): a single-token carve-out line in
`src/hayes_verify/demo1a_reconciliation.py` (closed surface, override 15). Measured identically
after Task 1's Rule 1 fix above (`1 failed, 7 passed`, `demo1a_reconciliation.py` the only
`arrived` entry), confirming this plan introduced no new drift into that gate. Per the dispatch's
`<known_preexisting_failure>` block, this is the expected, accepted result and is not logged again
here.

---

**Total deviations:** 2 auto-fixed (both Rule 1, self-contained to this plan's own new files);
0 newly deferred.
**Impact on plan:** None on the plan's own correctness -- both fixes changed only this plan's own
new test/record content, never the code or schemas under test, and both are proven resolved by a
clean full-suite re-run.

## Issues Encountered

- **The plan-end regression run needed two attempts** because of Deviation 2 above -- the first
  run (`517.43s`) surfaced the self-inflicted governance-sweep failure, which was fixed and then
  reproven clean by a second full `tests/test_demo1a_*.py` run (`502.39s`). Both runs were
  backgrounded per override 5/6; the memory note's observed 8.5-30 minute full-suite variance did
  not apply here since this is the narrower `tests/test_demo1a_*.py` glob, not the full DEMO-0
  regression -- both runs landed within a few seconds of each other (~8m20s-8m37s).
- No other working-tree ordering mistakes; both tasks' RED-first cycles were captured cleanly, and
  the golden fixture's temporary scratchpad relocation (Task 1) and the governance module's
  temporary `_EXCLUDED_DOCUMENTS` edit (Task 2) were both restored by hand before their respective
  commits.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- The golden-location coverage fact (`D21-16`/`D21-16a`, measured rather than assumed) is ready for
  the `21-07` decision record's location item (D4) to cite directly.
- The Phase 21 interpreter-binding sweep (`tests/test_demo1a_phase21_governance.py`) now supersedes
  Repository override 17's manual one-liner for every remaining Phase 21 plan; later plans no
  longer need to run that one-liner by hand after writing a `21-*.md` document, though doing so
  remains harmless.
- The generalizable finding in Deviation 2 (never quote a bare-python-sweep failure's own message
  verbatim inside a `21-*.md` RED record once this sweep exists) applies to every remaining Phase
  21 plan's own RED-OBSERVATIONS.md entries.
- Both pre-existing carried items (the line-length carve-out pin drift in `demo1a_reconciliation.py`,
  and the general disclosure discipline) remain exactly as prior plans measured and disclosed them;
  neither is a blocker for `21-06` or later plans.
- STATE.md, ROADMAP.md and REQUIREMENTS.md remain untouched per Repository override 10; the
  orchestrator writes phase-end tracking by hand.

---
*Phase: 21-contracts-the-contracts-review-gate*
*Completed: 2026-09-17*

## Self-Check: PASSED

All created files confirmed present on disk
(`tests/fixtures/demo1a/golden/phase21-sweep-coverage/package.json`,
`tests/test_demo1a_golden_package_sweep_coverage.py`, `tests/test_demo1a_phase21_governance.py`).
Both task commits (`e6263c181a`, `dcf9cd9460`) confirmed present in `git log --oneline --all`.
