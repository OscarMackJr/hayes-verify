# Phase 34 -- DESIGN-03 Review Packet

Prepared by an agent, built by code from the frozen design record and the figures the derivation computes. It rules on nothing. It carries no agent conclusion and says nothing about which option to choose.

- Frozen design record: `docs/demo3/PER_CONTROL_DESIGN_RECORD.json`, sha256 `275c8f5c6bc46accb520a036e7145a3381853841756a79343dcf76928d8d8d60`.
- Checkpoint record: `.planning/phases/34-per-control-evidence-design-w1-request-blocking-design-rulin/34-CHECKPOINT-DESIGN-GATE.md`.

## How the questions are asked

D34-20 locked six question topics. Topic four (VOCABULARY / PRESENCE_ONLY) is asked as two questions, each answered and recorded separately, so seven items are asked in two calls.

- Call 1: SEAM, CRITERIA_SOURCE, NO_CRITERION_OUTCOME.
- Call 2: VOCABULARY, PRESENCE_ONLY, EMS_ACQUISITION, CTRL_033.

Each item offers two closed options and `Not ruling now`. An `Other` answer is recorded verbatim and the fork stays not ruled.

## Measured facts

- Applicability records resolved at pin 62a8955dc28d9458cd1167fad314926e057c31fc: 21.
- Records with applicability / code APPLICABILITY_UNRESOLVED / EMS_NOT_APPLICABLE_RULE_ABSENT: 21.
- Design rows with an EMS catalog description present: 0 of 21.
- EMS-CTRL-052 at the pin: catalog scope ORGANIZATION, scope registry scope ORGANIZATION, catalog evidence authority Organizational evidence, scope registry evidence authority Organizational evidence; recorded agreement AGREE.
- v5.0 adds no network-capable import (REQUIREMENTS.md design decisions).

## Defined terms

- Fixture-evaluable: A control is fixture-evaluable when, under the recorded design ruling, a Phase 36 evaluator could compare fixture-supplied observed content against an admitted criterion for it: its design row proposes a criterion rather than recording an unsupported reason, and every gating design fork the row depends on is ruled to a value that admits it. A fork that is not ruled never admits it.
- Live-reachable: A control is live-reachable when real EMS applicability authority at the confirmed pin resolves it as applicable, its design row proposes a criterion, and every gating design fork the row depends on, other than the test-only applicability seam, is ruled to a value that admits it. A fork that is not ruled never admits it. Live-reachable states what a live run could reach; it authorizes no run.

## SEAM

Question: Whether a test-only applicability seam is admitted.

Rows depending on this fork (17):

- EMS-CTRL-009: Branch Protection Required
- EMS-CTRL-010: Pull Request Review
- EMS-CTRL-011: CODEOWNERS Enforcement
- EMS-CTRL-012: Signed Commits
- EMS-CTRL-013: Protected Release Tags
- EMS-CTRL-014: Mandatory Issue Linkage
- EMS-CTRL-015: Repository Template Compliance
- EMS-CTRL-017: Secure Coding Standard
- EMS-CTRL-018: Secret Scanning
- EMS-CTRL-019: Dependency Vulnerability Scanning
- EMS-CTRL-020: License Compliance
- EMS-CTRL-021: SBOM Generation
- EMS-CTRL-022: Security Advisory Monitoring
- EMS-CTRL-033: Reproducible Builds
- EMS-CTRL-039: Release Approval Workflow
- EMS-CTRL-042: IaC Security Scanning
- EMS-CTRL-079: Repository Health Review

| Value | Selected by | Baseline fixture-evaluable | Baseline live-reachable | Permissive fixture-evaluable | Permissive live-reachable | Controls moved (permissive view) |
|---|---|---|---|---|---|---|
| ADMIT_TEST_ONLY_SEAM | Admit the seam | 0 | 0 | 17 | 0 | EMS-CTRL-009, EMS-CTRL-010, EMS-CTRL-011, EMS-CTRL-012, EMS-CTRL-013, EMS-CTRL-014, EMS-CTRL-015, EMS-CTRL-017, EMS-CTRL-018, EMS-CTRL-019, EMS-CTRL-020, EMS-CTRL-021, EMS-CTRL-022, EMS-CTRL-033, EMS-CTRL-039, EMS-CTRL-042, EMS-CTRL-079 |
| DO_NOT_ADMIT_SEAM | Do not admit | 0 | 0 | 0 | 0 | none |
| NOT_RULED | Not ruling now | 0 | 0 | 0 | 0 | none |

