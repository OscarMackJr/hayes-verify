---
phase: 18-aa4-reuse-runtime-gap-classification
plan: "08"
subsystem: governance-reconciliation
tags: [gap-closure, code-review-correction, cr-02, mutation-testing, set-aggregation]

requires:
  - phase: 18-aa4-reuse-runtime-gap-classification
    plan: "01"
    provides: "The fourteen-row declared reuse matrix and its writer, whose row_inputs this plan corrects"
  - phase: 18-aa4-reuse-runtime-gap-classification
    plan: "02"
    provides: "The M18-01..M18-13 mutation-kill harness and 18-MUTATION-LEDGER.md this plan extends with M18-29/M18-30"
provides:
  - "src/hayes_verify/demo0_component_reuse_matrix.py: carrier_facts, frozen_binding_facts_over_set and aggregate_carrier_inputs -- every governance-relevant fact on a reuse row is now derived from every declared carrier, never discovered_paths[0] alone (closes 18-REVIEW.md CR-02)"
  - "schemas/demo0_component_reuse_matrix.schema.json: carrier_facts required on every component; path required on every frozen_binding_facts entry"
  - "tests/test_demo0_component_reuse_matrix.py and tests/test_demo0_component_reuse_matrix_mutation_kills.py: three new tests and two new mutants (M18-29, M18-30) making the set-aggregation load-bearing"
  - "generated/demo/demo_0_component_reuse_matrix.json re-derived through its own writer; all fourteen classifications/arms measured byte-identical to the pre-fix artifact"
  - "18-RECONCILIATION-DECISIONS.md: '## CR-2 correction' section with the measured before/after"
affects: [19-outputs-tooling-guarantees-the-terminal-gate]

actuals:
  tokens: 13974
  tasks: 3
  commits: 3
  plan_head_before: d02adcfd45

tech-stack:
  added: []
  patterns:
    - "A cardinality=set declaration is aggregated over every declared carrier via a pure function (aggregate_carrier_inputs) fed by a carrier-fact list (carrier_facts) -- never reduced to discovered_paths[0] -- with the writer's own _semantic_contradictions re-deriving the conjunction/disjunction from the row's own recorded carrier_facts and refusing a record whose stored scalar disagrees"
    - "A mutation-kill registry pre-existing since plan 18-02 (M18-02, which forces the already-derived carrier_authority_admitted input) cannot catch a defect in how that input is COMPUTED -- a new mutant class ('aggregation') was needed to make the computation itself load-bearing, not just the predicate's consumption of it"

key-files:
  created: []
  modified:
    - src/hayes_verify/demo0_component_reuse_matrix.py
    - schemas/demo0_component_reuse_matrix.schema.json
    - tests/test_demo0_component_reuse_matrix.py
    - tests/test_demo0_component_reuse_matrix_schema.py
    - tests/test_demo0_component_reuse_matrix_mutation_kills.py
    - generated/demo/demo_0_component_reuse_matrix.json
    - .planning/phases/18-aa4-reuse-runtime-gap-classification/18-MUTATION-LEDGER.md
    - .planning/phases/18-aa4-reuse-runtime-gap-classification/18-RECONCILIATION-DECISIONS.md

key-decisions:
  - "[Rule 3 - Blocking] Pulled the artifact regeneration (Task 3's own declared action) forward to the end of Task 2, because Task 2's own new/updated tests read the committed artifact from disk (_committed_matrix()/GENERATED_MATRIX_PATH, and the schema test's module-level _BASE_RECORD snapshot) and cannot pass without it already carrying carrier_facts. The CLI was run once; Task 3 measured its diff and wrote the reconciliation record against that same regeneration rather than regenerating a second time. The artifact stayed uncommitted until Task 3's own commit, so each task's commit still contains only its own declared files."
  - "carrier_classification for a diverging set is the first NON-ADMITTED carrier's classification in sorted path order (falling back to the first carrier's classification when all are admitted) -- the worst-case reading a governance question demands, matching the plan's own behavior specification and its acceptance-criteria example exactly."
  - "aggregate_carrier_inputs sorts its own facts argument by path internally (rather than trusting the caller to pre-sort), so the 'first non-admitted carrier in sorted order' rule holds even if fed an out-of-order synthetic fixture -- this is a defensive strengthening beyond the plan's literal text, verified against the plan's own acceptance-criteria one-liner."

