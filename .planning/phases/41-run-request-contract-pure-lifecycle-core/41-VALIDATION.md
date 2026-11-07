---
phase: 41
slug: run-request-contract-pure-lifecycle-core
status: draft
nyquist_compliant: true
wave_0_complete: true
created: 2026-10-17
---

# Phase 41 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution.
> Source: `41-RESEARCH.md` § Validation Architecture. Rulings: D41-01..15, P41-01..03 (`41-CONTEXT.md`).

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest 8.4.2 under `./.venv/Scripts/python.exe` (3.12.10); jsonschema 4.26.0 in tests only |
| **Config file** | `pyproject.toml` `[tool.pytest.ini_options]` (owns `--basetemp`; never pass one) |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_run_service_<file>.py` |
| **Full suite command** | Governed six-serial-shard run (`.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md`, ~5.5 h); developer's decision, not part of this phase's plans |
| **Estimated runtime** | per new file: seconds; affected-sweep set: ~7 min (background) |

One pytest process at a time (`ps -W | grep -i venv | grep -ic "pytho[n]"` prints 0 first). Background any run over a minute. Never judge pass/fail from a piped command's exit code.

---

## Sampling Rate

- **After every task commit:** the plan's own new test file (quick run command).
- **After every plan:** all `tests/test_run_service_*.py`, `tests/test_demo1a_profile_boundaries.py`, `tests/test_suite_shard_partition.py`; then, **after the plan's commit**, `tests/test_demo3_debt_suite_measurement.py::test_the_manifest_untracked_files_are_pinned` and `tests/test_lint_line_length_regression.py` (both read tracked state).
- **Before `/gsd-verify-work`:** the affected-sweep set (below), in the background, including every `tests/test_demo0_*.py`.
- **Max feedback latency:** 60 seconds for a per-file run.

Affected-sweep set:
`tests/test_run_service_*.py tests/test_demo1a_profile_boundaries.py tests/test_demo0_*.py tests/test_demo2_layer_confinement.py tests/test_demo3_seam_isolation.py tests/test_demo3_debt_seam_and_schema.py tests/test_demo3_debt_suite_measurement.py tests/test_aa4_suite_offline.py tests/test_aa4_launcher_purity.py tests/test_aa4_one_run_authorization_artifact.py tests/test_d8_closure_records.py tests/test_aa4_run_record_sink.py tests/test_portfolio_purity.py tests/test_stream_identity_authority.py tests/test_suite_shard_partition.py tests/test_suite_shard_six_tools.py tests/test_demo1b_consumption_record.py tests/test_lint_line_length_regression.py tests/test_aa4_suite_credential_sweep.py`

Known independent failures: two `test_demo0_summary` provenance ids read live EMS HEAD and can fail regardless of this phase (40-09 expected-failure ruling).

---

## Per-Task Verification Map

Filled by the planner/executor from the plans; requirement → test map from research:

| Requirement | Behavior | Test | Plan |
|-------------|----------|------|------|
| SVC-05 | Certified blobs (5 globs + sealed schema + `fixture_package_launcher.py`, P41-02) equal the `ba327723bc` blobs; set completeness; planted drift in memory | `tests/test_run_service_pins.py` | 41-01 |
| LIFE-01 | Every ordered state pair classified; planted unclassified / accepted-illegal reported; BLOCKED/FAILED split at consumption; fold over entered states | `tests/test_run_service_lifecycle.py` | 41-02 |
| SVC-05 | Lifecycle closure exactly `{__future__, typing}`; network-free closure for every `run_service_*`; token sweeps; planted violations | `tests/test_run_service_gates.py` | 41-02 |
| SVC-01 | Closed schema; each field's degenerate values refused with own code; unknown field refused; hand checks agree with schema; one load-bearing leg per code; identity digest | `tests/test_run_service_request.py` | 41-03 |
| SVC-03 | Profile digest / control set / EMS pin mismatch codes; injected constants equal sources; no file created | `tests/test_run_service_request.py` | 41-03 |
| SVC-05 | Request closure exactly `{__future__, typing, json, hashlib, re, datetime}`; in the network sweep | `tests/test_run_service_request_gates.py` | 41-03 |
| SVC-04 | Five distinct authorization codes; clock code outside the five (P41-03); id mismatch → ABSENT; window start-inclusive/end-exclusive; ledger frozenset; EMS-in-place refused; schema agreement; legs | `tests/test_run_service_authorization.py` | 41-04 |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [ ] Six new test files above — created by the plan that creates the code they test.
- [ ] `tests/suite_shards.json` / `tests/suite_estimates.json` — one entry per new test file, same commit as the file.
- Framework install: none (existing infrastructure).

---

## Manual-Only Verifications

All phase behaviors have automated verification. No human checkpoint in Phase 41.

---

## Validation Sign-Off

- [ ] All tasks have `<automated>` verify or Wave 0 dependencies
- [ ] Sampling continuity: no 3 consecutive tasks without automated verify
- [ ] Wave 0 covers all MISSING references
- [ ] No watch-mode flags
- [ ] Feedback latency < 60s
- [x] `nyquist_compliant: true` set in frontmatter

**Approval:** Nyquist-compliant (50-NYQUIST-MAP.md)
