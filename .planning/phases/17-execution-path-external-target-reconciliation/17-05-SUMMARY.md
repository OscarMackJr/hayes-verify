---
phase: 17-execution-path-external-target-reconciliation
plan: 05
subsystem: governance-tooling
tags: [jsonschema, negative-controls, ref-resolution, pytest]

# Dependency graph
requires:
  - phase: 17-execution-path-external-target-reconciliation
    plan: 17-02
    provides: >-
      schemas/demo0_execution_path_reconciliation.schema.json,
      generated/demo/demo_0_execution_path_reconciliation.json, ANSWER_VALUES,
      SECTION_7_CONDITION_KEYS, BYTE_IDENTITY_STATES
  - phase: 17-execution-path-external-target-reconciliation
    plan: 17-03
    provides: >-
      candidate_delta, wave2d_publication_divergence blocks and their schema additions,
      PUBLICATION_IDENTICAL/PUBLICATION_DIFFERENT/ABSENT_AT_COMMIT/ABSENT_ON_DISK
  - phase: 17-execution-path-external-target-reconciliation
    plan: 17-04
    provides: >-
      schemas/demo0_external_target_criteria.schema.json,
      generated/demo/demo_0_external_target_criteria.json, NOT_AUTHORIZED_NAMES,
      EXTERNAL_TARGET_CLASS_BLOCKED
provides:
  - "tests/test_demo0_execution_path_reconciliation_schema.py (new): four schema-walking helpers
    reproduced from test_demo0_authority_record_schema.py, extended with $ref resolution over
    $defs/citation, $defs/citations_array and $defs/gap_item; ~52 derived
    additionalProperties:false locations and ~40 derived enum leaves, each with a passing negative
    control; ten named invariant controls (D17-01, D17-06, D17-09, D17-10, D17-11, D17-12); every
    schema enum compared against its running module constant"
  - "tests/test_demo0_external_target_criteria_schema.py (new): reuses the Task 1 file's four
    walking helpers by basename (no second copy); five derived object locations and two derived
    enum leaves, each with a negative control; eleven named invariant controls (D17-13, D17-14,
    D17-15, TGT-01); both schema enums compared against their running module constants"
affects: [17-06, Phase 19]

# Actuals (#2632)
actuals:
  tokens: 6012
  tasks: 2
  commits: 2
plan_head_before: 0f1ebf072dbfa863b47dd636f0b3ebff18bf00cb

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "The schema-walking helpers only follow a type:object node's own `properties` and a
      type:array node's own `items` -- they never descend into allOf/if/then/else. This is what
      correctly and automatically excludes the fifteen applicator-branch object locations the
      EXEC schema carries (nested if/then subschemas inside allOf), rather than requiring a
      separate exclusion list: an applicator branch is never reached by the walk in the first
      place, so it is never mistaken for a closeable gap"
    - "$ref resolution (_resolve) only follows a pure {\"$ref\": ...} node -- a node carrying
      sibling keys alongside $ref is left alone, matching this schema's own convention (17-02's
      disclosed deviation: Draft 2020-12 does not merge $ref-plus-siblings, so this schema never
      uses that shape)"
    - "Every negative-control fixture is a fresh deep copy of the real committed artifact
      (_valid()), never a hand-built stand-in -- so every mutation starts from a record already
      proven to validate, isolating exactly one broken invariant per test"

key-files:
  created:
    - tests/test_demo0_execution_path_reconciliation_schema.py
    - tests/test_demo0_external_target_criteria_schema.py

key-decisions:
  - "Applicator subschemas (if/then/else nested in allOf) are excluded from the derived
    additionalProperties:false enumeration by construction, not by a post-hoc filter: the walker
    only recurses through `properties` (of a type:object node) and `items` (of a type:array
    node), so the fifteen if/then branches this schema carries are never visited and never
    misclassified as closeable gaps. The six if/then/else invariants those branches express
    (demo_ready/shortfall polarity, generic_cli_demo_ready/published_gap polarity, byte-identity
    state agreement, candidate_delta.feeds_published_conclusion) are each exercised by a named
    test instead"
  - "The vacuous-derivation floor for the enum walk is set per schema rather than copied verbatim
    from the precedent (>=8 for EXEC, matching its many repeated citation/state enums; >=2 for
    TGT, which has only two closed enums by design) -- a fixed floor from a different, larger
    schema would either under-constrain or, for the smaller TGT schema, be an unmeetable
    assertion unrelated to genuine vacuity"
  - "Task 2 reuses Task 1's four schema-walking helpers by basename import rather than
    reproducing them a second time, since neither schema-specific behaviour (the TGT schema has
    no $defs, so _resolve is a no-op there) required a divergent implementation"

