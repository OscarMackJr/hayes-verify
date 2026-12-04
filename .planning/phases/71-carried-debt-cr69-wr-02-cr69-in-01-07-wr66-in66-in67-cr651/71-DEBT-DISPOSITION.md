# Phase 71 -- carried-debt disposition record (RDEBT-01..04)

Written by an agent (plan 71-02) from 71-PLAN-RULINGS.md (R71-01..16, verbatim ids), 71-CONTEXT.md (D71-01..10)
and the seven review files (69, 70, 66, 67, 65.1, 65.1 R2, 65.1 R3). "not asked" means the item is in-seam and was
fixed as research classifies it, per 71-PLAN-RULINGS.md Not asked section. Where 71-RESEARCH.md row text differs
from the review (WR66-05/06/07/09/10/11, CR651-W1), the review text is used. R71-16 rules WR66-11. No row is a ruling
and no agent closes an item (D71-08).

| Item | Review | Defect | Disposition | Ruling or basis | Plan | Named test or edit |
|------|--------|--------|-------------|-----------------|------|--------------------|
| CR69-WR-02 | 69 | v6.6 gate-record tests pass vacuously when a record is deleted; selections never cross-checked | fix | not asked; D71-04, D71-05 | 71-04 | tests/test_v66_gate_records.py `test_the_owner_approval_record_is_present_and_verbatim`, `test_the_go_no_go_record_is_present_and_verbatim`, `test_a_missing_gate_record_is_reported`, `test_v66_gate_records_equal_ruling_commit_blobs`, `test_the_go_needs_the_approving_owner_selection_is_load_bearing`; tests/test_v67_gate_records.py (RGATE helpers) |
| CR69-IN-01 | 69 | retry test patches `_sleep` with `raising=False` | fix | not asked | 71-03 | edit of `test_the_output_rename_retries_only_a_permission_error_within_the_ruled_waits` (no `raising=False`) |
| CR69-IN-02 | 69 | `_sleep` is a mutable module seam | close (accepted design) | R71-10 | none | none; the in-source comment and the `_REAL_SLEEP` identity assertions in `_cleanup_case` guard it |
| CR69-IN-03 | 69 | no-instant check catches only a bare 20-char Z instant | fix (v67 copy); close won't-fix (v66 copy) | not asked (v67); R71-06 (v66) | 71-02 | `test_the_no_instant_check_catches_every_iso_8601_shape` |
| CR69-IN-04 | 69 | `synthetic` branch of `label_problems` never disarmed | fix (v67 copy); close won't-fix (v66 copy) | not asked (v67); R71-07 (v66) | 71-02 | `test_the_synthetic_label_branch_is_load_bearing` |
| CR69-IN-05 | 69 | the label hardcodes four ids untied to the controls assessed | fix | not asked | 71-02 | `test_the_synthetic_label_ids_match_control_slots` |
| CR69-IN-06 | 69 | malformed Phase 69 table entries raise KeyError/TypeError, not TableError | fix | not asked | 71-08 | `test_edits_table_69_reports_a_malformed_entry_as_table_error` |
| CR69-IN-07 | 69 | seam test reads declared files only; commands mix a relative interpreter with absolute paths | fix (test half, v67 docs half); close won't-fix (v66 docs half) | not asked; R71-08 (v66 docs) | 71-04, 71-02 | `test_the_phase_69_declared_surface_equals_the_changed_files`; `test_the_package_states_the_working_directory_and_path_spelling` |
| WR66-01 | 66 | diagnosis cross-check passes when a field line is missing and the record holds null | fix | not asked | 71-05 | `test_each_review_branch_is_load_bearing[missing_field_line]`, `test_each_review_branch_is_load_bearing[empty_field_line]` |
| WR66-02 | 66 | a malformed BASE65 prefix line becomes "" and matches an empty prefix | fix | not asked | 71-05 | `test_each_review_branch_is_load_bearing[malformed_prefix_line]`, `test_each_review_branch_is_load_bearing[prefix_not_16_hex]` |
| WR66-03 | 66 | the E-line prefix is checked only against agent-authored text | fix: docstring only | R71-05 | 71-05 | module docstring of tests/test_v66_ruled_reds.py; `.planning/v6.6-RULED-REDS.json` untouched |
| WR66-04 | 66 | duplicate ruling or diagnosis sections are last-wins | fix | not asked | 71-05 | `test_a_duplicate_ruling_or_diagnosis_section_is_reported` (duplicates and a selection-less `## R66-` chunk) |
| WR66-05 | 66 | most checks have no planted control | fix | not asked | 71-05 | `test_each_review_branch_is_load_bearing` over 18 branch plants, one per review branch (ids listed in 71-05 Task 1 acceptance criteria) |
| WR66-06 | 66 | `ruled_red_nodes` returns a set from an unvalidated record | fix | not asked | 71-05 | `test_ruled_red_nodes_refuses_an_invalid_record` |
| WR66-07 | 66 | row field types unchecked (`n: true` passes) | fix | not asked | 71-05 | `test_each_review_branch_is_load_bearing[n_is_a_bool]`, `[node_not_a_str]`, `[empty_location]`, `[fix_id_not_a_str]` |
| WR66-08 | 66 | `render_packet` code figures fixed to the previous packet commit | carry | R71-02 | none | none (R70-03 freeze stands) |
| WR66-09 | 66 | F7a measures HEAD's tree while F8a reads the working tree | fix | not asked | 71-07 | `_tracked_module_names` used by `test_the_module_scope_figures_are_the_measured_set` and `test_the_outside_glob_routing_exemptions_are_the_measured_set` |
| WR66-10 | 66 | the decision-reader routing exemption has no enforcing check | fix | not asked | 71-07 | `test_the_decision_reader_names_only_the_not_applicable_outcome`, `test_the_decision_reader_outcome_pin_is_load_bearing` |
| WR66-11 | 66 | admitting the boundaries file to READER_NAMERS_TESTS lets it import the reader unnoticed | fix: in-seam self-check | R71-16 | 71-07 | `test_this_file_does_not_import_the_decision_reader`, `test_the_reader_import_check_is_load_bearing` |
| IN66-01 | 66 | R66-D13 subject and offered labels unchecked; `label_agrees` uses startswith | fix | not asked | 71-05 | `test_the_d13_subject_and_offered_labels_are_checked`, `test_each_review_branch_is_load_bearing[unoffered_label]` |
| IN66-02 | 66 | `render_packet` docstring stale | carry | R71-03 | none | none |
| IN66-03 | 66 | `render_packet(root=...)` mixes two repositories | carry | R71-04 | none | none |
| IN67-01 | 67 | X67-13 disarm-leg strings are tree-hash literals | fix: structural assertion | R71-11 | 71-08 | `test_the_admission_chain_is_load_bearing` (structural), `test_the_chain_shape_check_is_load_bearing` |
| IN67-02 | 67 | `record_problems` P7 clause vacuous, P6 not section-scoped | fix | not asked | 71-06 | `test_the_checkpoint_record_check_is_load_bearing` (new variants) |
| IN67-03 | 67 | schema `$comment` points at the superseded triple's file | fix | not asked | 71-06 | the two `$comment` edits; `test_the_request_and_manifest_schemas_cite_the_2_0_3_pin` |
| IN67-04 | 67 | profile's embedded approval names the Phase 23 ruling | close per R67-05 | R71-14 | none | none |
| IN67-05 | 67 | halting-record test reads HEAD state; dead pre-ruling branches | fix | not asked | 71-08 | `test_apply67_refuses_a_halting_record` (patches `committed_reask_67`), `test_every_admitted_output_equals_a_fresh_regeneration` (`assert admitted`) |
| CR651-W1 | 65.1 | admission chain accepts any commit naming a well-formed ruling id | fix | not asked | 71-08 | `admission_chain` ancestry and ruling-heading checks; their legs in `test_the_admission_chain_is_load_bearing` |
| CR651-W2 | 65.1 | CHAINLEG pins absolute sizes, hash prefixes and the admitted-path set | fix: structural, with IN67-01 | R71-12 | 71-08 | as IN67-01 |
| CR651-I1 | 65.1 | the manifest is isinstance-checked | fix | R71-13 | 71-01 | `test_a_dict_subclass_or_never_unequal_manifest_is_refused`, `test_the_manifest_exact_type_checks_are_load_bearing` |
| CR651-I2 | 65.1 | `record` listed as a gate subject though only defence in depth | fix: add the note | R71-15 | 71-01 | comment beside EXACT_TYPE_SUBJECTS |
| CR651-I3 | 65.1 | gate test name says "once" but asserts five handlers | fix: rename | not asked | 71-06 | `test_the_entry_has_five_exception_handlers_and_no_base_or_bare_handler` (renamed node) |
| CR651R2-W2 | 65.1 R2 | EXACTLEG[broad_except] no longer shows the handler matters | close | R71-13 | none | none (defence in depth; plant refused earlier by R65.1-08) |
| CR651R2-I1 | 65.1 R2 | the CR651-C1 TEST_ONLY_SEAM shape is checked only by a scratch script | fix | not asked | 71-01 | `test_a_test_only_seam_liar_stamp_is_refused_on_a_fresh_run` |
| CR651R2-I2 | 65.1 R2 | the AST pin counts two dict.get calls but not their keys; `stamp` not a subject | fix | not asked | 71-01 | `test_applicability_bound_uses_no_isinstance_on_its_inputs` (keys and subjects) |
| CR651R3-I1 | 65.1 R3 | the record-key check is pinned neither by the AST subjects nor the docstring | fix | not asked | 71-01 | `name` subject in the AST test; the `_applicability_bound` docstring sentence |
| CR70-WR-01 | 70 | the package says the pair is checked; no refusal exists | fix | D71-02 | 71-01, 71-02 | `test_run_service_refuses_overlapping_store_and_retained_set`, `test_overlap_refusal_is_load_bearing`, `test_the_run_package_names_the_run_service_overlap_refusal` |
| CR70-WR-02 | 70 | the overlap clause fails open for Win32 spellings | fix | D71-02 | 71-01 | `test_the_overlap_normaliser_treats_win32_equivalent_spellings_as_one_directory`, `test_the_win32_spelling_normalisation_is_load_bearing` |
| CR70-WR-03 | 70 | no test detects bytes appended to CLAUDE.md before Phase 73 | fix | D71-03 | 71-02 | `test_head_claude_md_is_the_8091_byte_base`, `test_the_whole_file_claude_md_pin_is_load_bearing` |
| CR70-WR-04 | 70 | the blocked-cleanup leg of the generic Exception branch is untested | fix | D71-09; not asked | 71-03 | `test_a_blocked_cleanup_after_an_unexpected_error_names_the_leftover`; third leg of `test_the_leftover_naming_is_load_bearing` |
| CR70-IN-01 | 70 | the BaseException branch discards the cleanup result | fix | not asked | 71-03 | `test_an_interrupted_fetch_names_a_blocked_leftover_on_stderr`; `fetch_retained_set` docstring |
| CR70-IN-02 | 70 | CLAUDE_PRE_SWAP_COMMIT pinned four times; parent claim unasserted | fix: assert-only | R71-09 | 71-02 | `test_the_pre_swap_commit_is_the_swap_parent_and_every_copy_equals_it` |
| CR70-IN-03 | 70 | the autouse clone never runs the real `render_scope_section`; plant says "at HEAD" | fix | not asked | 71-06 | `test_the_scope_section_clone_redirects_the_names_the_real_function_reads`; comment at the W2 plant |
| CR70-IN-04 | 70 | two v67 checks have weak negative controls | fix | not asked | 71-02 | `test_each_placeholder_clause_is_load_bearing`, `test_each_base_statement_clause_is_load_bearing` |
| CR70-IN-05 | 70 | `placeholder_problems` crashes on a malformed command line | fix | not asked | 71-02 | `test_a_malformed_command_line_is_a_named_problem` |
| CR70-IN-06 | 70 | no path-spelling guidance for `!` under Git Bash | fix | not asked | 71-02 | `test_the_package_states_the_working_directory_and_path_spelling` |
| CR70-IN-07 | 70 | `_LAST_RMTREE` is an order-coupled module-global list | fix | not asked | 71-03 | `_cleanup_case` per-case stand-in list; `_LAST_RMTREE` removed; `test_the_cleanup_retry_is_load_bearing` edit |

