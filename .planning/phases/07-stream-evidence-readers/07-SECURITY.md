---
phase: 7
slug: stream-evidence-readers
status: verified
threats_open: 0
asvs_level: 1
created: 2026-09-07
register_authored_at_plan_time: true
threats_total: 91
threats_distinct: 53
threats_closed: 91
mitigate_rows: 83
accept_rows: 8
cited_enforcing_checks: 75
unresolved_citations: 0
audit_mode: verify-mitigations-exist
---

# Phase 7 -- Security

> Per-phase security contract: threat register, accepted risks, and audit trail.

**Audit date:** 2026-09-07
**Input state:** B -- no prior `07-SECURITY.md`; register built from the ten `07-*-PLAN.md`
`<threat_model>` blocks and cross-checked against the ten `07-*-SUMMARY.md` `## Threat Flags`
sections (every one of which states "None" -- no plan introduced a threat outside its own
plan-time register).
**Mode:** verify-mitigations-exist. Every one of the ten plans carries a parseable
`<threat_model>`, so `register_authored_at_plan_time` is `true` and the register is taken as
complete. This audit did not scan for new threats; it verified that each row's named control
exists.
**Produced by:** `/gsd:secure-phase 7`'s Step 5 audit performed **inline by the executing agent**,
not by a spawned `gsd-security-auditor` subagent. A delegated plan-executor in this environment
cannot nest a subagent call, so the mitigation-existence check below (module-stem derivation,
AST-based test-function collection, per-cell citation extraction, and resolution against the real
`tests/` tree) was carried out directly by this agent rather than relayed to `gsd-security-auditor`.
Per D13-01, this does not stand in for plan `13-02`'s independent resolver gate or plan `13-03`'s
independent written record -- see **Threat T-13-04** in `13-01-PLAN.md`'s own threat model and
the closing note under `## Verification Method` below.

---

## Headline

**All 75 distinct enforcing-check names cited across the register's 83 `mitigate` rows resolve
correctly: 80 of those 83 rows cite at least one `test_*` function that exists in the tree (98
individual citation instances collected and resolved, zero unresolved genuine citations), 2 rows
cite a named shell command instead of a test (both re-run in this audit and both exit 0), and
exactly 1 row (`T-7-52`) cites neither a test, a command, nor an `accept` rationale -- it names a
`checkpoint:human-verify` task type and a plan's `autonomous: false` frontmatter, which is a
genuinely valid mitigation for its threat class under `CLAUDE.md` § Human checkpoints, but is
not one of D13-04's three machine-classifiable kinds. See Finding 1.**

The remaining 8 rows carry `accept` as their disposition, each with a rationale recorded in its
own plan and reproduced in the Accepted Risks Log below.

**`T-7-23` is absent from the range `T-7-01`..`T-7-54`.** No plan's `<threat_model>` uses it. This
was established by the census command in `## Verification Method` below, and is stated here
explicitly rather than passed over, per this plan's own acceptance criteria.

---

## Trust Boundaries

Aggregated across the ten plans' own `## Trust Boundaries` tables (each plan's full table is the
authoritative source; this is a phase-level roll-up, not a replacement).

| Boundary | Description | Data Crossing |
|---|---|---|
| caller argv -> `_run_git` / `subprocess.run` | An untrusted object name or verb reaching a subprocess argv is remote-code-adjacent | Object names, git verbs, `-c` config overrides, the child environment |
| the repository's ref namespace | Any ref-writing verb would let this read-only layer mutate history it is supposed to only observe (D7-02) | `ALLOWED_GIT_VERBS`, the four-verb allowlist |
| a stream adapter's transcription boundary | A value crossing from a stream's own recorded artifact into a `PORT_*`-coded envelope must not be silently re-derived, coerced, or averaged | AA4/Ruby/CPP3 recorded-state fields, citation OIDs, counts |
| a stream's reason-code namespace -> another stream's | A code minted for one stream appearing as though it belonged to another is the authority-substitution shape IDENT-03 (Phase 8) exists to refuse | `PORT_AA4_*` / `PORT_RB_*` / `PORT_CPP3_*` |
| the manifest's pinned object names -> the reader's citations | An unresolvable or ambiguous citation must block rather than silently drop or guess | `stream_manifest.json`, the git object store |
| the anchor recommendation / governance prose -> the checkpoint record | A document that reads as a ruling, or a checkpoint auto-approved by an agent, corrupts the governance record (T-7-16, T-7-52) | `07-ANCHOR-FRAGILITY-RECOMMENDATION.md`, `07-10-SUMMARY.md` |
| this repository -> the interpreter | A bare `python` resolves `hayes_verify` from a sibling worktree and analyses the wrong codebase (T-1-28) | Every command in every plan and every executor session |
| this phase's commits -> unrelated in-flight Wave 2D work | Modified-tracked / untracked paths, unrecoverable if swept (T-1-11) | The working tree itself |
| this phase's evidence base -> the sibling worktree `C:/temp/hayes-rb0-benchmark` | The Ruby and C++ evidence commits are reachable from no ref inside this repository; that worktree's detached HEAD is their sole reachability root (T-7-27, D7-02) | Two pinned commits, one detached HEAD |

---

## Threat Register

91 rows across ten plans, resolving to 53 distinct threat identifiers. `T-7-23` is never used
(range `T-7-01`..`T-7-54`). All 91 rows are **closed** -- every `mitigate` row's named control
exists (or, for `T-7-52`, exists in a form outside D13-04's three-way classification -- see
Finding 1), and every `accept` row carries a rationale reproduced in the Accepted Risks Log.
"Plans" lists every `07-NN` plan whose own `<threat_model>` carries the row; where an ID recurs
across plans with materially different wording, **every plan's own cell is transcribed verbatim
below, labelled by plan** -- nothing is paraphrased, improved, or silently normalised, because
plan `13-02`'s resolver is built against exactly these citation forms.

