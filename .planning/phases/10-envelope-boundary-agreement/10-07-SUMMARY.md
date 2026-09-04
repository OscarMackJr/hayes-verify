---
phase: 10-envelope-boundary-agreement
plan: 07
subsystem: testing, governance
tags: [ast-governance, pytest, gap-closure, wr-02, wr-03, phase-10]

# Dependency graph
requires:
  - phase: 10-envelope-boundary-agreement
    plan: 06
    provides: "The 70-test tests/test_portfolio_envelope_boundary_agreement.py surface, including
      the call-graph-closure derivation of the boundary surface (_BOUNDARY_ENTRY_POINTS,
      _called_names_within) this plan's new membership-read gate reuses (_BOUNDARY_SURFACE_
      FUNCTIONS, _BOUNDARY_SURFACE_CONSTANTS)"
provides:
  - "_BLOCKED_RETURN_VALUE_NAMES and a value-matched, branch-aware _blocked_return_sites --
    matches an ast.Name or a string ast.Constant, and records in_then_branch, closing WR-02's
    inverted-guard and bare-string-literal holes"
  - "test_the_envelope_boundary_check_4_refusal_returns_only_pinned_reason_constants -- the AST
    return-form exclusion that structurally rules out an alias or an index into
    CERTIFICATION_REASON_CODES reaching _certification_refusal_for_stream's predicate at all"
  - "_ENVELOPE_READ_METHODS ({get, pop, setdefault}), a visit_Subscript else-arm, and visit_Compare
    on _EnvelopeFieldReadVisitor -- closing WR-03's five silent-drop read forms"
  - "test_the_envelope_boundary_membership_reads_resolve_through_a_declared_constant -- the named
    gate for the collector's one deliberate residual (a loop-variable-left membership test),
    asserting exactly one such Compare exists and its iteration constant is declared"
affects: []

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Match an AST predicate by runtime *value* (Name id or string Constant), not by node shape,
      when a codebase follows the D-16 discipline (a constant's value equals its own name) -- a
      value match survives a rewrite from one literal form to the other that a shape-only match
      would silently miss"
    - "A structural return-form exclusion (every ast.Return's value must be one of a pinned set of
      Names or None) closes an aliasing/indexing hole that widening a value-match predicate cannot
      reach, because the value at the return site is no longer the constant's own name or string
      value at the AST level"
    - "Enumerate a collector's coverage as three named, mutually exclusive categories (resolved /
      reported-unresolved / one gated residual) in its own docstring, so a future reader can check
      the claim against the enumeration instead of trusting prose"

key-files:
  created: []
  modified:
    - "tests/test_portfolio_envelope_boundary_agreement.py"

key-decisions:
  - "WR-02(b)'s alias and index return forms are closed by a separate structural exclusion test
    (test_..._refusal_returns_only_pinned_reason_constants), not by further widening
    _blocked_return_sites' value match -- widening cannot reach them, because at the AST level the
    aliased/indexed return's value is a bare Name bound to a local (\"code\") or an ast.Subscript,
    neither of which carries CERTIFICATION_STREAM_BLOCKED's own name or string value. The plan's
    own leg (iii) proves the division of labour: the site counter reports 0 for both forms, and
    the exclusion test's own classification independently confirms both are non-pinned."
  - "visit_Compare deliberately does NOT report a loop-variable-left membership test into
    unresolved, per the plan's own instruction -- doing so would make the real surface's own
    `unresolved == []` assertion fail for a read form (`key not in envelope`) the collector already
    covers through _module_level_constant_string_values' separate pass. The new
    test_..._membership_reads_resolve_through_a_declared_constant is the named gate that keeps this
    residual from silently drifting (an undeclared iteration constant turns it red)."

requirements-completed: [BOUNDARY-02]

# Metrics
duration: ~50min
completed: 2026-09-04
---

# Phase 10 Plan 07: WR-02/WR-03 Structural Soundness Summary

