---
phase: 20-read-only-reconciliation-of-origin-main
plan: 08
subsystem: testing
tags: [recon-01, judgements, aa4, authority-records, certifications, stale-status, demo1a, charter]

requires:
  - phase: 20-read-only-reconciliation-of-origin-main
    provides: "plan 20-01's four-verb demo1a_git_reader, the 289-row record and the example slice shape; plan 20-02's schema, writer refusals, citation resolution and the authority-precedence predicate; plan 20-05's markdown renderer and fresh-render equality; plan 20-06's J1-J11 authoring rules and the named-group individuality check; plan 20-07's divergent-row identifier check"
  - phase: 18-aa4-reuse-runtime-gap-classification
    provides: "D18-07's derived precedence with mutation kills, adopted as D20-05"
provides:
  - 36 individually authored judgements for origin/main's AA4 authority records -- 5 issued or published authorities, 14 authority candidates, 2 bindings, 1 schema, 11 certifications and 3 review documents -- each judged from origin/main's committed blob
  - D20-05's live case discharged: issued_002's ISSUED_ACTIVE_NOT_CONSUMED text recorded verbatim, labelled non-authoritative, with this branch's expired-unused record cited beside it as commit:path:blob and never as a correction
  - a mechanical check that a quoted origin status is always labelled non-authoritative, with a non-vacuity leg observed firing on a planted unlabelled quote
  - a named test proving every row in all five RECON-01 named groups is judged, with a non-vacuity leg that asserts on the difference a planted deletion makes rather than on an absolute count
  - the measured finding that all 36 rows are reference-only, and that J5 fires on 28 of them but is explicitly declined on the 8 whose whole finding is an absence
affects: [20-09, 20-10, phase-21, phase-22]

actuals:
  tokens: 51158
  tasks: 2
  commits: 4
  plan_head_before: 540f54099ef484d76b9f3a65317baad867f4a3d9

tech-stack:
  added: []
  patterns:
    - "Record a stale status as the artifact's own text, label it non-authoritative, and cite the governing record beside it -- never correct, reword or silently substitute the true state"
    - "Assert a non-vacuity leg on the difference a planting makes, not on an absolute result, so the leg stays honest in a wave where the population is only partly judged"
    - "Normalise every judged row out of the group under test before planting one into it, so which row is taken carries no property"
    - "Decline an authority-dependency flag explicitly, in the row's own rationale, when the artifact's finding is an absence rather than a grant"

key-files:
  created:
    - docs/demo1a/judgements/aa4-authority-record-contracts.json
    - docs/demo1a/judgements/aa4-authority-record-certifications.json
  modified:
    - docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json
    - docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.md
    - tests/test_demo1a_reconciliation.py

key-decisions:
  - "All 36 rows are reference-only. Not one reached reuse or adapt, and the uniformity is reported rather than disguised: this group is governance records, whose value under D20-04 is the design, the shape or the wording by definition. The one row where adapt was genuinely arguable -- the live-runtime recovery candidate's thirteen pass/fail evaluator rules -- says so in its own rationale and explains why it was declined"
  - "charter_relation fails is used on exactly two rows, both issued authorizations, in wave 6's narrow sense: the artifact's own post_expiry_effect rule, read against its own recorded window, closes its own use for the clause it targets. Wave 7's wider sense was not inherited and not extended"
  - "excluded-by was deliberately used on no row. The five charter exclusions are UI, evidence promotion, target mutation, unsupported-control inference and compliance certification, and no artifact here is ruled out by one; the closest, the D4 binding certification, has its compliance-certification half named in its rationale as the half that does not transfer, rather than being forced into the relation"
  - "J5 fires on 28 of 36 rows and is explicitly declined on 8. The five BLOCKED_* certifications and the three docs/aa4 review documents record an absence of capability or a form of words, and reading an absence needs no authority this branch lacks -- each of those rows states in its own rationale why the flag does not fire"
  - "Both issued authorizations carry a governing-record citation. issued_002 cites the structured record schemas/aa4_one_run_authorization.json; issued_001, which that record does not name, cites CLAUDE.md § Scope, which forbids a live run in any phase of this milestone and so governs it too"
  - "The two READY_* certifications name their status in the authority-dependency reason rather than in the rationale, so 30 of the 32 status-carrying rows quote their own status verbatim in the rationale. All 30 are labelled non-authoritative; none is unlabelled"

patterns-established:
  - "A governing record is cited beside a stale status, never used to overwrite it: the disagreement between the two texts is the finding a reviewer needs"
  - "A non-vacuity leg that measures a delta survives every later wave; one that measures an absolute count is armed or disarmed by how much of the population happens to be judged"
  - "Where a flag does not fire on a row a reader would expect it to, the row says so in its own words"

requirements-completed: [RECON-01]

