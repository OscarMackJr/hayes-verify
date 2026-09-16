---
phase: 20-read-only-reconciliation-of-origin-main
plan: 06
subsystem: testing
tags: [recon-01, judgements, onboarding, ws1-ws10, schemas, named-groups, demo1a, charter]

requires:
  - phase: 20-read-only-reconciliation-of-origin-main
    provides: "plan 20-01's four-verb demo1a_git_reader, the 289-row record, the example slice shape and BRANCH_MEASUREMENT_COMMIT; plan 20-02's schema, writer refusals, citation resolution, consistency refusals and the sixteen-mutant ledger; plan 20-05's markdown renderer and the fresh-render equality test"
  - phase: 18-aa4-reuse-runtime-gap-classification
    provides: "D18-06's strict reuse test, adopted here as D20-04, and D18-07's derived precedence with mutation kills"
provides:
  - 33 individually authored judgements -- 11 WS1-WS10 onboarding modules and 22 onboarding tests, schemas and authority fixtures -- each judged from origin/main's committed blob against a named DEMO-1 charter clause
  - the first evidence in this phase that the strict D20-04 reuse test actually bites: zero of 33 rows reached reuse, and seven of them were barred by substance rather than by the mechanical import facts
  - three rows carrying a declared dependency on authority this branch does not hold, each naming the specific unheld authority, so the derivation resolves them blocked-pending-authority
  - a test-local named-group individuality check with two non-vacuity legs, both observed firing uncaught, proving no rationale in a named group is boilerplate or shared
  - a repair to two controls that selected a judged row positionally, which the first reference-only row in path order would have disarmed for every later wave
affects: [20-07, 20-08, 20-09, 20-10, phase-21, phase-22]

actuals:
  tokens: 34872
  tasks: 2
  commits: 3
  plan_head_before: 986c5de962ce7ca252e2c9231c206077869266b1

tech-stack:
  added: []
  patterns:
    - "Judge each blob on its own content: name a function, literal, enum or import in it, and say how that bears on the charter clause"
    - "When two readings are defensible, take the less reusable one and say which fact closed the more favourable one (J2)"
    - "Reserve charter_relation `fails` for an artifact whose own rule contradicts the clause; an `adapt` row keeps `serves`, because the technical state already encodes the scoping"
    - "Select a row for a planted mutation by its state, never by its position, so a later wave's judgements cannot disarm the control"
    - "A detector's RED is its non-vacuity legs failing on their own assertions, not a collection error"

key-files:
  created:
    - docs/demo1a/judgements/onboarding-module.json
    - docs/demo1a/judgements/onboarding-test-or-schema.json
  modified:
    - docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json
    - docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.md
    - tests/test_demo1a_reconciliation.py
    - tests/test_demo1a_reconciliation_mutation_kills.py

key-decisions:
  - "Zero of 33 rows judged reuse. The four import-bearing or subprocess-calling modules could not have been, but the other seven modules and all nine schemas were barred by substance -- a named literal, vocabulary or defaulting rule in each"
  - "onboarding_summary.py and onboarding_bundle.py are reference-only with relation `fails`, because each contains a rule that contradicts the clause it targets rather than merely needing scoping"
  - "onboarding_execution.py takes `fail-closed-handling` rather than either clause the plan suggested for it, on the plan's own instruction to choose by the blob's content: its docstring says it never executes evaluators, and its substance is the six-state evidence resolution"
  - "The two authority fixtures are judged on the labelling convention they carry, and J5 is recorded as NOT firing on them: they encode the absence of authority rather than a dependency on any"
  - "The named-group individuality check is test-local, as the plan requires: it is a property of how the judgements were authored, not of the builder"
  - "The M20-13 regression was fixed in the control's row selection, never by retuning the judgement that exposed it"

patterns-established:
  - "A positional `next(... if judged)` selection is a latent defect in any control a later wave will re-run; select by the property the control actually depends on"
  - "A schema that constrains the envelope and leaves the payload a bare object is reference-only, not adapt -- name the unconstrained property"
  - "A test whose own fixture reaches the defect it appears to guard is a statement of intent, not a control, and is judged accordingly"

requirements-completed: [RECON-01]

