---
phase: 69-run-package-final-suite-gates-owner-approval-and-go-no-go
plan: 07
subsystem: output-regen apply (DOUT-01 last step), terminal record label
tags: [DOUT-01, DSYN-01, D69-02, R69-01, R69-02, R69-03, R69-05, R69-06]
requires: [69-06, 69-14]
provides: [C69-A, ruled Phase 69 outputs applied, TERMINAL_RECORD_GOLDEN.json with synthetic_controls_label]
affects: [69-08, 69-09, 69-10, 69-11, 69-12, 69-13]
key-files:
  modified:
    - docs/run_service/TERMINAL_RECORD_GOLDEN.json
    - tests/test_run_service_entry.py
    - tests/test_run_service_replay.py
    - tests/test_run_service_resume.py
    - tests/test_run_service_crash_matrix.py
    - tests/test_run_service_retained_seal.py
    - tests/test_run_service_command.py
    - tests/test_run_service_duplicate.py
    - tests/test_run_service_ledger.py
    - tests/test_run_service_terminal.py
  created:
    - .planning/phases/69-run-package-final-suite-gates-owner-approval-and-go-no-go/69-07-SUMMARY.md
decisions:
  - "Agent pick (not a ruling): the eight non-crash moved modules, terminal_gates and pins ran as one pytest invocation (210 nodes); the crash matrix, the harness and the two gate files ran as their own invocations"
  - "Agent pick (not a ruling): § Unmoved seam files were judged unchanged by the apply against PLAN_BASE/HEAD; the literal P0 diff is disclosed (four paths moved by 69-03/04/05/14 commits, as 69-PREREG.md states)"
metrics:
  completed: 2026-12-02
  tasks: 2
  files: 10
---

# Phase 69 Plan 07: apply the ruled Phase 69 outputs Summary

`--apply69 Y01..Y10` wrote exactly the ten admitted files at their ruled afters. Nothing was hand-edited and nothing
was re-measured. The terminal golden now carries `synthetic_controls_label`, and all 64 nodes of 69-PREREG.md
§ Expected greens at 69-07 passed, together with every other node of every run (971 passed, 0 failed, 0 errors).

## Fixed values

- P0 = `dfa8c9f310c532a2a9a57a08f8d0cd2007057e61`
- PLANS_COMMIT = `31ebd7586039d989c4fc22150be1a9bc2d353d2d`
- PLAN_BASE = `c1a7ed3ed494d7c644359524c914973a43b7fb9c` (69-06 SUMMARY). The PLAN's sha256 at PLANS_COMMIT and in
  the working copy is `26152386472f292d2d99ae6dfe36427d030d9b577e07681645859fa9158f3bfe`, equal to the dispatch value.
- START_COMMIT_69 = `94b96d5f9dd040d20ccb84222dcdba66f672aeaf`; C69-E = `2fe0b4b6bd98fe241f34bbcf54a10994afdb2963`
  (69-WOUT-EDITS.json sha256 `52877447d0ee45845f0164f6c5a2ef8659610dc4c9a56f30c4019f4be0c2a614`, re-measured equal);
  C69-H = `6f460ef5390cb96afc7d719cac4004aa24ea8c4b`.
- 69-WOUT-RULINGS.md sha256 `ca4dfd3658942e5ff7e185f9762e2824ae4cb79faf5c2e2a2fce322317486989` (re-measured equal).
  The ruling commits are `ba2e23f76e`, `43ef8f9c25` and `e4ab4d4e1a`. Admitted: Y01..Y10, HALTS 0 (69-06).
- Ancestry at start: PLANS_COMMIT, P0, START_COMMIT_69, C69-E, C69-H and all three ruling commits each gave `1`
  (`git rev-list HEAD | grep -cx`). Commit window `0`. Porcelain 268. `refs/remotes/origin/main` = `ee9aa255451591e1e64c611b2ffbcb6e60e43ede`.

## Commit C69-A

