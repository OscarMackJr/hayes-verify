---
phase: 86-end-suite-disposition-closure
plan: 17
subsystem: planning-records
tags: [CDEND-02, CDEND-03, D83-08, D86-07, fixed-ledger, round-2]
requires: [86-15]
provides:
  - ".planning/phases/86-end-suite-disposition-closure/86-FIXED-LEDGER.json (C86-L 3075ca1a0a): TEST/CHECK evidence for the 41 FIXED ids"
affects: [86-18 pre-registration (expected_pass binding), the v7.2 disposition table plan]
tech-stack:
  added: []
  patterns: [canonical JSON written by a venv script, source-cited derivation table, scoped collect-only expansion]
key-files:
  created:
    - .planning/phases/86-end-suite-disposition-closure/86-FIXED-LEDGER.json
    - .planning/phases/86-end-suite-disposition-closure/86-17-SUMMARY.md
  modified: []
key-decisions:
  - "Ledger path PH/86-FIXED-LEDGER.json and top-level keys entries/ledger_kind/schema_version (agent pick (not a ruling), named by the plan)"
  - "Function-level TEST evidence expanded to every collected id (agent pick (not a ruling), named by the plan)"
  - "SHARD3-CEILING commit map value RUN, resolved by 86-21 (agent pick (not a ruling), named by the plan)"
requirements-completed: []
requirements-contributed: [CDEND-02, CDEND-03]
duration: 25min
completed: 2026-12-15T15:10:28Z
---

# Phase 86 Plan 17: FIXED-evidence ledger for the round-2 pre-registration Summary

The ledger `PH/86-FIXED-LEDGER.json` names TEST or CHECK evidence for exactly the 41 FIXED ids (A 17, B 18, C 0,
D 6). Every evidence line has a source line in the record that names it. It is committed alone as C86-L, before
86-18 builds and freezes the pre-registration that CHECK86 `record_problems` binds to it.

## Commits

| Commit | Content | Audit |
|---|---|---|
| C86-L `3075ca1a0acd346181dd893c862a160f50dd39e1` | `docs(86-17): FIXED-evidence ledger for the round-2 pre-registration (CDEND-02, CDEND-03; D83-08)` | name-status exactly `A .planning/phases/86-end-suite-disposition-closure/86-FIXED-LEDGER.json`; add-commit count 1; porcelain 266 |
| this commit | `docs(86-17): summary` | this file alone |

## Ledger

- sha256 `7deb844bad2de9ea073d6e825e381f7ed9885e412316fd07564aef89353d0665` (working tree and `git show HEAD:` equal).
- `ENTRIES 94`, `TEST 56`, `CHECK 38`, `IDS 41`; ids by section `A 17 B 18 C 0 D 6`.
- `KEYSETS_OK`, `CANONICAL_OK`, `CR 0 NONASCII 0`, `LEDGER_PROBLEMS 0` (`$SP/86-17-write-check.txt`, `--check-only`
  over the committed file, EXIT=0).
- Canonical bytes: `json.dumps(obj, sort_keys=True, indent=2, ensure_ascii=True) + "\n"`; entries sorted by
  (section, id, kind, evidence); each entry has exactly the keys `evidence`, `id`, `kind`, `section`.
- Section C is empty: the sitting declined nothing (SIT86 tally `TALLY FIX 0 ACCEPT 12 PLACEMENT LEFT-OUT`, D86-02).

## Step 0 (`$SP/86-17-start.txt`)

`PLAN_BASE 37e54cf7cad7c234d6551474360bacf770c31dbd`, `N0 266`, `PLAN_SHA 438d8fa9...0e59` (equals the dispatch
value), CHECK86 `be7cd227...4c82`, END72 `ce4cfd06...8e0e`, SIT86 `147d6a5a...c857`, CHECK83 `298380e2...fa59`, ENDCHK
`a2c78e20...50f2`, `FROZEN 0`, `PROC 0`, `NOLEDGER 1`, `STEP0 OK`. `C86L 3075ca1a0a...` was appended after Task 2.

## Task 1: derivation (`$SP/86-17-derive.py`, `$SP/86-17-verify.txt`)

- `IDS A 17 B 18 C 0 D 6`, `IDSET_OK`, `SOURCES 115` (every derivation and commit-map source line exists at HEAD and
  is non-empty), every CHECK `HITS 1`, every TEST `DEFS 1`, every commit `RESOLVES True`, every `CHECKTOUCH True`,
  `UNCOLLECTED 0`, `FORBIDDEN 0`, `DERIVE_OK`, EXIT=0; bad-line count 0.
