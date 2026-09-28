# DEMO-1B W1 diagnosis

**Measured:** 2026-09-27

This is the fixture-only diagnosis (DIAG-01, DIAG-02) of the applicability refusal chain a run
against `https://github.com/oscarmackjr-twg/RiskMVP` at
`42aa362c76980a934fbaa470e603b48c7ef4b0b7` would take, measured offline at EMS pin
`62a8955dc28d9458cd1167fad314926e057c31fc` with `target_classification=None` because the ruled
target contract cannot carry classification (D22-07, D23-20); the entry point is not run (D28-01).

## Chain-position numbering

"Position N" is the Nth of the nine sequential checks of `_entry_refusal` in
`src/hayes_verify/demo1a_applicability_resolution.py`, counted only after the source admission in
`resolve_control_applicability`, `_document_refusal`, and the entry-presence check in
`applicability_refusal` have all already passed — `_entry_refusal` is only ever reached for an
entry already in hand.

| Position | Predicate | Code on failure |
|---|---|---|
| 1 | `_control_entry_well_formed` | `EMS_CONTROL_ENTRY_MALFORMED` |
| 2 | `_control_id_shared` | `EMS_CONTROL_ENTRY_AMBIGUOUS` |
| 3 | `_control_default_applicability_recognised` | `EMS_CONTROL_DEFAULT_APPLICABILITY_UNRECOGNISED` |
| 4 | `_not_applicable_rule_present` | `EMS_NOT_APPLICABLE_RULE_ABSENT` |
| 5 | `_recognised_rule_when` returns `None` | `EMS_NOT_APPLICABLE_RULE_SHAPE_UNRECOGNISED` |
| 6 | `_rule_fields_declared` | `EMS_NOT_APPLICABLE_RULE_SHAPE_UNRECOGNISED` (same code, second sub-check) |
| 7 | `_not_applicable_authority_present` | `EMS_NOT_APPLICABLE_AUTHORITY_ABSENT` |
| 8 | `_not_applicable_authority_recognised` | `EMS_NOT_APPLICABLE_AUTHORITY_UNRECOGNISED` |
| 9 | per-field loop (`target_classification` is consulted here, first time) | `TARGET_CLASSIFICATION_UNKNOWN` |
| (else) | — | returns `None` (resolved; caller distinguishes `RESOLVED_NOT_APPLICABLE`/`RESOLVED_APPLICABLE`) |

Every position claim in this record cites
`tests/test_demo1a_w1_diagnosis.py::test_reach_position_numbering_indexes_the_entry_refusal_walk`,
which asserts the AST return order of `_entry_refusal`, `applicability_refusal` and
`_document_refusal` (the Code column). The Predicate column is asserted separately:
`tests/test_demo1a_w1_diagnosis.py::test_reach_position_table_predicates_match_the_entry_refusal_guards`
reads each numbered row of this table and checks its predicate and code against the guarding `if`
test of the same position in `_entry_refusal`.

## The refusal chain, per control

For every one of the 21 approved-profile controls, the chain a live run would take is:
`demo1a_applicability_resolution.py:resolve_control_applicability` (source admitted at the pin) ->
`:_document_refusal` (`None` — the document half of the precedence walk raises no refusal) ->
`:applicability_refusal` (entry present) -> `:_entry_refusal` positions 1-3 pass -> position 4
refuses `EMS_NOT_APPLICABLE_RULE_ABSENT` (applicability `APPLICABILITY_UNRESOLVED`) ->
`demo1a_profile_approval_gate.py:outcome_when_authority_absent` -> `UNSUPPORTED`.

