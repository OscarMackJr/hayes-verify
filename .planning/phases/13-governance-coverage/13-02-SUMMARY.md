---
phase: 13-governance-coverage
plan: 02
subsystem: testing
tags: [ast-gate, citation-resolver, three-way-classifier, phase-7, governance-coverage, fail-closed]

# Dependency graph
requires:
  - phase: 13-01
    provides: >-
      `.planning/phases/07-stream-evidence-readers/07-SECURITY.md`, the threat register this
      plan's resolver and classifier gate against -- 91 row occurrences condensed into 53
      distinct T-7-NN rows, three Findings (T-7-52 unclassifiable, T-7-10 ID reuse, T-7-21
      disposition escalation), and the frontmatter's `unresolved_citations: 0` claim
provides:
  - "`tests/test_governance_coverage_phase_seven_security.py` -- the AST citation resolver (D13-02) and the three-way enforcement-kind classifier (D13-04) over `07-SECURITY.md`, four tests, all green"
  - "A fresh, row-level enforcement-kind census (test:47, command:3, accept:2, unclassified:1 = 53 rows) plan 13-03 can re-derive rather than quote"
  - "Confirmation that `T-7-52` is the phase's only unclassified row, matching 13-RESEARCH.md's predicted single-row gap exactly"
affects: [13-03]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "AST-over-source-text resolution (never a nested pytest invocation), copied in shape from plan 10-08/10-10's analog"
    - "Bounded-subsection + keyword-gated derivation for a governance record's own declared exceptions (reused for both the unresolved-citation pin and the unclassifiable-row pin)"
    - "Command-backtick-span exclusion: a citation lexically inside a `git`/`pytest`/interpreter-prefixed backtick string is never resolved as a test-name citation, even when it embeds a `path::test_name` argument"

key-files:
  created:
    - tests/test_governance_coverage_phase_seven_security.py
  modified: []

key-decisions:
  - "`_cell_citations`'s file-binding only opens a new citation context on a full `path::name` pairing (file match immediately followed by `::`), never on a bare file mention with no `::name` following it -- a bare mention (07-SECURITY.md's own form-3 whole-file gate references) must not hijack a later `::name` continuation belonging to the citation context opened earlier in the same cell"
  - "`_declared_unresolvable` and `_findings_declared_unclassifiable_row_ids` share one derivation shape: bound to `### Finding N` subsections, then keyword-gated (`unresolv` / `unclassif`) within each subsection -- a Finding that merely mentions a real test's name as supporting evidence (Finding 3, explaining T-7-21's disposition escalation) contributes no declared-unresolved name, and a Finding about a different concern (Finding 2's ID reuse) contributes no declared-unclassifiable ID, even though both name a T-7-NN identifier of their own"
  - "The enforcement-kind census counts register *rows* (53, Shape A's condensed one-row-per-distinct-ID structure), not row *occurrences* (91) -- the unit 13-RESEARCH.md's own 80/8/2/1 split measured. `T-7-13` classifies `command` at the row level because its only `test_*`-shaped substrings sit inside multi-file pytest-invocation backtick spans (D13-04's explicit command-citation exclusion), which is new, more precise behavior this plan's classifier adds beyond plan 13-01's simpler citation-existence-only resolution -- not a discrepancy to reconcile"

requirements-completed: [GOV-01]

# Metrics
duration: ~55min
completed: 2026-09-07
---

# Phase 13 Plan 02: Phase 7 Security Gate (Resolver + Three-Way Classifier) Summary

**Built the AST citation resolver and the three-way enforcement-kind classifier D13-02/D13-04
require over `07-SECURITY.md`, proving all 91 register citations resolve or are declared
Findings, and pinning `T-7-52` as the phase's one and only classifier-coverage gap.**

## Performance

- **Duration:** ~55 min
- **Completed:** 2026-09-07
- **Tasks:** 2 (both landed in a single commit, since Task 2 extends the same file Task 1
  created and the plan's own acceptance criteria treat the file as one artifact)
- **Files modified:** 1 (new file only)

## Accomplishments

- Built `_test_module_stems`, `_collected_test_function_names`, `_register_rows`,
  `_header_cells`/`_column_index`, and `_mitigation_cell` -- the register/header parsing layer,
  each asserting non-emptiness before use.
- Built `_cell_citations`, the per-cell, file-binding-aware, command-span-aware citation
  extractor -- the one place the plan `10-08` analog's simpler extractor is extended rather than
  pasted, to handle Phase 7's bare `::name` continuations and embedded multi-file `pytest`
  command citations.
- Built `test_every_phase_seven_security_test_citation_resolves`: extracts every citation from
  all 53 register rows, resolves against 830 real collected `test_*` functions across 73 files,
  and asserts the unresolved set equals `07-SECURITY.md`'s own declared Findings by `==` in both
  directions, plus a sharper per-file leg (a citation must resolve in the specific file it names,
  not merely somewhere in the tree). **Result: zero unresolved citations, matching the register's
  own `unresolved_citations: 0` frontmatter claim exactly.**
- Built `test_the_phase_seven_citation_resolver_can_actually_fire`, six non-vacuity legs: invented
  prefixed name, real name, invented unprefixed name, stem-versus-function discrimination, the
  Findings-pin mismatch direction, and the bare `::name` continuation-binding form.
- Built `_row_enforcement_kind`, `_enforcement_kind_census`, `_unclassified_row_ids`, and
  `_findings_declared_unclassifiable_row_ids` -- D13-04's three-way classifier (test / command /
  accept, fail-closed to unclassified), with the `accept` precedence checked first by strict
  disposition-cell equality.
