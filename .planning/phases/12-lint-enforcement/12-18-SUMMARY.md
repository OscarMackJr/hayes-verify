---
phase: 12-lint-enforcement
plan: 18
subsystem: governance-record
tags: [ruff, lint-enforcement, gap-closure, disposition-table, governance-record]

# Dependency graph
requires:
  - phase: 12-lint-enforcement
    provides: "12-15's GR-01/GR-02 closure, 12-16's GR-03/GR-04/GW-02 closure, and 12-17's
      GR-05/GW-01 closure plus its six-figure reconciliation (137/345/94/100/0/16, none moved) --
      this plan writes the written half those three plans left open"
provides:
  - "12-LINT-MEASUREMENT.md § Gap closure round two (plans 12-15..12-18) -- an eighteen-row
    disposition table for every 12-REVIEW-GAPS.md finding: 7 closed in code (GR-01..GR-05,
    GW-01, GW-02), each naming a test_ identifier confirmed present in the tree; 10 accept with a
    stated reason (GW-03..GW-07, GI-01, GI-02, GI-04, GI-05, GI-06); 1 corrected (GI-03)"
  - "A dated re-measurement note beside (never over) the CR-02 figures and the fourth accepted
    residual, stating the 137/345/94 pins did not move under plan 12-17's corrected splitter and
    independently-derived boundary"
  - "An append-only Amendment section on 12-14-SUMMARY.md recording that a second gap-closure
    wave was required"
  - "12-LINT-MEASUREMENT.md's '### What this wave deliberately did not do', naming three
    non-actions (REQUIREMENTS.md left unedited, no full-suite run, eleven findings left open by
    written disposition)"
  - "ROADMAP.md's Wave 18 box ticked and the Phase 12 checklist entry updated with the execution
    date and outcome, honesty clause preserved verbatim, Phase 12 checkbox left unticked"
affects: []

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "A governance record's own disposition table is itself subject to CLAUDE.md's naming rule,
      applied a second time in the same phase: every 'closed' row must name a test_ identifier
      confirmed present in the tree by a scoped grep -n before being written, not merely asserted"
    - "A dated re-measurement note placed beside a figure recorded under a prior developer ruling,
      never rewriting the figure in place -- preserves what the ruling was given against"

key-files:
  created: []
  modified:
    - .planning/phases/12-lint-enforcement/12-LINT-MEASUREMENT.md
    - .planning/phases/12-lint-enforcement/12-14-SUMMARY.md
    - .planning/ROADMAP.md

key-decisions:
  - "GR-04's row was written naming test_the_only_ruff_suppression_is_the_documented_one
    explicitly, not 'the same test' as a first draft read -- the acceptance criterion requires
    every closed row's third column to contain a literal test_ identifier, and an implicit
    cross-reference to the row above does not satisfy a per-row programmatic check"
  - "GW-06's row required a fresh read-only measurement before it could be written (per its own
    interfaces text): git ls-files -- '*.py' | grep -c '^\"' -> 0 and the same command piped
    through a non-ASCII-byte grep -> 0, confirming no tracked .py path in this repository requires
    C-style quoting today; both commands and their zero results are recorded in the row itself"
  - "GI-03 dispositioned 'corrected', not 'closed' -- the module comment beside _NOQA_DIRECTIVE
    was read post-12-16 and found to name the real mechanism (self-inclusion in the derived lint
    surface) rather than citing the non-existent 'self-scan assertion', so nothing needed
    creating, per this plan's own interfaces text"

requirements-completed: [LINT-01, LINT-02, LINT-03]

# Metrics
duration: ~35min
completed: 2026-09-06
---

# Phase 12 Plan 18: The written record for gap-closure round two Summary

**`12-LINT-MEASUREMENT.md` now carries an eighteen-row disposition table for every
`12-REVIEW-GAPS.md` finding -- seven closed in code by plans `12-15`/`12-16`/`12-17`, each row's
check confirmed present in the tree by a scoped `grep -n` before being named, and eleven
dispositioned in writing (ten `accept`, one `corrected`); a dated re-measurement note sits beside
the CR-02 figures stating the 137/345/94 pins did not move; `12-14-SUMMARY.md` carries an
append-only amendment naming the second wave; and `ROADMAP.md`'s four gap-closure boxes are ticked
with the Phase 12 checkbox itself left untouched.**

