# Phase 40 — Run Pre-Registration (orchestrator, before plan 40-05 dispatch)

Registered 2026-10-14 by the orchestrator in the main session, at HEAD `4a7f9943ba` (after plan
40-04), before plan 40-05 was dispatched. The figures below come from the orchestrator's own
scratch script, which parses the three Phase 39 close-run junit files and the committed estimates
with its own code and does its own longest-first assignment; it does not call the tool's
`merged_junit`, `weigh` or `assign`. It is independent in code, not in arithmetic: it follows the
rules of § Arithmetic, which are the tool's own. The one value read from the tool is the data
constant `EXPECTED_FAILED_IDS`, to know which files hold an expected failed id.

These are predictions registered before the tool writes the manifest. Plan 40-05 Task 1's
pre-registration assertion compares the `LOAD` and `PLACE` lines below with the manifest and the
weights record the tool writes; any difference is a stop, and this file is not edited to match.

## Inputs

- File set: every file listed in `tests/suite_shards.json` at `4a7f9943ba`: 244 files.
- Junit: `C:\temp\standars\hayes-verify-run39-close-outputs\shard-1.xml`, `shard-2.xml`,
  `shard-3.xml` (the Phase 39 close run at `d0667e2278`), read where they are, not copied in.
- Estimates: `tests/suite_estimates.json` at `4a7f9943ba`, four entries.
- Timed (at least one testcase, D40-11): 240 files. Estimated: 4 files,
  `tests/test_demo3_debt_suite_measurement.py`, `tests/test_suite_shard_completeness.py`,
  `tests/test_suite_shard_signed_list.py`, `tests/test_suite_shard_six_tools.py`.
- Timed at 0.0 s: `tests/test_branch_rationale_consistency.py`, `tests/test_github_api_invocation.py`.

## Arithmetic

- A file's junit seconds are the sum of its testcases' `time` values as Python floats, added in
  document order from `0.0` within each junit file; the three per-file sums are then added in the
  order shard-1, shard-2, shard-3 from `0.0`.
- A file with at least one testcase in the three files is timed (D40-11) and its weight is
  `round(seconds, 3)`; an untimed file's weight is `round(estimate, 3)`; Python's built-in `round`
  to three decimals, applied once per file before any sorting.
- The order is by `(-weight, path)` over those rounded weights; each file goes to the shard with the
  lowest `(load, index)`; a load is the plain float sum of the rounded weights in assignment order
  and is never rounded while assigning.
- A registered load is, for each shard, the float sum of its files' rounded weights added in path
  order from zero and printed to two decimals.

## Registered loads and file counts

LOAD shard-1 2862.69 FILES 1
LOAD shard-2 2698.95 FILES 47
LOAD shard-3 2698.95 FILES 48
LOAD shard-4 2698.95 FILES 49
LOAD shard-5 2698.95 FILES 50
LOAD shard-6 2698.95 FILES 49

Total files 244. Largest single weight 2862.686 s (`tests/test_demo0_summary_mutation_kills.py`,
alone on shard-1).

## Registered placements

The five named files, and every file that holds one of the eleven expected failed ids
(`EXPECTED_FAILED_IDS`; seven files):

PLACE tests/test_aa4_suite_credential_sweep.py shard-4
PLACE tests/test_demo0_summary_mutation_kills.py shard-1
PLACE tests/test_demo0_terminal_determinism.py shard-3
PLACE tests/test_demo1a_certification_gate_record.py shard-3
PLACE tests/test_demo1a_certification_replay.py shard-6
PLACE tests/test_demo1a_readonly_proof.py shard-3
PLACE tests/test_demo1a_reconciliation.py shard-5
PLACE tests/test_governance_coverage_phase_fourteen_checkpoint.py shard-4
PLACE tests/test_governance_gate_mutation_kills.py shard-4
PLACE tests/test_lint_line_length_regression.py shard-3

## Run order

`shard-6, shard-3, shard-1, shard-5, shard-2, shard-4`. The orchestrator's choice, disclosed, not a
developer ruling; it differs from the Phase 39 order.

## Wall time

Predicted at load plus about 18 s per shard: about 2881 s for shard-1 and about 2717 s for each
of the others. This is a prediction, not a gate. RESEARCH.md's trial figures (2862.69 and five
times 2684.96; counts 1, 46, 47, 49, 50, 48) predate the Phase 40 files and are not the
registered figures. The three files under-counted by D40-11 are weighed at their close-run junit
time as measured; the six-shard run settles the real figure.
