# Phase 50 -- the R50-07 extra run (plan 50-08)

**Status.** An agent (the plan 50-08 executor) wrote this record on 2026-11-06. It rules on nothing.
It states one run and what the developer ruled about that run's result. **The run did not pass its
pre-registered rule.** `0 failed` was registered (`50-PREREGISTRATION-ADDENDUM.md` section C). The
run ended `2 failed, 1460 passed in 4797.60s (1:19:57)`. The developer ruled on those two failures
under R50-13 (quoted below). This record does not claim that the run passed.

Every line marked "agent reading, not a ruling" can be corrected.

## Ruling

R50-07, from `50-RULINGS-PLAN.md:87`:

**Option selected (verbatim):** "One extra background run (Recommended)"

R50-12, from `50-RULINGS-EXECUTE.md:87` (37 characters, sha256[:16] `401a443c33dcf3ce`):

**Option selected (verbatim):** "All 50, glob included (Recommended)"

R50-13, header "50-08 stop", from `50-RULINGS-EXECUTE.md:115`, committed alone at `71cf3f6aaf`:

**Option selected (verbatim):** "Add it as a measured home (Recommended)"

## Run

- Command (one background run, no timeout wrapper; the 50 paths come from the check's
  `--print-files`, in the order of the File list below):
  `./.venv/Scripts/python.exe -m pytest -q -rA --durations=25 -p tests.aa4_suite_netblock <the 50
  paths> > "$SP/r50-08-extra.txt" 2>&1`
- `P0`: `54805027d2`. `N0`: `268`. The last code commit of 50-07 is `e3bfb8a296`, and it equals
  `git log -1 --format=%h -- scripts tests src schemas` at `P0`.
- Start `2026-11-06T19:05:23Z`. End `2026-11-06T20:25:21Z`. The run was not cut off.
- Final summary line (verbatim): `2 failed, 1460 passed in 4797.60s (1:19:57)`
- Collected: 1462 (1460 passed and 2 failed). The AST floor is 812. Seconds: 4797.60.
- No ERROR line. No error or skipped count. 0 venv python processes before the launch and after
  the completion notice. Porcelain read 269 after the notice (`N0 + 1`, the uncommitted check).

### The two FAILED nodes

1. `tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record`,
   at `tests\test_demo1b_consumption_record.py:1207`. Assertion text (verbatim):
   `AssertionError: {'test_run_service_retained_gaps.py': ["(q) line 240: 'demo1b-riskmvp-' outside its measured homes"]}`
2. `tests/test_demo1b_consumption_record.py::test_the_binding_reach_sweep_fires_on_planted_sources`,
   at `tests\test_demo1b_consumption_record.py:1638`. Assertion text (verbatim):
   `AssertionError: demo1b-riskmvp-`, then `Extra items in the left set:` and
   `'tests/test_run_service_retained_gaps.py'`

None of the 13 kept expected failures is among them. The other 49 files had 0 FAILED nodes.

### A Phase 49 defect

Both failures flag `tests/test_run_service_retained_gaps.py:240`
(`/ "demo1b-riskmvp-42aa362c7698"`). `git blame` attributes that line to `094eed0d83`
(2026-11-05, plan 49-05, D49-09). Phase 49 closed verified without running this sweep. This is a
Phase 49 defect that the R50-07 run found. It is not a Phase 50 regression.

R50-13's option text also says the defect is "carried into Phase 49's record of debt". This
executor edits no completed phase's file (S4), so that entry is not made here. It is left to the
orchestrator.

### What R50-13 did

- `71cf3f6aaf` records R50-13, alone, in `50-RULINGS-EXECUTE.md`.
- `eeb2c5a295` is a one-line sweep edit, +1/-0, holding only `tests/test_demo1b_consumption_record.py`.
  It makes `tests/test_run_service_retained_gaps.py` a fourth home of the run-directory fragment
  `demo1b-riskmvp-` only.
- Before the fix, the orchestrator reproduced the result on that one file: `2 failed, 23 passed in
  38.18s` (`$SP/orch-repro-consumption.txt`).
- At `eeb2c5a295`, the orchestrator reran
  `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock
  tests/test_demo1b_consumption_record.py tests/test_run_service_retained_gaps.py`. The green rerun
  printed `45 passed in 56.31s`, with 0 FAILED and 0 ERROR lines (`$SP/orch-r50-13-green.txt`).
