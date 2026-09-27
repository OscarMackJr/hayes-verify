# Requirements: Hayes Verify — DEMO-1A External Repository Assessment MVP: Build & Certification

**Defined:** 2026-09-15
**Milestone:** v4.0 DEMO-1A — External Repository Assessment MVP: Build & Certification
**Core Value:** A missing target identity, reviewer authority, evidence, runtime binding, or
execution authorization must always produce a governed stop — never an inferred PASS or FAIL.

## Where these come from

| Source | What is drawn from it |
|---|---|
| The developer's DEMO-1 charter, verbatim in `.planning/v4.0-MILESTONE-START-RULINGS.md` | **Governing.** The transaction, the package contents, the exclusions, and the acceptance criterion (met only in DEMO-1B) |
| Start rulings Q1-Q14 in the same file | **Binding.** Among them: two authority domains, target named at a human gate, "bounded set, EMS asks", contracts first, v4.0 = 1A, read-only reconciliation of `origin/main`, DEMO-0's disclosed scope limit, the four result rules, replay semantics, package storage, the EMS pin procedure |
| `.planning/research/SUMMARY.md` and its four research files | Reuse patterns, pitfalls and reference formats. Their orchestrator corrections supersede the research files where noted |
| DEMO-0's accepted record (`generated/demo/`, v3.0) | The measured starting point: 0 of 80 controls demo-eligible. A cross-check, never EMS authority |
| `EMS_Hayes_Verify_User_Facing_External_Codebase_Demo_Roadmap_2026-09-09.md` | **Non-normative planning context only**, by its own Part 04. It authorizes nothing, and no target name in it is authorized |

**Authority domain.** Every requirement below is satisfied **on fixtures only**. v4.0 performs no live GitHub
acquisition, no external assessment and no live assessment persistence, and it names, contacts and authorizes no
target. CLAUDE.md § Scope applies unchanged. The milestone ends at the human review gate that alone can open
DEMO-1B (v4.1).

**The organising principle.** DEMO-1A is a transaction whose most likely failure is not a crash. It is a
success-shaped answer over missing inputs: a PASS with no evidence, a run over zero resolved controls reported as
complete, fixture evidence mistaken for live evidence, or a candidate record treated as authority. Several
requirements below therefore require **the check that would fire if the answer were unearned**, not just the
answer.

## v4.0 Requirements

### Read-Only Reconciliation of origin/main — start rulings Q7, Q8

- [x] **RECON-01**: A written reconciliation classifies every charter-relevant `origin/main` (`ee9aa25545`)
      artifact as reuse, adapt, reference-only, not-relevant or blocked-pending-authority, citing the commit,
      path and blob it read. The artifacts are: the WS1-WS10 onboarding modules, their tests and schemas, the
      evaluator registry and families, `aa4_live_evaluator.py`, and the AA4 authority records.
      *Amended 2026-09-15 (Phase 20 discuss-phase, D20-05 and D20-06): five states, not four.
      `blocked-pending-authority` is derived, never judged, and overrides reuse and adapt.*
      *Met 2026-09-16 (Phase 20). Derivation: `docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json` records
      `judged_count` 289 of `population_count` 289, `status` COMPLETE, 0 unjudged, across all five states
      (`reuse` 0, `adapt` 41, `reference-only` 225, `not-relevant` 11, `blocked-pending-authority` 12).
      Enforced by `test_the_population_is_the_pinned_net_diff`,
      `test_the_committed_record_is_complete_with_every_population_path_judged` with non-vacuity
      `test_the_completion_check_fires_on_a_removed_judgement`, `test_every_citation_resolves_to_its_recorded_blob`,
      `test_every_judgement_cites_its_own_origin_blob`, `test_the_final_state_counts_are_the_pinned_measurement`
      (pinned `==` literals and re-derived from the rows by `_final_state_tally`), and — since plan 20-14 —
      `every_row_rationale_problems`, which reaches all 289 judged rows with no group filter and was observed
      RED against a planted duplicate and a planted short rationale before being trusted.
      **Not claimed:** that the 289 judgements are substantively right. The record carries
      `judgement_review_state: AGENT_AUTHORED_NOT_REVIEWED_BY_DEVELOPER`; Phase 21's blocking contracts review
      is where that is settled.*