| Control ID | Refusing check | Code | Position | Fallback outcome |
|---|---|---|---|---|
| EMS-CTRL-009 | `_entry_refusal` | `EMS_NOT_APPLICABLE_RULE_ABSENT` | 4 | UNSUPPORTED |
| EMS-CTRL-010 | `_entry_refusal` | `EMS_NOT_APPLICABLE_RULE_ABSENT` | 4 | UNSUPPORTED |
| EMS-CTRL-011 | `_entry_refusal` | `EMS_NOT_APPLICABLE_RULE_ABSENT` | 4 | UNSUPPORTED |
| EMS-CTRL-012 | `_entry_refusal` | `EMS_NOT_APPLICABLE_RULE_ABSENT` | 4 | UNSUPPORTED |
| EMS-CTRL-013 | `_entry_refusal` | `EMS_NOT_APPLICABLE_RULE_ABSENT` | 4 | UNSUPPORTED |
| EMS-CTRL-014 | `_entry_refusal` | `EMS_NOT_APPLICABLE_RULE_ABSENT` | 4 | UNSUPPORTED |
| EMS-CTRL-015 | `_entry_refusal` | `EMS_NOT_APPLICABLE_RULE_ABSENT` | 4 | UNSUPPORTED |
| EMS-CTRL-017 | `_entry_refusal` | `EMS_NOT_APPLICABLE_RULE_ABSENT` | 4 | UNSUPPORTED |
| EMS-CTRL-018 | `_entry_refusal` | `EMS_NOT_APPLICABLE_RULE_ABSENT` | 4 | UNSUPPORTED |
| EMS-CTRL-019 | `_entry_refusal` | `EMS_NOT_APPLICABLE_RULE_ABSENT` | 4 | UNSUPPORTED |
| EMS-CTRL-020 | `_entry_refusal` | `EMS_NOT_APPLICABLE_RULE_ABSENT` | 4 | UNSUPPORTED |
| EMS-CTRL-021 | `_entry_refusal` | `EMS_NOT_APPLICABLE_RULE_ABSENT` | 4 | UNSUPPORTED |
| EMS-CTRL-022 | `_entry_refusal` | `EMS_NOT_APPLICABLE_RULE_ABSENT` | 4 | UNSUPPORTED |
| EMS-CTRL-030 | `_entry_refusal` | `EMS_NOT_APPLICABLE_RULE_ABSENT` | 4 | UNSUPPORTED |
| EMS-CTRL-033 | `_entry_refusal` | `EMS_NOT_APPLICABLE_RULE_ABSENT` | 4 | UNSUPPORTED |
| EMS-CTRL-039 | `_entry_refusal` | `EMS_NOT_APPLICABLE_RULE_ABSENT` | 4 | UNSUPPORTED |
| EMS-CTRL-042 | `_entry_refusal` | `EMS_NOT_APPLICABLE_RULE_ABSENT` | 4 | UNSUPPORTED |
| EMS-CTRL-052 | `_entry_refusal` | `EMS_NOT_APPLICABLE_RULE_ABSENT` | 4 | UNSUPPORTED |
| EMS-CTRL-062 | `_entry_refusal` | `EMS_NOT_APPLICABLE_RULE_ABSENT` | 4 | UNSUPPORTED |
| EMS-CTRL-075 | `_entry_refusal` | `EMS_NOT_APPLICABLE_RULE_ABSENT` | 4 | UNSUPPORTED |
| EMS-CTRL-079 | `_entry_refusal` | `EMS_NOT_APPLICABLE_RULE_ABSENT` | 4 | UNSUPPORTED |

Cited:
`tests/test_demo1a_w1_diagnosis.py::test_reach_every_profiled_control_refuses_rule_absent_and_falls_back_to_unsupported`,
`tests/test_demo1a_w1_diagnosis.py::test_reach_every_step_of_the_chain_for_each_control` and
`tests/test_demo1a_w1_diagnosis.py::test_reach_the_diagnosed_control_set_is_the_approved_profile`.

No divergence from 28-RESEARCH.md's own position-4 measurement was found: every one of the 21
controls refuses with the identical code `EMS_NOT_APPLICABLE_RULE_ABSENT` at position 4, exactly as
28-RESEARCH.md § Measured 21-Control Table and 28-01-SUMMARY.md both record.

## Counterfactual legs

**Leg 1:** with all eight classification facts (`production`, `internet_exposed`,
`contains_customer_data`, `ai_enabled`, `owner`, `tier`, `service_criticality`,
`data_classification`) supplied as known, every one of the 21 controls still refuses at position 4
(`EMS_NOT_APPLICABLE_RULE_ABSENT`) — Path C alone moves nothing. Cited:
`tests/test_demo1a_w1_diagnosis.py::test_legs_one_all_eight_facts_known_still_refuses_at_position_four`.

