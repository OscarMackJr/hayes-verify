---
phase: 67-full-2-0-3-re-pin-request-profile-ruled-outputs
plan: 08
subsystem: regen harness (DOUT-01) / generation 2 framework
tags: [regen, DOUT-01, R67-06, R67-03, D67-07, R66-D13, X67-02, X67-03, X67-07, X67-08, X67-09, X67-10]
requires: ["C67-T 2df4ee02fc (67-07)", "64-WOUT-EDITS.json and 64-WOUT-RULINGS.md (read only)", "67-PREREG-2.md"]
provides: ["generation 2 framework in tests/test_ems_v2_output_regen.py: frozen Phase 64 tree, START_COMMIT_67, OUTPUTS_67, --emit67, --apply67, the Phase 67 record and table readers, the R67-03 chain row", "6 new harness nodes"]
affects: [67-09, 67-10, 67-11]
tech-stack:
  added: []
  patterns: ["expected tree frozen from the committed table (recorded edits, whole outputs found by recorded sha256)", "sites re-keyed by value at START_COMMIT_67 plus their 1-based position among equal lines", "chain-test strings measured by a script and copied into the test text", "disarm legs exec'd in memory against a replaced source string"]
key-files:
  created: []
  modified:
    - tests/test_ems_v2_output_regen.py
    - tests/suite_shards.json
decisions:
  - "No ruling was made here. The plan applied R67-06 and R67-03 (developer rulings) and D67-07 (an agent pick, not a developer ruling)"
requirements-completed: []
metrics:
  tasks: 2
  files: 2
  completed: 2026-11-29
---

# Phase 67 Plan 08: regen harness generation 2 framework -- Summary

The regen harness can now express Phase 67 rulings. Its Phase 64 expected tree is frozen from the committed
`64-WOUT-EDITS.json`, so the re-pinned fresh run no longer moves it. Generation 2 adds a Phase 67 site table,
an edits-table emitter, a rulings reader and `--apply67`. `ADMISSION_CHAIN` gains the R67-03 row for 67-07's hand
edit. The three 67-PREREG-2.md HARNESS nodes are green, and so are all 24 harness nodes (18 old, 6 new). One
commit, C67-G1 `e677df2293c94e3994b658967c1d1f5d183dade8`, carries the harness and the re-recorded shard counts.
No derived-literal producer was added; that is 67-09.

## Values and rulings

- Rule: `.planning/v6.6-DISPATCH-RULE.md`. CHECK66 after C67-G1: `PLANS 34`, `PROBLEMS 0`.
- PLAN sha256 `ee0b7c55d94c471f6091dbd18faeff870b90c95112a9a7af2614f4e3c3426103` (measured, matched).
- P0 `bed63b0bfd852f8ff650ecaa330dcc268aa5b18d`. PLANS_COMMIT `89b2ffca2d11ae7fc6c98de17ebf10d5991eeb76`; `git rev-list HEAD | grep -cx` = 1.
- PLAN_BASE = START_COMMIT_67 = `47de79251a061e1d98b2b797a1247b1843721f37` (measured with `git rev-parse HEAD`
  before the first write; equal to the dispatch value). `67-08-startcommit.py` bound it into the harness from
  `git rev-parse HEAD`.
- C67-T `2df4ee02fc04ecf97077fd3e32cb17fee1e8fe35`, the commit named by the new chain row.
- Checkpoint 1 (assumed per R67-02, confirmed): `**Selected (verbatim):** "New profile file (Recommended)"`, `grep -cx` = 1.
- R67-06 (developer ruling, 67-PLAN-RULINGS.md), verbatim selection: "Generation 2 in same file (Recommended)".
- D67-07 (67-CONTEXT.md, verbatim; **an agent pick, not a developer ruling**): "**D67-07 -- Extend the existing
  regen harness.** Agent pick (not a ruling), made under the developer's instruction to take the recommended option
  for this area. `tests/test_ems_v2_output_regen.py` stays the committed regeneration script (DOUT-01). Phase 67 adds
  its own edits file under the Phase 67 directory (`64-WOUT-EDITS.json` is never edited) and `ADMISSION_CHAIN` rows
  for each ruled commit (D65.1-01). A ruling is one per changed file: each whole golden (W01
  `docs/ems_v2/ems_v2_run_service_package_golden.json`, W02 `docs/run_service/TERMINAL_RECORD_GOLDEN.json`, any
  other changed golden) and each test module whose inline digest/length sites change. The planner may propose a
  different granularity only by putting it to the developer."
