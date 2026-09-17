---
phase: 21-contracts-the-contracts-review-gate
plan: 04
subsystem: contracts
tags: [jsonschema, referencing, draft-2020-12, result-rules, d21-01, d21-02, d21-03, d21-04, demo1a, assessment-package]

# Dependency graph
requires:
  - phase: 21-contracts-the-contracts-review-gate
    plan: 01
    provides: "schemas/demo1a_contract_defs.schema.json shared $defs (control_outcome,
      authority_gap_reason, run_status), demo1a_contracts.py's load_schema/
      load_contract_schemas/build_registry/schema_errors call shape"
  - phase: 21-contracts-the-contracts-review-gate
    plan: 03
    provides: "schemas/demo1a_assessment_package.schema.json's twelve-section CONTRACT-03 shape,
      demo1a_contracts.py's assessment_package_errors/package_semantic_problems/
      PACKAGE_SEMANTIC_PROBLEM_CODES, the committed valid fixture -- this plan layers its RESULT-03
      count-coupling conditionals and RESULT-01/02/04/05 named controls on top without adding a
      new semantic-problem code"
provides:
  - "schemas/demo1a_assessment_package.schema.json additions: $defs.control_result.allOf (four
    RESULT-02/D21-02/RESULT-04/D21-03 if/then branches, no else); root allOf (three
    RESULT-03/D21-04 run-status/per_state_counts coupling conditionals, the one else in the
    contract set); $defs.no_resolved_control_counts/no_unresolved_control_counts (pure condition
    subschemas)"
  - "src/hayes_verify/demo1a_contracts.py additions: public CONTROL_OUTCOMES (promoted from the
    private _SIX_OUTCOMES), RESOLVED_OUTCOMES, UNRESOLVED_OUTCOMES, RUN_STATUSES,
    SUCCESS_SHAPED_WORDS, is_success_shaped -- reusable by Phase 26's package writer and any later
    plan that needs the closed vocabularies"
  - "tests/test_demo1a_result_rules.py: 33 named negative controls (RESULT-01..05, D21-02, D21-03,
    D21-04, plus two structural pins) with their load-bearing legs, each mutating a
    copy.deepcopy of the committed fixture"
affects: [21-08-contracts-review-checkpoint, 26-package-writer-and-entry-point]

# Actuals (#2632) -- pairs with the plan's `estimate` to calibrate future estimates.
actuals:
  tokens: 11686
  tasks: 2
  commits: 2
  plan_head_before: be71df1bf64f5ec4db53d76c63094ecbbd10a07c

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "_package_with_outcomes(outcomes) -- a new test-only builder in
      tests/test_demo1a_result_rules.py that assembles a schema- and semantic-consistent package
      from the valid fixture for an arbitrary outcome combination (up to the six profiled
      controls), tallying per_state_counts and building unresolved/human-review conditions
      automatically. run_status is left for each test to set explicitly -- the coupling under
      test, never derived by the helper itself."
    - "Root allOf's one else (schema-wide) forbids rather than defaults: NO_CONTROL_RESOLVED is
      required when resolved counts are all zero, and explicitly forbidden (not const) otherwise
      -- the converse of every other allOf block in this contract set, which have no else at all."
    - "$defs.no_resolved_control_counts/no_unresolved_control_counts are pure condition
      subschemas (no type:object, no additionalProperties:false) per CLAUDE.md's schema_object_rule
      if/not/condition-subschema exemption -- used only inside allOf/if, never as a closing object
      shape, so test_every_object_schema_declares_additional_properties_false's walker (which
      matches only type:object nodes) correctly does not flag them."

key-files:
  created:
    - tests/test_demo1a_result_rules.py
  modified:
    - schemas/demo1a_assessment_package.schema.json
    - src/hayes_verify/demo1a_contracts.py
    - .planning/phases/21-contracts-the-contracts-review-gate/21-RED-OBSERVATIONS.md