requirements-completed: []

coverage:
  - id: D1
    description: "Every additionalProperties:false object location and every enum leaf in the
      EXEC schema is enumerated by walking the schema itself (with $ref resolution), and each has
      a negative control that is observed rejecting"
    requirement: EXEC-01
    verification:
      - kind: unit
        ref: "tests/test_demo0_execution_path_reconciliation_schema.py#test_an_unknown_key_is_rejected_inside_every_nested_object"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_execution_path_reconciliation_schema.py#test_an_out_of_vocabulary_value_is_rejected_for_every_closed_enum"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_execution_path_reconciliation_schema.py#test_a_missing_required_field_is_rejected"
        status: pass
    human_judgment: false
  - id: D2
    description: "The same derived enumeration and one negative control per constraint exist for
      the TGT schema"
    requirement: TGT-01
    verification:
      - kind: unit
        ref: "tests/test_demo0_external_target_criteria_schema.py#test_an_unknown_key_is_rejected_inside_every_nested_object"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_external_target_criteria_schema.py#test_an_out_of_vocabulary_value_is_rejected_for_every_closed_enum"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_external_target_criteria_schema.py#test_a_missing_required_field_is_rejected"
        status: pass
    human_judgment: false
  - id: D3
    description: "The EXEC schema rejects five/seven answers, an empty citations list, a
      citation ref breaking its kind's pattern, a non-demo-ready answer with a null shortfall, a
      true generic_cli_demo_ready alongside a non-empty published gap, a not-ready conclusion
      with an empty gap, a section 7 condition outside 1..10, a resolved pre_milestone_identity,
      a feeding candidate_delta, and an unknown divergence state"
    requirement: EXEC-02
    verification:
      - kind: unit
        ref: "tests/test_demo0_execution_path_reconciliation_schema.py#test_five_or_seven_answers_are_rejected"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_execution_path_reconciliation_schema.py#test_an_empty_citation_list_is_rejected"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_execution_path_reconciliation_schema.py#test_a_citation_breaking_its_kind_pattern_is_rejected"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_execution_path_reconciliation_schema.py#test_a_non_demo_ready_answer_without_a_shortfall_is_rejected"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_execution_path_reconciliation_schema.py#test_a_demo_ready_conclusion_with_a_gap_is_rejected"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_execution_path_reconciliation_schema.py#test_a_not_ready_conclusion_with_an_empty_gap_is_rejected"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_execution_path_reconciliation_schema.py#test_a_section_seven_condition_outside_one_to_ten_is_rejected"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_execution_path_reconciliation_schema.py#test_a_resolved_pre_milestone_identity_is_rejected"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_execution_path_reconciliation_schema.py#test_a_candidate_delta_feeding_the_conclusion_is_rejected"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_execution_path_reconciliation_schema.py#test_an_unknown_divergence_state_is_rejected"
        status: pass
    human_judgment: false
  - id: D4
    description: "The TGT schema rejects seven/nine criteria, a criterion carrying a verdict key,
      a named candidate, a class other than BLOCKED, an empty class reason, three/five exclusion
      entries, a duplicated or unknown excluded name, a malformed roadmap citation, an admitted
      roadmap document, and criteria_evaluated true"
    requirement: TGT-01
    verification:
      - kind: unit
        ref: "tests/test_demo0_external_target_criteria_schema.py#test_seven_or_nine_criteria_are_rejected"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_external_target_criteria_schema.py#test_a_criterion_carrying_a_verdict_is_rejected"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_external_target_criteria_schema.py#test_a_candidate_is_rejected"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_external_target_criteria_schema.py#test_a_class_other_than_blocked_is_rejected"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_external_target_criteria_schema.py#test_an_empty_class_reason_is_rejected"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_external_target_criteria_schema.py#test_three_or_five_exclusion_entries_are_rejected"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_external_target_criteria_schema.py#test_a_duplicate_or_unknown_excluded_name_is_rejected"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_external_target_criteria_schema.py#test_a_roadmap_citation_of_the_wrong_form_is_rejected"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_external_target_criteria_schema.py#test_an_admitted_roadmap_document_is_rejected"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_external_target_criteria_schema.py#test_a_criteria_evaluated_true_is_rejected"
        status: pass
    human_judgment: false
  - id: D5
    description: "Every schema enum equals the running module constant it was transcribed from"
    verification:
      - kind: unit
        ref: "tests/test_demo0_execution_path_reconciliation_schema.py#test_the_schema_enums_match_the_module_constants"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_external_target_criteria_schema.py#test_the_criteria_schema_enums_match_the_module_constants"
        status: pass
    human_judgment: false
  - id: D6
    description: "No negative control was accepted by either schema; no schema tightening was
      required, and both committed artifacts still validate with 0 errors"
    verification:
      - kind: unit
        ref: "tests/test_demo0_execution_path_reconciliation_schema.py#test_a_well_formed_reconciliation_validates"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_external_target_criteria_schema.py#test_a_well_formed_criteria_record_validates"
        status: pass
    human_judgment: false