- Execute rulings applied: X67-02, X67-03 (900 s, on mains; every run had `PowerOnline True` and 0 venv python
  processes before it), X67-07, X67-08 (no run exceeded 900 s; the longest was the candidate run at 424 s), X67-09
  (no demo0 file was in scope here), X67-10 (state reported below).
- `64-WOUT-EDITS.json` and `64-WOUT-RULINGS.md` were read only. `PH64_UNCHANGED`, and 0 paths in the Phase 64
  directory changed since PLAN_BASE.

## Commits

| Commit | Name-status |
|---|---|
| `e677df2293` C67-G1 `test(67-08): regen harness generation 2 framework -- frozen Phase 64 tree, OUTPUTS_67, --emit67, --apply67, R67-03 chain row (R67-06)` | `M tests/suite_shards.json`, `M tests/test_ems_v2_output_regen.py` (2 paths, no deletions) |
| this SUMMARY | `.planning/phases/67-full-2-0-3-re-pin-request-profile-ruled-outputs/67-08-SUMMARY.md`, alone |

The harness at C67-G1 has sha256 `026cb1537c7d0f5522d669a50055516a13144950c1cd974360f40e5637fdf9b7`, 2446
lines, LF, no CR, and no line over 100 columns. The pre-leg form, measured during the candidate run, had sha256
`026759e4be07c7ebd11e6de23ac60a21a772339105815497580f5f3dccc8c201`; see deviation 2.

## Generation 2 contracts as built

- **Constants.** `START_COMMIT_67` is the full 40-hex PLAN_BASE. `PH67`,
  `RULINGS_RECORD_67 = PH67/67-WOUT-RULINGS.md` and `EDITS_TABLE_67 = PH67/67-WOUT-EDITS.json` are as specified.
- **Frozen Phase 64 tree** (`_edits_by_id`, `_path_bytes`, `expected_tree`):
  - An id that the passed table holds takes its recorded edits.
  - A whole output takes `frozen_whole(path, new_sha256, new_length)`. This is the committed blob whose sha256 and
    length the table records, found by walking `git rev-list START_COMMIT_67 -- <path>` newest first.
  - Only an id that the table does not hold takes the fresh regeneration. That keeps the generation-1 subset
    tests, which pass `{}`, exactly as they were.
  - Measured (`67-08-measure.py`): the frozen tree carried through the three chain rows equals the bytes at
    START_COMMIT_67 for **all 15 candidate paths** (`NOT_EQUAL_START67 []`). The W01 and W02 blobs at
    START_COMMIT_67 match the table's recorded sha256.
- **OUTPUTS_67.** A module-level tuple of `Site67(qid, origin)`: the 49 generation-1 sites under their X id. The
  ids `X01`..`X14` follow PATHS_67, which is the Phase 64 W order, so X<nn> is the file W<nn> named. W02 is the
  whole output X02, and W01 is X01, a whole output expected unchanged (R67-08).
  - `rekey_sites` / `sites_67()` resolve each site's old line to its Phase 64-ruled line, the table's `new` at its
    E63 path and line.
  - The line is the value's position-th equal line at START_COMMIT_67. The position is the site's rank by E63 line
    among the sites of its path that hold that value.
  - If the equal-line count differs from the number of sites holding the value, the result is SiteMismatch.
    Measured: 35 value groups, 0 mismatches.
- **EDITS_TABLE_67.** `phase_67_table` / `emit_67_bytes` write
  `{"version": 1, "start_commit": START_COMMIT_67, "questions": {"X..": {"path", "kind": "file", "edits": [{"line",
  "old", "new"}], "whole": null | {"old_sha256", "new_sha256", "old_length", "new_length"}}}}` with
  `json.dumps(indent=2, sort_keys=True)` plus LF. A file with no changed site gets no question.
  - `edits_table_67` parses it. It refuses a wrong version or start commit, an unknown id, a path that is not the
    id's, a non-`file` kind, and no-op edits or wholes.
- **Record readers.** `admitted_ids_67` and `halt_reasons_67` reuse the generation-1 parsers. Those were factored
  into `_admitted_ids` / `_halt_reasons`, and the generation-1 wrappers are unchanged in behaviour.
  - The heading must be `^## (X[0-9]{2}) -- (\S+)$`, and its path must equal the id's path.
  - The labels are `Accept`, `Keep old` and `Stop`, each optionally followed by ` (Recommended)`; `Accept` admits.
  - These halt Phase 67: `Stop`, `Keep old`, `Not ruled.` and a malformed heading.
