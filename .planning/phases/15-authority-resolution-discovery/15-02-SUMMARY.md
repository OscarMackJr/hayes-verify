---
phase: 15-authority-resolution-discovery
plan: 02
subsystem: infra
tags: [publication-classification, fail-closed, pure-function, dual-repository, authority-resolution]

# Dependency graph
requires: ["15-01"]
provides:
  - "src/hayes_verify/demo0_source_classifier.py -- pure four-state publication classifier (PUBLISHED/CANDIDATE/ACTIVATED/UNRESOLVED)"
  - "classify_source(*, exists, tracked, modified, ignored, draft_named, read_failed, activation_record=None) -> dict -- the seven-row decision table plus the ACTIVATED branch, keyword-only, fail-closed"
  - "classify_from_git_state(path, git_state, *, activation_record=None) -> dict -- adapter consuming plan 15-01's path_git_state shape"
  - "is_draft_named(path) -> bool -- basename-only _draft/.draft matcher, pinned against the real ../ems collision"
  - "published_activation_record(record) -> bool -- D15-09's ACTIVATED definition made executable"
affects: [15-03, 15-04, 15-05, 15-06, 15-07, 15-08, 15-09]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Fail-closed classification with an explicit default arm, taking already-resolved facts as parameters rather than re-deriving them from a live read -- the _block_enforcement_kind/_row_enforcement_kind (plan 13-02) shape, cited by name in D15-11"
    - "Paired emptiness/reachability non-vacuity tests, two adjacent functions never one -- 15-RESEARCH.md Pitfall 3, house convention from test_the_swept_module_discovery_pin_is_not_vacuous"
    - "Independent row-table restatement in the test file (_predicted_classification_from_measured_facts) so a live-tree assertion is not tautological against the module under test"

key-files:
  created:
    - src/hayes_verify/demo0_source_classifier.py
    - tests/test_demo0_source_classifier.py
  modified: []

key-decisions:
  - "Task 1's own acceptance criterion (grep -c \"import subprocess\\|from pathlib\\|demo0_git_reader\" returns 0) is stricter than a simple import check -- it forbids the literal substring 'demo0_git_reader' anywhere in the file, including prose. Docstrings that needed to reference plan 15-01's reader module were reworded to 'plan 15-01's git reader module' / 'plan 15-01's path_git_state-shaped dict' instead of naming the module by its literal filename, preserving the documentation intent without tripping the purity grep."
  - "The three tests that assert against the real ../ems tree independently re-derive the expected classification via _predicted_classification_from_measured_facts, a second, hand-written restatement of the seven-row table living only in the test file -- never a call back into classify_source/classify_from_git_state -- so the 'classification tracks the tree' assertion is not circular against the module it is testing."

requirements-completed: [AUTH-02]

# Metrics
duration: ~35min
completed: 2026-09-10
---

# Phase 15 Plan 02: Four-State Publication Classifier Summary

**Pure, fail-closed PUBLISHED/CANDIDATE/ACTIVATED/UNRESOLVED classifier over a seven-row precedence table plus a D15-09 ACTIVATED branch, with every row and the ACTIVATED partition's emptiness-and-reachability pair proven against the real `../ems` tree.**

## Performance

- **Duration:** ~35 min
- **Completed:** 2026-09-10T13:10:00Z (approx, session-relative)
- **Tasks:** 3 / 3
- **Files created:** 2

## Accomplishments

- `src/hayes_verify/demo0_source_classifier.py` declares all four classifications
  (`SOURCE_CLASSIFICATIONS == {'ACTIVATED', 'CANDIDATE', 'PUBLISHED', 'UNRESOLVED'}`) and all eight
  reason codes (`len(CLASSIFICATION_REASONS) == 8`), and imports nothing impure
  (`grep -c "import subprocess\|from pathlib\|demo0_git_reader"` returns `0`).
- `classify_source` implements the plan's seven-row precedence table exactly, in order, ending in
  a structural `AssertionError` backstop rather than an implicit `None` return, plus a keyword-only
  `activation_record` parameter giving `ACTIVATED` its own reachable branch per D15-09/Pitfall 3.
- `is_draft_named` matches both `_draft` and `.draft` forms on the basename only, verified against
  the real `../ems/config/license_compliance_policy.draft.yaml` collision and a six-name negative/
  positive battery.
- `tests/test_demo0_source_classifier.py` reports **10 passed, 0 failed** — the seven-row battery
  (asserting all seven observed reasons are distinct), the draft-override two-direction proof, the
  real-collision pin, the draft-matcher negative battery, the read-failure/absence split with its
  row-1-over-row-2 precedence leg, the gitignored-not-candidate leg, the two live tracked-and-
  modified EMS registries, the two untracked EMS onboarding files, and the paired
  `ACTIVATED`-emptiness/reachability tests.
