# Phase 20 -- Close Measurements

Date: 2026-09-16. HEAD at measurement start: `1658e5981d`. Every figure below is copied from a
command's own output or from the committed record; nothing here is retyped from a plan, and
nothing is carried forward from an earlier plan's SUMMARY. Section A is machine-compared against
the committed record by
`tests/test_demo1a_reconciliation.py::test_the_close_measurements_section_a_matches_the_record`,
so a retyped figure in it is a red test rather than a reader's problem.

Every command in this document is run with the bound interpreter `./.venv/Scripts/python.exe`
(T-1-28). No bare interpreter name appears anywhere in this file.

## A. Record totals

Read from the committed `docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json`, emitted by
`./.venv/Scripts/python.exe -c` over the record's own root fields rather than typed:

```
population_count: 289
change_counts: {"ADDED": 282, "MODIFIED": 7}
presence_class_counts: {"ABSENT": 219, "TRACKED_DIFF": 19, "TRACKED_SAME": 3, "UNTRACKED_SAME": 38, "UNTRACKED_DIFF": 10}
group_counts: {"onboarding-module": 11, "onboarding-test-or-schema": 22, "evaluator-registry-or-family": 30, "aa4-live-evaluator": 2, "aa4-authority-record": 36, "generated-output": 125, "script": 29, "other": 34}
authority_basis_counts: {"AUTHORITY_CANDIDATE_RECORD": 14, "ORIGIN_MAIN_AUTHORITY_RECORD": 5, "BINDING_RECORD": 2, "ORIGIN_MAIN_CERTIFICATION": 11, "CANDIDATE_OR_DRAFT_REGISTRY": 10, "NONE_BY_RULE": 247}
final_state_counts: {"reuse": 0, "adapt": 41, "reference-only": 225, "not-relevant": 11, "blocked-pending-authority": 12}
judged_count: 289
record_status: "COMPLETE"
judgement_review_state: "AGENT_AUTHORED_NOT_REVIEWED_BY_DEVELOPER"
```

`final_state_counts` sums to 289 and covers only the five declared states. `judged_count` equals
the population, and `unjudged_paths` is empty, which is what `record_status` `COMPLETE` means here
and all it means.

**`record_status` `COMPLETE` is not a review.** `judgement_review_state` still reads
`AGENT_AUTHORED_NOT_REVIEWED_BY_DEVELOPER`, and it is a schema `const`
(`tests/test_demo1a_reconciliation_schema.py::test_the_record_cannot_claim_developer_review`). All
289 judgements are agent-authored and await the developer at Phase 21's blocking contracts review.
Nothing in this phase records, infers or implies that a review has taken place.

**The completion check, replayed uncaught.** The non-vacuity case was run outside pytest so its
output could be quoted rather than summarised:

```
$ ./.venv/Scripts/python.exe -c "<deepcopy the committed record, strip one row's judgement, leave every root count and the status alone>"
CLEAN: []
REMOVED: .gitattributes
STATUS_STILL: COMPLETE
   COUNT_MISMATCH: final_state_counts
   COUNT_MISMATCH: judged_count
   COUNT_MISMATCH: unjudged_paths
   UNJUDGED_PATH: .gitattributes
```

The clean record reports nothing; a record that silently drops one path while still calling itself
complete is reported by that path's own name and by each count the drop falsifies. That is the leg
that makes the completion pin non-vacuous (T-20-90).

## B. Read-only proof (RECON-02)

Read from the committed record's `read_only_proof` block:

```
all_layers_hold True   origin_only_commit_count 83
 layer STRONG   holds True  reason None
 layer REF      holds True  reason None
 layer MODERATE holds True  reason None
```

- **STRONG.** `merge_base_of_head_and_origin` is `c10105fd7f86c09882089fe1b98e28a910d6f544`, and
  `origin_only_commits_reachable_from_head` is `0`.
- **REF (D20-13).** `ref_value` is `ee9aa255451591e1e64c611b2ffbcb6e60e43ede`. The newest reflog
  entry is still the pinned fetch: old `19e7188c12dd888fa7646d6032abdf4e2bd20620`, new
  `ee9aa255451591e1e64c611b2ffbcb6e60e43ede`, timestamp `1787850572 -0400`, message
  `fetch origin main: fast-forward`.
- **MODERATE.** `sha_field_hits` 0, `message_abbreviation_hits` 0, `subject_hits` 0,
  `origin_main_movements_beyond_merge_base` 0.

Re-measured at close: `git rev-parse refs/remotes/origin/main` returns
`ee9aa255451591e1e64c611b2ffbcb6e60e43ede`, unmoved.

