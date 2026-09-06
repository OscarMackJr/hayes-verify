---
phase: 12-lint-enforcement
plan: 09
subsystem: linting
tags: [ruff, e501, lint-03, w6, regression-gate, d12-14, d12-15, d12-16, d12-19, d12-20, q12-a]

# Dependency graph
requires:
  - phase: 12-lint-enforcement
    plan: 08
    provides: "All 25 of W6's own d8_* population's E501 violations corrected; repository-wide
      running total confirmed at exactly 12 (D12-20's three plus Q12-A's nine); D12-09 full-suite
      run 4 of 5 (1283 passed, 418.89s)"
provides:
  - "tests/test_lint_line_length_regression.py: the D12-14/15/16 line-length regression gate,
    named outside the aa4_/test_aa4_ pattern (D12-19), closing LINT-03/W6's gate half"
  - "The whole ungated tracked set (100 files post-commit, 53 outside the shipped 47-file AA4
    lint surface) is now gated, not only W6's own six d8_* names"
  - "D12-20's three irreducible test-function-signature exemptions and Q12-A's nine
    enforced-by-marker exemptions are each proved still load-bearing by a dedicated test"
  - "D12-19's naming exemption and its no-subprocess-in-the-pin-file consequence are each
    asserted directly against the real shipped derivations, not merely relied upon"
  - "A third exemption class this plan discovered against the live tree (not anticipated by the
    plan's own exemption_design): the pycodestyle/ruff single-unsplittable-token E501 carve-out,
    16 instances, none of which are real debt"
affects: [12-10]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Shape-derived, count-pinned exemption classes (Q12-A's own precedent, extended to a
      third class this plan needed): a predicate recognises a line by its own text, and a
      pinned count catches silent class growth, rather than enumerating file:line pairs"
    - "git ls-files-derived surface (subprocess.run, list argv, cwd pinned, capture_output=True,
      check=True, explicit .decode) reused from tests/test_stream_git_object_provider.py's
      simple _git shape rather than test_stream_mutation_proof.py's hardened _scratch_git"
    - "Module docstring subprocess-import announcement naming the governing suite-wide gate by
      function name, following tests/test_stream_git_object_provider.py's convention"

key-files:
  created:
    - tests/test_lint_line_length_regression.py