- **Expected tree.** `admitted_tree_problems` = frozen Phase 64 tree -> `admission_chain(ADMISSION_CHAIN)` ->
  `phase_67_step`.
  - The record and table are read at HEAD, as generation 1 does (`committed_67`).
  - Both absent: the step is empty. Exactly one present: a problem.
  - Each admitted id must have a question equal to the emit of the fresh regeneration (else a drift problem), and
    its pre-step bytes must be its START_COMMIT_67 bytes.
- **main.**
  - `--emit67` takes `--work` outside the repository. It runs two regenerations, which must be equal, and two
    emits, which must be equal. It writes only `EDITS_TABLE_67`.
  - `--apply67 <ids>` takes `--work`. Before any regeneration it refuses when the record or table is absent, when
    the record halts, or when either does not parse (exit 3). It then plans with `apply_plan_67`, which refuses an
    id that is not admitted or has no question, any drift, and a tree that holds neither the before nor the after
    bytes. It writes only the planned paths.
  - `--out` and `--work` are still refused inside the repository. Exactly one mode is accepted.
- **Chain.** The new row is `(ENTRY_SOURCES, "2df4ee02fc04ecf97077fd3e32cb17fee1e8fe35", "R67-03")`, commented with
  R67-03, SC3 and D67-04.

## RED and GREEN

- **Baseline** (`67-08-base.txt`, before any write): `PYTEST_EXIT=1`, `2 failed, 16 passed`.
  - FAILED: `test_every_admitted_output_equals_a_fresh_regeneration` and `test_the_admission_chain_is_load_bearing`.
  - The third HARNESS node, `test_the_regeneration_does_not_depend_on_the_helper_modules_edits`, already PASSED.
    67-07 saw the same; see deviation 1.
- **RED by assertion** (`67-08-red.txt`): `test_the_phase_64_tree_is_frozen_from_its_committed_table` was written
  first, using only existing names. It gave `PYTEST_EXIT=1`, `1 failed, 18 deselected`, with
  `AssertionError: W02` — `('6a9c2aa38e3...62a755', 7374) == ('06fbadbde2c...e5a3bd', 7374)`. Generation 1 took W02
  from the fresh run. The ImportError/NameError/collection count was 0.
- The other five nodes would fail by NameError before their functions exist, so they were written together with
  them. Their RED is the in-memory disarm leg below.
- **After Task 1, before the chain row** (`67-08-task1.txt`): `3 failed, 21 passed`. Every failure was
  `tests/test_run_service_entry_sources.py: 26902 B sha256 85cdad00d7361c2f is not 30924 B sha256 1c788bf285a877ee`,
  the 67-07 hand edit without its row.
- **GREEN** (`67-08-regen.txt`, final bytes): `PYTEST_EXIT=0`, `24 passed in 69.23s`, FAILED count 0. The three
  HARNESS nodes: `PASSED test_every_admitted_output_equals_a_fresh_regeneration`,
  `PASSED test_the_admission_chain_is_load_bearing`, and
  `PASSED test_the_regeneration_does_not_depend_on_the_helper_modules_edits`.

## Disarm legs (`67-08-disarm.py`, sha256 `a2f1f5b9319606eca75277efe4597404d40c39990dafc44150c221a98bd2b5c1`)

The script execs the harness source in memory, once as read and once per replacement. It computes one fresh
regeneration under SCRATCH and runs each node's body against both. The control must PASS and the disarmed run must
raise AssertionError; any other exception counts as a failure of the script. It writes nothing in the repository.
Final run (`67-08-disarm.txt`): last line `DISARM_OK`, and the ImportError/NameError/collection count is 0.

| Node | Fixed in-memory replacement | Disarmed outcome |
|---|---|---|
| `test_the_phase_64_tree_is_frozen_from_its_committed_table` | `if entry_["kind"] in ("file", "node"):` -> `if entry_["kind"] == "node":` (generation-1 source) | AssertionError |
| `test_the_phase_67_admitted_set_is_read_from_an_answered_record` | `HALTING_67 = ("Stop", "Keep old")` -> `("Stop",)` | AssertionError |
| `test_apply67_refuses_a_halting_record` | `if halts:` (apply_plan_67) -> `if halts and False:` | AssertionError (`Regex pattern did not match.`) |
| `test_apply67_writes_only_admitted_ids` | `for qid in ids:` (apply_plan_67 write loop) -> `for qid in sorted(admitted):` | AssertionError (`X02`) |
| `test_the_phase_67_record_and_table_are_both_present_or_both_absent` | `if (record is None) != (raw is None):` -> `if False:` | AssertionError |
| `test_the_phase_67_edits_table_is_the_emit_of_a_fresh_regeneration` | `if edits or whole is not None:` -> `if True:` | AssertionError (`X01`) |

