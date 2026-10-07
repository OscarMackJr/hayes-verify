# Phase 36: Collectors & Evaluators (21 Controls) - Research

**Researched:** 2026-10-07
**Domain:** Pure, capability-free per-control evidence evaluation over Phase 35 acquisition output; a
developer-ruled criteria checkpoint; a post-ruling pre-registration. Python 3.12.10, pytest 8.4.2,
jsonschema 4.26.0, ruff 0.16.3 (all in `./.venv`). No new packages.
**Confidence:** HIGH on repo mechanics (every pin below was read in this session); MEDIUM on the
proposed module split and chain mapping (design recommendations, marked `[ASSUMED]` where they are not
a locked decision).

<user_constraints>
## User Constraints (from CONTEXT.md)

### Locked Decisions

Fixed before the discussion and not re-opened (DESIGN-03 rulings, ruling commit R
`01bd6f1720c168d2c11f70d1167d8592062ff710`, `34-CHECKPOINT-DESIGN-GATE.md`,
`docs/demo3/DESIGN_RULING_RECORD.json`):
- SEAM = "Admit the seam" (`ADMIT_TEST_ONLY_SEAM`)
- CRITERIA_SOURCE = "Developer-ruled" (`DEVELOPER_RULED_CRITERIA`). Hayes proposals in the design record
  are **not** admitted criteria.
- NO_CRITERION_OUTCOME = "Emit UNSUPPORTED"
- VOCABULARY = "Six-token set" (`SIX_TOKEN_CONTROL_OUTCOMES`)
- PRESENCE_ONLY = "Count them" (`PRESENCE_ONLY_COUNTED_AS_HUMAN_REVIEW`)
- EMS_ACQUISITION = "Supplied artifact" (consumed by Phase 35)
- CTRL_033 = "By design" (`CTRL_033_UNSUPPORTED_BY_DESIGN`)

`docs/demo3/EXPECTED_COUNTS.json` reads fixture_evaluable 0/21 and live_reachable 0/21; it stays
byte-unchanged. CLAUDE.md § Scope governs unamended. Hayes never sets an EMS value. Certified
demo1a/demo1b code, schemas and records, the approved profile, `.gitignore`, `pyproject.toml` and any
`conftest.py` stay byte-stable.

D36-01..17 (17 developer selections of 2026-10-07, each the "(Recommended)" option; one part, excluding
the four no-criterion rows in D36-04, is orchestrator reasoning):
- **D36-01** A blocking criteria checkpoint inside Phase 36. `checkpoint:human-verify gate="blocking"`,
  never auto-approvable, never answered by agent text; asked only through the orchestrator's own
  AskUserQuestion in the main session, recorded verbatim (question as asked, options in order,
  selection, free-text notes), committed alone with an explicit path before any tracking write. The
  executor reaching it halts and returns. Pattern is 34-06 and `34-CHECKPOINT-DESIGN-GATE.md`. A partial
  ruling closes only the items ruled; an "Other" free-text condition is recorded verbatim and leaves that
  item not ruled.
- **D36-02** One item per control with a proposed criterion: the 17 SEAM-dependent rows minus CTRL-033,
  so 16 controls (009, 010, 011, 012, 013, 014, 015, 017, 018, 019, 020, 021, 022, 039, 042, 079).
  Options: admit as proposed / do not admit / not ruling now, plus Other. At most 4 items per
  AskUserQuestion call.
- **D36-03** Thresholds are separate value questions: REVIEW_COUNT (CTRL-010, CTRL-039), TAG_PATTERN
  (CTRL-013), SAMPLE_SIZE (CTRL-014), each with concrete value options plus Other. A control whose
  criterion is admitted but whose threshold is unruled stays UNSUPPORTED under a distinct reason (e.g.
  `THRESHOLD_NOT_DEVELOPER_RULED`; planner fixes the spelling). 16 + 4 = 20 items, about 5 calls.
- **D36-04** CTRL-033 is not asked (ruled "By design", stays UNSUPPORTED). The four no-criterion rows
  (030, 052, 062, 075) are not asked either; they carry recorded unsupported reasons, not proposals.
- **D36-05** Mid-phase placement. Wave order: (1) collectors, the shared comparison engine, the
  evidence-quality chain, the degraded-input matrix, and the seam isolation; (2) a freeze, then a review
  packet **built by code** with the questions pinned, as in 34-05; (3) the blocking checkpoint; (4) a
  ruled-criteria record built by code, bound to the ruling commit, and wired into the evaluators, as in
  34-07; (5) the new pre-registration. The developer rules on machinery that already exists and is
  tested.
- **D36-06** Re-pre-register after the ruling: a new record (e.g.
  `docs/demo3/EXPECTED_COUNTS_POST_CRITERIA.json`), derived by code from the ruled-criteria record, bound
  to the criteria-ruling commit, committed before Phase 37 begins. `EXPECTED_COUNTS.json` is
  byte-unchanged. Phase 37 compares against both and reports both differences.
- **D36-07** Pure comparison kinds, proven with test-only criteria: FIELD_EQUALS, FIELD_AT_LEAST,
  FIELD_IN_SET, ARTIFACT_PRESENT and TEXT_PATTERN_PRESENT are each a pure function of
  `(observed, criterion)` (D35-03 pattern). Tests drive each with synthetic criteria that live **only
  under `tests/`**. A named sweep proves no synthetic criterion value appears in `src/` or in the
  ruled-criteria record.
- **D36-08** An admitted presence-only control never yields PASS. For 011, 017, 020, 021, 042 and 079
  (and 033, were it ever admitted), artifact present emits `HUMAN_REVIEW_REQUIRED`. A named test fails if
  any presence-only control emits PASS. An absent artifact goes through the chain as missing or failing.
- **D36-09** A clean mismatch is FAIL: a well-formed observation that differs from an admitted, ruled
  FIELD_* expectation yields `FAIL`, with a reason code naming the field and the expected and observed
  values. Degraded inputs never reach the comparison, because the evidence-quality chain stops them
  first.
- **D36-10** "Positive" means PASS. The chain stops degraded input before any comparison, so
  HUMAN_REVIEW_REQUIRED on a degraded input is also refused. Degraded input yields its evidence-quality
  outcome or UNSUPPORTED.
- **D36-11** The degraded-input matrix runs twice per control: six degraded kinds under the real
  ruled-criteria record **and** under a test-only "all admitted" criteria set. A clean-input leg under
  test criteria proves each control *can* reach PASS or HUMAN_REVIEW_REQUIRED, so each refusal is
  load-bearing. Each check gets its own disarm/restore leg. A moved module or an ImportError is not a
  RED. For the four supplied-artifact classes, "tampered" means a digest mismatch against the Phase 35
  binding.
- **D36-12** The seam lives under `tests/` only. Evaluators take applicability as an argument. On the
  live path it comes from real EMS authority, which refuses all 21 with
  `EMS_NOT_APPLICABLE_RULE_ABSENT`. The test-only supplier is a module under `tests/`, never under
  `src/`. The named EVAL-03 test walks the transitive import closure of every `src/hayes_verify/demo3_*`
  module and proves none reaches the seam. A planted import (negative control) proves the walk fires.
- **D36-13** Seam values are stamped with a closed marker (e.g. `applicability_source: TEST_ONLY_SEAM`).
  Phase 36 defines the marker and its closed enum in its evaluator-output contract. That contract must
  be able to reject a stamped result where a live result is required, and a named test proves the
  rejection. Phase 37's package schema must refuse it (carried forward).
- **D36-14** Applicability comes first in the chain. The applicability refusal precedes evidence quality
  and the criterion check. Under real authority every control stops at
  `EMS_NOT_APPLICABLE_RULE_ABSENT` (agrees with W1-02 and live_reachable 0/21).
- **D36-15** Per-control functions over a shared engine. Each of the 21 controls gets a named collector
  and evaluator in `demo3_*`, named per control as in demo1a (`evaluator_ems_ctrl_009`, ...). Each
  delegates to the shared pure comparison kinds and to a shared evidence-quality chain *copied* from
  `demo1a_control_evaluators.py`, never imported from it. Constants equal their own names; reason tuples
  are derived from the enforced chain.
- **D36-16** Collectors read Phase 35 output only: the demo2 per-class status map and the observations
  channel (D35-13), validated against `docs/demo3/ACQUISITION_OUTPUT.schema.json`. They never
  re-acquire and never read raw fixture files. They never parse the opaque supplied-artifact bytes of
  030, 052, 062 and 075 (D35-05); those four take their recorded UNSUPPORTED reason after the status and
  digest checks.
- **D36-17** Unattended run, stopping only at: the D36-01 blocking checkpoint; any forced change to an
  existing assertion; any edit to a pinned or certified file; any Critical review finding (gap-closed
  before close).

### Claude's Discretion
- Module names in `demo3_*` (collectors, evaluators and the comparison engine in one module or several),
  the record and schema file names, the test module and function names, and the layout of the tests/-only
  seam and synthetic criteria. New test modules stay outside the `test_demo1a_phase*_governance` glob
  families and are assigned in `tests/suite_shards.json`.
- Exact reason-code spellings: the threshold-unruled code, the mismatch codes, and the seam marker
  constant.
- Concrete value options for each threshold question at D36-03, offered without a preference; every
  option a value the developer could rule, never a recommended one.
- Evidence-quality chain order within a class, following demo1a's documented rationale, with
  applicability first (D36-14).

### Deferred Ideas (OUT OF SCOPE)
- **Carried to Phase 37:** the new package schema must refuse any control result stamped
  `TEST_ONLY_SEAM` (D36-13), proven by a named test with a negative control. Phase 37 compares against
  both `EXPECTED_COUNTS.json` and the post-criteria pre-registration (D36-06).
- Criterion thresholds the D36-01 checkpoint leaves unruled stay in REQUIREMENTS § Future Requirements.
- Out of scope: the package schema, the end-to-end run and the replay (Phase 37); the run request (Phase
  38); transport and allowlist growth; CTRL-033 rebuild-and-compare.
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| EVAL-01 | Each of the 21 controls has a per-control collector and an evaluator that compares observed content against its criterion as DESIGN-03 rules, or emits its recorded unsupported reason; no outcome from artifact presence alone unless a ruling admits it | § Design-record table (what each row reads and compares), § Proposed architecture (engine, chain, presence-only gate), § Don't Hand-Roll, § Open Question 1 (where observed content comes from) |
| EVAL-02 | Named degraded-input test: missing, malformed, conflicting, insufficient, unsupported, tampered never yield a positive outcome, for every control | § Degraded-input matrix design, § demo2 disarm/restore precedent, § Validation Architecture |
| EVAL-03 | Admitted test-only seam is structurally unreachable from the live path, proven by an import-closure test with a negative control | § Import-closure walk recipe, § Stamping design, § Validation Architecture |
</phase_requirements>

## Summary

Phase 36 is almost entirely a pattern-copy exercise with ten repo-specific traps. The patterns are
mature and local: the demo1a chain (`demo1a_control_evaluators.py:184-404`), the demo2 per-position
disarm/restore legs (`tests/test_demo2_chain_load_bearing.py:253-366`), the Phase 34 freeze, packet,
checkpoint, record, pre-registration sequence (`34-05..34-08`, builders in `tests/demo3_*_builder.py`),
and the launcher's `import_closure` analyser (`tests/test_aa4_launcher_purity.py:104-151`). No external
package is needed.

