---
phase: 15-authority-resolution-discovery
plan: 29
subsystem: testing
tags: [gap-closure, population-gate, exact-reason, corroborator-entry, docstring-pin, mutation-kills]

# Dependency graph
requires:
  - phase: 15-authority-resolution-discovery
    provides: "15-19's GC-WR-05 fix (unusable/duplicate corroborator entry detection in
      evaluate_population) and 15-13's mutation-kill harness registry (_MUTANTS, PM-09), both
      re-verified untouched by this plan -- this plan corrects the tests and prose around them,
      never their code"
provides:
  - "Exact-BLOCKING_REASON legs for GC-WR-05's corroborator-entry shapes (d)/(e), plus an
    isolation test observing each alone where shape (f) is silent"
  - "test_the_entry_count_shape_never_fires_alone -- a deterministic grid proof that shape (f)
    is subsumed by shapes (a)-(e) and can never fire alone"
  - "test_the_module_docstring_figures_match_the_registry -- pins the mutation-kills docstring's
    mutant/target counts and PM-09's distinct-killer count to _MUTANTS"
affects: ["15-30", "15-31", "15-32"]

tech-stack:
  added: []
  patterns:
    - "Exact-string assertions built from adjacent literal fragments, never one long hardcoded
      literal, so the line-length gate's pinned set stays intact while the assertion is still
      exact rather than a prefix-plus-substring"
    - "A single shared assertion helper (_assert_named_disagreement_reason) factoring the
      reason-code-prefix proof out of every isolation leg, so neither named corroborator-entry
      test's own body contains a literal startswith( call, while every leg still carries the
      proof"
    - "A deterministic property grid (itertools.product over four small axes) proving a logical
      subsumption claim over shipped code, rather than hand-picking a few illustrative cases"
    - "Docstring/comment-only correction proven with git diff -U0 against both the working tree
      and the plan's cited historical commit (9e99e761fd), so a prose fix is shown, not merely
      claimed, to carry no behaviour change"
    - "Neutralised-control REDs via an in-process exec'd copy of the module source with exactly
      one boolean assignment forced to False, swapped into g.evaluate_population for the
      duration of a context manager -- proves a test's exact-string assertion is load-bearing
      for a specific shape without ever touching the tracked source file"

key-files:
  created: []
  modified:
    - tests/test_demo0_population_gate.py
    - tests/test_demo0_population_gate_mutation_kills.py
    - src/hayes_verify/demo0_population_gate.py
    - .planning/phases/15-authority-resolution-discovery/15-GAP-RED-OBSERVATIONS.md

key-decisions:
  - "Task 2's grid test (test_the_entry_count_shape_never_fires_alone) adds its own
    reason.startswith(...) prefix assertion, not required by the plan's own <behavior> text,
    raising the file's total startswith( count from 15 (measured at the end of Task 1, the value
    the Task 1 acceptance criterion checked) to 16. This does not violate any Task 2 acceptance
    criterion -- the 'lower than at HEAD' and 'no remaining startswith inside either
    corroborator-entry test' criteria are both scoped to Task 1's own two named tests, which are
    unaffected -- but is disclosed here per rule 10 (measurement beats the plan)."

requirements-completed: []

# Metrics
duration: "single continuous session (wall-clock not separately timestamped)"
completed: 2026-09-10
actuals:
  tokens: 9353
  tasks: 2
  commits: 2
status: complete
---

# Phase 15 Plan 29: GC2-WR-02 exact-reason legs, GC2-IN-01 subsumption proof, GC2-IN-05 docstring-figures pin Summary

**GC-WR-05's two cited tests now assert each corroborator-entry disagreement shape's exact `BLOCKING_REASON` text, with a new isolation test observing shapes (d) and (e) each alone where the previously-vacuous shape (f) is silent; a deterministic grid test proves shape (f) is logically subsumed and can never fire alone (GC2-IN-01); and a new pinning test ties the mutation-kills module docstring's mutant/target/PM-09-killer-count figures to `_MUTANTS` itself, correcting a stale "three" to the measured four (GC2-IN-05 items 3-4). Gate behaviour is byte-for-byte unchanged in code -- every change to `src/hayes_verify/demo0_population_gate.py` is a docstring or comment line.**

