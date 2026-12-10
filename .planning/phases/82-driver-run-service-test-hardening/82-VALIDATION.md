---
phase: 82
slug: driver-run-service-test-hardening
status: approved
nyquist_compliant: true
wave_0_complete: true
created: 2026-12-10
---

# Phase 82 — Validation Strategy

> This is the per-phase validation contract: which checks run, and when, while the phase executes.
> It is drawn from 82-RESEARCH.md § Validation Architecture and the planning rulings R82-P1..P4 in
> 82-PLANNING-RULINGS.md.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest 8.4.2 (venv), plugin `-p tests.aa4_suite_netblock` |
| **Config file** | the repository's pytest config, unchanged. No `--basetemp`. |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock <node ids>` |
| **Full suite command** | NOT run in this phase. It takes hours, and Phase 83 owns it. |
| **Estimated runtime** | Per plan set: minutes to about 15 min (crash matrix, the v6 closing packet). Background any run over 1 minute, and run one pytest at a time. |

---

## Sampling Rate

- **After every task commit:** run the touched file's nodes plus `tests/test_lint_line_length_regression.py`.
- **After every plan:** run the plan's verify set (below).
- **Before verification:** every verify set is green, and the 82-01 store-leg probe
  `test_the_inputs_are_unchanged_by_the_render` PASSED. A skip or a fail is a STOP (D82-05).

### Pre-registered baselines (HEAD 7225f53506, 82-RESEARCH.md)

- profile_boundaries + retained_gates: 4 failed (the four CLRS-03 nodes), 39 passed.
- `tests/test_demo5_real_render.py` non-store selection: 14 passed.
- `tests/test_v67_run_package.py`: 40 passed. store_gates + v67 consumption: 148 passed.
- Heavy gates: 1 failed, 922 passed. The one red is
  `test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs` (R71-E1).
  Any other red after a Phase 82 edit is a new collision: STOP.

### Per-plan verify sets

CLGOV-01 applies to every plan. Both consumption sweeps run in every plan that edits a test:
`tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record` and
`tests/test_v67_consumption_record.py::test_no_test_writes_the_real_v67_record`.

- **82-01 (driver, CLDRV-01/02; adds one test file):**
  - `tests/test_demo5_real_render_driver.py` (new; its single-file run supplies the estimates entry)
  - `tests/test_demo5_real_render.py -k "not real_render_matches and not two_real_renders and not inputs_are_unchanged"`
    (the 14 non-store legs plus the new `test_each_imported_detector_is_called`; R82-P1)
  - CLGOV-01 gates: `test_run_service_pins.py`, `test_demo0_component_discovery.py`,
    `test_suite_shard_partition.py`, `test_suite_shard_six_tools.py`, `test_ems_v2_output_regen.py`,
    `test_run_service_crash_matrix.py` (background),
    `test_v62_closing_gate.py::test_claude_md_is_unchanged_over_committed_trees`
  - both sweeps, line-length
  - **Last:** `tests/test_demo5_real_render.py::test_the_inputs_are_unchanged_by_the_render`, once
    (D82-05; reads the real store read-only)
- **82-02 (CR72, CLRS-01; edits `run_service_entry.py`):**
  - `tests/test_v67_run_package.py`, `tests/test_v67_consumption_record.py`,
    `tests/test_run_service_store_gates.py` (with the R82-P3 fixture rename)
  - `tests/test_demo1a_profile_boundaries.py -k "untracked or routing_population"` (the whole file
    still shows the two pre-registered CLRS-03 reds until 82-03)
  - `tests/test_v61_closing_packet.py -k selfkey`; `test_run_service_entry_gates.py`,
    `test_run_service_recovery_gates.py`, `test_run_service_terminal_gates.py`
  - entry-edit gates: crash matrix (background), `test_ems_v2_output_regen.py`,
    `test_run_service_applicability_pin.py`, `test_run_service_command.py`,
    `test_v62_closing_packet.py` (expect exactly the R71-E1 red), `test_v6_closing_packet.py`
    (background), `test_demo0_component_discovery.py`
  - both sweeps, line-length
- **82-03 (four CLRS-03 pins):**
  - `tests/test_demo1a_profile_boundaries.py` (all green), `tests/test_run_service_retained_gates.py`
    (all green)
  - `tests/test_ems_v2_decision_reader_purity.py`, `tests/test_demo3_module_surface.py`,
    `tests/test_demo1a_control_collectors.py`, `tests/test_demo5_purity.py` (CLOSURE_PINS unchanged)
  - both sweeps, line-length

---

## Per-Task Verification Map

The planner fills in the task ids. Requirement → test is in 82-RESEARCH.md § Phase Requirements → Test Map.

| Req | Test(s) | File |
|-----|---------|------|
| CLDRV-01 | `test_the_output_dir_may_not_overlap_an_input_root`, `test_a_failed_input_check_leaves_no_render`, `test_an_unexpected_exception_is_a_hit_not_a_traceback`, `test_main_exit_codes_and_fail_closed_order`, `test_absent_figures_are_not_a_clean_zero`, `test_a_missing_module_file_is_shadowed` | tests/test_demo5_real_render_driver.py (new) |
| CLDRV-02 | `test_each_imported_detector_is_called`; `test_the_inputs_are_unchanged_by_the_render` (probe) | tests/test_demo5_real_render.py |
| CLRS-01 | R72-07 table ß/SS row; single-stray allowlist plant; `test_a_non_utf8_test_file_is_reported_not_raised`; HEAD-read draft tests + `test_a_working_tree_only_draft_change_does_not_pass`; `test_no_untracked_module_bypasses_the_fallback` | v67_run_package / v67_consumption_record / demo1a_profile_boundaries |
| CLRS-03 | the four ruled nodes | demo1a_profile_boundaries / run_service_retained_gates |
| CLGOV-01 | governance gates; CLAUDE.md and .gitignore unchanged | as above |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [ ] `tests/test_demo5_real_render_driver.py`: created in 82-01. It gets a sorted entry in shard-1 of
  `tests/suite_shards.json` and an estimates entry from its own single-file run. Both JSON files stay
  LF-only.

There are no framework or fixture gaps.

---

## Manual-Only Verifications

Every phase behaviour has an automated verification. The STOP conditions are developer checkpoints,
not verifications:
- the D82-05 store probe skips or fails;
- a D82-07 pin delta is not a demo5 module;
- a red that is not pre-registered appears in any set.

---

## Validation Sign-Off

- [x] All tasks have `<automated>` verify
- [x] Sampling continuity: no 3 consecutive tasks without automated verify
- [x] Load-bearing legs are in memory, with no on-disk disarm
- [x] No watch-mode flags, no `--basetemp`, one pytest at a time
- [x] `nyquist_compliant: true` set in frontmatter

**Approval:** plan-checker 2026-12-10, iteration 3 (0 blockers; every task has an automated verify; Dimension 8 passed). W1-W3 applied by the orchestrator per the developer selection "Apply W1-W3, then commit (Recommended)"; W4 accepted as is.