- [x] **RECON-02**: A named check proves the reconciliation read committed objects only. No merge, checkout,
      fetch, cherry-pick or push occurred, and this branch's history contains no `origin/main`-only commit.
      *Met 2026-09-16 (Phase 20). Derivation: three independent read-only evidence layers in
      `tests/test_demo1a_readonly_proof.py`, each with an observed RED control —
      `test_the_merge_base_with_origin_main_is_still_the_pinned_commit`,
      `test_no_origin_main_only_commit_is_reachable_from_head`,
      `test_the_strong_layer_holds_on_a_throwaway_baseline_and_goes_red_on_an_origin_merge`,
      `test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch` with
      `test_the_ref_layer_goes_red_when_the_ref_moves`,
      `test_no_head_reflog_entry_names_origin_main_or_an_origin_only_commit`, and
      `test_the_moderate_layer_goes_red_on_a_checkout_of_an_origin_only_commit`. The reader's verb allowlist is
      pinned `==` `{cat-file, rev-parse, for-each-ref, merge-base}` (D20-17), measured at exactly four after all
      sixteen plans, and since plan 20-13 `repository_root_confirmed` is called by `build_record` and
      `write_record` before any git read, with `test_every_declared_capability_control_names_a_gate_that_exists`
      failing if a declared control is ever left unwired again. `refs/remotes/origin/main` is unmoved at
      `ee9aa255451591e1e64c611b2ffbcb6e60e43ede`. The record states the five cases these layers cannot prove.*
- [x] **RECON-03**: Anything adopted from `origin/main` lands as new files on this branch, carrying source
      provenance (commit, path, blob) and its own test. `origin/main`'s 46/34 capability figures, measured against
      the `CANDIDATE_FROZEN` v1.10 registry, are recorded as non-authoritative, beside DEMO-0's 0 of 80 and never
      as a correction of it.
      *Met 2026-09-16 (Phase 20), vacuously on the adoption limb and substantively on the provenance gate.
      Derivation: `docs/demo1a/DEMO_1A_ADOPTION_MANIFEST.json` holds 0 entries — nothing was adopted — and the
      gate that would govern an adoption is nonetheless shipped and enforcing:
      `test_the_adoption_set_is_empty_and_stays_empty`, `test_a_planted_adoption_with_a_wrong_blob_is_refused`,
      `test_an_unregistered_adoption_header_is_refused`, `test_a_code_adoption_without_a_header_is_refused`. Since
      plan 20-12, under developer ruling D20-20, the unregistered-byte-copy scan reaches
      `src/hayes_verify/*.py`, `tests/test_*.py` and `schemas/*.json` as well as the four `demo1a_` globs — 158
      additional files, 4,171,765 bytes, zero hits — while every population path is exempted from ever being
      hashed, proven by `test_the_byte_copy_scan_never_reaches_a_population_path`, which records call lengths
      rather than merely checking for an empty result. The 46/34 figures are carried by
      `tests/test_demo1a_capability_figures.py`'s statement and premise checks, recorded beside DEMO-0's 0 of 80
      and never as a correction of it.*
- [x] **RECON-04**: The reconciliation record discloses DEMO-0's single-branch scope limitation. A check proves
      every committed DEMO-0 artifact under `generated/demo/` and `docs/demo/` is byte-unchanged.
      *Met 2026-09-16 (Phase 20). Derivation: `tests/test_demo1a_demo0_byte_unchanged.py` pins the tracked DEMO-0
      artifact set at exactly ten paths (`test_the_tracked_demo0_artifact_set_is_exactly_the_ten_pinned_paths`)
      and proves each byte-unchanged against the `v3.0` tag and its literal blob id
      (`test_every_demo0_artifact_is_byte_unchanged_against_v3_0_and_its_literal_blob`,
      `test_the_v3_0_tag_still_names_the_pinned_commit`), with two negative controls that fire —
      `test_a_one_byte_change_to_a_demo0_artifact_is_detected` and
      `test_a_line_ending_only_change_is_detected_by_the_carriage_return_pin`. The disclosure itself is guarded by
      `test_the_scope_limitation_describes_this_branch_only_and_reopens_nothing` with
      `test_the_disclosure_guard_fires_on_an_injected_reopening`, so the record cannot silently re-open DEMO-0's
      accepted BLOCKED state while disclosing its scope.*

### Contracts and the Contracts Review Gate — start rulings Q4, Q12

- [x] **CONTRACT-01**: A target-contract schema binds repository identity to an exact 40-hex commit SHA and
      rejects branch names, tags and short SHAs. Each structural constraint has a negative control observed
      firing.
      *Met 2026-09-17 (Phase 21). Derivation: `schemas/demo1a_target_contract.schema.json` pins
      `repository.commit_sha` to `$defs.commit_sha` (exactly 40 lowercase hex, `minLength` and
      `maxLength` both 40), so a branch name, a tag and a short SHA are each rejected by their own
      named control in `tests/test_demo1a_target_contract_schema.py`, observed RED first and
      recorded in `21-RED-OBSERVATIONS.md`. Code review CR-01 found nine pattern-bearing string
      fields accepting a trailing newline, `target_id` and `repository.repository_name` among
      them, because Python `re` matches `$` before one; closed by plan 21-10's shared
      `$defs.no_control_characters` guard, with `test_every_pattern_bearing_string_definition_is_protected`
      failing if a tenth such field is ever added without it.*