## Verification

Filled by plan 71-09 (Task 2, T-71-20). No table row above was changed.

Script: `C:\Users\OMack\AppData\Local\Temp\claude\s\221658000099\scratchpad\p71\71-09-disposition.py`, run as
`PYTHONUTF8=1 ./.venv/Scripts/python.exe -B <script> <scratch dir>` from the repository root at f71c35e436. It
parses the table (47 rows, 47 distinct ids); for each `fix` row checks every backticked `test_...` name (any
`[param]` stripped) is a `def <name>(` in a Phase 71 test file (the named file where the cell names one) and every
`[param]` is in the fresh `--collect-only -q` output of plan 71-09 Task 1; runs a named grep for the edit-only rows
WR66-03, CR651-I2, IN67-03, CR70-IN-07, CR69-IN-01 and for the non-test edits of WR66-09, CR651-W1, CR651R3-I1,
CR70-IN-01, IN67-05; checks every cited `R71-NN` is a heading of 71-PLAN-RULINGS.md, every `D71-NN` an id in
71-CONTEXT.md, and `R67-05` cited there; checks each carry/close row's Plan cell is `none`, names no test, and is
named by no Phase 71 commit outside `.planning/`; checks WR66-05 names 18 branch plants and
`tests/test_v66_ruled_reds.py` collects exactly the 18 branch ids of 71-05 Task 1 (plus the 9 item ids) under
`test_each_review_branch_is_load_bearing`; checks WR66-11 cites R71-16 and both its tests exist.