The traps are the substance of this research. **Four need a decision before planning is final**, and
two of those are developer stops under D36-17:
(1) **Observed content has no source.** Phase 35 observations are opaque digest references only (record
id, `content_sha256`, kind `OPAQUE_DIGEST_REFERENCE`); R35-P2 explicitly deferred "fact extraction for
repository/platform" to Phase 36 collectors, but D36-16 says collectors consume Phase 35 output only.
A FIELD_EQUALS on `enforce_admins.enabled` cannot be evaluated from a digest. (2) **Two existing
assertions are forced to change** by any new outcome-assigning `demo3_*` source module: the SEC-23-01
outside-glob count (`== 47`, `tests/test_demo1a_profile_boundaries.py:1101`) and the
`_OUTSIDE_GLOB_ROUTING_EXEMPTIONS` set (`== 9`, `:540-552`, `:1044-1045`). Phase 35 handled the first by
a planning-time developer ruling (R35-P1). (3) **`derive` cannot produce the post-criteria counts**:
`ENABLING_VALUES["CRITERIA_SOURCE"]` contains only `HAYES_PROPOSED_CRITERIA`
(`src/hayes_verify/demo3_support_derivation.py:76-83`), so under the actual ruling every criterion row
reads `CRITERION_NOT_DEVELOPER_RULED` and always will. (4) **The design record does not give the
developer concrete things to rule for three rows**: CTRL-042's proposed `expected` is a description
("infrastructure scanner name"), not a literal pattern; 013/014/039 compare across collections with no
stated aggregation rule; the single-slot `minimum_count 1` makes INSUFFICIENT structurally unreachable
for most controls.

**Primary recommendation:** Build Wave 1 as three outcome-separated source modules (comparison kinds
with no outcome tokens; collectors with no outcome tokens; one evaluators module), register them in one
pre-ruled commit, add an injected `observed_content` input verified against the Phase 35 digests, derive
the post-criteria counts by transforming the design rows from the ruled-criteria record and calling the
unchanged `derive`, and surface the four decisions above at plan time through the orchestrator's own
AskUserQuestion.

## Architectural Responsibility Map

This phase has no web tiers; the owning layers are the repo's own.

| Capability | Primary Layer | Secondary Layer | Rationale |
|------------|--------------|-----------------|-----------|
| Pure comparison kinds, evidence-quality chain, per-control collectors/evaluators | `src/hayes_verify/demo3_*` (stdlib-only, no I/O) | — | Capability-free layer; closure swept by D35-15 test |
| Applicability supply (live) | Real EMS authority resolved by the test/driver layer (`demo1a_applicability_resolution`), passed as an argument | — | `src/demo3_*` must not import the resolver (closure reaches git reader / subprocess) |
| Applicability supply (seam) | `tests/` only | — | D36-12; EVAL-03 proves unreachable from src |
| Observed content supply | Test/driver layer injects bytes keyed by record id, verified against Phase 35 digests | `src/demo3_*` collector verifies the digest | See Open Question 1 |
| Synthetic criteria | `tests/` only | — | D36-07 |
| Review packet, checkpoint skeleton, ruled-criteria record, counts record builders | `tests/demo3_*_builder.py` | `docs/demo3/*` (outputs) | Matches Phase 34 (`tests/demo3_design_gate.py`, `demo3_ruling_builder.py`, `demo3_counts_builder.py`) |
| Developer ruling | Orchestrator's own AskUserQuestion, main session | `.planning/phases/36-*/36-CHECKPOINT-CRITERIA-GATE.md` | CLAUDE.md § Human checkpoints |

## Standard Stack

### Core
| Library | Version | Purpose | Why Standard |
|---------|---------|---------|--------------|
| Python stdlib (`hashlib`, `json`, `typing`, `__future__`) | 3.12.10 | The only imports any `demo3_*` src module needs | Matches `demo2_supplied_artifact_seam` allowlist `{__future__, hashlib, typing}` (`tests/test_demo2_layer_confinement.py:39-43`); `json` is network-free and passes the D35-15 sweep [VERIFIED: codebase] |
| pytest | 8.4.2 | Test runner, `monkeypatch.setattr` / `undo` for disarm legs | Already the repo runner [VERIFIED: `./.venv/Scripts/python.exe -c`] |
| jsonschema | 4.26.0 | Draft 2020-12 closed-schema validation of new records and the evaluator-output contract | Already used by `tests/test_demo3_expected_counts.py:26` [VERIFIED: venv] |
| ruff | 0.16.3 | Lint **only the files a task edits** | Repo pin; never repo-wide (CLAUDE.md) [VERIFIED: venv] |

### Supporting (existing test helpers to import, not rewrite)
| Helper | Path | Use |
|--------|------|-----|
| `import_closure`, `assert_pure` | `tests/test_aa4_launcher_purity.py:104-151` | EVAL-03 and purity walks |
| `network_reach_problems`, `layer_modules`, `_plant`, `discovery_token_hits` | `tests/test_demo2_layer_confinement.py:65-176` | Automatic coverage of new `demo3_*` modules |
| `canonical_text`, `inject_at`, `open_object_problems`, `cap_problems` | `tests/demo3_schema_checks.py` | Closed-schema and cap negative controls |
| `render_checkpoint_skeleton`, `asked_item_problems`, `ruled_variant`, `checkpoint_state`, `agent_authored_checkpoint_text` | `tests/demo3_design_gate.py:562-783` | Template for the Phase 36 gate helper (copy, do not edit) |
| `_record`, `_plain_envelope`, `_supplied_envelope`, `_seams_with`, `_target`, `_minimum_counts`, `_stub_seam`, `CLASSES`, `KWARG_BY_CLASS` | `tests/test_demo2_evidence_acquisition.py:30-161` | Build Phase 35 `acquire_six_class_evidence` outputs for fixtures |
| `recorded_fixture_seams`, `seam_for`, `artifact_bytes` | `tests/demo2_fixture_corpus.py` | The four supplied-class recorded fixtures |

### Alternatives Considered
| Instead of | Could Use | Tradeoff |
|------------|-----------|----------|
| One big `demo3_control_evaluation.py` | Three modules (comparison, collectors, evaluators) | One module is one SEC-23-01 bump but forces the collector and comparison code to carry outcome tokens and be exempted; three modules is +2 bumps but only the evaluators module needs the routing exemption (recommended) |
| New derivation module | Transform rows, call unchanged `derive` | No new src module and no edit to `demo3_support_derivation.py` (its tests pin it) (recommended) |

**Installation:** none. **Version verification:** `./.venv/Scripts/python.exe -c "import pytest, jsonschema"`
ran clean in this session.

## Package Legitimacy Audit

No external package is installed or recommended by this phase, so slopcheck was not run and there is
nothing to audit. `jsonschema` and `pytest` are already in the venv and already used by committed tests.

| Package | Registry | Age | Downloads | Source Repo | slopcheck | Disposition |
|---------|----------|-----|-----------|-------------|-----------|-------------|
| (none new) | — | — | — | — | n/a | — |

**Packages removed due to slopcheck [SLOP] verdict:** none. **Flagged [SUS]:** none.

## Input Facts the Planner Needs

### 1. The 21 design-record rows (`docs/demo3/PER_CONTROL_DESIGN_RECORD.json`, sha256 `275c8f5c…`)

Row shape [VERIFIED: codebase, JSON read]: `control_id`, `control_name`, `disclosures[]`, `ems_facts{}`,
`evidence_class`, `fork_dependencies[]`, `observation{reads,statement}`,
`proposal{kind, comparison_kind, expected, statement, unruled_thresholds[]}` or
`proposal{kind: UNSUPPORTED_REASON, code, note}`, `proposal_label: "Hayes proposal"`,
`slots[{slot_id, evidence_class, minimum_count, minimum_count_basis, shape_basis, source}]`. Every slot is
`minimum_count 1`, basis `DECLARED`. Shape basis: 15 `PUBLISHED_API_SHAPE`, 5 `REPOSITORY_BLOB_CONTENT`, 4
`NO_REAL_EXEMPLAR` (the four supplied classes).

| Control | Class | Reads | Kind / expected | Unruled threshold | Slots (min 1 each) |
|---|---|---|---|---|---|
| 009 | REPOSITORY | `enforce_admins.enabled` | FIELD_EQUALS `true` | — | S009_BRANCH_PROTECTION |
| 010 | REPOSITORY | `required_pull_request_reviews.required_approving_review_count` | FIELD_AT_LEAST `UNRULED` | REVIEW_COUNT | S010_BRANCH_PROTECTION |
| 011 | REPOSITORY | CODEOWNERS blob path at pinned SHA | ARTIFACT_PRESENT `present` (PRESENCE_ONLY) | — | S011_CODEOWNERS_BLOB, S011_BRANCH_PROTECTION |
| 012 | REPOSITORY | `required_signatures.enabled` | FIELD_EQUALS `true` | — | S012_BRANCH_PROTECTION |
| 013 | REPOSITORY | `rulesets[].target`, `rulesets[].conditions.ref_name.include` | FIELD_IN_SET `UNRULED` | TAG_PATTERN | S013_RULESETS |
| 014 | REPOSITORY | `closingIssuesReferences.totalCount` over a PR sample | FIELD_AT_LEAST `UNRULED` | SAMPLE_SIZE | S014_PULL_REQUESTS |
| 015 | REPOSITORY | `is_template` | FIELD_EQUALS `true` | — | S015_REPOSITORY_METADATA |
| 017 | REPOSITORY | declared standard document path at pinned SHA | ARTIFACT_PRESENT `present` (PRESENCE_ONLY) | — | S017_STANDARD_BLOB |
| 018 | REPOSITORY | `security_and_analysis.secret_scanning.status` | FIELD_EQUALS `enabled` | — | S018_REPOSITORY_METADATA |
| 019 | REPOSITORY | HTTP status of vulnerability-alerts endpoint | FIELD_EQUALS `204` | — | S019_VULNERABILITY_ALERTS |
| 020 | REPOSITORY | `license.spdx_id` | ARTIFACT_PRESENT `present` (PRESENCE_ONLY) | — | S020_LICENSE |
| 021 | REPOSITORY | `sbom.packages` | ARTIFACT_PRESENT `present` (PRESENCE_ONLY) | — | S021_SBOM |
| 022 | PLATFORM | `security_and_analysis.dependabot_security_updates.status` | FIELD_EQUALS `enabled` | — | S022_REPOSITORY_METADATA, S022_VULNERABILITY_ALERTS |
| 030 | SERVICE | supplied DR test record | UNSUPPORTED `OWNER_ISSUED_RECORD_ONLY` | — | S030_DR_TEST_RECORD |
| 033 | REPOSITORY | workflow text at pinned SHA | TEXT_PATTERN_PRESENT `lockfile-pinned install command` (PRESENCE_ONLY, CTRL_033 fork) | — | S033_WORKFLOW_BLOB |
| 039 | REPOSITORY | `environments[].protection_rules[].reviewers` | FIELD_AT_LEAST `UNRULED` | REVIEW_COUNT | S039_ENVIRONMENTS, S039_WORKFLOW_BLOB |
| 042 | PLATFORM | workflow text at pinned SHA | TEXT_PATTERN_PRESENT `infrastructure scanner name` (PRESENCE_ONLY) | — | S042_WORKFLOW_BLOB |
| 052 | ORGANIZATIONAL | supplied policy statement / attribution manifest | UNSUPPORTED `OWNER_ISSUED_RECORD_ONLY` (carries disclosure `EVIDENCE_AUTHORITY_DISAGREEMENT_NOT_REPRODUCED_AT_PIN`) | — | S052_ATTRIBUTION_RECORD |
| 062 | APPLICATION | supplied schema/migration inventory | UNSUPPORTED `SHAPE_UNKNOWN` | — | S062_SCHEMA_INVENTORY |
| 075 | EMS | supplied record of EMS scan runs | UNSUPPORTED `EMS_ISSUED_RECORD_ONLY` | — | S075_EMS_SCAN_RECORD |
| 079 | REPOSITORY | `files.readme` and `files.security` | ARTIFACT_PRESENT `present` (PRESENCE_ONLY) | — | S079_COMMUNITY_PROFILE |

