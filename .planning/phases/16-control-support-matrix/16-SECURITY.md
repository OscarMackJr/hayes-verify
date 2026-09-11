---
phase: "16"
slug: "control-support-matrix"
status: verified
# threats_open = count of OPEN threats at or above workflow.security_block_on severity (the blocking gate)
threats_open: 0
asvs_level: 1
created: "2026-09-11"
---

# Phase 16 — Security

> Per-phase security contract: threat register, accepted risks, and audit trail.
> Built by `/gsd-secure-phase` State B (from the six PLAN.md `<threat_model>` blocks and their
> SUMMARYs). `register_authored_at_plan_time: true`, ASVS level 1, `block_on: high` — so the
> workflow short-circuits to this file without spawning `gsd-security-auditor`: L1 is grep-depth,
> i.e. every enforcing check a mitigation names was confirmed to exist in the tree (per `CLAUDE.md`
> § Threat models), not re-traced end to end.

---

## Trust Boundaries

| Boundary | Description | Data Crossing |
|----------|-------------|---------------|
| Hayes working tree → published authority | Untracked and modified files sit beside tracked ones; only a git fact may admit a source (16-01) | registry rows, rules files, evaluator code |
| `../ems` → the matrix | Sibling repository read only, at a pinned commit, through the allowlisted reader (16-01) | EMS control catalog / scope YAML/JSON |
| Module prose → control | A comment claiming a check is not a check (16-01) | claim-vocabulary comments on constants |
| Registry header → registry rows | A self-inconsistent published registry must block, not be silently resolved (16-02) | `implementation_state_counts` vs row states |
| Candidate evaluator code → published condition 5 | Untracked code must never count as published by proxy (16-02) | untracked `evaluator_families/` modules |
| A green run → a proven control | A test passing over data that never exercises its arm proves nothing (16-03) | mutation-kill evidence |
| The mutant → the pytest session | A mutant leaking out of its context would corrupt later tests (16-03) | swapped module attributes |
| Candidate pass → published fields | The one crossing D16-04 exists to police (16-04) | `candidate_*` shadow block |
| On-disk candidate files → the record | Candidate content is whatever is on disk now, not a pinned authority (16-04) | working-tree reads |
| Reconciliation classification → assessment result | Spec § 6: the nine states SHALL NOT be emitted as assessment results (16-05) | `machine_support_state` tokens |
| Schema declaration → the artifact it governs | A constraint without a firing negative control is a claim (16-05) | JSON Schema constraints |
| Prose record → enforcing check | A record citing a test that does not exist reads like a control and is not one (16-06) | `16-MATRIX-DECISIONS.md` citations |
| Plan text → executor command | An unbound interpreter in plan text analyses the sibling worktree (16-06, T-1-28) | Python invocations |
| Agent → human gate | No agent may rule, or record a ruling, on a human judgement (16-06) | CTRL-04 adequacy item |

---

## Threat Register

Evidence column: the named check, confirmed present in the tree on 2026-09-11 (function `def` found
under `tests/`, or command/constraint re-run live).

