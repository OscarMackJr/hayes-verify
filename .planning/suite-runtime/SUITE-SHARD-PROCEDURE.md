# Suite shard procedure

Exact commands for measuring the full suite as one unsharded baseline and then as three serial
shards from the committed manifest `tests/suite_shards.json`. Written for Phase 33
(SUITE-01, SUITE-02, SUITE-03; D33-02, D33-04, D33-06, D33-11, D33-12).

## Purpose and the no-launcher rule

Nothing in this repository launches pytest on anyone's behalf. Every command below is a plain
command that a person or an executor types and runs, one at a time. The helper
`scripts/suite_shard_tools.py` assigns files to shards and compares captured text. It never starts
a test run, and the manifest, not the script, is the contract.

Notation: `$SP` is the session scratchpad directory, outside the repository. Output text files and
junit XML files are written only under `$SP` and are never committed or copied into the repository.
`<FILES>` stands for the sorted file list of one shard, printed by the one-liner in the shard
section.

## Preconditions (before every collection, baseline or shard run)

Record the porcelain count `N0` once, at the very start of the work, and require the same number
before every run and after every commit. The count includes untracked paths.

```
ps -W | grep -i venv | grep -ic "pytho[n]"
git status --porcelain | wc -l
git diff --quiet -- pyproject.toml src schemas contracts .gitignore; echo EXIT=$?
ls conftest.py tests/conftest.py tests/__init__.py 2>&1 | grep -vc "No such file"
```

Expected: the process count prints 0, the porcelain count prints `N0`, `EXIT=0`, and the last
command prints 0. Also walk `.pytest-temp` and confirm it holds no dangling link; do not delete
leftovers while a gate runs.

Forbidden anywhere in a run command: a test selection flag (the keyword filter, a marker filter,
a deselect option, an ignore option, a last-failed option, a stop-at-first-failure option, a plugin
disable option) and the base-temp override flag. Selecting less than the whole shard silently loses
coverage, and the base-temp location belongs to the pinned pytest configuration.

## The unsharded baseline

One command, no file arguments, so the configured `testpaths` drives it. Run it in the background
through the Bash tool with a 7200000 ms timeout, with output redirected to a file in `$SP`. Read the
final summary line from the file, never from an exit code.

```
./.venv/Scripts/python.exe -m pytest -q -rA --no-fold-skipped --durations=0 --junitxml="$SP/baseline.xml" -p tests.aa4_suite_netblock > "$SP/baseline.txt" 2>&1
```

Cut-off rule: an output without pytest's final summary line (`N failed, M passed, K skipped in S s`)
is cut off and is never a result. A cut-off baseline is a stop for the developer: the developer runs
the same command in their own terminal and supplies the output path. It is never an agent step.

## Rebalance (manifest file only)

Assign files from the baseline's per-file seconds, then write the manifest and nothing else:

```
./.venv/Scripts/python.exe scripts/suite_shard_tools.py assign --junit "$SP/baseline.xml" --manifest tests/suite_shards.json --write-manifest tests/suite_shards.json --table-out "$SP/durations.txt"
```

The rebalanced manifest is committed alone, in its own commit. Prove that the baseline commit and
the shard commit differ only in the manifest:

```
git diff --name-only <BASELINE_COMMIT> <SHARD_COMMIT>
```

## Pre-shard checks

Run the precondition commands again before each shard and before the collection check.

## Collection check

Collect the whole tree and each shard without running tests, then compare the node-id sets. This is
the only check that catches a recorded count that is stale but above the floor of the AST count.

```
./.venv/Scripts/python.exe -m pytest -q --collect-only -p tests.aa4_suite_netblock > "$SP/collect-whole.txt" 2>&1
./.venv/Scripts/python.exe -m pytest -q --collect-only -p tests.aa4_suite_netblock <FILES> > "$SP/collect-shard-1.txt" 2>&1
./.venv/Scripts/python.exe scripts/suite_shard_tools.py collect-check --whole "$SP/collect-whole.txt" --shard "$SP/collect-shard-1.txt" --shard "$SP/collect-shard-2.txt" --shard "$SP/collect-shard-3.txt"
```

The second command is repeated for shards 2 and 3 with their own file lists and output names.
`collect-check` prints `PROBLEMS 0` when the shard sets are disjoint and their union equals the
whole tree.

## The three shards

Print one shard's file list from the manifest (change the index for each shard):

```
./.venv/Scripts/python.exe -c "import json; m=json.load(open('tests/suite_shards.json')); print(' '.join(m['shards'][0]['files']))"
```

Run the shards one after another, never two at once, each in the background with a 7200000 ms
timeout:

```
./.venv/Scripts/python.exe -m pytest -q -rA --no-fold-skipped --durations=0 --junitxml="$SP/shard-1.xml" -p tests.aa4_suite_netblock <FILES> > "$SP/shard-1.txt" 2>&1
```

The same command is run for `shard-2` and `shard-3` with their own file lists and output names.
If a shard run is killed while the mutation-harness test is running, compare the sha256 of the
tracked modules it edits against HEAD before any further run.

## Compare

```
./.venv/Scripts/python.exe scripts/suite_shard_tools.py compare --baseline "$SP/baseline.txt" --shard "$SP/shard-1.txt" --shard "$SP/shard-2.txt" --shard "$SP/shard-3.txt"
```

The comparison is by exact node id: the passed sets are equal, the failed set equals the nine known
ids, the skipped sets are equal, and no id appears in two shard runs. It refuses any output that
lacks the final summary line. It prints `PROBLEMS 0` and exits 0 only when the runs are equal.

## Re-sharding rule

A shard measured at 3600 seconds or more means re-sharding is due. That is a developer decision and
is never settled by an agent.

## Stated limits

- The AST floor in the partition test does not catch a stale recorded count above the floor. Only
  the recorded collection check does.
- The 60-minute ceiling is judged on the last measurement recorded in the manifest, not live.