- Built `test_every_phase_seven_register_row_is_one_of_the_three_enforcement_kinds`, pinning the
  classifier's unclassified-row-ID set equal to `07-SECURITY.md`'s own declared-unclassifiable set
  (derived from Finding subsections carrying the keyword "unclassif", never hand-listed) by `==`
  in both directions.
- Built `test_the_enforcement_kind_classifier_fires_on_each_kind_and_on_none_of_them`, six
  non-vacuity legs: one synthetic row of each of the three recognised kinds, the `T-7-52` shape
  (checkpoint task type + `autonomous: false`, none of the three) classifying `unclassified`, the
  `accept`-precedence-holds-even-with-a-resolvable-name leg, and the real census's non-vacuity.
- **Measured census** (probe run verbatim below):
  ```
  {'test': 47, 'command': 3, 'accept': 2, 'unclassified': 1} 53
  ```
- **Measured unclassified row IDs** (probe run verbatim below):
  ```
  ['T-7-52']
  ```
  Matches `13-RESEARCH.md`'s prediction of exactly one such row exactly -- no discrepancy to
  record.

## Task Commits

Both tasks landed in a single commit, since Task 2 extends the same file Task 1 creates and the
plan's own acceptance criteria treat the gate file as one artifact:

1. **Task 1 + Task 2: AST resolver and three-way classifier over `07-SECURITY.md`** -
   `5cf37c03b0` (test)

## Files Created/Modified

- `tests/test_governance_coverage_phase_seven_security.py` - 538 lines. The citation resolver
  (Task 1: `_test_module_stems`, `_collected_test_function_names`, `_all_collected_test_
  function_names`, `_register_rows`, `_header_cells`/`_column_index`, `_mitigation_cell`,
  `_cell_citations`, `_section_text`, `_bare_cited_test_names`, `_finding_subsections`,
  `_declared_unresolvable`, plus the two Task 1 tests) and the three-way classifier (Task 2:
  `_row_enforcement_kind`, `_enforcement_kind_census`, `_unclassified_row_ids`,
  `_findings_declared_unclassifiable_row_ids`, plus the two Task 2 tests).

## Decisions Made

- **File-binding only opens on a full `path::name` pairing.** Discovered mid-implementation (see
  Deviations): a bare file mention with no `::name` immediately following must not redirect a
  later `::name` continuation away from the citation context a real `path::name` pairing opened
  earlier in the same cell. This is the "sharper leg" acceptance criterion's whole point --
  without this fix, two genuine citations (`T-7-14`'s and `T-7-12`'s condensed multi-plan cells)
  would have resolved somewhere in the tree but bound to the wrong file.
- **Both Findings-derivation helpers share one bounded-subsection-plus-keyword shape.** Scanning
  the entire `## Findings` section for any `test_*` mention (the first attempt) over-collected --
  Finding 3 mentions a real, resolving test name (`test_the_adapter_does_not_assert_internal_
  consistency`) purely as supporting evidence for T-7-21's disposition escalation, not as a
  declared unresolved citation. Both `_declared_unresolvable` and `_findings_declared_
  unclassifiable_row_ids` now bound to each `### Finding N` subsection and require a keyword
  (`unresolv` / `unclassif` respectively) inside that specific subsection before harvesting
  anything from it -- a Finding about a different concern contributes nothing, even when it names
  a `T-7-NN` identifier or a real test's name of its own.
- **Census counts rows, not occurrences.** `07-SECURITY.md` is Shape A (condensed, one row per
  distinct `T-7-NN` ID); the census and classifier therefore operate at the 53-row level, not
  13-RESEARCH.md's 91-occurrence level. `T-7-13` classifying `command` (not `test`) at the row
  level is correct and expected: its only `test_*`-shaped substrings are embedded inside
  multi-file `pytest`-invocation backtick spans, which D13-04's action explicitly requires be
  classified as command citations, never test-name citations -- a distinction plan 13-01's simpler
  citation-existence resolver had no need to draw.
