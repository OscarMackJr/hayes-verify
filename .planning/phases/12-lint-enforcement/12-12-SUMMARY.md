---
phase: 12-lint-enforcement
plan: 12
subsystem: testing
tags: [lint, e501, regression-gate, identity-pinning]

# Dependency graph
requires:
  - phase: 12-lint-enforcement
    provides: "tests/test_lint_line_length_regression.py (12-09), the D12-20/Q12-A exemption classes it encodes, and 12-REVIEW.md's WR-01..05 findings"
provides:
  - "_is_exempt_line pinned to the exact measured D12-20 form (def <name>() -> (), not a prefix)"
  - "_Q12A_EXEMPT_MARKER_CITATIONS and _SINGLE_TOKEN_CARVE_OUT_LINES -- identity-pinned (file, text) tuples replacing count-only pins for both shape-based exemption classes"
  - "_W6_D8_BASENAMES -- the d8_* coverage claim now derived independently of the surface it is tested against"
  - "Two-sided AA4-surface-membership non-vacuity control (real member -> empty, non-member -> non-empty)"
affects: []

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "A cardinality pin (len == N) catches growth/shrinkage but not a one-out-one-in substitution; an identity pin (sorted tuple of (file, text) pairs, tuple equality, symmetric-difference failure message) is required to catch that class"
    - "A membership/coverage claim must be checked against a population declared independently of the set it is tested against, never built by comprehension over that same set"

key-files:
  created: []
  modified:
    - tests/test_lint_line_length_regression.py

key-decisions:
  - "WR-01's exempt form is `def <name>() -> (` (the measured return-type-continuation form), not `def <name>():` as 12-REVIEW.md's suggested fix proposed -- the review's code block was wrong for this tree; the plan's own live measurement (<interfaces> item 1) was trusted instead"
  - "WR-03's marker-citation pin uses a sorted tuple, not a frozenset, because stream_adapter_ruby.py carries the identical citation on two distinct physical lines (9 occurrences, 8 distinct pairs); a set would silently collapse the class to 8 and understate it"
  - "A shared _multiset_symmetric_difference_message helper (collections.Counter-based) is used for both identity-pin failure messages, so the marker-citation duplicate is not lost in an ordinary set-difference message"

requirements-completed: [LINT-03]

duration: 25min
completed: 2026-09-06
---

# Phase 12 Plan 12: Close WR-01 through WR-05 (identity-pin the line-length regression gate) Summary

**All three exemption classes in `tests/test_lint_line_length_regression.py` are now pinned to exact physical form or (file, text) identity rather than a `def`-prefix, an unbounded marker remainder, or a bare count -- and the `d8_*` coverage claim is now derived independently of the surface it is tested against, rather than by comprehension over it.**

## Performance

- **Duration:** ~25 min
- **Completed:** 2026-09-06T10:06:06-04:00
- **Tasks:** 3 completed
- **Files modified:** 1

## Accomplishments

- **WR-01 closed.** `_is_exempt_line` now requires exact equality against the measured
  zero-parameter return-type-continuation form `def <name>() -> (`, not a `def <name>(` prefix.
  A ten-parameter signature built from one of the three real exempt names (the 177-column shape
  `12-REVIEW.md` measured) is now observed `False` (not exempt), where the shipped predicate
  previously returned `True`.
- **WR-02 closed.** `test_the_enforced_by_marker_exemptions_are_still_load_bearing` now asserts
  `match.group(0) == stripped` for every marker line and derives the citation from the match, not
  the line remainder. A synthetic marker line with `" and more prose"` appended now fails the
  whole-line-match condition (`match.group(0) != stripped`), where the shipped code previously let
  the appended prose both pass the exemption and inflate the "irreducible" length.
- **WR-03 closed.** Both shape-based exemption classes are now pinned by identity, not count:
  `_Q12A_EXEMPT_MARKER_CITATIONS` (9-entry sorted tuple, `stream_adapter_ruby.py`'s citation
  appearing twice -- 9 occurrences, 8 distinct pairs) and `_SINGLE_TOKEN_CARVE_OUT_LINES`
  (16-entry sorted tuple, all distinct). Both load-bearing tests now assert tuple equality against
  the pin, with a symmetric-difference failure message (arrived/left). A one-out-one-in
  substitution on either pin was observed turning the corresponding test red.
- **WR-04 closed.** `_W6_D8_BASENAMES` declares the six `d8_*` basenames independently of
  `tracked` (a literal `frozenset`, not a comprehension over `tracked`); `d8_population` is built
  from it and checked via `d8_population - tracked`, which can now fail. A synthetic untracked
  `d8_*` entry produces a non-empty difference, observed directly.
- **WR-05 closed.** The AA4-surface set-difference control is now two-sided: a real member of
  `aa4_lint_surface` yields an empty difference, and a genuine non-member yields non-empty --
  proving discrimination in both directions rather than an always-non-empty tautology.
