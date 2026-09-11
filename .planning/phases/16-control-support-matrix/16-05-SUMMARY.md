---
phase: 16-control-support-matrix
plan: "05"
subsystem: reconciliation-tooling
tags: [demo0, control-support-matrix, ctrl-02, ctrl-04, ctrl-06, schema-negative-controls]

requires:
  - phase: 16-control-support-matrix
    plan: "04"
    provides: "The candidate shadow pass (candidate_classification, candidate_source_ledger,
      candidate_delta_summary) this plan's CTRL-02 result-shaped check and CTRL-06 disjointness
      check both read and constrain"
provides:
  - "tests/test_demo0_control_support_matrix.py -- test_concept_vocabularies_disjoint (CTRL-06,
    D16-14, D16-15), test_result_shaped_fields_carry_no_machine_support_state (CTRL-02),
    test_no_literal_governs_eligibility (CTRL-04, RESEARCH Pitfall 5),
    test_the_demo_eligible_count_is_derived_from_the_rows (CTRL-04), plus the helpers
    _vocabulary_overlaps, _result_shaped_violations, _matrix_state_token_violations,
    _schema_enum_const_tokens, _eligibility_literal_findings, _subscript_index_constant_ids"
  - "tests/test_demo0_control_support_matrix_schema.py -- new file, 106 test items proving every
    structural constraint in schemas/demo0_control_support_matrix.schema.json actually rejects,
    next to test_a_well_formed_matrix_validates as the positive control"
affects: [16-06, 19-demo0-summary-and-report]

actuals:
  tokens: 8232
  tasks: 3
  commits: 3
  plan_head_before: "78c631ec31f1752450c47aff33fb98cb7b3fe801"

tech-stack:
  added: []
  patterns:
    - "Schema location derivation resolves $ref into $defs (D16-04's candidate_block,
      candidate_ledger_entry, candidate_delta_summary, and the reused condition_result/
      sourced_value/source_citation/ledger_entry defs), generalising
      test_demo0_authority_record_schema.py's properties/items-only walker so a schema built
      around $ref (this one) is covered as completely as one that inlines everything."
    - "A structural check whose real-data non-vacuity does not hold (no real row is demo_eligible
      or MACHINE_READY -- both counts measured 0) is proven against a synthetic row built from a
      real one, not against a hand-authored fixture from scratch -- keeps every other field
      schema-valid by construction."
    - "An AST literal sweep that scopes to eligibility-governing functions must additionally
      exclude a legitimate use class (tuple-index subscripts) rather than just excluding 0/1,
      or it false-positives against real, correct code -- found by running the check against the
      real module, not assumed from the plan's prose alone."

key-files:
  created:
    - tests/test_demo0_control_support_matrix_schema.py
  modified:
    - tests/test_demo0_control_support_matrix.py

key-decisions:
  - "_vocabulary_overlaps, _result_shaped_violations, _eligibility_literal_findings and their
    supporting helpers live in the TEST file, not in src/hayes_verify/demo0_control_support_
    matrix.py -- matching the plan's own 'Artifacts this phase produces' listing them under
    tests/test_demo0_control_support_matrix.py. src/ was left untouched this plan: neither
    LIFECYCLE_CONCEPT_FIELDS/VOCABULARIES/SHARED_TOKEN_EXCEPTIONS nor the six *_STATES constants'
    comments use any of the ten enforced-claim-gate vocabulary stems, so no
    '# enforced-by:' marker was needed."
  - "Candidate-block fields (candidate_classification's own sub-block) are treated as a
    separately-labelled shadow classification, per 16-04-SUMMARY.md and the plan's own framing --
    CTRL-06's disjointness check verifies candidate_machine_support_state and
    candidate_requires_human_review lie in their vocabularies (same closed sets as the published
    fields), and CTRL-02's result-shaped check explicitly allows candidate_machine_support_state
    and candidate_requires_human_review (HUMAN_REVIEW_REQUIRED only) as legitimate carriers,
    plus published_value/candidate_value inside a candidate_field_diffs entry whose field is
    machine_support_state or requires_human_review. No check was weakened to accommodate the
    candidate block; the candidate fields are additional carriers name-listed as allowed, not an
    exemption from the underlying rule."
  - "[Rule 1 - Bug] test_no_literal_governs_eligibility's first draft's _eligibility_literal_
    findings flagged PUBLISHED_EMS_SOURCE_PATHS[2] and [3] inside _evaluate_evidence_condition and
    _evaluate_applicability_condition as forbidden literals, because it excluded only 0 and 1 from
    the 'other than 0/1' sweep. These are legitimate tuple-index lookups, not eligibility-governing
    magic numbers. Fixed by excluding Constant nodes used directly as a Subscript's index
    (_subscript_index_constant_ids), verified by re-running the real module through the helper
    (now []) before commit."
  - "test_no_field_accepts_another_concepts_values (D16-15/Task 3) computes, per ordered concept
    pair, only the tokens present in the first vocabulary and ABSENT from the second (vocab_a -
    vocab_b) -- this is what correctly excludes the one documented shared token
    (HUMAN_REVIEW_REQUIRED, machine_support/human_review) from being treated as a false-positive
    'foreign' token in either direction, without any special-casing in the test body itself."

