---
phase: 77
slug: markdown-report-citations-limitations-redaction-determinism
status: draft
nyquist_compliant: false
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

| Requirement / SC | Behavior | Test | Planted control | File Exists | Status |
|---|---|---|---|---|---|
| D5RPT-01 / SC1 | every section in every fixture render | `test_every_fixture_render_has_every_section` | one heading removed is reported | ❌ W0 | ⬜ pending |
| D77-10/12 | category order from the table, 7 sections | `test_the_category_sections_follow_the_table_order` | swapped-table copy (in memory) | ❌ W0 | ⬜ pending |
| D77-11 | empty section line; every count shown, 0 included | `test_an_empty_category_says_so` | blocked section always empty | ❌ W0 | ⬜ pending |
| D77-12 | "no category" control has its own section | `test_a_no_category_control_has_its_own_section` | crafted row in memory | ❌ W0 | ⬜ pending |
| D5TRACE-01 / SC2 | every claim re-resolves | `test_every_printed_value_re_resolves` | `test_a_planted_drift_is_caught` (count, outcome, digest, store byte) | ❌ W0 | ⬜ pending |
| D5TRACE-01 | no bare number outside a claim | `test_no_number_stands_outside_a_claim` | inserted bare number | ❌ W0 | ⬜ pending |
| D5TRACE-01 | citation confinement | `test_a_citation_outside_the_run_records_is_refused` | `..`, drive, `/`, backslash, unknown file, other run id | ❌ W0 | ⬜ pending |
| D77-04 | claim form equals demo0_report's | `test_the_claim_form_is_demo0_reports` | one-character pattern change | ❌ W0 | ⬜ pending |
| D5TRACE-02 / SC2 | id, digest, origin, source class per record | `test_every_cited_evidence_record_shows_id_digest_origin_and_source_class` | one source-class claim removed | ❌ W0 | ⬜ pending |
| D77-03 | re-verification states shown | `test_each_fetched_record_states_its_reverification` | with and without the retained set | ❌ W0 | ⬜ pending |
| D77-03 | mismatch refuses | `test_a_retained_digest_mismatch_refuses_the_render` | `test_the_retained_reverification_is_load_bearing` | ❌ W0 | ⬜ pending |
| D77-14 | run header before the summary, every state | `test_the_run_header_precedes_the_summary_in_every_state` | SEALED/FAILED/BLOCKED fixtures | ❌ W0 | ⬜ pending |
| R77-P1 | support and applicability dimensions from read-model fields, cited | planner names it | field removed is reported | ❌ W0 | ⬜ pending |
| D5LIM-01 / SC3 | four ruled statements + "From the run record" | `test_the_limitations_carry_the_four_ruled_statements` | each removed in turn | ❌ W0 | ⬜ pending |
| D5RED-01 / SC4 | no path, store root or token | `test_no_render_carries_a_path_a_store_root_or_a_token` | one runtime-built plant per class | ❌ W0 | ⬜ pending |
| D5DET-01 / SC4 | byte-identical renders | `test_two_renders_of_the_same_inputs_are_byte_identical` | counter-appending renderer differs | ❌ W0 | ⬜ pending |
| D5SCH-02 / SC5 | no percentage beside an outcome or category word | `test_no_percentage_sits_beside_an_outcome_in_a_render` | `"criterion matched 48%"`, `"PASS 50%"` | ❌ W0 | ⬜ pending |
| D5GOV-01 | purity and closure pins for new modules | `tests/test_demo5_purity.py` (edited) | existing load-bearing tests | ✅ edit | ⬜ pending |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [ ] `tests/demo5_report_support.py`: shared fixture renders and helpers
- [ ] `tests/test_demo5_citations.py`, `tests/test_demo5_report.py`, `tests/test_demo5_report_hygiene.py`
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