C69-A = `f3eb710b1d0825b3cbb2faac315f3ace14244224`
`test(69-07): apply the ruled Phase 69 outputs (DOUT-01, DSYN-01)`

```text
M	docs/run_service/TERMINAL_RECORD_GOLDEN.json
M	tests/test_run_service_command.py
M	tests/test_run_service_crash_matrix.py
M	tests/test_run_service_duplicate.py
M	tests/test_run_service_entry.py
M	tests/test_run_service_ledger.py
M	tests/test_run_service_replay.py
M	tests/test_run_service_resume.py
M	tests/test_run_service_retained_seal.py
M	tests/test_run_service_terminal.py
```

The commit contains exactly the ten paths of 69-PREREG.md § Moved files. `tests/test_ems_v2_output_regen.py` is not
in it because no figure was re-measured. The post-commit deletion check printed nothing.

## The apply

`./.venv/Scripts/python.exe tests/test_ems_v2_output_regen.py --work "$SCRATCH/69-07-work" --apply69 Y01 Y02 Y03 Y04 Y05 Y06 Y07 Y08 Y09 Y10`
ran in the background. Exit `0` (`69-07-apply.exit`). It printed exactly ten `wrote` lines, one per admitted path.
After the apply, porcelain differed from the before-file only by those ten ` M` lines.
`git diff --name-only HEAD -- src tests schemas docs` listed those ten plus the exempt `tests/demo3_run_request_draft.py`.

| Id | Path | Before (PLAN_BASE) | After written = ruled after |
|----|------|--------------------|-----------------------------|
| Y01 | `docs/run_service/TERMINAL_RECORD_GOLDEN.json` | 7374 `6a9c2aa38e3b8783...` | 7649 `c039470a2ee3cc7d42b9c0a28f7743966f91d30672e9b7fc2aa769304344f259` |
| Y02 | `tests/test_run_service_entry.py` | 66080 `dee2d1694ce7a053...` | 66080 `1f7e94e102f93f639f5c56ca64e8b84de8da220d59ed258eb570fecdd4b040b9` |
| Y03 | `tests/test_run_service_replay.py` | 39787 `c73b5295fe44ca04...` | 39787 `9253ac171c406dcc245e1f5d9509474831b392036291e8afc379ddc6375ed594` |
| Y04 | `tests/test_run_service_resume.py` | 83616 `f5233ae4d5dfdbcc...` | 83616 `cd130abd168cd1cc8310d9a43a56c73caf599f389c670521463f265eddfcc0b9` |
| Y05 | `tests/test_run_service_crash_matrix.py` | 420671 `d4f7bdc7fd15236b...` | 420671 `cd5c97b56ceb5c0b58b595bfe3c35eeea9149c379254d5cc9bab6edb37a2d06a` |
| Y06 | `tests/test_run_service_retained_seal.py` | 13426 `4da7094aca19d781...` | 13426 `09eb1bdc4430a6b267f538edc10a8011df33197b57bb6ee19907e06a44c4dfd7` |
| Y07 | `tests/test_run_service_command.py` | 54312 `084d90d9bad3a4d3...` | 54312 `9ad858dd1e638561563118ee612e981c2d4223abc74708b745a3cd4c91fad135` |
| Y08 | `tests/test_run_service_duplicate.py` | 19282 `97ce7139f581affe...` | 19282 `d35f72a0ca3d0e850e3e2456d4db29ce70f9aee5dd97626e5e567ccc67a12519` |
| Y09 | `tests/test_run_service_ledger.py` | 26466 `5799463e95b3a794...` | 26466 `ab7dadba9b3cf51a595ea26c8aa5c7ae39e3fe5e54770723f0f63461f645f2ed` |
| Y10 | `tests/test_run_service_terminal.py` | 38482 `9f1eea918efe3e68...` | 38483 `b790e55dbd44d0f452bbcc2219dfeb340374c5a8128abbc47de4fd15bcfe467b` |

