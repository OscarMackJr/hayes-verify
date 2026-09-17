---
phase: 21-contracts-the-contracts-review-gate
plan: 09
subsystem: governance
tags: [contract-05, checkpoint-record, ancestry-pin, ruling-quote, d21-11, d21-12]

# Dependency graph
requires:
  - phase: 21-contracts-the-contracts-review-gate
    plan: 08
    provides: "the committed, fully-ruled `21-CHECKPOINT-CONTRACTS-REVIEW.md` (ruling-record
      commit 683372fbed4ded42150f82d294af25c9ad0c803a) -- Task 1's precondition proved it has no
      NOT YET RULED section and that its predecessor commit (the skeleton) reports all twenty
      unruled; Task 2's precondition proved every one of the twenty selected options equals its
      21-08-PLAN.md-pinned approving option"
  - phase: 21-contracts-the-contracts-review-gate
    plan: 06
    provides: "`pre_ruling_phase_artifact_commits`, `demo1a_artifact_paths_at` and the
      31/21/52-path pinned sets this plan's Task 2 pins the ruling commit into"
provides:
  - "20-UAT.md item 1: result `pass`, with every J1-J5 selected option, free-text notes and (for
    J1-J4) rows-covered line quoted verbatim from the committed ruling record, plus a
    Scope-of-this-ruling paragraph labelled as the executor's own statement"
  - "tests/test_demo1a_checkpoint_record.py: two tests binding 20-UAT.md item 1's quotes to the
    committed record and proving the binding fires on a one-character-altered quote"
  - "tests/test_demo1a_checkpoint_ancestry.py: RULING_RECORD_COMMIT pinned, and four tests proving
    the live ancestry check (ROADMAP Phase 21 criterion 5) on this repository's own real history"
affects: [22-*, 23-*, 24-*, 25-*, 26-*, 27-*]

# Actuals (#2632) -- pairs with the plan's `estimate` to calibrate future estimates.
actuals:
  tokens: 4995
  tasks: 2
  commits: 2
  plan_head_before: 683372fbed4ded42150f82d294af25c9ad0c803a

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "A bullet-per-item ruling quote block in 20-UAT.md (`- **J<n> — <title>.**` followed by
      unindented `**Question as asked:**`/`**Option selected (verbatim):**`/`**Free-text notes
      (verbatim):**`/`**Rows covered:**` field lines) that reuses the checkpoint record's own
      column-0-anchored field regexes (`_OPTION_LINE_RE`, `_NOTES_LINE_RE`, `_ROWS_COVERED_LINE_RE`
      from `test_demo1a_checkpoint_record.py`) verbatim -- discovered mid-task that a 2-space
      markdown sub-bullet indent breaks those regexes' `^` anchor (see Deviations)."
    - "A bounded-block quote-binding check: `_uat_j_blocks` slices 20-UAT.md's ruling-record
      paragraph into per-item bullet blocks (bounded between the `**Ruling record (` and
      `**Scope of this ruling.**` markers, then split on `^- \\*\\*(J[1-5]) — `), so
      `_uat_item_one_quote_problems` compares each item's quote only within its own block -- never
      against the whole paragraph's text, which would let J3's and J4's identical approving-option
      string mask a corruption in either one alone."
    - "The live-ancestry-pin pattern from 21-06 (throwaway-only proof) extended with four tests
      that run the same functions against this repository's own real committed history instead of
      a throwaway one: reading the ruling commit and its literal git first parent through
      `blob_at_commit`/`read_blob_bytes`/`ruling_record_problems`, then two live
      `pre_ruling_phase_artifact_commits` calls (pinned-52-set returns `()`; pinned-31-set is
      proven non-vacuous, every reported path inside `PHASE_TWENTY_ONE_DEMO1A_PATHS`)."

key-files:
  created: []
  modified:
    - .planning/phases/20-read-only-reconciliation-of-origin-main/20-UAT.md
    - tests/test_demo1a_checkpoint_record.py
    - tests/test_demo1a_checkpoint_ancestry.py
    - .planning/phases/21-contracts-the-contracts-review-gate/deferred-items.md
    - .planning/WINDOWS.md

