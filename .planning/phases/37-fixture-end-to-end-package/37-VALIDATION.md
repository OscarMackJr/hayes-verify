---
phase: 37
slug: fixture-end-to-end-package
status: validated
nyquist_compliant: true
wave_0_complete: true
created: 2026-10-09
audited: 2026-10-11
---

# Phase 37 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution. Source: `37-RESEARCH.md`
> § Validation Architecture. Test names there are proposals; the plans fix them.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest, always through `./.venv/Scripts/python.exe -m pytest` (never bare `python` or `pytest`) |
| **Config file** | `pyproject.toml` (byte-pinned, no edits); no `conftest.py`; never pass `--basetemp` |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo3_fixture_run_<module>.py` |
| **Full suite command** | the three serial shards of `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md`; never the unsharded run |
| **Estimated runtime** | quick: about a minute per module (child-process replay tests longer); each shard over 3600 s |

---

## Sampling Rate

- **After every task commit:** the new module's own test file, plus lint of only the files that task
  edited, plus `tests/test_lint_line_length_regression.py`.
- **After every plan wave:** the new `tests/test_demo3_fixture_run_*.py` set plus the pin modules:
  `test_demo3_seam_isolation.py`, `test_demo2_layer_confinement.py`, `test_demo3_w1_reach.py`,
  `test_demo3_layer_hygiene.py`, `test_demo3_module_surface.py`, `test_demo2_fixture_sweep.py`,
  `test_demo1a_profile_boundaries.py`, `test_suite_shard_partition.py`.
- **After the first src module lands, and again at close:** every `tests/test_demo0_*.py`, in the
  background (about 55 min).
- **Before `/gsd-verify-work`:** the three shards, compared against the known-failure baseline.
- **Run discipline:** one pytest process at a time; any run over a minute goes to the background via
  `run_in_background`; pass or fail is read from pytest's own summary line, never from a piped exit code.

---

## Per-Task Verification Map

Task ids are `plan-task`. Every Phase 37 plan carries requirement EVAL-04; the Requirement column
names the decision or success criterion the row checks. File abbreviations, all
`tests/test_demo3_fixture_run_<name>.py`: `C` corpus, `SC` schemas, `E` entry, `S` seal,
`EE` end_to_end, `L` launcher, `G` goldens, `R` replay, `CM` comparison, `H` file_hygiene. The
number after the colon is the line of the `def` at the audited tree.

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---------|------|------|-------------|------------|-----------------|-----------|-------------------|-------------|--------|
| 37-01-1 | 01 | 1 | D37-07 / R37-P2 | T-37-01 | CR36-W1..W4 confirmed closed by 36-19; nothing edited | unit | the four 36-19 tests, e.g. `test_notes_beside_an_offered_selection_are_refused` (`tests/test_demo3_criteria_ruling_record.py:232`, `:448`; `tests/test_demo3_expected_counts_post_criteria.py:272`; `tests/test_demo3_layer_hygiene.py:136`) | ✅ | ✅ green |
| 37-05-2 | 05 | 5 | EVAL-04 SC1 | T-37-46 | all 21 controls run end to end into a package valid under the new schema | integration | `test_the_entry_runs_all_21_controls_into_a_valid_package` (EE:153) | ✅ | ✅ green |
| 37-03-2 | 03 | 3 | EVAL-04 SC1 | T-37-20 | demo1a and demo1b package schemas byte-unchanged | unit | `test_the_two_certified_package_schemas_are_byte_unchanged` (SC:324) | ✅ | ✅ green |
| 37-03-2 | 03 | 3 | D37-03 | T-36-48, T-36-89, T-37-16 | package schema refuses `TEST_ONLY_SEAM`; seam schema refuses `EMS_AUTHORITY`; negative control each way | unit | `test_package_schema_refuses_test_only_seam` (SC:179), `test_test_only_schema_refuses_ems_authority` (SC:191), `test_each_schema_refuses_the_other_record_kind_and_statement` (SC:203), `test_the_reference_constraint_is_load_bearing` (SC:334) | ✅ | ✅ green |
| 37-04-1, 37-04-2, 37-06-1 | 04, 06 | 4, 6 | D37-02 / R37-P1 | T-37-24, T-37-25, T-37-49, T-37-50 | entry refuses mixed or absent stamps; entry and launcher closures clear D35-15 and EVAL-03 | unit | `test_entry_document_kind_follows_the_stamps` (E:572), `test_the_entry_closure_is_network_and_seam_free` (E:180), `test_the_entry_imports_only_its_pre_registered_tops` (E:173), `test_the_launcher_closure_reaches_no_seam_top` (L:279), `test_the_launcher_adds_no_network_capable_reach_beyond_the_resolver` (L:297) | ✅ | ✅ green |
| 37-07-2 | 07 | 7 | EVAL-04 SC2, D37-10 | T-37-59, T-37-60, T-37-61 | fresh-process second run reproduces package and seam artifact bytes | integration | `test_a_second_process_run_reproduces_the_package_byte_for_byte` (R:215), `test_the_test_only_artifact_replays_byte_for_byte` (R:223), `test_the_replay_holds_under_different_hash_seeds` (R:245), `test_the_child_interpreter_is_the_venv_interpreter` (R:252) | ✅ | ✅ green |
| 37-05-1 | 05 | 5 | D37-09 | T-37-40 | no clock or run-root field; different directories give identical bytes | unit | `test_package_carries_no_clock_or_run_root_field` (S:809), `test_the_sealed_bytes_are_canonical` (S:834) | ✅ | ✅ green |
| 37-07-1 | 07 | 7 | D37-11 | T-37-58 | committed goldens equal a fresh run | integration | `test_committed_goldens_equal_a_fresh_run` (G:222), leg `test_the_golden_comparison_is_load_bearing` (G:253) | ✅ | ✅ green |
| 37-05-1, 37-06-1, 37-10-1 | 05, 06, 10 | 5, 6, 10 | D37-12 | T-37-35, T-37-36, T-37-48, T-37-92, T-37-94 | command refuses `evidence/`, `generated/`, links and outside-root output; launcher takes no applicability argument | unit | `test_out_dir_confinement_refusals` (S:378), `test_each_output_check_is_load_bearing` (S:436), `test_a_share_spelling_of_a_protected_tree_is_refused` (S:1062), `test_the_launcher_accepts_no_applicability_argument` (L:370), leg `test_the_argument_surface_refusal_is_load_bearing` (L:578), `test_the_launcher_refuses_a_protected_tree_under_its_own_root` (L:685) | ✅ | ✅ green |
| 37-04-2 | 04 | 4 | D37-06 | T-36-115 | slot-naming refusal with a named code, disarm and restore leg | unit | `test_source_naming_exactly_one_slot_is_enforced` (E:514), leg `test_the_slot_naming_check_is_load_bearing` (E:544) | ✅ | ✅ green |
| 37-05-2, 37-07-1 | 05, 07 | 5, 7 | D37-08 | T-37-44, T-37-64 | every binding digest recomputed from committed files; fixture statement const | unit | `test_the_written_bindings_equal_recomputed_digests` (EE:292), `test_every_binding_digest_is_recomputed_from_the_committed_files` (G:307), statement const via `test_each_schema_refuses_the_other_record_kind_and_statement` (SC:203) | ✅ | ✅ green |
| 37-05-2, 37-07-1 | 05, 07 | 5, 7 | D37-05 / R37-P3 | T-37-42, T-37-65, T-37-66 | 21 empty citation lists under real authority; no bundle or raw observation in the package | unit | `test_the_21_citation_lists_are_empty_under_real_authority` (G:291), `test_the_package_holds_results_and_references_only` (G:323), `test_the_written_documents_hold_no_content_bundle_or_observation` (EE:270) | ✅ | ✅ green |
| 37-05-2, 37-08-2 | 05, 08 | 5, 8 | D37-04 | T-37-45, T-37-78 | mismatch fixture reaches `FAIL` end to end and stays out of the counts | integration | `test_the_mismatch_fixture_reaches_fail_end_to_end` (EE:329), `test_the_mismatch_run_is_reported_and_not_counted` (CM:554) | ✅ | ✅ green |
| 37-08-2 | 08 | 8 | EVAL-04 SC3, D37-13 | T-37-71, T-37-72 | matrix derived from the sealed documents only; a planted difference reads `DIFFER` | unit | `test_matrix_is_derived_from_the_sealed_documents` (CM:169), `test_a_planted_difference_is_reported` (CM:232), leg `test_the_marking_function_is_load_bearing` (CM:521) | ✅ | ✅ green |
| 37-08-2 | 08 | 8 | D37-14 | T-37-71, T-37-74 | observed figures against both pre-registrations; Phase 34 difference reported without stopping | integration | `test_observed_matrix_against_both_pre_registrations` (CM:333), `test_a_post_criteria_difference_halts_before_any_write` (CM:604), `test_both_pre_registrations_are_byte_unchanged` (CM:542) | ✅ | ✅ green |
| 37-08-2 | 08 | 8 | D37-15 | T-37-75, T-37-76 | comparison record: closed schema, rebuild equality, `.md` view check, score and compliance wording sweep | unit | `test_the_comparison_record_equals_a_fresh_build` (CM:370), `test_the_comparison_schema_is_closed_and_equals_its_builder` (CM:383), `test_the_comparison_view_is_the_rendered_record` (CM:432), `test_the_record_carries_no_score_or_compliance_wording` (CM:486), leg `test_the_wording_sweep_is_load_bearing` (CM:506) | ✅ | ✅ green |
| 37-08-2 | 08 | 8 | D37-16 / R37-P4 | T-37-77 | limitation list pinned, four codes at least | unit | `test_limitation_codes_are_pinned` (CM:451) | ✅ | ✅ green |
| 37-02-2, 37-09-1 | 02, 09 | 2, 9 | Hygiene | T-37-08, T-37-09, T-37-84, T-37-85, T-37-86 | new files and the new fixture root pass the hygiene and fixture sweeps | unit | `test_the_new_fixture_root_passes_the_fixture_sweep` (C:217), `test_no_synthetic_or_hayes_ems_value_in_the_new_fixtures` (C:254), `test_the_phase_37_file_list_is_complete` (H:199), `test_no_phase_37_file_carries_a_banned_token_or_value` (H:220), `test_every_phase_37_file_is_lf_only_and_within_width` (H:243), `test_each_file_check_is_load_bearing` (H:268) | ✅ | ✅ green |
| 37-03-2, 37-08-2 | 03, 08 | 3, 8 | Cap gate (D34-03) | T-37-19 | every new string field cites `FIELD_LENGTH_MEASUREMENT.json` | unit | `test_the_schema_caps_cite_the_measurement` (SC:308, widened-pattern control SC:314-316); comparison schema `cap_problems == []` with a widened control inside `test_the_comparison_schema_is_closed_and_equals_its_builder` (CM:395-399) | ✅ | ✅ green |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

**What "green" rests on.** The tests were not re-run by this audit. Green is read from
`37-SUITE-RUN.md`: shard 1 at `abbba1edb9`, which holds all ten `tests/test_demo3_fixture_run_*.py`
files, ended `5 failed, 2133 passed`, the five being known failures by id, with the record's
statement "No Phase 37 test failed". On 2026-10-11
`git diff --quiet abbba1edb9 HEAD -- src tests schemas docs/demo3 pyproject.toml` exits 0, so the
code that run read is the code at HEAD.

---

## Wave 0 Requirements

- [x] New `tests/test_demo3_fixture_run_*.py` modules and the tests-side builders they use (ten
      modules on disk)
- [x] The clean and mismatch fixture directories (outside `tests/fixtures/`) and their sweep
      (`tests/demo3_run_fixtures/clean`, `.../mismatch`; C:217)
- [x] The two src modules, each with its R37-P1 pre-registration bump in the same commit
      (`src/hayes_verify/demo3_fixture_run.py`, `src/hayes_verify/fixture_package_launcher.py`)
- [ ] Rows and `collected` bumps in `tests/suite_shards.json` — partly met: all ten files have rows;
      the per-shard `collected` values were not bumped by any plan (`37-SUITE-RUN.md` § Notes). The
      partition test checks a floor, so nothing is red; the stale figures sit with the open
      re-sharding decision, which is the developer's.
- [x] Ground truth measured by the orchestrator before the executor is dispatched
      (`37-ORCHESTRATOR-PREREGISTRATION.md`)

No framework install is needed.

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| A difference from the post-criteria pre-registration | D37-14 | The developer decides whether to record it as found or investigate a defect; no test can rule | Execution halts; the orchestrator reports observed and expected values and asks. Did not arise in this phase: the 37-08 halt check recorded "No halt" (`37-RED-OBSERVATIONS.md:1395-1423`); the halt itself is tested at CM:604 |

All other phase behaviors have automated verification.

---

## Validation Sign-Off

- [x] All tasks have `<automated>` verify or Wave 0 dependencies (21 tasks, 21 `<automated>` blocks)
- [x] Sampling continuity: no 3 consecutive tasks without automated verify
- [x] Wave 0 covers all MISSING references
- [x] No watch-mode flags
- [x] Feedback latency within the per-task sampling above
- [x] `nyquist_compliant: true` set in frontmatter

**Approval:** audited 2026-10-11 by the orchestrator (agent). No developer ruling was asked for or
given at this step.

---

## Validation Audit 2026-10-11

| Metric | Count |
|--------|-------|
| Gaps found | 0 |
| Resolved | 0 |
| Escalated | 0 |

State A audit of the 2026-10-09 draft. All 19 rows were cross-referenced to named tests on disk
(COVERED 19, PARTIAL 0, MISSING 0), so no auditor was spawned and no test file was generated.
Limits of this audit: existence and green status only, from the committed suite-run record; whether
each test would fail on a broken implementation rests on the phase's own RED ledger and on
`37-SECURITY.md`, whose findings on T-37-90 and T-37-93 (a named test that does not enforce its
claim; a clause with no observed RED) are not repeated or resolved here.