Both views are hypotheticals computed by the derivation, not rulings: the baseline view holds every other fork at NOT_RULED, the permissive view holds every other fork at the value that admits rows (for NO_CRITERION_OUTCOME, its first admitted value).

## CRITERIA_SOURCE

Question: Whether criteria are developer-ruled or Hayes-proposed.

Rows depending on this fork (17):

- EMS-CTRL-009: Branch Protection Required
- EMS-CTRL-010: Pull Request Review
- EMS-CTRL-011: CODEOWNERS Enforcement
- EMS-CTRL-012: Signed Commits
- EMS-CTRL-013: Protected Release Tags
- EMS-CTRL-014: Mandatory Issue Linkage
- EMS-CTRL-015: Repository Template Compliance
- EMS-CTRL-017: Secure Coding Standard
- EMS-CTRL-018: Secret Scanning
- EMS-CTRL-019: Dependency Vulnerability Scanning
- EMS-CTRL-020: License Compliance
- EMS-CTRL-021: SBOM Generation
- EMS-CTRL-022: Security Advisory Monitoring
- EMS-CTRL-033: Reproducible Builds
- EMS-CTRL-039: Release Approval Workflow
- EMS-CTRL-042: IaC Security Scanning
- EMS-CTRL-079: Repository Health Review

| Value | Selected by | Baseline fixture-evaluable | Baseline live-reachable | Permissive fixture-evaluable | Permissive live-reachable | Controls moved (permissive view) |
|---|---|---|---|---|---|---|
| DEVELOPER_RULED_CRITERIA | Developer-ruled | 0 | 0 | 0 | 0 | none |
| HAYES_PROPOSED_CRITERIA | Hayes proposals | 0 | 0 | 17 | 0 | EMS-CTRL-009, EMS-CTRL-010, EMS-CTRL-011, EMS-CTRL-012, EMS-CTRL-013, EMS-CTRL-014, EMS-CTRL-015, EMS-CTRL-017, EMS-CTRL-018, EMS-CTRL-019, EMS-CTRL-020, EMS-CTRL-021, EMS-CTRL-022, EMS-CTRL-033, EMS-CTRL-039, EMS-CTRL-042, EMS-CTRL-079 |
| NOT_RULED | Not ruling now | 0 | 0 | 0 | 0 | none |

Both views are hypotheticals computed by the derivation, not rulings: the baseline view holds every other fork at NOT_RULED, the permissive view holds every other fork at the value that admits rows (for NO_CRITERION_OUTCOME, its first admitted value).

## NO_CRITERION_OUTCOME

Question: What a control with no admitted criterion emits.

Rows depending on this fork (21):

- EMS-CTRL-009: Branch Protection Required
- EMS-CTRL-010: Pull Request Review
- EMS-CTRL-011: CODEOWNERS Enforcement
- EMS-CTRL-012: Signed Commits
- EMS-CTRL-013: Protected Release Tags
- EMS-CTRL-014: Mandatory Issue Linkage
- EMS-CTRL-015: Repository Template Compliance
- EMS-CTRL-017: Secure Coding Standard
- EMS-CTRL-018: Secret Scanning
- EMS-CTRL-019: Dependency Vulnerability Scanning
- EMS-CTRL-020: License Compliance
- EMS-CTRL-021: SBOM Generation
- EMS-CTRL-022: Security Advisory Monitoring
- EMS-CTRL-030: Disaster Recovery Testing
- EMS-CTRL-033: Reproducible Builds
- EMS-CTRL-039: Release Approval Workflow
- EMS-CTRL-042: IaC Security Scanning
- EMS-CTRL-052: AI Attribution
- EMS-CTRL-062: Schema Version Control
- EMS-CTRL-075: Continuous Compliance Scan
- EMS-CTRL-079: Repository Health Review

| Value | Selected by | Baseline fixture-evaluable | Baseline live-reachable | Permissive fixture-evaluable | Permissive live-reachable | Controls moved (permissive view) |
|---|---|---|---|---|---|---|
| EMIT_UNSUPPORTED_OUTCOME | Emit UNSUPPORTED | 0 | 0 | 17 | 0 | none |
| EMIT_AUTHORITY_GAP_OUTCOME | Emit AUTHORITY_GAP | 0 | 0 | 17 | 0 | none |
| NOT_RULED | Not ruling now | 0 | 0 | 17 | 0 | none |