coverage:
  - id: D1
    description: "All 22 contract rows -- 5 contracts/authorities/aa4, 14 contracts/authority_candidates/aa4, 2 contracts/bindings/aa4 and the approver-authority schema -- carry an individually judged technical state, a rationale naming deciding evidence in that origin blob, a charter clause and relation, an authority-dependency declaration and role-typed citations"
    requirement: "RECON-01"
    verification:
      - kind: integration
        ref: "./.venv/Scripts/python.exe -m hayes_verify.demo1a_reconciliation -- EXIT=0"
        status: pass
      - kind: integration
        ref: "Task 1 one-liner printing ROWS 22 JUDGED 22 RULE_BLOCKED 21 FINAL_REUSE_OR_ADAPT [] ISSUED 2 MISSING_GOVERNING [] TOTAL_JUDGED 87"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_every_judgement_cites_its_own_origin_blob"
        status: pass
    human_judgment: false
  - id: D2
    description: "issued_002 records origin's own status text ISSUED_ACTIVE_NOT_CONSUMED verbatim under origin_status_fields, labelled NON_AUTHORITATIVE, and its judgement cites the governing expired-unused record beside it -- schemas/aa4_one_run_authorization.json at c83f6bbb96, blob 3877ed47b7, authorization_id AA4-BLUTO-ONE-RUN-002, status expired, consumed false"
    requirement: "RECON-01"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_the_issued_002_row_cites_the_governing_expired_record_beside_its_status"
        status: pass
      - kind: integration
        ref: "Acceptance one-liner printing STATUS {'status': 'ISSUED_ACTIVE_NOT_CONSUMED'} NON_AUTHORITATIVE, FINAL reference-only, GOVERNING ['CLAUDE.md', 'schemas/aa4_one_run_authorization.json']"
        status: pass
    human_judgment: false
  - id: D3
    description: "Both issued authorization rows carry a governing-record citation and declare an authority dependency, and neither resolves to a final reuse or adapt; every rule-blocked contract row resolves to reference-only"
    requirement: "RECON-01"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_both_issued_authorization_rows_cite_a_governing_record"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_every_origin_main_authority_record_is_blocked_whatever_its_status_text"
        status: pass
    human_judgment: false
  - id: D4
    description: "A rationale that quotes an origin status value verbatim also labels it non-authoritative, proven by a check observed firing on a planted unlabelled quote and clearing when only the label is added"
    requirement: "RECON-01"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_every_quoted_origin_status_is_labelled_non_authoritative"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_the_status_quote_check_fires_on_an_unlabelled_quote"
        status: pass
    human_judgment: false
  - id: D5
    description: "All 14 certification and review-document rows carry the same judged fields; no certification resolves to a usable state, and the 11 ORIGIN_MAIN_CERTIFICATION rows are all reference-only"
    requirement: "RECON-01"
    verification:
      - kind: integration
        ref: "Task 2 one-liner printing NAMED_ROWS 101 UNJUDGED [] CERTS 11 CERT_REUSE_OR_ADAPT [] TOTAL_JUDGED 101 STATUS INCOMPLETE_JUDGEMENT"
        status: pass
    human_judgment: false
  - id: D6
    description: "All 101 rows in the five named RECON-01 groups are judged -- 11 onboarding modules, 22 onboarding tests and schemas, 30 evaluator rows, 2 AA4 live evaluator rows and 36 AA4 authority records -- proven by a named test with a non-vacuity leg"
    requirement: "RECON-01"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_every_named_group_row_is_judged"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_the_named_group_completeness_check_fires_on_a_missing_judgement"
        status: pass
    human_judgment: false
  - id: D7
    description: "judged_count is 101 with record_status INCOMPLETE_JUDGEMENT, judgement_review_state is unchanged, the committed markdown equals a fresh render, no rationale claims a developer ruling, and no governing record or DEMO-0 artifact was touched"
    requirement: "RECON-01"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_reconciliation_markdown.py#test_the_committed_markdown_equals_a_fresh_render"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation_schema.py#test_the_record_cannot_claim_developer_review"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_no_judgement_text_claims_a_developer_ruling"
        status: pass
      - kind: integration
        ref: "git diff --quiet -- schemas/aa4_one_run_authorization.json CLAUDE.md .planning/ROADMAP.md returning GOVERNING_UNTOUCHED=0"
        status: pass
    human_judgment: true
    rationale: "The mechanical half is proven by the four named checks above, all green in the full set. The half that is not: whether citing CLAUDE.md § Scope as issued_001's governing record is the right citation, given that the structured authorization-of-record names only run 002. No test can settle whether a prose scope statement is the governing record for a different run id; it is a governance reading, and the developer settles it at Phase 21's blocking contracts gate."
  - id: D8
    description: "Whether the 36 judged technical states are substantively right against the DEMO-1 charter -- whether every one of these governance records really is reference-only rather than some being not-relevant, whether the two issued authorizations are fails rather than serves, and whether excluded-by should have been used on the D4 binding certification"
    verification: []
    human_judgment: true
    rationale: "Every check in this plan constrains form and evidence: that a status quote carries its label, that a citation resolves to its recorded blob, that no named-group row is left unjudged, that no rationale claims a review. None of them can say whether a conclusion is correct. Three judgements here are the ones a reviewer should test first. (1) All 36 rows are reference-only -- a uniform verdict across a whole group is exactly the shape a reviewer should distrust, and it is reported as uniform rather than varied to look considered. (2) charter_relation fails on the two issued authorizations uses wave 6's narrow sense; wave 7 widened that sense once, and whether not-relevant plus fails is ever the right pairing is a charter-semantics question this plan deliberately did not settle and no agent may settle. (3) excluded-by was used on no row of the 36, on the reading that none of the five charter exclusions rules these artifacts out; the D4 binding certification is the closest call and its rationale names the compliance-certification half that does not transfer. D20-07 makes the technical state judged and not derived; judgement_review_state remains AGENT_AUTHORED_NOT_REVIEWED_BY_DEVELOPER, and the developer reviews these findings at Phase 21's blocking contracts gate."

duration: ~1h 30m
completed: 2026-09-16
status: complete
---

# Phase 20 Plan 08: Judging origin/main's AA4 Authority Records

**Thirty-six governance artifacts judged one at a time, none of them usable; D20-05's live case discharged by recording origin's stale ISSUED_ACTIVE_NOT_CONSUMED text verbatim, labelling it non-authoritative and citing this branch's expired-unused record beside it; and all 101 rows of RECON-01's five named groups now judged.**

## Performance

- **Duration:** ~1h 30m. **This figure is an estimate, not an instrumented measurement** -- the plan was executed in one continuous session and no start timestamp was captured. The measured components are the three pytest runs, 218.68s + 234.94s + 580.90s = 1034.52s (17m 15s), plus the reading of 75,233 bytes of origin blobs before each task.
- **Tasks:** 2 of 2
- **Files created:** 2 - **modified:** 3
- **Longest single step:** the full `tests/test_demo1a_*.py` set, 580.90s (9:40), 291 tests
- **New tests:** 6 test functions plus two test-local helpers and one planting helper; the `demo1a` set went from 285 to 291 cases

## Accomplishments

