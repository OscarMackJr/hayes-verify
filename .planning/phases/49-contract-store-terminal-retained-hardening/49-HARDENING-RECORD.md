# Phase 49 -- hardening record

Written by an agent (plan 49-06 Task 2) on 2026-11-05 from the phase's rulings
(`49-CONTEXT.md`, `49-RULINGS-PLAN.md`, `49-RULINGS-EXECUTE.md`) and the five plan SUMMARYs
(`49-01-SUMMARY.md` .. `49-05-SUMMARY.md`). This record rules on nothing. It closes no debt id by
record: each item below is closed, or carried, by the code change and the named test or ruling it
cites. It feeds the Phase 51 packet. Every `path:line` was re-read by content at `ec0c2c37d9`
(the gate's HEAD) and again at `e43bd86d93` (G, the HEAD this record was written at, which adds
R49-06 only; `git diff --quiet ec0c2c37d9 e43bd86d93 -- src schemas tests` prints `EXIT=0`), with
`$SP/49-06/p49-06-locate.py`; both outputs are identical and named in `49-06-SUMMARY.md`.
`$SP` is the session scratchpad. `$PH` is
`.planning/phases/49-contract-store-terminal-retained-hardening`. Q0, the phase-start commit (the
commit that added `49-PREREGISTRATION.md`), is `220e4a7c47`.

Every developer ruling cited below is quoted only by its selected option, from its source file.
Each paragraph headed "agent reading, not a ruling" is the agent's reading and nothing more.

## Rulings quoted (verbatim)

Each line holds the selected option, copied from the source bytes, with its source `path:line`.

- R49-01, `$PH/49-RULINGS-PLAN.md:22`: "Authorize all seven as listed (Recommended)"
- R49-02, `$PH/49-RULINGS-PLAN.md:36`: "By name, 0 hits (Recommended)"
- R49-03, `$PH/49-RULINGS-PLAN.md:50`: "Pass if only those 2 fail (Recommended)"
- D49-01, `$PH/49-CONTEXT.md:32`: "Reject .git, keep case (Recommended)"
- D49-03, `$PH/49-CONTEXT.md:56`: "STORE_RECORD_EXISTS (Recommended)"
- D49-06, `$PH/49-CONTEXT.md:77`: "New finding code (Recommended)"
- D49-12, `$PH/49-CONTEXT.md:150`: "Run-service + v6 + demo0 (Recommended)"
- R49-06, `$PH/49-RULINGS-EXECUTE.md:79`: "Accept as known (Recommended)"

## Execution rulings carried

All three are in `$PH/49-RULINGS-EXECUTE.md` and are cited here, not restated.

- R49-04 (answers `$PH/49-05-STOP-1.md`): GC43-IN-05 is closed by R44-14 change 1 and no new
  sentence is written; see the GC43-IN-05 entry below.
- R49-05 (answers `$PH/49-05-STOP-2.md`): the retained-segment rule is respelled with `re.sub`,
  fix commit `1f44d4219a`; `a1dd8bc25d` carried one red closure test until then.
- R49-06 (answers `$PH/49-06-STOP-1.md`): the D49-12 gate is judged with the two
  `tests/test_demo0_terminal_determinism.py` timeout nodes admitted beside the R49-03 pair; see
  the D49-12 gate section below.

## Run ids before and after (ROADMAP criterion 1)

Before, from `$PH/49-PREREGISTRATION.md` section A and 49-01's `$SP/49-01/p49-01-before.txt` (P0
`e5c4bc5691`):

- `VALID_REQUEST`: `SVC-fce1b7ea877b8a0f9f90912472bd3577917fc22fd0aea9122f1e105307443a09`
- with `RSA-PHASE44-TEST-02`:
  `SVC-c4605e79ae3e44c7541e31f9aa053af6d7d39da5d08fc8cf758c122c6bf29fdb`

After, from 49-01's Task 3 re-run `$SP/49-01/p49-01-after-final.txt` (at `bc59b038ee`): both
measured ids equal the before ids byte for byte (`OK`, measured equals expected, on both lines).
The ids did not move. They stay pinned by
`tests/test_run_service_identity.py:207` `test_fixture_run_ids_do_not_move_under_the_target_rule`,
which passed in the D49-12 gate below.

