---
phase: 78
slug: the-one-real-render
status: planned
nyquist_compliant: true
wave_0_complete: false
created: 2026-12-08
---

# Phase 78 — Validation Strategy

> This is the per-phase validation contract for feedback sampling during execution. It is derived from
> `78-RESEARCH.md` § Validation Architecture, and the names are aligned with the plans that passed the plan check.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest 8.x (`pyproject.toml`) |
| **Config file** | `pyproject.toml`, which owns `--basetemp`. Never pass `--basetemp`. |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo5_real_render.py` |
| **Full suite command** | Not run in this phase. It takes hours. This follows the Q4 short route, as in Phases 76 and 77, and the gap is disclosed in the 78-03 SUMMARY. |
| **Estimated runtime** | under 60 s for the quick set |

---

## Sampling Rate

- **After every task commit:**
  - the new test file;
  - `tests/test_suite_shard_partition.py`;
  - `tests/test_suite_shard_six_tools.py`;
  - the two consumption sweeps;
  - the credential sweep.
- **After every plan wave:** the sets above, plus:
  - `tests/test_lint_line_length_regression.py`, run after `git add`;
  - `tests/test_run_service_pins.py`;
  - `tests/test_demo0_component_discovery.py`;
  - `tests/test_demo5_purity.py`;
  - `tests/test_demo5_report_hygiene.py`.
- **R75-01b / D78-10:** after 78-02 pins the render, `tests/test_demo5_real_render.py` leaves every later verify set. The 78-03 verify set excludes it, and a grep enforces that.
- **Before `/gsd-verify-work`:** the verify set is green, and the one real render has been performed with its before and after evidence.
- **Max feedback latency:** 120 s.

---

## Per-Task Verification Map

Commands below are test names in `tests/test_demo5_real_render.py` unless another file is named.

| Task | Req / SC | Behavior | Test Type | Automated Command | File Exists | Status |
|------|----------|----------|-----------|-------------------|-------------|--------|
| 78-01-T1/T2 | SC3 | The driver pins the real paths and imports only the allowlist. | unit (runpy) | `test_the_driver_pins_the_real_paths_and_imports_only_the_allowlist` | ❌ W0 | ⬜ pending |
| 78-01-T2 | T-1-28 | A shadowed `hayes_verify` is refused. | unit | `test_the_driver_refuses_a_shadowed_package` | ❌ W0 | ⬜ pending |
| 78-01-T2 | D78-07 | The detectors are imported, never copied. | unit (AST) | `test_the_detectors_are_imported_not_copied` | ❌ W0 | ⬜ pending |
| 78-01-T2 | CR77-WR-02 / D5RED-01 / VER77-W-1 | The battery passes the fixture renders, and each check fires on its plant. | unit (in-memory) | `test_the_battery_passes_every_fixture_render`, `test_each_check_fires_on_its_plant` | ❌ W0 | ⬜ pending |
| 78-01-T2 | VER77-W-1 | The membership, re-verification-line and figure checks are load-bearing. | unit (in-memory) | `test_the_membership_check_is_load_bearing`, `test_the_reverification_line_check_is_load_bearing`, `test_the_figure_check_is_load_bearing` | ❌ W0 | ⬜ pending |
| 78-01-T2 | D78-06 / D5DET-01 | A refusal or a nondeterministic render writes nothing. A clean result is written once, as bytes. | unit (tmp_path) | `test_a_refusal_or_a_nondeterministic_render_writes_nothing`, `test_a_clean_result_is_written_once_as_bytes` | ❌ W0 | ⬜ pending |
| 78-01-T2 | D78-05 | The output carries hashes and counts only. The listing is path-sorted and read-only. | unit | `test_the_driver_output_lines_carry_hashes_and_counts_only`, `test_the_listing_is_path_sorted_and_read_only` | ❌ W0 | ⬜ pending |
| 78-02-T1 | SC1 | Porcelain and listings are equal before and after. src, tests and the driver are untouched, and the scripts diff digest is unchanged. | task command | the Task 1 verify | n/a | ⬜ pending |
| 78-02-T2 | D78-06 | STOP on a refusal, a detector hit or a figure mismatch. | checkpoint:human-verify (blocking) | developer ruling, never auto-approved | n/a | ⬜ pending |
| 78-02-T3 | D5REAL-01 / SC2 | The re-render matches the pinned sha256, or the test skips with its stated reason. | store leg | `test_the_real_render_matches_the_pinned_sha256` | ❌ W0 | ⬜ pending |
| 78-02-T3 | SC1 | The listing digests are unchanged by the render. | store leg | `test_the_inputs_are_unchanged_by_the_render` | ❌ W0 | ⬜ pending |
| 78-02-T3 | D5DET-01 (real) | Two real renders are byte-identical and every check is clean. | store leg | `test_two_real_renders_are_byte_identical_and_every_check_is_clean` | ❌ W0 | ⬜ pending |
| 78-02-T3 | SC2 / D78-05 | The record cites the pinned render and holds hashes and counts only. | unit (committed text) | `test_the_record_cites_the_pinned_render`, `test_the_record_holds_hashes_and_counts_only` | ❌ W0 | ⬜ pending |
| 78-01/02 | D5GOV-01 | Shard assignment is correct, the counts sum, and the estimates are closed. | existing | `tests/test_suite_shard_partition.py`, `tests/test_suite_shard_six_tools.py` | ✅ | ⬜ pending |
| 78-01/02 | SC3 | No test writes a real consumption record, and the repository holds no key material. | existing | `test_no_test_writes_the_real_v67_record`, `test_no_test_writes_the_real_consumption_record`, `test_no_real_credential_or_key_material_in_the_repository` | ✅ | ⬜ pending |
| 78-03-T1 | T-78-43 | The ruled-branch check passes on the real list and fires on the `R78-STOP-99` plant. | task command | the Task 1 verify | n/a | ⬜ pending |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

78-01 creates the following:
- [ ] `scripts/demo5_real_render.py`.
- [ ] `tests/test_demo5_real_render.py`, with 12 tests in 78-01 and 17 after 78-02.
- [ ] Changes to `tests/suite_shards.json` and `tests/suite_estimates.json`. Shard-1 goes 286 → 298 → 303, and the unsharded total goes 9942 → 9954 → 9959.

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| A ruling on a refusal, a detector hit or a figure mismatch on the real render | D78-06 | It needs developer judgement. It is a blocking checkpoint and is never auto-approved. | The STOP report gives codes, counts and classes only. The developer rules gap plan, accept, or record. |

---

## Validation Sign-Off

- [x] All tasks have `<automated>` verify or Wave 0 dependencies
- [x] Sampling continuity: no 3 consecutive tasks without automated verify
- [x] Wave 0 covers all MISSING references
- [x] No watch-mode flags
- [x] Feedback latency < 120s
- [x] `nyquist_compliant: true` set in frontmatter

**Approval:** names aligned 2026-12-08 after plan-check round 2. This is an agent pick, not a ruling.