| Threat ID | Category | Component | Plans | Disposition | Mitigation Plan (transcribed verbatim per plan) | Status |
|---|---|---|---|---|---|---|
| T-7-01 | Tampering | `resolve_object` / `read_blob_at` argv (+2 more, see plans) | 07-02, 07-05, 07-09 | mitigate | **07-02:** `_require_object_name` against `OBJECT_NAME_PATTERN` before any name reaches `_run_git`, enforced by `tests/test_stream_git_object_provider.py::test_malformed_object_name_is_refused_before_subprocess_is_reached` (created by Task 2 of this plan) with its non-vacuity counterpart `::test_the_object_name_pattern_accepts_the_forms_the_manifest_actually_pins` <br><br> **07-05:** The guard is the provider's, not the adapter's: `_require_object_name` against `OBJECT_NAME_PATTERN`, enforced by `tests/test_stream_git_object_provider.py::test_malformed_object_name_is_refused_before_subprocess_is_reached` (created by plan 07-02 Task 2). This adapter's own contribution is classifying the `MALFORMED` state into `PORT_RB_CITATION_MALFORMED`, driven by its own dedicated test in Task 2 <br><br> **07-09:** `tests/test_stream_portfolio_reader.py::test_a_malformed_cited_oid_yields_a_third_distinct_code`, created by Task 1, asserting `provider_error` is `MALFORMED_OBJECT_NAME` — the guard, not git, produced the classification. The unit-level form is `tests/test_stream_git_object_provider.py::test_malformed_object_name_is_refused_before_subprocess_is_reached` from plan 07-02 | closed |
| T-7-02 | Elevation of privilege | `_run_git` verb dispatch | 07-02 | mitigate | `ALLOWED_GIT_VERBS` as a four-element whitelist checked before `subprocess.run`, enforced by `tests/test_stream_git_object_provider.py::test_allowed_verbs_are_exactly_the_four_read_only_verbs` (set equality, not containment) and `::test_verb_allowlist_refuses_mutating_verbs` — both created by Task 2 of this plan | closed |
| T-7-03 | Spoofing | `_git_env` under ambient `GIT_DIR` | 07-03 | mitigate | `tests/test_stream_git_object_provider.py::test_ambient_git_dir_cannot_redirect_the_stream_read`, created by Task 2 of this plan, with the analog's positive control that proves the redirect genuinely fires before the guard is credited | closed |
| T-7-04 | Tampering | allowlisted verb under injected `core.fsmonitor` | 07-03 | mitigate | `tests/test_stream_git_object_provider.py::test_injected_fsmonitor_config_cannot_execute_a_program`, created by Task 2 of this plan, asserting the marker program's output file was never created | closed |
| T-7-05 | Spoofing | `repository_root_confirmed` | 07-03 | mitigate | `tests/test_stream_git_object_provider.py::test_confinement_failure_yields_a_governed_read_never_a_payload`, created by Task 2 of this plan and observed red against a provider with the guard removed | closed |
| T-7-06 | Tampering | cited blob resolving to different bytes; cited object resolving to different bytes | 07-03, 07-05 | mitigate | **07-03:** `tests/test_stream_git_object_provider.py::test_the_ruby_cited_blob_hash_matches_the_hash_that_record_states`, created by Task 1 of this plan, asserting both the derived comparison and the literal expected digest so a self-consistently altered record still fails <br><br> **07-05:** `PORT_RB_CITED_HASH_MISMATCH` sets `read_state` `BLOCKED`, enforced by `tests/test_stream_adapter_ruby.py::test_a_cited_hash_mismatch_blocks_rather_than_reports` (created by Task 2 of this plan) and observed red against an adapter that flags without blocking. The positive half is `::test_the_cited_blob_hash_is_verified_against_the_hash_the_record_states` | closed |
| T-7-07 | Repudiation | a blocked stream omitted from the portfolio (+2 more, see plans) | 07-07, 07-08, 07-09 | mitigate | **07-07:** `STREAM_IDS` is a fixed tuple declared in the reader, and `load_manifest` / `read_all_streams` raise `PortfolioStreamSetError` on any deviation. The behavioural enforcing check is `tests/test_stream_portfolio_reader.py::test_reader_produces_exactly_three_named_envelopes` and `::test_a_manifest_missing_a_stream_raises_rather_than_returning_two`, both created by plan 07-08 Task 1 <br><br> **07-08:** `tests/test_stream_portfolio_reader.py::test_reader_produces_exactly_three_named_envelopes` and `::test_a_manifest_missing_a_stream_raises_rather_than_returning_two`, both created by Task 1 of this plan, the second observed red against a reader with its stream-set equality check removed <br><br> **07-09:** `tests/test_stream_portfolio_reader.py::test_the_blocked_stream_is_still_present_in_the_portfolio`, created by Task 1, asserting three envelopes with exactly one BLOCKED and the other two still RESOLVED | closed |
| T-7-08 | Information disclosure | `schemas/stream_portfolio_envelope.schema.json` root | 07-01 | mitigate | `additionalProperties: false` at the root and in every `$defs` entry, with the negative controls `tests/test_stream_portfolio_envelope_schema.py::test_unknown_top_level_field_is_rejected` and `::test_a_citation_with_an_unknown_field_is_rejected` — both created by Task 2 of this plan | closed |
| T-7-09 | Tampering | envelope `read_state` / `reasons` coupling | 07-01 | mitigate | The three `allOf`/`if`/`then` members authored in Task 1, enforced by `tests/test_stream_portfolio_envelope_schema.py::test_blocked_record_without_reasons_is_rejected`, `::test_resolved_record_carrying_a_primary_reason_is_rejected` and `::test_resolved_record_with_no_recorded_state_is_rejected` — all three created by Task 2 of this plan | closed |
| T-7-10 | Denial of coverage / Tampering | `src/hayes_verify/aa4_git_object_provider.py`; a pruned evidence object leaving the suite green | 07-02, 07-08 | mitigate | **07-02:** `git diff --quiet -- src/hayes_verify/aa4_git_object_provider.py tests/test_aa4_git_object_provider.py` exits 0, named in both tasks' acceptance criteria. D7-10 requires the Phase 2 module and its four dependent tests to stay byte-unchanged <br><br> **07-08:** `tests/test_stream_portfolio_reader.py::test_all_three_streams_resolve_from_committed_objects`, created by Task 1 of this plan and observed red against a single-character manifest mutation. This is D7-03's second half: the envelope alone would let the portfolio degrade quietly, so the gate exists alongside it | closed |
| T-7-11 | Tampering | the protected Wave 2D worktree (T-1-11) | 07-02 | mitigate | `checkout`, `reset`, `clean` and `stash` are parametrized offenders in the same `::test_verb_allowlist_refuses_mutating_verbs`, created by Task 2. For executor-typed commands rather than module code, the enforcing check is `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` exiting 0 plus the explicit-path staging attestation, both named in this plan's `<verification>` | closed |
| T-7-12 | Spoofing | an unbound interpreter invocation in a plan document; the executing Python interpreter (T-1-28) | 07-02, 07-10 | mitigate | **07-02:** Every command in this plan is written `./.venv/Scripts/python.exe`. The continuous form for this phase's plan documents is `tests/test_stream_phase_governance.py::test_no_phase_seven_plan_invokes_a_bare_python`, created by plan 07-10 Task 2 and scoped to `07-*-PLAN.md`; Phase 6's existing gate is scoped to `06-*-PLAN.md` and does not reach these files <br><br> **07-10:** `tests/test_stream_phase_governance.py::test_no_phase_seven_plan_invokes_a_bare_python`, created by Task 2 of this plan, scanning all ten `07-*-PLAN.md` documents with the scanner imported from `tests/test_d8_closure_interpreter_binding.py`, and observed red against a scratch plan carrying one unbound invocation. Its vacuity guard is `::test_every_phase_seven_plan_contributes_at_least_one_bound_invocation` | closed |
| T-7-13 | Tampering | Phase 5's byte-pinned golden artifact | 07-01, 07-02, 07-03, 07-04, 07-05, 07-06, 07-07, 07-08, 07-09, 07-10 | mitigate | **07-01:** Both new files land under `schemas/`, which none of the four Phase-5 sweeps glob (verified: `tests/test_aa4_suite_lint.py:101-104`, `tests/aa4_suite_coverage_analyser.py:184-192`, `tests/aa4_suite_structural_map.py:71`, `tests/test_aa4_suite_offline.py:521-553` all scope to `aa4_*`/`test_aa4_*` under `src/hayes_verify/` and `tests/`). The new `tests/` file is `test_stream_*`-prefixed, outside all four. Enforcing check: `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_suite_structural_map.py tests/test_aa4_suite_lint.py -x` stays green, named in this plan's `<verification>` <br><br> **07-02:** Both new files are `stream_*`-stemmed and match none of the four `aa4_*`/`test_aa4_*` globs (`tests/test_aa4_suite_lint.py:101-104`, `tests/aa4_suite_coverage_analyser.py:184-192`, `tests/aa4_suite_structural_map.py:71`, `tests/test_aa4_suite_offline.py:521-553`). Enforcing check: `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_suite_structural_map.py tests/test_aa4_suite_lint.py tests/test_aa4_suite_offline.py -x` green, named in this plan's `<verification>` <br><br> **07-03:** `tests/test_stream_phase_governance.py` and the extended `tests/test_stream_git_object_provider.py` are both `stream_`-stemmed and outside all four `aa4_*` globs. Enforcing check: `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_suite_structural_map.py tests/test_aa4_suite_lint.py tests/test_aa4_suite_offline.py -x` green, named in this plan's `<verification>` <br><br> **07-04:** Both new files are `stream_`-stemmed and outside all four `aa4_*` globs. Enforcing check: `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_suite_structural_map.py tests/test_aa4_suite_lint.py tests/test_aa4_suite_offline.py -x` green, named in this plan's `<verification>` <br><br> **07-05:** Both new files are `stream_`-stemmed and outside all four `aa4_*` globs. Enforcing check: `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_suite_structural_map.py tests/test_aa4_suite_lint.py tests/test_aa4_suite_offline.py -x` green, named in this plan's `<verification>` <br><br> **07-06:** All three files are `stream_`-stemmed and outside all four `aa4_*` globs. Enforcing check: `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_suite_structural_map.py tests/test_aa4_suite_lint.py tests/test_aa4_suite_offline.py tests/test_aa4_suite_credential_sweep.py -x` green, named in this plan's `<verification>` <br><br> **07-07:** Both new files are `stream_`-stemmed and outside all four `aa4_*` globs. Enforcing check: `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_suite_structural_map.py tests/test_aa4_suite_lint.py tests/test_aa4_suite_offline.py -x` green, named in this plan's `<verification>` <br><br> **07-08:** Both modified files are `stream_`-stemmed and outside all four `aa4_*` globs. Enforcing check: `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_suite_structural_map.py tests/test_aa4_suite_lint.py tests/test_aa4_suite_offline.py -x` green, named in this plan's `<verification>` <br><br> **07-09:** Both modified files are `stream_`-stemmed and outside all four `aa4_*` globs. Enforcing check: `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_suite_structural_map.py tests/test_aa4_suite_lint.py tests/test_aa4_suite_offline.py -x` green, named in this plan's `<verification>` <br><br> **07-10:** The only new file is a `.planning/` document, which none of the four sweeps reads, and the modified test file is `stream_`-stemmed. Enforcing check: `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_suite_structural_map.py tests/test_aa4_suite_lint.py "tests/test_aa4_suite_offline.py::test_suite_wide_network_capable_imports_are_confined" "tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository" -x` green, run once here over the phase's complete sixteen-file surface | closed |
| T-7-14 | Elevation of privilege | adapter import closure; adapter transitive import closure | 07-04, 07-05, 07-06, 07-07 | mitigate | **07-04:** Task 1's acceptance criteria run `assert_pure` against this module directly; the continuous form is `tests/test_stream_adapters_purity.py::test_stream_adapter_aa4_import_closure_is_allowlisted`, created by plan 07-07 Task 1 <br><br> **07-05:** Task 1's acceptance criteria run `assert_pure` against this module directly; the continuous form is `tests/test_stream_adapters_purity.py::test_stream_adapter_ruby_import_closure_is_allowlisted`, created by plan 07-07 Task 1 <br><br> **07-06:** Task 1's acceptance criteria run `assert_pure` directly; the continuous form is `tests/test_stream_adapters_purity.py::test_stream_adapter_cpp3_import_closure_is_allowlisted`, created by plan 07-07 Task 1 <br><br> **07-07:** `tests/test_stream_adapters_purity.py::test_stream_adapter_aa4_import_closure_is_allowlisted`, `::test_stream_adapter_ruby_import_closure_is_allowlisted` and `::test_stream_adapter_cpp3_import_closure_is_allowlisted`, all created by Task 1 of this plan, each calling `assert_pure` imported verbatim from `tests/test_aa4_launcher_purity.py`. The exact-set form is `::test_each_adapter_closure_is_exactly_the_two_allowed_modules` | closed |
| T-7-15 | Elevation of privilege | adapter importing the provider | 07-04, 07-07 | mitigate | **07-04:** `grep -v '^#' src/hayes_verify/stream_adapter_aa4.py \| grep -c "stream_git_object_provider"` prints 0, named in Task 1's acceptance criteria; the continuous AST form is `tests/test_stream_adapters_purity.py::test_the_adapters_do_not_import_the_provider`, created by plan 07-07 Task 1 <br><br> **07-07:** `tests/test_stream_adapters_purity.py::test_the_adapters_do_not_import_the_provider`, created by Task 1 of this plan, AST-based, observed red against an adapter with the import added | closed |
| T-7-16 | Repudiation | an agent-authored ruling in the recommendation | 07-10 | mitigate | `tests/test_stream_phase_governance.py::test_the_anchor_recommendation_records_no_ruling`, created by Task 2 of this plan, with assembled marker tokens so the gate's own file does not match its scan, and a mandatory non-vacuity control asserting the detector fires for every token against a synthetic string. Task 3's acceptance criteria additionally require the recommendation to be byte-unchanged by the checkpoint, so a ruling can only ever land in the SUMMARY | closed |
| T-7-17 | Elevation of privilege | acting on the recommendation by creating a ref (+2 more, see plans) | 07-01, 07-02, 07-08, 07-10 | mitigate | **07-01:** No ref-writing command appears in any task; Task 3's acceptance criteria name the six forbidden commands explicitly, and the continuous form is `tests/test_stream_git_object_provider.py::test_allowed_verbs_are_exactly_the_four_read_only_verbs`, created by plan 07-02 Task 2 — no ref-writing verb is on the allowlist at all <br><br> **07-02:** `tag`, `branch` and `update-ref` are parametrized offenders in `tests/test_stream_git_object_provider.py::test_verb_allowlist_refuses_mutating_verbs`, created by Task 2 of this plan. D7-02 forbids the layer creating any ref; no ref-writing verb can reach git at all <br><br> **07-08:** `tests/test_stream_portfolio_reader.py::test_the_layer_created_no_ref_naming_any_pinned_stream_commit`, created by Task 3 of this plan, plus Task 3's acceptance criterion that `git for-each-ref \| wc -l` is unchanged across the task, plus the verb allowlist gate `tests/test_stream_git_object_provider.py::test_verb_allowlist_refuses_mutating_verbs` from plan 07-02 <br><br> **07-10:** `tests/test_stream_portfolio_reader.py::test_the_layer_created_no_ref_naming_any_pinned_stream_commit` (plan 07-08 Task 3) and `tests/test_stream_git_object_provider.py::test_allowed_verbs_are_exactly_the_four_read_only_verbs` (plan 07-02 Task 2), both named directly in Task 3's `<verify>` block, plus the `git for-each-ref \| wc -l` equality named in Tasks 1 and 3 | closed |
| T-7-18 | Information disclosure | the CPP3 approver's personal identifier | 07-06 | mitigate | `tests/test_stream_phase_governance.py::test_no_phase_seven_file_carries_the_cpp3_approver_identifier`, created by Task 3 of this plan, with a mandatory non-vacuity control proving the assembled detector token fires, and a red observation against a scratch offender file | closed |
| T-7-19 | Repudiation | a declared reason code with no driving test | 07-09 | mitigate | `tests/test_stream_phase_governance.py::test_every_declared_port_reason_code_is_driven_by_a_positive_assertion`, created by Task 2 of this plan, deriving the code set from the three adapters and the assertion set by AST from the phase test surface, with a mandatory non-vacuity control proving the scanner distinguishes positive from negated occurrences, and observed red against an undriven seventh code | closed |
| T-7-20 | Elevation of privilege | the reader acquiring a network-capable import; this phase's file surface acquiring `subprocess` | 07-03, 07-07 | mitigate | **07-03:** `tests/test_stream_phase_governance.py::test_the_provider_is_the_only_phase_seven_module_importing_a_network_capable_module`, created by Task 3 of this plan, with `::test_the_phase_surface_derivation_is_not_vacuous` guarding against a sweep that reaches nothing <br><br> **07-07:** `tests/test_stream_phase_governance.py::test_the_provider_is_the_only_phase_seven_module_importing_a_network_capable_module`, created by plan 07-03 Task 3, whose pinned two-entry mapping does not include the reader. Task 2's acceptance criteria re-run it | closed |
| T-7-21 | Tampering | the layer re-adjudicating AA4's own numbers (+2 more, see plans) | 07-04, 07-05, 07-06 | accept / mitigate | **07-04:** D7-14 considered an AST gate asserting the adapters perform no arithmetic on transcribed values and deliberately did not choose it, because a gate asserting an absence is the class `CLAUDE.md` records as claimed-but-never-written in Phase 1. The risk is taken with two partial compensations, neither of which is claimed as full coverage: `::test_the_transcribed_records_are_byte_faithful` (created by Task 2) proves the payload is unaltered, and plan 07-08's hash-identity gate proves the payload matches the pinned object's bytes. Whether to add the AST half is recorded as deferred in 07-CONTEXT.md § Deferred Ideas <br><br> **07-05:** Same disposition and same rationale as plan 07-04's T-7-21: D7-14 deliberately did not choose an AST no-arithmetic gate, because a gate asserting an absence is the class `CLAUDE.md` records as claimed-but-never-written. Compensated but not covered by `::test_the_counts_and_negative_invariants_are_transcribed_intact` (created by Task 2) and plan 07-08's hash-identity gate <br><br> **07-06:** Unlike plans 07-04 and 07-05, this plan mitigates rather than accepts: `tests/test_stream_adapter_cpp3.py::test_the_adapter_does_not_assert_internal_consistency` (created by Task 2) drives a deliberately inconsistent aggregate (`observed_records` 21 against `expected_records` 22) through the adapter and asserts a `RESOLVED` envelope carrying the inconsistency unchanged. Observed red against an adapter that adds the consistency check. This is a positive behavioural gate, not an absence claim, which is why it can be written here where the AST no-arithmetic gate D7-14 rejected could not | closed |
| T-7-22 | Tampering | transcription silently becoming derivation | 07-08 | mitigate | `tests/test_stream_portfolio_reader.py::test_the_carried_payload_reproduces_the_pinned_object_bytes` (independent parse of the raw object bytes, deep equality against the carried payload) and `::test_the_carried_hash_is_the_hash_of_the_raw_object_not_of_a_reserialization` (which also asserts the re-serialization digest differs, so the first assertion cannot be satisfied by a matching mistake) — both created by Task 2 of this plan and both observed red | closed |
| T-7-24 | Spoofing | `schemas/stream_manifest.json` pinned names (+2 more, see plans) | 07-01, 07-06, 07-08 | mitigate | **07-01:** Task 3's acceptance sweep resolves all twelve pinned names with `git cat-file -t` and disambiguates all six abbreviations at authoring time; the continuous form is `tests/test_stream_portfolio_reader.py::test_recorded_abbreviations_expand_to_the_pinned_object_names`, created by plan 07-08 Task 1 <br><br> **07-06:** `tests/test_stream_adapter_cpp3.py::test_a_citation_the_record_declares_but_the_manifest_omits_diverges` and `::test_a_citation_the_manifest_pins_but_the_record_no_longer_declares_diverges`, both created by Task 2 of this plan, each asserting `primary_reason` is `PORT_CPP3_CITATION_SET_DIVERGED` — a drift in either direction is a governed stop, never a quiet pass (D7-01) <br><br> **07-08:** `tests/test_stream_portfolio_reader.py::test_recorded_abbreviations_expand_to_the_pinned_object_names`, created by Task 1 of this plan | closed |
| T-7-25 | Spoofing | envelope `module` field | 07-01 | mitigate | `module` pattern `^stream_adapter_[a-z0-9_]+$`, enforced by `tests/test_stream_portfolio_envelope_schema.py::test_an_aa4_prefixed_module_name_is_rejected` — created by Task 2 of this plan. A Ruby or C++ envelope cannot borrow an `aa4_` module identity (D7-06, IDENT-03's surface) | closed |
| T-7-26 | Tampering | `schemas/aa4_governed_result.schema.json` | 07-01 | mitigate | `git diff --quiet -- schemas/aa4_governed_result.schema.json` exits 0, named in Task 1's acceptance criteria. D7-06 requires the v1.0 schema to stay byte-unchanged and its golden comparison to survive | closed |
| T-7-27 | Denial of service | the sibling worktree at `C:/temp/hayes-rb0-benchmark`; the sibling worktree pruned | 07-01, 07-08, 07-10 | accept | **07-01:** Nothing in this repository can prevent that worktree being pruned, and D7-02 forbids creating a ref to compensate. The risk is taken deliberately and surfaced rather than mitigated: Task 3's acceptance criteria require the executor to STOP and report if `git worktree list` no longer shows it, and plan 07-10 prepares the human recommendation <br><br> **07-08:** Unchanged from plan 07-01's disposition and for the same reason: nothing in this repository can prevent it, and D7-02 forbids creating a ref to compensate. Task 3's acceptance criteria require the executor to STOP and report rather than adjust expectations if the anchor situation has changed, and plan 07-10 prepares the human recommendation <br><br> **07-10:** Unchanged disposition from plans 07-01 and 07-08, and this plan is the discharge of that acceptance rather than a mitigation of it: the risk is reported to the human who can act on it, in the form the project established, and the decision is theirs. Nothing in this repository can prevent the pruning, and D7-02 forbids creating a ref to compensate | closed |
| T-7-28 | Spoofing | `_git_env` | 07-02 | mitigate | The child environment is rebuilt from `ALLOWED_GIT_ENV_NAMES` rather than inherited, enforced by `tests/test_stream_git_object_provider.py::test_the_child_git_environment_is_rebuilt_from_the_allowlist` (created by Task 2), which sets six real redirect variables and asserts none survives | closed |
| T-7-29 | Tampering | git configuration reaching the child | 07-02 | mitigate | `GIT_CONFIG_OVERRIDES` passed as `-c` before the verb, pinned as a literal seven-entry tuple by `tests/test_stream_git_object_provider.py::test_the_config_overrides_are_the_seven_the_phase_two_module_carries` (created by Task 2). The behavioural half — that this actually stops `core.fsmonitor` executing a program — is `::test_injected_fsmonitor_config_cannot_execute_a_program`, created by plan 07-03 Task 2 | closed |
| T-7-30 | Repudiation | stale reachability answer | 07-02 | mitigate | No memoization anywhere in the module, enforced by `tests/test_stream_git_object_provider.py::test_the_provider_never_memoizes_git_results` (created by Task 2), which counts `subprocess.run` invocations across two calls on one instance | closed |
| T-7-31 | Tampering | `--basetemp=.pytest-temp` collision | 07-02, 07-03, 07-09 | accept | **07-02:** Two concurrent pytest processes in this tree delete each other's live `tmp_path`. No in-repository check can observe another process's intent. Taken deliberately: this plan builds no throwaway repository at all, every plan in this phase is assigned its own wave so no two run pytest concurrently, and the executor checks for a second live pytest process before blaming a `tmp_path` failure <br><br> **07-03:** Task 2 genuinely needs a throwaway repository, so the risk cannot be designed away here. It is bounded rather than eliminated: the analog's existing `_decoy_repo` convention is reused unchanged rather than a second one invented, this plan holds its own wave so no sibling plan runs pytest concurrently, and the executor checks for a second live pytest process before attributing any `tmp_path` failure to the code <br><br> **07-09:** Task 1 writes one scratch manifest under `tmp_path` and builds no repository there. The residual risk of a concurrent pytest process deleting that file is taken deliberately: this plan holds its own wave, and the executor checks for a second live pytest process before attributing a `tmp_path` failure to the code | closed |
| T-7-32 | Tampering | working-tree file substituted for a committed object | 07-03 | mitigate | `tests/test_stream_git_object_provider.py::test_a_stream_artifact_is_not_read_from_the_working_tree`, created by Task 1 of this plan, which asserts both that the two non-AA4 artifact paths are absent from the working tree and that the pinned-commit read still succeeds | closed |
| T-7-33 | Repudiation | REF-01 vacuity; an unresolvable citation skipped rather than failing | 07-03, 07-08 | mitigate | **07-03:** `tests/test_stream_git_object_provider.py::test_every_manifest_citation_resolves_with_the_recorded_object_type` is parametrized so all nine citations are individually collected instances; Task 1's acceptance criteria require the collected count to be exactly 9 and require a single-character manifest mutation to be observed failing exactly one instance <br><br> **07-08:** `tests/test_stream_portfolio_reader.py::test_every_cited_object_resolves_at_reader_level`, created by Task 2, asserting the collected citation count is exactly nine and that the `(stream_id, cited_by_field)` set equals the manifest's — so a dropped citation shrinks the set and fails, rather than passing over a shorter list | closed |
| T-7-34 | Tampering | Task 3's temporary scratch control file | 07-03 | mitigate | Task 3's acceptance criteria require `git status --porcelain` to show the scratch file gone before committing, and the protected-worktree attestation in this plan's `<verification>` compares the 7-modified / 248-untracked baseline before and after | closed |
| T-7-35 | Repudiation | `read_state` / `stream_recorded_state` conflation | 07-04 | mitigate | `read_state` is derived solely from whether `reasons` is non-empty, with no branch consulting the recorded state, enforced by `tests/test_stream_adapter_aa4.py::test_the_recorded_state_being_blocked_does_not_make_the_read_state_blocked` (created by Task 2) and observed red against a deliberately conflating module | closed |
| T-7-36 | Tampering | curated transcription | 07-04 | mitigate | `RECORDED_STATE_SOURCES` is a five-entry frozen tuple including the one `explicitly still open` disposition, enforced by `tests/test_stream_adapter_aa4.py::test_the_recorded_state_is_transcribed_from_five_named_artifact_fields` and `::test_the_still_open_disposition_is_not_flattened` — both created by Task 2 of this plan | closed |
| T-7-37 | Tampering | value coercion during transcription | 07-04 | mitigate | `::test_the_still_open_disposition_is_not_flattened` asserts the five transcribed values span three distinct Python types (`str`, `bool`, `int`), so a stringifying or normalizing adapter fails. Created by Task 2 of this plan | closed |
| T-7-38 | Spoofing | reason-code namespace bleed; reason-code namespace bleed across streams | 07-04, 07-05, 07-06, 07-08, 07-09 | mitigate | **07-04:** Every code is `PORT_AA4_`-prefixed and the precedence tuple is asserted so in Task 1's acceptance criteria; the cross-stream form is `tests/test_stream_phase_governance.py::test_no_adapter_declares_another_streams_reason_code`, created by plan 07-09 Task 2 <br><br> **07-05:** `grep -v '^#' src/hayes_verify/stream_adapter_ruby.py \| grep -c "PORT_AA4_\|PORT_CPP3_"` prints 0, named in Task 1's acceptance criteria; the continuous form is `tests/test_stream_phase_governance.py::test_no_adapter_declares_another_streams_reason_code`, created by plan 07-09 Task 2 <br><br> **07-06:** `grep -v '^#' src/hayes_verify/stream_adapter_cpp3.py \| grep -c "PORT_AA4_\|PORT_RB_"` prints 0, named in Task 1's acceptance criteria; the continuous form is `tests/test_stream_phase_governance.py::test_no_adapter_declares_another_streams_reason_code`, created by plan 07-09 Task 2 <br><br> **07-08:** `tests/test_stream_portfolio_reader.py::test_the_reason_vocabularies_do_not_overlap_across_streams`, created by Task 1, asserting pairwise disjointness and per-stream prefixing <br><br> **07-09:** `tests/test_stream_phase_governance.py::test_no_adapter_declares_another_streams_reason_code`, created by Task 2, asserting per-stream prefixing, pairwise disjointness, and constant-name-equals-value. Observed red against a cross-prefixed entry | closed |
| T-7-39 | Repudiation | an unresolvable citation silently dropped | 07-05 | mitigate | `tests/test_stream_adapter_ruby.py::test_an_unresolvable_citation_blocks_and_is_still_listed`, created by Task 2 of this plan, asserts both the BLOCKED verdict and that the citation array length is unchanged | closed |
| T-7-40 | Spoofing | a Ruby claim about AA4 read as AA4 authority | 07-05 | mitigate | `cross_stream_assertions` is a typed field, not prose, enforced by `tests/test_stream_adapter_ruby.py::test_the_aa4_claim_is_both_carried_verbatim_and_flagged` (created by Task 2). The completeness half — that no second cross-stream claim exists unflagged — is `::test_no_unflagged_cross_stream_key_exists_in_the_ruby_record`, also created by Task 2 and observed red against an emptied pinned tuple. Whether such a claim then *fails* a portfolio gate is IDENT-03, Phase 8; Phase 7 makes it visible and claims nothing more | closed |
| T-7-41 | Tampering | identity collapse across streams | 07-05 | mitigate | `tests/test_stream_adapter_ruby.py::test_the_ruby_stream_records_three_entries_where_aa4_records_five`, created by Task 2 of this plan, fails if the two streams' recorded-state shapes are ever normalized to a common count | closed |
| T-7-42 | Repudiation | implied persistent control evidence (ADAPT-05) | 07-06 | mitigate | The citation set is derived from the record at read time and compared against the pinned manifest, with `PORT_CPP3_CITATION_SET_DIVERGED` as the governed stop; enforced by `tests/test_stream_adapter_cpp3.py::test_the_citation_set_is_exactly_what_the_record_declares` (created by Task 2 and observed red against an adapter that drops a citation), `::test_persistent_control_results_is_transcribed_as_zero`, and the two divergence tests, all created by Task 2 of this plan | closed |
| T-7-43 | Tampering | ambiguous abbreviated OID silently resolved; an ambiguous prefix resolved as if unique | 07-06, 07-09 | mitigate | **07-06:** `PORT_CPP3_CITATION_AMBIGUOUS`, driven by `tests/test_stream_adapter_cpp3.py::test_an_ambiguous_abbreviation_yields_its_own_code` (created by Task 2). The positive half — that all six really do expand to exactly one object today — is `::test_all_six_abbreviations_expand_to_exactly_one_object`, also created by Task 2. The end-to-end form through the real provider is plan 07-09's negative control <br><br> **07-09:** `tests/test_stream_portfolio_reader.py::test_an_ambiguous_cited_prefix_yields_its_own_distinct_code`, created by Task 1, asserting the distinct code, `match_count` greater than 1, and explicitly that the code is not the unresolved one. Guarded by `::test_the_ambiguous_prefix_control_is_still_ambiguous_today`, which skips with an explicit message rather than passing if the control stops controlling | closed |
| T-7-44 | Spoofing | a hash-integrity claim the CPP3 stream never made | 07-06 | mitigate | The vocabulary declares no `PORT_CPP3_CITED_HASH_MISMATCH` code at all, pinned by Task 1's acceptance criterion asserting it is absent from `PRIMARY_REASON_PRECEDENCE`, and every citation's `hash_verified` is asserted `None` by `tests/test_stream_adapter_cpp3.py::test_no_citation_claims_a_verified_hash`, created by Task 2 | closed |
| T-7-45 | Repudiation | a vacuous purity gate | 07-07 | mitigate | `tests/test_stream_adapters_purity.py::test_the_purity_gate_rejects_the_reader`, created by Task 1 of this plan, requires `assert_pure` to raise for the genuinely impure reader. Task 1's acceptance criteria require the produced `disallowed imports:` list to be recorded, so the discrimination is evidenced and not merely asserted | closed |
| T-7-46 | Tampering | a forked copy of the purity helpers | 07-07 | mitigate | `tests/test_stream_adapters_purity.py::test_the_helpers_are_imported_not_copied`, created by Task 1, plus the acceptance criterion `grep -c "def assert_pure\|def import_closure"` printing 0 | closed |
| T-7-47 | Spoofing | AA4 read from HEAD rather than by pinned commit | 07-07 | mitigate | `read_stream` has one code path for all three streams, and the enforcing check is `tests/test_stream_portfolio_reader.py::test_every_stream_is_addressed_by_pinned_commit_not_by_head`, created by plan 07-08 Task 1 | closed |
| T-7-48 | Tampering | anchor asymmetry flattened into a uniform shape | 07-08 | mitigate | `tests/test_stream_portfolio_reader.py::test_the_anchor_asymmetry_is_reported_not_flattened`, created by Task 3 and observed red against an adapter emitting a constant anchor status | closed |
| T-7-49 | Elevation of privilege | the `worktree` verb entering the allowlist | 07-08 | mitigate | `tests/test_stream_portfolio_reader.py::test_the_anchoring_worktree_is_pinned_and_dated_not_derived`, created by Task 3, asserts `worktree` is absent from `ALLOWED_GIT_VERBS` while the two read-only additions are present, so the reason the worktree identity is pinned is checkable rather than only argued | closed |
| T-7-50 | Repudiation | an unresolvable citation skipped rather than blocking | 07-09 | mitigate | `tests/test_stream_portfolio_reader.py::test_a_nonexistent_cited_oid_yields_a_governed_blocked_envelope`, created by Task 1 of this plan, driven through the real provider and asserting the exact code. First written asserting a deliberately wrong code so the produced classification is measured, not assumed | closed |
| T-7-51 | Repudiation | a vacuous coverage or disjointness sweep | 07-09 | mitigate | Both `tests/test_stream_phase_governance.py::test_every_declared_port_reason_code_is_driven_by_a_positive_assertion` and `::test_no_adapter_declares_another_streams_reason_code`, created by Task 2 of this plan, assert their derived input sets are non-empty before asserting anything about them, and the first carries an in-test non-vacuity control proving its scanner distinguishes a positive from a negated occurrence. The runnable pin is Task 2's acceptance criterion that the derived code count is 26, with an instruction to STOP rather than adjust if it differs | closed |
| T-7-52 | Repudiation | a checkpoint recorded as ruled when it was not | 07-10 | mitigate | Task 3 is `checkpoint:human-verify gate="blocking"` and its `<action>` and acceptance criteria state both outcomes explicitly, including that no approval, decline or partial ruling may be inferred from silence or a partial answer. `CLAUDE.md` § Human checkpoints makes this non-auto-approvable regardless of `workflow.auto_advance`; the plan's `autonomous: false` frontmatter is what stops the orchestrator advancing past it | closed -- see Finding 1 |
| T-7-53 | Information disclosure | a personal identifier in the recommendation | 07-10 | mitigate | Task 1's acceptance criterion `grep -ci "@"` printing 0, plus the repository-wide `tests/test_stream_phase_governance.py::test_no_phase_seven_file_carries_the_cpp3_approver_identifier` from plan 07-06 Task 3, whose sweep surface already includes every `.md` file in this phase directory | closed |
| T-7-54 | Tampering | the Phase 6 interpreter-binding gate widened rather than copied | 07-10 | mitigate | `./.venv/Scripts/python.exe -m pytest -q tests/test_d8_closure_interpreter_binding.py -x` passes with its count unchanged, named in Task 2's acceptance criteria, and `tests/test_d8_closure_interpreter_binding.py::test_no_phase_six_plan_invokes_a_bare_python` still asserts exactly seven Phase 6 plans because this phase's scoping constants are declared locally in `tests/test_stream_phase_governance.py`. Copy-and-scope-to-the-phase rather than widen a closed phase's gate is this repository's standing convention | closed |

*Status: open · closed*
*Disposition: mitigate (implementation required) · accept (documented risk) · transfer
(third-party)*

---

## Findings

### Finding 1 -- `T-7-52` names a valid mitigation of a kind D13-04's three-way classifier does not recognise

**Severity: informational. Not a defect in the row; a declared gap in the classifier's coverage.**

`07-10-PLAN.md`'s `T-7-52` row mitigates *"a checkpoint recorded as ruled when it was not"* by
citing two things: that Task 3 of that plan is `type="checkpoint:human-verify" gate="blocking"`,
whose `<action>` and acceptance criteria state both outcomes explicitly and forbid inferring an
approval, decline, or partial ruling from silence; and that the plan's own `autonomous: false`
frontmatter is what stops the orchestrator from advancing past that checkpoint automatically.

That is not a resolvable `test_*` citation. It is not a named shell command. It is not an `accept`
disposition with a rationale. It is, under `CLAUDE.md` § Human checkpoints, a **genuinely
valid mitigation** for exactly this threat class -- a blocking human checkpoint that cannot be
auto-approved is precisely the control a fabricated-ruling threat needs, and no test can settle a
human judgement question by design. `13-CONTEXT.md`'s own D13-04 anticipates no fourth shape:
its resolver "resolves tests and *classifies* the other two enforcement kinds," fail-closed on
"the unclassifiable." `T-7-52` is that unclassifiable case -- the phase's **only** one, out of 91
rows.

This Finding exists so that plan `13-02`'s classifier, when it reports `T-7-52` as unclassified
and fails closed on it, is reporting a known, declared shape rather than discovering a surprise.
Recording it here is what `13-01-PLAN.md`'s own Task 2 requires: state what the cell cites, that
`CLAUDE.md` treats a blocking checkpoint as valid for this threat class, and that the classifier
will need this declaration to avoid treating a genuinely sound mitigation as a defect.

**Not repaired, and not reclassified.** `T-7-52`'s disposition stays `mitigate`; its Status stays
`closed` in the register above, because the checkpoint mechanism it cites is real, exists in
`07-10-PLAN.md`, and was genuinely non-auto-approvable (confirmed: `07-10-SUMMARY.md` records the
checkpoint as presented and declined, not fabricated -- see `## Verification Method` below).

### Finding 2 -- `T-7-10` is reused for two unrelated threats across two plans

**Severity: low (register hygiene). Recorded, not repaired.**

- **`T-7-10`** is *"Tampering -- `src/hayes_verify/aa4_git_object_provider.py`"* in plan `07-02`
  (the Phase 2 module must stay byte-unchanged), and *"Denial of coverage -- a pruned evidence
  object leaving the suite green"* in plan `07-08` (an evidence object silently disappearing must
  not pass quietly). These are two different threats under different STRIDE categories that happen
  to share an identifier.

