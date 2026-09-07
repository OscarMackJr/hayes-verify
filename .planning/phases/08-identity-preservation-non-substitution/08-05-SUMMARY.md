---
phase: 08-identity-preservation-non-substitution
plan: 05
subsystem: testing
tags: [ident-02, averaged-verb, ast-no-arithmetic-gate, non-vacuity, pure-module-surface]

# Dependency graph
requires:
  - phase: 08-04
    provides: >-
      IDENT-02's MERGED and COLLAPSED verbs (PortfolioStreamProvenanceError, _collapse_offenders),
      which this plan's AVERAGED verb completes as the requirement's third clause
provides:
  - >-
    `_ArithmeticVisitor` and `_TranscriptionValueVisitor` (`ast.NodeVisitor` subclasses,
    `tests/test_stream_phase_governance.py`), the phase's one genuinely new static-analysis
    mechanism -- no `ast.BinOp`/`ast.AugAssign`/forbidden-callee detector existed anywhere in this
    repository's test tree before this plan
  - >-
    `_derive_pure_stream_module_surface()`, deriving the AVERAGED gate's subject set from the tree
    (never an enumerated list) so a future pure `stream_*` sibling (e.g. plan 08-06's predicate
    module) is covered automatically
  - >-
    `_ARITHMETIC_EXEMPTIONS`, an equality-pinned, individually-justified exemption map with exactly
    one key -- `build_cpp3_stream_envelope`'s two `declared_fields`/`pinned_fields` set differences,
    which `ast` cannot distinguish from numeric subtraction
  - >-
    `test_no_pure_stream_module_derives_a_value_by_arithmetic` and
    `test_every_transcribed_entry_value_is_carried_not_computed`, IDENT-02's AVERAGED verb, both
    observed to fail on demand (two separate RED observations) before being trusted
affects:
  - 08-06 (its new pure predicate module inherits this gate automatically via the derived surface,
    with no second edit required here)
  - 09 (Phase 9 inherits IDENT-02 fully closed -- MERGED, AVERAGED, COLLAPSED all have their own
    named, non-vacuous, observed-red-first control)

tech-stack:
  added: []
  patterns:
    - >-
      An absence-asserting AST gate is built and proven against synthetic source *before* it is
      ever pointed at real source, in a separate task boundary from the one that applies it --
      Task 1 built and drove both visitors against eight synthetic cases with zero reference to any
      `src/` path; Task 2 alone runs them against the real derived surface. The task boundary itself
      is the enforcing mechanism for CLAUDE.md's "detector shown to detect" rule.
    - >-
      An `ast.Sub`/`ast.BinOp` node is not proof of arithmetic -- Python's AST cannot distinguish
      set difference from numeric subtraction. The exemption for a genuine non-arithmetic `Sub` is
      pinned by equality, keyed `(path, enclosing_function, operator)` with an occurrence count
      (never by line number, which drifts), and justified in a comment naming the two operands.
    - >-
      A pinned exception to a *derived* surface (the two impure modules excluded from
      `_derive_pure_stream_module_surface`) is written as a subtraction from the derivation, never
      as an enumeration replacing it -- an unlisted module still gets scanned, matching
      `_PHASE_SANCTIONED_IMPORTS`'s and Phase 5's own established discipline in this repository.

key-files:
  created: []
  modified:
    - tests/test_stream_phase_governance.py

decisions:
  - >-
    The `_ARITHMETIC_EXEMPTIONS` map's single key was measured, not assumed from the plan's
    figures: running the visitor over the derived surface before writing the map's literal
    confirmed exactly `(stream_adapter_cpp3.py, build_cpp3_stream_envelope, Sub): 2` and nothing
    else -- the plan's own expectation, independently reproduced.
  - >-
    The second RED observation (emptying `_IMPURE_MODULES_EXEMPT_FROM_THE_ARITHMETIC_GATE`)
    additionally surfaced one `ast.Add` in `stream_git_object_provider.py::_run_git`
    (`config_args += ["-c", override]`, list-concatenation building a subprocess argv, never
    numeric addition over a transcribed value) beyond the plan's named `Div` nodes. Documented in
    the exemption's own comment rather than silently absorbed, since the plan's acceptance
    criterion named only the `Div` nodes and this is additional, real information the RED
    observation produced.
requirements-completed: [IDENT-02]

metrics:
  duration: ~50min
  completed: 2026-09-02
---

# Phase 8 Plan 05: The AST no-arithmetic gate (AVERAGED) Summary

