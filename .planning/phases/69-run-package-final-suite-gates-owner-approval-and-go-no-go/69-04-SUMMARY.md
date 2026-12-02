---
phase: 69-run-package-final-suite-gates-owner-approval-and-go-no-go
plan: 04
subsystem: output-regeneration harness (generation 3, first half)
tags: [DSYN-01, DOUT-01, P69-A1, R69-04, R66-D13]
requires: [69-03 (C69-L), R69-04]
provides: [C69-F, frozen_67_step, _pre_label_regeneration, pre_label fixture]
affects: [69-05, 69-06, 69-07]
key-files:
  modified:
    - tests/test_ems_v2_output_regen.py
    - tests/suite_shards.json
key-decisions:
  - "Agent pick (not a ruling): the pre-label disarm is hand-written over the labelled names, not an exec of the START_COMMIT_67 blob (ruff S102; the lint suite governs noqa)"
  - "Agent pick (not a ruling): the 38-node expected red set is the R69-04 list minus the 8 output_regen nodes and minus the head-blob node (orchestrator reading under X66-U1)"
completed: 2026-12-02
---

# Phase 69 Plan 04: freeze the Phase 67 step from its committed record (C69-F) Summary

The Phase 67 step of `tests/test_ems_v2_output_regen.py` no longer reads a fresh regeneration. The
new `frozen_67_step` accepts each admitted Phase 67 id's path at its tree bytes only when their
(length, sha256) equal the after-bytes that id's ruled question was shown (`committed_ruled_67()`,
CR67-01). `admitted_tree_problems` calls it in place of `phase_67_step`. Every output_regen node is
green (37 passed), and the remaining reds equal the 38-node expected set by `cmp`.

## Fixed values

- P0 = `dfa8c9f310c532a2a9a57a08f8d0cd2007057e61`
- PLANS_COMMIT = `31ebd7586039d989c4fc22150be1a9bc2d353d2d`
- PLAN_BASE = `8c7f42398519ec039dcc6b3dcd62690ed685ec1f` (`docs(69-03): summary`)
- Plan sha256 `c2537ae4141c1fd76073338d73824fab6aea3548ca248313ff3967d03011f7b9`, the same at PLANS_COMMIT
  and in the tree. 69-PREREG.md sha256 `74fc0d2cdaa509f42fccd38ca4899b245bbb1086c8904857e18933da9dc00de2`,
  unchanged and not edited.
- Ancestry: PLANS_COMMIT 1, C69-R 1, C69-L 1. HEAD's tree holds C69-L: schema sha256 `5ef57beb…29f8`,
  module sha256 `6b9802df…26d4`. Commit window foreign count was 0 at start.
- Before-bytes: `69-04-test_ems_v2_output_regen.py.before.bytes` (sha256 `ab9eaef5…3086`, the P0 pin)
  and `69-04-suite_shards.json.before.bytes` (sha256 `9c4ac39a…57fb`). Both were taken from
  `git show PLAN_BASE:<path>` and are `cmp`-equal to the tree at start. No hand-revert was needed.

## C69-F

`9e74bea032fe63f37ebf9e55d69a964acb79223e` `test(69-04): freeze the Phase 67 step from its committed record
(DOUT-01, P69-A1)`

```text
M	tests/suite_shards.json
M	tests/test_ems_v2_output_regen.py
```

- `tests/test_ems_v2_output_regen.py`: +230 / -11. After: 185974 B, sha256
  `1108221bd21f6f3b277613858d5c8959c31fa86e7bfa594debf6e930c9708d15`, LF only (CR 0 before and after).
- `tests/suite_shards.json`: +2 / -2. After: 16394 B, sha256
  `284eef89f6a14e2424abaf120b2d3ea1248208675bfb54e273e9422505d0e40a`, LF only.

### What was added

- Module docstring paragraph "Generation 3, first half (Phase 69, P69-A1, DOUT-01)".
- `frozen_67_step(pre, *, ruled=None) -> (final, problems)`. It has the shape of `phase_67_step`
  and reads committed data only. It uses the same admission readers (`committed_67()`,
  `reasked_67(..., *committed_reask_67())`) and keeps the presence, parse, table and
  START_COMMIT_67 (WR67-02, via `_start_problem_67`) problems. A mismatch is one problem,
  `"<path>: <id> tree bytes <len> B sha256 <16> are not its ruled after <len> B sha256 <16>"`, and
  that path keeps its `pre` bytes. A non-admitted id's path keeps its chained bytes.
