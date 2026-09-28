**Prepared by an agent. It rules on nothing.** This is Phase 29's packet for its blocking
contract-review gate: two independent items, the live target contract (LCONTRACT-02) and the live
assessment-package schema (LCONTRACT-01), so each can be ruled on from the committed schemas,
fixtures, tests and `29-RED-OBSERVATIONS.md` rather than from an agent's summary of them. Every
figure below comes from those committed files; `tests/test_demo1b_review_gate_record.py` fails if
a question, label, description, table row or RED citation here is dropped or altered. Nothing here
is a ruling, a recommendation or a default.

**How to read it.** § Questions as they will be asked holds each item exactly as the orchestrator
will ask it, header, question and option labels included. The sections after it hold the material
each item names. The ruling itself is recorded, verbatim and by the orchestrator alone, in
`.planning/phases/29-live-contracts-schema-widening/29-CHECKPOINT-CONTRACTS-GATE.md`, which today
records both items as NOT YET ASKED and NOT YET RULED.

**The item list, in the order asked:** LIVE_TARGET, LIVE_PACKAGE.

**No option label carries a recommendation.** Every option is yours to choose; none is preferred,
suggested or defaulted.

**Independence.** LIVE_TARGET and LIVE_PACKAGE are asked and recorded separately. A partial ruling
closes only its own item: LIVE_PACKAGE is asked and recorded even if LIVE_TARGET is ruled
rejected, and neither item's answer changes how the other is asked or recorded.
Phase 30 does not start until the item it builds on is ruled: Phase 30's transport build needs
LIVE_TARGET ruled approved, and Phase 30's live providers need LIVE_PACKAGE ruled approved.

**The gate is reached, not performed, until the developer rules.** This checkpoint carries
`gate="blocking"` and is never auto-approved: not by `workflow.auto_advance`, not by
`workflow._auto_chain_active`, not by `workflow.human_verify_mode`, and not by D29-12 or the
standing unattended ruling of 2026-09-17 (run continuously, stop only at blocking gates), which
stop at this gate. **No live action** is taken or authorised by this gate: the run itself still
waits for Phase 31's blocking go/no-go checkpoint (CLAUDE.md § Scope amendment).

**Where the ruling is recorded:**
`.planning/phases/29-live-contracts-schema-widening/29-CHECKPOINT-CONTRACTS-GATE.md`.

## Already ruled, not asked again

These are the developer's own earlier rulings, and prior orchestrator decisions this phase
inherits without re-opening. This checkpoint does not re-open any of them.

- **The Phase 27 gate rulings**
  (`.planning/phases/27-certification-the-closing-review-gate/27-CHECKPOINT-DEMO1B-GATE.md`, ruling
  commit `e92a5c7ad69653a36d3b977fa19e79033edbba5c`) -- target
  `https://github.com/oscarmackjr-twg/RiskMVP`, commit `42aa362c76980a934fbaa470e603b48c7ef4b0b7`
  (item SHA), owner approval "Developer is the sole owner and committer; approval is this ruling.
  Dated." (item OWNER), profile "Full profile: 21 controls", classes "All six classes", AUTHZ and
  SCOPE "Adopt as drafted". The live target contract's `repository` tuple, `commit_sha` const and
  `owner_approval`/`run_authorization` references pin these values, re-read fresh at the ruling
  commit, never typed from memory (29-01 Task 2, `test_every_pinned_value_equals_the_phase_27_gate_record_at_the_ruling_commit`).
- **The Phase 28 W1 ruling** -- TRANSPORT "Proceed to transport"
  (`.planning/phases/28-w1-diagnosis-blocking-ruling/28-CHECKPOINT-W1-GATE.md`, ruling commit
  `68e88ab4f38139dca5d61cc6b36e20ed6d67c1ef`), which authorises Phases 29-31 to build and prove the
  transport offline. This phase is that build's contracts half.
- **The v4.1 start rulings** (`.planning/v4.1-MILESTONE-START-RULINGS.md`) -- Q6, selected "Live
  mirror of fixture shape", which D29-02 implements as the field-for-field mirror this packet's
  § LIVE_PACKAGE describes, and Q7, selected "Live platform provider", which is covered at the
  marker level by D29-05 (one marker, `live_github_api:`, for both providers) and built for real
  in Phase 30.