**The five codes the proof does not cover**, recorded as unprovable rather than as proven absent:

```
FETCH_THAT_MOVED_NO_REF
OPERATION_PERFORMED_AND_REVERTED_IN_ANOTHER_CLONE
REFLOG_EXPIRY_OR_DELETION
PUSH_IS_A_REMOTE_SIDE_FACT
CHERRY_PICK_WITH_AN_EDITED_SUBJECT_OR_NO_COMMIT
```

## C. Adoption gate and capability figures (RECON-03)

Adoption gate, from the record's `adoption_gate` block:

```
manifest_path        docs/demo1a/DEMO_1A_ADOPTION_MANIFEST.json
entry_count          0
adoption_set_state   EMPTY_ENFORCED
problems             []
```

The adoption set is empty and enforced empty: Phase 20 copies nothing from origin/main (D20-09),
and the emptiness is backed by a test that fails the moment an unregistered or blob-mismatched
adoption appears, not by the absence of one.

Capability figures, from the record's `capability_figures` block:

```
onboarding   supported 46   unsupported 34   baseline_registry_version 1.10
             authority NON_AUTHORITATIVE
             registry_status_fields {"status": "DRAFT", "registry_state": "CANDIDATE_FROZEN"}
demo0        control_population 80   demo_eligible_count 0
             support_definition DEMO_0_TEN_CONDITION_ELIGIBILITY
relationship RECORDED_SIDE_BY_SIDE_NEVER_A_CORRECTION
```

The 46/34 figures are origin/main's own, measured against a registry whose own status text reads
`DRAFT` in state `CANDIDATE_FROZEN`. They are recorded beside DEMO-0's 0 of 80, under the
definition that produced each, and never as a correction of it (D20-10). The wording is guarded by
`capability_statement_problems`, which the writer runs on every build.

## D. DEMO-0 byte-unchanged and its scope disclosure (RECON-04)

Baseline: tag `v3.0` at commit `c197a6f3f288d17aa81dc7649fb1790e396f25f1`, plus a literal blob id
per path written into the test, so a moved tag cannot pass silently (D20-16).

The tracked DEMO-0 artifact set is pinned `==` these ten paths, with their pinned blob prefixes:

```
docs/demo/DEMO_0_CURRENT_CAPABILITY_RECONCILIATION.md   661893f15f
docs/demo/DEMO_0_REPORT_NARRATIVE.json                  08b386b491
generated/demo/demo_0_authority_record.json             10ee4327ec
generated/demo/demo_0_component_reuse_matrix.json       bd3cfd9c25
generated/demo/demo_0_control_support_matrix.json       7120311e7f
generated/demo/demo_0_evaluator_code_manifest.json      b6b96865f2
generated/demo/demo_0_execution_path_reconciliation.json cc32613bc6
generated/demo/demo_0_external_target_criteria.json     9be5952caf
generated/demo/demo_0_runtime_gap_matrix.json           cf74b19a67
generated/demo/demo_0_summary.json                      6c4c263200
```

Working-tree state at close:

```
$ git status --porcelain -- generated/demo docs/demo
(no output)
```

Zero lines: no DEMO-0 artifact was modified, added or removed at any point in this phase.

Scope disclosure, from the record's `demo0_scope_limitation` block:

```
describes            THIS_BRANCH_TREE_ONLY
acceptance_reopened  false
component_statuses   [{"spec_item": 3, "spec_phrase": "onboarding/current-policy applicability", "status": "folded-into-sibling"},
                      {"spec_item": 9, "spec_phrase": "AA4 live evaluator", "status": "absent"}]
```

DEMO-0 reconciled this branch's tree only. Its `folded-into-sibling` and `absent` statuses describe
this branch, not origin/main, and origin/main's counterparts for both are named with their blobs.
That is a scope limitation, not an error, and the 2026-09-15 acceptance is not re-opened.

## E. Test runs

Each run below was redirected to a file outside this repository and judged from pytest's own final
summary line, never from a piped exit code. One pytest process ran at a time throughout.

```
$ ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_reconciliation.py tests/test_demo1a_reconciliation_schema.py tests/test_demo1a_reconciliation_markdown.py
105 passed in 220.32s (0:03:40)
```

Task 2's RED, observed uncaught before `20-CLOSE-MEASUREMENTS.md` existed:

```
$ ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_reconciliation.py -k "close_measurements or completion_check or record_is_complete or final_state_count or writer_refuses"
2 failed, 6 passed, 70 deselected in 31.96s
```