- The 50 files were not rerun (R50-13).

`$SP` is the executor's session scratchpad,
`C:\Users\OMack\AppData\Local\Temp\claude\C--temp-standars-hayes-verify\f94c4009-e147-462f-8f4a-cafd953e9b5c\scratchpad\50-08`.

### The 25 slowest durations (verbatim)

```
362.97s call     tests/test_demo0_summary_mutation_kills.py::test_every_declared_mutant_is_killed_by_its_named_control[M19-19]
356.84s call     tests/test_demo0_summary_mutation_kills.py::test_every_declared_mutant_is_killed_by_its_named_control[M19-21]
355.67s call     tests/test_demo0_summary_mutation_kills.py::test_every_declared_mutant_is_killed_by_its_named_control[M19-22]
353.24s call     tests/test_demo0_summary_mutation_kills.py::test_every_declared_mutant_is_killed_by_its_named_control[M19-24]
351.94s call     tests/test_demo0_summary_mutation_kills.py::test_every_declared_mutant_is_killed_by_its_named_control[M19-20]
349.50s call     tests/test_demo0_terminal_refusals.py::test_a_required_field_that_is_empty_is_refused_unless_emptiness_is_permitted[external_target_criteria-/candidates]
348.61s call     tests/test_demo0_terminal_refusals.py::test_a_required_field_that_is_null_is_refused_unless_null_is_permitted[authority_record-/ems/latest_tag]
346.50s call     tests/test_demo0_summary_mutation_kills.py::test_every_declared_mutant_is_killed_by_its_named_control[M19-33]
342.39s call     tests/test_demo0_summary_mutation_kills.py::test_every_declared_mutant_is_killed_by_its_named_control[M19-26]
341.30s call     tests/test_demo0_terminal_refusals.py::test_a_required_field_that_is_empty_is_refused_unless_emptiness_is_permitted[control_support_matrix-/derived_counts/demo_eligible_control_ids]
337.96s call     tests/test_demo0_summary_mutation_kills.py::test_every_declared_mutant_is_killed_by_its_named_control[M19-34]
88.11s setup    tests/test_demo3_fixture_run_seal.py::test_package_carries_no_clock_or_run_root_field
77.30s call     tests/test_demo0_control_support_matrix_mutation_kills.py::test_every_declared_mutant_is_killed_by_its_named_control
54.35s call     tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository
44.20s call     tests/test_demo0_control_support_matrix.py::test_candidate_isolation_holds
40.51s call     tests/test_demo0_execution_path_reconciliation_mutation_kills.py::test_every_declared_mutant_is_killed_by_its_named_control
39.29s call     tests/test_demo0_control_support_matrix.py::test_two_builds_are_identical
24.94s call     tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record
24.14s call     tests/test_demo0_runtime_gap_matrix.py::test_the_matrix_is_reproducible_and_deterministically_ordered
22.30s call     tests/test_demo0_execution_path_reconciliation.py::test_two_reconciliation_builds_are_identical
20.01s call     tests/test_demo0_execution_path_reconciliation.py::test_candidate_isolation_holds_for_the_conclusion_and_gap
19.91s call     tests/test_demo0_control_support_matrix.py::test_the_matrix_is_reproducible_from_its_named_entry_point
19.72s call     tests/test_demo0_runtime_gap_matrix.py::test_published_candidate_separation_is_not_vacuous
17.71s call     tests/test_demo0_authority_record.py::test_the_record_is_reproducible_from_its_named_entry_point
15.61s call     tests/test_demo0_component_reuse_matrix.py::test_the_matrix_is_reproducible_and_deterministically_ordered
```

### The check's outputs

`50-EXTRA-RUN-CHECK.py.txt --run "$SP/r50-08-extra.txt"` is the plan's registered rule. It
printed the per-file table (the same counts as § Per file), then these lines verbatim, and exited 1:

```
PROBLEM final summary line reports 2 failed
PROBLEM summary section line: FAILED tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record
PROBLEM summary section line: FAILED tests/test_demo1b_consumption_record.py::test_the_binding_reach_sweep_fires_on_planted_sources
RUN FAIL
PROBLEMS 3
```