## Carried items

One entry per item: requirement, ruling, fixed or recorded, the HEAD `path:line` of the change,
and the named test or record.

Layout (agent reading, not a ruling): the plan asks for one table row per item; a row holding
full paths cannot stay within S15's 100 columns, so the entries are a list, one per item.

- WR41-02 (HCON-01, D49-01, fixed): `src/hayes_verify/run_service_request.py:57`, and the schema
  patterns at `schemas/run_service_request.schema.json:71`,
  `schemas/run_service_authorization.schema.json:37` and
  `schemas/run_service_manifest.schema.json:151`.
  Tests `tests/test_run_service_request.py:850`
  `test_a_dot_git_target_is_refused_by_every_target_surface` and `:863`
  `test_the_dot_git_rule_is_load_bearing`.
- IN41-01 (HCON-02, D49-02, recorded): comment at `src/hayes_verify/run_service_request.py:201`.
  No behaviour change; the record is the comment.
- IN41-02 (HCON-02, D49-02, recorded): docstring at `src/hayes_verify/run_service_request.py:13`.
- IN41-03 (HCON-02, D49-02, fixed): `src/hayes_verify/run_service_lifecycle.py:66` (guard 68-72).
  Tests `tests/test_run_service_lifecycle.py:245` `test_is_legal_is_false_for_non_str_states`
  and `:253` `test_the_is_legal_type_guard_is_load_bearing`.
- IN41-04 (HCON-02, D49-02, recorded): docstring at `src/hayes_verify/run_service_lifecycle.py:80`.
- IN41-05 (HTST-03, Phase 50's item, not Phase 49's): `.planning/REQUIREMENTS.md:84` (HTST-03).
- IN41-06 (HCON-02, D49-02, recorded): comment at `tests/test_run_service_request.py:387`.
- IN41-07 (HCON-02, D49-02, recorded): `src/hayes_verify/run_service_request.py:286`, and the same
  sentence at `:310` (`request_digest`) and `:319` (`run_id_for`).
- T-43-64 (HSTO-01, D49-03, fixed): `src/hayes_verify/run_service_store.py:670` (helper `:647`).
  Tests `tests/test_run_service_store_sealed.py:297`
  `test_a_package_cannot_be_published_into_a_run_with_a_terminal_record` and `:340`
  `test_the_package_into_terminal_refusal_is_load_bearing`.
- R2-IN42-02 (HSTO-02, D49-04, fixed): `src/hayes_verify/run_service_store.py:458`.
  Tests `tests/test_run_service_store_records.py:894`
  `test_a_non_file_at_manifest_json_is_not_intact` and `:923`
  `test_the_non_file_manifest_check_is_load_bearing`.
- W2 (HSTO-02, D49-05, recorded): docstring at `src/hayes_verify/run_service_store.py:639`.
  Test `tests/test_run_service_store_journal.py:488`
  `test_read_journal_round_trips_a_journaled_refusal`.
- T-43-63 / GC43-IN-06 (HTRM-01, D49-06, fixed): `src/hayes_verify/run_service_terminal.py:591`
  (`_package_content_ok`; the 14th code at `:213`). Tests `tests/test_run_service_terminal.py:821`
  `test_a_swapped_sealed_package_is_a_content_mismatch` and `:856`
  `test_the_package_content_check_is_load_bearing`.
- CR43-10 (HTRM-02, D49-07, fixed): `src/hayes_verify/run_service_terminal.py:387`
  (`_condition_matches_row`). Test `tests/test_run_service_terminal.py:867`
  `test_the_row_condition_control_id_check_is_load_bearing`, and the F7 mutation
  `row_condition:control_id_differs` in `test_the_builder_agrees_with_the_schema`.