**Closed `10-VERIFICATION.md`'s two reproduced warnings (WR-02, WR-03) -- a value-matched,
branch-aware single-route detector plus a structural return-form exclusion for the check-4
unreachability claim, and a fail-closed field-read collector (`.pop`/`.setdefault`, nested
subscripts, string-constant-left membership tests) with its one deliberate residual gated by a
named test -- both docstrings' prior "provably no second path" / "never silently dropped"
overclaims deleted.**

## Performance

- **Duration:** ~50 min
- **Completed:** 2026-09-04
- **Tasks:** 2 completed
- **Files modified:** 1 (`tests/test_portfolio_envelope_boundary_agreement.py`)

## Task 1: Single-Route Claim Made Sound

- Added `_BLOCKED_RETURN_VALUE_NAMES: Final[frozenset[str]]` = `frozenset({"CERTIFICATION_STREAM_
  BLOCKED"})`.
- Rewrote `_blocked_return_sites` to match by *value* -- a bare `ast.Name` whose `id` is in that
  set, or an `ast.Constant` whose `value` is in that set -- and to record a second key,
  `"in_then_branch"`, computed by walking every statement of the nearest enclosing `ast.If`'s
  `body` with `ast.walk` and testing node identity against the return.
- `test_the_envelope_boundary_check_4_arm_is_structurally_unreachable_for_ruby_and_cpp3` gained
  `assert sites[0]["in_then_branch"] is True`.
- Added `test_the_envelope_boundary_check_4_refusal_returns_only_pinned_reason_constants`: every
  `ast.Return` inside `_certification_refusal_for_stream` must return a pinned reason-constant name
  (derived from `gate.CERTIFICATION_REASON_CODES`, never hand-typed) or `None`. 16 returns found in
  the real function (>= the 6 the acceptance criterion required); all pass. This is what
  structurally excludes the alias and index forms -- widening `_blocked_return_sites`' value match
  cannot reach them, since neither form's AST value carries the constant's own name or string value.
- Extended `test_the_envelope_boundary_check_4_single_route_detector_fires_on_a_synthetic_second_
  route` with three legs: inverted guard, bare string-literal return, alias-and-index forms.
- Deleted "provably no second path ... for any input" from both docstrings; replaced with a
  four-assertion enumeration bounded to `_certification_refusal_for_stream`.

## Task 2: Field-Read Collector Fails Closed

- Added `_ENVELOPE_READ_METHODS: Final[frozenset[str]]` = `frozenset({"get", "pop", "setdefault"})`
  and widened `visit_Call`'s attribute test to membership in it.
- Added a `visit_Subscript` else-arm: a non-bare-name receiver (nested subscript, call result,
  attribute) is now reported into `unresolved` rather than silently falling through -- WR-03's
  `envelope["anchor_status"]["reachable_from_ref"]` row.
- Added `visit_Compare`: a string-constant-left membership test resolves directly into `found`; a
  loop-variable-left membership test is deliberately left unreported here (it resolves through
  `_module_level_constant_string_values`'s separate module-level pass).
- Rewrote `_EnvelopeFieldReadVisitor`'s class docstring and both inline comments into three named
  categories (resolved / reported-unresolved / the one deliberate residual), deleting "never
  silently dropped" everywhere it appeared (it also appeared in the dynamic-key test's own
  docstring, corrected as part of the same sweep).
- Added `test_the_envelope_boundary_membership_reads_resolve_through_a_declared_constant`: walks
  every boundary-surface function, finds every non-pinned-Name-comparator `In`/`NotIn` Compare,
  and requires its `left` to be either a string constant or a comprehension-target Name whose
  `iter` is declared in `_BOUNDARY_SURFACE_CONSTANTS`. Asserts the total count is exactly `1` (a
  vacuous scan finding zero must not pass) -- the one it names is the gate's `key not in envelope`,
  iterating `_REQUIRED_ENVELOPE_KEYS`.
- Extended `test_the_envelope_boundary_field_read_set_collector_fires_on_every_read_form` with
  three legs (`.pop`, `.setdefault`, a string-constant membership test) and
  `test_the_envelope_boundary_field_read_set_collector_reports_a_dynamic_key_rather_than_dropping_
  it` with a nested-subscript leg.

## Task Commits

Both tasks touch the same single file, each committed atomically by explicit path.

