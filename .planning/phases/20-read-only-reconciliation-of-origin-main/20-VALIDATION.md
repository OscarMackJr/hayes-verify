---
phase: "20"
slug: "read-only-reconciliation-of-origin-main"
# status lifecycle: draft (seeded by plan-phase) → validated (set by validate-phase §6)
# audit-milestone §5.5 distinguishes NOT-VALIDATED (draft) from PARTIAL (validated + nyquist_compliant: false) (#2117)
status: validated
nyquist_compliant: true
wave_0_complete: true
created: "2026-09-15"
validated: "2026-09-16"
revalidated: "2026-09-16"
# nyquist_compliant was false on two independent grounds. Both are now closed, and the five exit
# conditions this document itself enumerated (§ Sampling Adequacy) are each met:
#   (1) SECURITY BLOCKED at threats_open: 2 -> CLOSED. 20-SECURITY.md re-audit: threats_open 0 of 150.
#   (2) 140 of 289 rows reached by no authoring-quality assertion -> CLOSED by plan 20-14's
#       every_row_rationale_problems, which reaches all 289 judged rows with no group filter and was
#       observed RED against a planted duplicate and a planted short rationale before being trusted.
#   (3) final_state_counts pinned == its five literals (plan 20-14), re-derived from the rows
#       themselves by _final_state_tally rather than read back from the stored root field.
#   (4) the five one-liner rows re-cited to shipped node ids and the mutation row's 16 corrected to
#       11 (plan 20-16).
#   (5) the map executed against a real run: 371 passed in 394.60s, 0 failed, all ten
#       tests/test_demo1a_*.py files, run by the orchestrator on 2026-09-16 -- NOT cited from § E
#       or from any SUMMARY. Closing F-1 by citing a record would have reproduced F-1.
# See § Validation Audit 2026-09-16 (re-validation) at the end of this document.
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

**Observed, from `20-CLOSE-MEASUREMENTS.md` § E** (recorded fact, not re-executed by this audit):
the ten `tests/test_demo1a_*.py` 304 passed in 626.69s; the DEMO-0 regression plus the portfolio
claim gate 1133 passed in 1367.03s; the line-length regression gate 8 passed in 1.83s. Each was
redirected to a file outside this repository and judged from pytest's own summary line, never
from a piped exit code. One pytest process ran at a time throughout.

---

## Per-Task Verification Map