- [x] **CONTRACT-02**: A versioned supported-control profile schema carries the EMS commit pin, the exact control
      IDs and versions, per-control evidence-source classes and collector/evaluator binding, expected
      unsupported and human-review behaviour, and a dated human approval record. A profile without an approval
      record cannot be consumed.
      *Met 2026-09-17 (Phase 21). Derivation: `schemas/demo1a_supported_control_profile.schema.json` carries the EMS
      commit pin, control ids and versions, per-control evidence-source classes, collector and
      evaluator binding and the expected unsupported and human-review behaviour, with a dated
      approval record; `src/hayes_verify/demo1a_profile_consumption_gate.py` refuses consumption
      without one, proven by `tests/test_demo1a_profile_consumption_gate.py`. Code review CR-02
      found that gate accepting a ruling-record commit reachable from no ref — an object-database
      check only — so a fabricated commit would have satisfied it; closed by plan 21-11's required
      keyword-only `reachable_from` parameter and the eighth refusal code
      `PROFILE_APPROVAL_RECORD_COMMIT_UNREACHABLE`, proven by
      `test_a_dangling_committed_ruling_record_is_refused` with
      `test_the_same_dangling_commit_is_consumable_once_it_is_reachable` as its paired leg.*
- [x] **CONTRACT-03**: An assessment-package schema carries the run manifest, target and authority bindings,
      evidence records, per-control results with rationale, provenance, unresolved and human-review conditions,
      and known limitations. The package's run identity is distinct from its target identity.
      *Met 2026-09-17 (Phase 21). Derivation: `schemas/demo1a_assessment_package.schema.json` carries the run manifest,
      target and authority bindings, evidence records, per-control results with rationale and
      provenance, unresolved and human-review conditions and known limitations, with run identity
      distinct from target identity — `test_a_package_whose_run_id_equals_its_target_id_is_rejected`
      and its siblings in `tests/test_demo1a_assessment_package_schema.py`. CR-01's guard reaches
      this schema too, via `evidence_record.source` (plan 21-10).*
- [x] **CONTRACT-04**: A contracts decision record proposes each of the following and silently defaults none:
      the EMS commit pin (re-measured `../ems` HEAD, branch, tag and dirty count); the fixture source marker; the
      volatile-field allowlist; the golden and ignored package locations with their sweep coverage; and whether
      any frozen Wave 2D `contracts/` bundle is referenced.
      *Met 2026-09-17 (Phase 21). Derivation: `21-DECISION-RECORD.md` states seven items D1-D7 — the re-measured `../ems`
      commit pin, the fixture source marker, the volatile-field allowlist, the golden and ignored
      package locations with their sweep coverage, the frozen Wave 2D bundle reference, the
      origin/main reuse question and the canonical JSON form — each with alternatives and measured
      facts, none defaulted. Structure enforced by `tests/test_demo1a_decision_record.py`. The
      developer ruled on all seven at the checkpoint; the rulings live only in
      `21-CHECKPOINT-CONTRACTS-REVIEW.md`.*
- [x] **CONTRACT-05**: A blocking human checkpoint puts the three contracts and the decision record to the
      developer. No implementation phase begins until the developer's ruling is recorded verbatim. The
      checkpoint is never auto-approved and never satisfied by agent-authored text.
      *Met 2026-09-17 (Phase 21). Derivation: the blocking checkpoint of plan 21-08 was performed by the developer on
      2026-09-17 through the orchestrator's own AskUserQuestion calls in the main session, asked in
      six rounds of at most four, with no question or answer relayed through a subagent. The record
      `21-CHECKPOINT-CONTRACTS-REVIEW.md` carries each item's question, options, selected option and
      notes verbatim with provenance, and was committed alone at
      683372fbed4ded42150f82d294af25c9ad0c803a before any tracking write — the ancestry precondition
      exited 0. Twenty of twenty APPROVING. The executor halted at the checkpoint and wrote no
      ruling: `git grep` for the ruling field in its skeleton commits printed nothing.*

### Result Rules — start ruling Q9

