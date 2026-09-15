---
phase: "19"
slug: "outputs-tooling-guarantees-the-terminal-gate"
status: verified
# threats_open = count of OPEN threats at or above workflow.security_block_on severity (the blocking gate)
threats_open: 0
asvs_level: 1
block_on: high
created: "2026-09-14"
---

# Phase 19 — Security

> Per-phase security contract: threat register, accepted risks, and audit trail. Created by
> `/gsd-secure-phase 19` (State B) on 2026-09-14. The register is generated from the nine plans'
> committed `<threat_model>` blocks; statuses are the `gsd-security-auditor` verdict (`## OPEN_THREATS`),
> with T-19-23, T-19-35, T-19-38 and T-19-39 adjudicated against code-review findings CR-01 and CR-02
> (`19-REVIEW.md`), both reproduced live by the orchestrator. Updated 2026-09-15 (State A) after gap-closure
> plans 19-10..19-13: the auditor re-audited T-19-35, T-19-38 and T-19-39 and verified the thirty new rows
> T-19-62..T-19-91 (`## SECURED`), with live re-runs of the named tests and the plans' record verifies.

**PHASE 19 THREAT-SECURE** -- `threats_open: 0` of 91 registered threats (re-audit 2026-09-15). The 2026-09-14
blocking threats T-19-38 and T-19-39 were closed by the developer-authorized CR-02 fix (plan 19-10), and
T-19-35 by the CR-01 fix (plan 19-11); no risk was accepted to reach this state. Residual code-review
debt from the gap-closure re-review (GC-WR-01..03) is carried by developer selection and recorded below;
it maps to no register row.

---

## Trust Boundaries

| Plan | Boundary | Description |
|------|----------|-------------|
| 19-01 | Agent to human gate | The summary is the record a reviewer reads at `HUMAN_DEMO_0_RECONCILIATION_REVIEW`; an agent must not be able to write a ruling into it |
| 19-01 | Closed-phase artifacts to Phase 19 builder | Seven inputs from Phases 15-18 are read, never rebuilt |
| 19-01 | This repository to `../ems` | Read-only Git identity reads across a sibling repository |
| 19-01 | New `demo0_*` source to Phase 15 discovery | Source tokens can silently reclassify an AUTH-04 component |
| 19-02 | Planning record to tracking documents | ROADMAP.md and REQUIREMENTS.md carry mixed line endings that tools silently normalise |
| 19-02 | Agent to developer decision | A premise error in a relayed ruling tempts an agent to substitute a route |
| 19-02 | Evidence to counter value | A 0 resting on an inadequate check reads like a measurement |
| 19-03 | Matrix rows to summary lists | The nine-state vocabulary does not map one-to-one onto the spec's three list keys |
| 19-03 | Emitted value to its claimed source | A plausible zero with no traceable source reads like a measurement |
| 19-03 | This repository to `../ems` | A sibling working tree changes independently of this phase |
| 19-04 | Developer decision record to implementation | The route for two counters exists only in the developer's words |
| 19-04 | Git history to counter value | History facts read through a module-private helper, or not at all |
| 19-04 | Predicate to terminal state | An inert conjunct would let a failing condition read READY |
| 19-05 | Authored narrative to published report | Prose is where an ungoverned number or a ruling would be typed |
| 19-05 | Printed claim to committed source | A number can drift from its artifact while still looking cited |
| 19-05 | Citation string to file system | The resolver opens files named inside the report |
| 19-06 | Closed-phase artifacts to Phase 19 builders | A malformed, empty or contradictory input must stop the build, not shape it |
| 19-06 | Prior tests to this phase's claims | A test written for another builder can be cited as if it covered this one |
| 19-07 | Interpreter hash randomisation to output bytes | Set and dict iteration can leak into emitted order without failing any single run |
| 19-07 | Volatile allowlist to comparison | Every allowlisted field is a place a real difference could hide |
| 19-08 | Historical baseline to live suite | A deleted or gutted test leaves no failure behind |
| 19-08 | Measurement commands to protected worktree | Obtaining old tests must not touch the working tree or index |
| 19-09 | Agent to protected worktree | Removing a directory is irreversible and this worktree holds unrelated work |
| 19-09 | Agent to developer ruling | The removal decision and the review gate belong to the developer |
| 19-09 | Suite result to residual | A new failure can be rounded into "the usual failures" |
| 19-10 | Closed-phase artifacts to Phase 19 builder | A present-but-null or wrongly-typed field must stop the build, not collapse to an empty list |
| 19-10 | Audit record to implementation | A null declared legitimate in writing becomes code; one declared on a guess would silently accept a defect |
| 19-10 | Agent to protected worktree | Unrelated Wave 2D work shares this tree (T-1-11) |
| 19-11 | Citation string to file system | The resolver opens a file named inside the report or the narrative |
| 19-11 | Test fixture to protected worktree | A link fixture that is cleaned up recursively could reach through its link |
| 19-11 | Agent to protected worktree | Unrelated Wave 2D work shares this tree (T-1-11) |
| 19-12 | Gap-closure commits to evaluator semantics | A fix in a demo0 module must not move the evaluate closure or the evaluator code manifest |
| 19-12 | Generator to committed outputs | A stale or silently regenerated output reads like a fresh build |
| 19-12 | Test run to record | A gate leg can be transcribed green that its output does not show |
| 19-13 | Agent to protected worktree | Removing a directory is irreversible, and this worktree holds unrelated Wave 2D work |
| 19-13 | Agent to developer ruling | The removal decision and the review gate belong to the developer; relayed rulings are recorded, never authored |
| 19-13 | Suite result to residual | A new failure can be rounded into "the usual failures" |
| 19-13 | Original record to new run | Run 2 could overwrite, restate or quietly supersede § H's UNMET verdict |