1. **Task 1: Make the single-route claim sound** -- `8b7e27f68e` (test)
2. **Task 2: Make the field-read collector fail closed, gate its one residual** -- `c1bcaad522`
   (test)

## Files Created/Modified

- `tests/test_portfolio_envelope_boundary_agreement.py` -- added `_BLOCKED_RETURN_VALUE_NAMES`,
  `_ENVELOPE_READ_METHODS`, `test_the_envelope_boundary_check_4_refusal_returns_only_pinned_
  reason_constants`, `test_the_envelope_boundary_membership_reads_resolve_through_a_declared_
  constant`; rewrote `_blocked_return_sites`, `_EnvelopeFieldReadVisitor.visit_Call`/`visit_
  Subscript`, added `visit_Compare`; extended three existing non-vacuity controls with new legs;
  rewrote every docstring/comment the two warnings named as overclaiming. File collection: 70 -> 71
  (Task 1) -> 72 (Task 2), matching the plan's own predicted count exactly.

## Verification (verbatim)

```
./.venv/Scripts/python.exe -m pytest tests/test_portfolio_envelope_boundary_agreement.py -k "check_4" -q
```
```
12 passed, 59 deselected in 0.61s
```

```
./.venv/Scripts/python.exe -m pytest "tests/test_portfolio_envelope_boundary_agreement.py::test_the_envelope_boundary_check_4_refusal_returns_only_pinned_reason_constants" -q
```
```
1 passed in 0.33s
```

```
grep -c "provably no second path" tests/test_portfolio_envelope_boundary_agreement.py
```
`0`

```
grep -c "in_then_branch" tests/test_portfolio_envelope_boundary_agreement.py
```
`9` (>= the plan's required 4)

**Behaviour assertion (Task 1, pasted verbatim per this plan's `<output>` spec).** Driven directly
against `_blocked_return_sites`:

```
inverted_guard: [{'guard_mentions_blocking_recorded_status': True, 'in_then_branch': False}]
string_literal: [{'guard_mentions_blocking_recorded_status': False, 'in_then_branch': True}]
```

The inverted-guard source returns exactly one record with `in_then_branch` `False` (the shipped
detector's old code did not carry this key at all and reported the leg as correctly guarded). The
string-literal source returns exactly one record where the shipped, pre-widening detector measured
zero sites.

```
./.venv/Scripts/python.exe -m pytest tests/test_portfolio_envelope_boundary_agreement.py -q
```
```
72 passed in 0.54s
```
Matches the plan's own predicted `72 passed` exactly (70 at 10-06's close + 2 new test functions:
`test_..._refusal_returns_only_pinned_reason_constants` and
`test_..._membership_reads_resolve_through_a_declared_constant`).

```
./.venv/Scripts/python.exe -m pytest "tests/test_portfolio_envelope_boundary_agreement.py::test_the_envelope_boundary_field_read_sets_are_equal_across_both_modules" -q
```
```
1 passed in 0.30s
```
The widened collector still reports `unresolved == []` on the real surface -- the widening added
no false positive.

```
./.venv/Scripts/python.exe -m pytest "tests/test_portfolio_envelope_boundary_agreement.py::test_the_envelope_boundary_membership_reads_resolve_through_a_declared_constant" -q
```
```
1 passed in 0.31s
```

```
grep -c "never silently dropped" tests/test_portfolio_envelope_boundary_agreement.py
```
`0`

```
grep -c "_ENVELOPE_READ_METHODS" tests/test_portfolio_envelope_boundary_agreement.py
```
`5` (>= the plan's required 2)

```
./.venv/Scripts/python.exe -m ruff check tests/test_portfolio_envelope_boundary_agreement.py
```
`All checks passed!`

```
./.venv/Scripts/python.exe -m pytest -q
```
```
1260 passed in 247.98s (0:04:07)
```
Matches the plan's own predicted `72 passed` (file) / `1260 passed`, 0 failed exactly (1258 at
10-06's close + this plan's 2 new tests).

```
git diff --quiet -- schemas && echo SCHEMAS_UNTOUCHED
git diff --quiet -- pyproject.toml && echo PYPROJECT_UNTOUCHED
git diff --quiet -- src && echo SRC_UNTOUCHED
```
All three printed, confirming no source file, schema, or `pyproject.toml` was touched by this plan.

```
git status --porcelain | wc -l
git status --porcelain | grep -c '^ M'
```
`257` total / `8` modified -- unchanged in count from this plan's start, matching the plan's own
acceptance criterion exactly (the test file was already committed by the time these were counted,
so the tracked-modification count reflects the Wave 2D baseline plus `.planning/STATE.md`, not this
plan's own edits, which are committed).

```
git diff --diff-filter=D --name-only HEAD~2 HEAD
```
No output -- no file was deleted by either commit.

## Decisions Made

No new judgement calls beyond the plan's own literal specification. Two places named above under
`key-decisions` reflect choices the plan's own `<action>` text made explicit (the division of
labour between the site counter and the exclusion gate; the deliberate non-report of the
loop-variable-left Compare in `visit_Compare`) -- restated here because they are the substance of
what makes each fix sound rather than merely wider.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] The "never silently dropped" overclaim also appeared in a second docstring the
plan did not name.** Found during Task 2, while sweeping the file for the phrase before writing the
SUMMARY. `test_the_envelope_boundary_field_read_set_collector_reports_a_dynamic_key_rather_than_
dropping_it`'s own docstring used the identical phrase ("must be reported in `unresolved`, never
silently dropped from a smaller `found`"), separate from the `visit_Call` inline comment the plan's
`<action>` text named explicitly. Left uncorrected it would have made the plan's own acceptance
criterion (`grep -c "never silently dropped"` prints `0`) fail. Fixed by rewording to "rather than
dropped", matching the phrasing used everywhere else in this file for the same claim. Files
modified: `tests/test_portfolio_envelope_boundary_agreement.py`. Commit: `c1bcaad522`.

**Total deviations:** 1 auto-fixed (Rule 1), discovered and closed before either acceptance
criterion was checked.

## Issues Encountered

None.

## User Setup Required

None -- no external service configuration required.

## Next Phase Readiness

- WR-02's two measured holes (the inverted guard; the three alternative return-value forms) are
  each now covered by an assertion that fails on a synthetic offender -- proven by the extended
  non-vacuity control's six legs.
- WR-03's five silent-drop read forms are each collected or reported; the one residual (a
  loop-variable-left membership test) is gated by a named test asserting exactly one such Compare
  exists and its iteration constant is declared.
