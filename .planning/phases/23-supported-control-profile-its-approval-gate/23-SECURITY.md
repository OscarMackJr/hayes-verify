---
phase: 23-supported-control-profile-its-approval-gate
audited: 2026-09-20
auditor: gsd-security-auditor
head_commit: 9ce9a927f0a84301ac1701187212173517429142
branch: planning/aa4-d8-milestone
asvs_level: 2
threats_total: 99
threats_closed: 99
threats_open: 0
threats_mitigate: 95
threats_accept: 4
unregistered_flags: 1
observations: 3
status: secured
---

# Phase 23: Security Audit

**Standard audited against:** `CLAUDE.md` § Threat models. Every `mitigate` row must name an
executable check — a test function, a schema constraint, or a specific runnable command — or carry
`accept` with a rationale. A row asserting a control that does not exist is the defect this audit
exists to find.

**What this audit adds over the row-level audits already performed.** The orchestrator's script
audits established that every `mitigate` row names a check and that every named check *exists*.
This audit read the named checks' bodies and traced the call paths they claim to constrain, and it
re-ran six of the seven Phase 23 test files. The question it was written to answer is the one a
name-existence audit cannot: does the named check actually constrain the behaviour its row claims?

## Scope and method

Registers were parsed from the **last** `<threat_model>` opening tag in each of the thirteen plans
(`23-01-PLAN.md` .. `23-13-PLAN.md`); the plans embed the literal tag inside verify one-liners and a
first-match parse reports zero rows. The parsed row count was asserted before any conclusion was
drawn from it.

| Measure | Value |
|---|---|
| Plans parsed | 13 |
| STRIDE rows | 99 (9, 10, 10, 10, 6, 6, 10, 8, 6, 6, 6, 6, 6) |
| Dispositions | 95 `mitigate`, 4 `accept` |
| Malformed rows (wrong cell count) | 0 |
| Distinct `::test_` names cited | 138 (161 citations) |
| Cited names absent from the tests tree | 0 |

Every command below was run with the bound interpreter `./.venv/Scripts/python.exe` (T-1-28). No
source file, test file, `docs/demo1a/` record, `STATE.md`, `ROADMAP.md`, `REQUIREMENTS.md` or
`23-CHECKPOINT-PROFILE-REVIEW.md` was modified. No `git clean`, `reset`, `stash`, `checkout --` or
`restore` was run. `23-SECURITY.md` is the only file this audit created.

### Test runs performed

Six of the seven Phase 23 test files were run, one at a time, narrowly selected, with
`-p tests.aa4_suite_netblock` and no `--basetemp`. **158 tests, 0 failures.**

| Tag | File | Result |
|---|---|---|
| `[AG]` | `tests/test_demo1a_profile_approval_gate.py` | 51 passed (75.67s) |
| `[AN]` | `tests/test_demo1a_profile_ancestry.py` | 16 passed (100.51s) |
| `[CO]` | `tests/test_demo1a_profile_conditions.py` | 43 passed (34.36s) |
| `[BD]` | `tests/test_demo1a_profile_boundaries.py` | 15 passed (1.76s) |
| `[CK]` | `tests/test_demo1a_profile_checkpoint_record.py` | 16 passed (0.85s) |
| `[RC]` | `tests/test_demo1a_profile_records.py` | 17 passed (25.32s) |
| `[GV]` | `tests/test_demo1a_phase23_governance.py` | run after this file was written — see § Governance sweep |

`[NR]` marks a named check that exists as a top-level `def` in a pre-existing file outside the
phase's own test surface and was **not** re-run here (the full suite is out of scope). `[CMD]`
marks a named command; the standing subset was re-run, the per-task one-shot subset was not.

### Named commands re-run in this audit

| Command | Result |
|---|---|
| `git status --porcelain` line count (override 14) | **265** — the declared baseline, unchanged |
| `git diff --quiet --` over the checkpoint record, review packet, ruling outcome and `docs/demo1a/` (override 39) | `EXIT=0` |
| `git diff --quiet 23094e6877a3a12e81c5facfd2c1212563a38d11 --` over the two C2 schemas, the Phase 21 gate, the Phase 21 ancestry module and its test file (override 28) | `EXIT=0` |
| `git diff --quiet -- src/ schemas/` | `EXIT=0` |
| `../ems` HEAD against `CONFIRMED_EMS_PIN` (override 27) | `62a8955dc2...` equals the pin; porcelain 116 lines — no Hayes write reached `../ems` |

The per-commit `git show --name-status --format= HEAD` and RED-file numstat checks named by the
worktree rows are one-shot execution-time evidence recorded in each plan's SUMMARY; they were not
re-run, and that is stated rather than implied.

## Answers to the four audit questions

### 1. Does each named check constrain what its row claims?

**Yes, for every row read.** This was checked by reading the test body, not the test name. The
pattern Phase 23 uses throughout is sound and was verified, not assumed:

- Every `..._is_load_bearing` item measures the real refusal first, then rebinds the *named module
  attribute the code resolves through globals at call time*, then observes the refusal disappear.
  The rebinding is genuinely observable because `approved_profile_refusal` walks `_APPROVAL_CHECKS`
  and resolves each predicate through `globals()[predicate]` inside the loop
  (`demo1a_profile_approval_gate.py:628-631`) rather than closing over it. A mutation applied to
  any of these tests would flip its result.
- `_condition_two`'s load-bearing leg (`[CO]`
  `::test_the_condition_two_vocabulary_check_is_load_bearing`) feeds an unrecognised token paired
  with a **resolving** reason code, which is the only input shape for which the vocabulary check is
  the sole thing between the record and the authority-present branch. Had it used a non-resolving
  code, neutralising the predicate would have hit the second guard and the leg would have proved
  nothing. It does not; the test is correct where it would have been easy to be wrong.
- `::test_the_first_ruled_version_check_is_load_bearing` (`[AN]`) is the direct repair of IN-04: it
  reproduces the old `any(...)` assertion verbatim in shape, shows it still passes under a
  one-ruled-item rebinding, and shows the new `all(...)` derivation reports
  `RULING_COMMIT_NOT_FULLY_RULED`. That is a genuine distinguishing leg.
