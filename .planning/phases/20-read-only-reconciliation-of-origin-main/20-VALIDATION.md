---
phase: "20"
slug: "read-only-reconciliation-of-origin-main"
# status lifecycle: draft (seeded by plan-phase) → validated (set by validate-phase §6)
# audit-milestone §5.5 distinguishes NOT-VALIDATED (draft) from PARTIAL (validated + nyquist_compliant: false) (#2117)
status: draft
nyquist_compliant: false
wave_0_complete: false
created: "2026-09-15"
---

# Phase 20 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest 8.x (`pyproject.toml` dev extra `pytest>=8,<9`) |
| **Config file** | `pyproject.toml` `[tool.pytest.ini_options]` (`testpaths = ["tests"]`, `addopts = "--basetemp=.pytest-temp"`, gitignored at `.gitignore:9`) |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_<module>.py` |
| **Full suite command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock` (background it: 8.5–30 min; belongs to the orchestrator's verification step, not to any Phase 20 plan) |
| **Estimated runtime** | quick ~30–90 seconds per file; the DEMO-0 regression (`tests/test_demo0_*.py`) 10–15 min, always backgrounded; full suite 510–1800 seconds |
| **Never** | `--basetemp=.pytest-temp-20` (not gitignored — it breaks the credential sweep); two pytest processes at once in this tree; judging pass or fail from a piped exit code |

---

## Sampling Rate

- **After every task commit:** the quick run command scoped to the test file(s) that task added or touched
- **After any `src/hayes_verify/demo1a_*.py` add or edit:** `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_*.py tests/test_portfolio_enforced_claim_gate.py`, backgrounded (discovery-token and activation-fact hazards)
- **After every plan wave:** `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_*.py`, backgrounded, plus `./.venv/Scripts/python.exe -m pytest -q tests/test_lint_line_length_regression.py` after staging
- **Before `/gsd-verify-work`:** full suite green (backgrounded; one process only)
- **Max feedback latency:** 60 seconds for per-task runs; longer runs are backgrounded with output captured outside the repository

---

## Per-Task Verification Map

Task IDs are `<plan>-<task>`. Status is set by the executor.

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---------|------|------|-------------|------------|-----------------|-----------|-------------------|-------------|--------|
| 20-01-1 | 20-01 | 1 | RECON-01, RECON-02 | T-20-05 / T-20-06 | Population pinned `==` 289 (282 A, 7 M) and presence classes derived with CRLF→LF normalisation | tracer CLI | `./.venv/Scripts/python.exe -m hayes_verify.demo1a_reconciliation --summary-only` | ❌ W0 (created by 20-01-1) | ⬜ pending |
| 20-01-2 | 20-01 | 1 | RECON-02 | T-20-01 / T-20-02 / T-20-04 | Allowlist `==` four verbs; twelve forbidden verbs raise before subprocess; no ref-name or short-SHA argv | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_git_reader.py` | ❌ W0 (created by 20-01-2) | ⬜ pending |
| 20-01-2 | 20-01 | 1 | RECON-01 | T-20-05 / T-20-07 / T-20-09 / T-20-10 / T-20-11 | Counts pinned; origin blob classified, not the twin; no twin digest in the record; discovery unperturbed; fresh-build equality | unit + structural | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_reconciliation.py` | ❌ W0 (created by 20-01-2) | ⬜ pending |
| 20-02-1 | 20-02 | 2 | RECON-01 | T-20-15 / T-20-16 / T-20-19 | Schema rejects a judgement missing rationale, citation or clause, the fifth state as judged, and a claim of developer review | schema negative controls | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_reconciliation_schema.py` | ❌ W0 (created by 20-02-1) | ⬜ pending |
| 20-02-1 | 20-02 | 2 | RECON-01 | T-20-14 / T-20-17 / T-20-18 | Origin status never authority; reuse refused for first-party or subprocess imports; citations resolve | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_reconciliation.py` | ❌ W0 | ⬜ pending |
| 20-02-2 | 20-02 | 2 | RECON-01 | T-20-13 / T-20-20 | M20-01..M20-16 killed, including the CRLF normalisation mutant (38/10 → 14/34) | mutation | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_reconciliation_mutation_kills.py` | ❌ W0 (created by 20-02-2) | ⬜ pending |
| 20-02-3 | 20-02 | 2 | RECON-01 | T-20-21 | RECON-01 and ROADMAP criterion 1 name five states; line endings preserved; checkbox unticked | raw-byte gate | the Task 3 one-liner in `20-02-PLAN.md` (`REQ_NEW`, `REQ_AMEND`, `UNTICKED`, `REQ_CR`, `RM_NEW`, `RM_AMEND`, `LONE_CR`, `LONE_LF`, `RM_OLD`) | ✅ (files exist) | ⬜ pending |
| 20-03-1 | 20-03 | 3 | RECON-02 | T-20-24 / T-20-25 / T-20-26 | Three evidence layers hold live; each observed red on a synthetic or throwaway violation; a missing reflog is red | unit + RED controls | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_readonly_proof.py` | ❌ W0 (created by 20-03-1) | ⬜ pending |
| 20-03-2 | 20-03 | 3 | RECON-02 | T-20-27 / T-20-30 | The record carries the proof, its coverage and the five unprovable cases; no reflog identity | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_readonly_proof.py tests/test_demo1a_reconciliation.py` | ❌ W0 | ⬜ pending |
| 20-03-3 | 20-03 | 3 | RECON-02 | T-20-31 | No Phase 20 plan, SUMMARY or demo1a test carries an unbound interpreter (T-1-28) | text sweep | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_phase_governance.py` | ❌ W0 (created by 20-03-3) | ⬜ pending |
| 20-04-1 | 20-04 | 4 | RECON-03 | T-20-36 / T-20-37 / T-20-38 / T-20-39 / T-20-40 / T-20-41 | Adoption set empty and enforced; wrong blob, unregistered header, unregistered byte copy, non-`demo1a_` destination, missing test and non-reusable source each refused | unit + RED control | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_adoption_manifest.py` | ❌ W0 (created by 20-04-1) | ⬜ pending |
| 20-04-2 | 20-04 | 4 | RECON-03 | T-20-42 / T-20-43 / T-20-44 | 46/34 read from the pinned origin blob, labelled non-authoritative beside 0 of 80, never worded as a correction | unit + text guard | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_capability_figures.py` | ❌ W0 (created by 20-04-2) | ⬜ pending |
| 20-05-1 | 20-05 | 5 | RECON-04 | T-20-49 / T-20-50 / T-20-51 | Ten DEMO-0 artifacts byte-unchanged against `v3.0` and literal blob ids; per-file raw CR pins; one-byte and line-ending changes observed red | unit + RED controls | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_demo0_byte_unchanged.py` | ❌ W0 (created by 20-05-1) | ⬜ pending |
| 20-05-2 | 20-05 | 5 | RECON-04 | T-20-52 / T-20-53 | The scope limitation is read from DEMO-0's committed record and discloses without re-opening | unit + text guard | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_demo0_byte_unchanged.py` | ❌ W0 | ⬜ pending |
| 20-05-3 | 20-05 | 5 | RECON-01 | T-20-55 | The markdown equals a fresh render and carries every population path once | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_reconciliation_markdown.py` | ❌ W0 (created by 20-05-3) | ⬜ pending |
| 20-06-1 | 20-06 | 6 | RECON-01 | T-20-58 | 11 onboarding modules judged; no reuse where an import rewrite or subprocess call rules it out | CLI refusal + one-liner | `./.venv/Scripts/python.exe -m hayes_verify.demo1a_reconciliation` then the Task 1 group one-liner | ❌ W0 | ⬜ pending |
| 20-06-2 | 20-06 | 6 | RECON-01 | T-20-59 | 22 onboarding tests and schemas judged; named-group rationales individual (unique, ≥80 chars) | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_reconciliation.py` | ❌ W0 | ⬜ pending |
| 20-07-1 | 20-07 | 7 | RECON-01 | T-20-66 | 14 evaluator code rows judged; every divergent-row rationale quotes an identifier present in its origin blob | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_reconciliation.py` | ❌ W0 | ⬜ pending |
| 20-07-2 | 20-07 | 7 | RECON-01 | T-20-67 | 16 registry rows judged; no candidate or draft registry resolves to reuse or adapt; v1_5's tracked twin cited, not trusted | one-liner gate | the Task 2 one-liner (`BLOCKED_RULE_ROWS 10`, `FINAL_REUSE_OR_ADAPT []`, `V15_COUNTERPART True`) | ❌ W0 | ⬜ pending |
| 20-08-1 | 20-08 | 8 | RECON-01 | T-20-73 / T-20-74 | issued_002's stale status recorded verbatim, labelled non-authoritative, with the governing expired record cited beside it | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_reconciliation.py` | ❌ W0 | ⬜ pending |
| 20-08-2 | 20-08 | 8 | RECON-01 | T-20-75 / T-20-77 | 11 certifications judged and blocked; all 101 named-group rows judged | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_reconciliation.py` | ❌ W0 | ⬜ pending |
| 20-09-1 | 20-09 | 9 | RECON-01 | T-20-83 / T-20-84 / T-20-85 | 34 other rows judged from origin blobs; no collision rationale describes this branch's file; protected files untouched | unit + git gate | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_reconciliation.py` and `git diff --quiet -- src/hayes_verify/aa4_live_runtime.py … .gitignore` | ❌ W0 | ⬜ pending |
| 20-09-2 | 20-09 | 9 | RECON-01 | T-20-86 / T-20-87 | 29 scripts judged; the 8 divergent scripts individually authored with origin identifiers | one-liner gate | the Task 2 one-liner (`ROWS 29`, `DIVERGENT_JUDGED 8`, `TOTAL_JUDGED 164`) | ❌ W0 | ⬜ pending |
| 20-10-1 | 20-10 | 10 | RECON-01 | T-20-93 / T-20-94 | 125 generated rows judged; record reaches 289 judged and COMPLETE | one-liner gate | the Task 1 one-liner (`ROWS 125`, `TOTAL_JUDGED 289`, `STATUS COMPLETE`) | ❌ W0 | ⬜ pending |
| 20-10-2 | 20-10 | 10 | RECON-01..04 | T-20-90 / T-20-91 / T-20-92 | Completion pinned with a non-vacuity leg; counts tally; every requirement mapped to a passing named check | unit + close record | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_*.py` (backgrounded) | ❌ W0 | ⬜ pending |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

Every file below is created by the plan named beside it; no plan verifies against a file that does not
yet exist at its own wave.

- [ ] `src/hayes_verify/demo1a_git_reader.py`, `src/hayes_verify/demo1a_reconciliation.py`, `schemas/demo1a_reconciliation_record.schema.json`, `docs/demo1a/DEMO_1A_POPULATION_GROUPS.json` — plan 20-01 Task 1
- [ ] `tests/test_demo1a_git_reader.py`, `tests/test_demo1a_reconciliation.py`, `docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json` — plan 20-01 Task 2
- [ ] `tests/test_demo1a_reconciliation_schema.py`, `20-RED-OBSERVATIONS.md` — plan 20-02 Task 1
- [ ] `tests/test_demo1a_reconciliation_mutation_kills.py`, `20-MUTATION-LEDGER.md` — plan 20-02 Task 2
- [ ] `src/hayes_verify/demo1a_readonly_proof.py`, `tests/test_demo1a_readonly_proof.py` — plan 20-03 Task 1
- [ ] `docs/demo1a/DEMO_1A_RECONCILIATION_NARRATIVE.json` — plan 20-03 Task 2
- [ ] `tests/test_demo1a_phase_governance.py` — plan 20-03 Task 3
- [ ] `src/hayes_verify/demo1a_adoption_manifest.py`, `schemas/demo1a_adoption_manifest.schema.json`, `docs/demo1a/DEMO_1A_ADOPTION_MANIFEST.json`, `tests/test_demo1a_adoption_manifest.py` — plan 20-04 Task 1
- [ ] `tests/test_demo1a_capability_figures.py` — plan 20-04 Task 2
- [ ] `tests/test_demo1a_demo0_byte_unchanged.py` — plan 20-05 Task 1
- [ ] `docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.md`, `tests/test_demo1a_reconciliation_markdown.py` — plan 20-05 Task 3
- [ ] `docs/demo1a/judgements/*.json` — plan 20-01 Task 1 (the example slice) and plans 20-06..20-10
- [ ] `20-CLOSE-MEASUREMENTS.md` — plan 20-10 Task 2
- No framework install is needed: pytest and `jsonschema>=4.23,<5` are already present, and this phase adds no dependency.

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| Whether each judged technical state is substantively right against the DEMO-1 charter | RECON-01 | "Usable against the charter" is a judgement, not a mechanical property (D20-07). The schema, the consistency refusals, the individuality check and the origin-identifier check constrain the form and the evidence, never the conclusion | The developer reviews the reconciliation findings at Phase 21's blocking contracts review (ROADMAP Phase 21 criterion 5), reading `docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.md` § 7 for the five named groups against `.planning/v4.0-MILESTONE-START-RULINGS.md`. The record carries the schema const `AGENT_AUTHORED_NOT_REVIEWED_BY_DEVELOPER` until then; no agent may record a ruling (CLAUDE.md § Human checkpoints) |

---

## Validation Sign-Off

- [ ] All tasks have `<automated>` verify or Wave 0 dependencies
- [ ] Sampling continuity: no 3 consecutive tasks without automated verify
- [ ] Wave 0 covers all MISSING references
- [ ] No watch-mode flags
- [ ] Feedback latency < 60s (longer runs backgrounded, per § Test Infrastructure)
- [ ] `nyquist_compliant: true` set in frontmatter

**Approval:** pending
</content>