**Leg 2:** an in-memory rule of shape `HAYES_HYPOTHETICAL_CLASSIFICATION_MATCH_V1`, injected only
into a `copy.deepcopy` of the admitted document's EMS-CTRL-009 entry, moves that control past
position 4 once a matching classification fact is supplied. This rule is a Hayes hypothetical, never EMS data. It is never written back to the admitted document, and no entry at the confirmed
pin carries a non-null `not_applicable_rule`. Cited:
`tests/test_demo1a_w1_diagnosis.py::test_legs_two_an_in_memory_hayes_hypothetical_rule_moves_past_position_four`,
`tests/test_demo1a_w1_diagnosis.py::test_legs_two_rule_is_a_hayes_hypothetical_absent_from_the_pin`
and `tests/test_demo1a_w1_diagnosis.py::test_legs_leave_the_admitted_document_unmutated`. That the
Leg 2 and Path B tests themselves mutate only deep copies is asserted from their source by
`tests/test_demo1a_w1_diagnosis.py::test_legs_every_mutation_runs_on_a_deep_copy`; the unmutated
test alone re-runs the mutations on its own copies and cannot see the other tests.

## Candidate paths

| Path | What it requires | Classification | Measured status | Register row |
|---|---|---|---|---|
| A | EMS publishes a real `not_applicable_rule` + `not_applicable_authority` for one or more of the 21 profiled controls, in the recognised shape | EMS governance | Leg 2 proves reachability once published; today it exists only as a Hayes-declared hypothetical (D22-08), never real EMS data | `EMSREQ-APPLIC-RULES` |
| B | EMS republishes `default_applicability_result` as something other than the schema-pinned const | EMS governance | Refused at position 3, `EMS_CONTROL_DEFAULT_APPLICABILITY_UNRECOGNISED`, under EMS's own `not_applicable_semantics.requires_explicit_controlled_rule`; non-viable and not requested of EMS. Cited: `tests/test_demo1a_w1_diagnosis.py::test_path_b_a_republished_default_refuses_at_position_three` | none — not requested of EMS |
| C | Hayes amends `demo1a_target_contract.schema.json` to carry the eight classification fields | Hayes code | Classified here, never built here; Leg 1 proves supplying all eight facts moves nothing while position 4 still refuses | none |
| D | Do nothing; run as built | Already selected (D22-07) | 21/21 UNSUPPORTED, measured above | n/a |

This corrects the Path B row of `.planning/research/v4.1/ARCHITECTURE.md` Part 1, which presents B
as a viable deeper version of A; that file is not edited.

## EMS authority request register

Phase 28 files no new or changed request. Every one of the 21 profiled controls already has an
`EMSREQ-APPLIC-RULES` row in `docs/demo1a/DEMO_1A_EMS_AUTHORITY_REQUESTS.md` (176 total register
rows, 80 under `EMSREQ-APPLIC-RULES`, the 21 profiled controls a proper subset), and Path B is not
requested. Cited:
`tests/test_demo1a_profile_records.py::test_every_profiled_control_has_an_applic_rules_request_row`
and `tests/test_demo1a_profile_records.py::test_the_ems_request_register_equals_its_regeneration`
(coverage and regeneration), and
`tests/test_demo1a_phase28_governance.py::test_no_phase_twenty_eight_commit_touches_the_ems_request_register`
(no Phase 28 commit touches the register at all, even transiently). A Phase 28 commit here is any
commit after the phase base whose SHA is not in a pinned exclusion list, which is empty; no
subject, including one scoped to a later phase such as `docs(29)` or `fix(280)`, admits or
excludes a commit
(`tests/test_demo1a_phase28_governance.py::test_phase_twenty_eight_membership_by_sha_reads_no_subject`,
`tests/test_demo1a_phase28_governance.py::test_a_later_scoped_register_edit_inside_the_window_is_reported`,
`tests/test_demo1a_phase28_governance.py::test_a_phase_twenty_eight_register_edit_under_any_subject_is_reported`).

## Run-level reading

The Phase 26 golden fixture package, bound to the same EMS pin, approved-profile digest and
21 controls as the prediction, reports `per_state_counts` UNSUPPORTED 21, every other state
(AUTHORITY_GAP, FAIL, HUMAN_REVIEW_REQUIRED, NOT_APPLICABLE, PASS) 0, and
`run_status: NO_CONTROL_RESOLVED`; a sealed fixture run over the same approved profile returns
`exit_code: 0` (`EXIT_OK`). No single cited test asserts all three on one run: the golden
package carries no exit code, and the exit code is asserted on a separate fixture run. The
`run_status` follows because `demo1a_control_evaluators.RESOLVED_OUTCOME_TOKENS` is
`("PASS", "FAIL", "NOT_APPLICABLE")` and excludes `UNSUPPORTED`, so a run where every control
resolves cleanly to `UNSUPPORTED` reports the same `run_status` token as a run with no results at
all. A green pipeline is not acceptance. Cited:
`tests/test_demo1a_phase28_governance.py::test_prediction_agrees_with_the_phase26_golden_package`,
`tests/test_demo1a_phase28_governance.py::test_the_phase26_golden_package_binds_the_predictions_pin_and_profile`,
`tests/test_demo1a_phase28_governance.py::test_an_all_unsupported_run_reports_the_same_status_as_a_run_with_no_results`
and
`tests/test_demo1a_run_entrypoint.py::test_a_fixture_run_seals_a_schema_valid_package`.

