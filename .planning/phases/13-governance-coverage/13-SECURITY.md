---
phase: 13
slug: governance-coverage
status: verified
threats_open: 0
asvs_level: 1
created: 2026-09-09
audited: 2026-09-09
audit_mode: verify-mitigations-exist
register_authored_at_plan_time: true
threats_total: 134
threats_distinct: 127
mitigate_rows: 111
accept_rows: 16
transfer_rows: 0
checks_resolved_to_a_symbol: 48
checks_resolved_to_a_test_module: 11
checks_resolved_to_a_named_command: 36
checks_resolved_to_a_written_artifact: 16
unresolved_citations: 0
unregistered_flags: 0
---

# Phase 13 — Security

> Per-phase security contract: threat register, accepted risks, and audit trail.
> Audit mode is `verify-mitigations-exist`. The register was authored at plan time across fourteen
> `<threat_model>` blocks; this document verifies that each row's named enforcing check exists in the
> tree. It does **not** scan for new threats.

---

## How this register was derived — and the parse that gets it wrong

Re-derived by this audit, not quoted. The extraction is:

```
./.venv/Scripts/python.exe   # T-1-28: never bare `python`
# for each .planning/phases/13-governance-coverage/13-*-PLAN.md
#   for each <threat_model>...</threat_model> block
#     take table rows whose first cell fullmatches T-[0-9A-Za-z]+-[0-9A-Za-z_-]+
```

**134 row occurrences, 127 distinct threat IDs, 111 `mitigate` + 16 `accept`, 0 `transfer`.**

Two parsing traps, both of which this audit hit and corrected before reporting:

1. **The ID family changes mid-phase.** Plans `13-01`..`13-09` use `T-13-NN` (60 IDs, 56 `mitigate`
   / 4 `accept`) plus the recurring supply-chain row `T-13-SC` (8 occurrences, one distinct ID).
   Plans `13-10`..`13-14` — the gap-closure wave — use **`T-13G-NN`** (66 IDs, 55 `mitigate` /
   11 `accept`). A regex of the shape `T-[0-9]+-` matches `T-13-` but **not** `T-13G-`, and returns
   `rows= 0` for all five wave-2 plans while reporting success. A register of exactly
   "60 unique IDs, 56 mitigate, 4 accept" is that parse: it is the wave-1 family only and silently
   omits 67 of the 127 IDs, including every row covering the six CRITICAL repairs.
2. **`|` occurs inside backtick spans.** Six mitigation cells (`T-13-05`, `T-13-12`, `T-13-18`,
   `T-13-46`, `T-13G-09`, `T-13G-48`) embed a literal pipe inside a backticked regex or command —
   e.g. `` `grep -nE "(^|[^./A-Za-z_-])python[0-9]?[[:space:]]" 07-SECURITY.md` ``. A naive
   `line.split("|")` truncates those cells mid-regex and can hide the citation that follows. The
   splitter used here tracks backtick state; re-extraction lengthened those six cells (43→170,
   147→236, 51→274, 51→314, 160→286, 195→262 chars) and moved three rows from `COMMAND` to a
   resolvable `SYMBOL`. No row's **status** changed, but the evidence for six did.

---

## Trust Boundaries

| Boundary | Description | Data Crossing |
|----------|-------------|---------------|
| Phase 7/8/9's shipped, closed plan registers → Phase 13's new audit documents | Transcription crosses here; a paraphrased or dropped citation changes what the resolver gate can verify | Threat rows, mitigation citations |
| Phase 13's audit documents → the executable gate files | `07-SECURITY.md`'s register is parsed by `test_governance_coverage_phase_seven_security.py` | Register rows, Findings declarations |
| A `*-SUMMARY.md` ruling section → `_summary_state`'s four-state verdict | The only mechanism making a fabricated or malformed human ruling detectable | Verbatim developer text |
| Agent-authored prose → a reader's belief about what is enforced | Prose asserting a control reads exactly like a control (CLAUDE.md) | Documentation claims |
| This audit → every file it audits | The audit must not write into anything it grades | Read-only, one new file |
| The protected worktree (7 modified tracked, ~255 untracked Wave 2D paths) → any git verb | A destructive verb loses unrelated work (T-1-11) | Working-tree state |
| The system interpreter → `hayes_verify` | A sibling worktree shadows the package; bare `python` analyses the wrong repo (T-1-28) | Import resolution |

---

## Verification Method

Every figure below names the command that produced it. All Python is `./.venv/Scripts/python.exe`.

| Check | Method | Result |
|-------|--------|--------|
| Interpreter binding preflight | `./.venv/Scripts/python.exe` used for every command in this audit; no bare `python` invoked | pass |
| Register completeness | `<threat_model>` parsed from all 14 `13-*-PLAN.md`, backtick-aware row splitter | 134 occurrences / 127 distinct |
| Disposition census | first-occurrence disposition per distinct ID | 111 mitigate, 16 accept, 0 transfer |
| Symbol index | `ast.parse` over `tests/**/*.py`, `src/**/*.py`, `scripts/**/*.py` — 338 files, 0 unparsed, 1796 defs | built |
| Mitigate rows naming a resolvable symbol | cited identifier found as a `FunctionDef`/`ClassDef`/`AnnAssign` in the index | 48 of 111 |
| Mitigate rows naming an existing test module | cited `test_*` token resolves to a real `tests/*.py` file | 11 of 111 |
| Mitigate rows naming a concrete runnable command | `git diff/show/status`, `grep -…`, `pytest`, `./.venv/Scripts/python.exe` with an attached assertion | 36 of 111 |
| Mitigate rows enforced by a plan acceptance criterion over a written artifact | artifact located and its required literal text confirmed present | 16 of 111 |
| Mitigate rows whose named check could **not** be found | — | **0** |
| Accept rows carrying a written rationale | word count of the Mitigation Plan cell; all ≥ 45 words, each stating why the risk is taken | 16 of 16 |
| Dispositions-table citations | 34 symbols named in `13-REVIEW-DISPOSITIONS.md` resolved by AST against the two gate files | 34/34 present, 0 absent |
| The two gate files execute green | `./.venv/Scripts/python.exe -m pytest -q --basetemp=<out-of-repo>` on both gate files | `14 passed in 0.55s` |
| `13-REVIEW-DISPOSITIONS.md` self-count | the document's own row-count command, re-run by this audit | prints `23 23` |
| Plan `13-04`'s automated verify | re-run against `13-K-COUNT-SWEEP.md` | prints `rows 26` |
| CERT-03 classifier state | `_summary_state` over `13-09-SUMMARY.md`, the command recorded in that file | `RULED` |
| Worktree-integrity assertions | `git diff --quiet --` over Phase 7/13 dirs, `02-06-SUMMARY.md`, `09-07-SUMMARY.md`, `REQUIREMENTS.md`, `ROADMAP.md`, `pyproject.toml`, `tests/`, `src/`, `13-REVIEW.md` | all exit 0 |
| Unregistered attack surface | `## Threat Flags` extracted from all 14 `13-*-SUMMARY.md` | 2 present (`13-05`, `13-07`), both "None"; 12 absent |

