---
phase: "23"
slug: "supported-control-profile-its-approval-gate"
# status lifecycle: draft (seeded by plan-phase) -> validated (set by validate-phase)
status: validated
compliance_verdict: COMPLIANT
nyquist_compliant: true
wave_0_complete: true
audited: "2026-09-20"
head_commit: a9ed729cbe
branch: planning/aa4-d8-milestone
roadmap_criteria: 4
roadmap_criteria_covered: 4
requirements: 4
requirements_covered: 4
uncovered_clauses: 0
tests_added_by_this_audit: 0
created: "2026-09-20"
---

# Phase 23 — Validation Strategy

> Written after execution, as an audit rather than a plan. Every row below names either an
> executable check that was **run during this audit** or a **written record** that was read during
> it. Nothing is quoted from a plan's claim about itself. Where a figure was taken from an earlier
> record rather than re-measured here, the row says so.

**Outcome of the audit: no success-criterion clause and no requirement clause of this phase is
without an executable check or a cited record.** No test file was added, and no test was modified.
This report adds no check, because adding one that restates existing coverage would certify
nothing.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest >=8,<9 (pyproject.toml) |
| **Interpreter** | `./.venv/Scripts/python.exe` only — an unbound interpreter analyses the sibling worktree (T-1-28) |
| **Network guard** | `-p tests.aa4_suite_netblock` on every run |
| **Phase 23 surface** | 8 files, 195 tests (7 files created or extended by this phase, plus the Phase 21 consumption gate that Phase 23 extends) |
| **Whole-phase command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_profile_conditions.py tests/test_demo1a_profile_records.py tests/test_demo1a_profile_boundaries.py tests/test_demo1a_profile_approval_gate.py tests/test_demo1a_profile_checkpoint_record.py tests/test_demo1a_profile_ancestry.py tests/test_demo1a_phase23_governance.py tests/test_demo1a_profile_consumption_gate.py` |
| **Measured runtime** | 231.58 s for all eight files (background it; the watchdog kills a foreground run at 600 s of silence) |
| **Fast subset** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_phase23_governance.py tests/test_demo1a_profile_boundaries.py tests/test_demo1a_profile_checkpoint_record.py` (~3 s) |
| **Never** | `--basetemp` (an in-repo basetemp trips the credential sweep); no full-suite or `tests/test_demo1a_*.py` glob run in this audit (~20 min) |

Per-file collection, measured by `--collect-only` at HEAD `a9ed729cbe`:

| File | Tests |
|------|-------|
| `tests/test_demo1a_profile_approval_gate.py` | 51 |
| `tests/test_demo1a_profile_conditions.py` | 43 |
| `tests/test_demo1a_profile_consumption_gate.py` | 27 |
| `tests/test_demo1a_profile_records.py` | 17 |
| `tests/test_demo1a_profile_ancestry.py` | 16 |
| `tests/test_demo1a_profile_checkpoint_record.py` | 16 |
| `tests/test_demo1a_profile_boundaries.py` | 15 |
| `tests/test_demo1a_phase23_governance.py` | 10 |
| **Total** | **195** |

---

## Sampling Rate

- **After every task commit:** the fast subset, plus whichever phase file the task touched
- **After every wave:** the whole-phase command, backgrounded
- **Before any close-out:** `tests/test_demo1a_*.py` (30 files; last measured `1140 passed in
  1229.44s` at plan 23-13 — quoted from `23-13-SUMMARY.md`, not re-run here)
- **Max feedback latency:** ~232 s (the whole-phase command)

---

## ROADMAP Success-Criterion Map

Every check named below is a top-level test in the file named at the head of its group; all 195 of
them were run in this audit and passed.

### Criterion 1 — the ten conditions re-derived per control at the confirmed pin, DEMO-0 as cross-check only

