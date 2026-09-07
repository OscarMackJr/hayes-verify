---
phase: 13-governance-coverage
plan: 08
subsystem: testing
tags: [governance-record, copy-and-scope, checkpoint-classifier, cert-03, lint-enforcement, pytest]

# Dependency graph
requires:
  - phase: 13-07
    provides: >-
      13-CERTIFICATION-RECOMMENDATION.md, seven sections, §1's full-suite row deliberately left
      deferred with a note naming this plan as the one that measures it
provides:
  - >-
    tests/test_governance_coverage_certification_recommendation.py -- the copy-and-scope sibling of
    tests/test_portfolio_certification_record.py, scoped to Phase 13's own recommendation document
    and its own 13-09-SUMMARY.md checkpoint record
  - >-
    13-CERTIFICATION-RECOMMENDATION.md §1's full-suite row, carrying the phase's one and only
    full-suite measurement (1304 passed, 0 failed, 1 skipped, 385.46s) alongside the figure it
    supersedes
affects: [13-09]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Copy-and-scope test-module sibling (third instance): every constant declared fresh and
      locally in the new module's own namespace; nothing in the analog is imported, edited, or
      parameterised"
    - "Four-state SUMMARY classifier (RULED / NOT PERFORMED / PARTIAL / DEFECT), scoped to a
      fresh, phase-authored RULING_HEADING literal"
    - "Task-opening-tag checkpoint-plan detector (tightened form), re-confirmed necessary against
      the real tree rather than assumed"

key-files:
  created:
    - tests/test_governance_coverage_certification_recommendation.py
  modified:
    - .planning/phases/13-governance-coverage/13-CERTIFICATION-RECOMMENDATION.md

key-decisions:
  - "No Phase-13-scoped closed-judgement re-presentation sweep shipped -- Phase 13 has no
    third-party closed judgement of its own that its own document could accidentally re-present;
    D4-15/D5-13/D7-02 stay Phase 9's own gate's concern and CERT-03 is not a prior closed judgement
    but the live question plan 13-09 puts"
  - "The full suite was measured exactly once, via a background run, after both Phase 13 test
    files were tracked -- 1304 passed, 0 failed, 1 skipped in 385.46s (0:06:25) at commit
    2e0ab09f62"

requirements-completed: []

# Metrics
duration: ~20min
completed: 2026-09-07
---

# Phase 13 Plan 08: GOV-04's copy-and-scope certification-recommendation gate Summary

**Third copy-and-scope sibling of the D4-15 checkpoint classifier, scoped to Phase 13's own
CERT-03 re-put, plus the phase's single full-suite measurement (1304 passed, 0 failed, 1 skipped,
385.46s) written into §1.**

## Performance

- **Duration:** ~20 min
- **Started:** 2026-09-07T17:14:58Z
- **Completed:** 2026-09-07T17:32:43Z
- **Tasks:** 2
- **Files modified:** 2 (1 created, 1 edited)

## Accomplishments

- Shipped `tests/test_governance_coverage_certification_recommendation.py`: the `RECOMMENDATION
  ONLY` marker gate, the section-1 bound-command attribution gate (with its non-vacuity control
  and three malformed-document raise controls), the four-state `_summary_state` classifier over
  `13-09-SUMMARY.md` with all seven state controls reproduced, a Phase-13-scoped checkpoint-plan
  detector, and an anti-fabrication sweep with its two-direction control.
- Confirmed, against the real tree rather than assumed, that the tightened task-opening-tag
  `_checkpoint_plans()` form is required here too: `13-01-PLAN.md` discusses
  `checkpoint:human-verify` in prose without carrying a task's own opening tag, so the bare-substring
  form would have over-detected it as a checkpoint plan. Only `13-09-PLAN.md` carries the real
  opening tag.
- Measured the phase's one and only full-suite run in the background (avoiding the 10-minute
  foreground timeout cap): **1304 passed, 0 failed, 1 skipped in 385.46s (0:06:25)** at commit
  `2e0ab09f62`. The one skip is the new gate's own checkpoint skip, correctly reporting
  `13-09-SUMMARY.md` as not yet executed.
- Wrote that figure into `13-CERTIFICATION-RECOMMENDATION.md` §1's full-suite row, preserving the
  superseded 1291/0/0 figure and its date in the same cell -- raw-byte comparison against the
  pre-edit commit confirms exactly one of 224 lines changed, no CRLF introduced.
- Re-ran the three `git ls-files`-derived surface gates (`test_aa4_suite_offline`,
  `test_aa4_suite_lint`, `test_lint_line_length_regression`) now that both Phase 13 test files are
  tracked, and re-ran the D12-19 membership probe under that same condition -- both green/`False`
  as required.

## Task Commits

Each task was committed atomically:

1. **Task 1: The copy-and-scope sibling gate for Phase 13's recommendation and ruling record** -
   `2e0ab09f62` (test)
2. **Task 2: The phase's single full-suite run, and section 1's final figure** - `051197af9c` (docs)

## Files Created/Modified

