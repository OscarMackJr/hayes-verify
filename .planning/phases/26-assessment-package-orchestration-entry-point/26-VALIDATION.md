---
phase: "26"
slug: "assessment-package-orchestration-entry-point"
# status lifecycle: draft (seeded by plan-phase) → validated (set by validate-phase §6)
# audit-milestone §5.5 distinguishes NOT-VALIDATED (draft) from PARTIAL (validated + nyquist_compliant: false) (#2117)
status: audited
nyquist_compliant: true
wave_0_complete: true
created: "2026-09-23"
audited: "2026-09-27"
audit_authority: "v4.0 close ruling C4 (.planning/v4.0-CLOSE-RULINGS.md) — retroactive Nyquist audit"
---

# Phase 26 — Validation Strategy

> Per-phase validation contract. Seeded as a draft and never filled; this is a **retroactive**
> audit, written 2026-09-27 after the phase closed, under developer ruling C4 ("Close process gaps
> first (Recommended)"). It maps each requirement and each ROADMAP success criterion to the
> automated test or recorded human ruling that covers it. It re-rules nothing: D26-05
> (`26-DECISION-RUN-ID.md`) and R26-01..R26-06 (`26-CLOSE-RULINGS.md`) are cited, not re-opened.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest >=8,<9 (pyproject.toml:19) |
| **Config file** | pyproject.toml [tool.pytest.ini_options] (basetemp .pytest-temp, gitignored) |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_assessment_package_writer.py tests/test_demo1a_run_entrypoint.py tests/test_demo1a_phase26_governance.py tests/test_demo1a_golden_package_sweep_coverage.py` |
| **Full suite command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock` (background it; 1-8 h, not run by this audit) |
| **Measured runtime (audit)** | 125 passed, 1 skipped in 264.18 s, exit 0, one process, 2026-09-27; `evidence/` absent afterwards |

The one skip is `test_the_byte_unchanged_pin_fires_on_a_revision_where_those_files_differed`,
which skips by design because `cli.py` and `orchestration.py` were introduced in the root commit
(no parent to plant against). Its non-vacuity role is carried by the never-skipping
`test_the_phase_twenty_six_pin_revision_discriminates_a_path_this_phase_changed` (26-VERIFICATION.md truth 4).

---

## Requirement Coverage

| Requirement | Verdict | Covering test(s) / record |
|-------------|---------|---------------------------|
| PACKAGE-01 | COVERED | `tests/test_demo1a_assessment_package_writer.py` (29 defs): `test_a_traversal_segment_is_refused_before_any_filesystem_call`, `test_a_junction_escape_to_a_case_variant_sibling_is_refused_as_path_outside_root`, `test_a_case_variant_root_confines_a_junction_to_the_on_disk_root`, `test_the_case_variant_leg_fails_against_a_case_sensitive_containment_check`, `test_a_symlink_cycle_is_refused_as_path_link_cycle`, `test_a_junction_cycle_is_refused_as_path_link_cycle`, `test_a_self_referential_symlink_is_refused_as_path_link_cycle`. |
| PACKAGE-02 | COVERED | Golden half: `tests/test_demo1a_golden_package_sweep_coverage.py` (credential sweep reaches the golden directory, planted-marker control) and `tests/test_demo1a_phase26_governance.py`. Run-root half: `test_the_run_output_root_is_the_gitignored_run_root` (governance) plus 26-13/26-14's `test_a_linked_run_output_root_is_refused`, `test_a_run_output_root_under_a_linked_ancestor_is_refused`, `test_a_plain_run_output_root_still_seals` in `tests/test_demo1a_run_entrypoint.py`. The run-root clause was gap-closed under developer rulings R26-02 and R26-05 (cited). |
| PACKAGE-03 | COVERED | `test_two_real_runs_over_unchanged_fixtures_agree_except_the_allowlist`, `test_the_allowlist_is_non_vacuous_under_two_distinct_injected_instants`, `test_the_determinism_check_fires_against_an_unsorted_emission` (unsorted-order RED leg), `test_no_evidence_timestamp_is_read_from_the_run_clock` (CR-05). |
| ENTRY-01 | COVERED (with disclosed caveat) | `tests/test_demo1a_run_entrypoint.py`: module-execution stdout byte test (CR-04), `test_the_entry_point_surface_leaves_cli_and_orchestration_byte_unchanged`, `test_the_phase_twenty_six_pin_revision_discriminates_a_path_this_phase_changed`. Caveat: v4.0 audit integration warning W1 (evaluators never run on real inputs through the entry point) and CR-01's "structural only" verification are disclosed limitations carried into v4.1 by ruling C4 — the requirement's text (fixture transaction through sealed package, JSON out, files byte-unchanged) is covered. |
| ENTRY-02 | COVERED | Replay tests in `tests/test_demo1a_run_entrypoint.py`, including `test_replay_under_a_linked_run_output_root_is_refused`. |

## ROADMAP Success Criteria Coverage

| # | Criterion (short) | Verdict | Evidence |
|---|-------------------|---------|----------|
| 1 | Confined atomic seal; traversal, case-variant junction, symlink cycle refused | COVERED | PACKAGE-01 row |
| 2 | Run output under gitignored `evidence/demo1a_runs/`; goldens tracked; sweep covers them | COVERED | PACKAGE-02 row |
| 3 | Byte-identical except pinned non-vacuous allowlist; unsorted RED leg | COVERED | PACKAGE-03 row |
| 4 | One entry point, machine-readable JSON, `cli.py`/`orchestration.py` byte-unchanged | COVERED | ENTRY-01 row |
| 5 | Replay reproduces under PACKAGE-03's rule | COVERED | ENTRY-02 row |

---

## Per-Task Verification Map

`...` = `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock`.

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---------|------|------|-------------|------------|-----------------|-----------|-------------------|-------------|--------|
| 26-01 | 01 | 1 | (D26-05 run_id) | see 26-SECURITY.md | ruling by developer only | manual (checkpoint) | — (`26-DECISION-RUN-ID.md`, ruled "A — Digest suffix, clock prefix") | ✅ | ✅ ruling recorded |
| 26-02 | 02 | 2 | PACKAGE-01 | see 26-SECURITY.md | confined atomic seal | integration (fs) | `... tests/test_demo1a_assessment_package_writer.py` | ✅ | ✅ green |
| 26-03 | 03 | 3 | ENTRY-01 | see 26-SECURITY.md | JSON out, frozen files | integration | `... tests/test_demo1a_run_entrypoint.py` | ✅ | ✅ green |
| 26-04 | 04 | 4 | PACKAGE-03, ENTRY-02 | see 26-SECURITY.md | deterministic replay | integration | `... tests/test_demo1a_run_entrypoint.py` | ✅ | ✅ green |
| 26-05 | 05 | 4 | PACKAGE-02 | see 26-SECURITY.md | goldens swept | integration | `... tests/test_demo1a_golden_package_sweep_coverage.py tests/test_demo1a_phase26_governance.py` | ✅ | ✅ green |
| 26-06 | 06 | 5 | (CR-03) | see 26-SECURITY.md | ledger under raw-byte check | unit | `... tests/test_demo1a_phase26_governance.py` | ✅ | ✅ green |
| 26-07 | 07 | 6 | PACKAGE-01 (CR-02) | see 26-SECURITY.md | planted temp link cannot redirect | integration (fs) | `... tests/test_demo1a_assessment_package_writer.py` | ✅ | ✅ green |
| 26-08 | 08 | 7 | PACKAGE-01 | see 26-SECURITY.md | real link-cycle detection | integration (fs) | `... tests/test_demo1a_assessment_package_writer.py` | ✅ | ✅ green |
| 26-09 | 09 | 8 | ENTRY-01 (CR-01) | see 26-SECURITY.md | pipeline runs on gated docs | unit (structural) | `... tests/test_demo1a_run_entrypoint.py` | ✅ | ✅ green (structural only; W1 disclosed) |
| 26-10 | 10 | 9 | ENTRY-01 (CR-04) | see 26-SECURITY.md | stdout byte-identical to sealed file | integration (child process) | `... tests/test_demo1a_run_entrypoint.py` | ✅ | ✅ green |
| 26-11 | 11 | 10 | PACKAGE-03 (CR-05) | see 26-SECURITY.md | no run-clock evidence stamp | integration | `... tests/test_demo1a_run_entrypoint.py` | ✅ | ✅ green |
| 26-12 | 12 | 11 | PACKAGE-02/03 | see 26-SECURITY.md | fixture clock pinned, goldens regenerated | integration | `... tests/test_demo1a_golden_package_sweep_coverage.py tests/test_demo1a_run_entrypoint.py` | ✅ | ✅ green |
| 26-13 | 13 | 12 | PACKAGE-02 (R26-02) | see 26-SECURITY.md | default run root gitignored | integration | `... tests/test_demo1a_run_entrypoint.py tests/test_demo1a_phase26_governance.py` | ✅ | ✅ green |
| 26-14 | 14 | 13 | PACKAGE-02, ENTRY-02 (R26-05) | see 26-SECURITY.md | linked run root / ancestor refused | integration (fs) | `... tests/test_demo1a_run_entrypoint.py` | ✅ | ✅ green |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

Existing infrastructure covers all phase requirements. This audit added no test.

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Record |
|----------|-------------|------------|--------|
| run_id derivation choice | PACKAGE-03, ENTRY-02 (D26-05) | Design trade-off only the developer can rule | `26-DECISION-RUN-ID.md` § Developer ruling. Cited, not re-ruled. |
| Close-time dispositions R26-01..R26-06 | PACKAGE-02 and carried items | Governance judgements | `26-CLOSE-RULINGS.md`; R26-02 and R26-05 drove 26-13 and 26-14. Cited, not re-ruled. |

---

## Audit Findings

- **MISSING: 0. PARTIAL: 0.** Every requirement and criterion maps to a green automated test.
- **WARNING (disclosed, not a Nyquist gap):** W1 — no test drives the evaluators over real inputs
  through the entry point; CR-01 is verified structurally only. Carried into v4.1 under C4.
- **Carried open by developer ruling:** WR-10, IN-01, IN-03, T-26-110's missing test name, the
  caller-controlled `--registry`/`--ems-repository-root` threat row (R26-04), and the three R26-06
  items. Listed in `deferred-items.md`; not re-opened here.

## Validation Sign-Off

- [x] All tasks have automated verify, or a recorded human ruling for the decision task (26-01)
- [x] Sampling continuity: no 3 consecutive tasks without automated verify
- [x] Wave 0 covers all MISSING references (none)
- [x] No watch-mode flags
- [x] `nyquist_compliant: true` set in frontmatter

**Approval:** audited 2026-09-27 (retroactive, under ruling C4). Agent audit; not a developer ruling.
