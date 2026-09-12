---
phase: "17"
slug: "execution-path-external-target-reconciliation"
status: verified
# threats_open = count of OPEN threats at or above workflow.security_block_on severity (the blocking gate)
threats_open: 0
asvs_level: 1
created: "2026-09-12"
---

# Phase 17 — Security

> Per-phase security contract: threat register, accepted risks, and audit trail.
> Built by `/gsd-secure-phase` State B (from the six PLAN.md `<threat_model>` blocks; no SUMMARY
> carried a `## Threat Flags` section, so the register comes wholly from the plans).
> `register_authored_at_plan_time: true`, ASVS level 1, `block_on: high` — so the workflow
> short-circuits to this file without spawning `gsd-security-auditor`: L1 is grep-depth, i.e. every
> enforcing check a mitigation names was confirmed to exist in the tree (per `CLAUDE.md`
> § Threat models), not re-traced end to end.

**Register arithmetic.** The six plans contain 41 register rows over 40 distinct threat IDs.
`T-17-09` is written twice: plan `17-01` carries it as `accept`/medium because the enforcing gate
did not yet exist, and plan `17-06` Task 1 creates that gate and re-dispositions it `mitigate`/high.
The later row supersedes — the same hand-off pattern Phase 16 used for `T-16-03`. This file records
40 threats, with `T-17-09` at its final disposition and the superseded row noted in its evidence
cell.

---

## Trust Boundaries

| Boundary | Description | Data Crossing |
|----------|-------------|---------------|
| Untracked working tree → baseline | Registry and family bytes can change under unrelated Wave 2D work; only the committed manifest is a baseline (17-01) | `evaluator_registry.py`, `evaluator_families/*.py` bytes |
| New module → the execution path | The module reads the path's bytes; importing it would pull `subprocess` in through `provenance` (17-01) | import closure of `cli.main` |
| Module prose → control | A docstring saying "unchanged" is not a check (17-01, CLAUDE.md) | claim-vocabulary comments |
| Evidence → answer | An answer typed as a literal reads exactly like a derived one (17-02) | `Q1..Q6` answer values |
| Answer → conclusion | Phase 19 emits `generic_cli_demo_ready` from this artifact (17-02) | conclusion and `published_gap` |
| Untracked spec text → quotation | The spec file is untracked; its § 8 / § 11 text is re-read and compared exactly (17-02, 17-04) | quoted question and criterion text |
| Candidate evaluator code → published conclusion | Untracked code must never raise demo readiness (17-03) | `candidate_delta` block |
| Untracked working tree → permanent tests | Wave 2D edits must not turn a DEMO-0 test red (17-03, D17-03) | reproducibility comparison keys |
| Roadmap mention → authorization | A name in planning prose must never read as an approved target (17-04) | Telerik, PBCONNECT, Hometown, Bluto |
| Artifact → Phase 19 | `external_target_class` is emitted from here (17-04) | `BLOCKED` class token |
| Module → network | Criteria work must contact nothing (17-04) | import closure, git verb allowlist |
| Schema text → control | A schema keyword that never rejects anything is not a control (17-05, CLAUDE.md) | JSON Schema constraints |
| Prose record → enforcing check | A record citing a test that does not exist reads like a control (17-06) | `17-RECONCILIATION-DECISIONS.md` citations |
| Plan text → executor command | An unbound interpreter analyses the sibling worktree (17-06, T-1-28) | Python invocations in plan text |
| Agent → human gate | No agent rules, or records a ruling, on a human judgement (17-06) | the two adequacy items |

---

## Threat Register

Evidence column: the named check, confirmed present in the tree on 2026-09-12 (function `def` found
under `tests/`, schema constraint read out of the schema file, or command re-run live).

