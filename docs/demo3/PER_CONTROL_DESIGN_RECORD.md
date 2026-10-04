# Per-control evidence design record

Every row is a Hayes proposal. Nothing in this record is a developer ruling or an EMS value.

## Defined terms

Fixture-evaluable: A control is fixture-evaluable when, under the recorded design ruling, a Phase 36 evaluator could compare fixture-supplied observed content against an admitted criterion for it: its design row proposes a criterion rather than recording an unsupported reason, and every gating design fork the row depends on is ruled to a value that admits it. A fork that is not ruled never admits it.

Live-reachable: A control is live-reachable when real EMS applicability authority at the confirmed pin resolves it as applicable, its design row proposes a criterion, and every gating design fork the row depends on, other than the test-only applicability seam, is ruled to a value that admits it. A fork that is not ruled never admits it. Live-reachable states what a live run could reach; it authorizes no run.

## Pins and digests

EMS pin: 62a8955dc28d9458cd1167fad314926e057c31fc
Profile: docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json
Profile sha256: 347364b827a0f602e21da5c73691f7904d27c5ff82416c8fcc8e655f7a679d74
Profile approval ruling commit: 3c8e899f0cc489028e50396e6c0dd38f7355289a
Measurement: docs/demo3/FIELD_LENGTH_MEASUREMENT.json
Measurement sha256: 10263d20470bb605ff02afb7d3bd43efbb6d6e0ee907222ebcdb4ed8df36b9fd

| EMS source | Blob | sha256 |
|---|---|---|
| registry/archive_assessment_applicability_authority.json | 26197f68f4d65d4d2d4e50d1a83e1bc7389dc99b | f084607c28e5b223137af0e3e10dffd924f44593fbed6fef87ff801562b192aa |
| registry/control_catalog.yaml | 03c9faa44af37860fe268a74bcb4468e8bfd34c4 | 12bb1a9d2476e4b0208ff51f9296f51462395f01af8d0543ad3c7eae9f039477 |
| registry/control_scope_registry.yaml | 9e896688c58eedd9930f1f5a11acc48d14458934 | db2ceefca2798335241e8117d10a67d6842ff54fb85f3b107478d8e12b1e2e4d |

## Design fork ids

SEAM, CRITERIA_SOURCE, NO_CRITERION_OUTCOME, VOCABULARY, PRESENCE_ONLY, EMS_ACQUISITION, CTRL_033

## EMS-CTRL-009 — Branch Protection Required

Label: Hayes proposal
Evidence class: EMS_REPOSITORY_EVIDENCE

EMS facts at the pin:

| Fact | Value |
|---|---|
| archive_evidence_capability | REPOSITORY_CONTENT_FACTS_ONLY |
| catalog_description_present | False |
| catalog_evidence_authority | Repository evidence |
| catalog_scope | REPOSITORY |
| classification_status | PROVISIONAL |
| evidence_authority_agreement | AGREE |
| not_applicable_rule_present | False |
| required_non_repository_authority | REPOSITORY_CONTENT_ONLY |
| scope_registry_evidence_authority | Repository evidence |
| scope_registry_scope | REPOSITORY |

Slots:

| Slot | Class | Source | Shape basis | Minimum | Minimum basis |
|---|---|---|---|---|---|
| S009_BRANCH_PROTECTION | EMS_REPOSITORY_EVIDENCE | GITHUB_REST_BRANCH_PROTECTION | PUBLISHED_API_SHAPE | 1 | DECLARED |

Observation reads: enforce_admins.enabled
Observation: Protection settings of the pinned default branch are read as set.

Proposed criterion (FIELD_EQUALS), expected: true
Unruled thresholds: none
Statement: Administrator enforcement is observed as enabled on the default branch.

Fork dependencies: SEAM, CRITERIA_SOURCE, NO_CRITERION_OUTCOME, VOCABULARY

## EMS-CTRL-010 — Pull Request Review

Label: Hayes proposal
Evidence class: EMS_REPOSITORY_EVIDENCE

EMS facts at the pin:

| Fact | Value |
|---|---|
| archive_evidence_capability | REPOSITORY_CONTENT_FACTS_ONLY |
| catalog_description_present | False |
| catalog_evidence_authority | Repository evidence |
| catalog_scope | REPOSITORY |
| classification_status | PROVISIONAL |
| evidence_authority_agreement | AGREE |
| not_applicable_rule_present | False |
| required_non_repository_authority | REPOSITORY_CONTENT_ONLY |
| scope_registry_evidence_authority | Repository evidence |
| scope_registry_scope | REPOSITORY |

Slots:

| Slot | Class | Source | Shape basis | Minimum | Minimum basis |
|---|---|---|---|---|---|
| S010_BRANCH_PROTECTION | EMS_REPOSITORY_EVIDENCE | GITHUB_REST_BRANCH_PROTECTION | PUBLISHED_API_SHAPE | 1 | DECLARED |

Observation reads: required_pull_request_reviews.required_approving_review_count
Observation: The required approving review count is read from the protection reply.

Proposed criterion (FIELD_AT_LEAST), expected: UNRULED
Unruled thresholds: REVIEW_COUNT
Statement: The review count is compared to a threshold the developer has not ruled.

Fork dependencies: SEAM, CRITERIA_SOURCE, NO_CRITERION_OUTCOME, VOCABULARY

## EMS-CTRL-011 — CODEOWNERS Enforcement

Label: Hayes proposal
Evidence class: EMS_REPOSITORY_EVIDENCE

EMS facts at the pin:

| Fact | Value |
|---|---|
| archive_evidence_capability | REPOSITORY_CONTENT_FACTS_ONLY |
| catalog_description_present | False |
| catalog_evidence_authority | Repository evidence |
| catalog_scope | REPOSITORY |
| classification_status | PROVISIONAL |
| evidence_authority_agreement | AGREE |
| not_applicable_rule_present | False |
| required_non_repository_authority | REPOSITORY_CONTENT_ONLY |
| scope_registry_evidence_authority | Repository evidence |
| scope_registry_scope | REPOSITORY |

Slots:

| Slot | Class | Source | Shape basis | Minimum | Minimum basis |
|---|---|---|---|---|---|
| S011_CODEOWNERS_BLOB | EMS_REPOSITORY_EVIDENCE | REPOSITORY_BLOB_AT_PINNED_SHA | REPOSITORY_BLOB_CONTENT | 1 | DECLARED |
| S011_BRANCH_PROTECTION | EMS_REPOSITORY_EVIDENCE | GITHUB_REST_BRANCH_PROTECTION | PUBLISHED_API_SHAPE | 1 | DECLARED |

Observation reads: CODEOWNERS blob path at the pinned SHA
Observation: Presence of a CODEOWNERS file is read; enforcement is a second fact.

Proposed criterion (ARTIFACT_PRESENT), expected: present
Unruled thresholds: none
Statement: A CODEOWNERS file is observed; presence alone is bound to that fact.

Fork dependencies: SEAM, CRITERIA_SOURCE, NO_CRITERION_OUTCOME, VOCABULARY, PRESENCE_ONLY

## EMS-CTRL-012 — Signed Commits

Label: Hayes proposal
Evidence class: EMS_REPOSITORY_EVIDENCE

EMS facts at the pin:

| Fact | Value |
|---|---|
| archive_evidence_capability | REPOSITORY_CONTENT_FACTS_ONLY |
| catalog_description_present | False |
| catalog_evidence_authority | Repository evidence |
| catalog_scope | REPOSITORY |
| classification_status | PROVISIONAL |
| evidence_authority_agreement | AGREE |
| not_applicable_rule_present | False |
| required_non_repository_authority | REPOSITORY_CONTENT_ONLY |
| scope_registry_evidence_authority | Repository evidence |
| scope_registry_scope | REPOSITORY |

Slots:

| Slot | Class | Source | Shape basis | Minimum | Minimum basis |
|---|---|---|---|---|---|
| S012_BRANCH_PROTECTION | EMS_REPOSITORY_EVIDENCE | GITHUB_REST_BRANCH_PROTECTION | PUBLISHED_API_SHAPE | 1 | DECLARED |

Observation reads: required_signatures.enabled
Observation: The signature requirement of the default branch is read as set.

Proposed criterion (FIELD_EQUALS), expected: true
Unruled thresholds: none
Statement: Required signatures are observed as enabled on the default branch.

Fork dependencies: SEAM, CRITERIA_SOURCE, NO_CRITERION_OUTCOME, VOCABULARY