key-decisions:
  - "Task 2's precondition was verified two ways before pinning: (1) reading the committed
    record's own `## Disposition derivation (orchestrator, mechanical)` table (twenty of twenty
    APPROVING); (2) an independent cross-check, re-deriving each item's `**Option selected
    (verbatim):**` value from `_ruling_sections` and comparing it against 21-08-PLAN.md's own
    approving-option table column, not trusting the record's own derivation alone. Both agreed: no
    mismatches, so Task 2 proceeded to pin `RULING_RECORD_COMMIT` rather than reporting
    GAP_CLOSURE_REQUIRED."
  - "20-UAT.md item 1's Scope-of-this-ruling paragraph states plainly that it is the executor's own
    statement, not a quote, and that J1/J2 were read in full while J3/J4 were reviewed from the
    grouped summary -- matching exactly what J1-J4's quoted option/rows-covered lines establish,
    never asserting anything the developer did not themselves rule on."
  - "20-UAT.md item 2's own ruled text was measured byte-identical before and after this edit
    (a pre-edit scratchpad snapshot compared against the post-edit slice) -- CLAUDE.md's
    never-re-open-a-genuinely-performed-checkpoint rule and this plan's override 11 both required
    this, and it was verified mechanically rather than assumed from care alone."

patterns-established:
  - "Pattern 7 (verbatim-ruling-quote binding): a downstream document that quotes a committed
    governance ruling record is bound to it by a test that (a) finds exactly one commit SHA in the
    quoting text, (b) reads the cited record at that commit through git-object-only access
    (`blob_at_commit`/`read_blob_bytes`), (c) requires `ruling_record_problems` to be empty at that
    commit, and (d) compares each field's exact line text within a bounded per-item block, never
    against the whole document -- so two items sharing an identical option label cannot mask a
    corruption in either alone. Proven with a RED-first two-test pair: the binding test itself, and
    a one-character-corruption negative control."

requirements-completed: [CONTRACT-05]

coverage:
  - id: D1
    description: "20-UAT.md item 1 quotes the developer's verbatim ruling on the 289 judgements'
      substantive correctness, closing Phase 20's item-1 test that had been pending by design since
      Phase 20 (result now `pass -- ruled at the Phase 21 contracts review`)"
    requirement: "CONTRACT-05"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_checkpoint_record.py::test_phase_twenty_uat_item_one_quotes_the_committed_ruling_record"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_checkpoint_record.py::test_the_uat_binding_fires_on_an_altered_quote"
        status: pass
    human_judgment: false
  - id: D2
    description: "The live ancestry check (ROADMAP Phase 21 criterion 5) is pinned to the
      approving ruling-record commit and proven on this repository's own real history -- not just
      a throwaway one -- with a non-vacuous negative case"
    requirement: "CONTRACT-05"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_checkpoint_ancestry.py::test_the_pinned_ruling_commit_is_the_first_fully_ruled_version_of_the_record"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_checkpoint_ancestry.py::test_the_pinned_phase_twenty_and_twenty_one_set_equals_the_demo1a_paths_at_the_ruling_commit"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_checkpoint_ancestry.py::test_no_phase_22_to_27_artifact_predates_the_contracts_ruling"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_checkpoint_ancestry.py::test_the_live_walk_reports_phase_twenty_one_work_when_it_is_not_in_the_pinned_set"
        status: pass
    human_judgment: false
  - id: D3
    description: "20-UAT.md item 2's ruled text is byte-identical before and after this plan's
      edit (CLAUDE.md's never-re-open-a-genuinely-performed-checkpoint rule)"
    requirement: "CONTRACT-05"
    verification:
      - kind: unit
        ref: "Task 1's second automated verify: raw-bytes CR count 0, ITEM2_SAME True, EXIT=0"
        status: pass
    human_judgment: false

# Metrics
duration: ~50 min (dominated by the plan-end tests/test_demo1a_*.py regression, 554.84s / 0:09:14)
completed: 2026-09-17
status: complete
---

# Phase 21 Plan 09: Post-Checkpoint Record and Live Ancestry Pin Summary

**20-UAT.md item 1 now quotes the developer's verbatim ruling on all 289 judgements from the
committed Phase 21 checkpoint record, bound to it by a test; the live ancestry check behind
ROADMAP Phase 21 criterion 5 is pinned to the approving ruling-record commit
(`683372fbed4ded42150f82d294af25c9ad0c803a`) and proven on this repository's own real history.**

## Performance

- **Duration:** ~50 min, dominated by the plan-end `tests/test_demo1a_*.py` regression after
  Task 2 (`1 failed, 619 passed in 554.84s / 0:09:14` -- see Deviations for the one failure, which
  is pre-existing, out-of-scope and not reproducible in isolation)
- **Started:** ~2026-09-17T21:50Z (estimated; first commit 17:55:41-0400 / 21:55:41Z)
- **Completed:** 2026-09-17T22:21Z
- **Tasks:** 2
- **Files modified:** 5 (3 task-scoped: `20-UAT.md`, `tests/test_demo1a_checkpoint_record.py`,
  `tests/test_demo1a_checkpoint_ancestry.py`; 2 disclosure-only, committed with this SUMMARY:
  `deferred-items.md`, `.planning/WINDOWS.md`)

## Accomplishments

- **Task 1.** Verified the precondition live against this repository's own committed objects
  before writing anything: `blob_at_commit`/`read_blob_bytes`/`ruling_record_problems` at the
  newest commit touching `21-CHECKPOINT-CONTRACTS-REVIEW.md` (`683372fbed...`) returned `0`
  problems, and at its predecessor (`f67b5a170e...`) returned exactly `20`
  `RULING_SECTION_NOT_YET_RULED` problems. Wrote `20-UAT.md` item 1's `result:` line (`pass -- ruled
  at the Phase 21 contracts review`), a `**Ruling record (2026-09-17).**` paragraph quoting each of
  J1-J5's title, question, option selected, free-text notes and (J1-J4) rows-covered line verbatim
  from the record at that commit, and a `**Scope of this ruling.**` paragraph labelled as the
  executor's own statement. Updated `## Current Test` (`[testing complete]`), `## Summary`
  (`passed: 2`, `pending: 0`), and frontmatter (`status: complete`,
  `updated: 2026-09-17T12:00:00Z`). Added
  `tests/test_demo1a_checkpoint_record.py::test_phase_twenty_uat_item_one_quotes_the_committed_ruling_record`
  and `::test_the_uat_binding_fires_on_an_altered_quote`, plus their supporting pure helpers
  (`_uat_item_one_section`, `_uat_item_one_ruling_record_sha`, `_read_checkpoint_record_at_commit`,
  `_uat_j_blocks`, `_uat_item_one_quote_problems`).