A first run after Task 1 (`67-08-disarm-task1.txt`) was `DISARM_NOT_OK`. The control of the last node failed
there, because the R67-03 row did not exist yet. Two later runs, before and after deviation 2, were both
`DISARM_OK`.

## Chain-string measurement (`67-08-chainstrings.py`, sha256 `49d58361ccd81a45e832c6fae08968e87a00d00e8694e45d458688f3a45fbb3f`)

- The script execs the harness in memory and calls `admission_chain` over the frozen tree with
  `ADMISSION_CHAIN + ADMISSION_CHAIN`. It replaces the test's changed-set line and duplicate block by exact
  replacement.
- It refuses unless the first two measured strings equal the ones the test held.
- `CHANGED` = crash_matrix, entry_sources, ledger. Measured third string:
  `tests/test_run_service_entry_sources.py: row R67-03 parent 30924 B sha256 1c788bf285a877ee is not 26902 B sha256 85cdad00d7361c2f`.
- The test now asserts the three-path set and `chained[ENTRY_SOURCES] == _blob(C67-T, ENTRY_SOURCES)`. The g1
  substring and the non-candidate and short-hash legs are unchanged.

## expected_tree byte equality

With the Phase 67 step empty, the expected tree is the frozen Phase 64 tree carried through the three chain rows.
It is byte-equal to the tree at START_COMMIT_67 for every one of the 15 candidate paths. `67-08-measure.py`
measured `NOT_EQUAL_START67 []`, and `test_the_phase_67_edits_table_is_the_emit_of_a_fresh_regeneration` asserts
it in its record-absent branch (PASSED). The 64 committed rulings admit 21 ids.

## Candidate run and judgement (`67-08-cand.txt`, `67-08-judge.py` sha256 `e12cd971d7d1007875effd1f8845ec16367ce0c17e2a74ec0e2fef7649bf05a4`)

- **Run.** One background run of 424 s, `PYTEST_EXIT=1`, `660 failed, 339 passed`. It covered 15 files:
  - `test_suite_shard_partition.py` and the 12 site modules;
  - `test_run_service_entry_sources.py`;
  - `test_run_service_applicability_pin.py`, added to report X67-10;
  - the crash matrix.
- **Judgement.** `JUDGE_OK`, 999 nodes:

  | Class | Count |
  |---|---|
  | 67-PREREG-2.md DERIVED | 659 red |
  | X67-07 (`test_run_service_retained_gaps.py::test_the_null_binding_set_refusal_is_load_bearing`, DERIVED by import) | 1 red |
  | Unregistered | 0 |

- Every PREREG-2 DERIVED node of these files is still red: 659 of 659, 0 passed, 0 absent. That is expected,
  because no output is regenerated before 67-11.
- The shard partition test passed 11 of 11, including `test_the_recorded_collected_counts_sum_and_clear_the_ast_floor`.
- **X67-10.** All 11 applicability_pin nodes are still FAILED: the 10 `test_the_exact_type_check_is_load_bearing[*]`
  and `test_the_verify_applicability_binding_check_is_load_bearing`. Of that file's 25 PREREG-2 DERIVED nodes, all
  25 are red. They heal only when 67-11 applies the regeneration; 67-08 writes no output.
- The plan's verify one-liner prints exactly one `UNREGISTERED` line, the X67-07 node, because it knows only
  `cause=DERIVED`. The judge covers it.

## Collect and shard counts (R66-D13)

- One background whole-tree `--collect-only -q` gave `PYTEST_EXIT=0`, 304 file lines, 9458 nodes, and
  `test_ems_v2_output_regen.py: 24`.
- `67-08-shards.py` is the 67-07 script with only its docstring line changed (sha256 `9ea75f70...f589400`). It
  wrote shard-3 1628 -> 1634 and `unsharded_collected` 9452 -> 9458. The other shards are unchanged: 57 / 1534 /
  1498 / 1305 / 3430.
- The delta is +6, the six new harness nodes. A re-run gave delta 0 (`SHARDCOUNT_OK`).

## Lint (`67-08-lint.txt`)

`ruff check tests/test_ems_v2_output_regen.py` (no `--fix`) gave `All checks passed!` (`RUFF_EXIT=0`). Then
`tests/test_lint_line_length_regression.py` gave `8 passed`, `PYTEST_EXIT=0`.

