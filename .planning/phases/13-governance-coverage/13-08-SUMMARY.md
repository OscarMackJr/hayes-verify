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

## `RULING_HEADING`, by reference (not reproduced here -- see below)

**Deliberately not quoted verbatim in this document.** This gate's own
`_phase_thirteen_governance_record_documents()` sweeps every `*-SUMMARY.md` in this phase
directory, including this one, for the literal `RULING_HEADING` text; a SUMMARY carrying that
heading with no ruling section following it classifies `DEFECT`, correctly, because no ruling has
been made yet. Reproducing the literal here the first time tripped the gate on this very file
(caught by the orchestrator's post-return spot-check, not by this plan's own verification pass,
because the SUMMARY was written after the gate's last run -- see Deviations below).

The authoritative source is `RULING_HEADING` in
`tests/test_governance_coverage_certification_recommendation.py`. Plan `13-09` copies the constant's
value from that module -- e.g. by importing the module and reading `r.RULING_HEADING`, or by
reading the constant's own source line -- character for character, exactly as this plan's own
acceptance criteria already required (`r.RULING_HEADING == target` printed `True` against the
literal `13-09-PLAN.md` Task 2 specifies, confirmed during this plan's execution and not
re-quoted here). Its own permissible ruling states are referred to here only by constant name
(`VERBATIM_MARKER`, `NOT_PERFORMED_MARKER`, `PARTIAL_MARKER`) for the same reason -- never by
literal value in this document.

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

**One auto-fixed defect, found post-return, not by this plan's own verification pass.**

### Auto-fixed Issues

**1. [Rule 1 - Bug] This plan shipped a gate its own SUMMARY then tripped**
- **Found during:** post-return orchestrator spot-check, after this plan had already reported
  completion.
- **Issue:** the first version of this document's own `RULING_HEADING` section reproduced the
  constant's literal value verbatim, in a fenced code block, "so plan `13-09` could copy it
  character for character." `_phase_thirteen_governance_record_documents()` -- the gate this
  same plan shipped in Task 1 -- sweeps every `*-SUMMARY.md` in the phase directory, including
  this one, for exactly that literal; a SUMMARY carrying `RULING_HEADING` with no ruling section
  following it (because no ruling has been made yet) correctly classifies `DEFECT`. This is the
  third time in this phase a draft has reproduced the exact string one of its own gate's
  acceptance criteria forbids -- the precise hazard named in this plan's own prompt context and
  in plan `13-06`'s precedent. This plan's own verification pass did not catch it because the
  SUMMARY was written, and the literal introduced, *after* the last gate run in this plan's own
  session; the self-check step confirmed the file existed and the commits existed, but did not
  re-run the gate against the file it had just written. The orchestrator's independent spot-check
  caught it; this plan's own process did not.
- **Fix:** the literal was removed from this document and replaced with a by-reference pointer
  naming `RULING_HEADING` by file and constant name
  (`tests/test_governance_coverage_certification_recommendation.py`), directing plan `13-09` to
  copy the constant's value from that module -- the authoritative source -- rather than from a
  quoted copy in this SUMMARY. The gate itself was **not** touched, weakened, rescoped, or
  line-anchored; the document was wrong, not the gate, and the remedy is the same one plan
  `13-06` applied to the identical hazard: describe the string by reference rather than
  reproduce it.
- **Files modified:** `.planning/phases/13-governance-coverage/13-08-SUMMARY.md` only (this
  file). `tests/test_governance_coverage_certification_recommendation.py` is untouched --
  confirmed by `git diff --quiet` against it before and after this fix.
- **Verification:** `./.venv/Scripts/python.exe -m pytest tests/test_governance_coverage_certification_recommendation.py tests/test_governance_coverage_phase_seven_security.py -q` now reports 11 passed, 1 skipped, 0
  failed (12 collected total across both files) -- the same 1 skip this plan's Task 1 always
  expected (naming `13-09-SUMMARY.md` as unexecuted), now reachable because the earlier
  assertion no longer raises before the loop's `pytest.skip(` call is reached. A phase-wide sweep
  (documented below) confirmed no other `*-SUMMARY.md` in the phase carries `RULING_HEADING` or
  either ruling-marker literal.
- **Committed in:** a disclosed follow-up commit, separate from this plan's two task commits.

---

**Total deviations:** 1 auto-fixed (1 bug, Rule 1).
**Impact on plan:** The defect was confined to this plan's own SUMMARY narration -- no test, no
gate, and no other governance record was altered. The gate's correctness is exactly what caught
the mistake; nothing about the gate's behavior was wrong or was changed.

### Phase-wide self-inclusion sweep (required by the orchestrator's remedy, item 2)

Every `.planning/phases/13-governance-coverage/*.md` file was checked for the `RULING_HEADING`
literal and for all three ruling-marker literals (`VERBATIM_MARKER`, `NOT_PERFORMED_MARKER`,
`PARTIAL_MARKER`), then the result was narrowed to files this gate actually sweeps --
`*-SUMMARY.md` only, per `_phase_thirteen_governance_record_documents()`'s own scoping.

| File | Literal(s) found | Swept by this gate? | Action |
|---|---|---|---|
| `13-08-SUMMARY.md` | `RULING_HEADING` | Yes | **Fixed above** -- the only offender |
| `13-08-PLAN.md` | `RULING_HEADING` | No -- `*-PLAN.md` is not in the swept glob | None needed; a plan document stating what heading a future task will write is expected prose, not a governance record |
| `13-09-PLAN.md` | `RULING_HEADING` | No -- `*-PLAN.md` is not in the swept glob | None needed; this is the plan that specifies the literal the checkpoint SUMMARY must carry |
| `13-07-PLAN.md` | `VERBATIM_MARKER`, `NOT_PERFORMED_MARKER` | No -- `*-PLAN.md` is not in the swept glob | None needed |
| `13-CONTEXT.md` | `NOT_PERFORMED_MARKER` | No -- not a `*-SUMMARY.md` | None needed |
| `13-PATTERNS.md` | `VERBATIM_MARKER`, `NOT_PERFORMED_MARKER`, `PARTIAL_MARKER` | No -- not a `*-SUMMARY.md` | None needed; this is the pattern-map document quoting the analog's own constants for reference |
| `13-RESEARCH.md` | `VERBATIM_MARKER`, `NOT_PERFORMED_MARKER`, `PARTIAL_MARKER` | No -- not a `*-SUMMARY.md` | None needed |

**Every other `13-0N-SUMMARY.md` (01 through 07) was checked individually and carries none of
the four literals.** `13-08-SUMMARY.md` was the only offender, and it is now fixed. No fourth
self-inclusion instance was found.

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
