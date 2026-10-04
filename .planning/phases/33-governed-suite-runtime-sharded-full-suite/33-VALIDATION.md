---
phase: 33
slug: governed-suite-runtime-sharded-full-suite
status: draft
nyquist_compliant: false
wave_0_complete: false
created: 2026-10-04
---

# Phase 33 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution. Derived from
> `33-RESEARCH.md` § Validation Architecture (7a26f9aa41).

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest 8.4.2 |
| **Config file** | `pyproject.toml` `[tool.pytest.ini_options]` (byte-pinned; do not edit; no `conftest.py`) |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_suite_shard_partition.py` |
| **Full suite command** | the three serial shard commands from the procedure document (D33-11), each backgrounded |
| **Estimated runtime** | quick run: seconds; each shard: under 3600 s (D33-06); unsharded baseline: ~6850 s |

---

## Sampling Rate

- **After every task commit:** Run the quick run command.
- **After every plan wave:** quick run plus the governance regression set (line-length pin,
  `tests/test_aa4_suite_lint.py`, the credential sweep), after files are committed.
- **Before `/gsd-verify-work`:** the three serial shards green except the known nine, then `compare` equal
  to the baseline node id for node id (D33-03).
- **Max feedback latency:** quick run under 60 s.

---

## Per-Task Verification Map

Task ids are filled by the planner; the requirement-to-test map below is binding.

| Requirement | Behavior | Test Type | Automated Command / Test | File Exists | Status |
|-------------|----------|-----------|--------------------------|-------------|--------|
| SUITE-01 | manifest has 3 shards; every `seconds` under 3600 when measured; unmeasured state explicit | unit (data) | `test_every_measured_shard_is_under_the_sixty_minute_ceiling` | ❌ W0 | ⬜ pending |
| SUITE-01 | no config change, no conftest | existing | `tests/test_aa4_suite_lint.py::test_pytest_configuration_is_unmodified_and_declares_no_addopts_change`; `git diff --quiet -- pyproject.toml` | ✅ | ⬜ pending |
| SUITE-02 | disjoint, complete, sorted, existing; union equals the disk rule | unit | `test_every_test_file_is_assigned_to_exactly_one_shard` | ❌ W0 | ⬜ pending |
| SUITE-02 | planted unassigned and doubly assigned files fail | unit | `test_the_partition_check_fires_on_an_unassigned_and_a_doubly_assigned_file` | ❌ W0 | ⬜ pending |
| SUITE-02 | disk rule equals the pytest configuration | unit | `test_the_discovery_rule_matches_the_pytest_configuration` | ❌ W0 | ⬜ pending |
| SUITE-02 | recorded collected counts sum, and clear an AST floor | unit | `test_the_recorded_collected_counts_sum_and_clear_the_ast_floor` | ❌ W0 | ⬜ pending |
| SUITE-03 | comparison detects a missing, extra, moved or changed id and a cut-off run | unit | `test_the_run_comparison_reports_a_missing_an_extra_and_a_moved_node_id` | ❌ W0 | ⬜ pending |
| SUITE-03 | assignment is longest-first with a path tie-break, deterministic | unit | `test_the_assignment_is_longest_first_with_a_path_tie_break` | ❌ W0 | ⬜ pending |
| SUITE-03 | documented commands use the bound interpreter and no selection flags | unit | `test_the_documented_shard_commands_use_the_bound_interpreter_and_no_selection_flags` | ❌ W0 | ⬜ pending |
| SUITE-03 | the sharded run equals the baseline | recorded measurement | `compare` output committed in the run record | ❌ W0 (record) | ⬜ pending |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [ ] `tests/test_suite_shard_partition.py` and `tests/suite_shards.json` (provisional, `measured: false`)
- [ ] `scripts/suite_shard_tools.py` with pure `assign` and `compare`
- [ ] A one-time probe of `-q -rA --no-fold-skipped --junitxml=<scratchpad>` on a few small files,
      including a known skip, before the baseline (one pytest at a time)
- [ ] Framework install: none

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| Each shard's wall-clock time and the baseline run | SUITE-01, SUITE-03 | A test cannot run the suite inside itself (nested pytest is forbidden); the times are measured by the orchestrator's background runs and recorded | Run per the procedure document; record seconds in `tests/suite_shards.json`; commit the run record with the `compare` output |
| A baseline cut off at the 2-hour tool limit | SUITE-03 | D33-02: the developer runs it in their own terminal | The developer runs the documented unsharded command and supplies the output path |

---

## Validation Sign-Off

- [ ] All tasks have `<automated>` verify or Wave 0 dependencies
- [ ] Sampling continuity: no 3 consecutive tasks without automated verify
- [ ] Wave 0 covers all MISSING references
- [ ] No watch-mode flags
- [ ] Feedback latency < 60 s (quick run)
- [ ] `nyquist_compliant: true` set in frontmatter

**Approval:** pending