Presence-only set for D36-08 (design-record `PRESENCE_ONLY` fork tag): 011, 017, 020, 021, 033, 042,
079. D36-08 lists six plus 033; 042's kind is TEXT_PATTERN_PRESENT, so the HUMAN_REVIEW_REQUIRED mapping
applies to `TEXT_PATTERN_PRESENT` and `ARTIFACT_PRESENT` verdicts both. [VERIFIED: codebase]

Fork dependencies on every criterion row: SEAM, CRITERIA_SOURCE, NO_CRITERION_OUTCOME, VOCABULARY;
presence-only rows add PRESENCE_ONLY; 033 adds CTRL_033; the four supplied rows depend on
NO_CRITERION_OUTCOME (075 also EMS_ACQUISITION).

### 2. Phase 35 output the collectors consume

Entry: `acquire_six_class_evidence(*, profile_provider, target_provider, repository_evidence_provider,
platform_evidence_provider, service_evidence_provider, organizational_evidence_provider,
application_evidence_provider, ems_evidence_provider, minimum_counts) -> dict`
(`src/hayes_verify/demo2_evidence_acquisition.py:997-1075`). Return:
`{module: "demo2_evidence_acquisition", schema_version: "1.0.0", mode: "FIXTURES_ONLY", run:{state
RUN_ACCEPTED|RUN_REFUSED, primary_reason, reasons, checks}, classes:{<six class names>: entry}}`.

Each class entry has exactly 14 closed keys (schema `ACQUISITION_OUTPUT.schema.json`, class
`properties`): `checks, disclosure, evidence_source_class, minimum_count, observations, primary_reason,
provenance, reasons, records, seam_refusal, slot_id, source_failure, status, unreadable_items`.

- `status` enum (12): `ACQUIRED`, `SOURCE_UNAVAILABLE`, `EVIDENCE_ARTIFACT_REFUSED`,
  `EVIDENCE_RECORD_NOT_FIXTURE_MARKED`, `EVIDENCE_RECORD_MALFORMED`, `EVIDENCE_WRONG_CLASS`,
  `EVIDENCE_RECORD_ID_NOT_UNIQUE`, `EVIDENCE_SUPPLIED_METADATA_MALFORMED`,
  `EVIDENCE_REPOSITORY_COMMIT_MISMATCH`, `ACQUISITION_INCOMPLETE`, `EVIDENCE_MISSING`,
  `CLASS_NOT_WALKED_RUN_REFUSED` (`demo2_evidence_acquisition.py:202-248`).
- `records` (non-empty only for `ACQUIRED` and `ACQUISITION_INCOMPLETE`): the frozen six fields only:
  `evidence_record_id` (`EV-NNNN`), `evidence_source_class`, `source` (`fixture:` prefix),
  `acquisition_method`, `recorded_at_utc`, `content_sha256`.
- `observations`: one per kept record, exactly
  `{evidence_record_id, content_sha256, observation_kind: "OPAQUE_DIGEST_REFERENCE"}`; schema pins the
  kind as a `const`. `observation_binding_problems(result)` (`:1078-1112`) checks one-to-one
  correspondence and cross-class id uniqueness.
- Supplied classes (service, organizational, application, EMS) additionally carry `slot_id`,
  `provenance{issuer,supplied_by,original_locator}` and `disclosure{...}`; repository/platform carry
  `slot_id None`.
- **No record carries a slot id or a control id for repository/platform classes**, and no observation
  carries any field value. [VERIFIED: codebase]

Fixtures that exist: `tests/fixtures/demo2/{service,organizational,application,ems}/{artifact.txt,
supplied.json}` (inert placeholders, `fixture_marker "synthetic fixture, not an issued record"`, issuer
`FIXTURE_SYNTHETIC`); demo1a `tests/fixtures/demo1a/platform/platform_response_ems_ctrl_{022,042}.json`
(a placeholder `response` with no GitHub-shaped fields; digest is `sha256(json.dumps(response,
sort_keys=True))`); `tests/fixtures/demo1a/target_repositories/fixture_target_repositories.json` (git
history with README, SECURITY.md, CODEOWNERS, ci.yml). **No fixture carries any observed value for the
16 criterion controls.** `tests/fixtures/demo3/` does not exist yet. [VERIFIED: codebase]

### 3. The demo1a chain to copy (certified; copy, never import)

`src/hayes_verify/demo1a_control_evaluators.py`:
- Chain `_EVIDENCE_QUALITY_CHECKS` (`:184-189`), first match wins, order
  `EVIDENCE_UNSUPPORTED` > `EVIDENCE_MISSING` > `EVIDENCE_CONFLICTING` > `EVIDENCE_INSUFFICIENT`;
  `EVIDENCE_QUALITY_CODES` derived by comprehension (`:193`); predicates are resolved through
  `globals()` at call time (`_evidence_quality_codes`, `:395-404`) so a rebinding is observed. Polarity:
  a predicate returns True when its condition **applies** (opposite of demo2's chain, where True means
  the check passes) (`:320-325`).
- Constants equal their own names (`:126-139`); `STOP_OUTCOME = "UNSUPPORTED"` spelled once (`:121`).
- 21 one-line `evaluator_ems_ctrl_NNN(bundle)` delegating to the chain (`:413-494`);
  `evaluate_control_evidence` / `evaluate_control(bundle, applicability)` / `evaluate_every_control`
  return `{control_result, unresolved_condition, input_problem}` and never raise (`:615-656`,
  `:781-814`, `:848-919`). Evaluators are resolved through `globals()` by name
  (`_evaluator_function_name`, `:260-268`).
- Applicability gate `_applicability_problem` / `_is_resolved_applicable` (`:674-728`): an applicability
  record is a dict with `applicability`, `code` and `applicability_rule_citations`; non-applicable,
  absent or malformed are governed stops with codes `EVALUATOR_NOT_INVOKED`,
  `APPLICABILITY_RECORD_ABSENT`, `APPLICABILITY_RECORD_MALFORMED`. Resolver tokens are restated as
  pinned local constants with an equality test (`:152-161`).
- Frozen `control_result` (eight closed keys: `control_id, control_version, outcome, rationale{summary
  (20-2000 chars), condition_codes}, evidence_citations, applicability_rule_citations,
  authority_gap_reason, provenance{collector_id, evaluator_id}`). The Phase 21 schema forces **PASS and
  FAIL to cite at least one evidence record**, NOT_APPLICABLE to cite an applicability rule, UNSUPPORTED
  and HUMAN_REVIEW_REQUIRED to carry `authority_gap_reason null` (`schemas/demo1a_assessment_package.
  schema.json`, `$defs/control_result`). Phase 36's outputs must satisfy these when Phase 37 packs them.
- Collector pattern (`demo1a_control_collectors.py`): `CONTROL_BINDINGS` 21 triples with a cardinality
  guard raising (not `assert`) (`:80-130`); `collector_ems_ctrl_NNN` one-liners (`:318-399`);
  `_class_evidence_bundle` is total (`:206-288`); `assemble_control_evidence` resolves collectors via
  `globals()` (`:402-459`). Stated limit: records associate to a control **by class**, so same-class
  controls receive identical record tuples and "deciding which record answers which control is an
  evaluator concern for a later phase" (`:29-33`). That later phase is this one.
- Outcome vocabulary: `CONTROL_OUTCOMES = (PASS, FAIL, UNSUPPORTED, HUMAN_REVIEW_REQUIRED,
  AUTHORITY_GAP, NOT_APPLICABLE)` (`demo1a_contracts.py:274-281`). Do not import `demo1a_contracts`
  (its closure reaches a filesystem call site, `demo1a_control_evaluators.py:17-26`); restate tokens and
  pin equality from the test side.

### 4. Derivation, EXPECTED_COUNTS and the 34-05..34-08 sequence

`derive(rows, ruling, applicability_records)` (`demo3_support_derivation.py:202-247`) gives each control
`fixture_evaluable{value,reason}` and `live_reachable{value,reason}`. Blocking reasons are computed from
`ENABLING_VALUES` (`:76-83`): CRITERIA_SOURCE enables only `HAYES_PROPOSED_CRITERIA`, and
`DEVELOPER_RULED_CRITERIA` maps to the blocking reason `CRITERION_NOT_DEVELOPER_RULED` (`:94`).
Therefore under the actual ruling **every criterion row reads `CRITERION_NOT_DEVELOPER_RULED` for all
time**: that is exactly the committed 17 + 1 + 2 + 1 distribution in `EXPECTED_COUNTS.json`. The reason
set is pinned by `PINNED_FIXTURE_REASONS` in `tests/test_demo3_support_derivation.py:61-77` (13 members; a
new reason code in `derive` would break it).