- [x] **RESULT-01**: The per-control outcome vocabulary is a closed enum that keeps evaluated PASS, evaluated
      FAIL, `UNSUPPORTED`, `HUMAN_REVIEW` and an authority-gap outcome distinct, with no default branch. It is
      enforced by schema and by a named negative control.
      *Met 2026-09-17 (Phase 21). Derivation: `$defs.control_outcome` in the package schema is the closed six-token enum
      with no default branch, and `NOT_APPLICABLE` must cite an applicability rule source (D21-02).
      Enforced by `tests/test_demo1a_result_rules.py`, each rule observed RED first.*
- [x] **RESULT-02**: The schema rejects any evaluated PASS or FAIL that cites zero evidence records, proven by a
      named negative control.
      *Met 2026-09-17 (Phase 21). Derivation: the package schema's `$defs.control_result.allOf` requires a non-empty
      evidence citation for an evaluated PASS or FAIL, with its own named negative control in
      `tests/test_demo1a_result_rules.py` observed failing before the constraint existed.*
- [x] **RESULT-03**: A run in which no control resolves carries a distinct terminal status that is never
      success-shaped, proven by a named test.
      *Met 2026-09-17 (Phase 21). Derivation: a run resolving no control must carry `NO_CONTROL_RESOLVED`, and no
      success-shaped word may appear; the root `allOf` conditionals forbid rather than default, and
      `is_success_shaped` plus the named controls in `tests/test_demo1a_result_rules.py` prove it.*
- [x] **RESULT-04**: Missing or conflicting evidence authority yields its own per-control outcome, distinct from
      FAIL, `UNSUPPORTED` and `HUMAN_REVIEW`.
      *Met 2026-09-17 (Phase 21). Derivation: `AUTHORITY_GAP` is its own outcome with a closed reason vocabulary, and no
      other outcome may carry such a reason (D21-03), proven by its named controls in
      `tests/test_demo1a_result_rules.py`.*
- [x] **RESULT-05**: The package carries per-state counts only. The schema admits no aggregate score, grade or
      percentage field, proven by a named negative control.
      *Met 2026-09-17 (Phase 21). Derivation: the package admits no aggregate score, grade or percentage field and carries
      the six per-state counts only; `test_the_score_property_ban_fires_on_a_planted_property` proves
      the ban is load-bearing rather than vacuous.*

### EMS Classification and Applicability

- [x] **APPLIC-01**: Repository classification and effective applicability for a declared fixture target are
      resolved from the committed objects of the developer-confirmed EMS commit only. Candidate and working-tree
      EMS files are never admitted as authority, enforced through AUTH-02's source classifier rather than a
      reimplementation.
      *Met 2026-09-19 (Phase 22). Derivation: `src/hayes_verify/demo1a_applicability_resolution.py` reads the
      authority document only through the read-only four-verb `demo1a_git_reader` at `CONFIRMED_EMS_PIN`, asserted
      equal to the developer-confirmed pin in `21-DECISION-RECORD.md` D1 (22-01); a candidate source is refused
      by delegating to the unmodified AUTH-02 `demo0_source_classifier`
      (`test_the_resolver_delegates_classification_rather_than_re_deriving_it`); a working-tree file that
      disagrees with the committed blob is never admitted (`tests/test_demo1a_applicability_working_tree.py`, 2
      tests, the Nyquist gap filled at 8ab2243940); a non-regular tree entry at the authority path is refused
      (22-07). Security T-22-01/07/08/72: closed (22-SECURITY.md, threats_open 0 of 116).*
