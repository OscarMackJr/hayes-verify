# DEMO-1A reconciliation of origin/main

Rendered from `docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json` by `hayes_verify.demo1a_reconciliation`. Every figure
below is read from that record; nothing here is re-derived and nothing is typed.

Judgement review state: **AGENT_AUTHORED_NOT_REVIEWED_BY_DEVELOPER**. The judgements in this
document are agent-authored and carry no developer review.

## 1. Scope and pinned commits

| field | value |
|---|---|
| origin/main commit | `ee9aa255451591e1e64c611b2ffbcb6e60e43ede` |
| merge base commit | `c10105fd7f86c09882089fe1b98e28a910d6f544` |
| branch measurement commit | `c83f6bbb964e15b1ed2c4342ee23c13bef8158ed` |
| record status | INCOMPLETE_JUDGEMENT |
| charter source | `c83f6bbb96:.planning/v4.0-MILESTONE-START-RULINGS.md` blob `1fa98c73eb` |

## 2. Population and derived counts

Population: **289** paths, one row each (D20-02). Judged: **49**. Unjudged: **240**.

### Change

| change | count |
|---|---|
| ADDED | 282 |
| MODIFIED | 7 |

### Presence class

| presence class | count |
|---|---|
| ABSENT | 219 |
| TRACKED_DIFF | 19 |
| TRACKED_SAME | 3 |
| UNTRACKED_SAME | 38 |
| UNTRACKED_DIFF | 10 |

### Group

| group | count |
|---|---|
| onboarding-module | 11 |
| onboarding-test-or-schema | 22 |
| evaluator-registry-or-family | 30 |
| aa4-live-evaluator | 2 |
| aa4-authority-record | 36 |
| generated-output | 125 |
| script | 29 |
| other | 34 |

### Authority basis

| authority basis | count |
|---|---|
| AUTHORITY_CANDIDATE_RECORD | 14 |
| ORIGIN_MAIN_AUTHORITY_RECORD | 5 |
| BINDING_RECORD | 2 |
| ORIGIN_MAIN_CERTIFICATION | 11 |
| CANDIDATE_OR_DRAFT_REGISTRY | 10 |
| NONE_BY_RULE | 247 |

### Final state

| final state | count |
|---|---|
| reuse | 0 |
| adapt | 30 |
| reference-only | 15 |
| not-relevant | 1 |
| blocked-pending-authority | 3 |

## 3. Read-only proof and its limits

All layers hold: **True**. origin/main-only commits: **83**.

| layer | holds | reason | covers |
|---|---|---|---|
| STRONG | True | - | MERGE_OF_AN_ORIGIN_ONLY_COMMIT; FAST_FORWARD_TO_AN_ORIGIN_ONLY_COMMIT |
| REF | True | - | FETCH_THAT_MOVED_ORIGIN_MAIN |
| MODERATE | True | - | CHECKOUT_OF_AN_ORIGIN_ONLY_COMMIT; CHERRY_PICK_WITH_AN_UNEDITED_SUBJECT; PULL_OR_MERGE_OF_ORIGIN_MAIN_BEYOND_THE_MERGE_BASE |

### Measured facts

| layer | fact | value |
|---|---|---|
| STRONG | merge_base_of_head_and_origin | c10105fd7f86c09882089fe1b98e28a910d6f544 |
| STRONG | origin_only_commits_reachable_from_head | 0 |
| REF | ref_value | ee9aa255451591e1e64c611b2ffbcb6e60e43ede |
| REF | newest_reflog_entry.old | 19e7188c12dd888fa7646d6032abdf4e2bd20620 |
| REF | newest_reflog_entry.new | ee9aa255451591e1e64c611b2ffbcb6e60e43ede |
| REF | newest_reflog_entry.timestamp | 1787850572 -0400 |
| REF | newest_reflog_entry.message | fetch origin main: fast-forward |
| MODERATE | sha_field_hits | 0 |
| MODERATE | message_abbreviation_hits | 0 |
| MODERATE | subject_hits | 0 |
| MODERATE | origin_main_movements_beyond_merge_base | 0 |

### Not provable by any layer above

| case |
|---|
| FETCH_THAT_MOVED_NO_REF |
| OPERATION_PERFORMED_AND_REVERTED_IN_ANOTHER_CLONE |
| REFLOG_EXPIRY_OR_DELETION |
| PUSH_IS_A_REMOTE_SIDE_FACT |
| CHERRY_PICK_WITH_AN_EDITED_SUBJECT_OR_NO_COMMIT |

Each layer of this proof covers a different operation, and no layer covers everything. The merge-base layer covers a merge of an origin/main-only commit and a fast-forward onto one: it asserts that the merge base of HEAD and ee9aa255451591e1e64c611b2ffbcb6e60e43ede is still c10105fd7f86c09882089fe1b98e28a910d6f544, and that none of the 83 origin-only commits is an ancestor of HEAD. The ref layer covers a fetch that moved origin/main: it asserts that refs/remotes/origin/main still resolves to the pinned commit and that the ref's newest reflog entry is still the 2026-08-27 fast-forward fetch that put it there. The reflog layer covers a checkout of an origin-only commit, a cherry-pick whose subject was not edited, and a pull or merge of origin main beyond the merge base; it reads the HEAD reflog as a file and counts entries naming those commits or moving past that boundary. Five things none of these layers can prove, stated plainly so that no reader mistakes this record for more than it is. A fetch that moved no ref leaves no ref value and no reflog entry to compare against. An operation performed and then reverted in another clone is invisible from this one, because every layer here reads this repository only. Reflog expiry or deletion removes the evidence the ref and reflog layers depend on; both report REFLOG_UNAVAILABLE and go red rather than passing when it is gone, but an entry already expired cannot be read back. A push is a fact about the remote, not about any file under this repository's git directory. And a cherry-pick with an edited subject, or one applied without a commit and then committed under a fresh message, matches neither the object-name fields nor the subject comparison, so the reflog layer cannot see it. If a fetch is ever legitimately authorised, the ref pin is superseded by a dated record naming what moved and why it was permitted, never by a silent edit to the pinned value. This statement is agent-authored: it records no developer review, and none has taken place.

## 4. Capability figures side by side

| origin/main onboarding inventory | value |
|---|---|
| supported controls | 46 |
| unsupported controls | 34 |
| baseline registry version | 1.10 |
| authority | NON_AUTHORITATIVE |
| support definition | ONBOARDING_INVENTORY_OWN_DEFINITION |
| registry path | `registry/wave2d_evaluator_registry_v1_10.json` |
| registry status | status: DRAFT; registry_state: CANDIDATE_FROZEN |
| inventory citation | `ee9aa25545:generated/onboarding/new_repository_onboarding_capability_inventory.json` blob `e9bf58f04b` |
| registry citation | `ee9aa25545:registry/wave2d_evaluator_registry_v1_10.json` blob `7dc8bc2493` |

| DEMO-0 | value |
|---|---|
| control population | 80 |
| demo eligible | 0 |
| support definition | DEMO_0_TEN_CONDITION_ELIGIBILITY |
| citation | `c83f6bbb96:generated/demo/demo_0_summary.json` blob `6c4c263200` |

Relationship: **RECORDED_SIDE_BY_SIDE_NEVER_A_CORRECTION**.

The onboarding inventory's supported and unsupported control counts are origin/main's own figures, and they are non-authoritative here: they were measured against an evaluator registry whose own status text reads as a draft in a candidate state on that branch, and this branch has never incorporated any of it. They also count support under a different definition from this branch's ten-condition demo eligibility, which asks a narrower question about what can actually be assessed end to end from retained evidence under held authority. Both sets of figures are recorded side by side, each under the definition that produced it, and neither is read in place of the other. This statement is agent-authored: it records no developer review, and none has taken place.

## 5. DEMO-0 scope limitation

Describes: **THIS_BRANCH_TREE_ONLY**. Acceptance re-opened: **False**.

| spec item | component | status DEMO-0 recorded |
|---|---|---|
| 3 | onboarding/current-policy applicability | folded-into-sibling |
| 9 | AA4 live evaluator | absent |

| spec item | origin/main counterpart | group | citation |
|---|---|---|---|
| 3 | `src/hayes_verify/onboarding_applicability.py` | onboarding-module | `ee9aa25545:src/hayes_verify/onboarding_applicability.py` blob `bd1fdc6662` |
| 9 | `src/hayes_verify/aa4_live_evaluator.py` | aa4-live-evaluator | `ee9aa25545:src/hayes_verify/aa4_live_evaluator.py` blob `42c61638c8` |

DEMO-0's authority record: `c83f6bbb96:generated/demo/demo_0_authority_record.json` blob `10ee4327ec`.

Byte-unchanged check: `tests/test_demo1a_demo0_byte_unchanged.py::test_every_demo0_artifact_is_byte_unchanged_against_v3_0_and_its_literal_blob`.

DEMO-0's accepted reconciliation covered this branch's tree only. Its recorded status for onboarding and current-policy applicability, and its recorded status for the AA4 live evaluator, are therefore statements about this branch, and public origin/main carries a counterpart for each that the rows of this record classify in their own right. That difference in coverage is a scope limitation, not an error in DEMO-0's findings: the two records were measured over different trees, and each is sound about the tree it measured. The acceptance of 2026-09-15 is not re-opened, here or anywhere in this phase. DEMO-0's own committed artifacts are unchanged, as the named byte-unchanged check proves for each of the ten files against both the v3.0 tag and a literal blob id. This statement is agent-authored: it records no developer review, and none has taken place.

## 6. Adoption gate

| field | value |
|---|---|
| manifest | `docs/demo1a/DEMO_1A_ADOPTION_MANIFEST.json` |
| entries | 0 |
| state | EMPTY_ENFORCED |
| problems | 0 |

### Enforcing checks

| check |
|---|
| `tests/test_demo1a_adoption_manifest.py::test_the_adoption_set_is_empty_and_stays_empty` |
| `tests/test_demo1a_adoption_manifest.py::test_a_planted_adoption_with_a_wrong_blob_is_refused` |
| `tests/test_demo1a_adoption_manifest.py::test_a_planted_adoption_with_the_correct_blob_passes` |
| `tests/test_demo1a_adoption_manifest.py::test_an_adoption_of_a_source_not_classified_reusable_is_refused` |
| `tests/test_demo1a_adoption_manifest.py::test_an_unregistered_adoption_header_is_refused` |
| `tests/test_demo1a_adoption_manifest.py::test_a_header_that_disagrees_with_its_entry_is_refused` |
| `tests/test_demo1a_adoption_manifest.py::test_a_code_adoption_without_a_header_is_refused` |
| `tests/test_demo1a_adoption_manifest.py::test_an_unregistered_byte_copy_of_an_origin_blob_is_refused` |
| `tests/test_demo1a_adoption_manifest.py::test_an_adoption_whose_named_test_is_not_defined_is_refused` |
| `tests/test_demo1a_adoption_manifest.py::test_a_source_path_absent_at_the_origin_commit_is_refused` |
| `tests/test_demo1a_adoption_manifest.py::test_two_entries_with_one_destination_are_refused` |
| `tests/test_demo1a_adoption_manifest.py::test_a_destination_outside_the_demo1a_namespace_is_rejected_by_the_schema` |

