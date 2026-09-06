---
phase: 12-lint-enforcement
plan: 17
subsystem: testing
tags: [ruff, pytest, lint-enforcement, gap-closure, e501, line-splitting]

# Dependency graph
requires:
  - phase: 12-lint-enforcement
    provides: "12-15's GR-01/GR-02 closure and 12-16's GR-03/GR-04/GW-02 closure in
      tests/test_aa4_suite_lint.py, and the post-12-16 12-test baseline / 20-test pair-file
      figure this plan's own acceptance criteria are measured against"
provides:
  - "GR-05 closed: _physical_lines splits on ruff's own \\r\\n|\\r|\\n terminators; all six
    sites in tests/test_lint_line_length_regression.py that split swept source text now route
    through it instead of str.splitlines(), which additionally breaks on eight code points ruff
    does not treat as terminators (measured: a 147-column line carrying one form feed was
    invisible to the pre-fix sweep and is now reported at position 1)"
  - "A second pin, _has_divergent_line_terminator, extends
    test_the_swept_surfaces_contain_no_tab_or_wide_character to assert the absence of all eight
    divergent characters from both the gated and ungated surfaces, with a two-directional inline
    control"
  - "GW-01 closed: _ungated_tracked_python_surface now derives from an independent exclude
    pathspec (:(exclude)src/*.py :(exclude)tests/*.py *.py) instead of all_tracked - gated, so
    the totality/disjointness assertions in test_the_gate_surface_and_the_ruff_config_reach_agree
    can fail on a real input -- observed failing red under a monkeypatched fabricated path, which
    the pre-fix subtraction-built version could never have done"
  - "All three CR-02 pinned figures (137/345/94) plus the gated-surface floor (100), the gated
    non-exempt count (0) and the single-token carve-out count (16) re-measured under the
    corrected splitter and the independent derivation: none moved"
affects: [12-18]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Physical-line splitter matching a real tool's own terminator set (_physical_lines,
      re.compile(r\"\\r\\n|\\r|\\n\")) used at every sweep site in a file, replacing a
      convenience stdlib method whose broader terminator set silently diverged from the tool
      the sweep exists to approximate"
    - "Independent-derivation boundary proof: deriving both halves of a total/disjoint pair from
      separate primitives (two git pathspecs) rather than one from `all - other`, so the
      union/intersection assertions become falsifiable rather than tautological restatements of
      set-difference algebra"

key-files:
  created: []
  modified:
    - tests/test_lint_line_length_regression.py

key-decisions:
  - "grep -c \"splitlines\" tests/test_lint_line_length_regression.py counts matching LINES, not
    total occurrences -- the plan's acceptance criterion (\"at most 1\") required consolidating
    every prose mention of the identifier to a single line inside _physical_lines's own
    docstring; every other mention (module docstring, _over_length_line_numbers's docstring, the
    new _DIVERGENT_LINE_TERMINATORS comment, _has_divergent_line_terminator's docstring, two
    inline comments, one assertion message) was reworded to say \"Python's built-in per-line
    split\" instead of naming the method, without changing what any of them assert or measure"
  - "The Step A divergent-character sweep (Task 1) found zero occurrences of any of the eight
    code points in either the gated or ungated surface, so the plan's halt-and-report branch
    (newly-visible LINT-02 debt inside a ruled-on scope) was not triggered and Tasks 2/3 proceeded
    as written"
  - "Task 2's Step A pathspec comparison found the exclude-derived and subtraction-derived sets
    identical (137 entries, empty symmetric difference), so Step B's substitution redefines
    nothing about which files are considered ungated -- only how that same 137-file answer is
    derived, and whether the derivation can fail on a different input"
  - "Task 3 found none of the six measured figures had moved from their standing values, so no
    module constant was edited and no dated line was added to the block comment above
    _PINNED_UNGATED_FILE_FLOOR/_PINNED_UNGATED_E501_LINE_COUNT/_PINNED_UNGATED_E501_FILE_COUNT --
    12-LINT-MEASUREMENT.md's fourth accepted residual needs no correction, only plan 12-18's
    routine re-measurement note stating it was re-verified and found unchanged"

requirements-completed: [LINT-02, LINT-03]

# Metrics
duration: ~40min
completed: 2026-09-06
---

# Phase 12 Plan 17: GR-05/GW-01 gap-closure (physical-line splitter, independent boundary derivation) Summary

**Closed GR-05 and GW-01 -- the sweep now splits on ruff's own three line terminators instead of
`str.splitlines()`'s eleven, with a form-feed line ruff reports and the old sweep could not see now
caught and pinned; the gated/ungated boundary is now derived from two independent git pathspecs
instead of one being built by subtracting from the other, so the boundary assertions were observed
failing red under a fabricated input that the pre-fix construction could never have produced. All
three CR-02 pinned figures (137/345/94) were re-measured under both fixes and none moved.**

## Performance

- **Duration:** ~40 min (approx; first Read call to final verification)
- **Started:** 2026-09-06T23:00:00Z (approx)
- **Completed:** 2026-09-06T23:34:39Z
- **Tasks:** 3 completed (Task 3 verification/re-measurement-only, no code edit)
- **Files modified:** 1 (`tests/test_lint_line_length_regression.py`)

## Accomplishments

- `_RUFF_PHYSICAL_LINE_SPLIT` / `_physical_lines` added, splitting on `\r\n`, `\r`, `\n` only
  (ruff's own three terminators), and routed through at all six sites in the file that split
  swept source text -- `_over_length_line_numbers` itself, and the five test functions listed in
  the plan's `<interfaces>` (GR-05)
- `_DIVERGENT_LINE_TERMINATORS` (the eight `chr()`-built code points `str.splitlines()` breaks on
  that ruff does not) and `_has_divergent_line_terminator` added; `test_the_swept_surfaces_
  contain_no_tab_or_wide_character` extended with a second offender sweep over both surfaces, its
  own failure message, and a two-directional inline control (fires on a `chr(0x0C)`-carrying
  string, not on ordinary text) -- the test's name and its citation in `12-LINT-MEASUREMENT.md`'s
  WR-06 row were left untouched, per the plan's explicit constraint
- `test_no_tracked_python_file_carries_an_over_length_line`'s mandatory non-vacuity block extended
  with the review's own driven control: a 147-character line carrying one form feed (built with
  `chr(0x0C)`) is now reported by `_over_length_line_numbers` at position `[1]`
- `_ungated_tracked_python_surface` rewritten to derive from an independent exclude pathspec
  (`:(exclude)src/*.py :(exclude)tests/*.py *.py`) instead of `all_tracked - gated`, with a
  `>= _PINNED_UNGATED_FILE_FLOOR` guard added in the same shape `_tracked_python_surface`'s own
  floor uses (GW-01)
- `test_the_gate_surface_and_the_ruff_config_reach_agree`'s item 1 comment and docstring rewritten
  to state why subtraction made the totality/disjointness assertions tautological, and a synthetic
  non-vacuity control added beside them; items 2-5 (including the two real CR-02 count pins and
  their messages) left structurally unchanged
- The union assertion driven RED in-process via a monkeypatched `_tracked_python_surface`
  returning one fabricated path no pathspec matches, with module state confirmed restored
  afterward
- All six figures Task 3 measures (gated-surface count, ungated-surface count, ungated
  non-single-token over-length line count, ungated file count, gated non-exempt count,
  single-token carve-out count) re-measured under the corrected splitter and independent
  derivation: `100`, `137`, `345`, `94`, `0`, `16` -- identical to every standing value; no
  module constant edited
- Combined `test_lint_line_length_regression.py` + `test_aa4_suite_lint.py` command still passes
  at exactly `20 passed`; adding `test_aa4_suite_structural_map.py` passes at `29 passed`

## Task Commits

Each task was committed atomically:

1. **Task 1: GR-05 -- split the way ruff splits, and pin the divergence as absent** -
   `7132c13aa7` (fix)
2. **Task 2: GW-01 -- derive the two surfaces independently so the boundary claim can fail** -
   `facd97e512` (fix)
3. **Task 3: Re-measure the three pinned figures under the corrected gate** - no commit
   (verification/re-measurement-only; no module constant moved, matching the task's own
   "unchanged, say so explicitly" branch). Evidence captured below.

**Plan metadata:** commit pending (this SUMMARY + STATE/ROADMAP/REQUIREMENTS update)

## Files Created/Modified

- `tests/test_lint_line_length_regression.py` -- `_physical_lines`/`_RUFF_PHYSICAL_LINE_SPLIT`
  added and used at all six split sites (GR-05); `_DIVERGENT_LINE_TERMINATORS`/
  `_has_divergent_line_terminator` added and swept in
  `test_the_swept_surfaces_contain_no_tab_or_wide_character` (GR-05); `_ungated_tracked_python_
  surface` rewritten to an independent exclude-pathspec derivation with a floor guard (GW-01);
  `test_the_gate_surface_and_the_ruff_config_reach_agree`'s item 1 comment, docstring and a new
  synthetic control rewritten (GW-01); every prose mention of `str.splitlines` outside
  `_physical_lines`'s own docstring reworded to avoid the literal identifier (see key-decisions)

## Decisions Made

See `key-decisions` in frontmatter.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] Reworded every prose mention of `str.splitlines` outside `_physical_lines`'s
own docstring, because `grep -c` counts matching lines, not total occurrences**
- **Found during:** Task 1, immediately after adding the new terminology across the module
  docstring, `_over_length_line_numbers`'s docstring, the new `_DIVERGENT_LINE_TERMINATORS`
  comment block, `_has_divergent_line_terminator`'s docstring, one inline test comment and one
  assertion failure message
- **Issue:** The plan's acceptance criterion is `grep -c "splitlines" ... returns at most 1, and
  any remaining occurrence is inside _physical_lines's own explanatory docstring`. `grep -c`
  reports the count of matching *lines*, not the count of substring occurrences. The first draft
  of these edits named `str.splitlines()` in eight separate prose locations across the file (one
  inside `_physical_lines`'s own docstring, seven elsewhere), which would have measured `8`
  against a criterion of `1`
- **Fix:** Every mention outside `_physical_lines`'s docstring reworded to "Python's built-in
  per-line split" (or an equivalent paraphrase) instead of naming the method literally. No
  assertion, no measurement, and no docstring's factual content changed -- only the literal
  string used to describe the built-in method in prose the sweep does not otherwise touch
- **Files modified:** `tests/test_lint_line_length_regression.py`
- **Verification:** `grep -c "splitlines" tests/test_lint_line_length_regression.py` -> `1`,
  confirmed the sole remaining line is inside `_physical_lines`'s docstring
  (`grep -n "splitlines"` output captured below)
- **Committed in:** `7132c13aa7` (Task 1 commit)

---

**Total deviations:** 1 auto-fixed (Rule 1 -- a literal-string-counting acceptance criterion the
first-draft wording would have failed, caught and corrected before commit).
**Impact on plan:** No acceptance criterion, test name, or measured fact changed. The fix is
purely about which English words describe the built-in method in comments the sweep never reads
as code.

## Issues Encountered

None beyond the one deviation above.

## Task 1 Step A -- Pre-fix exposure measurement, observed verbatim

Driven from the repository root, `./.venv/Scripts/python.exe -c` with `sys.path.insert(0,
"tests")`, against the pre-fix module (before any Task 1 edit):

```
gated surface size: 100
ungated surface size: 137
GATED: total=0 files_with_divergence=0
UNGATED: total=0 files_with_divergence=0
raw length: 147
pre-fix _over_length_line_numbers: []
```

**The gated surface (`src/`+`tests/`) was clean: zero occurrences of any of the eight divergent
code points** (`chr(0x0B)`, `chr(0x0C)`, `chr(0x1C)`, `chr(0x1D)`, `chr(0x1E)`, `chr(0x85)`,
`chr(0x2028)`, `chr(0x2029)`) across all 100 files. The ungated surface (`scripts/`) was equally
clean across all 137 files. Per the plan's halt condition, a non-empty gated-surface count would
have stopped Tasks 2 and 3 and surfaced newly-visible LINT-02 debt for the developer; that
condition was not triggered, and Tasks 2 and 3 proceeded.

The driven 147-character form-feed line (`'x = "' + "a" * 70 + chr(0x0C) + "b" * 70 + '"'`) has
raw length `147` and the pre-fix `_over_length_line_numbers` returns `[]` on it -- matching
`12-REVIEW-GAPS.md`'s GR-05 measurement exactly, confirming the fail-open existed before any edit.

## Task 1 -- Post-fix drives, captured verbatim

```
form-feed len 147
post-fix result: [1]
has_divergent(0x0C string): True
has_divergent(ordinary): False
file contains any divergent char literally: False
```

`grep -c "splitlines" tests/test_lint_line_length_regression.py` -> `1` (the sole occurrence
inside `_physical_lines`'s own docstring, line 167: `Python's built-in \`str.splitlines\`
method`).
`grep -c "0x0C\|0x2028" tests/test_lint_line_length_regression.py` -> `7` (>= 2 required).
`./.venv/Scripts/python.exe -m pytest tests/test_lint_line_length_regression.py -q` -> `8 passed`
(unchanged count, matching the acceptance criterion exactly).
`./.venv/Scripts/python.exe -m ruff check --no-cache tests/test_lint_line_length_regression.py`
-> `All checks passed!`.

## Task 2 Step A -- Pathspec comparison, observed verbatim

Driven against the pre-fix `_ungated_tracked_python_surface` (subtraction-built) and the
plan's independent exclude pathspec, before any Task 2 edit:

```
exclude_derived len: 137
subtraction_derived len: 137
symmetric difference len: 0
symmetric difference: []
```

**Identical 137-entry sets, empty symmetric difference** -- the expectation the plan states, so
Step B's substitution proceeded. Had the two derivations differed, Task 2 would have halted and
reported the delta rather than proceeding.

## Task 2 -- Observed RED under a fabricated path, captured verbatim

In-process, module state mutated and restored inside a `try`/`finally`, monkeypatching
`_tracked_python_surface` to return the real surface plus one fabricated path
(`nowhere/fabricated_path_no_pathspec_matches.py`) that neither `_tracked_python_surface`'s own
pathspec nor `_ungated_tracked_python_surface`'s independent exclude pathspec can match:

```
OBSERVED RED: the gated and ungated surfaces no longer union to every tracked .py file -- the
boundary between what the config governs and what this gate sweeps is no longer total

restored ok, re-running module test function once more:
re-run passed with real module state restored
```

**Under the pre-fix subtraction construction (`ungated = all_tracked - gated`), this identical
fabrication could not have produced a failure**: injecting the fabricated path into `gated` via
the monkeypatch would have flowed straight into `all_tracked` (since `all_tracked` is itself
derived from `_git_ls_files("*.py")`, unaffected by the patch) and into the subtraction-derived
`ungated` only if `all_tracked` already contained it -- and since the fabricated path is
fictional and not tracked by git, `all_tracked` never contains it, so the subtraction-derived
`ungated` would not either, and `gated | ungated` would still equal `all_tracked` by the
subtraction identity, regardless of what fabricated members `gated` carries. The independent
exclude-pathspec derivation has no such algebraic escape hatch: it is a real re-run of `git
ls-files`, blind to what the monkeypatch injected into `gated`, so the union assertion is now
free to fail exactly as observed.

`grep -c "exclude" tests/test_lint_line_length_regression.py` -> `4` (>= 2 required; two are the
exclude pathspecs themselves, two are explanatory prose).
`grep -c "all_tracked - gated\|_git_ls_files(\"\*\.py\")) - _tracked_python_surface"
tests/test_lint_line_length_regression.py` -> `2`, both confirmed by line-number inspection to
sit inside explanatory comments describing the pre-fix defect (lines 770 and 784), not in any
executable code path -- `0` outside explanatory prose, matching the criterion.
Items 2 through 5 of `test_the_gate_surface_and_the_ruff_config_reach_agree` confirmed unchanged
apart from the new item-1 material and the inserted non-vacuity block between items 1 and 2, by
direct diff inspection: item 2 (the `scripts/`-locality check), item 3 (the file-count floor),
item 4 (the two `_PINNED_UNGATED_*` count assertions and their messages) and item 5 (the
multi-/single-token non-vacuity control) carry no textual change.
`./.venv/Scripts/python.exe -m pytest tests/test_lint_line_length_regression.py -q` -> `8 passed`.
`./.venv/Scripts/python.exe -m ruff check --no-cache tests/test_lint_line_length_regression.py`
-> `All checks passed!`.

## Task 3 -- Six-figure reconciliation (for `12-18`'s `12-LINT-MEASUREMENT.md` note)

Driven against the post-Task-2 module, over the live tree, all six figures the plan names:

| # | Figure | Standing value | Measured value | Moved? |
|---|--------|-----------------|-----------------|--------|
| 1 | `len(_tracked_python_surface())` | 100 | **100** | No |
| 2 | `len(_ungated_tracked_python_surface())` | 137 | **137** | No |
| 3 | Ungated non-single-token over-length line count | 345 | **345** | No |
| 4 | Ungated files carrying >=1 such line | 94 | **94** | No |
| 5 | Gated non-exempt over-length line count | 0 | **0** | No |
| 6 | Observed single-token carve-out set size | 16 | **16** | No |

**None of the six figures moved.** The corrected physical-line splitter (Task 1, GR-05) and the
independently-derived ungated surface (Task 2, GW-01) together reproduce every one of the
original measurements exactly -- this is what turns the original 345/94/137 measurement from
"right by luck" (measured with a splitter that could under-report, over a boundary that could
not fail) into "right for a reason" (measured with a splitter that agrees with ruff's own
terminator set, over a boundary independently derived and observed capable of failing). No
module constant was edited; the block comment above `_PINNED_UNGATED_FILE_FLOOR`/
`_PINNED_UNGATED_E501_LINE_COUNT`/`_PINNED_UNGATED_E501_FILE_COUNT` needed no dated
old-value/new-value line because there is no new value.

**Figure 5 (gated non-exempt count) was zero**, so Task 1 Step A's halt condition and Task 3's
own halt condition (a non-zero gated finding must be reported, not exempted or reflowed) were
both not triggered.

**`12-LINT-MEASUREMENT.md`'s fourth accepted residual is unchanged by this plan.** It was not
edited (per the plan's explicit constraint) and needs no correction -- plan `12-18` should add a
dated note stating the figures were re-verified under the corrected gate on 2026-09-06 and found
identical to the original measurement, not a note recording a new figure.

### Lint and consumer-gate verification

```
$ ./.venv/Scripts/python.exe -m ruff check --no-cache tests/test_lint_line_length_regression.py
All checks passed!

$ ./.venv/Scripts/python.exe -m pytest tests/test_lint_line_length_regression.py tests/test_aa4_suite_lint.py -q
....................                                                     [100%]
20 passed in 2.90s

$ ./.venv/Scripts/python.exe -m pytest tests/test_lint_line_length_regression.py tests/test_aa4_suite_lint.py tests/test_aa4_suite_structural_map.py -q
.............................                                            [100%]
29 passed in 6.53s
```

`20 passed` matches the acceptance criterion exactly (12 in `test_aa4_suite_lint.py` after plan
`12-16`, 8 here, unchanged by this plan). The three-file command passes with zero failures and
zero errors.

### Full-suite budget

**The full pytest suite was not run by this plan.** D12-09's five-run budget plus one stated
extension is spent -- run 6 of 6 measured **1291 passed / 0 failed / 0 errors in 425.71s** at
commit `ca043e7122` (plan `12-14`). That figure is cited as the standing full-suite evidence per
this plan's own binding constraint; every verification above is a targeted per-file pytest run.

### Worktree hygiene

`git diff --stat -- .planning/` -> no output (this plan edits no planning document before this
SUMMARY commit).
`git status --porcelain -- 'src/*.py' 'tests/*.py' | grep -c '^??'` -> `24` (unchanged Wave 2D
untracked baseline, before and after every task).
`git diff --stat 02841d4ad1..HEAD -- 'src/*.py' 'tests/*.py'` (the last commit before this plan
through the end of Task 2) shows exactly one file changed:
`tests/test_lint_line_length_regression.py`.

## Self-Check: PASSED

- FOUND: `tests/test_lint_line_length_regression.py`
- FOUND: `.planning/phases/12-lint-enforcement/12-17-SUMMARY.md`
- FOUND: commit `7132c13aa7` (Task 1)
- FOUND: commit `facd97e512` (Task 2)

## Next Phase Readiness

GR-05 and GW-01 are closed, confirmed against the live tree with an observed failing leg for
GW-01's boundary assertion, not merely asserted passing. The three CR-02 pinned figures survive
re-measurement unchanged under both fixes. Remaining open findings from `12-REVIEW-GAPS.md`
(GW-03 through GW-07, GI-01 through GI-06 not already addressed by `12-15`/`12-16`) are plan
`12-18`'s scope by written developer disposition, not this plan's -- `T-12H-37` through
`T-12H-40` in this plan's own threat register name them `accept` for exactly that reason. Plan
`12-18` should: (a) add the dated re-measurement note to `12-LINT-MEASUREMENT.md`'s fourth
accepted residual stating the figures were re-verified and found unchanged; (b) record the GI-03
note already captured in `12-16-SUMMARY.md`; (c) disposition GW-03, GW-05, GW-06, GW-07 and the
GI- findings in writing, per this plan's and `12-16`'s threat registers.

---
*Phase: 12-lint-enforcement*
*Completed: 2026-09-06*
