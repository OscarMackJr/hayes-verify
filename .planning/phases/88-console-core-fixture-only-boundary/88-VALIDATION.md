---
phase: 88
slug: console-core-fixture-only-boundary
status: draft
nyquist_compliant: false
wave_0_complete: false
created: 2026-12-16
---

# Phase 88 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution.
> Source: `88-RESEARCH.md` § Validation Architecture. The planner fills the per-task map.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest `>=8,<9` |
| **Config file** | `pyproject.toml` (it owns `--basetemp=.pytest-temp`; never pass `--basetemp`) |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q --tb=short -p tests.aa4_suite_netblock tests/test_demo6_console_records.py tests/test_demo6_console_core.py tests/test_demo6_console_boundary.py` (only the files that exist at that point) |
| **Full suite command** | none in this phase (v8.0 Q7: the one governed suite is Phase 91's end suite) |
| **Estimated runtime** | ~10 seconds |

Positive-path workspaces use `tempfile.TemporaryDirectory()` outside the repo, never `tmp_path`: `tmp_path` sits
under `.pytest-temp` inside the real repository, which D88-01 refuses (88-RESEARCH.md finding 1).

---

## Sampling Rate

- **After every task commit:** Run the quick run command. A RED task expects failures by `AssertionError` (a module skeleton exists first), never `ImportError`.
- **After every plan wave (verify set):** the quick run plus `tests/test_demo1a_profile_boundaries.py`, `tests/test_suite_shard_partition.py`, `tests/test_demo3_debt_suite_measurement.py::test_the_manifest_untracked_files_are_pinned`, `tests/test_demo5_purity.py`, `tests/test_v67_consumption_record.py::test_no_test_writes_the_real_v67_record`, `tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record`, `tests/test_lint_line_length_regression.py`, `tests/test_demo3_seam_isolation.py`, `tests/test_demo3_debt_seam_and_schema.py`, `tests/test_aa4_evidence_contract.py::test_no_duplicate_contracts_schema_exists_under_schemas_src_or_tests`, `tests/test_demo0_component_discovery.py`, `tests/test_demo0_authority_record.py`; plus `ruff check` on the edited files only (never repo-wide, never `--fix`).
- **Before `/gsd-verify-work`:** the verify set green. `test_the_real_render_matches_the_pinned_sha256` stays out (D78-10). No full suite.
- **Max feedback latency:** ~15 seconds per quick run

---

## Per-Task Verification Map

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---------|------|------|-------------|------------|-----------------|-----------|-------------------|-------------|--------|
| (planner fills) | | | | | | | | | ⬜ pending |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [ ] `tests/test_demo6_console_records.py`, `tests/test_demo6_console_core.py`, `tests/test_demo6_console_boundary.py` (names are research recommendations)
- [ ] `schemas/console_approval.schema.json`
- [ ] `src/hayes_verify/demo6_console_records.py` and `src/hayes_verify/demo6_console.py`, skeleton first
- [ ] module-count pin edit (`tests/test_demo1a_profile_boundaries.py`) and `tests/suite_shards.json` rows, each in the same commit that adds the file

---

## Manual-Only Verifications

*All phase behaviors have automated verification.* (Real-browser behavior is Phase 91's human checkpoint, not this phase.)

---

## Validation Sign-Off

- [ ] All tasks have `<automated>` verify or Wave 0 dependencies
- [ ] Sampling continuity: no 3 consecutive tasks without automated verify
- [ ] Wave 0 covers all MISSING references
- [ ] No watch-mode flags
- [ ] Feedback latency < 15s
- [ ] `nyquist_compliant: true` set in frontmatter

**Approval:** pending