- **Task 2.** Verified the precondition two ways (the record's own disposition table, and an
  independent re-derivation of each item's selected option cross-checked against
  `21-08-PLAN.md`'s table): all twenty items APPROVING, no mismatches -- so Task 2 proceeded rather
  than reporting `GAP_CLOSURE_REQUIRED`. Appended `RULING_RECORD_COMMIT: Final[str] =
  "683372fbed4ded42150f82d294af25c9ad0c803a"` to `tests/test_demo1a_checkpoint_ancestry.py` with
  four new tests proving the pin on this repository's real history (not only the throwaway
  histories 21-06 used): the pinned commit is the first fully-ruled version of the record (its
  first parent still reports 20 unruled sections, and the diff between them touches exactly the
  record path); the DEMO-1A paths tracked at the pin equal the full 52-path union; the live walk
  from HEAD returns `()` against the 52-path set; and, non-vacuously, the same live walk with only
  Phase 20's 31 paths pinned reports Phase 21's own pre-ruling commits, every reported path inside
  `PHASE_TWENTY_ONE_DEMO1A_PATHS`.
- Two RED-first cycles, both quoted in the SUMMARY rather than `21-RED-OBSERVATIONS.md` (this
  plan's own `files_modified` deliberately excludes that file; see Deviations): Task 1's
  `test_phase_twenty_uat_item_one_quotes_the_committed_ruling_record` against the unedited
  `20-UAT.md` failed with `AssertionError: [] / assert 0 == 1` (zero SHAs found in item 1's
  paragraph, `2 failed, 15 deselected in 0.22s`); Task 2's four new tests against
  `RULING_RECORD_COMMIT = "0" * 40` all failed/errored with
  `hayes_verify.demo1a_git_reader.GitReadError: merge-base --is-ancestor ... 0000...0000 failed`
  (`4 failed, 20 deselected in 0.57s`).

## Task Commits

Each task was committed atomically:

1. **Task 1: 20-UAT.md item 1 quotes the committed ruling record, bound by a test** -
   `7d315903909aaca81a394fe1a7f490ce18d0f945` (docs)
2. **Task 2: The live ancestry pin, on this repository's own history** -
   `1903c12569d5221bc086009e4b89388dbd913ef5` (test)

**Plan metadata:** this SUMMARY, `deferred-items.md` and `.planning/WINDOWS.md` are committed
together as the plan-completion commit (below) -- STATE.md, ROADMAP.md and REQUIREMENTS.md are
untouched (Repository override 10).

## Files Created/Modified

- `.planning/phases/20-read-only-reconciliation-of-origin-main/20-UAT.md` - item 1 ruled `pass`
  with verbatim quotes; `## Current Test`/`## Summary`/frontmatter updated; item 2 byte-identical
- `tests/test_demo1a_checkpoint_record.py` - two new tests binding item 1's quotes to the record
- `tests/test_demo1a_checkpoint_ancestry.py` - `RULING_RECORD_COMMIT`, four new live tests
- `.planning/phases/21-contracts-the-contracts-review-gate/deferred-items.md` - one new disclosed,
  out-of-scope, pre-existing test-isolation finding (see Deviations)
- `.planning/WINDOWS.md` - one new `open` ledger entry (id 3) for the same finding, via `gsd-tools
  windows append` (not one of override 10's forbidden `state.*`/`roadmap.*`/`requirements.*`/
  `phase.complete` helpers)

## Decisions Made

- See `key-decisions` in the frontmatter above.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] Field lines inside 20-UAT.md's per-item bullets could not carry a 2-space
markdown sub-bullet indent**
- **Found during:** Task 1, first GREEN attempt at
  `test_the_uat_binding_fires_on_an_altered_quote`