`50-EXTRA-RUN-CHECK.py.txt --run-r50-13 "$SP/r50-08-extra.txt" "$SP/orch-r50-13-green.txt"`
applies the rule R50-13 authorizes and nothing more. It accepts 0 failed, or exactly the two R50-13
nodes, each with its assertion text, plus the cited green rerun. Any other failure, error or count
difference is still a problem. It printed the following and exited 0:

```
RUN PASS UNDER R50-13
PROBLEMS 0
```

`--self-test` prints `SELF-TEST 11/11`. The cases are:
- r1-r5, the plan's run rule;
- r6-r9, the R50-13 rule. Exactly the two nodes with their assertion text and a green rerun must
  pass. A third failed node, missing assertion text, or a rerun that is not green must each fail;
- m1-m2, the record rule.

With no argument, the check judges this record against `50-08-RUN-NODES.txt` and the rulings
files, and prints `PROBLEMS 0`.

## Per file

Each line holds the file, its PASSED and FAILED counts (from `50-08-RUN-NODES.txt`), and the run's
final summary line verbatim (R50-07: "Its summary line is cited per file").

- `tests/test_aa4_launcher_purity.py` PASSED 17 FAILED 0 -- `2 failed, 1460 passed in 4797.60s (1:19:57)`
- `tests/test_aa4_one_run_authorization_artifact.py` PASSED 8 FAILED 0 -- `2 failed, 1460 passed in 4797.60s (1:19:57)`
- `tests/test_aa4_run_record_sink.py` PASSED 23 FAILED 0 -- `2 failed, 1460 passed in 4797.60s (1:19:57)`
- `tests/test_aa4_suite_credential_sweep.py` PASSED 29 FAILED 0 -- `2 failed, 1460 passed in 4797.60s (1:19:57)`
- `tests/test_aa4_suite_offline.py` PASSED 28 FAILED 0 -- `2 failed, 1460 passed in 4797.60s (1:19:57)`
- `tests/test_d8_closure_records.py` PASSED 23 FAILED 0 -- `2 failed, 1460 passed in 4797.60s (1:19:57)`
- `tests/test_demo1a_profile_boundaries.py` PASSED 23 FAILED 0 -- `2 failed, 1460 passed in 4797.60s (1:19:57)`
- `tests/test_demo1b_consumption_record.py` PASSED 23 FAILED 2 -- `2 failed, 1460 passed in 4797.60s (1:19:57)`
- `tests/test_demo2_layer_confinement.py` PASSED 13 FAILED 0 -- `2 failed, 1460 passed in 4797.60s (1:19:57)`
- `tests/test_demo3_debt_closure_allowlist.py` PASSED 28 FAILED 0 -- `2 failed, 1460 passed in 4797.60s (1:19:57)`
- `tests/test_demo3_debt_pins.py` PASSED 18 FAILED 0 -- `2 failed, 1460 passed in 4797.60s (1:19:57)`
- `tests/test_demo3_debt_seam_and_schema.py` PASSED 10 FAILED 0 -- `2 failed, 1460 passed in 4797.60s (1:19:57)`
- `tests/test_demo3_fixture_run_seal.py` PASSED 23 FAILED 0 -- `2 failed, 1460 passed in 4797.60s (1:19:57)`
- `tests/test_demo3_run_request_endpoints.py` PASSED 14 FAILED 0 -- `2 failed, 1460 passed in 4797.60s (1:19:57)`
- `tests/test_demo3_run_request_gate.py` PASSED 31 FAILED 0 -- `2 failed, 1460 passed in 4797.60s (1:19:57)`
- `tests/test_demo3_run_request_hygiene.py` PASSED 15 FAILED 0 -- `2 failed, 1460 passed in 4797.60s (1:19:57)`
- `tests/test_demo3_run_request_packet.py` PASSED 18 FAILED 0 -- `2 failed, 1460 passed in 4797.60s (1:19:57)`
- `tests/test_demo3_seam_isolation.py` PASSED 13 FAILED 0 -- `2 failed, 1460 passed in 4797.60s (1:19:57)`
- `tests/test_lint_line_length_regression.py` PASSED 8 FAILED 0 -- `2 failed, 1460 passed in 4797.60s (1:19:57)`
- `tests/test_portfolio_purity.py` PASSED 10 FAILED 0 -- `2 failed, 1460 passed in 4797.60s (1:19:57)`
- `tests/test_stream_identity_authority.py` PASSED 24 FAILED 0 -- `2 failed, 1460 passed in 4797.60s (1:19:57)`
- `tests/test_demo0_authority_record.py` PASSED 30 FAILED 0 -- `2 failed, 1460 passed in 4797.60s (1:19:57)`
- `tests/test_demo0_authority_record_schema.py` PASSED 43 FAILED 0 -- `2 failed, 1460 passed in 4797.60s (1:19:57)`
- `tests/test_demo0_component_discovery.py` PASSED 13 FAILED 0 -- `2 failed, 1460 passed in 4797.60s (1:19:57)`
- `tests/test_demo0_component_reuse_matrix.py` PASSED 18 FAILED 0 -- `2 failed, 1460 passed in 4797.60s (1:19:57)`
- `tests/test_demo0_component_reuse_matrix_mutation_kills.py` PASSED 22 FAILED 0 -- `2 failed, 1460 passed in 4797.60s (1:19:57)`
- `tests/test_demo0_component_reuse_matrix_schema.py` PASSED 58 FAILED 0 -- `2 failed, 1460 passed in 4797.60s (1:19:57)`
- `tests/test_demo0_control_support_matrix.py` PASSED 46 FAILED 0 -- `2 failed, 1460 passed in 4797.60s (1:19:57)`
- `tests/test_demo0_control_support_matrix_mutation_kills.py` PASSED 13 FAILED 0 -- `2 failed, 1460 passed in 4797.60s (1:19:57)`
- `tests/test_demo0_control_support_matrix_schema.py` PASSED 107 FAILED 0 -- `2 failed, 1460 passed in 4797.60s (1:19:57)`
- `tests/test_demo0_execution_path_reconciliation.py` PASSED 34 FAILED 0 -- `2 failed, 1460 passed in 4797.60s (1:19:57)`
- `tests/test_demo0_execution_path_reconciliation_mutation_kills.py` PASSED 5 FAILED 0 -- `2 failed, 1460 passed in 4797.60s (1:19:57)`
- `tests/test_demo0_execution_path_reconciliation_schema.py` PASSED 119 FAILED 0 -- `2 failed, 1460 passed in 4797.60s (1:19:57)`
- `tests/test_demo0_external_target_criteria.py` PASSED 14 FAILED 0 -- `2 failed, 1460 passed in 4797.60s (1:19:57)`
- `tests/test_demo0_external_target_criteria_schema.py` PASSED 29 FAILED 0 -- `2 failed, 1460 passed in 4797.60s (1:19:57)`
- `tests/test_demo0_git_reader.py` PASSED 26 FAILED 0 -- `2 failed, 1460 passed in 4797.60s (1:19:57)`
- `tests/test_demo0_phase_governance.py` PASSED 12 FAILED 0 -- `2 failed, 1460 passed in 4797.60s (1:19:57)`
- `tests/test_demo0_population_gate.py` PASSED 17 FAILED 0 -- `2 failed, 1460 passed in 4797.60s (1:19:57)`
- `tests/test_demo0_population_gate_mutation_kills.py` PASSED 20 FAILED 0 -- `2 failed, 1460 passed in 4797.60s (1:19:57)`
- `tests/test_demo0_report.py` PASSED 35 FAILED 0 -- `2 failed, 1460 passed in 4797.60s (1:19:57)`
- `tests/test_demo0_review_dispositions.py` PASSED 17 FAILED 0 -- `2 failed, 1460 passed in 4797.60s (1:19:57)`
- `tests/test_demo0_runtime_gap_matrix.py` PASSED 33 FAILED 0 -- `2 failed, 1460 passed in 4797.60s (1:19:57)`
- `tests/test_demo0_runtime_gap_matrix_mutation_kills.py` PASSED 25 FAILED 0 -- `2 failed, 1460 passed in 4797.60s (1:19:57)`
- `tests/test_demo0_runtime_gap_matrix_schema.py` PASSED 65 FAILED 0 -- `2 failed, 1460 passed in 4797.60s (1:19:57)`
- `tests/test_demo0_source_classifier.py` PASSED 30 FAILED 0 -- `2 failed, 1460 passed in 4797.60s (1:19:57)`
- `tests/test_demo0_suite_baseline_survival.py` PASSED 3 FAILED 0 -- `2 failed, 1460 passed in 4797.60s (1:19:57)`
- `tests/test_demo0_summary_mutation_kills.py` PASSED 46 FAILED 0 -- `2 failed, 1460 passed in 4797.60s (1:19:57)`
- `tests/test_demo0_summary_schema.py` PASSED 37 FAILED 0 -- `2 failed, 1460 passed in 4797.60s (1:19:57)`
- `tests/test_demo0_terminal_gate_no_ruling.py` PASSED 8 FAILED 0 -- `2 failed, 1460 passed in 4797.60s (1:19:57)`
- `tests/test_demo0_terminal_refusals.py` PASSED 136 FAILED 0 -- `2 failed, 1460 passed in 4797.60s (1:19:57)`