IDENT-02's third and final verb is now executable: `_ArithmeticVisitor` and
`_TranscriptionValueVisitor` prove no transcribed identity or recorded-state value in any pure
`stream_*` module is computed rather than carried, over a tree-derived subject set, with a
mandatory non-vacuity control observed firing on eight synthetic cases before either visitor ever
looked at real source, and two separate RED observations proving the equality-pinned exemption map
and the impure-module exclusion are both load-bearing rather than decorative.

## What Was Built

**Task 1** added `_ArithmeticVisitor` (collects every arithmetic `ast.BinOp`, every arithmetic
`ast.AugAssign`, and every call to a name in `_FORBIDDEN_DERIVATION_CALLEES` -- `sum`, `mean`,
`median`, `fmean`, `average`, `round`, `abs`, `min`, `max` -- resolving both bare `ast.Name` and
`ast.Attribute` callees) and `_TranscriptionValueVisitor` (walks every dict literal shaped like a
`stream_recorded_state`/`identity` entry -- carrying both `"declared_by"` and `"field_path"` string
keys -- and records an offender unless the node bound to `"value"` is a bare `ast.Name` or an
explicit `ast.Constant` `None`) to `tests/test_stream_phase_governance.py`, headed T-8-34.
`test_the_arithmetic_visitor_fires_on_synthetic_offenders` is the mandatory non-vacuity control:
eight synthetic source strings built in the test body -- six offenders (a plain addition, an
augmented subtraction, a `sum(...)/len(...)` division that must report `Div` and `sum` but not
`len`, a `statistics.mean(...)` attribute call, and a dict literal with a computed `value`), one
negative control (the identical dict shape with a bare-name `value`, asserted to produce no
offender), and one independence check (`sorted(a - b)` reports `Sub` but not `sorted`). Neither
visitor referenced any `src/` path in this task.

**Task 2** added `_derive_pure_stream_module_surface()` (walks `src/hayes_verify` for `stream_*.py`
files, subtracts `_IMPURE_MODULES_EXEMPT_FROM_THE_ARITHMETIC_GATE`), `test_the_pure_stream_module_
surface_is_not_vacuous` (asserts the three adapters are members, neither exempt module is),
`_ARITHMETIC_EXEMPTIONS` (the equality-pinned map), `test_no_pure_stream_module_derives_a_value_by_
arithmetic` (equality assertion between the visitor's real findings and the pinned map, opening
with a self-contained synthetic re-assertion), and `test_every_transcribed_entry_value_is_carried_
not_computed` (the second leg over the same surface, asserting zero offenders). Both new test names
were added to the module docstring's own T-8-34 paragraph, naming each test by name, matching how
the file already documents T-7-18/T-7-19/T-7-20/T-7-38/T-7-51.

## RED Observations (verbatim)

**Task 1 -- the detector proven capable before trusted.** `_ARITHMETIC_OPS` was temporarily set to
`()`. Running `pytest tests/test_stream_phase_governance.py -k arithmetic_visitor -x -q`:

```
FAILED tests/test_stream_phase_governance.py::test_the_arithmetic_visitor_fires_on_synthetic_offenders
AssertionError: assert ('<module>', 'BinOp', 'Add') in []
1 failed, 11 deselected in 0.75s
```

Restored; re-ran green (`1 passed, 11 deselected`).

**Task 2, first observation -- the equality assertion is live against real source.**
`_ARITHMETIC_EXEMPTIONS` was temporarily set to `{}`. Running `pytest tests/test_stream_phase_
governance.py -k test_no_pure_stream_module_derives_a_value_by_arithmetic -x -q`:

```
AssertionError: arithmetic findings drifted from the pinned exemption map. Newly found or
widened: {('src/hayes_verify/stream_adapter_cpp3.py', 'build_cpp3_stream_envelope', 'Sub'): 2};
missing (pinned but not found): {}
1 failed, 14 deselected in 0.61s
```

Restored; re-ran green.

**Task 2, second observation -- the exclusion is load-bearing.**
`_IMPURE_MODULES_EXEMPT_FROM_THE_ARITHMETIC_GATE` was temporarily set to `frozenset()`. Same
command:

```
AssertionError: arithmetic findings drifted from the pinned exemption map. Newly found or
widened: {('src/hayes_verify/stream_git_object_provider.py', '_run_git', 'Add'): 1,
('src/hayes_verify/stream_portfolio_reader.py', '<module>', 'Div'): 2,
('src/hayes_verify/stream_portfolio_reader.py', 'load_manifest', 'Div'): 2}; missing (pinned but
not found): {}
1 failed, 14 deselected in 0.66s
```

