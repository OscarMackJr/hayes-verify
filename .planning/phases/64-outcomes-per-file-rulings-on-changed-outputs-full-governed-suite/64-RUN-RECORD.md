# Phase 64 -- full governed suite run record (WREG-01, SC4)

Written by the orchestrator from the run's own output files (scratch script `64-09-records.py`); nothing is retyped.
The six shards ran one at a time in the main session (D40-16), in the background, per
`.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md` § The six shards, with no edit and no commit between the first
launch and the last re-run. The run is in the real working tree: the developer's untracked Wave 2D paths are present,
so disk-walking tests see them (the demo1a module-scope figure counts 62 here), and the gitignored `evidence/`
directory (present since 2026-10-01) exists. Neither was touched.

**Run commit F:** `2fa5dfca9df35b5c127096916c26a86df8adbafd` (EV64-K, the pre-registered classifier commit)

Pre-shard checks before every launch: pytest process count 0; porcelain count 268; `git diff --quiet -- pyproject.toml
src schemas contracts .gitignore` exit 0; no conftest. Collection check at F (`scripts/suite_shard_tools.py
collect-check`, read-only): `whole 9387 shards [57, 1534, 1622, 1498, 1305, 3371]`; `PROBLEMS 0`.

## shard-1

- Started 2026-11-25T03:23:30Z, ended 2026-11-25T03:31:50Z (UTC); pytest exit 0.
- Summary line: `57 passed in 498.66s (0:08:18)`; pytest seconds 498.66.
- Kernel-Power 506/507 events in the window: 1 (507 at 11/24/2026 10:29:59 PM (local)).
- TimeoutExpired in the output: no.
- D64-13 re-run (alone, same command): started 2026-11-25T06:09:24Z, ended 2026-11-25T06:16:58Z; exit 0; summary `57 passed in 453.54s (0:07:33)`; seconds 453.54; Kernel-Power events 0; clean. The classifier counts this shard by the re-run.

## shard-2

- Started 2026-11-25T03:32:37Z, ended 2026-11-25T03:59:56Z (UTC); pytest exit 1.
- Summary line: `2 failed, 1532 passed in 1636.72s (0:27:16)`; pytest seconds 1636.72.
- Kernel-Power 506/507 events in the window: 0.
- TimeoutExpired in the output: no.

## shard-3

- Started 2026-11-25T04:00:39Z, ended 2026-11-25T04:47:17Z (UTC); pytest exit 1.
- Summary line: `7 failed, 1615 passed in 2797.00s (0:46:36)`; pytest seconds 2797.00.
- Shard-3 seconds against the 7200 s run timeout and the 3487 s Phase 55 figure (W1): first run 2797.00 s; see the re-run below.
- Kernel-Power 506/507 events in the window: 5 (506 at 11/24/2026 11:26:38 PM (local); 507 at 11/24/2026 11:25:51 PM (local); 506 at 11/24/2026 11:22:59 PM (local); 507 at 11/24/2026 11:19:28 PM (local); 506 at 11/24/2026 11:08:15 PM (local)).
- TimeoutExpired in the output: no.
- D64-13 re-run (alone, same command): started 2026-11-25T06:17:16Z, ended 2026-11-25T07:04:24Z; exit 1; summary `7 failed, 1615 passed in 2826.95s (0:47:06)`; seconds 2826.95; Kernel-Power events 0; clean. The classifier counts this shard by the re-run.
- SHARD3_SECONDS (re-run) 2826.95 s: under the 7200 s timeout; Phase 55 measured 3487.39 s.

## shard-4

- Started 2026-11-25T04:47:55Z, ended 2026-11-25T05:12:00Z (UTC); pytest exit 0.
- Summary line: `1498 passed in 1444.37s (0:24:04)`; pytest seconds 1444.37.
- Kernel-Power 506/507 events in the window: 0.
- TimeoutExpired in the output: no.

## shard-5

- Started 2026-11-25T05:12:23Z, ended 2026-11-25T05:29:59Z (UTC); pytest exit 1.
- Summary line: `3 failed, 1302 passed in 1055.23s (0:17:35)`; pytest seconds 1055.23.
- Kernel-Power 506/507 events in the window: 0.
- TimeoutExpired in the output: no.

## shard-6

- Started 2026-11-25T05:30:22Z, ended 2026-11-25T06:08:58Z (UTC); pytest exit 1.
- Summary line: `3 failed, 3367 passed, 1 skipped in 2314.96s (0:38:34)`; pytest seconds 2314.96.
- Kernel-Power 506/507 events in the window: 0.
- TimeoutExpired in the output: no.

## Re-run completeness check (`64-09-rerun-check.py`)

```
NEEDS_RERUN shard-1 kernel-power-506/507
NEEDS_RERUN shard-3 kernel-power-506/507
SHARD3_SECONDS 2826.95
RERUN_OK
```