`EXPECTED_COUNTS.json` shape [VERIFIED: JSON read]: `applicability_basis{authority_blob, authority_path,
ems_pin, resolver}`, `control_total 21`, `controls[{control_id, fixture_evaluable{reason,value},
live_reachable{...}}]`, `defined_terms`, `design_record{path,sha256}`, `fixture_evaluable_{count,
complement,reason_counts[{count,reason}]}`, `live_reachable_*`, `open_forks[]`, `record_kind`,
`ruled_forks[{fork_id,fork_value,moves_counts}]`, `ruling_record{path, ruling_commit, sha256}`,
`schema_version "1"`, `statement` ("These figures are an expectation ... not a measurement").
Builder `tests/demo3_counts_builder.py` (`build_expected_counts`, `build_inputs`, `build_counts_schema`
which **enumerates the record's own reasons**, `render_expected_counts_markdown`, `write_outputs`),
reading real applicability through `demo1a_applicability_resolution.resolve_control_applicability` with
`m.EMS_ROOT` (the sibling `../ems` checkout; commands must never touch it, a hook denies it).

The 34-05..34-08 sequence to copy [VERIFIED: plans read]:

| Step | Plan | Artifacts | Named tests to mirror |
|---|---|---|---|
| Freeze + packet + unruled record | 34-05 | `tests/demo3_design_gate.py` (`FROZEN_DESIGN_RECORD_SHA256`, `QUESTIONS`, `OFFERED_OPTIONS`, `ASK_CALLS`, `render_review_packet`, `render_checkpoint_skeleton`), `34-REVIEW-PACKET.md`, `34-CHECKPOINT-DESIGN-GATE.md` unruled | `tests/test_demo3_design_gate.py`: `test_review_packet_figures_are_computed_by_derive`, `test_review_packet_carries_no_agent_conclusion`, `test_design_record_digest_is_pinned`, `test_questions_are_pinned_neutral_and_within_tool_limits`, `test_checkpoint_record_shape_unruled_and_ruled`, `test_checkpoint_record_states_it_is_never_auto_approvable`, `test_asked_item_check_fires_on_an_altered_question_or_label`, `test_asked_item_check_fires_on_an_unoffered_selection_or_a_bare_other`, `test_checkpoint_state_is_not_performed_until_a_ruling_exists` (15 tests) |
| Pre-gate task + blocking checkpoint | 34-06 | RED-OBSERVATIONS ledger section; Task 2 `checkpoint:human-verify gate="blocking"`, `autonomous: false`; orchestrator asks, writes verbatim, commits the record alone (R) with `git rev-list --count K..T` = 0 before | pre-gate verify one-liner asserts `(7,'NOT_PERFORMED',[None]*7,[None]*7,False)` |
| Ruling record bound to R | 34-07 | `tests/demo3_ruling_builder.py`, `DESIGN_RULING_RECORD.{json,schema.json}` | `tests/test_demo3_design_ruling_record.py`: `test_ruling_record_binds_to_the_ruling_commit`, `test_the_ruling_record_is_judged_against_the_checkpoint_at_head`, `test_the_built_record_transcribes_the_checkpoint_verbatim`, `test_ruling_input_follows_the_label_map_and_never_maps_free_text`, `test_the_ruling_builder_refuses_an_unperformed_checkpoint`, `test_every_object_level_rejects_an_undeclared_key`, `test_the_ruling_schema_caps_are_pinned_by_measured_values` |
| Pre-registered counts | 34-08 | `tests/demo3_counts_builder.py`, `EXPECTED_COUNTS.{json,schema.json,md}` | `tests/test_demo3_expected_counts.py`: `test_counts_record_binds_to_the_ruling_commit` (parent single, `diff_tree_blobs` changed == `[checkpoint path]`, record absent at R), `test_the_committed_counts_equal_derive_over_the_frozen_record_and_the_ruling`, `test_counts_record_requires_a_committed_ruling_record`, `test_each_count_and_complement_sum_to_21`, `test_the_counts_state_they_are_an_expectation_not_a_measurement`, `test_reason_enums_are_exactly_this_records_values` |

Checkpoint mechanics reused from certified demo1a (imports allowed in tests/): `NOT_YET_RULED_SENTINEL`,
`RULING_SECTION_HEADING_PATTERN`, `ruling_record_problems` from `demo1a_profile_consumption_gate`.
34-05..34-08 each carry the S1-S12 standing rules from `34-01-PLAN.md` (porcelain count N0, no concurrent
pytest, explicit-path commits, LF-only writes); copy them.

### 5. Existing pins that Phase 36 touches (names and paths)

| Pin | Path / name | Phase 36 consequence |
|---|---|---|
| SEC-23-01 outside-glob count | `tests/test_demo1a_profile_boundaries.py:1039-1106`: `len(outside) == 47` (`:1101`), `new_since_phase_23` frozenset of 12 names, `len(outside - new_since_phase_23) == 35` | Each new `src/hayes_verify/*.py` module bumps 47 and adds its name; **forced assertion change = D36-17 stop**. Precedent R35-P1 (`35-PLANNING-RULINGS.md`): developer selection at plan time, scoped to the named modules only |
| Routing exemptions | `:540-552` `_OUTSIDE_GLOB_ROUTING_EXEMPTIONS` (9) and `test_the_outside_glob_routing_exemptions_are_the_measured_set` (`:1039-1045`, `len == 9`) | `_assigns_an_outcome` (`:555-576`) flags any non-docstring string constant equal to a `CONTROL_OUTCOMES` member or any name in `_OUTCOME_COLLECTION_NAMES`, and `_fallback_bypasses` requires a routing call into `demo1a_profile_approval_gate`. An evaluators module that spells `"PASS"` becomes a tenth member: **forced change, developer stop**. Precedent D30-11 (`demo1b_evidence_acquisition.py`, earned by a named spy test) and 26-03 |
| Network-import sweep | `tests/test_demo2_layer_confinement.py:90-99` `test_every_demo2_and_demo3_module_closure_is_network_free` globs `src/hayes_verify/demo2_*.py` and `demo3_*.py` automatically | New modules covered with no edit; add each to `PRE_REGISTERED_TOPS` only by an additive new test (editing the dict is a forced edit of an existing literal; prefer a new test file) |
| Discovery-token sweep | same file `:54-62,160-190`: tokens `applicability`+`_state`, `run_`+`evaluation`, `Evaluator`+`Registry`, `collect_repository_`+`evidence`, `live_`+`evaluat`, and bare word `sup`+`ported` | Applies to Phase 35 file set only; Phase 36 must add its own sweep over Phase 36 files (new test, same helper) |
| Phase 15 discovery | `src/hayes_verify/demo0_component_discovery.py:225,246,266,297-298`: signatures are source token `applicability_state` (src/hayes_verify), symbol `EvaluatorRegistry`, symbol `collect_repository_evidence`, filename glob `*live_evaluat*` + content token `live_evaluat` | New src modules must not spell these tokens, define those symbols, or have `live_evaluat` in a filename. The scoped bare-noun `evaluator` search covers `aa4_*.py` only, so `evaluator_ems_ctrl_009` and a module named `demo3_*evaluators*` are fine. Run `tests/test_demo0_*.py` (background) after adding a module. `src/hayes_verify/evaluator_registry.py` and `evaluator_families/` already exist untracked (Wave 2D); do not collide |
| Live-path EMS-value sweep | `tests/demo3_w1_builder.py:86-101` `LIVE_PATH_GLOBS = src/hayes_verify/demo2_*.py, demo3_*.py, docs/demo3/*, tests/fixtures/demo2/**/*, tests/fixtures/demo3/**/*`; six regexes incl. `\bKNOWN_TRUE\b`, `\bKNOWN_FALSE\b`, `HAYES_HYPOTHETICAL_`; test `test_no_hayes_ems_value_on_the_live_path` (`tests/test_demo3_w1_reach.py:113`) | Every new src module, every new `docs/demo3/*` record, and every `tests/fixtures/demo3/**` file is swept. The seam and synthetic criteria must live **outside** these globs (e.g. `tests/demo3_applicability_seam.py`, not under `tests/fixtures/demo3/`) and src must never spell the six patterns |
| Shard manifest | `tests/suite_shards.json` (3 shards, files sorted, `unsharded_collected 4995`, recorded per-shard `collected` 1985/1443/1567) and `tests/test_suite_shard_partition.py` (`test_every_test_file_is_assigned_to_exactly_one_shard`, `test_the_recorded_collected_counts_sum_and_clear_the_ast_floor`: recorded `collected` must be ≥ the AST floor) | Add each new `tests/test_demo3_*.py` to a shard's sorted list in the creating commit. Phase 35 added its files to shard 2 without touching counts (`29337cc574`). Phase 35's last measured shard times were 2688 / 3119 / 2733 s against a 3600 s ceiling; shard 2 has the least headroom. New tests here are pure and fast, so shard 2 is acceptable, but record the time and re-check (re-sharding threshold 3600) |
| Line-length / carve-out | `tests/test_lint_line_length_regression.py:555` `test_no_tracked_python_file_carries_an_over_length_line`, `:953` no tab/wide character, `_PINNED_UNGATED_E501_*` | Any `src`/`tests` `.py` line over 100 columns fails only in the full suite. No non-ASCII glyphs (em dash) in `.py`; the design gate builds one with `chr(0x2014)` (`demo3_design_builder.py:91`). A ruff-clean long string literal can still fail the carve-out pin |
| Credential sweep | `tests/test_aa4_suite_credential_sweep.py:351` `test_no_real_credential_or_key_material_in_the_repository` scans tracked and untracked paths | Do not write token-shaped strings in fixtures or docs; never use an in-repo `--basetemp` |
| Network-capable import confinement | `tests/test_aa4_suite_offline.py:559` `test_suite_wide_network_capable_imports_are_confined` (AA4 surface only) | Not reached by `demo3_*` files, but no `demo3_*` or test helper may import `subprocess`/`socket`/`urllib` (test builders may call git via `hayes_verify.demo1a_git_reader`, as Phase 34 does) |
| Certified code byte-stable | `tests/test_demo2_layer_confinement.py:45-52,146-157` pins sha256 of `demo1a_evidence_acquisition.py` and `demo1b_evidence_acquisition.py`; `.gitignore`, `pyproject.toml`, `conftest.py` pinned elsewhere | Never edit; copy |
| Phase 34 derivation | `tests/test_demo3_support_derivation.py` pins `d.ADMITTED_VALUES`, `FORK_IDS`, the 13-member reason sets (`:50-92`) and asserts `outcome_token_problems(MODULE_SOURCE) == []` (`:357-366`) | Do not edit `demo3_support_derivation.py` |

### 6. Import-closure walk recipe (EVAL-03, SC3)

`import_closure(source: Path, module_name: str) -> (tops: set[str], dynamic: list[(module, call)])`
(`tests/test_aa4_launcher_purity.py:104-141`). It records the **first dotted component of every import
target, whether or not it resolves** (`tops.add(top)` runs before the first-party check, the CR-04
fail-closed rule), recurses only into `hayes_verify.*` modules `find_spec` can resolve, and flags
`FORBIDDEN_CALLS` dynamic sites (`import_module`, `__import__`, `open`, ...). Consequences for EVAL-03:

- A `tests/` seam module is a plain top-level name, e.g. `demo3_applicability_seam`. If any `src`
  closure imports it, that name lands in `tops`. The EVAL-03 assertion is therefore
  `SEAM_TOP not in tops and "tests" not in tops` for every `layer_modules()` entry whose stem starts
  with `demo3_`, plus `dynamic` containing no `import_module`/`__import__`/`eval`/`exec`.
- Negative controls, following `test_the_network_sweep_fires_on_*` (`tests/test_demo2_layer_confinement.py:
  102-134`): plant in `tmp_path` (module name `planted.<name>`) (a) a direct `import demo3_applicability_seam`,
  (b) aliased and function-local forms, (c) `from tests import demo3_applicability_seam`, (d) a dynamic
  `__import__("demo3_applicability_seam")` site, and (e) a transitive plant that imports the REAL
  first-party `hayes_verify.demo1a_git_reader` with the forbidden set widened to `subprocess`, because
  only real resolvable modules are followed (a made-up `hayes_verify.planted_*` passes vacuously, see the
  docstring at `:7-9`). Build the planted statements from fragments (`"im" + "port "`) so the test file
  never spells them contiguously.
- Assert the walk is not vacuous: `swept` is non-empty and includes every Phase 36 module stem, and
  `import_closure` is the launcher's own function (copy `test_the_sweep_uses_the_launcher_analyser`).
- Add a stamp-reachability assertion that the seam module name is spelled in **no** `src` file (AST
  `Constant`/`Name` walk), distinct from import reach. The marker value `TEST_ONLY_SEAM` is allowed in
  src (it is the closed enum value the evaluator output contract must be able to reject).

## Architecture Patterns

### System Architecture Diagram

```
 tests/ driver layer (fixtures, seam, synthetic criteria, ruled-criteria record loader)
   |
   |  1 acquire_six_class_evidence(8 injected zero-arg seams)  ->  acquisition_output (Phase 35)
   |  2 observed_content {record_id: bytes}  (injected; Open Question 1)
   |  3 applicability_records [{control_id, applicability, code, applicability_source}]
   |        real path: resolve_control_applicability (demo1a) -> all 21 refuse
   |        seam path: tests/demo3_applicability_seam.py -> stamped TEST_ONLY_SEAM
   |  4 criteria {control_id: criterion|ruled-record}   (ruled record or test-only all-admitted)
   v
 src/hayes_verify/demo3_control_collectors.py   (no outcome tokens)
   per control: bind control -> slot ids (design record) -> class entry -> select records/observations
   verify: status, observation binding, sha256(content) == observation.content_sha256 (tamper)
   -> bundle {control_id, class_status, slots[{slot_id, records, observed|None}], problems[]}
   v
 src/hayes_verify/demo3_control_evaluators.py   (the only outcome-assigning module)
   chain, first match wins:
     G0 control/binding         -> EVIDENCE_BUNDLE_MALFORMED
     G1 applicability (D36-14)  -> absent / malformed / not APPLICABLE (EMS_NOT_APPLICABLE_RULE_ABSENT)
                                   / unstamped / unknown source -> UNSUPPORTED  (EVALUATOR_NOT_INVOKED)
     G2 evidence quality        -> UNSUPPORTED, one condition code from the six degraded kinds
     G3 criterion availability  -> UNSUPPORTED: by-design reason | CRITERION_NOT_DEVELOPER_RULED
                                   | THRESHOLD_NOT_DEVELOPER_RULED | CTRL_033_UNSUPPORTED_BY_DESIGN_RULED
     G4 comparison (pure)       -> verdict MATCH | MISMATCH
          FIELD_* MATCH -> PASS ; MISMATCH -> FAIL (field, expected, observed in code)
          presence-only MATCH -> HUMAN_REVIEW_REQUIRED ; absent -> FAIL/missing per chain
   v
 {control_result (frozen 8 keys), unresolved_condition, applicability_source, input_problem}
   v  (Phase 37 only) package schema refuses applicability_source == TEST_ONLY_SEAM
 src/hayes_verify/demo3_comparison_kinds.py  (pure f(observed, criterion) -> verdict; no outcome tokens)
```

### Recommended Project Structure
```
src/hayes_verify/
├── demo3_comparison_kinds.py     # five pure kinds, verdict tokens only (no PASS/FAIL literals)
├── demo3_control_collectors.py   # 21 collector_ems_ctrl_NNN + binding table + tamper check
└── demo3_control_evaluators.py   # chain + 21 evaluator_ems_ctrl_NNN + outcome mapping
tests/
├── demo3_applicability_seam.py   # test-only supplier; stamps TEST_ONLY_SEAM; NOT under fixtures/demo3
├── demo3_synthetic_criteria.py   # test-only criteria, sentinel values distinct from any real value
├── demo3_criteria_gate.py        # packet/skeleton/questions/parser (copy of demo3_design_gate pattern)
├── demo3_criteria_builder.py     # ruled-criteria record + schema builder (copy demo3_ruling_builder)
├── demo3_post_criteria_builder.py# post-criteria counts builder (copy demo3_counts_builder)
├── demo3_evaluator_output_builder.py  # closed evaluator-output schema (copy demo2_schema_builder)
└── test_demo3_*.py               # see Validation Architecture
docs/demo3/
├── EVALUATOR_OUTPUT.schema.json
├── CRITERIA_RULING_RECORD.json / .schema.json
└── EXPECTED_COUNTS_POST_CRITERIA.json / .schema.json / .md
.planning/phases/36-collectors-evaluators-21-controls/
├── 36-REVIEW-PACKET.md
└── 36-CHECKPOINT-CRITERIA-GATE.md
```
Module naming constraint: no filename containing `live_evaluat`; `demo3_control_evaluators.py` is safe.
[ASSUMED: names are discretion; the three-way split is a recommendation]

### Pattern 1: chain walked through module globals (disarmable, copy exactly)
**What:** a tuple of `(CODE, "_predicate_name")`, walked first-match-wins, each predicate resolved with
`globals()[name]` at call time; `ALL_CODES = tuple(code for code, _ in CHAIN)`; one constant per code
whose value equals its name. **Why:** `monkeypatch.setattr(module, name, neutral)` is then observed, which
is the whole mechanism of a disarm leg. [VERIFIED: `demo1a_control_evaluators.py:395-404`,
`tests/test_demo2_chain_load_bearing.py:343-366`]

### Pattern 2: a load-bearing leg (copy `test_the_check_is_load_bearing`)
```python
# Source: tests/test_demo2_chain_load_bearing.py:343-366
before = driver();           _assert_refused_with(...)          # refusal fires
monkeypatch.setattr(module, predicate_name, _neutralised)       # disarm ONE predicate
after = driver();            follow_on(after)                    # pre-registered follow-on result
monkeypatch.undo()
restored = driver();         _assert_refused_with(...)          # restore: refusal fires again
```
Plus `test_every_chain_position_has_exactly_one_load_bearing_leg` (legs equal the declared chain, one
leg per position, driver name equals `_drive_<code lower>`) and
`test_each_declared_..._code_is_individually_reachable`.

### Pattern 3: pure kind proven by synthetic criteria (D36-07, D35-03 style)
Each kind is `kind(observed, criterion) -> verdict`; no module state, no import beyond `typing`. Tests
call it with criteria from `tests/demo3_synthetic_criteria.py` whose values are unmistakable sentinels
(e.g. `SYNTHETIC_ONLY_VALUE_A`), never any real expected value (`true`, `enabled`, `204`, `present`)
because the D36-07 sweep ("no synthetic value appears in `src/` or the ruled record") would false-positive
on a collision. Planted negative control: a src-like temp file containing a synthetic value must be
reported.

### Anti-Patterns to Avoid
- **Outcome literal outside the evaluators module.** One `"PASS"` string in the comparison or collector
  module makes it a second routing-exemption candidate. Keep verdict tokens (`MATCH`, `MISMATCH`) and
  condition codes distinct from the six outcome tokens, and assert it with a test.
- **Importing `demo1a_*` from `demo3_*`.** Closure then reaches subprocess (git reader) or a filesystem
  call site. Restate constants and pin equality from the test side.
- **A seam value that looks live.** An `APPLICABLE` record with no stamp must be refused, never
  defaulted to live (see Stamping).
- **Editing an existing literal** (`PRE_REGISTERED_TOPS`, `new_since_phase_23`) outside a ruled change.
- **Disarm by moving a module.** Memory: executors substitute ImportError for RED. The leg rebinds one
  predicate through `monkeypatch` and shows a pre-registered follow-on.

## Proposed Design Specifics

### Stamping (D36-13)
Evaluator output wraps the frozen `control_result` (which is closed at eight keys and cannot carry the
marker): `{control_result, unresolved_condition, applicability_source, input_problem}` with
`APPLICABILITY_SOURCES = ("EMS_AUTHORITY", "TEST_ONLY_SEAM")` closed. Proposed rules, all [ASSUMED]:
- The seam supplier stamps `applicability_source: "TEST_ONLY_SEAM"` on every record it returns.
- The real path stamps nothing in `src` (Hayes never sets an EMS value); the driver passes the
  resolver's record with `applicability_source "EMS_AUTHORITY"` added **only when the record is the
  resolver's own refusal**, or evaluators treat an `APPLICABLE` record lacking a recognised stamp as
  `APPLICABILITY_SOURCE_UNSTAMPED` (refuse). Under real authority all 21 are non-applicable anyway, so
  the live schema variant is exercised only through refusals.
- `docs/demo3/EVALUATOR_OUTPUT.schema.json` has a `live` variant in which `applicability_source` is a
  `const "EMS_AUTHORITY"` and a `fixture` variant where it is the closed enum. Named test
  `test_a_seam_stamped_result_is_rejected_where_a_live_result_is_required` validates a stamped result
  against the live variant and shows rejection, with its negative control (the same result minus the
  stamp, or stamped EMS_AUTHORITY, validates).

### Degraded-input matrix design (EVAL-02, D36-11)
Six kinds to chain codes (design recommendation; each constant equals its name) [ASSUMED]:

| Kind | Input construction (per class) | Chain code | Phase 35 status it also covers |
|---|---|---|---|
| missing | zero records/observed content for the slot | `EVIDENCE_MISSING` | `EVIDENCE_MISSING`, absent slot |
| malformed | content bytes unparseable, field absent or wrong type, malformed record | `EVIDENCE_MALFORMED` | `EVIDENCE_RECORD_MALFORMED`, `EVIDENCE_SUPPLIED_METADATA_MALFORMED`, `EVIDENCE_RECORD_NOT_FIXTURE_MARKED` |
| conflicting | two records for one slot with differing digests, or wrong class | `EVIDENCE_CONFLICTING` | `EVIDENCE_WRONG_CLASS`, `EVIDENCE_RECORD_ID_NOT_UNIQUE` |
| insufficient | fewer slot records than the control's slots (011, 022, 039 have two), or a sample below a ruled SAMPLE_SIZE (014) | `EVIDENCE_INSUFFICIENT` | `ACQUISITION_INCOMPLETE` |
| unsupported | class not acquired | `EVIDENCE_UNSUPPORTED` | `SOURCE_UNAVAILABLE`, `EVIDENCE_ARTIFACT_REFUSED`, `CLASS_NOT_WALKED_RUN_REFUSED`, `EVIDENCE_REPOSITORY_COMMIT_MISMATCH` |
| tampered | any digest disagreement among `record.content_sha256`, `observation.content_sha256`, `sha256(content)` | `EVIDENCE_TAMPERED` | none (a Phase 35 acquisition that passed its own digest check cannot produce it; the tampered input is a post-acquisition mutation) |

Outcome for every degraded input is `UNSUPPORTED` with the single winning code in
`rationale.condition_codes` (the demo1a design, `:121`, `:506`), never `AUTHORITY_GAP`. A control not
reaching G2 under real authority stops at G1 (`EMS_NOT_APPLICABLE_RULE_ABSENT`); the real-record regime
therefore asserts G1 first and the degraded kinds only under the seam-supplied applicable records.

**INSUFFICIENT is structurally thin.** Every slot `minimum_count` is 1, so for single-slot controls zero
records is `MISSING` and the demo1a "insufficient" state is unreachable (the same defect OQ2 solved in
demo1a by choosing 2, `demo1a_control_evaluators.py:168-173`). Per-control meaning must be pre-registered
by the plan, for example: multi-slot controls 011, 022, 039 (one slot present, one absent); 014 (a PR
sample smaller than the ruled SAMPLE_SIZE); and for the remaining single-slot controls, the plan must
state explicitly what an "insufficient" input is (recommended: observed content that contains the read
field's parent but fewer entries than the ruled threshold, or, where no threshold exists, record this
control as "insufficient reduces to missing" with a test that pins the equivalence). Do not invent a new
minimum count (an evaluator-owned policy minimum would be a Hayes-invented criterion).

**Disarm/restore legs.** The shared predicate is rebound through `monkeypatch`, and each control's own
evaluator function is driven (so there are 21 × 6 legs per regime). The follow-on must be pre-registered
per kind, because a malformed or missing input cannot reach a positive even when its predicate is
disarmed. Recommended per-kind design: construct each degraded input so that **the rest of the evidence
would satisfy the criterion** (a matching value plus the defect), so that after disarm the result is a
positive (`PASS` or `HUMAN_REVIEW_REQUIRED`) for the 16 criterion controls under the all-admitted test
set; for `missing` the follow-on is the next gate's non-positive result and the leg asserts the code
changed. For the four supplied-class controls and 033 no criterion exists in any regime (D36-04, D36-16):
their clean leg asserts the recorded UNSUPPORTED reason (not a positive), and the disarm follow-on is that
reason instead of the evidence-quality code. State this in the plan so the "can reach a positive" claim
is scoped to the 16 controls.

Matrix size: 6 kinds × 21 controls × 2 regimes = 252 refusal checks, 252 disarm legs, 42 clean legs, all
pure and sub-second each. The real-record regime cannot run until the ruled-criteria record exists
(Wave 4); build the regime as a parameter in Wave 1 and add the real-record leg in Wave 4.

### Presence-only gate (D36-08)
The comparison kinds return only a verdict. The evaluator maps verdict + control: for the presence-only
set, `MATCH -> HUMAN_REVIEW_REQUIRED`, never `PASS`. Test `test_no_presence_only_control_emits_pass`
drives all of 011, 017, 020, 021, 042, 079 (and 033 with a hypothetical test criterion) under the
all-admitted set with clean input and asserts the outcome set equals `{HUMAN_REVIEW_REQUIRED}`, with a
disarm leg on the mapping function. A human-review result needs a matching `unresolved_condition`
(`HUMAN_REVIEW_RESULT_WITHOUT_CONDITION` is a contracts problem code, `demo1a_contracts.py:265`), so the
evaluator must emit one.

### Where the ruled criteria live at runtime
`src` is pure (no file read). The ruled-criteria record is loaded by the test/driver layer and passed to
`evaluate_every_control(..., criteria=...)` as a mapping; the real-record regime and the synthetic regime
differ only in that argument. The record's per-control `decision` values map to G3 codes. The evaluator
validates the mapping's shape (closed keys, known kinds) and treats a malformed mapping as
`CRITERIA_MALFORMED`-style UNSUPPORTED, never a raise.

### Post-criteria counts without editing `derive`
Transform rows, then call the unchanged `derive`: for each of the 16 rows, if the ruled record admits the
criterion **and** (where the row has `unruled_thresholds`) the threshold is ruled, drop `CRITERIA_SOURCE`
from `fork_dependencies` (it is satisfied per control by the record); otherwise replace the proposal with
`{kind: UNSUPPORTED_REASON, code: CRITERION_NOT_DEVELOPER_RULED | THRESHOLD_NOT_DEVELOPER_RULED}`. Pass
the real ruling and real applicability records. CTRL-033 keeps its dependency and resolves to
`CTRL_033_UNSUPPORTED_BY_DESIGN_RULED` (already in `PINNED_FIXTURE_REASONS`). New reason code
`THRESHOLD_NOT_DEVELOPER_RULED` is not in the Phase 34 pinned set but is used only in the new record,
whose schema enumerates its own reasons (as `build_counts_schema` does). Expected range: fixture_evaluable
0..16; live_reachable 0 under every ruling (all 21 refuse at applicability). The record binds to the
criteria-ruling commit exactly as `test_counts_record_binds_to_the_ruling_commit` binds the Phase 34 one
(single parent, changed paths == `[checkpoint path]`, the record absent at that commit) and a named test
asserts `EXPECTED_COUNTS.json` is byte-unchanged (`git diff --quiet` plus a pinned sha256).

### Checkpoint item layout
20 items in 5 calls of at most 4 (D36-02/03), thresholds after their criteria:
1. 009, 010, 011, 012; 2. 013, 014, 015, 017; 3. 018, 019, 020, 021; 4. 022, 039, 042, 079;
5. REVIEW_COUNT(010), REVIEW_COUNT(039), TAG_PATTERN(013), SAMPLE_SIZE(014). A 6th call is needed if a
042 pattern question is added (Open Question 3). Offered options per criterion item: admit as proposed /
do not admit / not ruling now (no recommendation, per D36-03 and the Phase 34 `QUESTION_TAIL` neutrality
pin; `PREFERENCE_RE` at `demo3_design_gate.py:238` forbids `recommend|prefer|suggest|advis` in packet
text). Threshold options must be concrete values and unmarked. `ask-time` text must come from code
(print `QUESTIONS` as 34-06 does) so nothing is retyped.

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---------|-------------|-------------|-----|
| Transitive import walk | A new AST walker | `import_closure` from `tests/test_aa4_launcher_purity.py:104` | CR-04 fail-closed semantics, dynamic-site detection, already used by two sweeps |
| Closed-schema/negative-control helpers | Ad hoc schema checks | `tests/demo3_schema_checks.py` (`open_object_problems`, `inject_at`, `cap_problems`, `canonical_text`) | Same caps-pinned-by-measurement discipline (D34-03) |
| Checkpoint record grammar and parser | A new markdown format | Copy `tests/demo3_design_gate.py:562-783` and reuse `NOT_YET_RULED_SENTINEL`, `ruling_record_problems` | Grammar already proven against `agent_authored_checkpoint_text` and the verbatim-record tests |
| Ruling-commit binding | A new binding scheme | `reader.is_ancestor`, `reader.read_commit`, `reader.diff_tree_blobs`, `blob_at_commit` as in `test_demo3_expected_counts.py:76-93` | Tests may call git; src may not |
| Digest recomputation | A custom hash | `hashlib.sha256` over raw bytes (as `demo2_supplied_artifact_seam`) | Allowed import; identical to Phase 35 binding |
| Fixture acquisition output | Hand-built dicts | `acquire_six_class_evidence` with `_seams_with(...)` stubs | Keeps fixtures contract-valid (`test_orchestrator_acceptance_implies_schema_acceptance`) |
| Post-criteria counts | A second derivation | Row transform + unchanged `derive` | Preserves the Phase 34 pins |

**Key insight:** every control in this phase is a decision about what the evidence *means*, and the
repo's rule is that Hayes does not invent meaning. Anything not in the design record or a developer
ruling (aggregation across collections, a literal scanner pattern, a minimum count) must be asked or
recorded UNSUPPORTED, not coded.

## Runtime State Inventory

Not a rename/refactor/migration phase. Omitted.

## Common Pitfalls

### Pitfall 1: Observed content has no source (D36-16 vs R35-P2)
**What goes wrong:** collectors consume "Phase 35 output only", but that output carries digests, never
values (`demo2_evidence_acquisition.py:968-975`; schema pins `observation_kind` to one `const`).
R35-P2 says "fact extraction for repository/platform is deferred to Phase 36 collectors." Nothing today
can supply `enforce_admins.enabled`. **How to avoid:** add one injected input, `observed_content:
Mapping[evidence_record_id, bytes]`, held by the test/driver layer; the collector recomputes
`sha256(content)` and compares it with `observation.content_sha256` (this is also the "tampered"
detector) before parsing JSON. This does not edit the Phase 35 schema (byte-stable) and keeps collectors
from re-acquiring or reading files. It must be put to the orchestrator as an explicit planning decision
because it sits between D36-16 and R35-P2. For the four supplied classes the collector may hash the
opaque bytes but never parses them (D35-05, D36-16). **Warning signs:** a plan whose clean leg for 009
compares against a value that appears in no fixture.

### Pitfall 2: Records are not bound to controls for repository/platform classes
**What goes wrong:** records carry no slot id; demo1a stated "which record answers which control is an
evaluator concern." Controls 009, 010, 012 all read S0xx_BRANCH_PROTECTION; 018, 015 read REPOSITORY_
METADATA; 022 needs two slots. **How to avoid:** the injected content map carries `{record_id: {slot_id,
content}}`, and the collector selects by slot id from the design record's `slots` (read through the test
layer; src restates the 24 slot ids with an equality test against the record, as demo2 does at
`:164-173`). Two records for the same slot with different digests is `EVIDENCE_CONFLICTING`.