- `::test_the_derived_chain_is_load_bearing` (`[AG]`) rebinds `_APPROVAL_CHECKS` to *the same nine
  pairs in a different order* and observes a doubly-wrong profile report the other code. Nothing but
  the order can explain the change.
- `::test_the_row_owner_invariant_is_load_bearing` (`[CO]`) rebinds `_require_owned_row` and
  observes R4 admit the unowned row again while the other five rules still refuse — the exact
  asymmetry `23-REVIEW.md` WR-05 reproduced.

Two structural claims were traced rather than taken from prose. `_require_owned_row` is called from
`candidate_control_ids` **and** independently from `excluded_controls`; `candidate_controls` reaches
it through `candidate_control_ids`. All three named entry points are therefore covered, which is
what T-23-89's row claims. And `_require_classification_inputs` guards **both** renderers of the
D22-07 sentence — `applicability_fact` and `_hayes_contract_fact`, the latter emitted by
`ems_authority_requests_markdown` under `EMSREQ-APPLIC-RULES` — so T-23-100's remedy is not applied
to one of two.

### 2. Do any rows sit downstream of a gate that never surfaces the case?

**One, and it is already `accept`ed as T-23-105.** I reproduced the composition by reading both
filters end to end. `pre_profile_ruling_phase_artifact_commits`
(`demo1a_profile_ancestry.py:243-257`) calls the Phase 21 walker, which builds `finding["paths"]` by
keeping only paths `is_phase_twenty_two_to_twenty_seven_path` accepts
(`demo1a_checkpoint_ancestry.py:263-268`) **before** the Phase 23 filter runs. A downstream filter
can only narrow. The Phase 23 predicate's three accepted shapes are `declared_paths`,
`.planning/phases/2[4-7]-*/`, and a `demo1a_` path outside the pinned union; the first two of those
are subsets of what Phase 21 already keeps, so the only inert case is a **declared** path that is
neither a `2[2-7]` planning directory nor a `demo1a_` namespace path. That is exactly the set
T-23-105 names. The row is accurately scoped and correctly dispositioned `accept`: no check written
in plan 23-13 could enforce coverage that does not exist, and a `mitigate` row naming one would be
the shape CLAUDE.md forbids.

A second downstream-narrowing candidate was checked and cleared: `_parsed_controls`
(`demo1a_profile_conditions.py:934-947`) still returns `[]` for an unadmitted source, but
`ems_facts` now calls `_require_admitted_sources` at its own entry before any read, so the empty
return can no longer mean "could not be read". The docstring at `:937-940` states that reasoning and
it is true of the code.

### 3. The refusal chain: first-match-wins, masking, reachability

**Declared order (11 codes), enforced order (9 chain + 2 loader) — one declaration.**
`APPROVAL_GATE_REFUSAL_CODES` is now *derived* from `_APPROVAL_CHECKS`
(`demo1a_profile_approval_gate.py:252-254`) and the chain is literally
`for code, predicate in _APPROVAL_CHECKS: if not namespace[predicate](profile, text): return code`.
First-match-wins therefore holds **by construction**, not by coincidence, and the declared order
cannot drift from the enforced one. IN-01 is genuinely closed.

Behavioural adjacency legs exist for six of the eight adjacent pairs plus three long-range pairs.
The four adjacent pairs with no direct behavioural leg — (commit, id), (id, option),
(option, date), (date, digest) — are covered by the construction above and by
`::test_the_declared_refusal_order_is_the_enforced_order`, which pins the literal eleven-code tuple
so a reader sees the order without running anything. That is adequate; I record the gap so nobody
later mistakes construction for measurement.

**Ordering is sound with respect to the record read.** `text` is read once from the profile's own
cited commit *before* the loop. The three predicates that consume `text` (`_ruled_options_all_approving`
at position 5, `_approved_on_as_ruled` at 6, `_digest_as_ruled` at 7) all run **after**
`_record_commit_is_the_ruled_commit` at position 3, so by the time any of them reads the record, the
cited commit has been proved equal to `PROFILE_RULING_RECORD_COMMIT`. There is no window in which a
caller-chosen commit's text decides anything.

**Reachability, measured against the real committed profile at HEAD** (read-only probe, no module
rebound, no file written):

| Code | Reached by |
|---|---|
| `PROFILE_DOCUMENT_ABSENT` | loader over an empty root — **yes** |
| `PROFILE_DOCUMENT_UNREADABLE` | loader over a repeated JSON member — **yes** (`[AG]`) |
| `PROFILE_EMS_PIN_NOT_CONFIRMED` | `ems_pin.ems_commit` altered — **yes** |
| `PROFILE_RULING_RECORD_NOT_PHASE_TWENTY_THREE` | **masked in this repository** — see SEC-23-03 |
| `PROFILE_RULING_RECORD_NOT_THE_RULED_COMMIT` | citing HEAD — **yes** |
| `PROFILE_ID_NOT_AS_RULED` | another `profile_id` — **yes** |
| `PROFILE_RULED_OPTION_NOT_APPROVING` | **inert in the shipped configuration** — see SEC-23-02 |
| `PROFILE_APPROVED_ON_NOT_AS_RULED` | `approved_on` `1999-01-01` — **yes** |
| `PROFILE_CONTROLS_DIGEST_NOT_AS_RULED` | one `evaluator_id` altered — **yes** |
| `PROFILE_VERSION_FILL_NOT_AS_RULED` | `profile_version` `2.0.0` — **yes** |
| `PROFILE_SOURCE_CLASSES_NOT_AS_RULED` | root classes reversed — **yes** |

Nine of eleven are reachable through a schema-valid document against this repository's own profile.
The two that are not are recorded as observations below; neither is a fail-open and neither is a
row whose claim depends on it.

The gate over the unaltered committed profile at HEAD returns `None` — the document is consumable,
as the recorded ruling intends.

### 4. Fail-open hunting

