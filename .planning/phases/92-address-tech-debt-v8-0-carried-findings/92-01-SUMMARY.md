---
phase: 92-address-tech-debt-v8-0-carried-findings
plan: 01
subsystem: governance-tests
tags: [AUD80-2, D92-02, D92-13, R92-S2, crash-matrix, regen-pin]
requires: []
provides:
  - "92-RULINGS.md (R92-01 D92-05, R92-02 D92-02 + R92-S2, R92-03 D92-08)"
  - "TRACKED_SRC_ENTRY_REACH naming the one demo6_console entry import"
  - "POST_69_CHAIN, RULING_FILES['R92-02'], post_69_tree in the regen gate"
affects:
  - tests/test_run_service_crash_matrix.py
  - tests/test_ems_v2_output_regen.py
tech-stack:
  added: []
  patterns: ["in-memory load-bearing legs (monkeypatch), no on-disk disarm"]
key-files:
  created:
    - .planning/phases/92-address-tech-debt-v8-0-carried-findings/92-RULINGS.md
  modified:
    - tests/test_run_service_crash_matrix.py
    - tests/test_ems_v2_output_regen.py
decisions:
  - "agent pick (not a ruling): tree-side post_69_tree design over the research's expected-side chain"
  - "agent pick (not a ruling): heading ids R92-01 / R92-03"
  - "agent pick (not a ruling): load-bearing test shapes"
requirements-completed: []
metrics:
  completed: 2026-12-19
  tasks: 3
  files: 3
---

# Phase 92 Plan 01: Ruling record and the D92-02 crash-matrix pin Summary

The D92-13 ruling record landed alone as the first Phase 92 commit. The crash-matrix allowlist now names exactly
the one `demo6_console.py -> run_service_entry` import, and an in-memory test proves that allowlist is load-bearing.
The regen byte pin admits that edit through a single R92-02 `POST_69_CHAIN` row, read on the tree side.

## Commits

| Id | Hash | Subject | Files |
|----|------|---------|-------|
| C92-R | 1cb9a50ecfb545913d9f4b06b015b867c8b0512a | docs(92-01): Phase 92 ruling record (D92-13; R92-01 D92-05, R92-02 D92-02 with R92-S2, R92-03 D92-08) | A 92-RULINGS.md |
| C92-X | 7b85162a2df4adaf3763783783099498caa80c93 | test(92-01): name the demo6_console entry reach in TRACKED_SRC_ENTRY_REACH (R92-02, D92-02) | M tests/test_run_service_crash_matrix.py |
| C92-G | bbc385c5231640ab932a4d9fc4a9700313627546 | test(92-01): admit the R92-02 crash-matrix edit through POST_69_CHAIN (R92-02, R92-S2, D92-02) | M tests/test_ems_v2_output_regen.py |

C92-R is the first commit after PLAN_BASE dfb6edff31 (count 1). Its `### R92-02 -- ` heading was committed before
C92-X, as R92-S2 requires.

## Evidence (scratch under C:/temp/v80-p92/plan)

- Step 0: `STEP0 OK` (N0 266, PROC 0, EXEC_COMMITS 0, CRASH_DEFS 128, ALLOW_EMPTY 1). The additive checker
  `C:/temp/v80-p92/92-additive.py` has sha256 `8272089b8b4a7b59c59db1167f8b21c1db07ea00d948f053c687564840ed6135`.
- Verbatim check: `VERBATIM_OK`.
- Pre-edit node run: the found reach set was exactly the one row
  `('hayes_verify/demo6_console.py', '<module>', 'import', 'from hayes_verify import run_service_entry as entry')`.
- Crash nodes (2): `2 passed`, EXIT=0. Whole crash file: `697 passed in 542.81s (0:09:02)`, EXIT=0. Ruff: EXIT=0.
- REGEN RED (C92-X committed, REGEN unedited): EXIT=1, `3 failed, 53 passed`, `REGEN_RED 3`. Each failure's E line is
  `tests/test_run_service_crash_matrix.py: 423016 B sha256 c126593623d98ad7 is not 420671 B sha256 cd5c97b56ceb5c0b`:
  - test_every_admitted_output_equals_a_fresh_regeneration
  - test_the_admission_chain_is_load_bearing
  - test_the_frozen_phase_67_step_is_load_bearing
- REGEN GREEN: `58 passed in 248.02s (0:04:08)`, EXIT=0. Verify set (line-length regression plus the 2 crash nodes):
  `10 passed`, EXIT=0. Ruff on REGEN: EXIT=0.
- Additive: `ADDITIVE_OK tests/test_ems_v2_output_regen.py`, `ADDITIVE_OK tests/test_run_service_crash_matrix.py`.
- Porcelain was 266 after every commit.

## Supersession

Per D92-02 / R92-02, the R91-E03 accept is superseded for the one node
`tests/test_run_service_crash_matrix.py::test_no_other_tracked_src_module_reaches_entry_or_stores_its_globals`,
which now passes. It covers nothing else.

## Agent picks (not rulings)

- **agent pick (not a ruling):** the tree-side `post_69_tree` design replaces the research's expected-side chain.
  Applying `admission_chain(final, POST_69_CHAIN)` to the expected side would break the existing assertion at :5315
  (`admitted_tree_problems(fresh, ADMISSION_CHAIN) == []` with `committed_69` absent and `_tree_bytes` patched to
  `start_bytes_69`). In that case a chained row would add a parent problem and an output problem for CRASH. Read on
  the tree side, every test that patches `_tree_bytes` gets identical inputs. `admitted_tree_problems` changed only
  in its final `return` and one docstring sentence. No CLI tree read needed rerouting.
- **agent pick (not a ruling):** the heading ids R92-01 and R92-03.
- **agent pick (not a ruling):** the shapes of the load-bearing tests:
  - `test_the_entry_reach_allowlist_is_load_bearing` sets the allowlist to empty, then adds a phantom row, through
    `monkeypatch.setitem` on the sweep's `__globals__`. It also plants three pure AST sources for two rel paths.
  - `test_the_post_69_chain_is_load_bearing` empties the chain, wraps `_tree_bytes` to add drift, and plants 4
    refused rows.

## Deviations from Plan

- **Count note in R92-01 (disclosed, not a ruling).** D92-05 and the plan say "18" CHECK91 findings, but the id
  ranges they name (CR91C-WR-01..03, CR91C-IN-01..05, CR91R-WR-01/02, CR91R-IN-01..05) expand to 15 ids.
  `91-REVIEW-CHECK91.md` and `91-REVIEW-CHECK91-R2.md` contain no other `CR91C-`/`CR91R-` id. The record lists the
  15 ids and adds a count note: it keeps "18" as the discussion states it and accepts only the named ids. The
  orchestrator or developer may want to look at this. No STOP rule covers it, and nothing was ruled.
- `admitted_tree_problems` returns `problems + step + output_problems(tree, final)`. Here `problems` already holds
  the existing halts, and `step` is the post_69_tree problem list. This is the plan's wording mapped onto the
  existing variable flow.
- No forbidden command was attempted. STATE.md, ROADMAP.md and REQUIREMENTS.md were not edited.

## Known Stubs

None.

## Self-Check: PASSED

- FOUND: 92-RULINGS.md, tests/test_run_service_crash_matrix.py, tests/test_ems_v2_output_regen.py
- FOUND commits: 1cb9a50ecf, 7b85162a2d, bbc385c523