## EMS-CTRL-013 — Protected Release Tags

Label: Hayes proposal
Evidence class: EMS_REPOSITORY_EVIDENCE

EMS facts at the pin:

| Fact | Value |
|---|---|
| archive_evidence_capability | REPOSITORY_CONTENT_FACTS_ONLY |
| catalog_description_present | False |
| catalog_evidence_authority | Repository evidence |
| catalog_scope | REPOSITORY |
| classification_status | PROVISIONAL |
| evidence_authority_agreement | AGREE |
| not_applicable_rule_present | False |
| required_non_repository_authority | REPOSITORY_CONTENT_ONLY |
| scope_registry_evidence_authority | Repository evidence |
| scope_registry_scope | REPOSITORY |

Slots:

| Slot | Class | Source | Shape basis | Minimum | Minimum basis |
|---|---|---|---|---|---|
| S013_RULESETS | EMS_REPOSITORY_EVIDENCE | GITHUB_REST_RULESETS | PUBLISHED_API_SHAPE | 1 | DECLARED |

Observation reads: rulesets[].target and rulesets[].conditions.ref_name.include
Observation: Tag-target rulesets and the tag patterns they name are read.

Proposed criterion (FIELD_IN_SET), expected: UNRULED
Unruled thresholds: TAG_PATTERN
Statement: Ruleset tag patterns are compared to a set the developer has not ruled.

Fork dependencies: SEAM, CRITERIA_SOURCE, NO_CRITERION_OUTCOME, VOCABULARY

## EMS-CTRL-014 — Mandatory Issue Linkage

Label: Hayes proposal
Evidence class: EMS_REPOSITORY_EVIDENCE

EMS facts at the pin:

| Fact | Value |
|---|---|
| archive_evidence_capability | REPOSITORY_CONTENT_FACTS_ONLY |
| catalog_description_present | False |
| catalog_evidence_authority | Repository evidence |
| catalog_scope | REPOSITORY |
| classification_status | PROVISIONAL |
| evidence_authority_agreement | AGREE |
| not_applicable_rule_present | False |
| required_non_repository_authority | REPOSITORY_CONTENT_ONLY |
| scope_registry_evidence_authority | Repository evidence |
| scope_registry_scope | REPOSITORY |

Slots:

| Slot | Class | Source | Shape basis | Minimum | Minimum basis |
|---|---|---|---|---|---|
| S014_PULL_REQUESTS | EMS_REPOSITORY_EVIDENCE | GITHUB_GRAPHQL_PULL_REQUESTS | PUBLISHED_API_SHAPE | 1 | DECLARED |

Observation reads: closingIssuesReferences.totalCount over a pull request sample
Observation: Issue linkage is read per pull request over a sample.

Proposed criterion (FIELD_AT_LEAST), expected: UNRULED
Unruled thresholds: SAMPLE_SIZE
Statement: Linkage is compared over a sample size the developer has not ruled.

Fork dependencies: SEAM, CRITERIA_SOURCE, NO_CRITERION_OUTCOME, VOCABULARY

## EMS-CTRL-015 — Repository Template Compliance

Label: Hayes proposal
Evidence class: EMS_REPOSITORY_EVIDENCE

EMS facts at the pin:

| Fact | Value |
|---|---|
| archive_evidence_capability | REPOSITORY_CONTENT_FACTS_ONLY |
| catalog_description_present | False |
| catalog_evidence_authority | Repository evidence |
| catalog_scope | REPOSITORY |
| classification_status | PROVISIONAL |
| evidence_authority_agreement | AGREE |
| not_applicable_rule_present | False |
| required_non_repository_authority | REPOSITORY_CONTENT_ONLY |
| scope_registry_evidence_authority | Repository evidence |
| scope_registry_scope | REPOSITORY |

Slots:

| Slot | Class | Source | Shape basis | Minimum | Minimum basis |
|---|---|---|---|---|---|
| S015_REPOSITORY_METADATA | EMS_REPOSITORY_EVIDENCE | GITHUB_REST_REPOSITORY_METADATA | PUBLISHED_API_SHAPE | 1 | DECLARED |

Observation reads: is_template
Observation: The template flag of the repository metadata is read.

Proposed criterion (FIELD_EQUALS), expected: true
Unruled thresholds: none
Statement: The repository is observed as marked a template; no wider meaning.