**No fail-open found.** Every empty-or-default return in the three Phase 23 modules was located by
AST-free line scan and then read in context. Each resolves in the refusing direction:

| Site | Returns | Consumed as |
|---|---|---|
| `_ruling_record_text` (`:590-602`) | `""` on an unreadable or non-UTF-8 blob | every item unruled → the option check fails → refusal |
| `_item_sections` | `None` for an absent or duplicated heading | that item reads unruled |
| `ruled_rule_digests` | `{}` with no question line | `_digest_as_ruled` returns `False` |
| `approved_on_from_record` | `None` at any count but exactly one | `_approved_on_as_ruled` returns `False` — never today's date |
| `_source_admitted` | `False` for a non-Mapping | `_require_admitted_sources` raises |
| `_parsed_controls` | `[]` | sources already required admitted at the `ems_facts` entry |
| `_classification_input_names` | `[]` | `_require_classification_inputs` raises before either renderer |
| `_read_blob` | — | raises `ProfileConditionPreconditionError` on a failed read |
| `_ems_sources_at_confirmed_pin` | — | raises when the EMS tree at the pin cannot be read |
| `_admitted_json` | `parsed: None` | carries `admitted: False` and a named refusal reason with it |
| `_committed_test_evidence` | skips an unparseable module | the reason is carried out as `scan_errors`, pinned `[]` in the committed map and asserted `== []` by `[CO]` |
| `_fallback_value_allowed` | `False` | `outcome_when_authority_absent` raises; no value is chosen or defaulted |
| `pre_profile_ruling_phase_artifact_commits` | — | raises rather than returning `()` when history is unreadable |
| `_require_cardinality` | — | `raise`, not `assert`; survives an optimised interpreter (IN-06 closed) |

The two review Criticals were verified fixed at the code level, not from the SUMMARYs. CR-01:
`PROFILE_RULING_RECORD_COMMIT` is now a module constant at `:145`, checked by
`_record_commit_is_the_ruled_commit` at chain position 3, with the test tree *binding* the module's
constant rather than declaring a second literal
(`tests/test_demo1a_profile_ancestry.py:64`) — one pin serves both. CR-02: `_condition_two`
(`demo1a_profile_conditions.py:220-254`) now refuses an applicability outside
`resolution.EXPECTED_APPLICABILITY_VOCABULARY` and refuses a resolved token carrying a non-resolving
reason code, and the resolved branch is deliberately the complement of `_UNRESOLVED_APPLICABILITIES`
so the vocabulary check is observable when removed.

## Threat verification

All 99 rows. `[tag]` keys to § Test runs performed.

### 23-01-PLAN.md

| Threat ID | Category | Disposition | Status | Evidence |
|---|---|---|---|---|
| T-23-01 | Tampering | mitigate | CLOSED | `[CO]` `::test_condition_two_follows_the_resolver_record_it_is_given`, `::test_the_pure_core_never_calls_demo0_condition_two_or_evaluate_conditions` |
| T-23-02 | Elevation of privilege | mitigate | CLOSED | `[CO]` `::test_every_non_demonstrated_condition_gets_exactly_one_owner_from_the_closed_vocabulary`, `::test_an_unknown_reason_or_condition_raises_rather_than_defaulting`, `::test_the_owner_reason_closure_is_load_bearing` |
| T-23-03 | Repudiation | mitigate | CLOSED | `[CO]` `::test_every_excluded_control_names_every_non_demonstrated_condition_with_its_owner` |
| T-23-04 | Tampering | mitigate | CLOSED | `[CO]` `::test_each_membership_rule_admits_its_pre_registered_synthetic_set`, `::test_the_membership_rule_takes_only_the_map_and_a_closed_rule_id` |
| T-23-05 | Tampering | mitigate | CLOSED | `[CO]` `::test_the_controls_digest_omits_control_version_and_ignores_key_order`, `::test_the_controls_digest_moves_when_any_ruled_field_moves` |
| T-23-06 | Tampering | mitigate | CLOSED | `[NR]` `test_demo1a_phase_governance.py::test_no_phase_twenty_document_or_test_invokes_a_bare_python`; `[GV]` `::test_no_phase_twenty_three_document_invokes_a_bare_python` + its injected-line leg |
| T-23-07 | Tampering | mitigate | CLOSED | `[GV]` the two reach-check legs and `::test_no_phase_twenty_three_document_carries_a_carriage_return_or_a_raw_separator` + its planted leg |
| T-23-08 | Tampering | mitigate | CLOSED | `[CMD]` porcelain 265; `../ems` HEAD equals the pin, 116 lines |
| T-23-09 | Tampering | mitigate | CLOSED | `[NR]` `test_demo1a_reconciliation.py` — both named items present |

### 23-02-PLAN.md

| Threat ID | Category | Disposition | Status | Evidence |
|---|---|---|---|---|
| T-23-10 | Tampering | mitigate | CLOSED | `[CO]` `::test_the_condition_map_refuses_an_ems_commit_other_than_the_confirmed_pin`, `::test_the_confirmed_pin_refusal_is_load_bearing`, `::test_the_condition_map_entry_point_has_no_default_and_no_bypass_parameter` |
| T-23-11 | Tampering | mitigate | CLOSED | `[CO]` `::test_condition_two_is_read_from_the_resolver_at_run_time`, `::test_the_module_carries_no_resolver_code_literal` |
| T-23-12 | Spoofing | mitigate | CLOSED | `[CO]` `::test_the_hayes_side_reads_committed_objects_only`; `[BD]` `::test_the_derivation_module_never_reads_the_demo0_matrix_or_a_working_tree_source` + planted leg |
| T-23-13 | Tampering | mitigate | CLOSED | `[CO]` the two duplicate-key items and `::test_the_strict_yaml_duplicate_check_is_load_bearing` |
| T-23-14 | Tampering | mitigate | CLOSED | `[BD]` five named items including `::test_the_git_reader_allowlist_is_still_the_four_read_verbs`; `[CMD]` override 27 |
| T-23-15 | Repudiation | mitigate | CLOSED | `[BD]` derivation-module sweep; `[NR]` `test_demo1a_demo0_byte_unchanged.py` — both named items present |
| T-23-16 | Repudiation | mitigate | CLOSED | `[CO]` `::test_the_real_pin_map_reproduces_the_pre_registered_figures`, `::test_the_real_pin_membership_populations_are_the_pre_registered_figures` |
| T-23-17 | Tampering | **accept** | CLOSED | Accepted risk AR-1 below — rationale present and verified |
| T-23-18 | Tampering | mitigate | CLOSED | `[CMD]` porcelain 265, no new untracked entry |
| T-23-19 | Tampering | mitigate | CLOSED | `[NR]` `test_demo1a_reconciliation.py` |