- No docstring or comment in either section claims a property the shipped assertions do not
  enforce -- both `grep -c` gates print `0`.
- Full suite at this plan's close: **1260 passed, 0 failed** (1258 pre-plan baseline + this plan's
  2 new tests). No regression anywhere in the tree.
- Wave 2D's protected-worktree baseline (7 modified tracked Wave-2D paths + 1 pre-existing
  `.planning/STATE.md` modification, 249 untracked) is unchanged in composition from this plan's
  start to its end.
- CR-04 and the remaining WR-01/WR-05/WR-06/WR-07 findings remain open per the gap-closure plans
  10-08..10-10 already scoped in `.planning/phases/10-envelope-boundary-agreement/`.

## Self-Check: PASSED

- `tests/test_portfolio_envelope_boundary_agreement.py` -- FOUND (confirmed via file read and
  `git log`).
- Commits `8b7e27f68e`, `c1bcaad522` -- both FOUND (`git log --oneline -4` above shows both, in
  order, immediately following 10-06's own HEAD).
- `72 passed` for the file alone, `1260 passed, 0 failed` for the full suite -- both re-verified
  against live command output immediately before writing this SUMMARY, not quoted from memory.
- `git status --porcelain | wc -l` = `257`, `grep -c '^ M'` = `8` -- re-counted immediately before
  writing this SUMMARY.
- `git diff --diff-filter=D --name-only HEAD~2 HEAD` -- re-run immediately before writing this
  SUMMARY, confirmed empty (no deletions).
- `grep -c "provably no second path"` = `0`, `grep -c "never silently dropped"` = `0` -- both
  re-run immediately before writing this SUMMARY.

---
*Phase: 10-envelope-boundary-agreement*
*Completed: 2026-09-04*
