---
phase: 77
slug: markdown-report-citations-limitations-redaction-determinism
status: planned
nyquist_compliant: true
wave_0_complete: false
created: 2026-12-08
---

# Phase 77 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution.
> Source: `77-RESEARCH.md` § Validation Architecture. The planner binds each row to a task.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest 8.4.2 with the `tests.aa4_suite_netblock` plugin |
| **Config file** | `pyproject.toml` `[tool.pytest.ini_options]`; shards in `tests/suite_shards.json` |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo5_citations.py tests/test_demo5_report.py tests/test_demo5_report_hygiene.py tests/test_demo5_purity.py` |
| **Full suite command** | 6 shards, ~50-60 min each, run in the background only; never inside a plan |
| **Estimated runtime** | quick run ~60-180 s; per-plan verify set ~900 s (Phase 76 measured 883 s) |

---

## Sampling Rate

- **After every task commit:** the quick run.
- **After every plan:** the per-plan verify set listed in `77-RESEARCH.md` § Sampling Rate, as one background
  process, after checking that no venv python is running.
- **Before verification:** the demo0 subset before/after (tolerating only the two timeout ids and the three baseline
  ids), then the full sharded suite in the background.
- **Max feedback latency:** 900 seconds.

---

## Per-Task Verification Map

| Task | Requirement / SC | Behavior | Test | Planted control | File Exists | Status |
|---|---|---|---|---|---|---|
| 77-01 T2 | D5TRACE-01 | citation confinement | `tests/test_demo5_citations.py::test_a_citation_outside_the_run_records_is_refused` | `..`, drive, `/`, backslash, unknown file, other run id, empty path half; `test_the_closed_set_rule_is_load_bearing` | ❌ W0 | ⬜ pending |
| 77-01 T2 | D77-04 | claim form equals demo0_report's | `tests/test_demo5_citations.py::test_the_claim_form_is_demo0_reports` | src pattern with its first character replaced differs (in memory) | ❌ W0 | ⬜ pending |
| 77-02 T2 | D5RPT-01 / SC1 | every section in every fixture render | `tests/test_demo5_report.py::test_every_fixture_render_has_every_section` | one heading removed is reported | ❌ W0 | ⬜ pending |
| 77-02 T2 | D77-10/12 | category order from the table, 7 sections | `tests/test_demo5_report.py::test_the_category_sections_follow_the_table_order` | swapped-table copy (in memory) | ❌ W0 | ⬜ pending |
| 77-02 T2 | D77-11 | empty section line; every count shown, 0 included | `tests/test_demo5_report.py::test_an_empty_category_says_so`, `::test_the_summary_counts_are_the_pre_registered_ones` | blocked section always empty; first empty line removed is reported | ❌ W0 | ⬜ pending |
| 77-02 T2 | D77-12 | "No category" control has its own section | `tests/test_demo5_report.py::test_a_no_category_control_has_its_own_section` | Plant B in memory | ❌ W0 | ⬜ pending |
| 77-02 T2 | D5TRACE-01 / SC2 | every claim re-resolves | `tests/test_demo5_report.py::test_every_printed_value_re_resolves` | `::test_a_planted_drift_is_caught` (count, outcome, digest, store byte) | ❌ W0 | ⬜ pending |
| 77-02 T2 | D5TRACE-01 | no bare number outside a claim | `tests/test_demo5_report.py::test_no_number_stands_outside_a_claim` | inserted bare number | ❌ W0 | ⬜ pending |
| 77-02 T2 | Pitfall 1 | pointers index the package by id | `tests/test_demo5_report.py::test_the_pointers_follow_the_package_order_not_the_manifest_order` | Plant C (reversed package) | ❌ W0 | ⬜ pending |
| 77-02 T2 | D77-14 | run header before the summary, every state | `tests/test_demo5_report.py::test_the_run_header_precedes_the_summary_in_every_state` | SEALED/FAILED/BLOCKED fixtures; `## Run` moved after the summary is reported | ❌ W0 | ⬜ pending |
| 77-02 T2 | R77-P1 | support and applicability dimensions from read-model fields, cited | `tests/test_demo5_report.py::test_the_support_and_applicability_dimensions_are_cited` | field claim removed is reported | ❌ W0 | ⬜ pending |
| 77-02 T2 | D5LIM-01 / SC3 | four ruled statements + "From the run record" | `tests/test_demo5_report.py::test_the_limitations_carry_the_four_ruled_statements`, `::test_the_limitation_sentences_are_the_ruled_ones` | each removed in turn; one word changed | ❌ W0 | ⬜ pending |
| 77-02 T2 | claim safety | record text cannot forge a claim; no root echoed | `tests/test_demo5_report.py::test_a_value_that_could_forge_a_claim_is_refused`, `::test_no_refusal_or_mismatch_line_carries_the_store_root`, `::test_a_derivation_outside_the_registry_is_refused`, `::test_an_unfilled_display_placeholder_is_refused` | `::test_the_value_safety_rule_is_load_bearing` | ❌ W0 | ⬜ pending |
| 77-03 T1 | D5TRACE-02 | each cited record has its own ruled origin | `tests/test_demo5_labels.py::test_each_cited_record_has_its_own_origin`, `::test_the_record_origins_agree_with_the_control_origins` | EV-0019 label flipped | ✅ edit | ⬜ pending |
| 77-03 T2 | D5TRACE-02 / SC2 | id, digest, origin, source class per record | `tests/test_demo5_report_trace.py::test_every_cited_evidence_record_shows_id_digest_origin_and_source_class`, `::test_the_record_origins_printed_are_the_pre_registered_ones`, `::test_a_not_evaluated_control_cites_no_evidence` | one source-class claim removed | ❌ W0 | ⬜ pending |
| 77-03 T2 | D77-03 | re-verification states shown | `tests/test_demo5_report_trace.py::test_each_fetched_record_states_its_reverification` | with and without the retained set | ❌ W0 | ⬜ pending |
| 77-03 T2 | D77-03 | mismatch refuses | `tests/test_demo5_report_trace.py::test_a_retained_digest_mismatch_refuses_the_render` | Plant A; `::test_the_retained_reverification_is_load_bearing` | ❌ W0 | ⬜ pending |
| 77-03 T2 | D5TRACE-01 | evidence-row claims re-resolve | `tests/test_demo5_report_trace.py::test_every_printed_value_re_resolves_with_the_evidence_rows` | record-origin and source-class drifts | ❌ W0 | ⬜ pending |
| 77-04 T1 | D5RED-01 / SC4 | no path, store root or token | `tests/test_demo5_report_hygiene.py::test_no_render_carries_a_path_a_store_root_or_a_token`, `::test_the_redaction_detector_passes_urls_and_pointers`, `::test_the_sweep_helpers_are_imported_not_copied` | one runtime-built plant per class | ❌ W0 | ⬜ pending |
| 77-04 T1 | D5DET-01 / SC4 | byte-identical renders | `tests/test_demo5_report_hygiene.py::test_two_renders_of_the_same_inputs_are_byte_identical`, `::test_two_independent_fixture_runs_render_identically`, `::test_the_render_does_not_depend_on_the_hash_seed` | `::test_the_determinism_check_is_load_bearing` (counter-appending renderer) | ❌ W0 | ⬜ pending |
| 77-04 T1 | D5SCH-02 / SC5 | no percentage beside an outcome or category word | `tests/test_demo5_report_hygiene.py::test_no_percentage_sits_beside_an_outcome_in_a_render` | `"criterion matched 48%"`, `"PASS 50%"` | ❌ W0 | ⬜ pending |
| 77-04 T1 | D5SEM-03 / D76-14 | banned word, label text, planning reads, v6.7 path absent | `tests/test_demo5_report_hygiene.py::test_no_render_spells_the_banned_word`, `::test_the_report_modules_never_spell_a_label_or_read_planning`, `::test_the_report_tests_name_no_v67_run_path` | fragment-built plants | ❌ W0 | ⬜ pending |
| 77-01 T2, 77-02 T1 | D5GOV-01 | purity and closure pins for new modules | `tests/test_demo5_purity.py` (edited) | existing load-bearing tests | ✅ edit | ⬜ pending |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [ ] `tests/demo5_report_support.py`: shared fixture renders and helpers
- [ ] `tests/test_demo5_citations.py` (77-01), `tests/test_demo5_report.py` (77-02), `tests/test_demo5_report_trace.py` (77-03), `tests/test_demo5_report_hygiene.py` (77-04)
- [ ] `tests/test_demo5_purity.py`: `EXPECTED_MODULES`, `ALLOWED_FIRST_PARTY`, `CLOSURE_PINS` edited with the
  pre-registered pins
- [ ] `tests/suite_shards.json`: each new test file assigned, with counts and measured seconds updated

---

## Manual-Only Verifications

All phase behaviors have automated verification. No checkpoint is held: the limitations wording is ruled in
`77-DISCUSSION-LOG.md` (D77-05..09).

---

## Validation Sign-Off

- [ ] All tasks have `<automated>` verify or Wave 0 dependencies
- [ ] Sampling continuity: no 3 consecutive tasks without automated verify
- [ ] Wave 0 covers all MISSING references
- [ ] No watch-mode flags
- [ ] Feedback latency < 900s
- [ ] `nyquist_compliant: true` set in frontmatter

**Approval:** pending
