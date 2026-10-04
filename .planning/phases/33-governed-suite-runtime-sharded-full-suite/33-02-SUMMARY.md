---
phase: 33-governed-suite-runtime-sharded-full-suite
plan: 02
subsystem: test-suite-runtime
tags: [suite, shards, baseline, SUITE-01, SUITE-03]
requires: [33-01]
provides: [unsharded baseline at A, timing-derived manifest at B]
key-files:
  created: []
  modified: [tests/suite_shards.json]
key-decisions:
  - "Held by the orchestrator in the main session (P33-H17), not an executor"
duration: ~2h05m (baseline 1:56:22)
completed: 2026-10-04
---

# Phase 33 Plan 02: Unsharded baseline and timing rebalance — Summary

**The unsharded baseline completed under the tool limit with exactly the pre-registered result; the
manifest was rebalanced from its junit timings and committed alone as B.**

## Commits

| Role | Commit | Content |
|------|--------|---------|
| A (baseline commit) | `b026b118d290f7a23d4cd0fbb0b33ca1e7c20f43` | 33-01 SUMMARY (`.planning/` only after A0 `a645f451d4`) |
| B | `a810ee0753f9d7866508d5c6963d7e703c75029c` | `chore(33-02): rebalance the shard manifest from the baseline timings` |

`git show --name-status --format= B` prints `M	tests/suite_shards.json`;
`git diff --name-only A B` prints exactly `tests/suite_shards.json` (D33-04, T-33-15).

## Task 1 — pre-flight and baseline at A

- Pre-flight: N0 = 265 (equals the 33-01 ledger); process count 0; dangling links in `.pytest-temp` 0;
  `git diff --name-only A0 A | grep -vc '^\.planning/'` = 0; `git diff --quiet -- pyproject.toml src
  schemas contracts .gitignore` EXIT=0.
- Command (procedure document form, outputs in the session scratchpad, outside the repository):
  `./.venv/Scripts/python.exe -m pytest -q -rA --no-fold-skipped --durations=0 --junitxml=<SP>/baseline.xml -p tests.aa4_suite_netblock > <SP>/baseline.txt 2>&1`
- Classification: **COMPLETE**. Final line: `9 failed, 4985 passed, 1 skipped in 6982.55s (1:56:22)`.
- `suite_shard_tools.py summarize`: `{"failed": 9, "passed": 4985, "skipped": 1, "error": 0}`, 6982.55 s.
- Failed set equals the nine pre-registered ids (checked by an independent raw read of the `FAILED`
  lines against the ids copied from 33-01 § Pre-registration: extra `[]`, missing `[]`).
- Skipped id (measured): `tests/test_demo1a_run_entrypoint.py::test_the_byte_unchanged_pin_fires_on_a_revision_where_those_files_differed`.
- After the run: porcelain 265, HEAD = A, no python process.

## Task 2 — D33-02 checkpoint

Not triggered: the baseline completed under the tool limit. The checkpoint was not performed and is
not recorded as performed. The notes hold the line
`Task 2 NOT TRIGGERED: the baseline completed under the tool limit` and no `Developer` line.

## Task 3 — rebalance and B

- Backup of the provisional manifest: sha256 `ab1f55cf…f51efbab`.
- `assign` predicted loads: shard-1 2320.40 s (59 files), shard-2 2320.39 s (60), shard-3 2320.40 s
  (60); largest single file 1226.43 s. All under 3600 s, so no ceiling stop.
- Manifest check: `measured` false, all numbers null, shards `shard-1..shard-3`, 179 files, each sorted.
- Placement by balance only (D33-12): gate_record, readonly_proof (3 ids), phase_fourteen_checkpoint
  → shard-1; reconciliation, mutation_kills, and the skipped id's file run_entrypoint → shard-2;
  certification_replay (2 ids) → shard-3. So shard-1 should show 5 failures, shard-2 2, shard-3 2.
- Quick run: `11 passed in 19.20s`.
- P33-H8 after B: porcelain 265, EXIT=0, conftest/`tests/__init__.py` count 0.

## Deviations

1. The first baseline launch was denied by the guard hook (`never bare pytest`): the command began
   with a shell variable assignment, so the hook did not see `./.venv/Scripts/python.exe` as the
   leading token. Relaunched with literal paths in the exact procedure form; no run had started.
2. The plan's `git diff --name-only` (no range) also lists the seven pre-existing Wave 2D modified
   paths; the only change made by this plan is `tests/suite_shards.json`, as the A..B diff and the
   unchanged porcelain count show.

## Notes file

The scratchpad notes (`notes-33-02.md`), the baseline text and junit XML and the durations table are
committed as records in 33-03 Task 3.

## Self-Check: PASSED