The full `tests/test_demo1a_*.py` set, by glob and backgrounded, with the glob expansion captured
before the run so a mistyped filename could not report success through an empty selection. Ten
files expanded, including `test_demo1a_reconciliation_mutation_kills.py`, which appears in neither
task's verify list:

```
$ ls -1 tests/test_demo1a_*.py | wc -l
10
$ ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_*.py
304 passed in 626.69s (0:10:26)
```

That is 298 cases at the close of wave 9 plus the six this plan adds. No failure, no error, and no
"no tests ran".

The DEMO-0 regression set and the portfolio claim gate, backgrounded:

```
$ ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_*.py tests/test_portfolio_enforced_claim_gate.py
1133 passed in 1367.03s (0:22:47)
```

This run is the RECON-04 evidence in section D executed rather than cited, and it is also the
Phase 15 discovery-token guard: this plan adds no `src/hayes_verify/demo1a_*` module, so no new
module name could reclassify a DEMO-0 component, and the set confirms none did.

The line-length regression gate, run at every staging and `&&`-joined to its commit so no commit
could run on a red gate:

```
$ ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_lint_line_length_regression.py
8 passed in 1.83s
```

## F. Worktree

```
start of phase 20-10   git status --porcelain   265 lines / 258 untracked
after Task 1           git status --porcelain   265 lines / 258 untracked
```

The 265/258 figure is the session baseline recorded in `20-09-SUMMARY.md` and re-measured here. It
is unchanged, so no unrelated Wave 2D path was disturbed and nothing of this plan's work is left
uncommitted.

No scratch file remains inside the repository. Every scratch script and every captured test log for
this plan lives in the session scratchpad outside the working tree; a porcelain scan for scratch
artifacts returns zero:

```
$ git status --porcelain | grep -cE 'scratch|\.log$|survey\.py|gen_slice\.py'
0
```

No `git clean`, `git reset`, `git stash`, `git checkout --`, `git restore` or `git switch` was run
at any point, and no `ruff check --fix` and no repository-wide `ruff check src tests`. Linting was
scoped to the two test files this plan edited.

## G. RECON-01..04 check map

Every requirement below maps to checks that exist in the tree and passed in this phase's runs. No
row asserts a control that is not written (CLAUDE.md § Threat models).