### Pitfall 3: Two forced assertion edits (developer stop)
SEC-23-01 count and routing-exemption set (see § Existing pins). Both must be settled **before Wave 1
executes**, through the orchestrator's AskUserQuestion at planning time, scoped to the named modules
(R35-P1 wording: "only the change it names; a further module is a new stop"). Register all three modules
in one ruling and one creating commit. The exemption is earned by a named test (D30-11 precedent
`test_the_run_assigns_no_outcome_of_its_own`): spy on the comparison and chain so every outcome the
evaluators module emits is produced by the verdict mapping, plus the SEC-23-01 bump landing in the same
commit as the modules. Also add the three new names to the `new_since_phase_23` set (derived 35 stays
unchanged).

### Pitfall 4: `derive` cannot count developer-ruled criteria
See § Post-criteria counts. Do not "fix" `ENABLING_VALUES`; that module is pinned by
`test_demo3_support_derivation.py` and a changed reason set breaks `PINNED_FIXTURE_REASONS`.

### Pitfall 5: Rows that give the developer nothing concrete to admit
- **042** `expected` is `infrastructure scanner name`; **033** `lockfile-pinned install command`: prose,
  not a pattern. "Admit as proposed" cannot give the evaluator a literal to match. 033 is not asked, but
  042 is. Either add a pattern value question for 042 (a 6th call) or record that 042, if admitted,
  stays UNSUPPORTED (`THRESHOLD_NOT_DEVELOPER_RULED`-class code) until a literal is ruled.
