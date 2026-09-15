---
phase: "19"
slug: "outputs-tooling-guarantees-the-terminal-gate"
# status lifecycle: draft (seeded by plan-phase) → validated (set by validate-phase §6)
# audit-milestone §5.5 distinguishes NOT-VALIDATED (draft) from PARTIAL (validated + nyquist_compliant: false) (#2117)
status: validated
nyquist_compliant: false
wave_0_complete: true
created: "2026-09-13"
validated: "2026-09-14"
---

# Phase 19 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution. Filled by
> `/gsd-validate-phase 19` on 2026-09-14 (State A: the planning-time file was still the unfilled
> template). Every status below cites the run that measured it.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest, run only through the repository interpreter `./.venv/Scripts/python.exe` (never bare `python`, CLAUDE.md T-1-28) |
| **Config file** | `pyproject.toml` `[tool.pytest.ini_options]`: `testpaths = ["tests"]`, `addopts = "--basetemp=.pytest-temp"` (the gitignored basetemp) |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock --basetemp=.pytest-temp-19 <file>` |
| **Phase gate command** | the DEMO-0 set: `tests/test_demo0_*.py` + `tests/test_portfolio_enforced_claim_gate.py`, run as two passes (determinism file alone, then the rest), then `tests/test_lint_line_length_regression.py` |
| **Full suite command** | `./.venv/Scripts/python.exe -m pytest -q -rf -p tests.aa4_suite_netblock --basetemp=.pytest-temp-19-full` (plan 19-09 Task 3, D19-38 single run) |
| **Estimated runtime** | DEMO-0 gate ~16 min (116 s + 837 s, Wave 8); full suite 776 s at 19-09 (measured 8.5-30 min in this tree) |

---

## Sampling Rate

- **After every task commit:** the task's own `<automated>` verify commands (per-file pytest and read-only `python -c` record checks)
- **After every plan wave:** the orchestrator's DEMO-0 gate above, run by the orchestrator itself, never taken from the executor's report
- **Phase close:** exactly one full-suite run (D19-38), 19-09 Task 3
- **Max feedback latency:** the DEMO-0 gate, ~16 min

---

## Per-Task Verification Map

Status basis: **Wave gate** = the orchestrator's own DEMO-0 gate, last run after Wave 8 at `87b4a3377e`
(14 + 1071 = 1085 passed, line-length 8 passed), covering every `tests/test_demo0_*.py` file and the
enforced-claim gate. **Full suite** = 19-09's single run, `3 failed, 2432 passed in 776.17s`.
**Executor verify** = the task's `<automated>` commands as run by its executor, with its SUMMARY
`Self-Check: PASSED`; **orch. re-run** marks verifies the orchestrator re-ran independently.

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---------|------|------|-------------|------------|-----------------|-----------|-------------------|-------------|--------|
| 19-01-01 | 01 | 1 | OUT-01, OUT-02, OUT-03, OUT-04, AUTH-01 | 19-01 register (10 rows) | seven inputs → summary → fifteen-section report, end to end | integration | 4 verifies incl. `tests/test_portfolio_enforced_claim_gate.py` | ✅ | ✅ green (Wave gate) |
| 19-01-02 | 01 | 1 | OUT-03, OUT-04 | 19-01 register | summary schema; a gate record no ruling can occupy | unit | `tests/test_demo0_summary_schema.py`, `tests/test_demo0_terminal_gate_no_ruling.py`, `tests/test_demo0_summary.py`, `tests/test_demo0_report.py` | ✅ | ✅ green (Wave gate) |
| 19-02-01 | 02 | 2 | AUTH-01 | 19-02 register (6 rows) | byte-exact AUTH-01 tracking edits | record check | `python -c` record verify | ✅ | ✅ green (executor verify; no code) |
| 19-02-02 | 02 | 2 | OUT-04 | 19-02 register | counter evidence audit against one written criterion | record check | `python -c` verify + pytest | ✅ | ✅ green (executor verify) |
| 19-02-03 | 02 | 2 | OUT-04 | 19-02 register | PUSHES/MERGES route | checkpoint:decision | — | — | ✅ performed (developer response recorded verbatim, `19-RECONCILIATION-DECISIONS.md` § 2, 17498a5ec0) |
| 19-03-01 | 03 | 3 | OUT-03, TEST-02 | 19-03 register (7 rows) | total state partition, disjoint coverage | unit | `tests/test_demo0_summary.py` | ✅ | ✅ green (Wave gate) |
| 19-03-02 | 03 | 3 | OUT-03, AUTH-01 | 19-03 register | per-key provenance; AUTH-01 re-measurement | unit | `tests/test_demo0_summary.py`, `tests/test_demo0_summary_schema.py` | ✅ | ✅ green (Wave gate) |
| 19-04-01 | 04 | 4 | OUT-04 | 19-04 register (7 rows) | audited counters; recorded departure | unit | `tests/test_demo0_summary.py`, `tests/test_aa4_suite_offline.py` | ✅ | ✅ green (Wave gate; `test_aa4_suite_offline.py` green in full suite) |
| 19-04-02 | 04 | 4 | OUT-04 | 19-04 register | mutation kills for every terminal-predicate conjunct | mutation | `tests/test_demo0_summary_mutation_kills.py` | ✅ | ✅ green (Wave gate) |
| 19-05-01 | 05 | 5 | OUT-01, OUT-02 | 19-05 register (7 rows) | fifteen sections, artifact inventory, citation resolver | integration | `python -c` verify + enforced gate | ✅ | ✅ green (Wave gate) — resolver confinement bypass, see CR-01 below |
| 19-05-02 | 05 | 5 | OUT-01, OUT-02 | 19-05 register | D19-04 checks with RED controls; round trip | unit | `tests/test_demo0_report.py` | ✅ | ✅ green (Wave gate) |
| 19-06-01 | 06 | 6 | TEST-02 | 19-06 register (5 rows) | refusal grid, observed RED first | unit | `tests/test_demo0_terminal_refusals.py` | ✅ | ✅ green (Wave gate) — `files: null` gap, see CR-02 below |
| 19-06-02 | 06 | 6 | TEST-02 | 19-06 register | refusal-branch mutation kills; § 14 arm mapping | mutation | `tests/test_demo0_summary_mutation_kills.py` | ✅ | ✅ green (Wave gate) — M19-23, M19-25 surviving, disclosed |
| 19-07-01 | 07 | 7 | TEST-01 | 19-07 register (4 rows) | seeded equivalence modulo a pinned allowlist | unit | `tests/test_demo0_terminal_determinism.py` | ✅ | ✅ green (Wave gate, 14 passed alone) |
| 19-07-02 | 07 | 7 | TEST-01 | 19-07 register | one pinned ordering rule; prior-artifact sweep on committed bytes | unit | `python -c` verify + enforced gate | ✅ | ✅ green (Wave gate) |
| 19-08-01 | 08 | 8 | TEST-03, OUT-04 | 19-08 register (6 rows) | D17-03/D17-02 close re-runs; regeneration comparison | record check | `--manifest-check`; T-19-50 `python -c` verify | ✅ | ✅ green (orch. re-run: `RECORD_AGREES True`, exit 0) |
| 19-08-02 | 08 | 8 | TEST-03 | 19-08 register | v2.1 node-ID survival; tests/ diff audit | unit + record check | `tests/test_demo0_suite_baseline_survival.py`; T-19-48 `python -c` verify | ✅ | ✅ green (Wave gate; orch. re-run `CLASSIFICATION_MATCH True`) — raw node-ID difference 1, see Manual-Only |
| 19-09-01 | 09 | 9 | TEST-03 | 19-09 register (9 rows) | pre-gate environment and pre-registered prediction | record check | Task 1 `python -c` verify | ✅ | ✅ green (executor verify; collected 2435 = orchestrator's pre-registered count) |
| 19-09-02 | 09 | 9 | TEST-03 | T-19-51, T-19-52 | removal only of developer-named directories | checkpoint:human-verify | — | — | ✅ performed (developer selection recorded verbatim, § F, 3d4f762585) |
| 19-09-03 | 09 | 9 | TEST-03 | T-19-53..56 | single full-suite run reconciled against D19-36 | integration | the full suite command; Task 3 `python -c` verify | ✅ | ❌ red — `3 failed, 2432 passed`; `D19_36_VERDICT: UNMET` (orch. re-run of the verify: exit 0, `VERDICT_CONSISTENT True`) |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

Existing infrastructure covers all phase requirements. No stubs or framework install were needed;
every plan's tests were created by its own tasks.

---

## Manual-Only Verifications

Each item below is a gap no new green test can close without either an implementation change after
the terminal gate or a second full-suite run, which D19-38 forbids. Routing these to manual-only was
the **orchestrator's choice** under the developer's standing instruction of 2026-09-14 to proceed
unattended, taking recommended options where possible. It is **not** a developer selection and
**not** a risk acceptance: each item stays open for the developer.

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| Full suite no less green than the v2.1 baseline (ROADMAP SC5, D19-36) | TEST-03 | 19-09's single run failed `tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository` on the unreadable-path accounting assertion. Every newly unreadable path is under `.pytest-temp-19-full/`, the run's own `--basetemp`, which is not gitignored; no key material was found. A second qualifying run is forbidden by D19-38 | Developer decision: whether to authorize a new governed run whose basetemp is gitignored (the `pyproject.toml` default `.pytest-temp` is), and under what record |
| Citation confinement to `generated/demo/` | OUT-02 | **CR-01** (`19-REVIEW.md`): `resolve_citation` splits on `/` only; `generated/demo/..\..\schemas\demo0_summary.schema.json#/title` resolves outside the directory (orchestrator reproduced 2026-09-14). A test for it would be RED against current code; the auditor may not modify implementation | Gap-closure plan after a developer decision: reject `\` and assert the resolved path stays under the citable root; add a backslash case to `test_a_citation_outside_the_citable_directory_is_refused` |
| Malformed evaluator-code manifest refused | TEST-02 | **CR-02** (`19-REVIEW.md`): `files: null` with `file_count: 0` passes the schema-less check, the required-field check and the contradiction check, while `files: []` is refused (orchestrator reproduced 2026-09-14). A test would be RED against current code | Gap-closure plan after a developer decision: treat `None` as empty in `_is_empty_value`; require `files` to be a list; regression test driving `load_summary_inputs` with `files: null` |
| Every v2.1 test node survives | TEST-03 | Raw v2.1-minus-live node-ID set is 1: `tests/test_aa4_evidence_contract.py:551` parametrizes with `str(Path(__file__).resolve())`, so one ID embeds its on-disk path. The function survives. Whether that satisfies "an empty result" is an adequacy judgement | Developer adequacy ruling; `.planning/WINDOWS.md` entry 1 is open for it |
| Removed-line classification in the tests/ diff audit | TEST-03 | T-19-60 (accepted): no test settles whether each of the 20 removed lines is a count, stem-set or narration widening | Read `19-CLOSE-MEASUREMENTS.md` § D and re-judge each `CLASSIFIED` line |
| Refusal branches reachable by mutation | TEST-02 | M19-23 and M19-25 remain `surviving`, recorded as schema-unreachable | Code inspection of the two branches against the schemas |

---

## Validation Sign-Off

- [x] All tasks have `<automated>` verify or are human checkpoints (19-02-03, 19-09-02)
- [x] Sampling continuity: no 3 consecutive tasks without automated verify
- [x] Wave 0 covers all MISSING references (none were missing)
- [x] No watch-mode flags
- [ ] Feedback latency: the DEMO-0 gate is ~16 min, not a fast loop
- [ ] `nyquist_compliant: true` — not set: TEST-03's full-suite criterion is unmet, and CR-01/CR-02 are uncovered by any green test

**Approval:** pending — developer. No agent approves this sign-off.

---

## Validation Audit 2026-09-14

| Metric | Count |
|--------|-------|
| Requirements audited | 8 (AUTH-01, OUT-01..04, TEST-01..03) |
| Gaps found | 3 (TEST-03 partial; OUT-02 CR-01 uncovered; TEST-02 CR-02 uncovered) |
| Resolved | 0 |
| Escalated to manual-only | 3 gaps, plus 3 standing adequacy items |
| Tests added by this audit | 0 |