- [x] **APPLIC-02**: Unknown or unresolvable classification or applicability stays unresolved. A named test
      proves it never falls through to `NOT_APPLICABLE` or to supported.
      *Met 2026-09-19 (Phase 22). Derivation: sixteen closed, ordered `RESOLUTION_CODES` (fourteen refusals, two
      resolving); every refusal terminal is `APPLICABILITY_UNRESOLVED`, first-match-wins across all nineteen
      adjacent precedence stages (22-09); named tests include
      `test_every_one_of_the_eighty_controls_resolves_unresolved_and_never_not_applicable` (all 80 real EMS
      controls unresolved, per the developer's D22-07) and the per-code refusal and `*_is_load_bearing` legs, each
      observed failing against an input-ignoring stub and against neutralisation of its real check. Vacuity is
      excluded by the D22-08 synthetic fixture reaching `NOT_APPLICABLE` and `APPLICABLE`. Three review rounds'
      fail-opens (CR-01..05, GC-CR-01) were gap-closed and re-attacked (22-05..22-12).*
- [x] **APPLIC-03**: Every resolved applicability cites the EMS rule sources it was derived from.
      *Met 2026-09-19 (Phase 22). Derivation: every record carries `applicability_rule_citations` naming
      `ems_commit`, `path` and `blob`, validated against the shipped `$defs.applicability_rule_citation`;
      `uncited_resolutions` reports any resolving record whose citations are absent or malformed and is exercised
      by a planted-removal leg (22-03, 22-08); resolved records additionally name the Hayes-hypothetical shapes
      applied in `resolution_basis` (22-11). Carried, disclosed: a citation's shape is checked, not its
      provenance (GC-IN-02).*

### Supported-Control Profile — start ruling Q3

- [x] **PROFILE-01**: The ten DEMO-0 eligibility conditions are re-derived per control against the
      developer-confirmed EMS pin, producing a per-control condition map. DEMO-0's matrix is used as a
      cross-check and never as authority.
- [x] **PROFILE-02**: A bounded candidate profile is proposed, naming the failing conditions of every excluded
      control, and put to the developer at a human checkpoint. Only a developer-approved profile is consumed.
- [x] **PROFILE-03**: Every EMS-side authority gap blocking a candidate control is written as a request to EMS
      governance, naming the control, the condition, the missing authority and the evidence. A named check proves
      Hayes writes nothing to `../ems`.
- [x] **PROFILE-04**: A control in the approved scope whose authority does not arrive resolves `UNSUPPORTED` or
      `HUMAN_REVIEW` in every run; it is never inferred.

### Target Resolution

- [x] **TARGET-01**: A read-only target resolver verifies at read time that a fixture repository's declared
      identity resolves to exactly the contracted SHA. A moved ref, short SHA, substituted repository or missing
      object is a governed stop.
      *Met 2026-09-21 (Phase 24). Derivation: `src/hayes_verify/demo1a_target_resolution.py` carries a
      five-code first-match chain whose declared tuple is derived from the enforced order by comprehension,
      so the two cannot drift (IN-01). Each of the four named failure modes has its own code and its own
      driving test in `tests/test_demo1a_target_resolution.py` —
      `test_a_moved_identity_ref_is_refused`, `test_a_short_commit_sha_is_refused_before_any_git_call`,
      `test_a_substituted_repository_is_refused`, `test_a_missing_object_is_refused` — plus
      `test_an_unregistered_repository_name_is_refused` for the disclosed fifth code
      `TARGET_REPOSITORY_NOT_REGISTERED` (a planner decision, labelled as such in the module docstring, not a
      developer ruling). `test_each_declared_code_is_individually_reachable` proves per-code reachability and
      five `test_the_*_refusal_is_load_bearing` legs fire when their control is removed. The registry pins the
      identity ref, which is what makes `TARGET_REF_MOVED` a real condition with a real driver rather than the
      unreachable code 24-RESEARCH.md § Pitfall 1 predicted. All named checks resolved to real top-level `def`s
      by the orchestrator before this tick.*
- [x] **TARGET-02**: The resolver uses its own verb allowlist. A named check proves the three existing pinned
      allowlists (`aa4_git_object_provider.py`, `stream_git_object_provider.py`, `demo0_git_reader.py`) are
      byte-unchanged.
      *Met 2026-09-21 (Phase 24), under D24-07. Derivation, second half first: the byte-unchanged claim is
      closed by `test_the_three_pinned_allowlists_are_byte_unchanged` in
      `tests/test_demo1a_target_allowlist_pins.py`, pinned to revision `b2abf6084a`, with
      `test_the_byte_unchanged_pin_fires_on_a_planted_revision` as its leg and
      `test_the_pin_revision_is_an_ancestor_of_head` guarding the pin itself; `git diff --quiet b2abf6084a --`
      over the three paths exits 0, re-run by the orchestrator. FIRST HALF, READ UNDER ITS RULING: the bullet's
      wording "uses its own verb allowlist" predates D24-07, which ruled the opposite — the resolver declares NO
      allowlist of its own and reaches subprocess only through the four-verb reader, reusing that boundary
      instead of widening the surface. D24-08 ruled this wording drift accepted and NOT to be repaired
      ("Leave it, record the drift"), so the bullet is unedited. What is enforced is the ruled behaviour:
      `test_the_target_resolver_declares_no_verb_allowlist_of_its_own` (AST scan) and
      `test_the_target_resolver_reaches_subprocess_only_through_the_four_verb_reader`, each with a firing leg.
      This tick records the requirement as met AS RULED, not as originally worded.*

### Fixture Acquisition

- [x] **ACQUIRE-01**: Repository evidence is acquired read-only from fixture repositories at the contracted SHA,
      for exactly the evidence-source classes the approved profile names.
      *Met 2026-09-21 (Phase 24), under D24-06. Derivation: `demo1a_repository_evidence_provider.py` reads via
      `walk_blobs`/`read_blob_bytes`, neither of which touches the working tree.
      `test_the_provider_reads_the_contracted_commit_and_not_the_working_tree` proves the distinction rather
      than assuming it — a fixture repository's working tree is made to disagree with its committed content and
      the record still carries the committed digest. `test_the_seam_returns_one_record_per_declared_evidence_path`
      and `test_the_acquisition_writes_nothing_to_the_fixture_repository` carry the read-only half.
      SCOPE, AS RULED: the bullet's "exactly the evidence-source classes the approved profile names" predates
      D24-06, which bounded acquisition to TWO of the profile's six classes — 15 `EMS_REPOSITORY_EVIDENCE` and
      2 `EMS_PLATFORM_EVIDENCE`. The other four controls (EMS-CTRL-030/052/062/075) resolve UNSUPPORTED through
      the existing authority-absent fallback with no acquisition attempted and no refusal code. D24-08 ruled
      this wording drift accepted and not to be repaired, so the bullet is unedited; the ruled scope is proven
      in both directions by `test_the_four_other_class_controls_have_no_acquisition_attempted` and
      `test_the_composed_acquisition_returns_every_fixture_marked_record`. Gap closure at `0f50e367a1` added
      `EVIDENCE_RECORD_CLASS_OUT_OF_SCOPE`, so the boundary is now enforced by the orchestrator rather than
      resting on provider good behaviour.*
- [x] **ACQUIRE-02**: Platform evidence comes only from authored, recorded fixture responses, behind a
      transport-agnostic provider seam that a live implementation can later satisfy without changing
      orchestration or evaluators. An import-closure check and the network block prove no network call is
      possible.
      *Met 2026-09-21 (Phase 24), under D24-02/D24-03. Derivation: `demo1a_platform_evidence_provider.py` is a
      new `demo1a_`-namespace seam (never importing `aa4_fixture_evidence_provider.py`), serving exactly the
      approved profile's two `EMS_PLATFORM_EVIDENCE` controls from two authored fixtures under
      `tests/fixtures/demo1a/platform/`. `test_the_platform_provider_import_closure_carries_no_network_capable_import`
      and `test_the_network_block_is_installed_in_this_run` are the two named proofs, with
      `test_the_import_closure_check_fires_on_a_planted_network_import` as the closure leg and
      `test_the_platform_provider_acquires_under_the_network_block` exercising acquisition under the block.
      RECORDED HONESTLY, because the requirement's wording invites the opposite reading: the two proofs cover
      DIFFERENT channels and neither substitutes for the other — the import closure does not see an injected
      `Path`-typed seam holding filesystem capability, and the socket block does not see a subprocess channel.
      The joint claim is now enforced, not merely stated: T-24-55 was found OPEN by the security audit because
      the ban on overclaiming wording had no gate, and it is closed at `b7e823a1e1` by
      `test_both_platform_no_network_proofs_state_a_joint_claim_and_name_their_gaps` with a planted-overclaim
      leg.*
- [x] **ACQUIRE-03**: Every evidence record carries provenance (source, method, time, digest) with the fixture
      source marker. Digests are recomputed rather than trusted, and a package containing unmarked evidence is
      refused.
      *Met 2026-09-21 (Phase 24). Derivation, both halves. PROVENANCE:
      `test_the_record_digest_is_recomputed_from_the_blob_bytes` proves the digest is recomputed and
      `test_the_declared_digest_field_is_never_read` proves the declared one is not trusted;
      `test_the_composed_acquisition_returns_every_fixture_marked_record` carries the `fixture:` marker.
      REFUSAL: the orchestrator's chain — nine codes after gap closure, declared tuple derived from the
      enforced order — refuses an unmarked, malformed or duplicate-id record, driven by
      `test_an_unmarked_evidence_record_refuses_the_acquisition`,
      `test_a_malformed_evidence_record_refuses_the_acquisition`,
      `test_two_records_sharing_an_identifier_refuse_the_acquisition`, with
      `test_each_declared_acquisition_code_is_individually_reachable` proving per-code reachability, nine
      `test_the_*_is_load_bearing` legs, and `test_the_declared_acquisition_chain_is_load_bearing` asserting
      both halves so an emptied tuple cannot pass. CARRIED LIMIT: deferred item 8 records that
      `test_the_declared_digest_field_is_never_read` passes only because `pyproject.toml` sets an in-repo
      `--basetemp`; the coupling is undocumented in the provider and is open.*
- [x] **ACQUIRE-04**: Recorded fixtures contain no credential or token material. A named test proves the
      credential sweep covers every new fixture directory.
      *Met 2026-09-21 (Phase 24). Derivation: the requirement asks for a TEST, not an argument — "coverage
      follows from placement" is true here (the repository-wide sweep derives its surface from `git ls-files`
      unioned with `git ls-files --others --exclude-standard`) and is still not what was asked. Plan 24-08 wrote
      it: `test_the_credential_sweep_covers_every_phase_twenty_four_fixture_directory` with
      `test_the_fixture_coverage_check_would_miss_a_gitignored_directory` as the leg that shows the same check
      fails for a gitignored directory, plus `test_no_phase_twenty_four_fixture_carries_credential_material`
      with `test_the_fixture_credential_scan_fires_on_a_planted_token`, and
      `test_the_credential_sweep_helpers_are_the_suite_sweeps_own` pinning the helpers to the suite sweep's own
      rather than a drifting copy. Beside them the repository-wide
      `test_no_real_credential_or_key_material_in_the_repository` (`tests/test_aa4_suite_credential_sweep.py`)
      reads 29 passed, re-run by the orchestrator. Plan 24-08 also measured and corrected two false claims its
      own plan made about this tree — `git check-ignore -q generated` exits 1 (not 0) because `generated/`
      holds 26 tracked files, and the scanned surface does contain entries under that prefix — either of which,
      written as specified, would have shipped a red assertion.*

