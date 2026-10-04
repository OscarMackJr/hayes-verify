# Phase 33 RED and GREEN observations (append-only)

## 33-01 Task 1

N0 = 265

Tool functions in scripts/suite_shard_tools.py: assign, file_seconds_from_xml, parse_run_output,
compare, collection_partition_problems, KNOWN_FAILED_IDS (nine ids), RunOutputError, main.

GREEN observations:
- Task verify one-liner (assign tie-break, nine ids, parse refusal): printed `ok`.
- `ruff check scripts/suite_shard_tools.py`: `All checks passed!` (after two PLC0206 findings in the
  first draft were fixed in the same file before commit).
- Lines over 100 columns in the script: `LONG []`.
- Doc greps: base-temp flag token count 0 in both documents; bare-interpreter count 0 in both
  documents; fenced commands containing `-m pytest` in the procedure: 4 lines.

## 33-01 Task 2

Files backed up to the scratchpad before disarming (uncommitted, so sha256 only):
tests/test_suite_shard_partition.py sha256 before and after every RED:
e9ece5536dc3e250ec43f431470fe9698a65a40ff50a434d4596919560cc4e53 (matched after each restore).
tests/suite_shards.json sha256 before and after RED 2:
ab1f55cffd12e57b3ec4ac7be3e71192666c12278f278e8d4563a963f51efbab (matched after restore).
Each run is one node id, one process, N0 plus two uncommitted new files (267) before it.

- RED 1, test_the_manifest_has_the_pinned_shape_and_three_shards. Disarm: manifest_shape_problems
  returns []. Failing line: `assert manifest_shape_problems(extra_top) != []` ->
  `AssertionError: assert [] != []`. Summary: `1 failed in 0.13s`.
- RED 2, test_every_test_file_is_assigned_to_exactly_one_shard. Planted violation: the first file of
  shard-1 deleted from the manifest by hand. Failing line: `assert partition_problems(manifest, disk)
  == []`; left contained `tests/test_aa4_ctrl039_target_binding_schema.py is on disk but unassigned`.
  Summary: `1 failed in 0.16s`.
- RED 3a, test_the_partition_check_fires_on_an_unassigned_and_a_doubly_assigned_file. Disarm:
  partition_problems returns []. Failing line: `assert partition_problems(unassigned, {a, b, c})
  != []`. Summary: `1 failed in 0.15s`.
- RED 3b, same test. Disarm: only the in-shard repeat check replaced by a constant false. Failing
  line: `assert partition_problems(repeated, {a, b, c}) != []`. Summary: `1 failed in 0.14s`.
- RED 4, test_the_discovery_rule_matches_the_pytest_configuration. Disarm: the walk stops descending
  (dirnames emptied). Failing line: `assert discover_test_files(tmp_path) == expected`; the nested
  file `tests/sub/deeper/test_nested.py` was missing from the result. Summary: `1 failed in 0.16s`.
- RED 5, test_the_recorded_collected_counts_sum_and_clear_the_ast_floor. Disarm: the floor
  comparison replaced by a constant false. Failing line: `assert count_problems(good, [5, 21, 5])
  != []`. Summary: `1 failed in 0.77s`.
- RED 6, test_every_measured_shard_is_under_the_sixty_minute_ceiling. Disarm: `<` changed to `<=`
  against 3600. Failing line: `assert ceiling_problems(_manifest(True, [([], 1, 3600.0)] * 3, 3))
  != []`. Summary: `1 failed in 0.27s`.

GREEN after the last restore: `11 passed in 0.87s`; collect-only: `11 tests collected in 0.06s`;
`ruff check tests/test_suite_shard_partition.py`: `All checks passed!`; porcelain count 267 (N0
plus the test file and the manifest, both about to be committed). Provisional manifest: 179 files
split 60 / 60 / 59 by sorted position modulo 3, measured false, all numbers null.
