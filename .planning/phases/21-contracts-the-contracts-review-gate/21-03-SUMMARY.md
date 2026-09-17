---
phase: 21-contracts-the-contracts-review-gate
plan: 03
subsystem: contracts
tags: [jsonschema, referencing, draft-2020-12, contract-03, d21-05, d21-05a, demo1a, assessment-package]

# Dependency graph
requires:
  - phase: 21-contracts-the-contracts-review-gate
    plan: 01
    provides: "schemas/demo1a_contract_defs.schema.json (shared $defs), demo1a_contracts.py's
      load_schema/load_contract_schemas/build_registry/schema_errors/canonical_json_bytes/
      document_sha256 call shape, and CONTRACT_SCHEMA_NAMES -- this plan extends all three
      rather than restating them"
  - phase: 21-contracts-the-contracts-review-gate
    plan: 02
    provides: "schemas/demo1a_contract_defs.schema.json's control_outcome/
      unresolved_fallback_outcome/ruling_record_citation $defs, demo1a_contracts.py's
      definition_errors seam and profile_semantic_problems (reused inside
      package_semantic_problems), the supported-control profile schema this plan's
      authority_binding embeds"
provides:
  - "schemas/demo1a_contract_defs.schema.json additions: utc_timestamp, run_id,
    evidence_record_id, authority_gap_reason (D21-03), run_status (D21-04),
    applicability_rule_citation (APPLIC-03) -- reused by 21-04 and Phase 26"
  - "schemas/demo1a_assessment_package.schema.json: CONTRACT-03 package schema, the twelve
    required root sections, additionalProperties:false at every object level, run identity
    (RUN- prefix) structurally distinct from target identity (TARGET- prefix)"
  - "src/hayes_verify/demo1a_contracts.py additions: ASSESSMENT_PACKAGE_SCHEMA_NAME,
    assessment_package_errors, PACKAGE_SEMANTIC_PROBLEM_CODES (16 codes),
    package_semantic_problems, assessment_package_problems -- the digest/identity/provenance
    semantic layer 21-04 builds its RESULT-05 count-coupling conditionals on top of"
affects: [21-04-result-rules-and-run-status-coupling, 26-package-writer-and-entry-point]