# Metrics
duration: 45min
completed: 2026-09-12
status: complete
---

# Phase 17 Plan 05: Execution Path & External Target Schema Negative Controls Summary

**Two schema-walking test files (148 tests combined) deriving every additionalProperties:false
location and enum leaf from the schemas themselves, each proven to reject on first measurement --
no schema tightening was needed for either schema**

## Performance

- **Duration:** ~45 min
- **Tasks:** 2
- **Files modified:** 2 created, 0 modified

## Accomplishments

- Built `tests/test_demo0_execution_path_reconciliation_schema.py`: reproduced
  `test_demo0_authority_record_schema.py`'s four schema-walking helpers
  (`_nested_object_locations`, `_enum_locations`, `_schema_node_at`, `_container_at`) fresh, adding
  `_resolve` for `$ref` resolution over this schema's `$defs/citation`, `$defs/citations_array` and
  `$defs/gap_item` -- the authority record schema has no `$defs`, so this extension did not exist
  in the precedent to copy. `_valid()` is a fresh deep copy of the real committed artifact on every
  call, never a hand-built fixture.
- The walk derived **52 nested `additionalProperties:false` object locations** and **37 enum
  leaves** from the EXEC schema, each parametrized into its own negative control
  (`test_an_unknown_key_is_rejected_inside_every_nested_object`,
  `test_an_out_of_vocabulary_value_is_rejected_for_every_closed_enum`,
  `test_a_missing_required_field_is_rejected`) -- all observed rejecting.
- Ten named invariant controls added, covering D17-01 (`pre_milestone_identity` pinned
  `UNRESOLVED`), D17-06 (empty citations, malformed citation-kind patterns), D17-09/D17-11 (five/
  seven answers, section 7 condition range), D17-10 (`candidate_delta.feeds_published_conclusion`
  pinned `false`), D17-12 (`demo_ready`/`shortfall` polarity, `generic_cli_demo_ready`/
  `published_gap` polarity both directions), and an unknown Wave 2D divergence state. A final test
  compares every EXEC schema enum (`answer`, `demo_ready_value`, `state` in both
  `tracked_byte_identity` and `wave2d_publication_divergence`, `section_7_conditions`) against its
  running module constant (`ANSWER_VALUES`, `BYTE_IDENTITY_STATES`, the four divergence-state
  constants, `SECTION_7_CONDITION_KEYS`) rather than a retyped copy.