## 7. Rows by group

### onboarding-module

11 rows.

| path | change | presence | authority basis | technical | final | charter clause | rationale | origin blob |
|---|---|---|---|---|---|---|---|---|
| src/hayes_verify/onboarding_applicability.py | ADDED | ABSENT | NONE_BY_RULE | adapt | blocked-pending-authority | classification-and-applicability | Read at ee9aa25545: the module opens with `from hayes_verify.onboarding_classification import validate_repository_snapshot`, so a copy at a demo1a_ path needs an import rewrite, and D20-04 counts an import rewrite as an edit -- that alone takes reuse off the table. The substance is the strongest fit in this group for the clause: compile_effective_applicability returns APPLICABILITY_UNRESOLVED whenever a classification attribute reads UNKNOWN or a condition's observed_value is None, so an unknown never collapses into NOT_APPLICABLE, and support_state is recorded on every row without ever entering the applicability decision. Beyond the rewrite it needs a current_policy document, which DEMO-1A resolves from an EMS commit this milestone has not yet pinned. | bd1fdc6662 |
| src/hayes_verify/onboarding_bundle.py | ADDED | ABSENT | NONE_BY_RULE | reference-only | reference-only | assessment-package | Read at ee9aa25545: no first-party import and no subprocess, so nothing mechanical bars reuse; what bars it is the manifest's own arithmetic. build_bundle writes missing_artifacts as the literal empty list and sets required_artifact_count equal to artifact_count, then records integrity_state COMPLETE unconditionally, and certification.json is written with status PASS before anything has been checked. The charter requires the assessment package to carry unresolved conditions and known limitations, and a completeness claim derived only from the artifacts the caller happened to hand over can express neither. Supplying the missing required-artifact set is writing the absent logic rather than scoping an input, so the sha256-per-artifact copy loop and the INTEGRITY_TRACEABILITY_EVIDENCE_COMPLETENESS_ONLY scope wording are what carries forward. | 6b7d8b90f8 |
| src/hayes_verify/onboarding_checkout.py | ADDED | ABSENT | NONE_BY_RULE | adapt | adapt | immutable-target-contract | Read at ee9aa25545: the module imports subprocess and shells git through _git for rev-parse, remote, symbolic-ref and status, which is D20-04's own named example of an adapt rather than a reuse. Its substance is the closest thing in this group to binding an assessment to an exact revision: verify_checkout compares the observed head_commit_sha against an expected_commit and returns COMMIT_MISMATCH, normalize_remote reduces ssh, git@ and https remotes to one lowercased host/owner/name triple before comparing it with the controlled identity, and gate_requests refuses execution for every repository-backed request unless verification_state is VERIFIED. Scoping it here means replacing those git subprocess calls with a read-only reader and confining every checkout inspection to fixtures. | f0345398b7 |
| src/hayes_verify/onboarding_classification.py | ADDED | ABSENT | NONE_BY_RULE | adapt | adapt | classification-and-applicability | Read at ee9aa25545: the only third-party import is jsonschema, already a dependency here, and there is no first-party import and no subprocess, so the mechanical facts leave reuse open. The vocabulary closes it: BOOLEAN_ATTRIBUTES, NON_BOOLEAN_ATTRIBUTES and HUMAN_CONFIRMATION_REQUIRED are module-level frozensets naming eight attributes and the five that carry materiality, and classification_snapshot refuses any attribute outside them. DEMO-1A resolves classification against an EMS commit this milestone re-measures and proposes rather than one pinned in code, so that vocabulary has to become an input first. The tri-state discipline itself transfers unchanged: an UNKNOWN attribute must carry a null value, a boolean state and value must agree, and a material UNKNOWN forces classification_completeness to BLOCKED_BY_UNKNOWN. | 8689f3f934 |
| src/hayes_verify/onboarding_execution.py | ADDED | ABSENT | NONE_BY_RULE | adapt | adapt | fail-closed-handling | Read at ee9aa25545: `from hayes_verify.onboarding_plan import validate_frozen_plan` makes an adopted copy at a demo1a_ path an import rewrite, so reuse is unavailable before any judgement about substance is reached. On substance this is the group's strongest fail-closed artifact: _evidence_state separates MISSING, INACCESSIBLE, INSUFFICIENT, STALE, CONFLICTING and RESOLVED, distinguishing evidence carrying the wrong authority_type from evidence that is simply absent, and every non-RESOLVED state routes to a NO_REQUEST_ disposition instead of to an inferred result. compose_requests additionally re-hashes the frozen plan after composition and raises on any mutation. The scoping DEMO-1A needs is the evidence-authority vocabulary, which _expected derives by stripping the _EVIDENCE suffix from onboarding's own five authority names. | 15d62fc9b7 |
| src/hayes_verify/onboarding_identity.py | ADDED | ABSENT | NONE_BY_RULE | adapt | adapt | immutable-target-contract | Read at ee9aa25545: the import closure is re, dataclasses, datetime and typing, with no first-party import and no subprocess, so nothing mechanical bars reuse. The clause does. It binds repository identity to an exact commit SHA, and repository_snapshot takes no commit argument and emits no commit field, while the schema it is validated against is additionalProperties false over nine required fields none of which is a commit -- so the snapshot cannot even carry one without editing both the module and the schema, which is a change rather than a parameterisation. What transfers is the consumption discipline: REPOSITORY_ID_RE admits only EMS-allocated REPO- identifiers, LOCAL_PATH_FIELDS is refused as identity input, and a renamed, transferred or archived repository keeps the identifier it was allocated. | 3504824377 |
| src/hayes_verify/onboarding_orchestrator.py | ADDED | ABSENT | NONE_BY_RULE | adapt | blocked-pending-authority | single-entry-point-json-replay | Read at ee9aa25545: twelve first-party imports and an `import subprocess` make this the only module in the group that both of D20-04's consistency facts reject as reuse. It is nevertheless the single entry point this clause names -- run_synthetic_pilot drives WS1 through WS10 in order and writes every intermediate artifact as indented JSON, under a docstring reading 'Synthetic-only WS1--WS10 orchestration seam'. Three things scope it. Its target, policy and control set are literals: RepositoryIdentity('REPO-9001', ...) and a two-control policy over EMS-CTRL-025 and EMS-CTRL-016. It stamps datetime.now(UTC) into nearly every artifact and into the hashes taken over them, so two runs over the same fixtures are not byte-identical, which is the replay definition this milestone uses. And it imports evaluator_families.test_quality, which is untracked on this branch. | b7ccc229b3 |
| src/hayes_verify/onboarding_plan.py | ADDED | ABSENT | NONE_BY_RULE | adapt | adapt | supported-control-profile | Read at ee9aa25545: hashlib, json and typing only, with no first-party import and no subprocess, so the mechanical facts leave reuse open and the clause is what closes it. _support reads one registry entry's implementation_state and automation_boundary and returns SUPPORTED_AUTOMATED, SUPPORTED_HYBRID, HUMAN_EVIDENCE_REQUIRED or NOT_IMPLEMENTED, and request_generation_eligible follows from that pair alone. DEMO-1A's profile is derived from DEMO-0, whose demo_0_control_support_matrix.json gates demo_eligible on ten conditions and measures zero of eighty; adopting this two-field derivation byte-for-byte would quietly substitute onboarding's own definition of support for DEMO-0's. The freeze mechanics are separable and sound: plan_sha256 covers the body, and validate_frozen_plan returns PLAN_INPUT_CHANGED rather than rewriting a frozen plan. | 99202fee97 |
| src/hayes_verify/onboarding_reassessment.py | ADDED | ABSENT | NONE_BY_RULE | reference-only | reference-only | assessment-package | Read at ee9aa25545: hashlib, json and pathlib only, so nothing mechanical bars reuse, but two of the module's three functions cannot be adopted as written. inventory() reads `sorted(Path(run).rglob('*') if False else [])`, so its comprehension always iterates an empty list and it returns an empty mapping for every run it is given. compare() loads the prior run's metadata and plan and then decides material change by testing current[key] against current.get('prior_' + key), comparing the caller's own dictionary with itself rather than with the prior run it just read. classify_changes is the sound part and is where the reference value sits: a closed seventeen-member change taxonomy, an unrecognised category failing to REASSESSMENT_BLOCKED rather than to no-change, ambiguity mapped to UNRESOLVED, and compliance_result pinned to None. | bcbcc09add |
| src/hayes_verify/onboarding_review.py | ADDED | ABSENT | NONE_BY_RULE | adapt | adapt | acceptance-traceability | Read at ee9aa25545: hashlib, json and typing only, with no first-party import and no subprocess, so reuse turns entirely on whether the bytes serve unchanged. They do not: build_queue writes the literal string 2026-08-16T00:00:00Z as created_at on the queue and on every review item it emits, and source_artifact_reference is the literal 'frozen-lineage', so an adopted copy would date every item it ever produced to one day in August. Parameterising those literals is the scoping this needs. The traceability substance is what makes it worth adapting: each item carries the source artifact's sha256, a reason_code, the authoritative_evidence_source and a required_reviewer_role, and derive_current_state enforces an explicit TRANSITIONS table, refusing an event whose from_state disagrees with the derived state and refusing any transition without actor attribution. | 58a00cfa00 |
| src/hayes_verify/onboarding_summary.py | ADDED | ABSENT | NONE_BY_RULE | reference-only | reference-only | fail-closed-handling | Read at ee9aa25545: hashlib and json only, so nothing mechanical bars reuse; the finding-state chain does. summarize() assigns finding_state through an if/elif ladder whose final else is COMPLIANT, and the machine result is read as machine_results.get(control_id), so a control that is APPLICABLE, SUPPORTED_AUTOMATED, carries no open review item and is not blocked by checkout falls past every guard and is recorded COMPLIANT when no machine result exists for it at all. That is a compliant conclusion with no evaluator output behind it, which this milestone's result rules forbid outright. Reversing a default is not scoping an input, so what carries forward is the design: the seven-value finding vocabulary, the precedence placing NOT_APPLICABLE and UNRESOLVED ahead of any machine result, and counts in place of a score. | cd3b892a44 |

### onboarding-test-or-schema

22 rows.

