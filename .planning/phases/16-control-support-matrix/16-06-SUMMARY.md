---
phase: 16-control-support-matrix
plan: "06"
subsystem: reconciliation-tooling
tags: [demo0, control-support-matrix, decision-record, ctrl-04, full-suite-reconciliation, t-1-28]

requires:
  - phase: 16-control-support-matrix
    plan: "05"
    provides: "The fully test-covered matrix module and schema (CTRL-02/04/06 checks, 106-item
      schema negative-control suite) this plan's decision record measures and cites"
provides:
  - "16-MATRIX-DECISIONS.md -- the phase's closed decision record: CTRL-04's smaller-defensible-
    profile position, every field added beyond spec section 5's nineteen, all ten condition
    predicates with their reason codes, the D16-12 reducer and D16-13 iff proof, D16-03/CTRL-05's
    measured rules-file absence, D16-14's shared token, an 18-item edge-probe reconciliation
    table, the four recalled prohibitions, and the phase's one full-suite measurement"
  - "tests/test_demo0_control_support_matrix.py -- test_the_decision_record_states_the_required_
    positions, test_every_test_the_decision_record_cites_exists,
    test_no_phase_sixteen_plan_invokes_a_bare_python (T-1-28, permanent gate over Phase 16's own
    plan text)"
  - "16-VALIDATION.md -- wave_0_complete: true, nyquist_compliant: true, 14-row Per-Task
    Verification Map for plans 16-01..16-06"
affects: [19-demo0-summary-and-report]

actuals:
  tokens: 12390
  tasks: 2
  commits: 2
  plan_head_before: "b2d8d22f29bf5324098c2b7f47029a2653f655ac"

tech-stack:
  added: []
  patterns:
    - "A decision record's every enforced-sounding claim cites a named tests/<file>.py::<name>
      that is itself checked by AST to exist as a top-level def, non-vacuously (a synthetic
      citation to a nonexistent test is independently proven to be caught) -- so the record
      cannot silently drift from the code it describes the way CLAUDE.md's own T-1-19/T-1-22/
      T-1-07 anecdote describes."
    - "T-1-28's interpreter-binding gate is applied to a phase's own plan and decision-record text,
      not only to its production code -- reusing the prior phase's detector functions by basename
      import rather than a second regex, so the two gates can never independently drift apart."
    - "A test-count reconciliation across a phase boundary is investigated by def-count diff
      against the git blob at the prior phase's own baseline commit, not asserted -- isolating
      exactly which files and how many tests account for a total that doesn't match the naive
      sum, before recording nyquist_compliant."

key-files:
  created:
    - .planning/phases/16-control-support-matrix/16-MATRIX-DECISIONS.md
  modified:
    - tests/test_demo0_control_support_matrix.py
    - .planning/phases/16-control-support-matrix/16-VALIDATION.md