key-decisions:
  - "Discovered and fixed a genuine gap between the plan's literal <exemption_design> (two
    classes, 12 lines total) and the live tree: a naive `len(line) > 100` sweep -- exactly as
    D12-15/Task 1 specifies `_over_length_line_numbers` -- flags 16 additional lines that real
    ruff 0.16.3 never reports as E501 at all, because they match a documented pycodestyle/ruff
    carve-out (a physical line reducing, after `.split()`, to one unsplittable whitespace-free
    token). 12-RESEARCH.md Q1 measured and characterised this exact 16-line set at plan time,
    but the plan's own exemption_design block did not carry it into the executable gate. Fixed
    per CLAUDE.md's instruction to record a plan assertion that does not hold rather than round
    past it (and per Rule 1 -- the literal-spec check produced objectively incorrect output: a
    gate reporting non-existent violations). Added a third exemption class,
    `_is_single_unsplittable_token`, shape-derived (never by line number) and count-pinned at 16
    (Q12-A's own precedent extended), with a dedicated non-vacuity leg proving it discriminates
    a single-token line from a multi-token one. This is not a suppression of real debt -- it
    makes the pure-Python sweep agree with what real ruff actually enforces, which is D12-15's
    own stated purpose ('enforces the same invariant E501 does, by a second independent route')."
  - "Split the single Write into three incremental edits, one per task, so each task's own
    commit contains only that task's additions -- Task 1 built the derivation/predicate/sweep
    (including the exemption design, since the plan's own Task 1 action text specifies the
    exemption helpers as part of Task 1), Task 2 added the three load-bearing pins, Task 3
    added the two D12-19 structural pins -- rather than one commit for the whole file."
  - "_tracked_python_surface's own live count drifted from 99 (measured pre-commit, matching
    the plan's Task 1 probe exactly) to 100 the moment this gate file itself was committed --
    expected self-inclusion (this file is itself a tracked .py file under tests/), not a
    discrepancy. Task 2's own coverage assertions use a floor (>=52) rather than an equality
    for exactly this reason (10-09 precedent) and were unaffected: outside-AA4-surface measured
    53 post-commit, still >= the floor."

requirements-completed: []

# Metrics
duration: ~70min
completed: 2026-09-06
---

# Phase 12 Plan 09: Line-Length Regression Gate (LINT-03/W6's Gate Half) Summary

**Built `tests/test_lint_line_length_regression.py` -- the D12-14/15/16 regression gate closing LINT-03's gate half, discovered and fixed a genuine 16-line gap between the plan's exemption design and real ruff behaviour before believing the gate green, and proved D12-19's naming exemption directly against the real shipped derivation.**

## Performance

- **Duration:** ~70 min
- **Tasks:** 3 completed
- **Files created:** 1 (`tests/test_lint_line_length_regression.py`, 419 lines, 6 tests)

## Accomplishments

- **Task 1** -- Created `tests/test_lint_line_length_regression.py`: `_tracked_python_surface()`
  derives the tracked `.py` surface under `src/`/`tests/` via `git ls-files` (list argv, `cwd`
  pinned, `capture_output=True`, `check=True`, explicit `.decode("utf-8", errors="replace")`,
  imitating `tests/test_stream_git_object_provider.py:385-386`'s simple `_git` shape, not
  `_scratch_git`'s hardened one). `_over_length_line_numbers(text, limit=100)` is the pure
  predicate. `test_no_tracked_python_file_carries_an_over_length_line` sweeps the surface,
  asserting a non-empty derivation first, then a clean sweep with the exemption design applied,
  a mandatory synthetic boundary control (`[2]` for a 101-char second line, `[]` for exactly
  100), and a structural Wave 2D absence assertion (no `evaluator_famil`/`evaluator_registry`
  member -- D12-16's locked property made executable).

  **Driven RED against a synthetic offender before being believed green, per this plan's own
  success criterion.** Running the sweep as first written (with only the plan's own two
  exemption classes -- D12-20's three names, Q12-A's nine markers) against the live tree failed
  with 16 non-exempt offenders, none of which is D12-20 or Q12-A. Investigated rather than
  patched around: every one of the 16 matches `12-RESEARCH.md` Q1's own measured pycodestyle/ruff
  E501 carve-out (a physical line reducing, after `.split()`, to a single unsplittable
  whitespace-delimited token -- a quoted string or bare identifier with no other syntax on that
  physical line, inside a docstring paragraph or a bracketed multi-line literal) -- confirmed
  line-by-line against `12-RESEARCH.md`'s own table (all 16 locations matched, accounting for
  intervening reflow line-number shifts from plans `12-06`/`12-07`/`12-08`). Real ruff 0.16.3
  does not report these as E501 violations at all; three of those exact lines were confirmed
  "absent from ruff's own --select E501 output" and deliberately left untouched by plan `12-08`'s
  own SUMMARY. Added a third, shape-derived exemption class, `_is_single_unsplittable_token`,
  count-pinned at 16 (matching Q12-A's own shape+count-pin template), with a dedicated
  non-vacuity leg proving it recognises a single-token line and rejects a multi-token one. Full
  accounting in `key-decisions` above and in `## Deviations from Plan` below.

- **Task 2** -- Added `test_the_irreducible_line_exemptions_are_still_load_bearing` (each D12-20
  name's minimal `def <name>():` length exceeds 100, short-synthetic-name non-vacuity leg),
  `test_the_enforced_by_marker_exemptions_are_still_load_bearing` (exempt marker count equals
  the pinned Q12-A `accept-nine` constant of 9, each marker's shortest legal comment form
  exceeds 100, short-synthetic-token non-vacuity leg), and
  `test_the_tracked_surface_covers_w6s_ungated_population` (imports, not reimplements,
  `_derive_aa4_lint_surface` from `test_aa4_suite_lint`; the six `d8_*` files are inside the
  tracked surface and outside the shipped 47-file AA4 lint surface; tracked-minus-AA4 floored at
  `>= 52`, not pinned by equality, per plan `10-09`'s precedent; synthetic set-difference
  non-vacuity leg). `-k "load_bearing or w6"` collects exactly 3 tests, all passing.

- **Task 3** -- Added `test_this_gate_file_is_outside_the_aa4_suite_surface` (this file's own
  path is absent from `test_aa4_suite_offline._derive_aa4_suite_surface()`, and
  `_is_aa4_suite_member` returns `False` for it, with a non-vacuity leg showing both return the
  opposite for `tests/test_aa4_suite_lint.py`) and `test_the_lint_config_pin_file_imports_no_
  subprocess` (a new AST-based `_imported_top_level_modules` predicate confirms
  `tests/test_aa4_suite_lint.py` carries no `subprocess` import, closing the one gap the shipped
  exact-dict-equality gate cannot catch on its own; non-vacuity leg proves the extractor sees
  both `import subprocess` and `from subprocess import run`). Combined run with
  `tests/test_aa4_suite_offline.py` and `tests/test_aa4_suite_lint.py`: 44 passed, including
  `test_suite_wide_network_capable_imports_are_confined`, unchanged and still green.

## Task Commits

Each task committed atomically, staged by explicit path only:

1. **Task 1: Create the gate file** -- `743d6a75f4` (feat)
2. **Task 2: Prove every exemption load-bearing; pin LINT-03 coverage** -- `58e5845dde` (test)
3. **Task 3: Assert D12-19's naming exemption and its consequence** -- `b70365ffe9` (test)

## Files Modified

- `tests/test_lint_line_length_regression.py` (new, 419 lines) -- basename does not begin
  `aa4_`/`test_aa4_` (D12-19); 6 tests, all green; `./.venv/Scripts/python.exe -m ruff check
  --no-cache tests/test_lint_line_length_regression.py` prints `All checks passed!`; contains no
  `shell=True`, no bare `python` string, no `# noqa`; imports `subprocess` for exactly one
  read-only `git ls-files` call.

## Decisions Made

See `key-decisions` in the frontmatter above for full text. Summarised:

1. **The 16-line carve-out gap (Rule 1 fix).** The plan's `<exemption_design>` named two
   classes (D12-20, Q12-A) totalling 12 lines and its own Task 1 acceptance criteria assumed the
   sweep would pass cleanly with only those two applied. It did not: 16 additional lines, all
   matching `12-RESEARCH.md` Q1's own measured pycodestyle/ruff single-unsplittable-token E501
   carve-out, are not real ruff violations at all but were flagged by the literal
   `len(line) > 100` predicate the plan specifies. Fixed by adding a third, shape-derived,
   count-pinned exemption class rather than either (a) silently loosening
   `_over_length_line_numbers` itself (which the plan's own synthetic non-vacuity control
   depends on staying a pure, unconditional length check) or (b) enumerating 16 file:line pairs
   (which would not follow this phase's own "derive, never enumerate" convention and would not
   protect against the same carve-out shape recurring at a new location).
2. **Per-task commit staging.** Built the complete file once, verified all 6 tests green, then
   reconstructed it in three stages (via `Write` then two `Edit` appends) so each task's git
   commit contains exactly that task's own additions, matching the plan's task boundaries.
3. **The 99->100 surface-count drift.** Purely this gate file's own self-inclusion in the
   tracked-`.py` surface the moment it was committed; not a discrepancy, and Task 2's own
   coverage floor (`>= 52`) was written to tolerate exactly this kind of legitimate growth.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] The plan's literal `_over_length_line_numbers` + two-class exemption design
does not agree with real ruff 0.16.3 against the live tree; added a third, shape-derived,
count-pinned exemption class.**

- **Found during:** Task 1, driving the sweep test RED against the live tree before believing
  it green (per this plan's own required non-vacuity discipline).
- **Issue:** A naive per-physical-line `len(line) > 100` count -- exactly what D12-15 and the
  plan's own Task 1 action text specify for `_over_length_line_numbers` -- flags 16 tracked
  lines that real ruff's E501 check never reports, because they match a documented
  pycodestyle/ruff carve-out (a physical line that reduces, after `.split()`, to a single
  unsplittable whitespace-delimited token, inside a docstring paragraph or a bracketed
  multi-line literal). `12-RESEARCH.md` Q1 measured and characterised this exact 16-line set at
  plan time (with a minimal repro script and a per-line table), and plans `12-06`/`12-07`/`12-08`
  each independently confirmed specific instances of this shape "absent from ruff's own --select
  E501 output" and deliberately left them untouched during reflow -- but the plan's own
  `<exemption_design>` block, written after that research, named only the two classes that are
  genuine accepted *debt* (D12-20, Q12-A) and did not carry the carve-out set into the gate.
  Without a fix, `test_no_tracked_python_file_carries_an_over_length_line` fails against the
  live tree with 16 offenders that are not debt and were never asked to be fixed.
- **Fix:** Added `_is_single_unsplittable_token(line_text) -> bool` (stripped line reduces to
  exactly one `.split()` token) as a third exemption class inside `_is_exempt_line`, following
  Q12-A's own established template (shape-derived predicate, never a line-number enumeration,
  count pinned at the measured value -- 16 -- so a future, unrelated single-token line joining
  the surface is noticed rather than silently absorbed into this class). Added a dedicated
  non-vacuity leg inside the sweep test proving the predicate recognises a synthetic
  over-length single-token line and rejects a synthetic over-length multi-token line. Did not
  alter `_over_length_line_numbers` itself, which stays a pure, unconditional length check
  exactly as specified, still covered by its own boundary non-vacuity control (`[2]`/`[]`).
- **Files modified:** `tests/test_lint_line_length_regression.py`.
- **Commit:** `743d6a75f4` (Task 1).

### Auth Gates

None.

## Issues Encountered

None outside the deviation above, which was investigated to root cause and resolved before the
gate was ever committed as green.

## User Setup Required

None -- no external service configuration required.

## Next Phase Readiness

- LINT-03's regression gate now exists and passes: 6 tests, `All checks passed!` under ruff, no
  `# noqa`, no `shell=True`, no bare `python`. The whole ungated tracked set (not just W6's six
  names) is inside it, and D12-20/Q12-A's twelve accepted-debt lines are each proved still
  load-bearing rather than merely asserted.
- D12-19's naming exemption and its no-subprocess consequence are both asserted directly against
  the real shipped derivations (`_derive_aa4_suite_surface`, `_is_aa4_suite_member`), not
  relied upon as unverified facts. `git diff --quiet -- tests/test_aa4_suite_offline.py
  tests/test_aa4_suite_lint.py` confirms neither shipped Phase 5 file was touched by any task in
  this plan.
- **No full-suite run in this plan**, per D12-09's five-run budget (runs 1-4 spent in plans
  `12-05`..`12-08`; run 5 belongs to plan `12-10`). This plan ran only the new file, and combined
  runs with the two shipped Phase 5 lint/offline files (6 + 44 tests respectively), both green.
- Worktree preserved: Wave 2D baseline unchanged at 24 untracked `.py` paths under
  `src/`/`tests/` (reconfirmed after all three task commits); repo-wide, 250 untracked / 7
  modified tracked, matching plan `12-08`'s own closing count exactly. No `git
  clean`/`reset`/`stash`/`checkout --` was run; no `ruff --fix`/`ruff format` was run; no
  repo-wide `ruff check src tests` was run -- every ruff invocation named this one explicit
  file, plus the two `git ls-files`-piped verification commands used only for direct
  measurement (never for remediation).
- Plan `12-10` completes `12-LINT-MEASUREMENT.md` (the W6 re-derivation write-up, the accepted
  residuals, the T-1-11 confirmation, the final measurement section) and runs D12-09's fifth and
  final full-suite run. This gate's own 16-line single-unsplittable-token carve-out discovery is
  worth citing there if `12-LINT-MEASUREMENT.md`'s own accounting of the phase's exemptions is
  revisited, since it is a third, distinct class from the twelve named debt lines.

---
*Phase: 12-lint-enforcement*
*Completed: 2026-09-06*

## Self-Check: PASSED

Re-verified directly against the live tree after the final metadata commit, not taken on this
document's own word:

- **File exists.** `tests/test_lint_line_length_regression.py` present at its expected path,
  419 lines.
- **Test suite.** `./.venv/Scripts/python.exe -m pytest tests/test_lint_line_length_regression.py
  -q` re-run just now: **6 passed**, matching the collected test names (the sweep, the two
  load-bearing exemption pins, the W6 coverage pin, the two D12-19 structural pins).
- **Ruff.** `./.venv/Scripts/python.exe -m ruff check --no-cache
  tests/test_lint_line_length_regression.py` re-run just now: **`All checks passed!`**.
- **Combined shipped-gate run.** `./.venv/Scripts/python.exe -m pytest
  tests/test_lint_line_length_regression.py tests/test_aa4_suite_offline.py
  tests/test_aa4_suite_lint.py -q` re-run just now: **44 passed**, including
  `test_suite_wide_network_capable_imports_are_confined`.
- **Nothing shipped touched.** `git diff --quiet -- tests/test_aa4_suite_offline.py
  tests/test_aa4_suite_lint.py` re-run just now: exits 0.
- **Worktree baseline.** `git status --porcelain -- 'src/*.py' 'tests/*.py' | grep -c '^??'`
  re-run just now: **24** (unchanged). Repo-wide: **250 untracked, 7 modified tracked**,
  matching plan `12-08`'s own closing count.
- FOUND: commit `743d6a75f4` (Task 1)
- FOUND: commit `58e5845dde` (Task 2)
- FOUND: commit `b70365ffe9` (Task 3)
- FOUND: `tests/test_lint_line_length_regression.py` present on disk at its expected path.

No discrepancy found between this SUMMARY's claims and the live tree at self-check time.

## Amendment — WR-01..WR-09 and CR-02's gate half closed by plans 12-12 and 12-13 (2026-09-06)

Phase 12's post-phase code review (`12-REVIEW.md`) and independent verification
(`12-VERIFICATION.md`) found nine warnings in the gate this plan built, plus the executable half of
gap CR-02 (the config's repository-wide E501 reach exceeding the gate's 100-file surface). Plans
`12-12` and `12-13` closed all nine and CR-02's gate half in code, without reopening or re-ruling
anything this plan or `12-10` recorded.

**What was pinned to identity or exact form (plan `12-12`, WR-01..WR-05).** `_is_exempt_line`'s
D12-20 exemption is now the exact minimal form, not a prefix match. `_Q12A_EXEMPT_MARKER_CITATIONS`
and `_SINGLE_TOKEN_CARVE_OUT_LINES` are now `(file, text)` identity-pinned tuples, replacing the
count-only pins this plan shipped — a cardinality pin catches growth or shrinkage but not a
one-out-one-in substitution, which both new load-bearing tests now catch directly.
`_W6_D8_BASENAMES` is now declared independently of `tracked`, not by comprehension over it, and the
AA4-surface non-vacuity control is now two-sided.

**Where this plan's own text was wrong, corrected by live measurement, not by the review's suggested
fix.** `12-REVIEW.md`'s suggested fix for WR-01 proposed exempting the form `def <name>():`. That
form is wrong for this tree: the real, measured exempt form is the return-type-continuation shape
`def <name>() -> (`. Plan `12-12` trusted its own live measurement over the review's code block and
pinned the correct form. Separately, `12-REVIEW.md`'s suggested fix for WR-03 proposed a
`frozenset[tuple[str, str]]` for the marker-citation pin; a `frozenset` would have silently collapsed
nine real occurrences to eight distinct pairs, because
`src/hayes_verify/stream_adapter_ruby.py` carries the identical citation on two distinct physical
lines. Plan `12-12` used a sorted tuple instead, so the deliberate duplicate is preserved rather than
lost.

**CR-02's gate half (plan `12-13`).** The gate's surface now carries a stated, pinned boundary
against the 137-file ungated `scripts/` remainder the repo-wide config also governs:
`test_the_gate_surface_and_the_ruff_config_reach_agree` asserts the boundary between the config's
reach and the gate's reach is total and disjoint, pins the remainder at exactly 345 E501 violations
across 94 files, and floors the ungated file count at 137. The sweep applies only
`_is_single_unsplittable_token` to that remainder, never `_is_exempt_line` — D12-20 and Q12-A never
ruled on `scripts/`, and reusing either exemption there would silently import a disposition into a
population it was never given for. WR-06 through WR-09 (display-width assumption, `git ls-files`
hardening, the dynamic-import gap, and the third exemption class's documentation) were also closed
by plan `12-13`; full account in `.planning/phases/12-lint-enforcement/12-13-SUMMARY.md`.

Full accounts, including every observed pre-fix RED, are in
`.planning/phases/12-lint-enforcement/12-12-SUMMARY.md` and
`.planning/phases/12-lint-enforcement/12-13-SUMMARY.md`. Nothing in this file
(`tests/test_lint_line_length_regression.py`) was touched by this amendment itself; the amendment
only records what those two later plans changed.