- GC43-IN-05 (HTRM-02, D49-07 as narrowed by R49-04, closed by R44-14 change 1): no sentence was
  written. Under R49-04 the evidence is `tests/test_run_service_duplicate.py:414`
  `test_a_refused_store_root_answers_33_before_a_34_or_35_refusal` and the `run` docstring at
  `src/hayes_verify/run_service_entry.py:1728`, cited in place of a GC43-IN-05 docstring line.
- GC43-IN-07 (HTRM-02, D49-07, recorded): docstring at `src/hayes_verify/run_service_entry.py:95`.
  The record is the docstring sentence; no exit or code changed.
- GC43B-IN-01 (HTRM-02, D49-08 B-01, R49-02, fixed): `tests/test_run_service_entry_gates.py:20`
  (docstring) and `:563` `test_the_location_gate_reports_aliased_and_dynamic_spellings`.
- GC43B-IN-02 (HTRM-02, D49-08 B-02, fixed): `tests/test_run_service_entry_gates.py:597`
  `test_the_location_site_gate_is_load_bearing` (the 8-pair plant matrix).
- GC43C-IN-01 (HTRM-02, D49-08 C-01, fixed): plants at `tests/test_run_service_entry.py:1160`
  in `:1058` `test_the_document_bindings_check_is_load_bearing`.
- GC43C-IN-02 (HTRM-02, D49-08 C-02, recorded): `tests/test_run_service_replay.py:678` (leg 4).
  The correction is the section "C-02" below.
- GC43C-IN-03 (HTRM-02, D49-08 C-03, fixed): comment at `tests/test_run_service_entry.py:1036`
  in `:987` `test_the_bound_file_recheck_is_load_bearing`.
- GC43D-IN-01 (HTRM-02, D49-08 D-01, fixed): `tests/test_run_service_replay.py:777`
  (`counting.refusals == [cause]`; `counting=None` at `:711`).
- GC43D-IN-02 (HTRM-02, D49-08 D-02, fixed): `tests/test_run_service_replay.py:761` (all five
  residuals in leg 6).
- GC43D-IN-03 (HTRM-02, D49-08 D-03, fixed): `tests/test_run_service_replay.py:750`
  (`entry._bound_files_unchanged`).
- GC43D-IN-04 (HTRM-02, D49-08 D-04, fixed): docstring at `tests/test_run_service_replay.py:612`.
  These four are in `:604`
  `test_a_bound_file_change_that_makes_demo3_refuse_seals_changed_during_run`.
- T-45-62 (HRET-01, D49-09, fixed): `src/hayes_verify/run_service_retained.py:525`. Tests
  `tests/test_run_service_retained_gaps.py:245`
  `test_a_retained_response_with_a_forged_method_is_refused` and `:260`
  `test_provenance_method_check_is_load_bearing`.
- CR45R3-W1 (HRET-02, D49-10, R49-05, fixed): `src/hayes_verify/run_service_retained.py:347`
  (allowlist `:149`). Tests `tests/test_run_service_retained_gaps_two.py:252`
  `test_fixture_source_look_alikes_are_refused`, `:276`
  `test_every_existing_fixture_source_passes_the_allowlist` and `:209`
  `test_source_names_retained_is_load_bearing`.
- CR45-I1 (HRET-03, D49-11, recorded): docstring at `src/hayes_verify/run_service_retained.py:182`.
  Test `tests/test_run_service_retained.py:334`
  `test_decode_base64_accepts_a_newline_at_any_position`.
- CR45-I2 (HRET-03, D49-11, fixed): `src/hayes_verify/run_service_retained.py:475`. Tests
  `tests/test_run_service_retained.py:342` `test_an_index_schema_version_must_be_the_int_one` and
  `:355` `test_the_index_version_type_check_is_load_bearing`.
- CR45-I3 (HRET-03, D49-11, fixed): `src/hayes_verify/run_service_entry.py:389`. Test
  `tests/test_run_service_retained_gaps.py:281`
  `test_a_none_retained_directory_is_a_binding_refusal`.
