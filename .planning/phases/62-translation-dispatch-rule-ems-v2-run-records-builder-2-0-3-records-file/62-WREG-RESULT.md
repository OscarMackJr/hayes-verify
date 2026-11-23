# Phase 62 -- WREG-01 phase-end result

Written by script by the orchestrator (plan 62-05 Task 3). It rules on nothing.

## Comparison

```
$ ./.venv/Scripts/python.exe -B .planning/phases/62-translation-dispatch-rule-ems-v2-run-records-builder-2-0-3-records-file/62-WREG-COMPARE.py.txt --baseline .planning/phases/62-translation-dispatch-rule-ems-v2-run-records-builder-2-0-3-records-file/62-WREG-BASELINE-RUN.txt --phase-end .planning/phases/62-translation-dispatch-rule-ems-v2-run-records-builder-2-0-3-records-file/62-WREG-PHASE-END-RUN.txt
UNCOMPARED N PASSED=22
RUNS A B C
CHANGES 0
```

## Run N

- PYTEST_EXIT=0
- final: 22 passed in 2.09s

## WREG-01 git-level

- `git diff --quiet f46c390cc9ff84dcc0f3632525f55a8a33dd0f8c HEAD -- 'src/hayes_verify/aa4_*.py' 'src/hayes_verify/demo1a_*.py' 'src/hayes_verify/demo1b_*.py' 'src/hayes_verify/demo2_*.py' 'src/hayes_verify/demo3_*.py' src/hayes_verify/fixture_package_launcher.py schemas/aa4_sealed_run_record.schema.json docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json .gitignore` exit 0
- `git diff --quiet f46c390cc9ff84dcc0f3632525f55a8a33dd0f8c -- 'src/hayes_verify/aa4_*.py' 'src/hayes_verify/demo1a_*.py' 'src/hayes_verify/demo1b_*.py' 'src/hayes_verify/demo2_*.py' 'src/hayes_verify/demo3_*.py' src/hayes_verify/fixture_package_launcher.py schemas/aa4_sealed_run_record.schema.json docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json .gitignore` (working tree) exit 0
- run A lines for `tests/test_run_service_pins.py`:

```
PASSED tests/test_run_service_pins.py::test_the_pinned_set_is_enumerated_by_glob_and_is_not_vacuous
PASSED tests/test_run_service_pins.py::test_every_pinned_file_has_its_blob_at_the_v6_opening_commit
PASSED tests/test_run_service_pins.py::test_the_glob_set_equals_the_set_at_the_v6_opening_commit
PASSED tests/test_run_service_pins.py::test_a_planted_drift_is_reported
PASSED tests/test_run_service_pins.py::test_the_opening_commit_is_an_ancestor_of_head
PASSED tests/test_run_service_pins.py::test_the_crlf_allowlist_is_load_bearing
PASSED tests/test_run_service_pins.py::test_the_crlf_allowlist_is_the_seven_measured_paths
PASSED tests/test_run_service_pins.py::test_every_pinned_file_has_its_opening_blob_at_head
PASSED tests/test_run_service_pins.py::test_the_pin_file_holds_no_literal_blob_list_and_spawns_no_process
```

## D62-03 untouched

- `git diff --quiet f46c390cc9ff84dcc0f3632525f55a8a33dd0f8c HEAD -- docs/run_service/PINNED_APPLICABILITY_RECORDS.json src/hayes_verify/run_service_entry.py src/hayes_verify/run_service_request.py tests/test_run_service_applicability_pin.py src/hayes_verify/ems_v2_decision_reader.py` exit 0

## R62-02 node

- baseline: `PASSED tests/test_ems_v2_decision_reader_purity.py::test_no_other_src_module_names_the_decision_reader`
- phase end: `PASSED tests/test_ems_v2_decision_reader_purity.py::test_no_other_src_module_names_the_decision_reader`

## Dispatch check

