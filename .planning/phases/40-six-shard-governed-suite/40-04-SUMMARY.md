---
phase: 40-six-shard-governed-suite
plan: 04
subsystem: suite-sharding tooling
tags: [shard-tool, estimates, union-check, measure-record, D40-09, D40-13, D40-15]
requirements: [SHARD-02, SHARD-03, SHARD-04]
dependency-graph:
  requires: [40-01, 40-02, 40-03 (R40 rulings: G3 Approve, D1 "B1 pinned closing commit", M4 approved)]
  provides: [assign --shards/--estimates/--weights-out, union-check, measure-record, weight_table, measured_manifest, measurement_record]
  affects: [40-05 (assign --shards 6), 40-07 (union-check), 40-08 (measure-record, late completeness file)]
tech-stack:
  added: []
  patterns: [in-process main(argv) command tests over tmp_path plants, capsys]
key-files:
  modified:
    - scripts/suite_shard_tools.py
    - tests/test_suite_shard_six_tools.py
    - tests/suite_estimates.json
key-decisions:
  - "D1 B1: no completeness assertion in 40-04; tests/test_suite_shard_completeness.py stays at 4 tests (40-08 writes the late file)"
  - "`--weights-out` without `--estimates` weighs with an empty estimates set, so an untimed file is REFUSED rather than written at 0"
  - "`measure-record` returns 1 on CEILING (record written, manifest not)"
metrics:
  completed: 2026-10-14
  tasks: 3
  files: 3
---

# Phase 40 Plan 04: six-shard tool commands, command-level controls, estimates

The shard tool now assigns six shards from several junit files plus the estimates file and
refuses an untimed file with no estimate (`REFUSED`, exit 1). It has a `union-check` command that
compares runs with the whole-tree collect-only, and a `measure-record` command that builds the
measurement record and the `measured: true` manifest by code. Six command-level controls cover
these. The estimates file has four entries. D1 is `B1`, so no completeness assertion is written here.

## Gate (run before any edit, at HEAD 41e4e971ce)

```
PERFORMED ['G1', 'G2', 'G3', 'G4', 'G5', 'GM'] B1 pinned closing commit True
EXIT=0
```

This matches the orchestrator's pre-registration. N0 = 266. Baseline sha256 values:
`scripts/suite_shard_tools.py` a1826bf531ff2cf332b93b4f43360fcfc24034056f8a8ae34387141dc52e7645,
`tests/suite_estimates.json` 64777e3207be0a53a03e19062af4eba849e338062fcc21679786353a4992e28a.
Backups are in `C:/temp/standars/hayes-verify-run40-outputs/40-04/`.

**D1 branch taken: B1** (`"B1 pinned closing commit"`). M4 is `True`. Following 40-03's routing
table, plan 40-08 Task 3 writes the late file `tests/test_suite_shard_completeness_bound.py`, and
this plan writes no real assertion.

## Commits

| Task | Commit | Files |
|------|--------|-------|
| 1+2 | `421b8f6ac3c9f8c959b420c7b50236e6072ef4b5` | M scripts/suite_shard_tools.py, M tests/test_suite_shard_six_tools.py |
| 3 | `2763357688b9fc3cd7d1958276aea3cdeb5182e0` | M tests/suite_estimates.json |

## Task 1: E6, E7, E7a in the tool

- `<imports>`: `hashlib` added.
- New pure nodes: `weight_table`, `measured_manifest`, `measurement_record`. New commands:
  `_cmd_union_check`, `_cmd_measure_record`.
- `_cmd_assign` (E6):
  - reads every `--junit` through `merged_junit`;
  - with `--estimates`, weighs through `load_estimates` and `weigh`;
  - calls `assign(table, args.shards)`;
  - prints `REFUSED <reason>` and returns 1 on `EstimateError` or `RunOutputError`;
  - writes `--weights-out` as canonical JSON.

  The printed lines and the `--table-out` format are unchanged.