coverage:
  - id: D1
    description: "All 11 onboarding-module rows carry an individually judged technical state, a rationale naming what in that origin blob decides it, a charter clause and relation, an authority-dependency declaration and role-typed citations including their own classified-artifact citation"
    requirement: "RECON-01"
    verification:
      - kind: integration
        ref: "./.venv/Scripts/python.exe -m hayes_verify.demo1a_reconciliation -- EXIT=0"
        status: pass
      - kind: integration
        ref: "Task 1 group one-liner printing GROUP 11 JUDGED 11 UNIQUE 11 MIN_LEN 762 TOTAL_JUDGED 13"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_every_judgement_cites_its_own_origin_blob"
        status: pass
    human_judgment: false
  - id: D2
    description: "All 22 onboarding-test-or-schema rows carry the same judged fields, and every test row cites the origin module it exercises as origin-dependency"
    requirement: "RECON-01"
    verification:
      - kind: integration
        ref: "Task 2 acceptance one-liner printing TEST_ROWS 11 ALL_CITE_DEPENDENCY True NONE_REUSE True"
        status: pass
      - kind: integration
        ref: "Task 2 group one-liner printing GROUP 22 JUDGED 22 TOTAL_JUDGED 35 STATUS INCOMPLETE_JUDGEMENT"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_every_citation_resolves_to_its_recorded_blob"
        status: pass
    human_judgment: false
  - id: D3
    description: "No onboarding row is judged reuse where its origin blob's imports rule it out; in fact no onboarding row is judged reuse at all"
    requirement: "RECON-01"
    verification:
      - kind: integration
        ref: "Task 1 acceptance one-liner printing NO_REUSE_WHERE_FORBIDDEN True"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_reuse_is_refused_for_code_with_a_first_party_import"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_reuse_is_refused_for_code_that_imports_subprocess"
        status: pass
    human_judgment: false
  - id: D4
    description: "Every named-group rationale judged so far is unique and at least 80 characters, proven by a check observed firing on a planted duplicate and on a 79-character rationale"
    requirement: "RECON-01"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_every_named_group_rationale_is_individual"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_the_named_group_rationale_check_fires_on_a_duplicate"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_the_named_group_rationale_check_fires_on_a_short_rationale"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_bulk_group_rationales_are_not_inspected"
        status: pass
    human_judgment: false
  - id: D5
    description: "After this plan the record carries judged_count 35 and record_status INCOMPLETE_JUDGEMENT, and the committed markdown equals a fresh render"
    requirement: "RECON-01"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_reconciliation_markdown.py#test_the_committed_markdown_equals_a_fresh_render"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_the_committed_record_equals_a_fresh_build"
        status: pass
    human_judgment: false
  - id: D6
    description: "No judgement text claims or implies a developer review, and the record still carries the schema const AGENT_AUTHORED_NOT_REVIEWED_BY_DEVELOPER"
    requirement: "RECON-01"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_no_judgement_text_claims_a_developer_ruling"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation_schema.py#test_the_record_cannot_claim_developer_review"
        status: pass
    human_judgment: false
  - id: D7
    description: "The repair to the two positionally-selecting controls preserves what each proves: M20-13 is still killed by its named control and all 27 mutant ids are unchanged"
    requirement: "RECON-01"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_reconciliation_mutation_kills.py#test_every_declared_mutant_is_killed_by_its_named_control[M20-13]"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_the_writer_refuses_a_final_state_that_disagrees_with_the_predicate"
        status: pass
    human_judgment: false
  - id: D8
    description: "Whether each of the 33 judged technical states is substantively RIGHT against the DEMO-1 charter -- whether onboarding_summary really is reference-only rather than adapt, whether onboarding_plan really is adapt rather than reuse"
    verification: []
    human_judgment: true
    rationale: "Every check in this plan constrains form and evidence: that a rationale is present, individual, at least eighty characters, free of any ruling claim, and that its citations resolve to the blobs the rows already classify. Not one of them can tell whether the conclusion is correct. D20-07 says so explicitly, and this is the first wave of the phase that authors conclusions rather than machinery. The developer reviews these findings at Phase 21's blocking contracts gate; judgement_review_state remains AGENT_AUTHORED_NOT_REVIEWED_BY_DEVELOPER, and no agent may record that ruling."

duration: 1h 30m
completed: 2026-09-16
status: complete
---

# Phase 20 Plan 06: Judging the WS1-WS10 Onboarding Modules and Their Tests and Schemas

**Thirty-three origin/main artifacts judged one at a time against the DEMO-1 charter under D20-04's strict test -- zero reached `reuse`, three declared a dependency on authority this branch does not hold, and a named-group individuality check with two observed-firing legs proves not one of the rationales is boilerplate.**

## Performance

- **Duration:** 1h 30m (from dispatch through the SUMMARY commit; the first task commit landed at 04:39:19 after all 33 origin blobs had been read)
- **Tasks:** 2 of 2
- **Files created:** 2 - **modified:** 4
- **Longest single step:** the full `tests/test_demo1a_*.py` set, 546.78s (09:06), run twice
- **New tests:** 4 test functions plus one test-local helper; the `demo1a` set went from 277 to 281 cases

## Accomplishments

- **This is the first wave of the phase that authors conclusions, and the strict test was allowed to bite.** Zero of 33 rows reached `reuse`. Four modules could never have (`onboarding_applicability`, `onboarding_execution` and `onboarding_orchestrator` carry a first-party import; `onboarding_checkout` and `onboarding_orchestrator` call `subprocess`), and the builder would have refused them. The other seven modules and all nine schemas had `reuse` mechanically available and were still judged down, each on a fact named in its own rationale.
- **Every rationale names something a reviewer can go and check.** `onboarding_review.py` writes the literal `2026-08-16T00:00:00Z` as `created_at` on every item it emits. `onboarding_reassessment.inventory()` reads `sorted(Path(run).rglob('*') if False else [])` and therefore returns an empty mapping for every run. `onboarding_summary.summarize()` ends its `if`/`elif` ladder on `else: COMPLIANT`, so an APPLICABLE, SUPPORTED_AUTOMATED control with no machine result at all is recorded compliant.
- **One judgement was reached by reading the test's own fixture rather than its assertions.** `test_onboarding_summary.py` marks every control `EXECUTION_READY` and then calls `summarize` with empty review and machine-result mappings, so `EMS-CTRL-025` *is* recorded COMPLIANT with no evaluator output inside the test run, while the assertion looks only at the aggregate being `PARTIAL`. The test reaches the fail-open branch and does not notice, which is why it is `reference-only` and not `adapt`.
- **Three rows declare an unheld authority, each naming it.** `onboarding_applicability.py` because origin's own gap matrix classifies "New-target effective applicability" as `GOVERNANCE_BLOCKED`; `onboarding_orchestrator.py` and `tests/test_onboarding_orchestrator.py` because `run_synthetic_pilot` requires `registry/wave2d_evaluator_registry_v1_10.json`, whose own `status` reads `DRAFT` and `registry_state` `CANDIDATE_FROZEN`. All three derive to `blocked-pending-authority`.
- **The individuality check was observed failing before it was believed.** In the RED commit the helper deliberately inspected nothing, and the two non-vacuity legs failed on their own assertions (`AssertionError: []`) while the clean and bulk-group legs passed -- which is exactly the accident a detector that never fires produces, and the reason those legs exist.
- **The full set caught a regression my task verify lists could not.** Both tasks' verify sets were green; the full `tests/test_demo1a_*.py` run returned `2 failed, 279 passed`. See deviation 1.