| path | change | presence | authority basis | technical | final | charter clause | rationale | origin blob |
|---|---|---|---|---|---|---|---|---|
| schemas/assessment_plan.schema.json | ADDED | ABSENT | NONE_BY_RULE | reference-only | reference-only | supported-control-profile | Read at ee9aa25545: fifteen required properties with additionalProperties false, and the two ideas worth keeping from it are structural -- state is a const of FROZEN, so a plan document cannot represent an unfrozen plan at all, and plan_sha256 is pattern-bound to 64 hex. Against this clause the schema stops exactly where the profile begins: controls, execution_targets, evidence_requirements and human_review_requirements are each declared as an array with no items schema, so a plan whose control rows are empty objects, or whose support states are arbitrary strings, validates cleanly. The profile is the thing this clause is about and the thing this schema does not describe. | 265ed5d425 |
| schemas/checkout_verification.schema.json | ADDED | ABSENT | NONE_BY_RULE | reference-only | reference-only | immutable-target-contract | Read at ee9aa25545: eleven required properties and one real constraint, a verification_state enum of eleven values. The enum is the useful artifact, because it enumerates the ways an identity check can fail closed rather than only the way it succeeds -- COMMIT_MISMATCH, REFERENCE_MISMATCH, REMOTE_MISMATCH, REMOTE_AMBIGUOUS, DETACHED_HEAD_NOT_ALLOWED and DIRTY_NOT_ALLOWED among them. It also carries IDENTITY_UNVERIFIABLE, which verify_checkout returns on no path in the module that produces these documents, so the vocabulary and its producer already disagree by one member. Everything else, expected and observed included, is a required name with no declared shape. | b11e5c399e |
| schemas/classification_snapshot.schema.json | ADDED | ABSENT | NONE_BY_RULE | reference-only | reference-only | classification-and-applicability | Read at ee9aa25545: additionalProperties false over nine required properties, with patterns on the CLS- identifier and on both sha256 fields and a two-value enum on human_confirmation_state. The envelope is well constrained and the payload is not: attributes and classification_completeness are each declared as a bare object type, so the tri-state rule the classification layer exists to protect -- KNOWN_TRUE, KNOWN_FALSE or UNKNOWN, with UNKNOWN carrying a null value -- sits entirely outside what this schema can reject, and a snapshot whose attributes object is empty validates against it. Its value is the envelope pattern rather than the constraint, which is what reference-only names. | a99d414bd4 |
| schemas/effective_applicability_snapshot.schema.json | ADDED | ABSENT | NONE_BY_RULE | adapt | adapt | classification-and-applicability | Read at ee9aa25545: alone among the nine this one constrains the payload rather than the envelope. Its controls items require a control_id matching the EMS-CTRL pattern, an applicability_state enum of exactly APPLICABLE, NOT_APPLICABLE and APPLICABILITY_UNRESOLVED, and a per-row decision_reason, condition_evidence_refs and unresolved_reasons -- so a row cannot be applicable without a stated reason and there is no fourth state for an unresolved case to leak into. Two things scope it for DEMO-1A rather than leaving it usable as written: the root is additionalProperties false, and two of its declared properties, hayes_registry and historical_freeze_reference, are onboarding's own bindings rather than anything this milestone resolves. | 3b9fcc30bc |
| schemas/evidence_resolution.schema.json | ADDED | ABSENT | NONE_BY_RULE | adapt | adapt | fail-closed-handling | Read at ee9aa25545: the smallest of the nine and the closest to directly usable. Its resolution_state enum is the fail-closed vocabulary written down -- RESOLVED, MISSING, STALE, CONFLICTING, INACCESSIBLE, INSUFFICIENT, NOT_REQUIRED and HUMAN_EVIDENCE_REQUIRED -- and all nine of its fields, including supplied_evidence, conflict_evaluation and references, are required, so a resolution cannot omit what it was decided from. The scoping it needs is closure: unlike every other schema in this group it declares no additionalProperties at all, so any extra key passes, and a result regime that forbids an unevidenced conclusion needs the shape closed before it can lean on the enum. | f4f74ddef6 |
| schemas/execution_readiness_manifest.schema.json | ADDED | ABSENT | NONE_BY_RULE | reference-only | reference-only | deterministic-collectors-and-evaluators | Read at ee9aa25545: a type declaration, a required list of eleven names, and nothing else -- the document carries no properties key at all and no additionalProperties. It therefore constrains presence and only presence: a readiness manifest whose execution_ready_request_count is the string 'all', whose blocked_by_checkout_count is null and whose request_level_readiness is an empty object validates against it. This is the schema standing at the gate between composition and execution, which is precisely where this clause needs a document to be falsifiable, and it is the weakest of the nine. The required-name list is a checklist worth reading and is not a contract. | 9f6feb8a8b |
| schemas/onboarding_orchestration_manifest.schema.json | ADDED | ABSENT | NONE_BY_RULE | adapt | adapt | single-entry-point-json-replay | Read at ee9aa25545: the most constraining schema in the group and the only one carrying a nested additionalProperties false block. hand_supplied_machine_result_count is a const of 0 and actual_evaluator_invocation_count carries a minimum of 1, which together make a manifest unrepresentable unless a real evaluator ran and no result was supplied by hand -- the strongest statement anywhere in this group that a conclusion must come from execution. authority_provenance is closed over four required fields with a two-value source_class enum. Two edits scope it for DEMO-1A: execution_mode is a const of SYNTHETIC_PILOT, and the root is additionalProperties true. | 9c4c4d1daa |
| schemas/repository_snapshot.schema.json | ADDED | ABSENT | NONE_BY_RULE | reference-only | reference-only | immutable-target-contract | Read at ee9aa25545: the most fully specified of the nine, and the one this clause cannot use. It is additionalProperties false over nine required properties -- repository_id bound to a REPO- pattern, host, owner, name and url each minLength 1, a seven-value lifecycle_state enum, captured_at as date-time and a 64-hex authority_sha256 -- and there is no commit property among them, required or optional. Because the root is closed, a snapshot carrying the exact commit SHA this clause binds identity to is not merely unconstrained by this schema, it is rejected by it. Editing the property set is editing the artifact, so what carries forward is the closure discipline and the pattern-bound identifier rather than the document. | 796fd0dd76 |
| schemas/request_composition_manifest.schema.json | ADDED | ABSENT | NONE_BY_RULE | reference-only | reference-only | acceptance-traceability | Read at ee9aa25545: fifteen required property names and property schemas for only three of them, so the fields carrying the actual traceability -- ems_authority_hashes, evidence_set_sha256, control_coverage and unresolved_evidence_references -- are required to be present and are otherwise unconstrained in type or shape. The one substantive constraint is plan_hash_unchanged declared as a const of true, which is a deliberate choice worth recording: the manifest cannot represent a composition run against a changed plan, because the producing code raises rather than writing one. That const is the transferable idea; the remainder is a field list rather than a contract. | d068eca93a |
| tests/fixtures/onboarding_authority/test_quality_control_requirements.json | ADDED | ABSENT | NONE_BY_RULE | reference-only | reference-only | acceptance-traceability | Read at ee9aa25545: four keys and nothing else. Its requirements array is empty, so the file asserts no control requirement whatever, and its entire function is to be recognised: AuthoritySource.load_test_quality reads authority_source_type TEST_FIXTURE and refuses to load the file under source_class PUBLISHED_EMS, while a file lacking that marker is refused under TEST_FIXTURE_NON_PRODUCTION. The labelling convention is the part with value -- a fixture that names itself non-authoritative in its own body so no loader can mistake it for EMS authority -- and it transfers as wording rather than as content. J5 does not fire on it: the artifact encodes the absence of authority rather than a dependency on any. | 556bd69582 |
| tests/fixtures/onboarding_authority/test_quality_publication_certification.json | ADDED | ABSENT | NONE_BY_RULE | reference-only | reference-only | acceptance-traceability | Read at ee9aa25545: the companion half of the same two-file fixture, and the half that carries a publication claim -- publication_state reads TEST_FIXTURE_NOT_CONTROLLED_EMS, an artifact stating in its own body that it sits outside controlled EMS. It certifies nothing: there is no certified subject, no hash and no issuer, and the orchestrator consumes it only to sha256 its bytes into authority_provenance. What transfers is that a certification artifact declares its own publication state in a vocabulary a loader can act on, which is the published-versus-candidate distinction this branch already enforces; the bytes themselves assert nothing an adopted DEMO-1A fixture could lean on. | bfd6aa802b |
| tests/test_onboarding_applicability.py | ADDED | ABSENT | NONE_BY_RULE | adapt | adapt | classification-and-applicability | Read at ee9aa25545: three first-party imports -- onboarding_applicability, onboarding_classification and onboarding_identity -- so an adopted copy at a demo1a_ path needs an import rewrite and reuse is unavailable (D20-11); the module it exercises is itself an adapt, which caps this file at adapt too. Its value is in the negative cases: test_unknown_boolean_never_coerces_to_not_applicable is parametrised over all four boolean attributes and requires APPLICABILITY_UNRESOLVED, test_non_repository_scope_without_authority_is_unresolved covers SERVICE and ORGANIZATION, test_unsupported_control_can_still_be_applicable keeps support state out of the applicability decision, and the final assertion is that no compliance_result key appears in the output at all. | 583cc1663f |
| tests/test_onboarding_bundle.py | ADDED | ABSENT | NONE_BY_RULE | reference-only | reference-only | assessment-package | Read at ee9aa25545: one first-party import of onboarding_bundle rules reuse out mechanically, but the deeper fact is that this file's single test cannot fail on what it appears to check. test_bundle_hashes_sources_and_never_attests_compliance asserts manifest integrity_state equals COMPLETE and certification compliance_attestation is False; build_bundle writes both of those as unconditional literals, so the assertion holds for every input and would go on holding if completeness were computed wrongly. Ten lines covering one happy path, with no case for a missing required artifact and none for the local-execution-data refusal in finalize_existing_bundle. The assertion shape transfers; the assurance does not. | d43ef3331e |
| tests/test_onboarding_checkout.py | ADDED | ABSENT | NONE_BY_RULE | adapt | adapt | immutable-target-contract | Read at ee9aa25545: the only file in this group that trips both of D20-04's consistency facts -- it imports onboarding_checkout and onboarding_execution first-party and imports subprocess directly to build throwaway git repositories under tmp_path. Its coverage is the broadest in the group for binding an assessment to a named revision: REMOTE_MISMATCH, REMOTE_MISSING, REMOTE_AMBIGUOUS, REFERENCE_MISMATCH, DIRTY_NOT_ALLOWED, PATH_MISSING and NOT_GIT_REPOSITORY each get a case, and test_schemas_and_request_manifest_remains_unchanged re-serialises the composition manifest before and after verification to prove the check mutated nothing. Adapting it means repointing the fixture builder at whatever reader the adopted module uses. | 5524c0f64d |
| tests/test_onboarding_classification.py | ADDED | ABSENT | NONE_BY_RULE | adapt | adapt | classification-and-applicability | Read at ee9aa25545: it imports onboarding_classification and onboarding_identity first-party, so reuse is unavailable before substance is reached. The substance is the tri-state discipline stated as executable cases rather than as prose: test_unknown_retained_not_false is parametrised over the four boolean attributes, test_missing_boolean_does_not_default_false requires an attribute absent from the input to arrive as UNKNOWN rather than as False, and test_invalid_boolean_coercion_rejected feeds the string 'false' where a boolean belongs and requires a refusal. Those three are exactly the mistakes a classification layer must be unable to make, and they carry over to any adopted compiler whose attribute vocabulary has been parameterised. | 1e3ab0f64c |
| tests/test_onboarding_execution.py | ADDED | ABSENT | NONE_BY_RULE | adapt | adapt | fail-closed-handling | Read at ee9aa25545: it imports hayes_verify.contracts and onboarding_execution first-party, and it also imports the fixture builders current and plan from test_onboarding_plan, so adopting it means adopting that file with it. Its value for this clause is one test that walks MISSING, STALE, CONFLICTING and INACCESSIBLE in a single body and requires each to be recorded as its own resolution_state rather than resolved into a result, together with test_repository_evidence_cannot_satisfy_service_or_organization, which proves evidence of the wrong authority_type resolves INSUFFICIENT instead of being accepted. The scoping cost is that cross-file fixture dependency and a ContractBundle constructed from the repository root. | 636f11165f |
| tests/test_onboarding_identity.py | ADDED | ABSENT | NONE_BY_RULE | adapt | adapt | immutable-target-contract | Read at ee9aa25545: it imports onboarding_identity first-party, which takes reuse off the table, and it additionally binds its AUTH constant to an absolute filesystem literal pointing into a sibling EMS checkout on the machine that authored it -- a value that has to be repointed before the file runs anywhere else, and that an adopted copy should carry as a parameter rather than as a constant. The cases themselves are the right ones for this clause: a malformed identifier and a duplicate identifier are each refused, five lifecycle states each keep the allocated identifier, a renamed repository keeps it too, a local path is refused as identity input and is absent from the snapshot, and an empty identifier must fail rather than be generated. | c68672c9d7 |
| tests/test_onboarding_orchestrator.py | ADDED | ABSENT | NONE_BY_RULE | adapt | blocked-pending-authority | single-entry-point-json-replay | Read at ee9aa25545: six first-party imports take reuse off the table, and three of its tests drive run_synthetic_pilot end to end, which needs the repository root's registry and contracts plus a pre-existing prior run under generated/onboarding/runs to compare inventories against. Two things here are worth adapting. test_no_hard_coded_windows_authority_path reads the module's own source text and requires that no absolute path into the authoring machine's EMS checkout appears in it, which is a governance check on the code rather than on its output. And four AuthoritySource cases refuse a fixture labelled as published EMS, refuse an unlabelled fixture, refuse an unknown source class and refuse malformed JSON. | 437616794b |
| tests/test_onboarding_plan.py | ADDED | ABSENT | NONE_BY_RULE | adapt | adapt | supported-control-profile | Read at ee9aa25545: it imports onboarding_plan, onboarding_applicability, onboarding_classification and onboarding_identity first-party, so reuse is unavailable, and it is also the fixture source four other files in this group import -- test_onboarding_execution, test_onboarding_checkout, test_onboarding_review and test_onboarding_summary each read current and plan from it -- which makes it the one file here whose adoption the others presuppose. On this clause it pins the support mapping directly: SUPPORTED_AUTOMATED, SUPPORTED_HYBRID and NOT_IMPLEMENTED are each asserted against a registry entry, and an unsupported control is required to stay APPLICABLE. Its registry is a literal dict declaring registry_version 1.10, so no external registry file is read. | 6faeee60d2 |
| tests/test_onboarding_reassessment.py | ADDED | ABSENT | NONE_BY_RULE | adapt | adapt | assessment-package | Read at ee9aa25545: one first-party import of onboarding_reassessment takes reuse off the table. Unlike the module it exercises, this file is adoptable after that rewrite, because it touches only classify_changes -- the part of that module that works: seven change categories are parametrised to REASSESSMENT_REQUIRED, an empty change list and a LOCAL_EXECUTION_CONFIGURATION change both resolve NO_REASSESSMENT_REQUIRED, and an ambiguous change resolves REASSESSMENT_BLOCKED rather than to no-change. The limitation an adopter has to know is what it leaves alone: inventory() and compare(), the two functions whose defects make that module a design reference, have no case in this file at all. | bb52a6b64a |
| tests/test_onboarding_review.py | ADDED | ABSENT | NONE_BY_RULE | adapt | adapt | acceptance-traceability | Read at ee9aa25545: it imports onboarding_review and onboarding_execution first-party and draws its fixtures from test_onboarding_plan, so reuse is unavailable. Two test functions is thin coverage of a five-state lifecycle, but what they establish is worth keeping: build_queue is called twice on identical inputs and the resulting review_item_ids must match, which is the determinism an append-only review record depends on, and an event applied out of order raises instead of being absorbed. What an adopter must add is named by the module and not by this file -- EXCEPTION_APPROVED without an exception_reference and SUPERSEDED without a supersedes_event_id are both refusals in derive_current_state with no case here. | 79fda30d55 |
| tests/test_onboarding_summary.py | ADDED | ABSENT | NONE_BY_RULE | reference-only | reference-only | fail-closed-handling | Read at ee9aa25545: one first-party import of onboarding_summary takes reuse off the table, and what takes adapt off it is that this file's own fixture reaches the module's fail-open branch and then asserts past it. inputs() marks every control EXECUTION_READY, and test_not_implemented_and_unresolved_remain_partial calls summarize with an empty review-state mapping and an empty machine-results mapping, so EMS-CTRL-025 -- APPLICABLE and SUPPORTED_AUTOMATED -- is recorded COMPLIANT with no evaluator output behind it, while the assertion looks only at the aggregate assessment_completeness being PARTIAL. A test whose own fixture produces a compliant conclusion from no evidence and does not notice is a statement of intent, not a control. | ddd34af27f |