- **`_row_enforcement_kind` re-reads the real document's header and Findings text per call**
  (via cached accessors), rather than threading them as extra parameters, to match the plan's
  literal three-argument signature while still deriving column positions from the document.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] `_declared_unresolvable` over-collected a real test name from Finding 3's
supporting prose**
- **Found during:** Task 1, first test run
- **Issue:** The initial implementation scanned the entire `## Findings` section for any
  `test_[a-z0-9_]+` mention. Finding 3's prose explains T-7-21's `accept`-to-`mitigate`
  escalation by naming the real, resolving test `test_the_adapter_does_not_assert_internal_
  consistency` as evidence -- not as a declared-unresolved citation. The gate went red because
  this name was reported as "declared but resolving" (a false mismatch).
- **Fix:** Bounded the derivation to `### Finding N` subsections and gated on the keyword
  `unresolv` appearing within that specific subsection (mirroring the `unclassif`-keyword pattern
  already needed for Task 2's classifier). Confirmed via `grep`/direct check that no such keyword
  appears anywhere in the real `## Findings` section, so `_declared_unresolvable` on the real
  document now correctly returns an empty set, matching `unresolved_citations: 0`.
- **Files modified:** `tests/test_governance_coverage_phase_seven_security.py`
- **Commit:** `5cf37c03b0`

**2. [Rule 1 - Bug] `_cell_citations`'s file-binding hijacked by an intervening bare file mention**
- **Found during:** Task 1, the sharper per-file resolution leg
- **Issue:** The initial implementation updated `current_file` on *any* `tests/*.py` mention,
  including a bare mention with no `::name` immediately following (form 3, a whole-file gate
  reference in prose). Two real rows (`T-7-14`'s 07-07 cell: three `::name` continuations bound
  to `test_stream_adapters_purity.py`, then a bare mention of `test_aa4_launcher_purity.py`, then
  a fourth `::name` continuation genuinely belonging to the first file; `T-7-12`'s 07-10 cell:
  the same shape against `test_stream_phase_governance.py` and a bare mention of `test_d8_
  closure_interpreter_binding.py`) had their final continuation incorrectly bound to the
  intervening bare-mentioned file, which does not contain that function.
- **Fix:** `current_file` now only updates when a file match is immediately followed by `::`
  (a genuine `path::name` pairing opens a new citation context); a bare file mention leaves the
  previously-opened context's binding untouched. Re-ran the sharper per-file leg: zero
  wrong-file offenders.
- **Files modified:** `tests/test_governance_coverage_phase_seven_security.py`
- **Commit:** `5cf37c03b0`

## Issues Encountered

None beyond the two self-caught, auto-fixed issues above -- both found and corrected before the
commit landed, via the plan's own acceptance-criteria test runs.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- The gate file exists, is green (4 tests), widens nothing (`git diff --quiet` confirmed against
  `tests/test_portfolio_envelope_boundary_agreement.py`, `tests/test_portfolio_certification_
  record.py`, `tests/test_d8_closure_checkpoint_d4_15.py`, `tests/test_d8_closure_checkpoint_
  d5_13.py`, `tests/test_aa4_suite_offline.py`, `tests/test_aa4_suite_lint.py`, `tests/test_lint_
  line_length_regression.py`, and `pyproject.toml`), and is confirmed outside the AA4
  import-closure surface (`_derive_aa4_suite_surface()` probe printed `False`).
- E501-clean (`ruff check --select E501 --no-cache` on the new file: `All checks passed!`), zero
  `noqa` occurrences, zero bare-`python` invocations, zero `.py:<digits>` line-number citations,
  zero `collect-only`/`subprocess`/`pytest.main` occurrences (T-13-12's own enforcing check).
- Plan `13-03` can cite this plan's measured census (`{test: 47, command: 3, accept: 2,
  unclassified: 1}` over 53 rows) and the confirmed single unclassified row (`T-7-52`) as
  admissible, re-derivable evidence for GOV-01's written verification record, rather than quoting
  plan `13-01`'s own (occurrence-level) figures.
- No blockers. Worktree baseline unchanged in shape (7 modified tracked, now 251 untracked --
  the +1 over the prior 250 is this plan's own new, as-yet-uncommitted-to-history-before-this-
  commit test file, now committed).

---
*Phase: 13-governance-coverage*
*Completed: 2026-09-07*

## Self-Check: PASSED

- FOUND: `tests/test_governance_coverage_phase_seven_security.py`
- FOUND: commit `5cf37c03b0` in `git log --oneline --all`
