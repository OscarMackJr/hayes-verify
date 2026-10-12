# Run-authorization request DEMO3-RUN-REQUEST-001

**Authorization status:** NO_RUN_AUTHORIZED

This request, the draft Scope amendment and the review packet authorize no run. CLAUDE.md Section Scope governs unamended.

The GATE-02 ruling is only a decision whether to request a new authorization. No answer starts a run, edits CLAUDE.md, changes the transport allowlist or sends the W1 request.

Hayes sets and assumes no EMS value.

No live entry exists for the demo3 layer: the Phase 37 entry wires fixture providers only (D37-12), and v5.0 added no network-capable import. Either candidate run needs build work in a later milestone before it could start.

Two counts are stated and never merged: fixture_evaluable and live_reachable.

## Candidate runs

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

## Pre-registered and observed counts

| Pre-registration | Path | sha256 | live_reachable | fixture_evaluable |
| --- | --- | --- | --- | --- |
| Phase 34 | docs/demo3/EXPECTED_COUNTS.json | ae2c49c034ae17392fcb02a9d50610c31afe47d4c80b5c0d858c67f52343f46e | 0 | 0 |
| Post-criteria | docs/demo3/EXPECTED_COUNTS_POST_CRITERIA.json | 8c42d50442c146652993365d0a17957def9438c69a471d28f5202c5daaea3229 | 0 | 16 |

live_reachable reasons, Phase 34: EMS_NOT_APPLICABLE_RULE_ABSENT 21
live_reachable reasons, Post-criteria: EMS_NOT_APPLICABLE_RULE_ABSENT 21

Observed record: docs/demo3/FIXTURE_RUN_COMPARISON.json
Observed sha256: 63c1234309362989051ed1f973794082ba6776960079c7b5d538fc5b08a55dcf
Observed control total: 21

| Count | Expected from | Expected | Observed | Mark |
| --- | --- | --- | --- | --- |
| fixture_evaluable | phase_34_counts | 0 | 16 | DIFFER |
| fixture_evaluable | post_criteria_counts | 16 | 16 | AGREE |
| live_reachable | phase_34_counts | 0 | 0 | AGREE |
| live_reachable | post_criteria_counts | 0 | 0 | AGREE |

DIFFER marks against Phase 34: 18
DIFFER marks against post-criteria: 0

Golden: docs/demo3/FIXTURE_RUN_PACKAGE.json sha256 94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3
Golden: docs/demo3/FIXTURE_RUN_TEST_ONLY_ARTIFACT.json sha256 a11b01b23146b8552f6c4d1d34f63cc74b5206e7ed5a8d329bd41cecfff663bf

## Target proposal

Label: PROPOSAL -- NOT CONFIRMED
Repository: https://github.com/oscarmackjr-twg/RiskMVP
Commit: 42aa362c76980a934fbaa470e603b48c7ef4b0b7
Target id: TARGET-riskmvp-live
Repository owner: oscarmackjr-twg
Repository name: RiskMVP
Pinned on: 2026-09-27

Pinned on 2026-09-27. No agent has checked whether it is still the commit the developer would want.

No agent has looked up, resolved, contacted or verified this repository or this commit. A different value given at GATE-02 is recorded verbatim and unverified.

List A is valid for oscarmackjr-twg/RiskMVP only: the owner and the name are inside every ruled pattern. A target naming another repository is not served by List A and needs transport work that v5.0 does not do.

Read from: .planning/v4.1-DEMO1B-CONSUMPTION.json sha256 5804471d90df0c979951f5487a355e69dbd885b4b38f9ba3f4d761d0ec803dec
Read from: docs/demo1b/DEMO_1_ACCEPTANCE_PACKET.json sha256 e35c66c50603dfc8084840b4d64bd93527f508f9a0c05134c68b933035944518
Read from: CLAUDE.md, section Scope amendment -- v4.1 DEMO-1B one-run acceptance

## Owner approval

Status: NOT_GIVEN
Slot: <OWNER as ruled>

The v4.1 owner approval was for one run, is consumed, and cannot be reused.

A new owner-approval statement is asked at GATE-02, in the developer's own words, and recorded verbatim.

## Profile and classes