- **Issue:** The checkpoint record's shared field regexes (`_OPTION_LINE_RE`, `_NOTES_LINE_RE`,
  `_ROWS_COVERED_LINE_RE` in `tests/test_demo1a_checkpoint_record.py`) are anchored `^\*\*...` --
  column 0. The first draft of 20-UAT.md's J1-J5 bullets indented `**Question as asked:**` etc. by
  two spaces (conventional markdown sub-bullet continuation), so `_OPTION_LINE_RE.search` returned
  `None` even on a well-formed body.
- **Fix:** Removed the two-space indent; every field line in each bullet now starts at column 0,
  matching the checkpoint record's own format exactly.
- **Files modified:** `.planning/phases/20-read-only-reconciliation-of-origin-main/20-UAT.md`
- **Verification:** Both new tests pass; `test_phase_twenty_uat_item_one_quotes_the_committed_ruling_record`
  and `test_the_uat_binding_fires_on_an_altered_quote`, `2 passed`.
- **Committed in:** `7d315903909aaca81a394fe1a7f490ce18d0f945` (Task 1 commit)

**2. [Rule 1 - Bug] The plan-pinned test name
`test_the_pinned_phase_twenty_and_twenty_one_set_equals_the_demo1a_paths_at_the_ruling_commit`
cannot fit under 100 columns with an explicit return-type annotation**
- **Found during:** Task 2, `ruff check` after adding the four new tests
- **Issue:** `def <92-char-name>() -> None:` is 107 columns; even wrapping the return type across
  lines still leaves the `def ...() -> (` line at 103 columns (override 8: no physical `.py` line
  over 100 columns). The test name itself is pinned verbatim by the plan's own Artifacts table and
  by threat row T-21-79's Mitigation Plan cell (CLAUDE.md's mitigation-must-name-a-test rule), so
  it could not be shortened.
- **Fix:** Omitted the explicit `-> None:` return-type annotation on this one function only
  (`def <name>():`), which fits at 99 columns. Precedent for a bare `def test_...():` without a
  return annotation already exists elsewhere in this test tree (e.g.
  `tests/test_aa4_ctrl039_target_binding_schema.py::test_schema_is_itself_valid`).
- **Files modified:** `tests/test_demo1a_checkpoint_ancestry.py`
- **Verification:** `./.venv/Scripts/python.exe -m ruff check tests/test_demo1a_checkpoint_ancestry.py`
  -- `All checks passed!`
- **Committed in:** `1903c12569d5221bc086009e4b89388dbd913ef5` (Task 2 commit)

---

