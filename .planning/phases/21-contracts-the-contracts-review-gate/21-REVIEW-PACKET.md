# Phase 21 -- Contracts Review Packet

**Prepared by an agent; it rules on nothing.** Every word below was written by the executor that
built plans 21-01..21-08. Nothing in this document is a developer ruling, an approval, a rejection or
a default. The developer's own ruling on each item lives only in
`21-CHECKPOINT-CONTRACTS-REVIEW.md`, never here.

**How to read this document.** Twenty items follow, in the order C1, C2, C3, R1..R5, D1..D7, J1..J5,
matching `21-08-PLAN.md`'s own objective table exactly. Each item's own section below carries the
material that table's question is asked about: schema paths, named enforcing tests, observed RED
evidence, decision-record alternatives and measured facts, or the judgement rows themselves. The
question text, the options and their order are not repeated per-item here -- they are pinned once, in
`21-08-PLAN.md`'s objective table, and the orchestrator copies them into the checkpoint record
verbatim from that one place.

**The twenty items, their headers and their sections below:**

| Id | Header | Section |
|----|--------|---------|
| C1 | C1 Target | § C1 |
| C2 | C2 Profile | § C2 |
| C3 | C3 Package | § C3 |
| R1 | R1 Enum | § R1 |
| R2 | R2 Evidence | § R2 |
| R3 | R3 NoResolve | § R3 |
| R4 | R4 AuthGap | § R4 |
| R5 | R5 NoScore | § R5 |
| D1 | D1 EMS pin | § D1 |
| D2 | D2 Marker | § D2 |
| D3 | D3 Volatile | § D3 |
| D4 | D4 Location | § D4 |
| D5 | D5 Wave 2D | § D5 |
| D6 | D6 Reuse | § D6 |
| D7 | D7 JSON form | § D7 |
| J1 | J1 Adapt 41 | § J1 |
| J2 | J2 Blocked12 | § J2 |
| J3 | J3 Ref 225 | § J3 |
| J4 | J4 NotRel 11 | § J4 |
| J5 | J5 ReviewSt | § J5 |

## Already ruled, not asked again