requirements-completed: [REUSE-01]

coverage:
  - id: D1
    description: "row_inputs, build_component_reuse_matrix and _semantic_contradictions derive every governance-relevant fact (carrier_classification, carrier_authority_admitted, aa4_governed_surface, hard_bound_to_frozen_target) from every declared carrier via carrier_facts/frozen_binding_facts_over_set/aggregate_carrier_inputs, never from discovered_paths[0] alone (closes CR-02)"
    requirement: REUSE-01
    verification:
      - kind: unit
        ref: "tests/test_demo0_component_reuse_matrix.py#test_a_set_cardinality_row_derives_every_declared_carrier"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_component_reuse_matrix.py#test_a_non_first_carrier_alone_changes_the_row_inputs"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_component_reuse_matrix.py#test_every_row_classification_equals_the_predicate_applied_to_its_own_inputs"
        status: pass
    human_judgment: false
  - id: D2
    description: "A row whose stored aggregate disagrees with its own recorded carrier_facts is refused by the writer -- the negative control proving the new _semantic_contradictions checks fire rather than merely existing"
    requirement: REUSE-01
    verification:
      - kind: unit
        ref: "tests/test_demo0_component_reuse_matrix.py#test_a_row_whose_aggregate_disagrees_with_its_carriers_is_refused"
        status: pass
    human_judgment: false
  - id: D3
    description: "Two new mutants (M18-29: row_inputs reduced to discovered_paths[0]; M18-30: carrier_authority_admitted computed with any() instead of all()) make the set-aggregation load-bearing, each with a verbatim observed-RED line pasted into 18-MUTATION-LEDGER.md"
    requirement: REUSE-01
    verification:
      - kind: unit
        ref: "tests/test_demo0_component_reuse_matrix_mutation_kills.py#test_every_declared_mutant_is_killed_by_its_named_control[M18-29]"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_component_reuse_matrix_mutation_kills.py#test_every_declared_mutant_is_killed_by_its_named_control[M18-30]"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_runtime_gap_matrix_mutation_kills.py#test_the_mutation_ledger_matches_both_registries"
        status: pass
    human_judgment: false
  - id: D4
    description: "generated/demo/demo_0_component_reuse_matrix.json re-derived through hayes_verify.demo0_component_reuse_matrix's own CLI (never hand-edited); all fourteen (spec_item, classification, precedence_arm) triples measured byte-identical to the pre-fix artifact; the before/after recorded in 18-RECONCILIATION-DECISIONS.md"
    requirement: REUSE-01
    verification:
      - kind: other
        ref: "./.venv/Scripts/python.exe -m hayes_verify.demo0_component_reuse_matrix -- exit 0; classification/arm triples measured identical before/after (see Measured Results)"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_component_reuse_matrix.py#test_the_matrix_is_reproducible_and_deterministically_ordered"
        status: pass
    human_judgment: false
  - id: D5
    description: "The Phase 18 interpreter-binding gate stays green with 18-08-PLAN.md and 18-09-PLAN.md inside its scan surface"
    requirement: REUSE-01
    verification:
      - kind: unit
        ref: "tests/test_demo0_component_reuse_matrix.py#test_no_phase_eighteen_plan_invokes_a_bare_python"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_component_reuse_matrix.py#test_every_phase_eighteen_document_is_reached_by_the_scanner"
        status: pass
    human_judgment: false

duration: ~50 min
completed: 2026-09-13
status: complete
---

# Phase 18 Plan 08: CR-02 Set-Aggregation Gap Closure Summary