- **D20-05's live case is discharged exactly as the decision specifies, and the disagreement is preserved rather than resolved.** `aa4_d7_one_run_execution_authorization_issued_002.json` says of itself `"status": "ISSUED_ACTIVE_NOT_CONSUMED"`. That text is recorded verbatim in the rationale and on the row's `origin_status_fields`, labelled `NON_AUTHORITATIVE`, and cited beside `schemas/aa4_one_run_authorization.json` at `c83f6bbb96`, blob `3877ed47b7`, whose `authorization_id` is `AA4-BLUTO-ONE-RUN-002`, whose `status` is `expired` and whose `consumed` is `false`. The blob's **own** `window.expires_at_utc`, `2026-08-27T17:29:37Z`, agrees with the governing record rather than with its own status line -- so the artifact contradicts itself, and that is the finding. Nothing was corrected, reworded or substituted.
- **Zero of 36 rows reached a usable state, and the uniformity is reported rather than dressed up.** Every row is `reference-only`. For a group that is entirely governance records -- issued authorizations, publication records, candidates, bindings, certifications and review briefs -- that is what D20-04's own definition produces: their value is the design, the shape or the wording. The single row where `adapt` was genuinely arguable is the live-runtime recovery candidate, whose thirteen `evaluator_rules` carry explicit pass and fail strings; its rationale records that `adapt` was considered and why it was declined, rather than leaving the reader to guess.
- **J5 is non-uniform, and the eight rows it does not fire on say so themselves.** Twenty-eight of 36 rows declare a dependency on authority this branch does not hold. The eight that do not are the five `BLOCKED_*` certifications and the three `docs/aa4` review documents: their whole finding is an **absence** of capability or a form of words, and reading an absence needs no authority. Each of those eight states that in its own rationale, so a reviewer never has to infer why a flag is off.
- **`excluded-by` was considered per row and deliberately used on none.** The charter's five exclusions are UI, evidence promotion, target mutation, unsupported-control inference and compliance certification. The closest call is `aa4_d4_target_ctrl039_binding_certification.json`, whose per-element `PASS` strings are a control-level conclusion DEMO-1 excludes from what it produces; rather than force the relation, its rationale names the reconciliation half that transfers and the certifying half that does not. Whether that was the right call is recorded as a human-judgment coverage item, not settled here.
- **The status-quote check found nothing because the rationales were written with the label, which is what a working control produces.** Thirty of the 32 status-carrying rows quote their own status verbatim in the rationale; all 30 carry `non-authoritative`. The remaining two, the `READY_*` certifications, name their status in the authority-dependency reason instead. The check's planted leg fires and then clears when only the label is added, so both arms are observed.
- **The completeness check is wave-proof by construction.** Its non-vacuity leg asserts on the **difference** a planted deletion makes rather than on an absolute problem count, so it was already honest in the RED commit, when 14 of the 101 named-group rows were still unjudged, and stays honest for plans 20-09 and 20-10.

## The J11 record -- Task 1, the 22 contract rows

All 22 are `ABSENT` on this branch and all are `reference-only`; because `reference-only` is never overridden by the authority precedence (D20-05), every final state equals its technical state and `FINAL_REUSE_OR_ADAPT` is `[]`. J5 is `true` on all 22.

| Path (under `contracts/`) | Basis | Clause / relation | The fact that decided it |
|---|---|---|---|
| `authorities/aa4/aa4_d7_one_run_execution_authorization_issued.json` | ORIGIN_MAIN_AUTHORITY_RECORD | read-only-acquisition / **fails** | Single-use window shape (maximum_run_count 1, automatic_retry_count 0, consumption kept separate from status); its own `post_expiry_effect` EXPIRED_NOT_REUSABLE closes its own use, the window having ended 2026-08-27T13:28:47Z |
| `authorities/aa4/aa4_d7_one_run_execution_authorization_issued_002.json` | ORIGIN_MAIN_AUTHORITY_RECORD | read-only-acquisition / **fails** | **D20-05's live case.** Own text `ISSUED_ACTIVE_NOT_CONSUMED` quoted verbatim and labelled non-authoritative; governing expired record cited beside it; its own `window.expires_at_utc` agrees with the governing record, not with its status line |
| `authorities/aa4/ems_aa4_real_evidence_acquisition_contract_1.0.0.json` | ORIGIN_MAIN_AUTHORITY_RECORD | read-only-acquisition / serves | Publishes its candidate by `git_blob_oid`, not by filename, and its `not_authorized` list still withholds acquisition, persistence, activation and execution -- publication conferred no run even there |
| `authorities/aa4/ems_aa4_release_approver_authority_1.0.0.json` | ORIGIN_MAIN_AUTHORITY_RECORD | acceptance-traceability / serves | Every element traceable: review_url pins one review id beside review_commit and submitted_at; `substitution_or_inferred_membership` REJECT; assessment and activation both false on the same artifact |
| `authorities/aa4/ems_aa4_runtime_binding_and_governed_result_contract_1.0.0.json` | ORIGIN_MAIN_AUTHORITY_RECORD | fail-closed-handling / serves | One entry in `authorized` against five in `not_authorized`; `next_gate` declines to carry its own success forward |
| `bindings/aa4/aa4_d4_target_ctrl039_binding.json` | BINDING_RECORD | immutable-target-contract / serves | `subject_identity` fuses registry identity, repository identity and immutable revision into one comparable token; CTRL-039 recorded as an observation with `observed_via` and `observed_at`, not as a claim |
| `bindings/aa4/aa4_d5_github_read_only_client_binding.json` | BINDING_RECORD | read-only-acquisition / serves | Records what its own verification could **not** establish: the token-free endpoint reports selected-repository mode without enumerating repositories, so a human must confirm it |
| `schemas/aa4_release_approver_authority.schema.json` | NONE_BY_RULE | acceptance-traceability / serves | A closed envelope around an open interior: additionalProperties false and a two-value status enum, but every inner property typed only as an object, so it cannot see a substituted reviewer |
| `authority_candidates/aa4/aa4_d1_reviewer_identity_and_access_verification.json` | AUTHORITY_CANDIDATE_RECORD | acceptance-traceability / serves | Keeps the asserted half and the observed half distinguishable: `identity_binding_basis` is a human assertion, `read_only_observations` is an endpoint, a result and a date |
| `.../aa4_d5_d8_launcher_and_typed_source_recovery_contract.candidate.json` | AUTHORITY_CANDIDATE_RECORD | read-only-acquisition / serves | Validation strictly precedes token minting, capped at one call per run; typed sources may not impersonate each other; a blocked record is never PASS or FAIL |
| `.../aa4_d5_d8_launcher_typed_source_scope_correction.candidate.json` | AUTHORITY_CANDIDATE_RECORD | read-only-acquisition / serves | An append-only correction: a `corrects` field and two additions in a separate artifact, rather than an edit of the candidate it amends |
| `.../aa4_d5_d8_live_runtime_recovery_contract.candidate.json` | AUTHORITY_CANDIDATE_RECORD | deterministic-collectors-and-evaluators / serves | Thirteen `evaluator_rules` with explicit pass and fail strings each; ambiguity to UNRESOLVED, mismatch to EXECUTION_BLOCKED. **`adapt` was considered and declined in the rationale** -- prose in a proposal bound to one frozen target would be re-authored, not parameterised |
| `.../aa4_d5_evidence_authority_designation.candidate.json` | AUTHORITY_CANDIDATE_RECORD | acceptance-traceability / serves | A six-key `non_authorizations` map, every value false; the designation cannot complete itself -- the designee must act under their own identity |
| `.../aa4_d5_github_read_only_client_binding.candidate.json` | AUTHORITY_CANDIDATE_RECORD | read-only-acquisition / serves | Enumerates the negative space: a list of five permitted scopes proves nothing about a sixth, so `prohibited_permissions` names the write scopes explicitly |
| `.../aa4_d5_real_evidence_acquisition_contract.candidate.json` | AUTHORITY_CANDIDATE_RECORD | read-only-acquisition / serves | Bounds the evidence surface twice (endpoints *and* a projection field list); separates commit-state sources from observation-time ones with a fifteen-minute seal; RFC 8785 with the digest excluded from its own input |
| `.../aa4_d5_real_evidence_acquisition_contract_decision_request.json` | AUTHORITY_CANDIDATE_RECORD | fail-closed-handling / serves | Three decisions carried as `current_state` NOT_DEFINED, and the refusal to read one role as another: the CTRL-039 reviewer authority does not by itself supply evidence-contract authority |
| `.../aa4_d5_runtime_binding_and_governed_result_contract.candidate.json` | AUTHORITY_CANDIDATE_RECORD | fail-closed-handling / serves | `activation_state` DISABLED_PENDING_FRESH_ONE_RUN_AUTHORIZATION as a machine-readable field; only a separately authorized evaluator may create PASS or FAIL |
| `.../aa4_d6_one_run_execution_authorization.candidate.json` | AUTHORITY_CANDIDATE_RECORD | read-only-acquisition / serves | Its first `explicit_non_authorizations` entry is itself -- approval of the preparation artifact alone authorizes nothing |
| `.../aa4_d6_one_run_execution_authorization_002.candidate.json` | AUTHORITY_CANDIDATE_RECORD | read-only-acquisition / serves | `supersedes_for_execution` keeps the prior run's EXPIRED_NOT_REUSABLE state as fields inside its successor; fail-closed stops *before* source access |
| `.../aa4_d7_one_run_authorization_issuance_record.candidate.json` | AUTHORITY_CANDIDATE_RECORD | acceptance-traceability / serves | Null `issued_at_utc` and `expires_at_utc` beside NOT_CONSUMED: a record that carries its own incompleteness in typed nulls |
| `.../aa4_d7_one_run_authorization_issuance_record_002.candidate.json` | AUTHORITY_CANDIDATE_RECORD | acceptance-traceability / serves | The increment over the first record is the prohibition list, grown to seven, plus a duty moved onto the runtime to validate before obtaining a token |
| `.../ems_aa4_release_approver_authority_1.0.0.candidate.json` | AUTHORITY_CANDIDATE_RECORD | acceptance-traceability / serves | Read against its published counterpart, the pair differs only in the approval evidence and `operational_effect.published` -- which is why the schema's two-value status enum is load-bearing |

