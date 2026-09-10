---
phase: 15-authority-resolution-discovery
plan: 19
subsystem: authority-resolution
tags: [gap-closure, population-gate, corroborator, mutation-harness, blob-authority]

# Dependency graph
requires:
  - phase: 15-authority-resolution-discovery
    provides: "15-18's evaluate_authoritative_population(*, ems_repository_root, commit) and 15-REVIEW-GAPCLOSURE.md's GC-WR-05/GC-IN-03/GC-IN-04 findings against the population gate"
provides:
  - "_corroborator_control_ids(parsed) -> (ids, invalid_indices) -- the corroborator's own usability rule, matching extract_control_ids's rule for the catalog"
  - "arm 9 (POPULATION_CORROBORATOR_DISAGREEMENT) widened to six independently-checked disagreement shapes: ID-set mismatch, unreadable declared count, declared-count-vs-catalog mismatch, unusable corroborator entries (named by index), duplicate corroborator IDs (named by ID), and corroborator entry-count-vs-own-scope_count mismatch"
  - "PM-09 legs e/f (unusable entry, duplicate entry) and their shared killer, both proven surviving under the neutralised gate before the fix and killed after"
  - "every positive-path leg in test_demo0_population_gate.py and the mutation-kills harness baseline now reads the blob at the resolved EMS HEAD commit, never the working tree"
affects: [16-authority-matrix-and-eligibility, any-future-plan-reading-the-corroborator-or-the-mutation-ledger]

tech-stack:
  added: []
  patterns:
    - "Corroborator usability mirrors catalog usability -- _corroborator_control_ids now returns (ids, invalid_indices) using the identical non-empty-string-after-strip rule extract_control_ids already applies to the catalog, rather than a second, looser rule"
    - "A single disagreement arm accumulates independent detail strings in a list, joined by '; ', rather than one reason per condition -- lets the same BLOCKING_REASON: prefix cover an open-ended set of independently-checked disagreement shapes (now six) without growing POPULATION_BLOCKING_REASONS itself"
    - "Ledger amendment by new heading, never in-place edit -- 15-MUTATION-LEDGER.md gained a third section ('Registry as amended by plan 15-19') rather than editing the 15-13 section, proven by a captured-HEAD-bytes prefix check that the 15-13 section is untouched"

key-files:
  created: []
  modified:
    - src/hayes_verify/demo0_population_gate.py
    - tests/test_demo0_population_gate.py
    - tests/test_demo0_population_gate_mutation_kills.py
    - .planning/phases/15-authority-resolution-discovery/15-MUTATION-LEDGER.md
    - .planning/phases/15-authority-resolution-discovery/15-GAP-RED-OBSERVATIONS.md

key-decisions:
  - "Substituted the review's suggested PM-09e mutant ('delete one corroborator entry's control_id') for two different shapes (leg e: append an unusable entry; leg f: append a duplicate entry) -- measured that the suggested shape already refuses on current code (79 vs 80 IDs triggers the existing ID-set-mismatch leg), so it cannot produce a RED; disclosed in the plan's own <objective> and reconfirmed here"
  - "Added a third new disagreement shape beyond the plan's two named legs -- corroborator entry-count-vs-own-scope_count mismatch -- because the plan's own must_haves truths line names it explicitly ('a corroborator whose entry count disagrees with its own scope_count') even though neither PM-09 leg e nor f isolates it alone (both also trip the unusable-entry or duplicate-ID check); no PM-09 leg targets this condition in isolation, so it is covered by the unit test's four-legs-plus-combined-84-entry-shape assertions but not by a dedicated mutant -- a gap disclosed here, not silently left uncited"
  - "Rewrote the mutation-kills module's own opening two paragraphs (mutant/target counts, PM-09's target list) beyond the plan's literal 'Nine named mutants, PM-01..PM-09' instruction, because the surrounding paragraph's PM-09 description ('TWO MutantTargets') was equally stale and directly contradicted by the code -- left uncorrected it would have been a fresh instance of the same GC-IN-04 defect this task exists to close"

requirements-completed: [AUTH-03]