Agent reading, not a ruling: for `tests/test_demo1b_consumption_record.py`, this run's 23 PASSED
nodes are fresh evidence, and its 2 FAILED nodes are not. Pass evidence for those two nodes comes
only from the orchestrator's green rerun at `eeb2c5a295` (`45 passed in 56.31s`), which ran after
the sweep edit and covers that file and `tests/test_run_service_retained_gaps.py`.

## File list

The developer ruled the list under R50-12: "All 50, glob included (Recommended)"
(`50-RULINGS-EXECUTE.md:87`). The check's `files()` builds it.

The 21 explicit files (`50-PREREGISTRATION-ADDENDUM.md` section C):
`tests/test_aa4_launcher_purity.py`, `tests/test_aa4_one_run_authorization_artifact.py`,
`tests/test_aa4_run_record_sink.py`, `tests/test_aa4_suite_credential_sweep.py`,
`tests/test_aa4_suite_offline.py`, `tests/test_d8_closure_records.py`,
`tests/test_demo1a_profile_boundaries.py`, `tests/test_demo1b_consumption_record.py`,
`tests/test_demo2_layer_confinement.py`, `tests/test_demo3_debt_closure_allowlist.py`,
`tests/test_demo3_debt_pins.py`, `tests/test_demo3_debt_seam_and_schema.py`,
`tests/test_demo3_fixture_run_seal.py`, `tests/test_demo3_run_request_endpoints.py`,
`tests/test_demo3_run_request_gate.py`, `tests/test_demo3_run_request_hygiene.py`,
`tests/test_demo3_run_request_packet.py`, `tests/test_demo3_seam_isolation.py`,
`tests/test_lint_line_length_regression.py`, `tests/test_portfolio_purity.py`,
`tests/test_stream_identity_authority.py`.