- **013, 014, 039** compare across collections (`rulesets[]`, a PR sample, `environments[].
  protection_rules[].reviewers`) and the design record states no aggregation (all/any/count/which
  environment). The packet must state each control's reading explicitly so the developer rules on it, or
  the evaluator invents one.
- **014** has two unknowns (sample size, and what `FIELD_AT_LEAST` is at least; the record lists only
  SAMPLE_SIZE).
- **017** reads "declared standard document path": which path is not recorded. Presence is judged by the
  slot's blob record only; do not hard-code a path.
Surface these in the review packet as facts and as planning decisions; do not resolve them in code.

### Pitfall 6: Banned tokens and symbols in src and docs
Do not spell `applicability_state`, `live_evaluat`, `run_evaluation`, `EvaluatorRegistry` or
`collect_repository_evidence` anywhere in Phase 36 files, and avoid the bare word `supported` (the
Phase 34/35 tests carry `test_no_bare_supported_word*`; write "evaluable"/"admitted"). Split tokens in
tests with `"live_" + "evaluat"`. Never write `HAYES_HYPOTHETICAL_`, `KNOWN_TRUE`, `KNOWN_FALSE` in any
src or `docs/demo3`/`tests/fixtures/demo3` file.

### Pitfall 7: The six outcome literals trip two different sweeps
`_assigns_an_outcome` (routing) and `outcome_token_problems` (demo3 derivation). The comparison and
collector modules should be outcome-free and proven so by a new AST test; only evaluators spell them.
A docstring mention is exempt from `_assigns_an_outcome` (`_docstring_nodes`) but not from every sweep.

### Pitfall 8: Disarm legs that prove nothing
Memory: executors substitute ImportError for RED; a subset run can hide mutation-kill regressions; a
shared builder that raises before the killer asserts disarms the mutant silently (20-05). Each leg must
(a) drive a refusal, (b) rebind one predicate with `monkeypatch`, (c) show a pre-registered different
result, (d) `monkeypatch.undo()`, (e) show the refusal again. Add the demo2-style `test_every_chain_
position_has_exactly_one_load_bearing_leg` so a position cannot lose its leg, and a test that each
condition code is individually reachable. Run the full Phase 36 test set (not a subset) after any change
to the shared chain.

### Pitfall 9: Synthetic fixture shaped to fit
Phase 32's 31-character cap met 33-36 character real values (memory). For any new cap (reason codes,
expected values such as `lockfile-pinned install command` at 31 chars, threshold values), cite
`docs/demo3/FIELD_LENGTH_MEASUREMENT.json` by a named test or list the field as structural-only with no
exemplar (D34-02, D34-03). Put real GitHub-shaped values in the fixtures for the 15 published-shape
controls, not values chosen to pass.