Fork dependencies: SEAM, CRITERIA_SOURCE, NO_CRITERION_OUTCOME, VOCABULARY

## EMS-CTRL-017 — Secure Coding Standard

Label: Hayes proposal
Evidence class: EMS_REPOSITORY_EVIDENCE

EMS facts at the pin:

| Fact | Value |
|---|---|
| archive_evidence_capability | REPOSITORY_CONTENT_FACTS_ONLY |
| catalog_description_present | False |
| catalog_evidence_authority | Repository evidence |
| catalog_scope | REPOSITORY |
| classification_status | PROVISIONAL |
| evidence_authority_agreement | AGREE |
| not_applicable_rule_present | False |
| required_non_repository_authority | REPOSITORY_CONTENT_ONLY |
| scope_registry_evidence_authority | Repository evidence |
| scope_registry_scope | REPOSITORY |

Slots:

| Slot | Class | Source | Shape basis | Minimum | Minimum basis |
|---|---|---|---|---|---|
| S017_STANDARD_BLOB | EMS_REPOSITORY_EVIDENCE | REPOSITORY_BLOB_AT_PINNED_SHA | REPOSITORY_BLOB_CONTENT | 1 | DECLARED |

Observation reads: declared standard document path at the pinned SHA
Observation: Presence of a standard document at a declared path is read.

Proposed criterion (ARTIFACT_PRESENT), expected: present
Unruled thresholds: none
Statement: A standard document is observed; its content adequacy is not judged.

Fork dependencies: SEAM, CRITERIA_SOURCE, NO_CRITERION_OUTCOME, VOCABULARY, PRESENCE_ONLY

## EMS-CTRL-018 — Secret Scanning

Label: Hayes proposal
Evidence class: EMS_REPOSITORY_EVIDENCE

EMS facts at the pin:

| Fact | Value |
|---|---|
| archive_evidence_capability | REPOSITORY_CONTENT_FACTS_ONLY |
| catalog_description_present | False |
| catalog_evidence_authority | Repository evidence |
| catalog_scope | REPOSITORY |
| classification_status | PROVISIONAL |
| evidence_authority_agreement | AGREE |
| not_applicable_rule_present | False |
| required_non_repository_authority | REPOSITORY_CONTENT_ONLY |
| scope_registry_evidence_authority | Repository evidence |
| scope_registry_scope | REPOSITORY |

Slots:

| Slot | Class | Source | Shape basis | Minimum | Minimum basis |
|---|---|---|---|---|---|
| S018_REPOSITORY_METADATA | EMS_REPOSITORY_EVIDENCE | GITHUB_REST_REPOSITORY_METADATA | PUBLISHED_API_SHAPE | 1 | DECLARED |

Observation reads: security_and_analysis.secret_scanning.status
Observation: The secret scanning status is read from the repository metadata.

Proposed criterion (FIELD_EQUALS), expected: enabled
Unruled thresholds: none
Statement: Secret scanning is observed as enabled; an absent block is a read error.

Fork dependencies: SEAM, CRITERIA_SOURCE, NO_CRITERION_OUTCOME, VOCABULARY

## EMS-CTRL-019 — Dependency Vulnerability Scanning

Label: Hayes proposal
Evidence class: EMS_REPOSITORY_EVIDENCE

EMS facts at the pin:

| Fact | Value |
|---|---|
| archive_evidence_capability | REPOSITORY_CONTENT_FACTS_ONLY |
| catalog_description_present | False |
| catalog_evidence_authority | Repository evidence |
| catalog_scope | REPOSITORY |
| classification_status | PROVISIONAL |
| evidence_authority_agreement | AGREE |
| not_applicable_rule_present | False |
| required_non_repository_authority | REPOSITORY_CONTENT_ONLY |
| scope_registry_evidence_authority | Repository evidence |
| scope_registry_scope | REPOSITORY |

Slots:

| Slot | Class | Source | Shape basis | Minimum | Minimum basis |
|---|---|---|---|---|---|
| S019_VULNERABILITY_ALERTS | EMS_REPOSITORY_EVIDENCE | GITHUB_REST_VULNERABILITY_ALERTS | PUBLISHED_API_SHAPE | 1 | DECLARED |