- Self-tests read for the CHECK labels (each EXIT=0, no line starting `FAIL`): CHECK86 `SELF-TEST 151/151`, END72
  `SELF-TEST 106/106`, SIT84 `SELF-TEST 46/46`, DEBT72 `SELF-TEST 30/30`.
- Scoped collect-only over the six TEST files (`$SP/86-17-collect.txt`): EXIT=0, `168 tests collected`.
- Added check beyond the plan (strengthens T-86-192): for the six section B ids whose source names a plant rather than
  a function, `HOLDER <id> <function> <plant> True` confirms the plant row sits inside that function's body at HEAD
  (`inst-secondary-both-keys`, `sum-completed-empty`, `inst-impossible-date`, `cite-7-hex`,
  `inst-overflow-own-midnight`, `inst-midnight-own-offset`).
- Forbidden list checked (18 nodes): the 11 reds R66-C01..06, R66-C09..12, R71-E1; the two DEMO0 timeout-only nodes;
  the known skip; the watch node; the three renamed-away nodes (from `C:/temp/v72-p86/plan86-r2/derive-probe.txt`).

### Derivation table (function level; "Collected ids" is the count the expansion wrote into the ledger)

| # | Section | Id | Kind | Evidence | Collected ids | Source line |
|---|---|---|---|---|---|---|
| 1 | A | AUD71-5 | TEST | `tests/test_v67_consumption_record.py::test_the_aud71_5_test_leaves_no_dangling_link` | 1 | `.planning/phases/85-suite-precheck-code-fixes/85-VERIFICATION.md:34` |
| 2 | A | AUD71-6 | TEST | `tests/test_demo5_read_model.py::test_a_missing_run_record_key_refuses_with_a_code` | 5 | `.planning/phases/85-suite-precheck-code-fixes/85-02-SUMMARY.md:98` |
| 3 | A | CR83-IN-01 | TEST | `tests/test_demo5_read_model.py::test_a_deeply_nested_consumption_record_gives_case_b` | 1 | `.planning/phases/85-suite-precheck-code-fixes/85-02-SUMMARY.md:103` |
| 4 | A | CR83-IN-02 | TEST | `tests/test_demo5_real_render_driver.py::test_a_resolve_failure_exits_7_without_a_traceback` | 1 | `.planning/phases/85-suite-precheck-code-fixes/85-03-SUMMARY.md:117` |
| 5 | A | CR83-IN-02 | TEST | `tests/test_demo5_real_render_driver.py::test_a_listing_failure_before_render_exits_8` | 1 | `.planning/phases/85-suite-precheck-code-fixes/85-03-SUMMARY.md:118` |
| 6 | A | CR83-IN-02 | TEST | `tests/test_demo5_real_render_driver.py::test_a_listing_failure_after_render_exits_8` | 1 | `.planning/phases/85-suite-precheck-code-fixes/85-03-SUMMARY.md:119` |
| 7 | A | CR83-IN-02 | TEST | `tests/test_demo5_real_render_driver.py::test_a_build_inputs_failure_exits_9` | 1 | `.planning/phases/85-suite-precheck-code-fixes/85-03-SUMMARY.md:120` |
| 8 | A | CR83-IN-02 | TEST | `tests/test_demo5_real_render_driver.py::test_a_manifest_parse_failure_exits_10` | 1 | `.planning/phases/85-suite-precheck-code-fixes/85-03-SUMMARY.md:121` |
| 9 | A | D80-09 | TEST | `tests/test_planning_record_frontmatter.py::test_new_summaries_carry_a_requirements_completed_list` | 1 | `.planning/phases/84-records-recurrence-check-disposition-sitting/84-01-SUMMARY.md:69` |
| 10 | A | D80-09 | TEST | `tests/test_planning_record_frontmatter.py::test_closed_new_phases_have_a_compliant_validation` | 1 | `.planning/phases/84-records-recurrence-check-disposition-sitting/84-01-SUMMARY.md:70` |
| 11 | A | D80-09 | TEST | `tests/test_planning_record_frontmatter.py::test_new_verified_and_reviewed_instants_are_real` | 1 | `.planning/phases/84-records-recurrence-check-disposition-sitting/84-01-SUMMARY.md:71` |
| 12 | A | D80-09 | TEST | `tests/test_planning_record_frontmatter.py::test_the_recurrence_floor_is_pinned` | 1 | `.planning/phases/84-records-recurrence-check-disposition-sitting/84-01-SUMMARY.md:72` |
| 13 | A | D80-09 | TEST | `tests/test_planning_record_frontmatter.py::test_r_sum_is_load_bearing` | 1 | `.planning/phases/84-records-recurrence-check-disposition-sitting/84-01-SUMMARY.md:73` |
| 14 | A | D80-09 | TEST | `tests/test_planning_record_frontmatter.py::test_r_val_is_load_bearing` | 1 | `.planning/phases/84-records-recurrence-check-disposition-sitting/84-01-SUMMARY.md:74` |
| 15 | A | D80-09 | TEST | `tests/test_planning_record_frontmatter.py::test_r_inst_is_load_bearing` | 3 | `.planning/phases/84-records-recurrence-check-disposition-sitting/84-01-SUMMARY.md:75` |
| 16 | A | D80-09 | TEST | `tests/test_planning_record_frontmatter.py::test_the_floor_is_load_bearing` | 1 | `.planning/phases/84-records-recurrence-check-disposition-sitting/84-01-SUMMARY.md:76` |
| 17 | A | SHARD3-CEILING | TEST | `tests/test_suite_shard_partition.py::test_every_measured_shard_is_under_the_sixty_minute_ceiling` | 1 | `.planning/research/v7.2/RESEARCH.md:230` |
| 18 | A | CR83-CR-03 | CHECK | `.planning/phases/86-end-suite-disposition-closure/86-PREREG-CHECK.py.txt::classify: rulings from an unpinned path` | - | `.planning/phases/86-end-suite-disposition-closure/86-03-PLAN.md:137` |
| 19 | A | CR83-CR-03 | CHECK | `.planning/phases/86-end-suite-disposition-closure/86-PREREG-CHECK.py.txt::classify: uncommitted rulings` | - | `.planning/phases/86-end-suite-disposition-closure/86-03-PLAN.md:138` |
| 20 | A | CR83-CR-03 | CHECK | `.planning/phases/86-end-suite-disposition-closure/86-PREREG-CHECK.py.txt::classify: prereg is not the committed record` | - | `.planning/phases/86-end-suite-disposition-closure/86-03-PLAN.md:139` |
| 21 | A | CR83-CR-03 | CHECK | `.planning/phases/86-end-suite-disposition-closure/86-PREREG-CHECK.py.txt::classify: node ruled twice` | - | `.planning/phases/86-end-suite-disposition-closure/86-03-PLAN.md:140` |
| 22 | A | CR83-WR-01 | CHECK | `.planning/phases/86-end-suite-disposition-closure/86-PREREG-CHECK.py.txt::section: chained TimeoutExpired then AssertionError is not PRE_TIMEOUT` | - | `.planning/phases/86-end-suite-disposition-closure/86-03-PLAN.md:141` |
| 23 | A | CR83-WR-01 | CHECK | `.planning/phases/86-end-suite-disposition-closure/86-PREREG-CHECK.py.txt::section: two-underscore header is found` | - | `.planning/phases/86-end-suite-disposition-closure/86-03-PLAN.md:142` |
| 24 | A | CR83-WR-01 | CHECK | `.planning/phases/86-end-suite-disposition-closure/86-PREREG-CHECK.py.txt::section: same function name in two files` | - | `.planning/phases/86-end-suite-disposition-closure/86-03-PLAN.md:147` |
| 25 | A | CR83-WR-03 | CHECK | `.planning/phases/86-end-suite-disposition-closure/86-PREREG-CHECK.py.txt::classify: no baseline is a usage error` | - | `.planning/phases/86-end-suite-disposition-closure/86-03-PLAN.md:145` |
| 26 | A | CR83-IN-05 | CHECK | `.planning/phases/86-end-suite-disposition-closure/86-PREREG-CHECK.py.txt::classify: registered red failing for a new reason` | - | `.planning/phases/86-end-suite-disposition-closure/86-03-PLAN.md:143` |
| 27 | A | CR83-IN-05 | CHECK | `.planning/phases/86-end-suite-disposition-closure/86-PREREG-CHECK.py.txt::classify: registered red failing with a new exception class` | - | `.planning/phases/86-end-suite-disposition-closure/86-03-PLAN.md:144` |
| 28 | A | CR83-IN-05 | CHECK | `.planning/phases/86-end-suite-disposition-closure/86-PREREG-CHECK.py.txt::classify: real-value reasons match` | - | `.planning/phases/86-end-suite-disposition-closure/86-03-PLAN.md:148` |
| 29 | A | CR83-CR-04 | CHECK | `.planning/phases/86-end-suite-disposition-closure/86-PREREG-CHECK.py.txt::rerun: empty ruling_ids` | - | `.planning/phases/86-end-suite-disposition-closure/86-04-PLAN.md:121` |
| 30 | A | CR83-CR-04 | CHECK | `.planning/phases/86-end-suite-disposition-closure/86-PREREG-CHECK.py.txt::rerun: empty fix_commits` | - | `.planning/phases/86-end-suite-disposition-closure/86-04-PLAN.md:122` |
| 31 | A | CR83-CR-04 | CHECK | `.planning/phases/86-end-suite-disposition-closure/86-PREREG-CHECK.py.txt::rerun: self-declared frozen1` | - | `.planning/phases/86-end-suite-disposition-closure/86-04-PLAN.md:123` |
| 32 | A | CR83-CR-04 | CHECK | `.planning/phases/86-end-suite-disposition-closure/86-PREREG-CHECK.py.txt::rerun: fix ruling node outside the re-run shards` | - | `.planning/phases/86-end-suite-disposition-closure/86-04-PLAN.md:124` |
| 33 | A | CR83-WR-04 | CHECK | `.planning/phases/86-end-suite-disposition-closure/86-PREREG-CHECK.py.txt::effective: duplicate COUNTED` | - | `.planning/phases/86-end-suite-disposition-closure/86-04-PLAN.md:125` |
| 34 | A | CR83-WR-04 | CHECK | `.planning/phases/86-end-suite-disposition-closure/86-PREREG-CHECK.py.txt::effective: path in name` | - | `.planning/phases/86-end-suite-disposition-closure/86-04-PLAN.md:126` |
| 35 | A | CR83-WR-04 | CHECK | `.planning/phases/86-end-suite-disposition-closure/86-PREREG-CHECK.py.txt::effective: uncommitted registration` | - | `.planning/phases/86-end-suite-disposition-closure/86-04-PLAN.md:127` |
| 36 | A | CR83-WR-04 | CHECK | `.planning/phases/86-end-suite-disposition-closure/86-PREREG-CHECK.py.txt::effective: registration fails --check-rerun` | - | `.planning/phases/86-end-suite-disposition-closure/86-04-PLAN.md:128` |
| 37 | A | CR83-IN-04 | CHECK | `.planning/v7.2-END-DISPOSITION-CHECK.py.txt::duplicate ruling heading` | - | `.planning/phases/86-end-suite-disposition-closure/86-05-PLAN.md:116` |
| 38 | A | CR83-IN-04 | CHECK | `.planning/v7.2-END-DISPOSITION-CHECK.py.txt::duplicate ruling heading across files` | - | `.planning/phases/86-end-suite-disposition-closure/86-05-PLAN.md:117` |
| 39 | A | CR83G-WR-01 | CHECK | `.planning/v7.2-END-DISPOSITION-CHECK.py.txt::T selection emptied with ruling cell '-'` | - | `.planning/phases/86-end-suite-disposition-closure/86-05-PLAN.md:118` |
| 40 | A | CR83G-WR-01 | CHECK | `.planning/v7.2-END-DISPOSITION-CHECK.py.txt::T selection names both FIXED and ACCEPTED` | - | `.planning/phases/86-end-suite-disposition-closure/86-05-PLAN.md:119` |
| 41 | A | CR83G-WR-02 | CHECK | `.planning/v7.2-END-DISPOSITION-CHECK.py.txt::pinned loader executes the hashed bytes` | - | `.planning/phases/86-end-suite-disposition-closure/86-05-PLAN.md:120` |
| 42 | A | CR83G-WR-03 | CHECK | `.planning/v7.2-END-DISPOSITION-CHECK.py.txt::pinned loader executes the hashed bytes` | - | `.planning/phases/86-end-suite-disposition-closure/86-05-PLAN.md:328` |
| 43 | A | CR83G-IN-01 | CHECK | `.planning/v7.2-END-DISPOSITION-CHECK.py.txt::closed_evidence: CLOSED with a test cell` | - | `.planning/phases/86-end-suite-disposition-closure/86-05-PLAN.md:329` |
| 44 | A | CR83G-IN-01 | CHECK | `.planning/v7.2-END-DISPOSITION-CHECK.py.txt::closed_evidence: CLOSED with a ruling cell` | - | `.planning/phases/86-end-suite-disposition-closure/86-05-PLAN.md:329` |
| 45 | B | CR84-WR-01 | TEST | `tests/test_planning_record_frontmatter.py::test_r_inst_is_load_bearing` | 3 | `.planning/phases/85-suite-precheck-code-fixes/85-VERIFICATION.md:49` |
| 46 | B | CR84-WR-02 | TEST | `tests/test_planning_record_frontmatter.py::test_r_sum_is_load_bearing` | 1 | `.planning/phases/85-suite-precheck-code-fixes/85-VERIFICATION.md:50` |
| 47 | B | CR84-WR-03 | CHECK | `.planning/phases/84-records-recurrence-check-disposition-sitting/84-SITTING-CHECK.py.txt::WR-03 question rewritten` | - | `.planning/phases/85-suite-precheck-code-fixes/85-VERIFICATION.md:51` |
| 48 | B | CR84-WR-03 | CHECK | `.planning/phases/84-records-recurrence-check-disposition-sitting/84-SITTING-CHECK.py.txt::WR-03 question deleted` | - | `.planning/phases/85-suite-precheck-code-fixes/85-VERIFICATION.md:51` |
| 49 | B | CR84-WR-04 | CHECK | `.planning/phases/84-records-recurrence-check-disposition-sitting/84-SITTING-CHECK.py.txt::WR-04 record over a relabelled packet` | - | `.planning/phases/85-suite-precheck-code-fixes/85-VERIFICATION.md:52` |
| 50 | B | CR84-WR-04 | CHECK | `.planning/phases/84-records-recurrence-check-disposition-sitting/84-SITTING-CHECK.py.txt::WR-04 routes over a relabelled packet` | - | `.planning/phases/85-suite-precheck-code-fixes/85-VERIFICATION.md:52` |
| 51 | B | CR84-WR-05 | CHECK | `.planning/v7.2-RECORD-DEBT-CHECK.py.txt::WR-05 unquoted label` | - | `.planning/phases/85-suite-precheck-code-fixes/85-VERIFICATION.md:53` |
| 52 | B | CR84-WR-05 | CHECK | `.planning/v7.2-RECORD-DEBT-CHECK.py.txt::WR-05 backticked label` | - | `.planning/phases/85-suite-precheck-code-fixes/85-VERIFICATION.md:53` |
| 53 | B | CR84-WR-06 | CHECK | `.planning/v7.2-RECORD-DEBT-CHECK.py.txt::WR-06 inexact selection` | - | `.planning/phases/85-suite-precheck-code-fixes/85-VERIFICATION.md:54` |
| 54 | B | CR84-WR-07 | CHECK | `.planning/v7.2-RECORD-DEBT-CHECK.py.txt::WR-07 V71 from the HEAD tree` | - | `.planning/phases/85-suite-precheck-code-fixes/85-VERIFICATION.md:55` |
| 55 | B | CR84-IN-01 | TEST | `tests/test_planning_record_frontmatter.py::test_r_inst_is_load_bearing` | 3 | `.planning/phases/85-suite-precheck-code-fixes/85-VERIFICATION.md:56` |
| 56 | B | CR84-IN-02 | TEST | `tests/test_planning_record_frontmatter.py::test_r_inst_is_load_bearing` | 3 | `.planning/phases/85-suite-precheck-code-fixes/85-VERIFICATION.md:57` |
| 57 | B | CR84-IN-03 | CHECK | `.planning/phases/84-records-recurrence-check-disposition-sitting/84-SITTING-CHECK.py.txt::IN-03 header drift` | - | `.planning/phases/85-suite-precheck-code-fixes/85-VERIFICATION.md:58` |
| 58 | B | CR84-IN-04 | TEST | `tests/test_planning_record_frontmatter.py::test_the_coarse_scope_count_sees_lowercase_and_nested_paths` | 1 | `.planning/phases/85-suite-precheck-code-fixes/85-VERIFICATION.md:59` |
| 59 | B | CR84-IN-05 | CHECK | `.planning/v7.2-RECORD-DEBT-CHECK.py.txt::IN-05 --rev reads committed blobs` | - | `.planning/phases/85-suite-precheck-code-fixes/85-VERIFICATION.md:60` |
| 60 | B | CR84-IN-05 | CHECK | `.planning/phases/84-records-recurrence-check-disposition-sitting/84-SITTING-CHECK.py.txt::IN-05 --rev reads committed blobs` | - | `.planning/phases/85-suite-precheck-code-fixes/85-VERIFICATION.md:60` |
| 61 | B | CR84G-IN-01 | TEST | `tests/test_planning_record_frontmatter.py::test_placeholder_suffixes_are_subsumed_by_is_midnight` | 1 | `.planning/phases/85-suite-precheck-code-fixes/85-VERIFICATION.md:61` |
| 62 | B | CR84G2-WR-01 | TEST | `tests/test_planning_record_frontmatter.py::test_r_inst_is_load_bearing` | 3 | `.planning/phases/85-suite-precheck-code-fixes/85-VERIFICATION.md:62` |
| 63 | B | CR84G2-WR-02 | TEST | `tests/test_planning_record_frontmatter.py::test_r_inst_is_load_bearing` | 3 | `.planning/phases/85-suite-precheck-code-fixes/85-VERIFICATION.md:63` |
| 64 | B | CR84G2-WR-03 | TEST | `tests/test_planning_record_frontmatter.py::test_the_floor_val_count_follows_the_frontmatter` | 1 | `.planning/phases/85-suite-precheck-code-fixes/85-VERIFICATION.md:64` |
| 65 | B | CR84G2-IN-01 | TEST | `tests/test_planning_record_frontmatter.py::test_the_floor_comparison_calls_coarse_verification_once` | 1 | `.planning/phases/85-suite-precheck-code-fixes/85-VERIFICATION.md:65` |
| 66 | B | CR84G2-IN-02 | TEST | `tests/test_planning_record_frontmatter.py::test_the_module_docstring_dates_the_utc_judgement_to_84_06` | 1 | `.planning/phases/85-suite-precheck-code-fixes/85-VERIFICATION.md:66` |
| 67 | D | CR85-WR-01 | TEST | `tests/test_suite_precheck_scripts.py::test_a_failing_git_status_fails_porcelain` | 1 | `.planning/phases/85-suite-precheck-code-fixes/85-09-SUMMARY.md:47` |
| 68 | D | CR85-WR-02 | TEST | `tests/test_suite_precheck_scripts.py::test_a_failing_rev_parse_fails_head` | 1 | `.planning/phases/85-suite-precheck-code-fixes/85-09-SUMMARY.md:48` |
| 69 | D | CR85-WR-02 | TEST | `tests/test_suite_precheck_scripts.py::test_a_frozen_sha_that_is_not_40_hex_is_a_usage_error` | 1 | `.planning/phases/85-suite-precheck-code-fixes/85-09-SUMMARY.md:48` |
| 70 | D | CR85-IN-01 | TEST | `tests/test_suite_precheck_scripts.py::test_a_missing_git_fails_its_check_without_a_traceback` | 1 | `.planning/phases/85-suite-precheck-code-fixes/85-09-SUMMARY.md:49` |
| 71 | D | CR85-IN-02 | TEST | `tests/test_suite_precheck_scripts.py::test_a_non_ascii_digit_n0_is_a_usage_error` | 1 | `.planning/phases/85-suite-precheck-code-fixes/85-09-SUMMARY.md:50` |
| 72 | D | CR85-WR-03 | TEST | `tests/test_demo5_real_render_driver.py::test_an_unlistable_output_dir_exits_7_without_a_traceback` | 1 | `.planning/phases/85-suite-precheck-code-fixes/85-10-SUMMARY.md:57` |
| 73 | D | CR85-WR-04 | TEST | `tests/test_demo5_read_model.py::test_the_missing_key_details_are_load_bearing` | 1 | `.planning/phases/85-suite-precheck-code-fixes/85-10-SUMMARY.md:58` |
| 74 | D | CR85-WR-04 | TEST | `tests/test_demo5_read_model.py::test_a_missing_run_record_key_refuses_with_a_code` | 5 | `.planning/phases/85-suite-precheck-code-fixes/85-10-SUMMARY.md:58` |