### 23-03-PLAN.md

| Threat ID | Category | Disposition | Status | Evidence |
|---|---|---|---|---|
| T-23-20 | Tampering | mitigate | CLOSED | `[RC]` the four regeneration-equality items |
| T-23-21 | Elevation of privilege | mitigate | CLOSED | `[RC]` `::test_the_candidate_is_a_record_and_never_a_consumable_profile` |
| T-23-22 | Repudiation | mitigate | CLOSED | `[RC]` `::test_the_candidate_rule_populations_and_digests_are_the_pre_registered_figures` |
| T-23-23 | Repudiation | mitigate | CLOSED | `[RC]` `::test_every_excluded_control_in_the_candidate_names_every_non_demonstrated_condition` |
| T-23-24 | Repudiation | mitigate | CLOSED | `[RC]` `::test_the_candidate_states_the_applicability_fact_in_full`, `::test_the_register_carries_the_hayes_contract_fact_as_not_an_ems_ask` |
| T-23-25 | Repudiation | mitigate | CLOSED | `[RC]` the three register-row items, including the dropped-row planted leg |
| T-23-26 | Tampering | mitigate | CLOSED | `[RC]` `::test_catalog_status_and_lineage_are_requests_and_not_condition_failures` |
| T-23-27 | Repudiation | mitigate | CLOSED | `[RC]` `::test_the_crosscheck_is_labelled_and_never_resolves_toward_demo0`; `[NR]` `test_demo1a_demo0_byte_unchanged.py` |
| T-23-28 | Tampering | mitigate | CLOSED | `[RC]` `::test_every_phase_twenty_three_record_is_lf_only_and_free_of_raw_separators`; `[CMD]` override 27 |
| T-23-29 | Tampering | mitigate | CLOSED | `[CMD]` porcelain 265 |

### 23-04-PLAN.md

| Threat ID | Category | Disposition | Status | Evidence |
|---|---|---|---|---|
| T-23-30 | Elevation of privilege | mitigate | CLOSED | `[AG]` the reproduction item, `::test_an_all_reject_ruling_record_is_refused_by_the_phase_23_gate`, the seven-item parametrised item, `::test_the_option_check_is_load_bearing` — see SEC-23-02 for the shipped-configuration note |
| T-23-31 | Tampering | mitigate | CLOSED | `[AG]` reproduction, refusal and load-bearing legs; reproduced live: `PROFILE_EMS_PIN_NOT_CONFIRMED` |
| T-23-32 | Spoofing | mitigate | CLOSED | `[AG]` `::test_a_profile_citing_another_ruling_record_path_is_refused` + load-bearing leg — see SEC-23-03 |
| T-23-33 | Tampering | mitigate | CLOSED | `[AG]` three digest items; reproduced live: `PROFILE_CONTROLS_DIGEST_NOT_AS_RULED`. Made non-circular by T-23-80 |
| T-23-34 | Tampering | mitigate | CLOSED | `[AG]` four items; both codes reproduced live |
| T-23-35 | Repudiation | mitigate | CLOSED | `[AG]` `::test_the_ruled_option_parser_reads_exactly_the_verbatim_selection` — doubled line, trailing space, duplicated heading and CRLF all read `None` |
| T-23-36 | Elevation of privilege | mitigate | CLOSED | `[AG]` `::test_a_fixture_marked_profile_is_refused_by_the_phase_23_gate`; `[NR]` the Phase 21 fixture-marker item |
| T-23-37 | Tampering | mitigate | CLOSED | `[AG]` `::test_the_c2_approved_contract_files_are_byte_unchanged`; `[CMD]` override 28 pinned-revision diff `EXIT=0` |
| T-23-38 | Repudiation | mitigate | CLOSED | `[AG]` capability-gate, precedence and projection items |
| T-23-39 | Tampering | mitigate | CLOSED | `[CMD]` override 27, porcelain 265 |

### 23-05-PLAN.md

| Threat ID | Category | Disposition | Status | Evidence |
|---|---|---|---|---|
| T-23-40 | Elevation of privilege | mitigate | CLOSED | `[AG]` the 1008-evaluation item, the raise item and `::test_the_fallback_subset_check_is_load_bearing` |
| T-23-41 | Repudiation | mitigate | CLOSED | `[AG]` `::test_an_authority_present_case_takes_a_different_branch` — the vacuity leg, over a real throwaway resolver run |
| T-23-42 | Tampering | mitigate | CLOSED | `[AG]` `::test_the_fallback_reasons_and_outcomes_are_derived_not_retyped`; the module derives both from the resolver and the C2 defs schema |
| T-23-43 | Elevation of privilege | mitigate | CLOSED | `[BD]` the three routing-sweep items — see SEC-23-01 for the sweep's scope |
| T-23-44 | Spoofing | mitigate | CLOSED | `[AG]` the three approved-profile-state items |
| T-23-45 | Tampering | mitigate | CLOSED | `[CMD]` override 27, porcelain 265 |

### 23-06-PLAN.md