### Collectors and Evaluators

- [x] **EVALUATE-01**: Collectors and evaluators run deterministically over the approved profile's controls,
      consuming evidence only through the provider seam.
- [x] **EVALUATE-02**: Missing, unsupported, conflicting and insufficient evidence each yield their own governed
      outcome. Each is proven by a fixture observed RED against the defect before its test is trusted, and none
      raises uncaught.
- [x] **EVALUATE-03**: Every per-control result carries machine-readable rationale citing the evidence record IDs
      and eligibility conditions behind it.

### Assessment Package — start rulings Q10, Q11

- [x] **PACKAGE-01**: The package writer seals a schema-valid package atomically under a confined root. Named
      tests prove it refuses path traversal, a case-variant junction escape (closing the GC-WR-01 pattern for the
      new writer) and a symlink cycle.
- [x] **PACKAGE-02**: Fixture-run packages are written under the gitignored `evidence/demo1a_runs/` root. One
      golden package per fixture scenario is committed under a non-ignored fixtures path, and a named test proves
      the credential sweep covers that golden directory.
- [x] **PACKAGE-03**: Two runs over unchanged fixtures produce byte-identical canonical JSON except fields on an
      exactly pinned, non-vacuous volatile allowlist. The named test includes an unsorted-order RED leg.