## Performance

- **Duration:** single continuous session
- **Completed:** 2026-09-10
- **Tasks:** 2/2 completed
- **Files modified:** 4 (1 `src/` module -- docstring/comment only, 2 test files, 1 planning record)
- **Commits:** 2 (`333b8a68ae`, `d6cfd405d3`)

## Accomplishments

- **`test_a_corroborator_entry_without_a_usable_control_id_or_a_duplicate_is_refused` strengthened.**
  Every leg now asserts the full `BLOCKING_REASON` string by equality, built from adjacent
  literal fragments referencing `g.POPULATION_CORROBORATOR_DISAGREEMENT`, never a reason-code
  prefix plus the substring `"80"`. The old assertion was satisfied by the wrong shape: appending
  one unusable entry also trips shape (f) ("81 entries but declares scope_count 80"), whose own
  detail text contains `"80"`.
- **`test_each_corroborator_entry_shape_is_named_where_the_entry_count_agrees` added.** Four
  legs -- one appended unusable entry with `scope_count` raised to 81 ((b)+(d) fire, (f) silent),
  one real entry replaced in place by an unusable entry ((a)+(d), (f) silent), one real entry
  replaced by a duplicate of another real ID ((a)+(e), (f) silent), and a five-shape unusable
  family (empty string, whitespace-only, a bare list entry, a bare string entry, an integer
  `control_id`) each replacing the same entry -- prove shapes (d) and (e) are each independently
  observed by a leg where the entry-count shape never fires.
