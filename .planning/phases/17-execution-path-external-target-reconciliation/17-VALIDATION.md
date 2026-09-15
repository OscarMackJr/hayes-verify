---
phase: "17"
slug: "execution-path-external-target-reconciliation"
# status lifecycle: draft (seeded by plan-phase) → validated (set by validate-phase §6)
# audit-milestone §5.5 distinguishes NOT-VALIDATED (draft) from PARTIAL (validated + nyquist_compliant: false) (#2117)
status: validated
nyquist_compliant: false
wave_0_complete: true
created: "2026-09-11"
validated: "2026-09-15"
---

# Phase 17 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution.
> Seeded from `17-RESEARCH.md` § Validation Architecture. Interpreter is always
> `./.venv/Scripts/python.exe` (CLAUDE.md T-1-28); never bare `python`.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest (configured in `pyproject.toml`; config deliberately unmodified) |
| **Config file** | `pyproject.toml` — no Phase 17 config change needed |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_execution_path_reconciliation.py tests/test_demo0_external_target_criteria.py --basetemp=.pytest-temp-17` |
| **Full suite command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock --basetemp=.pytest-temp-17-full` |
| **Estimated runtime** | quick: ~30 seconds; full: 8.5–30 min (measured range in this tree) |

The netblock plugin must be passed explicitly with `-p tests.aa4_suite_netblock`. It is not
installed under the baseline test command (PROJECT.md; D17-16).

---

## Sampling Rate

- **After every task commit:** Run the quick-run command, scoped to the file(s) the task touched.
- **After every plan wave:** Run the quick-run command plus every `tests/test_demo0_*.py`. This is
  the discovery-token guard sweep: a new `demo0_*` module can silently reclassify a Phase 15
  component.
- **Before `/gsd-verify-work`:** One explicitly budgeted full-suite run must be green. Never run two
  pytest invocations concurrently in this tree, because the fixed `--basetemp` collides.
- **Max feedback latency:** ~60 seconds for per-file runs.

---

## Per-Task Verification Map

