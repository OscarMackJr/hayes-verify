---
phase: 10-envelope-boundary-agreement
plan: 06
subsystem: testing, governance
tags: [ast-governance, pytest, gap-closure, cr-03, phase-10]

# Dependency graph
requires:
  - phase: 10-envelope-boundary-agreement
    plan: 05
    provides: "The complete tests/test_portfolio_envelope_boundary_agreement.py surface (64 tests
      before this plan), including the AST field-set gate's real-surface equality assertion
      (`_BOUNDARY_SURFACE_FUNCTIONS`) whose scope-declaration comment CR-03 found overclaiming"
provides:
  - "_BOUNDARY_ENTRY_POINTS, _called_names_within, _boundary_closure_call_forms,
    _BOUNDARY_CLOSURE_ALLOWED_BUILTINS, _BOUNDARY_CLOSURE_ALLOWED_METHODS -- the independent
    call-graph-closure derivation of the boundary surface, pinned equal to the hand-declared
    _BOUNDARY_SURFACE_FUNCTIONS by test_the_envelope_boundary_surface_scope_equals_the_entry_
    point_call_closure"
  - "test_the_envelope_boundary_surface_scope_derivation_fires_on_an_undeclared_helper -- the
    four-leg non-vacuity control proving the derivation can fire in both directions and is not
    an always-fails detector"
  - "A rewritten scope-declaration comment stating only the three assertions the shipped code
    now performs, closing CR-03's overclaim"
affects: []

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Call-graph closure derived independently of a hand-declared scope constant, then pinned
      equal to it by `==` (not `<=`), so both an undeclared addition and a stale declaration
      turn the pin red -- the general shape for making a declared-surface claim self-verifying
      rather than merely asserted in prose"

key-files:
  created: []
  modified:
    - "tests/test_portfolio_envelope_boundary_agreement.py"

key-decisions:
  - "Closure choice (a) -- call-graph derivation from the two named entry points -- was taken,
    exactly as the plan specified. Closure (b) -- narrowing the prose plus an `accept`
    disposition -- was explicitly NOT taken, because (a) was measured achievable by fixture
    test at plan-write time: the closure reachable from each entry point alone already equals
    today's `_BOUNDARY_SURFACE_FUNCTIONS` entries, so the derivation lands GREEN on the real
    surface with its power proven by synthetic offenders instead of narrowed to an accepted risk."

requirements-completed: [BOUNDARY-01]

# Metrics
duration: ~30min
completed: 2026-09-04
---

# Phase 10 Plan 06: Boundary Surface Call-Closure Derivation Summary

**Closed CR-03 (the one FAILED truth in 10-VERIFICATION.md) by deriving the AST field-set gate's
boundary surface independently, from a call-graph closure over the two named entry points, and
pinning it equal to the hand-declared `_BOUNDARY_SURFACE_FUNCTIONS` -- so an undeclared helper or
a stale declaration now turns the suite red instead of being silently invisible to the field-read
collector.**

## Performance

- **Duration:** ~30 min
- **Completed:** 2026-09-04
- **Tasks:** 2 completed
- **Files modified:** 1 (`tests/test_portfolio_envelope_boundary_agreement.py`)

## Measured Closure Sets (recorded verbatim, per the plan's own measured-facts block)

Measured with `./.venv/Scripts/python.exe` against the shipped source, both before writing code
(plan-write time) and re-confirmed by the shipped test at execution time:

- Module-level defs in `src/hayes_verify/portfolio_coverage_matrix.py`: `_build_column`,
  `_envelope_boundary_ok`, `_identity_is_the_five_kind_covering`, `build_coverage_matrix`.
- Module-level defs in `src/hayes_verify/portfolio_certification_gate.py`:
  `_certification_refusal_for_stream`, `_identity_is_the_five_kind_covering`,
  `evaluate_portfolio_certification`.
- Closure from `{_envelope_boundary_ok}` = `{_envelope_boundary_ok,
  _identity_is_the_five_kind_covering}`. `_build_column` is **not** in it -- it is called only
  from `build_coverage_matrix`, never from the boundary predicate, so the derivation does not
  sweep in `_build_column`'s reporting-only reads.
- Closure from `{_certification_refusal_for_stream}` = `{_certification_refusal_for_stream,
  _identity_is_the_five_kind_covering}`.
