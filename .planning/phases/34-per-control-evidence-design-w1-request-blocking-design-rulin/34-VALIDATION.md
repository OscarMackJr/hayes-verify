---
phase: 34
slug: per-control-evidence-design-w1-request-blocking-design-rulin
status: validated
nyquist_compliant: true
wave_0_complete: true
created: 2026-10-04
audited: 2026-10-11
---

# Phase 34 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution.
> Source: `34-RESEARCH.md` § Validation Architecture. Test names are proposals; plans fix the final names.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest 8.4.2 |
| **Config file** | `pyproject.toml` (byte-pinned; `testpaths = ["tests"]`) |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo3_*.py` |
| **Governance run** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_profile_boundaries.py tests/test_suite_shard_partition.py tests/test_lint_line_length_regression.py tests/test_aa4_suite_credential_sweep.py` (background) |
| **Full suite command** | the three serial shard commands of `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md` (background) |
| **Estimated runtime** | quick < 60 s; governance minutes; full suite ~2 h (3 × ~40 min) |

---

## Sampling Rate

- **After every task commit:** the task's own new test file; plus the governance run for any task adding a module or test file
- **After every plan wave:** quick run, then governance run; after the derivation module lands also `tests/test_demo0_*.py` (backgrounded)
- **Before `/gsd-verify-work`:** three serial shards green except the known failures, compared by node id
- **Max feedback latency:** 60 s for the quick run

Read pass/fail from pytest's own summary line, never from a piped exit code.

---

## Per-Task Verification Map

| Req | Behavior | Test Type | Automated Command | File Exists | Status |
|-----|----------|-----------|-------------------|-------------|--------|
| DESIGN-04 | Measurement JSON equals rebuild from committed sources | unit | `tests/test_demo3_field_measurement.py` | ✅ | ✅ green |
| DESIGN-04 | Sealed-package lengths match committed (skip if absent) | unit | `tests/test_demo3_field_measurement.py` | ✅ | ✅ green |
| DESIGN-04 | Every new-schema cap pinned against measured values; no-exemplar list pinned | unit | shared helpers from 34-01; cap tests live in each schema-owning plan's own `tests/test_demo3_*.py` module (34-01, 34-02, 34-04, 34-07, 34-08) | ✅ | ✅ green |
| DESIGN-04 | Measurement script leak-scope clean | unit | `tests/test_demo3_field_measurement.py` | ✅ | ✅ green |
| DESIGN-01 | Exactly 21 profile ids, Hayes-proposal const, closed schema + negative controls, reason enum, render check, digest pin | unit | `tests/test_demo3_design_record.py` | ✅ | ✅ green |
| DESIGN-02 | Counts + complement sum to 21; NOT_RULED conservative; live_reachable from real input; pure + import-closed | unit | `tests/test_demo3_support_derivation.py` | ✅ | ✅ green |
| DESIGN-02 | SEC-23-01 outside-glob pre-registration | governance | `tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set` | ✅ (additive edit) | ✅ green |
| DESIGN-02 | Counts record built by code, bound to ruling commit | unit | `tests/test_demo3_expected_counts.py` | ✅ | ✅ green |
| DESIGN-03 | Packet figures computed by derive; no agent conclusion; checkpoint record honest when unperformed | unit | `tests/test_demo3_design_gate.py` | ✅ | ✅ green |
| DESIGN-03 | Ruling record bound to the ruling commit | unit | `tests/test_demo3_design_ruling_record.py` | ✅ | ✅ green |
| W1-01 | NOT_TRANSMITTED present; no answer text; digests recomputed | unit | `tests/test_demo3_w1_request.py` | ✅ | ✅ green |
| W1-01 | Authority-requests register byte-stable | command | `git diff --quiet -- docs/demo1a/DEMO_1A_EMS_AUTHORITY_REQUESTS.md` | ✅ | ✅ green |
| W1-02 | 21/21 EMS_NOT_APPLICABLE_RULE_ABSENT at the pin; no Hayes EMS value on live path with planted control | integration | `tests/test_demo3_w1_reach.py` | ✅ | ✅ green |
| All | Shard assignment of every new test file | governance | `tests/test_suite_shard_partition.py` | ✅ (additive edit) | ✅ green |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [x] All `tests/test_demo3_*.py` modules above (each created by the plan that owns its requirement)
- [x] Shard rows for each new test file in `tests/suite_shards.json`

No framework install needed.

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| DESIGN-03 fork ruling | DESIGN-03 | A design judgement only the developer can make | Orchestrator's own AskUserQuestion in the main session; verbatim record committed alone; never agent-answered |

---

## Validation Sign-Off

- [x] All tasks have `<automated>` verify or Wave 0 dependencies
- [x] Sampling continuity: no 3 consecutive tasks without automated verify
- [x] Wave 0 covers all MISSING references
- [x] No watch-mode flags
- [ ] Feedback latency < 60s
- [x] `nyquist_compliant: true` set in frontmatter

**Approval:** plan-checker passed iteration 2 (2026-10-04); per-task status audited green 2026-10-11
(see § Validation Audit 2026-10-11). The latency box is left unticked: see the audit's observations.

---

## Validation Audit 2026-10-11

| Metric | Count |
|--------|-------|
| Gaps found | 0 |
| Resolved | 0 |
| Escalated | 0 |

**Evidence.** One background run of the eight Phase 34 test files, the SEC-23-01 node and the shard
partition test: `112 passed in 649.49s (0:10:49)`, no skips (100 + 1 + 11). Read from pytest's own
summary line. `git diff --quiet -- docs/demo1a/DEMO_1A_EMS_AUTHORITY_REQUESTS.md` exited 0. All eight files
have rows in `tests/suite_shards.json`. No test was generated and no implementation file was touched.

**Row to test.** Every map row resolves to named tests that exist: DESIGN-04 to
`test_committed_measurement_equals_rebuild_from_committed_sources`,
`test_sealed_package_lengths_match_committed_measurement` (ran, not skipped),
`test_measurement_script_is_leak_scope_clean`, `test_no_real_exemplar_list_is_exactly_the_pinned_set` and a
`..._caps_are_pinned_by_measured_values` test in each of the five schema-owning modules; DESIGN-01 to the 18
tests of `test_demo3_design_record.py`; DESIGN-02 to `test_demo3_support_derivation.py` (12),
`test_demo3_expected_counts.py` (14) and the SEC-23-01 node; DESIGN-03 to `test_demo3_design_gate.py` (15)
and `test_demo3_design_ruling_record.py` (12); W1-01 to `test_demo3_w1_request.py` (13); W1-02 to
`test_demo3_w1_reach.py` (5). All 17 tasks across the eight plans carry an `<automated>` verify.

**Manual-only row.** The DESIGN-03 fork ruling is recorded in `34-CHECKPOINT-DESIGN-GATE.md` at commit
01bd6f1720 (2026-10-04), which is in HEAD ancestry and touches only that file. This audit read that fact
and did not re-rule, re-verify or alter the record.

**Observations (not coverage gaps).**

- The quick-run glob `tests/test_demo3_*.py` now matches 35 files, since Phases 35-37 added 27 more. The
  Phase 34 surface is the eight files named in the map above.
- The eight Phase 34 files took about 650 s here and 446.97 s in `34-VERIFICATION.md`, so the stated
  "quick < 60 s" latency does not hold for the set. The sign-off box for it is left unticked.