| Threat ID | Category | Disposition | Status | Evidence |
|---|---|---|---|---|
| T-23-50 | Elevation of privilege | mitigate | CLOSED | `[BD]` the three consumer-sweep items plus the ancestry-module justification pair — see SEC-23-01 |
| T-23-51 | Repudiation | mitigate | CLOSED | `[AN]` the four throwaway-history items and `::test_the_phase_24_to_27_predicate_is_load_bearing` |
| T-23-52 | Tampering | mitigate | CLOSED | `[AN]` `::test_the_declared_phase_twenty_two_and_twenty_three_paths_cover_the_new_demo1a_paths_at_head`, `::test_a_phase_22_or_23_path_before_the_profile_ruling_is_not_reported` |
| T-23-53 | Tampering | mitigate | CLOSED | `[CMD]` override 28 diff over the Phase 21 ancestry module and its test file, `EXIT=0`; `[NR]` the Phase 21 live-walk item |
| T-23-54 | Tampering | mitigate | CLOSED | `[AN]` `::test_the_profile_ancestry_module_reaches_subprocess_only_through_the_git_reader` |
| T-23-55 | Tampering | mitigate | CLOSED | `[CMD]` porcelain 265 |

### 23-07-PLAN.md

| Threat ID | Category | Disposition | Status | Evidence |
|---|---|---|---|---|
| T-23-60 | Spoofing | mitigate | CLOSED | `[CK]` `::test_every_ruling_section_is_unruled_or_carries_verbatim_provenance` + the malformed-body leg; the checkpoint was a blocking human gate in an `autonomous: false` plan — see § The human checkpoint |
| T-23-61 | Elevation of privilege | mitigate | CLOSED | `[CK]` `::test_the_consumption_gate_reads_exactly_the_unruled_items_as_not_yet_ruled`, `::test_the_gate_parser_and_the_record_parser_agree_on_every_item` |
| T-23-62 | Repudiation | mitigate | CLOSED | `[CK]` same two items; both now **derive** what they expect from the record, so they do not go vacuous once the record is ruled |
| T-23-63 | Repudiation | mitigate | CLOSED | `[CK]` the four packet-fidelity items including the dropped/altered-row leg |
| T-23-64 | Tampering | mitigate | CLOSED | `[CK]` `::test_the_review_packet_presents_every_item_with_its_question_and_options_verbatim` pins every label to the gate's own constants |
| T-23-65 | Tampering | mitigate | CLOSED | `[CMD]` recorded in `23-07-SUMMARY.md`: `3c8e899f0c` touches only the record and the three tracking writes are its descendants |
| T-23-66 | Repudiation | mitigate | CLOSED | `[CK]` provenance mandatory for every ruled section |
| T-23-67 | Spoofing | **accept** | CLOSED | Accepted risk AR-2 below |
| T-23-68 | Repudiation | mitigate | CLOSED | `[CK]` `::test_the_review_packet_records_every_considered_origin_main_row_and_draws_on_none` |
| T-23-69 | Tampering | mitigate | CLOSED | `[GV]` supersedes override 33 as the standing gate; `[CMD]` override 27 |

### 23-08-PLAN.md

| Threat ID | Category | Disposition | Status | Evidence |
|---|---|---|---|---|
| T-23-70 | Spoofing | mitigate | CLOSED | `[AN]` `::test_the_pinned_profile_ruling_commit_is_the_first_ruled_version_of_the_record`, strengthened by T-23-83 |
| T-23-71 | Repudiation | mitigate | CLOSED | `[AN]` `::test_no_phase_24_to_27_artifact_predates_the_profile_ruling` returns `()`; non-vacuity carried by the five throwaway histories — bounded by T-23-105 |
| T-23-72 | Elevation of privilege | mitigate | CLOSED | `[CK]` `::test_the_profile_on_disk_matches_the_committed_branch` + the planted-mismatch leg |
| T-23-73 | Repudiation | mitigate | CLOSED | `[CK]` `::test_the_ruling_outcome_record_matches_the_mechanical_branch` |
| T-23-74 | Tampering | mitigate | CLOSED | `[CMD]` `git diff --quiet` over the record, `src/` and `schemas/`, all `EXIT=0` |
| T-23-75 | Tampering | mitigate | CLOSED | `[CMD]` the `(8, 14, [])` completeness verify — the declared set is a **stated moving limit**, see § Confirmation of the three recorded limits |
| T-23-76 | Repudiation | mitigate | CLOSED | `[CMD]` the `(5, [])` threat-row audit; independently re-verified here for all 13 plans: 161 citations, 0 missing |
| T-23-77 | Tampering | mitigate | CLOSED | `[CMD]` override 27, porcelain 265 |

### 23-09-PLAN.md (CR-01)

| Threat ID | Category | Disposition | Status | Evidence |
|---|---|---|---|---|
| T-23-80 | Tampering | mitigate | CLOSED | `[AG]` `::test_a_profile_citing_a_later_commit_of_the_same_record_is_refused`; reproduced live at HEAD: citing HEAD returns `PROFILE_RULING_RECORD_NOT_THE_RULED_COMMIT`, unaltered returns `None` |
| T-23-81 | Elevation of privilege | mitigate | CLOSED | `[AG]` `::test_the_ruling_commit_check_is_load_bearing`; the predicate is resolved through module globals inside the chain loop, so the rebinding is genuinely observed |
| T-23-82 | Spoofing | mitigate | CLOSED | `[AG]` the pin is asserted equal to the committed document's own cited commit; `[AN]` binds the module constant rather than declaring a second literal |
| T-23-83 | Repudiation | mitigate | CLOSED | `[AN]` `_first_ruled_version_problems` with `all(...)` over the seven items, plus the planted-partial-ruling and load-bearing legs — IN-04 closed with a real distinguishing leg |
| T-23-84 | Denial of service | **accept** | CLOSED | Accepted risk AR-3 below |
| T-23-85 | Tampering | mitigate | CLOSED | `[CMD]` override 27, override 39, override 28, porcelain 265 |

### 23-10-PLAN.md (CR-02, WR-05)

