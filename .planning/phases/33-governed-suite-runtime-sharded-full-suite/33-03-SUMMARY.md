---
phase: 33-governed-suite-runtime-sharded-full-suite
plan: 03
subsystem: test-suite-runtime
tags: [suite, shards, node-id-comparison, SUITE-01, SUITE-02, SUITE-03]
requires: [33-02]
provides: [three measured serial shards, node-id-exact equality with the unsharded baseline, run and durations records]
key-files:
  created:
    - .planning/suite-runtime/SUITE-SHARD-RUN-RECORD.md
    - .planning/suite-runtime/SUITE-DURATIONS-RECORD.md
  modified:
    - tests/suite_shards.json
    - .planning/phases/33-governed-suite-runtime-sharded-full-suite/33-RED-OBSERVATIONS.md
key-decisions:
  - "Held by the orchestrator in the main session (P33-H18), one pytest process at a time"
  - "After-shard scripts/ check split into `src tests` EXIT plus a pinned sha256 of `git diff -- scripts` (pre-existing Wave 2D modifications)"
duration: ~2h20m (three shards 7120.90 s wall, plus collection, governance and records)
completed: 2026-10-04
---

# Phase 33 Plan 03: Sharded run and node-id comparison — Summary

**The three shards ran serially at B, each in about 39-40 minutes with at least 1176 s headroom under
the 60-minute ceiling; their passed, failed and skipped node-id sets equal the unsharded baseline's
exactly (`compare`: `PROBLEMS 0`, confirmed by an independent comparison).**

## Commits

| Role | Commit | Content |
|------|--------|---------|
| S | `1cae823e56e01cddb07791d97367e3777d1cb811` | `chore(33-03): record the measured shard seconds and counts` (manifest numbers only) |
| R | `37cc34abe1` | `docs(33-03): record the sharded run, its comparison with the baseline and the durations` (2 records + ledger, 0 removed lines) |

## Task 1 — pre-flight and collection partition at B

Pre-flight: `git diff --name-only B HEAD | grep -vc '^\.planning/'` = 0; process 0; dangling 0;
EXIT=0; conftest/init 0; porcelain 265; `measured` false.
Collection: whole `4995 tests collected`; shards 1985 / 1443 / 1567; `collect-check` → `PROBLEMS 0`.

## Task 2 — the three shards

| Shard | Final line | Seconds | Headroom |
|-------|-----------|---------|----------|
| shard-1 | `5 failed, 1980 passed in 2375.44s (0:39:35)` | 2375.44 | 1224.56 |
| shard-2 | `2 failed, 1440 passed, 1 skipped in 2321.62s (0:38:41)` | 2321.62 | 1278.38 |
| shard-3 | `2 failed, 1565 passed in 2423.84s (0:40:23)` | 2423.84 | 1176.16 |

Each shard's failed + passed + skipped equals its Task 1 collected count. Before each shard: process 0,
dangling 0, porcelain 265, EXIT=0. After each: `src tests` EXIT=0, `scripts/` diff sha256 unchanged,
porcelain 265, process 0.

## Task 3 — comparison, measured manifest, records

- `compare --baseline A --shard 1..3`: `PROBLEMS 0`. Independent raw comparison (orchestrator scratch
  script, not using `suite_shard_tools.py`): PASSED 4985=4985, FAILED 9=9, SKIPPED 1=1, no duplicates.
- Manifest S: `measured` true, seconds 2375.44 / 2321.62 / 2423.84, collected 1985 / 1443 / 1567,
  `unsharded_collected` 4995. The B..S diff changes only `measured`, `unsharded_collected`, `collected`
  and `seconds` lines. `git diff --name-only B S -- tests scripts src schemas contracts pyproject.toml
  .gitignore` = `tests/suite_shards.json`. Quick run `11 passed in 3.52s`.
- Governance regression (12 files) after S with the records written: `1 failed, 367 passed in 275.79s`;
  the failure is the known `test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build`.
- Phase-close: T-33-04 command EXIT=0; `git diff --quiet 92f3cde3df HEAD -- pyproject.toml src schemas
  contracts .gitignore` EXIT=0; conftest/init count 0; porcelain after R 265.
- D33-02 record check on the run record: NOT TRIGGERED line count 1; `Developer-supplied paths:` 0;
  `Developer ruling` 0.

## Deviations

1. **After-shard check split.** `git diff --quiet -- src tests scripts` prints EXIT=1 on this tree
   throughout (three pre-existing Wave 2D modifications under `scripts/`; 33-01 deviation 2). Recorded
   instead: `src tests` EXIT=0 after every shard and an unchanged sha256 of `git diff -- scripts`
   pinned after shard-1. Stated in the run record.
2. **Credential-marker grep vs. the 179-file table.** The acceptance grep
   `grep -ic "credential\|ghp_\|BEGIN"` prints 1 on the durations record. The only hit is the file name
   `tests/test_aa4_suite_credential_sweep.py`, a row the same plan requires (all 179 files). No
   credential material is present; the named enforcing test
   `test_aa4_suite_credential_sweep.py` passed in the governance run that saw the records. The run
   record greps 0.
3. **Durations table tie order.** The `assign` table lists equal-seconds rows in a non-path order;
   the record sorts by seconds descending, ties by path. Predicted loads in the record are `assign`'s
   printed figures (2320.40 / 2320.39 / 2320.40); summing the two-decimal per-file rows gives
   2320.40 / 2320.40 / 2320.42, noted in the record.
4. **Scratchpad notes.** `notes-33-02.md` and `notes-33-03.md` stay in the session scratchpad; their
   content (commits, checks, counts, the D33-02 line) is carried in the run record rather than
   committing the notes files verbatim.

## Self-Check: PASSED
