---
phase: 20-read-only-reconciliation-of-origin-main
plan: 14
subsystem: security
tags: [t-20-95, t-20-87, f-7, nyquist, demo1a, sampling-adequacy, claude-md-threat-models]

requires:
  - phase: 20-read-only-reconciliation-of-origin-main
    provides: "plan 20-06's named_group_rationale_problems and NAMED_GROUP_RATIONALE_FLOOR; the committed 289-row record; 20-VALIDATION.md's Sampling Adequacy measurement of the 140-row hole; 20-SECURITY.md's T-20-95/T-20-87 open rows; D20-19, the developer's gap-closure authorization"
provides:
  - every_row_rationale_problems in tests/test_demo1a_reconciliation.py, reaching all 289 judged rows' rationales regardless of group, with three non-vacuity legs and a J8 boundary leg
  - FINAL_STATE_COUNTS, a literal pin over final_state_counts with a non-vacuity leg proving the old membership-and-sum check could not see a flipped judgement
  - the F-7 gap replayed uncaught outside pytest and quoted verbatim, before the pin existed
  - T-20-95 and T-20-87 register rows rewritten to cite checks whose scope is the population each row names, each with a dated correction paragraph
affects: [phase-21]

actuals:
  tokens: 5576
  tasks: 3
  commits: 3
  plan_head_before: 3b2f04f9873d529cf88af4f5490779ce002d09f4

tech-stack:
  added: []
  patterns:
    - "A test-local 'reaches every row' check placed beside a narrower named-group check, both left standing, each answering a different question -- the same coexistence named_group_rationale_problems and rationale_identifier_problems already established for their own scopes, applied here to close a measured sampling hole instead of opening a new one."
    - "A check that will pass on its first run (content already satisfies it) must be observed RED against a planted defect before it is trusted, or it is a check nobody has seen fail -- the exact defect class this phase's own security/validation audit was built to catch. Task 1 shipped the detector deliberately inert for this reason, disclosed as such, gone by Task 2's GREEN commit."
    - "A pin's non-vacuity leg must state, in its own assertions, exactly the property the old (weaker) check could not see -- not merely that the old check still passes, but why: FINAL_STATE_COUNTS's leg asserts the flipped tally differs from the pin while the old check's own two conditions (declared-state membership, sum-to-289) both still hold."

key-files:
  created: []
  modified:
    - tests/test_demo1a_reconciliation.py
    - .planning/phases/20-read-only-reconciliation-of-origin-main/20-09-PLAN.md
    - .planning/phases/20-read-only-reconciliation-of-origin-main/20-10-PLAN.md

key-decisions:
  - "Widen, not narrow (D20-19, the plan's own objective, not a fresh ruling by this executor): a check reaching all 289 rows and a final_state_counts literal pin cost one test-local function, ten tests and two register-row edits, and close T-20-95, T-20-87 and the 140-row sampling hole in one move rather than writing down that 140 of 289 rows are guarded by nothing and stopping there."
  - "every_row_rationale_problems reads only judgement.rationale, deliberately never authority_dependency_reason -- measured 2026-09-16, 142 rows carry the latter field and only 82 of those are distinct, with one text shared by 53 rows by design. Extending the check to that field would go red on committed, correct content, which would be a new defect rather than a closure. This scoping decision is stated in the function's own docstring, not left to be discovered."
  - "named_group_rationale_problems and its four legs (plan 20-06) are left exactly as they were. The two checks are not in a supersede relationship: the named-group floor and the all-rows floor happen to be the same number today, but named_group_rationale_problems answers a NAMED_GROUPS-scoped question and test_bulk_group_rationales_are_not_inspected still records that fact about it specifically."
  - "The J8 boundary test (test_the_all_rows_check_does_not_forbid_what_J8_permits) was built by substituting a second bulk row's path into an existing generated-output row's own rationale (measured: generated-output rationales already embed the row's own path), rather than by writing a synthetic template from scratch -- so the boundary is proven against real J8-shaped content, not an idealized stand-in for it."

requirements-completed: [RECON-01]