**No full-suite run was performed.** The phase's budget is exhausted; verification here is static
(AST, grep, git) plus two targeted per-file pytest invocations under an out-of-repo `--basetemp`, so
no sibling session's `tmp_path` was disturbed.

---

## Threat Register

**Check kind** records *what sort of enforcing mechanism the row names*, and **Evidence found**
records what this audit located for it — a file and symbol, a module path, the command, or the
artifact and its verified content. `SYMBOL` evidence prefers a definition inside the phase's own two
gate files where the same name exists in several modules.

| Threat ID | Category | Plan(s) | Disposition | Check kind | Evidence found | Status |
|-----------|----------|---------|-------------|------------|----------------|--------|
| T-13-01 | Tampering | 01 | mitigate | COMMAND | cmd `git diff --quiet -- .planning/phases/07-stream-evidence-readers/` | closed |
| T-13-02 | Spoofing | 01 | mitigate | COMMAND | cmd `./.venv/Scripts/python.exe` census script; frontmatter pinned to its printed pair | closed |
| T-13-03 | Repudiation | 01 | mitigate | COMMAND | cmd `grep -ci "remediated" 07-SECURITY.md` | closed |
| T-13-04 | Elevation of privilege | 01 | accept | ACCEPT | rationale written (68 words) | closed |
| T-13-05 | Tampering | 01 | mitigate | COMMAND | cmd `grep -nE "(^\|[^./A-Za-z_-])python[0-9]?[[:space:]]" 07-SECURITY.md` | closed |
| T-13-06 | Tampering | 01 | mitigate | COMMAND | cmd `git diff --quiet -- src/ tests/ pyproject.toml schemas/` | closed |
| T-13-07 | Tampering | 02 | mitigate | MODULE | `tests/test_portfolio_envelope_boundary_agreement.py` (test module present) | closed |
| T-13-08 | Repudiation | 02 | mitigate | SYMBOL | `test_the_enforcement_kind_classifier_fires_on_each_kind_and_on_none_of_them` -- tests/test_governance_coverage_phase_seven_security.py:977 | closed |
| T-13-09 | Elevation of privilege | 02 | mitigate | SYMBOL | `test_every_phase_seven_register_row_is_one_of_the_three_enforcement_kinds` -- tests/test_governance_coverage_phase_seven_security.py:949 | closed |
| T-13-10 | Spoofing | 02 | mitigate | ARTIFACT | resolver-gate non-vacuity legs; `13-02-SUMMARY.md` records 3 non-vacuity captures | closed |
| T-13-11 | Tampering | 02 | mitigate | SYMBOL | `_derive_aa4_suite_surface` -- tests/test_aa4_suite_offline.py:538 | closed |
| T-13-12 | Tampering | 02 | mitigate | MODULE | `tests/test_governance_coverage_phase_seven_security.py` (`ast.parse`-bound; no subprocess) | closed |
| T-13-13 | Information disclosure | 02 | mitigate | SYMBOL | `test_the_envelope_boundary_cross_module_citations_name_a_symbol_not_a_line` -- tests/test_portfolio_envelope_boundary_agreement.py:2601 | closed |
| T-13-14 | Spoofing | 03 | mitigate | SYMBOL | `_enforcement_kind_census` -- tests/test_governance_coverage_phase_seven_security.py:866 | closed |
| T-13-15 | Repudiation | 03 | mitigate | SYMBOL | `_CITATION_SCANNED_FILES` -- tests/test_portfolio_envelope_boundary_agreement.py:2576 | closed |
| T-13-16 | Tampering | 03 | mitigate | COMMAND | cmd `git diff --quiet -- .planning/phases/07-stream-evidence-readers/ tests/ src/` | closed |
| T-13-17 | Repudiation | 03 | mitigate | COMMAND | cmd `git diff --quiet -- tests/ src/` | closed |
| T-13-18 | Information disclosure | 03 | mitigate | SYMBOL | `_CITATION_SCANNED_FILES` -- tests/test_portfolio_envelope_boundary_agreement.py:2576 | closed |
| T-13-19 | Tampering | 04 | mitigate | COMMAND | cmd `git diff -U0` (append-only amendment check) | closed |
| T-13-20 | Tampering | 04 | mitigate | SYMBOL | `test_every_phase_nine_plan_is_reached_by_the_interpreter_scanner` -- tests/test_portfolio_phase_governance.py:142 | closed |
| T-13-21 | Tampering | 04 | mitigate | SYMBOL | `test_the_checkpoint_plan_detector_ignores_a_prose_mention_and_finds_the_real_plan` -- tests/test_portfolio_certification_record.py:793 | closed |
| T-13-22 | Tampering | 04 | mitigate | COMMAND | cmd `git show HEAD:<path>` raw-byte CRLF comparison | closed |
| T-13-23 | Repudiation | 04 | mitigate | ARTIFACT | `13-K-COUNT-SWEEP.md:199` `## No gate enforces these counts` + `basetemp`; plan 13-04 automated verify re-run prints `rows 26` | closed |
| T-13-24 | Denial of service | 04 | accept | ACCEPT | rationale written (58 words) | closed |
| T-13-25 | Spoofing | 04 | mitigate | ARTIFACT | `13-K-COUNT-SWEEP.md:34` `## Population derivation`; `13-04-SUMMARY.md:54` | closed |
| T-13-26 | Spoofing | 05 | accept | ACCEPT | rationale written (62 words) | closed |
| T-13-27 | Elevation of privilege | 05 | mitigate | COMMAND | cmd `git diff --quiet` over `07-02`, `07-03`, `07-10` + Python probe printing `[]` | closed |
| T-13-28 | Tampering | 05 | mitigate | COMMAND | cmd `git diff -U0` | closed |
| T-13-29 | Tampering | 05 | mitigate | COMMAND | cmd `git diff --quiet -- <09-01,09-03,09-04,09-05,09-07>` and `02-06-SUMMARY.md` | closed |
| T-13-30 | Tampering | 05 | mitigate | COMMAND | cmd `grep -c "provides_requirements" <file>` | closed |
| T-13-31 | Tampering | 05 | mitigate | COMMAND | cmd `git show HEAD:<path>` raw-byte comparison | closed |
| T-13-32 | Repudiation | 05 | mitigate | ARTIFACT | `13-COVERAGE-RECORD.md` names each file left empty with its reason | closed |
| T-13-33 | Repudiation | 06 | mitigate | COMMAND | cmd `grep -c "contributes to"` over `07-VERIFICATION.md` | closed |
| T-13-34 | Spoofing | 06 | mitigate | ARTIFACT | `13-COVERAGE-RECORD.md` § Section 7 derivation present; set size read from `v2.0-REQUIREMENTS.md` | closed |
| T-13-35 | Tampering | 06 | mitigate | COMMAND | cmd `grep -c` for `all 14` / `none orphaned` in `.planning/ROADMAP.md` | closed |
| T-13-36 | Tampering | 06 | mitigate | MODULE | `tests/test_lint_line_length_regression.py` (test module present) | closed |
| T-13-37 | Tampering | 06 | mitigate | COMMAND | cmd `git diff --quiet -- CLAUDE.md` (append-only, Lane E) | closed |
| T-13-38 | Tampering | 06 | mitigate | COMMAND | cmd `git show HEAD:<path>` raw-byte comparison | closed |
| T-13-39 | Repudiation | 06 | mitigate | COMMAND | cmd `grep -in "no gate"` | closed |
| T-13-40 | Tampering | 07 | mitigate | COMMAND | cmd `git diff --quiet -- .planning/phases/09-coverage-matrix-portfolio-certification-gate/` | closed |
| T-13-41 | Elevation of privilege | 07 | mitigate | COMMAND | cmd `grep -c` returns 0 for both ruling-marker literals; `RECOMMENDATION ONLY` pinned by `head -1` | closed |
| T-13-42 | Repudiation | 07 | mitigate | SYMBOL | `_row_names_a_bound_command` -- tests/test_governance_coverage_certification_recommendation.py:159 | closed |
| T-13-43 | Spoofing | 07 | mitigate | ARTIFACT | `13-07-SUMMARY.md` records the interpreter preflight path verbatim | closed |
| T-13-44 | Elevation of privilege | 07 | mitigate | MODULE | `tests/test_portfolio_certification_record.py` (test module present) | closed |
| T-13-45 | Tampering | 07 | mitigate | MODULE | `tests/test_portfolio_certification_record.py` (test module present) | closed |
| T-13-46 | Information disclosure | 07 | mitigate | SYMBOL | `_CITATION_SCANNED_FILES` -- tests/test_portfolio_envelope_boundary_agreement.py:2576 | closed |
| T-13-47 | Tampering | 08 | mitigate | MODULE | `tests/test_portfolio_certification_record.py` (test module present) | closed |
| T-13-48 | Spoofing | 08 | mitigate | SYMBOL | `test_the_phase_thirteen_summary_state_classifier_distinguishes_all_seven_controls` -- tests/test_governance_coverage_certification_recommendation.py:555 | closed |
| T-13-49 | Repudiation | 08 | mitigate | COMMAND | cmd `pytest -q -rs -x <file>` + `grep -c "pytest.skip("` | closed |
| T-13-50 | Elevation of privilege | 08 | mitigate | SYMBOL | `_checkpoint_plans` -- tests/test_governance_coverage_certification_recommendation.py:335 | closed |
| T-13-51 | Repudiation | 08 | mitigate | SYMBOL | `_derive_aa4_suite_surface` -- tests/test_aa4_suite_offline.py:538 | closed |
| T-13-52 | Tampering | 08 | mitigate | COMMAND | cmd `git status --porcelain` | closed |
| T-13-53 | Denial of service | 08 | accept | ACCEPT | rationale written (73 words) | closed |
| T-13-54 | Spoofing | 09 | mitigate | SYMBOL | `_summary_state` -- tests/test_governance_coverage_certification_recommendation.py:424 | closed |
| T-13-55 | Repudiation | 09 | mitigate | SYMBOL | `_summary_state` -- tests/test_governance_coverage_certification_recommendation.py:424 | closed |
| T-13-56 | Elevation of privilege | 09 | mitigate | ARTIFACT | `PARTIAL` state and its dedicated control in the certification gate (24 occurrences); gate passes | closed |
| T-13-57 | Tampering | 09 | mitigate | MODULE | `tests/test_portfolio_certification_record.py` (test module present) | closed |
| T-13-58 | Elevation of privilege | 09 | mitigate | COMMAND | cmd `grep -c "^autonomous: false" .planning/phases/13-governance-coverage/13-09-PLAN.md` | closed |
| T-13-59 | Elevation of privilege | 09 | mitigate | ARTIFACT | `13-09-SUMMARY.md` `## Prior judgements, closed` present and bounded | closed |
| T-13-60 | Spoofing | 09 | mitigate | ARTIFACT | `13-09-SUMMARY.md` records the ROADMAP/STATE re-read check | closed |
| T-13-SC | Tampering | 01,03,04,05,06,07,08,09 | accept | ACCEPT | rationale written (257 words across 8 occurrences); `git diff --quiet -- pyproject.toml` exits 0 | closed |
| T-13G-01 | Repudiation | 10 | mitigate | SYMBOL | `test_the_phase_thirteen_summary_state_classifier_distinguishes_all_seven_controls` -- tests/test_governance_coverage_certification_recommendation.py:555 | closed |
| T-13G-02 | Spoofing | 10 | mitigate | SYMBOL | `test_the_phase_thirteen_summary_state_classifier_distinguishes_all_seven_controls` -- tests/test_governance_coverage_certification_recommendation.py:555 | closed |
| T-13G-03 | Denial of Service | 10 | mitigate | SYMBOL | `test_the_phase_thirteen_summary_state_classifier_distinguishes_all_seven_controls` -- tests/test_governance_coverage_certification_recommendation.py:555 | closed |
| T-13G-04 | Tampering | 10 | mitigate | SYMBOL | `test_the_phase_thirteen_bound_command_detector_rejects_an_unattributed_row` -- tests/test_governance_coverage_certification_recommendation.py:191 | closed |
| T-13G-05 | Denial of Service | 10 | mitigate | SYMBOL | `test_the_phase_thirteen_bound_command_detector_rejects_an_unattributed_row` -- tests/test_governance_coverage_certification_recommendation.py:191 | closed |
| T-13G-06 | Repudiation | 10 | mitigate | SYMBOL | `_section_one_rows` -- tests/test_governance_coverage_certification_recommendation.py:108 | closed |
| T-13G-07 | Elevation of Privilege | 10 | mitigate | COMMAND | cmd `git diff --stat -- .planning/` shows no change (CERT-03 record untouched) | closed |
| T-13G-08 | Spoofing | 10 | mitigate | SYMBOL | `test_phase_thirteen_contains_at_least_one_checkpoint_plan` -- tests/test_governance_coverage_certification_recommendation.py:663 | closed |
| T-13G-09 | Tampering | 10 | mitigate | COMMAND | cmd `./.venv/Scripts/python.exe -c` capture, `git status --porcelain` write-free check | closed |
| T-13G-10 | Denial of Service | 10 | mitigate | MODULE | `tests/test_lint_line_length_regression.py` (test module present) | closed |
| T-13G-11 | Information Disclosure | 10 | accept | ACCEPT | rationale written (76 words) — WR-10's fail-closed inversion | closed |
| T-13G-12 | Repudiation | 10 | mitigate | COMMAND | cmd `./.venv/Scripts/python.exe -m pytest … -k quoting_the_not_performed_marker` | closed |
| T-13G-13 | Denial of Service | 10 | accept | ACCEPT | rationale written (55 words) | closed |
| T-13G-14 | Spoofing | 11 | mitigate | SYMBOL | `test_the_phase_seven_citation_resolver_can_actually_fire` -- tests/test_governance_coverage_phase_seven_security.py:456 | closed |
| T-13G-15 | Denial of Service | 11 | mitigate | SYMBOL | `test_the_phase_seven_citation_resolver_can_actually_fire` -- tests/test_governance_coverage_phase_seven_security.py:456 | closed |
| T-13G-16 | Repudiation | 11 | mitigate | SYMBOL | `test_the_enforcement_kind_classifier_fires_on_each_kind_and_on_none_of_them` -- tests/test_governance_coverage_phase_seven_security.py:977 | closed |
| T-13G-17 | Denial of Service | 11 | mitigate | SYMBOL | `test_every_phase_seven_register_row_is_one_of_the_three_enforcement_kinds` -- tests/test_governance_coverage_phase_seven_security.py:949 | closed |
| T-13G-18 | Spoofing | 11 | mitigate | SYMBOL | `test_the_enforcement_kind_classifier_fires_on_each_kind_and_on_none_of_them` -- tests/test_governance_coverage_phase_seven_security.py:977 | closed |
| T-13G-19 | Elevation of Privilege | 11 | mitigate | SYMBOL | `test_the_phase_seven_citation_resolver_can_actually_fire` -- tests/test_governance_coverage_phase_seven_security.py:456 (traversal legs; `_FILE_PATH_PATTERN` at :176) | closed |
| T-13G-20 | Denial of Service | 11 | mitigate | SYMBOL | `test_the_phase_seven_citation_resolver_can_actually_fire` -- tests/test_governance_coverage_phase_seven_security.py:456 | closed |
| T-13G-21 | Repudiation | 11 | mitigate | SYMBOL | `_row_enforcement_kind` -- tests/test_governance_coverage_phase_seven_security.py:791 | closed |
| T-13G-22 | Information Disclosure | 11 | accept | ACCEPT | rationale written (79 words) — `T-7-34` re-runnability residual | closed |
| T-13G-23 | Information Disclosure | 11 | accept | ACCEPT | rationale written (65 words) — `_COMMAND_FIRST_TOKENS` omits `grep`, fail-closed | closed |
| T-13G-24 | Tampering | 11 | mitigate | COMMAND | cmd `git diff --quiet -- .planning/phases/07-stream-evidence-readers/07-SECURITY.md` | closed |
| T-13G-25 | Denial of Service | 11 | mitigate | MODULE | `tests/test_lint_line_length_regression.py` (test module present) | closed |
| T-13G-26 | Denial of Service | 11 | accept | ACCEPT | rationale written (45 words) | closed |
| T-13G-27 | Repudiation | 12 | mitigate | SYMBOL | `test_the_enforcement_kind_classifier_fires_on_each_kind_and_on_none_of_them` -- tests/test_governance_coverage_phase_seven_security.py:977 | closed |
| T-13G-28 | Denial of Service | 12 | mitigate | SYMBOL | `test_the_enforcement_kind_classifier_fires_on_each_kind_and_on_none_of_them` -- tests/test_governance_coverage_phase_seven_security.py:977 | closed |
| T-13G-29 | Tampering | 12 | mitigate | SYMBOL | `test_the_enforcement_kind_classifier_fires_on_each_kind_and_on_none_of_them` -- tests/test_governance_coverage_phase_seven_security.py:977 | closed |
| T-13G-30 | Spoofing | 12 | mitigate | SYMBOL | `_real_header_cells` -- tests/test_governance_coverage_phase_seven_security.py:151 | closed |
| T-13G-31 | Repudiation | 12 | mitigate | SYMBOL | `test_every_phase_seven_register_row_is_one_of_the_three_enforcement_kinds` -- tests/test_governance_coverage_phase_seven_security.py:949 | closed |
| T-13G-32 | Repudiation | 12 | mitigate | SYMBOL | `test_every_phase_seven_register_row_is_one_of_the_three_enforcement_kinds` -- tests/test_governance_coverage_phase_seven_security.py:949 | closed |
| T-13G-33 | Tampering | 12 | mitigate | COMMAND | cmd `git diff -U0` shows zero deletion lines (append-only amendment) | closed |
| T-13G-34 | Repudiation | 12 | mitigate | COMMAND | cmd `git diff -U0` (AR-3 preserved) | closed |
| T-13G-35 | Elevation of Privilege | 12 | mitigate | COMMAND | cmd `git status --porcelain -- .planning/phases/07-stream-evidence-readers/` | closed |
| T-13G-36 | Tampering | 12 | mitigate | SYMBOL | `test_every_phase_seven_register_row_is_one_of_the_three_enforcement_kinds` -- tests/test_governance_coverage_phase_seven_security.py:949 | closed |
| T-13G-37 | Denial of Service | 12 | mitigate | MODULE | `tests/test_lint_line_length_regression.py` (test module present) | closed |
| T-13G-38 | Information Disclosure | 12 | accept | ACCEPT | rationale written (77 words) — two denominators, both re-runnable | closed |
| T-13G-39 | Denial of Service | 12 | accept | ACCEPT | rationale written (50 words) | closed |
| T-13G-40 | Spoofing | 13 | mitigate | SYMBOL | `test_the_phase_seven_citation_resolver_can_actually_fire` -- tests/test_governance_coverage_phase_seven_security.py:456 | closed |
| T-13G-41 | Denial of Service | 13 | mitigate | SYMBOL | `test_the_phase_seven_citation_resolver_can_actually_fire` -- tests/test_governance_coverage_phase_seven_security.py:456 (`_finding_subsections` at :363) | closed |
| T-13G-42 | Tampering | 13 | mitigate | SYMBOL | `test_a_ragged_register_row_is_a_loud_failure` -- tests/test_governance_coverage_phase_seven_security.py:638 | closed |
| T-13G-43 | Denial of Service | 13 | mitigate | SYMBOL | `_real_header_cells` -- tests/test_governance_coverage_phase_seven_security.py:151 | closed |
| T-13G-44 | Repudiation | 13 | mitigate | SYMBOL | `_declared_threats_total` -- tests/test_governance_coverage_phase_seven_security.py:847 | closed |
| T-13G-45 | Tampering | 13 | mitigate | SYMBOL | `test_the_enforcement_kind_classifier_fires_on_each_kind_and_on_none_of_them` -- tests/test_governance_coverage_phase_seven_security.py:977 | closed |
| T-13G-46 | Spoofing | 13 | mitigate | SYMBOL | `_plan_blocks` -- tests/test_governance_coverage_phase_seven_security.py:704 | closed |
| T-13G-47 | Repudiation | 13 | mitigate | SYMBOL | `_declared_unresolvable` -- tests/test_governance_coverage_phase_seven_security.py:390 (`@lru_cache` at :389) | closed |
| T-13G-48 | Tampering | 13 | mitigate | COMMAND | cmd `git diff --stat -- .planning/` (demonstration not produced by editing the register) | closed |
| T-13G-49 | Denial of Service | 13 | accept | ACCEPT | rationale written (75 words) — `_EXPECTED_PER_PLAN_CENSUS` brittleness is the point of the pin | closed |
| T-13G-50 | Denial of Service | 13 | mitigate | MODULE | `tests/test_lint_line_length_regression.py` (test module present) | closed |
| T-13G-51 | Denial of Service | 13 | accept | ACCEPT | rationale written (46 words) | closed |
| T-13G-52 | Spoofing | 14 | mitigate | SYMBOL | `_claims_ruling_without_verbatim_marker` -- tests/test_governance_coverage_certification_recommendation.py:496 | closed |
| T-13G-53 | Denial of Service | 14 | mitigate | ARTIFACT | `13-14-SUMMARY.md` records the checkpoint-scoped firing-set table (empty firing set) | closed |
| T-13G-54 | Tampering | 14 | mitigate | ARTIFACT | `13-14-SUMMARY.md` records the heading rename before/after | closed |
| T-13G-55 | Repudiation | 14 | mitigate | COMMAND | cmd `grep -n` per named symbol against the gate file that carries it | closed |
| T-13G-56 | Repudiation | 14 | mitigate | ARTIFACT | `13-REVIEW-DISPOSITIONS.md:81` self-count command, re-run by this audit, prints `23 23` | closed |
| T-13G-57 | Information Disclosure | 14 | mitigate | ARTIFACT | `13-REVIEW-DISPOSITIONS.md:15` states `six CRITICAL` and names all six IDs | closed |
| T-13G-58 | Tampering | 14 | mitigate | COMMAND | cmd `git diff --quiet -- .planning/phases/13-governance-coverage/13-REVIEW.md` exits 0 | closed |
| T-13G-59 | Elevation of Privilege | 14 | mitigate | COMMAND | cmd `git diff --quiet -- .planning/REQUIREMENTS.md` exits 0 | closed |
| T-13G-60 | Repudiation | 14 | mitigate | ARTIFACT | `13-14-SUMMARY.md` quotes the five ticked lines read back from file | closed |
| T-13G-61 | Tampering | 14 | mitigate | COMMAND | cmd `./.venv/Scripts/python.exe` re-read of ROADMAP/STATE after any SDK write | closed |
| T-13G-62 | Spoofing | 14 | mitigate | SYMBOL | `test_no_phase_thirteen_summary_claims_a_ruling_without_the_verbatim_marker` -- tests/test_governance_coverage_certification_recommendation.py:728 | closed |
| T-13G-63 | Repudiation | 14 | mitigate | ARTIFACT | `13-14-SUMMARY.md` records the reconciled suite result line | closed |
| T-13G-64 | Tampering | 14 | mitigate | ARTIFACT | `13-14-SUMMARY.md` states the modified-path list; Wave 2D paths confirmed present and unstaged | closed |
| T-13G-65 | Information Disclosure | 14 | accept | ACCEPT | rationale written (46 words) — the GOV-02 quoted-test-name defect, named not absorbed | closed |
| T-13G-66 | Denial of Service | 14 | accept | ACCEPT | rationale written (59 words) | closed |