Expanded: 74 function-level rows become 94 ledger entries (`test_a_missing_run_record_key_refuses_with_a_code` 5
ids, `test_r_inst_is_load_bearing` ids `[a]`, `[b]`, `[c]`; every other function 1). Rows 45, 55, 56, 62 and 63 name
the function that holds the plant the source line names (`HOLDER ... True`).

### Commit map (`$SP/86-17-commits.tsv`)

| Section | Id | Commit(s) | Source line |
|---|---|---|---|
| A | AUD71-5 | fa8b36230e | `.planning/phases/85-suite-precheck-code-fixes/85-VERIFICATION.md:34` |
| A | AUD71-6 | e50e3cd215 | `.planning/phases/85-suite-precheck-code-fixes/85-VERIFICATION.md:35` |
| A | CR83-IN-01 | e50e3cd215 | `.planning/phases/85-suite-precheck-code-fixes/85-VERIFICATION.md:35` |
| A | CR83-IN-02 | 90d4285222 | `.planning/phases/85-suite-precheck-code-fixes/85-VERIFICATION.md:36` |
| A | D80-09 | a9caac1cb3 | `.planning/phases/84-records-recurrence-check-disposition-sitting/84-01-SUMMARY.md:42` |
| A | SHARD3-CEILING | RUN | `.planning/phases/86-end-suite-disposition-closure/86-17-PLAN.md:110` |
| A | CR83-CR-03 | f8f946b872 | `.planning/phases/86-end-suite-disposition-closure/86-03-SUMMARY.md:49` |
| A | CR83-WR-01 | f8f946b872 | `.planning/phases/86-end-suite-disposition-closure/86-03-SUMMARY.md:49` |
| A | CR83-WR-03 | f8f946b872 | `.planning/phases/86-end-suite-disposition-closure/86-03-SUMMARY.md:49` |
| A | CR83-IN-05 | f8f946b872 | `.planning/phases/86-end-suite-disposition-closure/86-03-SUMMARY.md:49` |
| A | CR83-CR-04 | 5efaa0aeae | `.planning/phases/86-end-suite-disposition-closure/86-04-SUMMARY.md:40` |
| A | CR83-WR-04 | 5efaa0aeae | `.planning/phases/86-end-suite-disposition-closure/86-04-SUMMARY.md:40` |
| A | CR83-IN-04 | dddb2572cc | `.planning/phases/86-end-suite-disposition-closure/86-05-SUMMARY.md:41` |
| A | CR83G-WR-01 | dddb2572cc | `.planning/phases/86-end-suite-disposition-closure/86-05-SUMMARY.md:41` |
| A | CR83G-WR-02 | dddb2572cc | `.planning/phases/86-end-suite-disposition-closure/86-05-SUMMARY.md:41` |
| A | CR83G-WR-03 | dddb2572cc | `.planning/phases/86-end-suite-disposition-closure/86-05-SUMMARY.md:41` |
| A | CR83G-IN-01 | dddb2572cc | `.planning/phases/86-end-suite-disposition-closure/86-05-SUMMARY.md:41` |
| B | CR84-WR-01 | 2cd2adc755 | `.planning/phases/85-suite-precheck-code-fixes/85-VERIFICATION.md:49` |
| B | CR84-WR-02 | aa25804fe3 | `.planning/phases/85-suite-precheck-code-fixes/85-VERIFICATION.md:50` |
| B | CR84-WR-03 | 482c3fa490 | `.planning/phases/85-suite-precheck-code-fixes/85-VERIFICATION.md:51` |
| B | CR84-WR-04 | 482c3fa490 | `.planning/phases/85-suite-precheck-code-fixes/85-VERIFICATION.md:52` |
| B | CR84-WR-05 | 76a3b480e0 | `.planning/phases/85-suite-precheck-code-fixes/85-VERIFICATION.md:53` |
| B | CR84-WR-06 | 76a3b480e0 | `.planning/phases/85-suite-precheck-code-fixes/85-VERIFICATION.md:54` |
| B | CR84-WR-07 | 76a3b480e0 | `.planning/phases/85-suite-precheck-code-fixes/85-VERIFICATION.md:55` |
| B | CR84-IN-01 | 2cd2adc755 | `.planning/phases/85-suite-precheck-code-fixes/85-VERIFICATION.md:56` |
| B | CR84-IN-02 | aa25804fe3 | `.planning/phases/85-suite-precheck-code-fixes/85-VERIFICATION.md:57` |
| B | CR84-IN-03 | 482c3fa490 | `.planning/phases/85-suite-precheck-code-fixes/85-VERIFICATION.md:58` |
| B | CR84-IN-04 | d07c465c69 | `.planning/phases/85-suite-precheck-code-fixes/85-VERIFICATION.md:59` |
| B | CR84-IN-05 | 76a3b480e0,482c3fa490 | `.planning/phases/85-suite-precheck-code-fixes/85-VERIFICATION.md:60` |
| B | CR84G-IN-01 | 2cd2adc755 | `.planning/phases/85-suite-precheck-code-fixes/85-VERIFICATION.md:61` |
| B | CR84G2-WR-01 | 2cd2adc755 | `.planning/phases/85-suite-precheck-code-fixes/85-VERIFICATION.md:62` |
| B | CR84G2-WR-02 | 2cd2adc755 | `.planning/phases/85-suite-precheck-code-fixes/85-VERIFICATION.md:63` |
| B | CR84G2-WR-03 | d07c465c69,4c32b597ed | `.planning/phases/85-suite-precheck-code-fixes/85-VERIFICATION.md:64` |
| B | CR84G2-IN-01 | d07c465c69 | `.planning/phases/85-suite-precheck-code-fixes/85-VERIFICATION.md:65` |
| B | CR84G2-IN-02 | d07c465c69 | `.planning/phases/85-suite-precheck-code-fixes/85-VERIFICATION.md:66` |
| D | CR85-WR-01 | 28dfcb427b | `.planning/phases/85-suite-precheck-code-fixes/85-VERIFICATION.md:76` |
| D | CR85-WR-02 | 28dfcb427b | `.planning/phases/85-suite-precheck-code-fixes/85-VERIFICATION.md:77` |
| D | CR85-IN-01 | 28dfcb427b | `.planning/phases/85-suite-precheck-code-fixes/85-VERIFICATION.md:78` |
| D | CR85-IN-02 | 28dfcb427b | `.planning/phases/85-suite-precheck-code-fixes/85-VERIFICATION.md:79` |
| D | CR85-WR-03 | d5b0f19ab4 | `.planning/phases/85-suite-precheck-code-fixes/85-VERIFICATION.md:80` |
| D | CR85-WR-04 | b6746c6115 | `.planning/phases/85-suite-precheck-code-fixes/85-VERIFICATION.md:81` |