- **D29-01 through D29-12** (`.planning/phases/29-live-contracts-schema-widening/29-CONTEXT.md`) --
  the certification-impact rules (D29-01..03), the marker and live-package rules (D29-04..07), the
  target-tuple reference rules (D29-08..10) and this checkpoint's own shape (D29-11, D29-12). None
  of these rulings rules on either item below: they govern how the schemas and this packet were
  built, not what the developer decides now.
- **CLAUDE.md's protected 02-06 ruling is protected as recorded** (CLAUDE.md § Critical
  anti-patterns, "Never re-open a genuinely-performed checkpoint"): it is not re-ruled, re-verified
  or re-opened by anything in this phase.

## What is being reviewed

- **The two demo1a schemas stay byte-identical (D29-01).**
  `schemas/demo1a_target_contract.schema.json` and `schemas/demo1a_assessment_package.schema.json`
  are unedited by this phase. 29-01 Task 3's and 29-02 Task 2's own `git diff --quiet` reads
  against the phase's own start revision, scoped to `schemas/demo1a_*`,
  `src/hayes_verify/demo1a_*`, `tests/fixtures/demo1a` and `docs/demo1a` (excluding
  `tests/test_demo1a_*`, which carries the one disclosed DI-29-01-01 exception), both printed
  `EXIT=0` (`29-RED-OBSERVATIONS.md` § 29-01 Task 3, § 29-02 Task 2).
- **`schemas/demo1b_live_target_contract.schema.json` (LCONTRACT-02).** New in this phase.
- **`schemas/demo1b_live_assessment_package.schema.json` (LCONTRACT-01).** New in this phase.
- **`src/hayes_verify/demo1b_contracts.py`.** New in this phase (29-01); read-only of
  `demo1a_contracts.load_contract_schemas()`, never editing `demo1a_contracts.py`.
- **`tests/fixtures/demo1b/contracts/live_target_contract.valid.json`.** sha256
  `5a5aebce037d7072e54741e4ff6481387006fc413043013ae52a02543cd654d2`, git blob
  `2076437d8bdee8957ea80fbf071e4c106fe8c68d`, 935 bytes, 30 lines.
- **`tests/fixtures/demo1b/contracts/live_assessment_package.valid.json`.** sha256
  `3c8e99a0cd1b73bba8e62b5b1e3256bd686e85daf2c19e1c61ba4ce15ce90d6d`, git blob
  `03ede87b3651973fc520f3a4ba6bb4522b8389e9`, 10352 bytes, 298 lines; its own
  `target_binding.target_contract_sha256` equals the live target fixture's own sha256 above.
- **The three demo1b test files, 100 passed together:** `tests/test_demo1b_contracts.py` (8
  collected), `tests/test_demo1b_live_target_contract_schema.py` (59 collected),
  `tests/test_demo1b_live_assessment_package_schema.py` (33 collected) --
  `29-RED-OBSERVATIONS.md` § 29-02 Task 1.