key-decisions:
  - "demo1a_contracts._SIX_OUTCOMES (private, 21-03) was renamed to the public CONTROL_OUTCOMES
    the plan's Task 2 action text names, rather than adding a second six-token tuple alongside it
    -- one source of truth for both the internal tally construction and every RESULT-01/03 test,
    with both internal call sites (per_state_counts tally dict and the disagreement loop) updated
    to the new name."
  - "The plan's new public UNRESOLVED_OUTCOMES (three tokens: UNSUPPORTED, HUMAN_REVIEW_REQUIRED,
    AUTHORITY_GAP -- the complement of RESOLVED_OUTCOMES) coexists with 21-03's pre-existing
    private _UNRESOLVED_OUTCOMES (two tokens: UNSUPPORTED, AUTHORITY_GAP -- the narrower set
    RESULT-04's unresolved_conditions coverage check uses). Both are documented in the module with
    an explicit cross-reference so a future reader does not conflate the two groupings."
  - "test_every_full_outcome_enum_is_the_shared_definition's _contains_enum_array helper is
    duplicated locally in tests/test_demo1a_result_rules.py rather than imported from
    tests/test_demo1a_supported_control_profile_schema.py -- each test_demo1a_*_schema.py module
    keeps its own small self-contained walker (the existing pattern every prior module already
    follows for _schema_object_nodes), avoiding cross-test-module coupling."

patterns-established:
  - "Pattern 4 (D21-04/RESULT-03): a schema-wide run-status/count coupling built from two named,
    reusable pure condition subschemas ($defs.no_resolved_control_counts,
    no_unresolved_control_counts) referenced by three root allOf/if blocks, with the sole else in
    the contract set used to forbid (not default) NO_CONTROL_RESOLVED when any control resolved --
    the shape any later run-status-coupled schema in this repository should reuse rather than
    re-deriving the three-way split by hand."

requirements-completed: [RESULT-01, RESULT-02, RESULT-03, RESULT-04, RESULT-05]

coverage:
  - id: D1
    description: "The per-control outcome is the closed six-token enum with no default branch:
      an outcome outside the enum (including a second spelling, empty string, or missing outcome)
      is rejected, every token has its own conditional branch, and removing the enum constraint
      from a schema copy lets an out-of-enum token through"
    requirement: "RESULT-01"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_result_rules.py::test_the_outcome_enum_is_exactly_the_six_demo0_tokens"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_result_rules.py::test_an_outcome_outside_the_closed_enum_is_rejected"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_result_rules.py::test_a_result_with_no_outcome_is_rejected"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_result_rules.py::test_every_outcome_token_has_its_own_conditional_branch"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_result_rules.py::test_the_outcome_enum_is_load_bearing"
        status: pass
    human_judgment: false
  - id: D2
    description: "An evaluated PASS or FAIL citing zero evidence records is rejected by the
      schema, and a NOT_APPLICABLE citing no applicability rule source is rejected -- both
      observed accepted once their own allOf branch is removed"
    requirement: "RESULT-02"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_result_rules.py::test_an_evaluated_pass_citing_zero_evidence_records_is_rejected"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_result_rules.py::test_an_evaluated_fail_citing_zero_evidence_records_is_rejected"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_result_rules.py::test_the_evidence_citation_rule_is_load_bearing"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_result_rules.py::test_a_not_applicable_citing_no_applicability_rule_source_is_rejected"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_result_rules.py::test_the_applicability_citation_rule_is_load_bearing"
        status: pass
    human_judgment: false
  - id: D3
    description: "A run whose resolved-outcome counts are all zero must carry NO_CONTROL_RESOLVED
      (and no run-status token is success-shaped); a fully-resolved run must carry
      ALL_SCOPED_CONTROLS_RESOLVED; an empty control_results set is a no-resolution run; the
      run-status coupling is observed accepted once the root allOf is removed"
    requirement: "RESULT-03"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_result_rules.py::test_a_run_with_no_resolved_control_must_carry_the_no_resolution_status"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_result_rules.py::test_the_no_resolution_status_is_refused_when_any_control_resolved"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_result_rules.py::test_a_fully_resolved_run_must_carry_the_all_resolved_status"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_result_rules.py::test_an_empty_control_result_set_is_a_no_resolution_run"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_result_rules.py::test_resolved_means_pass_fail_or_not_applicable"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_result_rules.py::test_no_run_status_token_is_success_shaped"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_result_rules.py::test_the_success_word_ban_fires_on_a_planted_token"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_result_rules.py::test_the_run_status_rule_is_load_bearing"
        status: pass
    human_judgment: false
  - id: D4
    description: "An AUTHORITY_GAP without a closed reason code is rejected; the reason is
      forbidden on every other outcome; the two reason tokens distinguish missing from
      disagreeing evidence authority -- observed accepted once its own allOf branch is removed"
    requirement: "RESULT-04"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_result_rules.py::test_an_authority_gap_without_a_reason_code_is_rejected"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_result_rules.py::test_an_authority_gap_reason_on_any_other_outcome_is_rejected"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_result_rules.py::test_the_authority_gap_reason_rule_is_load_bearing"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_result_rules.py::test_the_authority_gap_reasons_distinguish_missing_from_disagreeing_sources"
        status: pass
    human_judgment: false
  - id: D5
    description: "A package carrying an aggregate score, grade, or percentage key anywhere is
      rejected; no property name in any contract schema shares a segment with the banned
      vocabulary; per_state_counts carries exactly six keys, a float count is refused by semantic
      check even though the schema alone accepts it, a negative count is schema-rejected, a zero
      count is accepted, and the undeclared-key ban at the package root is load-bearing"
    requirement: "RESULT-05"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_result_rules.py::test_a_package_carrying_an_aggregate_score_grade_or_percentage_is_rejected"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_result_rules.py::test_no_contract_schema_declares_a_score_grade_or_percentage_property"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_result_rules.py::test_the_score_property_ban_fires_on_a_planted_property"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_result_rules.py::test_per_state_counts_carry_exactly_the_six_outcome_keys"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_result_rules.py::test_per_state_counts_that_disagree_with_the_results_are_refused"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_result_rules.py::test_a_float_valued_count_is_refused"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_result_rules.py::test_a_negative_count_is_rejected"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_result_rules.py::test_a_zero_count_is_accepted"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_result_rules.py::test_the_undeclared_key_ban_on_the_package_root_is_load_bearing"
        status: pass
    human_judgment: false
  - id: D6
    description: "No allOf/if block in any contract schema is vacuously true (every properties
      node inside an if subtree, following local $ref pointers, has its required keys covered),
      and no schema other than the shared defs holds a full restatement of the six-token outcome
      enum -- both structural guardrails against T-21-34-class silent drift"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_result_rules.py::test_every_conditional_if_names_its_required_keys"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_result_rules.py::test_every_full_outcome_enum_is_the_shared_definition"
        status: pass
    human_judgment: false

