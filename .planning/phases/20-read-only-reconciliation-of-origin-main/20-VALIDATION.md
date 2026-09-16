---
phase: "20"
slug: "read-only-reconciliation-of-origin-main"
# status lifecycle: draft (seeded by plan-phase) → validated (set by validate-phase §6)
# audit-milestone §5.5 distinguishes NOT-VALIDATED (draft) from PARTIAL (validated + nyquist_compliant: false) (#2117)
status: validated
nyquist_compliant: false
wave_0_complete: true
created: "2026-09-15"
validated: "2026-09-16"
# nyquist_compliant stays false on two independent grounds, both recorded below:
#   (1) the phase is SECURITY BLOCKED -- 20-SECURITY.md threats_open: 2, both high
#   (2) 140 of 289 record rows (48.4%) are reached by no authoring-quality assertion
# audit-milestone 5.5 reads validated + nyquist_compliant:false as PARTIAL, which is exactly
# what this is. It is not draft: the universal layer below is genuinely strong.
# Exit conditions are enumerated in the Sampling Adequacy section.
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
| 20-02-3 | 20-02 | 2 | RECON-01 | T-20-21 | RECON-01 and ROADMAP criterion 1 name five states; line endings preserved; checkbox unticked | raw-byte gate | the Task 3 one-liner in `20-02-PLAN.md` (`REQ_NEW`, `REQ_AMEND`, `UNTICKED`, `REQ_CR`, `RM_NEW`, `RM_AMEND`, `LONE_CR`, `LONE_LF`, `RM_OLD`) | ✅ (files exist) | ⚠️ not re-runnable |
| 20-03-1 | 20-03 | 3 | RECON-02 | T-20-24 / T-20-25 / T-20-26 | Three evidence layers hold live; each observed red on a synthetic or throwaway violation; a missing reflog is red | unit + RED controls | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_readonly_proof.py` | ✅ | ✅ green (§ E) |
| 20-03-2 | 20-03 | 3 | RECON-02 | T-20-27 / T-20-30 | The record carries the proof, its coverage and the five unprovable cases; no reflog identity | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_readonly_proof.py tests/test_demo1a_reconciliation.py` | ✅ | ✅ green (§ E) |
| 20-03-3 | 20-03 | 3 | RECON-02 | T-20-31 | No Phase 20 plan, SUMMARY or demo1a test carries an unbound interpreter (T-1-28) | text sweep | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_phase_governance.py` | ✅ | ✅ green (§ E) |
| 20-04-1 | 20-04 | 4 | RECON-03 | T-20-36 / T-20-37 / T-20-38 / T-20-39 / T-20-40 / T-20-41 | Adoption set empty and enforced; wrong blob, unregistered header, unregistered byte copy, non-`demo1a_` destination, missing test and non-reusable source each refused | unit + RED control | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_adoption_manifest.py` | ✅ | ✅ green (§ E) |
| 20-04-2 | 20-04 | 4 | RECON-03 | T-20-42 / T-20-43 / T-20-44 | 46/34 read from the pinned origin blob, labelled non-authoritative beside 0 of 80, never worded as a correction | unit + text guard | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_capability_figures.py` | ✅ | ✅ green (§ E) |
| 20-05-1 | 20-05 | 5 | RECON-04 | T-20-49 / T-20-50 / T-20-51 | Ten DEMO-0 artifacts byte-unchanged against `v3.0` and literal blob ids; per-file raw CR pins; one-byte and line-ending changes observed red | unit + RED controls | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_demo0_byte_unchanged.py` | ✅ | ✅ green (§ E) |
| 20-05-2 | 20-05 | 5 | RECON-04 | T-20-52 / T-20-53 | The scope limitation is read from DEMO-0's committed record and discloses without re-opening | unit + text guard | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_demo0_byte_unchanged.py` | ✅ | ✅ green (§ E) |
| 20-05-3 | 20-05 | 5 | RECON-01 | T-20-55 | The markdown equals a fresh render and carries every population path once | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_reconciliation_markdown.py` | ✅ | ✅ green (§ E) |
| 20-06-1 | 20-06 | 6 | RECON-01 | T-20-58 | 11 onboarding modules judged; no reuse where an import rewrite or subprocess call rules it out | CLI refusal + one-liner | `./.venv/Scripts/python.exe -m hayes_verify.demo1a_reconciliation` then the Task 1 group one-liner | ✅ | ⚠️ not re-runnable |
| 20-06-2 | 20-06 | 6 | RECON-01 | T-20-59 | 22 onboarding tests and schemas judged; named-group rationales individual (unique, ≥80 chars) | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_reconciliation.py` | ✅ | ✅ green (§ E) |
| 20-07-1 | 20-07 | 7 | RECON-01 | T-20-66 | 14 evaluator code rows judged; every divergent-row rationale quotes an identifier present in its origin blob | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_reconciliation.py` | ✅ | ✅ green (§ E) |
| 20-07-2 | 20-07 | 7 | RECON-01 | T-20-67 | 16 registry rows judged; no candidate or draft registry resolves to reuse or adapt; v1_5's tracked twin cited, not trusted | one-liner gate | the Task 2 one-liner (`BLOCKED_RULE_ROWS 10`, `FINAL_REUSE_OR_ADAPT []`, `V15_COUNTERPART True`) | ✅ | ⚠️ not re-runnable |
| 20-08-1 | 20-08 | 8 | RECON-01 | T-20-73 / T-20-74 | issued_002's stale status recorded verbatim, labelled non-authoritative, with the governing expired record cited beside it | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_reconciliation.py` | ✅ | ✅ green (§ E) |
| 20-08-2 | 20-08 | 8 | RECON-01 | T-20-75 / T-20-77 | 11 certifications judged and blocked; all 101 named-group rows judged | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_reconciliation.py` | ✅ | ✅ green (§ E) |
| 20-09-1 | 20-09 | 9 | RECON-01 | T-20-83 / T-20-84 / T-20-85 | 34 other rows judged from origin blobs; no collision rationale describes this branch's file; protected files untouched | unit + git gate | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_reconciliation.py` and `git diff --quiet -- src/hayes_verify/aa4_live_runtime.py … .gitignore` | ✅ | ✅ green (§ E) |
| 20-09-2 | 20-09 | 9 | RECON-01 | T-20-86 / T-20-87 | 29 scripts judged; the 8 divergent scripts individually authored with origin identifiers | one-liner gate | the Task 2 one-liner (`ROWS 29`, `DIVERGENT_JUDGED 8`, `TOTAL_JUDGED 164`) | ✅ | ⚠️ not re-runnable |
| 20-10-1 | 20-10 | 10 | RECON-01 | T-20-93 / T-20-94 | 125 generated rows judged; record reaches 289 judged and COMPLETE | one-liner gate | the Task 1 one-liner (`ROWS 125`, `TOTAL_JUDGED 289`, `STATUS COMPLETE`) | ✅ | ⚠️ not re-runnable |
| 20-10-2 | 20-10 | 10 | RECON-01..04 | T-20-90 / T-20-91 / T-20-92 | Completion pinned with a non-vacuity leg; counts tally; every requirement mapped to a passing named check | unit + close record | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_*.py` (backgrounded) | ✅ | ✅ green (§ E) |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky or not re-runnable*

**No row's evidence was re-executed by this audit.** Every ✅ above is Phase 20's own recorded
run in `20-CLOSE-MEASUREMENTS.md` § E, treated as a claim and labelled as such. The five
⚠️ rows cite a one-liner embedded in a PLAN document: not in the tree, not in the suite, and
therefore not a check a reader can run (CLAUDE.md § What satisfies the rule). Two of them
(`TOTAL_JUDGED 164`, `DIVERGENT_JUDGED 8`) pin wave-transient values that are now false --
289 rows are judged. They are substantively covered by shipped pins: `group_counts` covers
`ROWS 125` and `ROWS 29`, `authority_basis_counts` covers `CANDIDATE_OR_DRAFT_REGISTRY: 10`,
and the completion tests cover `TOTAL_JUDGED 289` / `STATUS COMPLETE`. The fix is to re-cite
those rows to the shipped node ids, not to re-run the one-liners.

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
| F-2 | warning | Five rows verify through a one-liner embedded in a PLAN document: not in the tree, not in the suite, not runnable by a reader. Two pin wave-transient values now false (`TOTAL_JUDGED 164`, `DIVERGENT_JUDGED 8`). | CLAUDE.md § What satisfies the rule |
| F-3 | warning | The mutation row claimed M20-01..M20-16 killed; **11 of 16 are genuine**. M20-01..M20-05 are `kind: input`. Found independently by the code reviewer and the security auditor. **Corrected in this revision.** | T-20-13, `20-SECURITY.md` |
| F-4 | warning | 23 of 24 `File Exists` cells were false. **Corrected.** | — |
| F-5 | info | Row 20-09-1's git gate is elided with `…` and is not runnable as written. | — |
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
- [ ] `nyquist_compliant: true` set in frontmatter — **not set, and must not be.** See
      § Sampling Adequacy for the exit conditions.

**Approval: pending — blocked on `threats_open: 0` (`20-SECURITY.md`) and on an
authoring-quality check that reaches all 289 rows.** Boxes 1-5 are each satisfied and are
ticked on evidence. Box 6 is the honest terminal state of this phase today.
</content>