- **Deliberate-break check performed and reverted** (Task 3 acceptance criterion): commenting out
  the `ACTIVATED` branch in `classify_source` made
  `test_the_classifier_can_reach_activated_given_a_published_activation_record` fail with
  `AssertionError: assert 'PUBLISHED' == 'ACTIVATED'`, while
  `test_the_activated_partition_is_empty_over_the_real_source_ledger` **still passed** (1 failed,
  1 passed out of the `-k activated` selection). The branch was restored immediately after, and
  `git diff --stat -- src/hayes_verify/demo0_source_classifier.py` showed the file back at its
  committed state before the task closed.

## Measured `path_git_state` facts for every real file the tests touched

| Path | Repository | exists | tracked | modified | ignored | → Classification / Reason |
|---|---|---|---|---|---|---|
| `config/license_compliance_policy.draft.yaml` | `../ems` | True | True | False | False | `CANDIDATE` / `SOURCE_DRAFT_NAMED` |
| `registry/adjudication_rules.json` | `../ems` | True | True | **True** | False | `CANDIDATE` / `SOURCE_TRACKED_BUT_MODIFIED` |
| `registry/policy_decisions.json` | `../ems` | True | True | **True** | False | `CANDIDATE` / `SOURCE_TRACKED_BUT_MODIFIED` |
| `registry/real_repository_onboarding_pilot_authority.json` | `../ems` | True | **False** | — | False | `CANDIDATE` / `SOURCE_UNTRACKED` |
| `registry/real_repository_onboarding_pilot_execution_prerequisites.json` | `../ems` | True | **False** | — | False | `CANDIDATE` / `SOURCE_UNTRACKED` |
| `registry/control_catalog.yaml` | `../ems` | True | True | False | False | `PUBLISHED` / `SOURCE_COMMITTED_AND_CLEAN` |
| `registry/wave2d/scope.json` | `../ems` | True | True | False | False | `PUBLISHED` / `SOURCE_COMMITTED_AND_CLEAN` |
| `registry/control_scope_registry.yaml` | `../ems` | True | True | False | False | `PUBLISHED` / `SOURCE_COMMITTED_AND_CLEAN` |
| `registry/archive_assessment_applicability_authority.json` | `../ems` | True | True | False | False | `PUBLISHED` / `SOURCE_COMMITTED_AND_CLEAN` |
| `registry/wave2d_evaluator_registry_v1_5.json` | hayes-verify | True | True | False | False | `PUBLISHED` / `SOURCE_COMMITTED_AND_CLEAN` |
| `registry/wave2d_evaluator_registry_v1_8_draft.json` | hayes-verify | True | **False** | — | False | `CANDIDATE` / `SOURCE_DRAFT_NAMED` |

All 11 real-source-ledger paths (9 EMS + 2 Hayes) classify at something other than `ACTIVATED`,
confirmed live by `test_the_activated_partition_is_empty_over_the_real_source_ledger`. `modified`
reads `True` for the two untracked files because `git status --porcelain` reports non-empty output
for any untracked path; this has no effect on the result since row 5 (`not tracked`) short-circuits
before row 6/7 are ever reached.

## Task Commits

1. **Task 1: Write the four-state publication classifier** — `a7816a7` (feat)
2. **Task 2: Pin the decision table, the draft matcher, and the read-failure/absence split** — `53df5d3` (test)
3. **Task 3: Prove the ACTIVATED partition empty AND the ACTIVATED state reachable** — `eaff407` (test)

No separate plan-metadata commit in this run — STATE.md/ROADMAP.md/REQUIREMENTS.md are
orchestrator-owned per the repository overrides and are not touched by this executor.

## Files Created/Modified

- `src/hayes_verify/demo0_source_classifier.py` (219 lines) — the four closed classification
  constants, eight closed reason constants, `is_draft_named`, `published_activation_record`,
  `classify_source` (the seven-row table plus the `ACTIVATED` branch), and
  `classify_from_git_state` (the adapter to plan 15-01's `path_git_state` shape).
- `tests/test_demo0_source_classifier.py` (441 lines, 10 tests) — decision-table battery, draft
  override in both directions, the real collision pin, draft-matcher negative battery,
  read-failure/absence split with precedence leg, gitignored-not-candidate, two live-tree
  registry tests each with an independent row-table restatement for their expected value, and the
  paired `ACTIVATED` emptiness/reachability tests.

## Decisions Made

- Followed the plan's literal decision table, function signatures, and test names throughout. Two
  judgement calls were needed to satisfy a stricter-than-expected acceptance criterion and to keep
  the two live-tree tests from being tautological against the module under test — both recorded
  under Deviations below and in `key-decisions` in the frontmatter.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 3 - Blocking issue, caught before commit] Task 1's purity grep failed on first run: `grep -c "import subprocess\|from pathlib\|demo0_git_reader"` returned `3`, not `0`**
