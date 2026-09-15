---
phase: "19"
slug: "outputs-tooling-guarantees-the-terminal-gate"
# status lifecycle: draft (seeded by plan-phase) → validated (set by validate-phase §6)
# audit-milestone §5.5 distinguishes NOT-VALIDATED (draft) from PARTIAL (validated + nyquist_compliant: false) (#2117)
status: validated
nyquist_compliant: false
wave_0_complete: true
created: "2026-09-13"
validated: "2026-09-15"
---

# Phase 19 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution. Filled by
> `/gsd-validate-phase 19` on 2026-09-14 (State A: the planning-time file was still the unfilled
> template). Every status below cites the run that measured it. Re-audited 2026-09-15 (State A) after
> gap-closure plans 19-10..19-13.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest, run only through the repository interpreter `./.venv/Scripts/python.exe` (never bare `python`, CLAUDE.md T-1-28) |
| **Config file** | `pyproject.toml` `[tool.pytest.ini_options]`: `testpaths = ["tests"]`, `addopts = "--basetemp=.pytest-temp"` (the gitignored basetemp) |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock <file>` -- no `--basetemp` from the gap closure on (orchestrator choice at gap planning, 2026-09-15; the pyproject default `.pytest-temp` is gitignored). Waves 1-9 used `--basetemp=.pytest-temp-19` |
| **Phase gate command** | the DEMO-0 set: `tests/test_demo0_*.py` + `tests/test_portfolio_enforced_claim_gate.py`, run as two passes (determinism file alone, then the rest), then `tests/test_lint_line_length_regression.py` |
| **Full suite command** | `./.venv/Scripts/python.exe -m pytest -q -rf -p tests.aa4_suite_netblock` (plan 19-13 Task 3, run 2, no `--basetemp`, under D19-38 as amended by the developer 2026-09-15). 19-09 Task 3's run used `--basetemp=.pytest-temp-19-full` |
| **Estimated runtime** | DEMO-0 gate ~13 min (86 s + 671 s at `0e71aa447e`); full suite 776 s at 19-09 and 927 s at 19-13 run 2 (measured 8.5-30 min in this tree) |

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
**Gap gate** = the orchestrator's DEMO-0 gate after 19-11 at `0e71aa447e` (14 passed; 1119 passed, 14
deselected; line-length 8 passed), matched by 19-12 § J at `b9976b4b04`. **Run 2** = 19-13's single
qualifying run, `2 failed, 2481 passed in 927.23s`, `R2_D19_36_VERDICT: MET`.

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
| 19-05-01 | 05 | 5 | OUT-01, OUT-02 | 19-05 register (7 rows) | fifteen sections, artifact inventory, citation resolver | integration | `python -c` verify + enforced gate | ✅ | ✅ green (Wave gate) — CR-01 closed by 19-11 (rows 19-11-01/02); residual GC-WR-01/02 carried, see Manual-Only |
| 19-05-02 | 05 | 5 | OUT-01, OUT-02 | 19-05 register | D19-04 checks with RED controls; round trip | unit | `tests/test_demo0_report.py` | ✅ | ✅ green (Wave gate) |
| 19-06-01 | 06 | 6 | TEST-02 | 19-06 register (5 rows) | refusal grid, observed RED first | unit | `tests/test_demo0_terminal_refusals.py` | ✅ | ✅ green (Wave gate) — CR-02 closed by 19-10 (rows 19-10-01/02); residual GC-WR-03 carried, see Manual-Only |
| 19-06-02 | 06 | 6 | TEST-02 | 19-06 register | refusal-branch mutation kills; § 14 arm mapping | mutation | `tests/test_demo0_summary_mutation_kills.py` | ✅ | ✅ green (Wave gate) — M19-23, M19-25 surviving, disclosed |
| 19-07-01 | 07 | 7 | TEST-01 | 19-07 register (4 rows) | seeded equivalence modulo a pinned allowlist | unit | `tests/test_demo0_terminal_determinism.py` | ✅ | ✅ green (Wave gate, 14 passed alone) |
| 19-07-02 | 07 | 7 | TEST-01 | 19-07 register | one pinned ordering rule; prior-artifact sweep on committed bytes | unit | `python -c` verify + enforced gate | ✅ | ✅ green (Wave gate) |
| 19-08-01 | 08 | 8 | TEST-03, OUT-04 | 19-08 register (6 rows) | D17-03/D17-02 close re-runs; regeneration comparison | record check | `--manifest-check`; T-19-50 `python -c` verify | ✅ | ✅ green (orch. re-run: `RECORD_AGREES True`, exit 0) |
| 19-08-02 | 08 | 8 | TEST-03 | 19-08 register | v2.1 node-ID survival; tests/ diff audit | unit + record check | `tests/test_demo0_suite_baseline_survival.py`; T-19-48 `python -c` verify | ✅ | ✅ green (Wave gate; orch. re-run `CLASSIFICATION_MATCH True`) — raw node-ID difference 1, see Manual-Only |
| 19-09-01 | 09 | 9 | TEST-03 | 19-09 register (9 rows) | pre-gate environment and pre-registered prediction | record check | Task 1 `python -c` verify | ✅ | ✅ green (executor verify; collected 2435 = orchestrator's pre-registered count) |
| 19-09-02 | 09 | 9 | TEST-03 | T-19-51, T-19-52 | removal only of developer-named directories | checkpoint:human-verify | — | — | ✅ performed (developer selection recorded verbatim, § F, 3d4f762585) |
| 19-09-03 | 09 | 9 | TEST-03 | T-19-53..56 | single full-suite run reconciled against D19-36 | integration | the full suite command; Task 3 `python -c` verify | ✅ | ❌ red — `3 failed, 2432 passed`; `D19_36_VERDICT: UNMET` (orch. re-run of the verify: exit 0, `VERDICT_CONSISTENT True`); run 2 recorded beside it in row 19-13-03, § H's verdict unchanged |
| 19-10-01 | 10 | 1 (gap) | TEST-02 | T-19-62..65 | CR-02: a present null at any of 31 required-field pointers and a non-list manifest `files` refused, observed RED first (32 failed, 104 passed) | unit | `tests/test_demo0_terminal_refusals.py` (37 new nodes; 136 total) | ✅ | ✅ green (orch. gate at 0e71aa447e: 14 + 1119 passed; orch. reproduced files=None and files=str refused, latest_tag=None accepted) |
| 19-10-02 | 10 | 1 (gap) | TEST-02 | T-19-66..68 | M19-32..34 kill the null check, the non-list check and the null-permitted exception | mutation | `tests/test_demo0_summary_mutation_kills.py` | ✅ | ✅ green (orch. gate at 0e71aa447e) |
| 19-11-01 | 11 | 2 (gap) | OUT-02 | T-19-69..71, T-19-73, T-19-74 | CR-01: backslash and resolved-path (junction) citations refused before any read, observed RED first (5 failed, 30 passed) | unit | `tests/test_demo0_report.py` (6 new nodes; 35 total) | ✅ | ✅ green (orch. gate at 0e71aa447e; orch. reproduced six escaping citations and an orchestrator-built junction refused) |
| 19-11-02 | 11 | 2 (gap) | OUT-02 | T-19-72 | M19-35, M19-36 kill the separator rule and the confinement check | mutation | `tests/test_demo0_summary_mutation_kills.py` | ✅ | ✅ green (orch. gate at 0e71aa447e) |
| 19-12-01 | 12 | 3 (gap) | TEST-03 | T-19-76, T-19-77, T-19-80 | Phase 17 re-runs, source surface, fresh-build comparison after the fixes | record check | `--manifest-check`; Task 1 `python -c` verifies | ✅ | ✅ green (orch. re-run: record verify exit 0; MATCH; GAP_REGENERATED no) |
| 19-12-02 | 12 | 3 (gap) | TEST-03 | T-19-78, T-19-79 | DEMO-0 gate at the fixed HEAD recorded leg by leg | integration + record check | § J three legs; Task 2 `python -c` verify | ✅ | ✅ green (orch. re-run of the verify exit 0: 14; 1119, 14 deselected; 8 at b9976b4b04) |
| 19-13-01 | 13 | 4 (gap) | TEST-03 | T-19-85, T-19-87, T-19-89 | run 2 pre-gate environment and pre-registered prediction | record check | Task 1 `python -c` verifies | ✅ | ✅ green (orch. re-run exit 0; collected 2483 = orchestrator's pre-registered count) |
| 19-13-02 | 13 | 4 (gap) | TEST-03 | T-19-81, T-19-82 | removal only of developer-named directories | checkpoint:human-verify | — | — | ✅ performed (developer selections recorded verbatim, § L, 9f94c5c7eb) |
| 19-13-03 | 13 | 4 (gap) | TEST-03 | T-19-83, T-19-84, T-19-86, T-19-88, T-19-90, T-19-91 | single qualifying run 2 reconciled against D19-36 | integration | the full suite command without `--basetemp`; Task 3 `python -c` verifies | ✅ | ✅ green — `2 failed, 2481 passed in 927.23s`, both failures the accepted residual; `R2_D19_36_VERDICT: MET` (orch. re-run of both verifies exit 0, verdict recomputed from the output file) |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

Existing infrastructure covers all phase requirements. No stubs or framework install were needed;
every plan's tests were created by its own tasks.

---

## Manual-Only Verifications

Each item below was, on 2026-09-14, a gap no new green test could close without either an
implementation change after the terminal gate or a second full-suite run, which D19-38 then forbade.
Routing these to manual-only was the **orchestrator's choice** under the developer's standing
instruction of 2026-09-14 to proceed unattended, taking recommended options where possible. It is
**not** a developer selection and **not** a risk acceptance. The 2026-09-15 re-audit marks items
resolved only by a cited run or a verbatim developer selection; the rest stay open for the developer.

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| Full suite no less green than the v2.1 baseline (ROADMAP SC5, D19-36) | TEST-03 | 19-09's single run failed `tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository` on the unreadable-path accounting assertion. Every newly unreadable path is under `.pytest-temp-19-full/`, the run's own `--basetemp`, which is not gitignored; no key material was found. A second qualifying run is forbidden by D19-38 | **Resolved 2026-09-15** by the developer's selection "One new governed run (Recommended)" (`19-CHECKPOINT-DEMO0-REVIEW.md` Q3) and 19-13's run 2: `2 failed, 2481 passed in 927.23s`, both failures the accepted residual, `R2_D19_36_VERDICT: MET` (§ N; orch. re-run of both verifies exit 0) |
| Citation confinement to `generated/demo/` | OUT-02 | **CR-01** (`19-REVIEW.md`): `resolve_citation` splits on `/` only; `generated/demo/..\..\schemas\demo0_summary.schema.json#/title` resolves outside the directory (orchestrator reproduced 2026-09-14). A test for it would be RED against current code; the auditor may not modify implementation | **Resolved 2026-09-15** by 19-11 (rows 19-11-01/02): backslash and resolved-path confinement, RED-first, M19-35/36; green in the gap gate and run 2. Residual GC-WR-01/02, see below |
| Malformed evaluator-code manifest refused | TEST-02 | **CR-02** (`19-REVIEW.md`): `files: null` with `file_count: 0` passes the schema-less check, the required-field check and the contradiction check, while `files: []` is refused (orchestrator reproduced 2026-09-14). A test would be RED against current code | **Resolved 2026-09-15** by 19-10 (rows 19-10-01/02): null at 31 pointers and non-list `files` refused, RED-first, M19-32..34; green in the gap gate and run 2. Residual GC-WR-03, see below |
| Every v2.1 test node survives | TEST-03 | Raw v2.1-minus-live node-ID set is 1: `tests/test_aa4_evidence_contract.py:551` parametrizes with `str(Path(__file__).resolve())`, so one ID embeds its on-disk path. The function survives. Whether that satisfies "an empty result" is an adequacy judgement | **Ruled 2026-09-15**: developer selection "Pass: it survives (Recommended)" (`19-CHECKPOINT-DEMO0-REVIEW.md` Q4); `.planning/WINDOWS.md` entry 1 waived with that ruling as its reason |
| Removed-line classification in the tests/ diff audit | TEST-03 | T-19-60 (accepted): no test settles whether each of the 20 removed lines is a count, stem-set or narration widening | Read `19-CLOSE-MEASUREMENTS.md` § D and re-judge each `CLASSIFIED` line |
| Refusal branches reachable by mutation | TEST-02 | M19-23 and M19-25 remain `surviving`, recorded as schema-unreachable | Code inspection of the two branches against the schemas |
| Citation confinement is case-exact | OUT-02 | **GC-WR-01** (`19-REVIEW-GAPCLOSURE.md`): `.parents` membership compares case-insensitively; a junction into a case-variant `generated/DEMO` in a case-sensitive directory resolves outside `generated/demo/` (orchestrator reproduced 2026-09-15). No green test covers it | Carried as disclosed debt by developer selection "Carry as disclosed debt (Recommended)" (`19-CHECKPOINT-GAPCLOSURE-REVIEW.md` Q1); a later fix compares resolved paths case-exactly |
| A symlink cycle is refused, not raised | OUT-02 | **GC-WR-02**: `Path.resolve()` raises `RuntimeError` on a cycle and it escapes `resolve_citation` (fails closed, nothing written; orchestrator reproduced) | Carried as disclosed debt by the same selection (Q1); a later fix also catches `RuntimeError` |
| Nested nulls in the evaluator-code manifest refused | TEST-02 | **GC-WR-03**: nulls below the declared pointers of the schema-less manifest are accepted; `size_bytes: null` yields a silent `MATCH` | Carried as disclosed debt by developer selection "Carry as disclosed debt (Recommended)" (`19-CHECKPOINT-GAPCLOSURE-REVIEW.md` Q2) |