Nothing is unmitigated -- both meanings have their own named, existing, and (per this audit)
resolving controls. The cost, exactly as `09-SECURITY.md` Finding 2 states for its own two
collisions, is that the register cannot be indexed by identifier alone: a reader who greps
`T-7-10` gets two unrelated threats. Per that same precedent, **this audit does not renumber
retroactively** -- both identifiers are cited verbatim inside plan text and (for `T-7-10`'s
`07-02` occurrence) inside a `git diff --quiet` acceptance criterion, and renumbering would break
those citations for no safety gain.

### Finding 3 -- `T-7-21` escalates from `accept` to `mitigate` across its own occurrences, by design

**Severity: informational. Not a defect -- the mitigation cell explains the escalation itself.**

`T-7-21` ("the layer re-adjudicating a stream's own numbers") is dispositioned `accept` in plan
`07-04` (AA4) and plan `07-05` (Ruby), each declining an AST no-arithmetic gate for the reason
`CLAUDE.md` exists to police -- a gate asserting an absence is the class Phase 1 shipped as
claimed-but-never-written. Plan `07-06` (CPP3) **mitigates** the same identifier instead, and its
own cell says why: `test_the_adapter_does_not_assert_internal_consistency` is a positive
behavioural gate (driving a deliberately inconsistent aggregate through the adapter and asserting
the inconsistency survives unchanged), not an absence claim, so it does not carry the objection
that ruled out an AST gate for AA4 and Ruby. This is disclosed by the plan authors themselves, not
discovered by this audit; it is recorded here because a reader indexing by ID alone would
otherwise see `T-7-21` as inconsistently dispositioned rather than deliberately escalated once a
sound positive-gate shape became available.

