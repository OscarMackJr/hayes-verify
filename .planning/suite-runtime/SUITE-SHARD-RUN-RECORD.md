# Suite shard run record (Phase 33)

The governed full suite run as three serial shards from `tests/suite_shards.json`, shown to be the same
suite as one unsharded run, node id for node id (SUITE-01, SUITE-02, SUITE-03; D33-03, D33-04, D33-12).
Ids, counts, seconds and commits only.

## Commits

| Name | Commit | What |
|------|--------|------|
| A | `b026b118d290f7a23d4cd0fbb0b33ca1e7c20f43` | the unsharded baseline ran here (provisional manifest) |
| B | `a810ee0753f9d7866508d5c6963d7e703c75029c` | the timing-rebalanced manifest; the three shards ran here, `measured` false |
| S | `1cae823e56e01cddb07791d97367e3777d1cb811` | the measured manifest: numbers only, no file list changed |

`git diff --name-only A B`:

```
tests/suite_shards.json
```

`git diff --name-only B S -- tests scripts src schemas contracts pyproject.toml .gitignore`:

```
tests/suite_shards.json
```

The shards ran at B with `measured` false. S changes only the manifest's numbers (`measured`,
`unsharded_collected`, and each shard's `collected` and `seconds`), and the sharded set of test files
is identical at A, B and S (179 files).

## Pre-registration beside the measurements

| Figure | Pre-registered | Measured |
|--------|----------------|----------|
| Test files on disk | 179 | 179 |
| Unsharded collected | 4995 | 4995 |
| Unsharded result | `9 failed, 4985 passed, 1 skipped` | `9 failed, 4985 passed, 1 skipped` |
| Nine failed ids | the nine of 32-VERIFICATION.md | the same nine |
| Sharded sums | 9 / 4985 / 1, collected 4995 | 9 / 4985 / 1, collected 1985 + 1443 + 1567 = 4995 |
| Per-shard ceiling | every shard < 3600 s | 2375.44 / 2321.62 / 2423.84 s |

## Final summary lines

| Run | Final line | Wall seconds | Headroom vs 3600 |
|-----|-----------|--------------|------------------|
| baseline (A) | `9 failed, 4985 passed, 1 skipped in 6982.55s (1:56:22)` | 6982.55 | n/a (unsharded) |
| shard-1 (B) | `5 failed, 1980 passed in 2375.44s (0:39:35)` | 2375.44 | 1224.56 |
| shard-2 (B) | `2 failed, 1440 passed, 1 skipped in 2321.62s (0:38:41)` | 2321.62 | 1278.38 |
| shard-3 (B) | `2 failed, 1565 passed in 2423.84s (0:40:23)` | 2423.84 | 1176.16 |

Sharded wall total 7120.90 s, run serially as three separate commands, each under the 2-hour tool limit
by more than 75 minutes. The unsharded baseline left 3m38s under that limit.

## Node-id comparison

`./.venv/Scripts/python.exe scripts/suite_shard_tools.py compare --baseline <SP>/baseline.txt --shard <SP>/shard-1.txt --shard <SP>/shard-2.txt --shard <SP>/shard-3.txt`:

```
PROBLEMS 0
```

A second, independent comparison (an orchestrator scratch script reading the `-rA` `PASSED`, `FAILED`
and `SKIPPED` lines directly, not using `suite_shard_tools.py`):

```
PASSED: baseline 4985 shards-union 4985 sum 4985 equal=True dup=False
FAILED: baseline 9 shards-union 9 sum 9 equal=True dup=False
SKIPPED: baseline 1 shards-union 1 sum 1 equal=True dup=False
INDEPENDENT_EQUAL True
```

## Collection partition (33-03 Task 1, at B)

```
whole: 4995 tests collected in 14.87s
shard-1: 1985 tests collected in 3.80s
shard-2: 1443 tests collected in 5.37s
shard-3: 1567 tests collected in 14.73s
whole 4995 shards [1985, 1443, 1567]
PROBLEMS 0
```

Each shard's `failed + passed + skipped` equals its collected count (1985, 1443, 1567).

## Where the nine and the skip landed (placement by balance only, D33-12)

