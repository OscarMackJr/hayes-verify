---
phase: 71-carried-debt-cr69-wr-02-cr69-in-01-07-wr66-in66-in67-cr651
plan: 08
subsystem: regeneration harness (tests/test_ems_v2_output_regen.py)
tags: [RDEBT-02, RDEBT-03, CR69-IN-06, IN67-01, CR651-W2, CR651-W1, IN67-05]
requires: [71-07]
provides: [guarded Phase 69 table parsing, structural CHAINLEG with negative control, admission-chain ancestry and heading checks, HEAD-independent halting test]
affects: [71-09 shard counts]
key-files:
  modified: [tests/test_ems_v2_output_regen.py]
decisions:
  - "R71-11 / R71-12 applied: CHAINLEG is structural (chain_shape_problems), no size or hash-prefix literal remains"
  - "R71-E2 applied: anchors TableError :411, _git :428, _blob :436, _ruled_lines_67 :2444 (all measured equal at dispatch)"
metrics:
  completed: 2026-12-04
  tasks: 3
  files: 1
---

# Phase 71 Plan 08: Regeneration harness items Summary

The Phase 69 edits table now refuses a malformed edit, overlay or whole entry with a TableError that names the question. CHAINLEG now asserts structure (path prefixes, problem shapes, the admitted-path set, per-row admitted blobs and history order) and has a negative control. `admission_chain` now refuses a commit that is not an ancestor of HEAD, and a ruling id that is not a heading of its rulings file. The halting test no longer reads HEAD's re-ask record. All changes are in `tests/test_ems_v2_output_regen.py`.

## Commit

- **b66ce0136e** (C71-REGEN): `test(71-08): guarded Phase 69 table, structural CHAINLEG, ancestry and heading checks, HEAD-independent halting test (CR69-IN-06, IN67-01, CR651-W2, CR651-W1, IN67-05)`. `git show --name-status --format= b66ce0136e` is exactly `M	tests/test_ems_v2_output_regen.py`.
- As the plan specifies, Tasks 1 and 2 share this one commit.

## Pre-start checks

- The plan's sha256 is f151475e…1017 and matches the dispatch.
- HEAD was ab56c95838 and PORC0 was 266.
- Every pre-registered fact held, with the four anchors taken as R71-E2 corrected them (:411/:428/:436/:2444): 5320 lines, 46 nodes, the three ADMISSION_CHAIN rows at :184, and the other anchors.
- The three ruling headings are at the stated lines.
- The three chain commits are at `rev-list --reverse HEAD` positions 4610, 4648 and 4748, so they are in row order.

## Evidence

- **RED (Task 1):** `71-08-red1.txt`, selection `-k table_error`, gave `5 failed, 46 deselected`.
  - Four failures were KeyError/TypeError not raised as TableError: `KeyError: 'new'` twice, `KeyError: 'new_sha256'`, and `TypeError: 'list' object is not a mapping`.
  - The fifth was `Failed: DID NOT RAISE` for missing `line`: the parser silently accepted it.
  - There was no ImportError, NameError or AttributeError.
- **Task 1 verify** (`71-08-t1.txt`): `12 passed, 39 deselected in 54.82s`.
- **Task 2 targeted selection** (`71-08-t2.txt`): `14 passed, 38 deselected in 73.55s`, with RED line count 1.
- **In-memory RED leg:** `RED chain_shape AssertionError`. The leg went armed green, then AssertionError with `chain_shape_problems` disarmed through `pytest.MonkeyPatch.context()`, then restored green.
- **Lint:** `ruff check tests/test_ems_v2_output_regen.py` reported All checks passed. `tests/test_lint_line_length_regression.py` gave `8 passed`.
- **Acceptance greps:**
  - The six size literals: 0.
  - `if not admitted:`: 0.
  - `if raw is None:`: only the five helpers, at :473, :1544, :1848, :1880 and :2514.
  - `IN67-05`: 4.
  - `RULING_FILES`: 8.
- **Final whole-file run after the commit** (`-s`, `71-08-regen.txt`): `52 passed in 247.99s (0:04:07)`, with RED grep 1.
- **Dispatch check:** `PROBLEMS 0`, `SELF-TEST 70/70`.
- **Porcelain:** 266 after the commit, before this SUMMARY.

## Collect delta (for 71-09)

- `tests/test_ems_v2_output_regen.py` went from 46 to 52 collected (+6).
- New node ids:
  - `test_edits_table_69_reports_a_malformed_entry_as_table_error[Y02-edits-new]`
  - `...[Y02-edits-line]`
  - `...[Y01-whole-new_sha256]`
  - `...[Y10-overlay-new]`
  - `...[Y02-edits-list]`
  - `test_the_chain_shape_check_is_load_bearing`
- Renames: none.
- Existing nodes that changed outcome: none. CHAINLEG and the halting test keep their names.

## Agent picks (each "agent pick (not a ruling)")

- **Helper and constant names:** `_entry_69`, `_is_ruling_heading`, `CHAIN_PROBLEM_SHAPES`, `chain_shape_problems`, `_assert_chain_shape_refuses`, `_MALFORMED_69`.
- **Messages:**
  - `question {qid!r} has a malformed {edit|overlay|whole} entry`
  - `{path}: row {ruling} commit is not an ancestor of HEAD`
  - `{path}: row {ruling} is not a heading of {file}`, with `any file of RULING_FILES` when the id is not in the map
  - `... names no chain path`, `... takes none of the chain problem shapes`, `{path}: no problem names this chain path`
- **`RULING_FILES` shape:** `Final[dict[str, str]]` of repo-relative paths. Rulings files are read at HEAD through `_blob`.
- **`test_every_admitted_output_equals_a_fresh_regeneration`:** the now-unused `expected = expected_tree(...)` line was dropped with the dead branch, and `table` became `_table`. The alternative was a ruff F841 unused local. `admitted_tree_problems`, which the test still calls first, computes the same tree.
- **CHAINLEG additions (R71-12, "each chained row reproduces its admitted blob"):**
  - each path's last chain row's blob equals `chained[path]`;
  - the duplicated-chain leg also checks that the problem count equals the row count;
  - an unmapped ruling id (`R65-98`) leg, alongside the plan's mapped `R65-99` leg.
- **Ancestor leg:** `_blob` is patched to `pytest.fail` inside the leg. This proves the ancestor check fires before any blob read.
- **Comment wording:** the IN67-05 comments avoid the literal `if not admitted:` and `if raw is None:` strings, so the acceptance greps stay exact.

## Deviations from Plan

None that change scope.
- My first Task 1 edit script stopped on its own assertion before writing anything, because `edits_table_67` holds the same block as `edits_table_69`. I widened the anchor to the 69-only block. Nothing was written, so no revert was needed.
- No STOP occurred. No other file was edited. No harness write mode was invoked.

## Threat model

- **T-71-43:** the two CR651-W1 legs in `test_the_admission_chain_is_load_bearing`.
- **T-71-44:** `test_the_chain_shape_check_is_load_bearing`, plus the six-literal grep, which reports 0.
- **T-71-45:** `test_edits_table_69_reports_a_malformed_entry_as_table_error`.
- **T-71-46:** the halting test with `committed_reask_67` patched.
- **T-71-07:** dispatch check `PROBLEMS 0`, and the name-status audit shows one `M`.

## Self-Check: PASSED

- The commit b66ce0136e exists and touches only `tests/test_ems_v2_output_regen.py`.
- The scratch evidence files are under `C:\Users\OMack\AppData\Local\Temp\claude\s\221658000099\scratchpad\p71\` with the `71-08-` prefix.