### Pitfall 10: Live-path and sweep scope
The seam, synthetic criteria and any positive-outcome fixture belong under `tests/` but **not** under
`tests/fixtures/demo3/` or `tests/fixtures/demo2/` (swept by `test_no_hayes_ems_value_on_the_live_path`).
New `docs/demo3/*` records are swept too. Check `.gitignore` is untouched (pinned population path).

### Pitfall 11: Repo-process hazards (CLAUDE.md and memory)
Interpreter always `./.venv/Scripts/python.exe`; never bare `python`, `git clean/reset/stash/checkout --`,
`ruff check --fix` or repo-wide ruff; lint only edited files, then run
`tests/test_lint_line_length_regression.py` (ruff clean is not the lint contract). No `--basetemp`.
One pytest process at a time; background anything over a minute; read pass/fail from pytest's own
summary line, never a piped exit code. Write scripts with the Write tool, not heredocs. Executors
reach for `git checkout --`: name the hand-revert path in dispatch prompts. Records written from the
orchestrator are LF-only; verify `count(b"\r") == 0` on raw bytes. Pass explicit `--files` paths to any
`gsd-sdk commit` (an empty list stages all of `.planning/`; a hook denies the tracking helpers; hand-write
tracking). Check porcelain count before and after each executor (scratch files).

### Pitfall 12: Checkpoint integrity
Never auto-approvable; the executor returns `## CHECKPOINT REACHED`; the orchestrator alone asks and
records verbatim; a partial ruling closes only the items ruled; `Other` leaves the item not ruled; the
ruling is committed alone before any tracking write and `git rev-list --count K..T` is 0 beforehand
(guard denies `git merge-base`; use `git rev-list HEAD | grep -cx <K>`). Relayed rulings trip the
poisoning flag: adjudicate from the orchestrator's own AskUserQuestion result and never discard or
re-rule a genuine record. The threshold items require a free-text-free closed value or `Other`; an
unruled threshold must yield `THRESHOLD_NOT_DEVELOPER_RULED`, never a default value.

## Code Examples

### Pure kind, total over any input (shape to copy)
```python
# Source: pattern of demo1a_control_evaluators.py predicates (total, no raise) + D35-03
from __future__ import annotations
from typing import Final

MATCH: Final[str] = "MATCH"
MISMATCH: Final[str] = "MISMATCH"

def field_equals(observed: object, criterion: object) -> str:
    """Total. `observed` is the field value already read; `criterion` is {'expected': ...}."""
    if not isinstance(criterion, dict) or "expected" not in criterion:
        return MISMATCH
    return MATCH if observed == criterion["expected"] else MISMATCH
```
Keep `bool` vs `int` distinct (`True == 1` in Python) and compare strings exactly: add a test that
`field_equals(1, {"expected": True})` and `("true", True)` are MISMATCH. The design record stores
`expected` as a string (`'true'`, `'204'`); decide in the plan how the engine types them (recommend
comparing the canonical JSON text of the observed scalar with the recorded string, and pin it).

### Disarm leg driver
```python
# Source: tests/test_demo2_chain_load_bearing.py:343-366 (adapted)
@pytest.mark.parametrize(("control", "kind"), CONTROL_KIND_PAIRS, ids=ids)
def test_each_control_each_kind_is_load_bearing(monkeypatch, control, kind):
    before = drive(control, kind, regime)               # UNSUPPORTED + code
    monkeypatch.setattr(evaluators, PREDICATE_OF[kind], _neutralised)
    after = drive(control, kind, regime)                # pre-registered follow-on
    monkeypatch.undo()
    restored = drive(control, kind, regime)             # refusal again
```

### EVAL-03 assertion skeleton
```python
# Source: tests/test_demo2_layer_confinement.py:65-99 (adapted)
def seam_reach_problems(sources):
    problems = []
    for path, module_name in sources:
        tops, dynamic = import_closure(path, module_name)
        if SEAM_TOP in tops or "tests" in tops:
            problems.append(f"{module_name}: reaches the seam")
        problems += [f"{module_name}: dynamic {c}" for _m, c in dynamic if c in FORBIDDEN_DYNAMIC]
    return problems
```

## State of the Art

| Old Approach | Current Approach | When Changed | Impact |
|--------------|------------------|--------------|--------|
| demo1a: every clean bundle ends `UNSUPPORTED / EVALUATION_CRITERION_UNDECLARED` | demo3: compare against a developer-ruled criterion, else a recorded UNSUPPORTED reason | Phase 36 | PASS/FAIL/HUMAN_REVIEW_REQUIRED reachable only under seam + clean evidence + admitted criterion + ruled threshold |
| demo1a: any acquisition failure refuses the whole run | demo2: per-class status map | Phase 35 | Collectors read a status per class |
| Phase 34 counts: criteria "not developer ruled" for 17 rows | Post-criteria record re-derived from the ruled record | Phase 36 (D36-06) | Phase 37 reports two differences |

**Deprecated/outdated:** nothing is retired. The demo1a `EVALUATION_CRITERION_UNDECLARED` fallback stays
in certified code; demo3 uses its own reason codes.

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | The injected `observed_content` map (record id to slot id and bytes), verified against the Phase 35 digests, satisfies D36-16 | Pitfall 1, Open Question 1 | If the orchestrator reads D36-16 literally, Phase 36 cannot evaluate any FIELD_* criterion; the whole phase design changes |
| A2 | Three source modules (comparison, collectors, evaluators) with one routing exemption | Alternatives, Pitfall 3 | A different split changes the SEC-23-01 target (47 to 50) and the developer's ruling text |
| A3 | Six degraded kinds map to the chain codes in the matrix table; `EVIDENCE_MALFORMED` and `EVIDENCE_TAMPERED` are new codes | Degraded-input matrix | Spelling is discretion; mapping of Phase 35 statuses to kinds could be argued differently |
| A4 | `applicability_source` stamp enum `{EMS_AUTHORITY, TEST_ONLY_SEAM}` and refusal of an unstamped `APPLICABLE` record | Stamping | Phase 37 package schema depends on the final spelling |
| A5 | Post-criteria counts by row transform then unchanged `derive` | Post-criteria counts | If the transform is judged to misstate the fork structure, a new derivation module (another SEC-23-01 bump) is needed |
| A6 | New tests placed in shard 2 | Existing pins | Shard 2 measured 3119 s of the 3600 s threshold; large non-pure tests could push it over |
| A7 | `../ems` is present and readable by the tests (not probed: a hook forbids touching it from commands) | Environment | Pre-registration builder and W1-02-style tests need it; Phase 35's suite run passed with it |
| A8 | 042 needs a literal pattern question or stays UNSUPPORTED | Pitfall 5 | An unresolved 042 makes the "admit as proposed" ruling unexecutable |

## Open Questions (RESOLVED)