## The J11 record -- Task 1, the 11 WS1-WS10 modules

`final` is derived, never typed. All 11 rows are `ABSENT` here with authority basis `NONE_BY_RULE`.

| Path (under `src/hayes_verify/`) | Technical | Final | Clause / relation | The fact that decided it |
|---|---|---|---|---|
| `onboarding_identity.py` | adapt | adapt | immutable-target-contract / serves | Pure stdlib, so nothing mechanical barred reuse; `repository_snapshot` takes and emits no commit field and its schema is `additionalProperties: false` over nine properties, none a commit -- the clause's binding is unrepresentable without editing both |
| `onboarding_classification.py` | adapt | adapt | classification-and-applicability / serves | `BOOLEAN_ATTRIBUTES`, `NON_BOOLEAN_ATTRIBUTES` and `HUMAN_CONFIRMATION_REQUIRED` are module-level frozensets and any attribute outside them is refused; DEMO-1A resolves that vocabulary from an EMS commit not yet pinned |
| `onboarding_applicability.py` | adapt | **blocked-pending-authority** | classification-and-applicability / serves | First-party import of `onboarding_classification`; substance is strong (UNKNOWN never collapses to NOT_APPLICABLE) but origin's own gap matrix marks new-target effective applicability `GOVERNANCE_BLOCKED` |
| `onboarding_plan.py` | adapt | adapt | supported-control-profile / serves | `_support` derives support from `implementation_state` plus `automation_boundary`; DEMO-1A's profile is derived from DEMO-0's ten conditions, so adopting it unchanged would substitute onboarding's definition of support for DEMO-0's |
| `onboarding_execution.py` | adapt | adapt | fail-closed-handling / serves | First-party import of `onboarding_plan`; `_evidence_state` separates six states and routes every non-RESOLVED one to a `NO_REQUEST_*` disposition rather than an inferred result |
| `onboarding_checkout.py` | adapt | adapt | immutable-target-contract / serves | Imports `subprocess` and shells git -- D20-04's own named example of adapt; `verify_checkout` does compare `head_commit_sha` against `expected_commit` and return `COMMIT_MISMATCH` |
| `onboarding_review.py` | adapt | adapt | acceptance-traceability / serves | Pure stdlib, so reuse turned on the bytes: `build_queue` writes the literal `2026-08-16T00:00:00Z` as `created_at` on the queue and every item, and `source_artifact_reference` is the literal `frozen-lineage` |
| `onboarding_summary.py` | **reference-only** | reference-only | fail-closed-handling / **fails** | The finding-state ladder ends `else: COMPLIANT`, so an APPLICABLE, SUPPORTED_AUTOMATED, unblocked control with no machine result is recorded compliant -- reversing a default is not scoping an input |
| `onboarding_bundle.py` | **reference-only** | reference-only | assessment-package / **fails** | `missing_artifacts` is the literal `[]`, `required_artifact_count` is set equal to `artifact_count`, `integrity_state` is `COMPLETE` unconditionally and certification writes `status: PASS` before any check |
| `onboarding_reassessment.py` | **reference-only** | reference-only | assessment-package / serves | `inventory()` iterates `rglob('*') if False else []` and always returns `{}`; `compare()` tests `current[key]` against `current.get('prior_' + key)`, comparing the caller's dict with itself. `classify_changes` is the sound part and carries the reference value |
| `onboarding_orchestrator.py` | adapt | **blocked-pending-authority** | single-entry-point-json-replay / serves | Twelve first-party imports and `subprocess` -- the only module both refusals would reject; stamps `datetime.now(UTC)` into nearly every artifact and the hashes over them, so two runs are not byte-identical; requires the DRAFT/CANDIDATE_FROZEN v1.10 registry |

## The J11 record -- Task 2, the 22 tests, schemas and fixtures

Every one of the 11 test files carries a first-party import, so `reuse` was mechanically unavailable for all of them (D20-11).