## Delta checks (after C67-G1)

- PORC_SAME: 268 lines, `cmp` equal to `67-08-porc-before.txt`.
- REFS_SAME: origin/main `ee9aa255451591e1e64c611b2ffbcb6e60e43ede`.
- CHECK66: `PLANS 34`, `PROBLEMS 0`.
- `git diff --name-only HEAD -- src tests schemas docs` prints only the X67-02 path `tests/demo3_run_request_draft.py`.
- 0 venv python processes remain.
- Every SCRATCH script has `grep -c '\.\./ems'` = 0: `67-08-disarm.py`, `67-08-chainstrings.py`,
  `67-08-shards.py`, `67-08-judge.py`, `67-08-startcommit.py` (sha256 `05d05361...ff57e`) and `67-08-measure.py`
  (sha256 `c3f71195...6f041`).
- Hand-revert backups: `$SCRATCH/67-08-test_ems_v2_output_regen.py.before.bytes` and
  `$SCRATCH/67-08-suite_shards.json.before.bytes`, each `cmp`-equal to `git show HEAD:<path>` at the start. They
  were not used.

## Deviations from Plan

1. **Only 2 of the 3 HARNESS nodes were red at the start.**
   `test_the_regeneration_does_not_depend_on_the_helper_modules_edits` already PASSED before any edit, as 67-07
   also measured; PREREG-2 measured it red under the plugin. It is PASSED after the change.
2. **One leg was added after the candidate run.** `test_apply67_writes_only_admitted_ids` gained an in-memory leg
   checking that the expected tree's Phase 67 step applies exactly the admitted ids' questions and reports drift.
   It adds no node, so the collect count is unchanged.
   - The harness and the disarm script were re-run on the final bytes: `24 passed` and `DISARM_OK`. Lint was re-run.
   - The candidate run's files do not import the harness, so that run stands.
   - The pre-leg file is `026759e4...`. The committed file is `026cb153...`.
3. **Contract choices the plan left open.** Each is disclosed here, and none is a ruling:
   - X ids are fixed per path in the Phase 64 W order: X<nn> is W<nn>'s file, and unchanged files keep an id but
     get no question.
   - The record and table are read at HEAD, like generation 1.
   - The record heading's path must equal the id's path.
   - `OUTPUTS_67` holds each site's generation-1 origin. Its line and old value are resolved lazily from git, so no
     line number or value is typed.
4. **The Phase 67 step runs after the chain.** If a later ruled hand edit to a candidate path lands after a Phase 67
   apply, its row's parent will be the post-apply bytes. The step's check that pre-step bytes equal START_COMMIT_67
   will then report a problem. RESEARCH § 5.3 / Pitfall 4 sequencing is still the later plans' responsibility.
5. **X67-02:** the pre-existing ` M tests/demo3_run_request_draft.py` is exempt, and its porcelain line is
   unchanged (PORC_SAME).

## Threat register (T-67-08-01..07)

- T-01: `test_apply67_writes_only_admitted_ids` and `test_apply67_refuses_a_halting_record` PASS, and their disarm
  legs give AssertionError.
- T-02: `test_the_phase_64_tree_is_frozen_from_its_committed_table` PASSES, and its disarm leg gives AssertionError.
- T-03: `PH64_UNCHANGED`.
- T-04: `test_every_admitted_output_equals_a_fresh_regeneration` and `test_the_admission_chain_is_load_bearing`
  PASSED in the final harness run.
- T-05: `test_the_phase_67_record_and_table_are_both_present_or_both_absent` PASSES, and its disarm leg gives
  AssertionError.
- T-06: `DISARM_OK`.
- T-07: `test_the_recorded_collected_counts_sum_and_clear_the_ast_floor` PASSED in `67-08-cand.txt`.

## Known Stubs

None. The derived-literal producers are 67-09 by plan, not stubs.

## Self-Check: PASSED

- C67-G1 `e677df2293` is in `git log` and lists exactly the two paths.
- `START_COMMIT_67` line count 1; the six new test definitions count 6; lines over 100 columns 0.
- SCRATCH holds `67-08-base.txt`, `67-08-red.txt`, `67-08-task1.txt`, `67-08-regen.txt`, `67-08-disarm.txt`,
  `67-08-cand.txt`, `67-08-judge.txt`, `67-08-collect.txt`, `67-08-shards.txt`, `67-08-chainstrings.txt` and
  `67-08-lint.txt`.