| Threat ID | Category | Component | Severity | Disposition | Mitigation (enforcing check) | Status |
|-----------|----------|-----------|----------|-------------|------------------------------|--------|
| T-17-01 | Tampering | CLI or tracked closure edited during DEMO-0 | high | mitigate | `test_the_tracked_evaluate_closure_is_byte_identical_to_v2_1`; command `git diff --quiet 85ddb928… -- <seven paths>` re-run 2026-09-12, exit 0 | closed |
| T-17-02 | Tampering | Manifest baseline re-captured later, silently moving the guard | high | mitigate | `test_the_manifest_writer_refuses_to_overwrite_a_baseline`; manifest confirmed tracked and `git diff --quiet` exit 0 (re-run 2026-09-12) | closed |
| T-17-03 | Repudiation | Untracked files claimed "unchanged since pre-milestone" | high | mitigate | `test_the_committed_manifest_states_pre_milestone_identity_unresolved`; `pre_milestone_identity: UNRESOLVED` + `claim_scope` read out of the committed manifest | closed |
| T-17-04 | Tampering | Manifest edited in the working tree so the check compares against a forged baseline | medium | mitigate | `test_the_manifest_check_refuses_a_modified_or_untracked_baseline` | closed |
| T-17-05 | Elevation of Privilege | A new import sneaking the registry into the closure | high | mitigate | `test_the_evaluate_closure_is_derived_from_cli_main_and_pinned`, `test_the_closure_walker_fires_on_a_synthetic_importer` (RED recorded, `17-RED-OBSERVATIONS.md` — three verbatim RED outputs) | closed |
| T-17-06 | Information Disclosure | New module reaching the network | high | mitigate | `test_no_network_import_in_the_execution_path_reconciliation_module`; `tests/test_demo0_git_reader.py::test_the_allowlist_is_exactly_the_six_declared_verbs`; every run under `-p tests.aa4_suite_netblock` | closed |
| T-17-07 | Tampering | Third-party internals (jsonschema) opening a socket, beyond the walker's first-party boundary | low | mitigate | `tests/aa4_suite_netblock.py` confirmed present; `NetworkAccessBlockedError` raised on `connect`/`getaddrinfo` | closed |
| T-17-08 | Tampering | Phase 15 discovery reclassified by the new module's tokens | medium | mitigate | `test_the_reconciliation_module_does_not_perturb_phase_fifteen_component_discovery` | closed |
| T-17-09 | Tampering | Unbound interpreter in Phase 17 plan text (T-1-28) | high | mitigate | `test_no_phase_seventeen_plan_invokes_a_bare_python` (created by 17-06 Task 1, reusing `tests/test_demo0_phase_governance.py` helpers). Supersedes the `accept`/medium row in 17-01, which was accepted only because this gate did not yet exist | closed |
| T-17-10 | Tampering | Protected worktree (T-1-11) | high | mitigate | command: `git status --porcelain \| grep -c '^ M'` → `7`, re-run 2026-09-12, matching the plan's expected figure; lint scoped to edited files | closed |
| T-17-11 | Denial of Service | Line-length drift in new files | medium | mitigate | `tests/test_lint_line_length_regression.py::test_no_tracked_python_file_carries_an_over_length_line` | closed |
| T-17-12 | Repudiation | An answer with no citation | high | mitigate | `test_an_answer_without_a_citation_is_refused`; RED-first as mutant M17-01 (verbatim RED output recorded) | closed |
| T-17-13 | Repudiation | A citation naming a test or line that does not exist | high | mitigate | `test_every_answer_carries_a_resolving_citation` | closed |
| T-17-14 | Tampering | `generic_cli_demo_ready` written rather than derived | high | mitigate | `test_generic_cli_demo_ready_is_derived_from_the_six_answers` | closed |
| T-17-15 | Tampering | An answer tuned toward the expected table | high | mitigate | `test_each_answer_agrees_with_its_evidence` (re-derives independently, never calls the module's own predicates) | closed |
| T-17-16 | Tampering | Spec § 8 quotation drifting from the normative text | medium | mitigate | `test_the_six_questions_are_quoted_verbatim_from_spec_section_8`; build-time refusal `load_section_8_questions` (`EXIT_RECONCILIATION_REFUSED = 6`), both confirmed present | closed |
| T-17-17 | Information Disclosure | The D17-05 fixture run reaching a real repository or a subprocess | medium | mitigate | `tmp_path` only + monkeypatched `hayes_verify.provenance.git_commit_sha`; run loads `-p tests.aa4_suite_netblock` (plugin confirmed present) | closed |
| T-17-18 | Tampering | A partially written artifact | medium | mitigate | `test_an_interrupted_write_leaves_the_previous_reconciliation_intact` | closed |
| T-17-19 | Tampering | Discovery reclassified by the new schema or artifact | medium | mitigate | 17-01's `test_the_reconciliation_module_does_not_perturb_phase_fifteen_component_discovery`, re-run with both files present | closed |
| T-17-20 | Tampering | Candidate value leaking into `generic_cli_demo_ready` or `published_gap` | high | mitigate | `test_candidate_isolation_holds_for_the_conclusion_and_gap`, observed RED against M17-02/M17-03 | closed |
| T-17-21 | Tampering | An answer made inert so the conclusion ignores it | high | mitigate | `test_flipping_any_single_answer_changes_the_conclusion_or_gap` (kills M17-04..M17-09; M17-04 RED recorded verbatim) | closed |
| T-17-22 | Repudiation | Absent files reported as byte differences (overstating D17-04) | medium | mitigate | `test_the_divergence_comparison_distinguishes_absent_from_different` | closed |
| T-17-23 | Denial of Service | A permanent test going red on unrelated Wave 2D edits | medium | mitigate | `test_the_reproducibility_comparison_excludes_only_untracked_derived_keys` | closed |
| T-17-24 | Repudiation | The mutation ledger drifting from the registry | low | mitigate | `test_the_mutation_ledger_matches_the_registry` in `test_demo0_execution_path_reconciliation_mutation_kills.py` (:594), reading `17-MUTATION-LEDGER.md`; ledger declares exactly M17-01..M17-09 | closed |
| T-17-25 | Tampering | Blob reads at the three Wave 2D commits requiring a fetch | medium | mitigate | reads go only through `read_blob_bytes_at` (`cat-file`), pinned by `test_the_allowlist_is_exactly_the_six_declared_verbs` | closed |
| T-17-26 | Elevation of Privilege | A target named as a candidate | high | mitigate | schema `candidates` `maxItems: 0` (read out of the schema file); `test_no_target_is_named_as_a_candidate` | closed |
| T-17-27 | Repudiation | A roadmap name or repository identifier leaking elsewhere in the artifact | high | mitigate | `test_a_roadmap_name_anywhere_else_in_the_artifact_is_refused` (planted mutants; `observe_confinement_red()` RED recorded verbatim) | closed |
| T-17-28 | Repudiation | Criteria quoted inexactly | medium | mitigate | `test_the_eight_criteria_are_quoted_verbatim_from_spec_section_11`; build-time refusal `load_section_11_criteria` (`EXIT_CRITERIA_REFUSED = 6`), both confirmed present | closed |
| T-17-29 | Spoofing | `external_target_class` fabricated to avoid BLOCKED | high | mitigate | schema `"external_target_class": {"const": "BLOCKED"}` (read out of the schema file); `test_the_external_target_class_is_blocked_with_an_exact_reason` | closed |
| T-17-30 | Information Disclosure | Contacting an external target | high | mitigate | `test_no_network_import_in_the_external_target_criteria_module`; netblock plugin; git verb allowlist test | closed |
| T-17-31 | Repudiation | Roadmap cited as evidence | medium | mitigate | schema `"authority_admitted": {"const": false}` (read out of the schema file); `test_the_roadmap_document_is_recorded_as_non_authority` | closed |
| T-17-32 | Repudiation | An unfamiliar bare repository name not matching any pattern | low | accept | Undetectable by pattern; see Accepted Risks Log | closed |
| T-17-33 | Tampering | Discovery item 14 matching a `record_kind` key | medium | mitigate | `test_the_criteria_module_does_not_perturb_phase_fifteen_component_discovery` | closed |
| T-17-34 | Tampering | An EXEC schema constraint that accepts what it should refuse | medium | mitigate | `test_an_unknown_key_is_rejected_inside_every_nested_object` (:163) and `test_an_out_of_vocabulary_value_is_rejected_for_every_closed_enum` (:172) **in `test_demo0_execution_path_reconciliation_schema.py`** — 16 controls in that file; schema carries 36 `additionalProperties: false` | closed |
| T-17-35 | Tampering | A TGT schema constraint that accepts a candidate or non-BLOCKED class | high | mitigate | `test_a_candidate_is_rejected`, `test_a_class_other_than_blocked_is_rejected`; schema carries 8 `additionalProperties: false` and five `const` pins | closed |
| T-17-36 | Tampering | Schema enums drifting from module constants | low | mitigate | `test_the_schema_enums_match_the_module_constants`, `test_the_criteria_schema_enums_match_the_module_constants` | closed |
| T-17-37 | Repudiation | Record citing tests that do not exist | high | mitigate | `test_every_test_the_phase_seventeen_record_cites_exists` | closed |
| T-17-38 | Repudiation | Scope overclaim for the untracked files, or a Phase 19 re-check recorded as done | high | mitigate | `test_the_phase_seventeen_record_states_the_required_positions` (requires "UNRESOLVED", "unchanged since the Phase 17 snapshot", "not yet performed") | closed |
| T-17-39 | Repudiation | A new full-suite failure rounded into the residual | high | mitigate | node-ID reconciliation recorded verbatim in `17-RECONCILIATION-DECISIONS.md` § 12: run `3 failed, 1936 passed in 706.00s`, all three `FAILED` lines transcribed, the third recorded as a finding and **not** smoothed into the accepted two-ID residual | closed |
| T-17-40 | Spoofing | An agent-authored ruling on any adequacy judgement | high | accept | No agent ruling exists; see Accepted Risks Log | closed |

*Status: open · closed · open — below high threshold (non-blocking)*
*Severity: critical > high > medium > low — only open threats at or above workflow.security_block_on count toward threats_open*
*Disposition: mitigate (implementation required) · accept (documented risk) · transfer (third-party)*

**Tally:** 40 threats — 22 high, 14 medium, 4 low, 0 critical. 38 `mitigate`, 2 `accept`. All 40 closed.

---

## Accepted Risks Log

| Risk ID | Threat Ref | Rationale | Accepted By | Date |
|---------|------------|-----------|-------------|------|
| AR-17-01 | T-17-32 | The confinement check detects the four roadmap names, URL schemes, git remotes and known hosts only; an arbitrary unknown bare repository name is undetectable by pattern. Accepted because the artifact is built from constants and spec/roadmap line numbers only, and the candidate list is schema-empty (`candidates` `maxItems: 0`, confirmed in the schema) — so there is no field in which such a name could be admitted. | Plan `17-04` threat disposition (planner) | 2026-09-12 |
| AR-17-02 | T-17-40 | No test can settle the adequacy of a prose position, so the only valid control is a human judgement (`CLAUDE.md` § Human checkpoints). Plan `17-06` created no checkpoint and recorded no ruling; `17-RECONCILIATION-DECISIONS.md` § 1 states this explicitly and defers both adequacy items to `/gsd-verify-work`. There, on 2026-09-12, the developer answered `pass` verbatim to `17-UAT.md` tests 1 and 2 — given directly in the orchestrator session, not relayed through a subagent prompt, and recorded as given with provenance. | Plan `17-06` threat disposition (planner); the underlying judgements were made by the developer in `17-UAT.md` | 2026-09-12 |

---

## Security Audit Trail

| Audit Date | Threats Total | Closed | Open | Run By |
|------------|---------------|--------|------|--------|
| 2026-09-12 | 40 | 40 | 0 | `/gsd-secure-phase` orchestrator, L1 short-circuit (no auditor spawned; `register_authored_at_plan_time: true`, `asvs_level: 1`, `block_on: high`). All 38 named test functions confirmed defined under `tests/`. Schema rows (T-17-26, T-17-29, T-17-31, T-17-34, T-17-35) read directly out of the schema files rather than trusted from plan text. Command rows re-run live: T-17-01 `git diff --quiet` exit 0; T-17-02/T-17-04 manifest tracked and unmodified, exit 0; T-17-10 ` M` porcelain count `7`. **Two rows were initially flagged and cleared:** a first name-sweep reported T-17-34's controls resolving to `test_demo0_authority_record_schema.py` (Phase 15) and T-17-24's to `test_demo0_control_support_matrix_mutation_kills.py` (Phase 16). Both were false alarms of first-match-only reporting — Phase 17 carries its own copies in `test_demo0_execution_path_reconciliation_schema.py` (:163, :172) and `test_demo0_execution_path_reconciliation_mutation_kills.py` (:594, reading `17-MUTATION-LEDGER.md`, M17-01..09). Neither mitigation pointed at another phase's control. No SUMMARY carried a `## Threat Flags` section; the register is wholly plan-authored. |

---

## Sign-Off

- [x] All threats have a disposition (mitigate / accept / transfer)
- [x] Accepted risks documented in Accepted Risks Log
- [x] `threats_open: 0` confirmed
- [x] `status: verified` set in frontmatter

**Approval:** verified 2026-09-12 (L1 grep-depth, orchestrator)