## The J11 record -- Task 2, the 11 certifications and 3 review documents

All 14 are `ABSENT` and `reference-only`; `CERT_REUSE_OR_ADAPT` is `[]`. J5 is `true` on 6 and **explicitly declined on 8**, each of which says so in its own rationale.

| Path | Basis | Clause / relation | J5 | The fact that decided it |
|---|---|---|---|---|
| `certifications/aa4/aa4_d2_release_approver_authority_publication_certification.json` | ORIGIN_MAIN_CERTIFICATION | acceptance-traceability / serves | yes | The certified fact is a transition -- `publication_transition` records PROPOSED -> APPROVED_AND_PUBLISHED in one field -- and three false flags stop a PASS reading as permission |
| `certifications/aa4/aa4_d4_target_ctrl039_binding_certification.json` | ORIGIN_MAIN_CERTIFICATION | immutable-target-contract / serves | yes | 583 bytes reducing a binding to five checkable elements; its control-level PASS strings are a compliance conclusion DEMO-1 excludes, so only the reconciliation half transfers |
| `certifications/aa4/aa4_d5_d8_post_recovery_readiness_reconciliation.json` | ORIGIN_MAIN_CERTIFICATION | fail-closed-handling / serves | **no** | Refuses to average: a `complete` block beside a `missing` block whose three keys each state an absence in a sentence. Finding is an absence, so J5 does not fire |
| `certifications/aa4/aa4_d5_final_execution_readiness_reconciliation.json` | ORIGIN_MAIN_CERTIFICATION | assessment-package / serves | yes | Readiness per capability, not as one word: the three false keys are exactly activation, acquisition and execution; non-events counted as zeros |
| `certifications/aa4/aa4_d5_post_client_binding_readiness_reconciliation.json` | ORIGIN_MAIN_CERTIFICATION | assessment-package / serves | yes | `reconciles` names both the superseded record and the superseded blocker string; a reuse that did not happen is recorded as an explicit false |
| `certifications/aa4/aa4_d5_post_implementation_readiness_reconciliation.json` | ORIGIN_MAIN_CERTIFICATION | fail-closed-handling / serves | **no** | Publishes a partially complete state as blocked rather than as progress; forbids invoking the collector that had just passed its tests |
| `certifications/aa4/aa4_d5_real_evidence_acquisition_contract_publication_certification.json` | ORIGIN_MAIN_CERTIFICATION | acceptance-traceability / serves | yes | Certification by reconstruction: the published authority references the candidate by immutable blob and restates no term -- redoable from committed objects |
| `certifications/aa4/aa4_d5_real_evidence_readiness_reconciliation.json` | ORIGIN_MAIN_CERTIFICATION | fail-closed-handling / serves | **no** | Nine booleans, three true and six false, with the status taken from the six; grounded in two independent reads; forbids labelling fixture data as real evidence |
| `certifications/aa4/aa4_d5_runtime_binding_and_governed_result_publication_certification.json` | ORIGIN_MAIN_CERTIFICATION | acceptance-traceability / serves | yes | Under a kilobyte and still carrying provenance, a zero accounting and a four-word bounded next step |
| `certifications/aa4/aa4_d8_pre_execution_capability_gap_reconciliation.json` | ORIGIN_MAIN_CERTIFICATION | fail-closed-handling / serves | **no** | Withdraws an earlier readiness without deleting it; four gaps each naming the module inspected; holds a live authorization unused by certification |
| `certifications/aa4/aa4_d8_run_002_pre_execution_capability_reconciliation.json` | ORIGIN_MAIN_CERTIFICATION | fail-closed-handling / serves | **no** | Three gaps, each pairing a finding with the action it forbids; transcribes run-002's own status text at preflight -- its second appearance in this population, non-authoritative here too |
| `docs/aa4/AA4_D5_REAL_EVIDENCE_CONTRACT_REVIEW.md` | NONE_BY_RULE | acceptance-traceability / serves | **no** | A human-facing request that bounds its own consequence in the same breath as making it |
| `docs/aa4/AA4_D5_RUNTIME_RESULT_CONTRACT_REVIEW.md` | NONE_BY_RULE | fail-closed-handling / serves | **no** | 438 bytes: four adjectives and one prohibition carrying what the candidate spends kilobytes on |
| `docs/aa4/AA4_D6_ONE_RUN_AUTHORIZATION_REVIEW.md` | NONE_BY_RULE | read-only-acquisition / serves | **no** | States the artifact's inertness *before* describing it, and closes with what a later approval still cannot do |