- Every `ast.Call` inside both closures has a `func` of type `ast.Name` or `ast.Attribute` --
  measured, no other shape exists in the real source. Name-call ids across both closures:
  `isinstance`, `len`, `set`, `any`, and `_identity_is_the_five_kind_covering` (a closure member,
  not an allowlist entry). Attribute-call attrs across both closures: `get`, `add`.

Both derived closures are **already equal** to today's `_BOUNDARY_SURFACE_FUNCTIONS` entries, so
the new test lands GREEN on the real surface, and its power is proven by four synthetic offenders
(Task 2) rather than by narrowing the claim.

## Closure Choice: (a), Not (b)

The plan named two possible closures for CR-03. **Closure (a) -- derive the scope by call-graph
closure from the two named entry points -- was taken**, exactly as specified. **Closure (b) --
rewrite the comment to a narrower claim and record an `accept` disposition for the residual risk
-- was explicitly NOT taken.** Derivation was achievable here by fixture test (confirmed by the
measured facts above matching the real surface exactly), so per `CLAUDE.md` § Threat models the
stronger mitigation was built rather than the risk being accepted.

## Accomplishments

- **Task 1** -- Added `_BOUNDARY_ENTRY_POINTS` (the two phase-domain functions named as call-graph
  roots, deliberately not seeding `_identity_is_the_five_kind_covering` as its own root, which
  would self-justify and prove nothing), `_called_names_within` (transitive closure over
  module-level defs, following only `ast.Name` calls whose id is itself a module-level def), and
  `_boundary_closure_call_forms` (classifies every `ast.Call` inside the closure into Name-call
  ids, Attribute-call attrs, or an "other shape" list -- what makes the closure claim honest
  rather than silently following only `Name` calls). Added the two call-form allowlists
  (`_BOUNDARY_CLOSURE_ALLOWED_BUILTINS` = `{isinstance, len, set, any}`,
  `_BOUNDARY_CLOSURE_ALLOWED_METHODS` = `{get, add}`), each with an inline comment naming why the
  member is safe to not follow. Added
  `test_the_envelope_boundary_surface_scope_equals_the_entry_point_call_closure`, asserting, per
  module: (1) the declared scope equals the derived closure by `==` (not `<=`, so both an
  undeclared helper and a stale declaration turn it red); (2) the closure is non-empty; (3) every
  Name-call not itself a closure member is in the builtins allowlist; (4) every Attribute-call
  attr is in the methods allowlist; (5) no call has any other `func` shape. Rewrote the scope
  comment at the former lines 726-734 to state only these three shipped assertions, citing
  `10-REVIEW.md` CR-03 as the finding it replaces.
- **Task 2** -- Added
  `test_the_envelope_boundary_surface_scope_derivation_fires_on_an_undeclared_helper`, four legs,
  every source an in-memory string parsed with `ast.parse` (D10-14 -- no file written, neither
  real module touched):
  - **Leg 1 (undeclared helper)** -- CR-03's own reproduction, inverted into a control. A helper
    called from `_envelope_boundary_ok` but not declared makes the closure `{_envelope_boundary_ok,
    _new_helper}`, which is asserted **not equal** to a synthetic declared set of
    `{_envelope_boundary_ok}` -- the exact comparison Task 1's real assertion performs would fail
    here.
  - **Leg 2 (stale declaration)** -- an entry point calling nothing, plus an uncalled module-level
    `_orphan_helper`. The derived closure equals `{_envelope_boundary_ok}` and is asserted **not
    equal** to a synthetic declared set including `_orphan_helper` -- proving the equality form
    (not a subset form) catches a declaration that has outlived its reason.
  - **Leg 3 (matched pair, clean control)** -- the real surface's own shape: the entry point calls
    exactly one declared helper. The derived closure equals both names exactly, proving the
    derivation reports agreement when agreement is real and is not an always-fails detector.
  - **Leg 4 (call form outside the allowlists)** -- `helpers.read(envelope)` and `sorted(envelope)`
    inside the entry point. `_boundary_closure_call_forms` reports `"read"` in the Attribute-attr
    set (not in `_BOUNDARY_CLOSURE_ALLOWED_METHODS`) and `"sorted"` in the Name-call-id set (not in
    `_BOUNDARY_CLOSURE_ALLOWED_BUILTINS`), proving Task 1's assertions (3) and (4) would fail on
    this source.