For every CHECK id, `CHECKTOUCH True`: a mapped commit touches each checker its evidence names (CR84-IN-05 needs both
76a3b480e0 for DEBT72 and 482c3fa490 for SIT84). SHARD3-CEILING carries `RUN`; 86-21 resolves it.

## Picks and rulings

- Ledger path `PH/86-FIXED-LEDGER.json` and its top-level keys `entries`, `ledger_kind` (`V72_P86_FIXED_LEDGER`),
  `schema_version` (1): agent pick (not a ruling), as named by the plan.
- Function-level TEST evidence expanded to every collected id: agent pick (not a ruling), as named by the plan.
- `RUN` as SHARD3-CEILING's commit-map value: agent pick (not a ruling), as named by the plan.
- Evidence choice where a source names more than one test: every test the source line names is entered (for example
  CR85-WR-04 takes both tests 85-10-SUMMARY.md:58 names, and D80-09 takes the eight tests 84-01-SUMMARY.md:69-76
  lists). The RED-first load-bearing legs of 85-02 (`test_the_missing_key_refusals_are_load_bearing`,
  `test_the_deep_consumption_guard_is_load_bearing`) are not entered for AUD71-6 / CR83-IN-01, because the source
  lines cited name the plant tests. This is an agent pick (not a ruling); 86-18 or the developer may widen it.
