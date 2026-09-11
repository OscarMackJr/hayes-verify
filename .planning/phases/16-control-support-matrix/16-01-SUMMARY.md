---
phase: 16-control-support-matrix
plan: 01
subsystem: reconciliation-tooling
tags: [demo0, control-support-matrix, jsonschema, pyyaml, eligibility-conditions, machine-support-state]

requires:
  - phase: 15-authority-resolution-discovery
    provides: "generated/demo/demo_0_authority_record.json (validated 80-control population, EMS commit), demo0_source_classifier, demo0_git_reader, demo0_population_gate"
provides:
  - "src/hayes_verify/demo0_control_support_matrix.py -- loader, ten-condition evaluator, D16-12 state reducer, row builder, atomic schema-validated writer, named entry point"
  - "schemas/demo0_control_support_matrix.schema.json -- closed row/matrix shape with if/then invariants for demo_eligible and MACHINE_READY"
  - "generated/demo/demo_0_control_support_matrix.json -- the 80-row published-authority control support matrix"
  - "tests/test_demo0_control_support_matrix.py -- 18 tests pinning population, EMS-side conditions, writer refusal, interrupted-write, reproducibility and determinism"
  - "tests/test_portfolio_enforced_claim_gate.py widened to 14 swept modules"
affects: [16-02, 16-03, 16-04, 16-05, 16-06, 19-demo0-summary-and-report]

actuals:
  tokens: 240237
  tasks: 2
  commits: 2

tech-stack:
  added: []
  patterns:
    - "Ordered-precedence state reduction (demo0_population_gate.POPULATION_BLOCKING_REASONS
       pattern) reused verbatim for MACHINE_SUPPORT_STATE_PRECEDENCE (D16-12)"
    - "Reused demo0_source_classifier.classify_from_git_state / eligibility_authority_admission
       for every newly-cited source; no second classifier written"
    - "Three-guard atomic writer (schema validate -> semantic-contradiction check -> .tmp +
       os.replace) copied from demo0_authority_record.write_authority_record"

key-files:
  created:
    - src/hayes_verify/demo0_control_support_matrix.py
    - schemas/demo0_control_support_matrix.schema.json
    - generated/demo/demo_0_control_support_matrix.json
    - tests/test_demo0_control_support_matrix.py
  modified:
    - tests/test_portfolio_enforced_claim_gate.py

key-decisions:
  - "EMS-side source admission (catalog, wave2d scope, scope registry, archive authority) always
     routes through eligibility_authority_admission regardless of matrix mode; only the
     Hayes-side registry/evaluator-code/rules-file admission is mode-sensitive via _admits, per
     the plan's own MatrixSources contract"
  - "published_source_ledger includes only genuinely consulted sources: the four EMS paths, the
     governing registry, evaluator code files, the canonical (non-.patched) rules paths actually
     referenced by a resolved family, and admitted test modules -- never the full on-disk sweep"
  - "No demo target class is assumed for condition 6 (D16-09); it is NOT_DEMONSTRATED on every
     row with the single fixed reason TARGET_CLASS_UNDEFINED, unconditionally"
  - "Constant comments in the new module avoid the enforced-claim-gate's frozen vocabulary
     entirely (no 'verify'/'prove'/'enforce'/etc.), since Task 1 commits before any test of the
     module exists"

patterns-established:
  - "MatrixSources dict shape (mode, control_ids, ems_commit, hayes_commit, ems_sources,
     registry, registry_header_findings, evaluator_code, rules_files, test_evidence) is the
     single load_matrix_sources contract every later plan in this phase (16-02..16-06) builds
     synthetic sources against"

requirements-completed: [CTRL-01, CTRL-02, CTRL-03, CTRL-05, CTRL-06]