- `$SCRATCH/69-07-files.py after` printed `RULED_EQUAL True` for all ten, then `AFTERS_EQUAL_RULED`. It checked each
  file's (length, sha256) against the 69-14 authoritative table, and confirmed
  `tests/test_ems_v2_output_regen.py` unchanged from its PLAN_BASE bytes.
- Before the apply, `69-07-files.py before` copied every listed file's `git show PLAN_BASE:<path>` bytes to
  `$SCRATCH/69-07-<name>.before.bytes`. That covered 11 files: the ten above plus the harness, each `TREE_EQUAL True`,
  ending `BEFORE_OK`. No revert was needed, and none was run.
- Y10 includes the three R69-03 HAND lines (86, 427, 428), written by `HAND_OVERLAY_69` inside the apply (R69-05).
- `grep -c '"synthetic_controls_label"' docs/run_service/TERMINAL_RECORD_GOLDEN.json` prints `1`.

## Re-measured literals

None. `tests/test_ems_v2_output_regen.py` was green on the applied tree (46 passed), so no load-bearing figure was
re-measured and the harness was not edited. This matches 69-14's all-function probe on the applied tree.

## Runs (one pytest at a time; each preceded by a process count of 0; exit codes from their own files)

| Run | Output | Exit | Summary line |
|-----|--------|------|--------------|
| `tests/test_ems_v2_output_regen.py` (background) | `69-07-regen.txt` | `PYTEST_EXIT=0` | `46 passed in 205.11s` |
| `tests/test_suite_shard_partition.py` + `tests/test_lint_line_length_regression.py` | `69-07-gates.txt` | `PYTEST_EXIT=0` | `19 passed in 6.95s` |
| `tests/test_run_service_crash_matrix.py` (background) | `69-07-crash.txt` | `PYTEST_EXIT=0` | `696 passed in 282.75s` |
| entry, replay, resume, retained_seal, command, duplicate, ledger, terminal, terminal_gates, pins (background) | `69-07-moved.txt` | `PYTEST_EXIT=0` | `210 passed in 83.68s` |

- Per module in the 210-node run: command 21, duplicate 13, entry 45, ledger 21, pins 9, replay 14, resume 53,
  retained_seal 9, terminal 17, terminal_gates 8.
- All runs used `-rA`. Across the four outputs, `69-07-greens.py` counted PASSED 971, FAILED 0, ERROR 0.
- The crash-matrix output has 88 lines that contain the string `FAILED`/`ERROR`. Every one is a PASSED line whose
  parameter id names a `...-FAILED.json` case; `grep -v '^PASSED '` over them prints 0.
- Ruff, run on the nine written `.py` files only: `All checks passed!`. The line-length gate is in the 19 above.
  No node was added, so `tests/suite_shards.json` was not edited.

## Green set

- `$SCRATCH/69-07-expected-greens.txt` holds the 64 node ids of 69-PREREG.md § Expected greens at 69-07, extracted,
  sorted and LF-terminated.
- `$SCRATCH/69-07-greens.txt` holds the sorted function-level ids of those nodes whose every instance PASSED:
  64 of 64, MISSING none. Its sha256 is `492fecb2e629940b6c91a8091868d62dce839f35d741cf4a654f0b094b2ffc75`.
- `cmp` prints `GREENS_AS_PREREGISTERED`.
- This includes the 21 crash-matrix nodes that R69-04 measured as already passing, and the two R69-03 nodes of
  `tests/test_run_service_terminal.py`.
- The output_regen nodes outside the prereg list also passed (46/46). So did every non-listed node of the moved
  modules. No node changed outcome to anything other than PASSED.

## Unmoved seam files (69-PREREG.md § Unmoved seam files)