- `main` (E7):
  - `--junit` is now `action="append", required=True`;
  - adds `--shards` (default 3), `--estimates` and `--weights-out`;
  - adds the subparsers `union-check` (`--whole`, `--run`+) and `measure-record` (`--manifest`,
    `--whole`, `--run`+, `--run-commit`, `--run-order`, `--measured-on`, `--pass-number`,
    `--prior-record`, `--write-record`, `--write-manifest`).

Verify output (after the commit, the third part was re-run at 421b8f6ac3 with the same result):

```
PERFORMED ['G1', 'G2', 'G3', 'G4', 'G5', 'GM'] B1 pinned closing commit True
CHANGED ['_cmd_assign', 'main'] LONG 0
ADDED 17 UNSIGNED [] ABSENT []
EXIT=0
```

- `assign --help` lists `--shards`, `--estimates`, `--weights-out`; `union-check --help` exit 0
  (`U=0`); `measure-record --help` exit 0 (`M=0`).
- `print(len(KNOWN_FAILED_IDS), assign({'a':1.0},3)[1])` printed `9 [1.0, 0.0, 0.0]`.
- `ruff check scripts/suite_shard_tools.py`: `All checks passed!`.

## Task 2: command-level controls, commit, rehearsal

Six tests were appended:
- `test_the_assign_command_refuses_and_exits_one_without_an_estimate`
- `test_the_old_one_junit_assign_command_still_writes_three_shards`
- `test_the_union_check_command_prints_problems_and_exits_one`
- `test_the_measure_record_command_builds_a_canonical_record_from_the_outputs`
- `test_the_measure_record_command_refuses_a_bad_union_and_holds_the_manifest_at_the_ceiling`
- `test_the_weight_table_reproduces_the_assignment`

The file does not import `subprocess`. It uses no `with ... as monkeypatch:` and makes no on-disk
disarm edit.

Summary lines (verbatim):
- Pre-commit, six-tools + partition: `26 passed in 12.51s` (an earlier attempt read
  `1 failed, 25 passed in 11.89s`, see Deviations)
- Quick run after the commit (partition, pins, measurement, six-tools, signed-list, completeness):
  `99 passed in 167.12s (0:02:47)`
- Sweeps (plan 40-01 Task 2 step b) after the commit: `12 passed in 48.27s`
- Task 2 verify, run exactly as written: the rehearsal half printed `11 0` / `[]`; the pytest half
  printed `99 passed in 163.98s (0:02:43)`; `VERIFY_EXIT=0`

Pitfall 7 rehearsal, in `C:/temp/standars/hayes-verify-run40-outputs/rehearsal`:
- collect-only: `11 tests collected in 0.09s`, exit 0
- run: `11 passed in 1.18s`
- assertion: `11 0` then `[]`, exit 0

Acceptance:
- `grep -c "^def test_"` on the six-tools file printed `15`.
- `git show --name-status --format= HEAD` printed `M scripts/suite_shard_tools.py` and
  `M tests/test_suite_shard_six_tools.py`.
- `git diff --quiet HEAD -- scripts/suite_shard_tools.py` printed `EXIT=0`.
- `git diff --quiet -- pyproject.toml src schemas contracts .gitignore` printed `EXIT=0`.
- Porcelain count: 266.

## Task 3: B1 branch (no assertion), then the estimates

No test was appended to `tests/test_suite_shard_completeness.py`. `grep -c "^def test_"` on it
printed `4` (branch B1).

Each file was run alone, in the background, one at a time. The sha256 was recorded before each run.

| File | sha256 at its run | Summary line (verbatim) |
|------|-------------------|-------------------------|
| tests/test_suite_shard_six_tools.py | 2d0ee68a758da37c4be42eda5eb6685e44844c1045f459d007cd457d99d5472c | `15 passed in 10.59s` |
| tests/test_suite_shard_signed_list.py | 8b640867035cf08756c40bb89c1f5fd44eb7d33768c56307feecdeec26e807d1 | `9 passed in 0.59s` |
| tests/test_suite_shard_completeness.py | 1bc713e785618885b2dd56d8f608a5ef9527ae167127111509a871368a194e68 | `4 passed in 58.78s` |

