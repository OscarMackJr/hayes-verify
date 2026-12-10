---
phase: 81
slug: demo5-contract-hardening
status: approved
nyquist_compliant: true
wave_0_complete: true
created: 2026-12-09
---

# Phase 81 — Validation Strategy

> This is the per-phase validation contract: which checks run, and when, while the phase executes.
> It is drawn from 81-RESEARCH.md § Validation Architecture and the planning rulings R81-P1..P3 in
> 81-PLANNING-RULINGS.md.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest (venv), plugin `-p tests.aa4_suite_netblock` |
| **Config file** | the repository's pytest config, unchanged. No `--basetemp`. |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock <node ids>` |
| **Full suite command** | NOT run in this phase. It takes hours, and Phase 83 owns it. |
| **Estimated runtime** | Per plan set: minutes. Background any run over 1 minute, and run one pytest at a time. |

---

## Sampling Rate

- **After every task commit:** run the task's targeted nodes.
- **After every plan:** run the plan's verify set (below).
- **Before verification:** the 81-03 final set is green. It includes the pin `6f4cffb1...` / 68269
  bytes and the three R81-P3 hygiene nodes.

### Per-plan verify sets

The verify sets are cumulative. CLD5-04 and CLGOV-01 apply to every plan.

- **81-01 (read model):**
  - `tests/test_demo5_read_model.py` (whole file)
  - `tests/test_demo5_purity.py`
  - `tests/test_lint_line_length_regression.py`
- **81-02 (labels and `labels.content_digest`):**
  - `tests/test_demo5_labels.py`
  - `tests/test_demo5_read_model.py`
  - `tests/test_demo5_report_trace.py`
  - purity and line-length
  - then one probe run of `tests/test_demo5_real_render.py::test_the_real_render_matches_the_pinned_sha256`
    (D81-06)
- **81-03 (report, schema and citations), last set:**
  - `tests/test_demo5_report.py`
  - `tests/test_demo5_report_hygiene.py`
  - `tests/test_demo5_citations.py`
  - `tests/test_demo5_results_schema.py`
  - `tests/test_demo5_labels.py`
  - `tests/test_demo5_read_model.py`
  - purity and line-length
  - the pin node (R80-40)
  - `tests/test_demo5_real_render.py` nodes at :529, :251 and :440 (R81-P3). The node at :529 reads
    the real store `C:/temp/v67-run/store`, read-only.
- **CLGOV-01 gates.** These run in any plan that adds a module or a test file. D81-10 says no plan
  adds one, so they are carried as a no-new-file assertion, plus:
  - `tests/test_run_service_pins.py`
  - `tests/test_run_service_crash_matrix.py`
  - `tests/test_ems_v2_output_regen.py`
  - `tests/test_demo0_component_discovery.py`
  - `tests/test_suite_shard_partition.py`

  The planner decides whether to run them anyway in 81-03.

---

## Per-Task Verification Map

The planner fills this in from the plans. Requirement → test is in 81-RESEARCH.md § Phase
Requirements -> Test Map.

| Req | Test(s) | File |
|-----|---------|------|
| CLD5-01 | `test_malformed_inputs_refuse_with_a_code`, `test_a_null_or_repeated_condition_code_is_refused_before_lookup`, `test_the_overrides_are_private_or_checked`, `test_a_retained_set_for_a_non_sealed_run_is_refused`, `test_build_results_documents_the_shadowed_not_bound_code` | tests/test_demo5_read_model.py |
| CLD5-02 | `test_a_retained_index_for_another_materialised_manifest_is_refused`, `test_a_control_id_prefix_is_not_a_match`, `test_a_non_fetched_cited_digest_that_differs_from_the_base_is_refused`, plus the `nulled` leg amended per R81-P2 | tests/test_demo5_labels.py |
| CLD5-03 | `test_the_results_schema_id_names_its_file` plus the :387-388 edit per R81-P1; `test_the_claim_form_parity_is_load_bearing`; `test_the_report_docstring_does_not_miscount_derivations`; `test_one_content_digest_formula`; `test_render_report_raises_only_report_refused`; `test_a_one_segment_posix_path_is_caught` | results_schema / citations / report / report_hygiene |
| CLD5-04 | purity (CLOSURE_PINS unchanged), line-length, real-render pin | as above |
| CLGOV-01 | five governance gates; CLAUDE.md and .gitignore unchanged | as above |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

The existing infrastructure covers every phase requirement. All target test files exist and are
already in shard-1, and new tests go into those existing files (D81-10).

---

## Manual-Only Verifications

All phase behaviours have automated verification. The D81-05 STOP conditions are developer
checkpoints, not verifications: a fix that refuses the real run, makes the real render report a
hit, or moves the 6f4cffb1 pin stops the work.

---

## Validation Sign-Off

- [ ] All tasks have `<automated>` verify
- [ ] Sampling continuity: no 3 consecutive tasks without automated verify
- [ ] Load-bearing legs are in memory, with no on-disk disarm (CLD5-01..03)
- [ ] No watch-mode flags, no `--basetemp`, one pytest at a time
- [ ] `nyquist_compliant: true` set in frontmatter

**Approval:** plan-checker 2026-12-09 (every task has an automated verify; Dimension 8 passed)
