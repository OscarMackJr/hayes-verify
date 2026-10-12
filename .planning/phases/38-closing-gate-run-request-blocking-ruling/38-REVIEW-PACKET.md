# Phase 38 -- GATE-02 Review Packet

Prepared by an agent. It rules on nothing.

This request, the draft Scope amendment and the review packet authorize no run. CLAUDE.md Section Scope governs unamended.

The GATE-02 ruling is only a decision whether to request a new authorization. No answer starts a run, edits CLAUDE.md, changes the transport allowlist or sends the W1 request.

Hayes sets and assumes no EMS value.

No live entry exists for the demo3 layer: the Phase 37 entry wires fixture providers only (D37-12), and v5.0 added no network-capable import. Either candidate run needs build work in a later milestone before it could start.

## Already ruled and not asked again

- Start rulings Q1 to Q10: `.planning/v5.0-MILESTONE-START-RULINGS.md`, sha256 `f588b85bc377987d3d49775684e8bcfdc21e0e82aa4b8ea70c5edc2e0bd8798f`
- DESIGN-03: `.planning/phases/34-per-control-evidence-design-w1-request-blocking-design-rulin/34-CHECKPOINT-DESIGN-GATE.md`, ruling commit `01bd6f1720c168d2c11f70d1167d8592062ff710`, checkpoint sha256 `864d4a2ba9654befb3062ff3e47668f467b5d4007c9ee7f22b086948f3b4bedd`
- D36-01: `.planning/phases/36-collectors-evaluators-21-controls/36-CHECKPOINT-CRITERIA-GATE.md`, ruling commit `268fca792c965df699d1f0ba7608faec8b421757`, checkpoint sha256 `56ef7cf3d37c4c43cdab89e1188f57b3e3adbc59056411347e8d4184dcbb9cd8`
- The v4.1 consumption: `.planning/v4.1-DEMO1B-CONSUMPTION.json`, sha256 `5804471d90df0c979951f5487a355e69dbd885b4b38f9ba3f4d761d0ec803dec`. The v4.1 owner approval was for one run, is consumed, and cannot be reused.

## How the questions are asked

The eleven items are asked by the orchestrator's own AskUserQuestion in the main session, in three calls of four, four and three items. No subagent asks, relays, pre-fills, infers or records an answer. Each item is independent: nothing is inferred for one item from another. Each offers Not ruling now, which leaves the item open. No option carries a preference. On REQUEST, text typed under Other is recorded verbatim and the item stays not ruled; on every other item, text typed under Other is recorded verbatim as your answer. A ruling covers only what its question named.

## Figures carried from Phase 37

- comparison record: docs/demo3/FIXTURE_RUN_COMPARISON.json sha256 63c1234309362989051ed1f973794082ba6776960079c7b5d538fc5b08a55dcf

**Count pairs:**

| Count name | Expected from | Expected | Observed | Mark |
| --- | --- | --- | --- | --- |
| fixture_evaluable | phase_34_counts | 0 | 16 | DIFFER |
| fixture_evaluable | post_criteria_counts | 16 | 16 | AGREE |
| live_reachable | phase_34_counts | 0 | 0 | AGREE |
| live_reachable | post_criteria_counts | 0 | 0 | AGREE |

- control_total: 21
- differ_marks.against_phase_34: 18
- differ_marks.against_post_criteria: 0

**Limitations:**

- REAL_REPLY_SHAPES_UNVERIFIED_079_013: The fixture figures say nothing about real reply shapes for control 079 (files.security) and control 013 (conditions on the rulesets list).
- SUPPLIED_FIXTURES_SYNTHETIC_PLACEHOLDERS_030_052_062_075: The fixtures for controls 030, 052, 062 and 075 are synthetic placeholders.
- FIXTURE_EVALUABLE_DEPENDS_ON_TEST_ONLY_SEAM: fixture_evaluable depends on the test-only applicability seam.
- CLEAN_FIXTURE_AUTHORED_TO_RULED_VALUES_013_042: The clean fixture content for controls 013 and 042 was written to the developer-ruled criteria values (R37-P4).

**Mismatch run:**

- mismatch_run.statement: Reported beside the comparison. It does not enter either count.
- failing control EMS-CTRL-009: FIELD_VALUE_MISMATCH
- failing control EMS-CTRL-013: FIELD_VALUE_MISMATCH
- failing control EMS-CTRL-042: ARTIFACT_NOT_OBSERVED
- mismatch_run.document_sha256: 28d2da503428f01c7ca4b521e632983f4a907d55c4448321faf8ece79be43038
- mismatch_run.fixture_corpus_sha256: e57ba703c7015c6cb88681d2a0a4ad3f25d0919b7a33a8d1f98678ab0b76921f

**Inputs:**

- input package: docs/demo3/FIXTURE_RUN_PACKAGE.json sha256 94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3
- input phase_34_counts: docs/demo3/EXPECTED_COUNTS.json sha256 ae2c49c034ae17392fcb02a9d50610c31afe47d4c80b5c0d858c67f52343f46e
- input post_criteria_counts: docs/demo3/EXPECTED_COUNTS_POST_CRITERIA.json sha256 8c42d50442c146652993365d0a17957def9438c69a471d28f5202c5daaea3229
- input test_only_artifact: docs/demo3/FIXTURE_RUN_TEST_ONLY_ARTIFACT.json sha256 a11b01b23146b8552f6c4d1d34f63cc74b5206e7ed5a8d329bd41cecfff663bf

**Pre-registrations and what Phase 37 observed:**

- pre-registration phase_34_counts: docs/demo3/EXPECTED_COUNTS.json sha256 ae2c49c034ae17392fcb02a9d50610c31afe47d4c80b5c0d858c67f52343f46e; live_reachable_count 0; fixture_evaluable_count 0; observed live_reachable 0; observed fixture_evaluable 16
- pre-registration post_criteria_counts: docs/demo3/EXPECTED_COUNTS_POST_CRITERIA.json sha256 8c42d50442c146652993365d0a17957def9438c69a471d28f5202c5daaea3229; live_reachable_count 0; fixture_evaluable_count 16; observed live_reachable 0; observed fixture_evaluable 16

## § REQUEST

**Candidate runs:**

| Field | Run A | Run B |
| --- | --- | --- |
| run_id | RUN_A | RUN_B |
| label | Run A -- as things stand | Run B -- conditional on an EMS answer to W1 |
| precondition | A new authorization; nothing else changes. | EMS publishes not_applicable_rule in answer to the W1 request. Until then Run B is not requestable as a run. |
| requestable_now | true | false |
| pre_registered_live_reachable_count | 0 | 0 |
| control_total | 21 | 21 |
| outcome_known | true | false |
| expected_outcome | 21 of 21 controls refused with EMS_NOT_APPLICABLE_RULE_ABSENT; live_reachable 0 of 21. | Not known. |
| expected_reason_code | EMS_NOT_APPLICABLE_RULE_ABSENT | NOT_KNOWN |
| unknown_reason | None: the outcome is pre-registered. | The figure after an EMS answer is not known, because Hayes may not assume an EMS value. The pre-registered live_reachable count stays 0 until EMS answers. |
| fixture_evaluable_count | 16 | 16 |
| fixture_evaluable_basis | FIXTURE_EVALUABLE_DEPENDS_ON_TEST_ONLY_SEAM | FIXTURE_EVALUABLE_DEPENDS_ON_TEST_ONLY_SEAM |
| fixture_evaluable_statement | fixture_evaluable rests on the test-only applicability seam. It is not a live prediction and not an upper bound. | fixture_evaluable rests on the test-only applicability seam. It is not a live prediction and not an upper bound. |