A scratch script wrote the entries by code: it read each summary line from its output file and
took the seconds from that line. Nothing was typed by hand. The four entries are:

```
tests/test_demo3_debt_suite_measurement.py   43.26  "42 passed in 43.26s"   (kept)
tests/test_suite_shard_completeness.py       58.78  "4 passed in 58.78s"
tests/test_suite_shard_signed_list.py         0.59  "9 passed in 0.59s"
tests/test_suite_shard_six_tools.py          10.59  "15 passed in 10.59s"
```

`tests/suite_estimates.json` sha256 after the commit:
72bcb008081e2ab7ec9ecfcde5718360cfe6f843b2e89c9eae03757d87194880. `load_estimates` over the
manifest's files accepts all four.

- The paths command printed
  `['tests/test_demo3_debt_suite_measurement.py', 'tests/test_suite_shard_completeness.py', 'tests/test_suite_shard_signed_list.py', 'tests/test_suite_shard_six_tools.py']`.
- Task 3 verify (completeness, six-tools, signed-list, after the estimates commit; this is also the
  tools file's run over the real estimates file): `28 passed in 71.17s (0:01:11)`.
- Sweeps after the estimates commit: `12 passed in 25.23s`.
- `git diff --quiet HEAD -- .../40-CHECKPOINT-SHARD-EDITS.md` printed `EXIT=0`.
- Porcelain count: 266.

## Deviations from Plan

**1. [Rule 1 - test bug, fixed before commit] Wrong expectation in the one-junit test.** The first
draft of `test_the_old_one_junit_assign_command_still_writes_three_shards` expected one file per
shard. The tool's existing, pinned tie rule (lowest load, then lowest index) puts both 0.0 s files
on shard-2. The expectation was corrected to `[[a], [b, c], []]`; the tool was not changed. Before
the fix the run read `1 failed, 25 passed in 11.89s`, after it `26 passed in 12.51s`.

**2. Design choices the plan left open (all inside E6, E7 and E7a, adding no node):**
- `--weights-out` without `--estimates` weighs with an empty estimates set. An untimed file is
  therefore `REFUSED` and never written at 0. The old command, without the new flags, still never
  refuses.
- `--shards` below 1 prints `REFUSED` and exits 1.
- A malformed junit now prints `REFUSED ...` and exits 1, where it used to raise a traceback. The
  plan asks for this.
- `--run-order` takes comma-separated shard names and must be a permutation of the manifest's
  names.
- `CEILING` writes the record, writes no manifest, and exits 1.
- `measured_manifest` raises `RunOutputError` on a length mismatch.
- `procedure` (`.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md`) and the three D40-11
  under-counted files are literals local to `_cmd_measure_record`. The statements text is a
  literal local to `measurement_record`. No new top-level constant was added.
- `measurement_record` recomputes each run's `collected_total` and `shards_at_or_over_ceiling`.
  It refuses a pass number out of sequence, a pass whose shard files do not cover the manifest's
  files, and an under-counted file the manifest does not list.

**3. Environment.** The first background launch was denied once by the guard hook ("a pytest is
already running"). No venv Python was running; the retry ran normally.

**4. Lint.** `ruff check` is clean on both files. `ruff format --check` would reformat slice
spacing, including the pre-existing line 130 of the tool. That is not part of the lint contract
and was not applied. The line-length regression gate passed in both sweep runs.

## TDD note

Task 2 is `tdd="true"`, but the plan commits the tool and the test together, so there is no
separate RED commit. The only failing run (Deviation 1) came from a test expectation, not from
missing behaviour.

## Known Stubs

None.

## Self-Check: PASSED

- FOUND: scripts/suite_shard_tools.py, tests/test_suite_shard_six_tools.py, tests/suite_estimates.json
- FOUND commits: 421b8f6ac3, 2763357688 (`git log --oneline -4`)