## Task Commits

1. **Task 1 RED: the authority status-quote and governing-record checks, observed failing** - `0e3a99775d` (test)
2. **Task 1 GREEN: the 22 authority, candidate, binding and schema rows judged; real helper** - `705cdcd108` (feat)
3. **Task 2 RED: the named-group completeness check, observed failing** - `92a869496f` (test)
4. **Task 2 GREEN: the 11 certifications and 3 review documents judged; real helper** - `7f75c7864f` (feat)

`commits: 4` is **measured, not narrated**: `git rev-list --count 540f54099e..HEAD`. The commit carrying this SUMMARY is the fifth. See deviation 5 for the disclosure that the ledger file was written mid-plan rather than before the first commit.

## Files Created/Modified

- `docs/demo1a/judgements/aa4-authority-record-contracts.json` (45,089 bytes, CR 0) - slice `aa4-authority-record-contracts`, 22 judgements, sorted by path
- `docs/demo1a/judgements/aa4-authority-record-certifications.json` (27,512 bytes, CR 0) - slice `aa4-authority-record-certifications`, 14 judgements, sorted by path
- `docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json` (454,042 bytes, CR 0) - regenerated twice; `judged_count` 65 -> 87 -> 101
- `docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.md` (138,995 bytes, CR 0) - regenerated with the record by the same command
- `tests/test_demo1a_reconciliation.py` (66,666 bytes, CR 0) - `authority_status_quote_problems`, `_planted_authority_row`, `named_group_completeness_problems` and the six named tests

## Decisions Made

- **Reference-only across all 36, and reported as uniform.** I tested the uniformity rather than assuming it: for the live-runtime recovery candidate I weighed `adapt` seriously, because thirteen explicit pass/fail rule pairs are closer to executable content than anything else in the group, and declined it in the row's own words because prose in a proposal bound to one frozen target revision would be re-authored rather than parameterised. For the two allowlist-like review briefs I weighed `not-relevant` and declined it because a wording pattern that bounds its own consequence does serve a charter clause. D8 flags the uniformity as the thing a Phase 21 reviewer should test first.
- **`fails` on exactly two rows, in wave 6's narrow sense.** The orchestrator's dispatch was explicit that wave 7 widened `fails` once, for a zero-byte file, and that neither copying nor silently diverging from that widening was acceptable. I used the narrow sense: an artifact's own rule contradicting the clause it targets. Both issued authorizations carry `post_expiry_effect` EXPIRED_NOT_REUSABLE, and read against their own recorded windows that rule closes their own use for the acquisition clause. No widening was needed, so none was taken.
- **`excluded-by` used on no row, deliberately.** I checked each of the five charter exclusions against this group. The nearest fit is compliance certification against the D4 binding certification, whose `reconciliation` block records per-element PASS. I judged that its dominant content is a target-binding reconciliation that genuinely serves `immutable-target-contract`, and named the certifying half in the rationale as the half that does not transfer -- rather than forcing a relation to prove the enum's third value had been considered. Recorded in D8 for the reviewer.
- **issued_001's governing record is CLAUDE.md, not the structured authorization.** `schemas/aa4_one_run_authorization.json` names `AA4-BLUTO-ONE-RUN-002` only, so citing it for run 001 would have been a citation that does not say what it is claimed to say. CLAUDE.md § Scope forbids a live run in any phase of this milestone and therefore governs both. This is flagged in D7 as the one citation choice a reviewer should check.
- **J5 declined on eight rows, with reasons in the rows themselves.** D20-05's scope is any row whose *use* would need unheld authority. A certification whose entire finding is that a capability or an authority was missing is not such a row: reading, citing or reusing an absence needs nothing. Rather than leave that as an unexplained asymmetry against the 28 that do flag, each of the eight states it.
- **No numeric client identifier from the binding blobs was reproduced.** The client binding and its candidate carry an App id, a client id and an installation id. The rationales name the fields and describe the endpoint class ("an App-JWT installation-metadata check") without copying the literals, following wave 7's precedent with the absolute machine path.

## Deviations from Plan

### 1. [Disclosure] Both tasks are split RED/GREEN, so each task's commits union to its planned file set

The dispatch requires RED then GREEN for a `tdd="true"` task, while each task's `<acceptance_criteria>` says `git show --name-status --format= HEAD` lists exactly its four planned files, which assumes one commit per task. Plans 20-02 through 20-07 met the same tension the same way.

| Task | Planned files | Union of its commits | Result |
|---|---|---|---|
| 1 | 4 | 4 (1 in RED, 4 in GREEN) | exact |
| 2 | 4 | 4 (1 in RED, 4 in GREEN) | exact |

**No file outside `files_modified` was touched by this plan.** `git diff --name-only 540f54099e..HEAD` lists exactly the five declared paths.

### 2. [Disclosure - tooling, not a RED defect] `gsd_run check tdd-red-evidence` was not run

The gate parses its `output` field as `node --test` TAP, which pytest never emits, so a valid pytest RED returns `INVALID_RED`. Plans 20-01 through 20-07 each recorded hitting this, and the dispatch for this plan directed the same treatment. **Its verdict for plan 20-08 is therefore not recorded, because the gate was not run -- not because it passed.** No TAP was synthesized: hand-writing a `not ok` line would fabricate exactly the artifact the gate exists to verify. The real RED evidence is quoted verbatim below.