| Threat ID | Category | Disposition | Status | Evidence |
|---|---|---|---|---|
| T-23-86 | Elevation of privilege | mitigate | CLOSED | `[CO]` `::test_an_unknown_resolver_applicability_token_raises_rather_than_reading_demonstrated` over three spellings, plus the public `condition_map_from_sources` surface |
| T-23-87 | Tampering | mitigate | CLOSED | `[CO]` `::test_a_resolved_applicability_with_a_non_resolving_reason_raises` over both resolved tokens |
| T-23-88 | Elevation of privilege | mitigate | CLOSED | `[CO]` `::test_the_condition_two_vocabulary_check_is_load_bearing` — correctly uses a resolving reason code, so the vocabulary check is the only guard in the way |
| T-23-89 | Elevation of privilege | mitigate | CLOSED | `[CO]` `::test_a_row_whose_blocking_cell_has_no_owner_is_refused_by_every_rule` over all six rules and all three entry points, + `::test_the_row_owner_invariant_is_load_bearing` |
| T-23-90 | Repudiation | mitigate | CLOSED | `[RC]` `::test_the_membership_rule_texts_are_the_texts_the_candidate_record_carries`; `[CMD]` `git diff --quiet -- docs/demo1a/` `EXIT=0` |
| T-23-91 | Tampering | mitigate | CLOSED | `[RC]` 17 passed with its pinned summary; `[CMD]` porcelain 265 |

### 23-11-PLAN.md (WR-01, IN-01)

| Threat ID | Category | Disposition | Status | Evidence |
|---|---|---|---|---|
| T-23-92 | Spoofing | mitigate | CLOSED | `[AG]` `::test_a_profile_id_other_than_the_ruled_one_is_refused` + load-bearing leg; reproduced live: `PROFILE_ID_NOT_AS_RULED` |
| T-23-93 | Repudiation | mitigate | CLOSED | `[AG]` `::test_an_approved_on_other_than_the_record_date_is_refused` over three dates + three malformed-provenance records; reproduced live |
| T-23-94 | Tampering | mitigate | CLOSED | `approved_on_from_record` returns `None` at every count but exactly one and `_approved_on_as_ruled` refuses on `None` (`:556-562`); no default, no normalisation, no date from outside the record |
| T-23-95 | Repudiation | mitigate | CLOSED | `[AG]` `::test_the_declared_refusal_order_is_the_enforced_order` (literal eleven-code tuple, `ast` proof that only the loader names the loader codes) + `::test_the_derived_chain_is_load_bearing` |
| T-23-96 | Elevation of privilege | mitigate | CLOSED | Verified structurally: the chain reads `_APPROVAL_CHECKS` and each predicate name out of `globals()` **inside** the loop, so the six pre-existing load-bearing legs still observe their rebindings — all six passed in `[AG]` |
| T-23-97 | Tampering | mitigate | CLOSED | `[CMD]` override 27, override 39, override 28, porcelain 265 |

### 23-12-PLAN.md (WR-02, WR-03)

| Threat ID | Category | Disposition | Status | Evidence |
|---|---|---|---|---|
| T-23-98 | Denial of service | mitigate | CLOSED | `[AG]` `::test_a_malformed_candidate_raises_the_documented_precondition_error` over five shapes, explicitly failing on a bare `KeyError` |
| T-23-99 | Tampering | mitigate | CLOSED | `[AG]` `::test_a_candidate_pinned_elsewhere_is_refused_before_anything_is_built` + `::test_the_candidate_pin_precondition_is_load_bearing`, whose neutralised leg shows the unconfirmed pin reaching `ems_pin` |
| T-23-100 | Repudiation | mitigate | CLOSED | `[CO]` `::test_an_unadmitted_ems_source_refuses_the_facts_rather_than_reading_empty` and `::test_applicability_fact_refuses_a_facts_mapping_naming_no_classification_input` — the second covers **both** renderers and the register |
| T-23-101 | Elevation of privilege | mitigate | CLOSED | `[CO]` `::test_the_unadmitted_source_refusal_is_load_bearing` — two independent guards; the starved sentence returns only when both are neutralised |
| T-23-102 | Tampering | mitigate | CLOSED | `[RC]` 17 passed; `[CMD]` `git diff --quiet -- docs/demo1a/` `EXIT=0` |
| T-23-103 | Tampering | mitigate | CLOSED | `[CMD]` override 27, override 28, porcelain 265 |

### 23-13-PLAN.md (WR-04, IN-06)

| Threat ID | Category | Disposition | Status | Evidence |
|---|---|---|---|---|
| T-23-104 | Repudiation | mitigate | CLOSED | `[AN]` `::test_a_later_phase_source_path_outside_both_enumerated_shapes_is_reported_as_a_stated_limit` over six measured shapes, each outside the predicate under the shipped set and inside it once declared; the fourth limit is stated in the module docstring at `:34-44` |
| T-23-105 | Repudiation | **accept** | CLOSED | Accepted risk AR-4 below — scoping independently reproduced, see audit question 2 |
| T-23-106 | Tampering | mitigate | CLOSED | `[AN]` `::test_the_phase_24_to_27_declared_path_set_ships_empty` — cardinality pinned at zero, and its last block rebinds the **constant** (not the function) and observes the predicate's answer change, proving the call-time read |
| T-23-107 | Tampering | mitigate | CLOSED | `[AN]` `::test_the_path_set_cardinality_pins_survive_optimisation` (zero `ast.Assert` nodes, with a planted in-memory source as the non-vacuity leg) and `::test_the_cardinality_pin_fires_on_a_planted_short_set` (both directions, exact messages) |
| T-23-108 | Tampering | mitigate | CLOSED | `[CMD]` `git diff --quiet 23094e6877... -- src/hayes_verify/demo1a_checkpoint_ancestry.py` `EXIT=0` |
| T-23-109 | Tampering | mitigate | CLOSED | `[CMD]` override 27, override 39, porcelain 265 with no new untracked entry |

## Accepted risks log

Each `accept` row carries a rationale in its own Mitigation Plan cell, as CLAUDE.md § Threat models
requires. Each rationale was read and checked against the code.

**AR-1 — T-23-17 (23-02-PLAN.md, Tampering, low).** GC2-WR-01 carried from Phase 22: the strict JSON
reader accepts lone-surrogate escapes. *Rationale verified.* At the pin every control id is ASCII
`EMS-CTRL-NNN`, and a candidate control id must also match the C2 schema's `^EMS-CTRL-[0-9]{3}$`,
which no lone surrogate satisfies. Fixing the reader is a `src/` change to a module closed by
override 28. Registered, not fixed; a Deferred item of `23-CONTEXT.md`.