*Status: open · closed*
*Disposition: mitigate (implementation required) · accept (documented risk) · transfer (third-party)*

**127 of 127 closed. 0 open. 0 transfer rows, so no transfer documentation was required.**

---

## Independent verification of the review-disposition closure

`13-REVIEW.md` opened 23 findings — six CRITICAL — in the two gate files the phase shipped to make
GOV-01 and GOV-04 durable. `13-REVIEW-DISPOSITIONS.md` dispositions all 23 (21 `closed`, 1
`corrected`, 1 `accept`). Because that is exactly the defect class this audit exists to catch, the
closure was re-verified here rather than accepted:

| Claim | How verified | Result |
|-------|--------------|--------|
| All 23 findings are dispositioned | the document's own row-count command, re-run | prints `23 23` |
| Every `closed` row names a check that exists | 34 distinct symbols extracted from the table and resolved by `ast.parse` against the two gate files | **34/34 present, 0 absent, 0 in the wrong file** |
| The six CRITICAL repairs are live | CR-01/02 → `_summary_state` (:424) + `_has_nonempty_line_after` (:374); CR-03 → `_section_one_rows` (:108); CR-04 → `_command_span_citations` (:215); CR-05 → `_COMMAND_ASSERTION_PATTERN` (:293); CR-06 → `_plan_blocks` (:704) + `_block_enforcement_kind` (:723) | all present |
| The gates actually run | both gate files executed under an out-of-repo `--basetemp` | `14 passed in 0.55s` |
| Each fix was observed RED first | `13-REVIEW-DISPOSITIONS.md` § Gap-closure evidence cites a per-finding pre-fix capture in the relevant `13-1N-SUMMARY.md`, including the live gate failing against the real register with `frozenset({'T-7-21','T-7-52'}) == frozenset({'T-7-52'})` | recorded, per-finding |