---

## Validation Sign-Off

- [x] All tasks have `<automated>` verify or are human checkpoints (19-02-03, 19-09-02)
- [x] Sampling continuity: no 3 consecutive tasks without automated verify
- [x] Wave 0 covers all MISSING references (none were missing)
- [x] No watch-mode flags
- [ ] Feedback latency: the DEMO-0 gate is ~16 min, not a fast loop
- [ ] `nyquist_compliant: true` — not set: TEST-03's full-suite criterion is now met (run 2) and CR-01/CR-02 are covered by green tests, but GC-WR-01, GC-WR-02 and GC-WR-03 are known behaviours no green test covers (carried as disclosed debt by developer selection)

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

## Validation Audit 2026-09-15

| Metric | Count |
|--------|-------|
| Requirements audited | 8 (AUTH-01, OUT-01..04, TEST-01..03); gap-closure tasks 19-10-01..19-13-03 added (9 rows) |
| Gaps found | 3 carried from 2026-09-14, plus 3 new residuals from the gap-closure re-review (GC-WR-01..03) |
| Resolved | 3 (TEST-03 full suite by run 2; OUT-02 CR-01 by 19-11; TEST-02 CR-02 by 19-10), plus 1 adequacy item ruled (node-ID difference, Q4) |
| Escalated to manual-only | 3 new (GC-WR-01..03, carried as disclosed debt by developer selection); 2 standing items unchanged (T-19-60 removed-line classification; M19-23/M19-25 surviving) |
| Tests added by this audit | 0 (the gap-closure plans added the tests; no nyquist auditor was spawned because no requirement lacked an automated command) |
