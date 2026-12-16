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
| 88-01-T1 | 88-01 | 1 | RCBND-03, RCBND-04 | T-88-01..04, T-88-10, T-88-11 | skeleton + closed schema + 33 tests; RED `27 failed, 6 passed` by assertion; pin 68 and shard row in one commit | unit (RED) | `./.venv/Scripts/python.exe -m pytest -q --tb=short -p tests.aa4_suite_netblock tests/test_demo6_console_records.py` | created by task | ⬜ pending |
| 88-01-T2 | 88-01 | 1 | RCBND-03 | T-88-03, T-88-05..09, T-88-12..16 | records green `33 passed`; 5 in-memory RED legs; closure equals the pre-registered set; verify set green | unit + sweeps | `./.venv/Scripts/python.exe -m pytest -q --tb=short -p tests.aa4_suite_netblock tests/test_demo6_console_records.py` then the 88-01 verify set | yes | ⬜ pending |
| 88-02-T1 | 88-02 | 2 | RCBND-02, RCBND-04 | T-88-18..25, T-88-30, T-88-31 | core skeleton + 16 workspace tests; RED `16 failed`; pin 69 and shard row in one commit | unit (RED) | `./.venv/Scripts/python.exe -m pytest -q --tb=short -p tests.aa4_suite_netblock tests/test_demo6_console_workspace.py` | created by task | ⬜ pending |
| 88-02-T2 | 88-02 | 2 | RCBND-02 | T-88-19, T-88-26, T-88-27, T-88-29, T-88-32..34 | workspace refusals, sandbox exact six files, commit reader; path guard load-bearing; `49 passed`; no dangling junction | unit + sweeps | `./.venv/Scripts/python.exe -m pytest -q --tb=short -p tests.aa4_suite_netblock tests/test_demo6_console_workspace.py tests/test_demo6_console_records.py` | yes | ⬜ pending |
| 88-03-T1 | 88-03 | 3 | RCBND-02, RCBND-03, RCBND-04 | T-88-51, T-88-52 | stubs + 15 core tests; RED `15 failed`; shard row in one commit | integration (RED) | `./.venv/Scripts/python.exe -m pytest -q --tb=short -p tests.aa4_suite_netblock tests/test_demo6_console_core.py` | created by task | ⬜ pending |
| 88-03-T2 | 88-03 | 3 | RCBND-02, RCBND-03 | T-88-35..50, T-88-53..55, T-88-75 | sandbox never the repo, real v6.7 refusal fires, no record in sandbox; busy, C7, write-once, late start, spent review; `64 passed`; core closure probe equals the 88-04 pin (19 tops, 20 first-party, dynamic `aa4_run_record_sink:open`) before the module commit | integration (real fixture runs) | `./.venv/Scripts/python.exe -m pytest -q --tb=short -p tests.aa4_suite_netblock tests/test_demo6_console_core.py tests/test_demo6_console_workspace.py tests/test_demo6_console_records.py` (background) | yes | ⬜ pending |
| 88-04-T1 | 88-04 | 4 | RCBND-01, RCBND-03, RCBND-04 | T-88-56..65, T-88-67, T-88-68, T-88-70..72 | closure pin + denylist + journey recorders + spent ids + run spy + module set; `14 passed`, 19 RED legs | static + runtime | `./.venv/Scripts/python.exe -m pytest -q --tb=short -p tests.aa4_suite_netblock tests/test_demo6_console_boundary.py` (background) | created by task | ⬜ pending |
| 88-04-T2 | 88-04 | 4 | RCBND-01..04 | T-88-59, T-88-69, T-88-71, T-88-73, T-88-74 | phase verify set green, 78 demo6 tests, real-render pin not run; SUMMARY states RCBND-01 met with two narrowings, disclosed to the developer at phase close, not ticked silently | sweeps | the 88-04 Task 2 verify set (background) | yes | ⬜ pending |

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