## Task Commits

Both tasks touch the same single file. Committed as two separate atomic commits, each staged by
explicit path, by temporarily removing Task 2's test before Task 1's commit and re-adding it
afterward -- so each commit's diff matches exactly one task's own scope.

1. **Task 1: Derive the boundary surface by call closure and pin it by equality** --
   `adeb27744c` (test)
2. **Task 2: Prove the derivation fires -- four synthetic offenders, none on disk** --
   `0ac13ba342` (test)

## Files Created/Modified

- `tests/test_portfolio_envelope_boundary_agreement.py` -- added `_BOUNDARY_ENTRY_POINTS`,
  `_BOUNDARY_CLOSURE_ALLOWED_BUILTINS`, `_BOUNDARY_CLOSURE_ALLOWED_METHODS`,
  `_called_names_within`, `_boundary_closure_call_forms`,
  `test_the_envelope_boundary_surface_scope_equals_the_entry_point_call_closure`,
  `test_the_envelope_boundary_surface_scope_derivation_fires_on_an_undeclared_helper`; rewrote the
  scope-declaration comment. File collection: 68 -> 69 (Task 1) -> 70 (Task 2), confirmed against
  the true pre-plan baseline by checking out this plan's own parent commit
  (`10a2cecc26`) into a disposable `git worktree` outside the protected tree and running
  `pytest tests/test_portfolio_envelope_boundary_agreement.py -q` there directly: `68 passed`.
  (The 10-05-SUMMARY's own "64" figure was correct *at 10-05's own close*; two later commits,
  `b14eab76c9` and `07e30d63c4`, added 4 more tests to this file during the phase's code-review
  fix pass before this plan began, bringing the true starting count to 68 -- matching this plan's
  own acceptance criteria exactly.) The worktree was removed after the check
  (`git worktree remove ... --force`); no file in the protected tree was touched by this
  verification.

## Verification (verbatim)

```
./.venv/Scripts/python.exe -m pytest "tests/test_portfolio_envelope_boundary_agreement.py::test_the_envelope_boundary_surface_scope_equals_the_entry_point_call_closure" -q
```
```
1 passed in 0.31s
```

```
./.venv/Scripts/python.exe -m pytest "tests/test_portfolio_envelope_boundary_agreement.py::test_the_envelope_boundary_surface_scope_derivation_fires_on_an_undeclared_helper" -q
```
```
1 passed in 0.29s
```

```
./.venv/Scripts/python.exe -m pytest tests/test_portfolio_envelope_boundary_agreement.py -q
```
```
70 passed in 0.32s
```

```
./.venv/Scripts/python.exe -m pytest -q
```
```
1258 passed in 209.86s (0:03:29)
```
Matches the plan's own predicted `70 passed` / `1258 passed`, 0 failed exactly.

