---
phase: 18-aa4-reuse-runtime-gap-classification
plan: 02
subsystem: governance-reconciliation
tags: [mutation-testing, jsonschema, draft-2020-12, aa4, reuse-matrix, pure-python]

requires:
  - phase: 18-aa4-reuse-runtime-gap-classification
    plan: "01"
    provides: "hayes_verify.demo0_component_reuse_matrix (derive_component_reuse_state, row_inputs, frozen_binding_facts, the fourteen DECLARED_REUSE_COMPONENTS), the committed generated/demo/demo_0_component_reuse_matrix.json and its schema"
provides:
  - "tests/test_demo0_component_reuse_matrix_mutation_kills.py: thirteen named mutants (M18-01..M18-13) proving every predicate input, all three precedence-ordering pairs, and FROZEN_TARGET_TOKENS are load-bearing"
  - "tests/test_demo0_component_reuse_matrix_schema.py: 51 schema negative controls plus the Python-level citation-ref-pattern enforcement"
  - "tests/test_demo0_component_reuse_matrix.py::test_the_superseded_partition_is_empty_and_stays_empty: the measured, backed SUPERSEDED-partition outcome"
  - ".planning/phases/18-aa4-reuse-runtime-gap-classification/18-MUTATION-LEDGER.md: the pinned mutant table with observed RED for all thirteen mutants"
affects: [19-outputs-tooling-guarantees-the-terminal-gate, 18-03-runtime-gap-criteria]

actuals:
  tokens: 13378
  tasks: 2
  commits: 3

tech-stack:
  added: []
  patterns:
    - "Genuine module-attribute mutation-kill harness (Phase 16/17 shape), applied to a pure predicate function rather than an impure loader"
    - "A killer function is simultaneously an ordinary correctness test (passes unmutated) and a mutation-kill assertion (fails under the swap) -- one function, two roles"
    - "Schema negative controls derived by walking the schema's own required/enum/additionalProperties nodes rather than hand-listing them"

key-files:
  created:
    - tests/test_demo0_component_reuse_matrix_mutation_kills.py
    - tests/test_demo0_component_reuse_matrix_schema.py
  modified:
    - tests/test_demo0_component_reuse_matrix.py
    - .planning/phases/18-aa4-reuse-runtime-gap-classification/18-MUTATION-LEDGER.md

key-decisions:
  - "Deviated from the plan's literal 'input and ordering mutants need no module swap' framing: implemented literally, that framing cannot produce a genuine, non-fabricated RED observation (feeding a correctly-flipped input into the real, correct predicate always returns the real, correct answer). Every mutant instead swaps a real module attribute (derive_component_reuse_state for M18-01..M18-12, frozen_binding_facts for M18-13) with a genuinely broken replacement, reproducing the Phase 16/17 harness shape. Every mutant keeps its plan-mandated identity (one input, one arm pair, or the one constant); only the mechanical means of producing an observable defect changed."
  - "_KILLERS keyed by mutant_id (not by killer-function name, unlike the Phase 16 precedent) -- required by the plan's own acceptance one-liner (set(k._KILLERS)==set(mutant_id for mutant in k._MUTANTS))"
  - "test_a_citation_ref_that_fails_its_pattern_is_rejected exercises the Python-level regex enforcement in _classified_citation, not the JSON schema, because the schema itself declares no per-kind ref pattern (verified by reading the schema in full) -- disclosed in the test file's own module docstring as the one CLAUDE.md-compliant 'named enforcing check' that actually exists for that claim"
  - "M18-13's target is frozen_binding_facts (a genuine swap producing real RED), not FROZEN_TARGET_TOKENS itself -- an honest swap of the constant alone cannot fail against correct code (correct code reacts to it correctly by construction), so it cannot serve as a mutation kill; the standalone killer test still separately performs an honest FROZEN_TARGET_TOKENS=() experiment as a second, always-passing correctness leg"
  - "Ran observe_red for all thirteen mutants (not only the plan's stated minimum of five) and disclosed all thirteen tracebacks in the ledger, for stronger compliance with the plan's own must_haves truth wording"

requirements-completed: [REUSE-01]