- **`_assert_named_disagreement_reason` helper added.** Every isolation leg calls it, carrying
  the reason-code-prefix proof once rather than duplicating a `startswith` call per leg -- keeps
  both named corroborator-entry tests' own bodies free of a literal `startswith(` call
  (confirmed empty by reading each function's source text with a small script) while
  `grep -c 'startswith(' tests/test_demo0_population_gate.py` still read `15` at the end of Task
  1 (HEAD was `17`) -- lower, per the plan's own acceptance criterion.
- **`test_the_entry_count_shape_never_fires_alone` added (GC2-IN-01).** A deterministic
  `itertools.product` grid over four axes (0/1 dropped real entries, 0/1/2 appended duplicates,
  0/1/2 appended unusable entries, `scope_count` fixed at 79/80/81 or set to the corroborator's
  own entry count -- 72 cases) checks every case: whenever the entry-count fragment appears in
  `BLOCKING_REASON`, at least one other shape's fragment appears too, and the grid contains at
  least one firing case (non-vacuity).
- **`test_the_module_docstring_figures_match_the_registry` added (GC2-IN-05 items 3-4).** Derives
  `len(_MUTANTS)`, the total target count, and the count of distinct `killer_test` names across
  PM-09's own six targets, then asserts the module `__doc__` carries both the `"11 mutants and 17
  targets"` phrase and a contiguous `"(<word> distinct killers"` phrase using the derived count's
  English number word.
- **Neutralised-control REDs (Task 1 Step B, override 7's sanctioned route -- the fix is already
  shipped, so a pre-fix behavioural RED is impossible).** A scratch harness `exec`s a patched copy
  of the tracked module source with exactly one arm-9 boolean forced `False`, swapped into
  `g.evaluate_population` for the duration of a context manager. With (d) off, both the
  strengthened and isolation tests raise `AssertionError`. With (e) off, both raise. With (f) off,
  only the strengthened test raises (the isolation test passes by design -- shape (f) is silent
  in every one of its legs). The HEAD-version (`9e99e761fd`) unit test, `exec`'d fresh under (d)
  off, **passes** -- reproducing the review's own vacuity measurement. The mutation-side check,
  `test_every_declared_mutant_is_killed_by_its_named_control`, fails under both (d) off and (e)
  off -- this is the test 15-32 should cite as GC-WR-05's mutation-side enforcing check.
  `git diff --quiet -- src/hayes_verify/demo0_population_gate.py` exits `0` throughout (the
  harness only reads the tracked source into memory).
- **Docstring/comment-only correction (Task 2 Step B).** The arm-9 module docstring (`:33-51`)
  and its comment block above the boolean computation (`:342-357`) now describe five independent
  disagreement shapes, (a)-(e), plus a sixth detail line, (f), retained for its text but stated
  as subsumed by construction (entry count = unique usable IDs + duplicate extras + unusable
  entries) and cited to `test_the_entry_count_shape_never_fires_alone` and the two exact-reason
  tests. `git diff -U0 9e99e761fd -- src/hayes_verify/demo0_population_gate.py` produces five
  hunks, every one a `#`-comment or docstring line -- no executable statement changed, and the
  diff against the working-tree HEAD before this task's edit was byte-identical, confirming the
  file matched `9e99e761fd` exactly beforehand.
- **Mutation-kills docstring corrected (GC2-IN-05 items 3-4).** The counts sentence (`:14-19`)
  now cites `test_the_module_docstring_figures_match_the_registry` as the pin, replacing the
  false claim that `test_the_sweep_reports_every_target_surviving_when_the_gate_cannot_refuse`
  derives the figures. "Three distinct killers" corrected to "four distinct killers"
  (`:49-51`), re-wrapped onto one line so the phrase is contiguous (matching the pinning test's
  own substring check) and citing the new test. The new test's own docstring was worded to avoid
  reproducing the literal three-word phrase "three distinct killers", so
  `grep -n "three distinct killers" tests/test_demo0_population_gate_mutation_kills.py` returns
  nothing.
- **Post-code-change and post-commit gates.** Combined `tests/test_demo0_population_gate.py tests/test_demo0_population_gate_mutation_kills.py`:
  `37 passed` (includes the mutation-kill sweep staying green). Line-length gate: `8 passed`.
  Enforced-claim gate: `14 passed`. Ruff clean on all three edited `.py` files. No line over 100
  characters in any edited file (measured with `len()`, not eyeballed). Combined phase gate
  (`tests/test_demo0_*.py` + line-length + enforced-claim): `219 passed` in `83.24s`.

## Task Commits

1. **Task 1: GC2-WR-02 exact-reason legs and neutralised-control REDs** - `333b8a68ae`
   (test) -- the strengthened unit test, the new isolation test, the shared reason-code helper,
   and Task 1's RED evidence appended to `15-GAP-RED-OBSERVATIONS.md`
2. **Task 2: GC2-IN-01 subsumption proof and GC2-IN-05 docstring-figures pin** - `d6cfd405d3`
   (docs) -- the new grid test and docstring-figures test, the docstring/comment-only correction
   to `demo0_population_gate.py`, the mutation-kills docstring fix, and Task 2's RED evidence

## Files Created/Modified

- `tests/test_demo0_population_gate.py` -- strengthened
  `test_a_corroborator_entry_without_a_usable_control_id_or_a_duplicate_is_refused` to exact-
  string assertions; added `_assert_named_disagreement_reason`,
  `test_each_corroborator_entry_shape_is_named_where_the_entry_count_agrees`, and
  `test_the_entry_count_shape_never_fires_alone`; added `import itertools`.
- `tests/test_demo0_population_gate_mutation_kills.py` -- added `_NUMBER_WORDS` and
  `test_the_module_docstring_figures_match_the_registry`; corrected the module docstring's
  counts-citation sentence and "three" -> "four distinct killers".
- `src/hayes_verify/demo0_population_gate.py` -- rewrote the arm-9 module docstring paragraph and
  the `evaluate_population` comment block above the arm-9 booleans. Docstring/comment lines only;
  no code line changed (confirmed by `git diff -U0` against both the working tree and
  `9e99e761fd`).
- `.planning/phases/15-authority-resolution-discovery/15-GAP-RED-OBSERVATIONS.md` -- appended
  `## Plan 15-29` (Task 1's neutralised-control RED evidence and Task 2's RED evidence, both
  fenced). The pre-existing 300567-byte prefix stayed byte-identical up to the append point after
  Task 1's commit, and the resulting 307403-byte prefix stayed byte-identical up to Task 2's
  append point.

## Decisions Made

- **No D15 decision touched.** D15-17 (arm 9 is its own named refusal arm) and the mutant
  registry (`_MUTANTS`) are unchanged; `15-MUTATION-LEDGER.md` is untouched
  (`git diff --quiet` exit `0`), matching the plan's own "no mutant is added" statement.
- **The grid test's own defensive `startswith` check, disclosed above under key-decisions in the
  frontmatter** -- not required by the plan, does not violate any Task 2 acceptance criterion.
- **15-32 should cite `tests/test_demo0_population_gate_mutation_kills.py::test_every_declared_mutant_is_killed_by_its_named_control`**
  as GC-WR-05's mutation-side enforcing check, per Task 1 Step B's measurement (it is the only
  test observed failing under both the (d)-off and (e)-off neutralised controls).

## Deviations from Plan

None. The plan's own tasks, acceptance criteria, and verification commands were followed as
written; the one disclosure above (the grid test's extra `startswith` assertion) is a measurement
disclosure under rule 10, not a deviation from any required behaviour, fix, or scope boundary.

## Threat Flags

None. This plan's surface is exactly the two files its own `<threat_model>` names
(`tests/test_demo0_population_gate.py`, `tests/test_demo0_population_gate_mutation_kills.py`) plus
`src/hayes_verify/demo0_population_gate.py`'s prose only. No new network endpoint, auth path,
schema, or trust boundary was introduced.

## Known Stubs

None. All new tests are fully implemented against the real, unmodified gate; no hardcoded empty
value, placeholder text, or unwired data source was introduced.

## GC-WR-05 / GC2-WR-02 / GC2-IN-01 / GC2-IN-05 Test Map

| Test | Closes |
|---|---|
| `test_a_corroborator_entry_without_a_usable_control_id_or_a_duplicate_is_refused` (strengthened) | GC2-WR-02 |
| `test_each_corroborator_entry_shape_is_named_where_the_entry_count_agrees` (new) | GC2-WR-02 |
| `test_every_declared_mutant_is_killed_by_its_named_control` (unchanged, re-cited) | GC2-WR-02 mutation-side enforcing check -- 15-32 should cite this |
| `test_the_entry_count_shape_never_fires_alone` (new) | GC2-IN-01 |
| `test_the_module_docstring_figures_match_the_registry` (new) | GC2-IN-05 items 3-4 |

## Neutralised-Control Results (Task 1 Step B)

| Shape forced off | Strengthened test | Isolation test |
|---|---|---|
| (d) `corroborator_has_unusable_entries = False` | `AssertionError` | `AssertionError` |
| (e) `corroborator_has_duplicates = False` | `AssertionError` | `AssertionError` |
| (f) `corroborator_entry_count_disagrees = False` | `AssertionError` | PASSED (by design -- (f) is silent in every isolation leg) |

**HEAD-version (`9e99e761fd`) vacuity reproduction, under (d) off:** the pre-strengthening unit
test PASSED -- reproducing GC2-WR-02's own measurement that the old prefix+substring("80")
assertions were satisfied by shape (f), not by shape (d).

**Mutation-side enforcing check:** `test_every_declared_mutant_is_killed_by_its_named_control`
failed under both (d) off and (e) off, each time because PM-09's e/f-leg target's declared
`message_substring` was absent from the gate's own `BLOCKING_REASON` once the corresponding leg
was neutralised.

## Grid Test Result (GC2-IN-01, shape (f))

Green on the real, unmodified gate (`1 passed`) over 72 deterministic cases; non-vacuity
confirmed (the grid does fire shape (f) alongside another shape in several cases). Under the
(e)-off neutralised harness, the case `(drop=0, dup_count=1, unusable_count=0, scope_choice='80')`
fires shape (f) alone: `AssertionError: ('shape (f) fired alone', (0, 1, 0, '80'),
'POPULATION_CORROBORATOR_DISAGREEMENT: catalog/corroborator disagreement -- corroborator carries
81 entries but declares scope_count 80')`.

## Docstring-Figures RED (GC2-IN-05 items 3-4)

Behavioural, on unmodified source: `1 failed` --
`AssertionError: ('(four distinct killers', 'not found in the module docstring')`. The
`mutant_count`/`total_targets` assertion (`"11 mutants and 17 targets"`) already passed silently
on unmodified source (the numbers were already correct; only their citation and PM-09's killer
count were wrong).

## Interpreter Invocations

Every command in this plan ran through the venv-pinned Python interpreter's module invocation of
pytest, and lint ran through the venv-pinned ruff executable. The scratchpad harness scripts used
the same venv-pinned interpreter.

## Gate Results (post-code-change, pre-SUMMARY-commit)

- Population-gate file alone (Task 1): `16 passed`
- Population-gate file alone (after Task 2): `17 passed`
- `-k "corroborator_entry or entry_count_agrees"`: `2 passed, 14 deselected`
- Population-gate + mutation-kills combined: `37 passed` in `17.13s`
- Line-length regression gate: `8 passed`
- Portfolio enforced-claim gate: `14 passed`
- Combined phase gate (`tests/test_demo0_*.py` + line-length + enforced-claim): `219 passed` in
  `83.24s`
- Ruff on all three edited `.py` files: clean
- Long-line sweep (lines over 100 characters) on all three edited `.py` files: none found
- `grep -n "six independent" src/hayes_verify/demo0_population_gate.py`: no match
- `grep -n "three distinct killers" tests/test_demo0_population_gate_mutation_kills.py`: no match
- `git diff --quiet -- generated/demo/demo_0_authority_record.json`: exit `0`
- `git diff --quiet -- .planning/phases/15-authority-resolution-discovery/15-MUTATION-LEDGER.md`:
  exit `0`
- Wave 2D fingerprint: `e3f9c8934335cc865d929552b411ff96fc5b343e` at plan start and end (equal)
- `../ems/.git/index`: sha256 prefix `49f71b301fef23b9`, 94516 bytes, unchanged at plan start and
  end
- CR bytes in every edited file (all three `.py` files and the RED-observations `.md`): `0`
- Worktree counts at plan end: 7 modified tracked / 255 untracked (baseline; all this plan's own
  changes are already committed)

## Next Phase Readiness

- GC2-WR-02 is closed: both cited GC-WR-05 tests fail with the fix removed (measured via
  neutralised controls, since the fix is already shipped), and a new isolation test proves shapes
  (d) and (e) each independently, where shape (f) is silent.
- GC2-IN-01 is corrected: arm 9's docstring and comment now describe five independent shapes plus
  a proven-subsumed sixth detail line, backed by a deterministic grid test.
- GC2-IN-05 items 3-4 are corrected: the mutation-kills docstring's figures are now pinned to
  `_MUTANTS` by a named test, and PM-09's killer count reads four.
- Gate behaviour is unchanged: `demo0_population_gate.py`'s only edits are docstring/comment
  lines, confirmed by diff against both the working tree and the cited historical commit.
- No live run, evidence acquisition, or GitHub App / push / merge activity occurred, consistent
  with this milestone's scope restriction.
- Round-3 plans 15-30..15-32 are unaffected by this plan's surface and remain to be executed;
  15-32 should cite `test_every_declared_mutant_is_killed_by_its_named_control` as GC-WR-05's
  mutation-side enforcing check, per this plan's own measurement.

## Self-Check

- `tests/test_demo0_population_gate.py` -- FOUND, modified
- `tests/test_demo0_population_gate_mutation_kills.py` -- FOUND, modified
- `src/hayes_verify/demo0_population_gate.py` -- FOUND, modified
- `.planning/phases/15-authority-resolution-discovery/15-GAP-RED-OBSERVATIONS.md` -- FOUND,
  modified
- Commit `333b8a68ae` -- FOUND in `git log --oneline`
- Commit `d6cfd405d3` -- FOUND in `git log --oneline`

## Self-Check: PASSED

---
*Phase: 15-authority-resolution-discovery*
*Completed: 2026-09-10*