One line-number correction is worth repeating because the document makes it itself: WR-05's row
originally cited `:669`, which falls inside a *different* function's docstring. The named function
and leg genuinely exist; only the number was wrong, and the row records the correction in place
rather than silently amending it. See `OBS-2` below.

---

## Findings and Observations — recorded, not repaired

No finding here is a blocker. Each is either already disclosed by the phase or is an observation
this audit is obliged to record rather than fix (implementation files are read-only to this role).

### OBS-1 — Two quoted test names in `13-K-COUNT-SWEEP.md` do not exist *(disclosed; accepted as `T-13G-65`)*

Independently reproduced by this audit: of 30 distinct `test_*` names quoted in
`13-K-COUNT-SWEEP.md`, **28 resolve** to a real function or test module and **2 do not** —

- `test_the_impure_module_probe_rejects_an_impure_module` (line 296) — the real symbol is
  `test_the_purity_gate_rejects_an_impure_module`.
- `test_a_defect_in_a_later_plan_does_not_mask_an_earlier_ones_ruling` (line 368) — the real symbol
  is `test_a_defect_in_a_later_plan_is_caught_even_when_an_earlier_plan_has_no_summary`.

This is the Phase-1 defect shape exactly: a quoted "measured output" naming a check that was never
written. It is **already disclosed** in `.planning/STATE.md` § Blockers/Concerns with both correct
spellings, and in `13-REVIEW-DISPOSITIONS.md` § Named non-actions (3), and is carried as an `accept`
row with a stated reason (`T-13G-65`): it belongs to GOV-02, whose counts and `T-9-p` citation are
unaffected. The counts themselves (3 and 5) were re-verified by the disclosing record. Recorded here
so the register and the disclosure agree; not repaired, and not re-opened.