coverage:
  - id: D1
    description: "Every one of derive_component_reuse_state's nine inputs has a mutant that changes its row's outcome or makes the predicate raise; no input is inert"
    requirement: REUSE-01
    verification:
      - kind: unit
        ref: "tests/test_demo0_component_reuse_matrix_mutation_kills.py#test_every_declared_mutant_is_killed_by_its_named_control"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_component_reuse_matrix_mutation_kills.py#test_every_real_row_confirms_identity"
        status: pass
    human_judgment: false
  - id: D2
    description: "The precedence order itself is proven, not only input sensitivity, for all three overlapping arm pairs (authority-over-design, design-over-hard-bound, supersession-over-authority)"
    requirement: REUSE-01
    verification:
      - kind: unit
        ref: "tests/test_demo0_component_reuse_matrix_mutation_kills.py#test_the_authority_arm_outranks_the_design_arm"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_component_reuse_matrix_mutation_kills.py#test_the_design_arm_outranks_the_hard_bound_arm"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_component_reuse_matrix_mutation_kills.py#test_the_supersession_arm_outranks_the_authority_arm"
        status: pass
    human_judgment: false
  - id: D3
    description: "FROZEN_TARGET_TOKENS is load-bearing rather than decorative, and the mutation ledger is pinned == against the in-code registry in both directions"
    requirement: REUSE-01
    verification:
      - kind: unit
        ref: "tests/test_demo0_component_reuse_matrix_mutation_kills.py#test_the_frozen_target_token_set_is_load_bearing"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_component_reuse_matrix_mutation_kills.py#test_the_mutation_ledger_matches_the_registry"
        status: pass
    human_judgment: false
  - id: D4
    description: "The reuse-matrix schema refuses an unknown key at the root and in every nested object, an out-of-vocabulary value for each of the four closed enums, a missing required field, a thirteen-row and a fifteen-row components array, and a citation ref that fails its pattern"
    requirement: REUSE-01
    verification:
      - kind: unit
        ref: "tests/test_demo0_component_reuse_matrix_schema.py#test_an_unknown_key_is_rejected_at_the_root"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_component_reuse_matrix_schema.py#test_an_unknown_key_is_rejected_inside_every_nested_object"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_component_reuse_matrix_schema.py#test_an_out_of_vocabulary_value_is_rejected_for_every_closed_enum"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_component_reuse_matrix_schema.py#test_a_missing_required_field_is_rejected"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_component_reuse_matrix_schema.py#test_a_components_array_of_thirteen_or_fifteen_is_rejected"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_component_reuse_matrix_schema.py#test_a_citation_ref_that_fails_its_pattern_is_rejected"
        status: pass
    human_judgment: false
  - id: D5
    description: "The SUPERSEDED partition's measured outcome (zero rows) is backed by a named test that fails the moment any row claims the state"
    requirement: REUSE-01
    verification:
      - kind: unit
        ref: "tests/test_demo0_component_reuse_matrix.py#test_the_superseded_partition_is_empty_and_stays_empty"
        status: pass
    human_judgment: false

duration: ~110min
completed: 2026-09-12
status: complete
---

# Phase 18 Plan 02: Mutation-Kill Proof and Schema Negative Controls Summary

**Thirteen genuine module-attribute mutation kills prove every predicate input, all three
precedence-ordering pairs, and `FROZEN_TARGET_TOKENS` are load-bearing rather than decorative;
fifty-one schema negative controls prove the reuse-matrix schema refuses every shape it claims to
refuse; the SUPERSEDED partition's measured zero-row outcome is backed by a named test.**

## Performance

- **Duration:** ~110 min (approximate; not timer-instrumented at session start)
- **Completed:** 2026-09-12
- **Tasks:** 2
- **Commits:** 3
- **Files created/modified:** 4 (2 created, 2 modified)

## Accomplishments

- Built `tests/test_demo0_component_reuse_matrix_mutation_kills.py`: a frozen `Mutant` dataclass
  (`mutant_id`, `target`, `mutation`, `killer`, `message_substring`, `kind`), `apply_constant_mutant`
  (swap-and-restore-in-`finally`), and `observe_red` (a bound-interpreter-runnable RED helper),
  reproducing the Phase 16/17 harness shape fresh.