- **Found during:** Task 1, acceptance-criteria verification
- **Issue:** The acceptance criterion's grep pattern matches the literal substring
  `demo0_git_reader` anywhere in the file, not merely an `import` statement. The module's own
  docstrings (module docstring, and `classify_from_git_state`'s docstring) named plan 15-01's git
  reader module by its filename in prose three times, to explain the adapter relationship — none
  of which is an actual import, but the acceptance criterion's grep is a blunt substring match with
  no way to distinguish prose from code.
- **Fix:** Reworded the three docstring mentions to refer to "plan `15-01`'s git reader module" /
  "plan `15-01`'s `path_git_state`-shaped dict" instead of the literal module filename, preserving
  the same documentation content without the literal substring. Also fixed an unrelated E501 (one
  line at 104 columns, over the project's 100-column limit) discovered by the same verification
  pass, by wrapping `SOURCE_CLASSIFICATIONS`'s frozenset literal onto two lines.
- **Files modified:** `src/hayes_verify/demo0_source_classifier.py` (same commit as Task 1, not a
  separate fix commit — caught before the task's single commit was made).
- **Verification:** re-ran all five Task 1 acceptance-criteria commands; all five now pass,
  including the grep returning `0` and `ruff check` reporting `All checks passed!`.
- **Committed in:** `a7816a7` (Task 1 commit).

**2. [Rule 2 - Missing critical correctness property, caught before commit] The two tests
comparing against the real `../ems`/Hayes tree needed an independent expected-value derivation,
not a call back into the module under test**
- **Found during:** Task 2, writing
  `test_the_two_live_tracked_and_modified_ems_registries_classify_candidate` and
  `test_the_two_untracked_ems_onboarding_files_classify_candidate`
- **Issue:** The plan's action text says each test must "assert the classification equals what the
  row table predicts from that file's own measured `path_git_state`," rather than a fixed literal
  — because if either cited file has since been committed, the correct expected value legitimately
  changes. The only available implementation of "the row table" is `classify_source` itself, so a
  naive implementation would have called `classify_from_git_state` to compute the expected value
  and then asserted it against... the same call's own result, which proves nothing (the class of
  defect this repository's CLAUDE.md and STATE.md both name explicitly as its "signature defect
  class").
- **Fix:** Added `_predicted_classification_from_measured_facts`, a second, independent, hand-
  written restatement of the seven-row precedence table living only in the test file (never
  calling `classify_source`/`classify_from_git_state`), used by both live-tree tests to compute
  their expected value from the same measured `git_state` dict the module under test also
  consumes. A genuine defect in `classify_source`'s precedence order would now produce a mismatch
  between the two independent implementations, rather than trivially agreeing with itself.
- **Files modified:** `tests/test_demo0_source_classifier.py` (same commit as Task 2, not a
  separate fix commit).
- **Verification:** `pytest -q tests/test_demo0_source_classifier.py` — all tests pass; manually
  confirmed the helper's seven branches match `classify_source`'s seven rows by inspection.
- **Committed in:** `53df5d3` (Task 2 commit).

---

**Total deviations:** 2, both auto-fixed under Rules 2/3 before their respective task commits, no
scope or D15-xx decision affected by either.
**Impact on plan:** Neither affected correctness of the shipped classifier or its test coverage —
both were caught during the plan's own verification pass, before any commit, and both are the kind
of "the acceptance criterion is stricter/more precise than a first-pass implementation" finding
this project's standing convention (Rules 1-3) exists to auto-resolve without a checkpoint.

## Issues Encountered

None beyond the two items above.

## Self-Check

- `src/hayes_verify/demo0_source_classifier.py` — FOUND
- `tests/test_demo0_source_classifier.py` — FOUND
- Commit `a7816a7` — present in `git log --oneline --all`
- Commit `53df5d3` — present in `git log --oneline --all`
- Commit `eaff407` — present in `git log --oneline --all`

## User Setup Required

None — no external service configuration required.

## Next Phase Readiness

`classify_source` and `classify_from_git_state` are ready for plan `15-03`'s AUTH-02 RED-first
mandate (the two untracked EMS onboarding files, D15-10's fixtures, are already confirmed
`CANDIDATE` here) and for every later Phase 15 plan needing a publication classification for a
cited source path. No blockers identified for the remainder of Phase 15.

---
*Phase: 15-authority-resolution-discovery*
*Plan: 02*
*Completed: 2026-09-10*