duration: 1h 6min
completed: 2026-09-17
status: complete
---

# Phase 21 Plan 04: Result Rules & Run-Status Coupling Summary

**All four RESULT rules (RESULT-01..05) and the closed six-token outcome enum enforced by
construction in the assessment-package schema -- nine `allOf` branches (four per-control, three
root-level run-status/count coupling, plus two pure condition subschemas), 33 named negative
controls with load-bearing legs, and the RESULT-01/RESULT-05 vocabularies promoted to public
`demo1a_contracts` constants.**

## Performance

- **Duration:** ~1h 6min, dominated by two full DEMO-0 regression runs (Task 1: 1206.16s/20m6s,
  Task 2: 1095.75s/18m16s, both backgrounded per override 5/6) and one plan-end
  `tests/test_demo1a_*.py` run (486.67s/8m7s, also backgrounded)
- **Started:** ~2026-09-17T17:15Z (estimated from commit history and cumulative background-run
  durations; `record_start_time` was not captured as a discrete variable this session)
- **Completed:** 2026-09-17T18:21Z
- **Tasks:** 2
- **Files modified:** 4 (1 created, 3 modified)

## Accomplishments

- `schemas/demo1a_assessment_package.schema.json`: `$defs.control_result.allOf` (four if/then
  branches, each `if` carrying `required: ["outcome"]`, no `else` anywhere) enforcing RESULT-02
  (PASS/FAIL requires evidence), D21-02 (NOT_APPLICABLE requires an applicability citation),
  RESULT-04/D21-03 (AUTHORITY_GAP requires a closed reason token, no other outcome may carry one).
- Root `allOf` (three conditionals) plus `$defs.no_resolved_control_counts`/
  `no_unresolved_control_counts` (pure condition subschemas, no `type: object` or
  `additionalProperties: false` per the if/not/condition-subschema exemption) enforcing
  RESULT-03/D21-04: a zero-resolved run must carry `NO_CONTROL_RESOLVED` (the one `else` in the
  contract set, forbidding rather than defaulting); a fully-resolved run must carry
  `ALL_SCOPED_CONTROLS_RESOLVED`; a mixed run must carry `SOME_SCOPED_CONTROLS_UNRESOLVED`.