Observation reads: HTTP status of the vulnerability-alerts endpoint
Observation: Enablement of vulnerability alerts is read; alert counts are not read.

Proposed criterion (FIELD_EQUALS), expected: 204
Unruled thresholds: none
Statement: Vulnerability alerts are observed as enabled by the endpoint status.

Fork dependencies: SEAM, CRITERIA_SOURCE, NO_CRITERION_OUTCOME, VOCABULARY

## EMS-CTRL-020 — License Compliance

Label: Hayes proposal
Evidence class: EMS_REPOSITORY_EVIDENCE

EMS facts at the pin:

| Fact | Value |
|---|---|
| archive_evidence_capability | REPOSITORY_CONTENT_FACTS_ONLY |
| catalog_description_present | False |
| catalog_evidence_authority | Repository evidence |
| catalog_scope | REPOSITORY |
| classification_status | PROVISIONAL |
| evidence_authority_agreement | AGREE |
| not_applicable_rule_present | False |
| required_non_repository_authority | REPOSITORY_CONTENT_ONLY |
| scope_registry_evidence_authority | Repository evidence |
| scope_registry_scope | REPOSITORY |

Slots:

| Slot | Class | Source | Shape basis | Minimum | Minimum basis |
|---|---|---|---|---|---|
| S020_LICENSE | EMS_REPOSITORY_EVIDENCE | GITHUB_REST_LICENSE | PUBLISHED_API_SHAPE | 1 | DECLARED |

Observation reads: license.spdx_id
Observation: The declared license identifier is read.

Proposed criterion (ARTIFACT_PRESENT), expected: present
Unruled thresholds: none
Statement: A license is observed as declared; compatibility is not judged.

Fork dependencies: SEAM, CRITERIA_SOURCE, NO_CRITERION_OUTCOME, VOCABULARY, PRESENCE_ONLY

## EMS-CTRL-021 — SBOM Generation

Label: Hayes proposal
Evidence class: EMS_REPOSITORY_EVIDENCE

EMS facts at the pin:

| Fact | Value |
|---|---|
| archive_evidence_capability | REPOSITORY_CONTENT_FACTS_ONLY |
| catalog_description_present | False |
| catalog_evidence_authority | Repository evidence |
| catalog_scope | REPOSITORY |
| classification_status | PROVISIONAL |
| evidence_authority_agreement | AGREE |
| not_applicable_rule_present | False |
| required_non_repository_authority | REPOSITORY_CONTENT_ONLY |
| scope_registry_evidence_authority | Repository evidence |
| scope_registry_scope | REPOSITORY |

Slots:

| Slot | Class | Source | Shape basis | Minimum | Minimum basis |
|---|---|---|---|---|---|
| S021_SBOM | EMS_REPOSITORY_EVIDENCE | GITHUB_REST_DEPENDENCY_GRAPH_SBOM | PUBLISHED_API_SHAPE | 1 | DECLARED |

Observation reads: sbom.packages
Observation: The dependency graph SBOM reply is read for a package list.

Proposed criterion (ARTIFACT_PRESENT), expected: present
Unruled thresholds: none
Statement: A graph-derived SBOM is observed; it is not project SBOM generation.

Fork dependencies: SEAM, CRITERIA_SOURCE, NO_CRITERION_OUTCOME, VOCABULARY, PRESENCE_ONLY

## EMS-CTRL-022 — Security Advisory Monitoring

Label: Hayes proposal
Evidence class: EMS_PLATFORM_EVIDENCE

EMS facts at the pin:

| Fact | Value |
|---|---|
| archive_evidence_capability | REPOSITORY_CONTENT_FACTS_ONLY |
| catalog_description_present | False |
| catalog_evidence_authority | Platform evidence |
| catalog_scope | PLATFORM |
| classification_status | PROVISIONAL |
| evidence_authority_agreement | AGREE |
| not_applicable_rule_present | False |
| required_non_repository_authority | PLATFORM |
| scope_registry_evidence_authority | Platform evidence |
| scope_registry_scope | PLATFORM |

Slots:

| Slot | Class | Source | Shape basis | Minimum | Minimum basis |
|---|---|---|---|---|---|
| S022_REPOSITORY_METADATA | EMS_PLATFORM_EVIDENCE | GITHUB_REST_REPOSITORY_METADATA | PUBLISHED_API_SHAPE | 1 | DECLARED |
| S022_VULNERABILITY_ALERTS | EMS_PLATFORM_EVIDENCE | GITHUB_REST_VULNERABILITY_ALERTS | PUBLISHED_API_SHAPE | 1 | DECLARED |