coverage:
  - id: D1
    description: "demo0_control_support_matrix.py builds, validates, and atomically writes an
      80-row published-authority control support matrix from Phase 15's validated population"
    requirement: "CTRL-01"
    verification:
      - kind: other
        ref: "./.venv/Scripts/python.exe -m hayes_verify.demo0_control_support_matrix (EXIT=0)"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_control_support_matrix.py::test_the_matrix_is_reproducible_from_its_named_entry_point"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_control_support_matrix.py::test_two_builds_are_identical"
        status: pass
    human_judgment: false
  - id: D2
    description: "Every row carries the nineteen spec section 5 fields, the ten-key
      eligibility_conditions tri-state map (D16-08), one of nine machine-support states
      (D16-02/D16-12/D16-13), and the five D16-15 concept fields, schema-validated with
      if/then invariants"
    requirement: "CTRL-02"
    verification:
      - kind: unit
        ref: "tests/test_demo0_control_support_matrix.py::test_the_committed_matrix_validates_against_the_committed_schema"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_control_support_matrix.py::test_every_row_carries_the_nineteen_spec_fields"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_control_support_matrix.py::test_run_dependent_concepts_are_never_null"
        status: pass
    human_judgment: false
  - id: D3
    description: "demo_eligible is derived from the ten conditions (all DEMONSTRATED); the
      writer refuses to write a matrix whose validation block, derived counts, or any row's
      demo_eligible/machine_support_state/blocking_reason disagrees with a recomputation from
      the rows (CTRL-03)"
    requirement: "CTRL-03"
    verification:
      - kind: unit
        ref: "tests/test_demo0_control_support_matrix.py::test_the_writer_refuses_a_count_that_contradicts_the_rows"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_control_support_matrix.py::test_the_writer_refuses_a_schema_invalid_matrix"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_control_support_matrix.py::test_an_interrupted_write_leaves_the_previous_matrix_intact"
        status: pass
    human_judgment: false
  - id: D4
    description: "EMS-side conditions 1-3 and 6 implement D16-05/D16-06/D16-07/D16-09/D16-10
      exactly: identity compared by plain != (case, whitespace and NFC/NFD proven by mutation),
      PROVISIONAL classification fails condition 2 not 1, EMS-source disagreement on 14 measured
      controls fails condition 3 naming both sources, condition 6 is unconditionally
      NOT_DEMONSTRATED with a fixed reason"
    requirement: "CTRL-05"
    verification:
      - kind: unit
        ref: "tests/test_demo0_control_support_matrix.py::test_identity_names_compare_exactly"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_control_support_matrix.py::test_provisional_classification_fails_condition_two_not_one"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_control_support_matrix.py::test_ems_disagreement_fails_condition_three_naming_both"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_control_support_matrix.py::test_condition_six_names_the_undefined_target_class"
        status: pass
    human_judgment: false
  - id: D5
    description: "Published-mode source admission agrees with classification across the whole
      published_source_ledger, and the registry's content_declared_status is its own
      self-declared status value (D16-02's two-field rule)"
    requirement: "CTRL-06"
    verification:
      - kind: unit
        ref: "tests/test_demo0_control_support_matrix.py::test_published_ledger_admission_agrees_with_classification"
        status: pass
    human_judgment: false
  - id: D6
    description: "The enforced-claim gate's swept-module surface widens from 13 to 14 modules
      in the same commit that adds demo0_control_support_matrix.py, and every new module-level
      constant's attached comment avoids the frozen claim vocabulary"
    verification:
      - kind: unit
        ref: "tests/test_portfolio_enforced_claim_gate.py::test_the_swept_module_surface_equals_the_declared_eight_modules"
        status: pass
      - kind: unit
        ref: "tests/test_portfolio_enforced_claim_gate.py::test_every_claimed_module_level_constant_names_a_test_that_reads_it"
        status: pass
    human_judgment: false

duration: ~30min
completed: 2026-09-11
status: complete
---

# Phase 16 Plan 01: Control Support Matrix Summary

**Built the published-authority control support matrix: 80 rows, ten-condition eligibility map, nine-state machine-support reduction, computed `demo_eligible_count = 0` and `machine_ready_count = 0` (D16-01/D16-05, a legitimate DEMO-0 result, not a defect).**

## Performance

- **Duration:** ~30 min (approximate; start time not separately recorded before context loading)
- **Completed:** 2026-09-11
- **Tasks:** 2
- **Files modified:** 5 (4 created, 1 edited)

## Accomplishments

- New `src/hayes_verify/demo0_control_support_matrix.py`: reads Phase 15's validated 80-control
  population (never re-running the population gate), classifies every cited source through the
  existing `demo0_source_classifier` (no second classifier), evaluates the ten spec section 7
  conditions per control into an explicit `eligibility_conditions` tri-state map (D16-08),
  reduces to one of nine section 6 states via the D16-12 pinned precedence constant, derives
  `demo_eligible`, and writes an atomically replaced, schema-validated
  `generated/demo/demo_0_control_support_matrix.json` from a named entry point
  (`./.venv/Scripts/python.exe -m hayes_verify.demo0_control_support_matrix`).
- New `schemas/demo0_control_support_matrix.schema.json`: closed shape (`additionalProperties:
  false` everywhere) with `if`/`then` invariants tying `demo_eligible` to all ten conditions
  DEMONSTRATED and `machine_support_state: MACHINE_READY` to conditions 3/4/5/7/8/9 DEMONSTRATED
  (D16-13).
- Generated the 80-row artifact; measured `derived_counts`:
  `demo_eligible_count=0`, `machine_ready_count=0`,
  `machine_support_state_counts={AUTHORITY_GAP: 35, UNSUPPORTED: 41, EVALUATOR_GAP: 0,
  COLLECTOR_GAP: 0, RUNTIME_ROUTE_GAP: 0, DETECTOR_QUALITY_GAP: 0, HUMAN_REVIEW_REQUIRED: 4,
  PARTIAL: 0, MACHINE_READY: 0}`. Command that produced these: `./.venv/Scripts/python.exe -c
  "import json; print(json.load(open('generated/demo/demo_0_control_support_matrix.json',
  encoding='utf-8'))['derived_counts'])"`. **No count above is a target** -- it is what the ten
  conditions and the precedence reduction compute from the real, measured inputs at this EMS pin
  (all 80 catalog rows `PROVISIONAL`, the evaluator code untracked, no demo target class defined).
- New `tests/test_demo0_control_support_matrix.py`: 18 tests pinning population/validation-block
  computation, refusal on a non-`READY_FOR_SPECIFICATION` or malformed authority record, the
  nineteen spec fields, D16-07 identity-name mismatch by mutation (case, trailing space, NFC vs
  NFD), D16-05 (`PROVISIONAL` fails condition 2 not 1), D16-10 (archive applicability authority
  citation), D16-06 (EMS-source disagreement, computed independently in-test from the real blobs
  and asserted to equal the 14 measured controls: `EMS-CTRL-001..006, 008, 016, 055..060`), D16-09
  (condition 6), D16-15 (run-dependent concept tokens), published-ledger admission agreement,
  writer schema/semantic-contradiction refusal, interrupted-write recovery, reproducibility from
  the named entry point, and both source-listing-order and two-build determinism. No test pins a
  count of eligible, machine-ready or per-state rows.
- `tests/test_portfolio_enforced_claim_gate.py`: added `demo0_control_support_matrix` to
  `_SWEPT_MODULE_STEMS`, moved every swept-module count literal from 13 to 14.

## Task Commits

1. **Task 1: Tracer - build, validate and write the published-authority matrix for all 80
   controls** - `19ba36d92b` (feat)
2. **Task 2: Pin the population, EMS-side conditions, writer and determinism with tests** -
   `abbab89e30` (test)

_Note: This plan is not `type: tdd`; each task is a single commit._

## Files Created/Modified

- `src/hayes_verify/demo0_control_support_matrix.py` - the matrix builder module
- `schemas/demo0_control_support_matrix.schema.json` - the matrix's JSON Schema
- `generated/demo/demo_0_control_support_matrix.json` - the generated 80-row artifact
- `tests/test_demo0_control_support_matrix.py` - the pinning test suite
- `tests/test_portfolio_enforced_claim_gate.py` - swept-module stem/count widened 13 -> 14

## Decisions Made

See `key-decisions` in frontmatter. In summary: EMS-side admission is never mode-sensitive
(always `eligibility_authority_admission`); only Hayes-side registry/evaluator-code/rules-file
admission reads the mode flag via `_admits`/`_admission_info`; `published_source_ledger` lists
only genuinely consulted sources (never the full on-disk rules-file sweep); condition 6 is
unconditional per D16-09; constant comments in the new module avoid the enforced-claim-gate's
frozen vocabulary entirely, since no test of the module exists at Task 1's commit.

## Deviations from Plan

None - plan executed exactly as specified. Every implementation choice made (exact evidence
string formats, the `published_source_ledger`'s consulted-sources scoping, the `_admission_info`
helper factoring `_admits`) falls within CONTEXT.md's own "Claude's Discretion" items or within
the plan's own explicit function contracts; none introduced new functionality outside the plan's
`<action>` text.

## Issues Encountered

None. The tracer feedback gate (Task 1 committed, verified via its own `<verify>` block) passed
on first run against the real EMS pin and Hayes registry, with no fix-attempt cycles needed.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- `load_matrix_sources`'s `MatrixSources` contract (mode, control_ids, ems_commit, hayes_commit,
  ems_sources, registry, registry_header_findings, evaluator_code, rules_files, test_evidence) is
  the shape every later plan in this phase builds synthetic sources against.