patterns-established:
  - "A schema walker that resolves $ref before inspecting type/properties/items is the general
    form of test_demo0_authority_record_schema.py's walker -- needed here because this schema
    uses $defs/$ref extensively (candidate_block, candidate_ledger_entry, condition_result,
    sourced_value, source_citation, ledger_entry, candidate_delta_summary) where the authority
    record schema inlined its objects."

requirements-completed: [CTRL-02, CTRL-04, CTRL-06]

coverage:
  - id: D1
    description: "CTRL-06: the seven section 12 concepts are seven distinct fields with
      pairwise-disjoint closed vocabularies apart from the single D16-14 pinned exception
      (HUMAN_REVIEW_REQUIRED, machine_support/human_review), proven against the module
      constants, the schema's enum/const per field, every committed row and candidate block, and
      two non-vacuity injections"
    requirement: "CTRL-06"
    verification:
      - kind: unit
        ref: "tests/test_demo0_control_support_matrix.py::test_concept_vocabularies_disjoint"
        status: pass
    human_judgment: false
  - id: D2
    description: "CTRL-02: no machine-support state token is ever emitted inside a result-shaped
      artifact -- the real evaluation_status_vocabulary.json *_states lists, the three
      result-shaped schemas' enum/const tokens, the module's own result/final-acceptance/
      evidence-promotion vocabularies, and every matrix string value/dict key outside the
      documented exceptions, proven non-vacuous by four independent injected leaks"
    requirement: "CTRL-02"
    verification:
      - kind: unit
        ref: "tests/test_demo0_control_support_matrix.py::test_result_shaped_fields_carry_no_machine_support_state"
        status: pass
    human_judgment: false
  - id: D3
    description: "CTRL-04: no literal 15/20/25/80 governs eligibility, no out-of-scope integer
      literal appears in the reducer/eligibility functions (tuple-index subscripts correctly
      excluded), EXPECTED_CONTROL_COUNT/IDS are used only inside the four legitimate population
      functions, and demo_eligible_count/machine_ready_count are proven derived from the rows
      (0/1/all-qualifying synthetic sets), every count a genuine int, no ratio/percent/rate-named
      key in derived_counts or candidate_delta_summary"
    requirement: "CTRL-04"
    verification:
      - kind: unit
        ref: "tests/test_demo0_control_support_matrix.py::test_no_literal_governs_eligibility"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_control_support_matrix.py::test_the_demo_eligible_count_is_derived_from_the_rows"
        status: pass
    human_judgment: false
  - id: D4
    description: "Every structural constraint in schemas/demo0_control_support_matrix.schema.json
      has a firing negative control next to a positive control -- 106 test items covering the
      root, every nested object (unknown key + missing required field), every closed enum, the
      nine-state machine_support_state values, 79/81-row rejection, the CTRL-03/D16-13 cross-field
      invariants (via a synthetic eligible/MACHINE_READY row, since the real matrix measures 0 for
      both counts), the nine/eleven condition-key count, the NO_SOURCE-carrying-a-value rule,
      D16-15's no-field-accepts-another-concept's-values sweep, the candidate_ prefix rule, and
      the three run-dependent const fields. A deliberate-break check (schema root
      additionalProperties flipped to true in an in-memory scratch copy, not on disk) confirmed
      the root-unknown-key assertion would fail against that copy while the positive control
      still passes."
    requirement: "CTRL-02, CTRL-04, CTRL-06 (structural half)"
    verification:
      - kind: unit
        ref: "tests/test_demo0_control_support_matrix_schema.py (106 items, all pass)"
        status: pass
      - kind: other
        ref: "in-session command: additionalProperties:true scratch copy accepts an unknown
          root key while the real schema still validates the well-formed matrix with 0 errors
          (verbatim below)"
        status: pass
    human_judgment: false