Context only -- none of the items below is re-asked by this checkpoint (CLAUDE.md's "Never re-open a
genuinely-performed checkpoint"). Every constraint already ruled stays in force exactly as ruled.

- The v4.0 milestone start rulings, `.planning/v4.0-MILESTONE-START-RULINGS.md` Q1 through Q15,
  including the origin/main-finding addendum (Q7-Q8) and the requirement-scoping addendum (Q9-Q12).
- Phase 20's own D20-17 (the presence class is decided in memory, within the four allowed git verbs,
  never by a new `hash-object` helper), D20-18 (D20-17's prohibition is scoped to the presence-class
  computation and to shipped code, not to every git-touching test), D20-19 (the narrower repository
  scoping alternative for closing T-20-38) and D20-20 (the developer's ruling widening
  `git_blob_id`'s reach outside the `demo1a_` namespace, ruled **"Narrow: allow it (Recommended)"**).
- The 2026-09-17 rulings on `20-UAT.md` item 2: (a) **"No: Phase 21 review suffices"** -- no
  Phase-20-local checkpoint was owed before this one; (b) **"Keep the widening"** -- D20-20's cost is
  accepted as shipped. Neither ruling reaches `20-UAT.md` item 1's own question, which is what J1-J4
  below are for.
- `21-DECISION-RECORD.md`'s own decision ids D21-01 through D21-16: the outcome enum reusing DEMO-0's
  tokens (D21-01), `NOT_APPLICABLE`'s applicability-rule citation (D21-02), the single `AUTHORITY_GAP`
  outcome with its closed reason vocabulary (D21-03), the run-level status's own closed enum (D21-04),
  the embedded-copy-plus-digest package shape (D21-05), the shared `$defs` schema reached by
  cross-file `$ref` (D21-06), the profile-consumption refusal gate enforcing "no approval, no
  consumption" a second time (D21-07), the committed-ruling-record citation shape (D21-08), this one
  blocking checkpoint's own shape (D21-09), the judgement tiers (D21-10), the gap-closure re-ask rule
  (D21-11), the git-ancestry measurement of "predates the ruling" (D21-12), the decision-record
  latitude rule (D21-13), the EMS-pin framing (D21-14), the origin/main-reuse item added to the
  decision record (D21-15) and the golden-package sweep-coverage proof (D21-16) -- and the two
  2026-09-17 amendments: D21-16a (narrowing D21-16's test citation to the sweep-coverage module this
  phase actually shipped, after research found the credential sweep's own fixed 13-file tuple does not
  reach a new golden location) and D21-05a (routing D21-05's canonical-JSON choice to this
  checkpoint's own D7, since the two in-repo serializers measurably disagree).

## C1 — Target contract (CONTRACT-01)

**Schema:** `schemas/demo1a_target_contract.schema.json`, `$id`
`https://hayes-verify.local/schemas/demo1a_target_contract.schema.json`. Shared definitions:
`schemas/demo1a_contract_defs.schema.json`, `$id`
`https://hayes-verify.local/schemas/demo1a_contract_defs.schema.json`.

**Fixture:** `tests/fixtures/demo1a/contracts/target_contract.valid.json` -- synthetic, `target_id`
`TARGET-demo1a-fixture`, `repository.commit_sha` `0123456789abcdef0123456789abcdef01234567`.

**What the shape says.** Repository identity is the commit SHA alone: no ref, branch, tag or other
movable-identity field exists anywhere in this shape. `additionalProperties: false` holds at every
object level (root and `repository`). `authority_domain` is pinned `DEMO_1A_FIXTURES_ONLY` and
`repository.repository_kind` is pinned `FIXTURE_REPOSITORY` -- the contract admits fixture
repositories only in v4.0; a live repository kind would be a contract change for a later phase's own
review.

**Every constraint, its named test and where it fired RED:**

| Constraint | Named test | RED evidence |
|---|---|---|
| `commit_sha` is exactly forty lowercase hex characters, no more, no less | `test_a_forty_hex_sha_boundary_accepts_forty_and_rejects_thirty_nine_and_forty_one` | `21-RED-OBSERVATIONS.md` § 21-01 Task 1 |
| A branch, tag, `HEAD`, `refs/` name or short SHA is rejected, not merely a bare string check | `test_a_target_contract_naming_a_branch_is_rejected`, `test_a_target_contract_naming_a_tag_is_rejected`, `test_a_target_contract_naming_a_short_sha_is_rejected` | `21-RED-OBSERVATIONS.md` § 21-01 Task 1 |
| The rejection is because of the `pattern`/`minLength`/`maxLength` constraint, not an accident of the fixture | `test_the_commit_sha_constraint_is_load_bearing` | `21-RED-OBSERVATIONS.md` § 21-01 Task 1 |
| A 40-hex SHA followed by a trailing newline is rejected (Python `re`'s `$` matches before a trailing newline) | `test_a_forty_hex_sha_followed_by_a_newline_is_rejected` | `21-RED-OBSERVATIONS.md` § 21-01 Task 2 |
| Upper-case or full-width-digit SHAs are rejected -- no normalisation | `test_an_uppercase_or_full_width_digit_sha_is_rejected` | `21-RED-OBSERVATIONS.md` § 21-01 Task 2 |
| An empty, null or missing `commit_sha`, and an empty `{}` contract, are rejected | `test_an_empty_null_or_missing_commit_sha_is_rejected` | `21-RED-OBSERVATIONS.md` § 21-01 Task 2 |
| An undeclared field (for example `branch`) beside a valid SHA is rejected, at every object level | `test_a_branch_field_beside_the_sha_is_rejected`, `test_every_object_level_rejects_an_undeclared_key`, `test_every_object_schema_declares_additional_properties_false`, `test_the_undeclared_key_ban_is_load_bearing` | `21-RED-OBSERVATIONS.md` § 21-01 Task 2 |
| The cross-file `$ref` into the shared `$defs` actually resolves (the vacuity trap) | `test_every_ref_in_the_contract_schemas_resolves_through_the_registry` | `21-RED-OBSERVATIONS.md` § 21-01 Task 1 (the positive-control leg) |
| `document_sha256` is independent of key insertion order | `test_document_sha256_is_independent_of_key_insertion_order` | -- (proof by construction over `aa4_run_record_sink.serialize_record`) |
| The `commit_sha` pattern is defined exactly once, in the shared `$defs` file | `test_the_commit_sha_pattern_is_defined_once_in_the_shared_defs` | -- |

## C2 — Supported-control profile (CONTRACT-02)

**Schema:** `schemas/demo1a_supported_control_profile.schema.json`, `$id`
`https://hayes-verify.local/schemas/demo1a_supported_control_profile.schema.json`.

**Fixture:** `tests/fixtures/demo1a/contracts/supported_control_profile.fixture_approved.json` --
carries `approval.approval_kind` `FIXTURE_APPROVAL_MARKER`, never a real developer ruling.

**What the shape says.** "A profile without an approval record cannot be consumed" (D21-07) is
enforced twice: structurally by this schema (`approval` is required at the root; `$defs.approval`
requires either a `DEVELOPER_RULING_RECORD` citing a committed ruling record, or an explicit
`FIXTURE_APPROVAL_MARKER` the consumption gate can never accept as real approval), and again at
consumption by `src/hayes_verify/demo1a_profile_consumption_gate.py`, a pure function that refuses a
schema-valid profile if its approval is not genuinely consumable. No free-text approver field exists
anywhere in this shape -- `additionalProperties: false` at every object level rejects one before the
`allOf` exclusivity rules are ever reached.

**The seven refusal codes, in precedence order (a profile failing more than one check is reported for
the first one this order names -- `demo1a_profile_consumption_gate.REFUSAL_CODES`):**

1. `PROFILE_APPROVAL_ABSENT` -- not a dict, or no `approval` key at all.
2. `PROFILE_APPROVAL_MALFORMED` -- `approval` fails `$defs.approval` schema validation.
3. `PROFILE_APPROVAL_IS_FIXTURE_MARKER` -- `approval_kind` is `FIXTURE_APPROVAL_MARKER`, refused
   unconditionally; no repository state, real or throwaway, can make a fixture-marked approval
   consumable.
4. `PROFILE_SCHEMA_INVALID` -- the whole document fails schema validation.
5. `PROFILE_SEMANTICALLY_INVALID` -- schema-valid but semantically wrong (`profile_semantic_problems`).
6. `PROFILE_APPROVAL_RECORD_NOT_AT_CITED_COMMIT` -- `blob_at_commit` cannot resolve the cited
   `.planning/` path to a blob at the cited commit.
7. `PROFILE_APPROVAL_RECORD_NOT_RULED` -- the cited blob fails to decode as UTF-8, or
   `ruling_record_problems` over its text is non-empty.

**The T-21-18 limit, disclosed rather than hidden.** This gate proves a ruling was *recorded* at the
cited commit -- that the path existed as a blob and its text carries at least one non-empty,
non-`NOT YET RULED` "Developer Ruling" section. It does **not** read what the ruling says: reading a
verbatim developer ruling for its meaning is an interpretation this minimal gate must not make by
inference (CLAUDE.md Section Human checkpoints). Phase 23's own approval gate (PROFILE-02) owns that
reading; T-21-18 records this as an accepted threat, not a gap this phase closes.

**Named tests, by refusal code and by structural constraint:**

| Refusal code / constraint | Named test |
|---|---|
| `PROFILE_APPROVAL_ABSENT` | `test_a_profile_without_an_approval_block_is_refused` |
| `PROFILE_APPROVAL_MALFORMED` / exclusivity of `ruling_record` and `fixture_marker` | the `$defs.approval` exclusivity and ruling-record-citation-shape controls in `tests/test_demo1a_supported_control_profile_schema.py` |
| `PROFILE_APPROVAL_IS_FIXTURE_MARKER`, unconditionally, even with a fully ruled repository | the fixture-marker-never-accepted-even-with-a-fully-ruled-repository proof in `tests/test_demo1a_profile_consumption_gate.py` |
| `PROFILE_SCHEMA_INVALID` / `PROFILE_SEMANTICALLY_INVALID` | the whole-document schema/semantic checks in `tests/test_demo1a_profile_consumption_gate.py` |
| `PROFILE_APPROVAL_RECORD_NOT_AT_CITED_COMMIT` | `test_an_approval_citing_a_path_absent_at_its_commit_is_refused` |
| `PROFILE_APPROVAL_RECORD_NOT_RULED` | the unruled and partially-ruled record refusal tests in `tests/test_demo1a_profile_consumption_gate.py`, and `test_ruling_record_problems_reports_each_problem_kind` |
| The refusal-code tuple itself, and the T-21-18 subprocess-reach proof | `test_require_consumable_profile_raises_with_the_refusal_code`, the refusal-code-tuple equality test |
| No free-text approver field anywhere; every object level rejects an undeclared key | `test_every_object_level_rejects_an_undeclared_key`, `test_every_object_schema_declares_additional_properties_false` |

**RED evidence:** `21-RED-OBSERVATIONS.md` §§ 21-02 Task 1 (both new test files RED before the
schema, the `demo1a_contracts.py` additions, the fixture and the gate module existed), 21-02 Task 2
(the root `additionalProperties` removal RED before restoration) and 21-02 Task 3 (the
committed-ruling-record tests RED before `blob_at_commit`/`ruling_record_problems` existed).

## C3 — Assessment package (CONTRACT-03)

**Schema:** `schemas/demo1a_assessment_package.schema.json`, `$id`
`https://hayes-verify.local/schemas/demo1a_assessment_package.schema.json`.

**Fixture:** `tests/fixtures/demo1a/contracts/assessment_package.valid.json`.

**What the shape says.** A replayable assessment package: the run manifest, the target and authority
bindings (each with an exact embedded copy of the target contract and the supported-control profile
plus a canonical-JSON sha256 digest of each), provenance-carrying evidence records, per-control
results over the closed outcome enum, per-state counts, the run status, unresolved and human-review
conditions, and known limitations. `additionalProperties: false` holds at every object level. The
run's own identity (`run_id`, `RUN-` prefix) is structurally unable to equal the target's identity
(`target_id`, `TARGET-` prefix) -- two disjoint patterns, not a runtime check.

**The embedded-copy digest rule.** `target_binding.target_contract_sha256` and
`authority_binding.supported_control_profile_sha256` are each `demo1a_contracts.document_sha256` of
the embedded copy beside it. `package_semantic_problems` recomputes both digests and rejects the
package if either has gone stale relative to its embedded copy -- proven RED
(`21-RED-OBSERVATIONS.md` § 21-03 Task 1: with the semantic check's real body stubbed to `return []`,
a tampered embedded target contract's changed `repository.repository_name` reported zero problems;
restoring the real body reported the mismatch) by `test_a_tampered_embedded_target_contract_fails_its_digest_check`
and its profile-side twin, the tampered-embedded-profile digest control.

**The fixture-marker rule.** Every `evidence_records[*].source` must carry the `fixture:` prefix
(D2 below), enforced by the `source` property's own `pattern`, proven RED
(`21-RED-OBSERVATIONS.md` § 21-03 Task 2: with the `pattern` removed by hand, an ordinary
repository-relative path with no marker was accepted) by
`test_an_evidence_record_without_the_fixture_source_marker_is_rejected`.

**Other named constraints:** the reordered-copy digest-identity proof (`document_sha256` unaffected by
key order), the twelve required-section controls, the run-identity-versus-target-identity controls,
the embedded-copy schema-validity controls, the provenance controls, the citation/binding-disagreement
controls, the result-list-hygiene controls, the condition-coupling controls, the every-object-level
undeclared-key control and its load-bearing leg, the `$id`-naming sweep, and the sixteen-code declared
problem-code tuple with its produced-by-a-named-test proof -- all in
`tests/test_demo1a_assessment_package_schema.py`.

**RED evidence:** `21-RED-OBSERVATIONS.md` §§ 21-03 Task 1 (the tampered-embedded-target-contract
digest control) and 21-03 Task 2 (the fixture-marker and undeclared-key controls, `6 failed, 46
passed in 0.72s`).

## R1 — Closed outcome enum (RESULT-01)

**Requirement, quoted from `.planning/REQUIREMENTS.md`:** "The per-control outcome vocabulary is a
closed enum that keeps evaluated PASS, evaluated FAIL, `UNSUPPORTED`, `HUMAN_REVIEW` and an
authority-gap outcome distinct, with no default branch. It is enforced by schema and by a named
negative control."

**Enforcing schema location:** `demo1a_contract_defs.schema.json#/$defs/control_outcome` --
`{"enum": ["PASS", "FAIL", "UNSUPPORTED", "HUMAN_REVIEW_REQUIRED", "AUTHORITY_GAP", "NOT_APPLICABLE"]}`
(D21-01: reuses DEMO-0's own six tokens; the requirement's "HUMAN_REVIEW" wording is read as
`HUMAN_REVIEW_REQUIRED` -- there is no second spelling anywhere in this repository's DEMO-1A
schemas). `demo1a_contracts.CONTROL_OUTCOMES` is the module-level tuple the schema's own enum is
asserted equal to, so the two cannot drift.

**Named tests:** `test_the_outcome_enum_is_exactly_the_six_demo0_tokens`,
`test_an_outcome_outside_the_closed_enum_is_rejected`, `test_a_result_with_no_outcome_is_rejected`,
`test_every_outcome_token_has_its_own_conditional_branch`, `test_the_outcome_enum_is_load_bearing`,
`test_every_full_outcome_enum_is_the_shared_definition` (`tests/test_demo1a_result_rules.py`).

**RED evidence, quoted verbatim from `21-RED-OBSERVATIONS.md`:** the enum-pin test
`test_the_outcome_enum_is_exactly_the_six_demo0_tokens` was among the failures recorded in
`21-RED-OBSERVATIONS.md` § 21-04 Task 2 before `demo1a_contracts.CONTROL_OUTCOMES` existed; the
section's own `AttributeError: module 'hayes_verify.demo1a_contracts' has no attribute 'CONTROL_OUTCOMES'`
is the failing assertion recorded there verbatim.

## R2 — No evaluated PASS or FAIL without evidence (RESULT-02)

**Requirement, quoted from `.planning/REQUIREMENTS.md`:** "The schema rejects any evaluated PASS or
FAIL that cites zero evidence records, proven by a named negative control."

**Enforcing schema location:** `demo1a_assessment_package.schema.json#/$defs/control_result/allOf/0`
-- `if outcome in ["PASS", "FAIL"] then evidence_citations.minItems == 1 and authority_gap_reason ==
null`.

**Named tests:** `test_an_evaluated_pass_citing_zero_evidence_records_is_rejected`,
`test_an_evaluated_fail_citing_zero_evidence_records_is_rejected`,
`test_the_evidence_citation_rule_is_load_bearing` (`tests/test_demo1a_result_rules.py`).

**RED evidence, quoted verbatim from `21-RED-OBSERVATIONS.md` § 21-04 Task 1:** the section's own
RED run named `12 failed, 1 passed in 0.39s`, with the specific failing test
`test_an_evaluated_pass_citing_zero_evidence_records_is_rejected` recorded there before the four
`allOf` conditional branches existed on `$defs.control_result`.

## R3 — No-resolution terminal status (RESULT-03)

**Requirement, quoted from `.planning/REQUIREMENTS.md`:** "A run in which no control resolves carries
a distinct terminal status that is never success-shaped, proven by a named test."

**Enforcing schema location:** the package root `allOf` (three run-status conditionals) plus
`$defs.no_resolved_control_counts` and `$defs.no_unresolved_control_counts`. A run whose resolved
counts (`PASS`, `FAIL`, `NOT_APPLICABLE`) are all zero must carry `NO_CONTROL_RESOLVED`; any other run
must not -- the one `else` branch in this contract set, which forbids rather than defaults (D21-04).

**Named tests:** `test_a_run_with_no_resolved_control_must_carry_the_no_resolution_status`,
`test_the_no_resolution_status_is_refused_when_any_control_resolved`,
`test_a_fully_resolved_run_must_carry_the_all_resolved_status`,
`test_an_empty_control_result_set_is_a_no_resolution_run`,
`test_resolved_means_pass_fail_or_not_applicable`, `test_no_run_status_token_is_success_shaped`,
`test_the_success_word_ban_fires_on_a_planted_token`, `test_the_run_status_rule_is_load_bearing`
(`tests/test_demo1a_result_rules.py`).

**RED evidence, quoted verbatim from `21-RED-OBSERVATIONS.md` § 21-04 Task 2:** the section's own
prose names `test_the_run_status_rule_is_load_bearing` and
`test_per_state_counts_carry_exactly_the_six_outcome_keys` as two of the seventeen failures recorded
there, failing because the root `allOf` and its supporting `$defs` did not exist yet on Task 1's
committed schema.

## R4 — Authority-gap outcome (RESULT-04)

**Requirement, quoted from `.planning/REQUIREMENTS.md`:** "Missing or conflicting evidence authority
yields its own per-control outcome, distinct from FAIL, `UNSUPPORTED` and `HUMAN_REVIEW`."

**Enforcing schema location:**
`demo1a_assessment_package.schema.json#/$defs/control_result/allOf/2` (an `AUTHORITY_GAP` outcome
must carry a closed `authority_gap_reason` token) and `allOf/3` (`UNSUPPORTED` and
`HUMAN_REVIEW_REQUIRED` never carry one). The closed reason vocabulary is
`demo1a_contract_defs.schema.json#/$defs/authority_gap_reason`: `EVIDENCE_AUTHORITY_MISSING`,
`EVIDENCE_AUTHORITY_SOURCES_DISAGREE`, `EVIDENCE_AUTHORITY_CANDIDATE_ONLY` (D21-03).

**Named tests:** `test_an_authority_gap_without_a_reason_code_is_rejected`,
`test_an_authority_gap_reason_on_any_other_outcome_is_rejected`,
`test_the_authority_gap_reason_rule_is_load_bearing`,
`test_the_authority_gap_reasons_distinguish_missing_from_disagreeing_sources`
(`tests/test_demo1a_result_rules.py`).

**RED evidence, quoted verbatim from `21-RED-OBSERVATIONS.md` § 21-04 Task 1:** the twelfth failure
of that section's RED run is named there as
`test_the_authority_gap_reason_rule_is_load_bearing`, "the `KeyError` variant of the same
underlying RED signal" -- the mechanism the load-bearing leg proves did not exist yet either.

## R5 — No aggregate score (RESULT-05)

**Requirement, quoted from `.planning/REQUIREMENTS.md`:** "The package carries per-state counts only.
The schema admits no aggregate score, grade or percentage field, proven by a named negative control."

**Enforcing schema location:** `demo1a_assessment_package.schema.json#/$defs/per_state_counts` --
exactly the six keys `PASS`, `FAIL`, `UNSUPPORTED`, `HUMAN_REVIEW_REQUIRED`, `AUTHORITY_GAP`,
`NOT_APPLICABLE`, each a non-negative integer, with `additionalProperties: false` closing the object
so no aggregate score, grade, percentage or overall-verdict key has anywhere to land, here or at any
other object level of this schema.

**Named tests:** `test_a_package_carrying_an_aggregate_score_grade_or_percentage_is_rejected`,
`test_no_contract_schema_declares_a_score_grade_or_percentage_property`,
`test_the_score_property_ban_fires_on_a_planted_property`,
`test_per_state_counts_carry_exactly_the_six_outcome_keys`,
`test_per_state_counts_that_disagree_with_the_results_are_refused`,
`test_a_float_valued_count_is_refused`, `test_a_negative_count_is_rejected`,
`test_a_zero_count_is_accepted` (`tests/test_demo1a_result_rules.py`).

**RED evidence, quoted verbatim from `21-RED-OBSERVATIONS.md` § 21-04 Task 2:** the section's own RED
summary line, over the same combined run that added `per_state_counts`' supporting `$defs` and the
score-ban tests, reads `17 failed, 85 passed in 1.07s`.

## D1 — EMS commit pin

**Full detail:** `21-DECISION-RECORD.md` § D1.

**Alternatives:** A1 -- pin the re-measured `../ems` HEAD commit (committed objects only). A2 --
request a tagged release from EMS governance and pin nothing until it exists.

**Agent recommendation:** A1 -- pin `../ems` HEAD `62a8955dc28d9458cd1167fad314926e057c31fc`,
re-measured 2026-09-17 on branch `feature/ems-aa3-archive-applicability-authority`, no exact tag at
that HEAD, 116 dirty paths in a read-only status read. A Git commit is immutable and already exists
at the measured, re-confirmed HEAD; A2 has no commit to pin today.

## D2 — Fixture source marker

**Full detail:** `21-DECISION-RECORD.md` § D2.

**Alternatives:** A1 -- reuse `aa4_fixture_evidence_provider.FIXTURE_SOURCE_PREFIX` (`fixture:`) as
the required prefix of `evidence_record.source`. A2 -- a separate closed `source_marker` field beside
a free `source` string.

**Agent recommendation:** A1 -- already the shipped precedent (eight repository hits, no third
spelling), already enforced by `21-03`'s schema and its named negative control, needs no new field.
A2 duplicates the same fact in two places for no measured benefit.

## D3 — Volatile-field allowlist

**Full detail:** `21-DECISION-RECORD.md` § D3.

**Alternatives:** A1 -- an exact RFC 6901 pointer set (`/run_manifest/run_id`,
`/run_manifest/started_at_utc`, `/run_manifest/finished_at_utc`), stripped with raise-on-unresolved.
A2 -- regex masking of rendered text. A3 -- no volatile fields at all.

**Agent recommendation:** A1 -- reuses the shipped, tested `strip_volatile_fields` shape; each of its
three pointers is measured to resolve in the committed fixture. A2 operates on rendered text DEMO-1A
packages do not produce. A3 is excluded outright by start ruling Q10's own non-vacuous-allowlist
requirement.

## D4 — Golden and ignored package locations, with sweep coverage

**Full detail:** `21-DECISION-RECORD.md` § D4.

**Alternatives:** A1 -- golden `tests/fixtures/demo1a/golden/<scenario>/package.json` tracked, run
output `evidence/demo1a_runs/` ignored. A2 -- golden `docs/demo1a/golden/`, run output
`generated/demo1a/`.

**Agent recommendation:** A1 -- measured to already have zero sweep-coverage gap, via `21-05`'s three
named tests. A2's own locations are not obviously worse on the ignore axis, but neither has measured
sweep coverage of its own today.

## D5 — Frozen Wave 2D contracts/ bundle reference

**Full detail:** `21-DECISION-RECORD.md` § D5.

**Alternatives:** A1 -- reference no frozen bundle; the DEMO-1A contracts are self-contained under
`schemas/demo1a_*`. A2 -- `$ref` `contracts/schemas/wave2d_evidence_record.schema.json` for evidence
records. A3 -- cite `contracts/contract_freeze.json` digests as provenance only, no `$ref`.

**Agent recommendation:** A1 -- `aa4_run_record_sink.py`'s own docstring already states the schema
directory this repository's DEMO-1A modules load from is never the frozen bundle, and measurement
confirms none of the four shipped schemas violates it.

## D6 — origin/main reuse for the contracts

**Full detail:** `21-DECISION-RECORD.md` § D6, including the 41-row adapt table with each row's
"drawn on by the contracts?" answer and why, and the 12-path `blocked-pending-authority` exclusion
list.

**Alternatives:** A1 -- the three contracts draw on no origin/main row, and each considered row is
recorded with why. A2 -- record shape-level references to named `adapt` rows with
`commit:path:blob` provenance, no code copied.

**Agent recommendation:** A1 -- none of the 41 `adapt` rows supplies a shape the three already-drafted
contracts need that they do not already have from their own precedents; the five rows closest in
subject matter were each read directly and are recorded with why, not waved past.

## D7 — Canonical JSON form

**Full detail:** `21-DECISION-RECORD.md` § D7.

**Alternatives:** A1 -- `aa4_run_record_sink.serialize_record`'s form (`indent=2, sort_keys=True`,
default `ensure_ascii`, one trailing LF). A2 -- `demo1a_reconciliation.write_record`'s form
(`indent=2, sort_keys=False, ensure_ascii=False`, one trailing LF).

**Agent recommendation:** A1 -- the only one of the two measured forms that is insertion-order
independent (reversing the input's key order changes A2's bytes but reproduces A1's exactly, which is
what "canonical" needs to mean for a digest computed over it). `21-01` and `21-03` were already
drafted against A1 per D21-05a.

## J1 — The 41 adapt judgements, read in full

Generated from `docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json` by a scratchpad script selecting `rows[].outcome.final_state == "adapt"` (41 rows), never typed by hand and never selected by `rows[].judgement.technical_state`. Ordered by path. Every field below -- group, technical state, final state, authority basis, charter clause and relation, `depends_on_unheld_authority` and its reason, every citation, and the rationale -- is the committed record's own text, unchanged.

### J1.1 — `schemas/effective_applicability_snapshot.schema.json`

- group: `onboarding-test-or-schema`
- technical state: `adapt`
- final state: `adapt`
- authority basis: `NONE_BY_RULE`
- charter clause: `classification-and-applicability`; relation: `serves`
- depends_on_unheld_authority: `False`
- citation: classified-artifact ee9aa255451591e1e64c611b2ffbcb6e60e43ede:schemas/effective_applicability_snapshot.schema.json:3b9fcc30bcff62a5f532f681cfa193ec1f4685e6
- citation: origin-dependency ee9aa255451591e1e64c611b2ffbcb6e60e43ede:src/hayes_verify/onboarding_applicability.py:bd1fdc666234ab6004f804c50969f885530bb81d
- rationale (verbatim):
  > Read at ee9aa25545: alone among the nine this one constrains the payload rather than the envelope. Its controls items require a control_id matching the EMS-CTRL pattern, an applicability_state enum of exactly APPLICABLE, NOT_APPLICABLE and APPLICABILITY_UNRESOLVED, and a per-row decision_reason, condition_evidence_refs and unresolved_reasons -- so a row cannot be applicable without a stated reason and there is no fourth state for an unresolved case to leak into. Two things scope it for DEMO-1A rather than leaving it usable as written: the root is additionalProperties false, and two of its declared properties, hayes_registry and historical_freeze_reference, are onboarding's own bindings rather than anything this milestone resolves.

### J1.2 — `schemas/evidence_resolution.schema.json`

- group: `onboarding-test-or-schema`
- technical state: `adapt`
- final state: `adapt`
- authority basis: `NONE_BY_RULE`
- charter clause: `fail-closed-handling`; relation: `serves`
- depends_on_unheld_authority: `False`
- citation: classified-artifact ee9aa255451591e1e64c611b2ffbcb6e60e43ede:schemas/evidence_resolution.schema.json:f4f74ddef609aa3f815b00ebd5d4c2e843539209
- citation: origin-dependency ee9aa255451591e1e64c611b2ffbcb6e60e43ede:src/hayes_verify/onboarding_execution.py:15d62fc9b7e64773494e47238985e4022c162dfc
- rationale (verbatim):
  > Read at ee9aa25545: the smallest of the nine and the closest to directly usable. Its resolution_state enum is the fail-closed vocabulary written down -- RESOLVED, MISSING, STALE, CONFLICTING, INACCESSIBLE, INSUFFICIENT, NOT_REQUIRED and HUMAN_EVIDENCE_REQUIRED -- and all nine of its fields, including supplied_evidence, conflict_evaluation and references, are required, so a resolution cannot omit what it was decided from. The scoping it needs is closure: unlike every other schema in this group it declares no additionalProperties at all, so any extra key passes, and a result regime that forbids an unevidenced conclusion needs the shape closed before it can lean on the enum.

### J1.3 — `schemas/onboarding_orchestration_manifest.schema.json`

- group: `onboarding-test-or-schema`
- technical state: `adapt`
- final state: `adapt`
- authority basis: `NONE_BY_RULE`
- charter clause: `single-entry-point-json-replay`; relation: `serves`
- depends_on_unheld_authority: `False`
- citation: classified-artifact ee9aa255451591e1e64c611b2ffbcb6e60e43ede:schemas/onboarding_orchestration_manifest.schema.json:9c4c4d1daae77709f23a41d16cf02a1c5d7a6eca
- citation: origin-dependency ee9aa255451591e1e64c611b2ffbcb6e60e43ede:src/hayes_verify/onboarding_orchestrator.py:b7ccc229b3fcf5510fb5dc8f3705795fb5318bee
- rationale (verbatim):
  > Read at ee9aa25545: the most constraining schema in the group and the only one carrying a nested additionalProperties false block. hand_supplied_machine_result_count is a const of 0 and actual_evaluator_invocation_count carries a minimum of 1, which together make a manifest unrepresentable unless a real evaluator ran and no result was supplied by hand -- the strongest statement anywhere in this group that a conclusion must come from execution. authority_provenance is closed over four required fields with a two-value source_class enum. Two edits scope it for DEMO-1A: execution_mode is a const of SYNTHETIC_PILOT, and the root is additionalProperties true.

### J1.4 — `scripts/create_wave2d_batch_run.py`

- group: `script`
- technical state: `adapt`
- final state: `adapt`
- authority basis: `NONE_BY_RULE`
- charter clause: `assessment-package`; relation: `serves`
- depends_on_unheld_authority: `False`
- citation: classified-artifact ee9aa255451591e1e64c611b2ffbcb6e60e43ede:scripts/create_wave2d_batch_run.py:b7c01d480e09e18c85be5b1b887b2aa4716a2712
- citation: origin-dependency ee9aa255451591e1e64c611b2ffbcb6e60e43ede:registry/wave2d_batch_run_identity_spec.json:262496d2677172937272741bf1e3c6be620caf4b
- rationale (verbatim):
  > Read at ee9aa25545: 22 lines with pure imports, so reuse was mechanically open. The deciding detail is one keyword argument: the run directory is created with `exist_ok` false, so a colliding run identity fails rather than quietly reusing a directory -- an identity guard enforced by the filesystem instead of by a check that could be skipped. `batch_id` is a timestamp to microseconds, and `run_root`, `latest_pointer` and `request_filename` all come from a spec file rather than from the code. reuse is declined because the whole module executes at import time with its argument parser at top level, and the spec it reads carries platform-specific separators, so adoption must restructure the entry point: adapt.

### J1.5 — `src/hayes_verify/aa4_live_evaluator.py`

- group: `aa4-live-evaluator`
- technical state: `adapt`
- final state: `adapt`
- authority basis: `NONE_BY_RULE`
- charter clause: `deterministic-collectors-and-evaluators`; relation: `serves`
- depends_on_unheld_authority: `False`
- citation: charter-source c83f6bbb964e15b1ed2c4342ee23c13bef8158ed:.planning/v4.0-MILESTONE-START-RULINGS.md:1fa98c73eba21413f158d959127f35d1a4c05835
- citation: classified-artifact ee9aa255451591e1e64c611b2ffbcb6e60e43ede:src/hayes_verify/aa4_live_evaluator.py:42c61638c8906e20b99573ca25544918dca2489b
- rationale (verbatim):
  > Read at ee9aa25545: the module is pure (its only imports are __future__, json and typing, and it calls no subprocess), so no import rewrite is needed and D20-11's new-path rule costs it nothing. What rules out reuse is the body: evaluate() hardwires a thirteen-branch chain over specific EMS-CTRL ids, returns EXECUTION_BLOCKED / CONTROL_OUTSIDE_AUTHORIZED_SCOPE for every other id, and pins the literal environment id 20656884777 inside the EMS-CTRL-039 arm. DEMO-1A needs deterministic evaluation over a supported-control profile derived from DEMO-0 for a target named only at the review gate, so the control set and that target-specific literal must be parameterised before the code serves the charter. That is scoping work, which is exactly D20-04's adapt.

### J1.6 — `src/hayes_verify/contract_hashing.py`

- group: `other`
- technical state: `adapt`
- final state: `adapt`
- authority basis: `NONE_BY_RULE`
- charter clause: `acceptance-traceability`; relation: `serves`
- depends_on_unheld_authority: `False`
- citation: classified-artifact ee9aa255451591e1e64c611b2ffbcb6e60e43ede:src/hayes_verify/contract_hashing.py:17217dd9a1d80f8a510803ba8a0edd95f61d663f
- rationale (verbatim):
  > Read at ee9aa25545: 27 lines importing only hashlib and pathlib, so reuse was mechanically available and the builder would have accepted it. `canonicalize_contract_text_bytes` reduces CRLF and lone CR to one LF representation and accepts a UTF-8 BOM as an input marker that is not part of canonical content, while leaving other whitespace significant; `sha256_canonical_contract_bytes` and `sha256_canonical_contract_file` sit directly on it. That is the same normalisation D20-17 settled for this phase's own presence comparison, so the design is proven useful here. reuse is still declined on one named fact: `CANONICAL_CONTRACT_HASH_ALGORITHM` is a Wave 2D contract-vocabulary identifier that an adopted copy would keep emitting against a contract DEMO-1A has not frozen, and renaming a constant is a code edit. adapt, and flagged as this group's closest call.

### J1.7 — `src/hayes_verify/evaluator_families/dependency_supply_chain.py`

- group: `evaluator-registry-or-family`
- technical state: `adapt`
- final state: `adapt`
- authority basis: `NONE_BY_RULE`
- charter clause: `deterministic-collectors-and-evaluators`; relation: `serves`
- depends_on_unheld_authority: `False`
- citation: charter-source c83f6bbb964e15b1ed2c4342ee23c13bef8158ed:.planning/v4.0-MILESTONE-START-RULINGS.md:1fa98c73eba21413f158d959127f35d1a4c05835
- citation: classified-artifact ee9aa255451591e1e64c611b2ffbcb6e60e43ede:src/hayes_verify/evaluator_families/dependency_supply_chain.py:1a34c170d00736024d461a2096afb4df82113292
- citation: origin-dependency ee9aa255451591e1e64c611b2ffbcb6e60e43ede:registry/dependency_supply_chain_rules.json:8b7e859e881ac422e7b4b328288fe5de8eda2b08
- rationale (verbatim):
  > Read at ee9aa25545, never the differing twin at this path: the generic half is sound fixture-only repository inspection -- `MANIFEST_PATTERNS`, `LOCKFILE_PATTERNS` and `INTEGRITY_PATTERNS` matched by glob, plus `_workflow_regex` over the workflows directory -- with no network access and no subprocess call, so reuse is mechanically open here. What closes it is that the module defines `evaluate_rule` twice: it binds `_base_evaluate_rule` to the first definition and then rebinds the public name to a second one that short-circuits on the literal control id `EMS-CTRL-023`, leaving the generic dispatcher reachable only through a private alias. `_v110_outcome` then bakes EMS numerals into code -- a 24-hour freshness window for open Critical and High findings, seven days otherwise, and a ninety-day ceiling on an exception's life -- and `run` rewrites a `PASS` to `WARNING` whenever `target_id` begins `REPO-`, setting `repository_projection_only`. Each of those is scoping work, which is adapt.

### J1.8 — `src/hayes_verify/evaluator_families/release_integrity.py`

- group: `evaluator-registry-or-family`
- technical state: `adapt`
- final state: `adapt`
- authority basis: `NONE_BY_RULE`
- charter clause: `deterministic-collectors-and-evaluators`; relation: `serves`
- depends_on_unheld_authority: `False`
- citation: charter-source c83f6bbb964e15b1ed2c4342ee23c13bef8158ed:.planning/v4.0-MILESTONE-START-RULINGS.md:1fa98c73eba21413f158d959127f35d1a4c05835
- citation: classified-artifact ee9aa255451591e1e64c611b2ffbcb6e60e43ede:src/hayes_verify/evaluator_families/release_integrity.py:05d133cf5f6fbe86ce9906f5821cffb07a5e72c9
- citation: origin-dependency ee9aa255451591e1e64c611b2ffbcb6e60e43ede:registry/release_integrity_rules.json:2afa722df723e4960d0c848cc8a10815e1fac61f
- rationale (verbatim):
  > Read at ee9aa25545: three of its rules do real deterministic fixture work -- `_manifest_assertions` checks the seven names in `MANIFEST_FIELDS`, `_version_assertions` applies a full `SEMVER` pattern plus a consistent-tag-prefix check, and `_checksum_assertions` compares a manifest's `artifact_inventory` against a `SHA256SUMS` file -- while every rule with no evidence returns a `_warning` rather than a pass. Two facts make it adapt rather than reuse. `_release_manifests` globs a single fixed layout beneath a `release` directory, so a target organising releases any other way is silently treated as having none. And `_checksum_assertions` derives `invalid` by comparing the count of regex-matched entries against the line count of a second read of the same checksum file, so one blank or comment line makes a release FAIL outright instead of routing for review. Both are scoping corrections an adoption must make.

### J1.9 — `src/hayes_verify/evaluator_families/test_quality.py`

- group: `evaluator-registry-or-family`
- technical state: `adapt`
- final state: `adapt`
- authority basis: `NONE_BY_RULE`
- charter clause: `deterministic-collectors-and-evaluators`; relation: `serves`
- depends_on_unheld_authority: `False`
- citation: charter-source c83f6bbb964e15b1ed2c4342ee23c13bef8158ed:.planning/v4.0-MILESTONE-START-RULINGS.md:1fa98c73eba21413f158d959127f35d1a4c05835
- citation: classified-artifact ee9aa255451591e1e64c611b2ffbcb6e60e43ede:src/hayes_verify/evaluator_families/test_quality.py:e8da0bb09d79fa55ec7ab35f87d4ebf836570738
- citation: origin-dependency ee9aa255451591e1e64c611b2ffbcb6e60e43ede:registry/test_quality_rules.json:598e7c439251f20a039b81c178aaed56143bf9e2
- rationale (verbatim):
  > Read at ee9aa25545, never the differing twin at this path: six check types are honest fixture inspection through `_glob_matches` and the module is pure, so reuse is mechanically open. Three facts close it. `_v19_evidence` reads a `ci-evidence.json` from inside the repository under assessment, so the `v19_regression` and `v19_contract_api` arms of `_v19_check` draw their conclusion from a file the target writes about itself. `ZERO_TRUST_TEST_PATTERNS` decides zero-trust coverage from filenames alone, so a file merely named for authorization satisfies it without containing an assertion. And `_v19_check` returns a string state where the glob checks return a `bool`, a mixed contract `evaluate_rule` reconciles with an `isinstance` test inside its assertion builder. All three are scoping an adoption must settle, not a redesign, so the state is adapt.

### J1.10 — `src/hayes_verify/evaluator_registry.py`

- group: `evaluator-registry-or-family`
- technical state: `adapt`
- final state: `adapt`
- authority basis: `NONE_BY_RULE`
- charter clause: `deterministic-collectors-and-evaluators`; relation: `serves`
- depends_on_unheld_authority: `False`
- citation: charter-source c83f6bbb964e15b1ed2c4342ee23c13bef8158ed:.planning/v4.0-MILESTONE-START-RULINGS.md:1fa98c73eba21413f158d959127f35d1a4c05835
- citation: classified-artifact ee9aa255451591e1e64c611b2ffbcb6e60e43ede:src/hayes_verify/evaluator_registry.py:421fb3cf1ef3634a4b66a07bc42ff9c6de9f77ed
- citation: origin-dependency ee9aa255451591e1e64c611b2ffbcb6e60e43ede:registry/wave2d_evaluator_registry_v1_5.json:426a7bbcb65e9a81391d0a50cde4ce95f8bef960
- rationale (verbatim):
  > Read at ee9aa25545: the module is pure -- importlib, json, dataclasses, pathlib and typing only, no first-party import and no subprocess call -- so nothing mechanical bars reuse and D20-11's new-path rule costs it no edit. What closes reuse is the document shape. `_build_bindings` iterates the document's families mapping and reads each family's implementation module and controls, but none of the seven origin evaluator registries carries a families key at all: v1_5 through v1_11 key their controls at the top level beside a separate family_counts block, so this loader cannot read one registry it ships beside, and repointing that traversal is a code edit. `load_callable` then imports a first-party module whose name came from the data, which is a second thing an adoption must bound. The two-arm refusal in `require_supported`, unregistered against not-implemented, is the part DEMO-1A wants. J5 does not fire: the module names no registry and cannot load a candidate one, so its use needs no authority this branch lacks.

### J1.11 — `src/hayes_verify/onboarding_checkout.py`

- group: `onboarding-module`
- technical state: `adapt`
- final state: `adapt`
- authority basis: `NONE_BY_RULE`
- charter clause: `immutable-target-contract`; relation: `serves`
- depends_on_unheld_authority: `False`
- citation: classified-artifact ee9aa255451591e1e64c611b2ffbcb6e60e43ede:src/hayes_verify/onboarding_checkout.py:f0345398b756a894af7ea5dba7f95002b1433ce7
- rationale (verbatim):
  > Read at ee9aa25545: the module imports subprocess and shells git through _git for rev-parse, remote, symbolic-ref and status, which is D20-04's own named example of an adapt rather than a reuse. Its substance is the closest thing in this group to binding an assessment to an exact revision: verify_checkout compares the observed head_commit_sha against an expected_commit and returns COMMIT_MISMATCH, normalize_remote reduces ssh, git@ and https remotes to one lowercased host/owner/name triple before comparing it with the controlled identity, and gate_requests refuses execution for every repository-backed request unless verification_state is VERIFIED. Scoping it here means replacing those git subprocess calls with a read-only reader and confining every checkout inspection to fixtures.

### J1.12 — `src/hayes_verify/onboarding_classification.py`

- group: `onboarding-module`
- technical state: `adapt`
- final state: `adapt`
- authority basis: `NONE_BY_RULE`
- charter clause: `classification-and-applicability`; relation: `serves`
- depends_on_unheld_authority: `False`
- citation: classified-artifact ee9aa255451591e1e64c611b2ffbcb6e60e43ede:src/hayes_verify/onboarding_classification.py:8689f3f9341c68570c1c5c29b5cb85b4195b3bde
- rationale (verbatim):
  > Read at ee9aa25545: the only third-party import is jsonschema, already a dependency here, and there is no first-party import and no subprocess, so the mechanical facts leave reuse open. The vocabulary closes it: BOOLEAN_ATTRIBUTES, NON_BOOLEAN_ATTRIBUTES and HUMAN_CONFIRMATION_REQUIRED are module-level frozensets naming eight attributes and the five that carry materiality, and classification_snapshot refuses any attribute outside them. DEMO-1A resolves classification against an EMS commit this milestone re-measures and proposes rather than one pinned in code, so that vocabulary has to become an input first. The tri-state discipline itself transfers unchanged: an UNKNOWN attribute must carry a null value, a boolean state and value must agree, and a material UNKNOWN forces classification_completeness to BLOCKED_BY_UNKNOWN.

### J1.13 — `src/hayes_verify/onboarding_execution.py`

- group: `onboarding-module`
- technical state: `adapt`
- final state: `adapt`
- authority basis: `NONE_BY_RULE`
- charter clause: `fail-closed-handling`; relation: `serves`
- depends_on_unheld_authority: `False`
- citation: classified-artifact ee9aa255451591e1e64c611b2ffbcb6e60e43ede:src/hayes_verify/onboarding_execution.py:15d62fc9b7e64773494e47238985e4022c162dfc
- rationale (verbatim):
  > Read at ee9aa25545: `from hayes_verify.onboarding_plan import validate_frozen_plan` makes an adopted copy at a demo1a_ path an import rewrite, so reuse is unavailable before any judgement about substance is reached. On substance this is the group's strongest fail-closed artifact: _evidence_state separates MISSING, INACCESSIBLE, INSUFFICIENT, STALE, CONFLICTING and RESOLVED, distinguishing evidence carrying the wrong authority_type from evidence that is simply absent, and every non-RESOLVED state routes to a NO_REQUEST_ disposition instead of to an inferred result. compose_requests additionally re-hashes the frozen plan after composition and raises on any mutation. The scoping DEMO-1A needs is the evidence-authority vocabulary, which _expected derives by stripping the _EVIDENCE suffix from onboarding's own five authority names.

### J1.14 — `src/hayes_verify/onboarding_identity.py`

- group: `onboarding-module`
- technical state: `adapt`
- final state: `adapt`
- authority basis: `NONE_BY_RULE`
- charter clause: `immutable-target-contract`; relation: `serves`
- depends_on_unheld_authority: `False`
- citation: classified-artifact ee9aa255451591e1e64c611b2ffbcb6e60e43ede:src/hayes_verify/onboarding_identity.py:350482437708f5e591b4b95517343c2f76464a9a
- rationale (verbatim):
  > Read at ee9aa25545: the import closure is re, dataclasses, datetime and typing, with no first-party import and no subprocess, so nothing mechanical bars reuse. The clause does. It binds repository identity to an exact commit SHA, and repository_snapshot takes no commit argument and emits no commit field, while the schema it is validated against is additionalProperties false over nine required fields none of which is a commit -- so the snapshot cannot even carry one without editing both the module and the schema, which is a change rather than a parameterisation. What transfers is the consumption discipline: REPOSITORY_ID_RE admits only EMS-allocated REPO- identifiers, LOCAL_PATH_FIELDS is refused as identity input, and a renamed, transferred or archived repository keeps the identifier it was allocated.

### J1.15 — `src/hayes_verify/onboarding_plan.py`

- group: `onboarding-module`
- technical state: `adapt`
- final state: `adapt`
- authority basis: `NONE_BY_RULE`
- charter clause: `supported-control-profile`; relation: `serves`
- depends_on_unheld_authority: `False`
- citation: classified-artifact ee9aa255451591e1e64c611b2ffbcb6e60e43ede:src/hayes_verify/onboarding_plan.py:99202fee975f73039dd731f197149c5b0dec8eba
- citation: governing-record c83f6bbb964e15b1ed2c4342ee23c13bef8158ed:generated/demo/demo_0_control_support_matrix.json:7120311e7f7f404e6d8b2b2c212d33ac3683236e
- rationale (verbatim):
  > Read at ee9aa25545: hashlib, json and typing only, with no first-party import and no subprocess, so the mechanical facts leave reuse open and the clause is what closes it. _support reads one registry entry's implementation_state and automation_boundary and returns SUPPORTED_AUTOMATED, SUPPORTED_HYBRID, HUMAN_EVIDENCE_REQUIRED or NOT_IMPLEMENTED, and request_generation_eligible follows from that pair alone. DEMO-1A's profile is derived from DEMO-0, whose demo_0_control_support_matrix.json gates demo_eligible on ten conditions and measures zero of eighty; adopting this two-field derivation byte-for-byte would quietly substitute onboarding's own definition of support for DEMO-0's. The freeze mechanics are separable and sound: plan_sha256 covers the body, and validate_frozen_plan returns PLAN_INPUT_CHANGED rather than rewriting a frozen plan.

### J1.16 — `src/hayes_verify/onboarding_review.py`

- group: `onboarding-module`
- technical state: `adapt`
- final state: `adapt`
- authority basis: `NONE_BY_RULE`
- charter clause: `acceptance-traceability`; relation: `serves`
- depends_on_unheld_authority: `False`
- citation: classified-artifact ee9aa255451591e1e64c611b2ffbcb6e60e43ede:src/hayes_verify/onboarding_review.py:58a00cfa004826ad0ce264bc1e48820bde942b46
- rationale (verbatim):
  > Read at ee9aa25545: hashlib, json and typing only, with no first-party import and no subprocess, so reuse turns entirely on whether the bytes serve unchanged. They do not: build_queue writes the literal string 2026-08-16T00:00:00Z as created_at on the queue and on every review item it emits, and source_artifact_reference is the literal 'frozen-lineage', so an adopted copy would date every item it ever produced to one day in August. Parameterising those literals is the scoping this needs. The traceability substance is what makes it worth adapting: each item carries the source artifact's sha256, a reason_code, the authoritative_evidence_source and a required_reviewer_role, and derive_current_state enforces an explicit TRANSITIONS table, refusing an event whose from_state disagrees with the derived state and refusing any transition without actor attribution.

### J1.17 — `src/hayes_verify/wave2d_targets.py`

- group: `other`
- technical state: `adapt`
- final state: `adapt`
- authority basis: `NONE_BY_RULE`
- charter clause: `acceptance-traceability`; relation: `serves`
- depends_on_unheld_authority: `False`
- citation: classified-artifact ee9aa255451591e1e64c611b2ffbcb6e60e43ede:src/hayes_verify/wave2d_targets.py:00702a1d65decd2bb3d35a81a6c640718c108c4d
- rationale (verbatim):
  > Read at ee9aa25545: 86 lines with pure imports, so reuse was open. `TARGET_TYPES` and `ROLES` are frozen sets rather than free strings; `validate_target` refuses a target whose fields contradict its declared type; `resolve_file_evidence` loads JSON evidence with its docstring stating that loading it grants the runtime no authority over its meaning; and `normalize_result_authority` attaches target metadata and stops a projection from reporting as authority. That last rule is the most transferable thing in this group, because it is enforced on the way out rather than trusted on the way in. It is adapt rather than reuse because every field it reads and writes is Wave 2D request and result vocabulary, so the module must be repointed at DEMO-1A's own contract before it runs on DEMO-1A fixtures.

### J1.18 — `tests/fixtures/wave2d/organization_test_evaluator.py`

- group: `other`
- technical state: `adapt`
- final state: `adapt`
- authority basis: `NONE_BY_RULE`
- charter clause: `deterministic-collectors-and-evaluators`; relation: `serves`
- depends_on_unheld_authority: `False`
- citation: classified-artifact ee9aa255451591e1e64c611b2ffbcb6e60e43ede:tests/fixtures/wave2d/organization_test_evaluator.py:b66a07419976667d416aeba0636bbaa3055f2889
- rationale (verbatim):
  > Read at ee9aa25545: 15 lines whose docstring marks it test-only, exposing a single `run` entry point that takes a bundle, a request and both a repository path and a repository identifier, and returns a result without consulting either location. As a test double that is exactly right -- a deterministic evaluator with no evidence of its own, so a runtime test exercises the launcher seam and never the collector behind it. Its four-argument signature is Wave 2D's launcher contract, so a DEMO-1A double must be rewritten to that project's own entry point before it can stand in the same place: adapt.

### J1.19 — `tests/test_aa4_live_evaluator.py`

- group: `aa4-live-evaluator`
- technical state: `adapt`
- final state: `adapt`
- authority basis: `NONE_BY_RULE`
- charter clause: `deterministic-collectors-and-evaluators`; relation: `serves`
- depends_on_unheld_authority: `False`
- citation: classified-artifact ee9aa255451591e1e64c611b2ffbcb6e60e43ede:tests/test_aa4_live_evaluator.py:a4814dc186579b7b6bf279aa7f6d91c924d108ac
- citation: origin-dependency ee9aa255451591e1e64c611b2ffbcb6e60e43ede:src/hayes_verify/aa4_live_evaluator.py:42c61638c8906e20b99573ca25544918dca2489b
- rationale (verbatim):
  > Read at ee9aa25545: the file imports hayes_verify.aa4_live_evaluator directly, so a copy at a demo1a_ path needs an import rewrite, and D20-04 counts an import rewrite as an edit -- which rules out reuse on its own. Its substance carries over: a thirteen-case parametrised table of complete positive projections asserting PASS, plus a missing-payload case asserting UNRESOLVED rather than an inferred FAIL. Once the import and the parametrised id set are repointed at whatever evaluator the adapted module exposes, the fixture-only shape is usable, which is adapt.

### J1.20 — `tests/test_aa4_run_orchestration.py`

- group: `other`
- technical state: `adapt`
- final state: `adapt`
- authority basis: `NONE_BY_RULE`
- charter clause: `assessment-package`; relation: `serves`
- depends_on_unheld_authority: `False`
- citation: classified-artifact ee9aa255451591e1e64c611b2ffbcb6e60e43ede:tests/test_aa4_run_orchestration.py:090ec8d0b35c14188caf447232f545439b5b9aeb
- citation: origin-dependency ee9aa255451591e1e64c611b2ffbcb6e60e43ede:src/hayes_verify/aa4_run_orchestration.py:6f9ed0a493baadd328835e884ae746d1c7bd67ce
- rationale (verbatim):
  > Read at ee9aa25545: 23 lines, two cases and two literal helpers. `test_persists_exactly_one_complete_run` and `test_rejects_partial_run` drive `persist_authorized_run` from an `authorization` dict and a `records` builder defined in the file itself, writing beneath a temporary directory, so the pair exercises the completeness guard and its `AA4RunAuthorizationError` refusal without any published document at all. That self-contained construction is why this row records no authority dependency where its two sibling AA4 tests do: every authority input here is a literal the test writes. reuse is closed by the first-party import, and the field names are one authorization's, so adoption is scoping: adapt.

### J1.21 — `tests/test_archive_target_contract.py`

- group: `other`
- technical state: `adapt`
- final state: `adapt`
- authority basis: `NONE_BY_RULE`
- charter clause: `immutable-target-contract`; relation: `serves`
- depends_on_unheld_authority: `False`
- citation: classified-artifact ee9aa255451591e1e64c611b2ffbcb6e60e43ede:tests/test_archive_target_contract.py:acc58703102589a46ddd24b9b45fe1d5f4c0f9b4
- citation: origin-dependency ee9aa255451591e1e64c611b2ffbcb6e60e43ede:src/hayes_verify/wave2d_targets.py:00702a1d65decd2bb3d35a81a6c640718c108c4d
- rationale (verbatim):
  > Read at ee9aa25545: 51 lines and five cases over an archived snapshot target. `test_archive_identifier_cannot_be_repository_target` refuses an archive identifier presented as a repository, and `test_archive_target_does_not_require_git_metadata` establishes the converse -- the snapshot is bound by its source digest instead of a commit, so demanding commit metadata of it would itself be the error. `test_archive_result_round_trip_preserves_source_lineage` then checks the digest survives request and result. That is a careful treatment of a target that cannot carry a commit SHA, which bears directly on the immutable-target-contract clause. reuse is closed by two first-party imports and a schema round trip against Wave 2D's contract: adapt.

### J1.22 — `tests/test_contract_hashing.py`

- group: `other`
- technical state: `adapt`
- final state: `adapt`
- authority basis: `NONE_BY_RULE`
- charter clause: `acceptance-traceability`; relation: `serves`
- depends_on_unheld_authority: `False`
- citation: classified-artifact ee9aa255451591e1e64c611b2ffbcb6e60e43ede:tests/test_contract_hashing.py:3ab6c982aaa1bd5fee3e81ecab0bef38d1c59b34
- citation: origin-dependency ee9aa255451591e1e64c611b2ffbcb6e60e43ede:src/hayes_verify/contract_hashing.py:17217dd9a1d80f8a510803ba8a0edd95f61d663f
- rationale (verbatim):
  > Read at ee9aa25545: 31 lines and four cases pinning the canonical hash's whole contract. `test_lf_and_crlf_have_same_canonical_hash` pins the very property this phase's own presence comparison depends on; `test_bom_is_deterministic_and_non_newline_whitespace_is_significant` pins both halves of the BOM rule and keeps other whitespace meaningful, which is what stops the normalisation from quietly widening into a general strip; `test_semantic_character_change_changes_hash` is the negative control; and `test_algorithm_identifier_is_stable` pins the identifier string itself. reuse is closed by the first-party import of the module it pins, and the identifier case would need its literal repointed alongside that module: adapt.

### J1.23 — `tests/test_contracts.py`

- group: `other`
- technical state: `adapt`
- final state: `adapt`
- authority basis: `NONE_BY_RULE`
- charter clause: `acceptance-traceability`; relation: `serves`
- depends_on_unheld_authority: `False`
- citation: classified-artifact ee9aa255451591e1e64c611b2ffbcb6e60e43ede:tests/test_contracts.py:a49fcbccf59d1ea4a077c4d1626869b0a663b9c4
- citation: origin-dependency ee9aa255451591e1e64c611b2ffbcb6e60e43ede:contracts/schemas/wave2d_evaluation_request.schema.json:6582db6588ad8674c03167cd0363a30130e0de31
- rationale (verbatim):
  > Read at ee9aa25545: 58 lines and three cases. `test_contract_bundle_loads` proves the bundle resolves from disk at all; `test_example_request_validates` validates the shipped example against the frozen request schema, so the documented example cannot drift from the contract it illustrates; and `test_organization_request_and_authority_roles_validate` covers the organization target together with both evaluation roles. Validating the published example rather than a payload hand-built in the test is the transferable discipline, because it is the example a reader will copy. reuse is closed by the first-party `ContractBundle` import, and every schema path it names is Wave 2D's: adapt.

### J1.24 — `tests/test_dependency_supply_chain_family.py`

- group: `evaluator-registry-or-family`
- technical state: `adapt`
- final state: `adapt`
- authority basis: `NONE_BY_RULE`
- charter clause: `deterministic-collectors-and-evaluators`; relation: `serves`
- depends_on_unheld_authority: `False`
- citation: classified-artifact ee9aa255451591e1e64c611b2ffbcb6e60e43ede:tests/test_dependency_supply_chain_family.py:fa6ecf01f95249754bfec679994edd640d7b9091
- citation: origin-dependency ee9aa255451591e1e64c611b2ffbcb6e60e43ede:src/hayes_verify/evaluator_families/dependency_supply_chain.py:1a34c170d00736024d461a2096afb4df82113292
- rationale (verbatim):
  > Read at ee9aa25545: a first-party import of the family module rules out reuse under D20-11, because an adopted copy at a demo1a_ path must rewrite it. Four cases over a synthetic EMS-CTRL-999 rule cover a positive and a negative for the manifest-and-lockfile pair, a workflow regex matching a dependency scanner, and an integrity marker; all four run against a tmp_path repository with no network, so their shape carries over to DEMO-1A fixtures unchanged. The gap an adoption must close is what they leave untouched: every case is written with pass_policy ALL and none exercises the ANY branch the module implements, and no case reaches the EMS-CTRL-023 arm at all. This file therefore proves the generic dispatcher and says nothing about the organizational path the same module's second evaluate_rule definition takes.

### J1.25 — `tests/test_dependency_supply_chain_v110.py`

- group: `evaluator-registry-or-family`
- technical state: `adapt`
- final state: `adapt`
- authority basis: `NONE_BY_RULE`
- charter clause: `acceptance-traceability`; relation: `serves`
- depends_on_unheld_authority: `False`
- citation: classified-artifact ee9aa255451591e1e64c611b2ffbcb6e60e43ede:tests/test_dependency_supply_chain_v110.py:e0324d9411a0cfd25f26c17376ecf49fec2ea5be
- citation: origin-dependency ee9aa255451591e1e64c611b2ffbcb6e60e43ede:src/hayes_verify/evaluator_families/dependency_supply_chain.py:1a34c170d00736024d461a2096afb4df82113292
- rationale (verbatim):
  > Read at ee9aa25545: this path is absent from this branch entirely, and a first-party import of the family module rules out reuse. Eleven cases drive EMS-CTRL-023 through the organizational-evidence contract, and the fail-closed half is genuinely covered rather than asserted: one case expects WARNING both for absent evidence and for repository-only evidence, another moves the reference timestamp past the freshness window and expects WARNING, and a third asserts that a REPO- target yields WARNING with repository_projection_only true even when the authoritative evidence would otherwise pass. That last case is the strongest statement anywhere in this group that a repository cannot certify itself, which is why the clause is traceability rather than evaluator execution. J5 does not fire: every input is a literal fixture dict from the file's own authority helper, so running these needs no authority this branch lacks -- the dependency lives in the rules file they read, judged separately.

### J1.26 — `tests/test_evaluator_registry.py`

- group: `evaluator-registry-or-family`
- technical state: `adapt`
- final state: `adapt`
- authority basis: `NONE_BY_RULE`
- charter clause: `deterministic-collectors-and-evaluators`; relation: `serves`
- depends_on_unheld_authority: `False`
- citation: classified-artifact ee9aa255451591e1e64c611b2ffbcb6e60e43ede:tests/test_evaluator_registry.py:02cdd6afa4f83b26f9648dcd6075d6bcaf460d9b
- citation: origin-dependency ee9aa255451591e1e64c611b2ffbcb6e60e43ede:src/hayes_verify/evaluator_registry.py:421fb3cf1ef3634a4b66a07bc42ff9c6de9f77ed
- rationale (verbatim):
  > Read at ee9aa25545: the file imports EvaluatorRegistry from the first-party registry module, so an adopted copy at a demo1a_ path needs an import rewrite and D20-04 counts that as an edit. Its substance is that two of its three cases are refusals: one requires a ValueError matching not-implemented for a registered but unsupported control, the other requires one matching unregistered for a control absent from the document. That fail-closed pair written as tests is what DEMO-1A wants. What bounds it is the fixture: make_registry writes the families document shape no origin registry carries, and names its family implementation as an evaluator_families.repository_filesystem module that does not exist in origin's tree, whose evaluator_families directory holds exactly five files. So the test proves the loader against a document no shipped registry produces and a module no shipped package provides.

### J1.27 — `tests/test_onboarding_applicability.py`

- group: `onboarding-test-or-schema`
- technical state: `adapt`
- final state: `adapt`
- authority basis: `NONE_BY_RULE`
- charter clause: `classification-and-applicability`; relation: `serves`
- depends_on_unheld_authority: `False`
- citation: classified-artifact ee9aa255451591e1e64c611b2ffbcb6e60e43ede:tests/test_onboarding_applicability.py:583cc1663fcde10492bcaca8034fb3e92473c6f8
- citation: origin-dependency ee9aa255451591e1e64c611b2ffbcb6e60e43ede:src/hayes_verify/onboarding_applicability.py:bd1fdc666234ab6004f804c50969f885530bb81d
- rationale (verbatim):
  > Read at ee9aa25545: three first-party imports -- onboarding_applicability, onboarding_classification and onboarding_identity -- so an adopted copy at a demo1a_ path needs an import rewrite and reuse is unavailable (D20-11); the module it exercises is itself an adapt, which caps this file at adapt too. Its value is in the negative cases: test_unknown_boolean_never_coerces_to_not_applicable is parametrised over all four boolean attributes and requires APPLICABILITY_UNRESOLVED, test_non_repository_scope_without_authority_is_unresolved covers SERVICE and ORGANIZATION, test_unsupported_control_can_still_be_applicable keeps support state out of the applicability decision, and the final assertion is that no compliance_result key appears in the output at all.

### J1.28 — `tests/test_onboarding_checkout.py`

- group: `onboarding-test-or-schema`
- technical state: `adapt`
- final state: `adapt`
- authority basis: `NONE_BY_RULE`
- charter clause: `immutable-target-contract`; relation: `serves`
- depends_on_unheld_authority: `False`
- citation: classified-artifact ee9aa255451591e1e64c611b2ffbcb6e60e43ede:tests/test_onboarding_checkout.py:5524c0f64d088eedc413dae5c1f1fd52f36919b4
- citation: origin-dependency ee9aa255451591e1e64c611b2ffbcb6e60e43ede:src/hayes_verify/onboarding_checkout.py:f0345398b756a894af7ea5dba7f95002b1433ce7
- citation: origin-dependency ee9aa255451591e1e64c611b2ffbcb6e60e43ede:src/hayes_verify/onboarding_execution.py:15d62fc9b7e64773494e47238985e4022c162dfc
- rationale (verbatim):
  > Read at ee9aa25545: the only file in this group that trips both of D20-04's consistency facts -- it imports onboarding_checkout and onboarding_execution first-party and imports subprocess directly to build throwaway git repositories under tmp_path. Its coverage is the broadest in the group for binding an assessment to a named revision: REMOTE_MISMATCH, REMOTE_MISSING, REMOTE_AMBIGUOUS, REFERENCE_MISMATCH, DIRTY_NOT_ALLOWED, PATH_MISSING and NOT_GIT_REPOSITORY each get a case, and test_schemas_and_request_manifest_remains_unchanged re-serialises the composition manifest before and after verification to prove the check mutated nothing. Adapting it means repointing the fixture builder at whatever reader the adopted module uses.

### J1.29 — `tests/test_onboarding_classification.py`

- group: `onboarding-test-or-schema`
- technical state: `adapt`
- final state: `adapt`
- authority basis: `NONE_BY_RULE`
- charter clause: `classification-and-applicability`; relation: `serves`
- depends_on_unheld_authority: `False`
- citation: classified-artifact ee9aa255451591e1e64c611b2ffbcb6e60e43ede:tests/test_onboarding_classification.py:1e3ab0f64c7f220e0e9aac444398f7ed7565fd51
- citation: origin-dependency ee9aa255451591e1e64c611b2ffbcb6e60e43ede:src/hayes_verify/onboarding_classification.py:8689f3f9341c68570c1c5c29b5cb85b4195b3bde
- rationale (verbatim):
  > Read at ee9aa25545: it imports onboarding_classification and onboarding_identity first-party, so reuse is unavailable before substance is reached. The substance is the tri-state discipline stated as executable cases rather than as prose: test_unknown_retained_not_false is parametrised over the four boolean attributes, test_missing_boolean_does_not_default_false requires an attribute absent from the input to arrive as UNKNOWN rather than as False, and test_invalid_boolean_coercion_rejected feeds the string 'false' where a boolean belongs and requires a refusal. Those three are exactly the mistakes a classification layer must be unable to make, and they carry over to any adopted compiler whose attribute vocabulary has been parameterised.

### J1.30 — `tests/test_onboarding_execution.py`

- group: `onboarding-test-or-schema`
- technical state: `adapt`
- final state: `adapt`
- authority basis: `NONE_BY_RULE`
- charter clause: `fail-closed-handling`; relation: `serves`
- depends_on_unheld_authority: `False`
- citation: classified-artifact ee9aa255451591e1e64c611b2ffbcb6e60e43ede:tests/test_onboarding_execution.py:636f11165f2e0f1c9c7957be8a2fe418fec39e71
- citation: origin-dependency ee9aa255451591e1e64c611b2ffbcb6e60e43ede:src/hayes_verify/contracts.py:4fcf24376d62076691ea6e60c9a617195cca74f1
- citation: origin-dependency ee9aa255451591e1e64c611b2ffbcb6e60e43ede:src/hayes_verify/onboarding_execution.py:15d62fc9b7e64773494e47238985e4022c162dfc
- rationale (verbatim):
  > Read at ee9aa25545: it imports hayes_verify.contracts and onboarding_execution first-party, and it also imports the fixture builders current and plan from test_onboarding_plan, so adopting it means adopting that file with it. Its value for this clause is one test that walks MISSING, STALE, CONFLICTING and INACCESSIBLE in a single body and requires each to be recorded as its own resolution_state rather than resolved into a result, together with test_repository_evidence_cannot_satisfy_service_or_organization, which proves evidence of the wrong authority_type resolves INSUFFICIENT instead of being accepted. The scoping cost is that cross-file fixture dependency and a ContractBundle constructed from the repository root.

### J1.31 — `tests/test_onboarding_identity.py`

- group: `onboarding-test-or-schema`
- technical state: `adapt`
- final state: `adapt`
- authority basis: `NONE_BY_RULE`
- charter clause: `immutable-target-contract`; relation: `serves`
- depends_on_unheld_authority: `False`
- citation: classified-artifact ee9aa255451591e1e64c611b2ffbcb6e60e43ede:tests/test_onboarding_identity.py:c68672c9d787b83e0342c9d0b5bfdec9ab0f6856
- citation: origin-dependency ee9aa255451591e1e64c611b2ffbcb6e60e43ede:src/hayes_verify/onboarding_identity.py:350482437708f5e591b4b95517343c2f76464a9a
- rationale (verbatim):
  > Read at ee9aa25545: it imports onboarding_identity first-party, which takes reuse off the table, and it additionally binds its AUTH constant to an absolute filesystem literal pointing into a sibling EMS checkout on the machine that authored it -- a value that has to be repointed before the file runs anywhere else, and that an adopted copy should carry as a parameter rather than as a constant. The cases themselves are the right ones for this clause: a malformed identifier and a duplicate identifier are each refused, five lifecycle states each keep the allocated identifier, a renamed repository keeps it too, a local path is refused as identity input and is absent from the snapshot, and an empty identifier must fail rather than be generated.

### J1.32 — `tests/test_onboarding_plan.py`

- group: `onboarding-test-or-schema`
- technical state: `adapt`
- final state: `adapt`
- authority basis: `NONE_BY_RULE`
- charter clause: `supported-control-profile`; relation: `serves`
- depends_on_unheld_authority: `False`
- citation: classified-artifact ee9aa255451591e1e64c611b2ffbcb6e60e43ede:tests/test_onboarding_plan.py:6faeee60d2bdd21ffd5c312e8a235749ee8a40a5
- citation: origin-dependency ee9aa255451591e1e64c611b2ffbcb6e60e43ede:src/hayes_verify/onboarding_plan.py:99202fee975f73039dd731f197149c5b0dec8eba
- rationale (verbatim):
  > Read at ee9aa25545: it imports onboarding_plan, onboarding_applicability, onboarding_classification and onboarding_identity first-party, so reuse is unavailable, and it is also the fixture source four other files in this group import -- test_onboarding_execution, test_onboarding_checkout, test_onboarding_review and test_onboarding_summary each read current and plan from it -- which makes it the one file here whose adoption the others presuppose. On this clause it pins the support mapping directly: SUPPORTED_AUTOMATED, SUPPORTED_HYBRID and NOT_IMPLEMENTED are each asserted against a registry entry, and an unsupported control is required to stay APPLICABLE. Its registry is a literal dict declaring registry_version 1.10, so no external registry file is read.

### J1.33 — `tests/test_onboarding_reassessment.py`

- group: `onboarding-test-or-schema`
- technical state: `adapt`
- final state: `adapt`
- authority basis: `NONE_BY_RULE`
- charter clause: `assessment-package`; relation: `serves`
- depends_on_unheld_authority: `False`
- citation: classified-artifact ee9aa255451591e1e64c611b2ffbcb6e60e43ede:tests/test_onboarding_reassessment.py:bb52a6b64acf1987de1dfa4ff90f6f2f33fb42f8
- citation: origin-dependency ee9aa255451591e1e64c611b2ffbcb6e60e43ede:src/hayes_verify/onboarding_reassessment.py:bcbcc09add74039356d653c12fb3326e4d2739ca
- rationale (verbatim):
  > Read at ee9aa25545: one first-party import of onboarding_reassessment takes reuse off the table. Unlike the module it exercises, this file is adoptable after that rewrite, because it touches only classify_changes -- the part of that module that works: seven change categories are parametrised to REASSESSMENT_REQUIRED, an empty change list and a LOCAL_EXECUTION_CONFIGURATION change both resolve NO_REASSESSMENT_REQUIRED, and an ambiguous change resolves REASSESSMENT_BLOCKED rather than to no-change. The limitation an adopter has to know is what it leaves alone: inventory() and compare(), the two functions whose defects make that module a design reference, have no case in this file at all.

### J1.34 — `tests/test_onboarding_review.py`

- group: `onboarding-test-or-schema`
- technical state: `adapt`
- final state: `adapt`
- authority basis: `NONE_BY_RULE`
- charter clause: `acceptance-traceability`; relation: `serves`
- depends_on_unheld_authority: `False`
- citation: classified-artifact ee9aa255451591e1e64c611b2ffbcb6e60e43ede:tests/test_onboarding_review.py:79fda30d555303ccb2e621dd50aedbe648268d6f
- citation: origin-dependency ee9aa255451591e1e64c611b2ffbcb6e60e43ede:src/hayes_verify/onboarding_review.py:58a00cfa004826ad0ce264bc1e48820bde942b46
- rationale (verbatim):
  > Read at ee9aa25545: it imports onboarding_review and onboarding_execution first-party and draws its fixtures from test_onboarding_plan, so reuse is unavailable. Two test functions is thin coverage of a five-state lifecycle, but what they establish is worth keeping: build_queue is called twice on identical inputs and the resulting review_item_ids must match, which is the determinism an append-only review record depends on, and an event applied out of order raises instead of being absorbed. What an adopter must add is named by the module and not by this file -- EXCEPTION_APPROVED without an exception_reference and SUPERSEDED without a supersedes_event_id are both refusals in derive_current_state with no case here.

### J1.35 — `tests/test_release_integrity_family.py`

- group: `evaluator-registry-or-family`
- technical state: `adapt`
- final state: `adapt`
- authority basis: `NONE_BY_RULE`
- charter clause: `deterministic-collectors-and-evaluators`; relation: `serves`
- depends_on_unheld_authority: `False`
- citation: classified-artifact ee9aa255451591e1e64c611b2ffbcb6e60e43ede:tests/test_release_integrity_family.py:e86d04c61f815c6f944cb16119896cba985bab40
- citation: origin-dependency ee9aa255451591e1e64c611b2ffbcb6e60e43ede:src/hayes_verify/evaluator_families/release_integrity.py:05d133cf5f6fbe86ce9906f5821cffb07a5e72c9
- rationale (verbatim):
  > Read at ee9aa25545: a first-party import of the family module rules out reuse. Unlike the other family tests in this group it exercises failure rather than only success -- one case deletes the approval record from a complete manifest and requires FAIL, one writes a checksum file naming an artifact the inventory does not list and requires FAIL, and one supplies a non-semver version string and requires FAIL -- while two further cases pin the review routes, including an empty tree yielding WARNING with INSUFFICIENT evidence rather than a pass. That negative coverage is the most valuable thing in this group's tests. What an adoption must scope is the manifest helper, which writes exactly one release directory, so only the single-release case is ever proven and the module's own consistent-tag-prefix disagreement, which needs two releases to arise, has no case at all.

### J1.36 — `tests/test_test_quality_ctrl026_ctrl032_ctrl060.py`

- group: `evaluator-registry-or-family`
- technical state: `adapt`
- final state: `adapt`
- authority basis: `NONE_BY_RULE`
- charter clause: `deterministic-collectors-and-evaluators`; relation: `serves`
- depends_on_unheld_authority: `False`
- citation: classified-artifact ee9aa255451591e1e64c611b2ffbcb6e60e43ede:tests/test_test_quality_ctrl026_ctrl032_ctrl060.py:3007c5484ce59f724ad7c9c4189fef90de5bc9b4
- citation: origin-dependency ee9aa255451591e1e64c611b2ffbcb6e60e43ede:src/hayes_verify/evaluator_families/test_quality.py:e8da0bb09d79fa55ec7ab35f87d4ebf836570738
- rationale (verbatim):
  > Read at ee9aa25545: a first-party import of the family module rules out reuse. This is the one file in the group written as matched pairs -- six cases over three check types, each a positive and an empty-repository negative -- and that pairing is the shape DEMO-1A should copy, because it proves each check can return both answers. The substantive limit is what satisfies the positives. The zero-trust case creates a file named for authorization whose entire body is a single always-true assertion, and the isolation case writes a three-line compose file; on both the module records coverage from the filename and the file's existence, never from anything inside it. An adoption keeps the pairing and has to replace the evidence, which is scoping rather than redesign.

### J1.37 — `tests/test_test_quality_family.py`

- group: `evaluator-registry-or-family`
- technical state: `adapt`
- final state: `adapt`
- authority basis: `NONE_BY_RULE`
- charter clause: `deterministic-collectors-and-evaluators`; relation: `serves`
- depends_on_unheld_authority: `False`
- citation: classified-artifact ee9aa255451591e1e64c611b2ffbcb6e60e43ede:tests/test_test_quality_family.py:5b90dd0ba352efd71481352a808aa3dadc8ca8a7
- citation: origin-dependency ee9aa255451591e1e64c611b2ffbcb6e60e43ede:src/hayes_verify/evaluator_families/test_quality.py:e8da0bb09d79fa55ec7ab35f87d4ebf836570738
- rationale (verbatim):
  > Read at ee9aa25545: a first-party import of the family module rules out reuse. What these four cases actually pin is the glob vocabulary rather than any logic -- an openapi document must be caught by the contract markers, a file beneath a performance directory by the performance markers, a test module beneath tests by the test-file patterns, and a workflow step invoking a runner by the workflow regex. That is worth carrying, because DEMO-1A has to write its own marker vocabulary down somewhere and a test is the right place for it. What the file does not do is exercise one FAIL: all four cases assert the result state equals PASS, so the negative half of every check type is unproven here, and an adoption must add it before the vocabulary can be trusted to exclude anything.

### J1.38 — `tests/test_test_quality_v19.py`

- group: `evaluator-registry-or-family`
- technical state: `adapt`
- final state: `adapt`
- authority basis: `NONE_BY_RULE`
- charter clause: `acceptance-traceability`; relation: `serves`
- depends_on_unheld_authority: `False`
- citation: classified-artifact ee9aa255451591e1e64c611b2ffbcb6e60e43ede:tests/test_test_quality_v19.py:fb684e39052c6b4af6f8da4001283b4001dda68d
- citation: origin-dependency ee9aa255451591e1e64c611b2ffbcb6e60e43ede:src/hayes_verify/evaluator_families/test_quality.py:e8da0bb09d79fa55ec7ab35f87d4ebf836570738
- rationale (verbatim):
  > Read at ee9aa25545: this path is absent from this branch entirely, and a first-party import of the family module rules out reuse. Ten cases cover the four v1.9 check types, and two of them state exactly the discipline DEMO-1A needs: one writes a test report into the repository and still requires WARNING, proving artifact presence does not establish retention, and another supplies repository-side performance evidence and still requires WARNING. Set against that, the regression case reaches PASS from a CI evidence file the assessed repository supplies about itself, and the contract case does the same. So the file establishes the authoritative-evidence rule for the two check types whose authority is external and waives it for the two whose evidence is repository-side; scoping that asymmetry is the adoption work. J5 does not fire: every authority input is a literal dict built by the file's own helpers.

### J1.39 — `tests/test_wave2d_batch_runtime.py`

- group: `other`
- technical state: `adapt`
- final state: `adapt`
- authority basis: `NONE_BY_RULE`
- charter clause: `fail-closed-handling`; relation: `serves`
- depends_on_unheld_authority: `False`
- citation: classified-artifact ee9aa255451591e1e64c611b2ffbcb6e60e43ede:tests/test_wave2d_batch_runtime.py:15cfb029c2b975ccf8f4195404714a6b0f781842
- rationale (verbatim):
  > Read at ee9aa25545: 71 lines and five cases driving the batch scripts as child processes. `test_create_run_identity_is_unique_and_contract_valid` covers the identity guard, `test_request_builder_requires_local_path_override` proves the builder refuses to invent a path it was not given, `test_scoped_runtime_blocks_unknown_controls` proves the scoped registry is a closed set, and `test_controlled_repository_map_has_no_local_paths` asserts a governance property of a controlled file rather than a behaviour -- the most transferable of the five. reuse is closed outright because the file imports `subprocess`, which D20-04 names as its own example of what must be removed first: adapt.

### J1.40 — `tests/test_wave2d_organization_runtime_integration.py`

- group: `other`
- technical state: `adapt`
- final state: `adapt`
- authority basis: `NONE_BY_RULE`
- charter clause: `fail-closed-handling`; relation: `serves`
- depends_on_unheld_authority: `False`
- citation: classified-artifact ee9aa255451591e1e64c611b2ffbcb6e60e43ede:tests/test_wave2d_organization_runtime_integration.py:db92c39f0a93f5828c76f730615fb6306fab9dc2
- rationale (verbatim):
  > Read at ee9aa25545: 117 lines, the longest test in this group, and the one exercising the neutralisation rule end to end. `test_generic_launcher_receives_file_evidence_and_neutralizes_projection` proves a projection result cannot surface as authority once it has travelled the launcher; `test_file_provider_failure_paths_reach_contract_native_warning` is parametrised over malformed provider content and asserts each lands on a contract-native warning rather than an exception, so a bad evidence file degrades inside the contract; and `test_duplicate_authoritative_target_and_malformed_target_fail_safely` covers two ways the target set itself can be wrong. reuse is closed by `subprocess` and `shutil`, and the scripts it drives are Wave 2D's: adapt.

### J1.41 — `tests/test_wave2d_organization_targets.py`

- group: `other`
- technical state: `adapt`
- final state: `adapt`
- authority basis: `NONE_BY_RULE`
- charter clause: `acceptance-traceability`; relation: `serves`
- depends_on_unheld_authority: `False`
- citation: classified-artifact ee9aa255451591e1e64c611b2ffbcb6e60e43ede:tests/test_wave2d_organization_targets.py:247776f3b1374495b19584fc1775966bf64cdbd3
- citation: origin-dependency ee9aa255451591e1e64c611b2ffbcb6e60e43ede:src/hayes_verify/wave2d_targets.py:00702a1d65decd2bb3d35a81a6c640718c108c4d
- rationale (verbatim):
  > Read at ee9aa25545: thirteen lines and two cases, and the smaller one is what matters -- `test_projection_cannot_be_authoritative_pass` asserts at unit scope the same invariant the 117-line integration test proves through the launcher, so the neutralisation rule is pinned twice at two different levels and a change that defeats one still meets the other. `test_organization_target_has_no_repository_path` pins the identity separation. reuse is closed by the first-party import of the module holding `validate_target`, and the fields are Wave 2D contract vocabulary, so the cases must be repointed before they assert anything about DEMO-1A: adapt.

## J2 — The 12 blocked-pending-authority judgements, read in full

Generated from `docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json` by a scratchpad script selecting `rows[].outcome.final_state == "blocked-pending-authority"` (12 rows), never selected by `rows[].outcome.authority_blocked` (true on 157 rows) and never by `rows[].judgement.technical_state` (which reads `adapt` on these same 12, plus J1's 41). Ordered by path. Every one of these 12 rows also appears in `21-DECISION-RECORD.md` § D6's own "Ineligible (blocked-pending-authority, D21-15)" list, excluded there from D6's alternatives and recommendation entirely. Every field below is the committed record's own text, unchanged.

### J2.1 — `scripts/build_wave2d_batch_requests_scoped.py`

- group: `script`
- technical state: `adapt`
- final state: `blocked-pending-authority`
- authority basis: `NONE_BY_RULE`
- charter clause: `classification-and-applicability`; relation: `serves`
- depends_on_unheld_authority: `True`; reason: It composes requests from EMS frozen applicability, which is applicability authority held by EMS and not by this branch.
- citation: classified-artifact ee9aa255451591e1e64c611b2ffbcb6e60e43ede:scripts/build_wave2d_batch_requests_scoped.py:5ba78b25df23dcbbab70adcfa8f91f779283dfa1
- citation: origin-dependency ee9aa255451591e1e64c611b2ffbcb6e60e43ede:registry/wave2d_organization_targets.json:fd34ed565a82e42a2a0be2460c3710fe144608e5
- rationale (verbatim):
  > Read at ee9aa25545: 105 lines importing only argparse, csv, json and pathlib -- pure, so the builder would have accepted reuse and nothing mechanical closed it. `build_requests` composes a request set from frozen EMS applicability plus additive runtime targets, with `organization_targets` and `configured_controls` keeping the two kinds of target separable, and every input arrives as an explicit argument rather than by discovery. reuse is declined on a named fact: the applicability input is read as CSV in one fixed column layout and each request is emitted in Wave 2D's request contract, so both ends must be repointed before it composes anything of DEMO-1A's. That is scoping: adapt.

### J2.2 — `scripts/run_registry_evaluator.py`

- group: `script`
- technical state: `adapt`
- final state: `blocked-pending-authority`
- authority basis: `NONE_BY_RULE`
- charter clause: `deterministic-collectors-and-evaluators`; relation: `serves`
- depends_on_unheld_authority: `True`; reason: It resolves a binding through an evaluator registry whose runtime binding authority is derived from a candidate registry this branch does not hold.
- citation: classified-artifact ee9aa255451591e1e64c611b2ffbcb6e60e43ede:scripts/run_registry_evaluator.py:68a12d24ef1ac395c531b2f5ff5b81deb889f5ec
- citation: origin-dependency ee9aa255451591e1e64c611b2ffbcb6e60e43ede:src/hayes_verify/wave2d_targets.py:00702a1d65decd2bb3d35a81a6c640718c108c4d
- rationale (verbatim):
  > Read at ee9aa25545: 64 lines that invoke exactly one registry binding and persist its result. The order is the design: `validate_target` first, then `resolve_evidence_provider`, then the binding through `EvaluatorRegistry`, and `normalize_result_authority` applied to the result on the way out, so a projection cannot emerge as authority even when the evaluator returns a pass; `write_json` persists only after that. reuse is closed mechanically -- three first-party imports, so a copy at a demo1a_ path needs import rewrites, which D20-04 counts as edits. The pipeline order is worth adopting once repointed: adapt.

### J2.3 — `scripts/run_wave2d_batch_registry_scoped.py`

- group: `script`
- technical state: `adapt`
- final state: `blocked-pending-authority`
- authority basis: `NONE_BY_RULE`
- charter clause: `deterministic-collectors-and-evaluators`; relation: `serves`
- depends_on_unheld_authority: `True`; reason: The scoped registry it pins and dispatches is derived from candidate evaluator registry bindings, which is authority this branch does not hold.
- citation: classified-artifact ee9aa255451591e1e64c611b2ffbcb6e60e43ede:scripts/run_wave2d_batch_registry_scoped.py:0d2cb8b7070377ebc2de30bcdf91048ddf1e454f
- citation: origin-dependency ee9aa255451591e1e64c611b2ffbcb6e60e43ede:scripts/run_registry_evaluator.py:68a12d24ef1ac395c531b2f5ff5b81deb889f5ec
- rationale (verbatim):
  > Read at ee9aa25545: 63 lines evaluating a batch against an explicitly supplied scoped registry rather than a discovered one. `sha` pins that registry by digest before anything runs and `flatten` reduces it to the binding set actually dispatched, so what executed stays recoverable from the run; `invocation` then builds each child command explicitly instead of assembling it from environment state. reuse is closed outright by its `subprocess` import, which D20-04 names as its own example of what must be removed first. Requiring the registry to be supplied and pinned rather than found is the habit worth adopting once the dispatch is rewritten without a child process: adapt.

### J2.4 — `scripts/validate_contract_bundle.py`

- group: `script`
- technical state: `adapt`
- final state: `blocked-pending-authority`
- authority basis: `NONE_BY_RULE`
- charter clause: `acceptance-traceability`; relation: `serves`
- depends_on_unheld_authority: `True`; reason: It validates against an EMS-held frozen contract bundle, whose digests are authority this branch does not hold.
- citation: classified-artifact ee9aa255451591e1e64c611b2ffbcb6e60e43ede:scripts/validate_contract_bundle.py:e13ae331f512a388247d53514d20f182ed2c26b5
- citation: origin-dependency ee9aa255451591e1e64c611b2ffbcb6e60e43ede:contracts/contract_freeze.json:82edf59ca2633db06e4106efaab3e0668ac1399d
- citation: origin-dependency ee9aa255451591e1e64c611b2ffbcb6e60e43ede:src/hayes_verify/contract_hashing.py:17217dd9a1d80f8a510803ba8a0edd95f61d663f
- rationale (verbatim):
  > Read at ee9aa25545: 54 lines checking two different kinds of thing in one pass and reporting both together. Each contract in `mapping` is recomputed with `sha256_canonical_contract_file` and compared against the frozen digest, with `CANONICAL_CONTRACT_HASH_ALGORITHM` named in the mismatch message so a failure says which algorithm produced it; then the manifest's authority assignments are checked as assertions, and `applicability_mutation_allowed` and `evidence_promotion_allowed` must each be exactly false rather than merely falsy. Every failure accumulates into `errors` and is emitted as JSON before a non-zero exit, so one run reports every problem instead of the first. reuse is closed by the first-party import, and the five contract names and every digest are Wave 2D's: adapt.

### J2.5 — `src/hayes_verify/aa4_live_runtime.py`

- group: `other`
- technical state: `adapt`
- final state: `blocked-pending-authority`
- authority basis: `NONE_BY_RULE`
- charter clause: `read-only-acquisition-with-provenance`; relation: `serves`
- depends_on_unheld_authority: `True`; reason: Its evidence contract is resolved from a published AA4 acquisition authority, and collecting against that contract would need the one-run execution authorization this branch does not hold.
- citation: classified-artifact ee9aa255451591e1e64c611b2ffbcb6e60e43ede:src/hayes_verify/aa4_live_runtime.py:41ae4527a7ab868ff4a15ee5d5a83f9f2d0ed30c
- citation: origin-dependency ee9aa255451591e1e64c611b2ffbcb6e60e43ede:src/hayes_verify/aa4_real_evidence.py:27df820754ef0bbfb09044ec8d16c02466173662
- rationale (verbatim):
  > Read at ee9aa25545: 52 lines whose docstring says callers inject all HTTP access, and the body keeps that promise -- `collect_with_getter` takes the client as an argument, so the module holds no acquisition capability of its own; `evaluate_record` fails closed on every unsupported or invalid projection; and `result_record` builds a governed result in memory while leaving persistence to an orchestration seam. reuse is closed mechanically: it imports `build_static_candidate` and `AA4_TARGET` from a sibling first-party module, so a copy at a demo1a_ path needs an import rewrite, which D20-04 counts as an edit. Repoint that import and unbind the target constant from one frozen repository and the injection seam is what read-only acquisition with provenance needs: adapt.

### J2.6 — `src/hayes_verify/aa4_real_evidence.py`

- group: `other`
- technical state: `adapt`
- final state: `blocked-pending-authority`
- authority basis: `NONE_BY_RULE`
- charter clause: `read-only-acquisition-with-provenance`; relation: `serves`
- depends_on_unheld_authority: `True`; reason: Building a candidate against the published AA4 evidence-acquisition contract needs that contract as live authority; CLAUDE.md records the one-run authorization for this target as expired unused, so this branch does not hold it.
- citation: classified-artifact ee9aa255451591e1e64c611b2ffbcb6e60e43ede:src/hayes_verify/aa4_real_evidence.py:27df820754ef0bbfb09044ec8d16c02466173662
- rationale (verbatim):
  > Read at ee9aa25545: 60 lines importing only hashlib, json, pathlib and typing -- no first-party module and no subprocess -- so the builder would have accepted reuse and nothing mechanical closed it. Two literals close it instead. `AA4_TARGET` is a module-level constant pinning one repository identity and one immutable revision, and `load_published_contract` resolves a fixed contract location beneath a root it is handed. DEMO-1A names its target only at the review gate, so both must be parameterised first, and that is scoping work: adapt. What carries over is `canonical_json_bytes` for a deterministic candidate digest, `build_static_candidate`, whose docstring records that it never performs HTTP or writes files, and `AA4EvidenceContractError` as the single fail-closed exit; `COLLECTOR_IDENTITY` names its version as proposed rather than issued.

### J2.7 — `src/hayes_verify/aa4_run_orchestration.py`

- group: `other`
- technical state: `adapt`
- final state: `blocked-pending-authority`
- authority basis: `NONE_BY_RULE`
- charter clause: `assessment-package`; relation: `serves`
- depends_on_unheld_authority: `True`; reason: The guard's precondition is an active published one-run authorization, which is exactly the authority this branch does not hold; no run is authorized in any phase of this milestone.
- citation: classified-artifact ee9aa255451591e1e64c611b2ffbcb6e60e43ede:src/hayes_verify/aa4_run_orchestration.py:6f9ed0a493baadd328835e884ae746d1c7bd67ce
- rationale (verbatim):
  > Read at ee9aa25545: 36 lines with pure imports, so reuse was mechanically open here too. `persist_authorized_run` is the whole module, and its docstring states the rule it enforces -- persist exactly one complete run, and only while a published authorization is active -- with `AA4RunAuthorizationError` as the single refusal, so a partial run is a raise rather than a smaller artifact. A completeness precondition and a single-use cap on persistence are what the assessment-package clause needs. It is adapt rather than reuse because the guard reads one authorization document's own field names and its own run cap, so an adoption must parameterise which authorization it consults before it can guard anything of DEMO-1A's.

### J2.8 — `src/hayes_verify/onboarding_applicability.py`

- group: `onboarding-module`
- technical state: `adapt`
- final state: `blocked-pending-authority`
- authority basis: `NONE_BY_RULE`
- charter clause: `classification-and-applicability`; relation: `serves`
- depends_on_unheld_authority: `True`; reason: EMS new-target effective-applicability authority. Origin's own generated/onboarding/new_repository_onboarding_gap_matrix.json classifies the capability 'New-target effective applicability' as GOVERNANCE_BLOCKED, and a new target is exactly the DEMO-1A case; this branch holds no such authority.
- citation: classified-artifact ee9aa255451591e1e64c611b2ffbcb6e60e43ede:src/hayes_verify/onboarding_applicability.py:bd1fdc666234ab6004f804c50969f885530bb81d
- citation: origin-dependency ee9aa255451591e1e64c611b2ffbcb6e60e43ede:generated/onboarding/new_repository_onboarding_gap_matrix.json:5ecb5841c196d7d304a1bf19ddc7ee5e714ea7f5
- citation: origin-dependency ee9aa255451591e1e64c611b2ffbcb6e60e43ede:src/hayes_verify/onboarding_classification.py:8689f3f9341c68570c1c5c29b5cb85b4195b3bde
- rationale (verbatim):
  > Read at ee9aa25545: the module opens with `from hayes_verify.onboarding_classification import validate_repository_snapshot`, so a copy at a demo1a_ path needs an import rewrite, and D20-04 counts an import rewrite as an edit -- that alone takes reuse off the table. The substance is the strongest fit in this group for the clause: compile_effective_applicability returns APPLICABILITY_UNRESOLVED whenever a classification attribute reads UNKNOWN or a condition's observed_value is None, so an unknown never collapses into NOT_APPLICABLE, and support_state is recorded on every row without ever entering the applicability decision. Beyond the rewrite it needs a current_policy document, which DEMO-1A resolves from an EMS commit this milestone has not yet pinned.

### J2.9 — `src/hayes_verify/onboarding_orchestrator.py`

- group: `onboarding-module`
- technical state: `adapt`
- final state: `blocked-pending-authority`
- authority basis: `NONE_BY_RULE`
- charter clause: `single-entry-point-json-replay`; relation: `serves`
- depends_on_unheld_authority: `True`; reason: A candidate evaluator registry. run_synthetic_pilot requires registry/wave2d_evaluator_registry_v1_10.json to be present and loads it as the profile authority; that file's own status field reads DRAFT and its registry_state reads CANDIDATE_FROZEN on origin/main, and a candidate registry is not authority this branch holds.
- citation: classified-artifact ee9aa255451591e1e64c611b2ffbcb6e60e43ede:src/hayes_verify/onboarding_orchestrator.py:b7ccc229b3fcf5510fb5dc8f3705795fb5318bee
- citation: origin-dependency ee9aa255451591e1e64c611b2ffbcb6e60e43ede:registry/wave2d_evaluator_registry_v1_10.json:7dc8bc2493a46ad0f986c65cabc4576942632b65
- citation: origin-dependency ee9aa255451591e1e64c611b2ffbcb6e60e43ede:src/hayes_verify/evaluator_families/test_quality.py:e8da0bb09d79fa55ec7ab35f87d4ebf836570738
- rationale (verbatim):
  > Read at ee9aa25545: twelve first-party imports and an `import subprocess` make this the only module in the group that both of D20-04's consistency facts reject as reuse. It is nevertheless the single entry point this clause names -- run_synthetic_pilot drives WS1 through WS10 in order and writes every intermediate artifact as indented JSON, under a docstring reading 'Synthetic-only WS1--WS10 orchestration seam'. Three things scope it. Its target, policy and control set are literals: RepositoryIdentity('REPO-9001', ...) and a two-control policy over EMS-CTRL-025 and EMS-CTRL-016. It stamps datetime.now(UTC) into nearly every artifact and into the hashes taken over them, so two runs over the same fixtures are not byte-identical, which is the replay definition this milestone uses. And it imports evaluator_families.test_quality, which is untracked on this branch.

### J2.10 — `tests/test_aa4_live_runtime.py`

- group: `other`
- technical state: `adapt`
- final state: `blocked-pending-authority`
- authority basis: `NONE_BY_RULE`
- charter clause: `read-only-acquisition-with-provenance`; relation: `serves`
- depends_on_unheld_authority: `True`; reason: The case resolves the published AA4 acquisition contract through load_published_contract and asserts against the frozen AA4 target, so running it as written needs authority over that published contract.
- citation: classified-artifact ee9aa255451591e1e64c611b2ffbcb6e60e43ede:tests/test_aa4_live_runtime.py:3ee35e452f6e1bd115b302b761c72e40eb5c82e5
- citation: origin-dependency ee9aa255451591e1e64c611b2ffbcb6e60e43ede:src/hayes_verify/aa4_live_runtime.py:41ae4527a7ab868ff4a15ee5d5a83f9f2d0ed30c
- citation: origin-dependency ee9aa255451591e1e64c611b2ffbcb6e60e43ede:src/hayes_verify/aa4_real_evidence.py:27df820754ef0bbfb09044ec8d16c02466173662
- rationale (verbatim):
  > Read at ee9aa25545: fourteen lines and one case, `test_getter_is_injected_and_signature_result_is_bound`, which hands `collect_with_getter` a local callable in place of a client, walks the record through `evaluate_record` and `result_record`, and asserts the signature travels bound to the result rather than being recomputed at the end. What carries over is that shape: one case proving the collector holds no acquisition capability of its own, by supplying the capability from the test. reuse is closed mechanically -- the file imports the module under test, so an adoption at a demo1a_ path needs that import rewritten -- and its assertions name one frozen target: adapt.

### J2.11 — `tests/test_aa4_real_evidence.py`

- group: `other`
- technical state: `adapt`
- final state: `blocked-pending-authority`
- authority basis: `NONE_BY_RULE`
- charter clause: `fail-closed-handling`; relation: `serves`
- depends_on_unheld_authority: `True`; reason: It resolves the published AA4 acquisition contract through load_published_contract before building its candidate, so running it as written needs authority over that published contract.
- citation: classified-artifact ee9aa255451591e1e64c611b2ffbcb6e60e43ede:tests/test_aa4_real_evidence.py:7a54426188ec2921458bc2e32ee45572ff89c667
- citation: origin-dependency ee9aa255451591e1e64c611b2ffbcb6e60e43ede:src/hayes_verify/aa4_real_evidence.py:27df820754ef0bbfb09044ec8d16c02466173662
- rationale (verbatim):
  > Read at ee9aa25545: 35 lines and two cases. `test_static_candidate_is_canonical_and_non_executing` pins the candidate's bytes through `canonical_json_bytes`, and `test_static_candidate_fails_closed_on_target_or_source_change` is the one that decides this row -- it changes the target, then the source, and asserts `AA4EvidenceContractError` both times, so the contract is proven to refuse rather than merely proven to accept. One negative case per way of being wrong is the pattern fail-closed handling needs, and it is worth carrying. reuse is closed by the first-party import, and both assertions are bound to one frozen target, so repointing them is scoping: adapt.

### J2.12 — `tests/test_onboarding_orchestrator.py`

- group: `onboarding-test-or-schema`
- technical state: `adapt`
- final state: `blocked-pending-authority`
- authority basis: `NONE_BY_RULE`
- charter clause: `single-entry-point-json-replay`; relation: `serves`
- depends_on_unheld_authority: `True`; reason: A candidate evaluator registry. Three of this file's tests call run_synthetic_pilot, which requires registry/wave2d_evaluator_registry_v1_10.json and loads it as the profile authority; that registry's own status field reads DRAFT and its registry_state reads CANDIDATE_FROZEN on origin/main, so running them as they stand needs authority this branch does not hold.
- citation: classified-artifact ee9aa255451591e1e64c611b2ffbcb6e60e43ede:tests/test_onboarding_orchestrator.py:437616794b8c7496e39879d3fd2c6ac21e699f74
- citation: origin-dependency ee9aa255451591e1e64c611b2ffbcb6e60e43ede:registry/wave2d_evaluator_registry_v1_10.json:7dc8bc2493a46ad0f986c65cabc4576942632b65
- citation: origin-dependency ee9aa255451591e1e64c611b2ffbcb6e60e43ede:src/hayes_verify/onboarding_orchestrator.py:b7ccc229b3fcf5510fb5dc8f3705795fb5318bee
- rationale (verbatim):
  > Read at ee9aa25545: six first-party imports take reuse off the table, and three of its tests drive run_synthetic_pilot end to end, which needs the repository root's registry and contracts plus a pre-existing prior run under generated/onboarding/runs to compare inventories against. Two things here are worth adapting. test_no_hard_coded_windows_authority_path reads the module's own source text and requires that no absolute path into the authoring machine's EMS checkout appears in it, which is a governance check on the code rather than on its output. And four AuthoritySource cases refuse a fixture labelled as published EMS, refuse an unlabelled fixture, refuse an unknown source class and refuse malformed JSON.

## J3 — The 225 reference-only judgements, grouped summary

Generated from `docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json` by a scratchpad script selecting `rows[].outcome.final_state == "reference-only"` (225 rows), ordered by path. Each row's own rationale and citations are not repeated here -- they are in the committed JSON/Markdown record itself -- only the path, group and charter clause, so any row can be flagged by index or path for a closer look.

This tier contains 225 rows by group -- aa4-authority-record: 36, evaluator-registry-or-family: 18, generated-output: 124, onboarding-module: 3, onboarding-test-or-schema: 10, other: 16, script: 18.

| Index | Path | Group | Charter clause |
|-------|------|-------|-----------------|
| J3.1 | `certifications/aa4/aa4_d2_release_approver_authority_publication_certification.json` | aa4-authority-record | acceptance-traceability |
| J3.2 | `certifications/aa4/aa4_d4_target_ctrl039_binding_certification.json` | aa4-authority-record | immutable-target-contract |
| J3.3 | `certifications/aa4/aa4_d5_d8_post_recovery_readiness_reconciliation.json` | aa4-authority-record | fail-closed-handling |
| J3.4 | `certifications/aa4/aa4_d5_final_execution_readiness_reconciliation.json` | aa4-authority-record | assessment-package |
| J3.5 | `certifications/aa4/aa4_d5_post_client_binding_readiness_reconciliation.json` | aa4-authority-record | assessment-package |
| J3.6 | `certifications/aa4/aa4_d5_post_implementation_readiness_reconciliation.json` | aa4-authority-record | fail-closed-handling |
| J3.7 | `certifications/aa4/aa4_d5_real_evidence_acquisition_contract_publication_certification.json` | aa4-authority-record | acceptance-traceability |
| J3.8 | `certifications/aa4/aa4_d5_real_evidence_readiness_reconciliation.json` | aa4-authority-record | fail-closed-handling |
| J3.9 | `certifications/aa4/aa4_d5_runtime_binding_and_governed_result_publication_certification.json` | aa4-authority-record | acceptance-traceability |
| J3.10 | `certifications/aa4/aa4_d8_pre_execution_capability_gap_reconciliation.json` | aa4-authority-record | fail-closed-handling |
| J3.11 | `certifications/aa4/aa4_d8_run_002_pre_execution_capability_reconciliation.json` | aa4-authority-record | fail-closed-handling |
| J3.12 | `contracts/authorities/aa4/aa4_d7_one_run_execution_authorization_issued.json` | aa4-authority-record | read-only-acquisition-with-provenance |
| J3.13 | `contracts/authorities/aa4/aa4_d7_one_run_execution_authorization_issued_002.json` | aa4-authority-record | read-only-acquisition-with-provenance |
| J3.14 | `contracts/authorities/aa4/ems_aa4_real_evidence_acquisition_contract_1.0.0.json` | aa4-authority-record | read-only-acquisition-with-provenance |
| J3.15 | `contracts/authorities/aa4/ems_aa4_release_approver_authority_1.0.0.json` | aa4-authority-record | acceptance-traceability |
| J3.16 | `contracts/authorities/aa4/ems_aa4_runtime_binding_and_governed_result_contract_1.0.0.json` | aa4-authority-record | fail-closed-handling |
| J3.17 | `contracts/authority_candidates/aa4/aa4_d1_reviewer_identity_and_access_verification.json` | aa4-authority-record | acceptance-traceability |
| J3.18 | `contracts/authority_candidates/aa4/aa4_d5_d8_launcher_and_typed_source_recovery_contract.candidate.json` | aa4-authority-record | read-only-acquisition-with-provenance |
| J3.19 | `contracts/authority_candidates/aa4/aa4_d5_d8_launcher_typed_source_scope_correction.candidate.json` | aa4-authority-record | read-only-acquisition-with-provenance |
| J3.20 | `contracts/authority_candidates/aa4/aa4_d5_d8_live_runtime_recovery_contract.candidate.json` | aa4-authority-record | deterministic-collectors-and-evaluators |
| J3.21 | `contracts/authority_candidates/aa4/aa4_d5_evidence_authority_designation.candidate.json` | aa4-authority-record | acceptance-traceability |
| J3.22 | `contracts/authority_candidates/aa4/aa4_d5_github_read_only_client_binding.candidate.json` | aa4-authority-record | read-only-acquisition-with-provenance |
| J3.23 | `contracts/authority_candidates/aa4/aa4_d5_real_evidence_acquisition_contract.candidate.json` | aa4-authority-record | read-only-acquisition-with-provenance |
| J3.24 | `contracts/authority_candidates/aa4/aa4_d5_real_evidence_acquisition_contract_decision_request.json` | aa4-authority-record | fail-closed-handling |
| J3.25 | `contracts/authority_candidates/aa4/aa4_d5_runtime_binding_and_governed_result_contract.candidate.json` | aa4-authority-record | fail-closed-handling |
| J3.26 | `contracts/authority_candidates/aa4/aa4_d6_one_run_execution_authorization.candidate.json` | aa4-authority-record | read-only-acquisition-with-provenance |
| J3.27 | `contracts/authority_candidates/aa4/aa4_d6_one_run_execution_authorization_002.candidate.json` | aa4-authority-record | read-only-acquisition-with-provenance |
| J3.28 | `contracts/authority_candidates/aa4/aa4_d7_one_run_authorization_issuance_record.candidate.json` | aa4-authority-record | acceptance-traceability |
| J3.29 | `contracts/authority_candidates/aa4/aa4_d7_one_run_authorization_issuance_record_002.candidate.json` | aa4-authority-record | acceptance-traceability |
| J3.30 | `contracts/authority_candidates/aa4/ems_aa4_release_approver_authority_1.0.0.candidate.json` | aa4-authority-record | acceptance-traceability |
| J3.31 | `contracts/bindings/aa4/aa4_d4_target_ctrl039_binding.json` | aa4-authority-record | immutable-target-contract |
| J3.32 | `contracts/bindings/aa4/aa4_d5_github_read_only_client_binding.json` | aa4-authority-record | read-only-acquisition-with-provenance |
| J3.33 | `contracts/consumer_manifest.json` | other | acceptance-traceability |
| J3.34 | `contracts/contract_bundle_history.json` | other | acceptance-traceability |
| J3.35 | `contracts/contract_freeze.json` | other | acceptance-traceability |
| J3.36 | `contracts/schemas/aa4_release_approver_authority.schema.json` | aa4-authority-record | acceptance-traceability |
| J3.37 | `contracts/schemas/wave2d_evaluation_request.schema.json` | other | classification-and-applicability |
| J3.38 | `contracts/schemas/wave2d_evaluation_result.schema.json` | other | fail-closed-handling |
| J3.39 | `docs/EXTERNAL_REVIEW_HAYES_ONBOARDING_GUIDE.md` | other | acceptance-traceability |
| J3.40 | `docs/WAVE2D_IMMUTABLE_BATCH_RUNTIME.md` | other | fail-closed-handling |
| J3.41 | `docs/WAVE2D_ORGANIZATION_TARGET_RUNTIME.md` | other | acceptance-traceability |
| J3.42 | `docs/aa4/AA4_D5_REAL_EVIDENCE_CONTRACT_REVIEW.md` | aa4-authority-record | acceptance-traceability |
| J3.43 | `docs/aa4/AA4_D5_RUNTIME_RESULT_CONTRACT_REVIEW.md` | aa4-authority-record | fail-closed-handling |
| J3.44 | `docs/aa4/AA4_D6_ONE_RUN_AUTHORIZATION_REVIEW.md` | aa4-authority-record | read-only-acquisition-with-provenance |
| J3.45 | `generated/archive-assessment/ar3f/AR3F_RUNTIME_AUTHORITY_PUBLICATION.md` | generated-output | acceptance-traceability |
| J3.46 | `generated/archive-assessment/ar3f/AR3F_RUNTIME_AUTHORITY_PUBLICATION_CERTIFICATION.json` | generated-output | acceptance-traceability |
| J3.47 | `generated/archive-assessment/ar3f/ar3f_publication_staging_allowlist.json` | generated-output | acceptance-traceability |
| J3.48 | `generated/archive-assessment/ar3f/ar3f_runtime_authority_publication_manifest.json` | generated-output | acceptance-traceability |
| J3.49 | `generated/archive-assessment/ar3f/ci/contract_hash_ci_failure_analysis.json` | generated-output | acceptance-traceability |
| J3.50 | `generated/archive-assessment/ar3f/publication_audit.json` | generated-output | acceptance-traceability |
| J3.51 | `generated/archive-assessment/ar3f/publication_audit_script_failure.json` | generated-output | acceptance-traceability |
| J3.52 | `generated/external-review/publication/hayes_onboarding_external_review_publication_certification.json` | generated-output | acceptance-traceability |
| J3.53 | `generated/external-review/publication/hayes_onboarding_external_review_publication_certification_v2.json` | generated-output | acceptance-traceability |
| J3.54 | `generated/external-review/publication/hayes_onboarding_external_review_publication_manifest.json` | generated-output | acceptance-traceability |
| J3.55 | `generated/onboarding/NEW_REPOSITORY_ONBOARDING_AUDITOR_REPORT_TEMPLATE.md` | generated-output | assessment-package |
| J3.56 | `generated/onboarding/NEW_REPOSITORY_ONBOARDING_HAYES_AUTHORITY_PREFLIGHT.md` | generated-output | assessment-package |
| J3.57 | `generated/onboarding/NEW_REPOSITORY_ONBOARDING_MVP_ASSESSMENT.md` | generated-output | assessment-package |
| J3.58 | `generated/onboarding/NEW_REPOSITORY_ONBOARDING_MVP_USER_JOURNEY.md` | generated-output | assessment-package |
| J3.59 | `generated/onboarding/WS10_REASSESSMENT_CHANGE_DETECTION_IMPLEMENTATION.md` | generated-output | assessment-package |
| J3.60 | `generated/onboarding/WS1_REPOSITORY_IDENTITY_IMPLEMENTATION.md` | generated-output | assessment-package |
| J3.61 | `generated/onboarding/WS2_CLASSIFICATION_SNAPSHOT_IMPLEMENTATION.md` | generated-output | assessment-package |
| J3.62 | `generated/onboarding/WS3_EFFECTIVE_APPLICABILITY_IMPLEMENTATION.md` | generated-output | assessment-package |
| J3.63 | `generated/onboarding/WS4_ASSESSMENT_PLAN_IMPLEMENTATION.md` | generated-output | assessment-package |
| J3.64 | `generated/onboarding/WS5_EVIDENCE_REQUEST_COMPOSITION_IMPLEMENTATION.md` | generated-output | assessment-package |
| J3.65 | `generated/onboarding/WS6_CHECKOUT_IDENTITY_VERIFICATION_IMPLEMENTATION.md` | generated-output | assessment-package |
| J3.66 | `generated/onboarding/WS7_HUMAN_REVIEW_QUEUE_IMPLEMENTATION.md` | generated-output | assessment-package |
| J3.67 | `generated/onboarding/WS8_ASSESSMENT_OUTCOME_IMPLEMENTATION.md` | generated-output | assessment-package |
| J3.68 | `generated/onboarding/WS9_EVIDENCE_BUNDLE_IMPLEMENTATION.md` | generated-output | assessment-package |
| J3.69 | `generated/onboarding/new_repository_onboarding_capability_inventory.json` | generated-output | supported-control-profile |
| J3.70 | `generated/onboarding/new_repository_onboarding_gap_matrix.json` | generated-output | classification-and-applicability |
| J3.71 | `generated/onboarding/new_repository_onboarding_hayes_architecture_closure.json` | generated-output | assessment-package |
| J3.72 | `generated/onboarding/new_repository_onboarding_hayes_architecture_decisions.json` | generated-output | assessment-package |
| J3.73 | `generated/onboarding/new_repository_onboarding_hayes_authority_preflight.json` | generated-output | assessment-package |
| J3.74 | `generated/onboarding/new_repository_onboarding_hayes_capability_mapping.json` | generated-output | assessment-package |
| J3.75 | `generated/onboarding/new_repository_onboarding_hayes_contract_impact.json` | generated-output | assessment-package |
| J3.76 | `generated/onboarding/new_repository_onboarding_hayes_implementation_plan.json` | generated-output | assessment-package |
| J3.77 | `generated/onboarding/new_repository_onboarding_hayes_implementation_plan_v2.json` | generated-output | assessment-package |
| J3.78 | `generated/onboarding/new_repository_onboarding_hayes_pilot_exit_criteria.json` | generated-output | assessment-package |
| J3.79 | `generated/onboarding/new_repository_onboarding_implementation_plan.json` | generated-output | assessment-package |
| J3.80 | `generated/onboarding/new_repository_onboarding_mvp_assessment.json` | generated-output | assessment-package |
| J3.81 | `generated/onboarding/synthetic-pilot/CONTROLLED_SYNTHETIC_END_TO_END_PILOT_REPORT.md` | generated-output | assessment-package |
| J3.82 | `generated/onboarding/synthetic-pilot/SYNTHETIC_PILOT_CONTRACT_SEAM_ANALYSIS.md` | generated-output | assessment-package |
| J3.83 | `generated/onboarding/synthetic-pilot/SYNTHETIC_PILOT_ORCHESTRATION_IMPLEMENTATION.md` | generated-output | assessment-package |
| J3.84 | `generated/onboarding/synthetic-pilot/controlled_synthetic_end_to_end_pilot_certification.json` | generated-output | assessment-package |
| J3.85 | `generated/onboarding/synthetic-pilot/controlled_synthetic_end_to_end_pilot_manifest.json` | generated-output | assessment-package |
| J3.86 | `generated/onboarding/synthetic-pilot/controlled_synthetic_end_to_end_pilot_preflight_inventories.json` | generated-output | assessment-package |
| J3.87 | `generated/onboarding/synthetic-pilot/synthetic_pilot_contract_seam_analysis.json` | generated-output | assessment-package |
| J3.88 | `generated/onboarding/synthetic-pilot/synthetic_pilot_orchestration_completion.json` | generated-output | assessment-package |
| J3.89 | `generated/onboarding/synthetic-pilot/synthetic_pilot_orchestration_implementation.json` | generated-output | assessment-package |
| J3.90 | `generated/onboarding/ws10_prior_run_inventory.json` | generated-output | assessment-package |
| J3.91 | `generated/onboarding/ws10_reassessment_change_detection_completion.json` | generated-output | assessment-package |
| J3.92 | `generated/onboarding/ws10_reassessment_change_detection_implementation.json` | generated-output | assessment-package |
| J3.93 | `generated/onboarding/ws10_synthetic_change_detection.json` | generated-output | assessment-package |
| J3.94 | `generated/onboarding/ws1_repository_identity_completion.json` | generated-output | assessment-package |
| J3.95 | `generated/onboarding/ws1_repository_identity_implementation.json` | generated-output | assessment-package |
| J3.96 | `generated/onboarding/ws2_classification_snapshot_completion.json` | generated-output | assessment-package |
| J3.97 | `generated/onboarding/ws2_classification_snapshot_implementation.json` | generated-output | assessment-package |
| J3.98 | `generated/onboarding/ws3_effective_applicability_completion.json` | generated-output | assessment-package |
| J3.99 | `generated/onboarding/ws3_effective_applicability_implementation.json` | generated-output | assessment-package |
| J3.100 | `generated/onboarding/ws4_assessment_plan_completion.json` | generated-output | assessment-package |
| J3.101 | `generated/onboarding/ws4_assessment_plan_implementation.json` | generated-output | assessment-package |
| J3.102 | `generated/onboarding/ws5_evidence_request_composition_completion.json` | generated-output | assessment-package |
| J3.103 | `generated/onboarding/ws5_evidence_request_composition_implementation.json` | generated-output | assessment-package |
| J3.104 | `generated/onboarding/ws6_checkout_identity_verification_completion.json` | generated-output | assessment-package |
| J3.105 | `generated/onboarding/ws6_checkout_identity_verification_implementation.json` | generated-output | assessment-package |
| J3.106 | `generated/onboarding/ws7_human_review_queue_completion.json` | generated-output | assessment-package |
| J3.107 | `generated/onboarding/ws7_human_review_queue_implementation.json` | generated-output | assessment-package |
| J3.108 | `generated/onboarding/ws8_assessment_outcome_completion.json` | generated-output | assessment-package |
| J3.109 | `generated/onboarding/ws8_assessment_outcome_implementation.json` | generated-output | assessment-package |
| J3.110 | `generated/onboarding/ws9_evidence_bundle_completion.json` | generated-output | assessment-package |
| J3.111 | `generated/onboarding/ws9_evidence_bundle_implementation.json` | generated-output | assessment-package |
| J3.112 | `generated/wave2d/batch-runtime/organization_target_runtime_certification.json` | generated-output | acceptance-traceability |
| J3.113 | `generated/wave2d/batch-runtime/organization_target_runtime_gap_analysis.json` | generated-output | acceptance-traceability |
| J3.114 | `generated/wave2d/batch-runtime/wave2d_batch_runtime_certification.json` | generated-output | acceptance-traceability |
| J3.115 | `generated/wave2d/batch-runtime/wave2d_batch_runtime_dependency_manifest.json` | generated-output | acceptance-traceability |
| J3.116 | `generated/wave2d/batch-runtime/wave2d_batch_runtime_provenance.json` | generated-output | acceptance-traceability |
| J3.117 | `generated/wave2d/batch-runtime/wave2d_batch_runtime_recovery_manifest.json` | generated-output | acceptance-traceability |
| J3.118 | `generated/wave2d/evaluator-expansion/DEPENDENCY_SUPPLY_CHAIN_V110_AUTHORITY_PREFLIGHT.md` | generated-output | acceptance-traceability |
| J3.119 | `generated/wave2d/evaluator-expansion/DEPENDENCY_SUPPLY_CHAIN_V1_10_CLOSURE.md` | generated-output | acceptance-traceability |
| J3.120 | `generated/wave2d/evaluator-expansion/POST_V19_REMAINING_ASSESSMENT.md` | generated-output | acceptance-traceability |
| J3.121 | `generated/wave2d/evaluator-expansion/POST_V1_10_BASELINE_ASSESSMENT.md` | generated-output | acceptance-traceability |
| J3.122 | `generated/wave2d/evaluator-expansion/PRIORITY2_COMPLETION_SUMMARY.md` | generated-output | acceptance-traceability |
| J3.123 | `generated/wave2d/evaluator-expansion/TEST_QUALITY_V19_AUTHORITY_PREFLIGHT.md` | generated-output | acceptance-traceability |
| J3.124 | `generated/wave2d/evaluator-expansion/dependency-supply-chain-v110-verification/verification_manifest.json` | generated-output | acceptance-traceability |
| J3.125 | `generated/wave2d/evaluator-expansion/dependency-supply-chain-verification/verification_manifest.json` | generated-output | fail-closed-handling |
| J3.126 | `generated/wave2d/evaluator-expansion/dependency_supply_chain_batch_registry.json` | generated-output | acceptance-traceability |
| J3.127 | `generated/wave2d/evaluator-expansion/dependency_supply_chain_definitions.json` | generated-output | acceptance-traceability |
| J3.128 | `generated/wave2d/evaluator-expansion/dependency_supply_chain_family_coverage.json` | generated-output | acceptance-traceability |
| J3.129 | `generated/wave2d/evaluator-expansion/dependency_supply_chain_registry_v1_10_certification.json` | generated-output | acceptance-traceability |
| J3.130 | `generated/wave2d/evaluator-expansion/dependency_supply_chain_registry_v1_5_certification.json` | generated-output | acceptance-traceability |
| J3.131 | `generated/wave2d/evaluator-expansion/dependency_supply_chain_v110_authority_preflight.json` | generated-output | acceptance-traceability |
| J3.132 | `generated/wave2d/evaluator-expansion/dependency_supply_chain_v110_family_coverage.json` | generated-output | acceptance-traceability |
| J3.133 | `generated/wave2d/evaluator-expansion/dependency_supply_chain_v110_implementation_matrix.json` | generated-output | acceptance-traceability |
| J3.134 | `generated/wave2d/evaluator-expansion/dependency_supply_chain_v110_prebatch_validation.json` | generated-output | acceptance-traceability |
| J3.135 | `generated/wave2d/evaluator-expansion/dependency_supply_chain_v110_publication_recovery_manifest.json` | generated-output | acceptance-traceability |
| J3.136 | `generated/wave2d/evaluator-expansion/dependency_supply_chain_v1_10_closure.json` | generated-output | acceptance-traceability |
| J3.137 | `generated/wave2d/evaluator-expansion/documentation-governance-verification/verification_manifest.json` | generated-output | acceptance-traceability |
| J3.138 | `generated/wave2d/evaluator-expansion/documentation_governance_batch_registry.json` | generated-output | acceptance-traceability |
| J3.139 | `generated/wave2d/evaluator-expansion/documentation_governance_family_coverage.json` | generated-output | acceptance-traceability |
| J3.140 | `generated/wave2d/evaluator-expansion/documentation_governance_implementation_matrix.json` | generated-output | acceptance-traceability |
| J3.141 | `generated/wave2d/evaluator-expansion/documentation_governance_registry_v1_8_certification.json` | generated-output | acceptance-traceability |
| J3.142 | `generated/wave2d/evaluator-expansion/post_v19_remaining_controls.json` | generated-output | acceptance-traceability |
| J3.143 | `generated/wave2d/evaluator-expansion/post_v1_10_baseline_assessment.json` | generated-output | acceptance-traceability |
| J3.144 | `generated/wave2d/evaluator-expansion/priority2_completion_certification.json` | generated-output | acceptance-traceability |
| J3.145 | `generated/wave2d/evaluator-expansion/priority2_completion_manifest.json` | generated-output | acceptance-traceability |
| J3.146 | `generated/wave2d/evaluator-expansion/priority2_expansion_summary.json` | generated-output | acceptance-traceability |
| J3.147 | `generated/wave2d/evaluator-expansion/priority2_family_expansion_plan.json` | generated-output | acceptance-traceability |
| J3.148 | `generated/wave2d/evaluator-expansion/priority2_implementation_backlog.json` | generated-output | acceptance-traceability |
| J3.149 | `generated/wave2d/evaluator-expansion/priority2_remaining_implementation_backlog.json` | generated-output | acceptance-traceability |
| J3.150 | `generated/wave2d/evaluator-expansion/priority2_remaining_summary.json` | generated-output | acceptance-traceability |
| J3.151 | `generated/wave2d/evaluator-expansion/release-integrity-verification/verification_manifest.json` | generated-output | acceptance-traceability |
| J3.152 | `generated/wave2d/evaluator-expansion/release_integrity_batch_registry.json` | generated-output | acceptance-traceability |
| J3.153 | `generated/wave2d/evaluator-expansion/release_integrity_family_coverage.json` | generated-output | acceptance-traceability |
| J3.154 | `generated/wave2d/evaluator-expansion/release_integrity_implementation_matrix.json` | generated-output | acceptance-traceability |
| J3.155 | `generated/wave2d/evaluator-expansion/release_integrity_registry_v1_7_certification.json` | generated-output | acceptance-traceability |
| J3.156 | `generated/wave2d/evaluator-expansion/test-quality-v19-verification/verification_manifest.json` | generated-output | acceptance-traceability |
| J3.157 | `generated/wave2d/evaluator-expansion/test-quality-verification/verification_manifest.json` | generated-output | acceptance-traceability |
| J3.158 | `generated/wave2d/evaluator-expansion/test_quality_batch_registry.json` | generated-output | acceptance-traceability |
| J3.159 | `generated/wave2d/evaluator-expansion/test_quality_definitions.json` | generated-output | acceptance-traceability |
| J3.160 | `generated/wave2d/evaluator-expansion/test_quality_family_coverage.json` | generated-output | acceptance-traceability |
| J3.161 | `generated/wave2d/evaluator-expansion/test_quality_registry_v1_6_certification.json` | generated-output | acceptance-traceability |
| J3.162 | `generated/wave2d/evaluator-expansion/test_quality_registry_v1_9_certification.json` | generated-output | acceptance-traceability |
| J3.163 | `generated/wave2d/evaluator-expansion/test_quality_v19_authority_preflight.json` | generated-output | acceptance-traceability |
| J3.164 | `generated/wave2d/evaluator-expansion/test_quality_v19_family_coverage.json` | generated-output | acceptance-traceability |
| J3.165 | `generated/wave2d/evaluator-expansion/test_quality_v19_implementation_matrix.json` | generated-output | acceptance-traceability |
| J3.166 | `generated/wave2d/evaluator-expansion/test_quality_v19_prebatch_validation.json` | generated-output | acceptance-traceability |
| J3.167 | `generated/wave2d/evaluator-expansion/wave2d_v1_10_publication_manifest.json` | generated-output | acceptance-traceability |
| J3.168 | `generated/wave2d/evaluator-expansion/wave2d_v1_9_publication_manifest.json` | generated-output | acceptance-traceability |
| J3.169 | `registry/dependency_supply_chain_rules.json` | evaluator-registry-or-family | supported-control-profile |
| J3.170 | `registry/documentation_governance_rules.json` | evaluator-registry-or-family | fail-closed-handling |
| J3.171 | `registry/release_integrity_rules.json` | evaluator-registry-or-family | supported-control-profile |
| J3.172 | `registry/test_quality_rules.json` | evaluator-registry-or-family | acceptance-traceability |
| J3.173 | `registry/wave2d_batch_run_identity_spec.json` | other | assessment-package |
| J3.174 | `registry/wave2d_evaluator_registry_v1_10.json` | evaluator-registry-or-family | supported-control-profile |
| J3.175 | `registry/wave2d_evaluator_registry_v1_10_publication_allowlist.txt` | evaluator-registry-or-family | assessment-package |
| J3.176 | `registry/wave2d_evaluator_registry_v1_10_publication_spec.json` | evaluator-registry-or-family | acceptance-traceability |
| J3.177 | `registry/wave2d_evaluator_registry_v1_11.json` | evaluator-registry-or-family | supported-control-profile |
| J3.178 | `registry/wave2d_evaluator_registry_v1_5.json` | evaluator-registry-or-family | supported-control-profile |
| J3.179 | `registry/wave2d_evaluator_registry_v1_6.json` | evaluator-registry-or-family | supported-control-profile |
| J3.180 | `registry/wave2d_evaluator_registry_v1_7.json` | evaluator-registry-or-family | supported-control-profile |
| J3.181 | `registry/wave2d_evaluator_registry_v1_8.json` | evaluator-registry-or-family | supported-control-profile |
| J3.182 | `registry/wave2d_evaluator_registry_v1_8_publication_allowlist.txt` | evaluator-registry-or-family | assessment-package |
| J3.183 | `registry/wave2d_evaluator_registry_v1_8_publication_spec.json` | evaluator-registry-or-family | assessment-package |
| J3.184 | `registry/wave2d_evaluator_registry_v1_9.json` | evaluator-registry-or-family | supported-control-profile |
| J3.185 | `registry/wave2d_evaluator_registry_v1_9_publication_spec.json` | evaluator-registry-or-family | supported-control-profile |
| J3.186 | `registry/wave2d_organization_evidence_overrides.example.json` | other | read-only-acquisition-with-provenance |
| J3.187 | `registry/wave2d_organization_runtime_applicability.json` | other | classification-and-applicability |
| J3.188 | `registry/wave2d_organization_targets.json` | other | immutable-target-contract |
| J3.189 | `registry/wave2d_repository_map.json` | other | immutable-target-contract |
| J3.190 | `registry/wave2d_runtime_bindings_v1_0.json` | other | deterministic-collectors-and-evaluators |
| J3.191 | `schemas/assessment_plan.schema.json` | onboarding-test-or-schema | supported-control-profile |
| J3.192 | `schemas/checkout_verification.schema.json` | onboarding-test-or-schema | immutable-target-contract |
| J3.193 | `schemas/classification_snapshot.schema.json` | onboarding-test-or-schema | classification-and-applicability |
| J3.194 | `schemas/execution_readiness_manifest.schema.json` | onboarding-test-or-schema | deterministic-collectors-and-evaluators |
| J3.195 | `schemas/repository_snapshot.schema.json` | onboarding-test-or-schema | immutable-target-contract |
| J3.196 | `schemas/request_composition_manifest.schema.json` | onboarding-test-or-schema | acceptance-traceability |
| J3.197 | `scripts/Run-Wave2DImmutableBatch.ps1` | script | fail-closed-handling |
| J3.198 | `scripts/Stage-Wave2DEvaluatorRegistryV18ForPublish.ps1` | script | assessment-package |
| J3.199 | `scripts/Stage-Wave2DEvaluatorRegistryV19ForPublish.ps1` | script | assessment-package |
| J3.200 | `scripts/Test-Wave2DEvaluatorRegistryV18PublicationPreflight.ps1` | script | acceptance-traceability |
| J3.201 | `scripts/Test-Wave2DEvaluatorRegistryV19PublicationPreflight.ps1` | script | acceptance-traceability |
| J3.202 | `scripts/audit_ar3f_publication.py` | script | assessment-package |
| J3.203 | `scripts/build_ar3f_publication_artifacts.py` | script | acceptance-traceability |
| J3.204 | `scripts/build_priority2_remaining_backlog.py` | script | supported-control-profile |
| J3.205 | `scripts/build_test_quality_batch_registry.py` | script | deterministic-collectors-and-evaluators |
| J3.206 | `scripts/build_test_quality_v19_artifacts.py` | script | supported-control-profile |
| J3.207 | `scripts/build_test_quality_v19_authority_preflight.py` | script | classification-and-applicability |
| J3.208 | `scripts/build_wave2d_active_runtime_registry.py` | script | deterministic-collectors-and-evaluators |
| J3.209 | `scripts/build_wave2d_batch_runtime_artifacts.py` | script | assessment-package |
| J3.210 | `scripts/build_wave2d_v19_publication_artifacts.py` | script | assessment-package |
| J3.211 | `scripts/update_contract_bundle.py` | script | acceptance-traceability |
| J3.212 | `scripts/validate_ar3f_runtime_authority.py` | script | fail-closed-handling |
| J3.213 | `scripts/validate_priority2_completion.py` | script | supported-control-profile |
| J3.214 | `scripts/validate_test_quality_v19_prebatch.py` | script | fail-closed-handling |
| J3.215 | `src/hayes_verify/evaluator_families/documentation_governance.py` | evaluator-registry-or-family | fail-closed-handling |
| J3.216 | `src/hayes_verify/onboarding_bundle.py` | onboarding-module | assessment-package |
| J3.217 | `src/hayes_verify/onboarding_reassessment.py` | onboarding-module | assessment-package |
| J3.218 | `src/hayes_verify/onboarding_summary.py` | onboarding-module | fail-closed-handling |
| J3.219 | `tests/conftest.py` | other | deterministic-collectors-and-evaluators |
| J3.220 | `tests/fixtures/onboarding_authority/test_quality_control_requirements.json` | onboarding-test-or-schema | acceptance-traceability |
| J3.221 | `tests/fixtures/onboarding_authority/test_quality_publication_certification.json` | onboarding-test-or-schema | acceptance-traceability |
| J3.222 | `tests/fixtures/wave2d/organization_evidence_example.json` | other | read-only-acquisition-with-provenance |
| J3.223 | `tests/test_documentation_governance_family.py` | evaluator-registry-or-family | fail-closed-handling |
| J3.224 | `tests/test_onboarding_bundle.py` | onboarding-test-or-schema | assessment-package |
| J3.225 | `tests/test_onboarding_summary.py` | onboarding-test-or-schema | fail-closed-handling |

Flag any row above for correction by its index (for example `J3.7`) or its path in the notes.
## J4 — The 11 not-relevant judgements, grouped summary

Generated from `docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json` by a scratchpad script selecting `rows[].outcome.final_state == "not-relevant"` (11 rows), ordered by path.

This tier contains 11 rows by group -- evaluator-registry-or-family: 1, generated-output: 1, other: 3, script: 6.

| Index | Path | Group | Charter clause |
|-------|------|-------|-----------------|
| J4.1 | `.gitattributes` | other | acceptance-traceability |
| J4.2 | `.gitignore` | other | assessment-package |
| J4.3 | `generated/wave2d/evaluator-expansion/priority2_remaining_family_plan.json` | generated-output | assessment-package |
| J4.4 | `registry/wave2d_repository_path_overrides.example.json` | other | read-only-acquisition-with-provenance |
| J4.5 | `scripts/Build-Wave2DPriority2CompletionArtifacts.ps1` | script | assessment-package |
| J4.6 | `scripts/Build-Wave2DPriority2RemainingBacklog.ps1` | script | assessment-package |
| J4.7 | `scripts/Publish-Wave2DEvaluatorRegistryV18.ps1` | script | supported-control-profile |
| J4.8 | `scripts/Publish-Wave2DEvaluatorRegistryV19.ps1` | script | supported-control-profile |
| J4.9 | `scripts/build_priority2_completion.py` | script | supported-control-profile |
| J4.10 | `scripts/promote_test_quality_v19_batch.py` | script | excluded-evidence-promotion |
| J4.11 | `src/hayes_verify/evaluator_families/__init__.py` | evaluator-registry-or-family | deterministic-collectors-and-evaluators |

Flag any row above for correction by its index (for example `J4.7`) or its path in the notes.
## J5 — The reconciliation record's judgement_review_state

**The const, and where it is pinned.** `judgement_review_state` is a schema `const` in the Phase 20
reconciliation record schema, pinned `AGENT_AUTHORED_NOT_REVIEWED_BY_DEVELOPER`. It states, as a
matter of record rather than as an assertion the record makes about itself, that every one of the 289
judgements above was authored by an agent and has not yet been reviewed by the developer for
substantive correctness against the DEMO-1 charter. The named guard is
`tests/test_demo1a_reconciliation.py::test_no_judgement_text_claims_a_developer_ruling`, which sweeps
every judgement's rationale text and refuses one that claims a ruling it does not have.

**Why this item is asked at all, rather than left silent (D21-10).** The planner decided to surface
it: leaving the const untouched without asking would itself be a default by omission, which
D21-13/CLAUDE.md forbid for any item in this checkpoint. The review this checkpoint performs -- J1-J4
above, and `20-UAT.md` item 1 -- is exactly the review that constant says has not happened yet, so
whether the constant should now change is a fair question even though the planner's own recommendation
is to leave it as is.

**The two options, and what each leads to.**

- **Leave it unchanged.** The const keeps recording authorship, which stays true regardless of how
  much of J1-J4 the developer rules on today: this checkpoint's own ruling record and `20-UAT.md`
  item 1 are where the review itself gets recorded, not a flipped enum value on the reconciliation
  record. A partial J1-J4 ruling (for example, "approve J1 and J2, read J3 in full first") would make
  a flipped const actively misleading, since it would then claim a completeness the ruling does not
  have.
- **Change it in a follow-up plan.** If the developer wants the const itself to reflect that a review
  has now happened, that edit is deliberately not made by this phase or by this checkpoint -- it would
  be a Phase 20 artifact edit made from Phase 21, and D21-10 requires any such change to flow through
  its own named follow-up plan rather than through an inference made here.

**Agent recommendation, labelled as the agent's.** Leave it unchanged. The const records authorship,
which stays true; the review itself is recorded here (this checkpoint's own ruling record) and in
`20-UAT.md` item 1, which is where a reader would look for "was this reviewed", not at a schema
`const` on a different document. This is the agent's own recommendation, not a developer ruling; the
developer decides at this checkpoint.
