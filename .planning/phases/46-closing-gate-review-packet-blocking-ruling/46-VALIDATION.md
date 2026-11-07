---
phase: 46
slug: closing-gate-review-packet-blocking-ruling
status: draft
nyquist_compliant: true
wave_0_complete: false
created: 2026-11-01
---

# Phase 46 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution. Derived from
> `46-RESEARCH.md` § Validation Architecture, as bound by R46-01..R46-03 (`46-RULINGS-PLAN.md`).

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest 8.4.2 under `./.venv/Scripts/python.exe` (never bare `python`; T-1-28) |
| **Config file** | `pyproject.toml` (`addopts` already sets the basetemp; never pass `--basetemp`) |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_v6_closing_packet.py tests/test_v6_closing_gate.py` |
| **Full suite command** | **Not run in this phase** (D46-13). The Phase 45 SHARD-05 record (`.planning/suite-runtime/SUITE-MEASURE-PHASE-45.json` at `34b8330f96`) is cited. |
| **Estimated runtime** | quick run under 60 s; phase-gate targeted pass about 1.5-2 h, backgrounded |

---

## Sampling Rate

- **After every task commit:** the quick run command.
- **After every plan wave:** the quick run plus `tests/test_demo3_run_request_gate.py tests/test_demo3_run_request_packet.py tests/test_demo3_run_request_hygiene.py tests/test_demo3_debt_closure_allowlist.py tests/test_suite_shard_partition.py tests/test_lint_line_length_regression.py tests/test_run_service_retained_gates.py::test_the_transport_is_byte_unchanged tests/test_demo3_run_request_endpoints.py::test_the_transport_digest_is_bound`.
- **Phase gate (before the freeze commit K):** every `tests/test_run_service_*.py` and every `tests/test_demo0_*.py`, plus the new files, as one backgrounded pass (D46-13). Expected failures are only ids in the `known_failed_ids` of `SUITE-MEASURE-PHASE-45.json`.
- **After the ruling commit R:** the quick run plus the two transport pin tests. Verify only after R (Phase 38 trap 2).
- **Max feedback latency:** 60 s for the quick run. Every longer run is backgrounded, and pass/fail is read from pytest's own final line, never from a piped exit code.

---

## Per-Task Verification Map

Task IDs are filled in by the planner. Test names below are the contract.

| Requirement / SC | Behavior | Test Type | Automated Command | File Exists | Status |
|------------------|----------|-----------|-------------------|-------------|--------|
| SGATE-01 / SC1 | packet is the renderer's output and is labelled agent-prepared | unit | `tests/test_v6_closing_packet.py::test_review_packet_is_the_renderers_output` | ✅ | ✅ green |
| SGATE-01 / SC1 | every figure traces to a source and a command | unit | `::test_every_figure_traces_to_its_source` | ❌ W0 | ⬜ pending |
| SGATE-01 / SC1 | no ruling, no unmeasured figure (planted legs per sweep) | unit | `::test_the_packet_carries_no_ruling_and_no_unmeasured_figure` | ❌ W0 | ⬜ pending |
| SGATE-01 / SC1 | quotes equal their sources | unit | `::test_every_quote_block_equals_its_source` | ❌ W0 | ⬜ pending |
| SGATE-01 | debt section separates ruled (cited), asked (the 9 of R46-03) and listed items | unit | `::test_the_debt_section_separates_ruled_asked_and_listed` | ❌ W0 | ⬜ pending |
| SGATE-02 / SC2 | questions pinned, neutral, 2-4 labels, header <= 12, NEXT / NEXT_NONE per R46-01 | unit | `tests/test_v6_closing_gate.py::test_questions_are_pinned_neutral_and_within_tool_limits` | ✅ | ✅ green |
| SGATE-02 / SC2 | `gate_problems` is non-empty on the skeleton and empty only on a relayed answered form (R46-02), rehearsed over all-accept, all-decline, partial, Other+text, Not ruling now, multi-select incl. contradictory | unit | `::test_the_gate_fails_unperformed_and_passes_only_on_a_relayed_answer` | ❌ W0 | ⬜ pending |
| SGATE-02 | committed record is the skeleton or a ruled form of it | unit | `::test_checkpoint_record_is_the_skeleton_or_a_ruled_form_of_it` | ❌ W0 | ⬜ pending |
| SGATE-02 | text that cannot be stored is refused at record time | unit | `::test_apply_answers_refuses_what_it_cannot_store` | ❌ W0 | ⬜ pending |
| SGATE-02 | every rule is load-bearing (in-memory disarm only) | unit | `-k load_bearing` | ❌ W0 | ⬜ pending |
| SGATE-02 / SC3 | `git diff --quiet ba327723bc <K> -- CLAUDE.md` exits 0 and the full blob digest matches | unit (git) | `::test_claude_md_is_unchanged_over_committed_trees` | ❌ W0 | ⬜ pending |
| SGATE-02 / SC3 | transport allowlist unchanged | existing | `tests/test_run_service_retained_gates.py::test_the_transport_is_byte_unchanged`, `tests/test_demo3_run_request_endpoints.py::test_the_transport_digest_is_bound` | ✅ | ✅ green |
| SGATE-02 / SC3 | no answer value starts a run | unit | `::test_no_answer_value_starts_a_run` | ❌ W0 | ⬜ pending |
| — | shard manifest assigns the new test files | existing | `tests/test_suite_shard_partition.py` | ✅ | ✅ green |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [ ] `tests/v6_closing_gate.py`, `tests/v6_closing_packet.py` (helper modules, not tests)
- [x] `tests/test_v6_closing_gate.py`, `tests/test_v6_closing_packet.py`
- [ ] rows for both test files in `tests/suite_shards.json` and `tests/suite_estimates.json`
- [ ] no framework install

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| The developer's answers at the blocking checkpoint | SGATE-02 | Only the developer can rule. The checkpoint is never auto-approvable and never satisfied by agent-authored text. | The orchestrator asks the pinned questions through its own AskUserQuestion, records the answers verbatim through `apply_answers`, and commits the record alone. |

---

## Validation Sign-Off

- [ ] All tasks have `<automated>` verify or Wave 0 dependencies
- [ ] Sampling continuity: no 3 consecutive tasks without automated verify
- [ ] Wave 0 covers all MISSING references
- [ ] No watch-mode flags
- [ ] Feedback latency < 60s
- [ ] `nyquist_compliant: true` set in frontmatter

**Approval:** residual outcome in 50-CHECKPOINT-NYQ.md (NYQ 46): Accept as ruled residuals
