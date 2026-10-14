---
phase: 40-six-shard-governed-suite
plan: 05
subsystem: suite-sharding
tags: [shards, manifest, governance, pinned-nodes]
requires: ["40-04", "R40 c9efeddc2761a241fb669a3c3b95a364d1ff3bcb", "40-RUN-PREREGISTRATION.md at 194c206dae"]
provides: ["six-shard manifest, unmeasured", "40-ASSIGNMENT-WEIGHTS.json", "re-keyed nodes E1-E5a"]
affects: ["tests/suite_shards.json", "tests/test_suite_shard_partition.py", "tests/test_demo3_debt_pins.py", "tests/test_demo3_debt_suite_measurement.py"]
tech-stack:
  added: []
  patterns: ["longest-first assignment from junit plus estimates", "blob-pinned manifest read at RUN_COMMIT"]
key-files:
  created: [".planning/phases/40-six-shard-governed-suite/40-ASSIGNMENT-WEIGHTS.json"]
  modified: ["tests/suite_shards.json", "tests/test_suite_shard_partition.py", "tests/test_demo3_debt_pins.py", "tests/test_demo3_debt_suite_measurement.py"]
decisions: []
metrics:
  completed: 2026-10-14
  tasks: 3
  files: 5
---

# Phase 40 Plan 05: Six-shard manifest and the re-keyed pinned nodes Summary

`tests/suite_shards.json` is now the six-way longest-first assignment of 244 files from the three
Phase 39 close-run junit files plus the four committed estimates, `measured: false`, equal to the
orchestrator's pre-registered loads, counts and placements; the five signed nodes and the new
helper `manifest_at` landed with it in one commit, `c4480549e7`.

## Gate on the ruling

```
MISSING [] []
```
Exit 0. `40-RUN-PREREGISTRATION.md` is tracked; `git show --name-status 194c206dae` lists only
`A .planning/phases/40-six-shard-governed-suite/40-RUN-PREREGISTRATION.md`. N0 = 266 at HEAD
`194c206dae`.

## Task 1: assignment

Backups taken to the scratchpad, sha256 equal to the working files before editing:
`suite_shards.json` 8dd9d44f…6a88, `test_suite_shard_partition.py` e9ece553…4e53,
`test_demo3_debt_pins.py` 96156e44…96be, `test_demo3_debt_suite_measurement.py` 51599c2f…24be.
The weights file did not exist before the run.

`assign` output (no `REFUSED` line, exit 0):
```
shard-1 predicted seconds 2862.69 files 1
shard-2 predicted seconds 2698.95 files 47
shard-3 predicted seconds 2698.95 files 48
shard-4 predicted seconds 2698.95 files 49
shard-5 predicted seconds 2698.95 files 50
shard-6 predicted seconds 2698.95 files 49
largest file seconds 2862.69
```

Verify part 2 (exit 0):
```
(['shard-1', 'shard-2', 'shard-3', 'shard-4', 'shard-5', 'shard-6'], False, [], True, True, ['estimate', 'junit'])
```

Verify part 3, the pre-registration assertion (exit 0). Registered (line 1) and written (line 2)
side by side:
```
[('shard-1', '2862.69', '1'), ('shard-2', '2698.95', '47'), ('shard-3', '2698.95', '48'), ('shard-4', '2698.95', '49'), ('shard-5', '2698.95', '50'), ('shard-6', '2698.95', '49')]
[('shard-1', '2862.69', '1'), ('shard-2', '2698.95', '47'), ('shard-3', '2698.95', '48'), ('shard-4', '2698.95', '49'), ('shard-5', '2698.95', '50'), ('shard-6', '2698.95', '49')]
10 []
```

| Shard | Registered load / files | Written load / files |
|-------|-------------------------|----------------------|
| shard-1 | 2862.69 / 1 | 2862.69 / 1 |
| shard-2 | 2698.95 / 47 | 2698.95 / 47 |
| shard-3 | 2698.95 / 48 | 2698.95 / 48 |
| shard-4 | 2698.95 / 49 | 2698.95 / 49 |
| shard-5 | 2698.95 / 50 | 2698.95 / 50 |
| shard-6 | 2698.95 / 49 | 2698.95 / 49 |

All 10 `PLACE` lines on their registered shard.

Estimated and timed-at-0.0 files:
```
['tests/test_demo3_debt_suite_measurement.py', 'tests/test_suite_shard_completeness.py', 'tests/test_suite_shard_signed_list.py', 'tests/test_suite_shard_six_tools.py'] ['tests/test_branch_rationale_consistency.py', 'tests/test_github_api_invocation.py']
```