- **Applicator subschemas excluded by construction, disclosed in the module docstring.** The walker
  only follows a `type: object` node's own `properties` and a `type: array` node's own `items` --
  it never descends into `allOf`/`if`/`then`/`else`. This is exactly why the fifteen `if`/`then`
  branches this schema carries (nested inside `allOf`, e.g.
  `$.properties.answers.items.allOf[0].if`) are never visited by the walk and never mistaken for a
  closeable gap: closing one would reject every sibling property not named inside that one
  conditional branch, corrupting validation of the whole object rather than tightening it. The six
  if/then/else invariants those branches express are each exercised by a named test instead (listed
  above), not left unchecked.
- Built `tests/test_demo0_external_target_criteria_schema.py`, importing the four walking helpers
  from the Task 1 file by basename (no second copy of the same helper in a third file, per this
  plan's own instruction). The walk derived **5 nested object locations**
  (`spec_source`, `criteria.[0]`, `not_authorized_by_roadmap_mention.[0]`, `roadmap_document`,
  `no_contact`) and **2 enum leaves** (`name`, `roadmap_document.classification`) -- the vacuous-
  derivation floor for this test was set to `>= 2` rather than the Task 1 file's `>= 8`, since this
  schema has only two closed enums by design (most of its structure is `const`-pinned, not
  enum-vocabularied).
- Eleven named invariant controls added, covering D17-13 (seven/nine criteria, a criterion
  carrying a `status`/`met`/`result` verdict key, `criteria_evaluated` set `true`), TGT-01 (a named
  candidate), D17-15 (`external_target_class` other than `BLOCKED`, an empty class reason), and
  D17-14 (three/five exclusion entries, a duplicated or unknown excluded name, a roadmap citation
  missing its line number/naming the wrong file/carrying a quoted excerpt, an admitted roadmap
  document). A final test compares the `name` enum against `NOT_AUTHORIZED_NAMES` and the
  `external_target_class` const against `EXTERNAL_TARGET_CLASS_BLOCKED`.
- **No schema tightening was required for either schema.** Every derived and every named negative
  control was observed rejecting on first measurement; both committed artifacts still validate
  with 0 errors (confirmed by `test_a_well_formed_reconciliation_validates` and
  `test_a_well_formed_criteria_record_validates`, both of which validate the real committed JSON,
  not a synthetic stand-in).
- Combined run: `tests/test_demo0_execution_path_reconciliation_schema.py` (119 tests) +
  `tests/test_demo0_external_target_criteria_schema.py` (29 tests) -- **148 passed, 0 failed**.
  Full
  `tests/test_demo0_*.py` sweep (17 files, up from 15) run twice: the first run showed one failure
  in `tests/test_demo0_control_support_matrix.py::test_candidate_isolation_holds` (unrelated Phase
  16 file), traced to this plan's own Task 2 commit landing mid-run and advancing `git HEAD` between
  that test's two in-process matrix builds (its `hayes_verify_commit` field reads live `git`
  state); re-run of that one test in isolation passed immediately (31.23s), and a second full sweep
  with no concurrent commits confirmed **572 passed, 0 failed** in 386.28s. Not a code defect; see
  Issues Encountered.

## Task Commits

Each task was committed atomically:

1. **Task 1: Tracer - derived negative controls for the execution-path reconciliation schema** -
   `a03204128c` (test)
2. **Task 2: Derived negative controls for the external-target criteria schema** - `5886e302f0`
   (test)

**Tracer feedback gate:** Task 1's `<verify>` carries only `<automated>` entries (no
`<human-check>`), `workflow.human_verify_mode` is unset (default `end-of-phase`), and this session
is interactive, not auto-chained (`workflow._auto_chain_active: false` in `.planning/config.json`).
Per the executor's own precedence chain (row 3), the tracer `<verify>` was re-run end-to-end after
Task 1's commit (119 passed) and expansion into Task 2 proceeded without a synthesized checkpoint.

## Files Created/Modified

- `tests/test_demo0_execution_path_reconciliation_schema.py` - 119 tests: four schema-walking
  helpers (with `$ref` resolution), generic derived controls, ten named invariant controls, the
  enum-vs-module-constant control
- `tests/test_demo0_external_target_criteria_schema.py` - 29 tests: reuses the Task 1 file's
  helpers by basename, generic derived controls, eleven named invariant controls, the
  enum-vs-module-constant control