### OBS-2 — One wrong line citation inside `13-REVIEW-DISPOSITIONS.md` *(disclosed, documentation-only)*

WR-05's row cited `:669`, a line inside a neighbouring function's docstring. The row itself states
the correction, names the correct `def` (`:728`) and leg span (`:765`-`:772`), and explains why it
was recorded rather than silently amended. Verified by this audit:
`test_no_phase_thirteen_summary_claims_a_ruling_without_the_verbatim_marker` is at `:728` and
`_claims_ruling_without_verbatim_marker` at `:496`, as the corrected text says. Severity:
documentation WARNING, already carried.

### OBS-3 — Two independently-authored citation resolvers, not one shared mechanism *(disclosed; mitigation is disclosure)*

The milestone audit's F1 finding: `_collected_test_function_names` (this phase, resolving over
`07-SECURITY.md`) and `_resolve_citation` (Phase 14) are separate implementations of the same idea.
Both docstrings disclose the non-sharing as deliberate. There is no cross-check test, and none is
claimed — the mitigation *is* the disclosure. Recorded so a later reader does not assume a shared
resolver exists.

### OBS-4 — `T-7-21` remains unclassifiable *(recorded per D13-03; do not reclassify)*

`T-7-21` carries a compound `accept / mitigate` disposition across its occurrences and is declared
**unclassifiable** in `07-SECURITY.md` § Finding 3 (line 205 ff.). It was the single row the live
CR-06 gate named when driven RED against the real register. D13-03 records rather than repairs; this
audit does the same and makes no attempt to reclassify it.