### evaluator-registry-or-family

30 rows.

| path | change | presence | authority basis | technical | final | charter clause | rationale | origin blob |
|---|---|---|---|---|---|---|---|---|
| registry/dependency_supply_chain_rules.json | ADDED | UNTRACKED_DIFF | NONE_BY_RULE | unjudged | unjudged | - | - | 8b7e859e88 |
| registry/documentation_governance_rules.json | ADDED | UNTRACKED_SAME | NONE_BY_RULE | unjudged | unjudged | - | - | 440e66ab47 |
| registry/release_integrity_rules.json | ADDED | UNTRACKED_SAME | NONE_BY_RULE | unjudged | unjudged | - | - | 2afa722df7 |
| registry/test_quality_rules.json | ADDED | UNTRACKED_DIFF | NONE_BY_RULE | unjudged | unjudged | - | - | 598e7c4392 |
| registry/wave2d_evaluator_registry_v1_10.json | ADDED | ABSENT | CANDIDATE_OR_DRAFT_REGISTRY | unjudged | unjudged | - | - | 7dc8bc2493 |
| registry/wave2d_evaluator_registry_v1_10_publication_allowlist.txt | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 8118660dc6 |
| registry/wave2d_evaluator_registry_v1_10_publication_spec.json | ADDED | ABSENT | CANDIDATE_OR_DRAFT_REGISTRY | unjudged | unjudged | - | - | 779479840d |
| registry/wave2d_evaluator_registry_v1_11.json | ADDED | ABSENT | CANDIDATE_OR_DRAFT_REGISTRY | unjudged | unjudged | - | - | 47be84fea2 |
| registry/wave2d_evaluator_registry_v1_5.json | ADDED | TRACKED_SAME | CANDIDATE_OR_DRAFT_REGISTRY | unjudged | unjudged | - | - | 426a7bbcb6 |
| registry/wave2d_evaluator_registry_v1_6.json | ADDED | UNTRACKED_SAME | CANDIDATE_OR_DRAFT_REGISTRY | unjudged | unjudged | - | - | 0ade0140c5 |
| registry/wave2d_evaluator_registry_v1_7.json | ADDED | UNTRACKED_SAME | CANDIDATE_OR_DRAFT_REGISTRY | unjudged | unjudged | - | - | 5c01d6d7ca |
| registry/wave2d_evaluator_registry_v1_8.json | ADDED | UNTRACKED_SAME | CANDIDATE_OR_DRAFT_REGISTRY | unjudged | unjudged | - | - | 77191d61a9 |
| registry/wave2d_evaluator_registry_v1_8_publication_allowlist.txt | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | efa5a39560 |
| registry/wave2d_evaluator_registry_v1_8_publication_spec.json | ADDED | ABSENT | CANDIDATE_OR_DRAFT_REGISTRY | unjudged | unjudged | - | - | d08b7ba3ff |
| registry/wave2d_evaluator_registry_v1_9.json | ADDED | ABSENT | CANDIDATE_OR_DRAFT_REGISTRY | unjudged | unjudged | - | - | bd74b9feec |
| registry/wave2d_evaluator_registry_v1_9_publication_spec.json | ADDED | ABSENT | CANDIDATE_OR_DRAFT_REGISTRY | unjudged | unjudged | - | - | 05ac23002c |
| src/hayes_verify/evaluator_families/__init__.py | ADDED | UNTRACKED_SAME | NONE_BY_RULE | not-relevant | not-relevant | deterministic-collectors-and-evaluators | Read at ee9aa25545: the blob is zero bytes. It carries no function, no constant, no docstring and no design, so there is nothing in it that could execute deterministically over a supported-control profile and nothing a reader could take as a pattern either. Under J4 it therefore fails the clause its package name points at in the weaker sense the rule allows -- it cannot serve DEMO-1A as it stands -- rather than in 20-06's stronger sense of an artifact whose own rule contradicts the clause, and that widening is stated in the SUMMARY rather than left to drift. D20-04's strict test would be met trivially at a new path, since an empty file needs no edit, but RECON-03 would then demand a manifest entry, a provenance record and a test for nothing: a DEMO-1A package marker is created, not adopted. | e69de29bb2 |
| src/hayes_verify/evaluator_families/dependency_supply_chain.py | ADDED | UNTRACKED_DIFF | NONE_BY_RULE | adapt | adapt | deterministic-collectors-and-evaluators | Read at ee9aa25545, never the differing twin at this path: the generic half is sound fixture-only repository inspection -- `MANIFEST_PATTERNS`, `LOCKFILE_PATTERNS` and `INTEGRITY_PATTERNS` matched by glob, plus `_workflow_regex` over the workflows directory -- with no network access and no subprocess call, so reuse is mechanically open here. What closes it is that the module defines `evaluate_rule` twice: it binds `_base_evaluate_rule` to the first definition and then rebinds the public name to a second one that short-circuits on the literal control id `EMS-CTRL-023`, leaving the generic dispatcher reachable only through a private alias. `_v110_outcome` then bakes EMS numerals into code -- a 24-hour freshness window for open Critical and High findings, seven days otherwise, and a ninety-day ceiling on an exception's life -- and `run` rewrites a `PASS` to `WARNING` whenever `target_id` begins `REPO-`, setting `repository_projection_only`. Each of those is scoping work, which is adapt. | 1a34c170d0 |
| src/hayes_verify/evaluator_families/documentation_governance.py | ADDED | UNTRACKED_SAME | NONE_BY_RULE | reference-only | reference-only | fail-closed-handling | Read at ee9aa25545: `evaluate_rule` never inspects the repository it is handed. It reads the control's entry from the rules file, copies that rule's assertions and evidence authority into an observation, and returns the literal INSUFFICIENT evidence state and WARNING result state for every control and every target; the repository path reaches the output only as the string inside `source`. Declining to conclude where the evidence is organizational rather than inferring a result is exactly what fail-closed handling of insufficient evidence means, and that shape is worth carrying. But an adopted copy would be a constant function: there is no execution to scope or parameterise, only wording, which is what reference-only names. `run` additionally hardcodes the rules path beneath the bundle root, so even the constant cannot move without an edit. | ed949313cc |
| src/hayes_verify/evaluator_families/release_integrity.py | ADDED | UNTRACKED_SAME | NONE_BY_RULE | adapt | adapt | deterministic-collectors-and-evaluators | Read at ee9aa25545: three of its rules do real deterministic fixture work -- `_manifest_assertions` checks the seven names in `MANIFEST_FIELDS`, `_version_assertions` applies a full `SEMVER` pattern plus a consistent-tag-prefix check, and `_checksum_assertions` compares a manifest's `artifact_inventory` against a `SHA256SUMS` file -- while every rule with no evidence returns a `_warning` rather than a pass. Two facts make it adapt rather than reuse. `_release_manifests` globs a single fixed layout beneath a `release` directory, so a target organising releases any other way is silently treated as having none. And `_checksum_assertions` derives `invalid` by comparing the count of regex-matched entries against the line count of a second read of the same checksum file, so one blank or comment line makes a release FAIL outright instead of routing for review. Both are scoping corrections an adoption must make. | 05d133cf5f |
| src/hayes_verify/evaluator_families/test_quality.py | ADDED | UNTRACKED_DIFF | NONE_BY_RULE | adapt | adapt | deterministic-collectors-and-evaluators | Read at ee9aa25545, never the differing twin at this path: six check types are honest fixture inspection through `_glob_matches` and the module is pure, so reuse is mechanically open. Three facts close it. `_v19_evidence` reads a `ci-evidence.json` from inside the repository under assessment, so the `v19_regression` and `v19_contract_api` arms of `_v19_check` draw their conclusion from a file the target writes about itself. `ZERO_TRUST_TEST_PATTERNS` decides zero-trust coverage from filenames alone, so a file merely named for authorization satisfies it without containing an assertion. And `_v19_check` returns a string state where the glob checks return a `bool`, a mixed contract `evaluate_rule` reconciles with an `isinstance` test inside its assertion builder. All three are scoping an adoption must settle, not a redesign, so the state is adapt. | e8da0bb09d |
| src/hayes_verify/evaluator_registry.py | ADDED | UNTRACKED_SAME | NONE_BY_RULE | adapt | adapt | deterministic-collectors-and-evaluators | Read at ee9aa25545: the module is pure -- importlib, json, dataclasses, pathlib and typing only, no first-party import and no subprocess call -- so nothing mechanical bars reuse and D20-11's new-path rule costs it no edit. What closes reuse is the document shape. `_build_bindings` iterates the document's families mapping and reads each family's implementation module and controls, but none of the seven origin evaluator registries carries a families key at all: v1_5 through v1_11 key their controls at the top level beside a separate family_counts block, so this loader cannot read one registry it ships beside, and repointing that traversal is a code edit. `load_callable` then imports a first-party module whose name came from the data, which is a second thing an adoption must bound. The two-arm refusal in `require_supported`, unregistered against not-implemented, is the part DEMO-1A wants. J5 does not fire: the module names no registry and cannot load a candidate one, so its use needs no authority this branch lacks. | 421fb3cf1e |
| tests/test_dependency_supply_chain_family.py | ADDED | UNTRACKED_SAME | NONE_BY_RULE | adapt | adapt | deterministic-collectors-and-evaluators | Read at ee9aa25545: a first-party import of the family module rules out reuse under D20-11, because an adopted copy at a demo1a_ path must rewrite it. Four cases over a synthetic EMS-CTRL-999 rule cover a positive and a negative for the manifest-and-lockfile pair, a workflow regex matching a dependency scanner, and an integrity marker; all four run against a tmp_path repository with no network, so their shape carries over to DEMO-1A fixtures unchanged. The gap an adoption must close is what they leave untouched: every case is written with pass_policy ALL and none exercises the ANY branch the module implements, and no case reaches the EMS-CTRL-023 arm at all. This file therefore proves the generic dispatcher and says nothing about the organizational path the same module's second evaluate_rule definition takes. | fa6ecf01f9 |
| tests/test_dependency_supply_chain_v110.py | ADDED | ABSENT | NONE_BY_RULE | adapt | adapt | acceptance-traceability | Read at ee9aa25545: this path is absent from this branch entirely, and a first-party import of the family module rules out reuse. Eleven cases drive EMS-CTRL-023 through the organizational-evidence contract, and the fail-closed half is genuinely covered rather than asserted: one case expects WARNING both for absent evidence and for repository-only evidence, another moves the reference timestamp past the freshness window and expects WARNING, and a third asserts that a REPO- target yields WARNING with repository_projection_only true even when the authoritative evidence would otherwise pass. That last case is the strongest statement anywhere in this group that a repository cannot certify itself, which is why the clause is traceability rather than evaluator execution. J5 does not fire: every input is a literal fixture dict from the file's own authority helper, so running these needs no authority this branch lacks -- the dependency lives in the rules file they read, judged separately. | e0324d9411 |
| tests/test_documentation_governance_family.py | ADDED | UNTRACKED_SAME | NONE_BY_RULE | reference-only | reference-only | fail-closed-handling | Read at ee9aa25545: 612 bytes, a single test, and a first-party import of the family module, so reuse is unavailable mechanically before any judgement of substance. The deeper limit is that the one test asserts the result state equals WARNING and the evidence state equals INSUFFICIENT, and both are unconditional literals in the module it exercises -- the assertion holds for any repository, any rule body and any control id the fixture supplies, so there is no input for which this test could fail. That is the same shape 20-06 recorded for the onboarding bundle test: a statement of intent rather than a control. What survives adoption is the boundary it names in words, that organizational documentation-governance evidence cannot be established by repository inspection, which is reference-only and not adapt. | 219450a65a |
| tests/test_evaluator_registry.py | ADDED | UNTRACKED_SAME | NONE_BY_RULE | adapt | adapt | deterministic-collectors-and-evaluators | Read at ee9aa25545: the file imports EvaluatorRegistry from the first-party registry module, so an adopted copy at a demo1a_ path needs an import rewrite and D20-04 counts that as an edit. Its substance is that two of its three cases are refusals: one requires a ValueError matching not-implemented for a registered but unsupported control, the other requires one matching unregistered for a control absent from the document. That fail-closed pair written as tests is what DEMO-1A wants. What bounds it is the fixture: make_registry writes the families document shape no origin registry carries, and names its family implementation as an evaluator_families.repository_filesystem module that does not exist in origin's tree, whose evaluator_families directory holds exactly five files. So the test proves the loader against a document no shipped registry produces and a module no shipped package provides. | 02cdd6afa4 |
| tests/test_release_integrity_family.py | ADDED | UNTRACKED_SAME | NONE_BY_RULE | adapt | adapt | deterministic-collectors-and-evaluators | Read at ee9aa25545: a first-party import of the family module rules out reuse. Unlike the other family tests in this group it exercises failure rather than only success -- one case deletes the approval record from a complete manifest and requires FAIL, one writes a checksum file naming an artifact the inventory does not list and requires FAIL, and one supplies a non-semver version string and requires FAIL -- while two further cases pin the review routes, including an empty tree yielding WARNING with INSUFFICIENT evidence rather than a pass. That negative coverage is the most valuable thing in this group's tests. What an adoption must scope is the manifest helper, which writes exactly one release directory, so only the single-release case is ever proven and the module's own consistent-tag-prefix disagreement, which needs two releases to arise, has no case at all. | e86d04c61f |
| tests/test_test_quality_ctrl026_ctrl032_ctrl060.py | ADDED | UNTRACKED_SAME | NONE_BY_RULE | adapt | adapt | deterministic-collectors-and-evaluators | Read at ee9aa25545: a first-party import of the family module rules out reuse. This is the one file in the group written as matched pairs -- six cases over three check types, each a positive and an empty-repository negative -- and that pairing is the shape DEMO-1A should copy, because it proves each check can return both answers. The substantive limit is what satisfies the positives. The zero-trust case creates a file named for authorization whose entire body is a single always-true assertion, and the isolation case writes a three-line compose file; on both the module records coverage from the filename and the file's existence, never from anything inside it. An adoption keeps the pairing and has to replace the evidence, which is scoping rather than redesign. | 3007c5484c |
| tests/test_test_quality_family.py | ADDED | UNTRACKED_SAME | NONE_BY_RULE | adapt | adapt | deterministic-collectors-and-evaluators | Read at ee9aa25545: a first-party import of the family module rules out reuse. What these four cases actually pin is the glob vocabulary rather than any logic -- an openapi document must be caught by the contract markers, a file beneath a performance directory by the performance markers, a test module beneath tests by the test-file patterns, and a workflow step invoking a runner by the workflow regex. That is worth carrying, because DEMO-1A has to write its own marker vocabulary down somewhere and a test is the right place for it. What the file does not do is exercise one FAIL: all four cases assert the result state equals PASS, so the negative half of every check type is unproven here, and an adoption must add it before the vocabulary can be trusted to exclude anything. | 5b90dd0ba3 |
| tests/test_test_quality_v19.py | ADDED | ABSENT | NONE_BY_RULE | adapt | adapt | acceptance-traceability | Read at ee9aa25545: this path is absent from this branch entirely, and a first-party import of the family module rules out reuse. Ten cases cover the four v1.9 check types, and two of them state exactly the discipline DEMO-1A needs: one writes a test report into the repository and still requires WARNING, proving artifact presence does not establish retention, and another supplies repository-side performance evidence and still requires WARNING. Set against that, the regression case reaches PASS from a CI evidence file the assessed repository supplies about itself, and the contract case does the same. So the file establishes the authoritative-evidence rule for the two check types whose authority is external and waives it for the two whose evidence is repository-side; scoping that asymmetry is the adoption work. J5 does not fire: every authority input is a literal dict built by the file's own helpers. | fb684e3905 |