Computed: every option gives the same fixture-evaluable and live-reachable counts in this phase.

Both views are hypotheticals computed by the derivation, not rulings: the baseline view holds every other fork at NOT_RULED, the permissive view holds every other fork at the value that admits rows (for NO_CRITERION_OUTCOME, its first admitted value).

## VOCABULARY

Question: The admissible outcome vocabulary.

Rows depending on this fork (17):

- EMS-CTRL-009: Branch Protection Required
- EMS-CTRL-010: Pull Request Review
- EMS-CTRL-011: CODEOWNERS Enforcement
- EMS-CTRL-012: Signed Commits
- EMS-CTRL-013: Protected Release Tags
- EMS-CTRL-014: Mandatory Issue Linkage
- EMS-CTRL-015: Repository Template Compliance
- EMS-CTRL-017: Secure Coding Standard
- EMS-CTRL-018: Secret Scanning
- EMS-CTRL-019: Dependency Vulnerability Scanning
- EMS-CTRL-020: License Compliance
- EMS-CTRL-021: SBOM Generation
- EMS-CTRL-022: Security Advisory Monitoring
- EMS-CTRL-033: Reproducible Builds
- EMS-CTRL-039: Release Approval Workflow
- EMS-CTRL-042: IaC Security Scanning
- EMS-CTRL-079: Repository Health Review

| Value | Selected by | Baseline fixture-evaluable | Baseline live-reachable | Permissive fixture-evaluable | Permissive live-reachable | Controls moved (permissive view) |
|---|---|---|---|---|---|---|
| SIX_TOKEN_CONTROL_OUTCOMES | Six-token set | 0 | 0 | 17 | 0 | EMS-CTRL-009, EMS-CTRL-010, EMS-CTRL-011, EMS-CTRL-012, EMS-CTRL-013, EMS-CTRL-014, EMS-CTRL-015, EMS-CTRL-017, EMS-CTRL-018, EMS-CTRL-019, EMS-CTRL-020, EMS-CTRL-021, EMS-CTRL-022, EMS-CTRL-033, EMS-CTRL-039, EMS-CTRL-042, EMS-CTRL-079 |
| NO_PASS_EVIDENCE_VOCABULARY | No-PASS set | 0 | 0 | 17 | 0 | EMS-CTRL-009, EMS-CTRL-010, EMS-CTRL-011, EMS-CTRL-012, EMS-CTRL-013, EMS-CTRL-014, EMS-CTRL-015, EMS-CTRL-017, EMS-CTRL-018, EMS-CTRL-019, EMS-CTRL-020, EMS-CTRL-021, EMS-CTRL-022, EMS-CTRL-033, EMS-CTRL-039, EMS-CTRL-042, EMS-CTRL-079 |
| NOT_RULED | Not ruling now | 0 | 0 | 0 | 0 | none |

Both views are hypotheticals computed by the derivation, not rulings: the baseline view holds every other fork at NOT_RULED, the permissive view holds every other fork at the value that admits rows (for NO_CRITERION_OUTCOME, its first admitted value).

## PRESENCE_ONLY

Question: Whether presence-only controls count.

Rows depending on this fork (7):

- EMS-CTRL-011: CODEOWNERS Enforcement (comparison kind ARTIFACT_PRESENT)
- EMS-CTRL-017: Secure Coding Standard (comparison kind ARTIFACT_PRESENT)
- EMS-CTRL-020: License Compliance (comparison kind ARTIFACT_PRESENT)
- EMS-CTRL-021: SBOM Generation (comparison kind ARTIFACT_PRESENT)
- EMS-CTRL-033: Reproducible Builds (comparison kind TEXT_PATTERN_PRESENT)
- EMS-CTRL-042: IaC Security Scanning (comparison kind TEXT_PATTERN_PRESENT)
- EMS-CTRL-079: Repository Health Review (comparison kind ARTIFACT_PRESENT)

| Value | Selected by | Baseline fixture-evaluable | Baseline live-reachable | Permissive fixture-evaluable | Permissive live-reachable | Controls moved (permissive view) |
|---|---|---|---|---|---|---|
| PRESENCE_ONLY_COUNTED_AS_HUMAN_REVIEW | Count them | 0 | 0 | 17 | 0 | EMS-CTRL-011, EMS-CTRL-017, EMS-CTRL-020, EMS-CTRL-021, EMS-CTRL-033, EMS-CTRL-042, EMS-CTRL-079 |
| PRESENCE_ONLY_NOT_COUNTED | Do not count | 0 | 0 | 10 | 0 | none |
| NOT_RULED | Not ruling now | 0 | 0 | 10 | 0 | none |