- `admitted_tree_problems` now runs `final, step = frozen_67_step(chained)` in place of
  `record, raw = committed_67()` and `phase_67_step(chained, fresh, record, raw, reask=...)`. The
  WR67-01 halt check is unchanged.
- `LABEL_FIELD`, `_pre_label_regeneration(work, patch)` and the module-scoped `pre_label` fixture.
  For the duration of one `regenerate` call, a `pytest.MonkeyPatch` named `disarm` sets three things
  on the terminal module: `TERMINAL_FIELDS` without the label field, a `_scalars_ok` that runs the
  labelled check over the record with the label supplied, and a `terminal_record_for` that builds
  the labelled record under the labelled names, drops the field and re-validates under the disarmed
  names. `disarm.undo()` runs in `finally`. This gives the START_COMMIT_67 behaviour.
  `src/hayes_verify/run_service_terminal.py` is byte-equal at START_COMMIT_67 and at C69-L~1
  (empty `git diff --stat`).
- `_REGENERATING_NAMES` and `_regenerating_reads(name)`: an AST walk of one module-level function's
  parameters, Names and Attributes, against the regenerating names plus every registered producer's
  `__name__`.

### New nodes

- `test_the_phase_67_tree_is_frozen_from_its_committed_record` checks four things. The admitted set
  equals `set(committed_ruled_67())`, which equals `_RULED_IDS_67` (13 ids). Each admitted path's
  tree (length, sha256) is its ruled after. `frozen_67_step(_pre_67(fresh))` gives no problem, moves
  exactly the 13 admitted paths, and moves each to its ruled after. `_regenerating_reads("frozen_67_step") == []`.
  A positive control confirms the AST check sees `parameter fresh` and `Name emit_67_bytes` in
  `phase_67_step`.
- `test_the_frozen_phase_67_step_is_load_bearing`, all in memory:
  - The pre-label regeneration's terminal golden equals the tree's ruled X02 after. The fresh
    (labelled) one does not.
  - `TERMINAL_FIELDS` has 14 fields again after the fixture.
  - One ruled after sha altered (X03, first hex digit) gives exactly one named problem. Only
    `tests/test_run_service_entry.py` stays at its `pre` bytes.
  - With `committed_67` and `committed_reask_67` disarmed (MonkeyPatch `disarm`, `undo()` in
    `finally`), the frozen step gives the START_COMMIT_67 bytes for all 13 ruled paths, and the tree
    gate names exactly those 13 paths.
  - Once restored, both the frozen step and the tree gate are clean.

### Edited existing nodes (before -> after)

No assertion text was changed in any existing node. Each edit changes only the regeneration a
Phase 67 comparison reads.