coverage:
  - id: D1
    description: "every_row_rationale_problems ships deliberately inert in Task 1's RED commit, disclosed as such, and every planted-defect leg (duplicate, short rationale, reaches-rows-the-named-group-check-skips) is observed failing on its own assertion rather than on a collection error, with no pre-existing test regressed"
    requirement: "RECON-01"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_the_all_rows_rationale_check_fires_on_a_duplicate"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_the_all_rows_rationale_check_fires_on_a_short_rationale"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_the_all_rows_rationale_check_reaches_rows_the_named_group_check_skips"
        status: pass
      - kind: integration
        ref: "RED observed and quoted verbatim: 3 failed, 116 passed in 120.89s (0:02:00), the three failures being exactly the three planted legs above and no pre-existing test in the file"
        status: pass
    human_judgment: false
  - id: D2
    description: "every_row_rationale_problems, made real in Task 2's GREEN commit, reaches every judged row's rationale regardless of group -- closing T-20-95, T-20-87 and the 140-row sampling hole (20-VALIDATION.md exit condition 2) -- while named_group_rationale_problems and its four legs are left unchanged"
    requirement: "RECON-01"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_every_row_rationale_is_individual"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_the_all_rows_check_does_not_forbid_what_J8_permits"
        status: pass
      - kind: integration
        ref: "GREEN observed: 119 passed in tests/test_demo1a_reconciliation.py (113.35s); 33 passed across tests/test_demo1a_reconciliation_schema.py and tests/test_demo1a_reconciliation_markdown.py (38.54s)"
        status: pass
    human_judgment: false
  - id: D3
    description: "final_state_counts pinned == {reuse: 0, adapt: 41, reference-only: 225, not-relevant: 11, blocked-pending-authority: 12} (F-7), with the gap it closes replayed uncaught outside pytest before the pin existed, and a non-vacuity leg proving the pin sees a flip the old membership-and-sum check does not"
    requirement: "RECON-01"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_the_final_state_counts_are_the_pinned_measurement"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_the_final_state_count_pin_fires_on_a_flipped_judgement"
        status: pass
      - kind: integration
        ref: "F-7 replay quoted verbatim in this SUMMARY's RED Observations section: flipping one judged row's outcome.final_state from reference-only to adapt and re-tallying final_state_counts trips 0 of 5 existing count assertions checked"
        status: pass
    human_judgment: false
  - id: D4
    description: "T-20-95 (20-10-PLAN.md) and T-20-87 (20-09-PLAN.md) rewritten to cite every_row_rationale_problems and its legs (all created by this plan's Task 1), replacing a cited check scoped narrower than the population each row names, each with a dated correction paragraph in the shape 20-11/20-12 used; every ::name cited in either row resolves to a real top-level def"
    requirement: "RECON-01"
    verification:
      - kind: unit
        ref: "AST scan over tests/*.py: UNRESOLVED == [] for every ::name cited in the two rewritten rows"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_phase_governance.py (7 passed in 0.20s)"
        status: pass
      - kind: integration
        ref: "git diff --stat -- docs/demo1a, 20-SECURITY.md, 20-REVIEW.md, 20-VALIDATION.md all empty; both plan files measured CR 0 before and after the edit"
        status: pass
    human_judgment: false

duration: ~20 min
completed: 2026-09-17
status: complete
---

# Phase 20 Plan 14: One authoring-quality check reaches all 289 rows; `final_state_counts` pinned

**`every_row_rationale_problems` now inspects every one of the 289 judged rows' rationales regardless of group -- closing the 140-row sampling hole and threats T-20-95/T-20-87 in one move -- and `final_state_counts` is pinned `==` to its five literals, with both checks observed failing against planted defects before either was trusted.**

## Performance

- **Duration:** ~20 min
- **Started:** 2026-09-16T~20:47:00-04:00 (session start; first commit 20:51:07 -0400)
- **Completed:** 2026-09-17T01:02:00Z
- **Tasks:** 3 of 3
- **Files modified:** 3 (0 created)
- **Commits:** 3, measured by `git rev-list --count 3b2f04f987..HEAD` against the dispatch-recorded
  base `3b2f04f9873d529cf88af4f5490779ce002d09f4`