---

## Threat Register

| Threat ID | Plan | Category | Component | Severity | Disposition | Mitigation (first named check; full cell in the plan) | Status |
|-----------|------|----------|-----------|----------|-------------|----------------------------------------------------------|--------|
| T-19-01 | 19-01 | Repudiation | `next_gate_record` structural positions | high | mitigate | `tests/test_demo0_summary_schema.py::test_a_ruling_key_is_rejected_in_the_next_gate_record` | closed |
| T-19-02 | 19-01 | Repudiation | Free-text strings anywhere in the summary | high | mitigate | `tests/test_demo0_terminal_gate_no_ruling.py::test_no_string_in_the_committed_summary_carries_ruling_vocabulary` | closed |
| T-19-03 | 19-01 | Spoofing | `RECOMMENDATION_PREPARED` read as a performed review | medium | mitigate | `tests/test_demo0_summary_schema.py::test_the_recommendation_label_cannot_claim_performance` | closed |
| T-19-04 | 19-01 | Tampering | Status that disagrees with its own counters | high | mitigate | `tests/test_demo0_terminal_gate_no_ruling.py::test_the_writer_refuses_a_status_that_disagrees_with_its_own_counters` | closed |
| T-19-05 | 19-01 | Tampering | Phase 15 component discovery perturbed by a new module | high | mitigate | `tests/test_demo0_summary.py::test_the_summary_module_does_not_perturb_phase_fifteen_component_discovery` | closed |
| T-19-06 | 19-01 | Repudiation | New modules outside the enforced-claim gate | medium | mitigate | `tests/test_portfolio_enforced_claim_gate.py::test_the_swept_module_surface_equals_the_declared_eight_modules` | closed |
| T-19-07 | 19-01 | Tampering | `../ems` written or a subprocess route added | high | mitigate | `tests/test_demo0_summary.py::test_the_phase_nineteen_modules_import_no_subprocess_directly` | closed |
| T-19-08 | 19-01 | Tampering | Hand-transcribed commit identity | medium | mitigate | `git grep -c 62a8955dc28d -- src/hayes_verify/demo0_summary.py src/hayes_verify/demo0_report.py` | closed |
| T-19-09 | 19-01 | Tampering | Protected worktree damaged by a task (T-1-11) | high | mitigate | `git status --porcelain --untracked-files=no` | closed |
| T-19-10 | 19-01 | Tampering | Wrong interpreter analyses the sibling worktree (T-1-28) | medium | accept | accept -- rationale in 19-01-PLAN.md register | closed (accepted risk, plan-time disposition) |
| T-19-11 | 19-02 | Tampering | ROADMAP.md / REQUIREMENTS.md line endings | high | mitigate | `count(old) == 1` | closed |
| T-19-12 | 19-02 | Repudiation | AUTH-01 ticked before verification | medium | mitigate | `UNTICKED 1` | closed |
| T-19-13 | 19-02 | Spoofing | Agent-authored mechanism decision | high | mitigate | `checkpoint:decision gate="blocking"` | closed |
| T-19-14 | 19-02 | Repudiation | Counter rung claimed on an inadequate or non-existent test | high | mitigate | `tests/...::test_...` | closed |
| T-19-15 | 19-02 | Tampering | Closed git readers modified to make a counter measurable | high | mitigate | `git log --oneline 1f1d46ed45..HEAD -- src/hayes_verify/demo0_git_reader.py src/hayes_verify/stream_git_object_provider.py tests/test_demo0_git_reader.py tests/test_stream_git_object_provider.py tests/test_stream_mutation_proof.py` | closed |
| T-19-16 | 19-02 | Information Disclosure | Stale verification digests after the locked REQUIREMENTS.md edit | low | accept | accept -- rationale in 19-02-PLAN.md register | closed (accepted risk, plan-time disposition) |
| T-19-17 | 19-03 | Tampering | A currently-empty state becoming occupied and landing nowhere | high | mitigate | `tests/test_demo0_summary.py::test_the_state_to_list_mapping_is_total_over_all_nine_states_and_both_eligibility_values` | closed |
| T-19-18 | 19-03 | Tampering | A control vanishing from, or duplicated across, the ledger | high | mitigate | `::test_the_partition_lists_are_disjoint_and_cover_all_controls` | closed |
| T-19-19 | 19-03 | Repudiation | Human Review collapsed into Machine Support | medium | mitigate | `::test_human_review_ids_come_from_the_section_twelve_field` | closed |
| T-19-20 | 19-03 | Repudiation | A summary value with no traceable source, or a literal default | high | mitigate | `::test_every_provenance_entry_resolves_to_the_emitted_value` | closed |
| T-19-21 | 19-03 | Spoofing | EMS drift inherited silently from Phase 15 | medium | mitigate | `::test_divergence_is_flagged_and_never_refused` | closed |
| T-19-22 | 19-03 | Tampering | Summary numbers not pinned to their input bytes | medium | mitigate | `::test_input_digests_match_the_committed_input_bytes` | closed |
| T-19-23 | 19-03 | Tampering | Citation pointer resolution escaping the input directory | low | accept | accept -- rationale in 19-03-PLAN.md register | closed (accepted risk, plan-time disposition) |
| T-19-24 | 19-04 | Repudiation | A counter at a rung its evidence does not support | high | mitigate | `tests/test_demo0_summary.py::test_every_rung_one_counter_names_a_defined_test` | closed |
| T-19-25 | 19-04 | Spoofing | A route substituted for the developer's decision | high | mitigate | `<precondition>` | closed |
| T-19-26 | 19-04 | Elevation of Privilege | A new subprocess or network route from Phase 19 modules | high | mitigate | `::test_the_phase_nineteen_modules_reach_subprocess_only_through_the_sanctioned_readers` | closed |
| T-19-27 | 19-04 | Tampering | Closed readers edited to make history readable | high | mitigate | `git log --oneline 1f1d46ed45..HEAD -- src/hayes_verify/demo0_git_reader.py src/hayes_verify/stream_git_object_provider.py tests/test_demo0_git_reader.py tests/test_stream_git_object_provider.py tests/test_stream_mutation_proof.py` | closed |
| T-19-28 | 19-04 | Tampering | An inert predicate conjunct or silently reordered precedence | high | mitigate | `tests/test_demo0_summary_mutation_kills.py::test_every_declared_mutant_is_killed_by_its_named_control` | closed |
| T-19-29 | 19-04 | Tampering | Eligibility count tuned into the terminal state | medium | mitigate | `::test_demo_eligible_count_never_gates_the_terminal_status` | closed |
| T-19-30 | 19-04 | Tampering | The private `_run_git` helper changing shape under a later Phase 7 refactor | low | accept | accept -- rationale in 19-04-PLAN.md register | closed (accepted risk, plan-time disposition) |
| T-19-31 | 19-05 | Tampering | A printed value drifting from its cited source | high | mitigate | `tests/test_demo0_report.py::test_every_report_claim_resolves_to_its_printed_value` | closed |
| T-19-32 | 19-05 | Tampering | A hand-typed number in authored prose | high | mitigate | `::test_no_digit_appears_outside_a_generated_region` | closed |
| T-19-33 | 19-05 | Repudiation | A committed report that is not what the generator produces | high | mitigate | `::test_the_committed_report_is_a_fresh_build_byte_for_byte` | closed |
| T-19-34 | 19-05 | Spoofing | A recommendation or near-miss ranking authored into section 13 | medium | mitigate | `::test_the_recommended_profile_section_names_no_control` | closed |
| T-19-35 | 19-05 | Information Disclosure | Citation resolution reading outside the artifact directory | low | mitigate | `::test_a_citation_outside_the_citable_directory_is_refused` | closed (re-audit 2026-09-15) -- CR-01 fixed by 19-11 (`66c3cb9be4`, `88e0c2c0b5`): backslash refused and resolved-path `.parents` confinement, enforced by the `[backslash-traversal]`, `[mixed-separator-traversal]`, `[mixed-separator-subdirectory-traversal]`, `[backslash-inside-citable-dir]` cases, `::test_a_citation_resolving_through_a_link_outside_the_citable_directory_is_refused`, M19-35 and M19-36. Severity `low` kept by developer selection "Keep low (Recommended)" (`19-CHECKPOINT-GAPCLOSURE-REVIEW.md` Question 3); the auditor's recommendation to reconsider it is recorded, not adopted. Residual: GC-WR-01 (case-variant junction) is carried as disclosed debt, see below |
| T-19-36 | 19-05 | Repudiation | An artifact present or absent without the report saying so | medium | mitigate | `::test_the_artifact_inventory_lists_every_generated_demo_file_exactly` | closed |
| T-19-37 | 19-05 | Repudiation | The gate read as performed from the report | high | mitigate | `::test_the_gate_section_shows_reached_not_performed_and_the_prepared_label` | closed |
| T-19-38 | 19-06 | Tampering | A defective input producing a written summary or report | high | mitigate | `tests/test_demo0_terminal_refusals.py::test_a_defective_summary_input_is_refused_and_writes_nothing` | closed (re-audit 2026-09-15) -- CR-02 fixed by 19-10 (`cafca14b45`, `21fed0fbd5`): `_is_empty_value` treats `None` as empty; now also enforced by `::test_a_required_field_that_is_null_is_refused_unless_null_is_permitted` (31 cases), `::test_a_non_list_manifest_files_value_is_refused_and_writes_nothing[files-null-file_count-zero]` and M19-32. Residual: GC-WR-03 (nested nulls in the schema-less manifest) is carried as disclosed debt, see below |
| T-19-39 | 19-06 | Tampering | An empty-but-parseable input passing as valid | high | mitigate | `tests/test_demo0_terminal_refusals.py::test_a_defective_summary_input_is_refused_and_writes_nothing` | closed (re-audit 2026-09-15) -- CR-02 fixed by 19-10: a non-list `files` is refused before any per-entry check; now also enforced by `::test_a_non_list_manifest_files_value_is_refused_and_writes_nothing` (5 cases), `::test_null_is_permitted_only_where_the_input_schema_accepts_null`, M19-33 and M19-34 |
| T-19-40 | 19-06 | Repudiation | An inert refusal branch | high | mitigate | `tests/test_demo0_summary_mutation_kills.py::test_every_declared_mutant_is_killed_by_its_named_control` | closed |
| T-19-41 | 19-06 | Repudiation | A section 14 arm claimed covered by a test of another builder | medium | mitigate | `tests/test_demo0_terminal_refusals.py::test_every_section_fourteen_arm_maps_to_collected_cases` | closed |
| T-19-42 | 19-06 | Tampering | A prior-phase test edited while being audited | medium | mitigate | `1f1d46ed45` | closed |
| T-19-43 | 19-07 | Tampering | Output order depending on hash seed | high | mitigate | `tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist` | closed |
| T-19-44 | 19-07 | Repudiation | A field quietly added to the volatile allowlist | high | mitigate | `::test_the_volatile_allowlist_is_exactly_the_declared_set` | closed |
| T-19-45 | 19-07 | Tampering | A later collection emitted unsorted | medium | mitigate | `::test_every_array_in_the_committed_summary_is_sorted_under_the_one_rule` | closed |
| T-19-46 | 19-07 | Tampering | A prior-phase artifact rewritten to satisfy the sweep | medium | mitigate | `git diff --quiet 1f1d46ed45 -- <the seven prior artifacts>` | closed |
| T-19-47 | 19-08 | Repudiation | A v2.1 test deleted or renamed during the milestone | high | mitigate | `tests/test_demo0_suite_baseline_survival.py::test_every_v2_1_test_node_still_exists_in_the_live_tree` | closed |
| T-19-48 | 19-08 | Repudiation | A non-additive tests/ change or a removed line omitted from the § D audit, or a deletion, rename or `UNJUSTIFIED` line not carried as a finding | high | mitigate | `git diff --name-status v2.1..HEAD -- tests/` | closed |
| T-19-49 | 19-08 | Tampering | Worktree or index touched while obtaining v2.1 tests | high | mitigate | `git archive` | closed |
| T-19-50 | 19-08 | Repudiation | Close-time semantic change left unmeasured, recorded other than as measured, or quietly fixed by a Phase 19 commit | high | mitigate | `--manifest-check` | closed |
| T-19-51 | 19-09 | Tampering | Removal of a directory the developer did not name | high | mitigate | `checkpoint:human-verify gate="blocking"` | closed |
| T-19-52 | 19-09 | Spoofing | An agent-authored removal ruling | high | mitigate | `NOT PERFORMED` | closed |
| T-19-53 | 19-09 | Repudiation | A new failure absorbed into the accepted residual, a `FAILED` line left out of the record, or a verdict missing or inconsistent with the run | high | mitigate | `RAN True` | closed |
| T-19-54 | 19-09 | Tampering | More than one full-suite run recorded in `19-CLOSE-MEASUREMENTS.md`, or a result picked from among several recorded runs | medium | mitigate | `RAN True` | closed |
| T-19-55 | 19-09 | Repudiation | The human review gate recorded as performed | high | mitigate | `REACHED_NOT_PERFORMED` | closed |
| T-19-56 | 19-09 | Information Disclosure | Full-suite output file swept by the credential test | low | mitigate | `RAN True` | closed |
| T-19-57 | 19-09 | Tampering | A second full-suite run that is taken but never recorded | medium | accept | accept -- rationale in 19-09-PLAN.md register | closed (accepted risk, plan-time disposition) |
| T-19-58 | 19-09 | Tampering | A `pregate-collect.txt` and matching § E markers hand-written without the collection being run | medium | accept | accept -- rationale in 19-09-PLAN.md register | closed (accepted risk, plan-time disposition) |
| T-19-59 | 19-08 | Repudiation | A close-time semantic change reverted in the working tree before § A is measured, leaving no commit | medium | accept | accept -- rationale in 19-08-PLAN.md register | closed (accepted risk, plan-time disposition) |
| T-19-60 | 19-08 | Repudiation | An assertion gutted behind a surviving node ID, with its removed lines classified as a widening | high | accept | accept -- rationale in 19-08-PLAN.md register | closed (accepted risk, plan-time disposition) |
| T-19-61 | 19-09 | Tampering | A `full-suite.txt` and matching § H markers written or edited by hand rather than produced by the run | medium | accept | accept -- rationale in 19-09-PLAN.md register | closed (accepted risk, plan-time disposition) |
| T-19-62 | 19-10 | Tampering | A present null at a declared required field, including CR-02's `files: null` with `file_count: 0`, producing a written summary. This closes the CR-02 remainder of T-19-38 and T-19-39 | high | mitigate | `tests/test_demo0_terminal_refusals.py::test_a_required_field_that_is_null_is_refused_unless_null_is_permitted` | closed |
| T-19-63 | 19-10 | Tampering | A non-list manifest `files` (a string or object whose length equals `file_count`, an integer, a boolean) passing the schema-less branch or raising an uncaught `TypeError` past the governed refusal | high | mitigate | `tests/test_demo0_terminal_refusals.py::test_a_non_list_manifest_files_value_is_refused_and_writes_nothing` | closed |
| T-19-64 | 19-10 | Denial of Service | A legitimately-null `/ems/latest_tag` (tagless EMS, D15-18) refused by the new null check, blocking every build | medium | mitigate | `tests/test_demo0_terminal_refusals.py::test_null_is_permitted_only_where_the_input_schema_accepts_null` | closed |
| T-19-65 | 19-10 | Repudiation | An existing grid case or assertion relaxed or removed while the null dimension is added | medium | mitigate | `git diff --no-color d626dcdc6b -- tests/test_demo0_terminal_refusals.py` | closed |
| T-19-66 | 19-10 | Repudiation | An inert new branch: the null check, the non-list `files` check, or the null-permitted exception | high | mitigate | `tests/test_demo0_summary_mutation_kills.py::test_every_declared_mutant_is_killed_by_its_named_control[M19-32]` | closed |
| T-19-67 | 19-10 | Repudiation | A case recorded as observed RED without a pre-fix run | medium | accept | accept -- rationale in 19-10-PLAN.md register | closed (accepted risk, plan-time disposition) |
| T-19-68 | 19-10 | Tampering | Protected worktree damaged by a task (T-1-11) | high | mitigate | `git status --porcelain --untracked-files=no` | closed |
| T-19-69 | 19-11 | Information Disclosure | A backslash or mixed-separator citation escaping `generated/demo/` (CR-01; the open finding on T-19-35, whose `low` severity is carried unchanged per G-6) | low | mitigate | `tests/test_demo0_report.py::test_a_citation_outside_the_citable_directory_is_refused[backslash-traversal]` | closed |
| T-19-70 | 19-11 | Information Disclosure | A directory junction or symlink under `generated/demo/` resolving outside it | low | mitigate | `tests/test_demo0_report.py::test_a_citation_resolving_through_a_link_outside_the_citable_directory_is_refused` | closed |
| T-19-71 | 19-11 | Tampering | The confinement fix changing the committed report or refusing a legitimate citation | medium | mitigate | `tests/test_demo0_report.py::test_the_committed_report_is_a_fresh_build_byte_for_byte` | closed |
| T-19-72 | 19-11 | Repudiation | An inert separator rule or confinement check | medium | mitigate | `tests/test_demo0_summary_mutation_kills.py::test_every_declared_mutant_is_killed_by_its_named_control[M19-35]` | closed |
| T-19-73 | 19-11 | Repudiation | An existing report test relaxed or removed | medium | mitigate | `git diff --no-color d626dcdc6b -- tests/test_demo0_report.py` | closed |
| T-19-74 | 19-11 | Tampering | The link fixture deleting or modifying files through its link during cleanup | medium | mitigate | `tests/test_demo0_report.py::test_a_citation_resolving_through_a_link_outside_the_citable_directory_is_refused` | closed |
| T-19-75 | 19-11 | Tampering | Protected worktree damaged by a task (T-1-11) | high | mitigate | `git status --porcelain --untracked-files=no` | closed |
| T-19-76 | 19-12 | Repudiation | Evaluator or control semantics changed by the gap closure and left unmeasured | high | mitigate | `./.venv/Scripts/python.exe -m hayes_verify.demo0_execution_path_reconciliation --manifest-check` | closed |
| T-19-77 | 19-12 | Tampering | Committed summary or report stale, or regenerated with an unrecorded difference | medium | mitigate | `EQUAL_OUTSIDE_THE_KNOWN_BUILD_TIME_SET True` | closed |
| T-19-78 | 19-12 | Repudiation | A DEMO-0 gate leg recorded green that its output does not show, or run against a HEAD without the fixes | high | mitigate | `TIED` | closed |
| T-19-79 | 19-12 | Tampering | A gate output file and matching § J markers written by hand rather than produced by pytest | medium | accept | accept -- rationale in 19-12-PLAN.md register | closed (accepted risk, plan-time disposition) |
| T-19-80 | 19-12 | Tampering | §§ A-H of `19-CLOSE-MEASUREMENTS.md` edited, including § H's `D19_36_VERDICT: UNMET` | high | mitigate | `git show deef01b49c:<record>` | closed |
| T-19-81 | 19-13 | Tampering | Removal of a directory the developer did not name | high | mitigate | `checkpoint:human-verify gate="blocking"` | closed |
| T-19-82 | 19-13 | Spoofing | An agent-authored removal ruling | high | mitigate | `NOT PERFORMED` | closed |
| T-19-83 | 19-13 | Repudiation | A new failure absorbed into the residual, a `FAILED` line left out, or a run-2 verdict inconsistent with its output | high | mitigate | `COUNTED` | closed |
| T-19-84 | 19-13 | Tampering | More than one run 2 recorded, a run 2 taken with `--basetemp`, or one taken with the precondition unmet | high | mitigate | `RAN True` | closed |
| T-19-85 | 19-13 | Tampering | § H's run record or its `D19_36_VERDICT: UNMET` edited, or run 2 written into §§ A-H | high | mitigate | `git show deef01b49c:<record>` | closed |
| T-19-86 | 19-13 | Repudiation | `HUMAN_DEMO_0_RECONCILIATION_REVIEW` recorded as performed | high | mitigate | `SUMMARY_GATE_STATE REACHED_NOT_PERFORMED` | closed |
| T-19-87 | 19-13 | Information Disclosure | The collection or run-2 output file, or run-2 test debris, landing on the credential sweep's surface (§ H's failure class) | medium | mitigate | `OUTSIDE_REPO True` | closed |
| T-19-88 | 19-13 | Tampering | A second run 2 taken but never recorded | medium | accept | accept -- rationale in 19-13-PLAN.md register | closed (accepted risk, plan-time disposition) |
| T-19-89 | 19-13 | Tampering | `pregate-collect-r2.txt`, `full-suite-r2.txt` and their matching markers written by hand rather than produced by pytest | medium | accept | accept -- rationale in 19-13-PLAN.md register | closed (accepted risk, plan-time disposition) |
| T-19-90 | 19-13 | Repudiation | Run 2 killed mid-way (memory pressure) and read as a result, or repeated | medium | mitigate | `PRECONDITION_MARKERS_OK` | closed |
| T-19-91 | 19-13 | Tampering | Protected worktree damaged beyond the ruled removals (T-1-11) | high | mitigate | `git status --porcelain --untracked-files=no` | closed |