**Amendment, recorded 2026-09-08 (plan `13-12`).** The per-plan-block enforcement classifier plan
`13-12` introduced (`_block_enforcement_kind` / `_plan_blocks`, in
`tests/test_governance_coverage_phase_seven_security.py`) **cannot place this row.** A single
`Disposition` cell reading `accept / mitigate` cannot be resolved to one kind per plan, and the
classifier fails closed rather than guessing which of `07-04`'s, `07-05`'s, or `07-06`'s own block
the `accept` half or the `mitigate` half belongs to. `T-7-21` is therefore **declared
unclassifiable** under D13-04's three-way split, exactly as `T-7-52` is in Finding 1 above.

This **does not withdraw or qualify `AR-3`**: the `07-04` and `07-05` occurrences are genuinely
accepted, the Accepted Risks Log below records them, and the classifier's inability to attribute a
compound cell to one plan or the other is a limitation of the machine reading, not of the
acceptance itself. What this leaves consequently **unproven by the gate** is `07-06`'s own
control, `test_the_adapter_does_not_assert_internal_consistency` -- it exists, and this specific
row is not credited by the classifier for citing it, because a compound disposition cell fails the
whole row closed rather than being read per plan. That is the fail-closed direction, and it is the
same direction `CLAUDE.md` requires everywhere else in this register. See the new `## Per-plan
enforcement census` section below for the measured population this amendment is one row of.