### OBS-5 — Sixteen `mitigate` rows are enforced by a written artifact, not by a test or a shell command

`CLAUDE.md` permits "a specific command a reader can run" and a gate created by a task in the same
plan. These sixteen rows — `T-13-10`, `T-13-23`, `T-13-25`, `T-13-32`, `T-13-34`, `T-13-43`,
`T-13-56`, `T-13-59`, `T-13-60`, `T-13G-53`, `T-13G-54`, `T-13G-56`, `T-13G-57`, `T-13G-60`,
`T-13G-63`, `T-13G-64` — name a **task acceptance criterion over a written artifact** instead. Every
one of the sixteen artifacts was located and its required literal text confirmed present (see the
Evidence column), so none is an empty assertion. They are nevertheless the weakest class in this
register: they re-verify only as long as someone re-reads the artifact, and no test turns red if the
artifact is later edited. Named as a class so the distinction is not lost inside a uniform "closed".

### OBS-6 — A stale narrative line in `.planning/STATE.md` *(not edited by this audit)*

`.planning/STATE.md` line ~834 still reads that "Phase 13 is **not** closed; see § Blockers/Concerns,
first two entries, for the 6 unremediated criticals and the two fabricated test names." The
Blockers/Concerns entry at ~line 404 supersedes it — marked `RESOLVED (opened 2026-09-07, closed
2026-09-08 by plans 13-10..13-14)`. The two statements disagree. This audit **did not edit
`.planning/STATE.md`**: its `progress:` block is a disclosed defect under `T-14-74` that must stay
byte-exact, and the `state.*` SDK helpers rewrite it. Recorded for whoever holds the pen on that file.