- `tests/test_governance_coverage_certification_recommendation.py` - Phase-13-scoped copy of the
  Phase 9 certification-record gate: marker gate, section-1 attribution gate, four-state
  classifier, checkpoint-plan detector, anti-fabrication sweep. 522 lines.
- `.planning/phases/13-governance-coverage/13-CERTIFICATION-RECOMMENDATION.md` - §1's full-suite
  row rewritten in place with the measured figure, its date, and the superseded figure it replaces.

## Decisions Made

- **No closed-judgement re-presentation sweep for Phase 13.** The plan left this as an explicit
  judgement rather than a mechanical copy. Phase 9's analog sweeps for `D4-15`/`D5-13`/`D7-02`
  because Phase 9's own document could accidentally re-present those three third-party closed
  judgements. Phase 13's recommendation already bounds those same three identifiers inside its own
  `## 3. Prior judgements, closed` section (built in plan 13-07), and this phase's one live
  judgement -- CERT-03 -- is not itself a *prior* closed judgement Phase 13 could re-present; it is
  the question plan `13-09` puts for the first time in this milestone. Building a fourth copy of
  the bounded-section-sweep mechanism with nothing of substance to sweep for would be scope without
  a corresponding risk. If a future plan finds a concrete re-presentation risk this reasoning
  missed, the mechanism (bounded-section exclusion, three-leg control) is the reusable shape named
  in `13-PATTERNS.md`.
- **The tightened checkpoint-plan detector form was re-verified necessary, not assumed.** Measured
  directly: `grep -l "checkpoint:human-verify" .planning/phases/13-governance-coverage/*-PLAN.md`
  returns `13-01-PLAN.md` and `13-09-PLAN.md`; `grep -l 'type="checkpoint:human-verify"'` returns
  only `13-09-PLAN.md`. The bare-substring form would have misidentified `13-01-PLAN.md` (which
  discusses the marker narratively, describing a different task's `checkpoint:human-verify` gate
  in prose) as a second checkpoint plan.