- fixture_evaluable, apart from live_reachable: 16 of 21; basis FIXTURE_EVALUABLE_DEPENDS_ON_TEST_ONLY_SEAM. fixture_evaluable rests on the test-only applicability seam. It is not a live prediction and not an upper bound.

Two counts are stated and never merged: fixture_evaluable and live_reachable.

**List A:**

- methods: GET
- host: api.github.com
- path repository: <api_base>/repos/<owner>/<repo>
- path commit: <api_base>/repos/<owner>/<repo>/commits/<40-hex sha>
- path recursive_tree: <api_base>/repos/<owner>/<repo>/git/trees/<40-hex sha>\?recursive=1
- path blob: <api_base>/repos/<owner>/<repo>/git/blobs/<40-hex sha>
- transport file: `src/hayes_verify/demo1b_github_transport.py`, sha256 `47b45c976ae3b31bd66c49e6a5890949a2578a172c0fc064529893ec4fa0e6f0`
- List A is valid for oscarmackjr-twg/RiskMVP only: the owner and the name are inside every ruled pattern. A target naming another repository is not served by List A and needs transport work that v5.0 does not do.

**Grouping label:** AGENT INTERPRETATION OF D38-10 -- the developer can correct it. The three groups are a reading of the design record's slot source codes, not a ruling; no code is dropped.

**SERVED_BY_LIST_A:**

- REPOSITORY_BLOB_AT_PINNED_SHA (BUILT_THROUGH_LIST_A): controls EMS-CTRL-011, EMS-CTRL-017, EMS-CTRL-033, EMS-CTRL-039, EMS-CTRL-042; slots S011_CODEOWNERS_BLOB, S017_STANDARD_BLOB, S033_WORKFLOW_BLOB, S039_WORKFLOW_BLOB, S042_WORKFLOW_BLOB
  - note: Read through List A's recursive tree and blob paths at the pinned commit.

**DEVELOPER_SUPPLIED_ARTIFACT:**

- SUPPLIED_DIGEST_BOUND_ARTIFACT (NO_ENDPOINT_DEVELOPER_SUPPLIED): controls EMS-CTRL-030, EMS-CTRL-052, EMS-CTRL-062, EMS-CTRL-075; slots S030_DR_TEST_RECORD, S052_ATTRIBUTION_RECORD, S062_SCHEMA_INVENTORY, S075_EMS_SCAN_RECORD
  - note: A file the developer supplies, bound by digest; not an endpoint.

**LIST_B_NOT_BUILT:**

- GITHUB_GRAPHQL_PULL_REQUESTS (NOT_BUILT): controls EMS-CTRL-014; slots S014_PULL_REQUESTS
  - note: Concrete paths and methods are not yet designed; nothing here is taken from GitHub documentation.
  - note: Needs transport allowlist growth that v5.0 does not do.
  - note: Named exception (D38-11): this source needs a method the transport refuses today; ALLOWED_HTTP_METHODS is exactly GET. A future amendment would have to say so explicitly. It is not folded into read-only API access. Whether to allow it is not decided in Phase 38 and is not a gate item.
- GITHUB_REST_BRANCH_PROTECTION (NOT_BUILT): controls EMS-CTRL-009, EMS-CTRL-010, EMS-CTRL-011, EMS-CTRL-012; slots S009_BRANCH_PROTECTION, S010_BRANCH_PROTECTION, S011_BRANCH_PROTECTION, S012_BRANCH_PROTECTION
  - note: Concrete paths and methods are not yet designed; nothing here is taken from GitHub documentation.
  - note: Needs transport allowlist growth that v5.0 does not do.
- GITHUB_REST_COMMUNITY_PROFILE (NOT_BUILT): controls EMS-CTRL-079; slots S079_COMMUNITY_PROFILE
  - note: Concrete paths and methods are not yet designed; nothing here is taken from GitHub documentation.
  - note: Needs transport allowlist growth that v5.0 does not do.
- GITHUB_REST_DEPENDENCY_GRAPH_SBOM (NOT_BUILT): controls EMS-CTRL-021; slots S021_SBOM
  - note: Concrete paths and methods are not yet designed; nothing here is taken from GitHub documentation.
  - note: Needs transport allowlist growth that v5.0 does not do.
- GITHUB_REST_ENVIRONMENTS (NOT_BUILT): controls EMS-CTRL-039; slots S039_ENVIRONMENTS
  - note: Concrete paths and methods are not yet designed; nothing here is taken from GitHub documentation.
  - note: Needs transport allowlist growth that v5.0 does not do.
- GITHUB_REST_LICENSE (NOT_BUILT): controls EMS-CTRL-020; slots S020_LICENSE
  - note: Concrete paths and methods are not yet designed; nothing here is taken from GitHub documentation.
  - note: Needs transport allowlist growth that v5.0 does not do.
- GITHUB_REST_REPOSITORY_METADATA (NOT_BUILT): controls EMS-CTRL-015, EMS-CTRL-018, EMS-CTRL-022; slots S015_REPOSITORY_METADATA, S018_REPOSITORY_METADATA, S022_REPOSITORY_METADATA
  - note: Concrete paths and methods are not yet designed; nothing here is taken from GitHub documentation.
  - note: Needs transport allowlist growth that v5.0 does not do.
  - note: Whether List A's repository path serves this source is established by no committed record; it is not asserted either way.
- GITHUB_REST_RULESETS (NOT_BUILT): controls EMS-CTRL-013; slots S013_RULESETS
  - note: Concrete paths and methods are not yet designed; nothing here is taken from GitHub documentation.
  - note: Needs transport allowlist growth that v5.0 does not do.
- GITHUB_REST_VULNERABILITY_ALERTS (NOT_BUILT): controls EMS-CTRL-019, EMS-CTRL-022; slots S019_VULNERABILITY_ALERTS, S022_VULNERABILITY_ALERTS
  - note: Concrete paths and methods are not yet designed; nothing here is taken from GitHub documentation.
  - note: Needs transport allowlist growth that v5.0 does not do.

**Supplied-artifact controls:**

Each of these four controls needs an artifact the developer supplies.
- EMS-CTRL-030: EMS_SERVICE_EVIDENCE; NO_REAL_EXEMPLAR; SUPPLIED_DIGEST_BOUND_ARTIFACT
- EMS-CTRL-052: EMS_ORGANIZATIONAL_EVIDENCE; NO_REAL_EXEMPLAR; SUPPLIED_DIGEST_BOUND_ARTIFACT
- EMS-CTRL-062: EMS_APPLICATION_EVIDENCE; NO_REAL_EXEMPLAR; SUPPLIED_DIGEST_BOUND_ARTIFACT
- EMS-CTRL-075: EMS_EMS_EVIDENCE; NO_REAL_EXEMPLAR; SUPPLIED_DIGEST_BOUND_ARTIFACT
- SUPPLIED_FIXTURES_SYNTHETIC_PLACEHOLDERS_030_052_062_075: The fixtures for controls 030, 052, 062 and 075 are synthetic placeholders.

**Question as it will be asked:**
REQUEST (D38-01): Is a new run authorization to be requested, and for which candidate run? Run A is the run as things stand: 21 of 21 controls refused with EMS_NOT_APPLICABLE_RULE_ABSENT; live_reachable 0 of 21. Run B is conditional on an EMS answer to the W1 request and is not requestable as a run until EMS publishes its rule; its outcome is not known, and the pre-registered live_reachable count stays 0 of 21 until EMS answers. Neither run can start in v5.0: no live entry exists for the demo3 layer. No answer here starts a run, edits CLAUDE.md, changes the transport allowlist or sends the W1 request. 38-REVIEW-PACKET.md § REQUEST sets the two runs side by side. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the item stays not ruled.

## § TARGET