| Path | Technical | Final | Clause / relation | The fact that decided it |
|---|---|---|---|---|
| `tests/test_onboarding_identity.py` | adapt | adapt | immutable-target-contract / serves | Binds `AUTH` to an absolute filesystem literal into a sibling EMS checkout on the authoring machine; the negative cases (malformed id, duplicate id, local path refused) carry over |
| `tests/test_onboarding_classification.py` | adapt | adapt | classification-and-applicability / serves | States the tri-state discipline as cases: UNKNOWN retained over four attributes, a missing boolean not defaulting False, and the string `'false'` refused where a boolean belongs |
| `tests/test_onboarding_applicability.py` | adapt | adapt | classification-and-applicability / serves | Parametrised UNKNOWN-never-NOT_APPLICABLE over all four booleans, plus an assertion that no `compliance_result` key appears at all; all fixtures are literal policy dicts, so no unheld authority is needed |
| `tests/test_onboarding_plan.py` | adapt | adapt | supported-control-profile / serves | Pins the support mapping directly, and is the fixture source four other files in this group import -- the one file here whose adoption the others presuppose |
| `tests/test_onboarding_execution.py` | adapt | adapt | fail-closed-handling / serves | One test walks MISSING, STALE, CONFLICTING and INACCESSIBLE in a single body; wrong-`authority_type` evidence resolves INSUFFICIENT rather than being accepted |
| `tests/test_onboarding_checkout.py` | adapt | adapt | immutable-target-contract / serves | The only file tripping both consistency facts; seven failure states each get a case, and the composition manifest is re-serialised before and after to prove verification mutated nothing |
| `tests/test_onboarding_review.py` | adapt | adapt | acceptance-traceability / serves | Two functions for a five-state lifecycle; determinism and out-of-order refusal are established, while EXCEPTION_APPROVED and SUPERSEDED reference refusals have no case |
| `tests/test_onboarding_summary.py` | **reference-only** | reference-only | fail-closed-handling / **fails** | Its own fixture reaches the module's fail-open branch -- `EMS-CTRL-025` is recorded COMPLIANT with no machine result -- and the assertion looks only at the aggregate |
| `tests/test_onboarding_bundle.py` | **reference-only** | reference-only | assessment-package / **fails** | Its single test asserts `integrity_state == COMPLETE` and `compliance_attestation is False`, both unconditional literals in the module, so it cannot fail for any input |
| `tests/test_onboarding_reassessment.py` | adapt | adapt | assessment-package / serves | Exercises only `classify_changes`, the sound part of its module; `inventory()` and `compare()`, the two defective functions, have no case here |
| `tests/test_onboarding_orchestrator.py` | adapt | **blocked-pending-authority** | single-entry-point-json-replay / serves | Three tests drive `run_synthetic_pilot`, which requires the DRAFT/CANDIDATE_FROZEN v1.10 registry; carries a governance check reading the module's own source for absolute machine paths |
| `schemas/repository_snapshot.schema.json` | **reference-only** | reference-only | immutable-target-contract / **fails** | `additionalProperties: false` over nine required properties with no commit among them, so a snapshot carrying the exact commit SHA this clause binds to is rejected, not merely unconstrained |
| `schemas/classification_snapshot.schema.json` | **reference-only** | reference-only | classification-and-applicability / serves | Envelope well constrained; `attributes` and `classification_completeness` are bare object types, so the tri-state rule is outside what it can reject and an empty attributes object validates |
| `schemas/effective_applicability_snapshot.schema.json` | adapt | adapt | classification-and-applicability / serves | The only one constraining the payload: a three-value `applicability_state` enum and a required per-row `decision_reason`; scoped by the closed root and by `hayes_registry` / `historical_freeze_reference` |
| `schemas/assessment_plan.schema.json` | **reference-only** | reference-only | supported-control-profile / serves | `state` is a const of FROZEN and `plan_sha256` is pattern-bound, but the four arrays carrying the profile have no items schema, so a plan whose control rows are empty objects validates |
| `schemas/evidence_resolution.schema.json` | adapt | adapt | fail-closed-handling / serves | Its eight-value `resolution_state` enum is the fail-closed vocabulary written down and all nine fields are required; it declares no `additionalProperties` at all, so closure is the scoping |
| `schemas/request_composition_manifest.schema.json` | **reference-only** | reference-only | acceptance-traceability / serves | Fifteen required names, property schemas for three; the one substantive constraint is `plan_hash_unchanged` as a const of true, so a changed-plan composition is unrepresentable |
| `schemas/checkout_verification.schema.json` | **reference-only** | reference-only | immutable-target-contract / serves | Its eleven-value enum enumerates the ways an identity check fails closed, but includes `IDENTITY_UNVERIFIABLE`, which `verify_checkout` returns on no path -- vocabulary and producer already disagree by one |
| `schemas/execution_readiness_manifest.schema.json` | **reference-only** | reference-only | deterministic-collectors-and-evaluators / **fails** | A type, a required list of eleven names, and no `properties` key at all; a manifest whose `execution_ready_request_count` is the string `'all'` validates |
| `schemas/onboarding_orchestration_manifest.schema.json` | adapt | adapt | single-entry-point-json-replay / serves | `hand_supplied_machine_result_count` const 0 with `actual_evaluator_invocation_count` minimum 1 -- the strongest statement here that a conclusion must come from execution; scoped by the SYNTHETIC_PILOT const and the open root |
| `tests/fixtures/onboarding_authority/test_quality_control_requirements.json` | **reference-only** | reference-only | acceptance-traceability / serves | Its `requirements` array is empty, so it asserts no control requirement; its value is the labelling convention that makes `AuthoritySource` refuse it as published EMS. J5 explicitly does not fire: it encodes the absence of authority |
| `tests/fixtures/onboarding_authority/test_quality_publication_certification.json` | **reference-only** | reference-only | acceptance-traceability / serves | Carries `publication_state: TEST_FIXTURE_NOT_CONTROLLED_EMS` -- an artifact naming itself outside controlled EMS -- but certifies nothing: no subject, no hash, no issuer |

**Totals across both tasks:** 19 `adapt`, 13 `reference-only`, 3 `blocked-pending-authority`, **0 `reuse`**, 0 `not-relevant`. `judged_count` 35, `record_status` `INCOMPLETE_JUDGEMENT`, exactly the pre-registered ladder rung.