**AR-2 — T-23-67 (23-07-PLAN.md, Spoofing, medium).** The verbatim wording of a ruling altered in
transcription. *Rationale verified and correct in principle:* no test can verify that recorded words
match what the developer selected — that is the human checkpoint's own job, and the developer can
read the committed record. The residual fails **closed**: the gate matches pinned labels only
(`APPROVING_OPTIONS`), so an altered label yields `PROFILE_RULED_OPTION_NOT_APPROVING` rather than an
approval. This is the one disposition in the register that no check could have carried, and it is
correctly `accept` rather than a `mitigate` row naming a check that could not exist.

**AR-3 — T-23-84 (23-09-PLAN.md, Denial of service, medium).** A rewritten history destroying the
pinned ruling commit. *Rationale verified against the code:* the commit pin fails closed under a
rewrite — the pinned commit no longer exists, `blob_at_commit` returns `None`, the Phase 21 ancestry
check refuses first, and `approved_profile_refusal` refuses rather than consuming. The residual is
availability, never integrity. Rewriting this repository's history additionally requires operations
CLAUDE.md § Environment invariants forbids outright.

**AR-4 — T-23-105 (23-13-PLAN.md, Repudiation, high).** A declared later-phase path the composed
walk still does not surface. *Rationale independently reproduced* — see audit question 2. Declaring
a path is **necessary and not sufficient** until the walk itself is widened; the widening is Phase 24
work. Correctly `accept`: no check written in plan 23-13 could enforce coverage that does not exist,
and a `mitigate` row naming one would be the shape CLAUDE.md forbids. **Carry forward to Phase 24.**

## Observations that did not close as blockers

None of the three is a declared mitigation absent from implemented code, so none is a BLOCKER under
this audit's classification. Each is recorded with what was verified and what would close it.

### SEC-23-01 — WARNING, `unregistered_flag`: the routing and consumer sweeps are scoped to `demo1a_*.py`, and that scope is not carried in either row

**Status:** verified by measurement, not suspected.
**Rows affected:** T-23-43 (23-05-PLAN.md), T-23-50 (23-06-PLAN.md).
**What the rows claim.** T-23-43's component is "**A later module** assigning outcomes without
routing absent authority through the fallback (D23-22)". T-23-50's is "**A Phase 24+ module**
consuming a profile through the Phase 21 gate alone, reading the approved-profile path directly, or
validating a profile without the Phase 23 gate (D23-18 (a))".

**What I found instead.** Both named sweeps iterate `_all_module_names()`, which is
`directory.glob("demo1a_*.py")` (`tests/test_demo1a_profile_boundaries.py:487-489`). A later-phase
module named without the `demo1a_` prefix is invisible to both. This is exactly the WR-04 escape
shape, applied to the *other half* of ROADMAP criterion 2 — and `demo1a_profile_ancestry.py:4-6`
describes that other half as already standing ("Half of that check is the standing consumer sweep
... this module is the other half"), so a reader is not led to the limit.

Measured over this tree, read-only, through the boundary module's own predicates:

```
modules under src/hayes_verify   47
swept by the demo1a_ glob        11
outside the glob                 36
outside-glob modules assigning an outcome and not routing through the fallback   8
  aa4_github_app_launcher.py  aa4_live_runtime.py  aa4_real_evidence.py
  aa4_run_orchestration.py    cli.py               demo0_control_support_matrix.py
  demo0_report.py             evaluators.py
outside-glob modules consuming a profile   0
```

**Why this is not a BLOCKER.** Both rows name checks that exist, pass, and are observed firing on
planted modules (`[BD]`, 15 passed). Both sweeps' scope is stated honestly in the boundaries file's
own docstring, which says "Every `demo1a_*.py` module that assigns..." and "Every `demo1a_*.py`
module that consumes..." (`:17`, `:22`). The eight flagged modules are pre-existing AA4 and DEMO-0
code that predates the Phase 23 fallback, not later-phase work, and the profile-consumer exposure is
currently **zero**. The gap is forward-looking: a Phase 25 collector or evaluator named
`hayes.collector.*` / `hayes.evaluator.*` — which B1's approved binding ids forward-declare — would
be invisible to both sweeps.

**What would close it.** The same remedy plan 23-13 applied to the ancestry half: state the limit in
the boundaries module docstring beside the sweep descriptions **and** give the sweeps a declared
later-phase module set, pinned empty today, with a named test proving each of the two predicates
answers differently once a module is declared. Failing that, register it as an `accept` row in the
first Phase 24 plan that adds a non-`demo1a_` module, with the same rationale AR-4 carries.

### SEC-23-02 — INFO: `PROFILE_RULED_OPTION_NOT_APPROVING` is inert in the shipped configuration

**Status:** verified, by construction and by probe. Not a fail-open.
**What I found.** After plan 23-09 pinned the ruling commit, the chain can only ever reach position 5
with `text` equal to the ruling record's blob at `3c8e899f0c...`. That record is fully approving
(all seven items), so `_ruled_options_all_approving` is constant-`True` against every input the chain
can present. I confirmed this directly: `_ruled_options_all_approving(profile, pinned_text)` is
`True`, and every one of the seven items selects a pinned approving option.

**Why it is correct rather than broken.** This is the commit pin doing its job — the option check is
now redundant *because* an earlier, stronger control makes the record immutable. It remains live as
a guard against a future re-pin, and it is the control that keeps AR-2 failing closed. It is
recorded here only so nobody later reads `::test_a_non_approving_option_on_any_ruled_item_is_refused`
as evidence about the shipped deployment: that item, and every other synthetic case in `[AG]`,
neutralises the pin by rebinding `gate.PROFILE_RULING_RECORD_COMMIT` to its own throwaway commit.
The test file states this in `_consumable_case`'s docstring and names the three items that do not —
an honest disclosure, checked.

### SEC-23-03 — INFO: `PROFILE_RULING_RECORD_NOT_PHASE_TWENTY_THREE` is masked in this repository

**Status:** verified by probe. Not a fail-open and not a row whose claim depends on it.
**What I found.** Substituting another `.planning/` path into the committed profile's
`approval.ruling_record.path` yields the **Phase 21** code `PROFILE_APPROVAL_RECORD_NOT_AT_CITED_COMMIT`,
not the Phase 23 path code — because no ruled record exists at that path at the cited commit, so the
Phase 21 gate refuses first. The Phase 23 path code is reachable only in a deployment carrying a
second fully-ruled record at the cited commit, which is precisely the case
`::test_a_profile_citing_another_ruling_record_path_is_refused` builds in a throwaway repository and
which passed. The masking is by a *stronger* refusal, in the safe direction. Recorded for
completeness of the reachability table.

## Confirmation of the three recorded limits

Each was independently checked. None is wider than recorded; one is narrower in the code than in the
prompt's paraphrase.

**1. T-23-105 (Phase 24-27 declared path set inert through the composed walk) — accurately scoped.**
Reproduced by reading both filters end to end (audit question 2). The inert set is exactly declared
paths that are neither a `2[2-7]` planning directory nor a `demo1a_` namespace path. The module
docstring at `:51-58` states it, and
`::test_a_later_phase_source_path_outside_both_enumerated_shapes_is_reported_as_a_stated_limit` does
not assert it away — it proves the predicate half and says in its own docstring that it is only half.
Correctly `accept`. Carried forward to Phase 24.

**2. `load_approved_profile` reads the working tree — accurately scoped, and now well bounded.**
Confirmed at `demo1a_profile_approval_gate.py:652-656`: `Path(repository_root) / APPROVED_PROFILE_PATH`,
`path.is_file()`, `path.read_bytes()`. Every other Phase 23 read is commit-bound (D23-03, D23-04).
The docstring's bounding claim at `:49-61` was checked field by field and holds: after plans 23-09
and 23-11 **every** field of the document is pinned to something outside it — `schema_version`,
`profile_kind` and `approval.approval_kind` by the Phase 21 schema and fixture-marker checks;
`profile_id` by `PROFILE_ID`; `profile_version` and every `control_version` by
`HAYES_PROFILE_LOCAL_VERSION`; `ems_pin` by `CONFIRMED_EMS_PIN`; `approval.approved_on` by the
record's own M2 provenance line; `approval.ruling_record.path` and `.commit` by module constants; and
every remaining per-control field by the controls digest M2's question carries (which excludes only
`control_version`, itself bound). An uncommitted edit to any of them is refused, not consumed. The
residual is availability and reader confusion, not integrity. Not wider than recorded.

