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

## 33-01 Task 3

Backups in the scratchpad before disarming; committed files, so each restore was checked by sha256
and by `git diff --quiet` (EXIT=0 after every restore). Each run was one node id, one process, with
the porcelain count at N0 plus one (the one disarmed tracked file) before it.
scripts/suite_shard_tools.py sha256 before and after every RED:
f74a682cae3c35fb562d626da6fa27ccbb413f73f3f8a42e5915d221456ec292.
.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md sha256 before and after RED 11:
1c72e0a0433cc288a2d7ec26a663d9bf7b19de9159d778f1ba6a68687e2acfa4.

- RED 7, test_the_run_comparison_reports_a_missing_an_extra_and_a_moved_node_id. Disarm: compare
  returns []. Failing line: `assert any("missing" in p for p in compare(base, [shard_a, dropped],
  (f1,)))` -> `AssertionError: assert False`. Summary: `1 failed in 0.10s`.
- RED 8, test_the_summary_parser_refuses_a_cut_off_run_and_an_unparseable_line. Disarm: the raise on
  a missing final summary line replaced by a return. Failing line: `assert _raises(parse, cut_off)`
  -> `AssertionError: assert False`. Summary: `1 failed in 0.15s`.
- RED 9, test_the_collection_partition_check_reports_an_overlap_and_a_gap. Disarm:
  collection_partition_problems returns []. Failing line: `assert check(whole, [[whole[0],
  whole[1]], [whole[1], whole[2]]]) != []` -> `AssertionError: assert [] != []`. Summary:
  `1 failed in 0.11s`.
- RED 10, test_the_assignment_is_longest_first_with_a_path_tie_break. Disarm: assign sorts ascending
  by seconds. Failing line: `assert shards == expected`; `At index 0 diff: ['tests/test_c.py',
  'tests/test_f.py'] != ['tests/test_a.py', 'tests/test_f.py']`. Summary: `1 failed in 0.25s`.
- RED 11, test_the_documented_shard_commands_use_the_bound_interpreter_and_no_selection_flags.
  Planted violation: the token `-k` and a value inserted into the fenced shard-1 command of the
  procedure. Failing line: `assert command_problems(procedure) == []`; left held
  `token outside the allowlist: -k` and `token outside the allowlist: slow`. Summary:
  `1 failed in 0.11s`.

GREEN after the last restore: `11 passed in 1.09s`; porcelain count 265 (equals N0).
The plan's blanket command `git diff --quiet -- scripts tests .planning/suite-runtime` printed
EXIT=1 because three tracked Wave 2D files under scripts/ (two .ps1 and
build_priority2_remaining_backlog.py) were already modified at dispatch (they are in the first
status snapshot and in N0). Scoped to the files this plan touches, `git diff --quiet --
scripts/suite_shard_tools.py tests/test_suite_shard_partition.py tests/suite_shards.json
.planning/suite-runtime` printed EXIT=0, so nothing is left disarmed.