duration: ~35min
completed: 2026-09-11
status: complete
---

# Phase 16 Plan 05: Control Support Matrix -- CTRL-02/CTRL-04/CTRL-06 Checks and Schema Negative Controls Summary

**Three structural properties -- concept-vocabulary disjointness (CTRL-06), no machine-support
state leaking into a result-shaped artifact (CTRL-02), and no literal governing eligibility
(CTRL-04) -- are now each one named, non-vacuous test, and every constraint in
`schemas/demo0_control_support_matrix.schema.json` has a firing negative control next to a
positive control (106 test items in a new schema test file).**

## Performance

- **Duration:** ~35 min
- **Tasks:** 3
- **Files modified:** 2 (1 created, 1 modified)

## Accomplishments

- `tests/test_demo0_control_support_matrix.py`: `test_concept_vocabularies_disjoint` proves the
  seven section 12 concepts are seven distinct fields (`LIFECYCLE_CONCEPT_FIELDS`), their
  vocabularies pairwise disjoint apart from the single `SHARED_TOKEN_EXCEPTIONS` entry, the
  schema's per-field enum/const equal to the module vocabulary, every committed row's and
  candidate block's values in-vocabulary, and two non-vacuity injections (an injected overlap, an
  emptied exception set) both correctly reported by the new `_vocabulary_overlaps` helper.
- `test_result_shaped_fields_carry_no_machine_support_state` reads the real
  `contracts/registry/evaluation_status_vocabulary.json` and the three result-shaped schemas
  (`wave2d_evaluation_result.schema.json`, `wave2d_evidence_record.schema.json`,
  `aa4_governed_result.schema.json`), asserts none of the nine machine-support states appear in
  any `*_states` list, any schema enum/const token, the module's `MACHINE_RESULT_STATES`/
  `FINAL_ACCEPTANCE_STATES`/`EVIDENCE_PROMOTION_STATES`, or any matrix string value/dict key
  outside the documented exceptions (`machine_support_state`/`candidate_machine_support_state`;
  `requires_human_review`/`candidate_requires_human_review` for `HUMAN_REVIEW_REQUIRED` only;
  `published_value`/`candidate_value` inside a diff entry naming `machine_support_state` or
  `requires_human_review`; and the two named `*_state_counts` containers as dict-key hosts) --
  proven non-vacuous by four independent injected leaks.
- `test_no_literal_governs_eligibility` runs a new AST helper (`_eligibility_literal_findings`)
  over the real module: no literal 15/20/25/80 anywhere, no integer literal other than 0/1 inside
  `derive_demo_eligible`/`select_machine_support_state`/`render_blocking_reason`/
  `compute_derived_counts`/every `_evaluate_*` function (excluding legitimate tuple-index
  subscripts, a Rule 1 fix below), `EXPECTED_CONTROL_COUNT`/`EXPECTED_CONTROL_IDS` used only
  inside the four legitimate population functions, and the module imports both names from
  `hayes_verify.demo0_population_gate`. A synthetic in-test source string produces a non-vacuous
  finding.
- `test_the_demo_eligible_count_is_derived_from_the_rows` builds three synthetic row sets (zero,
  one, and all qualifying) from real-row copies and asserts `compute_derived_counts` returns
  0/1/`len(rows)` for both counts, every count is a genuine `int` (not `bool`/`float`), the
  committed `derived_counts` equals a fresh recomputation, and no key anywhere inside
  `derived_counts` or `candidate_delta_summary` matches the word-boundary regex
  `(^|_)(ratio|percent|rate)(_|$)`.