## No-write checks against the EMS repository: what is enforced

This section is a bounded claim, not a statement that nothing can write to the EMS repository. It
says what two layers enforce, a static sweep of the scanned Phase 28 code and a runtime refusal in
the sanctioned throwaway-git helpers, and names the test behind each part. The checks guard
against **accidental** writes by Phase 28 tests: a mistaken path, a routed `tmp_path`, or a git
option or argument that sends a command somewhere else. They are not a guarantee against
deliberately adversarial test code written to get around them. That is an accepted residual, and
its disposition is recorded with the Phase 28 code review, not decided in this record. A write
shape that neither layer names is not caught.

**Static sweep.** The sweep covers each declared Phase 28 test file, and each declared function in
an older file together with every same-module helper it names. It reports:
- a call, import or bound reference that one of the sweeps' pinned write shapes names. A
  bound-method alias such as `w = p.write_text`, or `map(Path.write_text, ...)`, is a reference
  and is reported
  (`tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_plain_python_write_route`);
- a `hayes_verify` or test-helper name outside a pinned allowlist;
- a sanctioned throwaway-git helper handed anything but the test's own `tmp_path`, or handed a
  repository argument derived from this repository's root or the EMS root. The rule reads the
  `repo` argument only; git arguments are left to the runtime refusal below;
- an import outside a pinned allowlist, a module used other than through pinned attributes, and
  the named escape routes: a `subprocess`-, frame- or dunder-named attribute, a `globals`, `vars`
  or `importorskip` call, and `getoutput`
  (`tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_escape_route`,
  `tests/test_demo1a_phase28_governance.py::test_no_write_the_scanned_files_import_only_allowlisted_modules`).
  The one admitted read of a test module's `subprocess` is as the target of the pinned
  `monkeypatch.setattr` probe;
- any `monkeypatch` call other than that one pinned probe, in object or dotted-string form, with
  the report naming each protected refusal name its target carries; a builtin `setattr` or
  `delattr`; and a second `pytest.MonkeyPatch`
  (`tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_patch_of_the_runtime_refusal`,
  `tests/test_demo1a_phase28_governance.py::test_no_write_a_patch_naming_a_protected_refusal_name_is_reported_by_name`);
- a test or fixture parameter other than `tmp_path`, `monkeypatch` or a pinned parametrize name,
  any use of a built-in fixture object such as `pytestconfig`, `request`, `cache` or `tmpdir`, and
  a `cache`, `config`, `pluginmanager`, `getfixturevalue` or `rm_rf` attribute
  (`tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_fixture_object_route`,
  `tests/test_demo1a_phase28_governance.py::test_no_write_the_scanned_surface_requests_only_the_pinned_fixtures`);
- a `tmp_path` routed through a function. The `tmp_path` rule sees only what a call spells, so the
  scanned files may take `tmp_path` only in a top-level def, may name such a def only as the callee
  of a direct call, and may not override the fixture
  (`tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_tmp_path_routing_shape`).

The sweep is static. It does not trace into `hayes_verify` itself, whose reachable surface is the
pinned allowlist. It proves what the scanned files spell and hand on, not every path a run could
take.

**Runtime refusal.** It does not depend on `tmp_path`. Every git call the sanctioned helpers make
goes through `_throwaway_git`. Before any git process starts or any `mkdir` runs:
- `_throwaway_git` and `_init_throwaway` refuse a target directory that is, lies inside or
  contains the EMS root, or lies inside this repository outside its pytest basetemp. For a
  command other than `init`, the target must carry a `.git` directory, not a `.git` file
  (`tests/test_demo1a_phase28_governance.py::test_no_write_the_helpers_refuse_a_protected_root_under_a_foreign_tmp_path`,
  `tests/test_demo1a_phase28_governance.py::test_no_write_each_edited_write_helper_refuses_before_any_write`,
  `tests/test_demo1a_phase28_governance.py::test_no_write_the_throwaway_helper_refuses_a_git_file_target`).