### aa4-live-evaluator

2 rows.

| path | change | presence | authority basis | technical | final | charter clause | rationale | origin blob |
|---|---|---|---|---|---|---|---|---|
| src/hayes_verify/aa4_live_evaluator.py | ADDED | ABSENT | NONE_BY_RULE | adapt | adapt | deterministic-collectors-and-evaluators | Read at ee9aa25545: the module is pure (its only imports are __future__, json and typing, and it calls no subprocess), so no import rewrite is needed and D20-11's new-path rule costs it nothing. What rules out reuse is the body: evaluate() hardwires a thirteen-branch chain over specific EMS-CTRL ids, returns EXECUTION_BLOCKED / CONTROL_OUTSIDE_AUTHORIZED_SCOPE for every other id, and pins the literal environment id 20656884777 inside the EMS-CTRL-039 arm. DEMO-1A needs deterministic evaluation over a supported-control profile derived from DEMO-0 for a target named only at the review gate, so the control set and that target-specific literal must be parameterised before the code serves the charter. That is scoping work, which is exactly D20-04's adapt. | 42c61638c8 |
| tests/test_aa4_live_evaluator.py | ADDED | ABSENT | NONE_BY_RULE | adapt | adapt | deterministic-collectors-and-evaluators | Read at ee9aa25545: the file imports hayes_verify.aa4_live_evaluator directly, so a copy at a demo1a_ path needs an import rewrite, and D20-04 counts an import rewrite as an edit -- which rules out reuse on its own. Its substance carries over: a thirteen-case parametrised table of complete positive projections asserting PASS, plus a missing-payload case asserting UNRESOLVED rather than an inferred FAIL. Once the import and the parametrised id set are repointed at whatever evaluator the adapted module exposes, the fixture-only shape is usable, which is adapt. | a4814dc186 |