- Thirteen declared mutants, `M18-01`..`M18-13`:
  - **M18-01..M18-09** (kind `input`): each swaps `derive_component_reuse_state` for a wrapper
    that forces exactly one input field to a fixed value before delegating to the real predicate,
    proving that field is consulted -- covering `superseded_by_admitted`, `carrier_authority_
    admitted`, `governing_authority_admitted`, `reuse_context_relevant`, `discovery_status`/
    `carrier_path`, `design_value_only`, `hard_bound_to_frozen_target`, and two distinct
    `superseded_by` scenarios (a real measured `PUBLISHED` path and a real measured `CANDIDATE`
    path).
  - **M18-10..M18-12** (kind `ordering`): each swaps `derive_component_reuse_state` for a
    wrapper that, when two specific arms are simultaneously satisfiable, returns the LATER arm's
    answer instead of the earlier one -- proving supersession outranks authority, authority
    outranks design, and design outranks hard-bound, in the real function's own code.
  - **M18-13** (kind `constant`): swaps `frozen_binding_facts` for a wrapper that always reports
    no hits, proving `FROZEN_TARGET_TOKENS` is genuinely consulted rather than decorative; its
    standalone killer test additionally performs an honest, no-mutant `FROZEN_TARGET_TOKENS=()`
    experiment on row 1 ("target binding") and confirms the classification moves off `GENERALIZE`.
  - Every killer is simultaneously an ordinary correctness test (passes with nothing swapped) and
    a kill demonstration (fails, with `message_substring` present, when its mutant is applied) --
    the sweep test `test_every_declared_mutant_is_killed_by_its_named_control` (parametrized over
    all thirteen) proves both legs for every mutant, and `test_every_real_row_confirms_identity`
    is the separate green baseline over the fourteen real committed rows.
  - `test_the_harness_restores_every_swapped_attribute` confirms every swap is undone (`is`
    identity) after the sweep.
  - `test_the_mutation_ledger_matches_the_registry` parses `18-MUTATION-LEDGER.md`'s six-column
    table and pins it `==` against `_MUTANTS`/`_KILLERS` in both directions.
  - Ran `observe_red` for all thirteen mutants (the plan's own minimum was five: `M18-02`,
    `M18-05`, `M18-09`, `M18-11`, `M18-13`) and pasted every traceback's final line into the
    ledger, verbatim.
- Appended exactly one new test to `tests/test_demo0_component_reuse_matrix.py`:
  `test_the_superseded_partition_is_empty_and_stays_empty`, backing the measured zero-`SUPERSEDED`
  outcome from plan 18-01's committed artifact (D18-08, D15-09).
- Built `tests/test_demo0_component_reuse_matrix_schema.py`: 51 tests -- the positive control, the
  root's `additionalProperties`, five nested-object-kind `additionalProperties` legs (component,
  citation, `reuse_context`, the section-9-reconciliation object, a `frozen_binding_facts` entry),
  five closed-enum out-of-vocabulary legs (`classification`, `precedence_arm`, `discovery_status`,
  citation `kind`, citation `role`), 33 missing-required-field legs (8 root + 20 component + 5
  citation, every `required` entry the schema itself declares), both directions of the
  fourteen-row cardinality, three citation-ref-pattern refusal legs (via the Python-level
  `_classified_citation` enforcement -- the schema itself declares no per-kind `ref` pattern), the
  schema-wide `additionalProperties: false` walk, and a backstop re-validation of the committed
  record against the committed schema, both re-read fresh from disk.
- `18-MUTATION-LEDGER.md`: the pinned six-column mutant table, a "What each mutant simulates"
  section, a disclosed deviation section (see Deviations below), an "Observed RED" section with
  all thirteen tracebacks' final lines, and a "Supersession partition" section recording the
  measured zero-row outcome.

## Verification (verbatim)

- `./.venv/Scripts/python.exe -c "...observe_red('M18-11')"` -- exits 1, final traceback line:
  `AssertionError: expected REFERENCE_PATTERN_ONLY, got {'classification': 'GENERALIZE', ...}`.
- `./.venv/Scripts/python.exe -m pytest tests/test_demo0_component_reuse_matrix_mutation_kills.py` -- **20 passed**.
- `./.venv/Scripts/python.exe -m pytest tests/test_demo0_component_reuse_matrix.py` -- **12 passed** (11 from plan 18-01 + 1
  new).
- `./.venv/Scripts/python.exe -m pytest tests/test_demo0_component_reuse_matrix_schema.py` -- **51 passed**.
- `./.venv/Scripts/python.exe -m pytest tests/test_demo0_component_reuse_matrix.py tests/test_demo0_component_reuse_matrix_mutation_kills.py tests/test_demo0_component_reuse_matrix_schema.py tests/test_lint_line_length_regression.py`
  -- **91 passed**, matching the plan's own `<verification>` command exactly.