### Orchestration Entry Point

- [x] **ENTRY-01**: One stable orchestration entry point runs the transaction from target contract through
      sealed package and emits machine-readable JSON. A check proves `src/hayes_verify/cli.py` and
      `src/hayes_verify/orchestration.py` are byte-unchanged.
- [x] **ENTRY-02**: The entry point replays a sealed package's manifest and reproduces its results under
      PACKAGE-03's rule.

### Certification and the Closing Review Gate — start rulings Q1, Q2, Q5

- [x] **CERTIFY-01**: A DEMO-1A certification package records the verified build: the contracts, the approved
      profile, the fixture scenarios, the golden packages, the replay proof, the carried debt and the known
      limitations.
- [x] **CERTIFY-02**: A review-gate packet names every decision needed to open DEMO-1B: target repository, exact
      commit SHA, owner approval, exact supported-control profile, evidence-source classes, single-use
      authorization, and any CLAUDE.md amendment. Agents prepare the packet, and the gate is recorded as reached
      and not performed until the developer rules.
- [x] **CERTIFY-03**: A full-suite measurement shows the suite no smaller and no less green than the v3.0 close
      (19-13 run 2: 2481 passed, with only the two D2 accepted-residual failures). A written record confirms no
      existing test was relaxed or deleted, no DEMO-0 artifact changed, and `pyproject.toml` is byte-unchanged.

## Future Requirements

### DEMO-1B One-Run Acceptance (v4.1) — not opened

Opened only after the v4.0 review gate, where the developer names the target and issues a single-use
authorization. Bounds from start ruling Q1:

- **Live read-only acquisition** against the exact developer-named repository, commit SHA, supported-control
  profile and evidence-source classes, with read-only GitHub API access.
- **A local, non-promoted assessment package** for that single run.
- **Single-use authorization**, consumed once.
- **DEMO-1 acceptance certification**: the developer's ruling that the run package meets the charter's
  acceptance criterion. It is not a compliance conclusion about the target.