| Node id | Shard |
|---------|-------|
| `tests/test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest` | shard-1 |
| `tests/test_demo1a_readonly_proof.py::test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch` | shard-1 |
| `tests/test_demo1a_readonly_proof.py::test_the_layers_hold_together_and_cover_what_they_claim` | shard-1 |
| `tests/test_demo1a_readonly_proof.py::test_no_reflog_identity_enters_the_record` | shard-1 |
| `tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries` | shard-1 |
| `tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build` | shard-2 |
| `tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module` | shard-2 |
| `tests/test_demo1a_certification_replay.py::test_each_golden_replays_through_the_entry_point_and_reproduces` | shard-3 |
| `tests/test_demo1a_certification_replay.py::test_main_exits_non_zero_under_a_shadowed_hayes_verify` | shard-3 |
| skipped: `tests/test_demo1a_run_entrypoint.py::test_the_byte_unchanged_pin_fires_on_a_revision_where_those_files_differed` | shard-2 |

No file was moved to place a walker or a known-failure test.

## Checks before and after each shard

| When | Process count | Dangling links | Porcelain | `pyproject/src/schemas/contracts/.gitignore` | `src tests` | `scripts/` diff sha256 |
|------|---------------|----------------|-----------|---------------------------------------------|-------------|------------------------|
| before shard-1 | 0 | 0 | 265 | EXIT=0 | n/a | n/a |
| after shard-1 | 0 | n/a | 265 | n/a | EXIT=0 | `45de1ecf…6e3b` (pinned here) |
| before shard-2 | 0 | 0 | 265 | EXIT=0 | n/a | n/a |
| after shard-2 | 0 | 0 | 265 | EXIT=0 | EXIT=0 | unchanged |
| before shard-3 | 0 | 0 | 265 | EXIT=0 | n/a | n/a |
| after shard-3 | 0 | n/a | 265 | n/a | EXIT=0 | unchanged |

**Deviation.** The plan's after-shard check `git diff --quiet -- src tests scripts; echo EXIT=$?` prints
`EXIT=1` on this tree, before and after every shard. Three tracked paths under `scripts/` carry
modifications from unrelated Wave 2D work that predate Phase 33 (also noted as deviation 2 of
33-01). The check was therefore split: `git diff --quiet -- src tests` printed `EXIT=0` after every
shard, and the sha256 of `git diff -- scripts` was pinned after shard-1 and found unchanged after
shards 2 and 3. Together with the unchanged porcelain count, this shows no shard changed a file.

Shard command form used for each shard (the manifest's sorted file list pasted literally as arguments;
no `-k`, `-x`, `--deselect`, `--ignore`, `--lf`, `-p no:` or basetemp flag):

```
./.venv/Scripts/python.exe -m pytest -q -rA --no-fold-skipped --durations=0 --junitxml=<SP>/shard-<i>.xml -p tests.aa4_suite_netblock <files of shard-i> > <SP>/shard-<i>.txt 2>&1
```

## D33-02 outcome

Task 2 NOT TRIGGERED: the baseline completed under the tool limit

## Governance regression after the records

The governance set of 33-01 Task 4 step 2 (same 12 files), one backgrounded invocation after S and with these records written:

```
1 failed, 367 passed in 275.79s (0:04:35)
FAILED tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build
```

The one failure is a pre-registered known id; no other failure.

## Phase-close commands

```
$ ./.venv/Scripts/python.exe -c "import json,sys; sys.exit(0 if json.load(open('tests/suite_shards.json'))['measured'] is True else 1)"; echo EXIT=$?
EXIT=0
$ git diff --quiet 92f3cde3df HEAD -- pyproject.toml src schemas contracts .gitignore; echo EXIT=$?
EXIT=0
$ ls conftest.py tests/conftest.py tests/__init__.py 2>&1 | grep -vc "No such file"
0
```

The porcelain count is checked after commit R (265 expected).

## Stated limits

- The partition test's AST floor catches a recorded `collected` count that falls below the floor; it
  does not catch a stale count above the floor.
- The 60-minute ceiling is judged on the last measurement; a shard that slows down passes until it is
  measured again.
- The baseline and each shard were measured once. Wall seconds vary between runs; the headroom
  (at least 1176 s on every shard) is the margin against that.
- Who ran the runs: the orchestrator in the main session (33-02 P33-H17, 33-03 P33-H18), one pytest
  process at a time, each in the background with a 2-hour timeout.