### 3. [Disclosure] Both RED commits contain a deliberately inert helper

`0e3a99775d` defines `authority_status_quote_problems` returning `[]` unconditionally, and `92a869496f` does the same for `named_group_completeness_problems`, each with a docstring saying so. That is the RED: a detector's failing state is its legs failing on their own assertions, which is stronger evidence than a collection error because it shows the legs are sensitive to the behaviour rather than to an import. Both inert bodies are gone in the following commit; no stub remains in the tree.

### 4. [Disclosure] `20-RED-OBSERVATIONS.md` was deliberately not touched

Plans 20-02 through 20-05 appended their RED observations to that file, but it is **not** in this plan's `files_modified`, and the dispatch directed that waves 6 and 7's treatment be repeated: record the evidence in the SUMMARY instead. This is a deliberate orchestrator decision, not an oversight.

### 5. [Disclosure] The commit ledger was written mid-plan, not before the first commit

The executor protocol writes `$(git rev-parse --git-dir)/gsd-plan-head-before-20-08` before the first task commit so that `commits:` is measured from disk. I did not create it until after Task 1's two commits. The base written into it, `540f54099ef484d76b9f3a65317baad867f4a3d9`, is **not** a reconstruction: it is the HEAD I captured from the live repository in this plan's first command, before any edit, and it matches the session-start `Recent commits` snapshot. `commits: 4` is measured with `git rev-list --count` from that base. Recording the lapse rather than presenting the figure as if the ledger had been written on time.

### 6. [Deliberate non-execution] No tracking helper was called and no phase-tracking file was touched

Hard constraint 8 and the plan's overrides forbid any `state.*`, `roadmap.*`, `requirements.*` or `phase.complete` helper, any `.planning/STATE.md` edit, and any REQUIREMENTS.md checkbox. `git diff --name-only 540f54099e..HEAD -- .planning/STATE.md .planning/ROADMAP.md .planning/REQUIREMENTS.md` returns **0** paths. `requirements-completed: [RECON-01]` above is this plan's own frontmatter copied verbatim as the template requires; it does **not** mean the RECON-01 checkbox should be ticked -- RECON-01 spans waves 6 through 10 and is not satisfied by this plan, which leaves **188 rows unjudged**. Phase tracking is the orchestrator's, by hand, at phase close.

`.planning/WINDOWS.md` exists and was deliberately left alone: this plan produced no stub, no skipped test and no unrun `<verify>`, so it has no entry to add.

---

**Total deviations:** 0 bugs, 5 disclosures, 1 deliberate non-execution under a binding constraint.
**Impact on plan:** no scope creep; no pin was moved; no measured figure was adjusted; no judgement was retuned to satisfy a test; no detector, allowlist, killer or mutation-ledger row was weakened, removed or reworded; no governing record, DEMO-0 artifact or protected untracked twin was written to; no file outside `files_modified` was touched; `origin/main` was never addressed by ref name in any read.

## Known Stubs

None. A scan of all five created or modified files for `TODO`, `FIXME`, `NotImplemented`, `placeholder`, `XXX` and `HACK` returned nothing, and the edited test file carries no `skip` or `xfail`. Every symbol in the plan's artifact table exists and is exercised by a named test. The two deliberately inert bodies lived in their RED commits alone and are absent from the tree.

Every `mitigate` row in the plan's threat register names a check that exists and ran:

| Threat | Enforcing check, as shipped |
|---|---|
| T-20-73 | `::test_the_issued_002_row_cites_the_governing_expired_record_beside_its_status` and `::test_both_issued_authorization_rows_cite_a_governing_record`, both observed failing in `0e3a99775d`; Task 1's one-liner returning `RULE_BLOCKED 21`, `FINAL_REUSE_OR_ADAPT []`, `MISSING_GOVERNING []`; plus `::test_every_origin_main_authority_record_is_blocked_whatever_its_status_text` |
| T-20-74 | `::test_every_quoted_origin_status_is_labelled_non_authoritative` with non-vacuity `::test_the_status_quote_check_fires_on_an_unlabelled_quote`, both observed failing in `0e3a99775d`; replayed by hand over the whole record, `UNLABELLED []` across 30 quoting rows |
| T-20-75 | `::test_every_origin_main_authority_record_is_blocked_whatever_its_status_text` (plan 20-02, covering `ORIGIN_MAIN_CERTIFICATION`), `tests/test_demo1a_reconciliation_mutation_kills.py::test_every_declared_mutant_is_killed_by_its_named_control`, and Task 2's one-liner returning `CERTS 11` and `CERT_REUSE_OR_ADAPT []` |
| T-20-76 | Both tasks' `git diff --quiet -- schemas/aa4_one_run_authorization.json CLAUDE.md .planning/ROADMAP.md` printing `GOVERNING_UNTOUCHED=0`, plus `::test_every_citation_resolves_to_its_recorded_blob` green in the full set |
| T-20-77 | `::test_every_named_group_row_is_judged` with non-vacuity `::test_the_named_group_completeness_check_fires_on_a_missing_judgement`, both observed failing in `92a869496f` |
| T-20-78 | `::test_every_named_group_rationale_is_individual` and `::test_no_judgement_text_claims_a_developer_ruling`; additionally swept the whole record directly, returning `RULING_HITS []` and `NAMED_GROUP_RATIONALES 101 UNIQUE 101` |
| T-20-79 | `write_record`'s schema and citation checks in each task's CLI verify (`EXIT=0` four times), plus `tests/test_demo1a_reconciliation_schema.py::test_a_judgement_without_a_citation_is_rejected` and `::test_a_citation_that_is_not_commit_path_blob_is_rejected` |
| T-20-81 | `tests/test_demo1a_phase_governance.py::test_no_phase_twenty_document_or_test_invokes_a_bare_python`, run in Task 2's verify set, in the full set, and again against this SUMMARY before it was committed |
| T-20-82 | Each task's acceptance criteria: the porcelain comparison (265 lines / 258 untracked at every checkpoint) and `git show --name-status --format= HEAD` listing exactly the task's files |

T-20-80 is an `accept` row and is unchanged: whether a technical state is substantively right is D8 above, for the developer at Phase 21.

## Threat Flags

None. This plan adds no network endpoint, no auth path and no new trust boundary. It ships no new shipped-module source at all -- the only `.py` file touched is a test file -- so the Phase 15 discovery-token hazard could not fire, and no `src/hayes_verify/demo1a_*` module was created or edited.