## Accomplishments

- **The 140-row sampling hole is closed by one function, not by narrowing the claim.**
  `every_row_rationale_problems` inspects every judged row's `rationale` with no group filter --
  the one-line difference from `named_group_rationale_problems`, which `continue`s past any row
  outside `m.NAMED_GROUPS`. `named_group_rationale_problems` and its four legs are left exactly as
  they were: the two checks answer different questions, and `::test_bulk_group_rationales_are_not_inspected`
  still records that the *named-group* check does not reach a bulk row.
- **The increment was demonstrated, not argued.** `::test_the_all_rows_rationale_check_reaches_rows_the_named_group_check_skips`
  plants one identical rationale into two judged rows whose group is not in `NAMED_GROUPS` (selected
  on that property, not on position, with the selection itself asserted) and checks, in the same
  test, that `named_group_rationale_problems` reports nothing while `every_row_rationale_problems`
  reports the duplicate naming both paths.
- **The check was observed RED before it was trusted -- the whole deliverable, not a formality.**
  Today's content already satisfies the real check (289 distinct rationales, minimum length 474),
  so a check that lands green on day one is a check nobody has seen fail. Task 1 shipped
  `every_row_rationale_problems` deliberately inert (`return []`), disclosed as such in its own
  docstring, and observed exactly three failures -- the three planted-defect legs -- with zero
  regressions in the other 116 tests in the file.
- **`final_state_counts` is pinned `== {"reuse": 0, "adapt": 41, "reference-only": 225,
  "not-relevant": 11, "blocked-pending-authority": 12}` (F-7).** The gap it closes was replayed
  uncaught *before* the pin was written: flipping one judged row's `outcome.final_state` from
  `reference-only` to `adapt` and re-tallying `final_state_counts` the way `_semantic_contradictions`
  does trips **none** of the five existing count assertions (the declared-state-membership-and-sum
  test, `completion_problems`, and the three literal pins on `presence_class_counts`,
  `group_counts` and `authority_basis_counts`). The output is quoted verbatim below.
- **The J8 boundary is proven against real content, not a synthetic stand-in.**
  `::test_the_all_rows_check_does_not_forbid_what_J8_permits` takes an actual `generated-output`
  row's rationale (measured: `generated-output` rationales already embed the row's own path) and
  substitutes a second bulk row's path in place of the first row's own path -- the exact
  group-level-template-with-substitution pattern J8 sanctions -- and confirms neither resulting
  rationale is reported.
- **T-20-95 and T-20-87 now cite checks whose scope is the population each row names.** Both rows'
  Mitigation cells previously cited a check scoped to `NAMED_GROUPS` (T-20-95) or to
  `DIVERGENT_PRESENCE_CLASSES` (T-20-87) plus a SUMMARY template-to-rows list -- a written record,
  not a test, schema constraint or runnable command (CLAUDE.md § What satisfies the rule). Both
  rows now cite `every_row_rationale_problems` and its legs, all created by this plan's Task 1,
  with a dated correction paragraph appended under each register recording what the row used to
  say and that D20-19 authorised widening rather than narrowing. Every `::name` cited in either
  rewritten row was verified, by AST scan across `tests/*.py`, to resolve to a real top-level `def`.
- **No judgement, rationale or count was edited.** `git diff --stat -- docs/demo1a` is empty at
  every measurement point in this plan (before Task 1, after Task 1's commit, after Task 2's
  commit, and at the final plan-level verification), and the plan-level verification suite --
  `tests/test_demo1a_reconciliation.py`, `tests/test_demo1a_reconciliation_schema.py`,
  `tests/test_demo1a_reconciliation_markdown.py`, `tests/test_demo1a_phase_governance.py` --
  is fully green: **159 passed, 0 failed** (158.09s, backgrounded).

## F-7 Replay (quoted verbatim, Task 1, before `FINAL_STATE_COUNTS` was written)