- label: PROPOSAL -- NOT CONFIRMED
- repository: https://github.com/oscarmackjr-twg/RiskMVP
- target_id: TARGET-riskmvp-live
- read_from acceptance_packet: `docs/demo1b/DEMO_1_ACCEPTANCE_PACKET.json`, sha256 `e35c66c50603dfc8084840b4d64bd93527f508f9a0c05134c68b933035944518`
- read_from consumption_record: `.planning/v4.1-DEMO1B-CONSUMPTION.json`, sha256 `5804471d90df0c979951f5487a355e69dbd885b4b38f9ba3f4d761d0ec803dec`
- read_from scope_amendment: `CLAUDE.md`, section `Scope amendment -- v4.1 DEMO-1B one-run acceptance`

No agent has looked up, resolved, contacted or verified this repository or this commit. A different value given at GATE-02 is recorded verbatim and unverified.

List A is valid for oscarmackjr-twg/RiskMVP only: the owner and the name are inside every ruled pattern. A target naming another repository is not served by List A and needs transport work that v5.0 does not do.

**Question as it will be asked:**
TARGET (D38-05): Which repository would a requested run target? The proposal is https://github.com/oscarmackjr-twg/RiskMVP, copied from the CLAUDE.md v4.1 Scope amendment and the v4.1 consumption record. No agent has looked it up, resolved it, contacted it or verified it. The built transport paths of List A are pinned to oscarmackjr-twg/RiskMVP; another repository is not served by List A. Another repository typed under Other is recorded verbatim and unverified. 38-REVIEW-PACKET.md § TARGET shows the sources. No option carries a preference. Text typed under Other is recorded verbatim as your answer to this item.

## § SHA

- commit: `42aa362c76980a934fbaa470e603b48c7ef4b0b7`
- pinned_on: 2026-09-27

Pinned on 2026-09-27. No agent has checked whether it is still the commit the developer would want.

**Question as it will be asked:**
SHA (D38-06): Which commit would a requested run pin? The proposal is 42aa362c76980a934fbaa470e603b48c7ef4b0b7, the only commit with a committed record behind it. It was pinned on 2026-09-27, and no agent has checked whether it is still the commit you would want. A different 40-hex SHA typed under Other is recorded verbatim and unverified. 38-REVIEW-PACKET.md § SHA shows the sources. No option carries a preference. Text typed under Other is recorded verbatim as your answer to this item.

## § OWNER

The v4.1 owner approval was for one run, is consumed, and cannot be reused.

A new owner-approval statement is asked at GATE-02, in the developer's own words, and recorded verbatim.

- slot: `<OWNER as ruled>`
- status: NOT_GIVEN

**Question as it will be asked:**
OWNER (D38-07): Do you give an owner-approval statement for the target of a requested run? The v4.1 approval was for one run, is consumed and cannot be reused, and no draft holds words of approval before you give them. A statement typed under Other is recorded verbatim; code binds it into the draft's owner slot inside the ruling record only. 38-REVIEW-PACKET.md § OWNER shows the slot. No option carries a preference. Text typed under Other is recorded verbatim as your answer to this item.

## § SCOPE

D38-13 gives three choices for the draft's wording: adopt as drafted, adopt with edits, or not adopt now. The choice to adopt with edits is given by typing the edits or the edited wording under Other; no option label carries that name.

- draft: `docs/demo3/RUN_AUTHORIZATION_DRAFT_AMENDMENT.md`, sha256 `031b91d33b1613bafb1bd09434951b62064c6611453c643f60111dd0ff3630ae`

**Quoted verbatim from docs/demo3/RUN_AUTHORIZATION_DRAFT_AMENDMENT.md (quote DRAFT):**
> **AGENT DRAFT -- NOT ADOPTED.**
>
> This text is a draft prepared by an agent for the GATE-02 checkpoint. It is not part of CLAUDE.md, no answer at GATE-02 applies it, and it authorizes no run. Applying an adopted amendment belongs to a later milestone's opening, append-only.
>
> This request, the draft Scope amendment and the review packet authorize no run. CLAUDE.md Section Scope governs unamended.
>
> Draft id: DEMO3-SCOPE-DRAFT-001
>
> Request record: docs/demo3/RUN_AUTHORIZATION_REQUEST.json sha256 7571ec3cc64d0d558117f4164a2d27a130e4756f003ce778dcac3899ff2d9cf0
>
> ## Scope amendment -- DEMO-3 one-run request (draft DEMO3-SCOPE-DRAFT-001)
>
> **Would permit, exactly once.** One run of candidate <RUN as ruled> against <TARGET as ruled> at <SHA as ruled>, owner approval evidenced by "<OWNER as ruled>", under "Full profile: 21 controls" and "All six classes".
>
> **Proposed values, not ruled.** Target https://github.com/oscarmackjr-twg/RiskMVP at 42aa362c76980a934fbaa470e603b48c7ef4b0b7. Pinned on 2026-09-27. No agent has checked whether it is still the commit the developer would want. No agent has looked up, resolved, contacted or verified this repository or this commit. A different value given at GATE-02 is recorded verbatim and unverified.
>
> **Endpoints.** Read-only GitHub API access over GET on api.github.com, limited to the built paths of List A: <api_base>/repos/<owner>/<repo>; <api_base>/repos/<owner>/<repo>/commits/<40-hex sha>; <api_base>/repos/<owner>/<repo>/git/trees/<40-hex sha>\?recursive=1; <api_base>/repos/<owner>/<repo>/git/blobs/<40-hex sha>. List A is valid for oscarmackjr-twg/RiskMVP only: the owner and the name are inside every ruled pattern. A target naming another repository is not served by List A and needs transport work that v5.0 does not do.
>
> **Not permitted by this draft.** The sources of List B are NOT BUILT: GITHUB_GRAPHQL_PULL_REQUESTS, GITHUB_REST_BRANCH_PROTECTION, GITHUB_REST_COMMUNITY_PROFILE, GITHUB_REST_DEPENDENCY_GRAPH_SBOM, GITHUB_REST_ENVIRONMENTS, GITHUB_REST_LICENSE, GITHUB_REST_REPOSITORY_METADATA, GITHUB_REST_RULESETS, GITHUB_REST_VULNERABILITY_ALERTS. A run that needed one would need its own transport work and its own wording. Named exception (D38-11): this source needs a method the transport refuses today; ALLOWED_HTTP_METHODS is exactly GET. A future amendment would have to say so explicitly. It is not folded into read-only API access. Whether to allow it is not decided in Phase 38 and is not a gate item.
>
> **Classes.** EMS_APPLICATION_EVIDENCE, EMS_EMS_EVIDENCE, EMS_ORGANIZATIONAL_EVIDENCE, EMS_PLATFORM_EVIDENCE, EMS_REPOSITORY_EVIDENCE, EMS_SERVICE_EVIDENCE. Each of these four controls needs an artifact the developer supplies. (EMS-CTRL-030, EMS-CTRL-052, EMS-CTRL-062, EMS-CTRL-075; SUPPLIED_FIXTURES_SYNTHETIC_PLACEHOLDERS_030_052_062_075.)
>
> **Pre-registered outcome.** live_reachable 0 of 21 (docs/demo3/EXPECTED_COUNTS.json, sha256 ae2c49c034ae17392fcb02a9d50610c31afe47d4c80b5c0d858c67f52343f46e) and 0 of 21 (docs/demo3/EXPECTED_COUNTS_POST_CRITERIA.json, sha256 8c42d50442c146652993365d0a17957def9438c69a471d28f5202c5daaea3229). Run A: 21 of 21 controls refused with EMS_NOT_APPLICABLE_RULE_ABSENT; live_reachable 0 of 21. Run B: Not known. The figure after an EMS answer is not known, because Hayes may not assume an EMS value. The pre-registered live_reachable count stays 0 until EMS answers. Hayes sets and assumes no EMS value.
>
> **Bounds.** Carried over from the v4.1 amendment, not newly drafted: No push, merge, workflow dispatch, binding activation, evidence promotion or target mutation. The authorization is consumed by the first run started under it, whatever its outcome. Everything else § Scope forbids stays forbidden, including any second run.
>
> **Expiry.** To be set by the developer.
>
> **Milestone.** To be set by the developer.
>
> **Who would start it.** Carried over from the v4.1 amendment, not newly drafted: The developer runs the agent-prepared command with `! <command>`, supplying the read-only credential in the developer's own environment. No agent holds the credential or starts the run, and no run starts before the blocking go/no-go checkpoint is performed by the developer.
>
> **Build work first.** No live entry exists for the demo3 layer: the Phase 37 entry wires fixture providers only (D37-12), and v5.0 added no network-capable import. Either candidate run needs build work in a later milestone before it could start.
**End of quote DRAFT.**