**3. `tests/test_demo1a_phase23_governance.py` declares 8 plans and 14 records — accurately scoped,
and stated as a moving limit in the file itself.** Measured: the live glob reaches **34**
`23-*.md` documents; **22** are declared; **12** are swept but undeclared —

```
23-08-SUMMARY.md   23-09-PLAN.md   23-09-SUMMARY.md   23-10-PLAN.md   23-10-SUMMARY.md
23-11-PLAN.md      23-11-SUMMARY.md 23-12-PLAN.md     23-12-SUMMARY.md 23-13-PLAN.md
23-13-SUMMARY.md   23-REVIEW.md
```

No declared name is absent. **One correction to the paraphrase:** the limit is one file wider than
"23-09..23-13, their SUMMARYs and `23-REVIEW.md`" — `23-08-SUMMARY.md` is undeclared too. The
module's own docstring at `:32-38` already names `23-08-SUMMARY.md` explicitly as the first file past
the limit, so the *code's* record is accurate and it is only the shorthand that is narrow. Critically,
the two gates that matter — the unbound-interpreter sweep and the raw-byte sweep — run over
`_globbed_paths()` / `_scanned_paths()`, the **live glob**, not the declared lists. All twelve
undeclared documents are therefore actually swept; only the reach checks are stale. The docstring
anticipates `23-SECURITY.md` by name-class ("any later verification, security, validation, patterns
or UAT record of this phase is likewise swept by the glob but not declared here").

## The human checkpoint

`23-CHECKPOINT-PROFILE-REVIEW.md` was **performed**. It is not re-opened, not re-ruled and not
re-verified here, and nothing in this audit treats it as suspect (CLAUDE.md § Never re-open a
genuinely-performed checkpoint). The record was read, read-only, from its committed blob at the
pinned commit and nothing more:

- Ruling commit: `3c8e899f0cc489028e50396e6c0dd38f7355289a`
- `ruling_record_problems` over that blob: `[]`
- `profile_branch`: `PROFILE_APPROVED`
- `approved_on_from_record`: `2026-09-19`
- Seven verbatim selections present; M2 selected `R1: 21 controls`
- The committed profile carries 21 controls, `profile_id` `PROFILE-demo1a-supported-controls`, and
  `approved_profile_refusal(..., reachable_from=HEAD)` returns `None`

Whether the developer should have selected what the record says is not a question this audit asks or
may ask.

## Governance sweep

`tests/test_demo1a_phase23_governance.py` was run **after** this file was written, so that this
document is inside the swept glob when the gate runs. `23-SECURITY.md` spells every interpreter
invocation as `./.venv/Scripts/python.exe`, opens no command with a bare runner word, and was written
LF-only with no NUL, U+2028 or U+2029 byte. The result is recorded in the audit hand-back.

## Verdict

**SECURED.** 99 of 99 threats resolve: 95 `mitigate` rows closed against a named check that exists,
passes, and was read to confirm it constrains what its row claims; 4 `accept` rows closed against a
rationale that was read and checked against the code. **0 open.** One unregistered scope limit
(SEC-23-01) and two informational reachability observations (SEC-23-02, SEC-23-03) are recorded
above; none blocks the phase. AR-4 and SEC-23-01 carry forward to Phase 24.

_Audited 2026-09-20 at HEAD `9ce9a927f0`. Porcelain baseline 265, unchanged. No implementation file
was modified._