This confirms exactly the reader's `Path`-division `Div` nodes the `<planner_ruling>` names (module
constant `MANIFEST_PATH` plus `load_manifest`'s own `manifest_path` local), plus one additional,
correctly-attributed finding the ruling did not name: `stream_git_object_provider.py::_run_git`'s
`config_args += ["-c", override]` -- list concatenation building a subprocess argv, not numeric
addition over a transcribed value. Both are legitimate reasons for the exclusion, now documented in
the constant's own comment. Restored; re-ran green.

## Measured `_ARITHMETIC_EXEMPTIONS` Contents

```python
{('src/hayes_verify/stream_adapter_cpp3.py', 'build_cpp3_stream_envelope', 'Sub'): 2}
```

Measured by running the visitor over the derived surface before writing the literal (per the
plan's own instruction not to assume its figures), reproducing the plan's `<planner_ruling>`
expectation exactly on the first attempt -- `build_cpp3_stream_envelope`'s two set differences
(`declared_fields - pinned_fields`, `pinned_fields - declared_fields`), never arithmetic over a
transcribed value.

Derived surface, confirmed by direct interpreter inspection:

```
['src/hayes_verify/stream_adapter_aa4.py', 'src/hayes_verify/stream_adapter_cpp3.py',
 'src/hayes_verify/stream_adapter_ruby.py']
```

Exactly the three pure adapters; neither `stream_portfolio_reader.py` nor
`stream_git_object_provider.py` is a member.

## What This Gate Cannot See

Recorded explicitly so Phase 9 inherits the limit, not the impression of total coverage:

- **Static only.** The gate reads source text, never runtime behaviour. A derivation performed via
  `eval`, a dynamically-constructed callee name, or an operator overload on a custom object type
  would not be caught by either visitor.
- **`len`/`sorted` are deliberately outside `_FORBIDDEN_DERIVATION_CALLEES`** (T-8-41, accepted
  risk). Both compute cardinality/ordering over sets of field *names*, never transcribed *values*;
  the second leg (`_TranscriptionValueVisitor`) covers the value path directly, but a derivation
  expressed purely through `len`/`sorted` on something other than a `"value"`-keyed dict entry
  would not be flagged by either leg.
  - Deferred-items note: this plan chose narrow, high-signal coverage over broad,
    false-positive-prone coverage — a genuinely new risk category, not fully resolved here.
- **The second leg's shape match is exact.** `_TranscriptionValueVisitor` only inspects dict
  literals carrying both string keys `"declared_by"` and `"field_path"`. A transcribed value
  smuggled through a differently-shaped structure (e.g. a `NamedTuple`, a nested dict one level
  removed) would not be reached by this leg -- though it would still be reached by the whole-module
  arithmetic sweep if the derivation itself used an arithmetic operator or a forbidden callee.
- **The subject set is `stream_*`-stemmed pure modules only.** A derivation inside a genuinely
  impure module (the two exempt ones, or any future impure module outside this naming convention)
  is out of scope for this gate by design -- REF-02's capability/observation legs are the
  mechanism for the impure layer, not this one.
- **The exemption map is pinned by equality, not by pattern.** A second, structurally identical set
  difference in a *different* function would fail this gate (correctly) until a human widens the
  map with its own justification -- this is deliberate friction, not a gap, but it means a
  legitimate future set-difference elsewhere in the pure surface will require a plan-time or
  quick-task edit to this file, not a silent pass.

## Verification Performed

**Task 1:** `pytest tests/test_stream_phase_governance.py -k "arithmetic_visitor" -x -q` -> 1
passed. `grep -c 'ast.BinOp' tests/test_stream_phase_governance.py` -> 4 (non-zero; first
`ast.BinOp` reference in the repository's test tree). `ruff check
tests/test_stream_phase_governance.py` -> all checks passed. RED observation performed and recorded
above. Section reviewed for `src/` path references: none found (only the prose phrase "a real file
under `src/`" describing the deliberate absence).

**Task 2:** `pytest tests/test_stream_phase_governance.py -q` -> 15 passed (11 prior Phase 7 gates +
4 new). Direct interpreter inspection of `_derive_pure_stream_module_surface()` and
`_ARITHMETIC_EXEMPTIONS` -> matches the plan's own expected figures exactly (see above). Both RED
observations performed and recorded above. `pytest tests/test_stream_portfolio_reader.py
tests/test_stream_adapters_purity.py tests/test_aa4_suite_structural_map.py
tests/test_aa4_suite_lint.py tests/test_aa4_suite_offline.py tests/test_aa4_suite_credential_sweep.py
tests/test_aa4_suite_coverage.py -q` -> **116 passed, 0 failed**. `git status --porcelain
src/hayes_verify/` -> only pre-existing untracked Wave 2D paths
(`evaluator_families/`, `evaluator_registry.py`), no tracked source file touched. `git diff --quiet
-- pyproject.toml src/hayes_verify/contracts.py` -> exits 0. `ruff check
tests/test_stream_phase_governance.py` -> all checks passed.

**Full suite, before this plan (measured live at session start):** 982 passed, 0 failed, matching
08-04's recorded close exactly. **Full suite, after this plan:** **986 passed, 0 failed**, 324.07s
-- exactly 982 + 4 (Task 1's non-vacuity test + Task 2's three new tests), nothing else regressed.

## Deviations from Plan

None. The plan's exact figures (surface = three adapters, exemption map = one key with count 2)
were independently reproduced by measurement rather than assumed, and matched on the first attempt.
The one additional finding from the second RED observation (`_run_git`'s `Add`) is new information
the RED observation itself produced, not a deviation from the plan's action text -- documented in
the exemption constant's own comment per the "Deviations" convention this project uses for anything
a plan's own verification surfaces beyond its stated expectation.

## Threat Model Resolution

| Threat ID | Disposition | Verified |
|---|---|---|
| T-8-34 | mitigate | `test_no_pure_stream_module_derives_a_value_by_arithmetic` and `test_every_transcribed_entry_value_is_carried_not_computed` (Task 2), both over `_derive_pure_stream_module_surface()` |
| T-8-35 | mitigate | `test_the_arithmetic_visitor_fires_on_synthetic_offenders` (Task 1), green before Task 2 touched any real file; plus the emptied-`_ARITHMETIC_OPS` RED observation |
| T-8-36 | mitigate | `test_the_pure_stream_module_surface_is_not_vacuous` (Task 2) |
| T-8-37 | mitigate | Task 2's equality assertion (`findings == _ARITHMETIC_EXEMPTIONS`) plus the emptied-map RED observation, naming `build_cpp3_stream_envelope` exactly |
| T-8-38 | mitigate | The emptied-exclusion RED observation, confirming the reader's `Path`-division `Div` nodes (plus `_run_git`'s `Add`, additionally measured) |
| T-8-39 | mitigate | The subject set is derived from the tree, not enumerated; `test_the_pure_stream_module_surface_is_not_vacuous` asserts the exemption set, not the subject set, is the pinned side |
| T-8-40 | mitigate | `_FORBIDDEN_DERIVATION_CALLEES` and its `ast.Attribute` resolution (Task 1), driven by the `statistics.mean` and `sum(...)/len(...)` synthetic offenders |
| T-8-41 | accept | `len`/`sorted` deliberately outside `_FORBIDDEN_DERIVATION_CALLEES`; risk restated above under § What This Gate Cannot See |
| T-8-42 | mitigate | Only `tests/test_stream_phase_governance.py` was edited; `git status --porcelain src/hayes_verify/` produced no tracked-file output |
| T-8-43 | mitigate | Every command used `./.venv/Scripts/python.exe`; the Phase-7 interpreter-binding gate re-ran clean inside the 15-passed governance-file sweep |
| T-8-SC | accept | No package installed; the gate is pure stdlib `ast` |

## Self-Check: PASSED

- `tests/test_stream_phase_governance.py` -- FOUND
- Commit `35ec8dbbda` (Task 1) -- FOUND in `git log --oneline --all`
- Commit `b840225026` (Task 2) -- FOUND in `git log --oneline --all`

## Next Phase Readiness

IDENT-02 is now fully closed: MERGED (08-04), COLLAPSED (08-04), and AVERAGED (this plan) each have
their own named, non-vacuous, observed-red-first control. `.planning/REQUIREMENTS.md`'s `IDENT-02`
checkbox and traceability row are marked complete by this plan, per this plan's own frontmatter
`requirements: [IDENT-02]`. No blockers. Plan 08-06 (IDENT-03's authority predicate) can proceed;
its new pure module is automatically covered by this plan's derived-surface gate the moment it
exists, with no further edit to this file required.

---
*Phase: 08-identity-preservation-non-substitution*
*Completed: 2026-09-02*