- All three tasks' enumerations (marker citations, single-token lines, `d8_*` basenames) were
  derived from the live tree via `_tracked_python_surface()`/`git ls-files`, never
  hand-transcribed from `12-REVIEW.md` or `12-CONTEXT.md`.
- Q12-A's `accept-nine` ruling and D12-20 are unchanged -- this plan only sharpens the precision
  with which the gate identifies the same twelve already-ruled lines. No checkpoint was re-opened,
  re-ruled, or re-presented.

## Task Commits

Each task was committed atomically:

1. **Task 1: Exempt the exact form, not a prefix; measure the marker, not the remainder** -
   `7a204601c0` (fix)
2. **Task 2: Pin both shape-based exemption classes by identity, not by count** - `4d3a3356be`
   (fix)
3. **Task 3: Make the two unfalsifiable coverage assertions falsifiable** - `0d14b34d43` (fix)

**Plan metadata:** committed alongside STATE.md/ROADMAP.md updates (see final commit below)

## Files Created/Modified

- `tests/test_lint_line_length_regression.py` - `_is_exempt_line` pinned to exact D12-20 form;
  `_Q12A_EXEMPT_MARKER_CITATIONS`/`_SINGLE_TOKEN_CARVE_OUT_LINES` identity pins added; three
  load-bearing tests rewritten to tuple equality / independent-population membership; five new
  non-vacuity legs added; `_multiset_symmetric_difference_message` helper added

## Decisions Made

- WR-01's exempt form is `def <name>() -> (`, the measured return-type-continuation form, not
  `def <name>():` as `12-REVIEW.md`'s suggested fix proposed -- the plan's own `<interfaces>`
  measurement (taken against the live tree this session) superseded the review's code block.
- WR-03's marker-citation pin is a sorted tuple, not a `frozenset`, because
  `src/hayes_verify/stream_adapter_ruby.py` carries the identical citation
  `tests/test_stream_adapter_ruby.py::test_module_constants_match_the_manifest_pinned_values` on
  two distinct physical lines -- 9 occurrences, 8 distinct pairs. A set would collapse the class
  to 8 and understate it; the duplicate is documented in-line so a future "clean this up to a set"
  edit finds the reason first.
- A shared `_multiset_symmetric_difference_message` helper (built on `collections.Counter`) is
  used for both identity-pin failure messages, so the marker-citation pin's one deliberate
  duplicate is not silently lost in an ordinary set-difference message.

## Verbatim Captures

### Task 1 -- WR-01: exact-form pin closes the prefix hole

```
real 111-col line exempt -> True
len parameterised -> 177
parameterised exempt -> False
```

`_is_exempt_line` on the real 111-column line from
`tests/test_portfolio_envelope_boundary_agreement.py` returns `True` (still exempt); on the same
name with ten parameters inserted (the 177-column shape `12-REVIEW.md` measured), it now returns
`False` -- the exact hole WR-01 reported closed.

```
grep -c 'startswith(f"def ' tests/test_lint_line_length_regression.py  ->  0
grep -c 'def {name}() -> (' tests/test_lint_line_length_regression.py  ->  2
```

### Task 1 -- WR-02: whole-line-match closes the appended-prose hole

```
marker_line -> '# enforced-by: tests/test_portfolio_certification_gate.py::test_the_certification_gate_tables_match_the_adapters'
match.group(0) == stripped -> False
```

Driving `_ENFORCED_BY_MARKER_PATTERN` on a real marker line with `" and more prose"` appended:
`match.group(0) != stripped` -- the appended prose is no longer silently carried into the
exemption or counted into the "irreducible" length.

### Task 2 -- WR-03: substitution observed turning both identity pins red (in-memory only, never committed)

Marker-citation pin, one entry replaced with a fabricated pair (length held at 9):

```
Q12-A enforced-by marker citation class drifted from the pinned identity set -- arrived:
[('src/hayes_verify/stream_portfolio_reader.py',
  'tests/test_stream_portfolio_reader.py::test_the_readers_reason_prefix_table_equals_the_derived_adapter_prefixes')];
left: [('src/hayes_verify/fake_module.py', 'tests/fake.py::test_fake')]
```

Single-token-carve-out pin, one entry replaced with a fabricated pair (length held at 16):

```
single-unsplittable-token carve-out class drifted from the pinned identity set -- arrived:
[('tests/test_stream_identity_authority.py',
  '`tests/test_stream_portfolio_reader.py::test_the_prefix_derivation_fires_on_a_mutated_adapter_reason_code`.')];
left: [('tests/fake_file.py', '"a_fake_single_token",')]
```

Both mutations were applied to the live module object in a `try`/`finally` block and reverted
immediately after observing the failure -- no edit was made to the committed file.