| Clause | Enforcing check | Verdict |
|--------|-----------------|---------|
| The ten eligibility conditions are re-derived per control | `tests/test_demo1a_profile_conditions.py::test_the_real_pin_map_reproduces_the_pre_registered_figures` — asserts `condition_keys == d0.CONDITION_KEYS`, all 80 control rows, the per-condition status and reason-code counters, the 654 blocking cells and their owner split (`EMS_AUTHORITY` 94 / `HAYES_BUILD` 480 / `TARGET_GATE` 80) | COVERED |
| ...against the **developer-confirmed EMS pin**, with no other commit accepted | `::test_the_condition_map_refuses_an_ems_commit_other_than_the_confirmed_pin`, `::test_the_confirmed_pin_refusal_is_load_bearing`, `::test_the_condition_map_entry_point_has_no_default_and_no_bypass_parameter` | COVERED |
| Condition 2 comes from the Phase 22 resolver at run time, never re-implemented | `::test_condition_two_is_read_from_the_resolver_at_run_time`, `::test_condition_two_follows_the_resolver_record_it_is_given`, `::test_the_module_carries_no_resolver_code_literal`, `::test_an_unknown_resolver_applicability_token_raises_rather_than_reading_demonstrated`, `::test_the_condition_two_vocabulary_check_is_load_bearing` | COVERED |
| Only committed objects are read on the Hayes side | `::test_the_hayes_side_reads_committed_objects_only` | COVERED |
| Producing a **per-control condition map** (the committed record) | `tests/test_demo1a_profile_records.py::test_the_committed_condition_map_equals_its_regeneration_at_the_recorded_commits`, `::test_the_recorded_hayes_commit_is_the_pinned_ancestor_of_head`, `::test_every_phase_twenty_three_record_is_lf_only_and_free_of_raw_separators` | COVERED |
| Every non-DEMONSTRATED cell carries exactly one owner from a closed vocabulary | `tests/test_demo1a_profile_conditions.py::test_every_non_demonstrated_condition_gets_exactly_one_owner_from_the_closed_vocabulary`, `::test_an_unknown_reason_or_condition_raises_rather_than_defaulting`, `::test_the_owner_reason_closure_is_load_bearing`, `::test_a_row_whose_blocking_cell_has_no_owner_is_refused_by_every_rule`, `::test_the_row_owner_invariant_is_load_bearing` | COVERED |
| DEMO-0's matrix is a **cross-check, never authority** | `tests/test_demo1a_profile_boundaries.py::test_the_derivation_module_never_reads_the_demo0_matrix_or_a_working_tree_source` with `::test_the_demo0_read_check_fires_on_a_planted_read`; `tests/test_demo1a_profile_conditions.py::test_the_pure_core_never_calls_demo0_condition_two_or_evaluate_conditions`; `tests/test_demo1a_profile_records.py::test_the_crosscheck_is_labelled_and_never_resolves_toward_demo0`, `::test_the_crosscheck_equals_its_regeneration_and_records_every_divergence` | COVERED |
| A refusing EMS source is refused, not read as empty | `tests/test_demo1a_profile_conditions.py::test_an_unadmitted_ems_source_refuses_the_facts_rather_than_reading_empty`, `::test_applicability_fact_refuses_a_facts_mapping_naming_no_classification_input`, `::test_the_unadmitted_source_refusal_is_load_bearing`, `::test_a_duplicate_key_in_an_ems_yaml_source_refuses_the_source`, `::test_a_duplicate_member_or_non_standard_constant_in_a_json_source_refuses_the_source`, `::test_the_strict_yaml_duplicate_check_is_load_bearing` | COVERED |

### Criterion 2 — a bounded candidate, the human checkpoint, and consumption gated on approval