- `./.venv/Scripts/python.exe -m pytest tests/test_demo0_*.py` (all 20 files, whole-suite guard) -- **658 passed**.
- `git diff --quiet -- schemas/demo0_component_reuse_matrix.schema.json generated/demo/demo_0_component_reuse_matrix.json`
  -- exits 0 both before and after every test file's own run.
- `ruff check` on both new/modified test files -- `All checks passed!` after two line-length
  fixes (below).

## Task Commits

1. **Task 1: mutation-kill test file, SUPERSEDED-partition test, mutation ledger** --
   `e3661bee58` (test); ledger later extended with full-disclosure RED output in `43a473357f`
   (docs) after Task 2 was already committed, since the additional `observe_red` runs were
   performed as a final self-check pass.
2. **Task 2: schema negative-control test file** -- `8a8f7f53da` (test)

## Files Created/Modified

- `tests/test_demo0_component_reuse_matrix_mutation_kills.py` -- the mutant registry, harness, and
  20 tests
- `tests/test_demo0_component_reuse_matrix_schema.py` -- 51 schema/Python-enforcement negative
  controls
- `tests/test_demo0_component_reuse_matrix.py` -- one appended test
  (`test_the_superseded_partition_is_empty_and_stays_empty`)
- `.planning/phases/18-aa4-reuse-runtime-gap-classification/18-MUTATION-LEDGER.md` -- the pinned
  mutant table and RED record

## Decisions Made