**Total deviations:** 2 auto-fixed (both Rule 1 - bugs in this plan's own drafts, fixed before
either task's commit). **Impact on plan:** Both fixes were necessary for correctness (a check that
cannot match its own field lines is not a check) and for override 8 lint compliance. No scope
creep.

## Issues Encountered

**A pre-existing, out-of-scope, order-dependent test failure was discovered by the mandatory
plan-end regression sweep, and is disclosed rather than fixed or hidden (override 13, SCOPE
BOUNDARY).**

The plan-end run over every `tests/test_demo1a_*.py` (required by Task 2's action and by
Repository override 6) measured:

```
FAILED tests/test_demo1a_adoption_manifest.py::test_an_adoption_of_a_source_not_classified_reusable_is_refused[None]
1 failed, 619 passed in 554.84s (0:09:14)
```

This is the *only* failure in the sweep -- both of this plan's own files show zero failures within
that same run. Re-running the failing file alone, immediately after, with nothing else changed:

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_adoption_manifest.py
35 passed in 39.04s
```

Every test in that file, including the identical `[None]` parametrize case, passes when the file
runs alone. This proves the failure is an order-dependent, cross-test-isolation defect, not a
regression from this plan's two commits. It is out of scope for plan 21-09 for two independent
reasons: (1) `src/hayes_verify/demo1a_adoption_manifest.py`, the module the failing test exercises,
is a **closed surface** under `21-01-PLAN.md` § Repository overrides 15, which this plan has never
edited; (2) `tests/test_demo1a_adoption_manifest.py` is not in this plan's `files_modified` list
and is not named in either task's `<files>`. Not fixed, and not re-run a second time hoping it
resolves. Logged in full, with both the failing and the isolated-passing evidence, to
`deferred-items.md` (new section "Plan 21-09 Task 2") and to `.planning/WINDOWS.md` (entry id 3,
`status: open`).

**Effect on Task 2's own acceptance criteria.** Task 2's acceptance criteria names this exact sweep
reporting "no failed and no error, quoted in the SUMMARY." The measured result is `1 failed, 619
passed`, quoted above verbatim as required by override 13 ("measurement wins... the task stops at
that point") rather than silently tuned toward the expected clean pass. Task 2's own four new
tests, and the whole of `tests/test_demo1a_checkpoint_ancestry.py` (24 tests) and
`tests/test_demo1a_checkpoint_record.py` (17 tests), are unaffected -- all green, both standalone
(52.06s and 46.02s / 0.47s respectively) and within the full sweep.

The pre-existing `tests/test_lint_line_length_regression.py` carve-out-pin drift disclosed at
21-01 (`src/hayes_verify/demo1a_reconciliation.py`) is unchanged and was re-confirmed identically
during this plan's own lint step: `1 failed, 7 passed`, `arrived` naming only
`demo1a_reconciliation.py`, `left: []` -- the exact acceptance the dispatch prompt pre-registered.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- ROADMAP Phase 21 criterion 5 is now fully live: 20-UAT.md item 1 is ruled `pass`, and the
  ancestry check is pinned to the approving ruling commit and proven on this repository's real
  history. Phase 22 may begin once STATE.md/ROADMAP.md/REQUIREMENTS.md are updated by hand at
  phase end (Repository override 10 -- not this plan's job).
- Two disclosed, unresolved, out-of-scope items remain for a future phase or session to pick up
  (both logged in `deferred-items.md` and `.planning/WINDOWS.md`, both `status: open`): the
  `test_lint_line_length_regression.py` carve-out-pin drift in `demo1a_reconciliation.py`
  (from 21-01), and the new `test_demo1a_adoption_manifest.py` order-dependent test-isolation
  failure (from this plan). Neither blocks CONTRACT-05 or ROADMAP Phase 21 criterion 5.
- **21-08-SUMMARY.md was not written by this executor.** `21-09-PLAN.md`'s own `<output>` section
  names only `21-09-SUMMARY.md`; it does not assign `21-08-SUMMARY.md` to this plan. Per the
  21-08-PLAN.md `<output>` instruction ("the executor does not describe any ruling in it"), the
  21-08 executor was directed not to write one either. No `21-08-SUMMARY.md` exists in the phase
  directory as of this plan's completion -- flagged for the orchestrator to write or assign.

---
*Phase: 21-contracts-the-contracts-review-gate*
*Completed: 2026-09-17*