| Node | Before | After |
|---|---|---|
| `test_the_admission_chain_is_load_bearing` | `def ...(fresh: dict) -> None:`; `stepped = phase_67_step(chained, fresh, *committed_67(), reask=committed_reask_67())[0]` | `def ...(fresh: dict, pre_label: dict) -> None:`; `stepped = phase_67_step(chained, pre_label, *committed_67(), reask=committed_reask_67())[0]`; added `assert frozen_67_step(chained)[0][CRASH] == stepped[CRASH]`. The disarmed five-problem list and the other assertions are unchanged. |
| `test_apply67_writes_only_admitted_ids` | `(fresh: dict)` | `(pre_label: dict)` + first line `fresh = pre_label  # P69-A1: ...`; assertions unchanged |
| `test_apply67_plans_a_reask_id_only_under_its_reask_record` | `(fresh: dict)` | `(pre_label: dict)` + `fresh = pre_label`; assertions unchanged |
| `test_the_phase_67_edits_table_is_the_emit_of_a_fresh_regeneration` | `(fresh: dict)` | `(pre_label: dict)` + `fresh = pre_label`. Assertions unchanged, including `assert raw == emitted`: the committed 67-WOUT-EDITS.json is byte-equal to the pre-label emit. |
| `test_admission_is_bound_to_the_ruled_after_bytes` | `(fresh: dict, monkeypatch)` | `(pre_label: dict, monkeypatch)` + `fresh = pre_label` after the docstring. Assertions unchanged. Its fail-closed leg's `admitted_tree_problems` now reaches `frozen_67_step`, which yields the same `Phase 67: the Phase 67 packet is not committed`. |
| `test_the_ruled_bytes_binding_is_load_bearing` | `(fresh: dict, monkeypatch)` | `(pre_label: dict, monkeypatch)` + `fresh = pre_label`; assertions unchanged (`failed == [True, True, True]`) |
| `test_apply67_refuses_a_path_not_at_its_start_commit_bytes` | `(fresh: dict, monkeypatch)` | `(pre_label: dict, monkeypatch)` + `fresh = pre_label`; assertions unchanged |
| `test_every_admitted_output_equals_a_fresh_regeneration` | text unchanged | It is green through `admitted_tree_problems` -> `frozen_67_step`. |

No admitted id, no ruling, no `ADMISSION_CHAIN` row, `REASK_IDS_67`, `_RULED_IDS_67` or record path
changed. The diff removes 11 lines, all listed above.

## Measurements

| Run | Exit | Result |
|---|---|---|
| `69-04-regen-before.txt` (before editing) | 1 | 8 failed, 27 passed in 90.80 s. The reds equal the R69-04 output_regen subset by `cmp` (8 nodes). |
| ruff check (the edited file only) | - | All checks passed |
| `tests/test_lint_line_length_regression.py` | 0 | 8 passed |
| `69-04-regen-after.txt` | `PYTEST_EXIT=0` | **37 passed** in 159.86 s |
| whole-tree `--collect-only` (`69-04-collect.txt`) | 0 | **9510** tests collected, 9510 node lines, 0 unowned |
| `tests/test_suite_shard_partition.py` | 0 | 11 passed |
| moved-file modules (`69-04-moved.txt`, 9 modules) | `PYTEST_EXIT=1` | 189 failed, 700 passed in 333.32 s |

Shard counts from that single collect run: shard-1 57, shard-2 1534, **shard-3 1647** (recorded
1645; it holds `tests/test_ems_v2_output_regen.py`), shard-4 1498, shard-5 1305, shard-6 3469.
`unsharded_collected` went from 9508 to **9510**. Only these two numbers were edited (R66-D13).

### Red set

`69-04-reds.txt` holds the 189 raw FAILED lines reduced to function-level ids: 38 nodes, sha256
`34558c725000443fcb55e20fd254b271b9c5cf20a24476992187c38839845559`. It is **`cmp`-equal
(REDS_AS_PREREGISTERED)** to `69-04-expected-reds.txt`, which is 38 lines with the same sha256. That
file was built from the R69-04 block of 69-EXECUTE-RULINGS.md, whose 47-node list hashes to
`ab0a36a3fbefef6ba3fd947899b26832adf8d143bb3e8f6a38018c40745b5e04` as ruled. It drops all 8
output_regen nodes and `tests/test_run_service_crash_matrix.py::test_every_swept_src_file_matches_its_head_blob`,
which passed. None of the 21 crash-matrix nodes that R69-04 measured passing is red.

## Deviations

1. **Pre-label disarm without `exec`. Agent pick (not a ruling).** My first form compiled the
   START_COMMIT_67 module blob in memory and set its three names. `ruff check` reported S102
   (`exec`). The lint suite (`tests/test_aa4_suite_lint.py`) governs `noqa` directives, so I did not
   add a suppression. I replaced that form, before any run, with the hand-written disarm described
   above. Equivalence is shown by measurement rather than asserted: under the pre-label
   regeneration, `raw == emitted` holds against the committed 67-WOUT-EDITS.json, and the terminal
   golden equals the ruled X02 after.