## Task Commits

1. **Task 1: the 11 WS1-WS10 onboarding modules judged** - `a9b03e52fc` (feat)
2. **Task 2 RED: the named-group individuality check, observed failing** - `dd7b02ee9e` (test)
3. **Task 2 GREEN: the 22 tests, schemas and fixtures judged, plus the M20-13 repair** - `3ba6429489` (feat)

`commits: 3` is **measured, not narrated**: `git rev-list --count 986c5de962..HEAD`, against the base written to disk before the first commit. The commit carrying this SUMMARY is the fourth.

## Files Created/Modified

- `docs/demo1a/judgements/onboarding-module.json` (17,530 bytes, CR 0) - slice `onboarding-module`, 11 judgements, sorted by path
- `docs/demo1a/judgements/onboarding-test-or-schema.json` (35,264 bytes, CR 0) - slice `onboarding-test-or-schema`, 22 judgements, sorted by path
- `docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json` (322,233 bytes, CR 0) - regenerated twice; `judged_count` 2 -> 13 -> 35
- `docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.md` (80,709 bytes, CR 0) - regenerated with the record by the same command
- `tests/test_demo1a_reconciliation.py` - `NAMED_GROUP_RATIONALE_FLOOR`, `named_group_rationale_problems`, `_judged_named_group_rows` and the four named tests; plus the Rule 1 selection repair
- `tests/test_demo1a_reconciliation_mutation_kills.py` - the same selection repair in `killer_writer_refuses_predicate_disagreement`; **no mutant row added, removed or reworded**

## Decisions Made

- **Zero reuse is the honest outcome, and it is recorded rather than softened.** D20-04 requires usability byte-for-byte at a new path with no code edit, and J2 requires the less reusable reading when two are defensible. Seven modules and nine schemas had `reuse` mechanically available; each was closed by a named fact. A record that manufactured a reuse here would be exactly the success-shaped failure the requirements' organising principle names.
- **`fails` is reserved for an artifact whose own rule contradicts its clause.** `onboarding_summary` (compliant-by-default), `onboarding_bundle` (complete-by-construction), `repository_snapshot.schema.json` (rejects the commit field the clause requires) and `execution_readiness_manifest.schema.json` (constrains nothing at the execution gate) take `fails`. Every `adapt` row keeps `serves`, because the technical state already encodes "after the named scoping". Stating the principle here so a later wave applies the same line rather than a new one.
- **`onboarding_execution.py` was judged against `fail-closed-handling`.** The plan suggested `supported-control-profile` or `deterministic-collectors-and-evaluators` for "plan and execution", and also instructed that the clause be chosen by the blob's content. The module's own docstring says it "never executes evaluators", which rules the second out, and it consumes a profile rather than building one. Its substance is the six-state evidence resolution, so `fail-closed-handling` is the honest clause.
- **The two authority fixtures record J5 as not firing.** They are labelled `TEST_FIXTURE` and one declares `TEST_FIXTURE_NOT_CONTROLLED_EMS`; an artifact that encodes the absence of authority does not depend on unheld authority. Saying so in the rationale is more useful to a Phase 21 reader than a bare `false`.
- **No rationale reproduces an absolute filesystem literal found in an origin blob.** `test_onboarding_identity.py` binds a machine-specific path, and that fact is the judgement; copying the literal into a tracked artifact would put a machine path into this repository's history for no gain.

## Deviations from Plan

### 1. [Rule 1 - Bug] My first reference-only row disarmed two controls that select a judged row positionally

- **Found during:** the full `tests/test_demo1a_*.py` run after Task 2's GREEN work, which returned **`2 failed, 279 passed`**. **Both tasks' own verify sets were green** -- Task 1's three-file set at 84 passed and Task 2's checks at 6 passed.
- **Issue:** `tests/test_demo1a_reconciliation.py::test_the_writer_refuses_a_final_state_that_disagrees_with_the_predicate` and `tests/test_demo1a_reconciliation_mutation_kills.py::killer_writer_refuses_predicate_disagreement` both did `next(r for r in record["rows"] if r["outcome"] is not None)` -- the first judged row in path order -- and then asserted `final_state != "reference-only"` before planting `"reference-only"` over it. That guard exists so the planted value is a genuine change; a no-op mutation would make the writer correctly not refuse, and the control would pass vacuously. Until this plan the first judged row was `src/hayes_verify/aa4_live_evaluator.py` (`adapt`). My slice introduced `schemas/assessment_plan.schema.json` (`reference-only`), which sorts first, so both guards tripped: `AssertionError: assert 'reference-only' != 'reference-only'`.
- **Fix:** both now select **by state, never by position** -- `next(... if r["outcome"] is not None and r["outcome"]["final_state"] != "reference-only")` -- so the planted value is a genuine change by construction rather than by an accident of which rows happen to be judged. Each carries a comment recording why, so a later reader does not "tidy" it back.
- **What I refused to do:** retune the judgement of `schemas/assessment_plan.schema.json` to make the tests pass. That row is `reference-only` because its four profile-carrying arrays have no items schema, which is true regardless of what any test needs. Adjusting a substantive judgement to satisfy a positional assumption in a control would be precisely the failure this phase exists to avoid.
- **Why it would have recurred:** waves 7-10 judge 254 more rows, many of which will sort ahead of the current first row. The positional selection was a latent defect that any of those waves would have tripped.
- **Proof the control is preserved:** M20-13 forces `_semantic_contradictions` to return `[]`; the killer then reaches the write, the writer does not raise, and the killer raises its own `DID NOT RAISE`. That path is untouched by the selection change. All **27 mutant ids are unchanged**, `REMOVED_LINES` in that file is **1** (the single selection line), and the mutation ledger itself was not edited.
- **Files modified:** `tests/test_demo1a_reconciliation.py`, `tests/test_demo1a_reconciliation_mutation_kills.py`
- **Verification:** targeted re-run **6 passed**; full set **281 passed, 0 failed** in 546.78s.
- **Commit:** `3ba6429489`

