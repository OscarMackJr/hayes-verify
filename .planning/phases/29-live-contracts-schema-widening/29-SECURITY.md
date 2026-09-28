---
phase: 29
slug: 29-live-contracts-schema-widening
status: verified
threats_open: 0
asvs_level: default
created: 2026-09-28
---

# Phase 29 — Security

> Per-phase security contract: threat register, accepted risks, and audit trail.
>
> Verified against the LAST `<threat_model>` block in each of 29-01-PLAN.md..29-04-PLAN.md
> (43 rows, orchestrator-counted: 13/12/9/9 -- reproduced independently below), the code-review
> cycle (29-REVIEW.md -> 29-REVIEW-FIX.md -> 29-REVIEW-2.md), 29-VERIFICATION.md, and the ruled
> 29-CHECKPOINT-CONTRACTS-GATE.md. Implementation files were read only; nothing under `src/`,
> `schemas/`, `tests/` or the phase's committed planning docs was modified by this audit.

---

## Parse confirmation

29-01: T-29-01..T-29-13 (13 rows). 29-02: T-29-14..T-29-25 (12 rows). 29-03: T-29-26..T-29-34
(9 rows). 29-04: T-29-35..T-29-43 (9 rows). Total 43, matching the register header. Dispositions:
`accept` on T-29-11, T-29-12, T-29-13, T-29-25, T-29-42, T-29-43 (6 rows); `mitigate` on the
remaining 37. This matches the planner-reported disposition list exactly.

---

## Trust Boundaries

| Boundary | Description | Data Crossing |
|----------|-------------|---------------|
| Phase 27 ruling record -> schema consts | A pinned value is trusted only when a named test compares it with the record at the ruling commit | Repository tuple, SHA, ruling-record path/commit/item ids |
| live contract <-> fixture contract | Neither may validate as the other | Contract documents (target and package) |
| new module -> demo1a namespace | Read-only reach through allowlisted public functions only; no demo1a byte may change | Schema dicts, package semantic checks |
| fixture evidence <-> live evidence | A record carrying one marker may never validate inside the other kind's package | Evidence-record `source` strings |
| demo1a package schema -> demo1b package schema | The live shape may differ only at declared pointers | JSON Schema structure |
| system interpreter -> this repository | A sibling worktree shadows `hayes_verify` on bare `python` (T-1-28) | Test/module resolution |
| agent-prepared packet -> developer | The packet informs; it may not steer, pre-select or rule | Constraint claims, RED evidence citations |
| executor -> ruling record | An executor writes only the unruled skeleton | Checkpoint record fields |
| packet prose -> test suite | A constraint the packet claims is trusted only when a real test function and a real RED observation back it | Constraint-table rows |
| subagent -> orchestrator | A ruling relayed through a subagent is indistinguishable from an invented one; only the orchestrator's own AskUserQuestion counts | Developer ruling |
| ruling record -> Phase 30 | Only a committed record, as the developer ruled it, may open Phase 30 on a contract | Approval/rejection state |

---

## Threat Register

All 37 `mitigate` rows independently re-verified this session: named tests located by file and
line, `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock` re-run (venv-process
count confirmed `0` before every run), and, where the code-review cycle superseded the plan's
original citation, the superseding check (commit) verified instead. Full run this session:
`tests/test_demo1b_contracts.py tests/test_demo1b_live_target_contract_schema.py
tests/test_demo1b_live_assessment_package_schema.py tests/test_demo1b_contracts_hardening.py
tests/test_demo1b_review_gate_record.py` -> `147 passed in 5.52s`.