**Question as it will be asked:**
SCOPE (D38-13): Is the wording of the draft CLAUDE.md Scope amendment adopted? The draft is headed AGENT DRAFT -- NOT ADOPTED. No answer applies it to CLAUDE.md; applying an adopted amendment belongs to a later milestone's opening. To adopt it with edits, type the edits or the edited wording under Other. 38-REVIEW-PACKET.md § SCOPE shows the full draft. No option carries a preference. Text typed under Other is recorded verbatim as your answer to this item.

## § W1

- W1 request: `docs/demo3/W1_NOT_APPLICABLE_RULE_REQUEST.json`, sha256 `3791ab5820bfe833dd25b01fbc91d0f421142370ef11281b112ec2f09262810e`
- transmission_status: NOT_TRANSMITTED

Sending the W1 request is the developer's act; no agent sends it.

Sending it is not a precondition of the run decision.

**Question as it will be asked:**
W1 (D38-13): Will the W1 request, docs/demo3/W1_NOT_APPLICABLE_RULE_REQUEST.json, be sent to EMS? It is recorded as NOT_TRANSMITTED. Sending is your own act; no agent sends anything. This item is not a precondition of the run decision. A recipient or a condition typed under Other is recorded verbatim. 38-REVIEW-PACKET.md § W1 shows the request. No option carries a preference. Text typed under Other is recorded verbatim as your answer to this item.

## § CARRIED_RESHARD

**Quoted verbatim from .planning/phases/37-fixture-end-to-end-package/37-SUITE-RUN.md (quote RESHARD-NOTE):**
> ## Notes
>
> - All three shards are over the 3600 s re-sharding threshold (5005 s, 4443 s, 4519 s). Shard 1
>   grew by about 23 minutes from Phase 36 because every Phase 37 test file was assigned to it.
>   Re-sharding is a developer decision, open since Phase 34, and is not settled here.
> - The manifest's recorded per-shard `collected` values (1985, 1443, 1567) were not edited by any
>   plan and are well below what the shards now collect (2138, 2068, 2543). The partition test
>   checks a floor, so nothing is red; the figures are stale and belong with the re-sharding
>   decision.
> - The standalone DEMO-0 pass took between 85 and 94 minutes in this phase. It cannot be waited on
>   by an executor (600 s stream watchdog); the orchestrator ran every one.
**End of quote RESHARD-NOTE.**

**Question as it will be asked:**
CARRIED_RESHARD (D38-14): Does the open item on the 3600 s re-sharding threshold stand as it is? All three suite shards were over the threshold at the Phase 37 close, and re-sharding has been an open developer decision since Phase 34. This item is not a precondition of the run decision. An instruction typed under Other overrules it and is recorded verbatim. 38-REVIEW-PACKET.md § CARRIED_RESHARD quotes the source. No option carries a preference. Text typed under Other is recorded verbatim as your answer to this item.

## § CARRIED_CODE

**Quoted verbatim from .planning/phases/37-fixture-end-to-end-package/37-EXECUTION-RULINGS.md (quote ORCHESTRATOR-DECISIONS):**
> ## Orchestrator decisions made without a developer instruction (for the developer to overrule)
>
> - Gap plan 37-10 refuses any output whose resolved form is not a local drive-letter path, and
>   reuses the code `OUTPUT_UNDER_PROTECTED_TREE` for it. The plan-checker said the choice between
>   that and an accepted-risk row was the developer's or the orchestrator's. E4 above now records
>   the developer's instruction on its Windows-only consequence.
> - 37-07's new stdout test admits the one carriage return of a final CRLF on Windows; the launcher
>   was not changed.
> - The eight Warnings of 37-REVIEW.md were left out of the gap plan and carried as disclosed debt.
> - A Phase 37 test file was repaired at phase close (`5436f413a3`): two `with` targets renamed so
>   the v4.1 consumption-record sweep passes.
**End of quote ORCHESTRATOR-DECISIONS.**

**Question as it will be asked:**
CARRIED_CODE (D38-14): Does the orchestrator's decision in gap plan 37-10 stand, to reuse the refusal code OUTPUT_UNDER_PROTECTED_TREE for an output location that is not local? It was made without a developer instruction. This item is not a precondition of the run decision. An instruction typed under Other overrules it and is recorded verbatim. 38-REVIEW-PACKET.md § CARRIED_CODE quotes the source. No option carries a preference. Text typed under Other is recorded verbatim as your answer to this item.

## § CARRIED_CRLF

**Quoted verbatim from .planning/phases/37-fixture-end-to-end-package/37-EXECUTION-RULINGS.md (quote ORCHESTRATOR-DECISIONS):**
> ## Orchestrator decisions made without a developer instruction (for the developer to overrule)
>
> - Gap plan 37-10 refuses any output whose resolved form is not a local drive-letter path, and
>   reuses the code `OUTPUT_UNDER_PROTECTED_TREE` for it. The plan-checker said the choice between
>   that and an accepted-risk row was the developer's or the orchestrator's. E4 above now records
>   the developer's instruction on its Windows-only consequence.
> - 37-07's new stdout test admits the one carriage return of a final CRLF on Windows; the launcher
>   was not changed.
> - The eight Warnings of 37-REVIEW.md were left out of the gap plan and carried as disclosed debt.
> - A Phase 37 test file was repaired at phase close (`5436f413a3`): two `with` targets renamed so
>   the v4.1 consumption-record sweep passes.
**End of quote ORCHESTRATOR-DECISIONS.**

**Quoted verbatim from .planning/phases/37-fixture-end-to-end-package/37-REVIEW.md (quote KNOWN-ITEMS):**
> ## Known items
>
> - **Launcher stdout ends in CRLF on Windows.** Handling is acceptable. `stdout_problems` admits
>   exactly one carriage return and only in the final terminator, and has planted controls for a stray
>   one. The sealed files are written in binary mode and are LF-only. Writing through
>   `sys.stdout.buffer` would remove the special case; that is a preference, not a defect.
> - **All 21 results refused at applicability under real authority.** Confirmed as the content of the
>   golden (`['EVALUATOR_NOT_INVOKED', 'EMS_NOT_APPLICABLE_RULE_ABSENT']`). Not a defect. CR37-C2 shows
>   that code is not guaranteed to come from the real document.
> - **Clean fixture content for 013 and 042 authored to the ruled values.** Disclosed as limitation
>   `CLEAN_FIXTURE_AUTHORED_TO_RULED_VALUES_013_042`, pinned in the record and schema. I have no
>   objection to the handling.
**End of quote KNOWN-ITEMS.**

**Question as it will be asked:**
CARRIED_CRLF (D38-14): Does the orchestrator's decision in plan 37-07 stand, that the stdout test admits the one carriage return of a final CRLF on Windows and the launcher is unchanged? It was made without a developer instruction. This item is not a precondition of the run decision. An instruction typed under Other overrules it and is recorded verbatim. 38-REVIEW-PACKET.md § CARRIED_CRLF quotes the source. No option carries a preference. Text typed under Other is recorded verbatim as your answer to this item.