**Closed `18-REVIEW.md` CR-02: `demo0_component_reuse_matrix.py`'s `row_inputs` now derives
`carrier_classification`, `carrier_authority_admitted`, `aa4_governed_surface` and
`hard_bound_to_frozen_target` from every declared carrier of a `cardinality="set"` row via three
new functions (`carrier_facts`, `frozen_binding_facts_over_set`, `aggregate_carrier_inputs`),
never from `discovered_paths[0]` alone -- with two new mutants (`M18-29`, `M18-30`) and a negative
control proving the fix is load-bearing, and the artifact re-derived through its own writer with
all fourteen classifications measured unchanged.**

## Performance

- **Duration:** ~50 min
- **Completed:** 2026-09-13
- **Tasks:** 3
- **Commits:** 3
- **Files modified:** 8 (all `files_modified` from the plan's frontmatter)

## Accomplishments

- **Task 1.** Added `carrier_facts`, `frozen_binding_facts_over_set` and
  `aggregate_carrier_inputs` to `src/hayes_verify/demo0_component_reuse_matrix.py`. `row_inputs`,
  `build_component_reuse_matrix` and `_semantic_contradictions` were rewritten to aggregate over
  every declared carrier instead of `discovered_paths[0]`: `carrier_authority_admitted` is the
  conjunction over the set, `aa4_governed_surface` the disjunction, `hard_bound_to_frozen_target`
  true if any carrier hits `FROZEN_TARGET_TOKENS`, and `carrier_classification` the first
  non-admitted carrier's classification in sorted path order. `_semantic_contradictions` gained
  four new checks that re-derive the conjunction/disjunction from a row's own recorded
  `carrier_facts` and refuse a record that disagrees, plus a `carrier_facts`-paths-equal-
  `sorted(discovered_paths)` check and a frozen-fact-path-membership check. Confirmed the built
  record's fourteen classifications/arms are unchanged from the committed artifact (probe run to a
  throwaway path, never over the committed one), and that
  `src/hayes_verify/demo0_runtime_gap_matrix.py` was not opened.
- **Task 2.** Updated `test_every_row_classification_equals_the_predicate_applied_to_its_own_inputs`
  to re-derive `carrier_authority_admitted` from the row's own `carrier_facts` conjunction rather
  than trust the stored scalar. Added `test_a_set_cardinality_row_derives_every_declared_carrier`,
  `test_a_non_first_carrier_alone_changes_the_row_inputs` (feeding `aggregate_carrier_inputs` a
  synthetic three-carrier set proving the last-sorting member alone moves all four aggregates --
  the test CR-02 said no test performed) and
  `test_a_row_whose_aggregate_disagrees_with_its_carriers_is_refused` (the negative control on the
  new contradiction checks). Added `carrier_facts_entry` schema negative controls (nested-object
  and per-field missing-required cases) and a `frozen_binding_facts_entry.path` missing-field
  case. Added mutants `M18-29` (`row_inputs` reduced to `discovered_paths[0]`) and `M18-30`
  (`aggregate_carrier_inputs` with `any()` in place of `all()`), both genuinely observed RED via
  `observe_red` and pasted verbatim into `18-MUTATION-LEDGER.md`, with a paragraph explaining why
  the pre-existing `M18-02` could not have caught CR-02 (it exercises the predicate's consumption
  of an already-computed input, not how that input is computed). `test_every_real_row_confirms_
  identity` was updated the same way as the sibling test file. [Rule 3 deviation: the artifact was
  regenerated at the end of this task to unblock these tests' own read of the committed record --
  see Deviations.]