*Status: open · closed · open — below high threshold (non-blocking)*
*Severity: critical > high > medium > low — only open threats at or above workflow.security_block_on count toward threats_open*
*Disposition: mitigate (implementation required) · accept (documented risk) · transfer (third-party)*

---

## Accepted Risks Log

These are the plans' own `accept` dispositions, authored at planning time with a rationale in each
register (the CLAUDE.md rule for a valid `accept` row). This audit re-read each rationale for substance;
it accepted nothing new.

| Risk ID | Threat Ref | Rationale | Accepted By | Date |
|---------|------------|-----------|-------------|------|
| AR-19-01 | T-19-10 | 19-01-PLAN.md register rationale (medium severity): Wrong interpreter analyses the sibling worktree (T-1-28) | plan-time disposition in 19-01-PLAN.md (not re-accepted by this audit) | 2026-09-13 |
| AR-19-02 | T-19-16 | 19-02-PLAN.md register rationale (low severity): Stale verification digests after the locked REQUIREMENTS.md edit | plan-time disposition in 19-02-PLAN.md (not re-accepted by this audit) | 2026-09-13 |
| AR-19-03 | T-19-23 | 19-03-PLAN.md register rationale (low severity): Citation pointer resolution escaping the input directory | plan-time disposition in 19-03-PLAN.md (not re-accepted by this audit) | 2026-09-13 |
| AR-19-04 | T-19-30 | 19-04-PLAN.md register rationale (low severity): The private `_run_git` helper changing shape under a later Phase 7 refactor | plan-time disposition in 19-04-PLAN.md (not re-accepted by this audit) | 2026-09-13 |
| AR-19-05 | T-19-57 | 19-09-PLAN.md register rationale (medium severity): A second full-suite run that is taken but never recorded | plan-time disposition in 19-09-PLAN.md (not re-accepted by this audit) | 2026-09-13 |
| AR-19-06 | T-19-58 | 19-09-PLAN.md register rationale (medium severity): A `pregate-collect.txt` and matching § E markers hand-written without the collection being run | plan-time disposition in 19-09-PLAN.md (not re-accepted by this audit) | 2026-09-13 |
| AR-19-07 | T-19-59 | 19-08-PLAN.md register rationale (medium severity): A close-time semantic change reverted in the working tree before § A is measured, leaving no commit | plan-time disposition in 19-08-PLAN.md (not re-accepted by this audit) | 2026-09-13 |
| AR-19-08 | T-19-60 | 19-08-PLAN.md register rationale (high severity): An assertion gutted behind a surviving node ID, with its removed lines classified as a widening | plan-time disposition in 19-08-PLAN.md; kept by developer selection "Keep accept", relayed via the orchestrator's AskUserQuestion | 2026-09-14 |
| AR-19-09 | T-19-61 | 19-09-PLAN.md register rationale (medium severity): A `full-suite.txt` and matching § H markers written or edited by hand rather than produced by the run | plan-time disposition in 19-09-PLAN.md (not re-accepted by this audit) | 2026-09-13 |
| AR-19-10 | T-19-67 | 19-10-PLAN.md register rationale (medium severity): A case recorded as observed RED without a pre-fix run | plan-time disposition in 19-10-PLAN.md (not re-accepted by this audit) | 2026-09-15 |
| AR-19-11 | T-19-79 | 19-12-PLAN.md register rationale (medium severity): A gate output file and matching § J markers written by hand rather than produced by pytest | plan-time disposition in 19-12-PLAN.md (not re-accepted by this audit) | 2026-09-15 |
| AR-19-12 | T-19-88 | 19-13-PLAN.md register rationale (medium severity): A second run 2 taken but never recorded | plan-time disposition in 19-13-PLAN.md (not re-accepted by this audit) | 2026-09-15 |
| AR-19-13 | T-19-89 | 19-13-PLAN.md register rationale (medium severity): `pregate-collect-r2.txt`, `full-suite-r2.txt` and their matching markers written by hand rather than produced by pytest | plan-time disposition in 19-13-PLAN.md (not re-accepted by this audit) | 2026-09-15 |