- New `tests/test_demo0_control_support_matrix_schema.py` (106 test items): `_schema()`/
  `_committed()`/`_matrix()` helpers, and `_NESTED_OBJECT_LOCATIONS`/`_ENUM_LOCATIONS` derived by
  walking the schema and resolving `$ref` into `$defs` (a generalisation of
  `test_demo0_authority_record_schema.py`'s walker, needed because this schema uses `$ref`
  extensively). Covers: the positive control; root and every nested-object unknown-key rejection;
  every closed enum's out-of-vocabulary rejection; the nine machine-support states (`PASS`,
  `BLOCKED`, `""`, `"machine_ready"` each rejected); every root and row required-field deletion;
  79/81-row rejection; the CTRL-03/D16-13 cross-field invariants built from a synthetic eligible/
  `MACHINE_READY` row (the real matrix measures `demo_eligible_count == machine_ready_count == 0`,
  so no real row can exercise these arms); the nine/eleven condition-key count; a `NO_SOURCE`
  state carrying a non-null value; D16-15's `test_no_field_accepts_another_concepts_values` (every
  ordered concept pair's foreign tokens rejected when placed in the other field); the
  `candidate_`-prefix rejection on both `candidate_classification` and `candidate_delta_summary`;
  and the three run-dependent const fields accepting only their own token.

## Task Commits

1. **Task 1: Tracer -- CTRL-06 disjointness through module constants, schema and committed
   artifact** - `a89c91e7c7` (test)
2. **Task 2: CTRL-02 result-shaped check and CTRL-04 literal and derivation checks** - `64dcea506f`
   (test)
3. **Task 3: A negative control for every schema constraint** - `36012383c4` (test)

_Note: Task 1 carries `type="tracer"` -- its own `<verify>` (`-k concept_vocabularies_disjoint`,
"1 passed") was re-run before Task 2 began, per the tracer feedback gate; it passed on first
attempt, so Task 2 proceeded without a HALT. All three tasks are test-only; no `src/` or
`schemas/` file was modified this plan (the schema already satisfied every negative control
written in Task 3 -- no gap was found, so no schema tightening was needed)._

## Files Created/Modified

- `tests/test_demo0_control_support_matrix.py` - four new tests (`test_concept_vocabularies_
  disjoint`, `test_result_shaped_fields_carry_no_machine_support_state`,
  `test_no_literal_governs_eligibility`, `test_the_demo_eligible_count_is_derived_from_the_rows`)
  plus their supporting helpers
- `tests/test_demo0_control_support_matrix_schema.py` - new file, 106 test items

## Decisions Made

See `key-decisions` in frontmatter. In summary: the three new helpers
(`_vocabulary_overlaps`, `_result_shaped_violations`, `_eligibility_literal_findings`) live in the
test file per the plan's own "Artifacts this phase produces" listing, not in
`src/hayes_verify/demo0_control_support_matrix.py`; no `src/` file needed an `# enforced-by:`
marker since none of the constants this plan reads use the enforced-claim-gate's vocabulary stems
in their comments; the candidate block's fields are treated throughout as additional named
carriers of machine-support/human-review values (per 16-04-SUMMARY.md), never as an exemption from
the underlying CTRL-02/CTRL-06 rules.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] `_eligibility_literal_findings`'s first draft false-positived on legitimate
tuple-index literals**
- **Found during:** Task 2, first local run of `test_no_literal_governs_eligibility` (before any
  commit)
- **Issue:** The "every int Constant other than 0/1 inside the scoped functions" sweep excluded
  only the values `0` and `1`, so `PUBLISHED_EMS_SOURCE_PATHS[2]` (inside
  `_evaluate_evidence_condition`) and `PUBLISHED_EMS_SOURCE_PATHS[3]` (inside
  `_evaluate_applicability_condition`) -- both legitimate tuple-index lookups selecting which EMS
  source path to read, unrelated to eligibility governance -- were reported as violations against
  the real, correct module.
- **Fix:** Added `_subscript_index_constant_ids`, which collects the `id()` of every `Constant`
  node used directly as a `Subscript`'s index, and excludes those from the "other than 0/1" sweep.
  The literal-value check for the four genuinely forbidden numbers (15/20/25/80) is unaffected --
  it still scans the whole module unconditionally.