Task IDs are `<plan>-<task>`. Status is set by the executor.

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---------|------|------|-------------|------------|-----------------|-----------|-------------------|-------------|--------|
| 20-01-1 | 20-01 | 1 | RECON-01, RECON-02 | T-20-05 / T-20-06 | Population pinned `==` 289 (282 A, 7 M) and presence classes derived with CRLF→LF normalisation | tracer CLI | `./.venv/Scripts/python.exe -m hayes_verify.demo1a_reconciliation --summary-only` | ✅ | ✅ green (§ E) |
| 20-01-2 | 20-01 | 1 | RECON-02 | T-20-01 / T-20-02 / T-20-04 | Allowlist `==` four verbs; twelve forbidden verbs raise before subprocess; no ref-name or short-SHA argv | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_git_reader.py` | ✅ | ✅ green (§ E) |
| 20-01-2 | 20-01 | 1 | RECON-01 | T-20-05 / T-20-07 / T-20-09 / T-20-10 / T-20-11 | Counts pinned; origin blob classified, not the twin; no twin digest in the record; discovery unperturbed; fresh-build equality | unit + structural | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_reconciliation.py` | ✅ | ✅ green (§ E) |
| 20-02-1 | 20-02 | 2 | RECON-01 | T-20-15 / T-20-16 / T-20-19 | Schema rejects a judgement missing rationale, citation or clause, the fifth state as judged, and a claim of developer review | schema negative controls | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_reconciliation_schema.py` | ✅ | ✅ green (§ E) |
| 20-02-1 | 20-02 | 2 | RECON-01 | T-20-14 / T-20-17 / T-20-18 | Origin status never authority; reuse refused for first-party or subprocess imports; citations resolve | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_reconciliation.py` | ✅ | ✅ green (§ E) |
| 20-02-2 | 20-02 | 2 | RECON-01 | T-20-13 / T-20-20 | M20-06..M20-16 killed (11 of the 16 declared), including the CRLF normalisation mutant (38/10 → 14/34). M20-01..M20-05 are `kind: input` and kill nothing -- both sides of the assertion come from the same `_MUTANTS` tuple | mutation | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_reconciliation_mutation_kills.py` | ✅ | ✅ green (§ E) |
| 20-02-3 | 20-02 | 2 | RECON-01 | T-20-21 | RECON-01 and ROADMAP criterion 1 name five states; line endings preserved; checkbox unticked | raw-byte gate + text + schema | Interpreter half: `tests/test_demo1a_phase_governance.py::test_no_phase_twenty_document_or_test_invokes_a_bare_python`. Five-state half: `REQUIREMENTS.md`'s RECON-01 text plus `tests/test_demo1a_reconciliation_schema.py::test_the_fifth_state_cannot_be_judged_as_a_technical_state`. Line-ending half: covered by a written record only (this document's own raw-byte measurements at each edit) -- no shipped test reaches it, and this cell says so rather than citing the Task 3 one-liner | ✅ | ✅ green (re-cited 20-16) |
| 20-03-1 | 20-03 | 3 | RECON-02 | T-20-24 / T-20-25 / T-20-26 | Three evidence layers hold live; each observed red on a synthetic or throwaway violation; a missing reflog is red | unit + RED controls | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_readonly_proof.py` | ✅ | ✅ green (§ E) |
| 20-03-2 | 20-03 | 3 | RECON-02 | T-20-27 / T-20-30 | The record carries the proof, its coverage and the five unprovable cases; no reflog identity | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_readonly_proof.py tests/test_demo1a_reconciliation.py` | ✅ | ✅ green (§ E) |
| 20-03-3 | 20-03 | 3 | RECON-02 | T-20-31 | No Phase 20 plan, SUMMARY or demo1a test carries an unbound interpreter (T-1-28) | text sweep | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_phase_governance.py` | ✅ | ✅ green (§ E) |
| 20-04-1 | 20-04 | 4 | RECON-03 | T-20-36 / T-20-37 / T-20-38 / T-20-39 / T-20-40 / T-20-41 | Adoption set empty and enforced; wrong blob, unregistered header, unregistered byte copy, non-`demo1a_` destination, missing test and non-reusable source each refused | unit + RED control | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_adoption_manifest.py` | ✅ | ✅ green (§ E) |
| 20-04-2 | 20-04 | 4 | RECON-03 | T-20-42 / T-20-43 / T-20-44 | 46/34 read from the pinned origin blob, labelled non-authoritative beside 0 of 80, never worded as a correction | unit + text guard | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_capability_figures.py` | ✅ | ✅ green (§ E) |
| 20-05-1 | 20-05 | 5 | RECON-04 | T-20-49 / T-20-50 / T-20-51 | Ten DEMO-0 artifacts byte-unchanged against `v3.0` and literal blob ids; per-file raw CR pins; one-byte and line-ending changes observed red | unit + RED controls | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_demo0_byte_unchanged.py` | ✅ | ✅ green (§ E) |
| 20-05-2 | 20-05 | 5 | RECON-04 | T-20-52 / T-20-53 | The scope limitation is read from DEMO-0's committed record and discloses without re-opening | unit + text guard | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_demo0_byte_unchanged.py` | ✅ | ✅ green (§ E) |
| 20-05-3 | 20-05 | 5 | RECON-01 | T-20-55 | The markdown equals a fresh render and carries every population path once | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_reconciliation_markdown.py` | ✅ | ✅ green (§ E) |
| 20-06-1 | 20-06 | 6 | RECON-01 | T-20-58 | 11 onboarding modules judged; no reuse where an import rewrite or subprocess call rules it out | unit | `tests/test_demo1a_reconciliation.py::test_the_group_counts_are_the_pinned_measurement` (`onboarding-module: 11`, substantively covering the Task 1 one-liner's `GROUP 11`) | ✅ | ✅ green (re-cited 20-16) |
| 20-06-2 | 20-06 | 6 | RECON-01 | T-20-59 | 22 onboarding tests and schemas judged; named-group rationales individual (unique, ≥80 chars) | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_reconciliation.py` | ✅ | ✅ green (§ E) |
| 20-07-1 | 20-07 | 7 | RECON-01 | T-20-66 | 14 evaluator code rows judged; every divergent-row rationale quotes an identifier present in its origin blob | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_reconciliation.py` | ✅ | ✅ green (§ E) |
| 20-07-2 | 20-07 | 7 | RECON-01 | T-20-67 | 16 registry rows judged; no candidate or draft registry resolves to reuse or adapt; v1_5's tracked twin cited, not trusted | unit | `tests/test_demo1a_reconciliation.py::test_the_authority_basis_counts_are_the_pinned_measurement` (`CANDIDATE_OR_DRAFT_REGISTRY: 10`, substantively covering the Task 2 one-liner's `BLOCKED_RULE_ROWS 10`) | ✅ | ✅ green (re-cited 20-16) |
| 20-08-1 | 20-08 | 8 | RECON-01 | T-20-73 / T-20-74 | issued_002's stale status recorded verbatim, labelled non-authoritative, with the governing expired record cited beside it | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_reconciliation.py` | ✅ | ✅ green (§ E) |
| 20-08-2 | 20-08 | 8 | RECON-01 | T-20-75 / T-20-77 | 11 certifications judged and blocked; all 101 named-group rows judged | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_reconciliation.py` | ✅ | ✅ green (§ E) |
| 20-09-1 | 20-09 | 9 | RECON-01 | T-20-83 / T-20-84 / T-20-85 | 34 other rows judged from origin blobs; no collision rationale describes this branch's file; protected files untouched | unit + git gate | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_reconciliation.py` and `git diff --quiet -- src/hayes_verify/aa4_live_runtime.py src/hayes_verify/aa4_real_evidence.py src/hayes_verify/aa4_run_orchestration.py tests/test_contracts.py .gitignore; echo "UNTOUCHED=$?"` (full path list, copied from `20-09-PLAN.md`, not elided -- F-5) | ✅ | ✅ green (§ E; re-cited in full 20-16) |
| 20-09-2 | 20-09 | 9 | RECON-01 | T-20-86 / T-20-87 | 29 scripts judged; the 8 divergent scripts individually authored with origin identifiers | unit | `tests/test_demo1a_reconciliation.py::test_the_group_counts_are_the_pinned_measurement` (`script: 29`, substantively covering the Task 2 one-liner's `ROWS 29`) and `::test_every_backticked_identifier_in_a_divergent_row_rationale_appears_in_its_origin_blob` (substantively covering `DIVERGENT_JUDGED 8`). `TOTAL_JUDGED 164` is a wave-transient pin now false -- the record reaches 289 judged -- and is removed rather than restated | ✅ | ✅ green (re-cited 20-16) |
| 20-10-1 | 20-10 | 10 | RECON-01 | T-20-93 / T-20-94 | 125 generated rows judged; record reaches 289 judged and COMPLETE | unit | `tests/test_demo1a_reconciliation.py::test_the_group_counts_are_the_pinned_measurement` (`generated-output: 125`, substantively covering the Task 1 one-liner's `ROWS 125`) and `::test_the_committed_record_is_complete_with_every_population_path_judged` with non-vacuity `::test_the_completion_check_fires_on_a_removed_judgement` (covering `TOTAL_JUDGED 289`, `STATUS COMPLETE`) | ✅ | ✅ green (re-cited 20-16) |
| 20-10-2 | 20-10 | 10 | RECON-01..04 | T-20-90 / T-20-91 / T-20-92 | Completion pinned with a non-vacuity leg; counts tally; every requirement mapped to a passing named check | unit + close record | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_*.py` (backgrounded) | ✅ | ✅ green (§ E) |
| 20-11-1 | 20-11 | 11 (gap closure) | RECON-01 | T-20-19 (widened) / T-20-99 | RED: sweep and disclaimer observed failing at all three narrative locations before either existed | unit (RED) | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_reconciliation.py` (24 failed, 84 passed) | ✅ | ✅ green (per 20-11-SUMMARY.md) |
| 20-11-2 | 20-11 | 11 (gap closure) | RECON-01 | T-20-19 / T-20-99..T-20-103 | GREEN: `ruling_claim_hits` reaches all five authored-text locations; `narrative_disclaimer_problems` enforced; record content unchanged | unit + CLI | `tests/test_demo1a_reconciliation.py tests/test_demo1a_reconciliation_schema.py` (133 passed); `--summary-only` (`EXIT=0`); `tests/test_demo1a_readonly_proof.py tests/test_demo1a_capability_figures.py tests/test_demo1a_demo0_byte_unchanged.py tests/test_demo1a_reconciliation_markdown.py` (116 passed) | ✅ | ✅ green (per 20-11-SUMMARY.md) |
| 20-11-3 | 20-11 | 11 (gap closure) | RECON-01 | T-20-104..T-20-107 | T-20-19 register row brought level with the widened check; every cited name resolves | raw-byte + text sweep | raw-byte one-liner over `20-02-PLAN.md` (`CR 0 LF 495`); `tests/test_demo1a_phase_governance.py` (6 passed) | ✅ | ✅ green (per 20-11-SUMMARY.md) |
| 20-12-1 | 20-12 | 12 (gap closure) | RECON-03 | T-20-38 (scope) | Developer ruling: widen the adoption byte-copy scan past the `demo1a_` namespace | checkpoint:decision (blocking-human) | N/A -- performed via the orchestrator's own `AskUserQuestion` on 2026-09-16, recorded verbatim in `20-12-SUMMARY.md` § "Task 1 -- Checkpoint Status" | ✅ | ✅ performed (not auto-approvable; see 20-12-SUMMARY.md) |
| 20-12-2 | 20-12 | 12 (gap closure) | RECON-03, RECON-01 | T-20-38, T-20-108..T-20-113 | RED: the wider scan surface, its `==` pin, and the population exemption, observed failing before any existed | unit (RED) | `tests/test_demo1a_adoption_manifest.py`, `tests/test_demo1a_reconciliation.py` (5 failed / 30 passed pre-widen, per 20-12-SUMMARY.md) | ✅ | ✅ green (per 20-12-SUMMARY.md) |
| 20-12-3 | 20-12 | 12 (gap closure) | RECON-03, RECON-01 | T-20-38, T-20-108..T-20-113 | GREEN: scan widened to `src/hayes_verify/*.py`, `tests/test_*.py`, `schemas/*.json`; population paths exempted from ever being hashed | unit + CLI | `tests/test_demo1a_adoption_manifest.py` (35 passed); `--summary-only` (`EXIT=0`); `tests/test_demo1a_reconciliation.py tests/test_demo1a_reconciliation_schema.py tests/test_demo1a_reconciliation_markdown.py` | ✅ | ✅ green (per 20-12-SUMMARY.md) |
| 20-12-4 | 20-12 | 12 (gap closure) | RECON-03 | T-20-114 / T-20-115 | T-20-38 register row brought level with the two checks that now enforce it; residual named as accepted (T-20-115) | raw-byte + text sweep | raw-byte one-liner over `20-04-PLAN.md`; `tests/test_demo1a_phase_governance.py tests/test_demo1a_adoption_manifest.py` | ✅ | ✅ green (per 20-12-SUMMARY.md) |
| 20-13-1 | 20-13 | 13 (gap closure) | RECON-01, RECON-02 | CR-01, U-01 | RED: `repository_root_confirmed` unwired; the declared-control-to-gate audit absent | unit (RED) | `tests/test_demo1a_git_reader.py`, `tests/test_demo1a_reconciliation.py` | ✅ | ✅ green (per 20-13-SUMMARY.md) |
| 20-13-2 | 20-13 | 13 (gap closure) | RECON-01, RECON-02 | CR-01, U-01, WR-02 | GREEN: `repository_root_confirmed` called first by `build_record`/`write_record`; authored inputs/outputs resolved from the caller's `repository_root` argument | unit + CLI | `tests/test_demo1a_git_reader.py` (35 passed); `--summary-only` (`EXIT=0`); `tests/test_demo1a_reconciliation.py tests/test_demo1a_reconciliation_schema.py tests/test_demo1a_reconciliation_markdown.py tests/test_demo1a_readonly_proof.py tests/test_demo1a_adoption_manifest.py` (209 passed) | ✅ | ✅ green (per 20-13-SUMMARY.md) |
| 20-13-3 | 20-13 | 13 (gap closure) | RECON-01 | IN-05 | Interpreter-binding sweep widened to reach all four shipped `demo1a_*.py` modules | text sweep | `tests/test_demo1a_phase_governance.py` (widened `_scanned_paths()`; 50 entries, 4 under `src/hayes_verify`) | ✅ | ✅ green (per 20-13-SUMMARY.md) |
| 20-14-1 | 20-14 | 14 (gap closure) | RECON-01 | T-20-95, T-20-87 | RED: the individuality/minimum-length check's 140-row hole, and the all-289 detector failing on two planted defects | unit (RED) | `tests/test_demo1a_reconciliation.py` | ✅ | ✅ green (per 20-14-SUMMARY.md) |
| 20-14-2 | 20-14 | 14 (gap closure) | RECON-01 | T-20-95, T-20-87 | GREEN: an individuality/minimum-length check reaching all 289 rows, measured and recorded as a control | unit | `tests/test_demo1a_reconciliation.py`; `tests/test_demo1a_reconciliation_schema.py tests/test_demo1a_reconciliation_markdown.py` | ✅ | ✅ green (per 20-14-SUMMARY.md) |
| 20-14-3 | 20-14 | 14 (gap closure) | RECON-01 | T-20-95, T-20-87 | T-20-95 and T-20-87 rows brought level with the check that now reaches all 289 rows | raw-byte + text sweep | raw-byte one-liner over `20-09-PLAN.md`/`20-10-PLAN.md`; `tests/test_demo1a_phase_governance.py` | ✅ | ✅ green (per 20-14-SUMMARY.md) |
| 20-15-1 | 20-15 | 15 (gap closure) | RECON-01 | U-02, U-03 | RED: both fail-opens replayed uncaught, then every new leg observed failing | unit + schema (RED) | `tests/test_demo1a_reconciliation_schema.py` (5 failed, 25 passed); `tests/test_demo1a_reconciliation.py` (6 failed, 121 passed) | ✅ | ✅ green (per 20-15-SUMMARY.md) |
| 20-15-2 | 20-15 | 15 (gap closure) | RECON-01 | U-02, U-03 | GREEN: `_origin_record` and `derive_group` refuse an unreadable authority input and an inert group rule | unit + CLI + mutation | `tests/test_demo1a_reconciliation.py` (127 passed); `--summary-only` (`EXIT=0`); `tests/test_demo1a_reconciliation_mutation_kills.py` (19 passed) | ✅ | ✅ green (per 20-15-SUMMARY.md) |
| 20-15-3 | 20-15 | 15 (gap closure) | RECON-01 | WR-05, WR-06, IN-08 | GREEN: schema encodes the D20-08 branch_blob/presence_class coupling, the `prefix_suffix` suffix coupling, and `uniqueItems` on `unjudged_paths`/`charter_clauses` | schema negative controls | `tests/test_demo1a_reconciliation_schema.py` (30 passed); `tests/test_demo1a_reconciliation.py tests/test_demo1a_reconciliation_markdown.py tests/test_demo1a_adoption_manifest.py` (170 passed); `--summary-only` (`EXIT=0`) | ✅ | ✅ green (per 20-15-SUMMARY.md) |
| 20-16-1 | 20-16 | 16 (gap closure) | RECON-01 | T-20-13, T-20-142 | RED then GREEN: the register's eleven-and-five split pinned as a control (`DECLARED_MUTANT_KIND_SPLIT`) | unit (RED then GREEN) | `tests/test_demo1a_reconciliation_mutation_kills.py` (RED: `NameError`; GREEN: 20 passed) | ✅ | ✅ green (this plan, self-measured) |
| 20-16-2 | 20-16 | 16 (gap closure) | RECON-01 | T-20-145, T-20-146, T-20-147 | RED then GREEN: IN-06's tautological assertion replaced with a measured explicit value; IN-01's docstring scope paragraph added; the interpreter sweep's declared plan set widened to sixteen with a withheld-plan non-vacuity leg | unit (RED then GREEN) | `tests/test_demo1a_phase_governance.py tests/test_demo1a_capability_figures.py` (RED: 1 failed, 31 passed; GREEN: 32 passed); `tests/test_demo1a_reconciliation.py` (127 passed) | ✅ | ✅ green (this plan, self-measured) |
| 20-16-3 | 20-16 | 16 (gap closure) | RECON-01 | T-20-143, T-20-144 | T-20-24 corrected at its source; F-2/F-5 rows re-cited to shipped node ids; § G narrowed for IN-01; phase-wide citation sweep prints `UNRESOLVED []` | raw-byte + text sweep + unit | raw-byte one-liner over `20-03-PLAN.md`/`20-VALIDATION.md`/`20-CLOSE-MEASUREMENTS.md`; `tests/test_demo1a_reconciliation.py tests/test_demo1a_phase_governance.py tests/test_demo1a_readonly_proof.py`; the phase-wide citation-resolution one-liner | ✅ | ✅ green (this plan, self-measured; see this plan's own SUMMARY for exact figures) |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky or not re-runnable*

**No row's evidence for plans 20-01..20-10 was re-executed by this audit.** Every ✅ in that range
is Phase 20's own recorded run in `20-CLOSE-MEASUREMENTS.md` § E, treated as a claim and labelled
as such. **Corrected in this revision (plan 20-16, F-2/F-5):** the five rows that used to cite a
one-liner embedded in a PLAN document (20-02-3, 20-06-1, 20-07-2, 20-09-2, 20-10-1) now cite shipped
node ids a reader can run, or -- for 20-02-3's raw-byte line-ending half -- honestly say no shipped
test reaches it rather than citing an unrunnable command. Row 20-09-1's git gate is spelled out in
full rather than elided with `…`. The two wave-transient pins `TOTAL_JUDGED 164` and
`DIVERGENT_JUDGED 8` (20-09-2) are removed rather than restated, since the record now reaches 289
judged. **Rows for plans 20-11..20-16 are new in this revision**, each Status set from that plan's
own SUMMARY (or, for 20-16, self-measured by this plan) rather than re-executed by this document.

---

## Wave 0 Requirements

Every file below is created by the plan named beside it; no plan verifies against a file that does not
yet exist at its own wave.

- [x] `src/hayes_verify/demo1a_git_reader.py`, `src/hayes_verify/demo1a_reconciliation.py`, `schemas/demo1a_reconciliation_record.schema.json`, `docs/demo1a/DEMO_1A_POPULATION_GROUPS.json` — plan 20-01 Task 1
- [x] `tests/test_demo1a_git_reader.py`, `tests/test_demo1a_reconciliation.py`, `docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json` — plan 20-01 Task 2
- [x] `tests/test_demo1a_reconciliation_schema.py`, `20-RED-OBSERVATIONS.md` — plan 20-02 Task 1
- [x] `tests/test_demo1a_reconciliation_mutation_kills.py`, `20-MUTATION-LEDGER.md` — plan 20-02 Task 2
- [x] `src/hayes_verify/demo1a_readonly_proof.py`, `tests/test_demo1a_readonly_proof.py` — plan 20-03 Task 1
- [x] `docs/demo1a/DEMO_1A_RECONCILIATION_NARRATIVE.json` — plan 20-03 Task 2
- [x] `tests/test_demo1a_phase_governance.py` — plan 20-03 Task 3
- [x] `src/hayes_verify/demo1a_adoption_manifest.py`, `schemas/demo1a_adoption_manifest.schema.json`, `docs/demo1a/DEMO_1A_ADOPTION_MANIFEST.json`, `tests/test_demo1a_adoption_manifest.py` — plan 20-04 Task 1
- [x] `tests/test_demo1a_capability_figures.py` — plan 20-04 Task 2
- [x] `tests/test_demo1a_demo0_byte_unchanged.py` — plan 20-05 Task 1
- [x] `docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.md`, `tests/test_demo1a_reconciliation_markdown.py` — plan 20-05 Task 3
- [x] `docs/demo1a/judgements/*.json` — plan 20-01 Task 1 (the example slice) and plans 20-06..20-10
- [x] `20-CLOSE-MEASUREMENTS.md` — plan 20-10 Task 2
- **All 13 boxes verified present 2026-09-16** by listing every path: the four `src/hayes_verify/demo1a_*.py` modules, both schemas, all five `docs/demo1a/*` artifacts, all ten `tests/test_demo1a_*.py`, the three phase records, and `docs/demo1a/judgements/` carrying **10 slices** (the example slice plus nine wave slices, matching § G's "nine judgement slices"). 15 files tracked under `docs/demo1a`.
- No framework install is needed: pytest and `jsonschema>=4.23,<5` are already present, and this phase adds no dependency.

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| Whether each judged technical state is substantively right against the DEMO-1 charter | RECON-01 | "Usable against the charter" is a judgement, not a mechanical property (D20-07). The schema, the consistency refusals, the individuality check and the origin-identifier check constrain the form and the evidence, never the conclusion | The developer reviews the reconciliation findings at Phase 21's blocking contracts review (ROADMAP Phase 21 criterion 5), reading `docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.md` § 7 for the five named groups against `.planning/v4.0-MILESTONE-START-RULINGS.md`. The record carries the schema const `AGENT_AUTHORED_NOT_REVIEWED_BY_DEVELOPER` until then; no agent may record a ruling (CLAUDE.md § Human checkpoints) |
| `charter_relation` per subdirectory | RECON-01 | `20-10-SUMMARY.md` records it explicitly as "a human-judgment item rather than settled". It was carried as such and belongs in this list rather than being implied by absence | Reviewed with the judgements at Phase 21 criterion 5 |
| The substantive content of the **140 rows** no authoring-quality assertion reaches | RECON-01 | Not a decision to defer but a consequence to state: whatever is not mechanically reached rests on human review. Until the all-289 check exists, these 140 rows are manual-only **in fact**, and saying so is the difference between a disclosed gap and a silent one | Reviewed at Phase 21 criterion 5. Closing T-20-95 and T-20-87 removes this row |

---

## Sampling Adequacy (Nyquist)

The question this section answers is not "are there tests" but **"is any group of the 289 judged
rows sampled too sparsely for a defect in it to be caught."** Measured directly against the
committed record, with every check's scope read from its own source rather than from its name.

### Universal layer — reaches all 289 rows, every group, no exceptions

Schema validation including `additionalProperties: false` at every level and the review-state
`const`; `test_every_judgement_cites_its_own_origin_blob`;
`test_every_citation_resolves_to_its_recorded_blob`; `test_no_judgement_text_claims_a_developer_ruling`
(rationale and authority reason, all rows); the completion pin with its non-vacuity leg; the pinned
`presence_class_counts`, `group_counts` and `authority_basis_counts`;
`test_the_committed_record_equals_a_fresh_build`; `test_rows_are_sorted_by_path`; and the markdown
`every_population_path_appears_exactly_once` plus fresh-render equality.

**This layer is genuinely strong**, and it is why the phase reads `validated` rather than `draft`.
Structural well-formedness is comprehensively enforced.

### Authoring-quality layer — where the sampling is sparse

These are the only checks that test *how a judgement was written* rather than that it is
structurally well-formed. Scopes: `NAMED_GROUPS` (5 groups, 101 rows),
`DIVERGENT_PRESENCE_CLASSES` = {TRACKED_DIFF, UNTRACKED_DIFF} (29 rows),
`COLLISION_PRESENCE_CLASSES` = those plus UNTRACKED_SAME (67 rows), `AA4_AUTHORITY_GROUP` (36 rows).

| Group | Rows | Individuality | Origin-identifier | Collision | Status-label | **Reached** | **Unreached** |
|---|---:|---:|---:|---:|---:|---:|---:|
| aa4-authority-record | 36 | 36 | 0 | 0 | 36 | 36 (100%) | **0** |
| aa4-live-evaluator | 2 | 2 | 0 | 0 | 0 | 2 (100%) | **0** |
| evaluator-registry-or-family | 30 | 30 | 4 | 19 | 0 | 30 (100%) | **0** |
| onboarding-module | 11 | 11 | 0 | 0 | 0 | 11 (100%) | **0** |
| onboarding-test-or-schema | 22 | 22 | 0 | 0 | 0 | 22 (100%) | **0** |
| **generated-output** | **125** | **0** | 3 | 24 | 0 | **24 (19%)** | **101** |
| **script** | **29** | **0** | 8 | 9 | 0 | **9 (31%)** | **20** |
| **other** | **34** | **0** | 14 | 15 | 0 | **15 (44%)** | **19** |
| **Total** | **289** | 101 | 29 | 67 | 36 | **149 (51.6%)** | **140 (48.4%)** |

**140 rows — 48.4% of the population — are reached by no authoring-quality assertion.** This was
measured independently twice (the Nyquist auditor and the orchestrator) and both runs agree
row-for-row. It confirms registered threats **T-20-95** and **T-20-87** and **extends both**: the
hole is not the 125 `generated-output` rows T-20-95 names, it is 140 rows spanning three groups.

### Content measurement — NOT a control

Today's record carries **289 rationales, 289 distinct, minimum length 474 characters** — and
restricted to the 140 unreached rows alone, **140 distinct, minimum length 474**. So no row
currently reuses another's text.

This is a measurement of content at one moment, not a control over it. It does not close T-20-95 or
T-20-87 and **must not be recorded anywhere as coverage.** It is stated here because it is true and
because the distinction between "the content is good" and "the content is guarded" is the whole
subject of this document.

### Two further sampling gaps

- **`final_state_counts` is the one root tally not pinned to literals.**
  `test_every_final_state_count_is_a_declared_state_and_sums_to_the_population` asserts only
  declared-state membership and that the counts sum to 289. `presence_class_counts`, `group_counts`
  and `authority_basis_counts` all carry `==`-to-literal pins. A judgement flipping
  `reference-only → adapt` (225/41 → 224/42) trips **no** count assertion. Highest-value,
  lowest-cost gap to close.
- **The only mechanical judgement-content guard has zero live subjects.**
  `judgement_consistency_refusals` fires only on `.py` + `reuse`, and `reuse` is **0**. All 41
  `adapt` and 225 `reference-only` judgements carry no mechanical cross-check against their origin
  blob except `rationale_identifier_problems`, which reaches 29 rows.

### Exit conditions for `nyquist_compliant: true`

1. `threats_open: 0` — T-20-19 and T-20-38 closed or honestly re-scoped (`20-SECURITY.md`).
2. An individuality / minimum-length check reaching **all 289 rows** rather than `NAMED_GROUPS`.
   This closes T-20-95, T-20-87 and the 140-row hole in one move, and today's content already
   satisfies it (289 distinct, min 474) — so it should land green, which is exactly why it must be
   observed RED first against a planted duplicate.
3. `final_state_counts` pinned `== {"reuse": 0, "adapt": 41, "reference-only": 225,
   "not-relevant": 11, "blocked-pending-authority": 12}`.
4. The five one-liner rows re-cited to shipped test node ids; the mutation row's 16 corrected to 11.
5. This map executed against a real run rather than against § E's record.

---

## Known Validation Gaps

| ID | Sev | Gap | Cross-reference |
|---|---|---|---|
| F-1 | blocker | The map was entirely unexecuted — 24/24 `⬜ pending`, 23/24 `File Exists ❌`, against artifacts that have existed since 2026-09-15/16. A plan-time document execution never updated. **Corrected in this revision** from § E's evidence, with every ✅ labelled as a claim. | — |
| F-2 | warning | Five rows verify through a one-liner embedded in a PLAN document: not in the tree, not in the suite, not runnable by a reader. Two pin wave-transient values now false (`TOTAL_JUDGED 164`, `DIVERGENT_JUDGED 8`). **Corrected by plan 20-16 Task 3**: all five rows (20-02-3, 20-06-1, 20-07-2, 20-09-2, 20-10-1) re-cited to shipped node ids, or -- for 20-02-3's raw-byte line-ending half, which no shipped test reaches -- honestly labelled as covered by a written record rather than a test. The two wave-transient pins are removed rather than restated. | CLAUDE.md § What satisfies the rule |
| F-3 | warning | The mutation row claimed M20-01..M20-16 killed; **11 of 16 are genuine**. M20-01..M20-05 are `kind: input`. Found independently by the code reviewer and the security auditor. **Corrected by plan 20-16 Task 1**: `20-MUTATION-LEDGER.md` and the T-20-13 row in `20-02-PLAN.md` now state the eleven-and-five split plainly, asserted as a count by the new `tests/test_demo1a_reconciliation_mutation_kills.py::test_the_declared_mutant_kinds_are_the_pinned_split`. | T-20-13, `20-SECURITY.md` |
| F-4 | warning | 23 of 24 `File Exists` cells were false. **Corrected.** | — |
| F-5 | info | Row 20-09-1's git gate is elided with `…` and is not runnable as written. **Corrected by plan 20-16 Task 3**: the row now spells out the full `git diff --quiet --` path list, copied verbatim from `20-09-PLAN.md`. | — |
| F-6 | warning | The manual-only list was short by two genuinely human-only rows. **Both added in this revision.** | `20-10-SUMMARY.md` |
| F-7 | warning | `final_state_counts` is unpinned; a state flip trips no count assertion. | § Sampling Adequacy |
| F-8 | info | `judgement_consistency_refusals` has zero live subjects (`reuse` is 0). | `20-REVIEW.md` IN-04 |
| F-9 | warning | The RED evidence for all ten plans has never passed a machine gate: `gsd_run check tdd-red-evidence` parses `node --test` TAP, so every valid pytest RED classifies `INVALID_RED`. **No TAP was synthesized** — hand-writing a `not ok` line would fabricate precisely the artifact the gate exists to verify. A tooling mismatch, not a RED defect, but the sign-off cannot claim machine-verified RED. | `20-CLOSE-MEASUREMENTS.md` § H.1 |
| T-20-95 | medium | `generated-output` (125 rows) is outside `NAMED_GROUPS`, so the individuality check reaches none of the rows the threat is about. OPEN. | `20-SECURITY.md` |
| T-20-87 | low | Same shape for the non-divergent remainder of plan 20-09's rows. OPEN. | `20-SECURITY.md` |

Also bearing on validation, recorded in `20-SECURITY.md` rather than repeated here: T-20-19 and
T-20-38 (both `high`, both OPEN, both component-broader-than-check), CR-01 and CR-02, WR-03/04/06,
and IN-01/05/06.

---

## Validation Sign-Off

- [x] All tasks have `<automated>` verify or Wave 0 dependencies
- [x] Sampling continuity: no 3 consecutive tasks without automated verify
- [x] Wave 0 covers all MISSING references
- [x] No watch-mode flags
- [x] Feedback latency < 60s (longer runs backgrounded, per § Test Infrastructure)
- [x] `nyquist_compliant: true` set in frontmatter — **set 2026-09-16**, after all five exit
      conditions in § Sampling Adequacy were independently met. See § *Validation Audit 2026-09-16*.

*The paragraph below was this document's terminal state before the gap closure. It is left as
written because it was true when made.*

> **Approval: pending — blocked on `threats_open: 0` (`20-SECURITY.md`) and on an
> authoring-quality check that reaches all 289 rows.** Boxes 1-5 are each satisfied and are
> ticked on evidence. Box 6 is the honest terminal state of this phase today.

**Approval: granted 2026-09-16.** Both blockers named above are closed — `threats_open: 0` of 150,
and `every_row_rationale_problems` reaches all 289 rows. All six boxes are ticked on evidence.

---

## Validation Audit 2026-09-16 (re-validation)

Run by `/gsd-validate-phase 20` after gap-closure plans 20-11..20-16. Everything above this heading
is the original validation, preserved unedited apart from the frontmatter and the sign-off box.

| Metric | Original | Re-validation |
|--------|----------|---------------|
| Gaps found | 9 (F-1..F-9) + 2 threat rows | **0 open** |
| Resolved | 2 (F-4, F-6) | **F-1, F-2, F-3, F-5, F-7, T-20-95, T-20-87** additionally |
| Escalated to manual-only | 3 | 3 (unchanged) |
| Carried, unchanged | — | F-8, F-9 (see below) |
| `nyquist_compliant` | `false` | **`true`** |

### The five exit conditions, each verified

This document set its own exit conditions. They are answered here in its own terms.

1. **`threats_open: 0`** — met. `20-SECURITY.md` re-audit, 2026-09-16: **0 of 150**, verdict
   `## SECURED`. T-20-19 closed by plan 20-11, T-20-38 by plan 20-12 under developer ruling D20-20.
2. **An individuality / minimum-length check reaching all 289 rows** — met by plan 20-14's
   `every_row_rationale_problems` (`tests/test_demo1a_reconciliation.py`), which reads every judged
   row with no group filter, unlike `named_group_rationale_problems`. The condition's own warning —
   that today's content already satisfies it, so it *would* land green and must therefore be seen
   RED first — was honoured: the function shipped deliberately inert, three legs were observed
   failing against a planted duplicate and a planted short rationale (`3 failed, 116 passed`), and
   only then was the real body committed. T-20-95 and T-20-87 are closed by the same move.
3. **`final_state_counts` pinned to literals** — met. `FINAL_STATE_COUNTS` is compared `==` to
   `{"reuse": 0, "adapt": 41, "reference-only": 225, "not-relevant": 11,
   "blocked-pending-authority": 12}`, and `_final_state_tally` re-derives the same tally from the
   rows' own `outcome.final_state` rather than reading back the stored root field, so the pin is
   checked two independent ways. The gap was replayed uncaught first: flipping one row
   `reference-only → adapt` trips **0 of 5** existing count assertions. F-7 closed.
4. **The five one-liner rows re-cited, the mutation row corrected** — met by plan 20-16. Rows
   20-02-3, 20-06-1, 20-07-2, 20-09-2 and 20-10-1 now cite shipped test node ids instead of a
   command embedded in a PLAN document; row 20-09-1's elided `git diff` path list is spelled out in
   full. The mutation row's "M20-01..M20-16 killed" is corrected to **11 genuine kills of 16
   declared**, with the 5 `kind: input` table pins named as such — a split the ledger's own `kind`
   column already encoded. F-2, F-3 and F-5 closed.
5. **The map executed against a real run** — met, and this is the condition that mattered most.
   F-1, the blocker this document opened with, was that the map had never been executed: 24 of 24
   rows `⬜ pending`, 23 of 24 `File Exists ❌`, against artifacts that already existed. Closing that
   by citing a SUMMARY would have reproduced F-1 in a new place. So the map's own surface was run:

   ```
   ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
     tests/test_demo1a_git_reader.py tests/test_demo1a_reconciliation.py \
     tests/test_demo1a_reconciliation_schema.py tests/test_demo1a_reconciliation_markdown.py \
     tests/test_demo1a_reconciliation_mutation_kills.py tests/test_demo1a_readonly_proof.py \
     tests/test_demo1a_adoption_manifest.py tests/test_demo1a_capability_figures.py \
     tests/test_demo1a_demo0_byte_unchanged.py tests/test_demo1a_phase_governance.py
   ```

   **371 passed in 394.60s (0:06:34), 0 failed, exit 0.** Run by the orchestrator on 2026-09-16,
   backgrounded, with the verdict read from the output file rather than from a piped exit code. F-1
   closed by execution.

### Gaps carried forward, unchanged and not closed

- **F-8 (info)** — `judgement_consistency_refusals` still has zero live subjects, because `reuse` is
  `0` and the check fires only on `.py` + `reuse`. Nothing in the gap closure changed that, and
  nothing should have: manufacturing a `reuse` judgement to give the check a subject would corrupt
  the record to exercise a test. Recorded as a standing limitation.
- **F-9 (warning)** — `gsd_run check tdd-red-evidence` still has no verdict for any of the sixteen
  plans. It parses its `output` field as `node --test` TAP, which pytest never emits, so every valid
  pytest RED classifies as `INVALID_RED`. **No TAP was synthesized at any point** — hand-writing a
  `not ok` line would fabricate precisely the artifact the gate exists to verify. The real RED
  evidence is quoted verbatim in each plan's SUMMARY. A tooling mismatch, not a RED defect, and not
  a passed gate.

### Manual-only verifications — unchanged at 3

The three human-judgement rows in § *Manual-Only Verifications* stand exactly as written. Note that
the third — "the substantive content of the 140 rows no authoring-quality assertion reaches" — is
now narrower in one specific sense and unchanged in another: those rows *are* now reached by an
individuality and minimum-length assertion, so the structural hole is closed; whether each
judgement is substantively *right* against the DEMO-1 charter remains a judgement no test can
settle, and remains for Phase 21's blocking contracts review.

### What this does not claim

`nyquist_compliant: true` states that every requirement in this phase has automated verification and
that the sampling reaches every row. It does not state that the 289 judgements are correct. The
record still carries `judgement_review_state: AGENT_AUTHORED_NOT_REVIEWED_BY_DEVELOPER`, guarded by
`test_no_judgement_text_claims_a_developer_ruling` and, since plan 20-11, by a requirement that each
narrative statement disclose its own agent authorship. The distinction this document opened with —
between "the content is good" and "the content is guarded" — still holds. What changed is that the
content is now guarded.
</content>