### 2. [Disclosure] I edited a file outside the plan's `files_modified`

`tests/test_demo1a_reconciliation_mutation_kills.py` is plan 20-02's file and is not in this plan's `files_modified`. Deviation 1 could not be fixed inside my declared surface: one of the two broken controls lives there, and leaving it red was not an option. The edit is the minimum that repairs it -- one selection expression, plus a comment -- and it adds, removes and rewords no mutant. `git show --name-status --format= HEAD` for `3ba6429489` therefore lists **five** files where the plan's acceptance criterion anticipated four. The fifth is named here rather than folded in quietly.

### 3. [Disclosure] Each task's commits union to its planned file set; Task 2 is split RED/GREEN

The dispatch requires RED then GREEN for a `tdd="true"` task, while the task's `<acceptance_criteria>` says `git show --name-status --format= HEAD` lists exactly its planned files, which assumes one commit. Plans 20-02 through 20-05 met the same tension the same way.

| Task | Planned files | Union of its commits | Result |
|---|---|---|---|
| 1 | 3 | 3 | exact |
| 2 | 4 | 5 | the four planned, plus the deviation-1 file disclosed above |

### 4. [Disclosure - tooling, not a RED defect] `gsd_run check tdd-red-evidence` was not run

The gate parses its `output` field as `node --test` TAP, which the runner here never emits, so a valid RED returns `INVALID_RED`. Plans 20-01 through 20-05 each recorded hitting this, and the dispatch for this plan instructed the same. **Its verdict for plan 20-06 is therefore not recorded, because the gate was not run -- not because it passed.** No TAP was synthesized: hand-writing a `not ok` line would fabricate exactly the artifact the gate exists to verify. The real RED evidence is quoted in full under TDD Gate Compliance below.

### 5. [Disclosure] The RED commit contains a deliberately inert helper

`dd7b02ee9e` defines `named_group_rationale_problems` returning `[]` unconditionally, with a docstring saying so. That is the RED: a detector's failing state is its non-vacuity legs failing on their own assertions, which is stronger evidence than a collection error, because it demonstrates the legs are sensitive to the behaviour rather than to an import. The inert body existed for one commit and is gone in `3ba6429489`; no stub remains in the tree.

### 6. [Disclosure] `20-RED-OBSERVATIONS.md` was deliberately not touched

Plans 20-02 through 20-05 appended their RED observations to that file, but it is **not** in this plan's `files_modified`, and this plan's overrides require explicit-path commits of exactly the planned surface. Having already had to step outside that surface once (deviation 2), I did not do so a second time for a document the plan did not ask me to write. The RED evidence is recorded verbatim in this SUMMARY instead.

### 7. [Deliberate non-execution] No tracking helper was called and no phase-tracking file was touched

Hard constraint 7 and the plan's overrides forbid any `state.*`, `roadmap.*` or `requirements.*` helper, any `.planning/STATE.md` edit, and any REQUIREMENTS.md checkbox. All three files are untouched. `requirements-completed: [RECON-01]` in the frontmatter above is this plan's own frontmatter copied verbatim as the template requires; it does **not** mean the RECON-01 checkbox should be ticked -- RECON-01 spans waves 6 through 10 and is not satisfied by this plan. Phase tracking is the orchestrator's, by hand, at phase close.

`.planning/WINDOWS.md` exists and was deliberately left alone: this plan produced no stub, no skipped test and no unrun `<verify>`, so it has no entry to add.

---

**Total deviations:** 1 real bug of mine caught by the full set after both task verify sets were green (Rule 1), 5 disclosures, 1 deliberate non-execution under a binding constraint.
**Impact on plan:** no scope creep; no pin was moved; no measured figure was adjusted; no judgement was retuned to satisfy a test; no detector, allowlist, killer or mutation-ledger row was weakened, removed or reworded; no DEMO-0 artifact was written to; `origin/main` was never addressed by ref name.

## Known Stubs

None. A scan of all six created or modified files for `TODO`, `FIXME`, `NotImplemented`, `placeholder`, `XXX` and `HACK` returned nothing, and neither edited test file carries a `skip` or `xfail`. Every symbol in the plan's artifact table exists and is exercised by a named test.

Every `mitigate` row in the plan's threat register names a check that exists and ran:

| Threat | Enforcing check, as shipped |
|---|---|
| T-20-58 | The CLI's consistency refusals ran on every build (`EXIT=0` four times), guarded by `::test_reuse_is_refused_for_code_with_a_first_party_import` and `::test_reuse_is_refused_for_code_that_imports_subprocess`, plus the acceptance one-liners printing `NO_REUSE_WHERE_FORBIDDEN True` and `NONE_REUSE True` |
| T-20-59 | `::test_every_named_group_rationale_is_individual` with non-vacuity `::test_the_named_group_rationale_check_fires_on_a_duplicate` and `::test_the_named_group_rationale_check_fires_on_a_short_rationale`, both observed firing uncaught |
| T-20-60 | `::test_no_judgement_text_claims_a_developer_ruling` and the writer's ruling-claim refusal; additionally swept both slices directly against `RULING_CLAIM_PATTERNS`, returning `RULING_HITS []` |
| T-20-61 | `write_record`'s schema validation and citation resolution in each task's CLI verify, plus `::test_every_citation_resolves_to_its_recorded_blob`, `::test_every_judgement_cites_its_own_origin_blob` and `::test_the_committed_record_validates_against_the_schema` |
| T-20-64 | `test_demo1a_phase_governance.py::test_no_phase_twenty_document_or_test_invokes_a_bare_python`, which covers this SUMMARY |
| T-20-65 | Each task's `git show --name-status --format= HEAD` and the porcelain comparison, ending at the session baseline |

T-20-62 and T-20-63 are `accept` rows and are unchanged: all 33 rows are `ABSENT` here so no working-tree twin exists at any of these paths, and whether a technical state is substantively right is D8 above, for the developer at Phase 21.

## Threat Flags

None. This plan adds no network endpoint, no auth path and no new trust boundary. It ships no new shipped-module source at all -- the only `.py` files touched are two test files -- so the Phase 15 discovery-token hazard could not fire, and no `src/hayes_verify/demo1a_*` module was created or edited.

## Verification

| Check | Result |
|---|---|
| Task 1 CLI (`--summary-only`, then the write) | `EXIT=0` both times |
| Task 1 group one-liner | `GROUP 11 JUDGED 11 UNIQUE 11 MIN_LEN 762 TOTAL_JUDGED 13 REUSE []`, `EXIT=0` |
| Task 1 acceptance one-liner | `NO_REUSE_WHERE_FORBIDDEN True` |
| Task 1 verify set (3 files) | **84 passed in 230.03s**, 0 FAILED/ERROR |
| Task 2 RED, observed | **2 failed, 2 passed in 20.05s** -- both failures `AssertionError: []` on the planted duplicate and the 79-character rationale |
| Task 2 CLI (`--summary-only`, then the write) | `EXIT=0` both times; `judged_count 35`, `record_status INCOMPLETE_JUDGEMENT` |
| Task 2 group one-liner | `GROUP 22 JUDGED 22 TOTAL_JUDGED 35 STATUS INCOMPLETE_JUDGEMENT`, `EXIT=0` |
| Task 2 acceptance one-liner | `TEST_ROWS 11 ALL_CITE_DEPENDENCY True NONE_REUSE True` |
| Non-vacuity legs, run uncaught | `CLEAN_RECORD_PASSES True`; `DUPLICATE -> ['DUPLICATE_RATIONALE: schemas/assessment_plan.schema.json, schemas/checkout_verification.schema.json']`; `SHORT -> ['RATIONALE_TOO_SHORT: schemas/assessment_plan.schema.json']`; `BOTH_CONTROLS_FIRED`, `EXIT=0` |
| **Full `tests/test_demo1a_*.py`, first run** | **2 failed, 279 passed in 541.03s** -- the deviation-1 regression |
| **Full `tests/test_demo1a_*.py`, after the repair** | **281 passed in 546.78s (09:06)**, 0 FAILED/ERROR - the authoritative gate |
| Targeted re-run of both repaired controls plus the four new tests | **6 passed, 68 deselected in 71.79s** |
| Mutant ids unchanged vs `HEAD` | `MUTANT_IDS_UNCHANGED True 27`; `REMOVED_LINES 1` in that file |
| `ruff check` on both edited test files | clean, `RUFF_EXIT=0` |
| Line-length regression gate | **8 passed** at every staging, each `&&`-joined to its commit so the commit could not run on a red gate |
| Ruling-claim sweep over both slices | `RULING_HITS []` |
| Cross-slice rationale uniqueness | `TOTAL_RATIONALES 33 UNIQUE 33 MIN_LEN 661` |
| Record / markdown / both slices, CR bytes | 0 / 0 / 0 / 0 |
| Both edited test files, CR bytes | 0 and 0; max line length 100 and 99 |
| `judgement_review_state` | `AGENT_AUTHORED_NOT_REVIEWED_BY_DEVELOPER` - unchanged |
| Final state counts | `adapt 19, reference-only 13, blocked-pending-authority 3, reuse 0, not-relevant 0`; 35 judged + 254 unjudged = 289 |
| `git status --porcelain -- generated/demo docs/demo` | **0 lines** - no DEMO-0 artifact touched |
| `refs/remotes/origin/main` | `ee9aa255451591e1e64c611b2ffbcb6e60e43ede` - unmoved, checked at start, mid-plan and at close |
| `git status --porcelain` at close | **265 lines / 258 untracked** - identical to the session baseline |

No pass or fail was judged from a piped exit code: every verdict above was read from the runner's own final summary line in a file captured outside this repository. Only one test process ran at a time. No `git clean`, `reset`, `stash`, `checkout --`, `restore`, `switch`, `stash pop` or `--amend` was run at any point, and no fetch, merge, cherry-pick or push touched `origin/main`. Every origin blob was read as `ee9aa25545:<path>` through `cat-file`; no working-tree file at a population path was opened.

## TDD Gate Compliance