### OBS-7 — Two tests are red at HEAD, and they are not this phase's surface

`test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries` and
`test_the_mutation_harness_is_not_vacuous_and_restores_every_module` are an accepted residual under
a genuine developer ruling of 2026-09-09 (Phase 14 `deferred-items.md`, D2). No full suite was run by
this audit. Recorded so their redness is not later mistaken for a Phase 13 regression.

---

## The CERT-03 checkpoint — a genuine ruling, verified as present, not re-ruled

`CLAUDE.md` § "Never re-open a genuinely-performed checkpoint" governs here, and this audit treats it
as binding.

The CERT-03 blocking checkpoint was genuinely put to the developer on **2026-09-07** and a response
was given. It is recorded verbatim in `13-09-SUMMARY.md` § "Checkpoint — Phase 13 CERT-03 re-put",
together with the command that classifies it. This audit re-ran that command read-only:

```
./.venv/Scripts/python.exe -c "import sys,pathlib;sys.path.insert(0,'tests');import test_governance_coverage_certification_recommendation as r;print(r._summary_state(pathlib.Path('.planning/phases/13-governance-coverage/13-09-SUMMARY.md').read_text(encoding='utf-8')))"
RULED
```

The classifier reproduces `RULED` at HEAD. The record labels every agent inference as an agent
inference and attributes nothing beyond the developer's quoted words to them.

GOV-04's requirement text — "no ruling is authored, inferred, or recorded" — is a constraint on the
**agent**, not a claim that no ruling exists. It is not license to treat the recorded ruling as
fabricated. **This audit did not re-rule, re-verify, qualify, or discard it**, and
`git diff --quiet -- .planning/phases/13-governance-coverage/` exits 0.

---

## Accepted Risks Log

Each entry carries the source plan's own stated rationale, attributed to that plan. This audit
accepts no new risk on the developer's behalf.