- `CANDIDATE_SHADOW_MODE` and `_admits`'s candidate-admission branch are scaffolded but not yet
  invoked from `build_control_support_matrix` -- plan `16-04` attaches the candidate shadow pass
  per D16-04 ("one code path, one flag"), including the required RED-first candidate-isolation
  test. This is not a stub in this plan's own scope: the plan's own text states "This plan's
  `build_control_support_matrix` invokes only the published mode; plan 16-04 attaches the
  candidate pass."
- No blockers. `demo_eligible_count = 0` / `machine_ready_count = 0` is the measured, expected
  outcome per D16-01/D16-05/CONTEXT.md and is not itself a blocker for later plans, which grade
  the mechanism (state precedence, condition evaluation, schema invariants), not the count.

## Self-Check: PASSED

- `src/hayes_verify/demo0_control_support_matrix.py` - FOUND
- `schemas/demo0_control_support_matrix.schema.json` - FOUND
- `generated/demo/demo_0_control_support_matrix.json` - FOUND
- `tests/test_demo0_control_support_matrix.py` - FOUND
- Commit `19ba36d92b` - FOUND in `git log --oneline --all`
- Commit `abbab89e30` - FOUND in `git log --oneline --all`
- `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_control_support_matrix.py
  tests/test_portfolio_enforced_claim_gate.py tests/test_lint_line_length_regression.py
  --basetemp=.pytest-temp` - 40 passed
- `git ls-files -- registry/` count - 20 (unchanged); `git diff --quiet -- registry/` - clean
- `git status --porcelain` ` M` count - 7 (unchanged pre-phase baseline)

---
*Phase: 16-control-support-matrix*
*Completed: 2026-09-11*