Run outside pytest, with the bound interpreter, against a deep copy of the committed record:

```
Flipping row: 'certifications/aa4/aa4_d2_release_approver_authority_publication_certification.json' outcome.final_state reference-only -> adapt

Before: {'reuse': 0, 'adapt': 41, 'reference-only': 225, 'not-relevant': 11, 'blocked-pending-authority': 12}
After:  {'reuse': 0, 'adapt': 42, 'reference-only': 224, 'not-relevant': 11, 'blocked-pending-authority': 12}

=== Which existing count assertions FIRED against the flipped judgement ===
 NONE FIRED

=== Which existing count assertions did NOT fire (silently accepted the flip) ===
 DID NOT FIRE: test_every_final_state_count_is_a_declared_state_and_sums_to_the_population
 DID NOT FIRE: completion_problems (returned [])
 DID NOT FIRE: presence_class_counts literal pin (still equal to pinned literal)
 DID NOT FIRE: group_counts literal pin (still equal to pinned literal)
 DID NOT FIRE: authority_basis_counts literal pin (still equal to pinned literal)

SUMMARY: 0 fired, 5 did not fire, out of 5 existing count assertions checked.
```

`docs/demo1a` was never touched by this replay: the mutation was performed on an in-memory deep
copy of the record loaded from disk, never written back.

## RED Observation (quoted verbatim, Task 1)

```
_ test_the_all_rows_rationale_check_reaches_rows_the_named_group_check_skips __
...
E       AssertionError: []
E       assert False
...
=========================== short test summary info ===========================
FAILED tests/test_demo1a_reconciliation.py::test_the_all_rows_rationale_check_fires_on_a_duplicate
FAILED tests/test_demo1a_reconciliation.py::test_the_all_rows_rationale_check_fires_on_a_short_rationale
FAILED tests/test_demo1a_reconciliation.py::test_the_all_rows_rationale_check_reaches_rows_the_named_group_check_skips
3 failed, 116 passed in 120.89s (0:02:00)
```

The deliberately inert `every_row_rationale_problems` (returns `[]` regardless of input) is
disclosed by name in its own docstring at the RED commit. Exactly the three planted-defect legs
failed; no pre-existing test in the file regressed.

## GREEN Observation (Task 2)

```
119 passed in tests/test_demo1a_reconciliation.py -- 113.35s (0:01:53)
33 passed across tests/test_demo1a_reconciliation_schema.py, tests/test_demo1a_reconciliation_markdown.py -- 38.54s
```

Measured (not recorded as coverage -- see `20-VALIDATION.md` § Content measurement -- NOT a
control), by the command the plan's own acceptance criterion names:

```
$ ./.venv/Scripts/python.exe -c "import json; d=json.load(open('docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json',encoding='utf-8')); t=[r['judgement']['rationale'] for r in d['rows'] if r['judgement']]; print('JUDGED', len(t), 'DISTINCT', len(set(t)), 'MIN', min(map(len,t)), 'MAX', max(map(len,t)))"
JUDGED 289 DISTINCT 289 MIN 474 MAX 1149
```

Matches the pre-registered figures exactly. This is a measurement of today's content, not a
control; the check (`every_row_rationale_problems`, exercised by
`::test_every_row_rationale_is_individual`) is the control.

## Task Commits

1. **Task 1: RED -- observe the hole, then observe the detector failing on both planted defects** -
   `02245d0e5c` (test)
2. **Task 2: GREEN -- the all-289 check, measured and recorded as a control rather than as content** -
   `f58111aa4f` (feat)
3. **Task 3: Bring the T-20-95 and T-20-87 rows level with the check that now reaches their rows** -
   `052257739b` (docs)

`git rev-list --count 3b2f04f987..HEAD` measures **3**, matching the three task commits above; the
dispatch prompt directed no separate metadata commit for this plan (`project_tracking_override`
routes STATE.md/ROADMAP.md/REQUIREMENTS.md updates to the orchestrator, by hand, at phase close),
so this SUMMARY's own commit is the plan's fourth and final commit.

## Files Modified