## § CARRIED_WARNINGS

**Quoted verbatim from .planning/phases/37-fixture-end-to-end-package/37-EXECUTION-RULINGS.md (quote ORCHESTRATOR-DECISIONS):**
> ## Orchestrator decisions made without a developer instruction (for the developer to overrule)
>
> - Gap plan 37-10 refuses any output whose resolved form is not a local drive-letter path, and
>   reuses the code `OUTPUT_UNDER_PROTECTED_TREE` for it. The plan-checker said the choice between
>   that and an accepted-risk row was the developer's or the orchestrator's. E4 above now records
>   the developer's instruction on its Windows-only consequence.
> - 37-07's new stdout test admits the one carriage return of a final CRLF on Windows; the launcher
>   was not changed.
> - The eight Warnings of 37-REVIEW.md were left out of the gap plan and carried as disclosed debt.
> - A Phase 37 test file was repaired at phase close (`5436f413a3`): two `with` targets renamed so
>   the v4.1 consumption-record sweep passes.
**End of quote ORCHESTRATOR-DECISIONS.**

Eight Warnings of 37-REVIEW.md were carried as disclosed debt. The CARRIED_WARNINGS question names seven of them, every one other than CR37-W7, whose rule plan 38-01 tightened.

- CR37-W1: `seal_document` has no location check, and `run_fixture` does not re-check before the write
- CR37-W2: A package is sealed over an acquisition run that was refused
- CR37-W3: The slot-naming check and the collector disagree on a case-variant `slot_id`
- CR37-W4: Several inputs leave as a bare exception, not a refusal code
- CR37-W5: The schema that enforces stamp discipline is whatever the caller's root holds
- CR37-W6: `Path.is_junction` does not exist on a supported interpreter
- CR37-W7: The comparison counts a result stopped at applicability as `live_reachable`
- CR37-W8: The launcher's protected-tree refusal has no test

**Quoted verbatim from .planning/phases/37-fixture-end-to-end-package/37-REVIEW.md (quote CR37-W7):**
> ### CR37-W7: The comparison counts a result stopped at applicability as `live_reachable`
>
> **File:** `tests/demo3_fixture_run_comparison_builder.py:171-178`
> **Reproduced:** yes
>
> **Issue:** D37-13 defines `live_reachable` as a result that got past applicability under EMS
> authority. `observed_reason` infers that from the absence of one code, `EVALUATOR_NOT_INVOKED`. Three
> of the four applicability stops do not carry that code, and neither does the misbound stop
> (evaluators lines 363-375, 1021-1025):
>
> ```
>   rule absent (expected content)   codes=['EVALUATOR_NOT_INVOKED', 'EMS_NOT_APPLICABLE_RULE_ABSENT'] ... -> {'value': False, ...}
>   malformed, stamped               codes=['APPLICABILITY_RECORD_MALFORMED'] source=EMS_AUTHORITY -> {'value': True, 'reason': 'APPLICABILITY_RECORD_MALFORMED'}
>   misbound, stamped                codes=['APPLICABILITY_RECORD_MALFORMED'] source=EMS_AUTHORITY -> {'value': True, ...}
>   extra key, stamped               codes=['APPLICABILITY_RECORD_MALFORMED'] source=EMS_AUTHORITY -> {'value': True, ...}
> ```
>
> Such a result can reach a sealed package: probe 1 built one
> (`misbound record under EMS stamp -> DEMO3_FIXTURE_RUN_PACKAGE EMS_AUTHORITY UNSUPPORTED ['APPLICABILITY_RECORD_MALFORMED']`).
> Today the error is in the safe direction, because the expectation is 0 and any over-count trips the
> D37-14 halt. The rule itself is wrong, and Phase 38 inherits it. The rule's test table
> (`test_demo3_fixture_run_comparison.py:259-293`) has no row for an applicability stop without that
> code, and `_planted_sources` (line 157) encodes the same inference.
>
> **Fix:** count a result as reached only when the stamp is `EMS_AUTHORITY` and no code is a member of
> `evaluators.APPLICABILITY_CODES`. Add the three rows above to the table.
**End of quote CR37-W7.**

Plan 38-01 tightened the rule CR37-W7 describes, at commit a20fab42f41f9c2e47c26690ba0f03828361bbc0. The CARRIED_WARNINGS question names the seven others.

**Question as it will be asked:**
CARRIED_WARNINGS (D38-14): Does the orchestrator's decision stand, to leave the Warnings of 37-REVIEW.md out of the Phase 37 gap plan and carry them as disclosed debt? Eight were carried, CR37-W1 to CR37-W8. Plan 38-01 tightened the rule CR37-W7 describes, at commit a20fab42f4, so this question names only the seven others: CR37-W1, CR37-W2, CR37-W3, CR37-W4, CR37-W5, CR37-W6 and CR37-W8. It was made without a developer instruction. This item is not a precondition of the run decision. An instruction typed under Other overrules it and is recorded verbatim. 38-REVIEW-PACKET.md § CARRIED_WARNINGS quotes the source. No option carries a preference. Text typed under Other is recorded verbatim as your answer to this item.

## § CARRIED_REPAIR

**Quoted verbatim from .planning/phases/37-fixture-end-to-end-package/37-EXECUTION-RULINGS.md (quote ORCHESTRATOR-DECISIONS):**
> ## Orchestrator decisions made without a developer instruction (for the developer to overrule)
>
> - Gap plan 37-10 refuses any output whose resolved form is not a local drive-letter path, and
>   reuses the code `OUTPUT_UNDER_PROTECTED_TREE` for it. The plan-checker said the choice between
>   that and an accepted-risk row was the developer's or the orchestrator's. E4 above now records
>   the developer's instruction on its Windows-only consequence.
> - 37-07's new stdout test admits the one carriage return of a final CRLF on Windows; the launcher
>   was not changed.
> - The eight Warnings of 37-REVIEW.md were left out of the gap plan and carried as disclosed debt.
> - A Phase 37 test file was repaired at phase close (`5436f413a3`): two `with` targets renamed so
>   the v4.1 consumption-record sweep passes.
**End of quote ORCHESTRATOR-DECISIONS.**

**Quoted verbatim from .planning/phases/37-fixture-end-to-end-package/37-SUITE-RUN.md (quote REPAIR-NOTE):**
> ## Earlier runs in this phase, superseded
>
> - **First round, before the code review.** Shard 1 at `3e5b71bba1`: `5 failed, 2120 passed in
>   4859.67s`. Shard 2 at `3e5b71bba1`: `3 failed, 2064 passed, 1 skipped in 4344.65s`; the third
>   failure was new and was a Phase 37 regression,
>   `tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record`,
>   repaired at `5436f413a3` (ledger, "Phase close -- shard 2 exposed a Phase 37 regression").
>   Shard 2 again at `5436f413a3`: `2 failed, 2065 passed, 1 skipped in 4415.37s`. Shard 3 at
>   `5436f413a3`: `4 failed, 2539 passed in 4440.34s`. DEMO-0 at `5436f413a3`:
>   `2 failed, 1117 passed in 5653.21s`.
> - **A shard 1 run at `f0bc355a63`** was stopped by the orchestrator after about twenty minutes so
>   that the CR37G-W2 test could be added and all shards read at one commit. It has no summary line
>   and is not a result. No process, modified file or dangling link was left.
> - **DEMO-0 passes during execution**, each `2 failed, 1117 passed`, the same two ids: at
>   `a7d70c6687` after the entry module (5087.20 s) and at `bf11aaf815` after the launcher
>   (5113.29 s). The 37-04 executor's own run was cut off by the stream watchdog and is not a result.
**End of quote REPAIR-NOTE.**