- CHECK evidence for checker plants (the 86-06 reading of CDEND-03 "test or check") is a ruling, not an agent pick:
  R86-P2-02 (1), selection "Confirm both (Recommended)", `PH/86-QR2A-RULING.md` bfff04dd66 (per R86-P2-10, W-B,
  `PH/86-R2C-RULINGS.md` e001044521).

## Task 3: gates

- CHECK86 `--self-test` EXIT=0 `SELF-TEST 151/151`; END72 `--self-test` EXIT=0 `SELF-TEST 106/106`; SIT86
  `--self-test` EXIT=0 `SELF-TEST 80/80`; byte pins re-read `PINS_SAME` (CHECK86, END72, SIT86, CHECK83, ENDCHK)
  (`$SP/86-17-gate-*.txt`).
- Credential sweep `test_no_real_credential_or_key_material_in_the_repository`: EXIT=0, `1 passed in 20.44s`.
- Recurrence test `tests/test_planning_record_frontmatter.py`: run after this commit (`$SP/86-17-post.txt`); its
  result is in the hand-back report, since this file cannot record a run that happens after its own commit.

## Deviations from Plan

1. **[Rule 2, strengthens T-86-192] `HOLDER` lines in `86-17-derive.py`.** For section B ids whose source line names a
   plant rather than a function, the script checks that the plant string sits inside the named function's body at
   HEAD. All six read True. No evidence changed.
2. **`FAIL` read as a line starting `FAIL`.** The CHECK86 and END72 self-test outputs contain `ok` lines whose
   labels hold the word `FAILED` (for example `ok watch node FAILED`). The derive script treats only lines starting
   with `FAIL` as a failure; there are none.
3. **SHARD3-CEILING commit-map source line** is this plan (`86-17-PLAN.md:110`), which names `RUN`, since no record
   names a fixing commit before the run.

No STOP rule fired. STATE.md, ROADMAP.md and REQUIREMENTS.md are untouched; no requirement is ticked.

## Self-Check: PASSED

- `86-FIXED-LEDGER.json` exists at C86-L 3075ca1a0a (`git log --diff-filter=A` count 1).
- Commits 3075ca1a0a and 37e54cf7ca present in `git log`.