Observation reads: security_and_analysis.dependabot_security_updates.status
Observation: Security update status and alert enablement are read as two signals.

Proposed criterion (FIELD_EQUALS), expected: enabled
Unruled thresholds: none
Statement: Security updates are observed as enabled; triage is not observable.

Fork dependencies: SEAM, CRITERIA_SOURCE, NO_CRITERION_OUTCOME, VOCABULARY

## EMS-CTRL-030 — Disaster Recovery Testing

Label: Hayes proposal
Evidence class: EMS_SERVICE_EVIDENCE

EMS facts at the pin:

| Fact | Value |
|---|---|
| archive_evidence_capability | REPOSITORY_CONTENT_FACTS_ONLY |
| catalog_description_present | False |
| catalog_evidence_authority | Service evidence |
| catalog_scope | SERVICE |
| classification_status | PROVISIONAL |
| evidence_authority_agreement | AGREE |
| not_applicable_rule_present | False |
| required_non_repository_authority | SERVICE |
| scope_registry_evidence_authority | Service evidence |
| scope_registry_scope | SERVICE |

Slots:

| Slot | Class | Source | Shape basis | Minimum | Minimum basis |
|---|---|---|---|---|---|
| S030_DR_TEST_RECORD | EMS_SERVICE_EVIDENCE | SUPPLIED_DIGEST_BOUND_ARTIFACT | NO_REAL_EXEMPLAR | 1 | DECLARED |

Observation reads: supplied disaster recovery test record
Observation: A supplied record of a recovery test is read, bound by digest.

Unsupported reason: OWNER_ISSUED_RECORD_ONLY
Note: A recovery test record is owner-issued and has no published shape; its freshness window and outcome criterion are unruled.

Fork dependencies: NO_CRITERION_OUTCOME

## EMS-CTRL-033 — Reproducible Builds

Label: Hayes proposal
Evidence class: EMS_REPOSITORY_EVIDENCE

EMS facts at the pin:

| Fact | Value |
|---|---|
| archive_evidence_capability | REPOSITORY_CONTENT_FACTS_ONLY |
| catalog_description_present | False |
| catalog_evidence_authority | Repository evidence |
| catalog_scope | REPOSITORY |
| classification_status | PROVISIONAL |
| evidence_authority_agreement | AGREE |
| not_applicable_rule_present | False |
| required_non_repository_authority | REPOSITORY_CONTENT_ONLY |
| scope_registry_evidence_authority | Repository evidence |
| scope_registry_scope | REPOSITORY |

Slots:

| Slot | Class | Source | Shape basis | Minimum | Minimum basis |
|---|---|---|---|---|---|
| S033_WORKFLOW_BLOB | EMS_REPOSITORY_EVIDENCE | REPOSITORY_BLOB_AT_PINNED_SHA | REPOSITORY_BLOB_CONTENT | 1 | DECLARED |

Observation reads: workflow file text at the pinned SHA
Observation: Workflow text is read for a lockfile-pinned install step.

Proposed criterion (TEXT_PATTERN_PRESENT), expected: lockfile-pinned install command
Unruled thresholds: none
Statement: A lockfile-pinned install is observed; rebuild is out of scope.

Fork dependencies: SEAM, CRITERIA_SOURCE, NO_CRITERION_OUTCOME, VOCABULARY, PRESENCE_ONLY, CTRL_033

## EMS-CTRL-039 — Release Approval Workflow

Label: Hayes proposal
Evidence class: EMS_REPOSITORY_EVIDENCE

EMS facts at the pin:

| Fact | Value |
|---|---|
| archive_evidence_capability | REPOSITORY_CONTENT_FACTS_ONLY |
| catalog_description_present | False |
| catalog_evidence_authority | Repository evidence |
| catalog_scope | REPOSITORY |
| classification_status | PROVISIONAL |
| evidence_authority_agreement | AGREE |
| not_applicable_rule_present | False |
| required_non_repository_authority | REPOSITORY_CONTENT_ONLY |
| scope_registry_evidence_authority | Repository evidence |
| scope_registry_scope | REPOSITORY |