### aa4-authority-record

36 rows.

| path | change | presence | authority basis | technical | final | charter clause | rationale | origin blob |
|---|---|---|---|---|---|---|---|---|
| certifications/aa4/aa4_d2_release_approver_authority_publication_certification.json | ADDED | ABSENT | ORIGIN_MAIN_CERTIFICATION | unjudged | unjudged | - | - | 3440833683 |
| certifications/aa4/aa4_d4_target_ctrl039_binding_certification.json | ADDED | ABSENT | ORIGIN_MAIN_CERTIFICATION | unjudged | unjudged | - | - | 044d22a41c |
| certifications/aa4/aa4_d5_d8_post_recovery_readiness_reconciliation.json | ADDED | ABSENT | ORIGIN_MAIN_CERTIFICATION | unjudged | unjudged | - | - | b568369fe1 |
| certifications/aa4/aa4_d5_final_execution_readiness_reconciliation.json | ADDED | ABSENT | ORIGIN_MAIN_CERTIFICATION | unjudged | unjudged | - | - | 5571d29962 |
| certifications/aa4/aa4_d5_post_client_binding_readiness_reconciliation.json | ADDED | ABSENT | ORIGIN_MAIN_CERTIFICATION | unjudged | unjudged | - | - | 9376d16247 |
| certifications/aa4/aa4_d5_post_implementation_readiness_reconciliation.json | ADDED | ABSENT | ORIGIN_MAIN_CERTIFICATION | unjudged | unjudged | - | - | f76e93d766 |
| certifications/aa4/aa4_d5_real_evidence_acquisition_contract_publication_certification.json | ADDED | ABSENT | ORIGIN_MAIN_CERTIFICATION | unjudged | unjudged | - | - | 0e326823b2 |
| certifications/aa4/aa4_d5_real_evidence_readiness_reconciliation.json | ADDED | ABSENT | ORIGIN_MAIN_CERTIFICATION | unjudged | unjudged | - | - | 888cbaaef2 |
| certifications/aa4/aa4_d5_runtime_binding_and_governed_result_publication_certification.json | ADDED | ABSENT | ORIGIN_MAIN_CERTIFICATION | unjudged | unjudged | - | - | e962d4dace |
| certifications/aa4/aa4_d8_pre_execution_capability_gap_reconciliation.json | ADDED | ABSENT | ORIGIN_MAIN_CERTIFICATION | unjudged | unjudged | - | - | 4539d766be |
| certifications/aa4/aa4_d8_run_002_pre_execution_capability_reconciliation.json | ADDED | ABSENT | ORIGIN_MAIN_CERTIFICATION | unjudged | unjudged | - | - | 3825ef5dab |
| contracts/authorities/aa4/aa4_d7_one_run_execution_authorization_issued.json | ADDED | ABSENT | ORIGIN_MAIN_AUTHORITY_RECORD | unjudged | unjudged | - | - | ec0563ad13 |
| contracts/authorities/aa4/aa4_d7_one_run_execution_authorization_issued_002.json | ADDED | ABSENT | ORIGIN_MAIN_AUTHORITY_RECORD | unjudged | unjudged | - | - | 9950a03a5c |
| contracts/authorities/aa4/ems_aa4_real_evidence_acquisition_contract_1.0.0.json | ADDED | ABSENT | ORIGIN_MAIN_AUTHORITY_RECORD | unjudged | unjudged | - | - | ad8628cbac |
| contracts/authorities/aa4/ems_aa4_release_approver_authority_1.0.0.json | ADDED | ABSENT | ORIGIN_MAIN_AUTHORITY_RECORD | unjudged | unjudged | - | - | 815da8fa22 |
| contracts/authorities/aa4/ems_aa4_runtime_binding_and_governed_result_contract_1.0.0.json | ADDED | ABSENT | ORIGIN_MAIN_AUTHORITY_RECORD | unjudged | unjudged | - | - | 761cfcc760 |
| contracts/authority_candidates/aa4/aa4_d1_reviewer_identity_and_access_verification.json | ADDED | ABSENT | AUTHORITY_CANDIDATE_RECORD | unjudged | unjudged | - | - | 340470235e |
| contracts/authority_candidates/aa4/aa4_d5_d8_launcher_and_typed_source_recovery_contract.candidate.json | ADDED | ABSENT | AUTHORITY_CANDIDATE_RECORD | unjudged | unjudged | - | - | bb11ed6f21 |
| contracts/authority_candidates/aa4/aa4_d5_d8_launcher_typed_source_scope_correction.candidate.json | ADDED | ABSENT | AUTHORITY_CANDIDATE_RECORD | unjudged | unjudged | - | - | e6f7a89393 |
| contracts/authority_candidates/aa4/aa4_d5_d8_live_runtime_recovery_contract.candidate.json | ADDED | ABSENT | AUTHORITY_CANDIDATE_RECORD | unjudged | unjudged | - | - | a3b360885b |
| contracts/authority_candidates/aa4/aa4_d5_evidence_authority_designation.candidate.json | ADDED | ABSENT | AUTHORITY_CANDIDATE_RECORD | unjudged | unjudged | - | - | 34da1d0b2c |
| contracts/authority_candidates/aa4/aa4_d5_github_read_only_client_binding.candidate.json | ADDED | ABSENT | AUTHORITY_CANDIDATE_RECORD | unjudged | unjudged | - | - | ecb22cd285 |
| contracts/authority_candidates/aa4/aa4_d5_real_evidence_acquisition_contract.candidate.json | ADDED | ABSENT | AUTHORITY_CANDIDATE_RECORD | unjudged | unjudged | - | - | ceb7cc0aef |
| contracts/authority_candidates/aa4/aa4_d5_real_evidence_acquisition_contract_decision_request.json | ADDED | ABSENT | AUTHORITY_CANDIDATE_RECORD | unjudged | unjudged | - | - | d141d1c3a9 |
| contracts/authority_candidates/aa4/aa4_d5_runtime_binding_and_governed_result_contract.candidate.json | ADDED | ABSENT | AUTHORITY_CANDIDATE_RECORD | unjudged | unjudged | - | - | b1e1fc03b0 |
| contracts/authority_candidates/aa4/aa4_d6_one_run_execution_authorization.candidate.json | ADDED | ABSENT | AUTHORITY_CANDIDATE_RECORD | unjudged | unjudged | - | - | beca1b4e84 |
| contracts/authority_candidates/aa4/aa4_d6_one_run_execution_authorization_002.candidate.json | ADDED | ABSENT | AUTHORITY_CANDIDATE_RECORD | unjudged | unjudged | - | - | 2f256f6b3a |
| contracts/authority_candidates/aa4/aa4_d7_one_run_authorization_issuance_record.candidate.json | ADDED | ABSENT | AUTHORITY_CANDIDATE_RECORD | unjudged | unjudged | - | - | a8505ef7dd |
| contracts/authority_candidates/aa4/aa4_d7_one_run_authorization_issuance_record_002.candidate.json | ADDED | ABSENT | AUTHORITY_CANDIDATE_RECORD | unjudged | unjudged | - | - | 6d6961640b |
| contracts/authority_candidates/aa4/ems_aa4_release_approver_authority_1.0.0.candidate.json | ADDED | ABSENT | AUTHORITY_CANDIDATE_RECORD | unjudged | unjudged | - | - | f5d27dedfb |
| contracts/bindings/aa4/aa4_d4_target_ctrl039_binding.json | ADDED | ABSENT | BINDING_RECORD | unjudged | unjudged | - | - | 113261cbcc |
| contracts/bindings/aa4/aa4_d5_github_read_only_client_binding.json | ADDED | ABSENT | BINDING_RECORD | unjudged | unjudged | - | - | f8e6c5a8ea |
| contracts/schemas/aa4_release_approver_authority.schema.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 7a5132cc1e |
| docs/aa4/AA4_D5_REAL_EVIDENCE_CONTRACT_REVIEW.md | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 073f4a5b0d |
| docs/aa4/AA4_D5_RUNTIME_RESULT_CONTRACT_REVIEW.md | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 5fa1f86510 |
| docs/aa4/AA4_D6_ONE_RUN_AUTHORIZATION_REVIEW.md | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | b480578c80 |

### generated-output

125 rows.