The 29 glob files: `git ls-files 'tests/test_demo0_*.py'`, less the two gate files
`tests/test_demo0_summary.py` and `tests/test_demo0_terminal_determinism.py`, sorted:
`tests/test_demo0_authority_record.py`, `tests/test_demo0_authority_record_schema.py`,
`tests/test_demo0_component_discovery.py`, `tests/test_demo0_component_reuse_matrix.py`,
`tests/test_demo0_component_reuse_matrix_mutation_kills.py`,
`tests/test_demo0_component_reuse_matrix_schema.py`, `tests/test_demo0_control_support_matrix.py`,
`tests/test_demo0_control_support_matrix_mutation_kills.py`,
`tests/test_demo0_control_support_matrix_schema.py`,
`tests/test_demo0_execution_path_reconciliation.py`,
`tests/test_demo0_execution_path_reconciliation_mutation_kills.py`,
`tests/test_demo0_execution_path_reconciliation_schema.py`,
`tests/test_demo0_external_target_criteria.py`, `tests/test_demo0_external_target_criteria_schema.py`,
`tests/test_demo0_git_reader.py`, `tests/test_demo0_phase_governance.py`,
`tests/test_demo0_population_gate.py`, `tests/test_demo0_population_gate_mutation_kills.py`,
`tests/test_demo0_report.py`, `tests/test_demo0_review_dispositions.py`,
`tests/test_demo0_runtime_gap_matrix.py`, `tests/test_demo0_runtime_gap_matrix_mutation_kills.py`,
`tests/test_demo0_runtime_gap_matrix_schema.py`, `tests/test_demo0_source_classifier.py`,
`tests/test_demo0_suite_baseline_survival.py`, `tests/test_demo0_summary_mutation_kills.py`,
`tests/test_demo0_summary_schema.py`, `tests/test_demo0_terminal_gate_no_ruling.py`,
`tests/test_demo0_terminal_refusals.py`.