Slots:

| Slot | Class | Source | Shape basis | Minimum | Minimum basis |
|---|---|---|---|---|---|
| S039_ENVIRONMENTS | EMS_REPOSITORY_EVIDENCE | GITHUB_REST_ENVIRONMENTS | PUBLISHED_API_SHAPE | 1 | DECLARED |
| S039_WORKFLOW_BLOB | EMS_REPOSITORY_EVIDENCE | REPOSITORY_BLOB_AT_PINNED_SHA | REPOSITORY_BLOB_CONTENT | 1 | DECLARED |

Observation reads: environments[].protection_rules[].reviewers
Observation: Environment reviewer rules and release workflow text are read.

Proposed criterion (FIELD_AT_LEAST), expected: UNRULED
Unruled thresholds: REVIEW_COUNT
Statement: Environment reviewers are compared to an unruled count.

Fork dependencies: SEAM, CRITERIA_SOURCE, NO_CRITERION_OUTCOME, VOCABULARY

## EMS-CTRL-042 — IaC Security Scanning

Label: Hayes proposal
Evidence class: EMS_PLATFORM_EVIDENCE

EMS facts at the pin:

| Fact | Value |
|---|---|
| archive_evidence_capability | REPOSITORY_CONTENT_FACTS_ONLY |
| catalog_description_present | False |
| catalog_evidence_authority | Platform evidence |
| catalog_scope | PLATFORM |
| classification_status | PROVISIONAL |
| evidence_authority_agreement | AGREE |
| not_applicable_rule_present | False |
| required_non_repository_authority | PLATFORM |
| scope_registry_evidence_authority | Platform evidence |
| scope_registry_scope | PLATFORM |

Slots:

| Slot | Class | Source | Shape basis | Minimum | Minimum basis |
|---|---|---|---|---|---|
| S042_WORKFLOW_BLOB | EMS_PLATFORM_EVIDENCE | REPOSITORY_BLOB_AT_PINNED_SHA | REPOSITORY_BLOB_CONTENT | 1 | DECLARED |

Observation reads: workflow file text at the pinned SHA
Observation: Workflow text is read for the name of an infrastructure scanner.

Proposed criterion (TEXT_PATTERN_PRESENT), expected: infrastructure scanner name
Unruled thresholds: none
Statement: A scanner name is observed in workflow text; only presence is read.

Fork dependencies: SEAM, CRITERIA_SOURCE, NO_CRITERION_OUTCOME, VOCABULARY, PRESENCE_ONLY

## EMS-CTRL-052 — AI Attribution

Label: Hayes proposal
Evidence class: EMS_ORGANIZATIONAL_EVIDENCE

EMS facts at the pin:

| Fact | Value |
|---|---|
| archive_evidence_capability | REPOSITORY_CONTENT_FACTS_ONLY |
| catalog_description_present | False |
| catalog_evidence_authority | Organizational evidence |
| catalog_scope | ORGANIZATION |
| classification_status | PROVISIONAL |
| evidence_authority_agreement | AGREE |
| not_applicable_rule_present | False |
| required_non_repository_authority | ORGANIZATION |
| scope_registry_evidence_authority | Organizational evidence |
| scope_registry_scope | ORGANIZATION |

Slots:

| Slot | Class | Source | Shape basis | Minimum | Minimum basis |
|---|---|---|---|---|---|
| S052_ATTRIBUTION_RECORD | EMS_ORGANIZATIONAL_EVIDENCE | SUPPLIED_DIGEST_BOUND_ARTIFACT | NO_REAL_EXEMPLAR | 1 | DECLARED |

Observation reads: supplied organization policy statement or attribution manifest
Observation: A supplied policy statement or manifest is read, bound by digest.

Unsupported reason: OWNER_ISSUED_RECORD_ONLY
Note: An organization policy statement is owner-issued and has no published shape.

Fork dependencies: NO_CRITERION_OUTCOME

Disclosure EVIDENCE_AUTHORITY_DISAGREEMENT_NOT_REPRODUCED_AT_PIN: At pin 62a8955dc28d9458cd1167fad314926e057c31fc the control catalog and the scope registry carry the same scope (ORGANIZATION) and the same evidence authority (Organizational evidence). The v5.0 planning premise that they disagree was not reproduced at the pin. The class is recorded as profiled and is not remapped.