| path | change | presence | authority basis | technical | final | charter clause | rationale | origin blob |
|---|---|---|---|---|---|---|---|---|
| generated/archive-assessment/ar3f/AR3F_RUNTIME_AUTHORITY_PUBLICATION.md | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | c50c2eacc6 |
| generated/archive-assessment/ar3f/AR3F_RUNTIME_AUTHORITY_PUBLICATION_CERTIFICATION.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 7d508cbe72 |
| generated/archive-assessment/ar3f/ar3f_publication_staging_allowlist.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | ba6f1edf68 |
| generated/archive-assessment/ar3f/ar3f_runtime_authority_publication_manifest.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 1a959fec02 |
| generated/archive-assessment/ar3f/ci/contract_hash_ci_failure_analysis.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | bf1a81a6ca |
| generated/archive-assessment/ar3f/publication_audit.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 70b9c45c33 |
| generated/archive-assessment/ar3f/publication_audit_script_failure.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 25f58a5f95 |
| generated/external-review/publication/hayes_onboarding_external_review_publication_certification.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | a6c0b0eb53 |
| generated/external-review/publication/hayes_onboarding_external_review_publication_certification_v2.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | df540efe8d |
| generated/external-review/publication/hayes_onboarding_external_review_publication_manifest.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 6f00b28717 |
| generated/onboarding/NEW_REPOSITORY_ONBOARDING_AUDITOR_REPORT_TEMPLATE.md | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 411173ba8a |
| generated/onboarding/NEW_REPOSITORY_ONBOARDING_HAYES_AUTHORITY_PREFLIGHT.md | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 1f47f9f6c7 |
| generated/onboarding/NEW_REPOSITORY_ONBOARDING_MVP_ASSESSMENT.md | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | e694916972 |
| generated/onboarding/NEW_REPOSITORY_ONBOARDING_MVP_USER_JOURNEY.md | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 1c4ce7833f |
| generated/onboarding/WS10_REASSESSMENT_CHANGE_DETECTION_IMPLEMENTATION.md | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 256d81add0 |
| generated/onboarding/WS1_REPOSITORY_IDENTITY_IMPLEMENTATION.md | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 9fd0176e15 |
| generated/onboarding/WS2_CLASSIFICATION_SNAPSHOT_IMPLEMENTATION.md | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 33eacd32ac |
| generated/onboarding/WS3_EFFECTIVE_APPLICABILITY_IMPLEMENTATION.md | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | b7c04ebbe1 |
| generated/onboarding/WS4_ASSESSMENT_PLAN_IMPLEMENTATION.md | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 618be5b9fa |
| generated/onboarding/WS5_EVIDENCE_REQUEST_COMPOSITION_IMPLEMENTATION.md | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 9663a2516c |
| generated/onboarding/WS6_CHECKOUT_IDENTITY_VERIFICATION_IMPLEMENTATION.md | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 6cb040f058 |
| generated/onboarding/WS7_HUMAN_REVIEW_QUEUE_IMPLEMENTATION.md | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | f5337c0797 |
| generated/onboarding/WS8_ASSESSMENT_OUTCOME_IMPLEMENTATION.md | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 8aa84ac193 |
| generated/onboarding/WS9_EVIDENCE_BUNDLE_IMPLEMENTATION.md | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 139a742669 |
| generated/onboarding/new_repository_onboarding_capability_inventory.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | e9bf58f04b |
| generated/onboarding/new_repository_onboarding_gap_matrix.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 5ecb5841c1 |
| generated/onboarding/new_repository_onboarding_hayes_architecture_closure.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 38ac2dab3e |
| generated/onboarding/new_repository_onboarding_hayes_architecture_decisions.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 6cff95e4e7 |
| generated/onboarding/new_repository_onboarding_hayes_authority_preflight.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | a5ae7147e2 |
| generated/onboarding/new_repository_onboarding_hayes_capability_mapping.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 7a46702cf3 |
| generated/onboarding/new_repository_onboarding_hayes_contract_impact.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | bbccb7bf4d |
| generated/onboarding/new_repository_onboarding_hayes_implementation_plan.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | e09b31a3b2 |
| generated/onboarding/new_repository_onboarding_hayes_implementation_plan_v2.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 5ce75a2bf8 |
| generated/onboarding/new_repository_onboarding_hayes_pilot_exit_criteria.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 5df40c2371 |
| generated/onboarding/new_repository_onboarding_implementation_plan.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | eae7a62139 |
| generated/onboarding/new_repository_onboarding_mvp_assessment.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 4fbf88de03 |
| generated/onboarding/synthetic-pilot/CONTROLLED_SYNTHETIC_END_TO_END_PILOT_REPORT.md | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | efdbc0cab5 |
| generated/onboarding/synthetic-pilot/SYNTHETIC_PILOT_CONTRACT_SEAM_ANALYSIS.md | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 7a2c4e320c |
| generated/onboarding/synthetic-pilot/SYNTHETIC_PILOT_ORCHESTRATION_IMPLEMENTATION.md | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | a1880baeca |
| generated/onboarding/synthetic-pilot/controlled_synthetic_end_to_end_pilot_certification.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | abbc1c77d0 |
| generated/onboarding/synthetic-pilot/controlled_synthetic_end_to_end_pilot_manifest.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 2a67512da1 |
| generated/onboarding/synthetic-pilot/controlled_synthetic_end_to_end_pilot_preflight_inventories.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 872b04ff80 |
| generated/onboarding/synthetic-pilot/synthetic_pilot_contract_seam_analysis.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 7d2998459e |
| generated/onboarding/synthetic-pilot/synthetic_pilot_orchestration_completion.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 3e783ccc7c |
| generated/onboarding/synthetic-pilot/synthetic_pilot_orchestration_implementation.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 870727977f |
| generated/onboarding/ws10_prior_run_inventory.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 2be07d91ba |
| generated/onboarding/ws10_reassessment_change_detection_completion.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 92f63fe70d |
| generated/onboarding/ws10_reassessment_change_detection_implementation.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 92f63fe70d |
| generated/onboarding/ws10_synthetic_change_detection.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 7f01af97b7 |
| generated/onboarding/ws1_repository_identity_completion.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 57c1d22ec6 |
| generated/onboarding/ws1_repository_identity_implementation.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | a6b3d9130a |
| generated/onboarding/ws2_classification_snapshot_completion.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 43a3af9c65 |
| generated/onboarding/ws2_classification_snapshot_implementation.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | f608134db4 |
| generated/onboarding/ws3_effective_applicability_completion.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 51f54326b9 |
| generated/onboarding/ws3_effective_applicability_implementation.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 1ad359255c |
| generated/onboarding/ws4_assessment_plan_completion.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | d4ade400d2 |
| generated/onboarding/ws4_assessment_plan_implementation.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | efe1b00d67 |
| generated/onboarding/ws5_evidence_request_composition_completion.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 8fb21c339e |
| generated/onboarding/ws5_evidence_request_composition_implementation.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 5eeec0a45d |
| generated/onboarding/ws6_checkout_identity_verification_completion.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 4f8ebdac7f |
| generated/onboarding/ws6_checkout_identity_verification_implementation.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | c5e1c06ef3 |
| generated/onboarding/ws7_human_review_queue_completion.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 2991d5e495 |
| generated/onboarding/ws7_human_review_queue_implementation.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 22e3b80925 |
| generated/onboarding/ws8_assessment_outcome_completion.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | f8160f90c8 |
| generated/onboarding/ws8_assessment_outcome_implementation.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | cd6dec7c3e |
| generated/onboarding/ws9_evidence_bundle_completion.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | ec26da6b88 |
| generated/onboarding/ws9_evidence_bundle_implementation.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 7d19501ac3 |
| generated/wave2d/batch-runtime/organization_target_runtime_certification.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | ae3936944a |
| generated/wave2d/batch-runtime/organization_target_runtime_gap_analysis.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | fc6531aabd |
| generated/wave2d/batch-runtime/wave2d_batch_runtime_certification.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 5aff8f5c97 |
| generated/wave2d/batch-runtime/wave2d_batch_runtime_dependency_manifest.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | ee95c61556 |
| generated/wave2d/batch-runtime/wave2d_batch_runtime_provenance.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | e868535631 |
| generated/wave2d/batch-runtime/wave2d_batch_runtime_recovery_manifest.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | b5e0ff6706 |
| generated/wave2d/evaluator-expansion/DEPENDENCY_SUPPLY_CHAIN_V110_AUTHORITY_PREFLIGHT.md | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 4017f6cbb9 |
| generated/wave2d/evaluator-expansion/DEPENDENCY_SUPPLY_CHAIN_V1_10_CLOSURE.md | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | a7e4755106 |
| generated/wave2d/evaluator-expansion/POST_V19_REMAINING_ASSESSMENT.md | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 9261d0ca38 |
| generated/wave2d/evaluator-expansion/POST_V1_10_BASELINE_ASSESSMENT.md | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 9633a534bf |
| generated/wave2d/evaluator-expansion/PRIORITY2_COMPLETION_SUMMARY.md | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 48a31c9429 |
| generated/wave2d/evaluator-expansion/TEST_QUALITY_V19_AUTHORITY_PREFLIGHT.md | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | cb3d01130f |
| generated/wave2d/evaluator-expansion/dependency-supply-chain-v110-verification/verification_manifest.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 7b973f0cfe |
| generated/wave2d/evaluator-expansion/dependency-supply-chain-verification/verification_manifest.json | ADDED | TRACKED_SAME | NONE_BY_RULE | unjudged | unjudged | - | - | 00ef66121d |
| generated/wave2d/evaluator-expansion/dependency_supply_chain_batch_registry.json | ADDED | UNTRACKED_SAME | NONE_BY_RULE | unjudged | unjudged | - | - | a23e230fb4 |
| generated/wave2d/evaluator-expansion/dependency_supply_chain_definitions.json | ADDED | UNTRACKED_SAME | NONE_BY_RULE | unjudged | unjudged | - | - | 587a2f8ca8 |
| generated/wave2d/evaluator-expansion/dependency_supply_chain_family_coverage.json | ADDED | UNTRACKED_SAME | NONE_BY_RULE | unjudged | unjudged | - | - | e5bd555569 |
| generated/wave2d/evaluator-expansion/dependency_supply_chain_registry_v1_10_certification.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | a1aefb4c71 |
| generated/wave2d/evaluator-expansion/dependency_supply_chain_registry_v1_5_certification.json | ADDED | TRACKED_SAME | NONE_BY_RULE | unjudged | unjudged | - | - | 44551076a8 |
| generated/wave2d/evaluator-expansion/dependency_supply_chain_v110_authority_preflight.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 403aca7e79 |
| generated/wave2d/evaluator-expansion/dependency_supply_chain_v110_family_coverage.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | adf97f071d |
| generated/wave2d/evaluator-expansion/dependency_supply_chain_v110_implementation_matrix.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | b891bb9b39 |
| generated/wave2d/evaluator-expansion/dependency_supply_chain_v110_prebatch_validation.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 125dee8aed |
| generated/wave2d/evaluator-expansion/dependency_supply_chain_v110_publication_recovery_manifest.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | b89f8af278 |
| generated/wave2d/evaluator-expansion/dependency_supply_chain_v1_10_closure.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | f2b5b3bc96 |
| generated/wave2d/evaluator-expansion/documentation-governance-verification/verification_manifest.json | ADDED | UNTRACKED_SAME | NONE_BY_RULE | unjudged | unjudged | - | - | d18520fcd6 |
| generated/wave2d/evaluator-expansion/documentation_governance_batch_registry.json | ADDED | UNTRACKED_SAME | NONE_BY_RULE | unjudged | unjudged | - | - | fccce9ec8f |
| generated/wave2d/evaluator-expansion/documentation_governance_family_coverage.json | ADDED | UNTRACKED_SAME | NONE_BY_RULE | unjudged | unjudged | - | - | 80b7c89a4d |
| generated/wave2d/evaluator-expansion/documentation_governance_implementation_matrix.json | ADDED | UNTRACKED_SAME | NONE_BY_RULE | unjudged | unjudged | - | - | af72b9874f |
| generated/wave2d/evaluator-expansion/documentation_governance_registry_v1_8_certification.json | ADDED | UNTRACKED_SAME | NONE_BY_RULE | unjudged | unjudged | - | - | 5d3f6e9d1d |
| generated/wave2d/evaluator-expansion/post_v19_remaining_controls.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 1fdcc23628 |
| generated/wave2d/evaluator-expansion/post_v1_10_baseline_assessment.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | e801e35832 |
| generated/wave2d/evaluator-expansion/priority2_completion_certification.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 6d32730fa4 |
| generated/wave2d/evaluator-expansion/priority2_completion_manifest.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 5fb327bddc |
| generated/wave2d/evaluator-expansion/priority2_expansion_summary.json | ADDED | UNTRACKED_SAME | NONE_BY_RULE | unjudged | unjudged | - | - | 6a173ae5a4 |
| generated/wave2d/evaluator-expansion/priority2_family_expansion_plan.json | ADDED | UNTRACKED_SAME | NONE_BY_RULE | unjudged | unjudged | - | - | 498494a69e |
| generated/wave2d/evaluator-expansion/priority2_implementation_backlog.json | ADDED | UNTRACKED_SAME | NONE_BY_RULE | unjudged | unjudged | - | - | 737730c10c |
| generated/wave2d/evaluator-expansion/priority2_remaining_family_plan.json | ADDED | TRACKED_DIFF | NONE_BY_RULE | unjudged | unjudged | - | - | 28480d5eb1 |
| generated/wave2d/evaluator-expansion/priority2_remaining_implementation_backlog.json | ADDED | TRACKED_DIFF | NONE_BY_RULE | unjudged | unjudged | - | - | f36c4c3a01 |
| generated/wave2d/evaluator-expansion/priority2_remaining_summary.json | ADDED | TRACKED_DIFF | NONE_BY_RULE | unjudged | unjudged | - | - | 0e251d781d |
| generated/wave2d/evaluator-expansion/release-integrity-verification/verification_manifest.json | ADDED | UNTRACKED_SAME | NONE_BY_RULE | unjudged | unjudged | - | - | 19d9189a32 |
| generated/wave2d/evaluator-expansion/release_integrity_batch_registry.json | ADDED | UNTRACKED_SAME | NONE_BY_RULE | unjudged | unjudged | - | - | 873e1d2da8 |
| generated/wave2d/evaluator-expansion/release_integrity_family_coverage.json | ADDED | UNTRACKED_SAME | NONE_BY_RULE | unjudged | unjudged | - | - | d8d81c9e1b |
| generated/wave2d/evaluator-expansion/release_integrity_implementation_matrix.json | ADDED | UNTRACKED_SAME | NONE_BY_RULE | unjudged | unjudged | - | - | d748663548 |
| generated/wave2d/evaluator-expansion/release_integrity_registry_v1_7_certification.json | ADDED | UNTRACKED_SAME | NONE_BY_RULE | unjudged | unjudged | - | - | bccecec341 |
| generated/wave2d/evaluator-expansion/test-quality-v19-verification/verification_manifest.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 7d06da7a32 |
| generated/wave2d/evaluator-expansion/test-quality-verification/verification_manifest.json | ADDED | UNTRACKED_SAME | NONE_BY_RULE | unjudged | unjudged | - | - | 905c73076d |
| generated/wave2d/evaluator-expansion/test_quality_batch_registry.json | ADDED | UNTRACKED_SAME | NONE_BY_RULE | unjudged | unjudged | - | - | 7282bb3a61 |
| generated/wave2d/evaluator-expansion/test_quality_definitions.json | ADDED | UNTRACKED_SAME | NONE_BY_RULE | unjudged | unjudged | - | - | 670dc101bf |
| generated/wave2d/evaluator-expansion/test_quality_family_coverage.json | ADDED | UNTRACKED_SAME | NONE_BY_RULE | unjudged | unjudged | - | - | 52fdc0ce23 |
| generated/wave2d/evaluator-expansion/test_quality_registry_v1_6_certification.json | ADDED | UNTRACKED_SAME | NONE_BY_RULE | unjudged | unjudged | - | - | 26b3a767a0 |
| generated/wave2d/evaluator-expansion/test_quality_registry_v1_9_certification.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 67224472c5 |
| generated/wave2d/evaluator-expansion/test_quality_v19_authority_preflight.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | a8316c236d |
| generated/wave2d/evaluator-expansion/test_quality_v19_family_coverage.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 91226617fe |
| generated/wave2d/evaluator-expansion/test_quality_v19_implementation_matrix.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 3cfaec6749 |
| generated/wave2d/evaluator-expansion/test_quality_v19_prebatch_validation.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | d22c1708dc |
| generated/wave2d/evaluator-expansion/wave2d_v1_10_publication_manifest.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 109a18521d |
| generated/wave2d/evaluator-expansion/wave2d_v1_9_publication_manifest.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 803c18b31f |