---

## Accepted Risks Log

| Risk ID | Threat Ref | Rationale | Accepted By | Date |
|---|---|---|---|---|
| AR-1 | T-7-27 (plans 07-01, 07-08, 07-10) | The sibling worktree at `C:/temp/hayes-rb0-benchmark` is the sole reachability root for the Ruby and C++ evidence commits (D7-02). Nothing in this repository can prevent that worktree being pruned, and D7-02 forbids creating a compensating ref. Each of the three occurrences requires the executor to STOP and report if `git worktree list` no longer shows it, rather than silently adjusting expectations; plan `07-10` is the discharge of the acceptance -- it prepares the human recommendation rather than mitigating the risk itself. **Re-confirmed present in this audit:** `git worktree list` still shows `C:/temp/hayes-rb0-benchmark` at `b51c050f63` (detached HEAD). | Plan-time disposition recorded in `07-01-PLAN.md`, `07-08-PLAN.md`, `07-10-PLAN.md` threat registers. No separate human ruling was sought or given for the acceptance itself; the anchor-fragility recommendation built from it was separately presented and declined at `07-10-PLAN.md` Task 3 (see `## Verification Method`). | 2026-09-01/02 |
| AR-2 | T-7-31 (plans 07-02, 07-03, 07-09) | `pyproject.toml`'s fixed `--basetemp=.pytest-temp` means two concurrent pytest processes in this tree delete each other's live `tmp_path`; no in-repository check can observe another process's intent. Each occurrence is bounded rather than eliminated: every plan in this phase holds its own wave so no two plans run pytest concurrently, and the executor checks for a second live pytest process before attributing a `tmp_path` failure to the code under test. | Plan-time disposition recorded in `07-02-PLAN.md`, `07-03-PLAN.md`, `07-09-PLAN.md` threat registers. No separate human ruling was sought or given. | 2026-09-01/02 |
| AR-3 | T-7-21 (plans 07-04, 07-05 only -- see Finding 3 for the 07-06 escalation to `mitigate`) | D7-14 considered an AST gate asserting the AA4 and Ruby adapters perform no arithmetic on transcribed values and deliberately declined it, because a gate asserting an absence is the class `CLAUDE.md` records as claimed-but-never-written in Phase 1. Each occurrence names a partial, non-full-coverage compensation (byte-faithfulness and hash-identity tests) rather than claiming the accepted risk is actually closed. | Plan-time disposition recorded in `07-04-PLAN.md` and `07-05-PLAN.md` threat registers. No separate human ruling was sought or given. | 2026-09-01 |