## EMS-CTRL-062 — Schema Version Control

Label: Hayes proposal
Evidence class: EMS_APPLICATION_EVIDENCE

EMS facts at the pin:

| Fact | Value |
|---|---|
| archive_evidence_capability | REPOSITORY_CONTENT_FACTS_ONLY |
| catalog_description_present | False |
| catalog_evidence_authority | Application evidence |
| catalog_scope | APPLICATION |
| classification_status | PROVISIONAL |
| evidence_authority_agreement | AGREE |
| not_applicable_rule_present | False |
| required_non_repository_authority | APPLICATION |
| scope_registry_evidence_authority | Application evidence |
| scope_registry_scope | APPLICATION |

Slots:

| Slot | Class | Source | Shape basis | Minimum | Minimum basis |
|---|---|---|---|---|---|
| S062_SCHEMA_INVENTORY | EMS_APPLICATION_EVIDENCE | SUPPLIED_DIGEST_BOUND_ARTIFACT | NO_REAL_EXEMPLAR | 1 | DECLARED |

Observation reads: supplied schema and migration inventory with versions
Observation: A supplied inventory of schema versions is read, bound by digest.

Unsupported reason: SHAPE_UNKNOWN
Note: An application inventory has no published shape; reading repository migration files instead would change the evidence class.

Fork dependencies: NO_CRITERION_OUTCOME

## EMS-CTRL-075 — Continuous Compliance Scan

Label: Hayes proposal
Evidence class: EMS_EMS_EVIDENCE

EMS facts at the pin:

| Fact | Value |
|---|---|
| archive_evidence_capability | REPOSITORY_CONTENT_FACTS_ONLY |
| catalog_description_present | False |
| catalog_evidence_authority | EMS evidence |
| catalog_scope | EMS |
| classification_status | PROVISIONAL |
| evidence_authority_agreement | AGREE |
| not_applicable_rule_present | False |
| required_non_repository_authority | EMS |
| scope_registry_evidence_authority | EMS evidence |
| scope_registry_scope | EMS |

Slots:

| Slot | Class | Source | Shape basis | Minimum | Minimum basis |
|---|---|---|---|---|---|
| S075_EMS_SCAN_RECORD | EMS_EMS_EVIDENCE | SUPPLIED_DIGEST_BOUND_ARTIFACT | NO_REAL_EXEMPLAR | 1 | DECLARED |

Observation reads: supplied record of EMS scan runs against the target
Observation: A supplied record of EMS scan runs is read, bound by digest.

Unsupported reason: EMS_ISSUED_RECORD_ONLY
Note: Only EMS can issue a record of its own scan runs; a fixture cannot stand in for one.

Fork dependencies: NO_CRITERION_OUTCOME, EMS_ACQUISITION

## EMS-CTRL-079 — Repository Health Review

Label: Hayes proposal
Evidence class: EMS_REPOSITORY_EVIDENCE

EMS facts at the pin:

| Fact | Value |
|---|---|
| archive_evidence_capability | REPOSITORY_CONTENT_FACTS_ONLY |
| catalog_description_present | False |
| catalog_evidence_authority | Repository evidence |
| catalog_scope | REPOSITORY |
| classification_status | PROVISIONAL |
| evidence_authority_agreement | AGREE |
| not_applicable_rule_present | False |
| required_non_repository_authority | REPOSITORY_CONTENT_ONLY |
| scope_registry_evidence_authority | Repository evidence |
| scope_registry_scope | REPOSITORY |

Slots:

| Slot | Class | Source | Shape basis | Minimum | Minimum basis |
|---|---|---|---|---|---|
| S079_COMMUNITY_PROFILE | EMS_REPOSITORY_EVIDENCE | GITHUB_REST_COMMUNITY_PROFILE | PUBLISHED_API_SHAPE | 1 | DECLARED |

Observation reads: files.readme and files.security
Observation: The community profile reply is read for health files.

Proposed criterion (ARTIFACT_PRESENT), expected: present
Unruled thresholds: none
Statement: Health files are observed; a review is a human act and is not read.

Fork dependencies: SEAM, CRITERIA_SOURCE, NO_CRITERION_OUTCOME, VOCABULARY, PRESENCE_ONLY