Both views are hypotheticals computed by the derivation, not rulings: the baseline view holds every other fork at NOT_RULED, the permissive view holds every other fork at the value that admits rows (for NO_CRITERION_OUTCOME, its first admitted value).

## EMS_ACQUISITION

Question: How EMS-class evidence is acquired.

Rows depending on this fork (1):

- EMS-CTRL-075: Continuous Compliance Scan

| Value | Selected by | Baseline fixture-evaluable | Baseline live-reachable | Permissive fixture-evaluable | Permissive live-reachable | Controls moved (permissive view) |
|---|---|---|---|---|---|---|
| SUPPLIED_DIGEST_BOUND_ARTIFACT | Supplied artifact | 0 | 0 | 17 | 0 | none |
| EMS_SERVICE_CALL | Service call | 0 | 0 | 17 | 0 | none |
| NOT_RULED | Not ruling now | 0 | 0 | 17 | 0 | none |

Computed: every option gives the same fixture-evaluable and live-reachable counts in this phase.

Both views are hypotheticals computed by the derivation, not rulings: the baseline view holds every other fork at NOT_RULED, the permissive view holds every other fork at the value that admits rows (for NO_CRITERION_OUTCOME, its first admitted value).

## CTRL_033

Question: CTRL-033: by design or a narrower claim.

Rows depending on this fork (1):

- EMS-CTRL-033: Reproducible Builds

Design record row for EMS-CTRL-033, quoted:

- Control name: Reproducible Builds
- Criterion statement: A lockfile-pinned install is observed; rebuild is out of scope.
- Comparison kind: TEXT_PATTERN_PRESENT
- Expected: lockfile-pinned install command
- Observation: Workflow text is read for a lockfile-pinned install step.

| Value | Selected by | Baseline fixture-evaluable | Baseline live-reachable | Permissive fixture-evaluable | Permissive live-reachable | Controls moved (permissive view) |
|---|---|---|---|---|---|---|
| CTRL_033_UNSUPPORTED_BY_DESIGN | By design | 0 | 0 | 16 | 0 | none |
| CTRL_033_NARROWER_CLAIM | Narrower claim | 0 | 0 | 17 | 0 | EMS-CTRL-033 |
| NOT_RULED | Not ruling now | 0 | 0 | 16 | 0 | none |

Both views are hypotheticals computed by the derivation, not rulings: the baseline view holds every other fork at NOT_RULED, the permissive view holds every other fork at the value that admits rows (for NO_CRITERION_OUTCOME, its first admitted value).

## Questions as they will be asked

### SEAM

Header: Seam
Ask call: 1

Question: SEAM (DESIGN-03): May Phase 36 evaluators be exercised on fixtures with applicability supplied through a test-only seam (EVAL-03)? Under real EMS authority at pin 62a8955d all 21 controls refuse at applicability (W1-02). 34-REVIEW-PACKET.md § SEAM shows the counts the derivation computes for each option. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the fork stays not ruled.

- `Admit the seam`: Phase 36 may supply applicability to evaluators on fixtures through a test-only seam.
- `Do not admit`: Phase 36 supplies no applicability to evaluators on fixtures.
- `Not ruling now`: SEAM is recorded as NOT_RULED and listed open.

### CRITERIA_SOURCE

Header: Criteria
Ask call: 1

Question: CRITERIA_SOURCE (DESIGN-03): Are per-control criteria to be developer-ruled, or are the criteria the design record proposes admitted as Hayes proposals? At pin 62a8955d the EMS catalog carries no description for any of the 21 controls. Thresholds the record lists as unruled stay unruled under either option. 34-REVIEW-PACKET.md § CRITERIA_SOURCE shows the counts the derivation computes for each option. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the fork stays not ruled.

- `Developer-ruled`: Criteria are admitted only as the developer rules them.
- `Hayes proposals`: The design record's proposed criteria are admitted as Hayes proposals.
- `Not ruling now`: CRITERIA_SOURCE is recorded as NOT_RULED and listed open.

### NO_CRITERION_OUTCOME

Header: No criterion
Ask call: 1