# Metrics
duration: "~2.5h (Task 1 precondition measurement + RED capture + fix + ledger amendment + verification; Task 2 RED capture + fix + prose correction + verification)"
completed: 2026-09-10
---

# Phase 15 Plan 19: Close GC-WR-05, GC-IN-03, GC-IN-04 -- corroborator refusal, blob-only positive legs, honest harness prose Summary

**The corroborator's own usable ID set is now computed the same way the catalog's is (non-dict/non-string/empty entries named by index, never silently dropped), duplicate corroborator IDs and a corroborator's own entry-count/scope_count mismatch are each named refusal shapes under arm 9, every positive-path population-gate test now reads the blob at the resolved EMS commit, and the mutation harness's own counts and reason-proof description are corrected to match `_MUTANTS` as it actually stands (11 mutants, 17 targets).**

## Performance

- **Duration:** ~2.5h
- **Completed:** 2026-09-10
- **Tasks:** 2/2 completed
- **Files modified:** 5 (2 source/test, 1 test-only, 2 planning records)

## Accomplishments

- **GC-WR-05 closed.** `_corroborator_control_ids` now returns `(ids, invalid_indices)`, applying
  the identical usability rule `extract_control_ids` already applies to the catalog (non-dict
  entry, or `control_id` that is absent/non-string/empty-after-strip, named by index rather than
  silently dropped). Arm 9 (`POPULATION_CORROBORATOR_DISAGREEMENT`) now fires on six independently
  checked disagreements instead of three: the original ID-set mismatch, unreadable declared count,
  and declared-count-vs-catalog mismatch, plus three new ones -- unusable corroborator entries
  (named by index), duplicate corroborator IDs (named by ID, since `frozenset` used to collapse
  them into apparent agreement), and the corroborator's own entry count disagreeing with its own
  `scope_count`.
- **The reviewer's exact 84-entry measured shape is now refused.** `test_a_corroborator_entry_
  without_a_usable_control_id_or_a_duplicate_is_refused` proves the four individual legs (two
  unusable shapes, a bare `None` entry, a duplicate `EMS-CTRL-050`) and the combined 84-entry shape
  all BLOCK with `POPULATION_CORROBORATOR_DISAGREEMENT:`.
- **PM-09 legs e and f added and killed.** Per the plan's own disclosed substitution (the review's
  suggested "delete one control_id" shape already refuses today), leg e appends an unusable entry
  while all 80 real IDs stay intact, and leg f appends a duplicate `EMS-CTRL-055` entry -- both
  proven surviving under the neutralised gate before the fix (in-process `_sweep_problems` over
  just those two targets) and killed after, sharing one new killer test,
  `test_a_corroborator_with_unusable_or_duplicate_entries_is_refused_by_its_own_arm`.
- **`15-MUTATION-LEDGER.md` amended, never edited in place.** A new `## Registry as amended by
  plan 15-19` section carries the full 11-row table with PM-09 naming all six legs and all three
  killers; the 15-13 section is proven byte-identical to its pre-plan HEAD bytes (captured before
  any edit, confirmed a byte-exact prefix of the new file after). `_LEDGER_AMENDED_HEADING`
  re-pointed to the new heading.
- **GC-WR-01's precondition held.** Step A measured the real corroborator at the resolved EMS
  commit before any change: 80 `controls` entries, 80 with a usable string `control_id`, no
  duplicates, `scope_count: 80` -- so the fix does not move the real population to BLOCKED.
  `test_the_real_catalog_passes_the_population_gate` stays green.
- **GC-IN-03 closed.** Four positive-path legs that read the working tree now read the blob at the
  resolved EMS HEAD commit: `test_the_derived_count_agrees_with_an_independent_corroborator_
  declaration`, `test_the_two_population_sources_agree_on_the_exact_id_set` (both resolve
  `identity["commit"]` and assert `provider_error is None` first, then `read_mode ==
  READ_MODE_BLOB`), and the mutation-kills harness's own `sources_before`/`sources_after` baseline
  (`commit=_EMS_COMMIT`). The two deliberately-working-tree tests --
  `test_a_blob_read_and_a_working_tree_read_are_both_available_and_the_blob_is_the_authority` and
  `test_a_parse_failure_is_a_named_load_error_not_an_empty_catalog` -- were left unchanged, per the
  plan's own instruction: both are D15-01's own CANDIDATE leg by design.
- **GC-IN-04 closed.** The mutation-kills module docstring's stale "Nine named mutants,
  PM-01..PM-09" and its equally-stale PM-09-has-two-targets paragraph are both rewritten to name
  `_sweep_problems` steps 2-3 as the actual per-arm reason proof (never a killer's own text), and
  to state the current counts (11 mutants, 17 targets) as derived from `_MUTANTS`, never a literal.
  `test_the_sweep_reports_every_target_surviving_when_the_gate_cannot_refuse`'s own "ten today"
  replaced with the same derived-total wording. `test_demo0_population_gate.py`'s "eight distinct
  reason codes" replaced with "nine ... one per refusal arm", naming
  `test_the_blocking_reasons_are_distinct_codes_one_per_arm`.
- Every new/strengthened test observed genuinely RED (a real `AssertionError` computed by the gate
  or the harness, never a `TypeError`/`AttributeError` on a not-yet-existing symbol) before its
  fix, captured verbatim in `15-GAP-RED-OBSERVATIONS.md` under `## Plan 15-19`.