Filled at Phase 17 close (plan 17-06 Task 2) from the actual implementing task in each named
plan, and from what the phase's own runs observed -- not the planner's pre-assignment.

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---------|------|------|-------------|------------|-----------------|-----------|-------------------|-------------|--------|
| 17-02-T2 | 17-02 | 2 | EXEC-01 (D17-06) | Repudiation | every § 8 answer carries ≥1 citation; an uncited answer is refused (negative control observed firing) | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_execution_path_reconciliation.py -k "answers or citation" --basetemp=.pytest-temp-17` | ✅ | ✅ green |
| 17-01-T2 | 17-01 | 1 | EXEC-01 (D17-05 #1, D17-07) | EoP | `evaluate` closure never reaches `evaluator_registry` / `evaluator_families` / `pilots`; synthetic importer makes it fire (RED first) | unit (AST) | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_execution_path_reconciliation.py -k "closure" --basetemp=.pytest-temp-17` | ✅ | ✅ green |
| 17-02-T2 | 17-02 | 2 | EXEC-01 (D17-05 #2) | N/A | registry-`supported:true` control (EMS-CTRL-009) still gets the bootstrap evaluator, via an in-process `tmp_path` fixture run with no real repository | integration (fixture) | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_execution_path_reconciliation.py -k "bootstrap" --basetemp=.pytest-temp-17` | ✅ | ✅ green |
| 17-01-T2 | 17-01 | 1 | EXEC-02 (D17-01/02/03) | Tampering | tracked `evaluate` closure (AST-derived from `cli.main`, pinned `==`) byte-identical to `v2.1^{commit}` blobs | unit (permanent) | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_execution_path_reconciliation.py -k "byte_identical_to_v2_1" --basetemp=.pytest-temp-17` | ✅ | ✅ green |
| 17-01-T1 / 17-06-T2 | 17-01, 17-06 | 1, 6 | EXEC-02 (D17-03) | Tampering | untracked registry + families match the Phase 17 SHA-256 manifest; run at Phase 17 close and Phase 19 close, result recorded; `UNRESOLVED` vs pre-milestone stated | named command | `./.venv/Scripts/python.exe -m hayes_verify.demo0_execution_path_reconciliation --manifest-check` | ✅ | ✅ green (Phase 17 close: `MATCH`, exit 0; Phase 19 close: not yet performed) |
| 17-03-T3 | 17-03 | 3 | EXEC-02 (D17-12) | Tampering | `generic_cli_demo_ready` derived from the six answers; flipping any single answer to its demo-ready value changes the conclusion or gap list | unit (mutation) | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_execution_path_reconciliation_mutation_kills.py -k "mutation or flip" --basetemp=.pytest-temp-17` | ✅ | ✅ green |
| 17-03-T2 | 17-03 | 3 | EXEC-02 (D17-10) | Tampering | no candidate-side value feeds `generic_cli_demo_ready` or the published gap (RED first against a leak mutant) | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_execution_path_reconciliation.py -k "candidate_isolation" --basetemp=.pytest-temp-17` | ✅ | ✅ green |
| 17-04-T2 | 17-04 | 4 | TGT-01 (D17-13) | N/A | eight § 11 criteria quoted verbatim with stable IDs + the kind of evidence DEMO-1 would need; no pass/fail predicates | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_external_target_criteria.py -k "verbatim" --basetemp=.pytest-temp-17` | ✅ | ✅ green |
| 17-04-T2 | 17-04 | 4 | TGT-01 (D17-14/15) | Repudiation | exclusion list is exactly {Telerik, PBCONNECT, Hometown, Bluto}; candidate list empty; any name elsewhere in the artifact fails (mutation-proven); `external_target_class = BLOCKED` with exact reason | unit (negative control) | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_external_target_criteria.py -k "not_authorized or exclusion or blocked" --basetemp=.pytest-temp-17` | ✅ | ✅ green |
| 17-01-T2 / 17-04-T2 | 17-01, 17-04 | 1, 4 | TGT-01 (D17-16) | Info Disclosure / EoP | new `demo0_*` import closure contains no `socket`/`urllib`/`http`/`requests`/`ssl`; subprocess only via `demo0_git_reader` | unit (AST) | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_execution_path_reconciliation.py tests/test_demo0_external_target_criteria.py -k "no_network_import" --basetemp=.pytest-temp-17` | ✅ | ✅ green |
| pre-existing | -- | -- | TGT-01 (D17-16) | EoP | git verb allowlist unchanged: exactly {status, describe, rev-parse, cat-file, ls-files, check-ignore} | unit (existing) | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_git_reader.py -k "allowlist" --basetemp=.pytest-temp-17` | ✅ | ✅ green |
| 17-01-T2 / 17-04-T2 | 17-01, 17-04 | 1, 4 | Discovery-token guard | Tampering | new module(s) do not perturb Phase 15 component discovery (no literal `applicability_state` etc. in source) | unit (mirrored guard) | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_component_discovery.py tests/test_demo0_execution_path_reconciliation.py -k "discovery" --basetemp=.pytest-temp-17` | ✅ | ✅ green |
| 17-05-T1 / 17-05-T2 | 17-05 | 5 | Schemas | Input validation | both artifacts validate; one negative control per structural constraint (`additionalProperties: false` etc.) | unit (schema) | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_execution_path_reconciliation_schema.py tests/test_demo0_external_target_criteria_schema.py --basetemp=.pytest-temp-17` | ✅ | ✅ green |
| pre-existing | -- | -- | Lint contract | N/A | new modules pass enforced-claim + line-length regression gates (D15-12) | unit (existing) | `./.venv/Scripts/python.exe -m pytest -q tests/test_portfolio_enforced_claim_gate.py tests/test_lint_line_length_regression.py --basetemp=.pytest-temp-17` | ✅ | ✅ green |
| 17-06-T1 | 17-06 | 6 | This phase's own record (T-17-37/T-17-38/T-1-28) | Repudiation / Tampering | the decision record states its required positions, every citation resolves, and no Phase 17 plan/test carries a bare interpreter | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_execution_path_reconciliation.py -k "phase_seventeen" --basetemp=.pytest-temp-17` | ✅ | ✅ green |
| 17-06-T2 | 17-06 | 6 | Full-suite reconciliation | Repudiation | failures reconciled by node ID against the accepted residual; any third failure recorded, never smoothed | full suite | `./.venv/Scripts/python.exe -m pytest -q -rf -p tests.aa4_suite_netblock --basetemp=.pytest-temp-17-full` | ✅ | ⚠️ flaky-environment: `3 failed, 1936 passed` — 2 are the accepted residual, 1 is a new finding (see 17-RECONCILIATION-DECISIONS.md § 12); not a Phase 17 code defect Later evidence, recorded 2026-09-15: run 2 (plan 19-13) measured `2 failed, 2481 passed`, only the accepted residual -- the credential-sweep failure did not recur. |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [x] `tests/test_demo0_execution_path_reconciliation.py` — covers EXEC-01, EXEC-02
- [x] `tests/test_demo0_execution_path_reconciliation_schema.py` — EXEC artifact shape
- [x] `tests/test_demo0_external_target_criteria.py` — covers TGT-01
- [x] `tests/test_demo0_external_target_criteria_schema.py` — TGT artifact shape
- [x] `schemas/demo0_execution_path_reconciliation.schema.json`
- [x] `schemas/demo0_external_target_criteria.schema.json`
- [x] `src/hayes_verify/demo0_execution_path_reconciliation.py` (module split is the planner's call: two modules, `demo0_execution_path_reconciliation.py` and `demo0_external_target_criteria.py`)
- [x] Framework install: none; pytest, jsonschema and PyYAML are already present

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| Untracked-manifest re-check at Phase 19 close | EXEC-02 (D17-03) | Deliberately not a permanent suite test: unrelated Wave 2D work may legitimately edit those files | Run the named manifest-check command at Phase 19 close and record the result verbatim; a difference is recorded, never "fixed" |

**Phase 19 close re-check status: performed.** Plan 19-12 re-ran the named manifest check at a HEAD carrying the Phase 19 gap closure and recorded it verbatim in `19-CLOSE-MEASUREMENTS.md` § I: `GAP_MANIFEST_CHECK_STATUS: MATCH`, `GAP_MANIFEST_CHECK_EXIT: 0`, and `git diff --quiet 85ddb92825ec5f6484c425fdd9d34ec68057b6d9 -- <the seven EVALUATE_CLOSURE_PATHS>` exit 0. The earlier "not yet performed" status (matching `17-RECONCILIATION-DECISIONS.md` § 5) is superseded by that record.

---

## Validation Sign-Off

- [x] All tasks have `<automated>` verify or Wave 0 dependencies
- [x] Sampling continuity: no 3 consecutive tasks without automated verify
- [x] Wave 0 covers all MISSING references
- [x] No watch-mode flags
- [x] Feedback latency < 60s (per-file runs)
- [ ] `nyquist_compliant: true` set in frontmatter — left false: the developer ruled this an acceptable closing state on 2026-09-12 (`17-UAT.md` test 2, `pass`) and re-affirmed it on 2026-09-15 by selecting "Keep false per your ruling (Recommended)" (`.planning/v3.0-AUDIT-CLOSE-RULINGS.md` Q3)

**Approval:** pending

---

## Validation Audit 2026-09-15

Retroactive `/gsd-validate-phase 17` (State A), run as route B of the v3.0 milestone audit. No test was added and no nyquist auditor was spawned: EXEC-01, EXEC-02 and TGT-01 all have automated verification, green in the orchestrator's DEMO-0 gate at `0e71aa447e` and in run 2 (plan 19-13).

| Metric | Count |
|--------|-------|
| Requirements audited | 3 (EXEC-01, EXEC-02, TGT-01) |
| Gaps found | 1 manual-only item open (Phase 19 close re-check) |
| Resolved | 1 -- performed by plan 19-12, `19-CLOSE-MEASUREMENTS.md` § I (MATCH) |
| Kept as recorded | `nyquist_compliant: false` and row 17-06-T2 `flaky-environment`, per the developer's 2026-09-12 ruling re-affirmed 2026-09-15 (Q3); run 2 cited as later non-recurrence |
| Tests added by this audit | 0 |