*Accepted risks do not resurface in future audit runs.*

---

## Code-Review Findings Without a Threat Row

`19-REVIEW.md` WR-01 (the `no_contact` entry hardcodes `measured_status: MATCH`), WR-02 (a missing schema
file raises an unhandled `FileNotFoundError` past the governed exit codes) and IN-01 (duplicated filename
constants) map to no register row. They are recorded here for the developer; this audit verified existing
rows and did not add new ones. The 2026-09-15 re-audit re-confirmed all three unaddressed (out of scope
for 19-10..19-13).

`19-REVIEW-GAPCLOSURE.md` (`aaeb39417c`, `GC-` prefix) adds findings that map to no register row:

- **GC-WR-01** -- the resolved-path confinement compares case-insensitively on Windows, so a junction under
  `generated/demo/` into a case-variant `generated/DEMO` in a case-sensitive directory escapes it. Reproduced
  by the orchestrator (`RESOLVED 'CASE-SIBLING'`). A residual against T-19-35 / T-19-70.
- **GC-WR-02** -- a symlink cycle makes `Path.resolve()` raise `RuntimeError`, which escapes
  `resolve_citation` as a traceback instead of exit 6. Fails closed (nothing written). Reproduced by the
  orchestrator.
- **GC-WR-03** -- nulls nested below the declared pointers of the schema-less `evaluator_code_manifest` are
  accepted; `size_bytes: null` returns a silent `MATCH` from `compare_manifest_to_tree`. A residual against
  T-19-38 / T-19-39, beside the out-of-scope `file_count: 11.0` and `file_count: true` findings.