- **Files modified:** `tests/test_demo0_control_support_matrix.py`
- **Verification:** Re-ran `_eligibility_literal_findings` against the real module (now `[]`), the
  synthetic non-vacuity string (still non-empty), and the full `test_no_literal_governs_
  eligibility`/`test_result_shaped_fields_carry_no_machine_support_state`/`test_the_demo_
  eligible_count_is_derived_from_the_rows` selection (`-k "result_shaped or no_literal_governs_
  eligibility or derived_from_the_rows"` -> `3 passed`).
- **Committed in:** `64dcea506f` (Task 2 commit) -- found and fixed before any commit, never
  shipped broken.

---

**Total deviations:** 1 auto-fixed (1 test-authoring bug in this plan's own new AST helper, caught
before commit). **Impact:** none on delivered scope -- the fix narrowed an over-broad sweep to
what the plan's own CTRL-04 intent describes (a literal check scoped to eligibility governance,
not every integer in the module); RESEARCH Pitfall 5's own caveat about legitimate reused literals
(originally written about `EXPECTED_CONTROL_COUNT = 80`) turned out to apply to tuple-index
literals too, once the check was actually run against the real module rather than assumed correct
from the plan's prose.

## Issues Encountered

None beyond the deviation above. The tracer feedback gate (Task 1's own `<verify>` re-run) passed
on the first attempt, so Task 2 proceeded without a HALT.

## Deliberate-break check (Task 3 acceptance criterion, verbatim)

Performed in-session, not persisted as a test (per the plan's own instruction: "flip the schema
root `additionalProperties` to `true` in a scratch copy loaded in-test, not on disk"):

```
positive_control_errors 0
DELIBERATE_BREAK: root-unknown-key assertion would now FAIL (accepted) -- as expected
```

Confirms `test_an_unknown_key_is_rejected_at_the_root`'s assertion is not vacuously green: against
a scratch schema copy with `additionalProperties: true`, the unknown root key it injects validates
successfully (no `ValidationError`), while `test_a_well_formed_matrix_validates`'s positive
control still passes with `0` errors against the real, unmodified schema.

## Self-Check

- `tests/test_demo0_control_support_matrix.py` - FOUND, 40 tests collected (36 prior + 4 new)
- `tests/test_demo0_control_support_matrix_schema.py` - FOUND, new file, 106 tests collected
- Commit `a89c91e7c7` - FOUND in `git log --oneline --all`
- Commit `64dcea506f` - FOUND in `git log --oneline --all`
- Commit `36012383c4` - FOUND in `git log --oneline --all`
- `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_control_support_matrix.py tests/test_demo0_control_support_matrix_schema.py --basetemp=.pytest-temp` - **146 passed** (plan-level
  `<verification>`)
- `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_*.py tests/test_portfolio_enforced_claim_gate.py tests/test_lint_line_length_regression.py --basetemp=.pytest-temp` (after
  Task 1) - **280 passed, 0 failed** (baseline 279 + 1 new test; orchestrator override #5)
- `./.venv/Scripts/python.exe -m pytest -q tests/test_lint_line_length_regression.py tests/test_portfolio_enforced_claim_gate.py tests/test_demo0_control_support_matrix.py --basetemp=.pytest-temp` (Task 3 acceptance criterion) - **62 passed**
- `./.venv/Scripts/python.exe -m ruff check tests/test_demo0_control_support_matrix.py tests/test_demo0_control_support_matrix_schema.py src/hayes_verify/demo0_control_support_matrix.py` - All checks passed
- Line-length check (`len(l) > 100` over both edited/created Python files) - `[]` for each
- `git status --short -- .planning/STATE.md .planning/ROADMAP.md .planning/REQUIREMENTS.md` -
  empty (orchestrator override #1: none of these three files touched by this plan)
- `git ls-files -- registry/ | wc -l` unchanged; `git diff --cached --name-only -- registry/`
  empty after every commit in this plan (nothing under `registry/` was staged)

## Self-Check: PASSED

## Known Stubs

None. `src/` and `schemas/` were not touched this plan; every test added asserts against real
module behaviour or a real schema.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- CTRL-02, CTRL-04 and CTRL-06 each now rest on one named, non-vacuous check, and every schema
  constraint in `schemas/demo0_control_support_matrix.schema.json` has a firing negative control
  next to a positive control -- 16-06 can build on a fully test-covered matrix module and schema.
- No blockers for `16-06`.

---
*Phase: 16-control-support-matrix*
*Completed: 2026-09-11*
