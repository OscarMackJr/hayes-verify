---
phase: 39-address-tech-debt-33-38
plan: 12
subsystem: testing
tags: [suite-measurement, shards, disposition, TD-03]
requires: [39-11]
provides:
  - .planning/suite-runtime/SUITE-MEASURE-PHASE-39.json
  - tests/test_demo3_debt_suite_measurement.py
key-files:
  created:
    - .planning/suite-runtime/SUITE-MEASURE-PHASE-39.json
    - tests/test_demo3_debt_suite_measurement.py
  modified:
    - tests/suite_shards.json
    - .planning/phases/39-address-tech-debt-33-38/39-DISPOSITION.md
metrics:
  completed: 2026-10-13
---

# Phase 39 Plan 12: Close-run measurement record Summary

The Phase 39 close run's per-shard figures are in a sibling record built by code from the run's
three output files and bound to run commit d0667e2278268d5721d66490372c3da5a63e0a42; a test file
judges it; four disposition rows read closed. One commit: 948c550faa21e3a42f43f01661277cba7985c4fc.

## Inputs, as read from the files

N0 was 265. RUN_COMMIT is in HEAD's history (rev-list count 1); `git diff --quiet d0667e2278 HEAD
-- src tests docs` exited 0 before anything was written. Collection check: whole 7141, shards
2138, 2214, 2789, PROBLEMS 0.

| Shard | collected | passed | failed | skipped | seconds | output sha256 |
|-------|-----------|--------|--------|---------|---------|---------------|
| shard-1 | 2138 | 2133 | 5 | 0 | 5959.28 | 2e6fa8f38c46c6b23336b22bd7e485b4750a8a16aab2346cc2f677d23057dab1 |
| shard-2 | 2214 | 2211 | 2 | 1 | 5070.82 | 8f0ca260903377682d23f9a643ec0c98f83fd27f9ab1d4d3ae75f6a72297dc00 |
| shard-3 | 2789 | 2785 | 4 | 0 | 5269.63 | 22bd40b570e53989e570c370747f126d1d90e78c5156c646528a7236ae438ed1 |

`summarize --run` printed `{"counts": {"failed": 5, "passed": 2133, ...}, "seconds": 5959.28}`,
`{"failed": 2, "passed": 2211, "skipped": 1, ...}, 5070.82` and `{"failed": 4, "passed": 2785,
...}, 5269.63`. Every figure equals the dispatch prompt's. All three shards are over 3600 s and
under 7200 s; `shards_over_resharding_threshold` is `["shard-1", "shard-2", "shard-3"]`. That is
reported, not failed; re-sharding is the developer's decision.

Failed ids as parsed: eleven, equal to the nine KNOWN_FAILED_IDS plus the two S13
terminal-determinism ids. None outside them.

## Manifest

One line added to shards[2].files (`tests/test_demo3_debt_suite_measurement.py`, after the
security_rows row); 1 added, 0 removed; recorded figures (4995; 1985, 1443, 1567; seconds) equal
the base blob's. The 13 untracked manifest files measured by `reader.walk_blobs` at HEAD are:
test_dependency_supply_chain_family, test_documentation_governance_family, test_evaluator_registry,
test_github_branch_policy_family, test_github_security_monitoring_family,
test_github_workflow_ci_ctrl030_ctrl039, test_github_workflow_ci_family,
test_release_integrity_family, test_repository_filesystem_ctrl011_ctrl017,
test_repository_filesystem_family, test_repository_filesystem_registry_promotion,
test_test_quality_ctrl026_ctrl032_ctrl060, test_test_quality_family. 39-RESEARCH.md Q9 gives the
count (13) but not the names; the names are all Wave 2D and none was staged.

## Disposition

Rows TD33-01, TD33-02, TD33-04a, TDMS-01c: closed, check, each naming full-spelled
`tests/test_demo3_debt_suite_measurement.py::<name>` nodes it did not name while open, the record
path and RUN_COMMIT in full. Their four carried-forward items were removed. Appended line:
`Tally after plan 39-12: 15 closed, 36 ruled, 5 NOT YET RULED (5 routed to a checkpoint group, 0 to
the close run).` (counted by script from the rewritten record, 56 rows). Numstat 5 added, 8
removed. Every problems function of both record test files returned `[]` over the rewritten record
before the commit.

## Tests

New: test_the_measurement_record_holds_the_close_run_figures,
test_every_measured_shard_is_inside_the_two_hour_limit,
test_shards_over_the_resharding_threshold_are_reported_not_failed,
test_a_planted_over_limit_shard_is_refused[over_limit|zero_seconds|missing_shard|
collected_mismatch|dropped_key], test_the_measured_run_commit_is_in_history,
test_the_run_failures_are_only_the_known_ids, test_the_manifest_untracked_files_are_pinned,
test_a_planted_tracked_or_extra_file_moves_the_untracked_set[a_pinned_file_gains_tracking|
the_manifest_gains_an_untracked_file]. Each control asserts a specific message.

Runs (all `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock`):
- before the commit, the 7 non-commit-dependent new nodes: `12 passed in 0.55s`
- after the commit, new file + records + checkpoint files: `155 passed in 129.89s (0:02:09)`
- partition, line-length regression, consumption-record sweep node, reader-callers, pins:
  `50 passed in 46.80s`
- credential sweep, key-material node, layer hygiene, seam isolation, module surface:
  `61 passed in 7.35s`

## Deviations from Plan

None - plan executed as written. Two process notes: ruff's `ISC004` required parenthesising the
two S13 string constants, and `ruff format` was run on the new file only. The first disposition
script run stopped on an assertion (it matched a map-table row) before writing; the file was
unchanged and the script was corrected to act only inside `## Dispositions`.

## Remains the orchestrator's

The re-audit to a new file with the comparison command from 39-08, the TD ticks with
derivations, and every STATE/ROADMAP/REQUIREMENTS write. Not run by this plan: any shard, the
full suite, collection, `tests/test_demo0_*.py`.

## Self-Check: PASSED

Commit 948c550faa exists; `git show --name-status --format= HEAD` lists the four paths only;
porcelain count 265 after the commit.
