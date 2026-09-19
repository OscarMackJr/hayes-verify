---
phase: "22"
slug: "ems-classification-applicability-resolution"
# status lifecycle: draft (seeded by plan-phase) -> validated (set by validate-phase)
status: validated
nyquist_compliant: true
wave_0_complete: true
created: "2026-09-19"
---

# Phase 22 — Validation Strategy

> Reconstructed after execution (State B: no VALIDATION.md existed). Every row below was run on
> 2026-09-19; statuses are observed results, not plan claims.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest >=8,<9 (pyproject.toml) |
| **Config file** | pyproject.toml [tool.pytest.ini_options] (basetemp .pytest-temp, gitignored) |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_applicability_working_tree.py tests/test_demo1a_phase22_governance.py` |
| **Phase file command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_applicability_resolution.py` (background it; ~3.5 min) |
| **Full suite command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock` (background it; 8.5-30 min) |
| **Estimated runtime** | quick ~10 s; phase file ~212 s |

---

## Sampling Rate

- **After every task commit:** the quick run command plus the phase file command (backgrounded)
- **After every plan wave:** `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_*.py`
- **Before `/gsd-verify-work`:** full suite green apart from the carried line-length debt
- **Max feedback latency:** ~212 seconds (the applicability file)

---

## Requirement / Success-Criterion Map

| Requirement | ROADMAP SC | Behaviour | Verifying tests (file: `tests/test_demo1a_applicability_resolution.py` unless noted) | Status |
|-------------|-----------|-----------|--------------------------------------------------------------------------------------|--------|
| APPLIC-01 | 1 | Resolution reads only the confirmed pin's committed objects | `test_the_confirmed_pin_equals_the_developer_ruling_record`, `test_the_confirmed_pin_is_not_inherited_from_the_phase_fifteen_constant`, `test_the_pin_equality_check_is_load_bearing`, `test_a_malformed_commit_or_unconfirmed_root_raises_rather_than_refusing`, `test_a_source_absent_from_the_pinned_tree_is_refused_with_no_citation`, `test_a_non_regular_tree_entry_at_the_authority_path_is_refused_as_authority`, `test_the_citation_blob_is_confirmed_by_an_independent_tree_walk` | COVERED |
| APPLIC-01 | 1 | Candidate sources refused through AUTH-02's classifier, not a reimplementation | `test_the_resolver_delegates_classification_rather_than_re_deriving_it` (monkeypatches `classify_source` to CANDIDATE; answer must change) | COVERED |
| APPLIC-01 | 1 | Working-tree EMS file never admitted as authority | `tests/test_demo1a_applicability_working_tree.py`: `test_a_working_tree_authority_reaching_not_applicable_is_never_admitted`, `test_a_working_tree_authority_cannot_displace_the_committed_rule` | COVERED (gap filled 2026-09-19; was PARTIAL) |
| APPLIC-02 | 2 | Unknown/unresolvable never falls through to `NOT_APPLICABLE` or supported | `test_an_unknown_or_absent_classification_fact_never_reaches_not_applicable`, `test_every_one_of_the_eighty_controls_resolves_unresolved_and_never_not_applicable`, `test_every_refusal_member_carries_a_terminal_unresolved_applicability`, `test_a_recognised_rule_with_no_authority_refuses_even_when_classification_resolves`, `test_unrecognised_not_applicable_semantics_refuse`, `test_an_unrecognised_classification_vocabulary_refuses`, `test_a_control_default_other_than_unresolved_refuses`, `test_an_unrecognised_not_applicable_authority_refuses`, `test_the_pure_walk_treats_a_non_string_fact_as_unknown`, `test_a_malformed_target_classification_raises_the_precondition_error`, plus the `*_is_load_bearing` legs | COVERED |
| APPLIC-02 | 2 | Positive reachability (the ban is not vacuous) | `test_a_synthetic_rule_reaches_not_applicable`, `test_a_synthetic_rule_reaches_applicable`, `test_the_unperturbed_semantics_fixture_reaches_not_applicable` | COVERED |
| APPLIC-03 | 3 | Every resolved applicability cites its EMS rule source | `test_every_real_resolution_carries_exactly_one_citation_naming_the_read_blob`, `test_every_citation_validates_against_the_shipped_definition`, `test_the_citation_validates_against_the_shipped_applicability_rule_citation_definition`, `test_a_resolution_with_its_citation_removed_is_reported_uncited`, `test_a_citation_that_is_not_the_authority_shape_is_reported_uncited`, `test_the_citation_shape_check_is_load_bearing`, `test_the_uncited_partition_is_derived_from_the_declared_code_tuple`, `test_an_unread_code_record_that_is_not_unresolved_is_reported` | COVERED |
| Governance | — | Phase-22 documents carry no bare interpreter spelling (T-1-28) | `tests/test_demo1a_phase22_governance.py` (6 tests) | COVERED |

Plans 22-02..22-11 are gap closures and hardening of these same three requirements; their
must_haves are exercised by the refusal, load-bearing and citation legs above (292 tests in the
phase file, all green).

*Status: COVERED · PARTIAL · MISSING*

---

## Wave 0 Requirements

Existing infrastructure covers all phase requirements.

---

## Manual-Only Verifications

None. No human checkpoint exists in this phase.

---

## Carried Review Debt (recorded, not gaps)

| ID | Source | Summary |
|----|--------|---------|
| GC2-WR-01 | 22-REVIEW-GAPCLOSURE-2.md | Strict reader accepts lone-surrogate escapes; parser differential can bypass the ambiguity refusal |
| GC2-WR-02 | 22-REVIEW-GAPCLOSURE-2.md | The `isprintable` conjunct of the authority-ref clause is deletable with all tests green |
| GC2-IN-01 | 22-REVIEW-GAPCLOSURE-2.md | `1e400` / `-1e400` parse to infinity with no refusal |
| GC-IN-02 | 22-REVIEW-GAPCLOSURE.md | Citation gate proves shape, not provenance (any 40-hex commit and blob) |
| IN-03 | 22-REVIEW.md | Passthrough fields recorded unvalidated, even under a semantics refusal |
| IN-04 | 22-REVIEW.md | Test helper `_with` shadows the imported `copy` module |
| IN-05 | 22-REVIEW.md | Three consecutive blank lines before the 22-04 section |
| IN-06 | 22-REVIEW.md | Governance reach check declares only four PLAN files; its non-vacuity leg tests set subtraction |
| cited-unread-record | 22-REVIEW-GAPCLOSURE-2.md | Known-open observation carried unchanged |

Also carried: `tests/test_lint_line_length_regression.py` reads 1 failed, 7 passed (pre-existing).

---

## Validation Audit 2026-09-19

| Metric | Count |
|--------|-------|
| Gaps found | 1 (APPLIC-01 working-tree leg PARTIAL) |
| Resolved | 1 |
| Escalated | 0 |

Observed runs:

- `tests/test_demo1a_applicability_resolution.py`: 292 passed in 212.25s
- `tests/test_demo1a_applicability_working_tree.py`: 2 passed in 5.48s

---

## Validation Sign-Off

- [x] All requirements have an automated verify command
- [x] Sampling continuity: no 3 consecutive tasks without automated verify
- [x] Wave 0 covers all MISSING references
- [x] No watch-mode flags
- [x] `nyquist_compliant: true` set in frontmatter

**Approval:** validated 2026-09-19 (agent audit; no human ruling recorded or implied)