key-decisions:
  - "The 18-item edge-probe reconciliation (17 authored + 1 flagged) in 16-MATRIX-DECISIONS.md
    section 10 was derived by enumerating every '(edge <requirement> <category>)' tag and every
    must_haves.prohibitions entry across plans 16-01 through 16-05's own frontmatter -- not
    invented to match the plan's own stated total. The count reconciled exactly against the
    plan's own '17 authored + 1 flagged = 18' instruction once CTRL-05's concurrency item was
    read as one edge item with two verification-tier legs (interrupted-write: explicit,
    parallel-writer: backstop, per the plan's own frontmatter object shape)."
  - "The full-suite collected-total discrepancy (1734 measured vs. 1716 = 1554 + 162 naively
    expected) was investigated, not smoothed over: git log 44c7a936be..HEAD (the commit range
    after Phase 15's own last budgeted full-suite run, 15-27) showed Phase 15's own gap-closure
    round 3 (plans 15-28..15-32) added 18 more def test_ functions to six pre-existing
    tests/test_demo0_*.py files Phase 16 never touches. 1554 + 162 + 18 = 1734 reconciles exactly,
    with zero residual drift -- unlike 15-AUTHORITY-DECISIONS.md's own one-test discrepancy, which
    needed a targeted fix, no fix was needed here."
  - "16-VALIDATION.md's status field was left draft, per the plan's own instruction that
    /gsd-validate-phase owns that field -- only wave_0_complete, nyquist_compliant, the Per-Task
    Verification Map, and the Wave 0 / Sign-Off checkboxes were populated here."
  - "No ruling was recorded on the CTRL-04 adequacy item (Manual-Only Verifications). VALIDATION's
    Sign-Off 'Approval' line states plainly that this is left to a human at /gsd-verify-work, per
    this plan's own CTRL-06 prohibition and CLAUDE.md's Human checkpoints section."

patterns-established:
  - "Reusing a prior phase's own interpreter/runner detector functions by basename import
    (from test_demo0_phase_governance import _line_has_offending_interpreter,
    _line_has_offending_runner) rather than writing a second regex, so a phase-16-scoped gate and
    the phase-15-scoped gate it extends can never independently diverge on what counts as
    offending."

requirements-completed: [CTRL-01, CTRL-02, CTRL-03, CTRL-04, CTRL-05, CTRL-06]

coverage:
  - id: D1
    description: "The decision record states CTRL-04's smaller-defensible-profile position
      verbatim, every D-number this plan's must_haves.truths names, the reducer/pattern
      constants, all nine machine-support state names, and the 17-authored-plus-1-flagged edge
      total"
    requirement: "CTRL-04"
    verification:
      - kind: unit
        ref: "tests/test_demo0_control_support_matrix.py::test_the_decision_record_states_the_required_positions"
        status: pass
    human_judgment: false
  - id: D2
    description: "Every tests/<file>.py::<name> citation in the decision record resolves to a
      real, top-level test function -- checked by AST, non-vacuous against a synthetic citation
      naming a test that does not exist"
    requirement: "CTRL-01"
    verification:
      - kind: unit
        ref: "tests/test_demo0_control_support_matrix.py::test_every_test_the_decision_record_cites_exists"
        status: pass
    human_judgment: false
  - id: D3
    description: "No Phase 16 *-PLAN.md, the decision record, or 16-RED-OBSERVATIONS.md instructs
      a reader to run an unbound interpreter or the bare pytest runner (T-1-28) -- a permanent
      gate reusing test_demo0_phase_governance.py's own two detector functions by basename,
      non-vacuous against a synthetic unbound line built from string fragments"
    requirement: "CTRL-01"
    verification:
      - kind: unit
        ref: "tests/test_demo0_control_support_matrix.py::test_no_phase_sixteen_plan_invokes_a_bare_python"
        status: pass
    human_judgment: false
  - id: D4
    description: "The phase's single budgeted full-suite run was taken exactly once (2 failed,
      1732 passed in 525.28s) and its two failures reconcile, by node ID, to exactly the
      developer's accepted RED-2/RED-3 residual -- no new failure, and both the collected-total
      and passed-count arithmetic are independently explained and recorded in
      16-MATRIX-DECISIONS.md section 11 and 16-VALIDATION.md's frontmatter"
    requirement: "CTRL-01"
    verification:
      - kind: other
        ref: "./.venv/Scripts/python.exe -m pytest -q -rf --basetemp=.pytest-temp (verbatim final
          line and FAILED lines recorded in 16-MATRIX-DECISIONS.md section 11); plan's own two
          acceptance-criteria commands both pass (MISSING: [] and True True 0 / [])"
        status: pass
    human_judgment: false
  - id: D5
    description: "The adequacy of CTRL-04's smaller-defensible-profile statement -- whether the
      written position is itself sufficient, not merely present -- is prose content no automated
      check can settle"
    requirement: "CTRL-04"
    verification: []
    human_judgment: true
    rationale: "16-VALIDATION.md's own Manual-Only Verifications row states this explicitly: a
      presence check can pin the sentence but not its adequacy. Left entirely to a human at
      /gsd-verify-work, per this plan's own CTRL-06 prohibition against an agent ruling on it."

duration: ~75min (approximate; PLAN_START_TIME not separately captured before context loading)
completed: 2026-09-11
status: complete
---

# Phase 16 Plan 06: Decision Record, Interpreter-Binding Gate, and the Phase's Full-Suite Reconciliation Summary