- **The full suite was run exactly once**, in the background to avoid the 10-minute foreground
  timeout, after both Phase 13 test files were tracked (Task 1's commit `2e0ab09f62`) so the
  measurement reflects everything Phase 13 itself has landed.

## `_checkpoint_plans()` output

```
1 ['13-09-PLAN.md']
```

## `RULING_HEADING` repr (verbatim, for plan 13-09 to copy character for character)

```
'## Checkpoint — Phase 13 CERT-03 re-put (blocking human ruling on the prepared, non-binding recommendation)'
```

Confirmed byte-identical to the literal heading text `13-09-PLAN.md` Task 2 already specifies, by
direct string comparison (`r.RULING_HEADING == target` printed `True`) against the exact line
`13-09-PLAN.md` carries. Its own permissible ruling states are referred to here only by constant
name (`VERBATIM_MARKER`, `NOT_PERFORMED_MARKER`, `PARTIAL_MARKER`) per this plan's output
instruction -- never by literal value in this document.

## Full-suite measurement

| Field | Value |
|---|---|
| Command | `./.venv/Scripts/python.exe -m pytest -q` |
| Result | **1304 passed, 0 failed, 1 skipped** |
| Duration | 385.46s (0:06:25) |
| Commit | `2e0ab09f62` |
| Run mode | Background (`run_in_background: true`), avoiding the 10-minute foreground timeout cap |
| The one skip | This plan's own new gate's checkpoint skip, naming `13-09-SUMMARY.md` as unexecuted -- expected and correct |
| Prior figure superseded | 1291 passed / 0 failed / 0 errors at commit `ca043e7122` (Phase 12's close) |

This is the phase's single full-suite budget, spent exactly once, per `13-VALIDATION.md` §
Sampling Rate and this plan's own `<environment_invariants>` item 7. No second full-suite run
occurred anywhere in this plan.

## Deviations from Plan

None - plan executed exactly as written. The one plan-flagged judgement call (whether to ship a
Phase-13-scoped closed-judgement sweep) was resolved as "no", with the reasoning recorded above
under Decisions Made, exactly as the plan's action text requested ("Record the decision either way
in `13-08-SUMMARY.md`").

## Issues Encountered

None. The full suite's wall-clock time (385.46s) fell inside the previously-measured 8.5–30 minute
range for this tree, closer to its faster end; running it in the background rather than the
foreground avoided any risk of the 10-minute tool timeout producing a false failure.

## User Setup Required

None - no external service configuration required.

## Verification Record

- `./.venv/Scripts/python.exe -m pytest -q -x tests/test_governance_coverage_certification_recommendation.py`
  exits 0 (7 passed, 1 skipped, both before and after §1's edit).
- `./.venv/Scripts/python.exe -m pytest -q -rs -x tests/test_governance_coverage_certification_recommendation.py`
  shows exactly one skip, reason: `unexecuted checkpoint plan(s), no SUMMARY yet: ['13-09-SUMMARY.md']`.
- `grep -c "pytest.skip(" tests/test_governance_coverage_certification_recommendation.py` returns
  `1`; an AST walk (`ast.NodeVisitor` tracking `ast.For` nesting) confirms the one `pytest.skip(`
  call at line 522 is not lexically inside any `for` block (`[(522, False)]`).
- `_checkpoint_plans()` prints `1 ['13-09-PLAN.md']`; `RECOMMENDATION_PATH` prints
  `C:\temp\standars\hayes-verify\.planning\phases\13-governance-coverage\13-CERTIFICATION-RECOMMENDATION.md`.
- `git diff --quiet -- tests/test_portfolio_certification_record.py tests/test_d8_closure_checkpoint_d4_15.py tests/test_d8_closure_checkpoint_d5_13.py tests/test_portfolio_envelope_boundary_agreement.py`
  exits 0; `git diff --quiet -- .planning/phases/09-coverage-matrix-portfolio-certification-gate/`
  exits 0.
- `./.venv/Scripts/python.exe -m pytest -q -x tests/test_portfolio_certification_record.py` exits 0
  (18 passed) -- Phase 9's own gate unaffected.
- `./.venv/Scripts/python.exe -m ruff check --select E501 --no-cache tests/test_governance_coverage_certification_recommendation.py`
  exits 0 (`All checks passed!`); `grep -c "noqa"` on the same file returns `0`.
- `grep -nE "(^|[^./A-Za-z_-])python[0-9]?[[:space:]]" tests/test_governance_coverage_certification_recommendation.py`
  matches exactly one line (`rejected_bare_interpreter = ("Fact E", "\`python -m pytest -q\`", "Measured E")`),
  a synthetic test datum representing the *rejected* bare-interpreter form the section-1 gate must
  refuse -- structurally identical to the same line already present, unwidened, in the shipped
  Phase 9 analog (`tests/test_portfolio_certification_record.py`'s own
  `test_the_bound_command_detector_rejects_an_unattributed_row`), which carries the identical shape
  for the identical reason. `grep -nE "\.py:[0-9]+"` on the same file returns no line
  (D11-04).
- `./.venv/Scripts/python.exe -m pytest -q` (the phase's one full-suite run): 1304 passed, 0
  failed, 1 skipped in 385.46s at commit `2e0ab09f62`.
- `./.venv/Scripts/python.exe -m pytest -q -x tests/test_aa4_suite_offline.py tests/test_aa4_suite_lint.py tests/test_lint_line_length_regression.py`
  exits 0 (48 passed), run after both new test files were tracked.
- `./.venv/Scripts/python.exe -c "import sys;sys.path.insert(0,'tests');import test_aa4_suite_offline as o;print(any('governance_coverage' in str(p) for p in o._derive_aa4_suite_surface()))"`
  prints `False` with both files tracked.
- `./.venv/Scripts/python.exe -m pytest -q -x tests/test_governance_coverage_certification_recommendation.py`
  exits 0 after §1's edit (7 passed, 1 skipped -- unchanged shape, new figure).
- `git diff --quiet -- .planning/phases/09-coverage-matrix-portfolio-certification-gate/ tests/test_portfolio_certification_record.py pyproject.toml src/`
  exits 0.
- Raw-byte comparison (Python, `bytes.split(b"\n")`, against `git show HEAD:<path>` at the pre-edit
  commit) confirms exactly one of 224 lines in `13-CERTIFICATION-RECOMMENDATION.md` changed (the
  full-suite row) and no line's terminator moved (`b"\r\n" in new` is `False` both before and after
  the edit).
- `git status --porcelain` after both commits shows no staged path outside the two Phase 13 test
  files (Task 1) and the one Phase 13 planning document (Task 2); the ~250 Wave 2D untracked paths
  are unchanged in count and unstaged.
- No file deletions in either commit's diff (`git diff --diff-filter=D --name-only HEAD~1 HEAD`
  empty after both commits).

## Next Phase Readiness

Plan `13-09` can now put the CERT-03 question at a real blocking checkpoint. `RULING_HEADING`'s
exact literal is recorded above for it to copy character for character. GOV-04 is **not** ticked --
plan `13-09`'s blocking human checkpoint has not been performed, and this plan's own classifier gate
still reports exactly one skip naming `13-09-SUMMARY.md` as unexecuted. No ruling was authored,
inferred, or implied anywhere in this plan's work.

## Self-Check: PASSED

- FOUND: `tests/test_governance_coverage_certification_recommendation.py`
- FOUND: `.planning/phases/13-governance-coverage/13-08-SUMMARY.md`
- FOUND: commit `2e0ab09f62` (Task 1)
- FOUND: commit `051197af9c` (Task 2)
- Confirmed `REQUIREMENTS.md`'s `GOV-04` row remains `- [ ]` (unticked) and `ROADMAP.md`'s
  `13-08-PLAN.md` checkbox is `[x]` while `13-09-PLAN.md` remains `[ ]`, both re-read after the
  `gsd-sdk` state/roadmap calls per the standing verify-don't-trust instruction.
