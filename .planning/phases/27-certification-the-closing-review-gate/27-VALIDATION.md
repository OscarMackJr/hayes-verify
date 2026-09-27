---
phase: 27
slug: certification-the-closing-review-gate
status: audited
nyquist_compliant: true
wave_0_complete: true
created: 2026-09-25
audited: 2026-09-26
---

# Phase 27 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution. Written at planning time
> (2026-09-25); the § Validation Audit 2026-09-26 section below maps every requirement and ROADMAP
> success criterion to what actually covers it after all 20 plans (27-01..27-20), including the
> gap closure. The planning-time sections are kept as written, except the map and sign-off, which
> the audit fills in.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest (the project's existing suite) |
| **Config file** | `pyproject.toml` — byte-unchanged is itself a CERTIFY-03 clause; never edit |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock <file>` |
| **Full suite command** | `./.venv/Scripts/python.exe -m pytest -q -rf -p tests.aa4_suite_netblock` — backgrounded, output redirected to a file, never piped, never `--basetemp`, never concurrent with another pytest |
| **Estimated runtime** | quick: seconds to ~12 min per file; full suite: 1-8 h (Phase 26: 2 h 18 m and 7 h 44 m) |

---

## Sampling Rate

- **After every task commit:** targeted single-file run of every test file the task touched, plus
  `tests/test_lint_line_length_regression.py` and `tests/test_aa4_suite_credential_sweep.py` when the
  task adds a tracked file.
- **After every plan wave:** the gap-closure targets together (`tests/test_demo1a_demo0_byte_unchanged.py`,
  `tests/test_demo1a_reconciliation.py`, `tests/test_lint_line_length_regression.py`) plus the
  governance-pin tests. **Not** the full suite — it takes hours; it runs once, as the certifying
  measurement (CERTIFY-03), after the certification digests are taken.
- **Before the checkpoint:** the certifying full suite and the fresh replay (D27-15), each result read
  from its output file.
- **Max feedback latency:** targeted runs only between tasks; background any run > 1 min.

---

## Per-Task Verification Map

Planning-time baseline (27-RESEARCH.md § Validation Architecture), with the file and status columns
filled in by the 2026-09-26 audit. The detailed per-clause map is in § Validation Audit below.

| Requirement | Behavior | Test Type | Automated Command | File Exists | Status |
|-------------|----------|-----------|-------------------|-------------|--------|
| CERTIFY-01 | Certification record carries every digest; dropped entry or drifted digest fails a named test | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_certification.py tests/test_demo1a_certification_replay.py` | ✅ (27-04, 27-05, 27-12, 27-13, 27-14) | ✅ green |
| CERTIFY-02 | Packet + skeleton record exist; option labels pinned; every item NOT YET ASKED / NOT YET RULED until the orchestrator rules | unit + manual | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_certification_gate_record.py`; the rulings themselves are manual (performed, see § Manual-Only) | ✅ (27-07, 27-08, 27-11) | ✅ green + manual performed |
| CERTIFY-03 | Full suite no smaller / no less green than v3.0 (2481 passed; only the two D2 residuals = DI-26-01, DI-26-02); no test relaxed or deleted; DEMO-0 artifacts and `pyproject.toml` byte-unchanged | integration + unit | one-time certifying full suite (recorded); `tests/test_demo1a_certification_gate_record.py`; `tests/test_demo1a_phase27_governance.py`; `tests/test_demo1a_demo0_byte_unchanged.py` | ✅ | ⚠️ green, one ruled deviation (see audit) |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky / caveat*

---

## Wave 0 Requirements

- [x] DI-25-03's two failing node ids confirmed by the orchestrator 2026-09-25 (file alone, 2 failed / 6 passed in 3.68s):
      `test_no_tracked_python_file_carries_an_over_length_line`, `test_the_gate_surface_and_the_ruff_config_reach_agree`.
- [x] Re-confirm DI-25-01, DI-25-02, DI-26-04 single reproductions at the plan's starting HEAD if any commit lands after `551f39bfdc`.
      Done by 27-01 (DI-25-01/02, RED ledger) and 27-03 (DI-26-04); recorded in 27-RED-OBSERVATIONS.md.

Existing infrastructure otherwise covers all phase requirements.

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions | Performed |
|----------|-------------|------------|-------------------|-----------|
| Developer rulings on the certification item, the DEMO-1B items, Phase 23 items 5-7 and any unfixable-failure item | CERTIFY-02 (and CERTIFY-01 acceptance, D27-04) | CLAUDE.md § Human checkpoints: never satisfied by agent-authored text, never auto-approvable | Orchestrator asks each item via its own AskUserQuestion and writes each answer verbatim into the checkpoint record, committed alone | Yes — all 13 items ruled 2026-09-25, recorded at `e92a5c7ad6` in 27-CHECKPOINT-DEMO1B-GATE.md; no item carries into v4.1 as NOT YET RULED |
| CERT acceptance extends to the re-certified package (11fbac04aa) | CERTIFY-01 | Same | Orchestrator's own AskUserQuestion | Yes — R27-02 "Extends to re-certified", 27-CLOSE-RULINGS.md, committed alone at `dda9140d23` |
| Scoped assertion changes forced by re-certification | CERTIFY-03 ("no test relaxed") | A ruling on whether a change is a relaxation is a judgement no test settles (R27-01 forbade relaxation) | Orchestrator's own AskUserQuestion | Yes — R27-03 "Allow both, scoped"; R27-04 (A) "Restore the assertion (Recommended)", (B) "Allow the generalisation" (27-CLOSE-RULINGS.md) |

These rulings are cited, not re-ruled. The audit read their recorded text only.

---

## Validation Audit 2026-09-26

**Scope.** CERTIFY-01..03 (.planning/REQUIREMENTS.md) and ROADMAP Phase 27 success criteria 1-3,
against 27-01..27-20 PLAN/SUMMARY, `docs/demo1a/DEMO_1A_CERTIFICATION.json`,
`docs/demo1a/DEMO_1A_CERTIFYING_MEASUREMENT.json`, 27-CHECKPOINT-DEMO1B-GATE.md and
27-CLOSE-RULINGS.md. ROADMAP criteria 1, 2 and 3 restate CERTIFY-01, -02 and -03 respectively
(criterion 2 adds "never auto-approved regardless of `workflow.auto_advance`"), so each criterion is
mapped with its requirement.

**Audit run.** One targeted background process, bound interpreter, no `--basetemp`, nothing else
running:
`./.venv/Scripts/python.exe -m pytest -q -rf -p tests.aa4_suite_netblock tests/test_demo1a_certification.py tests/test_demo1a_certification_gate_record.py tests/test_demo1a_phase27_governance.py tests/test_demo1a_certification_replay.py tests/test_demo1a_demo0_byte_unchanged.py tests/test_demo1a_reconciliation.py`
→ `296 passed in 300.15s (0:05:00)`, `EXIT=0` (read from its output file, not piped).

### CERTIFY-01 / criterion 1 — the certification package — COVERED (+ manual acceptance, performed)

| Clause | Covered by | Status |
|--------|------------|--------|
| Record exists and certifies the build, not a target's compliance | `test_the_certification_opens_by_certifying_the_build_not_any_targets_compliance`, `test_the_certification_carries_no_aggregate_score` | COVERED |
| Contracts, approved profile, fixture scenarios, golden packages, replay proof, debt sources — six digest groups | `test_every_digest_group_carries_exactly_its_declared_paths`, `test_every_digest_matches_the_committed_blob_at_head`; negative control `test_the_digest_check_fires_on_a_drifted_or_dropped_entry` | COVERED |
| Replay proof (fresh replay of the three Phase 26 goldens) | `tests/test_demo1a_certification_replay.py` (11 tests: scenario set pinned, each golden reproduces, non-reproduction reported, `main()` fails closed on shadowed `hayes_verify` / empty set / unsealed scenario / outside origin — R27-01); `test_the_replay_proof_names_the_fresh_command_and_the_three_goldens`; recorded output checked by `test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest` + `..._fires_on_a_shadowed_or_non_reproducing_output` | COVERED |
| Carried debt | `test_every_close_run_failure_has_exactly_one_disposition`, `test_every_deferred_item_appears_once_in_the_debt_register`, `test_every_debt_register_entry_is_covered_by_a_rule_and_the_closed_vocabulary`, `test_the_ledger_carries_exactly_one_disposition_per_failure`, `test_every_resolution_names_developer_commits_outside_the_phase_27_file_set` | COVERED |
| Known limitations | `test_the_known_limitations_include_the_required_three_and_every_citation_resolves` | COVERED |
| Generated view not hand-edited | `test_the_markdown_view_is_generated_from_the_record` + two firing controls | COVERED |
| Re-certification supersedes f8d913d32d by record | `test_the_certification_supersedes_the_accepted_package_by_record` | COVERED |
| Package accepted as the build record | CERT "Accept as build record" (e92a5c7ad6) + R27-02 "Extends to re-certified" (dda9140d23) | MANUAL-ONLY, performed |

### CERTIFY-02 / criterion 2 — the review-gate packet and the gate — COVERED (+ MANUAL-ONLY rulings, performed)

| Clause | Covered by | Status |
|--------|------------|--------|
| Packet names every decision: TARGET, SHA, OWNER, PROFILE, CLASSES, AUTHZ, SCOPE (CLAUDE.md amendment), plus CERT, P23-5/6A/6B/7 and one UNFIXED-* per unfixed failure | `FIXED_ITEM_IDS` pin; `test_the_record_names_every_item_exactly_once_in_order`, `test_the_record_carries_one_item_per_unfixed_failure_in_the_certification`, `test_the_packet_presents_every_item_with_its_header_question_and_options_verbatim`, `test_the_committed_packet_passes_the_fidelity_helper`, `test_the_packet_fidelity_check_fires_on_a_dropped_or_altered_row` | COVERED |
| Agents prepare, do not rule | `test_the_packet_opens_prepared_by_an_agent_ruling_on_nothing`, `test_no_option_label_carries_a_recommendation`, `test_the_questions_section_carries_no_recommendation_and_no_percent_sign`, `test_the_drafts_are_labelled_agent_drafts_and_bind_placeholders`, `test_the_packet_names_no_candidate_target` | COVERED |
| Gate recorded as reached and not performed until the developer rules | `test_every_ruling_section_is_unruled_or_carries_verbatim_provenance` + `test_the_record_shape_check_fires_on_a_malformed_ruling`; `test_the_derivation_never_reads_an_unruled_item_as_anything_but_not_yet_ruled`; `test_the_phase_twenty_one_parser_reads_exactly_the_unruled_items_as_not_yet_ruled` | COVERED (shape) |
| Recorded rulings are never un-recorded or altered; selections were offered | `test_no_recorded_ruling_has_been_unrecorded_or_altered_since_the_ruling_commit` + firing control; `test_every_asked_item_records_exactly_its_offered_options_and_an_offered_selection`; `test_the_derivation_table_equals_derive_dispositions_over_the_record`; `test_the_packet_and_its_source_measurement_are_unchanged_since_the_ruling` | COVERED |
| Never auto-approved regardless of `workflow.auto_advance`; rulings are the developer's own | No test can prove a recorded answer came from a human; the shape tests prove only that every ruled body carries verbatim provenance. Human verification: all 13 items asked by the orchestrator's own AskUserQuestion 2026-09-25 and recorded at e92a5c7ad6, each with a provenance line "not relayed through any subagent" | MANUAL-ONLY, performed |

### CERTIFY-03 / criterion 3 — the certifying measurement and written record — COVERED, with one ruled deviation (WARNING)

| Clause | Covered by | Status |
|--------|------------|--------|
| Full suite no smaller than v3.0 (≥ 2481 passed) | Recorded one-time run: `3 failed, 4041 passed, 1 skipped in 4266.66s (1:11:06)` at run_head 7d4bd9dbba (`DEMO_1A_CERTIFYING_MEASUREMENT.json`, `passed_not_smaller: true`); consistency checked by `test_the_measurement_computes_the_v3_0_bar_from_its_own_counts`, `test_the_measurement_check_fires_on_a_planted_inconsistency`, `test_the_measurement_check_fires_on_a_self_supplied_residual_set` | COVERED |
| Run provenance: the run and replay ran on the re-certified tree, prediction pre-registered | `test_the_certifying_run_and_the_replay_ran_on_the_recertified_tree` + firing control; strict ledger / prediction / outcome / timeout-admission / head_at_task1 checks (27-18..27-20) each with a firing control | COVERED |
| No less green: only the two D2 residuals (DI-26-01, DI-26-02) | Every failure attributed: `test_every_certifying_run_failure_is_attributed`, `test_every_failure_label_is_the_certifications_failure_id_for_its_node`, `test_the_measurement_check_fires_on_an_omitted_certifying_failure`. **Deviation:** the recorded run has a third failure, `test_the_measurement_names_the_certifying_commit_and_an_unchanged_certification`, classified `MEASUREMENT-RECORD-PENDING`; the record states `failures_only_the_two_d2_residuals: false`. The class was admitted, scoped to that one test and window, by developer ruling R27-03 (1) "Allow both, scoped", and the run line with all three failures was put to the developer in R27-02 before "Extends to re-certified". The literal clause is therefore met only under that ruling; this audit does not re-rule it | COVERED — WARNING (ruled deviation) |
| No existing test relaxed | `test_the_measurement_lists_every_modified_test_file_since_the_phase_start` (four pre-existing test files, each with a statement); the relaxation judgement for the scoped changes is R27-03 / R27-04 (manual, performed); R27-04 (A) restored the narrowed assertion (cbe8695fe2) | COVERED + MANUAL-ONLY |
| No existing test deleted | `test_no_test_function_present_at_the_phase_start_is_missing_at_head` + `test_the_missing_test_check_fires_on_a_planted_deletion` | COVERED |
| No DEMO-0 artifact changed | `test_no_demo0_artifact_has_changed_since_v3_0`, `test_every_tracked_demo0_artifact_hashes_to_its_v3_0_blob_under_the_pinned_clean_filter`, `test_the_pinned_clean_filter_is_load_bearing_for_the_demo0_tree`, `test_no_untracked_file_exists_under_the_demo0_directories`, `test_the_pinned_demo0_check_holds_under_a_fresh_index_and_is_load_bearing`; `tests/test_demo1a_demo0_byte_unchanged.py` | COVERED |
| `pyproject.toml` byte-unchanged | `test_pyproject_toml_is_byte_identical_to_its_v3_0_blob` (and `test_gitattributes_has_not_changed_since_the_phase_start`) | COVERED |

**Caveat (WARNING, not a gap).** The full suite is a one-time recorded measurement, not re-run by
this audit (it takes hours; the orchestrator's brief forbids it). What the automated tests re-check
on every run is the record's internal consistency, its provenance against the re-certified tree,
and that no digested path has changed since the certifying commit. Plans 27-18..27-20 changed only
the undigested `tests/test_demo1a_certification_gate_record.py` (and 27-18 the governance file)
after the run; those additions are covered by the targeted audit run above, not by the recorded
full-suite figure.

### Verdict

| Requirement | Verdict |
|-------------|---------|
| CERTIFY-01 | COVERED (automated) + acceptance MANUAL-ONLY, performed (CERT, R27-02) |
| CERTIFY-02 | COVERED (automated) + rulings / never-auto-approved MANUAL-ONLY, performed (e92a5c7ad6) |
| CERTIFY-03 | COVERED with one WARNING: the "only the two D2 residuals" clause holds only under R27-03 (1) |

No MISSING gap was found; no test was added by this audit. `nyquist_compliant: true`: every clause
has an automated check with a firing negative control, or a performed and recorded human
verification whose manual status is justified above.

---

## Validation Sign-Off

- [x] All tasks have `<automated>` verify or Wave 0 dependencies
- [x] Sampling continuity: no 3 consecutive tasks without automated verify
- [x] Wave 0 covers all MISSING references
- [x] No watch-mode flags
- [x] Targeted-run feedback backgrounded when > 1 min
- [x] `nyquist_compliant: true` set in frontmatter

**Approval:** audited 2026-09-26 (validation audit, agent-authored; not a ruling on any checkpoint item)