Profile: Full profile: 21 controls
Classes: All six classes
Profile file: docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json sha256 347364b827a0f602e21da5c73691f7904d27c5ff82416c8fcc8e655f7a679d74
Control ids (21): EMS-CTRL-009, EMS-CTRL-010, EMS-CTRL-011, EMS-CTRL-012, EMS-CTRL-013, EMS-CTRL-014, EMS-CTRL-015, EMS-CTRL-017, EMS-CTRL-018, EMS-CTRL-019, EMS-CTRL-020, EMS-CTRL-021, EMS-CTRL-022, EMS-CTRL-030, EMS-CTRL-033, EMS-CTRL-039, EMS-CTRL-042, EMS-CTRL-052, EMS-CTRL-062, EMS-CTRL-075, EMS-CTRL-079

| Class | Controls |
| --- | --- |
| EMS_APPLICATION_EVIDENCE | 1 |
| EMS_EMS_EVIDENCE | 1 |
| EMS_ORGANIZATIONAL_EVIDENCE | 1 |
| EMS_PLATFORM_EVIDENCE | 2 |
| EMS_REPOSITORY_EVIDENCE | 15 |
| EMS_SERVICE_EVIDENCE | 1 |

Each of these four controls needs an artifact the developer supplies.

| Control | Row class | Source code | Shape basis |
| --- | --- | --- | --- |
| EMS-CTRL-030 | EMS_SERVICE_EVIDENCE | SUPPLIED_DIGEST_BOUND_ARTIFACT | NO_REAL_EXEMPLAR |
| EMS-CTRL-052 | EMS_ORGANIZATIONAL_EVIDENCE | SUPPLIED_DIGEST_BOUND_ARTIFACT | NO_REAL_EXEMPLAR |
| EMS-CTRL-062 | EMS_APPLICATION_EVIDENCE | SUPPLIED_DIGEST_BOUND_ARTIFACT | NO_REAL_EXEMPLAR |
| EMS-CTRL-075 | EMS_EMS_EVIDENCE | SUPPLIED_DIGEST_BOUND_ARTIFACT | NO_REAL_EXEMPLAR |

Limitation SUPPLIED_FIXTURES_SYNTHETIC_PLACEHOLDERS_030_052_062_075: The fixtures for controls 030, 052, 062 and 075 are synthetic placeholders.

## Endpoints -- List A (built)

Host: api.github.com
Scheme: https
Base url: https://api.github.com
Methods: GET
Repository: oscarmackjr-twg/RiskMVP
Transport source: src/hayes_verify/demo1b_github_transport.py sha256 47b45c976ae3b31bd66c49e6a5890949a2578a172c0fc064529893ec4fa0e6f0

- repository: <api_base>/repos/<owner>/<repo>
- commit: <api_base>/repos/<owner>/<repo>/commits/<40-hex sha>
- recursive_tree: <api_base>/repos/<owner>/<repo>/git/trees/<40-hex sha>\?recursive=1
- blob: <api_base>/repos/<owner>/<repo>/git/blobs/<40-hex sha>

List A is valid for oscarmackjr-twg/RiskMVP only: the owner and the name are inside every ruled pattern. A target naming another repository is not served by List A and needs transport work that v5.0 does not do.

## Sources by group

AGENT INTERPRETATION OF D38-10 -- the developer can correct it. The three groups are a reading of the design record's slot source codes, not a ruling; no code is dropped.

### SERVED_BY_LIST_A

| Source code | Status | Controls | Slots | Notes |
| --- | --- | --- | --- | --- |
| REPOSITORY_BLOB_AT_PINNED_SHA | BUILT_THROUGH_LIST_A | EMS-CTRL-011, EMS-CTRL-017, EMS-CTRL-033, EMS-CTRL-039, EMS-CTRL-042 | 5 | Read through List A's recursive tree and blob paths at the pinned commit. |

### DEVELOPER_SUPPLIED_ARTIFACT

| Source code | Status | Controls | Slots | Notes |
| --- | --- | --- | --- | --- |
| SUPPLIED_DIGEST_BOUND_ARTIFACT | NO_ENDPOINT_DEVELOPER_SUPPLIED | EMS-CTRL-030, EMS-CTRL-052, EMS-CTRL-062, EMS-CTRL-075 | 4 | A file the developer supplies, bound by digest; not an endpoint. |

### LIST_B_NOT_BUILT