```
len(_Q12A_EXEMPT_MARKER_CITATIONS) == 9      len(set(_Q12A_EXEMPT_MARKER_CITATIONS)) == 8
len(_SINGLE_TOKEN_CARVE_OUT_LINES) == 16     len(set(_SINGLE_TOKEN_CARVE_OUT_LINES)) == 16
```

### Task 3 -- WR-04: missing-member leg observed failing

`_W6_D8_BASENAMES` with one real basename swapped for a non-existent name (length held at 6):

```
W6's d8_* population is not inside this gate's surface: ['tests/d8_this_name_does_not_exist_anywhere.py']
```

```
grep -c 'd8_population <= tracked' tests/test_lint_line_length_regression.py  ->  0
grep -v '^ *#' tests/test_lint_line_length_regression.py | grep -c 'not_in_the_aa4_surface_at_all'  ->  1
```

### Full verification

```
./.venv/Scripts/python.exe -m pytest tests/test_lint_line_length_regression.py tests/test_aa4_suite_lint.py -q
16 passed
```

```
./.venv/Scripts/python.exe -m ruff check --no-cache tests/test_lint_line_length_regression.py
All checks passed!
```

```
max(len(l) for l in open('tests/test_lint_line_length_regression.py', encoding='utf-8').read().splitlines())
100
```

(One comment banner line and one assertion line sit exactly at 100 columns -- both within the
declared `line-length = 100` limit; no line exceeds it.)

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] `min()` preferred over `sorted()[0]` (ruff FURB192)**
- **Found during:** Task 1
- **Issue:** `a_real_name = sorted(_D12_20_IRREDUCIBLE_TEST_NAMES)[0]` triggered ruff's FURB192
  ("Prefer `min` over `sorted()` to compute the minimum value in a sequence") on the file this
  plan edits.
- **Fix:** Changed to `a_real_name = min(_D12_20_IRREDUCIBLE_TEST_NAMES)`.
- **Files modified:** `tests/test_lint_line_length_regression.py`
- **Verification:** `ruff check --no-cache tests/test_lint_line_length_regression.py` →
  `All checks passed!`
- **Committed in:** `7a204601c0` (Task 1 commit)

**2. [Rule 1 - Bug] Implicit string concatenation inside a tuple literal wrapped in parentheses (ruff ISC004)**
- **Found during:** Task 2
- **Issue:** The plan's own `<interfaces>` § 4 anticipated the ≤100-column literal-splitting
  constraint but not ruff's ISC004 rule, which requires implicitly concatenated strings inside a
  collection literal to be wrapped in their own parentheses (matching the existing
  `_D12_20_IRREDUCIBLE_TEST_NAMES` shape) -- an unparenthesized two-line concatenation as a tuple
  element is flagged even though it is syntactically valid.
- **Fix:** Wrapped every multi-line citation/text literal inside `_Q12A_EXEMPT_MARKER_CITATIONS`
  and `_SINGLE_TOKEN_CARVE_OUT_LINES` in an extra pair of parentheses, matching the file's own
  established convention.
- **Files modified:** `tests/test_lint_line_length_regression.py`
- **Verification:** `ruff check --no-cache tests/test_lint_line_length_regression.py` →
  `All checks passed!`; `pytest tests/test_lint_line_length_regression.py -q` → `6 passed`
- **Committed in:** `4d3a3356be` (Task 2 commit)

---

**Total deviations:** 2 auto-fixed (both Rule 1, both ruff lint findings on the file this plan
itself edits, both required by the plan's own verification command).
**Impact on plan:** No scope creep -- both fixes are mechanical, confined to the single file this
plan modifies, and required to satisfy the plan's own `ruff check` acceptance criterion.

## Issues Encountered

None.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- WR-01 through WR-05 closed in code. `12-REVIEW.md`'s five warnings are now discharged; CR-01
  was closed separately by plan `12-11` in the prior wave.
- The set of exempt lines is unchanged -- Q12-A's nine and D12-20's three, exactly as ruled on
  2026-09-05. No checkpoint was re-opened, re-ruled, or re-presented.
- `12-CONTEXT.md` § Q12-A and § D12-20 were read but not edited, per the plan's binding
  constraints.
- Plans `12-13`/`12-14` (if scoped) can proceed independently; nothing in this plan's surface
  overlaps `pyproject.toml`, which plan `12-11`'s SUMMARY records as still carried forward to a
  later plan.

---
*Phase: 12-lint-enforcement*
*Completed: 2026-09-06*

## Self-Check: PASSED

- FOUND: `.planning/phases/12-lint-enforcement/12-12-SUMMARY.md`
- FOUND: `7a204601c0` (Task 1 commit)
- FOUND: `4d3a3356be` (Task 2 commit)
- FOUND: `0d14b34d43` (Task 3 commit)
- FOUND: `e2b9fc746c` (SUMMARY commit)
