# 51-SUITE-MISMATCH -- governed six-shard run at F (51-09 Task 3, D51-06)

**Status:** written by the orchestrator from saved tool output (no output retyped); it rules on nothing.

**Run commit F:** bd406f0e9961b162d44e5929153ab072d73c1c4e

`$SP` is the orchestrator's scratchpad of the session that ran the collections and shard 1; shards 2-6 wrote to the same `$SP/pass-1/` directory.

Command: `./.venv/Scripts/python.exe scripts/suite_shard_tools.py union-check --whole "$SP/pass-1/collect-whole.txt" --run "$SP/pass-1/shard-1.txt" --run "$SP/pass-1/shard-2.txt" --run "$SP/pass-1/shard-3.txt" --run "$SP/pass-1/shard-4.txt" --run "$SP/pass-1/shard-5.txt" --run "$SP/pass-1/shard-6.txt" > "$SP/pass-1/union-check.txt"`

```
failed set differs: unexpected ['tests/test_demo0_summary_mutation_kills.py::test_every_declared_mutant_is_killed_by_its_named_control[M19-34]'] absent []
whole 8895 runs [46, 1506, 1190, 1497, 1305, 3351] failed 14
PROBLEMS 1
```

Command: `./.venv/Scripts/python.exe scripts/suite_shard_tools.py summarize --run "$SP/pass-1/shard-1.txt" > "$SP/pass-1/summarize-shard-1.txt"`

```
{"counts": {"failed": 1, "passed": 45, "skipped": 0, "error": 0}, "seconds": 10815.0}
```

Command: `./.venv/Scripts/python.exe scripts/suite_shard_tools.py summarize --run "$SP/pass-1/shard-2.txt" > "$SP/pass-1/summarize-shard-2.txt"`

```
{"counts": {"failed": 2, "passed": 1504, "skipped": 0, "error": 0}, "seconds": 1215.99}
```

Command: `./.venv/Scripts/python.exe scripts/suite_shard_tools.py summarize --run "$SP/pass-1/shard-3.txt" > "$SP/pass-1/summarize-shard-3.txt"`

```
{"counts": {"failed": 6, "passed": 1184, "skipped": 0, "error": 0}, "seconds": 1528.48}
```

Command: `./.venv/Scripts/python.exe scripts/suite_shard_tools.py summarize --run "$SP/pass-1/shard-4.txt" > "$SP/pass-1/summarize-shard-4.txt"`

```
{"counts": {"failed": 2, "passed": 1495, "skipped": 0, "error": 0}, "seconds": 1061.01}
```

Command: `./.venv/Scripts/python.exe scripts/suite_shard_tools.py summarize --run "$SP/pass-1/shard-5.txt" > "$SP/pass-1/summarize-shard-5.txt"`

```
{"counts": {"failed": 1, "passed": 1304, "skipped": 0, "error": 0}, "seconds": 831.53}
```

Command: `./.venv/Scripts/python.exe scripts/suite_shard_tools.py summarize --run "$SP/pass-1/shard-6.txt" > "$SP/pass-1/summarize-shard-6.txt"`

```
{"counts": {"failed": 2, "passed": 3348, "skipped": 1, "error": 0}, "seconds": 1682.7}
```

The developer is asked about this mismatch after the records commit (51-10). No shard was re-run, and `V61_EXPECTED_FAILED_IDS`, `tests/test_suite_shard_six_tools.py` and the shard manifest were not edited.
