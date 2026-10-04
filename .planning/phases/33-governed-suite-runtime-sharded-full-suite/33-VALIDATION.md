---
phase: 33
slug: governed-suite-runtime-sharded-full-suite
status: validated
nyquist_compliant: true
wave_0_complete: true
created: 2026-10-04
audited: 2026-10-04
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

Task ids are filled by the planner; the requirement-to-test map below is binding. Every test named here
exists once in the tree; each was shown to fire by a real disarm or planted violation in 33-01
(`33-RED-OBSERVATIONS.md` § 33-01 Task 2 and Task 3, REDs 1-11, sha256-restored).

| Requirement | Behavior | Test Type | Automated Command / Test | File Exists | Status |
|-------------|----------|-----------|--------------------------|-------------|--------|
| SUITE-01 | manifest has 3 shards; every `seconds` under 3600 when measured; unmeasured state explicit | unit (data) | `test_every_measured_shard_is_under_the_sixty_minute_ceiling` (RED 6); also `test_the_manifest_has_the_pinned_shape_and_three_shards` (RED 1) | ✅ | ✅ green |
| SUITE-01 | no config change, no conftest | existing | `tests/test_aa4_suite_lint.py::test_pytest_configuration_is_unmodified_and_declares_no_addopts_change`; `git diff --quiet -- pyproject.toml` | ✅ | ✅ green |
| SUITE-02 | disjoint, complete, sorted, existing; union equals the disk rule | unit | `test_every_test_file_is_assigned_to_exactly_one_shard` (RED 2) | ✅ | ✅ green |
| SUITE-02 | planted unassigned and doubly assigned files fail | unit | `test_the_partition_check_fires_on_an_unassigned_and_a_doubly_assigned_file` (REDs 3a, 3b) | ✅ | ✅ green |
| SUITE-02 | disk rule equals the pytest configuration | unit | `test_the_discovery_rule_matches_the_pytest_configuration` (RED 4) | ✅ | ✅ green |
| SUITE-02 | recorded collected counts sum, and clear an AST floor | unit | `test_the_recorded_collected_counts_sum_and_clear_the_ast_floor` (RED 5) | ✅ | ✅ green |
| SUITE-02 | collected node-id sets of the shards partition the whole tree | unit + recorded | `test_the_collection_partition_check_reports_an_overlap_and_a_gap` (RED 9); `collect-check` output `PROBLEMS 0` (4995 = 1985 + 1443 + 1567) in the run record | ✅ | ✅ green |
| SUITE-03 | comparison detects a missing, extra, moved or changed id and a cut-off run | unit | `test_the_run_comparison_reports_a_missing_an_extra_and_a_moved_node_id` (RED 7); `test_the_summary_parser_refuses_a_cut_off_run_and_an_unparseable_line` (RED 8) | ✅ | ✅ green |
| SUITE-03 | assignment is longest-first with a path tie-break, deterministic | unit | `test_the_assignment_is_longest_first_with_a_path_tie_break` (RED 10) | ✅ | ✅ green |
| SUITE-03 | documented commands use the bound interpreter and no selection flags | unit | `test_the_documented_shard_commands_use_the_bound_interpreter_and_no_selection_flags` (RED 11) | ✅ | ✅ green |
| SUITE-03 | the sharded run equals the baseline | recorded measurement | `compare` output `PROBLEMS 0` and an independent node-id comparison, committed in `.planning/suite-runtime/SUITE-SHARD-RUN-RECORD.md` (R 37cc34abe1) | ✅ (record) | ✅ green |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [x] `tests/test_suite_shard_partition.py` and `tests/suite_shards.json` (provisional, `measured: false`) — a645f451d4
- [x] `scripts/suite_shard_tools.py` with pure `assign` and `compare` — a24069630f
- [x] A one-time probe of `-q -rA --no-fold-skipped --junitxml=<scratchpad>` on a few small files,
      including a known skip, before the baseline (one pytest at a time) — `62 passed, 1 skipped in 238.40s`, ledger § 33-01 Task 4
- [x] Framework install: none

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| Each shard's wall-clock time and the baseline run | SUITE-01, SUITE-03 | A test cannot run the suite inside itself (nested pytest is forbidden); the times are measured by the orchestrator's background runs and recorded | Run per the procedure document; record seconds in `tests/suite_shards.json`; commit the run record with the `compare` output. Performed 2026-10-04: baseline 6982.55 s; shards 2375.44 / 2321.62 / 2423.84 s |
| A baseline cut off at the 2-hour tool limit | SUITE-03 | D33-02: the developer runs it in their own terminal | Not triggered: the baseline completed under the tool limit (not performed, not needed) |

---

## Validation Sign-Off

- [x] All tasks have `<automated>` verify or Wave 0 dependencies
- [x] Sampling continuity: no 3 consecutive tasks without automated verify
- [x] Wave 0 covers all MISSING references
- [x] No watch-mode flags
- [x] Feedback latency < 60 s (quick run: `11 passed` in 0.83-19.20 s)
- [x] `nyquist_compliant: true` set in frontmatter

**Approval:** validated by the orchestrator's audit 2026-10-04 (no gaps; no test generated).

---

## Validation Audit 2026-10-04

| Metric | Count |
|--------|-------|
| Gaps found | 0 |
| Resolved | 0 |
| Escalated | 0 |

Every requirement-to-test row resolves to an existing, green, RED-proven test or a committed recorded
measurement. Not counted as validation gaps, and carried as disclosed tool-hardening debt in
`33-REVIEW-DISPOSITION.md`: the review's untested edges in `suite_shard_tools.py` (CR-33-02 shard count
not tied to the manifest, CR-33-03 empty input to `collect-check`, CR-33-05 `_split_id` with a bracketed
message, CR-33-06 no assertion that the committed manifest is measured; IN-01 xfail/xpass and the
error-id branch of `compare` have no planted control). None bears on this phase's evidence, which was
cross-checked independently.