| Task | Gate | Commit | State |
|---|---|---|---|
| 1 | - | `a9b03e52fc` `feat(20-06)` | not a `tdd="true"` task; judgements verified by the CLI's own refusals and the two one-liners |
| 2 | RED | `dd7b02ee9e` `test(20-06)` | present - **2 failed, 2 passed**; both failures `AssertionError: []`, on the planted duplicate and on the 79-character rationale |
| 2 | GREEN | `3ba6429489` `feat(20-06)` | present - full set **281 passed** |
| 2 | REFACTOR | - | not needed; the deviation-1 repair is a Rule 1 fix, folded into GREEN so no intermediate commit left the suite red |

`check tdd-red-evidence` was not run for this plan; see deviation 4 for why, and for what is recorded in its place. The RED was verified the way the reference actually requires: the **target** tests failed, on assertions for the planned behaviour, and the two legs that passed are precisely the ones a never-firing detector passes by accident.

## Issues Encountered

- **My task verify lists were both green while the suite was red, exactly as plan 20-05 warned.** Task 1's three-file set reported 84 passed and Task 2's targeted checks 6 passed; the full `tests/test_demo1a_*.py` set reported `2 failed, 279 passed`. The failing file, `tests/test_demo1a_reconciliation_mutation_kills.py`, was in neither task's `<verify>` list. 20-05's standing condition -- run the full set, not the plan's verify list -- is what caught this, and it should be treated as binding for waves 7 through 10, every one of which adds judged rows and can therefore move which row sorts first.
- **A judgement can break a test without being wrong.** This was the subtler half of deviation 1. The natural first reaction to a red test caused by one's own data is to change the data. Here the data was correct and the test's row selection was not, and the two are distinguishable only by asking what the control is actually for. Recording it because the same shape will recur in every remaining wave of this phase.
- **The strict reuse test is harder to pass than the group's shape suggests.** Seven of the eleven modules had `reuse` mechanically available. Every one of them turned out to carry a literal, a frozen vocabulary or a defaulting rule that a DEMO-1A adoption must change. That is a finding about the onboarding MVP, not an artefact of pessimism, and it is why each rationale names the specific blocker.
- **The full `demo1a` set took 546.78s and 541.03s**, consistent across both runs and with plan 20-05's 539.81s. Both were backgrounded, so the 600s watchdog was never at risk; a foreground run would have been marginal.
- **`core.autocrlf=true` with no `.gitattributes`** continues to warn `LF will be replaced by CRLF` for every file staged. Both new slices, the regenerated record and markdown, and both edited test files are LF on disk with CR 0, and every CR measurement in this plan reads 0. Unchanged standing condition.

## Next Phase Readiness

Ready for plan 20-07 (wave 7), which judges the evaluator registry and family rows and must take `judged_count` from 35 to **65**. It consumes, unchanged: `build_record`, `write_record`, the schema's `$defs`, the markdown renderer, and the 254 still-unjudged rows.

Standing conditions a later wave must respect, carried forward and extended:

- **Run the full `tests/test_demo1a_*.py` set, never the plan's verify list.** This plan is the second consecutive wave whose narrower verification missed a real regression. About nine minutes, backgrounded.
- **A new judgement can disarm an existing control without being wrong.** Any control that picks a row with `next(...)` over the judged set is position-sensitive, and every wave from here changes which row sorts first. Two such controls were repaired here; if a third surfaces, repair the selection, never the judgement.
- **The mutation ledger stays append-only.** `REMOVED 0` still holds and all 27 mutant ids are unchanged. A killer's row selection may be repaired; a mutant may not be removed, renamed or narrowed.
- **The markdown is regenerated by the same command as the record.** Any wave that adds judgements must re-run the CLI or `::test_the_committed_markdown_equals_a_fresh_render` goes red.
- **Apply the `fails` / `serves` line this plan set.** `fails` where the artifact's own rule contradicts its clause; `serves` for an `adapt` row, because the technical state already encodes the scoping. A later wave choosing differently should say so rather than drift.
- **Keep every rationale one line, individual, and at least eighty characters.** `named_group_rationale_problems` now enforces the last two across all five named groups, and it grows stricter in effect as each wave adds rows.
- **`judgement_review_state` stays `AGENT_AUTHORED_NOT_REVIEWED_BY_DEVELOPER`.** All 33 judgements here are agent-authored and await the developer at Phase 21's blocking contracts review. Nothing in this plan records, infers or implies that a review took place, and D8 above is the item that gate must settle.

## Self-Check: PASSED

- Both created files exist on disk; all four modified files are tracked and committed.
- All three commit hashes resolve in `git log`, and `git rev-list --count 986c5de962..HEAD` reports **3** -- the same number recorded in `actuals.commits`, measured from the base written to disk before the first commit.
- The full `demo1a` set reports **281 passed, 0 failed**, read from the runner's own summary line in a file outside this repository; that set includes the mutation ledger whose control this plan had to repair.
- `judged_count` reads **35** and `record_status` `INCOMPLETE_JUDGEMENT` - exactly the pre-registered ladder rung for wave 6.
- 33 rationales, 33 unique, shortest 661 characters, none matching any ruling-claim pattern.
- `git status --porcelain` is **265 lines / 258 untracked**, identical to the session baseline, so nothing of this plan's is uncommitted and no unrelated Wave 2D path was disturbed.
- `git status --porcelain -- generated/demo docs/demo` is **0 lines**.
- `refs/remotes/origin/main` still reads `ee9aa255451591e1e64c611b2ffbcb6e60e43ede`.
- Every command spelled in this document uses the bound interpreter at `./.venv/Scripts/python.exe`, checked before it was written.

---
*Phase: 20-read-only-reconciliation-of-origin-main*
*Completed: 2026-09-16*