- CR45-I4 (HRET-03, D49-11, fixed): `src/hayes_verify/run_service_retained.py:150`
  (`RecursionError` in `_READ_ERRORS`). Tests `tests/test_run_service_retained_gaps_two.py:357`
  `test_deeply_nested_retained_json_is_unreadable_not_a_traceback` and `:364`
  `test_the_recursion_error_conversion_is_load_bearing`.
- CR45-I5 (HRET-03, D49-11, fixed): `schemas/run_service_manifest.schema.json:166`. Test
  `tests/test_run_service_retained_gates.py:486` `test_every_schema_required_list_is_sorted`.
- CR45R3-I1 (HRET-03, D49-11, fixed with CR45-I4): `src/hayes_verify/run_service_retained.py:150`.
  Same two tests as CR45-I4 (`tests/test_run_service_retained_gaps_two.py:357`).
- CR45R3-I2 (HRET-03, D49-11, recorded): docstring at `src/hayes_verify/run_service_entry.py:1874`.
  Test `tests/test_run_service_retained.py:378`
  `test_the_replay_docstring_limits_the_null_binding_rule`.

## C-02: the T-43-88 correction (D49-08)

T-43-88 at `.planning/phases/43-terminal-records-the-run-entry/43-13-PLAN.md:1325` cites the SC1
row `failed_assembly_bound_input_unreadable` as its evidence. That row is disarm-driven
(GC43C-IN-02, `43-REVIEW-GAPCLOSURE-3.md`), so it does not show a demo3 refusal over unchanged
bound files. The genuine unchanged-tree evidence is leg 4 of
`test_a_bound_file_change_that_makes_demo3_refuse_seals_changed_during_run`
(`tests/test_run_service_replay.py:604`): leg 4 starts at `tests/test_run_service_replay.py:678`
and asserts `FAILED`, `SVC_FIXTURE_ASSEMBLY_REFUSED` and the cause `FIXTURE_MANIFEST_UNUSABLE` at
`tests/test_run_service_replay.py:686`, then a replay of `()`. 49-03 reported the leg at `:677`;
49-04's one added replay line (`:215`, F2) moved it to `:678`, re-located here by content.
`43-13-PLAN.md` is not edited: `git diff --quiet Q0 HEAD` over the Phase 43 directory prints
`EXIT=0` (section "T-49-13" below and `49-06-SUMMARY.md`).

## Accept rows

- T-49-02 (49-01, case variants): case stays byte-exact; a case-variant target mints its own run id
  and fails the exact scope match, and the ledger is single-use. Rests on D49-01. Evidence
  `tests/test_run_service_authorization.py:842`
  `test_a_case_variant_target_fails_the_authorization_scope_match`.
- T-49-04 (49-02, the publish race): the window between `_terminal_record_present` and
  `_publish_exclusive` is stated at `src/hayes_verify/run_service_store.py:659`; one entry process
  writes a run, and a package that wins the race is a seal finding. Rests on D49-03. Evidence
  `tests/test_run_service_terminal.py:821` `test_a_swapped_sealed_package_is_a_content_mismatch`.
- T-49-06 (49-02, `read_journal`): no service consumer by design. Rests on D49-05. Evidence
  `tests/test_run_service_store_journal.py:488`.
- T-49-25 (49-03, computed location names): a name computed other than as a constant or a
  `+`-folded constant is not seen; the limit is stated at
  `tests/test_run_service_entry_gates.py:20`. Rests on R49-02.
- T-49-36 (49-05, case kept in fixture sources): real sources include `README.md`, `CODEOWNERS`
  and `.github/...`. Rests on D49-10. Evidence `tests/test_run_service_retained_gaps_two.py:276`.
- T-49-39 (49-05, BLOCKED replay): a BLOCKED replay with a set supplied for a null binding is
  unchanged. Rests on D49-11 (its R3-I2 row). Evidence
  `tests/test_run_service_retained.py:378` and `tests/test_run_service_retained_gaps_two.py:553`
  `test_a_blocked_retained_replay_is_not_guarded`.

## Forced assertion changes made (R49-01)

Each made exactly as `49-RESEARCH.md` section Forced Assertion Changes states it. No test renamed.