| Requirement | Artifact | Named checks that enforce it |
|---|---|---|
| **RECON-01** -- every charter-relevant origin/main artifact classified, citing commit, path and blob, in five states | `docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json` (289 rows, 289 judged, COMPLETE) and its nine judgement slices under `docs/demo1a/judgements/` | `tests/test_demo1a_reconciliation.py::test_the_population_is_the_pinned_net_diff`; `::test_the_committed_record_is_complete_with_every_population_path_judged` with non-vacuity `::test_the_completion_check_fires_on_a_removed_judgement`; `::test_every_final_state_count_is_a_declared_state_and_sums_to_the_population`; `::test_the_writer_refuses_a_complete_record_with_an_unjudged_row`; `::test_every_citation_resolves_to_its_recorded_blob` (IN-01: resolves the **judgement** citations only -- the six other citation sites are resolved by `::test_every_charter_clause_quote_appears_verbatim_in_the_charter`, `tests/test_demo1a_capability_figures.py::test_the_onboarding_figures_are_read_from_the_pinned_origin_blob`, `::test_the_onboarding_registry_is_candidate_state_and_the_figures_are_non_authoritative`, `::test_the_demo0_figures_are_read_from_the_committed_summary`, `tests/test_demo1a_demo0_byte_unchanged.py::test_the_scope_limitation_block_reads_demo0_statuses_from_the_committed_record` and `::test_the_scope_limitation_names_origin_main_counterparts_for_both_components`); `::test_every_judgement_cites_its_own_origin_blob`; `::test_every_named_group_rationale_is_individual`; `::test_no_collision_rationale_describes_this_branch_file`; `::test_every_backticked_identifier_in_a_divergent_row_rationale_appears_in_its_origin_blob`; `::test_no_judgement_text_claims_a_developer_ruling`; `::test_the_committed_record_equals_a_fresh_build`; `tests/test_demo1a_reconciliation_schema.py::test_a_complete_record_with_unjudged_paths_is_rejected` and the other structural negative controls; `tests/test_demo1a_reconciliation_markdown.py::test_the_committed_markdown_equals_a_fresh_render`. **Added by plan 20-11:** `tests/test_demo1a_reconciliation.py::test_the_ruling_claim_sweep_fires_on_a_claim_in_a_narrative_statement`, `::test_every_narrative_statement_carries_the_agent_authorship_disclaimer`, `::test_the_writer_refuses_a_record_carrying_a_ruling_claim_in_a_narrative_statement` and `::test_the_sweep_locations_are_the_five_declared_places_text_is_authored`, widening the ruling-claim sweep past judgement rows to all five places this record carries agent-authored prose (T-20-19). **Added by plan 20-14:** `::test_every_row_rationale_is_individual` with non-vacuity `::test_the_all_rows_rationale_check_fires_on_a_duplicate`, an individuality/minimum-length check reaching all 289 rows rather than only `NAMED_GROUPS` (T-20-95, T-20-87). **Added by plan 20-15:** `::test_an_unreadable_origin_blob_is_refused_rather_than_read_as_no_authority`, `::test_an_origin_blob_that_is_not_a_json_object_is_refused` and `::test_a_prefix_suffix_group_rule_without_a_suffix_is_refused` (U-02, U-03) |
| **RECON-02** -- a named check proves the read was read-only | the record's `read_only_proof` block and `src/hayes_verify/demo1a_git_reader.py` | `tests/test_demo1a_readonly_proof.py::test_the_merge_base_with_origin_main_is_still_the_pinned_commit`; `::test_no_origin_main_only_commit_is_reachable_from_head`; `::test_the_strong_layer_holds_on_a_throwaway_baseline_and_goes_red_on_an_origin_merge`; `::test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch`; `::test_the_ref_layer_goes_red_when_the_ref_moves`; `::test_no_head_reflog_entry_names_origin_main_or_an_origin_only_commit`; `::test_the_moderate_layer_goes_red_on_a_checkout_of_an_origin_only_commit`; plus `tests/test_demo1a_git_reader.py`'s four-verb allowlist and import-closure tests. **Added by plan 20-13:** `tests/test_demo1a_reconciliation.py::test_the_record_builder_refuses_a_root_git_does_not_call_its_own_toplevel` and `::test_the_writer_refuses_a_root_git_does_not_call_its_own_toplevel`, wiring `repository_root_confirmed` into `build_record`/`write_record`, plus `tests/test_demo1a_git_reader.py::test_every_declared_capability_control_names_a_gate_that_exists` (CR-01, U-01) |
| **RECON-03** -- adoption carries provenance and its own test; 46/34 recorded non-authoritatively | `docs/demo1a/DEMO_1A_ADOPTION_MANIFEST.json` (0 entries) and the record's `capability_figures` block | `tests/test_demo1a_adoption_manifest.py::test_the_adoption_set_is_empty_and_stays_empty`; `::test_a_planted_adoption_with_a_wrong_blob_is_refused`; `::test_an_unregistered_adoption_header_is_refused`; `::test_a_code_adoption_without_a_header_is_refused`; `::test_the_git_blob_id_function_agrees_with_git_hash_object` (D20-18); `tests/test_demo1a_capability_figures.py`'s statement and premise checks over `capability_statement_problems` and `capability_premise_problems`. **Added by plan 20-12:** `::test_an_unregistered_byte_copy_outside_the_demo1a_namespace_is_refused`, `::test_an_unregistered_adoption_header_outside_the_demo1a_namespace_is_refused` and `::test_the_byte_copy_scan_never_reaches_a_population_path`, widening the byte-copy/header scan past the `demo1a_` namespace while exempting every population path from ever being hashed (T-20-38) |
| **RECON-04** -- DEMO-0's scope limitation disclosed; every DEMO-0 artifact byte-unchanged | the record's `demo0_scope_limitation` block and the ten paths in section D | `tests/test_demo1a_demo0_byte_unchanged.py::test_the_tracked_demo0_artifact_set_is_exactly_the_ten_pinned_paths`; `::test_every_demo0_artifact_is_byte_unchanged_against_v3_0_and_its_literal_blob`; `::test_the_v3_0_tag_still_names_the_pinned_commit`; `::test_a_one_byte_change_to_a_demo0_artifact_is_detected`; `::test_a_line_ending_only_change_is_detected_by_the_carriage_return_pin`; `::test_the_scope_limitation_describes_this_branch_only_and_reopens_nothing`; `::test_the_disclosure_guard_fires_on_an_injected_reopening` |

Interpreter binding is swept across every phase-20 document and test by
`tests/test_demo1a_phase_governance.py::test_no_phase_twenty_document_or_test_invokes_a_bare_python`,
which covers this file.

## H. Disclosures

Carried from each plan's own SUMMARY, not re-derived.

**Recurring across the phase.**