2. **The plan's Task 1 awk one-liner cannot count the body.** `awk '/^def admitted_tree_problems/,/^def [a-z_]+\(/'`
   ends its range on its own first line, because that line also matches the end pattern. It prints
   0 for `frozen_67_step` here, and it prints a single line at HEAD too. Measured over the
   function's actual body (up to the next `def`): `frozen_67_step` 2 (the call plus the docstring),
   `phase_67_step(` 0. The three new definitions count 3.
3. **Expected-reds reading. Agent pick (not a ruling) under X66-U1, given by the orchestrator.** The
   plan's "§ Expected reds at 69-03 minus the output_regen nodes" is read under R69-04 as the 47-node
   R69-04 list minus the 8 output_regen nodes and minus the head-blob node. That leaves 38.
   69-PREREG.md was not edited.
4. **Harness runtime.** The extra pre-label regeneration takes the module from 90.80 s to 159.86 s,
   which is +69.06 s on shard-3. Shard `seconds` were not re-measured, because this plan edits only
   collected counts. Shard-3's recorded 3074.73 s plus 69.06 s is about 3144 s, under the 3600 s
   ceiling. 69-11's final run re-measures it.

## Agent picks (not rulings)

- Agent pick (not a ruling): each of the six rebound tests takes `pre_label` as its parameter and
  binds `fresh = pre_label` on its first body line. This keeps every assertion's text byte-identical.
- Agent pick (not a ruling): the mismatch problem text is
  `"<path>: <id> tree bytes <describe> are not its ruled after <len> B sha256 <16>"`.
- Agent pick (not a ruling): the AST check covers parameters, Names and Attributes, not only calls.
  It forbids `regenerate`, `_pre_label_regeneration`, `emit_67_bytes`, `phase_67_table`,
  `table_drift_67`, `question_bytes_67`, `phase_67_step`, `apply_plan_67`, `fresh`, `pre_label` and
  every registered producer.
- The two items in the frontmatter key-decisions.

## Delta checks (at close)

- Whole porcelain: 268 lines, `cmp`-equal before and after (PORC_SAME). Refs: `origin/main`
  `ee9aa255…3ede` before and after (REFS_SAME). Scripts: three sha256 values equal to P0
  (SCRIPTS_SAME).
- `git diff --name-only HEAD -- src tests schemas docs` prints only `tests/demo3_run_request_draft.py`.
  `git status --porcelain -- src tests schemas docs | wc -l` prints 18.
- P0 pins unchanged (`git diff --quiet P0 HEAD`): the authorization and request schemas,
  RUN_REQUEST_RULING_RECORD.json, the v4.1 consumption record and audit, `pyproject.toml`,
  `.gitignore`, `scripts/` and `tests/suite_estimates.json`. `.planning/milestones/v4.1-MILESTONE-AUDIT.md`
  is absent. There are 8 `src/hayes_verify/run_service_*.py` modules, the same as at P0.
- Paths outside `.planning/` changed since PLANS_COMMIT: C69-L's schema and module, and C69-F's two
  test-side files. Nothing else.
- STATE.md, ROADMAP.md and REQUIREMENTS.md: no change, and no tracking helper was called.

## Threat register

- T-69-04-01: `test_the_phase_67_tree_is_frozen_from_its_committed_record` passes, and so does
  `test_every_admitted_output_equals_a_fresh_regeneration` (37/37).
- T-69-04-02: `_regenerating_reads("frozen_67_step") == []` inside that test, with a positive control
  on `phase_67_step`.
- T-69-04-03: `test_the_frozen_phase_67_step_is_load_bearing` passes. An altered ruled after gives
  exactly one named problem.
- T-69-04-04: every disarm is a `pytest.MonkeyPatch` named `disarm` with `undo()` in `finally`.
  PORC_SAME.
- T-69-04-05: `tests/test_suite_shard_partition.py` passes 11/11, including
  `test_the_recorded_collected_counts_sum_and_clear_the_ast_floor`.
- T-69-04-06 (accept): offline only, under `-p tests.aa4_suite_netblock`.

## Self-Check: PASSED

- FOUND: `tests/test_ems_v2_output_regen.py`, `tests/suite_shards.json`, this file.
- FOUND: commit `9e74bea032fe63f37ebf9e55d69a964acb79223e` (C69-F).