# Actuals (#2632) -- pairs with the plan's `estimate` to calibrate future estimates.
actuals:
  tokens: 18129
  tasks: 2
  commits: 2
  plan_head_before: b47e2d95989d6481eea32b4cabb0f79860d0aee5

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "package_semantic_problems(package) -- a new seam in demo1a_contracts.py, structurally
      parallel to profile_semantic_problems: called only on a schema-valid document, returns
      sorted \"<CODE>: <detail>\" strings. Both embedded-copy digest recomputations call
      document_sha256 as a bare module-level name (never a locally bound reference), so a test
      that monkeypatches demo1a_contracts.document_sha256 observes the change inside this
      function too -- the seam that proves the digest check is load-bearing rather than merely
      trusting the package's own declared value."
    - "Disagreement tests recompute the tampered field's own digest (test_a_target_binding_...
      and test_an_authority_binding_...) rather than leaving the stale declared digest in place,
      so each test isolates exactly one semantic-problem code instead of also tripping the
      corresponding EMBEDDED_*_DIGEST_MISMATCH code alongside it."
    - "_contains_enum_array (21-02's test file, narrowed from _contains_array): matches only an
      actual \"enum\": [...] key, not any list anywhere equal to the target array -- see
      Deviations. A property-name list (per_state_counts' required array) legitimately reuses
      the same six outcome-token strings without being a parallel enum restatement."

key-files:
  created:
    - schemas/demo1a_assessment_package.schema.json
    - tests/fixtures/demo1a/contracts/assessment_package.valid.json
    - tests/test_demo1a_assessment_package_schema.py
  modified:
    - schemas/demo1a_contract_defs.schema.json
    - src/hayes_verify/demo1a_contracts.py
    - tests/test_demo1a_supported_control_profile_schema.py
    - .planning/phases/21-contracts-the-contracts-review-gate/21-RED-OBSERVATIONS.md

key-decisions:
  - "CONDITION_NAMES_UNKNOWN_CONTROL (one of the sixteen declared semantic-problem codes) has no
    test named for it anywhere in the plan's own Task 2 action text -- the six codes needing
    'their own small test' are named explicitly and this is not among them, and none of the
    other named scenario tests happens to exercise it. Because
    test_every_semantic_problem_code_is_produced_by_a_named_test (T-21-28) requires every
    declared code to have a producing test, a seventh dedicated small test,
    test_condition_names_unknown_control_is_produced, was added following the exact naming
    convention of the other six. Documented here rather than silently invented."
  - "The two disagreement tests (target_id vs embedded contract, ems_commit vs embedded profile)
    edit the EMBEDDED copy's own identity field and recompute that copy's own digest, rather
    than editing the sibling target_binding/authority_binding field directly -- isolating each
    test to exactly one semantic-problem code (the plan's Task 2 action text names this
    explicitly for the target-binding test: 'digest updated so only the disagreement is
    reported')."
  - "PER_STATE_COUNT_NOT_AN_INTEGER's check is `type(value) is not int`, not `isinstance`, so it
    excludes both a float (1.0, which JSON Schema's own `type: integer` check accepts -- measured
    directly: Draft202012Validator({'type':'integer'}) reports zero errors for 2.0) and a bool
    (a bool is itself schema-rejected by `type: integer`, so unreachable through the
    schema-valid-only calling contract, but the stricter check costs nothing and matches the
    plan's own parenthetical)."

patterns-established:
  - "Pattern 3 (D21-05/CONTRACT-03): package_semantic_problems recomputes both embedded-copy
    digests via document_sha256 (never trusting the package's own declared value), reports the
    embedded profile's own profile_semantic_problems under one prefixed code
    (EMBEDDED_PROFILE_SEMANTIC_PROBLEM), and cross-checks every result's control_id/
    control_version/evidence_citations against the embedded profile and evidence_records rather
    than against any external state -- the shape Phase 26's package writer and replay comparison
    are expected to validate output against."

requirements-completed: [CONTRACT-03, RESULT-01, RESULT-05]

coverage:
  - id: D1
    description: "An assessment-package schema requires exactly twelve root sections and a
      package missing any one is rejected by its own parametrized case; run identity is
      structurally distinct from target identity (RUN- vs TARGET- prefix), and a run id shaped
      as a commit SHA or a bare timestamp is rejected"
    requirement: "CONTRACT-03"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_assessment_package_schema.py::test_a_package_missing_any_required_section_is_rejected"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_assessment_package_schema.py::test_a_package_whose_run_id_equals_its_target_id_is_rejected"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_assessment_package_schema.py::test_a_run_id_shaped_as_a_commit_sha_or_a_bare_timestamp_is_rejected"
        status: pass
    human_judgment: false
  - id: D2
    description: "The package embeds an exact copy of the target contract and the
      supported-control profile, each validated through a cross-file $ref to its own schema,
      beside a canonical-JSON sha256 digest of each; a tampered embedded copy is caught by a
      recomputed digest, observed failing without the recomputation (load-bearing), and a
      reordered copy still matches (one canonical form, insertion-order independent)"
    requirement: "CONTRACT-03"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_assessment_package_schema.py::test_a_tampered_embedded_target_contract_fails_its_digest_check"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_assessment_package_schema.py::test_the_embedded_digest_check_is_load_bearing"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_assessment_package_schema.py::test_a_tampered_embedded_profile_fails_its_digest_check"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_assessment_package_schema.py::test_an_embedded_copy_with_reordered_keys_still_matches_its_digest"
        status: pass
    human_judgment: false
  - id: D3
    description: "Every evidence record carries provenance and its source must start with the
      fixture: marker; a result citing an evidence record the package does not carry is refused
      EVIDENCE_CITATION_UNRESOLVED; a target or authority binding disagreeing with its own
      embedded copy is refused, isolated from the digest check"
    requirement: "RESULT-01"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_assessment_package_schema.py::test_an_evidence_record_without_the_fixture_source_marker_is_rejected"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_assessment_package_schema.py::test_an_evidence_record_missing_provenance_is_rejected"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_assessment_package_schema.py::test_a_result_citing_an_evidence_record_the_package_does_not_carry_is_refused"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_assessment_package_schema.py::test_a_target_binding_disagreeing_with_its_embedded_contract_is_refused"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_assessment_package_schema.py::test_an_authority_binding_disagreeing_with_its_embedded_profile_pin_is_refused"
        status: pass
    human_judgment: false
  - id: D4
    description: "per_state_counts carries exactly the six outcome keys, each a non-negative
      integer, and additionalProperties:false holds at every object level -- proven by an
      independently-derived brace-count walk over the whole package, not a hand-pinned number;
      every one of the sixteen declared semantic-problem codes has a named producing test"
    requirement: "RESULT-05"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_assessment_package_schema.py::test_every_object_level_rejects_an_undeclared_key"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_assessment_package_schema.py::test_every_object_schema_declares_additional_properties_false"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_assessment_package_schema.py::test_the_package_semantic_problem_codes_are_the_declared_tuple"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_assessment_package_schema.py::test_every_semantic_problem_code_is_produced_by_a_named_test"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_assessment_package_schema.py::test_no_contract_schema_id_names_result_or_evidence"
        status: pass
    human_judgment: false

duration: 2h 10min
completed: 2026-09-17
status: complete
---

# Phase 21 Plan 03: Assessment Package Schema & Digest-Checked Embedding Summary

**CONTRACT-03 assessment-package schema (twelve required root sections, additionalProperties:false
throughout) plus package_semantic_problems -- a sixteen-code semantic layer that recomputes both
embedded-copy digests with document_sha256, cross-checks every result against the embedded
profile and evidence_records, and never trusts a package's own declared digest.**

## Performance

- **Duration:** 2h 10min, dominated by one full DEMO-0 regression run (Task 1, 1286.98s/21m27s,
  backgrounded per override 5/6) and two runs of the plan-end demo1a suite (Task 2, ~3 minutes
  each -- the second run needed after the Rule 1 fix below)
- **Started:** 2026-09-17 (session start)
- **Completed:** 2026-09-17
- **Tasks:** 2
- **Files modified:** 7 (3 created, 4 modified)

## Accomplishments

- `schemas/demo1a_contract_defs.schema.json` additions: `utc_timestamp`, `run_id` (`RUN-<UTC
  yyyymmddThhmmssZ>-<8 lowercase hex>`, 29 characters, `minLength`/`maxLength` both set --
  structurally unable to equal a `target_id`'s `TARGET-` prefix), `evidence_record_id` (`EV-NNNN`),
  `authority_gap_reason` (D21-03's three-token vocabulary), `run_status` (D21-04's three-token
  vocabulary, description stating "Resolved means an outcome of PASS, FAIL or NOT_APPLICABLE"
  verbatim), `applicability_rule_citation` (APPLIC-03's shape).
- `schemas/demo1a_assessment_package.schema.json` (CONTRACT-03): `additionalProperties: false` at
  every object level; the twelve required root sections (`schema_version`, `package_kind`,
  `run_manifest`, `target_binding`, `authority_binding`, `evidence_records`, `control_results`,
  `per_state_counts`, `run_status`, `unresolved_conditions`, `human_review_conditions`,
  `known_limitations`); `$defs.run_manifest`, `target_binding`, `authority_binding` (cross-file
  `$ref` to the target-contract and supported-control-profile schemas, D21-06), `evidence_record`
  (fixture-marked `source`), `control_result` (rationale, evidence/applicability citations,
  `authority_gap_reason` nullable), `per_state_counts` (six required integer keys, no aggregate
  score/grade/percentage field anywhere), `condition`, `known_limitation`.
- `src/hayes_verify/demo1a_contracts.py` additions: `ASSESSMENT_PACKAGE_SCHEMA_NAME`,
  `assessment_package_errors`, `PACKAGE_SEMANTIC_PROBLEM_CODES` (16 codes, declaration-ordered),
  `package_semantic_problems` (both embedded-copy digests recomputed with `document_sha256`;
  embedded profile's own semantic problems reported under `EMBEDDED_PROFILE_SEMANTIC_PROBLEM`;
  evidence-record duplication and undeclared-class checks; evidence-citation resolution; result
  sort/uniqueness/profile-membership/version-agreement checks; condition-control-id and
  unresolved/human-review-coverage checks; per-state-count type and tally-agreement checks),
  `assessment_package_problems`.
- A synthetic fixture-approved package (`tests/fixtures/demo1a/contracts/
  assessment_package.valid.json`, `RUN-20260917T000000Z-0a1b2c3d`, one result per outcome, built
  with `canonical_json_bytes` by a scratchpad script, both embedded-copy digests computed with
  `document_sha256`, never hand-typed).
- 55 CONTRACT-03/D21-05/RESULT-01/RESULT-05 tests in
  `tests/test_demo1a_assessment_package_schema.py` (52 top-level test IDs pytest reports; three
  are `@pytest.mark.parametrize` expansions of the twelve-section-missing, run-id-shaped and
  provenance-missing cases into additional cases beyond their own base count), each mutating a
  `copy.deepcopy` of the fixture, never a hand-typed document.
- Two full RED-first cycles quoted verbatim in `21-RED-OBSERVATIONS.md`: Task 1's
  `package_semantic_problems`-stubbed-to-`[]` run (`1 failed, 2 passed in 0.24s`) and Task 2's
  root/`run_manifest`/`source`-pattern hand-removal run (`6 failed, 46 passed in 0.72s`).

## Task Commits

Each task was committed atomically:

1. **Task 1: Tracer -- package schema with embedded copies, the semantic digest check, a valid
   package, and a tampered embedded copy observed failing its digest** - `fd25207916` (feat)
2. **Task 2: CONTRACT-03 shape negative controls, run identity versus target identity,
   fixture-marker provenance, and the RED record** - `a7e7aa58b2` (test)

**Plan metadata:** `pending` (docs: complete plan -- this SUMMARY; per Repository override 10,
STATE.md/ROADMAP.md/REQUIREMENTS.md are untouched and no `state.*`/`roadmap.*`/`requirements.*`/
`phase.complete` helper was called)

## Files Created/Modified

- `schemas/demo1a_contract_defs.schema.json` - shared `$defs` additions (see Accomplishments)
- `schemas/demo1a_assessment_package.schema.json` - CONTRACT-03 package schema
- `src/hayes_verify/demo1a_contracts.py` - `assessment_package_errors`,
  `package_semantic_problems`, `assessment_package_problems` additions
- `tests/fixtures/demo1a/contracts/assessment_package.valid.json` - synthetic valid package
- `tests/test_demo1a_assessment_package_schema.py` - 52 test functions (some parametrized)
- `tests/test_demo1a_supported_control_profile_schema.py` - `_contains_array` narrowed to
  `_contains_enum_array` (Rule 1 deviation, see below)
- `.planning/phases/21-contracts-the-contracts-review-gate/21-RED-OBSERVATIONS.md` - two RED runs
  appended (`21-03 Task 1`, `21-03 Task 2`), quoted verbatim

## Decisions Made

- **`CONDITION_NAMES_UNKNOWN_CONTROL` gets a seventh dedicated small test not literally named in
  the plan.** The plan's Task 2 action text names six codes as needing "their own small test"
  (`EMBEDDED_PROFILE_SEMANTIC_PROBLEM`, `EVIDENCE_RECORD_ID_DUPLICATED`,
  `EVIDENCE_SOURCE_CLASS_UNDECLARED`, `CONTROL_VERSION_DISAGREES_WITH_PROFILE`,
  `PER_STATE_COUNTS_DISAGREE_WITH_RESULTS`, `PER_STATE_COUNT_NOT_AN_INTEGER`); none of the other
  named scenario tests happens to exercise `CONDITION_NAMES_UNKNOWN_CONTROL`, so
  `test_every_semantic_problem_code_is_produced_by_a_named_test` (T-21-28) would fail without one.
  `test_condition_names_unknown_control_is_produced` was added, following the identical naming
  convention as the other six, rather than silently narrowing the sixteen-code tuple or leaving
  the code dead.
- **The two disagreement tests recompute the tampered embedded copy's own digest.** Rather than
  editing `target_binding.target_id`/`authority_binding.ems_commit` directly (which would create
  the disagreement without touching either embedded copy), both tests edit the EMBEDDED copy's
  own identity field and recompute that copy's `_sha256` sibling field -- isolating each test to
  report exactly one semantic-problem code instead of also tripping the paired
  `EMBEDDED_*_DIGEST_MISMATCH` code. The plan's own Task 2 action text states this explicitly for
  the target-binding test ("digest updated so only the disagreement is reported").
- **`test_the_valid_assessment_package_fixture_has_no_errors_or_semantic_problems`, not the
  plan-suggested name.** The literal name the plan's Task 1 action text gives,
  `test_the_valid_assessment_package_fixture_validates_with_zero_errors_and_zero_semantic_problems`
  (95-character identifier), makes even the bare `def name():` form 102 columns -- over the
  100-column line-length regression gate (`tests/test_lint_line_length_regression.py`) with no
  applicable carve-out (the gate's own D12-20 continuation-form exemption is scoped, by exact
  physical line and file, to three specific names in a different file; the single-unsplittable-
  token carve-out does not apply to a multi-token `def` line). Rule 3 (auto-fix blocking issue):
  shortened to a 76-character name preserving the identical meaning, verified the def line is 91
  columns.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] `tests/test_demo1a_supported_control_profile_schema.py::test_the_outcome_enum_is_defined_once_and_the_fallback_restricts_it_by_ref`
regressed the moment this plan's own new schema entered the shared registry.**
- **Found during:** Task 2, running the plan-end `tests/test_demo1a_*.py` verify.
- **Issue:** `_contains_array` (already-committed 21-02 test helper) matched ANY list anywhere in
  a schema equal to the six D21-01 outcome tokens, not only an actual `"enum": [...]` restatement.
  `demo1a_assessment_package.schema.json`'s `per_state_counts` `$defs` object legitimately lists
  the same six tokens, in the same order, as its own `required` property-name array (RESULT-05:
  `per_state_counts` must carry exactly those six keys) -- a JSON object using the vocabulary as
  property names is not a second, parallel enum definition, but the bare list-equality check
  could not distinguish the two roles.
- **Fix:** Renamed to `_contains_enum_array` and narrowed the match to `node.get("enum") ==
  target` specifically, restoring the test's actual intent (D21-01/D21-06: the enum is defined
  exactly once, never restated as a second enum) without losing coverage of a genuine
  restatement. Verified by re-running the full test module (`37 passed`) and the plan-end suite
  a second time (`300 passed`).
- **Files modified:** `tests/test_demo1a_supported_control_profile_schema.py` (outside Task 2's
  declared `<files>` list; committed alongside it in the same commit, with the reasoning stated
  in the commit message -- the identical pattern 21-02 Task 2 set for its own
  `_schema_object_nodes` fix).
- **Commit:** `a7e7aa58b2`
- **Disposition:** Resolved, not deferred -- a genuine regression this plan's own schema addition
  introduced into an already-passing, already-committed test.

### Out-of-scope discovery (already logged by 21-01/21-02, not re-logged)

`test_lint_line_length_regression.py::test_no_tracked_python_file_carries_an_over_length_line`
continues to fail with the identical drift message 21-01 recorded
(`.planning/phases/21-contracts-the-contracts-review-gate/deferred-items.md`,
`.planning/WINDOWS.md` entry 2): a single-token carve-out line in
`src/hayes_verify/demo1a_reconciliation.py` (closed surface, override 15). Measured identically
after both tasks in this plan (`1 failed, 7 passed`), confirming no file this plan edited
introduced the drift. Per the dispatch's `<known_preexisting_failure>` block, this is the
expected, accepted result and is not logged again here.

---

**Total deviations:** 1 auto-fixed (Rule 1, a genuine regression this plan's own schema
introduced into an already-committed test); 1 auto-fixed (Rule 3, a lint-gate-driven test rename
that preserves the original meaning); 0 newly deferred (the one pre-existing issue this plan
measured is already tracked by 21-01/21-02 and unrelated to this plan's own files).
**Impact on plan:** None on CONTRACT-03's own correctness -- the Rule 1 fix restored a real
assertion the plan's own schema addition had silently made vacuous for one node without weakening
its ability to catch a genuine restated enum; the Rule 3 rename changes only a test's own
identifier, not its behavior or the code it exercises.

## Issues Encountered

- **One full DEMO-0 regression run (Task 1, backgrounded per override 5/6), consuming most of
  this plan's wall-clock time:** `tests/test_demo0_*.py` + `test_portfolio_enforced_claim_gate.py`
  reported `1133 passed in 1286.98s (0:21:26)` -- confirming the memory note that this suite's
  runtime varies widely session to session (8.5-30 min observed). Task 2 touched no `src/` or
  `schemas/` file (the RED-first hand-edit to `demo1a_assessment_package.schema.json` was
  restored before any commit, confirmed by `git diff --quiet`), so override 6's DEMO-0 regression
  trigger did not apply to it; the plan-end `tests/test_demo1a_*.py` suite (Task 2) ran twice --
  `1 failed, 299 passed in 192.49s` before the Rule 1 fix above, `300 passed in 181.01s` after it.
- No working-tree ordering mistakes; both tasks' RED-first cycles were captured cleanly on the
  first attempt.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- `demo1a_contracts.PACKAGE_SEMANTIC_PROBLEM_CODES`, `package_semantic_problems` and
  `assessment_package_problems` are ready for 21-04 to layer its RESULT-05 `run_status`/
  `per_state_counts` conditional coupling and the two named negative controls over
  `PER_STATE_COUNTS_DISAGREE_WITH_RESULTS`/`PER_STATE_COUNT_NOT_AN_INTEGER` on top of -- 21-04
  adds no new code to `PACKAGE_SEMANTIC_PROBLEM_CODES` itself (confirmed by this plan's own
  `test_the_package_semantic_problem_codes_are_the_declared_tuple` pinning the tuple at sixteen).
- `schemas/demo1a_assessment_package.schema.json`'s twelve-section shape, embedded-copy `$ref`s
  and digest fields are the target Phase 26's package writer and replay comparison are expected
  to validate output against.
- The one Rule 1 fix (`_contains_array` -> `_contains_enum_array`) is resolved in the one file it
  touched; no follow-up action needed.
- The one pre-existing deferred item (line-length carve-out pin drift, unrelated files) remains
  exactly as 21-01/21-02 measured and disclosed it; not a blocker for 21-04.
- STATE.md, ROADMAP.md and REQUIREMENTS.md remain untouched per Repository override 10; the
  orchestrator writes phase-end tracking by hand.

---
*Phase: 21-contracts-the-contracts-review-gate*
*Completed: 2026-09-17*

## Self-Check: PASSED

All created files confirmed present on disk
(`schemas/demo1a_assessment_package.schema.json`,
`tests/fixtures/demo1a/contracts/assessment_package.valid.json`,
`tests/test_demo1a_assessment_package_schema.py`). Both task commits (`fd25207916`, `a7e7aa58b2`)
confirmed present in `git log --oneline --all`.