```
$ ./.venv/Scripts/python.exe -B .planning/phases/62-translation-dispatch-rule-ems-v2-run-records-builder-2-0-3-records-file/62-DISPATCH-CHECK.py.txt --end HEAD
PLANS 5
PROBLEMS 0
EXIT=0
$ ./.venv/Scripts/python.exe -B .planning/phases/62-translation-dispatch-rule-ems-v2-run-records-builder-2-0-3-records-file/62-DISPATCH-CHECK.py.txt --end HEAD --self-test
ABSENT .planning/phases/62-translation-dispatch-rule-ems-v2-run-records-builder-2-0-3-records-file/62-06-PLAN.md .planning/phases/63.1-inserted/63.1-01-PLAN.md .planning/phases/63-x/63-RULINGS-PLAN.md
s1 D1.section armed disarmed restored
s2 D1.section armed disarmed restored
s3 D1.qline armed disarmed restored
s4 D1.qline armed disarmed restored
s5 D1.selline armed disarmed restored
s6 D1.label armed disarmed restored
s7 D1.bullet armed disarmed restored
s8 D1.question armed disarmed restored
s9 D1.question armed disarmed restored
s10 D1.selected armed disarmed restored
s11 D1.selected armed disarmed restored
s12 D1.desc armed disarmed restored
s13 D1.desc armed disarmed restored
s14 D1.pin armed disarmed restored
s15 D1.rev armed disarmed restored
s16 D1.blob armed disarmed restored
s17 D1.amend_block armed disarmed restored
s18 D1.amend_pin armed disarmed restored
s19 D1.amend_quote armed disarmed restored
s20 D1.amend_pin armed disarmed restored
s21 D2.scope armed disarmed restored
s22 D2.heading armed disarmed restored
s23 D2.seam armed disarmed restored
s24 D2.seam armed disarmed restored
s25 D2.glob armed disarmed restored
s26 D2.glob armed disarmed restored
s27 D2.glob armed disarmed restored
s28 D2.glob armed disarmed restored
s29 D2.manifest armed disarmed restored
s30 D2.base armed disarmed restored
s31 D2.stop armed disarmed restored
s32 D2.rulepath armed disarmed restored
s33 D2.agent armed disarmed restored
s34 D2.amend armed disarmed restored
s35 D2.amend armed disarmed restored
s36 D3.min armed disarmed restored
s37 D3.census armed disarmed restored
s38 D3.census armed disarmed restored
s39 D3.census armed disarmed restored
s40 D3.census armed disarmed restored
s41 D3.census armed disarmed restored
s42 D4.heading armed disarmed restored
s43 D4.fewer armed disarmed restored
s44 D4.extra armed disarmed restored
s45 D4.prefix armed disarmed restored
s46 D4.remainder armed disarmed restored
s47 D4.scripts armed disarmed restored
s48 D4.form armed disarmed restored
s49 D4.form armed disarmed restored
s50 D4.form armed disarmed restored
s51 D4.under armed disarmed restored
s52 D4.seam_absent armed disarmed restored
s53 D4.new_glob armed disarmed restored
s54 D4.new_glob armed disarmed restored
s55 D4.unknown armed disarmed restored
s56 D4.unknown armed disarmed restored
s57 D4.new armed disarmed restored
s58 D4.fmparse armed disarmed restored
s59 D4.fm armed disarmed restored
s60 D4.cite armed disarmed restored
s61 D5.mdrt armed disarmed restored
s62 D5.mdrt armed disarmed restored
s63 D5.new_glob armed disarmed restored
s64 D5.quiet armed disarmed restored
s65 D5.pinned armed disarmed restored
s66 D6.cr armed disarmed restored
s67 D7.parse armed disarmed restored
s68 D7.shape armed disarmed restored
s69 D7.removed armed disarmed restored
s70 D7.newrow armed disarmed restored
s71 D7.base_diff armed disarmed restored
s72 D7.object armed disarmed restored
s73 D7.rowline armed disarmed restored
s74 D7.lines armed disarmed restored
s75 D7.shard armed disarmed restored
s76 D7.sorted armed disarmed restored
s77 D7.facts armed disarmed restored
s78 D7.in_tree armed disarmed restored
s79 D7.add_commit armed disarmed restored
s80 D7.at_add armed disarmed restored
s81 D7.at_parent armed disarmed restored
s82 D8.noadd armed disarmed restored
s83 D8.baseline armed disarmed restored
s84 D9.existing armed disarmed restored
s85 D9.existing armed disarmed restored
s86 D9.new_glob armed disarmed restored
s87 D9.listed armed disarmed restored
s88 FAIL armed sids ['D9.at_add', 'D9.at_add'], expected ['D9.at_add']
s89 FAIL armed sids ['D9.at_mod', 'D9.at_mod'], expected ['D9.at_mod']
control-A OK sha256 e3fe58a6c18a242da390521da7ae3da1278b5cb9006833ea97b97273740134c7 indexes [43, 44]
control-B OK ems_v2 rows at base 7
census-control OK
COVERAGE OK sub-rules=69 mutated=68 unreachable=1
SELF-TEST 87/89
EXIT=1
$ git diff --name-status f46c390cc9ff84dcc0f3632525f55a8a33dd0f8c HEAD -- . ':(exclude).planning/'
A	docs/ems_v2/ems_v2_run_records_2_0_3.json
A	src/hayes_verify/ems_v2_run_records.py
M	tests/suite_shards.json
M	tests/test_ems_v2_decision_reader_purity.py
A	tests/test_ems_v2_run_records.py
A	tests/test_ems_v2_run_records_purity.py
```

HEAD for these commands is EV62-K (measured before this record was committed). The self-test prints
`SELF-TEST 87/89` (exit 1): strict cases s88 and s89 report their planted sid twice. Orchestrator reading, not a
ruling: both cases append an `A`/`M` line for `tests/test_ems_v2_run_records.py` / `tests/suite_shards.json`, paths
which since plans 62-03/62-04 are already in the BASE..HEAD diff, so the planted line duplicates a real one; at
62-01 (neither path in the diff) the same self-test printed `SELF-TEST 89/89`. The check itself prints
`PROBLEMS 0`. Not repaired in this plan; put to the developer separately (it is not a comparison finding).

## Findings for the developer

No outcome change against the baseline.