No schema file was modified -- neither `schemas/demo0_execution_path_reconciliation.schema.json`
nor `schemas/demo0_external_target_criteria.schema.json` changed, since no negative control was
accepted by either.

## Decisions Made

- Applicator subschemas (`if`/`then`/`else` nested in `allOf`) are excluded from the derived
  `additionalProperties:false` enumeration by construction (the walker only recurses through
  `properties`/`items`), not by a post-hoc filter -- disclosed in the module docstring per this
  plan's own instruction, with the six if/then/else invariants those branches express each covered
  by a named test instead.
- The enum-walk's vacuous-derivation floor is set per schema (`>= 8` for EXEC, `>= 2` for TGT)
  rather than copied verbatim from the authority-record precedent, since the two schemas'
  enum-vocabulary surface differs by an order of magnitude by design.
- Task 2 imports Task 1's four schema-walking helpers by basename rather than reproducing them,
  since the TGT schema's lack of `$defs` needed no divergent implementation (`_resolve` is simply
  a no-op there).

## Deviations from Plan

None - plan executed exactly as written. Two message-match corrections were made during
development (matching jsonschema's actual `ValidationError` text for `minItems: 1` and
`maxItems: 0` violations, rather than the generic "is too short"/"is too long" phrasing those two
particular constraint shapes do not produce) -- caught and fixed before either task's commit, not
a deviation from the plan's own requirements.

## Issues Encountered

- The first full `tests/test_demo0_*.py` sweep (17 files) reported one failure --
  `tests/test_demo0_control_support_matrix.py::test_candidate_isolation_holds` -- asserting that
  `matrix_a["hayes_verify_commit"] == matrix_b["hayes_verify_commit"]` across two in-process
  builds. That field reads live `git rev-parse HEAD`, and this plan's Task 2 commit landed on disk
  while the background sweep was mid-run, so `HEAD` genuinely differed between the two builds
  inside that one test. Re-running the same test alone (no concurrent commit) passed in 31.23s; a
  full second sweep with no commits made during it passed cleanly at 572/0/386.28s. This is a
  test-timing artifact of running a live-`git`-reading test suite concurrently with this executor's
  own commits, not a defect in this plan's files, in `test_demo0_control_support_matrix.py`, or in
  either schema -- and it is out of this plan's scope regardless (a Phase 16 file, unrelated to the
  two schema test files this plan created). No code was changed to address it; the second clean
  sweep is the disclosed resolution.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- Every `mitigate` disposition in this plan's own threat register (T-17-34, T-17-35, T-17-36) now
  names a check confirmed present and passing: the derived generic controls plus the ten/eleven
  named invariant controls per schema, and the two enum-vs-module-constant tests.
  `requirements-completed` is deliberately left empty in this SUMMARY's frontmatter, following the
  exact precedent 17-01 through 17-04 set: per this plan's binding constraint against calling
  `requirements.mark-complete` in any form, and because ticking a milestone requirement is a call
  this executor should not make unilaterally mid-phase.
- Both schemas are unchanged from what plans 17-02/17-03/17-04 committed; both committed artifacts
  (`generated/demo/demo_0_execution_path_reconciliation.json`,
  `generated/demo/demo_0_external_target_criteria.json`) are confirmed still validating with 0
  errors under this plan's own controls.
- The Wave 2D baseline (exactly 7 modified tracked paths; untracked paths unchanged in kind) is
  intact aside from this plan's own two new tracked test files; no `.planning/STATE.md`,
  `.planning/ROADMAP.md`, or `.planning/REQUIREMENTS.md` write was made by this plan.
- No blockers for plan 17-06, which holds this phase's one reserved full-suite run.

## Self-Check: PASSED

All created files confirmed present on disk
(`test_demo0_execution_path_reconciliation_schema.py`,
`test_demo0_external_target_criteria_schema.py`); both task commit hashes (`a03204128c`,
`5886e302f0`) confirmed present in `git log --oneline --all`. This SUMMARY's own metadata commit
hash is necessarily not self-referenceable here.

---
*Phase: 17-execution-path-external-target-reconciliation*
*Completed: 2026-09-12*