Manifest bytes: `git ls-files --eol tests/suite_shards.json` gave `i/lf w/lf`; bytes equal
`json.dumps(parsed, indent=2, ensure_ascii=True)` plus one LF: `True`. Weights file: 0 CR bytes,
trailing LF, longest line 71.

## Task 2: the edits E1, E2, E3, E4, E5, E5a

Verify (exit 0):
```
{'tests/test_suite_shard_partition.py': ['SHARD_NAMES', 'manifest_shape_problems', 'test_the_manifest_has_the_pinned_shape_and_three_shards'], 'tests/test_demo3_debt_pins.py': ['test_the_manifest_recorded_figures_equal_the_base_blob'], 'tests/test_demo3_debt_suite_measurement.py': ['manifest_at', 'test_the_measurement_record_holds_the_close_run_figures']}
```

- `git diff --numstat`: pins `0	3`; measurement `7	2` (2 changed lines plus 5 helper lines
  including its two blank separator lines); partition `9	9`.
- `def test_` counts, working tree vs HEAD: partition 11/11, pins 11/11, measurement 13/13.
- `CEILING_SECONDS = 3600` at line 30, one line; `4995` count 1 vs 1 at HEAD.
- `ruff check` on the three files: `All checks passed!`.
- 0 CR bytes in each file; longest line 100 columns in each (at the limit, not over).
- The helper has a one-line docstring of its own, like its neighbour `manifest_files_at`. No
  existing docstring or comment changed.

## Task 3: the commit and the runs

Pre-commit, partition file alone: `11 passed in 1.67s`.

Commit `c4480549e7` "feat(40-05): six-shard manifest with the re-keyed pinned nodes (E1-E5a, M1)";
`git show --name-status --format= HEAD`:
```
A	.planning/phases/40-six-shard-governed-suite/40-ASSIGNMENT-WEIGHTS.json
M	tests/suite_shards.json
M	tests/test_demo3_debt_pins.py
M	tests/test_demo3_debt_suite_measurement.py
M	tests/test_suite_shard_partition.py
```
`git ls-files --eol` shows `i/lf w/lf` for all five paths. Porcelain after the commit: 266.

Run (a), the seven files: `139 passed in 240.20s (0:04:00)`. It includes, all PASSED:
`test_the_manifest_has_the_pinned_shape_and_three_shards`,
`test_every_test_file_is_assigned_to_exactly_one_shard`,
`test_the_partition_check_fires_on_an_unassigned_and_a_doubly_assigned_file`,
`test_the_manifest_untracked_files_are_pinned`, `test_closed_rows_name_existing_test_nodes`.

Run (b), the sweeps of 40-01 Task 2 (b) plus the two phase-27 governance nodes:
`14 passed in 61.45s (0:01:01)`.

Acceptance:
- Untracked Wave 2D files in the manifest: `13`.
- `git diff --quiet HEAD -- <SUITE-MEASURE-PHASE-39.json, 39-DISPOSITION.md, phase 38 dir, pyproject.toml>`: `EXIT=0`.
- Template rule 9: porcelain `266`; `git diff --quiet -- pyproject.toml src schemas contracts .gitignore`: `EXIT=0`; conftest/`__init__` listing: `0`.
- The B2/B3 criterion (`test_every_touched_pre_existing_file_and_node_is_on_the_signed_list`) does
  not apply. D1 was ruled B1 (40-03-SUMMARY.md: plan 40-08 Task 3 writes the bound file), and no
  test of that name exists in the tree.

Outputs: `C:/temp/standars/hayes-verify-run40-outputs/40-05/{pre-commit-partition,run-a,run-b}.txt`.

## Deviations from Plan

None in what changed. One process note: the first attempt of the scratch edit script stopped
before writing anything, because its pattern `(_manifest(False, [([], None, 5.0)] * 3, None))`
also matched a line in the ceiling test (line 415). The script asserts each pattern's count
before it writes, so no file was touched. The patterns were then anchored on
`manifest_shape_problems(` and applied. The ceiling and partition-fire plants are unchanged.

## Known Stubs

None.

## Self-Check: PASSED

- FOUND: tests/suite_shards.json (six shards), .planning/phases/40-six-shard-governed-suite/40-ASSIGNMENT-WEIGHTS.json
- FOUND: commit c4480549e7