| Threat ID | Category | Component | Severity | Disposition | Mitigation (enforcing check) | Status |
|-----------|----------|-----------|----------|-------------|------------------------------|--------|
| T-16-01 | Tampering | Published-mode admission of a CANDIDATE source | high | mitigate | `test_a_candidate_source_cannot_be_the_authority_that_raises_demo_eligible` (tests/test_demo0_source_classifier.py), `test_published_ledger_admission_agrees_with_classification` | closed |
| T-16-02 | Repudiation | Validation block and derived counts | high | mitigate | `test_population_validation_block_is_computed_from_the_rows`, `test_the_writer_refuses_a_count_that_contradicts_the_rows` | closed |
| T-16-03 | Tampering | Unbound interpreter in Phase 16 plan text (T-1-28) | high | mitigate | `test_no_phase_sixteen_plan_invokes_a_bare_python` (16-06; plans 16-01..05 carried this as `accept` until the gate existed) | closed |
| T-16-04 | Tampering | Protected worktree and `registry/` (T-1-11) | high | mitigate | command: `git ls-files -- registry/ \| wc -l` → `20`; `git diff --quiet -- registry/` exits 0 (both re-run 2026-09-11) | closed |
| T-16-05 | Tampering | Writes to `../ems` | high | mitigate | `test_the_allowlist_is_exactly_the_six_declared_verbs`, `test_no_reader_call_writes_the_index_of_the_repository_it_reads` (tests/test_demo0_git_reader.py) | closed |
| T-16-06 | Repudiation | Claim vocabulary on new constants | medium | mitigate | `tests/test_portfolio_enforced_claim_gate.py` (swept modules widened 13 → 14) | closed |
| T-16-07 | Denial of Service | Line-length drift in new files | medium | mitigate | `test_no_tracked_python_file_carries_an_over_length_line` (tests/test_lint_line_length_regression.py) | closed |
| T-16-08 | Tampering | A partially written matrix | medium | mitigate | `test_an_interrupted_write_leaves_the_previous_matrix_intact` | closed |
| T-16-09 | Information Disclosure | Candidate facts leaking into published evidence text | low | mitigate | `test_the_matrix_is_reproducible_from_its_named_entry_point` (plus T-16-20's isolation test) | closed |
| T-16-10 | Tampering | Precedence silently reordered | high | mitigate | `test_state_precedence_is_pinned` | closed |
| T-16-11 | Elevation of Privilege | `MACHINE_READY` reached with a machine-side condition undemonstrated | high | mitigate | `test_machine_ready_iff_six_conditions` (exhaustive) | closed |
| T-16-12 | Repudiation | Header/row contradiction silently resolved | medium | mitigate | `test_the_registry_header_findings_are_computed_not_asserted`, `test_every_supported_row_names_the_header_contradiction` | closed |
| T-16-13 | Elevation of Privilege | Untracked evaluator code treated as published (D16-01) | high | mitigate | `test_a_real_supported_row_is_blocked_by_header_and_code`, `test_evaluator_code_must_be_published_for_condition_five` | closed |
| T-16-14 | Repudiation | `blocking_reason` omitting or misordering a failed condition | medium | mitigate | `test_nine_demonstrated_and_one_other_is_ineligible`, `test_blocking_reason_order_is_numeric` | closed |
| T-16-15 | Repudiation | Inversion tests passing with the guard disabled | high | mitigate | `test_every_declared_mutant_is_killed_by_its_named_control` (M16-03..M16-06 observed RED first, `16-RED-OBSERVATIONS.md`) | closed |
| T-16-16 | Repudiation | A RED capture whose `-k` selected zero tests | medium | mitigate | command: single-selection `--collect-only` line recorded before each capture in `16-RED-OBSERVATIONS.md` (3 present) | closed |
| T-16-17 | Repudiation | Vacuous uniform condition arms (Pitfall 6) | high | mitigate | `test_condition_two_reaches_demonstrated_only_when_cleared`, `test_condition_four_reaches_each_status`, `test_condition_five_reaches_each_status`, `test_condition_six_is_never_demonstrated`, `test_conditions_seven_to_ten_reach_demonstrated` | closed |
| T-16-18 | Tampering | A mutant escaping into the session | medium | mitigate | `test_the_harness_restores_every_swapped_attribute` | closed |
| T-16-19 | Repudiation | Ledger drifting from the registry | low | mitigate | `test_the_mutation_ledger_matches_the_registry` | closed |
| T-16-20 | Tampering | Candidate values leaking into published eligibility, state or counts | critical | mitigate | `test_candidate_isolation_holds` (observed RED under M16-07/M16-08), kept in `test_every_declared_mutant_is_killed_by_its_named_control` | closed |
| T-16-21 | Repudiation | Candidate content presented as pinned authority | medium | mitigate | `test_candidate_reads_are_labelled_working_tree` | closed |
| T-16-22 | Elevation of Privilege | Publishing the candidate set (out of scope) | high | mitigate | command: `git ls-files -- registry/` → `20`; `git diff --cached --name-only -- registry/` empty (both re-run 2026-09-11) | closed |
| T-16-23 | Tampering | A second, divergent classifier for candidate paths | medium | mitigate | `test_the_candidate_ledger_is_classified_by_the_shared_classifier` | closed |
| T-16-24 | Tampering | An unprefixed key inside the candidate block | medium | mitigate | schema constraint `propertyNames: {"pattern": "^candidate_"}` (×2), negative control `test_an_unprefixed_candidate_key_is_rejected` | closed |
| T-16-25 | Tampering | A glob-sourced path escaping the repository | low | mitigate | `test_path_git_state_refuses_an_unconfirmed_root_or_a_non_relative_path` (tests/test_demo0_git_reader.py) | closed |
| T-16-26 | Tampering | Two § 12 concepts collapsed into one field | high | mitigate | `test_concept_vocabularies_disjoint`, `test_no_field_accepts_another_concepts_values` | closed |
| T-16-27 | Repudiation | A machine-support state presented as a result | high | mitigate | `test_result_shaped_fields_carry_no_machine_support_state` | closed |
| T-16-28 | Tampering | A literal target count governing eligibility | high | mitigate | `test_no_literal_governs_eligibility`, `test_the_demo_eligible_count_is_derived_from_the_rows` | closed |
| T-16-29 | Tampering | The schema admitting contradictory rows | medium | mitigate | `test_an_eligible_row_with_an_undemonstrated_condition_is_rejected`, `test_machine_ready_with_an_undemonstrated_machine_condition_is_rejected` | closed |
| T-16-30 | Repudiation | A reject-everything schema passing every negative control | medium | mitigate | `test_a_well_formed_matrix_validates` | closed |
| T-16-31 | Repudiation | Decision record citing tests that do not exist | high | mitigate | `test_every_test_the_decision_record_cites_exists` | closed |
| T-16-32 | Repudiation | Required positions missing from the record | medium | mitigate | `test_the_decision_record_states_the_required_positions` | closed |
| T-16-33 | Repudiation | A new full-suite failure rounded into the residual | high | mitigate | command: node-ID reconciliation — both residual IDs (RED-2, RED-3) recorded verbatim in `16-MATRIX-DECISIONS.md` § 11; run `2 failed, 1732 passed` | closed |
| T-16-34 | Spoofing | An agent-authored ruling on the CTRL-04 adequacy item | high | accept | No agent ruling exists; see Accepted Risks Log | closed |

*Status: open · closed · open — below high threshold (non-blocking)*
*Severity: critical > high > medium > low — only open threats at or above workflow.security_block_on count toward threats_open*
*Disposition: mitigate (implementation required) · accept (documented risk) · transfer (third-party)*

---

## Accepted Risks Log

| Risk ID | Threat Ref | Rationale | Accepted By | Date |
|---------|------------|-----------|-------------|------|
| AR-16-01 | T-16-34 | No test can settle the adequacy of a prose position, so the only valid control is a human judgement (`CLAUDE.md` § Human checkpoints). The phase contains no checkpoint and no agent-authored ruling; the item was left to `/gsd-verify-work`. There, the developer answered `pass` verbatim to `16-UAT.md` test 1 on 2026-09-11 — a genuine human response, recorded as given. | Plan `16-06` threat disposition (planner); the underlying judgement was made by the developer in `16-UAT.md` | 2026-09-11 |

---

## Security Audit Trail

| Audit Date | Threats Total | Closed | Open | Run By |
|------------|---------------|--------|------|--------|
| 2026-09-11 | 34 | 34 | 0 | `/gsd-secure-phase` orchestrator, L1 short-circuit (no auditor spawned). Every named test function confirmed defined under `tests/`; command/constraint rows T-16-04, T-16-16, T-16-22, T-16-24, T-16-33 re-checked live. Taken while the code-review fix for `16-REVIEW.md` CR16-01..03 (candidate-mode test-evidence loader, which T-16-20's mitigation covers) was in progress. Note on ordering: this file was first committed *before* that confirmation, swept by accident into the fixer's stray commit `cb0bfba619` ("test message"; see `16-REVIEW-FIX.md` § Incident). The post-fix confirmation followed: orchestrator re-ran `tests/test_demo0_*.py tests/test_portfolio_enforced_claim_gate.py tests/test_lint_line_length_regression.py` → `396 passed`, `test_candidate_isolation_holds` among them, and published fields byte-identical to the pre-fix artifact. |

---

## Sign-Off

- [x] All threats have a disposition (mitigate / accept / transfer)
- [x] Accepted risks documented in Accepted Risks Log
- [x] `threats_open: 0` confirmed
- [x] `status: verified` set in frontmatter

**Approval:** verified 2026-09-11 (L1 grep-depth, orchestrator)