- **The agent's own naming choices, disclosed as choices made under D29-10.** `contract_kind`
  `DEMO1B_LIVE_TARGET_CONTRACT`, `authority_domain` `DEMO_1B_LIVE_SINGLE_RUN` and
  `repository.repository_kind` `LIVE_GITHUB_REPOSITORY` are this executor's own naming discretion
  (D29-10: "The live contract also carries distinct `contract_kind` and `authority_domain`
  consts... the planner names them"), not values ruled anywhere. `target_id` is kept as a shape
  (`$ref`'d to the shared `demo1a_contract_defs.schema.json#/$defs/target_id`, not pinned to a
  specific string): the live target contract does not mint or fix a particular `target_id` value.
  The live package fixture's evidence-record `source` tails (for example
  `live_github_api:demo1a-fixture-repository/README.md`, inherited from the demo1a package
  fixture's own synthetic tails under the new `live_github_api:` marker) are synthetic test data,
  not Phase 30 endpoints -- no live acquisition, transport or credential is exercised anywhere in
  this phase (CLAUDE.md § Scope).

## Questions as they will be asked

### LIVE_TARGET

**Header:** Live target

**Question:** Do you approve the DEMO-1B live target contract as committed? § LIVE_TARGET lists every constraint it admits or refuses, each with its named test and observed RED evidence. No option carries a preference. To amend it, choose Other and type the amendment; it is recorded verbatim. Your answer does not change how the other item is asked or recorded. (29-REVIEW-PACKET.md § LIVE_TARGET)

- Approve -- The live target contract is recorded as approved as committed, and Phase 30 may build the transport against it. No run is authorised by this answer: the run still waits for Phase 31's blocking go/no-go checkpoint.
- Reject -- The live target contract is recorded as rejected. Phase 30 does not start on it; a revised contract is reviewed again at its own blocking gate.

### LIVE_PACKAGE

**Header:** Live package

**Question:** Do you approve the DEMO-1B live assessment-package schema as committed? § LIVE_PACKAGE lists every constraint it admits or refuses, each with its named test and observed RED evidence. No option carries a preference. To amend it, choose Other and type the amendment; it is recorded verbatim. This item is asked and recorded whatever you ruled on LIVE_TARGET. (29-REVIEW-PACKET.md § LIVE_PACKAGE)

- Approve -- The live assessment-package schema is recorded as approved as committed, and Phase 30 may build the live providers against it. No run is authorised by this answer: the run still waits for Phase 31's blocking go/no-go checkpoint.
- Reject -- The live assessment-package schema is recorded as rejected. Phase 30 does not start on it; a revised schema is reviewed again at its own blocking gate.

## LIVE_TARGET

**Schema:** `schemas/demo1b_live_target_contract.schema.json`, `$id`
`https://hayes-verify.local/schemas/demo1b_live_target_contract.schema.json`.

**Fixture:** `tests/fixtures/demo1b/contracts/live_target_contract.valid.json`, sha256
`5a5aebce037d7072e54741e4ff6481387006fc413043013ae52a02543cd654d2`.

**What the shape says.** `repository_host` (`github.com`), `repository_owner`
(`oscarmackjr-twg`) and `repository_name` (`RiskMVP`) are the TARGET ruling's own URL, decomposed
into three separate consts (D29-10) so no live path allowlist ever parses a URL. `commit_sha`
carries the shared forty-hex `$ref` plus the ruled SHA const
`42aa362c76980a934fbaa470e603b48c7ef4b0b7`. `owner_approval.ruling_record` and
`run_authorization.ruling_record` both pin the Phase 27 gate record's own path and ruling commit
`e92a5c7ad69653a36d3b977fa19e79033edbba5c`; `owner_approval.item_id` is closed to `OWNER`,
`run_authorization.item_ids` is closed to `["AUTHZ", "SCOPE"]`. No authorization id or approval
text is minted or copied anywhere in the shape (D29-08, D29-09). `contract_kind`
(`DEMO1B_LIVE_TARGET_CONTRACT`), `authority_domain` (`DEMO_1B_LIVE_SINGLE_RUN`) and
`repository.repository_kind` (`LIVE_GITHUB_REPOSITORY`) are distinct closed consts, so no live
contract can validate as a fixture contract and no fixture contract as a live one.
`additionalProperties: false` holds at every object level: the root, `repository`,
`owner_approval` and `run_authorization`.

**Every constraint, its named test and where it fired RED:**

| Constraint | Named test | RED evidence |
|---|---|---|
| The demo1b loader refuses a non-`demo1b_`-prefixed name, a path resolving outside the schema directory, and a schema without an `$id`; it loads exactly the demo1a schemas plus the demo1b names, matching the on-disk file list, and imports only its allowlist reaching demo1a read-only | `test_the_loader_refuses_a_name_outside_the_demo1b_prefix`, `test_the_loader_refuses_a_name_resolving_outside_the_schema_directory`, `test_the_registry_refuses_a_schema_without_an_id`, `test_the_loaded_schemas_are_the_demo1a_contracts_read_only_plus_the_demo1b_names`, `test_the_demo1b_schema_names_are_exactly_the_demo1b_files_on_disk`, `test_the_module_imports_only_its_allowlist_and_reaches_demo1a_read_only`, `test_the_module_allowlist_check_fires_on_a_planted_import` | `29-RED-OBSERVATIONS.md` § 29-01 Task 1 -- the loader tests were RED before the module existed |
| The one valid live target contract fixture validates with zero errors and is its own canonical serialization; every pinned value equals the Phase 27 gate record at the ruling commit, and the check fires on a tampered record or schema; the ruling commit is the recorded rulings commit and an ancestor of HEAD | `test_the_valid_live_target_contract_fixture_validates_with_zero_errors`, `test_the_live_target_fixture_is_its_own_canonical_serialization`, `test_every_pinned_value_equals_the_phase_27_gate_record_at_the_ruling_commit`, `test_the_pinned_value_check_fires_on_a_tampered_record_or_schema`, `test_the_ruling_commit_is_the_recorded_rulings_commit_and_an_ancestor_of_head` | `29-RED-OBSERVATIONS.md` § 29-01 Task 2 -- the live target negative controls were RED against a weakened schema |
| `repository_host`, `repository_owner`, `repository_name` and `commit_sha` admit only the ruled tuple; any other value, a URL-spelled repository, a trailing newline in a tuple value, or a branch/ref/tag beside or instead of the SHA is rejected, and each tuple const is load-bearing | `test_a_live_target_contract_with_any_other_tuple_value_is_rejected`, `test_each_tuple_const_is_load_bearing`, `test_a_url_spelled_repository_is_rejected`, `test_a_trailing_newline_in_a_tuple_value_is_rejected`, `test_a_branch_or_ref_beside_or_instead_of_the_sha_is_rejected` | `29-RED-OBSERVATIONS.md` § 29-01 Task 2 -- the live target negative controls were RED against a weakened schema |
| `owner_approval` and `run_authorization` admit only the ruled record commit and their own closed item id(s), each reference const is load-bearing, and no authorization id or approval text is minted or copied; an undeclared key is rejected at every object level, `additionalProperties: false` holds throughout and the closure is load-bearing; every `$ref` resolves through the registry (the vacuity trap), and the resolution check fires on an unresolvable ref | `test_the_owner_approval_reference_admits_only_the_ruled_record_commit_and_item`, `test_the_run_authorization_reference_admits_only_the_ruled_record_commit_and_items`, `test_the_reference_consts_are_load_bearing`, `test_no_authorization_id_or_approval_text_is_minted_or_copied`, `test_every_object_level_rejects_an_undeclared_key`, `test_every_object_schema_declares_additional_properties_false`, `test_the_additional_properties_sweep_fires_on_a_planted_open_object`, `test_the_undeclared_key_ban_is_load_bearing`, `test_every_ref_in_the_live_target_contract_resolves_through_the_registry`, `test_the_ref_resolution_check_fires_on_an_unresolvable_ref` | `29-RED-OBSERVATIONS.md` § 29-01 Task 2 -- the live target negative controls were RED against a weakened schema |
| The unmodified demo1a schema and its own consts refuse the live target tuple, one constant at a time, by demo1a's own untouched code; the live contract refuses the demo1a fixture contract | `test_demo1a_refuses_live_target_tuple_by_its_own_unmodified_constants`, `test_demo1a_refuses_live_constants_one_at_a_time`, `test_demo1a_refuses_live_constants_because_of_its_consts`, `test_the_live_contract_refuses_the_demo1a_fixture_contract` | `29-RED-OBSERVATIONS.md` § 29-01 Task 3 -- wave 1 regression sampling |

**Each option's consequence.**

- **Approve.** The live target contract is recorded as approved as committed, and Phase 30 may
  build the transport against it. No run is authorised by this answer: the run still waits for
  Phase 31's blocking go/no-go checkpoint.
- **Reject.** The live target contract is recorded as rejected. Phase 30 does not start on it; a
  revised contract is reviewed again at its own blocking gate.

## LIVE_PACKAGE

**Schema:** `schemas/demo1b_live_assessment_package.schema.json`, `$id`
`https://hayes-verify.local/schemas/demo1b_live_assessment_package.schema.json`.

**Fixture:** `tests/fixtures/demo1b/contracts/live_assessment_package.valid.json`, sha256
`3c8e99a0cd1b73bba8e62b5b1e3256bd686e85daf2c19e1c61ba4ce15ce90d6d`.

**What the shape says.** The schema is `schemas/demo1a_assessment_package.schema.json` field for
field (D29-02): every property, `$ref` and `allOf` conditional mirrors that file's shape exactly,
differing only at the seven D29-02 declared pointers: `/$id`, `/title`, `/description`,
`/properties/package_kind/const`, `/$defs/target_binding/properties/target_contract/$ref`,
`/$defs/evidence_record/properties/source/pattern`,
`/$defs/evidence_record/properties/source/description`. The `source` pattern admits exactly one
live marker, `live_github_api:` (D29-04), keeping `fixture:`'s own rules -- a non-empty tail with
no whitespace or control characters, `maxLength` 400, the shared `no_control_characters` `$ref` --
and covers both the repository and platform providers with the one marker (D29-05: "the register
records both use `live_github_api:`; the path after the prefix tells them apart"). Both
cross-marker directions are refused by schema alone (D29-06): a `fixture:`-marked record inside an
otherwise-valid live package is refused by this schema's own `pattern`; a `live_github_api:`-marked
record inside an otherwise-valid demo1a package is refused by the demo1a schema's own unmodified
`pattern: "^fixture:..."` -- no code gate is added anywhere. `package_kind` is closed to
`DEMO1B_LIVE_ASSESSMENT_PACKAGE` (D29-07), `schema_version` starts `1.0.0`, and
`target_binding.target_contract` `$ref`s `schemas/demo1b_live_target_contract.schema.json` (29-01),
so a live package can only ever embed a live target contract.

**Every constraint, its named test and where it fired RED:**

| Constraint | Named test | RED evidence |
|---|---|---|
| The one valid live package fixture validates with zero errors and is the demo1a fixture with exactly the declared changes; the live and fixture package schemas differ at exactly the seven declared pointers and nowhere else, the diff check fires on an undeclared change, and the declared path values are the pinned live values | `test_the_valid_live_package_fixture_validates_with_zero_errors`, `test_the_live_package_fixture_is_the_demo1a_fixture_with_exactly_the_declared_changes`, `test_the_live_and_fixture_package_schemas_differ_at_exactly_the_declared_paths`, `test_the_declared_paths_diff_fires_on_an_undeclared_change`, `test_the_declared_path_values_are_the_pinned_live_values` | `29-RED-OBSERVATIONS.md` § 29-02 Task 1 -- the live package cross-marker and closure controls were RED against a weakened schema |
| A live source marker keeps `fixture:`'s own length, whitespace and control-character rules; a live source at the length bound is admitted; the marker's length and control-character guards are each load-bearing | `test_a_live_source_marker_keeps_the_fixture_marker_rules`, `test_a_live_source_at_the_length_bound_is_admitted`, `test_the_live_marker_length_and_control_character_guards_are_load_bearing` | `29-RED-OBSERVATIONS.md` § 29-02 Task 1 -- the live package cross-marker and closure controls were RED against a weakened schema |
| A fixture-marked record inside a live package, and a live-marked record inside a demo1a fixture package, are each refused; both cross-marker refusal directions are load-bearing | `test_cross_marker_a_fixture_marked_record_in_a_live_package_is_refused`, `test_cross_marker_against_demo1a_a_live_marked_record_in_a_fixture_package_is_refused`, `test_cross_marker_refusal_is_load_bearing_in_both_directions` | `29-RED-OBSERVATIONS.md` § 29-02 Task 1 -- the live package cross-marker and closure controls were RED against a weakened schema |
| `package_kind` is closed to the live const and the const is load-bearing; the live package embeds only a live target contract and that `$ref` is load-bearing; a fixture package and a live package do not cross-validate | `test_the_live_package_kind_is_closed`, `test_the_live_package_kind_const_is_load_bearing`, `test_the_live_package_embeds_only_a_live_target_contract`, `test_the_live_target_contract_ref_is_load_bearing`, `test_a_fixture_package_and_a_live_package_do_not_cross_validate` | `29-RED-OBSERVATIONS.md` § 29-02 Task 1 -- the live package cross-marker and closure controls were RED against a weakened schema |
| An undeclared key is rejected at every object level and `additionalProperties: false` holds throughout; every `$ref` in the live package schema resolves through the registry; no demo1b schema `$id` names `result` or `evidence` (the reserved-namespace guard) | `test_every_object_level_rejects_an_undeclared_key`, `test_every_object_schema_declares_additional_properties_false`, `test_every_ref_in_the_live_package_schema_resolves_through_the_registry`, `test_no_demo1b_schema_id_names_result_or_evidence` | `29-RED-OBSERVATIONS.md` § 29-02 Task 1 -- the live package cross-marker and closure controls were RED against a weakened schema |

**Each option's consequence.**

- **Approve.** The live assessment-package schema is recorded as approved as committed, and Phase
  30 may build the live providers against it. No run is authorised by this answer: the run still
  waits for Phase 31's blocking go/no-go checkpoint.
- **Reject.** The live assessment-package schema is recorded as rejected. Phase 30 does not start
  on it; a revised schema is reviewed again at its own blocking gate.