```
grep -n "_BOUNDARY_ENTRY_POINTS" tests/test_portfolio_envelope_boundary_agreement.py | wc -l
```
`4` (>= the plan's required 3: definition, use in the closure-derivation test, use in the
non-vacuity control's four legs).

```
grep -c "silent narrowing of the gate" tests/test_portfolio_envelope_boundary_agreement.py
```
`0` -- the false completeness claim CR-03 found is gone.

```
grep -n "declined by call-graph\|declines call-graph inference" tests/test_portfolio_envelope_boundary_agreement.py
```
No output -- the comment no longer says the derivation was declined, because it is no longer
declined.

```
grep -n "tmp_path\|write_text" tests/test_portfolio_envelope_boundary_agreement.py
```
No output -- D10-14's in-memory-only construction holds for the whole file, including both new
tests.

```
./.venv/Scripts/python.exe -m ruff check tests/test_portfolio_envelope_boundary_agreement.py
```
`All checks passed!`

```
git diff --quiet -- schemas && echo SCHEMAS_UNTOUCHED
git diff --quiet -- pyproject.toml && echo PYPROJECT_UNTOUCHED
```
Both exit `0`.

```
git status --porcelain | wc -l
git status --porcelain | grep -c '^ M'
```
`257` total / `8` modified, at plan close -- matching the plan's own stated acceptance criterion
exactly (256 Wave 2D baseline + this plan's one edited tracked file; the 8 modified are the 7
pre-existing Wave 2D paths plus `.planning/STATE.md`, which the phase-10 orchestrator had already
modified, uncommitted, before this plan's executor started -- see Deviations below for why this
does not change the arithmetic against the plan's own prediction).

```
git diff --diff-filter=D --name-only HEAD~2 HEAD
```
No output -- no file was deleted by either commit.

## Decisions Made

No new judgement calls beyond the plan's own literal specification. Closure (a) was taken exactly
as the plan directed; the measured facts confirming it lands on the real surface without
widening were re-verified rather than re-derived (per the plan's own instruction not to
re-guess them).

## Deviations from Plan

### Auto-fixed Issues

None -- both tasks' code and test content were implemented exactly as the plan's `<action>`
blocks specified, and every named acceptance criterion passed without requiring a fix.

### Notes (not deviations, no code change)

**1. `.planning/STATE.md` was already modified, uncommitted, before this plan's execution began.**
Git status at plan start showed ` M .planning/STATE.md` with 6 insertions/6 deletions --
inspection of the diff shows it is the phase-10 orchestrator's own phase-start bookkeeping write
(`stopped_at`, `last_updated`, `last_activity`, `Plan: 1 of 10`, `Status: Executing Phase 10`),
made before this plan's executor was spawned, not anything this plan's tasks touched. This raises
the observed "modified tracked" count by one over the plan's own baseline arithmetic (7 Wave 2D
paths, not 8, at the moment the plan was written); the extra one is accounted for and does not
represent an out-of-scope edit by this plan. `.planning/STATE.md` will be updated again, and
committed, by this executor's own state-update and final-commit steps that follow this SUMMARY.

**2. Root-level `STATE.md` (untracked, `??`) is a distinct file from tracked
`.planning/STATE.md`** -- per `PROJECT.md` § Non-authoritative sources, the root-level file is a
recovery aid and not touched by this plan.

**Total deviations:** 0 auto-fixed. Two notes recorded for traceability; neither required a code
or test change.

## Issues Encountered

None.

## User Setup Required

None -- no external service configuration required.

## Next Phase Readiness

- CR-03, the one FAILED truth in `10-VERIFICATION.md`, is now closed by an independent derivation
  proven able to fire in both directions (undeclared helper, stale declaration) and proven not to
  be an always-fails detector (the matched-pair clean-control leg).
- `10-VERIFICATION.md`'s frontmatter still records `status: gaps_found` from the pre-fix
  measurement; this SUMMARY does not edit that report (it is a dated, timestamped artifact of its
  own verification run) -- a future re-verification pass or plan 10-10 (per STATE.md's
  gap-closure sequencing) is the correct place to record CR-03 as closed against the live tree.
- CR-04, WR-01..WR-07 remain open per the gap-closure plans 10-07..10-10 already scoped in
  `.planning/phases/10-envelope-boundary-agreement/` (per `STATE.md`'s own account of the
  five-plan gap-closure sequence).
- Full suite at this plan's close: **1258 passed, 0 failed** (1256 pre-plan baseline + this
  plan's 2 new tests). No regression anywhere in the tree.
- Wave 2D's protected-worktree baseline (7 modified tracked Wave-2D paths + 1 pre-existing
  `.planning/STATE.md` modification, 249 untracked) is unchanged in composition from this plan's
  start to its end; this plan added exactly one more tracked-file modification
  (`tests/test_portfolio_envelope_boundary_agreement.py`), now committed.

## Self-Check: PASSED

- `tests/test_portfolio_envelope_boundary_agreement.py` -- FOUND (confirmed via file read and
  `git log`).
- Commits `adeb27744c`, `0ac13ba342` -- both FOUND (`git log --oneline -3` above shows both, in
  order, immediately following the phase's prior HEAD).
- `70 passed` for the file alone, `1258 passed, 0 failed` for the full suite -- both re-verified
  against live command output immediately before writing this SUMMARY, not quoted from memory.
- `git status --porcelain | wc -l` = `257`, `grep -c '^ M'` = `8` -- re-counted immediately
  before writing this SUMMARY.
- `git diff --diff-filter=D --name-only HEAD~2 HEAD` -- re-run immediately before writing this
  SUMMARY, confirmed empty (no deletions).

---
*Phase: 10-envelope-boundary-agreement*
*Completed: 2026-09-04*