**Wrote `16-MATRIX-DECISIONS.md` from measured values (all ten condition predicates, the D16-12
reducer, an 18-item edge-probe reconciliation), added a permanent T-1-28 gate over Phase 16's own
plan text, and took the phase's single budgeted full-suite run (`2 failed, 1732 passed in
525.28s`) — its two failures reconcile exactly to the accepted RED-2/RED-3 residual, with no new
failure.**

## Performance

- **Duration:** ~75 min (approximate)
- **Completed:** 2026-09-11T18:09:25Z
- **Tasks:** 2
- **Files modified:** 3 (1 created, 2 modified)

## Accomplishments

- `16-MATRIX-DECISIONS.md`: a closed, eleven-section decision record following the
  `15-AUTHORITY-DECISIONS.md` genre. Measured `derived_counts` and `candidate_delta_summary`
  fresh from the live committed artifact (agreeing byte-for-byte with `16-01-SUMMARY.md` and
  `16-04-SUMMARY.md`); documented every recorded field addition beyond spec section 5's nineteen
  (D16-08, D16-15, D16-04); described all ten condition predicates with their reason codes,
  live-measured status sets, and Claude's-discretion choices; quoted `MACHINE_SUPPORT_STATE_
  PRECEDENCE` and proved why D16-13's iff holds; stated CTRL-04's position verbatim; recorded
  D16-03's measured rules-file absence and D16-14's shared token; and built an 18-item edge-probe
  reconciliation table (17 authored + 1 flagged) plus a four-row recalled-prohibitions table, both
  derived from the actual `(edge ...)`-tagged and `prohibitions`-tagged frontmatter entries across
  plans 16-01 through 16-05, not invented.
- `tests/test_demo0_control_support_matrix.py`: three new tests. `test_the_decision_record_
  states_the_required_positions` asserts every required substring is present. `test_every_test_
  the_decision_record_cites_exists` parses every `tests/<file>.py::<name>` citation with a regex,
  and for each one parses the target file's AST and asserts the name is a top-level `def` —
  non-vacuous against a synthetic citation naming a test that does not exist.
  `test_no_phase_sixteen_plan_invokes_a_bare_python` imports `_line_has_offending_interpreter` and
  `_line_has_offending_runner` from `test_demo0_phase_governance` by basename (never a second
  regex), scans every `16-*-PLAN.md` plus the decision record and `16-RED-OBSERVATIONS.md`, and is
  non-vacuous against a synthetic `"python -m pytest -q"` line built from string fragments so this
  test file's own source never carries the offending shape contiguously.
- The phase's single full-suite run: `./.venv/Scripts/python.exe -m pytest -q -rf
  --basetemp=.pytest-temp`, taken once in the background after two zero-python-process checks.
  Verbatim final line: `2 failed, 1732 passed in 525.28s (0:08:45)`. The two `FAILED` lines are
  exactly `tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_
  mask_hides_no_real_heading_in_the_committed_summaries` and `tests/test_governance_gate_mutation_
  kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module` — the developer's
  2026-09-09 D2 accepted residual, neither re-opened nor re-ruled. The collected total (`1734`)
  reconciles exactly against `1554` (Phase 15's own `15-27-SUMMARY.md` close figure) `+ 162`
  (Phase 16's own three new test files) `+ 18` (Phase 15's own gap-closure round 3, plans
  `15-28`..`15-32`, adding tests to six pre-existing `test_demo0_*.py` files Phase 16 never
  touches — confirmed by a `def test_`-count diff against the git blob at `44c7a936be`, Phase
  15's own last-budgeted-run commit). `16-VALIDATION.md`'s frontmatter is set `wave_0_complete:
  true` and `nyquist_compliant: true`; its Per-Task Verification Map now carries one row per task
  across all six plans (14 rows), and its Wave 0 / Sign-Off checkboxes are ticked.

## Task Commits

1. **Task 1: Tracer — write the decision record and make its positions, citations and commands
   checkable** - `0d27c2ea33` (test)
2. **Task 2: The phase's single full-suite run, reconciled by failing node ID** - `b01aa16c88`
   (docs)

_Note: this plan is `type: execute`, not `type: tdd`; Task 1 carries `type="tracer"` (a single
production-quality commit, its own `<verify>` re-run before Task 2 per the tracer feedback gate —
passed on first attempt, `3 passed`, so Task 2 proceeded without a HALT). Task 2 is a single
docs-only commit — no `src/` or `tests/` file was touched in Task 2._

## Files Created/Modified

- `.planning/phases/16-control-support-matrix/16-MATRIX-DECISIONS.md` - the phase's closed
  decision record (created in Task 1, section 11 filled in Task 2)
- `tests/test_demo0_control_support_matrix.py` - three new tests (Task 1)
- `.planning/phases/16-control-support-matrix/16-VALIDATION.md` - frontmatter, Per-Task
  Verification Map, Wave 0 and Sign-Off checkboxes (Task 2)

## Decisions Made

See `key-decisions` in frontmatter. In summary: the 18-item edge-probe table and the four-row
prohibitions table were both derived by enumerating the phase's own plan frontmatter, not
invented to hit a target number; the full-suite collected-total discrepancy was investigated to
its exact root cause (Phase 15's own later gap-closure plans) rather than accepted as unexplained
noise; `16-VALIDATION.md`'s `status` field was deliberately left `draft` for `/gsd-validate-phase`
to own; and no ruling was recorded on the CTRL-04 adequacy item, which stays a human-only item at
`/gsd-verify-work`.

## Deviations from Plan

None - plan executed exactly as written. Every implementation choice made (how to enumerate the
18 edge items, which named tests to cite in section 8, the exact wording of the reconciliation
investigation) falls within the plan's own `<action>` text or within Claude's-discretion rendering
choices already established by this phase's own `16-CONTEXT.md` and prior-plan precedent.

## Issues Encountered

None. The tracer feedback gate (Task 1's own `<verify>` re-run, `3 passed`) passed on first
attempt. The full-suite run's collected-total discrepancy (`1734` vs. the naively expected
`1716`) was not itself an issue with this plan's own work — it was investigated and fully
explained by Phase 15's own later plans, with zero residual drift once accounted for.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- `16-MATRIX-DECISIONS.md` and `16-VALIDATION.md` are the phase's complete written record;
  `/gsd-verify-work` has exactly one manual-only item to rule on (CTRL-04 adequacy), stated
  plainly in `16-VALIDATION.md`'s Manual-Only Verifications table and left unruled here.
- No checkpoint was reached or performed anywhere in this phase; nothing in this plan's output
  records a human ruling on anything.
- Phase 16's own plan text and decision record are now under a permanent T-1-28 interpreter-
  binding gate (`test_no_phase_sixteen_plan_invokes_a_bare_python`), which will also scan any
  future edit to these same documents.
- No blockers. This is the phase's final plan (wave 6 of 6).

## Self-Check

- `.planning/phases/16-control-support-matrix/16-MATRIX-DECISIONS.md` - FOUND, contains "smaller
  defensible" and "17 authored + 1 flagged = 18"
- `tests/test_demo0_control_support_matrix.py` - FOUND, 43 tests collected (40 prior + 3 new)
- `.planning/phases/16-control-support-matrix/16-VALIDATION.md` - FOUND, `wave_0_complete: true`,
  `nyquist_compliant: true`, 0 CR bytes
- Commit `0d27c2ea33` - FOUND in `git log --oneline --all`
- Commit `b01aa16c88` - FOUND in `git log --oneline --all`
- `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_control_support_matrix.py -k
  "decision_record or phase_sixteen_plan" --basetemp=.pytest-temp` - **3 passed** (Task 1's own
  `<verify>`)
- `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_control_support_matrix.py
  tests/test_demo0_control_support_matrix_schema.py
  tests/test_demo0_control_support_matrix_mutation_kills.py --basetemp=.pytest-temp` -
  **162 passed** (plan-level `<verification>`)
- `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_*.py
  tests/test_portfolio_enforced_claim_gate.py tests/test_lint_line_length_regression.py
  --basetemp=.pytest-temp` (after Task 1) - **392 passed, 0 failed** (orchestrator override #4;
  baseline 389 + 3 new tests)
- The phase's one full-suite run: `2 failed, 1732 passed in 525.28s (0:08:45)` — failures exactly
  `{RED-2, RED-3}`
- `./.venv/Scripts/python.exe -m ruff check tests/test_demo0_control_support_matrix.py` - All
  checks passed
- Line-length check (`len(l) > 100` over the edited test file) - `[]`
- `./.venv/Scripts/python.exe -m pytest -q tests/test_lint_line_length_regression.py
  --basetemp=.pytest-temp` - 8 passed
- `git status --short -- .planning/STATE.md .planning/ROADMAP.md .planning/REQUIREMENTS.md` -
  empty (orchestrator override #1: none of these three files touched by this plan)
- `git ls-files -- registry/ | wc -l` unchanged; `git diff --cached --name-only -- registry/`
  empty after every commit in this plan (nothing under `registry/` was staged)
- Post-commit tracked-modification count: `git status --porcelain | grep -c '^ M'` → `7`
  (matches Task 2's own acceptance criterion exactly, the pre-existing unrelated Wave 2D baseline)
- `git diff --diff-filter=D --name-only` over both commits - empty (no accidental deletions)

## Self-Check: PASSED

## Known Stubs

None. No `src/` or `schemas/` file was touched this plan; every claim in the decision record is
either a measured fact (with the command that produced it) or a citation to a named, existing
test.

---
*Phase: 16-control-support-matrix*
*Completed: 2026-09-11*