- `tests/test_demo0_population_gate.py` + `tests/test_demo0_population_gate_mutation_kills.py`:
  34 passed after both tasks. Phase gate (`tests/test_demo0_*.py` + line-length + portfolio-claim,
  174 tests) green before the SUMMARY commit; re-run after it (below).
- `../ems/.git/index` confirmed byte-identical before and after (94516 bytes, sha256 prefix
  `49f71b301fef23b9`); the Wave 2D fingerprint (`e3f9c8934335cc865d929552b411ff96fc5b343e`)
  unchanged from plan start to plan end.

## Task Commits

Both tasks used the RED/GREEN TDD cycle (`tdd="true"`):

1. **Task 1: GC-WR-05 -- RED** - `25245c0d6e` (test) -- new unit test, PM-09 legs e/f with
   placeholder substrings, new killer; both RED captures (unit test + isolated sweep) recorded
2. **Task 1: GC-WR-05 -- GREEN** - `c123cfe777` (feat) -- arm 9 widened to six shapes,
   `_corroborator_control_ids` new return shape, docstrings rewritten, ledger amended
3. **Task 2: GC-IN-03 -- RED** - `c606fbb5c0` (test) -- four `read_mode == READ_MODE_BLOB`
   assertions added; all four observed failing on `'working_tree'`
4. **Task 2: GC-IN-03 / GC-IN-04 -- GREEN** - `41d4377154` (fix) -- four legs switched to the
   resolved-commit blob read; stale mutation-kills prose and counts corrected

**Plan metadata:** this commit (docs: complete plan) -- see below.

## Files Created/Modified

- `src/hayes_verify/demo0_population_gate.py` -- `_corroborator_control_ids` returns
  `(ids, invalid_indices)`; `evaluate_population` arm 9 fires on six independent disagreement
  shapes (three new: unusable entries, duplicates, entry-count-vs-scope_count); module and
  function docstrings rewritten (no remaining "row 8" reference; six shapes named)
- `tests/test_demo0_population_gate.py` -- new
  `test_a_corroborator_entry_without_a_usable_control_id_or_a_duplicate_is_refused`;
  `test_the_two_population_sources_agree_on_the_exact_id_set` updated for the new
  `_corroborator_control_ids` return shape and switched to a blob read;
  `test_the_derived_count_agrees_with_an_independent_corroborator_declaration` switched to a blob
  read; module docstring's "eight distinct reason codes" corrected
- `tests/test_demo0_population_gate_mutation_kills.py` -- two new factories
  (`_append_unusable_corroborator_entry`, `_append_duplicate_corroborator_entry`), PM-09 gains
  legs e/f, new killer test, `_LEDGER_AMENDED_HEADING` re-pointed, harness baseline
  (`sources_before`/`sources_after`) switched to `commit=_EMS_COMMIT`, module docstring's stale
  mutant/target counts and PM-09 description rewritten, "ten today" replaced with derived wording