**Question as it will be asked:**
CARRIED_REPAIR (D38-14): Does the orchestrator's decision stand, to repair a Phase 37 test file at phase close, commit 5436f413a3, by renaming two with-targets so that the v4.1 consumption-record sweep passes? It was made without a developer instruction. This item is not a precondition of the run decision. An instruction typed under Other overrules it and is recorded verbatim. 38-REVIEW-PACKET.md § CARRIED_REPAIR quotes the source. No option carries a preference. Text typed under Other is recorded verbatim as your answer to this item.

## Weaknesses that bear on a live run (D38-16)

Each passage below is quoted from the committed phase record named above it. No assessment is added. The rest of the milestone's disclosed debt is not reproduced here.

| Audit id | Record |
| --- | --- |
| G2 | CR37-W2 |
| G3 | CR37-W7 |
| G5 | the replace-ref items of 37-10-SUMMARY.md and CR37G-I3 |
| G7 | CR37-W3 |

### WEAKNESS_G2

**Quoted verbatim from .planning/phases/37-fixture-end-to-end-package/37-REVIEW.md (quote CR37-W2):**
> ### CR37-W2: A package is sealed over an acquisition run that was refused
>
> **File:** `src/hayes_verify/demo3_fixture_run.py:226-231`, `:178-181`, `:533-538`
> **Reproduced:** yes
>
> **Issue:** `_manifest_shape_usable` requires each minimum count to be an `int` and nothing more.
> Acquisition requires at least 1 and otherwise refuses the whole run
> (`EVIDENCE_MINIMUM_COUNTS_UNUSABLE`). The entry never reads `acquisition_output["run"]`, and
> `observation_binding_problems` is trivially clean when every class is empty. So the run completes:
>
> ```
> zero ems run_fixture: completed kind=DEMO3_FIXTURE_RUN_PACKAGE {'run': ('RUN_REFUSED', 'EVIDENCE_MINIMUM_COUNTS_UNUSABLE'), 'statuses': ['CLASS_NOT_WALKED_RUN_REFUSED']} files: ['FIXTURE_RUN_PACKAGE.json']
> negative ems run_fixture: completed kind=DEMO3_FIXTURE_RUN_PACKAGE {... 'RUN_REFUSED' ...} files: ['FIXTURE_RUN_PACKAGE.json']
> ```
>
> The same shape exists on the bound inputs: `_read_bound_inputs` checks that `rows` is a list, so an
> empty `rows` passes, the profile is unusable, the run is refused, and a document is still returned
> (`design rows empty list: completed`). Under real authority nothing in the package shows it, because
> every result stops at applicability before evidence is read; the only trace is a different
> `fixture_corpus_sha256`. `FIXTURE_MANIFEST_UNUSABLE` and `BOUND_INPUT_UNREADABLE` both answered
> "fine" for an input the next layer rejects outright.
>
> **Fix:** add a chain position after acquisition that refuses unless
> `acquisition_output["run"]["state"]` is the accepted state (read the constant from the acquisition
> module), with its own code, driver and leg. Tighten the manifest check to `value >= 1`, and require
> `rows` to hold exactly the 21 bound control ids.
**End of quote CR37-W2.**

### WEAKNESS_G5

**Quoted verbatim from .planning/phases/37-fixture-end-to-end-package/37-10-SUMMARY.md (quote G5-CARRIED):**
> ## Carried for the developer
>
> 1. The certified reader honours replace refs for every caller. The launcher is protected; the
>    `demo1a_*` and `demo1b_*` callers of the same reader are as they were. Whether
>    `core.useReplaceRefs=false` joins `GIT_CONFIG_OVERRIDES` is a developer ruling on a certified file,
>    which this plan did not edit. The CR37-C2 root cause therefore remains for every other caller.
> 2. A repository with refs/replace/<pin> pointing at a commit whose tree holds the genuine bound blob at the authority path passes both checks, so a repository that does not hold the pin is still accepted in that one case; only the blob id and the blob bytes reach a record, so the package is byte-identical to the golden.
>    The launcher does not re-hash the commit or tree objects. Repository D shows the package equals the
>    golden.
> 3. The verification read happens after the resolver's reads. A replace ref added and removed between
>    them by someone with write access to the EMS checkout during the run is not detected.
**End of quote G5-CARRIED.**