| Risk ID | Threat Ref | Rationale (as stated by the source plan) | Accepted By | Date |
|---------|------------|------------------------------------------|-------------|------|
| AR-1 | T-13-04 | The auditor cannot grade its own citations; any check plan `13-01` wrote would be the same agent certifying its own transcription. Accepted for wave 1 only; plan `13-02` creates `test_every_phase_seven_security_test_citation_resolves` and `13-03` writes the independent record | plan `13-01` | 2026-09-07 |
| AR-2 | T-13-24 | No executable check can prove the absence of a second pytest process. Controlled operationally by `<environment_invariants>` item 3; an in-suite gate would be the nested-pytest hazard D13-08 exists to avoid | plan `13-04` | 2026-09-07 |
| AR-3 | T-13-26 | No gate can decide whether a prose body "states what it delivered" — D13-10's rule is an editorial judgement. Controlled by the per-file passage capture in all three tasks' criteria and plan `13-06`'s per-file citation table | plan `13-05` | 2026-09-07 |
| AR-4 | T-13-53 | No executable check counts suite runs or proves the absence of a second process. Bound by written budget in `<environment_invariants>` items 6-7 and `13-VALIDATION.md` § Sampling Rate | plan `13-08` | 2026-09-07 |
| AR-5 | T-13-SC | No install step exists in this plan or anywhere in this phase; every artifact is markdown or a pytest file built from `pathlib`, `re`, `ast`, `pytest`. `git diff --quiet -- pyproject.toml` is the check that would catch an attempt | plans `13-01`,`03`,`04`,`05`,`06`,`07`,`08`,`09` | 2026-09-07 |
| AR-6 | T-13G-11 | WR-10: anchoring `NOT_PERFORMED_MARKER` would make a genuine *decline* harder to assert — the wrong direction. No regex distinguishes a quoted phrase from a recorded marker. Fail-closed, and `test_a_developer_response_quoting_the_not_performed_marker_classifies_defect` (`:622`) pins the behaviour | plan `13-10` | 2026-09-07 |
| AR-7 | T-13G-13 | Full-suite budget: targeted per-file commands only, citing the standing figure 1305 passed / 0 failed / 412.12s at `2c944f7202` | plan `13-10` | 2026-09-07 |
| AR-8 | T-13G-22 | CR-05 residual: `T-7-34`'s `git status --porcelain` citation satisfies `CLAUDE.md`'s letter, but its *re-runnability* is a semantic judgement no regex settles. Stated in `_cell_has_command_citation`'s docstring | plan `13-11` | 2026-09-07 |
| AR-9 | T-13G-23 | IN-03: `_COMMAND_FIRST_TOKENS` omits `grep`, so a `grep`-only control would classify `unclassified` — fail-closed and therefore safe, but narrow. Documented rather than widened | plan `13-11` | 2026-09-07 |
| AR-10 | T-13G-26 | Full-suite budget; one edited test file, every test run by `<verify>` plus the line-length gate | plan `13-11` | 2026-09-07 |
| AR-11 | T-13G-38 | No test distinguishes "this was always so" from "this changed" for a reader. The per-plan census note states that it answers a different question from the row-level figure and that no recorded figure was wrong | plan `13-12` | 2026-09-07 |
| AR-12 | T-13G-39 | Full-suite budget; verify covers the edited resolver, the certification gate, and the line-length gate | plan `13-12` | 2026-09-07 |
| AR-13 | T-13G-49 | `_EXPECTED_PER_PLAN_CENSUS` turns red on any legitimate register edit or cited-test rename — deliberately; a census that cannot drift silently is the point. Cost narrowed by a failure message naming both hypotheses | plan `13-13` | 2026-09-07 |
| AR-14 | T-13G-51 | Full-suite budget; verify covers the edited file, the sibling gate, and the line-length gate | plan `13-13` | 2026-09-07 |
| AR-15 | T-13G-65 | The `13-K-COUNT-SWEEP.md` quoted-test-name defect is a GOV-02 finding; GOV-02 verified `SATISFIED` and the counts and `T-9-p`'s citation are unaffected. Named in `13-REVIEW-DISPOSITIONS.md`'s non-actions rather than absorbed silently. **See OBS-1** | plan `13-14` | 2026-09-08 |
| AR-16 | T-13G-66 | The phase's single remaining full-suite run is taken once, in Task 1, immediately after the last code change; Tasks 2-3 edit only documents and cite that figure | plan `13-14` | 2026-09-08 |

*Accepted risks do not resurface in future audit runs.*

---

## Unregistered Flags

**None.** `## Threat Flags` appears in 2 of the 14 `13-*-SUMMARY.md` files (`13-05`, `13-07`); both
state "None", and `13-07`'s adds that nothing was found beyond what `T-13-40`..`T-13-46` and
`T-13-SC` already name. The other twelve summaries carry no such section. No new network endpoint,
auth path, file-access pattern, or schema change at a trust boundary was introduced by this phase —
its entire product is markdown documents plus two pytest files.

Per this role's own guidance, a summary's `## Threat Flags` section is not assumed to be a complete
list of new attack surface; the absence of new surface is additionally supported by
`git diff --quiet -- src/ pyproject.toml schemas/` exiting 0 across the phase.

---

## What this document does not prove

Stated plainly, in the same spirit as `07-SECURITY.md`'s own closing note.

- It verifies that each row's **named** check exists and, where cheap, that it runs. It does not
  prove that each check is *sufficient* for the threat it is attached to. Adequacy is a judgement;
  presence is what `verify-mitigations-exist` mode settles.
- The 36 `COMMAND` rows were verified as naming a concrete, runnable command with an attached
  assertion. Fourteen of the specific worktree-integrity commands were re-run by this audit and all
  exited 0; the remainder are recorded as named, not re-executed.
- The 16 `ARTIFACT` rows (OBS-5) rest on a written record, not on a test that would turn red.
- No full test suite was run. Two gate files were executed; 1307 passing tests elsewhere in the tree
  are cited from the phase's own record, not re-measured here.

---

## Security Audit Trail

| Audit Date | Threats Total | Closed | Open | Run By |
|------------|---------------|--------|------|--------|
| 2026-09-09 | 127 distinct (134 occurrences) | 127 | 0 | gsd-security-auditor |

**Environment invariants honoured.** Every Python invocation was `./.venv/Scripts/python.exe`
(T-1-28); no bare `python` was run. No `git clean`, `git reset`, `git stash`, `git checkout --`,
`ruff check --fix`, or repo-wide `ruff check src tests` was run (T-1-11). Only read-only git verbs
were used. The two pytest invocations passed an out-of-repo `--basetemp` under the auditor's own
scratchpad, so no sibling session's `tmp_path` was disturbed.

**Files written by this audit:** this file only. `git diff --quiet` exits 0 for
`.planning/phases/13-governance-coverage/`, `.planning/phases/07-stream-evidence-readers/`,
`.planning/REQUIREMENTS.md`, `.planning/ROADMAP.md`, `tests/`, `src/` and `pyproject.toml`. No
ROADMAP or REQUIREMENTS checkbox was ticked and `.planning/STATE.md` was not edited.

---

## Sign-Off

- [x] All threats have a disposition (mitigate / accept / transfer) — 111 mitigate, 16 accept, 0 transfer
- [x] Every `mitigate` row's named enforcing check resolved to a real symbol, module, command, or verified artifact
- [x] Every `accept` row carries a written rationale
- [x] Accepted risks documented in Accepted Risks Log (AR-1 … AR-16)
- [x] `threats_open: 0` confirmed
- [x] `status: verified` set in frontmatter
- [x] Implementation files unmodified

**Approval:** verified 2026-09-09 (mitigation-presence audit). Phase completion remains
re-verification's call, not this audit's.

---

*Phase: 13-governance-coverage*
*Audit mode: verify-mitigations-exist*
*Written: 2026-09-09*