- `.planning/phases/15-authority-resolution-discovery/15-MUTATION-LEDGER.md` -- new
  `## Registry as amended by plan 15-19` section appended; 15-13 section proven byte-identical
- `.planning/phases/15-authority-resolution-discovery/15-GAP-RED-OBSERVATIONS.md` -- appended
  `## Plan 15-19` with both tasks' verbatim RED captures (append-only; no other plan's section
  touched)

## Decisions Made

- **PM-09e/f substitution** (see `key-decisions` above): the review's suggested mutant already
  refuses on current code, so this plan's own two shapes (unusable-entry append, duplicate-entry
  append) are what actually RED, per the plan's own `<objective>` disclosure.
- **Third disagreement shape added beyond the plan's two named legs.** The plan's `must_haves`
  truths explicitly name "a corroborator whose entry count disagrees with its own scope_count" as
  its own refused shape, distinct from the unusable-entry and duplicate-ID checks. Implemented it
  as a sixth independent condition on arm 9. No PM-09 leg isolates this condition alone (every
  entry-count mismatch case constructed here also trips the unusable-entry or duplicate check
  first), so it is proven only by the unit test's assertions, not by a dedicated mutant leg --
  disclosed here rather than left implicit.
- **Broader-than-literal GC-IN-04 prose fix.** The plan's own instruction named exactly one stale
  line ("Nine named mutants, PM-01..PM-09"); the paragraph immediately following it was equally
  stale (claimed PM-09 carries "TWO MutantTargets", contradicted by the code holding six by the
  time this plan started). Rewrote both paragraphs rather than leaving a second, equally-false
  claim in the same docstring.

## Deviations from Plan