- `_throwaway_git` also refuses a git option that moves where git runs or writes (`-C`,
  `--git-dir`, `--work-tree`, `--exec-path`, `--config-env`, `--separate-git-dir`, `--template`,
  `--output`, `-o`). It refuses `-c` of `core.worktree`, `core.hooksPath`, `include.*` or
  `includeIf.*`, and an `init` or `clone` directory argument. It refuses an absolute,
  drive-qualified or `..` argument that resolves inside or around a protected root, and a
  `GIT_DIR`, `GIT_WORK_TREE`, `GIT_INDEX_FILE`, `GIT_OBJECT_DIRECTORY` or `GIT_COMMON_DIR` in the
  child's environment
  (`tests/test_demo1a_phase28_governance.py::test_no_write_the_throwaway_helper_refuses_each_redirecting_git_argument`,
  `tests/test_demo1a_phase28_governance.py::test_no_write_the_git_argument_refusal_refuses_each_redirecting_variable`).
- Both refusals recompute the protected roots from their own file's location at call time, and
  refuse if a module constant no longer matches
  (`tests/test_demo1a_phase28_governance.py::test_no_write_the_runtime_refusals_recompute_their_roots_at_call_time`).

The refusal inspects only what these helpers are handed, and covers only these helpers. A write
reached another way is covered by the static sweep alone.

**History.** The declared surface is checked against history. Every `.py` change a Phase 28
commit (by commit range, excluding only a pinned SHA, as above) made must be one of:
- a change in a fully scanned file;
- a declared function, scanned with its same-module closure (module-level assignments included);
- one of the two edited write helpers, held to its pinned write shapes behind its pinned refusal;
- a module-level statement that the sweeps and import allowlists find clean
  (`tests/test_demo1a_phase28_governance.py::test_no_write_every_phase_twenty_eight_python_change_is_scanned`,
  `tests/test_demo1a_phase28_governance.py::test_no_write_a_changed_module_level_import_or_rebinding_is_reported`).

Cited:
`tests/test_demo1a_phase28_governance.py::test_no_write_no_phase_twenty_eight_file_makes_a_write_capable_call`,
`tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_forbidden_shape`,
`tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_indirect_shape`,
`tests/test_demo1a_phase28_governance.py::test_no_write_every_write_capable_helper_refuses_this_repository_and_the_ems_root`,
`tests/test_demo1a_phase28_governance.py::test_no_write_the_write_capable_helpers_route_every_git_call_through_throwaway_git`
and
`tests/test_demo1a_phase28_governance.py::test_no_write_every_allowlisted_pure_test_helper_is_write_free`.

## Pre-registered prediction and commit order

`docs/demo1b/DEMO_1B_W1_PREDICTION.json`, sha256
`33228caa4162a74da05ef4d58274402c8af30963fcfbe0dad7cf771bfa293704`, was committed alone at
`bb3c009e3a385d1e6a369ffb99964934f5a84704` (28-02-SUMMARY.md), before any transport/live code
exists. `TRANSPORT_LIVE_PATH_PATTERNS` (`tests/test_demo1a_phase28_governance.py`) pins the eleven
regular expressions a transport/live module or artifact path must match. Phases 29-30 must name
their transport/live modules, recorded responses and widened schemas to match it, or widen it in a
reviewed change. Cited:
`tests/test_demo1a_phase28_governance.py::test_prediction_digest_is_the_pre_registered_value`,
`tests/test_demo1a_phase28_governance.py::test_prediction_commit_adds_exactly_the_two_prediction_files`
and
`tests/test_demo1a_phase28_governance.py::test_commit_order_no_transport_path_commit_precedes_the_prediction`.

## Local EMS HEAD note (D28-03)

**Measured:** 2026-09-27

```
{'ems_head': '62a8955dc28d9458cd1167fad314926e057c31fc', 'confirmed_pin': '62a8955dc28d9458cd1167fad314926e057c31fc', 'head_differs_from_pin': False, 'non_null_rule_control_ids': []}
```

Local `../ems` HEAD equals the confirmed pin, and no profiled control carries a non-null
`not_applicable_rule` at that HEAD. This is an observation, not a test assertion: HEAD moves, and
every test asserts only at the pin.

## Not answered here

Whether declaring a per-control pass criterion is within Hayes's own authority is put to the
developer at this phase's checkpoint (DIAG-04); what counts as "started" for the single-use
authorization is a question Phase 31 asks. This record answers neither.