- **Task 3.** Confirmed the regeneration from Task 2 via `git diff`: every row gained
  `carrier_facts`, every `frozen_binding_facts` entry gained a `path`, and all fourteen
  `(spec_item, classification, precedence_arm)` triples are byte-identical before and after.
  Measured every prediction in the plan's own `<pre_registered_measurements>` block and confirmed
  each: the one `cardinality="set"` row and twelve single-carrier rows; item 4's three carriers'
  classifications/admissions; no classification/arm moved; the seven rows carrying frozen-binding
  facts with their exact counts; total `carrier_facts` count of 15. Appended `## CR-2 correction --
  set-cardinality rows aggregated over every carrier (2026-09-13)` to
  `18-RECONCILIATION-DECISIONS.md` below every existing section, editing none of them (0 deleted
  lines), recording what was wrong, what it was corrected to, item 4's before/after row, the
  measured fourteen-row match, both mutants' observed RED, and the interpreter-binding gate's true
  history (measured red at plan time on one line of `18-VERIFICATION.md`, repaired by the
  orchestrator at commit `54d882140a`, not by this plan). Confirmed
  `src/hayes_verify/demo0_runtime_gap_matrix.py` and `18-CHECKPOINT-D18-15.md` are both
  byte-unchanged.

## Measured Results

**Item 4's carrier facts (measured, matching the plan's own pre-registration exactly):**

| Carrier | Classification | Authority admitted | AA4 governed surface |
|---|---|---|---|
| `src/hayes_verify/evaluator_families/github_branch_policy.py` | CANDIDATE | False | False |
| `src/hayes_verify/evaluator_families/github_security_monitoring.py` | CANDIDATE | False | False |
| `src/hayes_verify/pilots/github_collectors.py` | PUBLISHED | True | False |

Aggregated: `carrier_authority_admitted=False` (conjunction), `aa4_governed_surface=False`
(disjunction), `hard_bound_to_frozen_target=False`, `carrier_classification=CANDIDATE` (first
non-admitted, sorted). Item 4's classification (`BLOCKED_PENDING_AUTHORITY`) and arm
(`AUTHORITY_BLOCKED`) are unchanged from the pre-fix artifact.