- F1 (49-02, `31470e36ff`, set-up only): `tests/test_run_service_resume.py` helper `_unmatched`,
  used by `test_a_terminal_record_beside_an_unmatched_package_is_refused_not_finished`,
  `test_the_finish_digest_check_is_load_bearing` and
  `test_finishable_equals_the_post_append_seal_intact`.
- F2 (49-04, `0557b196a8`, assertion):
  `tests/test_run_service_replay.py::test_replay_reports_each_planted_difference`.
- F3 (49-04, `0557b196a8`, set-up only):
  `tests/test_run_service_resume.py::test_the_finish_digest_check_is_load_bearing`.
- F4 (49-04, `e02453ac76`, count):
  `tests/test_run_service_terminal.py::test_the_code_table_is_complete_and_shaped`.
- F5 (49-04, `e02453ac76`, assertion):
  `tests/test_run_service_terminal.py::test_seal_problems_binds_package_presence_to_terminal_state`.
- F6 (49-04, `e02453ac76`, set-up only):
  `tests/test_run_service_terminal.py::test_the_rows_follow_the_profile_and_number_exactly_21`.
- F7 (49-04, `e02453ac76`, count and one label):
  `tests/test_run_service_terminal.py::test_the_builder_agrees_with_the_schema`.

49-01, 49-03 and 49-05 made none of F1-F7. R49-05's fix `1f44d4219a` changed no test: `a1dd8bc25d`
carried one red closure test
(`tests/test_run_service_retained_closure.py::test_the_retained_module_calls_no_writing_function`)
until `1f44d4219a`.

## Items added per shard

Shard-6 only. New test functions per plan: 49-01 10, 49-02 5, 49-03 1, 49-04 3, 49-05 12; total
31. The shard-6 AST floor went 1630 -> 1640 -> 1645 -> 1646 -> 1649 -> 1661, against the 1735
recorded in `tests/suite_shards.json` (headroom 74 of the pre-registered 105).

## D49-12 gate (R49-03)

One background run, uncut, at HEAD `ec0c2c37d9`, of every `tests/test_run_service_*.py`,
`tests/test_v6_closing_packet.py`, `tests/test_v6_closing_gate.py` and every
`tests/test_demo0_*.py`, with `-q -rA --durations=25 -p tests.aa4_suite_netblock`, output
`$SP/49-06/g49.txt` (sha256 `d521be2e32bdc56b6a15c091b768aca52db41196eb45207b38e6aed2e8debc26`).
Started `2026-11-05T19:01:27Z`, ended `2026-11-05T20:55:54Z`. Durations were measured after the
workstation move; they are not comparable with earlier runs and are not pass/fail figures.

Final summary line (verbatim):

```
4 failed, 2636 passed in 6863.76s (1:54:23)
```

Collected 2640: 1408 run-service, 50 v6 packet, 63 v6 gate, 1119 demo0. Seconds 6863.76.

FAILED lines (verbatim):

```
FAILED tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value
FAILED tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected
FAILED tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist
FAILED tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected
```

The first two are the R49-03 pair (`AssertionError`, `ems_commit` first). The other two each
raised `subprocess.TimeoutExpired` at 180 seconds (`180.03s` each in the durations). No `ERROR`
line follows the `short test summary info` header. The criterion-5 pins
`tests/test_run_service_pins.py::test_every_pinned_file_has_its_blob_at_the_v6_opening_commit` and
`tests/test_run_service_retained_gates.py::test_the_transport_is_byte_unchanged` PASSED, as did
both v6 files (50 and 63) and every run-service node (1408).

First judgement, under R49-03 alone (`49-RECORD-CHECK.py.txt --gate`, before R49-06):
`GATE FAIL`, `PROBLEMS 2` (the two determinism nodes), recorded in `$PH/49-06-STOP-1.md`.

Second judgement, of the same unchanged output, with the two nodes R49-06 admits added to
`ALLOWED_FAILURES` (no rerun, no test, src or schema change):

```
FAILED NODE tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value
FAILED NODE tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected
FAILED NODE tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist
FAILED NODE tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected
GATE PASS
PROBLEMS 0
EXIT=0
```