| Source code | Status | Controls | Slots | Notes |
| --- | --- | --- | --- | --- |
| GITHUB_GRAPHQL_PULL_REQUESTS | NOT_BUILT | EMS-CTRL-014 | 1 | Concrete paths and methods are not yet designed; nothing here is taken from GitHub documentation. Needs transport allowlist growth that v5.0 does not do. Named exception (D38-11): this source needs a method the transport refuses today; ALLOWED_HTTP_METHODS is exactly GET. A future amendment would have to say so explicitly. It is not folded into read-only API access. Whether to allow it is not decided in Phase 38 and is not a gate item. |
| GITHUB_REST_BRANCH_PROTECTION | NOT_BUILT | EMS-CTRL-009, EMS-CTRL-010, EMS-CTRL-011, EMS-CTRL-012 | 4 | Concrete paths and methods are not yet designed; nothing here is taken from GitHub documentation. Needs transport allowlist growth that v5.0 does not do. |
| GITHUB_REST_COMMUNITY_PROFILE | NOT_BUILT | EMS-CTRL-079 | 1 | Concrete paths and methods are not yet designed; nothing here is taken from GitHub documentation. Needs transport allowlist growth that v5.0 does not do. |
| GITHUB_REST_DEPENDENCY_GRAPH_SBOM | NOT_BUILT | EMS-CTRL-021 | 1 | Concrete paths and methods are not yet designed; nothing here is taken from GitHub documentation. Needs transport allowlist growth that v5.0 does not do. |
| GITHUB_REST_ENVIRONMENTS | NOT_BUILT | EMS-CTRL-039 | 1 | Concrete paths and methods are not yet designed; nothing here is taken from GitHub documentation. Needs transport allowlist growth that v5.0 does not do. |
| GITHUB_REST_LICENSE | NOT_BUILT | EMS-CTRL-020 | 1 | Concrete paths and methods are not yet designed; nothing here is taken from GitHub documentation. Needs transport allowlist growth that v5.0 does not do. |
| GITHUB_REST_REPOSITORY_METADATA | NOT_BUILT | EMS-CTRL-015, EMS-CTRL-018, EMS-CTRL-022 | 3 | Concrete paths and methods are not yet designed; nothing here is taken from GitHub documentation. Needs transport allowlist growth that v5.0 does not do. Whether List A's repository path serves this source is established by no committed record; it is not asserted either way. |
| GITHUB_REST_RULESETS | NOT_BUILT | EMS-CTRL-013 | 1 | Concrete paths and methods are not yet designed; nothing here is taken from GitHub documentation. Needs transport allowlist growth that v5.0 does not do. |
| GITHUB_REST_VULNERABILITY_ALERTS | NOT_BUILT | EMS-CTRL-019, EMS-CTRL-022 | 2 | Concrete paths and methods are not yet designed; nothing here is taken from GitHub documentation. Needs transport allowlist growth that v5.0 does not do. |

## Hand-offs from Phase 37

- REAL_REPLY_SHAPES_UNVERIFIED_079_013: The fixture figures say nothing about real reply shapes for control 079 (files.security) and control 013 (conditions on the rulesets list).
- SUPPLIED_FIXTURES_SYNTHETIC_PLACEHOLDERS_030_052_062_075: The fixtures for controls 030, 052, 062 and 075 are synthetic placeholders.
- FIXTURE_EVALUABLE_DEPENDS_ON_TEST_ONLY_SEAM: fixture_evaluable depends on the test-only applicability seam.
- CLEAN_FIXTURE_AUTHORED_TO_RULED_VALUES_013_042: The clean fixture content for controls 013 and 042 was written to the developer-ruled criteria values (R37-P4).

A real acquisition must meet the slot-naming rule of the Phase 37 entry: each record's source names exactly its own design slot. The entry compares slot ids without regard to case and the collector compares them exactly (CR37-W3).

## W1 request

Path: docs/demo3/W1_NOT_APPLICABLE_RULE_REQUEST.json
sha256: 3791ab5820bfe833dd25b01fbc91d0f421142370ef11281b112ec2f09262810e
Transmission status: NOT_TRANSMITTED

Sending the W1 request is the developer's act; no agent sends it.

Sending it is not a precondition of the run decision.

Design record: docs/demo3/PER_CONTROL_DESIGN_RECORD.json sha256 275c8f5c6bc46accb520a036e7145a3381853841756a79343dcf76928d8d8d60