**Quoted verbatim from .planning/phases/37-fixture-end-to-end-package/37-REVIEW-GAP.md (quote CR37G-I3):**
> ### CR37G-I3: the forged repositories all answer for the pin through a replace ref
>
> **File:** `tests/test_demo3_fixture_run_launcher.py:799-838`
> **Issue:** repositories A, B, C and D use `refs/replace/<pin>`. That is not the only way a
> repository can answer for an object id it does not hold. Probe: a zlib-valid loose object file
> stored under the bound blob id with other content is returned by the certified reader unverified,
> with no replace ref anywhere:
>
> ```
> reader over a mislabelled loose object returned b'{"forged": true}\n' (git did not refuse)
> mislabelled loose object under the bound id  False  (0.03 s)
> ```
>
> The content check refuses it, so this is not a hole: both launcher checks are independent of the
> mechanism. It is recorded because the tests would not notice a future change that special-cased
> replace refs (for example, a later fix at the reader that sets `core.useReplaceRefs=false` and then
> drops the launcher's re-hash as redundant).
> **Fix:** one more repository in the fixture (a mislabelled loose object under the bound id, tree
> naming the bound id), expected halves `(True, False)`.
**End of quote CR37G-I3.**

### WEAKNESS_G7

**Quoted verbatim from .planning/phases/37-fixture-end-to-end-package/37-REVIEW.md (quote CR37-W3):**
> ### CR37-W3: The slot-naming check and the collector disagree on a case-variant `slot_id`
>
> **File:** `src/hayes_verify/demo3_fixture_run.py:286-303`;
> test `tests/test_demo3_fixture_run_entry.py:514-541`
> **Reproduced:** yes
>
> **Issue:** The entry lower-cases both sides (`named == {slot_id.lower()}`). The collector compares the
> design slot id exactly (`named_slots == {slot_id}`, collectors line 457) and selects injected content
> by exact slot id. A manifest whose `slot_id` is `s009_branch_protection` passes D37-06 and is then
> unbound in the collector:
>
> ```
> manifest slot_id: s009_branch_protection source: fixture:synthetic/s009_branch_protection/EV-0001
> entry.source_slot_problems: []
> collectors._slot_is_bound(manifest slot_id): False
> build_document completed; 009: UNSUPPORTED ['EVIDENCE_MISSING']
> ```
>
> The control fails closed, so this is not a fail-open. It is the check D37-06 was written to make
> (refuse the run when a record does not name its own slot) answering "fine" where the collector says
> otherwise. Every other `source` shape I tried agreed with the collector: non-string, `None`, list,
> upper-case prefix, backslash separators, slot twice, slot only, empty after the prefix.
>
> The agreement loop in the test varies `source` five ways but always takes `slot_id` from the clean
> manifest and always calls the collector with that same value, so it cannot see this.
>
> **Fix:** require `slot_id` to be a design slot id exactly (`slot_id in design_ids_exact`) before the
> case-insensitive segment comparison, and add a case-variant `slot_id` row to the agreement loop.
**End of quote CR37-W3.**

### WEAKNESS_W1

**Quoted verbatim from .planning/phases/37-fixture-end-to-end-package/37-REVIEW-GAP.md (quote CR37G-W1):**
> ### CR37G-W1: the network rule refuses every output location on a platform without drive letters
>
> **File:** `src/hayes_verify/demo3_fixture_run.py:619-624` (called at `:643`)
> **Severity:** Warning (a false refusal, never an acceptance; not disclosed)
> **Reproduced:** the rule, yes, by simulation; the platform itself, no (reasoned from reading).
>
> **Issue:** `_resolved_location_is_not_local` returns `False` only when the resolved path's `drive`
> is one ASCII letter and a colon. On POSIX every `Path.drive` is the empty string, so the function
> returns `True` for every path and `_output_outside_protected_trees` returns `False` for every
> output. Before plan 37-10 the entry had no platform dependence in this predicate. After it,
> `output_refusal` and `run_fixture` refuse every location with `OUTPUT_UNDER_PROTECTED_TREE` on Linux
> and macOS.
>
> Probe (the writer's resolution rebound in memory to return a POSIX absolute path):
>
> ```
> --- POSIX shape of the network rule (a drive-less resolved form)
> rule for a POSIX absolute path: True
> ```
>
> **Failure scenario:** `.github/workflows/ci.yml:10,18` and `.github/workflows/validate.yml:14,35`
> run `pytest -q` on `ubuntu-latest`. Every Phase 37 test that seals a document (goldens, replay,
> end to end, the seal tests' own controls that expect `completed+changed`) would fail there on its
> first `run_fixture` call. I did not determine how much of the Phase 37 suite was already red on
> Linux before this plan (the junction helpers import `_winapi`, and the launcher tests need the
> sibling checkout), so the size of the regression is not measured; what is certain is that the
> shipped function went from portable to Windows-only. T-37-108 accepts three false refusals and
> this is not among them; the plan's "a form with no drive at all" was written about a stripped
> volume-GUID string.
>
> **Fix:** either decide it and write it down (add the platform to T-37-108 and to § Carried for the
> developer, and state in the module docstring that the entry requires Windows), or make the rule
> platform-aware, for example:
>
> ```python
> def _resolved_location_is_not_local(output_directory: Path) -> bool:
>     resolved = writer._normalised(Path(output_directory))
>     if not isinstance(resolved, PureWindowsPath):
>         return False  # no share namespace in the path text; identity and text decide
>     drive = resolved.drive
>     return not (len(drive) == 2 and drive[1] == ":" and drive[0].isascii() and drive[0].isalpha())
> ```
>
> The second form needs its own leg and a ruling, because a POSIX network mount then relies on
> identity alone. Recording the Windows-only requirement is the smaller change.
**End of quote CR37G-W1.**

**Quoted verbatim from .planning/phases/37-fixture-end-to-end-package/37-EXECUTION-RULINGS.md (quote E4):**
> ## E4 -- the two Warnings of the re-review
>
> **Context (orchestrator report):** the re-review of the 37-10 fix (37-REVIEW-GAP.md) returned 0
> Critical, 2 Warning, 4 Info. CR37G-W1: the not-local rule, an orchestrator design decision made
> during gap planning, accepts only a drive letter and a colon, so the entry refuses every output on
> a platform without drive letters, and the repository has two workflows that run the suite on
> `ubuntu-latest`. CR37G-W2: the zero-index refusal at a walked location has no test that kills it.
> The orchestrator said W1 was the developer's to rule on (record a Windows-only requirement, or
> make the rule platform-aware in a follow-up plan) and that W2 was a cheap test-only change.
>
> **Developer (verbatim):** "fix W2 now, carry W1 as Windows-only"
>
> **Covers:** closing CR37G-W2 before the phase closes (done as one additive test; see the ledger
> for what was and was not observed), and carrying CR37G-W1 as a recorded Windows-only requirement
> of the fixture entry and launcher. It does not rule on the other carried items: the eight
> Warnings and ten Info findings of 37-REVIEW.md, CR37G-I1..I4, the replace-ref behaviour of the
> certified git reader, the misnamed refusal code for a not-local output, or the 3600 s re-sharding
> threshold. Those stay open with the developer.
**End of quote E4.**

### WEAKNESS_FAILURES

**Quoted verbatim from .planning/phases/37-fixture-end-to-end-package/37-SUITE-RUN.md (quote SUITE-RESULTS):**
> ## Results
>
> | Shard | Files | Final summary line |
> |---|---|---|
> | 1 | 69 | `5 failed, 2133 passed in 5005.10s (1:23:25)` |
> | 2 | 77 | `2 failed, 2065 passed, 1 skipped in 4443.30s (1:14:03)` |
> | 3 | 77 | `4 failed, 2539 passed in 4518.79s (1:15:18)` |
>
> Totals: 11 failed, 6737 passed, 1 skipped = 6749.
>
> Against Phase 36's phase-close run (`36-SUITE-RUN.md`: 5/1980/0, 2/2065/1, 4/2539/0): shards 2 and
> 3 have the same counts; shard 1 has the same five failures and 153 more passed tests, which is the
> Phase 37 test set (ten new `tests/test_demo3_fixture_run_*.py` files, all assigned to shard 1).
>
> The final `tests/test_demo0_*.py` pass, standalone, at the same commit:
> `2 failed, 1117 passed in 5322.00s (1:28:41)`.
**End of quote SUITE-RESULTS.**

**Quoted verbatim from .planning/phases/37-fixture-end-to-end-package/37-SUITE-RUN.md (quote KNOWN-FAILURES):**
> ## Failed ids, by id
>
> The nine known failures (33-RESEARCH.md § Nine known failures), all present, none new:
>
> - `tests/test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest`
> - `tests/test_demo1a_readonly_proof.py::test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch`
> - `tests/test_demo1a_readonly_proof.py::test_the_layers_hold_together_and_cover_what_they_claim`
> - `tests/test_demo1a_readonly_proof.py::test_no_reflog_identity_enters_the_record`
> - `tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries`
> - `tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build`
> - `tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module`
> - `tests/test_demo1a_certification_replay.py::test_each_golden_replays_through_the_entry_point_and_reproduces`
> - `tests/test_demo1a_certification_replay.py::test_main_exits_non_zero_under_a_shadowed_hayes_verify`
>
> The two S13 timeouts, covered by the developer's ruling of 2026-10-05, "Record and continue
> (Recommended)". They failed in shard 3 and in the standalone DEMO-0 pass, and in every DEMO-0 pass
> of this phase:
>
> - `tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist`
> - `tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected`
>
> No other id failed. No Phase 37 test failed.
**End of quote KNOWN-FAILURES.**

## Questions as they will be asked

### Call 1

#### REQUEST

- Header: Request
- Question: REQUEST (D38-01): Is a new run authorization to be requested, and for which candidate run? Run A is the run as things stand: 21 of 21 controls refused with EMS_NOT_APPLICABLE_RULE_ABSENT; live_reachable 0 of 21. Run B is conditional on an EMS answer to the W1 request and is not requestable as a run until EMS publishes its rule; its outcome is not known, and the pre-registered live_reachable count stays 0 of 21 until EMS answers. Neither run can start in v5.0: no live entry exists for the demo3 layer. No answer here starts a run, edits CLAUDE.md, changes the transport allowlist or sends the W1 request. 38-REVIEW-PACKET.md § REQUEST sets the two runs side by side. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the item stays not ruled.
- Options offered, in order:
  - `Run A`: Recorded as a decision to request a new authorization for Run A. No run follows from it in v5.0.
  - `Run B`: Recorded as a decision to request a new authorization for Run B, which is not requestable as a run until EMS answers W1. No run follows from it in v5.0.
  - `Neither run`: Recorded as a ruling that no new authorization is requested. It opens no gap plan.
  - `Not ruling now`: REQUEST is recorded as NOT_RULED and listed open.

#### TARGET

- Header: Target
- Question: TARGET (D38-05): Which repository would a requested run target? The proposal is https://github.com/oscarmackjr-twg/RiskMVP, copied from the CLAUDE.md v4.1 Scope amendment and the v4.1 consumption record. No agent has looked it up, resolved it, contacted it or verified it. The built transport paths of List A are pinned to oscarmackjr-twg/RiskMVP; another repository is not served by List A. Another repository typed under Other is recorded verbatim and unverified. 38-REVIEW-PACKET.md § TARGET shows the sources. No option carries a preference. Text typed under Other is recorded verbatim as your answer to this item.
- Options offered, in order:
  - `Confirm the proposal`: The proposed repository is recorded as confirmed by you. It stays unverified by any agent.
  - `Not ruling now`: TARGET is recorded as NOT_RULED and listed open.

#### SHA

- Header: Commit SHA
- Question: SHA (D38-06): Which commit would a requested run pin? The proposal is 42aa362c76980a934fbaa470e603b48c7ef4b0b7, the only commit with a committed record behind it. It was pinned on 2026-09-27, and no agent has checked whether it is still the commit you would want. A different 40-hex SHA typed under Other is recorded verbatim and unverified. 38-REVIEW-PACKET.md § SHA shows the sources. No option carries a preference. Text typed under Other is recorded verbatim as your answer to this item.
- Options offered, in order:
  - `Confirm the proposal`: The proposed commit is recorded as confirmed by you. It stays unverified by any agent.
  - `Not ruling now`: SHA is recorded as NOT_RULED and listed open.

#### OWNER

- Header: Owner
- Question: OWNER (D38-07): Do you give an owner-approval statement for the target of a requested run? The v4.1 approval was for one run, is consumed and cannot be reused, and no draft holds words of approval before you give them. A statement typed under Other is recorded verbatim; code binds it into the draft's owner slot inside the ruling record only. 38-REVIEW-PACKET.md § OWNER shows the slot. No option carries a preference. Text typed under Other is recorded verbatim as your answer to this item.
- Options offered, in order:
  - `Decline to give approval`: Recorded as a ruling that you give no owner approval. The draft's owner slot stays unbound.
  - `Not ruling now`: OWNER is recorded as NOT_RULED and listed open.

### Call 2

#### SCOPE

- Header: Scope draft
- Question: SCOPE (D38-13): Is the wording of the draft CLAUDE.md Scope amendment adopted? The draft is headed AGENT DRAFT -- NOT ADOPTED. No answer applies it to CLAUDE.md; applying an adopted amendment belongs to a later milestone's opening. To adopt it with edits, type the edits or the edited wording under Other. 38-REVIEW-PACKET.md § SCOPE shows the full draft. No option carries a preference. Text typed under Other is recorded verbatim as your answer to this item.
- Options offered, in order:
  - `Adopt as drafted`: The draft's wording is recorded as adopted as drafted. CLAUDE.md is not edited in v5.0.
  - `Do not adopt now`: The draft's wording is recorded as not adopted.
  - `Not ruling now`: SCOPE is recorded as NOT_RULED and listed open.

#### W1

- Header: W1 request
- Question: W1 (D38-13): Will the W1 request, docs/demo3/W1_NOT_APPLICABLE_RULE_REQUEST.json, be sent to EMS? It is recorded as NOT_TRANSMITTED. Sending is your own act; no agent sends anything. This item is not a precondition of the run decision. A recipient or a condition typed under Other is recorded verbatim. 38-REVIEW-PACKET.md § W1 shows the request. No option carries a preference. Text typed under Other is recorded verbatim as your answer to this item.
- Options offered, in order:
  - `I will send it`: Recorded as your decision to send the W1 request yourself, with no recipient named. No agent sends it.
  - `Do not send`: Recorded as your decision not to send the W1 request now. It stays NOT_TRANSMITTED.
  - `Not ruling now`: W1 is recorded as NOT_RULED and listed open.

#### CARRIED_RESHARD

- Header: Re-sharding
- Question: CARRIED_RESHARD (D38-14): Does the open item on the 3600 s re-sharding threshold stand as it is? All three suite shards were over the threshold at the Phase 37 close, and re-sharding has been an open developer decision since Phase 34. This item is not a precondition of the run decision. An instruction typed under Other overrules it and is recorded verbatim. 38-REVIEW-PACKET.md § CARRIED_RESHARD quotes the source. No option carries a preference. Text typed under Other is recorded verbatim as your answer to this item.
- Options offered, in order:
  - `Let stand`: CARRIED_RESHARD is recorded as let stand.
  - `Not ruling now`: CARRIED_RESHARD is recorded as NOT_RULED and listed open.

#### CARRIED_CODE

- Header: Output code
- Question: CARRIED_CODE (D38-14): Does the orchestrator's decision in gap plan 37-10 stand, to reuse the refusal code OUTPUT_UNDER_PROTECTED_TREE for an output location that is not local? It was made without a developer instruction. This item is not a precondition of the run decision. An instruction typed under Other overrules it and is recorded verbatim. 38-REVIEW-PACKET.md § CARRIED_CODE quotes the source. No option carries a preference. Text typed under Other is recorded verbatim as your answer to this item.
- Options offered, in order:
  - `Let stand`: CARRIED_CODE is recorded as let stand.
  - `Not ruling now`: CARRIED_CODE is recorded as NOT_RULED and listed open.

### Call 3

#### CARRIED_CRLF

- Header: CRLF stdout
- Question: CARRIED_CRLF (D38-14): Does the orchestrator's decision in plan 37-07 stand, that the stdout test admits the one carriage return of a final CRLF on Windows and the launcher is unchanged? It was made without a developer instruction. This item is not a precondition of the run decision. An instruction typed under Other overrules it and is recorded verbatim. 38-REVIEW-PACKET.md § CARRIED_CRLF quotes the source. No option carries a preference. Text typed under Other is recorded verbatim as your answer to this item.
- Options offered, in order:
  - `Let stand`: CARRIED_CRLF is recorded as let stand.
  - `Not ruling now`: CARRIED_CRLF is recorded as NOT_RULED and listed open.

#### CARRIED_WARNINGS

- Header: Warnings
- Question: CARRIED_WARNINGS (D38-14): Does the orchestrator's decision stand, to leave the Warnings of 37-REVIEW.md out of the Phase 37 gap plan and carry them as disclosed debt? Eight were carried, CR37-W1 to CR37-W8. Plan 38-01 tightened the rule CR37-W7 describes, at commit a20fab42f4, so this question names only the seven others: CR37-W1, CR37-W2, CR37-W3, CR37-W4, CR37-W5, CR37-W6 and CR37-W8. It was made without a developer instruction. This item is not a precondition of the run decision. An instruction typed under Other overrules it and is recorded verbatim. 38-REVIEW-PACKET.md § CARRIED_WARNINGS quotes the source. No option carries a preference. Text typed under Other is recorded verbatim as your answer to this item.
- Options offered, in order:
  - `Let stand`: CARRIED_WARNINGS is recorded as let stand.
  - `Not ruling now`: CARRIED_WARNINGS is recorded as NOT_RULED and listed open.

#### CARRIED_REPAIR

- Header: Test repair
- Question: CARRIED_REPAIR (D38-14): Does the orchestrator's decision stand, to repair a Phase 37 test file at phase close, commit 5436f413a3, by renaming two with-targets so that the v4.1 consumption-record sweep passes? It was made without a developer instruction. This item is not a precondition of the run decision. An instruction typed under Other overrules it and is recorded verbatim. 38-REVIEW-PACKET.md § CARRIED_REPAIR quotes the source. No option carries a preference. Text typed under Other is recorded verbatim as your answer to this item.
- Options offered, in order:
  - `Let stand`: CARRIED_REPAIR is recorded as let stand.
  - `Not ruling now`: CARRIED_REPAIR is recorded as NOT_RULED and listed open.