- `src/hayes_verify/demo1a_contracts.py`: `_SIX_OUTCOMES` promoted to public `CONTROL_OUTCOMES`
  (one source of truth, internal usages updated); new `RESOLVED_OUTCOMES`, `UNRESOLVED_OUTCOMES`,
  `RUN_STATUSES`, `SUCCESS_SHAPED_WORDS` (thirteen-word substring ban) and `is_success_shaped`
  (measured: matches nothing against the three run-status tokens, fires on `RUN_COMPLETE`,
  `ALL_CONTROLS_PASSED`, `SUCCESS`).
- `tests/test_demo1a_result_rules.py`: 33 named tests (some parametrized) covering RESULT-01..05,
  D21-02, D21-03, D21-04, and two structural pins (`test_every_conditional_if_names_its_required_keys`,
  `test_every_full_outcome_enum_is_the_shared_definition`), each mutating a `copy.deepcopy` of the
  committed valid fixture. A `_package_with_outcomes` builder assembles arbitrary
  schema-and-semantic-consistent outcome combinations for the RESULT-03 coupling tests.
- Two full RED-first cycles quoted verbatim in `21-RED-OBSERVATIONS.md`: Task 1's
  `12 failed, 1 passed in 0.39s` (nine tests against 21-03's schema, which has no
  `control_result.allOf` yet) and Task 2's `17 failed, 85 passed in 1.07s` (against Task 1's
  schema/module, which has no root `allOf` or the new public constants yet).

## Task Commits

Each task was committed atomically:

1. **Task 1: Tracer -- control_result allOf conditionals (RESULT-02, D21-02, RESULT-04/D21-03)
   observed RED, then enforced** - `963350fbef` (feat)
2. **Task 2: RESULT-03 run-status conditionals, RESULT-01/RESULT-05 named controls, structural
   pins, and the RED record** - `ed43c28e33` (test)

**Plan metadata:** `pending` (docs: complete plan -- this SUMMARY; per Repository override 10,
STATE.md/ROADMAP.md/REQUIREMENTS.md are untouched and no `state.*`/`roadmap.*`/`requirements.*`/
`phase.complete` helper was called)

## Files Created/Modified

- `schemas/demo1a_assessment_package.schema.json` - control_result allOf (four branches), root
  allOf (three branches), two new pure condition-subschema `$defs`
- `src/hayes_verify/demo1a_contracts.py` - `CONTROL_OUTCOMES` (promoted), `RESOLVED_OUTCOMES`,
  `UNRESOLVED_OUTCOMES`, `RUN_STATUSES`, `SUCCESS_SHAPED_WORDS`, `is_success_shaped`
- `tests/test_demo1a_result_rules.py` - 33 named test functions (some parametrized), created in
  Task 1, extended in Task 2
- `.planning/phases/21-contracts-the-contracts-review-gate/21-RED-OBSERVATIONS.md` - two RED runs
  appended (`21-04 Task 1`, `21-04 Task 2`), quoted verbatim

## Decisions Made

- **`_SIX_OUTCOMES` renamed to public `CONTROL_OUTCOMES` rather than duplicated.** The plan's
  Task 2 action text asks for a new public `CONTROL_OUTCOMES` constant holding the identical six
  tokens 21-03's private `_SIX_OUTCOMES` already held. Rather than adding a second tuple that
  could drift out of sync, `_SIX_OUTCOMES` was renamed in place and both its internal call sites
  (the `per_state_counts` tally-construction dict comprehension and the disagreement-detection
  loop in `package_semantic_problems`) were updated to the new name. Verified by
  `grep -rn "_SIX_OUTCOMES"` finding only the explanatory comment afterward.
- **Two distinctly-scoped "unresolved outcomes" constants coexist, documented explicitly.** The
  plan's new public `UNRESOLVED_OUTCOMES` (three tokens: the `RESOLVED_OUTCOMES` complement) and
  21-03's pre-existing private `_UNRESOLVED_OUTCOMES` (two tokens: only what RESULT-04's
  `unresolved_conditions` coverage check needs) answer different questions. Both docstrings
  cross-reference the other by name so a future reader does not conflate them.
- **`_contains_enum_array` duplicated locally rather than imported cross-module.** Every existing
  `test_demo1a_*_schema.py` module already keeps its own small copy of this narrowed-enum-match
  helper (the 21-02/21-03 Rule 1 fix); `test_demo1a_result_rules.py` follows the same
  self-contained-per-file convention instead of introducing a cross-test-module import.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 3 - Blocking] Lint fix: replaced a `str.split` on a literal with a set literal**