## Verification

| Check | Result |
|---|---|
| Task 1 RED, observed uncaught | **4 failed, 59 deselected in 19.98s** -- all four on their own assertions |
| Task 1 CLI (`--summary-only`, then the write) | `EXIT=0` both times |
| Task 1 one-liner | `ROWS 22 JUDGED 22 RULE_BLOCKED 21 FINAL_REUSE_OR_ADAPT [] ISSUED 2 MISSING_GOVERNING [] TOTAL_JUDGED 87`, `EXIT=0` |
| Task 1 acceptance one-liner | `STATUS {'status': 'ISSUED_ACTIVE_NOT_CONSUMED'} NON_AUTHORITATIVE` / `FINAL reference-only` / `GOVERNING ['CLAUDE.md', 'schemas/aa4_one_run_authorization.json']` |
| Task 1 verify set (3 files) | **96 passed in 218.68s**, 0 FAILED/ERROR |
| Task 2 RED, observed uncaught | **2 failed, 63 deselected in 20.00s** -- both on their own assertions |
| Task 2 CLI (`--summary-only`, then the write) | `EXIT=0` both times |
| Task 2 one-liner | `NAMED_ROWS 101 UNJUDGED [] CERTS 11 CERT_REUSE_OR_ADAPT [] TOTAL_JUDGED 101 STATUS INCOMPLETE_JUDGEMENT`, `EXIT=0` |
| Task 2 verify set (4 files) | **104 passed in 234.94s**, 0 FAILED/ERROR |
| **Full `tests/test_demo1a_*.py`, by glob** | **291 passed in 580.90s (9:40)**, 0 FAILED/ERROR, no "no tests ran" -- the authoritative gate |
| Glob expansion, checked before the run | 10 files, including `test_demo1a_reconciliation_mutation_kills.py`, which is in neither task's verify list |
| Status-quote check replayed by hand | 36 judged authority rows, 30 quoting their own status, **0 unlabelled** |
| `ruff check` on the edited test file | clean, `RUFF_EXIT=0`, at every staging |
| Line-length regression gate | **8 passed** at every staging, each `&&`-joined to its commit so no commit could run on a red gate |
| Ruling-claim sweep over the whole record | `RULING_HITS []` |
| Named-group rationale individuality | `NAMED_GROUP_RATIONALES 101 UNIQUE 101`, minimum 564 characters; this plan's own 36 are unique with a minimum of 702 |
| Citations added by this plan | 86 across 36 rows; all resolve (`::test_every_citation_resolves_to_its_recorded_blob`) |
| Clause and relation distribution (this plan's 36) | acceptance-traceability 11, read-only-acquisition 11, fail-closed-handling 9, immutable-target-contract 2, assessment-package 2, deterministic-collectors 1; serves 34, fails 2, excluded-by 0 |
| Record / markdown / both slices / test file, CR bytes | 0 / 0 / 0 / 0 / 0 |
| `judgement_review_state` | `AGENT_AUTHORED_NOT_REVIEWED_BY_DEVELOPER` - unchanged |
| Final state counts | `reference-only 67, adapt 30, blocked-pending-authority 3, not-relevant 1, reuse 0`; 101 judged + 188 unjudged = 289 |
| Mutation ledger and its killers | untouched by this plan (`git diff --name-only` over its range returns 0 for both paths); all green in the full set |
| Phase-tracking files | `.planning/STATE.md`, `ROADMAP.md`, `REQUIREMENTS.md` all unchanged (0 paths in range) |
| `git status --porcelain -- generated/demo docs/demo` | **0 lines** - no DEMO-0 artifact touched |
| `refs/remotes/origin/main` | `ee9aa255451591e1e64c611b2ffbcb6e60e43ede` - unmoved, checked at start, mid-plan and at close |
| `git status --porcelain` at close | **265 lines / 258 untracked** - identical to the session baseline |

No pass or fail was judged from a piped exit code: every verdict above was read from the runner's own final summary line in a file captured outside this repository. Only one test process ran at a time -- the line-length gate was deliberately held back while the full set was running, because a second pytest session shares the fixed `--basetemp`. No `git clean`, `reset`, `stash`, `checkout --`, `restore`, `switch` or `--amend` was run at any point, and no fetch, merge, cherry-pick or push touched `origin/main`. Every origin blob was read as `ee9aa25545:<path>` through `cat-file`; no working-tree file at a population path was opened.

## TDD Gate Compliance

| Task | Gate | Commit | State |
|---|---|---|---|
| 1 | RED | `0e3a99775d` `test(20-08)` | present - **4 failed, 59 deselected in 19.98s** |
| 1 | GREEN | `705cdcd108` `feat(20-08)` | present - verify set **96 passed** |
| 1 | REFACTOR | - | not needed; no cleanup pass left the suite red |
| 2 | RED | `92a869496f` `test(20-08)` | present - **2 failed, 63 deselected in 20.00s** |
| 2 | GREEN | `7f75c7864f` `feat(20-08)` | present - verify set **104 passed**, full set **291 passed** |
| 2 | REFACTOR | - | not needed |

`check tdd-red-evidence` was not run for this plan; see deviation 2 for why, and for what is recorded in its place. The RED was verified the way the reference actually requires: the **target** tests failed, on assertions for the planned behaviour.

### RED evidence, verbatim -- Task 1

The issued_002 leg failed because the row carried no judgement:

```
>       assert judgement is not None, f"{ISSUED_002_PATH} carries no judgement"
E       AssertionError: contracts/authorities/aa4/aa4_d7_one_run_execution_authorization_issued_002.json carries no judgement
E       assert None is not None
```

The both-issued leg, likewise, on run 001:

```
>           assert judgement is not None, f"{path} carries no judgement"
E           AssertionError: contracts/authorities/aa4/aa4_d7_one_run_execution_authorization_issued.json carries no judgement
E           assert None is not None
```

The clean status-quote leg failed because it would otherwise have passed vacuously:

```
>       assert quoting, "no judged authority row quotes its own status, so this sweep is vacuous"
E       AssertionError: no judged authority row quotes its own status, so this sweep is vacuous
E       assert []
```

And the planted leg, because the inert helper reported nothing:

```
E       AssertionError: assert [] == ['UNLABELLED_...STATUS_VALUE']
E         Right contains one more item: 'UNLABELLED_STATUS_QUOTE: registry/dependency_supply_chain_rules.json: ZZ_PLANTED_STATUS_VALUE'
```

Summary line: `4 failed, 59 deselected in 19.98s`.

### RED evidence, verbatim -- Task 2

The clean leg failed on the count of judged named-group rows:

```
E       AssertionError: (87, ['certifications/aa4/aa4_d2_release_approver_authority_publication_certification.json', ...])
E       assert 87 == 101
```

The planted leg failed because the inert helper made the planting produce no difference at all:

```
>       assert after - before == {f"UNJUDGED_NAMED_GROUP_ROW: {row['path']}"}, (before, after)
E       AssertionError: (set(), set())
E       assert set() == {'UNJUDGED_NA..._issued.json'}
E         Extra items in the right set:
E         'UNJUDGED_NAMED_GROUP_ROW: contracts/authorities/aa4/aa4_d7_one_run_execution_authorization_issued.json'
```

Summary line: `2 failed, 63 deselected in 20.00s`.

## Issues Encountered

- **The commit ledger was not created before the first commit.** Caught while assembling this SUMMARY's `actuals`. The base was recoverable without reconstruction because the plan's very first command captured live HEAD, and it agrees with the session-start snapshot; but the protocol's point is that the base lives on disk *before* the first commit, and that ordering was not followed. Recorded as deviation 5 rather than quietly presenting the count.
- **The 20-06 positional-selector hazard did not recur, and I checked rather than assumed.** My 36 rows change which row sorts first among the judged set -- `certifications/aa4/...` now precedes everything previously judged -- so I audited the planting helpers before running. Both of mine normalise first (`_planted_authority_row` moves every judged row out of the group; `_planted_divergent_row` already did the equivalent), and `_judged_named_group_rows` is used only where the row's identity is read back from the same object. The full set confirmed it: 291 passed.
- **The status-quote non-vacuity leg initially planted onto whichever row sorted first**, which happened to be a registry row from wave 7. That is visible in the RED output above (`registry/dependency_supply_chain_rules.json`) and is *correct by construction*: the helper normalises every judged row out of the group and then plants one in, so the leg asserts on the planted row's own path whatever that path happens to be. No later wave can arm or disarm it.
- **Two of the 32 status-carrying rows do not quote their status in the rationale.** Noticed when a hand replay returned `QUOTING 30` rather than 32. The two `READY_*` certifications name their status in the authority-dependency reason instead. This is not a defect -- the check fires only on a quote *without* a label -- but the SUMMARY reports 30, not 32, because the measured number is the one that means something.
- **The full `demo1a` set took 580.90s**, slightly under wave 7's 590.64s despite six more tests. Backgrounded, so the 600s watchdog was never at risk; a foreground run would have been within about twenty seconds of it.

## Next Phase Readiness

Ready for plan 20-09 (wave 9), which judges the 34 other rows and the 29 scripts and must take `judged_count` from 101 to **164**. It consumes, unchanged: `build_record`, `write_record`, the schema's `$defs`, the markdown renderer, and the 188 still-unjudged rows.

Standing conditions a later wave must respect, carried forward and extended:

- **Run the full `tests/test_demo1a_*.py` set by glob, never the plan's verify list, and never hand-typed filenames.** About ten minutes, backgrounded, and never concurrent with any other pytest -- including the line-length gate, which this plan deliberately deferred until the full set had finished.
- **Wave 9 has 8 divergent scripts.** Plan 20-07's identifier check applies to every `TRACKED_DIFF` and `UNTRACKED_DIFF` row: each owes at least one backticked name findable in its own origin blob.
- **A quoted origin status now owes its label.** Any wave judging a row that carries `origin_status_fields` must write `non-authoritative` in the same rationale if it quotes the value. Wave 9's `registry/` and `other` rows include status-carrying artifacts.
- **Select a row by the property a control depends on, never by position** -- and, where a control plants a state, normalise first so position carries no property at all.
- **Prefer a delta assertion to an absolute one in a non-vacuity leg.** This plan's completeness leg was already honest at RED, with 14 named-group rows still unjudged, because it asserts on what the planting changes.
- **Write the commit ledger before the first commit**, not when the SUMMARY needs it.
- **The mutation ledger stays append-only.** Untouched by this plan; all killers green.
- **The markdown is regenerated by the same command as the record.** Any wave adding judgements must re-run the CLI or the fresh-render test goes red.
- **`judgement_review_state` stays `AGENT_AUTHORED_NOT_REVIEWED_BY_DEVELOPER`.** All 36 judgements here are agent-authored and await the developer at Phase 21's blocking contracts review. Nothing in this plan records, infers or implies that a review took place, and D7 and D8 above are the items that gate must settle.

## Self-Check: PASSED

- Both created files exist on disk; all three modified files are tracked and committed.
- All four commit hashes resolve in `git log`, and `git rev-list --count 540f54099e..HEAD` reports **4** -- the same number recorded in `actuals.commits`, measured from the base on disk (written mid-plan; deviation 5).
- The full `demo1a` set reports **291 passed, 0 failed**, read from the runner's own summary line in a file outside this repository; the run's glob expansion was captured alongside it and contains all 10 `test_demo1a_*.py` files.
- `judged_count` reads **101** and `record_status` `INCOMPLETE_JUDGEMENT` - exactly the pre-registered ladder rung for wave 8.
- All 101 named-group rows are judged; 101 rationales, 101 unique; this plan's 36 are unique among themselves with a minimum length of 702 characters.
- issued_002's `origin_status_fields` reads `{'status': 'ISSUED_ACTIVE_NOT_CONSUMED'}` with `origin_status_authority` `NON_AUTHORITATIVE`, its final state is `reference-only`, and its governing-record citations are `schemas/aa4_one_run_authorization.json` and `CLAUDE.md`.
- `git status --porcelain` is **265 lines / 258 untracked**, identical to the session baseline, so nothing of this plan's is uncommitted and no unrelated Wave 2D path was disturbed.
- `git status --porcelain -- generated/demo docs/demo` is **0 lines**.
- `refs/remotes/origin/main` still reads `ee9aa255451591e1e64c611b2ffbcb6e60e43ede`.
- Every command spelled in this document uses the bound interpreter at `./.venv/Scripts/python.exe`, checked before it was written and swept again by the phase-governance test.

---
*Phase: 20-read-only-reconciliation-of-origin-main*
*Completed: 2026-09-16*
