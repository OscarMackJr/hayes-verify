---
phase: 51
slug: closing-gate-review-packet-governed-suite-blocking-ruling
status: draft
nyquist_compliant: true
wave_0_complete: true
created: 2026-11-07
---

# Phase 51 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution.
> Derived from `51-RESEARCH.md` § 7 Validation Architecture, as amended by `51-RULINGS-PLAN.md`
> (R51-01: the allowlist is added beside the denylist and replaces nothing).

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest 8.4.2, Python 3.12.10 (always `./.venv/Scripts/python.exe`) |
| **Config file** | `pyproject.toml` `[tool.pytest.ini_options]` |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock <named node ids>` |
| **Full suite command** | six serial shards per `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md`, backgrounded |
| **Estimated runtime** | quick: 2-40 s per file; full: about 2.6 h (Phase 45 figures) |

---

## Sampling Rate

- **After every task commit:** that task's named node ids. For 51-01, also the whole of
  `tests/test_run_service_store_gates.py` (about 2 s).
- **After every plan wave:** the new gate and packet test files in full, plus:
  - `tests/test_demo1b_consumption_record.py`;
  - `tests/test_lint_line_length_regression.py`;
  - `tests/test_suite_shard_partition.py` and `tests/test_suite_shard_completeness.py`;
  - `tests/test_v6_closing_gate.py` and `tests/test_v6_closing_packet.py`.

  Background any run expected to take more than a minute, and run one pytest process at a time.
- **Phase gate:** the governed six-shard suite at frozen commit F. Its failed ids must equal the 13
  `V61_EXPECTED_FAILED_IDS`, or a D51-06 developer stop follows.
- **Max feedback latency:** 60 s for task-level runs.

---

## Per-Task Verification Map

Plan and task ids are filled in by the planner. Test names are research proposals until a plan creates
them.

| Requirement | Behavior | Test Type | Automated Command | File Exists | Status |
|-------------|----------|-----------|-------------------|-------------|--------|
| HTST-04 | The store uses exactly the 10 pinned namespace sites, and the allowlist gives `[]` on the real module | unit | `tests/test_run_service_store_gates.py::test_the_store_uses_exactly_the_pinned_namespace_shapes` | ❌ W0 (51-01) | ✅ green |
| HTST-04 | All 33 plants across the six families are refused (each with `import os` prepended), plus the builtins/sys.modules attribute plants | unit | `...::test_every_namespace_escape_family_is_refused_by_the_allowlist` | ❌ W0 (51-01) | ✅ green |
| HTST-04 | The allowlist is load-bearing, shown by an in-memory disarm | unit | `...::test_the_namespace_allowlist_is_load_bearing` | ❌ W0 (51-01) | ✅ green |
| HTST-04 | The store source is byte-unchanged | command | `git diff --quiet HEAD -- src/hayes_verify/run_service_store.py` exits 0 | n/a | ✅ green |
| HTST-04 | No existing assertion changes (R51-01) | command | 51-01 byte-prefix check against P0 prints `True 0`; `git diff -U0 P0 HEAD -- tests/test_run_service_store_gates.py \| grep -c '^-[^-]'` prints `0` | n/a | ✅ green |
| HGATE-01 | The packet is agent-prepared, quotes every item, names a command for every figure, and contains no ruling | unit | `tests/test_v61_closing_packet.py::test_the_committed_packet_passes_every_sweep` | ❌ W0 | ✅ green |
| HGATE-01 | The item inventory is proved complete by code | script | `./.venv/Scripts/python.exe .planning/phases/51-.../51-ITEMS-CHECK.py.txt` prints `PROBLEMS 0`, plus `--self-test` | ❌ W0 | ✅ green |
| HGATE-02 | Six shards ran at one frozen commit, and the failed ids equal the 13 | script + record | `scripts/suite_shard_tools.py union-check` (51-09) and `measure-record --phase 51` (51-10 records commit); 54-02: `tests/test_suite_shard_six_tools.py::test_the_phase_51_record_holds_six_shards_at_one_commit_and_the_thirteen`, `tests/test_suite_shard_six_tools.py::test_the_phase_51_record_check_is_load_bearing` | run at 51-09/51-10 | residual, ruled (54-CHECKPOINT-NYQ.md NYQ 51:61) |
| HGATE-02 | The packet's suite figures equal the measurement record (state-tolerant: pending or equal) | unit | `tests/test_v61_closing_packet.py::test_the_suite_figures_equal_the_measurement_record` | ❌ W0 | ✅ green |
| HGATE-02 | EMS records 1 and 2 are compared, and any difference is disclosed | script | `51-EMS-CHECK.py.txt` prints `RECORDS EQUAL` or a disclosed `RECORDS DIFFER` | ❌ W0 | ✅ green |
| HGATE-03 | Each of the 8 Q11 picks is its own question, with a verbatim delimited quote span (R51-02) | unit | `tests/test_v61_closing_gate.py::test_the_q11_questions_quote_their_source_verbatim` | ❌ W0 | ✅ green |
| HGATE-03 | The quote-span exemption is load-bearing, with one disarm leg per exempt sweep (R51-02, R51-05) | unit | `...::test_the_quote_span_exemption_is_load_bearing` | ❌ W0 (51-02) | ✅ green |
| HGATE-03 | The exempt set is exactly the five ruled sweeps | unit | `...::test_the_quote_span_exempt_set_is_exactly_the_ruled_five` | ❌ W0 (51-02) | ✅ green |
| HGATE-04 | The gate fails on the skeleton, passes only on a relayed answer, and a partial ruling closes only the items it names | unit | `...::test_the_gate_fails_unperformed_and_passes_only_on_a_relayed_answer` | ❌ W0 | ✅ green |
| HGATE-04 | The record is committed alone | unit | `...::test_the_ruling_commit_follows_the_records_commit` | ❌ W0 (51-04) | ✅ green |
| SC4 | CLAUDE.md is unchanged over committed trees | unit + command | `...::test_claude_md_is_unchanged_over_committed_trees`; `git diff --quiet 1e84ed5e89 HEAD -- CLAUDE.md` exits 0 | ❌ W0 | ✅ green |
| HGATE-04 | No answer starts a run | unit | `...::test_no_answer_value_starts_a_run` | ❌ W0 | ✅ green |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [x] `tests/test_run_service_store_gates.py`: appended allowlist code, plants and tests (51-01). Nothing
  existing is edited.
- [x] `tests/v61_closing_gate.py` and `tests/test_v61_closing_gate.py`, with rows in
  `tests/suite_shards.json` and `tests/suite_estimates.json`.
- [x] `tests/v61_closing_packet.py` and `tests/test_v61_closing_packet.py`, with the same rows.
- [x] `51-ITEMS-CHECK.py.txt`, `51-EMS-CHECK.py.txt` and any other committed check that a `mitigate`
  row relies on (R50-30).
- [x] Framework install: none.

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| EMS `!` record before shard 1 and after shard 6 | HGATE-02 (D51-05) | The developer runs it; no agent touches the sibling tree | The developer runs the agent-prepared `!` command, and the orchestrator records the output verbatim and commits it alone |
| The blocking closing-gate checkpoint | HGATE-01, HGATE-03, HGATE-04 | The developer's ruling; never auto-approvable | The orchestrator's own `AskUserQuestion`, then answers recorded verbatim, then the record committed alone |
| A failed-id mismatch | HGATE-02 (D51-06) | A developer stop | Record the ids as measured, then ask whether to diagnose and fix, re-run, or carry |

---

## Validation Sign-Off

- [x] All tasks have `<automated>` verify or Wave 0 dependencies
- [x] Sampling continuity: no 3 consecutive tasks without automated verify
- [x] Wave 0 covers all MISSING references
- [x] No watch-mode flags
- [x] Feedback latency < 60s
- [x] `nyquist_compliant: true` set in frontmatter

**Approval:** Nyquist-compliant with ruled residuals (54-NYQUIST-MAP.md; 54-CHECKPOINT-NYQ.md at fe62f369bf)