1. **Where does observed content come from?** (Blocks Wave 1.) RESOLVED: R36-P1 (developer, `36-PLANNING-RULINGS.md`).
   - Known: observations are digest references (R35-P2); D36-16 forbids re-acquisition and raw fixture
     reads; R35-P2 deferred fact extraction to Phase 36 collectors.
   - Unclear: whether an injected content map is "Phase 35 output only".
   - Recommendation: orchestrator decision at planning (state it, record it as R36-P#), adopt the
     injected, digest-verified `observed_content` input. Do not edit the Phase 35 schema.
2. **Forced assertion edits (developer stop).** SEC-23-01 `47 -> 50` plus three names in
   `new_since_phase_23`; routing exemptions `9 -> 10` with the earning test. Ask once, before Wave 1,
   through the orchestrator's AskUserQuestion, scoped to the named modules. If the developer prefers a
   single module the figures become `47 -> 48` and `9 -> 10`. RESOLVED: R36-P2 (3 modules, 47->50, 9->10).
3. **Pattern for 042 and aggregation readings for 013/014/039.** Ask as value questions (a 6th call) or
   record these controls UNSUPPORTED with distinct codes when admitted but under-specified. RESOLVED: 36-07 adds five value items to the D36-01 checkpoint.
4. **Per-control meaning of INSUFFICIENT for single-slot, min-1 controls.** Plan must pre-register it. RESOLVED: 36-01 construction table.
5. **Typed comparison of the recorded string `expected`** (`'true'`, `'204'`) against JSON values. RESOLVED: 36-02/36-03 typed JSON-scalar reading.
6. **Which shard** carries the new files and whether to record a new measured time. RESOLVED: 36-01 S14 (shard-3).

## Environment Availability

| Dependency | Required By | Available | Version | Fallback |
|------------|------------|-----------|---------|----------|
| `./.venv/Scripts/python.exe` | everything | yes | 3.12.10 | none (bare `python` is denied) |
| pytest | all tests | yes | 8.4.2 | none |
| jsonschema | schema tests | yes | 4.26.0 | none |
| ruff | per-file lint | yes | 0.16.3 | none |
| git | builders and binding tests | yes | HEAD `f836400e8d` | none |
| Ruling commit R `01bd6f17…` in history | derivation inputs | yes | `git rev-list HEAD | grep -cx` printed 1 | none |
| `../ems` sibling checkout | applicability resolution in builders and W1-style tests | not probed (hook denies command access) | pin `62a8955d…` | none; tests only, via `m.EMS_ROOT` |

**Missing dependencies with no fallback:** none known. **Network:** none needed or permitted.

## Validation Architecture

### Test Framework
| Property | Value |
|----------|-------|
| Framework | pytest 8.4.2 |
| Config file | repository pytest config (no change allowed); `-p tests.aa4_suite_netblock` per `.planning/config.json` `workflow.test_command` |
| Quick run command | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo3_*.py tests/test_demo2_layer_confinement.py` |
| Full suite command | three serial shards per `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md` (about 40-50 min each; background, never foreground) |

The workflow's default sniff emits bare `python`; substitute the interpreter. The 600 s executor
watchdog kills long foreground runs: background anything over a minute.

### Phase Requirements to Test Map
Test names are proposals; the plans fix the spellings. All files are new and assigned in
`tests/suite_shards.json`.

| Req ID | Behavior | Test Type | Automated Command | File Exists? |
|--------|----------|-----------|-------------------|-------------|
| EVAL-01 | each pure kind returns MATCH/MISMATCH on synthetic criteria; total on hostile input; no outcome token in comparison/collector modules | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo3_comparison_kinds.py` | Wave 0 gap |
| EVAL-01 | per-control named test: compares (clean match PASS or HRR, clean mismatch FAIL with field/expected/observed) or emits its recorded unsupported reason (030/052/062/075/033) | unit | `... tests/test_demo3_control_evaluators.py` (`test_each_control_compares_or_emits_its_recorded_reason`, parametrised over 21) | Wave 0 gap |
| EVAL-01 | presence alone never PASS (011, 017, 020, 021, 042, 079; 033 hypothetical) with a disarm leg | unit | `... tests/test_demo3_control_evaluators.py::test_no_presence_only_control_emits_pass` | Wave 0 gap |
| EVAL-01 | collector binding table equals the 21 profile controls and the design record's slots; collectors total | unit | `... tests/test_demo3_control_collectors.py` | Wave 0 gap |
| EVAL-01 | no synthetic criterion value in `src/` or the ruled record | sweep | `... tests/test_demo3_synthetic_criteria_sweep.py` (planted control fires) | Wave 0 gap |
| EVAL-01 | ruled-criteria record: closed schema, built by code, bound to ruling commit, transcribes the checkpoint verbatim, caps pinned | structural | `... tests/test_demo3_criteria_ruling_record.py` | Wave 4 |
| EVAL-01 | post-criteria counts: sums to 21, equals derive over transformed rows, bound to ruling commit, `EXPECTED_COUNTS.json` byte-unchanged | structural | `... tests/test_demo3_expected_counts_post_criteria.py` | Wave 5 |
| EVAL-02 | 6 kinds × 21 controls × 2 regimes: no PASS and no HUMAN_REVIEW_REQUIRED; each refusal has a load-bearing disarm/restore leg; each condition code individually reachable; one leg per chain position | unit | `... tests/test_demo3_degraded_inputs.py tests/test_demo3_chain_load_bearing.py` | Wave 0 gap |
| EVAL-02 | clean-input leg under the all-admitted test set reaches PASS/HRR for the 16, recorded reason for the 5 | unit | `... tests/test_demo3_degraded_inputs.py::test_clean_input_can_reach_a_positive_outcome` | Wave 0 gap |
| EVAL-02 | tampered for the four supplied classes = digest mismatch against the Phase 35 binding | unit | `... tests/test_demo3_degraded_inputs.py::test_a_digest_mismatch_is_tampered_for_every_class` | Wave 0 gap |
| EVAL-03 | transitive closure of every `src/hayes_verify/demo3_*` reaches no seam; planted direct, aliased, local, dynamic and transitive imports fire | closure | `... tests/test_demo3_seam_isolation.py` | Wave 0 gap |
| EVAL-03 | stamped result rejected by the live schema variant; unstamped APPLICABLE refused; real authority refuses all 21 at G1 | schema/unit | `... tests/test_demo3_seam_isolation.py tests/test_demo3_evaluator_output.py` | Wave 0 gap |
| (guard) | purity/network/discovery/live-path sweeps over Phase 36 files | sweep | `... tests/test_demo2_layer_confinement.py tests/test_demo3_w1_reach.py tests/test_demo3_layer_hygiene.py` | existing + new |
| (guard) | checkpoint packet fidelity, pinned questions, record shape unruled and ruled, never auto-approvable | structural | `... tests/test_demo3_criteria_gate.py` | Wave 2 |

### Sampling Rate
- **Per task commit:** the new test file(s) for that task, plus
  `tests/test_demo1a_profile_boundaries.py tests/test_demo3_w1_reach.py tests/test_suite_shard_partition.py
  tests/test_lint_line_length_regression.py tests/test_demo2_layer_confinement.py` after any task that adds
  a module or test file (Phase 35's validation contract).
- **Per wave merge:** all `tests/test_demo3_*.py` and `tests/test_demo2_*.py`, plus `tests/test_demo0_*.py`
  in the background after any new src module (discovery-token collision).
- **Phase gate:** three serial shards, read from pytest's own summary lines; the baseline is the nine
  known failures plus the two S13 timeouts (`35-SUITE-RUN.md`); anything else is new.

### Wave 0 Gaps
- [ ] `tests/test_demo3_comparison_kinds.py`, `test_demo3_control_collectors.py`,
      `test_demo3_control_evaluators.py`, `test_demo3_degraded_inputs.py`,
      `test_demo3_chain_load_bearing.py`, `test_demo3_seam_isolation.py`,
      `test_demo3_evaluator_output.py`, `test_demo3_synthetic_criteria_sweep.py`,
      `test_demo3_layer_hygiene.py`
- [ ] `tests/demo3_applicability_seam.py`, `tests/demo3_synthetic_criteria.py`,
      `tests/demo3_fixture_content.py` (GitHub-shaped synthetic content for the 16, and the injected
      `observed_content` builder)
- [ ] Shard rows for every new test file in `tests/suite_shards.json`
- [ ] The R36-P1 developer ruling (SEC-23-01 and routing exemption) **before** the first module lands
- Framework install: none.

## Security Domain

`security_enforcement` is not set to false in `.planning/config.json` (absent = enabled).

### Applicable ASVS Categories

| ASVS Category | Applies | Standard Control |
|---------------|---------|-----------------|
| V2 Authentication | no | no credential is used or held (CLAUDE.md § Scope) |
| V3 Session Management | no | no session |
| V4 Access Control | yes | applicability gate first; seam unreachable from live path (EVAL-03); Hayes never sets an EMS value (`test_no_hayes_ems_value_on_the_live_path`) |
| V5 Input Validation | yes | total predicates (no raise on any input), closed schemas with `additionalProperties: false`, `json` parse inside a try with fail-closed codes |
| V6 Cryptography | yes | `hashlib.sha256` only; never hand-roll a digest |
| V10 Malicious Code / V14 Config | yes | import-closure and network sweeps; credential sweep |

### Known Threat Patterns

| Pattern | STRIDE | Standard Mitigation |
|---------|--------|---------------------|
| A degraded input yields PASS or HUMAN_REVIEW_REQUIRED | Tampering / Spoofing | chain stops it before the comparison; `test_degraded_input_never_yields_a_positive_outcome` (all 252) + one disarm leg per check |
| Seam-supplied applicability reaches the live path | Elevation of Privilege | `test_no_demo3_module_closure_reaches_the_seam` with planted controls; `test_a_seam_stamped_result_is_rejected_where_a_live_result_is_required` |
| Presence alone read as PASS | Spoofing | `test_no_presence_only_control_emits_pass` with its disarm leg |
| Observed content altered after acquisition | Tampering | `sha256(content) == observation.content_sha256` check; `test_a_digest_mismatch_is_tampered_for_every_class` |
| Hayes-invented criterion or threshold | Tampering (governance) | evaluators read criteria only from the injected ruled record; `test_an_unruled_threshold_emits_the_distinct_reason` and the synthetic-value sweep |
| Agent-authored ruling | Repudiation | `asked_item_problems`, `agent_authored_checkpoint_text` checks, `test_checkpoint_record_states_it_is_never_auto_approvable`; the checkpoint is human-only |
| Bare `python` shadows the repo (T-1-28) | Spoofing | every command here uses `./.venv/Scripts/python.exe`; the guard hook denies bare `python` |

**CLAUDE.md threat-model rule for the plans.** In each plan's `<threat_model>` register every `mitigate`
row must name its enforcing check by test function name or schema constraint, and any gate the plan
describes must be created by a task in the same plan (say which task). Seed rows above name checks that
do not exist yet; each plan that cites one must create it. Parse the threat block from the **last**
`<threat_model>` tag and assert the row count (a first-match audit printed "rows 0" on 22-12), and
exclude the threat block when auditing so a row cannot satisfy itself. The checkpoint rows are valid
mitigations only as `checkpoint:human-verify`; they are never auto-approved and never satisfied by agent
text.

## Proposed Wave and Plan Decomposition (consistent with D36-05)

Planning-time prerequisites (before Wave 1 executes): the two stops (Open Question 2) and the Open
Question 1 decision, asked through the orchestrator's own AskUserQuestion and recorded in
`36-PLANNING-RULINGS.md` (R35-PLANNING-RULINGS pattern). Everything after is unattended until the gate.

| Wave | Plan | Content | Notes |
|---|---|---|---|
| 1 | 36-01 | `demo3_comparison_kinds.py` + synthetic criteria + kinds tests + synthetic-value sweep | Lands with the SEC-23-01 bump for all three modules (ruled) or bumps per module as the ruling states |
| 1 | 36-02 | `demo3_control_collectors.py`, fixture content, binding/tamper tests | Outcome-free module test |
| 1 | 36-03 | `demo3_control_evaluators.py`: applicability-first chain, criterion availability, comparison mapping, presence-only gate, 21 evaluators, evaluator-output schema (closed, live/fixture variants) | Routing exemption earned here |
| 1 | 36-04 | Degraded matrix (synthetic regime) + per-check disarm legs + clean legs | Real-record regime added in 36-08 |
| 1 | 36-05 | EVAL-03: seam, stamping, closure test with planted controls; hygiene sweeps; shard rows | Run `tests/test_demo0_*.py` here |
| 2 | 36-06 | Freeze (digests of the design record and the Phase 36 machinery K), review packet built by code with pinned questions, unruled checkpoint skeleton, gate tests | The packet states each control's comparison reading and the 042/013/014/039 facts |
| 3 | 36-07 | Pre-gate confirmation (Task 1), then `checkpoint:human-verify gate="blocking"`, `autonomous: false` (Task 2) | An executor reaching Task 2 returns `## CHECKPOINT REACHED` |
| 4 | 36-08 | Ruled-criteria record + closed schema built by code from the committed checkpoint at R2, binding tests, wiring into the evaluators (argument), real-record regime of the matrix | Test repair for any pre-ruling assertion that fails by construction goes to the developer first |
| 5 | 36-09 | Post-criteria pre-registration (row transform + `derive`), record/schema/view, binding to R2, `EXPECTED_COUNTS.json` byte-unchanged test | Committed before Phase 37 |
| close | 36-10 | Three serial shards, code review (gap-close any Critical), validation, security, verification | Review rounds: Phase 27 took four; keep fixes additive |

Wave 1 plans 36-01..36-03 can run in order within one wave because 36-03 depends on the kinds and
collector constants; 36-04 and 36-05 depend on 36-03.

## Sources

### Primary (HIGH confidence): this repository, read in this session
- `.planning/phases/36-collectors-evaluators-21-controls/36-CONTEXT.md`, `.planning/REQUIREMENTS.md`,
  `CLAUDE.md`
- `docs/demo3/PER_CONTROL_DESIGN_RECORD.json`, `EXPECTED_COUNTS.json`, `DESIGN_RULING_RECORD.json`,
  `ACQUISITION_OUTPUT.schema.json`
- `src/hayes_verify/demo2_evidence_acquisition.py`, `demo3_support_derivation.py`,
  `demo1a_control_evaluators.py`, `demo1a_control_collectors.py`, `demo1a_contracts.py`,
  `demo0_component_discovery.py`
- `tests/test_demo2_layer_confinement.py`, `test_demo2_chain_load_bearing.py`,
  `test_demo3_support_derivation.py`, `test_demo3_expected_counts.py`, `test_demo3_w1_reach.py`,
  `test_demo1a_profile_boundaries.py:495-720,1039-1106`, `test_aa4_launcher_purity.py:104-151`,
  `test_suite_shard_partition.py`, `test_lint_line_length_regression.py`, `demo3_design_gate.py`,
  `demo3_w1_builder.py`, `demo2_fixture_corpus.py`, `suite_shards.json`
- `.planning/phases/34-*/34-06-PLAN.md`, `35-CONTEXT.md`, `35-PLANNING-RULINGS.md`, `35-SUITE-RUN.md`,
  `35-VALIDATION.md`

### Secondary / Tertiary
- None. No web or Context7 lookup was needed: no external library is involved.

## Metadata

**Confidence breakdown:**
- Standard stack: HIGH, stdlib plus tools already in the venv.
- Repo pins and precedents: HIGH, each read from source with line numbers.
- Architecture and chain mapping: MEDIUM, design recommendations marked `[ASSUMED]`.
- Pitfalls: HIGH for 1-4 and 6-7 (verified from code), MEDIUM for 5 (inferred from the design record's
  wording).

**Research date:** 2026-10-07
**Valid until:** 2026-11-06 (stable; re-check `test_demo1a_profile_boundaries.py` figures and the shard
timings if any other phase lands first)