Output, verbatim:

```
ROWS 47
PROBLEMS 0
```

Negative control (`71-09-disposition-control.py`, same directory): over a scratch copy with one bogus test name
(CR70-IN-05), one unknown ruling id (IN66-02 `R71-99`) and one carry row given a plan (IN66-03 `71-01`), the script
printed `PROBLEMS 4` (the three plants, plus CR70-IN-05 left naming no test).

Phase 71 commits (from the eight SUMMARY files):

- 71-01: C71-OVL 56c5ded5ee (lint follow-up 77aaee3362), C71-I1 496da4c1fb
- 71-02: C71-DISP 81a546f445, C71-PKG aa803206ae, C71-DOCS d39a88d243
- 71-03: C71-FETCH 2caea8aed2
- 71-04: C71-GATE 17a0b90e94
- 71-05: C71-RED 6ad178c4dd
- 71-06: C71-REPIN 2b41fad84a, C71-NAMES 17677caf77
- 71-07: C71-DEMO a75b2b31d7, C71-W11 0002a3a038
- 71-08: C71-REGEN b66ce0136e
- 71-09: C71-SHARDS f71c35e436

Execute-time rulings cited: R71-E1 (39eaf0695f), R71-E2 (ab56c95838), both in 71-RULINGS-EXECUTE.md.