**All fourteen rows' classification/arm triples: byte-identical before and after this plan.**
`REUSE_AS_IS` 3, `GENERALIZE` 2, `REFERENCE_PATTERN_ONLY` 4, `BLOCKED_PENDING_AUTHORITY` 5,
`SUPERSEDED` 0, `NOT_RELEVANT_TO_DEMO` 0 -- exactly the plan's own pre-registered prediction,
measured directly via a before/after `git show HEAD:...` diff (see
`18-RECONCILIATION-DECISIONS.md`'s `## CR-2 correction` section for the full comparison).

**Rows gaining frozen-binding facts (each gained a `path` key, none added or lost):** item 1 (6),
item 2 (1), item 3 (1), item 5 (2), item 6 (3), item 8 (6), item 11 (1) -- matching the
pre-registration exactly.

**Total `carrier_facts` entries across all fourteen rows: 15** (twelve single-carrier rows + item
4's three carriers + item 13's zero, the one genuinely absent component).

**Two mutants, both genuinely observed RED:**

```
M18-29: AssertionError: expected 3 carrier_facts entries, got ({'path': 'src/hayes_verify/evaluator_families/github_branch_policy.py', 'classification': 'CANDIDATE', 'authority_admitted': False, 'aa4_governed_surface': False},)
M18-30: AssertionError: expected BLOCKED_PENDING_AUTHORITY, got {'classification': 'REUSE_AS_IS', 'arm': 'UNMODIFIED_AGAINST_NON_AA4_TARGET', 'rationale': 'no authority block, reuse-context relevant, a real carrier, not design-value-only, not hard-bound to the frozen target'}
```

**Final plan-level verification (all named test files together):**

```
229 passed in 141.92s (0:02:21)
```

## Task Commits

1. **Task 1: Derive every row's governance facts from every declared carrier** --
   `f8c1296f6f` (fix)
2. **Task 2: The tests and the two mutants that make the aggregation load-bearing** --
   `b79bff79ec` (test) -- also carries the pulled-forward artifact regeneration on disk
   (uncommitted at this point; committed by Task 3)
3. **Task 3: Re-derive the artifact through its own writer and record the measured outcome** --
   `fe7297c23c` (fix)

## Files Created/Modified

- `src/hayes_verify/demo0_component_reuse_matrix.py` -- `carrier_facts`,
  `frozen_binding_facts_over_set`, `aggregate_carrier_inputs`; `row_inputs`,
  `build_component_reuse_matrix`, `_semantic_contradictions` rewritten to aggregate over every
  declared carrier
- `schemas/demo0_component_reuse_matrix.schema.json` -- `carrier_facts` required per component;
  `path` required on every `frozen_binding_facts` entry
- `tests/test_demo0_component_reuse_matrix.py` -- updated predicate test, three new tests
- `tests/test_demo0_component_reuse_matrix_schema.py` -- `carrier_facts_entry` negative controls
- `tests/test_demo0_component_reuse_matrix_mutation_kills.py` -- `M18-29`, `M18-30` and their
  killers; `_MUTANTS` id assertion made explicit and non-contiguous; `test_every_real_row_confirms_
  identity` updated
- `generated/demo/demo_0_component_reuse_matrix.json` -- re-derived through the module's own CLI
- `.planning/phases/18-aa4-reuse-runtime-gap-classification/18-MUTATION-LEDGER.md` -- `## Component
  reuse matrix -- CR-2 set aggregation (plan 18-08)` section appended
- `.planning/phases/18-aa4-reuse-runtime-gap-classification/18-RECONCILIATION-DECISIONS.md` --
  `## CR-2 correction` section appended, 0 deleted lines

## Decisions Made

See `key-decisions` in frontmatter. Most consequential: pulling the artifact regeneration forward
from Task 3 to the end of Task 2 (a Rule 3 blocking-issue auto-fix, disclosed below), because
Task 2's own tests read the committed artifact from disk and cannot exercise `carrier_facts`
without it already present. No second CLI invocation was needed; Task 3 measured its diff and
wrote the reconciliation record against that same regeneration.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 3 - Blocking] Pulled Task 3's artifact regeneration forward to unblock Task 2's own tests**
- **Found during:** Task 2, running its own `<verify>` command for the first time
- **Issue:** `tests/test_demo0_component_reuse_matrix_schema.py`'s module-level `_BASE_RECORD` is a
  snapshot of the committed `generated/demo/demo_0_component_reuse_matrix.json` taken at import
  time, and `tests/test_demo0_component_reuse_matrix.py`'s new/updated tests read the same
  committed record via `_committed_matrix()`. Both require the artifact already carrying
  `carrier_facts`, which only exists after Task 3's own declared regeneration action runs. Running
  Task 2's verify command before that regeneration produced 14 genuine schema-validation failures
  (`'carrier_facts' is a required property`, etc.) -- not a code defect, a plan-ordering
  dependency between Task 2's declared file scope and Task 3's declared action.
- **Fix:** Ran `./.venv/Scripts/python.exe -m hayes_verify.demo0_component_reuse_matrix` (exit 0)
  at the end of Task 2, before Task 2's own verify gate, leaving the regenerated artifact
  uncommitted (Task 2's own commit stages only its four declared files: the three test files and
  `18-MUTATION-LEDGER.md`). Task 3 then performed its own remaining declared action -- measuring
  the diff and writing the `18-RECONCILIATION-DECISIONS.md` section -- against this same
  regeneration, and committed the artifact together with the reconciliation record as Task 3's own
  atomic commit. The module's CLI was invoked exactly once across both tasks.
- **Files modified:** `generated/demo/demo_0_component_reuse_matrix.json` (regenerated on disk
  during Task 2's completion, committed in Task 3)
- **Verification:** Task 2's full verify command (`97 passed`) and Task 3's full verify command
  (`119 passed`) both ran clean after this fix; `git show --name-status` on each task's own commit
  lists only that task's own declared files.
- **Commit:** the regeneration's file-content effect lands in `fe7297c23c` (Task 3); the tests that
  needed it are in `b79bff79ec` (Task 2).

---

**Total deviations:** 1 (Rule 3, blocking). **Impact:** No scope creep and no premature narration
of Task 3's own measurement work -- the regeneration was mechanical (running the module's already-
correct CLI), and Task 3 still performed its full declared diff-measurement and reconciliation-
record work, just against a regeneration that had already landed on disk one task earlier than
strictly numbered.