| Path | `git diff --quiet HEAD --` (unchanged by the apply) | `git diff --quiet "$P0" --` |
|------|------------------------------------------------------|-----------------------------|
| `tests/suite_shards.json` | 0 | 1: moved by 69-04 `9e74bea032`, 69-05 `8d87a08394`, 69-14 `6f460ef539` |
| `src/hayes_verify/run_service_terminal.py` | 0 | 1: moved by 69-03 `a0bea12ad4` (C69-L) |
| `schemas/run_service_terminal_record.schema.json` | 0 | 1: moved by 69-03 `a0bea12ad4` (C69-L) |
| `tests/test_ems_v2_output_regen.py` | 0 | 1: moved by 69-04, 69-05, 69-14 (as above) |
| `tests/test_run_service_terminal_gates.py` | 0 | 0 |

`git diff --quiet c1a7ed3ed4 HEAD -- tests/suite_shards.json tests/test_ems_v2_output_regen.py` (with STATE.md,
ROADMAP.md and REQUIREMENTS.md) exits 0, so C69-A touched none of them.

## Delta checks

- `PORC_SAME` (porcelain before/after `cmp`, 268 lines), `REFS_SAME` (`ee9aa255...`), and `SCRIPTS_SAME` (the three
  exempt `scripts/` sha256 values equal P0's).
- `git diff --name-only HEAD -- src tests schemas docs` lists only `tests/demo3_run_request_draft.py`.
- `R6901_UNTOUCHED`: `git diff --quiet "$P0" HEAD -- docs/ems_v2/ems_v2_run_service_package_golden.json src/hayes_verify/demo3_fixture_run.py docs/demo3`.
- `PINNED_UNCHANGED`: the authorization and request schemas, `docs/demo3/RUN_REQUEST_RULING_RECORD.json`, and the two
  v4.1 records have `git diff --quiet "$P0" HEAD` exit 0. `.planning/milestones/v4.1-MILESTONE-AUDIT.md` is absent.
- Commit window: `0` at start and after C69-A.
- STATE.md, ROADMAP.md and REQUIREMENTS.md were not written. No gsd-sdk / gsd-tools `state.*`, `roadmap.*`,
  `requirements.*` or `phase.*` helper was called.
- SCRATCH scripts (`69-07-files.py`, `69-07-greens.py`): `grep -c '\.\./ems'` gives 0 for each.
- No `--basetemp`. No git undo verb. No on-disk mutant. No network, fetch or run command.

## Deviations from Plan

- **Unmoved-seam check read against HEAD as well as P0 (disclosure, not a STOP).** Task 1's action reads: "for each
  path of § Unmoved seam files, `git diff --quiet "$P0" -- <path>` exits 0". The `must_haves` truth says "byte-unchanged
  since P0".
  - Taken literally, four of the five paths exit 1. They were moved by earlier Phase 69 plans' own commits, listed
    above, and 69-PREREG.md § Unmoved seam files says so: "69-07 asserts each unchanged by the apply (69-03, 69-04
    and 69-05 edit some of them by their own plans, not by the DOUT-01 apply)".
  - The STOP rule "an unmoved listed path changed" was judged by whether the apply changed them. It did not: all
    five equal HEAD, and the one listed unmoved path, the harness, equals its PLAN_BASE bytes. Agent pick (not a ruling).
  - Every commit touching these paths since P0 is in the Phase 69 window.
- No re-measure, no hand edit, no revert.

## Agent picks (not rulings)

- Run grouping: crash matrix alone; the other eight moved modules plus terminal_gates and pins in one invocation;
  the harness alone; the two gate files together.
- The green reduction is at function level: a prereg node counts as PASSED only if every one of its parametrized
  instances PASSED and at least one instance ran.
- The unmoved-seam judgement, as described under Deviations.

## Self-Check: PASSED

- C69-A `f3eb710b1d0825b3cbb2faac315f3ace14244224` is in `git log`, and its name-status is the ten § Moved files paths.
- All ten written files are at their ruled (length, sha256), and the golden holds the label (count 1).
- This SUMMARY exists at its plan path.