## Performance

- **Duration:** ~35 min (first Read call to final verification)
- **Started:** 2026-09-06T23:40:00Z (approx)
- **Completed:** 2026-09-06T00:15:00Z (approx, next-day UTC rollover)
- **Tasks:** 3 completed
- **Files modified:** 3 (`12-LINT-MEASUREMENT.md`, `12-14-SUMMARY.md`, `ROADMAP.md`)

## Accomplishments

- **Task 1.** Added `## Section: Gap closure round two (plans 12-15..12-18)` to
  `12-LINT-MEASUREMENT.md`, placed after `## Section: Gap closure (plans 12-11..12-14)` and before
  `## Section: Final measurement`. Opens by naming the five new blocker-class fail-opens the first
  wave's own closures left standing, and states plainly that this is the second consecutive round
  in which a named check did not enforce what its docstring claimed. The table carries all
  eighteen `12-REVIEW-GAPS.md` finding ids (`GR-01`..`GR-05`, `GW-01`..`GW-07`, `GI-01`..`GI-06`),
  closed with a **stated bounds** paragraph and a **gap-closure evidence** list citing each
  closed finding's observed failing leg by SUMMARY section.
- **Task 2.** Added a dated re-measurement note in both places the CR-02 figures appear (§ CR-02
  itself and § Accepted residuals' fourth residual), stating the 137/345/94 pins did not move
  under plan `12-17`'s corrected physical-line splitter and independently-derived ungated surface,
  and explaining why that matters (right for a reason, not by luck) without touching the
  2026-09-06 ruling's verbatim blockquote. Appended `## Amendment -- a second gap-closure wave was
  required (2026-09-06)` to `12-14-SUMMARY.md`, insertions only.
- **Task 3.** Ticked `12-18-PLAN.md`'s Wave 18 box in `ROADMAP.md` (the other three gap-closure
  boxes, waves 15-17, were already ticked by their own plans' state-update steps). Replaced the
  Phase 12 checklist's "not yet executed" clause with the execution date and a one-clause
  statement of what the wave closed, leaving the `345`/`137`/"`ruff check .` still fails" honesty
  clause and the Phase 12 checkbox itself untouched. Added `### What this wave deliberately did
  not do` to `12-LINT-MEASUREMENT.md`, naming the three non-actions (REQUIREMENTS.md left
  unedited, no full-suite run, eleven findings left open by written disposition).

## Task Commits

Each task was committed atomically, staging only the files it edited by explicit path:

1. **Task 1: The eighteen-row disposition table and the gap-closure evidence** -- `f87214915d`
   (docs)
2. **Task 2: The dated re-measurement note, and the append-only SUMMARY amendment** --
   `16d383770f` (docs)
3. **Task 3: The ROADMAP entry, and what this wave deliberately did not do** -- `396c0585c7`
   (docs)

**Plan metadata:** this SUMMARY plus STATE.md/ROADMAP.md/REQUIREMENTS.md state-update commit
(final commit, below).

## Files Created/Modified

- `.planning/phases/12-lint-enforcement/12-LINT-MEASUREMENT.md` -- `## Section: Gap closure round
  two (plans 12-15..12-18)` added (eighteen-row table, stated bounds, gap-closure evidence); two
  dated re-measurement notes added beside the CR-02 figures; `### What this wave deliberately did
  not do` added. The pre-existing `## Section: Gap closure (plans 12-11..12-14)` and its
  nineteen-row table are byte-for-byte unchanged (confirmed by `git diff` showing zero removed
  lines across all three of this plan's edits to the file).
- `.planning/phases/12-lint-enforcement/12-14-SUMMARY.md` -- append-only `## Amendment -- a second
  gap-closure wave was required (2026-09-06)` section (29 insertions, 0 deletions).
- `.planning/ROADMAP.md` -- Wave 18 checkbox ticked; Phase 12 checklist's "not yet executed"
  clause replaced with the execution date and outcome clause.

## Decisions Made

See `key-decisions` in frontmatter.

## Deviations from Plan

None (Rules 1-4) -- plan executed exactly as written. One self-correction was caught and fixed
before commit, not after: the first draft of GR-04's row read "the same test's `Counter`
equality...", an implicit cross-reference to the row above rather than a literal `test_`
identifier in GR-04's own third column. `grep -E "^\| (GR-0[1-5]|GW-0[1-7]) \| closed \|"
.planning/phases/12-lint-enforcement/12-LINT-MEASUREMENT.md | grep -c "test_"` returned `6` against
the first draft (one closed row missing its own literal identifier) and `7` after naming
`test_the_only_ruff_suppression_is_the_documented_one` explicitly in that row -- caught by running
the plan's own acceptance-criteria grep before considering Task 1 done, not discovered afterward.

## Issues Encountered

None.

## Verbatim Captures

### Task 1 -- row count and closed-row check names, confirmed present

```
grep -c "^| GR-0[1-5] \|^| GW-0[1-7] \|^| GI-0[1-6] " 12-LINT-MEASUREMENT.md  -> 18
grep -E "^\| (GR-0[1-5]|GW-0[1-7]) \| closed \|" 12-LINT-MEASUREMENT.md | grep -c "test_"  -> 7
grep -c "19 findings, all dispositioned" 12-LINT-MEASUREMENT.md  -> 1 (first wave's table intact)
grep -c "five new" 12-LINT-MEASUREMENT.md  -> 1
```

Every `test_` identifier named in a `closed` row, confirmed present by a scoped `grep -n` before
being written into the table:

| Finding | Identifier | Confirmed in |
|---|---|---|
| GR-01 | `test_no_competing_ruff_configuration_file_exists`, `_competing_ruff_config_hits` | `tests/test_aa4_suite_lint.py:443,431` |
| GR-02 | `test_ruff_configuration_selects_e501`, `_selects_e501` | `tests/test_aa4_suite_lint.py:349,311` |
| GR-03 | `test_the_only_ruff_suppression_is_the_documented_one`, `_NOQA_DIRECTIVE` | `tests/test_aa4_suite_lint.py:790,497` |
| GR-04 | `test_the_only_ruff_suppression_is_the_documented_one`, `_DOCUMENTED_RUFF_SUPPRESSION_COUNTS` | `tests/test_aa4_suite_lint.py:790,719` |
| GR-05 | `test_no_tracked_python_file_carries_an_over_length_line`, `test_the_swept_surfaces_contain_no_tab_or_wide_character`, `_physical_lines` | `tests/test_lint_line_length_regression.py:555,953,164` |
| GW-01 | `test_the_gate_surface_and_the_ruff_config_reach_agree`, `_ungated_tracked_python_surface` | `tests/test_lint_line_length_regression.py:744,198` |
| GW-02 | `test_an_untokenizable_surface_file_is_a_loud_failure`, `_noqa_codes_or_loud_failure` | `tests/test_aa4_suite_lint.py:915,580` |

GI-03 confirmed by direct read (not a `closed` row -- `corrected`): the comment beside
`_NOQA_DIRECTIVE` (`tests/test_aa4_suite_lint.py:490-496`) now reads "this module is itself a
member of the derived lint surface (`_lint_surface_paths`), so a self-match would appear in
`found` and break `test_the_only_ruff_suppression_is_the_documented_one`'s equality assertion
below (GI-03: naming the derived-surface mechanism, not a self-scan assertion that does not
exist)" -- the non-existent "self-scan assertion" clause is gone, replaced by naming the real
mechanism, exactly as plan `12-16` Task 1 Step D recorded.

### GW-06's row measurement, read-only, before the row was written

```
$ git ls-files -- '*.py' | grep -c '^"'
0
$ git ls-files -- '*.py' | LC_ALL=C grep -P '[^\x00-\x7F]' | wc -l
0
```

No tracked `.py` path in this repository requires C-style quoting today -- both commands and
their zero results are recorded verbatim in GW-06's row.

### Task 2 -- before/after `Disposition in writing (Recommended)` count

```
Before this plan's edits: 1
After this plan's edits:  1
```

Unchanged, as required -- Task 2 adds notes beside the ruling, never touches the verbatim
blockquote or the sentence stating it is the entire ruling as given.

```
grep -c "Re-measured 2026-09-06" 12-LINT-MEASUREMENT.md  -> 2
grep -c "^## Amendment" 12-14-SUMMARY.md  -> 1
git diff --stat <pre-task2> <post-task2> -- 12-14-SUMMARY.md  -> 1 file changed, 29 insertions(+)
```

The `345`, `94` and `137` figures remain present in § CR-02's original sentences, unchanged by
this plan -- confirmed by reading the diff: every insertion in `12-LINT-MEASUREMENT.md` across
all three tasks is a pure addition (`git diff` shows zero `^-[^-]` lines in any of the three
task commits).

### Task 3 -- ROADMAP checks, re-read after writing

```
grep -c "^- \[x\] 12-1[5-8]-PLAN.md" ROADMAP.md   -> 4
grep -c "not yet executed" ROADMAP.md             -> 0
grep -c "still fails" ROADMAP.md                  -> 1
git diff --quiet -- .planning/REQUIREMENTS.md     -> exit 0 (no requirement status changed)
```

Phase 12 checklist's top-level checkbox, quoted verbatim, confirmed still unticked after this
plan's edits:

```
- [ ] **Phase 12: Lint Enforcement** - `ruff` actually enforces the declared 100-column line
  length, and the surfaced lines are fixed within scope (...)
```

`12-LINT-MEASUREMENT.md`'s three named non-actions, confirmed present:

```
grep -c "REQUIREMENTS.md" 12-LINT-MEASUREMENT.md    -> 2
grep -c "ca043e7122" 12-LINT-MEASUREMENT.md         -> 1
grep -c "Eleven findings remain open by written disposition" 12-LINT-MEASUREMENT.md  -> 1
```

### Worktree hygiene, confirmed at every task boundary

```
git status --porcelain -- 'src/*.py' 'tests/*.py' 'scripts/*.py' pyproject.toml
```

shows only the pre-existing Wave 2D baseline (one pre-existing modified `scripts/` file, ~90
pre-existing untracked paths) at every task boundary -- no new `M` entry, no `.py` file, no
`pyproject.toml`, and no `scripts/` file was touched by this plan. No `git clean`, `git reset`,
`git stash`, or `git checkout --` was run. Every commit staged files by explicit path; `git add
-A`/`git add .` was never used.

## Self-Check: PASSED

- FOUND: `.planning/phases/12-lint-enforcement/12-LINT-MEASUREMENT.md`
- FOUND: `.planning/phases/12-lint-enforcement/12-14-SUMMARY.md`
- FOUND: `.planning/ROADMAP.md`
- FOUND: `.planning/phases/12-lint-enforcement/12-18-SUMMARY.md`
- FOUND commit `f87214915d` (Task 1)
- FOUND commit `16d383770f` (Task 2)
- FOUND commit `396c0585c7` (Task 3)

## Next Phase Readiness

Every one of `12-REVIEW-GAPS.md`'s eighteen findings is now either closed by a named,
confirmed-to-exist check (GR-01..GR-05, GW-01, GW-02), corrected as prose (GI-03), or accepted
with a stated reason (GW-03..GW-07, GI-01, GI-02, GI-04, GI-05, GI-06). `12-LINT-MEASUREMENT.md`
records that this phase's own remediation carried five further blocker-class fail-opens and where
each is now closed; carries a dated re-measurement note beside (never over) the CR-02 figures the
corrected splitter re-verified as unmoved; and names the three things this wave deliberately did
not do. `ROADMAP.md`'s four gap-plan boxes are ticked, its `ruff check .` honesty clause survives
verbatim, and neither the Phase 12 checkbox nor any requirement status was changed by this plan --
**re-verification decides Phase 12's completion, not this plan.** The eleven findings dispositioned
`accept` (ten) or `corrected` (one) in this wave are referred to Phase 14's tech-debt triage, as
named in each of their own rows.

---
*Phase: 12-lint-enforcement*
*Completed: 2026-09-06*