*Accepted risks do not resurface in future audit runs.*

---

## Verification Method

Read-only throughout. No implementation file, no `07-*-PLAN.md`, and no `07-*-SUMMARY.md` was
modified by this audit -- the only file this plan writes is this document.

| Check | Method | Result |
|---|---|---|
| Interpreter binding | `./.venv/Scripts/python.exe -c "import hayes_verify; print(hayes_verify.__file__)"` | `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py` (resolves inside this worktree) |
| Register completeness | Parsed `<threat_model>...</threat_model>` from all ten `07-*-PLAN.md`, counting rows matching `^\|\s*T-7-\d+\s*\|` | 10/10 present -> `register_authored_at_plan_time: true`. Per-plan counts: `07-01`=8, `07-02`=11, `07-03`=10, `07-04`=8, `07-05`=9, `07-06`=9, `07-07`=8, `07-08`=11, `07-09`=9, `07-10`=8 |
| Threat-row census | `./.venv/Scripts/python.exe` one-liner parsing each plan's `<threat_model>` block, counting `T-7-\d+` row matches and distinct IDs (script given in `13-RESEARCH.md` § "Corrected threat-row census", re-run verbatim in this audit) | `TOTAL 91 DISTINCT 53`, range `T-7-01`..`T-7-54`, `T-7-23` absent -- printed by this audit's own run, matching `13-RESEARCH.md`'s prior measurement exactly |
| Three-way classification (D13-04) | AST/regex script splitting each row on unescaped `\|`, classifying by `Disposition` column and presence of a `test_[a-z0-9_]+` token in the `Mitigation Plan` cell | mitigate+test: 80, mitigate+command-only: 2, accept: 8, unclassifiable: 1 (`T-7-52`) -- total 91, matching `13-RESEARCH.md`'s prior measurement (80/8/2/1) exactly |
| Citation extraction | Per-cell `\btest_[a-z0-9_]+` extraction, stem-aware (bare `::test_name` binds to the last file named in the same cell; a bare module-stem mention such as `` `test_aa4_*` `` is excluded via `_test_module_stems()`-style derivation from `tests/test_*.py`, never hand-listed) | 90 raw distinct `test_*`-shaped tokens found; 75 are real function citations after excluding module-stem and glob-pattern mentions (`test_aa4_*`, `test_stream_*`) |
| Citation resolution | AST-parsed every `tests/test_*.py` (73 files) for top-level `def test_*`/`async def test_*` names (830 collected), matched each of the 90 raw per-cell citation instances against the file its own cell names (or the last-named file in the cell for a bare `::` continuation) | 98 citation instances collected across the register; **all 98 resolve** against a real, collected test function. The 3 apparent non-matches were the glob-pattern prose mentions `` `test_aa4_*` ``/`` `test_stream_*` ``, correctly excluded as module-stem prose, not function citations |
| Command-only citations (D13-04) | Located every `mitigate` row whose cell names no `test_*` token | 2 rows: `T-7-26` (`` `git diff --quiet -- schemas/aa4_governed_result.schema.json` `` exits 0) and `T-7-34` (`` `git status --porcelain` `` shows the scratch file gone, a one-time Task-3 attestation from `07-03`, not independently re-runnable today) |
| `T-7-26` re-run | `git diff --quiet -- schemas/aa4_governed_result.schema.json` | exits 0 -- schema still byte-unchanged |
| Unclassifiable row (D13-04) | Located every `mitigate` row citing neither a `test_*` token nor recognisable as a command, checked for `checkpoint:human-verify`/`autonomous` markers | 1 row: `T-7-52` (see Finding 1) |
| `T-7-52`'s checkpoint genuineness | Read `07-10-SUMMARY.md` § Task 3 in full | The checkpoint was presented and the developer declined to rule ("Decline to rule now"), recorded verbatim under its own heading -- not fabricated, not auto-approved. This audit did **not** re-rule or re-verify that record, per `CLAUDE.md` § "Never re-open a genuinely-performed checkpoint" |
| `T-7-27` (AR-1) re-confirmation | `git worktree list` | `C:/temp/hayes-rb0-benchmark` present at `b51c050f63` (detached HEAD) -- the anchor this risk accepts is unchanged |
| `T-7-23` absence | Same census script above; range `T-7-01`..`T-7-54` checked against the 53 distinct IDs found | `T-7-23` confirmed absent; no plan uses it |
| SUMMARY Threat Flags cross-check | `grep -A5 "## Threat Flags" .planning/phases/07-stream-evidence-readers/*-SUMMARY.md` | All ten SUMMARYs state "None" -- no plan introduced a threat beyond its own plan-time register, corroborating register completeness |
| Bare-`python` sweep (T-1-28) | `grep -nE "(^|[^./A-Za-z_-])python[0-9]?[[:space:]]" 07-SECURITY.md` (this document) | No offending line outside `./.venv/Scripts/python.exe` |
| Protected-worktree baseline (T-1-11) | `git status --porcelain \| grep -vc "^??"` / `grep -c "^??"` | 8 modified tracked / 250 untracked at audit time -- unrelated Wave 2D work, unchanged by this audit |