### DEMO-2..9 — deferred

Runtime recovery and reusable acquisition, generalized run service, results and reporting contract, review
console, human review and disposition, independent external pilot, and release baseline. All deferred.

### D9 Request Package — still deferred

- **D9-01..03**: unmoved. Its four prerequisites remain outside this repository's power.

## Out of Scope

Every v1.0, v2.0, v2.1 and v3.0 exclusion carries forward unchanged. These are the ones this milestone makes newly
tempting to cross:

| Exclusion | Reason |
|---|---|
| UI implementation | Charter exclusion |
| Evidence promotion, including carrying fixture evidence into DEMO-1B | Charter exclusion; fixture evidence has no live provenance chain |
| Target-repository mutation | Charter exclusion |
| Unsupported-control inference | Charter exclusion; also forbidden by the core value |
| Compliance certification, and any aggregate score or grade | Charter exclusion; Q9's no-aggregate-score rule makes it structural |
| Live GitHub acquisition, external assessment, or live assessment persistence in any v4.0 phase | CLAUDE.md § Scope, and start rulings Q1 and Q5; this is DEMO-1B's domain |
| Naming, contacting, evaluating or authorizing a target | Start ruling Q2: the developer names it at the review gate. DiagramTelerikBlazor, Telerik, PBCONNECT, Hometown and Bluto stay unauthorized |
| Merging, checking out, fetching or cherry-picking `origin/main` | Start ruling Q7; CLAUDE.md § Scope |
| Changing EMS authority, or writing anything to `../ems` | `AUTHORITY.md`; start ruling Q3 (gaps are requests) |
| Modifying DEMO-0 artifacts, frozen AA4 modules, verified `demo0_*` modules, or untracked Wave 2D files | Accepted and verified records; protected worktree (T-1-11) |
| Reusing `AA4-BLUTO-ONE-RUN-002` or any prior authorization | Expired, unused and non-transferable |
| Push, merge, workflow dispatch, or binding activation | Standing scope constraint |
| Repo-wide lint or format | Protected worktree: lint only the files a task edits |

## Traceability

| Requirement | Phase | Status |
|---|---|---|
| RECON-01 | Phase 20 | Complete |
| RECON-02 | Phase 20 | Complete |
| RECON-03 | Phase 20 | Complete |
| RECON-04 | Phase 20 | Complete |
| CONTRACT-01 | Phase 21 | Complete |
| CONTRACT-02 | Phase 21 | Complete |
| CONTRACT-03 | Phase 21 | Complete |
| CONTRACT-04 | Phase 21 | Complete |
| CONTRACT-05 | Phase 21 | Complete |
| RESULT-01 | Phase 21 | Complete |
| RESULT-02 | Phase 21 | Complete |
| RESULT-03 | Phase 21 | Complete |
| RESULT-04 | Phase 21 | Complete |
| RESULT-05 | Phase 21 | Complete |
| APPLIC-01 | Phase 22 | Complete |
| APPLIC-02 | Phase 22 | Complete |
| APPLIC-03 | Phase 22 | Complete |
| PROFILE-01 | Phase 23 | Complete |
| PROFILE-02 | Phase 23 | Complete |
| PROFILE-03 | Phase 23 | Complete |
| PROFILE-04 | Phase 23 | Complete |
| TARGET-01 | Phase 24 | Complete |
| TARGET-02 | Phase 24 | Complete |
| ACQUIRE-01 | Phase 24 | Complete |
| ACQUIRE-02 | Phase 24 | Complete |
| ACQUIRE-03 | Phase 24 | Complete |
| ACQUIRE-04 | Phase 24 | Complete |
| EVALUATE-01 | Phase 25 | Complete |
| EVALUATE-02 | Phase 25 | Complete |
| EVALUATE-03 | Phase 25 | Complete |
| PACKAGE-01 | Phase 26 | Complete |
| PACKAGE-02 | Phase 26 | Complete |
| PACKAGE-03 | Phase 26 | Complete |
| ENTRY-01 | Phase 26 | Complete |
| ENTRY-02 | Phase 26 | Complete |
| CERTIFY-01 | Phase 27 | Complete |
| CERTIFY-02 | Phase 27 | Complete |
| CERTIFY-03 | Phase 27 | Complete |

**Coverage:**
- v4.0 requirements: 38 total
- Mapped to phases: 38
- Unmapped: 0

---
*Requirements defined: 2026-09-15*
*Last updated: 2026-09-15 after initial definition; the developer confirmed the list without adjustment ("Yes, write them"; "No, it's covered")*