See `key-decisions` in frontmatter. The most consequential: the plan's own text described
`M18-01`..`M18-12` as needing no module swap, but a literal reading of that instruction cannot
produce a genuine RED observation for a correctly-implemented pure function -- feeding a correctly
flipped input into correct code always returns the correct answer. Every mutant therefore swaps a
real module attribute with a genuinely broken replacement, matching this repository's own
established Phase 16/17 harness pattern, while preserving every mutant's plan-mandated identity
(one input, one arm pair, or the one constant, per mutant).

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] The plan's literal "no module swap" framing for input/ordering mutants cannot
produce a genuine RED observation**
- **Found during:** Task 1, while designing `observe_red`'s required verify command (`observe_red
  ('M18-11')` must raise `AssertionError` containing `REFERENCE_PATTERN_ONLY`)
- **Issue:** The plan's action text states M18-01 through M18-12 need "no module swap ... they
  mutate a copy of an input dict." Implemented exactly as written, a killer that feeds a correctly
  flipped input into the real, unmutated predicate always receives the real, correct answer --
  there is no way for such a killer to ever fail, so `observe_red` could never produce a genuine
  RED for those nine input mutants or the three ordering mutants. This plan's own prohibition
  forbids "a RED observation that was not run," and a killer that structurally cannot fail is
  indistinguishable from a fabricated one.
- **Fix:** Every mutant instead swaps a real module attribute (`derive_component_reuse_state` for
  M18-01..M18-12, `frozen_binding_facts` for M18-13) with a genuinely broken, hand-written
  replacement that ignores or reorders exactly the behavior under test, reproducing this
  repository's own proven Phase 16/17 mutation-kill harness shape (`apply_constant_mutant`,
  restore-in-`finally`). Every mutant keeps its plan-mandated identity unchanged -- one declared
  input, one declared arm pair, or the one declared constant, per mutant -- only the mechanical
  means of producing a real, observable defect changed.
- **Files modified:** `tests/test_demo0_component_reuse_matrix_mutation_kills.py`
- **Verification:** `observe_red` genuinely raises for all thirteen mutants (verified by running
  each this session and pasting the traceback's final line into the ledger); the required verify
  command for M18-11 passes exactly as specified; the full 20-test file passes with nothing
  swapped.
- **Committed in:** `e3661bee58`

**2. [Rule 3 - Blocking] `component_count`'s own `const: 14` constraint fired before the intended
`minItems`/`maxItems` error in the cardinality negative control**
- **Found during:** Task 2, first run of `test_a_components_array_of_thirteen_or_fifteen_is_rejected`
- **Issue:** The first draft set `component_count` to 13/15 to "match" the mutated array length,
  which instead tripped the schema's own `component_count: {"const": 14}` constraint before the
  array-length constraint could fire, so the test's `match="is too short"`/`"is too long"`
  assertions failed against the wrong error message.
- **Fix:** Left `component_count` at its real, committed value (14) in both mutated records, so
  the ONLY violated constraint is `components`' own `minItems`/`maxItems` -- isolating exactly one
  invariant per the file's own stated convention.
- **Files modified:** `tests/test_demo0_component_reuse_matrix_schema.py`
- **Verification:** Both legs now raise with the expected `"is too short"`/`"is too long"`
  messages; full file re-run green (51 passed).
- **Committed in:** `8a8f7f53da`

**3. [Rule 3 - Blocking] Two ruff E501 line-length findings**
- **Found during:** Task 1 and Task 2's required ruff checks
- **Issue:** One docstring line and one schema-required-field derivation line each exceeded 100
  columns.
- **Fix:** Reflowed both across two lines; no behavior change.
- **Files modified:** `tests/test_demo0_component_reuse_matrix_mutation_kills.py`,
  `tests/test_demo0_component_reuse_matrix_schema.py`
- **Verification:** `ruff check` reports `All checks passed!` for both files;
  `tests/test_lint_line_length_regression.py` passes (8 passed).
- **Committed in:** `e3661bee58`, `8a8f7f53da` respectively

---

**Total deviations:** 3 auto-fixed (1 Rule 1 bug, 2 Rule 3 blocking issues), all self-caught during
this plan's own verification loop before the relevant commit reached its final form. **Impact:**
The Rule 1 deviation was necessary for the plan's own honesty prohibition and its own required
verify command to be satisfiable at all; the two Rule 3 fixes were narrow, self-contained
corrections with no effect outside the files this plan already owns.

## Known Stubs

None. Every mutant, killer, and negative control exercises real production code paths (the real
`derive_component_reuse_state`, `row_inputs`, `frozen_binding_facts`, `_classified_citation`, and
the committed schema/artifact) -- no placeholder or hardcoded value flows into any assertion.

## Threat Flags

None beyond what `18-02-PLAN.md`'s own `<threat_model>` already registers (T-18-12 through
T-18-21, all `mitigate` or `accept` with a named enforcing check or stated rationale in the plan
itself, and every named check now exists and passes).

## Issues Encountered

None beyond the three disclosed deviations above.

## User Setup Required

None -- no external service configuration required.

## Next Phase Readiness

- REUSE-01's mutation-kill and schema-refusal obligations are now fully discharged: every
  predicate input, every precedence-ordering pair, and `FROZEN_TARGET_TOKENS` are proven
  load-bearing by a killed mutant with a recorded RED observation, and the schema refuses every
  shape it declares, in both directions of the fourteen-row count.
- The SUPERSEDED partition's measured zero-row outcome is now backed by a named test rather than
  prose alone.
- No modification was made to `src/hayes_verify/demo0_component_reuse_matrix.py`,
  `schemas/demo0_component_reuse_matrix.schema.json`, or
  `generated/demo/demo_0_component_reuse_matrix.json` -- confirmed byte-unchanged
  (`git diff --quiet` exits 0) both before and after every test in this plan ran.
- No blocker to proceeding to plan `18-03` (runtime-gap criteria, REUSE-02).

---
*Phase: 18-aa4-reuse-runtime-gap-classification*
*Completed: 2026-09-12*

## Self-Check: PASSED

- All four key files confirmed present on disk (`[ -f ]`):
  `tests/test_demo0_component_reuse_matrix_mutation_kills.py`,
  `tests/test_demo0_component_reuse_matrix_schema.py`,
  `tests/test_demo0_component_reuse_matrix.py`,
  `.planning/phases/18-aa4-reuse-runtime-gap-classification/18-MUTATION-LEDGER.md`.
- All three commits (`e3661bee58`, `8a8f7f53da`, `43a473357f`) confirmed present via
  `git log --oneline --all`.
- Full targeted verification chain re-run clean at self-check time: the plan's own
  `<verification>` command (91 passed), the required `observe_red('M18-11')` one-liner (exit 1,
  `REFERENCE_PATTERN_ONLY` in the final traceback line), the mutant-registry/killer-set
  one-liners (`MUTANTS 13`, `IDS_OK True`, `KILLERS_OK True`), the schema/artifact one-liner
  (`ERRORS 0`, `SCHEMA_CLEAN 0`), the ledger one-liner (`CR 0`, `SUPERSESSION_SECTION True`,
  `RED_LINES 5`), the discovery-token hazard one-liner (`TOK []`), and the whole-suite guard
  (`tests/test_demo0_*.py`, 658 passed).