**The D49-12 gate passes under R49-03 plus R49-06.**

EMS tree observed (`$SP/49-06/p49-06-ems.py`), identical before and after the run:

```
EMS path exists: True
EMS HEAD: 953901077f2a04fb3c7e335dfce392ca89950d3e
EMS branch: feature/ems-aa3-archive-applicability-authority
EMS untracked count: 255
```

Debt carried to the Phase 51 gate (not closed here):

- the R49-03 provenance pair, `tests/test_demo0_summary.py`, which reads the live EMS HEAD;
- the two `tests/test_demo0_terminal_determinism.py` timeout nodes R49-06 admits, named
  verbatim in the third and fourth FAILED lines above (`subprocess.TimeoutExpired` at the 180 s
  build timeout).

The record check over this file, run with no argument, then re-run after this paste with the
same result:

```
PROBLEMS 0
EXIT=0
```

`--self-test` (g1-g6 gate cases, m1-m4 record cases):

```
OK  g1 problems=[]
OK  g2 problems=['failure outside R49-03 and R49-06: tests/test_run_service_entry.py::test_other']
OK  g3 problems=['no final summary line (cut-off run)']
OK  g4 problems=['error line: ERROR tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value - RuntimeError: setup']
OK  g5 problems=[]
OK  g6 problems=[]
OK  m1 problems=['quote missing from record: R49-03']
OK  m2 problems=['item without file:line: CR45-I3']
OK  m3 problems=['agent-readings heading missing']
OK  m4 problems=['quote missing from source: R49-03']
SELF-TEST 10/10
EXIT=0
```

## T-49-13: forbidden paths unchanged

At G `e43bd86d93`:

```
git diff --quiet 220e4a7c47 HEAD -- .gitignore pyproject.toml generated contracts scripts \
  tests/__init__.py tests/suite_shards.json ':(glob)**/conftest.py'; echo EXIT=$?
EXIT=0
```

The completed-phase directories (43, 45, 46, 47) are unchanged since Q0; that command and its
output are in `49-06-SUMMARY.md`.

## Research open questions (agent reading, not a ruling)

From `49-RESEARCH.md` section Open Questions:

1. B-01 reading: resolved by R49-02; 0 new hits at HEAD (49-03).
2. F1-F7: resolved by R49-01; made as listed above.
3. B-02 "eight pinned modules": read as the 8 `(module, name)` pairs; 49-03 plants the 8 pairs.
4. `.GIT` upper case: stays accepted (49-01, T-49-02).
5. The alias refusal's two entry points: 49-05 drives the stage-two call and the acceptance exit.
6. The five residuals: measured first by 49-03 Task 2; each sealed the bound-file stop with a null
   cause, as predicted.
7. `_sealed_consistent` (D44-08): left in place by 49-04.
8. The demo0 confirmation: measured by this plan's gate (section "D49-12 gate" above).

Readings 3, 4, 5 and 7 are the plans' agent readings. 1 and 2 rest on the cited rulings; 6 and 8
are measurements.

## Agent readings (agent reading, not a ruling)

- 49-01: the authorization half of the `.git` test sits in the request file, through an inline
  authorization; `import re` was added to the retained-gates test file.
- 49-02: helper names `_terminal_record_present`, `_terminal_run`, `_plant_manifest_directory`,
  `_manifest_readers` and `_head_manifest_bytes`; the absent-run leg plants a `terminal.json` in a
  manifest-less run to prove the order.
- 49-03: helper names `_folded_string` and `_indirect_location_nodes`; the R43-26 test's file is
  `tests/test_run_service_replay.py`, where its legs 4-6 live.
- 49-04: helper names `_package_content_ok` and `_condition_matches_row`; CR43-10 reports the
  existing `TERMINAL_VALUE_MALFORMED`; the F7 mutation picks the first other profile control.
- 49-05: helper names `_FIXTURE_SOURCE_ALLOWLIST` and `_source_names_retained`; the I2 check is
  written as two `if`s. The GC43-IN-05 sentence the plan named was not written, under R49-04.