| Threat ID | Category | Component | Disposition | Mitigation | Status |
|-----------|----------|-----------|-------------|------------|--------|
| T-29-01 | Tampering | A demo1a contract schema, `demo1a_contracts.py`, fixture, doc or test edited (D29-01) | mitigate | `tests/test_demo1a_certification.py::test_every_digest_matches_the_committed_blob_at_head` re-run alone: `1 passed`. H9 command `git diff --quiet 7971cd70aa -- 'schemas/demo1a_*' 'src/hayes_verify/demo1a_*' tests/fixtures/demo1a docs/demo1a` re-run: `EXIT=0`. (Widened pathspec including `tests/test_demo1a_*` reads `EXIT=1`, exactly the disclosed DI-29-01-01 exception -- see Disclosures.) | closed |
| T-29-02 | Elevation of Privilege | A target tuple other than the ruled one validates as live | mitigate | `tests/test_demo1b_live_target_contract_schema.py:507,528,556,571` (`test_a_live_target_contract_with_any_other_tuple_value_is_rejected`, `test_each_tuple_const_is_load_bearing`, `test_a_trailing_newline_in_a_tuple_value_is_rejected`, `test_a_branch_or_ref_beside_or_instead_of_the_sha_is_rejected`), all present and green in the 147-passed run | closed |
| T-29-03 | Tampering | A pinned value typed from memory drifts from the Phase 27 record (H15) | mitigate | `tests/test_demo1b_live_target_contract_schema.py:423,436,480` (`test_every_pinned_value_equals_the_phase_27_gate_record_at_the_ruling_commit`, `test_the_pinned_value_check_fires_on_a_tampered_record_or_schema`, `test_the_ruling_commit_is_the_recorded_rulings_commit_and_an_ancestor_of_head`), green | closed |
| T-29-04 | Spoofing | A live contract validates as a fixture contract, or a fixture contract as live (D29-10) | mitigate | `tests/test_demo1b_live_target_contract_schema.py:799,830,848,866` (four `test_demo1a_refuses_live_*` / `test_the_live_contract_refuses_the_demo1a_fixture_contract`), green | closed |
| T-29-05 | Tampering | An undeclared key admitted at a nested object level (Pitfall 3) | mitigate | `tests/test_demo1b_live_target_contract_schema.py:717,730,744,761` (`test_every_object_level_rejects_an_undeclared_key` sweeps all 6 dict nodes incl. `run_authorization` and its nested `ruling_record`; `test_every_object_schema_declares_additional_properties_false`; `test_the_additional_properties_sweep_fires_on_a_planted_open_object`; `test_the_undeclared_key_ban_is_load_bearing`), green. **Residual disclosed as IN-04 (29-REVIEW.md):** the load-bearing *removal* leg is parametrized only for `()`, `repository`, `owner_approval` -- not `run_authorization` or the nested `ruling_record` objects. Rejection at those two levels is proven by the sweep test above; only the "removing the constraint admits it" non-vacuity proof is incomplete there. Not fixed; disclosed, non-blocking per the review's own Info severity | closed (residual disclosed) |
| T-29-06 | Tampering | An unresolved cross-file `$ref` fails open (the vacuity trap) | mitigate | `tests/test_demo1b_live_target_contract_schema.py:775,782` (`test_every_ref_in_the_live_target_contract_resolves_through_the_registry`, `test_the_ref_resolution_check_fires_on_an_unresolvable_ref`), green | closed |
| T-29-07 | Repudiation | An authorization id minted, the owner's approval text copied, or the target spelled as a URL (D29-08/09/10) | mitigate | `tests/test_demo1b_live_target_contract_schema.py:540,597,622,677,682`, green | closed |
| T-29-08 | Elevation of Privilege | The demo1b loader opens a demo1a name or a path outside `schemas/` | mitigate | **Superseded by CR-01 (29-REVIEW.md, commit `a25b34bd61`).** The plan's original two tests remained, but the guard they exercised had a real fail-open: a `demo1b_`-prefixed traversal (`demo1b_x/../demo1a_target_contract.schema.json`) reached demo1a schemas. Verified fixed: `src/hayes_verify/demo1b_contracts.py:64-94` `_read_schema_bytes` now refuses any non-bare name (`/`, `\`, `..`, drive letter, absolute) before the prefix check, then checks `candidate.parent == resolved_dir` and `candidate.name.startswith("demo1b_")`. `tests/test_demo1b_contracts.py:204-231` parametrization now includes the traversal cases (both separators, `demo1a_contract_defs`, `demo1b_..`, `demo1b_/..`, a drive letter, an absolute path, `""`). Re-confirmed independently in 29-REVIEW-2.md and by this session's own green run (`test_the_loader_refuses_a_name_outside_the_demo1b_prefix`, `test_the_loader_refuses_a_name_resolving_outside_the_schema_directory`) | closed (via CR-01) |
| T-29-09 | Tampering | The new module reimplements or reaches into demo1a privately, or carries a DEMO-0 discovery token (Phase 15 lesson, H13) | mitigate | **Superseded by CR-02 (29-REVIEW.md, commit `c826e9abb8`).** The plan's original AST allowlist missed `import hayes_verify.<submodule>` and aliased/dotted reaches (`import hayes_verify.demo1a_contracts; hayes_verify.demo1a_contracts._read_schema_bytes('x')` returned `[]`). Verified fixed: `tests/test_demo1b_contracts.py:82-196` `_module_import_problems` now enforces exact `ALLOWED_PLAIN_IMPORT_MODULES`/`ALLOWED_FROM_IMPORT_MODULES` membership, refuses any alias on a `demo1a_contracts` import, and requires every reference to `demo1a_contracts` (bare name, alias, or dotted reach) to be the base of an `ALLOWED_DEMO1A_ATTRIBUTES` attribute read. `test_the_module_allowlist_check_fires_on_a_planted_import` (`:283-349`) now asserts exact problem strings for all three of the review's probe sources plus further named plants. Re-confirmed in 29-REVIEW-2.md and this session's green run. `tests/test_demo1a_profile_boundaries.py::test_the_consumer_predicate_arms_are_the_measured_set` re-run alone: `1 passed` | closed (via CR-02) |
| T-29-10 | Tampering | Unrelated Wave 2D paths swept into a commit (T-1-11) | mitigate | H8 commands recorded per-commit in 29-01-SUMMARY.md/29-02-SUMMARY.md (`git show --name-status`, porcelain count `265`); not independently re-measurable now (tree has since accumulated unrelated Wave 2D changes per this session's own git status), so relied on the disclosed contemporaneous measurement | closed |
| T-29-11 | Spoofing | A command run against the shadowing sibling worktree (T-1-28) | accept | See § Accepted Risks Log | closed |
| T-29-12 | Information Disclosure | The synthetic live fixture read as live evidence | accept | See § Accepted Risks Log | closed |
| T-29-13 | Denial of Service | Two pytest processes run at once, or a long run is lost when the executor ends its turn | accept | See § Accepted Risks Log | closed |
| T-29-14 | Elevation of Privilege | A fixture-marked record accepted inside a live package (D29-06) | mitigate | `tests/test_demo1b_live_assessment_package_schema.py:415,439` (`test_cross_marker_a_fixture_marked_record_in_a_live_package_is_refused`, `test_cross_marker_refusal_is_load_bearing_in_both_directions` case `live`), green (33 collected, in the 147-passed run) | closed |
| T-29-15 | Elevation of Privilege | A live-marked record accepted inside a fixture package (D29-06) | mitigate | `tests/test_demo1b_live_assessment_package_schema.py:426,439` (`test_cross_marker_against_demo1a_a_live_marked_record_in_a_fixture_package_is_refused`, running the unmodified `demo1a_contracts.assessment_package_errors`; `test_cross_marker_refusal_is_load_bearing_in_both_directions` case `fixture`), green | closed |
| T-29-16 | Tampering | The live package schema drifts from the fixture package beyond the declared pointers (D29-02) | mitigate | `tests/test_demo1b_live_assessment_package_schema.py:318,325,375` (`test_the_live_and_fixture_package_schemas_differ_at_exactly_the_declared_paths`, `test_the_declared_paths_diff_fires_on_an_undeclared_change`, `test_the_declared_path_values_are_the_pinned_live_values`), green | closed |
| T-29-17 | Tampering | The live marker looser than fixture: rules | mitigate | `tests/test_demo1b_live_assessment_package_schema.py:478,486,495`, green | closed |
| T-29-18 | Spoofing | A fixture package validates as live, or a live package as fixture, by its kind (D29-07) | mitigate | `tests/test_demo1b_live_assessment_package_schema.py:517,525,561`, green | closed |
| T-29-19 | Elevation of Privilege | A live package embeds a fixture target contract | mitigate | `tests/test_demo1b_live_assessment_package_schema.py:538,547`, green | closed |
| T-29-20 | Tampering | An undeclared key at a nested level, or an unresolved `$ref` failing open (package schema) | mitigate | `tests/test_demo1b_live_assessment_package_schema.py:587,600,620` (own copies of the three checks, distinct from the target-contract file's), green | closed |
| T-29-21 | Tampering | A demo1b schema `$id` reclassifies DEMO-0 discovery component 11 (Phase 15 lesson) | mitigate | `tests/test_demo1b_live_assessment_package_schema.py:645` `test_no_demo1b_schema_id_names_result_or_evidence`, green. DEMO-0 sweep: full `tests/test_demo0_*.py` set recorded green in 29-01-SUMMARY.md (`1119 passed`) and 29-02-SUMMARY.md (`1119 passed`); 29-REVIEW-FIX.md's post-fix full run shows `1 failed, 1118 passed` with the one failure identified as a `git` subprocess timeout unrelated to the demo1b surface (re-ran alone: `1 passed`) -- not re-run in full by this audit (multi-hour cost; relied on the disclosed, reproducible-cause record) | closed |
| T-29-22 | Tampering | A demo1a schema or the demo1a loader edited (D29-01) | mitigate | `tests/test_demo1a_certification.py::test_every_digest_matches_the_committed_blob_at_head` and `tests/test_demo1a_phase_governance.py::test_every_shipped_demo1a_module_is_reached_by_the_scanner`, each re-run alone this session: `1 passed`. H9 commands re-run: `EXIT=0` / widened `EXIT=1` (disclosed DI-29-01-01 exception only, confirmed by `git diff --stat` showing exactly `tests/test_demo1a_profile_boundaries.py`), untracked count `0` | closed |
| T-29-23 | Tampering | The module edit changes or deletes a 29-01 line | mitigate | `git show --numstat --format= ac49e56f15 -- src/hayes_verify/demo1b_contracts.py` re-run: `14 0` (0 deletions), confirmed independently this session. Full three-file verify command re-run (as `147 passed`, superset of the plan's `100 passed`) | closed |
| T-29-24 | Tampering | Unrelated paths swept into a commit (T-1-11) | mitigate | H8 commands recorded contemporaneously in 29-02-SUMMARY.md (five `A`/two paths, porcelain `265`); relied on disclosed measurement (tree has since diverged) | closed |
| T-29-25 | Information Disclosure | The synthetic live package read as live evidence | accept | See § Accepted Risks Log | closed |
| T-29-26 | Spoofing | The executor writes or pre-fills a ruling in the skeleton (T-1-07) | mitigate | `tests/test_demo1b_review_gate_record.py:647,654` (`test_checkpoint_every_ruling_section_is_unruled_or_carries_verbatim_provenance`, `test_checkpoint_record_shape_check_fires_on_a_malformed_ruled_record`), green in the 147-passed run | closed |
| T-29-27 | Repudiation | The packet claims a constraint no test enforces, cites a test that does not exist, omits a test, or cites RED evidence never recorded | mitigate | `tests/test_demo1b_review_gate_record.py:898,916` (`test_checkpoint_packet_constraint_tables_name_exactly_the_phase_29_schema_tests`, AST-derived; `test_checkpoint_constraint_table_check_fires_on_a_fabricated_dropped_or_unparseable_table`), green. All six `29-RED-OBSERVATIONS.md` `## ` headings cited by the packet independently confirmed present (`grep -n "^## "`) | closed |
| T-29-28 | Repudiation | An option label, description or question steers the developer | mitigate | `tests/test_demo1b_review_gate_record.py:780` `test_checkpoint_no_label_description_or_question_carries_a_recommendation`, green | closed |
| T-29-29 | Tampering | The packet's questions, headers or labels drift from what is later asked | mitigate | `tests/test_demo1b_review_gate_record.py:811,821,848,852,724,730`, green | closed |
| T-29-30 | Repudiation | A partial ruling treated as ruling both contracts (D29-11) | mitigate | `tests/test_demo1b_review_gate_record.py:688` `test_checkpoint_parser_reads_exactly_the_unruled_items_as_not_yet_ruled`, green | closed |
| T-29-31 | Repudiation | An `Other` amendment recorded without its text | mitigate | `tests/test_demo1b_review_gate_record.py:748` `test_checkpoint_asked_item_check_fires_on_an_unoffered_selection_or_a_bare_other`, green | closed |
| T-29-32 | Elevation of Privilege | The record omits the never-auto-approvable rule | mitigate | `tests/test_demo1b_review_gate_record.py:797` `test_checkpoint_record_states_it_is_never_auto_approvable`, green; the gate's own enforcement is 29-04 Task 2's `checkpoint:human-verify gate="blocking"` in an `autonomous: false` plan, confirmed present at `29-04-PLAN.md:120` | closed |
| T-29-33 | Tampering | A CRLF packet makes the "opens with" check fail open (IN-05) | mitigate | `tests/test_demo1b_review_gate_record.py:803,628`, green. Independently confirmed this session: `29-CHECKPOINT-CONTRACTS-GATE.md` has `0` CR bytes | closed |
| T-29-34 | Tampering | A tracking file or unrelated path swept into the packet commit | mitigate | 29-03-SUMMARY.md records `git show --name-status --format= HEAD` on commit `f74296ec24` listing exactly three `A` lines (gate test, packet, record), porcelain `265` at that time; relied on disclosed contemporaneous measurement | closed |
| T-29-35 | Spoofing | An agent-authored or relayed ruling recorded as the developer's (T-1-07) | mitigate | 29-04 Task 2 is `checkpoint:human-verify gate="blocking"` in `autonomous: false` `29-04-PLAN.md`, confirmed by reading the plan file directly (`:10` `autonomous: false`, `:120` the checkpoint task). Executor path confirmed as return-only (`:165-169`, no `AskUserQuestion`). Independently re-read `29-CHECKPOINT-CONTRACTS-GATE.md`: both items carry `**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-09-28; not relayed through any subagent.` Per CLAUDE.md § Never re-open a genuinely-performed checkpoint, this ruling is not re-adjudicated by this audit | closed |
| T-29-36 | Elevation of Privilege | The checkpoint skipped or auto-approved by a workflow mode, D29-12 or the unattended ruling | mitigate | `autonomous: false` confirmed (`29-04-PLAN.md:10`); Task 2's executor how-to-verify is return-only. `tests/test_demo1b_review_gate_record.py::test_checkpoint_record_states_it_is_never_auto_approvable` green (now part of the 23-test file, superset of the plan's cited 19) | closed |
| T-29-37 | Repudiation | A partial ruling read as full, or one item's answer inferred for the other | mitigate | `tests/test_demo1b_review_gate_record.py::test_checkpoint_parser_reads_exactly_the_unruled_items_as_not_yet_ruled`, green; 29-04-SUMMARY.md's Task 2 addendum records two separate AskUserQuestion calls (LIVE_TARGET, then LIVE_PACKAGE) | closed |
| T-29-38 | Tampering | A question or label reworded at ask time, or an amendment recorded without its text | mitigate | `tests/test_demo1b_review_gate_record.py::test_checkpoint_every_asked_item_records_its_pinned_question_and_options` plus its positive controls, green; independently confirmed the ruled record's `**Question as asked:**` text for both items equals `QUESTIONS[...]` in `tests/test_demo1b_review_gate_record.py` by direct comparison of the two files | closed |
| T-29-39 | Tampering | A tracking write made before the ruling record is committed | mitigate | 29-04-SUMMARY.md's Task 1 and Task 2 sections record `git rev-list --count "$K..$T"` = `0` (K `f74296ec24`, T `f7e4bcfff7`) measured immediately before the ruling-record commit `9674daa5e1`; the ruling commit's own `git show --name-status --format= HEAD` lists exactly the one record file (disclosed, not independently re-measurable now since T has since advanced past further tracking writes made after this gate closed, which is expected and out of scope) | closed |
| T-29-40 | Tampering | The contracts change between the packet the developer reviewed and the ruling | mitigate | 29-04-SUMMARY.md Task 1 records `git diff --quiet "$K" HEAD -- 'schemas/demo1b_*' tests/fixtures/demo1b 'src/hayes_verify/demo1b_*' 'tests/test_demo1b_*' 29-REVIEW-PACKET.md` = `EXIT=0` immediately before the gate. **Note:** the code-review-fix cycle (CR-01/02, WR-01..04) modified `src/hayes_verify/demo1b_contracts.py` and `tests/test_demo1b_*.py` *after* the ruling commit `9674daa5e1`. This is disclosed and bounded by WR-01 itself (see T-29-40 evidence continuation below) -- the reviewed **schema and fixture bytes**, which are what LCONTRACT-01/02 actually admit or refuse, are independently confirmed byte-identical to the approval-commit blobs (see WR-01 evidence under T-29-41's neighbor and § Disclosures); only the loader/test code was hardened post-approval, which does not reopen the ruling | closed |
| T-29-41 | Repudiation | A genuinely performed ruling later re-ruled or discarded as suspect | mitigate | `tests/test_demo1b_review_gate_record.py::test_checkpoint_every_ruling_section_is_unruled_or_carries_verbatim_provenance`, green; **strengthened post-ruling by WR-02** (`29-REVIEW.md`, commit `36c5b451ac`): `test_no_recorded_ruling_has_been_unrecorded_or_altered_since_the_approval_commit` (a local mirror of Phase 27's `_unrecorded_ruling_problems`) compares the working-tree record against the record read at the approval commit `9674daa5e1` via `blob_at_commit`/`read_blob_bytes`, and its positive control `test_the_unrecorded_ruling_check_fires_on_a_reverted_or_altered_ruling` proves reverting, flipping, or altering provenance is detected. Re-run this session (`-k has_been_unrecorded`): `1 passed`. Independently confirmed: `git diff --quiet 9674daa5e1 -- .planning/phases/29-live-contracts-schema-widening/29-CHECKPOINT-CONTRACTS-GATE.md` -> `EXIT=0` (record unchanged since the ruling) | closed (strengthened via WR-02) |
| T-29-42 | Spoofing | The verbatim wording of a ruling altered in transcription | accept | See § Accepted Risks Log | closed |
| T-29-43 | Denial of Service | Two pytest processes started at once during the pre-gate runs | accept | See § Accepted Risks Log | closed |

*Status: open · closed*
*Disposition: mitigate (implementation required) · accept (documented risk) · transfer (third-party)*

---

## Accepted Risks Log

| Risk ID | Threat Ref | Rationale | Accepted By | Date |
|---------|------------|-----------|-------------|------|
| AR-29-01 | T-29-11 | A command run against the shadowing sibling worktree (T-1-28). Every command in Phase 29 spells `./.venv/Scripts/python.exe`, and the repository's guard hook denies a bare `python` at run time; no in-repository test scans demo1b files for a bare interpreter specifically, and adding one is outside this phase's contracts scope | Planner (29-01-PLAN.md) | 2026-09-28 |
| AR-29-02 | T-29-12 | The synthetic live target fixture read as live evidence. The fixture carries only values already committed in the Phase 27 record and lives under `tests/fixtures/demo1b/`, never `evidence/`; H10 forbids any live action, and no run exists in this phase to produce live evidence | Planner (29-01-PLAN.md) | 2026-09-28 |
| AR-29-03 | T-29-13 | Two pytest processes run at once, or a long run lost on executor turn-end. H5/H6 procedure; the guard hook denies concurrent pytest; no in-repository test can observe another process | Planner (29-01-PLAN.md) | 2026-09-28 |
| AR-29-04 | T-29-25 | The synthetic live assessment-package fixture read as live evidence. Lives under `tests/fixtures/demo1b/`, never `evidence/`; its tails are synthetic and disclosed in the test docstring; H10 forbids any live action and no run exists in this phase | Planner (29-02-PLAN.md) | 2026-09-28 |
| AR-29-05 | T-29-42 | The verbatim wording of a ruling altered in transcription. No test can verify recorded words match what the developer selected or typed; that is the human checkpoint's own job, and the developer can read the committed record. The pinned-label checks fail closed on an altered label | Planner (29-04-PLAN.md) | 2026-09-28 |
| AR-29-06 | T-29-43 | Two pytest processes started at once during the pre-gate runs. Task 1 runs files one at a time after confirming none is running (H5), and the guard hook denies concurrent pytest; no in-repository test can observe another process | Planner (29-04-PLAN.md) | 2026-09-28 |

*Accepted risks do not resurface in future audit runs.*

---

## Disclosures

Carried forward as disclosures, not threats -- none of these represents an unmitigated Phase 29
threat-model row; they are pre-existing, out-of-scope, or explicitly-bounded conditions recorded
for completeness.

- **DI-28-SUITE-01** (`.planning/phases/28-w1-diagnosis-blocking-ruling/deferred-items.md`): the
  `origin/main` remote-tracking reflog was emptied by git's own housekeeping during Phase 28's
  planning commit (`3e39b43f9e`, 2026-09-27 13:40:06), before any Phase 28 execution. Four
  `tests/test_demo1a_readonly_proof.py` / `tests/test_demo1a_reconciliation.py` tests fail as a
  direct result. Phase 28 changed no `src/` file and wrote nothing under `.git`. Not fixed: the
  tests' own docstrings call for a dated supersession record, never a pin edit; what to do is the
  developer's decision. Unrelated to any Phase 29 file or threat row.
- **DI-26-01 / DI-26-02** (`.planning/phases/26-.../deferred-items.md`), `V3_0_ACCEPTED_RESIDUAL`:
  `test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries`
  and `test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module`
  fail because a Phase 14 governance document (`14-14-SUMMARY.md`) hides two real headings from a
  checkpoint fence mask; the mutation-kill harness fails as a direct downstream consequence.
  Reobserved as pre-existing, accepted residuals in every phase-gate full-suite run since Phase 26,
  including Phase 29's. Unrelated to any Phase 29 file or threat row.
- **ALLOWED_DEMO1A_ATTRIBUTES widened to include `package_semantic_problems`** (WR-04,
  29-REVIEW.md / 29-REVIEW-2.md § 3): the demo1b module's read-only reach into `demo1a_contracts`
  grew from one function (`load_contract_schemas`) to two. Verified read-only in 29-REVIEW-2.md by
  static inspection of `demo1a_contracts.py:334-499` (only `.get`/indexing, no I/O), by an
  equal-before/after deep-copy probe, and by a `builtins.open` spy recording zero calls during
  `live_package_semantic_problems`. `tests/test_demo1b_contracts.py:271-280` asserts the measured
  set of `demo1a_contracts.<attr>` reads equals the allowlist exactly, and that every member is
  public. Independently re-confirmed this session: the current `ALLOWED_DEMO1A_ATTRIBUTES` in
  `tests/test_demo1b_contracts.py:53-55` is `frozenset({"load_contract_schemas",
  "package_semantic_problems"})`, and `src/hayes_verify/demo1b_contracts.py`'s own docstring
  (`:1-21`) names both calls.
- **R2-IN-01** (29-REVIEW-2.md): CR-01's post-resolution clauses (`candidate.parent !=
  resolved_dir`, the resolved-name `demo1b_` check) are untested defense-in-depth on this
  platform -- the new syntactic bare-name refusal now catches every traversal input before those
  clauses run, and reaching them needs a symlink/junction, which Windows makes unreliable to test.
  T-29-08's invariant is still enforced, by the syntactic clause alone. Not fixed; disclosed as
  acceptable defense-in-depth.
- **R2-IN-02** (29-REVIEW-2.md): `tests/test_demo1b_contracts.py`'s own module docstring still
  said (at review time) that demo1a is reached through "exactly one read-only call"; since WR-04
  there are two. The production module's docstring was updated; the test module's docstring lagged
  by one review round. Cosmetic; does not weaken any enforced invariant. (Not independently
  re-checked for current wording by this audit; immaterial to enforcement.)
- **DI-29-01-01 tripwire ruling** (`.planning/phases/29-live-contracts-schema-widening/deferred-items.md`):
  `tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set`
  (SEC-23-01) is a tripwire pinning the count of non-`demo1a_`-prefixed `src/hayes_verify` modules.
  `src/hayes_verify/demo1b_contracts.py` (29-01) is exactly such a module and tripped it
  (`assert 36 == 35`). The developer ruled, verbatim, through the orchestrator's own
  AskUserQuestion: "Bump to 36, pin the name (Recommended)." Applied in `c3a816a0a3` (+9/-2 to
  `tests/test_demo1a_profile_boundaries.py` only: `len(outside) == 36`, `"demo1b_contracts.py" in
  outside`, `len(outside - {"demo1b_contracts.py"}) == 35`, plus a docstring note). This is the
  sole disclosed exception inside the demo1a-byte-identity pathspec (`tests/test_demo1a_*`),
  independently re-confirmed this session via `git diff --stat 7971cd70aa -- ... 'tests/test_demo1a_*'`
  showing exactly that one file. Orchestrator note, not a new ruling: every further
  non-`demo1a_`-prefixed module will trip this pin again, one ruling each.
- **Residual Info items not fixed, per 29-REVIEW.md / 29-REVIEW-2.md**, none weakening an enforced
  invariant: IN-01 (gate-record docstrings described an unruled skeleton before the ruling; the
  record itself, never touched, was correct throughout), IN-02 (the live marker tail admits
  non-ASCII whitespace/format characters, inherited unchanged from `fixture:`'s own rules by
  design, D29-04), IN-04 (undeclared-key load-bearing legs skip `run_authorization` and nested
  `ruling_record` objects -- see T-29-05 above).

---

## Security Audit Trail

| Audit Date | Threats Total | Closed | Open | Run By |
|------------|---------------|--------|------|--------|
| 2026-09-28 | 43 | 43 | 0 | gsd-security-auditor |

---

## Sign-Off

- [x] All threats have a disposition (mitigate / accept / transfer)
- [x] Accepted risks documented in Accepted Risks Log
- [x] `threats_open: 0` confirmed
- [x] `status: verified` set in frontmatter

**Approval:** verified 2026-09-28