- GC-IN-01..GC-IN-04 -- informational (NTFS alternate data stream via `:`, check-then-use path objects,
  M19-36's killer message, pre-existing unconstrained schema sub-objects).

Developer selections of 2026-09-15 (`19-CHECKPOINT-GAPCLOSURE-REVIEW.md`, the orchestrator's own
`AskUserQuestion`): GC-WR-01/02 "Carry as disclosed debt (Recommended)"; GC-WR-03 "Carry as disclosed debt
(Recommended)"; T-19-35 severity "Keep low (Recommended)". Carried debt is not an accepted risk and is not
entered in the Accepted Risks Log.

---

## Security Audit Trail

| Audit Date | Threats Total | Closed | Open | Run By |
|------------|---------------|--------|------|--------|
| 2026-09-14 | 61 | 58 | 3 (2 blocking: T-19-38, T-19-39; 1 non-blocking: T-19-35) | gsd-security-auditor (sonnet), full register read; orchestrator pre-audit resolved all 87 named-check references and reproduced CR-01 and CR-02 |
| 2026-09-15 | 91 | 91 | 0 | gsd-security-auditor (sonnet), gap-closure re-audit (`## SECURED`): 33 rows audited (T-19-35/38/39 re-audited, T-19-62..T-19-91 new; 46 + 37 targeted tests re-run live, all green; plans' record verifies re-run); closed rows whose tests live in the three changed test files spot-checked, no regression; orchestrator reproduced both fixes and GC-WR-01/02 |

---

## Sign-Off

- [x] All threats have a disposition (mitigate / accept / transfer)
- [x] Accepted risks documented in Accepted Risks Log
- [x] `threats_open: 0` confirmed -- re-audit 2026-09-15, 91 of 91 closed
- [x] `status: verified` set in frontmatter

**Approval:** pending -- developer. The blocking threats were closed by the authorized gap-closure fix, not by
acceptance; GC-WR-01..03 are carried as disclosed debt by developer selection. No agent approves this sign-off.