## Known Stubs

None. Every command quoted in this SUMMARY was run this session with the bound interpreter
(`./.venv/Scripts/python.exe`), and every measured figure (carrier facts, classification triples,
observed-RED tracebacks) is pasted verbatim from a real run.

## Threat Flags

None beyond what `18-08-PLAN.md`'s own `<threat_model>` already registers (T-18-80 through
T-18-8A, all `mitigate`/`accept` with a named enforcing check or an explicit acceptance rationale,
each now created and passing -- T-18-80/T-18-81/T-18-82 via the new tests and mutants, T-18-83 via
the new `_semantic_contradictions` checks and their negative control, T-18-84 via the schema's
`additionalProperties: false` and its negative control, T-18-85 via the artifact re-derivation
through the module's own CLI, T-18-86/T-18-87 via the `git diff --quiet` acceptance criteria that
ran clean throughout, T-18-89 via the explicit-paths commits audited with `git show --name-status`
after each one).

## Issues Encountered

None beyond the Task 2/Task 3 ordering dependency documented above as a deviation.

## User Setup Required

None -- no external service configuration required.

## Next Phase Readiness

- `18-REVIEW.md`'s CR-02 (Critical) is closed: every governance-relevant fact on a reuse row is
  now derived from every declared carrier, with a named test and mutant proving it is load-bearing.
- `18-REVIEW.md`'s CR-01 was already closed by the developer-authorized correction recorded in
  `18-RECONCILIATION-DECISIONS.md`'s `## CR-1 correction` section (prior to this plan).
- The five Warnings and one Info in `18-REVIEW.md` remain open, disclosed as debt in both
  `18-RECONCILIATION-DECISIONS.md` sections; none is blocking.
- `18-CHECKPOINT-D18-15.md`'s developer ruling and `src/hayes_verify/demo0_runtime_gap_matrix.py`
  (the wave-3 pre-registered yardstick) are both byte-unchanged throughout this plan.
- The Phase 18 interpreter-binding gate is green with `18-08-PLAN.md` and `18-09-PLAN.md` inside
  its scan surface.
- No blocker to proceeding to plan `18-09` or Phase 19.

---
*Phase: 18-aa4-reuse-runtime-gap-classification*
*Completed: 2026-09-13*

## Self-Check: PASSED

- FOUND: `src/hayes_verify/demo0_component_reuse_matrix.py`
- FOUND: `schemas/demo0_component_reuse_matrix.schema.json`
- FOUND: `generated/demo/demo_0_component_reuse_matrix.json`
- FOUND: `tests/test_demo0_component_reuse_matrix.py`
- FOUND: `tests/test_demo0_component_reuse_matrix_schema.py`
- FOUND: `tests/test_demo0_component_reuse_matrix_mutation_kills.py`
- FOUND: `.planning/phases/18-aa4-reuse-runtime-gap-classification/18-MUTATION-LEDGER.md`
- FOUND: `.planning/phases/18-aa4-reuse-runtime-gap-classification/18-RECONCILIATION-DECISIONS.md`
- FOUND commit: `f8c1296f6f` (Task 1)
- FOUND commit: `b79bff79ec` (Task 2)
- FOUND commit: `fe7297c23c` (Task 3)
- Re-ran the plan-level `<verification>` command at self-check time: `229 passed in 141.92s`
- `git diff --quiet -- src/hayes_verify/demo0_runtime_gap_matrix.py` exits 0
- `git diff --quiet -- .planning/phases/18-aa4-reuse-runtime-gap-classification/18-CHECKPOINT-D18-15.md` exits 0
- `git diff --quiet -- .planning/phases/18-aa4-reuse-runtime-gap-classification/18-VERIFICATION.md` exits 0