- **Found during:** Task 2, running override 8's lint step.
- **Issue:** `./.venv/Scripts/python.exe -m ruff check` flagged SIM905 on
  `set("aggregate_score".split("_"))` inside `test_the_score_property_ban_fires_on_a_planted_property`
  -- ruff prefers a list/set literal over splitting a compile-time-constant string.
- **Fix:** Replaced with the equivalent `{"aggregate", "score"}` set literal. No `ruff --fix` was
  used (override 2 forbids it); the edit was made by hand and re-linted clean.
- **Files modified:** `tests/test_demo1a_result_rules.py`
- **Verification:** `ruff check` reports "All checks passed!"; the full
  `tests/test_demo1a_result_rules.py tests/test_demo1a_assessment_package_schema.py` run still
  reports `102 passed`.
- **Committed in:** `ed43c28e33` (Task 2 commit)
- **Disposition:** Resolved, not deferred -- a genuine lint violation this plan's own new test
  code introduced.

### Out-of-scope discovery (already logged by 21-01/21-02/21-03, not re-logged)

`test_lint_line_length_regression.py::test_no_tracked_python_file_carries_an_over_length_line`
continues to fail with the identical drift message prior plans recorded
(`.planning/phases/21-contracts-the-contracts-review-gate/deferred-items.md`,
`.planning/WINDOWS.md` entry 2): a single-token carve-out line in
`src/hayes_verify/demo1a_reconciliation.py` (closed surface, override 15). Measured identically
after Task 2 (`1 failed, 7 passed`), confirming no file this plan edited introduced the drift. Per
the dispatch's `<known_preexisting_failure>` block, this is the expected, accepted result and is
not logged again here.

---

**Total deviations:** 1 auto-fixed (Rule 3, a lint-gate-driven fix to this plan's own new test
code); 0 newly deferred (the one pre-existing issue this plan measured is already tracked by
earlier plans and unrelated to this plan's own files).
**Impact on plan:** None on the plan's own correctness -- the Rule 3 fix changes only a test's
own literal construction, not its behavior or the code it exercises.

## Issues Encountered

- **Two full DEMO-0 regression runs (backgrounded per override 5/6), consuming most of this
  plan's wall-clock time:** Task 1's run reported `1133 passed in 1206.16s (0:20:06)`; Task 2's
  reported `1133 passed in 1095.75s (0:18:16)` -- both within the memory note's observed 8.5-30
  minute variance for this suite. The plan-end `tests/test_demo1a_*.py` run (15 files, up from 14
  at dispatch with the new `test_demo1a_result_rules.py`) reported `551 passed in 486.67s
  (0:08:07)`, up from 21-03's close of 501 passed -- the 50-test delta matches this plan's own
  test count exactly.
- No working-tree ordering mistakes; both tasks' RED-first cycles were captured cleanly on the
  first attempt, and both load-bearing-leg tests (`allOf.pop(index)`) correctly raised `KeyError`
  at RED time before the corresponding `allOf` existed, rather than silently passing.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- `demo1a_contracts.CONTROL_OUTCOMES`, `RESOLVED_OUTCOMES`, `UNRESOLVED_OUTCOMES`, `RUN_STATUSES`,
  `SUCCESS_SHAPED_WORDS` and `is_success_shaped` are ready for Phase 26's package writer to
  validate its own output against and for any later plan needing the closed vocabularies.
- All four result rules and the closed outcome enum are enforced by construction with named
  negative controls and load-bearing legs -- ready for the 21-08 checkpoint's edge-probe items
  R1-R4 (RESULT-01..04, flagged unresolved per the plan's own `<objective>` -- these controls are
  what each requirement demands, not a resolution of the probe items themselves).
- The one Rule 3 fix (SIM905 lint) is resolved in the one file it touched; no follow-up needed.
- The one pre-existing deferred item (line-length carve-out pin drift, unrelated files) remains
  exactly as prior plans measured and disclosed it; not a blocker for 21-05 or later plans.
- STATE.md, ROADMAP.md and REQUIREMENTS.md remain untouched per Repository override 10; the
  orchestrator writes phase-end tracking by hand.

---
*Phase: 21-contracts-the-contracts-review-gate*
*Completed: 2026-09-17*

## Self-Check: PASSED

All created files confirmed present on disk (`tests/test_demo1a_result_rules.py`,
`schemas/demo1a_assessment_package.schema.json`, `src/hayes_verify/demo1a_contracts.py`). Both
task commits (`963350fbef`, `ed43c28e33`) confirmed present in `git log --oneline --all`.