**1. [Rule 10 -- measurement] Ledger heading-uniqueness acceptance criterion does not hold, and
did not hold before this plan either.** The plan's acceptance criterion for Step E asked for
`t.count('## Registry as amended by plan 15-13')` and the 15-19 equivalent to each print `1`.
Measured: the pre-plan HEAD ledger already contained the 15-13 heading phrase 3 times (the actual
heading line, plus two later prose citations quoting it inside backticks/strings -- the self-count
script's `heading = '...'` line and a sentence explaining what the parser reads). After this plan's
symmetric new section, each phrase appears 4 times. What the acceptance criterion actually needs
to hold -- and does hold, measured directly -- is that each phrase appears exactly once as an
**actual `##` heading line** (`grep -c "^## Registry as amended by plan 15-1[39]$"` prints `1` for
each), and that `_ledger_rows`'s own `text.split(_LEDGER_AMENDED_HEADING, 1)[1]` correctly finds
the real heading first (no earlier occurrence of the full heading string exists anywhere before
line 249 in the file, confirmed by `grep -n "15-19"`). `test_the_mutation_kill_ledger_matches_the_
registry` passing is the executable proof of this; the literal substring-count figure in the plan
does not match either the pre- or post-plan file. No D15 decision is affected.

**2. [Rule 2 -- disclosed, not silently absorbed] A third arm-9 shape added beyond the plan's two
named PM-09 legs.** See `key-decisions` above. This is Rule 2 (auto-add missing correctness): the
plan's own `must_haves.truths` names the entry-count/scope_count mismatch as a required refused
shape, and it is not covered by legs e or f alone (both also trip a different check first). Added
as a sixth independent condition in arm 9's `disagreement_details`, proven only by the unit test
(no dedicated PM-09 mutant leg isolates it), disclosed rather than left implicit.

Both deviations are measurement/completeness corrections; neither changes AUTH-03's scope or any
D15 decision.

## Issues Encountered

One line-length overflow (105 chars) introduced while rewording `test_demo0_population_gate.py`'s
threat-model coverage comment for GC-IN-04; caught immediately by the line-length sweep and
`tests/test_lint_line_length_regression.py`, fixed by rewrapping across two lines, confirmed clean
on re-run. No other issues.

## User Setup Required

None -- no external service configuration required.

## GC-WR-05 / GC-IN-03 / GC-IN-04 test map

| Test | Proves |
|---|---|
| `tests/test_demo0_population_gate.py::test_a_corroborator_entry_without_a_usable_control_id_or_a_duplicate_is_refused` | Four individual unusable/duplicate legs, plus the reviewer's own measured 84-entry combined shape, all refuse under arm 9 (GC-WR-05) |
| `tests/test_demo0_population_gate_mutation_kills.py::test_a_corroborator_with_unusable_or_duplicate_entries_is_refused_by_its_own_arm` | PM-09 legs e/f killed by mutation, independently confirmed by `_sweep_problems` against the gate's own `BLOCKING_REASON` (GC-WR-05) |
| `::test_the_mutation_kill_ledger_matches_the_registry` | The amended ledger section cannot drift from `_MUTANTS`'s eleven-mutant, seventeen-target registry |
| `tests/test_demo0_population_gate.py::test_the_derived_count_agrees_with_an_independent_corroborator_declaration`, `::test_the_two_population_sources_agree_on_the_exact_id_set` | Both now prove their claim on the blob at the resolved EMS commit, never the working tree (GC-IN-03) |
| `tests/test_demo0_population_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module` | The harness's own before/after baseline is a blob read (GC-IN-03) |
| `::test_the_sweep_reports_every_target_surviving_when_the_gate_cannot_refuse` | Total-target count is derived from `_MUTANTS`, not a literal the module docstring could drift from again (GC-IN-04) |

## `../ems` index measurement

- **Start:** 94516 bytes, sha256 prefix `49f71b301fef23b9`
- **End:** 94516 bytes, sha256 prefix `49f71b301fef23b9`
- **Unchanged.**

## Wave 2D fingerprint

- **Start:** `e3f9c8934335cc865d929552b411ff96fc5b343e`
- **End:** `e3f9c8934335cc865d929552b411ff96fc5b343e`
- **Equal to the recorded baseline.**

## Protected-worktree baseline

- **Command:** `git status --porcelain | grep -c '^ M'` -> `7`; `git status --porcelain | grep -c
  '^??'` -> `255` (default untracked mode). Matches the dispatch-time baseline this plan's own
  overrides cite. Only this plan's five named files were staged and committed at each of the four
  task commits; no `git add -A`/`git add .`/`git commit -a` was used.

## Next Phase Readiness

- GC-WR-05, GC-IN-03 and GC-IN-04 are closed with a named enforcing test for every row the plan's
  threat model assigned `mitigate`, per this repository's CLAUDE.md rule.
- No live run, evidence acquisition, or GitHub App / push / merge activity occurred, consistent
  with this milestone's scope restriction.
- `15-REVIEW.md` and `15-REVIEW-GAPCLOSURE.md` were not modified.
- Remaining round-2 gap-closure plans (15-20..15-27) are unaffected by this plan's surface.

## Self-Check

- `src/hayes_verify/demo0_population_gate.py` -- FOUND, modified
- `tests/test_demo0_population_gate.py` -- FOUND, modified
- `tests/test_demo0_population_gate_mutation_kills.py` -- FOUND, modified
- `.planning/phases/15-authority-resolution-discovery/15-MUTATION-LEDGER.md` -- FOUND, modified
- `.planning/phases/15-authority-resolution-discovery/15-GAP-RED-OBSERVATIONS.md` -- FOUND, modified
- Commit `25245c0d6e` -- FOUND in `git log --oneline`
- Commit `c123cfe777` -- FOUND in `git log --oneline`
- Commit `c606fbb5c0` -- FOUND in `git log --oneline`
- Commit `41d4377154` -- FOUND in `git log --oneline`
- `tests/test_demo0_population_gate.py`, `tests/test_demo0_population_gate_mutation_kills.py` (34
  combined), `tests/test_demo0_*.py` + `tests/test_lint_line_length_regression.py` +
  `tests/test_portfolio_enforced_claim_gate.py` (174 combined) -- all exit 0 as run in this session

## Self-Check: PASSED

---
*Phase: 15-authority-resolution-discovery*
*Completed: 2026-09-10*