- `tests/test_demo1a_reconciliation.py` - `EVERY_ROW_RATIONALE_FLOOR`,
  `every_row_rationale_problems`, `_judged_rows`, `FINAL_STATE_COUNTS`, `_final_state_tally`,
  `test_every_row_rationale_is_individual`, `test_the_all_rows_rationale_check_fires_on_a_duplicate`,
  `test_the_all_rows_rationale_check_fires_on_a_short_rationale`,
  `test_the_all_rows_rationale_check_reaches_rows_the_named_group_check_skips`,
  `test_the_all_rows_check_does_not_forbid_what_J8_permits`,
  `test_the_final_state_counts_are_the_pinned_measurement`,
  `test_the_final_state_count_pin_fires_on_a_flipped_judgement`
- `.planning/phases/20-read-only-reconciliation-of-origin-main/20-10-PLAN.md` - the T-20-95 row's
  Mitigation cell rewritten, plus a dated correction paragraph under the STRIDE register
- `.planning/phases/20-read-only-reconciliation-of-origin-main/20-09-PLAN.md` - the T-20-87 row's
  Mitigation cell rewritten, same treatment

## Decisions Made

See `key-decisions` in the frontmatter above (widen not narrow under D20-19; `rationale`-only
scoping stated in the docstring; `named_group_rationale_problems` left standing unchanged; the
J8 boundary test built from real bulk-row content).

## Deviations from Plan

None - plan executed exactly as written. The two RED-commit disclosures (the deliberately inert
`every_row_rationale_problems`, and `FINAL_STATE_COUNTS`/its tests being fully functional and
green from Task 1 rather than needing a GREEN phase of their own) are both anticipated by the
plan's own text, not deviations from it.

## Issues Encountered

None. `ruff check` on all three edited files passed on the first run at every commit; no lint
fix was needed.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- T-20-95 and T-20-87 are brought level with an enforcing check; `20-SECURITY.md`'s
  `threats_open: 2` (both `high`, T-20-19 and T-20-38) is unaffected by this plan -- those two
  are addressed by other gap-closure plans in this wave, and T-20-95/T-20-87 were already
  `open` at `medium`/`low`, below the `security_block_on: high` threshold.
- `20-VALIDATION.md` § Sampling Adequacy exit conditions 2 and 3 are now satisfied in the tree
  (the all-289 check exists and is observed RED-then-GREEN; `final_state_counts` is pinned with
  a non-vacuity leg). `20-VALIDATION.md` itself is not edited by this plan -- it is repaired by
  plan 20-16, per this plan's own repository overrides.
- No content under `docs/demo1a/` was touched; no judgement, rationale or count was edited in
  either direction. `git diff --stat -- docs/demo1a` measured empty at every check point in this
  plan.
- No `state.*`, `roadmap.*`, `requirements.*` or `phase.complete` helper was called; `STATE.md`,
  `ROADMAP.md` and `REQUIREMENTS.md` are untouched by this plan, per
  `<project_tracking_override>` -- phase tracking is the orchestrator's, by hand, at close.
- `git status --porcelain` measured 265 lines / 258 untracked at the end of every task in this
  plan (checked after each commit), identical to the phase-start baseline and to the value at
  the start of this dispatch -- nothing of this plan's work is uncommitted, and none of the
  unrelated Wave 2D work was disturbed.
- Dispatch base HEAD: `3b2f04f987` (`3b2f04f9873d529cf88af4f5490779ce002d09f4`). Commit count
  measured by `git rev-list --count 3b2f04f987..HEAD`: **3**.

## Self-Check: PASSED

All three key files confirmed on disk with `[ -f ]`; all three task commits confirmed in
`git log --oneline -5`; `git status --porcelain` measured 265 lines (matches the phase-start and
dispatch-start baseline); `git diff --quiet -- pyproject.toml` exits 0; `git diff --stat --
docs/demo1a` empty; committed `final_state_counts` equals the pinned literal by direct read.

---
*Phase: 20-read-only-reconciliation-of-origin-main*
*Completed: 2026-09-17*