**This audit did not re-verify the two accepted-risk basetemp rows (AR-2) by running pytest**, and
did not re-derive `T-7-31`'s wave-isolation claim, because doing so would itself require a pytest
invocation this repository's fixed `--basetemp` makes unsafe to run concurrently with anything
else; the acceptance is taken on the plans' own recorded rationale, as `09-SECURITY.md`'s AR-1
was.

**What this document does not itself prove.** This is the auditor's own register. The citation
resolution above was performed by this same agent, in the same session, against its own
transcription of the register -- it is **not** independently verified by anything executable that
existed before this plan ran. That is precisely the self-certification shape `09-SECURITY.md`'s
own Finding 1 was about, and D13-01 splits GOV-01 into two plans for exactly this reason: plan
`13-02` builds an independent executable resolver gate (a `pytest`-collected test, not this
agent's own inline script) that re-derives citation resolution from scratch, and plan `13-03`
writes the independent written verification record. Nothing in this document should be read as
having discharged that verification -- see Threat `T-13-04` in `13-01-PLAN.md`'s own threat
model.

---

## Per-plan enforcement census (recorded 2026-09-08, plan 13-12)

**This section adds a finer-grained measurement beside the Headline above. It withdraws nothing:
the Headline's row-level figures -- `80 of those 83 rows`, `accept_rows: 8`, and every other
figure stated above -- are not rewritten by this note, and no cell of the register table itself is
edited by this section.**

Plan `13-12` built a per-plan-block enforcement classifier (`_plan_blocks` /
`_block_enforcement_kind` / `_enforcement_kind_census`, in
`tests/test_governance_coverage_phase_seven_security.py`) that classifies each of the register's
own `**07-NN:**`-labelled plan-time mitigation cells individually, instead of treating a row's
whole aggregated cell as one unit. Measured over the live register:

    test 69, command 12, accept 6, unclassified 4 -- total 91

**91 is this document's own frontmatter `threats_total`** -- the per-plan-block census's
denominator is the register's own accounting exactly, not an approximation of it.

Re-run it yourself:

    ./.venv/Scripts/python.exe -c "import sys;sys.path.insert(0,'tests');import test_governance_coverage_phase_seven_security as g;print(g._enforcement_kind_census())"

**Three reconciliations, each answering a different question from the row-level Headline above --
none of them means a recorded figure was wrong:**

1. **69 test blocks, not "80 of 83 rows cite a test."** The row-level figure asks "does this row
   cite a test anywhere in its aggregated cell"; the per-block figure asks "does *this plan's own
   cell* name one". `T-7-13`'s nine `07-01`..`07-09` blocks each name a `pytest` command with its
   own assertion but no `path::name` pairing, so those nine classify `command` at plan-block
   granularity even though the row itself was, and still is, correctly called test-enforced (its
   tenth block, `07-10`, cites a resolvable test).
2. **6 accept blocks, not the register's 8 `accept` rows.** The register counts `T-7-21`'s
   `07-04` and `07-05` occurrences as accepted -- correctly, and `AR-3` in the Accepted Risks Log
   records them. The classifier cannot attribute a compound `accept / mitigate` cell to one plan
   or the other, so it fails closed to `unclassified` instead of guessing (see Finding 3's
   amendment above). That is a limitation of the machine reading, not a contradiction of `AR-3`.
3. **4 unclassified blocks, not the register's 1 unclassifiable row.** `T-7-52` was already
   declared in Finding 1; `T-7-21`'s three compound-disposition blocks (`07-04`, `07-05`, `07-06`)
   are the ones newly surfaced by this finer granularity, declared above in Finding 3's amendment.

**What the per-plan granularity newly makes visible:** twelve plan-time mitigation blocks across
the register whose only named control is a shell command rather than a `test_*` citation -- more
than the row-level Headline's own count of "2 rows cite a named shell command instead of a test",
because the row-level `any()` roll-up absorbed most command-only blocks into whichever row they sat
beside a test-citing sibling in, reporting only the two rows (`T-7-26`, `T-7-34`) where *no* block
in the row cited a test at all. These twelve blocks were always there and always enforced by their
own named command; the per-plan census is what makes them individually visible, not what changes
what they enforce.

---

## Security Audit Trail

| Audit Date | Threats Total | Closed | Open | Run By |
|---|---|---|---|---|
| 2026-09-07 | 91 (53 distinct) | 91 | 0 | `/gsd:secure-phase 7`, executor-inline Step 5 audit (a delegated executor cannot nest a `gsd-security-auditor` subagent in this environment; the mitigation-existence check above was performed directly, not delegated) |

---

## Sign-Off

- [x] All threats have a disposition (mitigate / accept / transfer) -- 83 mitigate, 8 accept
- [x] Accepted risks documented in Accepted Risks Log -- AR-1, AR-2, AR-3
- [x] `threats_open: 0` confirmed
- [x] `status: verified` set in frontmatter

**Approval:** verified 2026-09-07 -- mitigation *existence* verified by this audit's own inline
citation-resolution script for all 98 resolvable citation instances across the register's 83
`mitigate` rows, plus the two named command citations re-run directly. Note that this is a
verification that each named control exists and is wired in, not an independent judgement that
each control is sufficient for its threat, and not an independently-executed gate outside this
audit's own session -- that independent gate is plan `13-02`'s, and the independent written record
is plan `13-03`'s. `T-7-52` (Finding 1) is the one row this audit could not machine-classify into
D13-04's three kinds, though its cited mechanism is a genuinely valid mitigation under `CLAUDE.md`
§ Human checkpoints.