### script

29 rows.

| path | change | presence | authority basis | technical | final | charter clause | rationale | origin blob |
|---|---|---|---|---|---|---|---|---|
| scripts/Build-Wave2DPriority2CompletionArtifacts.ps1 | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | fd5005275b |
| scripts/Build-Wave2DPriority2RemainingBacklog.ps1 | ADDED | TRACKED_DIFF | NONE_BY_RULE | unjudged | unjudged | - | - | 171feac8fe |
| scripts/Publish-Wave2DEvaluatorRegistryV18.ps1 | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | b06f0760c7 |
| scripts/Publish-Wave2DEvaluatorRegistryV19.ps1 | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 300712c4e3 |
| scripts/Run-Wave2DImmutableBatch.ps1 | ADDED | UNTRACKED_DIFF | NONE_BY_RULE | unjudged | unjudged | - | - | baa99a0f77 |
| scripts/Stage-Wave2DEvaluatorRegistryV18ForPublish.ps1 | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | c547244b84 |
| scripts/Stage-Wave2DEvaluatorRegistryV19ForPublish.ps1 | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 5f4068212e |
| scripts/Test-Wave2DEvaluatorRegistryV18PublicationPreflight.ps1 | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 37954dee28 |
| scripts/Test-Wave2DEvaluatorRegistryV19PublicationPreflight.ps1 | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 2014d89231 |
| scripts/audit_ar3f_publication.py | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | c0156f4e1f |
| scripts/build_ar3f_publication_artifacts.py | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 82020c4bc0 |
| scripts/build_priority2_completion.py | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 8ae105564b |
| scripts/build_priority2_remaining_backlog.py | ADDED | TRACKED_DIFF | NONE_BY_RULE | unjudged | unjudged | - | - | 2ca884e385 |
| scripts/build_test_quality_batch_registry.py | ADDED | UNTRACKED_SAME | NONE_BY_RULE | unjudged | unjudged | - | - | ad21a961da |
| scripts/build_test_quality_v19_artifacts.py | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | df6fd1fa53 |
| scripts/build_test_quality_v19_authority_preflight.py | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 26b123e977 |
| scripts/build_wave2d_active_runtime_registry.py | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | b02525a581 |
| scripts/build_wave2d_batch_requests_scoped.py | ADDED | UNTRACKED_DIFF | NONE_BY_RULE | unjudged | unjudged | - | - | 5ba78b25df |
| scripts/build_wave2d_batch_runtime_artifacts.py | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | c8195579b1 |
| scripts/build_wave2d_v19_publication_artifacts.py | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 9e58accd5d |
| scripts/create_wave2d_batch_run.py | ADDED | UNTRACKED_DIFF | NONE_BY_RULE | unjudged | unjudged | - | - | b7c01d480e |
| scripts/promote_test_quality_v19_batch.py | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | d8ed1e1f8f |
| scripts/run_registry_evaluator.py | ADDED | UNTRACKED_DIFF | NONE_BY_RULE | unjudged | unjudged | - | - | 68a12d24ef |
| scripts/run_wave2d_batch_registry_scoped.py | ADDED | UNTRACKED_DIFF | NONE_BY_RULE | unjudged | unjudged | - | - | 0d2cb8b707 |
| scripts/update_contract_bundle.py | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 3a55120c58 |
| scripts/validate_ar3f_runtime_authority.py | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 4f98479851 |
| scripts/validate_contract_bundle.py | MODIFIED | TRACKED_DIFF | NONE_BY_RULE | unjudged | unjudged | - | - | e13ae331f5 |
| scripts/validate_priority2_completion.py | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 506b41431b |
| scripts/validate_test_quality_v19_prebatch.py | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 856c14615e |

### other

34 rows.

| path | change | presence | authority basis | technical | final | charter clause | rationale | origin blob |
|---|---|---|---|---|---|---|---|---|
| .gitattributes | ADDED | TRACKED_DIFF | NONE_BY_RULE | unjudged | unjudged | - | - | c3a51c498a |
| .gitignore | MODIFIED | TRACKED_DIFF | NONE_BY_RULE | unjudged | unjudged | - | - | eb6b5fb83b |
| contracts/consumer_manifest.json | MODIFIED | TRACKED_DIFF | NONE_BY_RULE | unjudged | unjudged | - | - | 02a8f3a8ab |
| contracts/contract_bundle_history.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | a12cd7b7db |
| contracts/contract_freeze.json | MODIFIED | TRACKED_DIFF | NONE_BY_RULE | unjudged | unjudged | - | - | 82edf59ca2 |
| contracts/schemas/wave2d_evaluation_request.schema.json | MODIFIED | TRACKED_DIFF | NONE_BY_RULE | unjudged | unjudged | - | - | 6582db6588 |
| contracts/schemas/wave2d_evaluation_result.schema.json | MODIFIED | TRACKED_DIFF | NONE_BY_RULE | unjudged | unjudged | - | - | c88616e8ef |
| docs/EXTERNAL_REVIEW_HAYES_ONBOARDING_GUIDE.md | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | ed08d6921e |
| docs/WAVE2D_IMMUTABLE_BATCH_RUNTIME.md | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | e7f8bb4f7a |
| docs/WAVE2D_ORGANIZATION_TARGET_RUNTIME.md | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 92b19fa01a |
| registry/wave2d_batch_run_identity_spec.json | ADDED | UNTRACKED_SAME | NONE_BY_RULE | unjudged | unjudged | - | - | 262496d267 |
| registry/wave2d_organization_evidence_overrides.example.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 988393de07 |
| registry/wave2d_organization_runtime_applicability.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 90b99aec31 |
| registry/wave2d_organization_targets.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | fd34ed565a |
| registry/wave2d_repository_map.json | ADDED | UNTRACKED_DIFF | NONE_BY_RULE | unjudged | unjudged | - | - | 34dca9c9e0 |
| registry/wave2d_repository_path_overrides.example.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 3bf8d5eabb |
| registry/wave2d_runtime_bindings_v1_0.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 19f6de4bf2 |
| src/hayes_verify/aa4_live_runtime.py | ADDED | TRACKED_DIFF | NONE_BY_RULE | unjudged | unjudged | - | - | 41ae4527a7 |
| src/hayes_verify/aa4_real_evidence.py | ADDED | TRACKED_DIFF | NONE_BY_RULE | unjudged | unjudged | - | - | 27df820754 |
| src/hayes_verify/aa4_run_orchestration.py | ADDED | TRACKED_DIFF | NONE_BY_RULE | unjudged | unjudged | - | - | 6f9ed0a493 |
| src/hayes_verify/contract_hashing.py | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 17217dd9a1 |
| src/hayes_verify/wave2d_targets.py | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 00702a1d65 |
| tests/conftest.py | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | ce8f17addb |
| tests/fixtures/wave2d/organization_evidence_example.json | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | d3cc594343 |
| tests/fixtures/wave2d/organization_test_evaluator.py | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | b66a074199 |
| tests/test_aa4_live_runtime.py | ADDED | TRACKED_DIFF | NONE_BY_RULE | unjudged | unjudged | - | - | 3ee35e452f |
| tests/test_aa4_real_evidence.py | ADDED | TRACKED_DIFF | NONE_BY_RULE | unjudged | unjudged | - | - | 7a54426188 |
| tests/test_aa4_run_orchestration.py | ADDED | TRACKED_DIFF | NONE_BY_RULE | unjudged | unjudged | - | - | 090ec8d0b3 |
| tests/test_archive_target_contract.py | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | acc5870310 |
| tests/test_contract_hashing.py | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 3ab6c982aa |
| tests/test_contracts.py | MODIFIED | TRACKED_DIFF | NONE_BY_RULE | unjudged | unjudged | - | - | a49fcbccf5 |
| tests/test_wave2d_batch_runtime.py | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 15cfb029c2 |
| tests/test_wave2d_organization_runtime_integration.py | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | db92c39f0a |
| tests/test_wave2d_organization_targets.py | ADDED | ABSENT | NONE_BY_RULE | unjudged | unjudged | - | - | 247776f3b1 |
