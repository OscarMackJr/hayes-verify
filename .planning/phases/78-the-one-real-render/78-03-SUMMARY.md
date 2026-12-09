---
phase: 78-the-one-real-render
plan: 03
subsystem: governance
tags: [cleanup-list, d5real-01, evidence-map]
requires: [78-01, 78-02]
provides: [phase 78 obligations closed on the cleanup list, requirement-to-evidence map]
key-files:
  modified: [.planning/v7.0-CLEANUP-LIST.md]
  created: [.planning/phases/78-the-one-real-render/78-03-SUMMARY.md]
metrics:
  tasks: 2
  completed: 2026-12-08
---

# Phase 78 Plan 03: Cleanup-list closure and evidence map Summary

The four Phase 78 obligations (CR77-WR-01, CR77-WR-02, CR77-WR-03, VER77-W-1) are closed on the cleanup list with named evidence from 78-01 and 78-02. Only their Status cells changed. The governance set passed 95 with no render-test node.

## Commits

- e0eab19483 `docs(78-03): close the Phase 78 cleanup-list obligations with render evidence`. Audit: `M .planning/v7.0-CLEANUP-LIST.md`, 4 insertions and 4 deletions.
- The summary commit follows this file (`docs(78-03): summary`).

## Task 1 results

- D78-06 branch: `- D78-06 checkpoint: not triggered (exit 0, no refusal, 12 checks at 0, every figure as pre-registered)`. No ruling exists and none was recorded. No R78-STOP row was appended.
- Closed-row grep: 4. Table rows: 29. CR77-WR-01 "is not cited": 1. Changed lines outside the four ids: 0.
- Byte comparison: line count unchanged, exactly 4 lines differ, the first four cells of each are byte-identical, CR count 0 before and after.
- AP78-10: a discharged obligation's Status cell becomes `closed (78-02, <sha>): <evidence>`. This is an agent pick (not a ruling).
- CR77-WR-01 cites render_report's D77-03 refusal at render time and the driver's `reverification lines` check with its load-bearing test. It does not cite the checker.

R78-STOP-99 plant: problems=1 exit=1
ruled-branch real run: problems=0 exit=0

## Task 2: governance verify set

- Exit 0, summary line `95 passed in 45.87s`.
- `test_demo5_real_render` count in the `-rA` output: 0. `PASSED tests/test_suite_shard_partition.py` lines: 11.
- Set: shard partition, six-tools, line-length regression, credential sweep, and the two consumption-record no-write tests. It names no render-test node (D78-10, R75-01b).

## Phase-level map for the orchestrator (by-hand close)

All record lines are in `.planning/phases/78-the-one-real-render/78-RENDER-RECORD.md`.

- **D5REAL-01 / SC1:** `Porcelain before render` 266 and `Porcelain after render` 266. `Store listing before` and `Store listing after` are both `94f2367a...0707f`. `Retained-parent listing before` and `after` are both `3f836dc2...31f0`. Test: `tests/test_demo5_real_render.py::test_the_inputs_are_unchanged_by_the_render`.
- **SC2:** `Render sha256` `6f4cffb1...9b16` (68269 bytes), plus the input digest lines (manifest retained_set_sha256, consumption record sha256, fixture manifest sha256). Tests: `tests/test_demo5_real_render.py::test_the_record_cites_the_pinned_render` and `::test_the_real_render_matches_the_pinned_sha256`.
- **SC3:** `tests/test_demo5_real_render.py::test_the_driver_pins_the_real_paths_and_imports_only_the_allowlist`. The consumption record sha256 is `4f51dab4...5477` in the record, and the store listings are unchanged. No run, fetch, network command, push, merge, dispatch, activation or promotion occurred in this plan.

## Disclosures

- The full sharded suite was not run (Q4 short route; Phase 76/77 precedent). Running it is the orchestrator's decision, in the background, as one process.
- The render test re-runs in the full suite only on a machine that has the store, and is out of verify sets from here on (D78-10).
- The requirement tick, the ROADMAP, STATE and REQUIREMENTS updates and the v7.0 close are done by hand by the orchestrator after the phase verifier. This plan did none of them and called no gsd-sdk state, roadmap, requirements or phase helper.

## Deviations from Plan

None - plan executed exactly as written.

## Known Stubs

None.

## Porcelain

266 after each commit (PORC0 266).