| Clause | Enforcing check or record | Verdict |
|--------|---------------------------|---------|
| A **bounded candidate profile** is proposed, over all six pre-registered membership rules | `tests/test_demo1a_profile_conditions.py::test_the_real_pin_membership_populations_are_the_pre_registered_figures` (each rule's size, members, controls digest, exclusion count and blocking-entry total), `::test_the_membership_rule_is_mechanical_over_row_order`, `::test_the_membership_rule_takes_only_the_map_and_a_closed_rule_id`, `::test_each_membership_rule_admits_its_pre_registered_synthetic_set`; `tests/test_demo1a_profile_records.py::test_the_committed_candidate_equals_its_regeneration_from_the_committed_map`, `::test_the_candidate_rule_populations_and_digests_are_the_pre_registered_figures` | COVERED |
| ...**naming the failing conditions of every excluded control** | `tests/test_demo1a_profile_conditions.py::test_every_excluded_control_names_every_non_demonstrated_condition_with_its_owner`; `tests/test_demo1a_profile_records.py::test_every_excluded_control_in_the_candidate_names_every_non_demonstrated_condition`; `tests/test_demo1a_profile_checkpoint_record.py::test_the_review_packet_names_every_blocking_condition_of_every_excluded_control` | COVERED |
| The candidate is a record and never itself consumable | `tests/test_demo1a_profile_records.py::test_the_candidate_is_a_record_and_never_a_consumable_profile`, `::test_the_candidate_states_the_applicability_fact_in_full`, `::test_the_membership_rule_texts_are_the_texts_the_candidate_record_carries` | COVERED |
| ...is **put to the developer at a human checkpoint** | **RECORD:** `23-CHECKPOINT-PROFILE-REVIEW.md`, seven separately asked items (O6, M1, M2, V1, E1, F1, B1), each with its question as asked, its options in order and a verbatim `### Developer Ruling` with a provenance line, committed alone at `3c8e899f0cc489028e50396e6c0dd38f7355289a`. Read read-only in this audit; not re-asked, re-ruled or re-interpreted. Its mechanical consequence is derived in `23-RULING-OUTCOME.md` (`PROFILE_APPROVED`). | SATISFIED BY RECORD |
| ...on material that faithfully presents the records ruled on | `tests/test_demo1a_profile_checkpoint_record.py::test_the_review_packet_presents_every_item_with_its_question_and_options_verbatim`, `::test_the_review_packet_lists_every_rule_with_its_members_and_digest`, `::test_the_review_packet_places_the_demo0_crosscheck_beside_the_map_as_a_crosscheck_only`, `::test_the_review_packet_records_every_considered_origin_main_row_and_draws_on_none`, `::test_the_packet_fidelity_check_fires_on_a_dropped_or_altered_row` | COVERED |
| The pinned ruling commit is the **first ruled version** of that record and touched nothing else | `tests/test_demo1a_profile_ancestry.py::test_the_pinned_profile_ruling_commit_is_the_first_ruled_version_of_the_record`, `::test_the_first_ruled_version_check_fires_on_a_planted_partial_ruling`, `::test_the_first_ruled_version_check_is_load_bearing` | COVERED |
| The recorded outcome is the record's own mechanical branch | `tests/test_demo1a_profile_checkpoint_record.py::test_the_ruling_outcome_record_matches_the_mechanical_branch`, `::test_the_profile_on_disk_matches_the_committed_branch`, `::test_the_profile_on_disk_check_fires_on_a_planted_mismatch` | COVERED |
| A check proves **only a developer-approved profile can be consumed** | `tests/test_demo1a_profile_approval_gate.py::test_no_approved_profile_exists_unless_the_phase_23_record_approves_it`, `::test_an_approved_profile_if_present_is_the_projection_of_the_ruled_candidate`, `::test_the_approved_profile_state_check_fires_on_a_planted_profile`, `::test_the_approved_profile_projection_is_schema_valid_and_digest_equal`, and the refusal chain `::test_an_all_reject_ruling_record_is_refused_by_the_phase_23_gate`, `::test_a_non_approving_option_on_any_ruled_item_is_refused`, `::test_a_profile_pinned_to_another_ems_commit_is_refused`, `::test_a_profile_citing_another_ruling_record_path_is_refused`, `::test_a_profile_citing_a_later_commit_of_the_same_record_is_refused`, `::test_a_profile_whose_controls_differ_from_the_ruled_digest_is_refused`, `::test_a_profile_id_other_than_the_ruled_one_is_refused`, `::test_an_approved_on_other_than_the_record_date_is_refused`, `::test_a_control_or_profile_version_other_than_the_ruled_fill_is_refused`, `::test_root_source_classes_other_than_the_ruled_projection_are_refused`, each with its own `_is_load_bearing` leg, plus `::test_the_refusal_precedence_is_first_match_wins` and `::test_the_declared_refusal_order_is_the_enforced_order`; the 27 items of `tests/test_demo1a_profile_consumption_gate.py` | COVERED |
| ...**by Phase 24 onward** — no module reaches a profile around the gate | `tests/test_demo1a_profile_boundaries.py::test_no_demo1a_module_consumes_a_profile_except_through_the_phase_23_gate`, `::test_the_consumer_sweep_fires_on_a_planted_consumer`, `::test_the_consumer_allowlist_is_the_measured_set`, `::test_the_ancestry_module_names_the_approved_profile_path_without_consuming_it`, `::test_the_ancestry_justification_check_fires_on_a_planted_read` | COVERED, limit SEC-23-01 |
| ...and no Phase 24-27 artifact predates the ruling | `tests/test_demo1a_profile_ancestry.py::test_no_phase_24_to_27_artifact_predates_the_profile_ruling`, `::test_a_phase_24_directory_commit_before_the_profile_ruling_is_reported`, `::test_commits_after_the_profile_ruling_are_not_reported`, `::test_a_new_demo1a_path_before_the_profile_ruling_is_reported`, `::test_a_phase_22_or_23_path_before_the_profile_ruling_is_not_reported`, `::test_the_phase_24_to_27_predicate_is_load_bearing`, `::test_the_declared_phase_twenty_two_and_twenty_three_paths_cover_the_new_demo1a_paths_at_head` | COVERED, limit T-23-105 |
| The checkpoint is **never auto-approved** | **Tests:** `tests/test_demo1a_profile_checkpoint_record.py::test_every_ruling_section_is_unruled_or_carries_verbatim_provenance`, `::test_the_record_shape_check_fires_on_a_ruling_without_provenance`, `::test_the_record_shape_check_accepts_a_fully_ruled_variant`, `::test_the_consumption_gate_reads_exactly_the_unruled_items_as_not_yet_ruled`, `::test_the_gate_parser_and_the_record_parser_agree_on_every_item`; `tests/test_demo1a_profile_approval_gate.py::test_a_fixture_marked_profile_is_refused_by_the_phase_23_gate`; `tests/test_demo1a_profile_consumption_gate.py::test_a_fixture_approval_marker_is_never_accepted_as_developer_approval`, `::test_an_approval_citing_an_unruled_record_is_refused`, `::test_an_approval_citing_a_record_with_no_ruling_section_is_refused`, `::test_an_approval_citing_a_partially_ruled_record_is_refused`. **Records:** `23-07-PLAN.md` frontmatter `autonomous: false` with Task 3 typed `checkpoint:human-verify gate="blocking"`; the record's own header states the never-auto-approvable rule and that every unruled field was left unruled on purpose. | COVERED (test + record) |

### Criterion 3 — EMS-side gaps written as requests; Hayes writes nothing to `../ems`

| Clause | Enforcing check | Verdict |
|--------|-----------------|---------|
| **Every** EMS-owned gap blocking a candidate control has a request row | `tests/test_demo1a_profile_records.py::test_every_ems_owned_gap_of_every_control_has_a_request_row` (176 rows; per-request-id counts; `candidate_of` reconciled against the candidate's own membership), `::test_the_register_row_check_fires_on_a_dropped_row` (a dropped row is reported by control and condition) | COVERED |
| The register is the rendering of the committed map and candidate | `::test_the_ems_request_register_equals_its_regeneration` | COVERED |
| Each row names the **control**, the **condition**, the missing authority (its `request_id` section) and the **evidence** | `::test_every_ems_owned_gap_of_every_control_has_a_request_row` (control and condition per row, headings equal the declared request ids) and `::test_every_request_cites_the_ems_commit_path_and_blob` — every evidence line is `<pin>:<path>:<blob>`, and each blob is re-read from the EMS tree at the confirmed pin | COVERED |
| Document-level EMS facts are requests, not condition failures; the Hayes-side contract fact is not an EMS ask | `::test_catalog_status_and_lineage_are_requests_and_not_condition_failures`, `::test_the_register_carries_the_hayes_contract_fact_as_not_an_ems_ask` | COVERED |
| Every EMS evidence-authority text maps to exactly one schema-valid class | `tests/test_demo1a_profile_conditions.py::test_every_ems_evidence_authority_text_maps_to_one_schema_valid_class` | COVERED |
| **A named check proves Hayes writes nothing to `../ems`** | `tests/test_demo1a_profile_boundaries.py::test_no_phase_twenty_three_module_can_write_or_spawn` — the named check, so identified in that file's own docstring: no Phase 23 module imports `subprocess`, `os`, `shutil`, `importlib`, DEMO-0's git reader or a stream provider, and none calls `open`, `__import__` or any of twelve path-writing methods. Non-vacuity: `::test_the_write_and_spawn_check_fires_on_a_planted_module` (seven planted offences, each reported once). No module escapes by not being listed: `::test_every_phase_twenty_three_module_is_declared`. The only reachable process boundary: `::test_the_phase_twenty_three_modules_reach_subprocess_only_through_the_git_reader` and `::test_the_git_reader_allowlist_is_still_the_four_read_verbs` (`cat-file`, `rev-parse`, `for-each-ref`, `merge-base`, by set equality). | COVERED |

### Criterion 4 — absent authority resolves `UNSUPPORTED` or `HUMAN_REVIEW`, never inferred

| Clause | Enforcing check | Verdict |
|--------|-----------------|---------|
| A control whose authority does not arrive resolves inside the `UNSUPPORTED` / `HUMAN_REVIEW_REQUIRED` subset, for **every** control and **every** absent-authority reason | `tests/test_demo1a_profile_approval_gate.py::test_the_fallback_never_returns_pass_fail_or_not_applicable_for_any_control_and_reason` — 72 controls x 14 reasons = 1008 evaluations, tallying `UNSUPPORTED` 966 / `HUMAN_REVIEW_REQUIRED` 42, with `PASS`, `FAIL`, `NOT_APPLICABLE` and `AUTHORITY_GAP` asserted forbidden by set difference | COVERED |
| It is **never inferred** — an unknown reason or an out-of-subset value raises | `::test_an_unknown_reason_or_an_out_of_subset_value_raises`, `::test_the_fallback_subset_check_is_load_bearing` (with `_fallback_value_allowed` neutralised the function returns `PASS`, so the refusal is doing the work) | COVERED |
| The function is not constant — authority present takes a different branch | `::test_an_authority_present_case_takes_a_different_branch` (the real Phase 22 resolver over a throwaway repository reaches both resolving codes; the fallback returns `None` for each) | COVERED |
| Reasons and outcomes are derived from the resolver and the C2 schema, not retyped | `::test_the_fallback_reasons_and_outcomes_are_derived_not_retyped` | COVERED |
| **In every run** — no outcome-assigning module bypasses the fallback | `tests/test_demo1a_profile_boundaries.py::test_every_outcome_assigning_module_routes_absent_authority_through_the_fallback`, `::test_the_routing_sweep_fires_on_a_planted_bypass`, `::test_the_routing_allowlist_is_the_measured_set` | COVERED, limit SEC-23-01 |

**Measured in this audit, closing the scope question the criterion raises.** The approved profile on
disk carries 21 controls, every one of them `when_authority_absent: UNSUPPORTED`; its control set is
exactly rule `R1`, and `R1` is a subset of the 66-member `R3` population the 1008-evaluation sweep
walks. So the exhaustive fallback sweep covers every control in the approved scope, not merely a
sample of it. (Computed with the bound interpreter over the committed condition map and the
committed profile.)

---

## Requirement Map

| Requirement | Clause | Enforcing check or record | Verdict |
|-------------|--------|---------------------------|---------|
| **PROFILE-01** | Ten conditions re-derived per control against the developer-confirmed EMS pin | Criterion 1 rows 1-4 | COVERED |
| **PROFILE-01** | Producing a per-control condition map | Criterion 1 row 5 | COVERED |
| **PROFILE-01** | DEMO-0's matrix used as a cross-check and never as authority | Criterion 1 row 7 | COVERED |
| **PROFILE-02** | A bounded candidate profile is proposed | Criterion 2 rows 1 and 3 | COVERED |
| **PROFILE-02** | ...naming the failing conditions of every excluded control | Criterion 2 row 2 | COVERED |
| **PROFILE-02** | ...and put to the developer at a human checkpoint | `23-CHECKPOINT-PROFILE-REVIEW.md` at `3c8e899f0c` (record), with the packet-fidelity and never-auto-approved checks of criterion 2 | SATISFIED BY RECORD + COVERED |
| **PROFILE-02** | **Only a developer-approved profile is consumed** | Criterion 2 rows 8-9 | COVERED |
| **PROFILE-03** | Every EMS-side authority gap blocking a candidate control is written as a request naming the control, the condition, the missing authority and the evidence | Criterion 3 rows 1-4 | COVERED |
| **PROFILE-03** | A named check proves Hayes writes nothing to `../ems` | `tests/test_demo1a_profile_boundaries.py::test_no_phase_twenty_three_module_can_write_or_spawn` and its four supporting items | COVERED |
| **PROFILE-04** | A control in approved scope whose authority does not arrive resolves `UNSUPPORTED` or `HUMAN_REVIEW`, in every run, never inferred | Criterion 4, all five rows, plus the measured `R1` subset-of-`R3` fact above | COVERED |

*Status vocabulary: COVERED · SATISFIED BY RECORD · PARTIAL · MISSING*

---

## Governance and Hygiene Checks (not requirement rows, but gates this phase carries)

| Invariant | Check | Verdict |
|-----------|-------|---------|
| No Phase 23 document instructs an unbound interpreter (T-1-28) | `tests/test_demo1a_phase23_governance.py::test_no_phase_twenty_three_document_invokes_a_bare_python`, `::test_the_bare_python_sweep_fires_on_an_injected_line`, `::test_the_bound_interpreter_is_not_flagged` | COVERED |
| The sweep exempts nothing | `::test_the_phase_twenty_three_sweep_carries_no_exclusion` | COVERED |
| No CR, NUL, U+2028 or U+2029 byte in any `23-*.md` | `::test_no_phase_twenty_three_document_carries_a_carriage_return_or_a_raw_separator`, `::test_the_raw_byte_check_fires_on_a_planted_carriage_return` | COVERED |
| The committed `docs/demo1a/` records are LF-only | `tests/test_demo1a_profile_records.py::test_every_phase_twenty_three_record_is_lf_only_and_free_of_raw_separators` | COVERED |
| Every declared capability control names a gate that exists | `tests/test_demo1a_profile_conditions.py::test_every_declared_capability_control_names_a_gate_that_exists`, and the same-named items in `tests/test_demo1a_profile_approval_gate.py`, `tests/test_demo1a_profile_ancestry.py` and `tests/test_demo1a_profile_consumption_gate.py` (the last with `::test_the_control_gate_check_fires_on_a_planted_missing_gate`) | COVERED |

**This document is itself on the `23-*.md` sweep surface.** It was written LF-only, carries no raw
separator, and spells every command with the bound interpreter; the governance file was re-run after
it was written.

---

## Manual-Only and Record-Satisfied Verifications

| Item | How it is satisfied | Notes |
|------|---------------------|-------|
| ROADMAP criterion 2, "put to the developer at a human checkpoint, never auto-approved" | `23-CHECKPOINT-PROFILE-REVIEW.md` — seven verbatim selections with provenance lines, committed alone at `3c8e899f0cc489028e50396e6c0dd38f7355289a` — **plus** the gate and record-shape tests named in the criterion 2 table. No test alone satisfies it, and none is asked to. | Read read-only in this audit. Under CLAUDE.md § Never re-open a genuinely-performed checkpoint, this record is not re-asked, re-ruled, re-interpreted or treated as suspect. It was not modified. |
| T-23-67 (`accept`) — verbatim wording could have been altered in transcription | No test can compare recorded words to what the developer selected; the gate matches pinned labels only, so an altered label fails closed rather than approving. Accepted in `23-07-PLAN.md`'s register and confirmed in `23-SECURITY.md`. | Residual by design, not a coverage gap. |

---

## Confirmed Limits (carried, not new findings)

Each was confirmed against the code or the record during this audit and is **already recorded**
elsewhere; none is reported here as a fresh gap.

| Limit | Confirmation in this audit | Carried to |
|-------|----------------------------|------------|
| **T-23-105 (`accept`)** — the Phase 24-27 declared path set is honoured by the predicate but inert through the composed walk, because `pre_profile_ruling_phase_artifact_commits` filters the Phase 21 walker's output and a downstream filter can only narrow | Read in `23-13-PLAN.md`'s register and in `tests/test_demo1a_profile_ancestry.py::test_the_phase_24_to_27_declared_path_set_ships_empty` and `::test_the_path_set_cardinality_pins_survive_optimisation` (both pass) | Phase 24 |
| **SEC-23-01 (WARNING)** — the routing and consumer sweeps iterate `glob("demo1a_*.py")`, so a later-phase module without that prefix is invisible to them | Confirmed at `tests/test_demo1a_profile_boundaries.py` `_all_module_names`. **Independently re-measured here:** `src/hayes_verify` holds 47 modules (46 excluding `__init__.py`), 11 in the `demo1a_*` glob, 36 outside; **0** outside-glob modules reference any of the ten profile-consumption or fallback tokens. The sweeps are complete over today's tree. | Phase 24 |
| `load_approved_profile` reads the working tree (WR-01 paragraph 3) | Bounded field-by-field by the identity, date, digest, version and class refusals named in the criterion 2 table, each with a load-bearing leg | stated limit |
| The phase-23 governance sweep **declares** 8 plans and 14 records while the glob now reaches more | Confirmed: `test_no_phase_twenty_three_document_invokes_a_bare_python` and `test_no_phase_twenty_three_document_carries_a_carriage_return_or_a_raw_separator` both run over `_globbed_paths()` / `_scanned_paths()` with an empty exclusion set, so every `23-*.md` is swept, including this document. Only the two **reach** checks use the declared lists, and they assert declared-is-reached, so a new document cannot make them fail or silently escape the real gates. | stated limit |
| **No plan-end glob figure exists for plan 23-07** | Confirmed: `23-07-PLAN.md` line 449 pre-registers `1107 passed` across 30 files, and `23-07-SUMMARY.md` states plainly that no such measured line appears in `23-RED-OBSERVATIONS.md`, in the commit messages or in `STATE.md`. It is a real gap in this phase's recorded verification history. **Assessment: it no longer bears on this phase's coverage.** The invariant that figure would have protected — that no Phase 23 change regressed the demo1a surface — is measured downstream of every Phase 23 commit by plan 23-13's plan-end glob, `1140 passed in 1229.44s` across 30 files (`23-13-SUMMARY.md`), and the phase surface itself was re-run here at 195 passed. The gap is a recording defect at 23-07, closed by later measurement rather than by argument. | recorded, closed downstream |

---

## Carried Review and Audit Debt (recorded, not gaps)

| ID | Source | Summary | State |
|----|--------|---------|-------|
| CR-01 | `23-REVIEW.md` | Ruling record's path pinned but not its commit | closed by 23-09 |
| CR-02 | `23-REVIEW.md` | `_condition_two` inferred DEMONSTRATED from "not the unresolved token" | closed by 23-10 |
| WR-01 | `23-REVIEW.md` | `profile_id` and `approval.approved_on` unbound by the gate | closed by 23-11 |
| WR-02 | `23-REVIEW.md` | `approved_profile_from_candidate` raised `KeyError` where it documented a precondition error | closed by 23-12 |
| WR-03 | `23-REVIEW.md` | `ems_facts` / `applicability_fact` degraded to empty instead of refusing | closed by 23-12 |
| WR-04 | `23-REVIEW.md` | The Phase 24-27 path predicate's escape not among the stated limits | closed by 23-13 (and see T-23-105) |
| WR-05 | `23-REVIEW.md` | R4 admitted a control whose blocking condition had no owner | closed by 23-10 |
| IN-01..IN-07 | `23-REVIEW.md` | Informational; dispositions recorded in the gap-closure SUMMARYs | recorded |
| SEC-23-01 | `23-SECURITY.md` | Sweep scope `demo1a_*.py` not carried in either threat row | WARNING, carried to Phase 24 |
| SEC-23-02 / SEC-23-03 | `23-SECURITY.md` | `PROFILE_RULED_OPTION_NOT_APPROVING` inert, `PROFILE_RULING_RECORD_NOT_PHASE_TWENTY_THREE` masked, in the shipped configuration | INFO |
| AR-1..AR-4 | `23-SECURITY.md` | The four `accept` rows, each with a rationale | accepted |
| line-length | `tests/test_lint_line_length_regression.py` | Pre-existing carried debt, not a Phase 23 regression | carried |

---

## Validation Audit 2026-09-20

| Metric | Count |
|--------|-------|
| ROADMAP criterion clauses examined | 25 |
| Requirement clauses examined | 10 |
| Clauses with no executable check and no cited record | **0** |
| Tests created by this audit | **0** |
| Implementation files modified | **0** |
| Escalations | 0 |

**Runs performed in this audit** (bound interpreter, `-p tests.aa4_suite_netblock`, no
`--basetemp`, one at a time, backgrounded):

- The eight-file whole-phase command: `195 passed in 231.58s (0:03:51)`, exit status 0 read from
  the runner itself and not from a pipe.
- `--collect-only` over the same eight files for the per-file counts tabled above.
- Two read-only measurement scripts with the bound interpreter, over committed records only: the
  approved profile's 21 controls and their fallback values; `R1` equals the approved set and is a
  subset of `R3`; the outside-glob consumer count for SEC-23-01.

**Read, not run:** `23-13-SUMMARY.md`'s `1140 passed` glob figure and the DEMO-0 regression figure
are quoted; neither the `tests/test_demo1a_*.py` glob nor the full suite was executed here, by
instruction and because each costs 20-30 minutes.

---

## Validation Sign-Off

- [x] Every ROADMAP success-criterion clause names an executable check or a cited record
- [x] Every PROFILE-01..04 clause names an executable check or a cited record
- [x] Every named check was run in this audit and passed (195/195)
- [x] Each positive check has a non-vacuity or load-bearing leg, run alongside it
- [x] The human checkpoint is recorded as performed, read read-only, and neither re-ruled nor re-interpreted
- [x] No implementation file, `docs/demo1a/` record, `STATE.md`, `ROADMAP.md`, `REQUIREMENTS.md` or the checkpoint record was modified
- [x] `nyquist_compliant: true` set in frontmatter

**Verdict: COMPLIANT.** Coverage is adequate as it stands; this audit adds no check.

**Approval:** validated 2026-09-20 (agent audit; no human ruling recorded, implied or sought).