1. **`gsd_run check tdd-red-evidence` was not run for any plan in this phase, so it has no recorded
   verdict for any of them.** The gate parses its `output` field as `node --test` TAP, which pytest
   never emits, so a valid pytest RED classifies as `INVALID_RED`. Plans 20-01 through 20-10 each
   hit this and each recorded it the same way. **No TAP was ever synthesized**: hand-writing a
   `not ok` line would fabricate precisely the artifact the gate exists to verify. The real RED
   evidence is quoted verbatim in each plan's SUMMARY instead. This is a tooling mismatch, not a
   RED defect and not a passed gate.
2. **`20-RED-OBSERVATIONS.md` was deliberately not touched by plans 20-06 through 20-10.** Plans
   20-02 through 20-05 appended their RED observations to it; from wave 6 onward it was outside
   each plan's `files_modified` and the RED evidence was recorded in the SUMMARY instead. A
   deliberate decision, not an oversight.
3. **Most tasks were split into a RED and a GREEN commit**, so a task's commits union to its
   planned file set rather than each task being a single commit. Every plan from 20-02 onward met
   the same tension between TDD discipline and a single-commit acceptance criterion the same way.
4. **No tracking helper was called and no phase-tracking file was touched in any plan.**
   `.planning/STATE.md`, `.planning/ROADMAP.md` and `.planning/REQUIREMENTS.md` are unchanged
   across the whole phase. No `state.*`, `roadmap.*`, `requirements.*` or `phase.complete` helper
   was invoked and no REQUIREMENTS.md checkbox was ticked. Phase tracking is the orchestrator's, by
   hand, at phase close. A plan's `requirements-completed` frontmatter is its own declaration
   copied verbatim per the SUMMARY template; it is not a tick.

**Per-plan, as each SUMMARY records them.**

- **20-01** -- seven lint findings fixed inline before commit (Rule 3); the dispatch's STATE.md and
  ROADMAP.md success criteria deliberately not performed.
- **20-02** -- the twelve schema negative controls were GREEN from their first run, deliberately
  and disclosed as such; `write_record` needed a repository root to resolve citations (Rule 3).
- **20-03** -- the plan's literal test name exceeded this repository's line-length contract
  (Rule 3); Task 1's RED is an absent-module RED and is labelled the weakest evidence in the phase;
  Task 3's scan surface is larger than the plan's pre-registration and was measured, not assumed.
- **20-04** -- a wide character in a new test file broke a repository-wide pin (Rule 3);
  `AdoptionManifestRefusedError` added beyond the plan's export list (Rule 2); `git_blob_id`'s
  plan-checker blocker adjudicated a false positive by developer ruling (D20-18).
- **20-05** -- a Task 3 GREEN was committed without first reading its line-length gate, recorded by
  that plan as a process failure of its own; the DEMO-0 regression was not re-run after the final
  lint fix; a scope block disarmed mutant M20-12 and was caught by the orchestrator after the plan
  first reported complete (Rule 1).
- **20-06** -- the first `reference-only` row disarmed two controls that selected a judged row
  positionally (Rule 1); a file outside the plan's `files_modified` was edited.
- **20-07, 20-08, 20-09** -- RED commits contained a deliberately inert helper or detector, each
  disclosed, each gone from the tree by its GREEN commit; 20-08's commit ledger was written
  mid-plan rather than before its first commit.
- **20-10** (this plan) -- the three disclosures in `20-10-SUMMARY.md`: the schema test's stale
  precondition fixed as a selector (Rule 3, one file outside `files_modified`); four of the six
  Task 2 tests were green at RED because Task 1 is their GREEN; `charter_relation` chosen per
  subdirectory and recorded as a human-judgment item rather than settled.

**Standing staleness note.** Three checks in this phase measure the live working tree: the
presence-class counts, the population, and the fresh-build and fresh-render equalities. Forty-eight
population paths have untracked Wave 2D twins on disk, and an unrelated edit to any of them moves
`UNTRACKED_SAME` to `UNTRACKED_DIFF` and turns those checks red. **That red is correct.** It says
this dated record no longer describes the tree it was measured against. The response is a dated
supersession record -- a fresh measurement, written down, with its date and its cause -- and never
a silent re-pin of the literals. The same rule governs D20-13's ref pin if `origin/main` ever
legitimately moves under a later authorization.

**What this phase did not do.** No live run, no live evidence acquisition, no result persistence,
no GitHub App use, no workflow dispatch, no push, no merge and no binding activation. `origin/main`
was addressed only by the SHA `ee9aa255451591e1e64c611b2ffbcb6e60e43ede` and never by ref name in
any read. Every origin blob was read through `cat-file`; no working-tree file at a population path
was opened for classification.