Question: NO_CRITERION_OUTCOME (DESIGN-03): What does a control with no admitted criterion emit? Every approved-profile row carries when_authority_absent UNSUPPORTED, and the existing demo1a evaluators fall back to UNSUPPORTED with EVALUATION_CRITERION_UNDECLARED. This fork does not change either count in this phase; it determines what Phase 36 emits for such a control. 34-REVIEW-PACKET.md § NO_CRITERION_OUTCOME shows the computed figures. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the fork stays not ruled.

- `Emit UNSUPPORTED`: A control with no admitted criterion emits UNSUPPORTED.
- `Emit AUTHORITY_GAP`: A control with no admitted criterion emits AUTHORITY_GAP.
- `Not ruling now`: NO_CRITERION_OUTCOME is recorded as NOT_RULED and listed open.

### VOCABULARY

Header: Vocabulary
Ask call: 2

Question: VOCABULARY (DESIGN-03, topic four, first of its two questions): Which outcome vocabulary may Phase 36 evaluators emit? Every approved-profile row has human_review_triggers []. Whether presence-only controls count is the next question, PRESENCE_ONLY, recorded separately. 34-REVIEW-PACKET.md § VOCABULARY shows the counts the derivation computes for each option. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the fork stays not ruled.

- `Six-token set`: Evaluators emit the six CONTROL_OUTCOMES tokens: PASS, FAIL, UNSUPPORTED, HUMAN_REVIEW_REQUIRED, AUTHORITY_GAP, NOT_APPLICABLE.
- `No-PASS set`: Evaluators emit EVIDENCE_PRESENT_UNASSESSED, EVIDENCE_MISSING, EVIDENCE_CONFLICTING, EVIDENCE_INSUFFICIENT, UNSUPPORTED, HUMAN_REVIEW; the schema refuses PASS, COMPLIANT and EFFECTIVE.
- `Not ruling now`: VOCABULARY is recorded as NOT_RULED and listed open.

### PRESENCE_ONLY

Header: Presence
Ask call: 2

Question: PRESENCE_ONLY (DESIGN-03, topic four, second of its two questions): Do controls whose proposed criterion observes artifact or text presence only count as fixture-evaluable? The design record tags those rows PRESENCE_ONLY by rule (comparison kind ARTIFACT_PRESENT or TEXT_PATTERN_PRESENT). Presence is not treated as effectiveness under either option. 34-REVIEW-PACKET.md § PRESENCE_ONLY lists the rows and shows the counts the derivation computes for each option. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the fork stays not ruled.

- `Count them`: Presence-only controls route to human review and count as fixture-evaluable.
- `Do not count`: Presence-only controls emit their recorded reason and do not count as fixture-evaluable.
- `Not ruling now`: PRESENCE_ONLY is recorded as NOT_RULED and listed open.

### EMS_ACQUISITION

Header: EMS evidence
Ask call: 2

Question: EMS_ACQUISITION (DESIGN-03): How is EMS-class evidence (EMS-CTRL-075) to be acquired in Phase 35? No fixture may carry a fabricated EMS-issued record (ACQ-04). This fork does not change either count in this phase; it determines the form of the Phase 35 EMS-class seam. 34-REVIEW-PACKET.md § EMS_ACQUISITION shows the computed figures. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the fork stays not ruled.

- `Supplied artifact`: EMS-class evidence enters as a file read of a supplied, digest-bound artifact with provenance.
- `Service call`: EMS-class evidence enters through a call to an EMS service, an egress target a later run request would name.
- `Not ruling now`: EMS_ACQUISITION is recorded as NOT_RULED and listed open.

### CTRL_033

Header: CTRL-033
Ask call: 2

Question: CTRL_033 (DESIGN-03): Is EMS-CTRL-033 UNSUPPORTED by design in this milestone, or is it assessed on a narrower claim? Rebuild-and-compare is outside the read-only, fixture-only scope (REQUIREMENTS.md § Future Requirements). 34-REVIEW-PACKET.md § CTRL_033 shows the design record's row for EMS-CTRL-033 and the counts the derivation computes for each option. No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the fork stays not ruled.

- `By design`: EMS-CTRL-033 is recorded UNSUPPORTED by design in this milestone.
- `Narrower claim`: EMS-CTRL-033 is assessed on the narrower claim its design row states.
- `Not ruling now`: CTRL_033 is recorded as NOT_RULED and listed open.
