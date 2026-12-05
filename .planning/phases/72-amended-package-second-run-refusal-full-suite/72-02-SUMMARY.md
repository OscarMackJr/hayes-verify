---
phase: 72-amended-package-second-run-refusal-full-suite
plan: 02
subsystem: run-service (RREC-01 run side)
tags: [rrec-01, consumption-record, second-run-refusal, r72-e1]
requires:
  - 72-01 (C72-MEAS c6668d9ab2, VERDICT STOP)
  - R72-E1 (0311e4a9c1, "D: v6.7 id only (Recommended)")
provides:
  - store.publish_v67_consumption_record / v67_consumption_record_exists / v67_close_marker_exists
  - entry.V67_RUN_AUTHORIZATION_ID, SVC_AUTHORIZATION_EXPIRED, SVC_CONSUMPTION_RECORD_EXISTS
  - the new-start refusal (every id) and the v6.7-id write at the D44-02 point
affects:
  - plan 72-03 (fetch-side check reads the same record path and markers)
  - plan 72-09 (re-records shard counts; this plan adds 17 collected nodes in shard-6)
tech-stack:
  added: []
  patterns: [exclusive publish (mkstemp/os.write/fsync/os.link), in-memory load-bearing legs]
key-files:
  created:
    - tests/test_v67_consumption_record.py
    - .planning/phases/72-amended-package-second-run-refusal-full-suite/72-02-SUMMARY.md
  modified:
    - src/hayes_verify/run_service_store.py
    - src/hayes_verify/run_service_entry.py
    - tests/test_run_service_store_gates.py
    - tests/suite_shards.json
decisions: []
metrics:
  completed: 2026-12-05
  tasks: 3
  files: 6
---

# Phase 72 Plan 02: RREC-01 run side (v6.7 record, new-start refusal) Summary

The run service now writes `<repository_root>/.planning/v6.7-RISKMVP-CONSUMPTION.json` once,
exclusively, at its D44-02 consumption point, and only for the authorization id
`RSA-V67-RISKMVP-42AA362C`. A new start under any id is refused (exit 35) once that record or a
v6.7 close marker exists. Every existing test in the plan's verify set keeps its outcome. The one
failure is the R71-E1 node, which the plan names as an expected red.

## Commits

- C72-STORE `8694246ab8007d33052d93a928c777b13cdf138d`: `feat(72-02): store publishes the v6.7
  consumption record exclusively and checks it and the close markers (RREC-01, D72-01, D72-04,
  R72-E1)`. Name-status: `M src/hayes_verify/run_service_store.py`, `M tests/suite_shards.json`,
  `M tests/test_run_service_store_gates.py`, `A tests/test_v67_consumption_record.py`.
- C72-ENTRY `e9be38e38e545ec1b4bec175ca5709f3cccdea3c`: `feat(72-02): run service refuses a new
  start once the v6.7 record or a close marker exists and writes the record at its consumption
  point for the v6.7 id (RREC-01, D72-02, D72-04, R72-03, R72-E1)`. Name-status: `M
  src/hayes_verify/run_service_entry.py`, `M tests/test_v67_consumption_record.py`. The entry
  gates file is unchanged (two `M` lines, as the plan allows), because no entry-gate node changed.

## Ruling implemented

R72-E1 (0311e4a9c1, last section of 72-PLAN-RULINGS.md). **Option selected (verbatim):** "D: v6.7
id only (Recommended)". Option text: "Write the record at the D72-02 point only when the
authorization id is RSA-V67-RISKMVP-42AA362C. The refusal is unchanged and checks every id. 0 reds
outside the seam, plus the 4 in-seam pins. This narrows RREC-01's write to the v6.7 run, which is
the only run authorized."

Step 0 precondition, all confirmed: `tail -1 72-RREC-MEASURE.md` = `VERDICT STOP`;
`git rev-list HEAD | grep -cx 0311e4a9c1...` = `1`; `grep -c "^## R72-E1 "` = `1`; the
verbatim option grep = `1`; the plan sha256 `2eba9cbb...7fd8` matched. Every pre-registered fact
was confirmed unchanged (`SCRATCH/72-02-start.txt`): store 904 lines, entry 2212 lines, shard-6
3610/101/2180.23, unsharded 9672, `if len(remove_calls) != 1:` 1, `call sites: 2` 1, 39
`tests/test_run_service_*.py` files, and `git grep RSA-V67 -- src tests` empty.

## What was built

**Store (appended after the last line, PLAN_BASE bytes are a strict prefix):**
`V67_CONSUMPTION_RECORD_NAME`, `V67_CLOSE_MARKER_RELATIVE_PATHS`, `v67_close_marker_exists`,
`v67_consumption_record_exists`, `publish_v67_consumption_record` (mkstemp in `.planning/`, an
`os.write` loop, `os.fsync`, `os.close`, `os.link`, `_remove_temporary`; equal bytes return None,
other bytes `STORE_RECORD_EXISTS`, other OSError `STORE_WRITE_FAILED`). It is never routed through
`_publish_exclusive` and carries no authorization-id condition. Checks: `_publish_exclusive(`
count 6 = PLAN_BASE; `git diff PLAN_BASE C72-STORE -- store | grep -c "^-[^-]"` = `0`;
`grep -c RSA-V67` in the store = `0`.

**Entry:** `SVC_AUTHORIZATION_EXPIRED`, `SVC_CONSUMPTION_RECORD_EXISTS` (both in the exit-35
tuple), `V67_RUN_AUTHORIZATION_ID = "RSA-V67-RISKMVP-42AA362C"`, `_v67_start_refusal` (close marker
first, then the record), `_v67_record_bytes` (seven fields, no time, no path). In `run`, directly
after `if found is not None: return found`, the statement `code = _v67_start_refusal(repository_root)`
and its `return _envelope(reason_code=code)`. In `_run_opened`, immediately before the inner `try:`
that holds `store.publish_consumption(`, the guard `if request["run_authorization_id"] ==
V67_RUN_AUTHORIZATION_ID:` around the single `store.publish_v67_consumption_record(...)` call. The
module, `run` and `_run_opened` docstrings each got one passage citing D72-01/D72-02/D72-04/R72-03/R72-E1.
Grep results: `V67_RUN_AUTHORIZATION_ID` 2; `== V67_RUN_AUTHORIZATION_ID` 1;
`"RSA-V67-RISKMVP-42AA362C"` 1; `code = _v67_start_refusal(repository_root)` 1; the `-B3` id
grep 0; `SVC_CONSUMPTION_RECORD_EXISTS` 4; `^import os|^from os` 0; `except Exception` 6 = PLAN_BASE
(the gate counts five handlers; the sixth occurrence is unchanged pre-existing text). No new
import, `except`, `REPLAY_*` or `EXIT_*` (22 `^REPLAY_|^EXIT_` lines before and after).

**Gate-pin edit (the only one; R72-E1's 4 IN_SEAM_PIN nodes, 72-RREC-MEASURE.md § IN_SEAM pin
updates, first bullet):** in `tests/test_run_service_store_gates.py`, the new constant
`REMOVE_TEMPORARY_CALLERS: Final[frozenset[str]]` = {`"_publish_exclusive"`,
`"publish_v67_consumption_record"`}, with a comment citing R72-E1, D72-01 and 72-02. In
`record_mutation_problems`, the `if len(remove_calls) != 1:` / `else:` pair became: 0 calls ->
`call sites: 0`; 2+ calls -> `call sites: <n>` unless every enclosing function is in the allowlist
and none repeats; and every call (no longer only `remove_calls[0]`) must remove its own enclosing
function's mkstemp name. The `MUTATION_PLANTS` row `second_remove_temporary_call` is untouched and
still yields `call sites: 2` (`grep -c "call sites: 2"` = 1). `STORE_ATTRIBUTE_NAMES` is untouched.
The diff touches nothing else in that file.

## Agent picks (not rulings)

- The record path `.planning/v6.7-RISKMVP-CONSUMPTION.json` and the two marker paths
  `.planning/v6.7-MILESTONE-AUDIT.md`, `.planning/milestones/v6.7-MILESTONE-AUDIT.md`: agent pick (not a ruling).
- The record fields (`record_kind` `V67_RISKMVP_CONSUMPTION`, `schema_version` 1, `authorization_id`,
  `run_id`, `manifest_sha256`, `target_repository`, `commit_sha`; no time, no path): agent pick (not a ruling).
- Reason codes `SVC_AUTHORIZATION_EXPIRED`, `SVC_CONSUMPTION_RECORD_EXISTS`, envelope-only, exit 35: agent pick (not a ruling).
- The check and write in the store, appended after its last line (no new `run_service_*` module): agent pick (not a ruling).
- The new test file in shard-6: agent pick (not a ruling).
- The entry constant name `V67_RUN_AUTHORIZATION_ID` (its value is D72-05's id, per R72-E1): agent pick (not a ruling).
- The store-gate constant name `REMOVE_TEMPORARY_CALLERS` and the allowlist rule's shape: agent pick (not a ruling).
- Deselecting `test_every_swept_src_file_matches_its_head_blob` from Task 2's pre-commit run (Task 3
  run 1 ran it after the commit and it PASSED): agent pick (not a ruling).
- PORC0 266: agent pick (not a ruling), as 72-01.

## RED evidence

- `SCRATCH/72-02-red1.txt` (Task 1): `4 failed in 9.63s`. All four are AssertionErrors:
  `store.publish_v67_consumption_record is not defined` x2, `store.v67_close_marker_exists is not
  defined`, and `assert None == frozenset({'_publish_exclusive', 'publish_v67_consumption_record'})`.
  ImportError/NameError/AttributeError grep: `0`. The store gate file was briefly reset to its PLAN_BASE
  bytes for this run, so the allowlist test was red against the unedited gate. The edited bytes were
  then written back from `SCRATCH/72-02-storegates.edited.bytes`.
- `SCRATCH/72-02-red2.txt` (Task 2): `13 failed, 4 passed in 2.05s`. The 13 AssertionErrors are
  `entry.V67_RUN_AUTHORIZATION_ID is not defined` x7, `entry.SVC_AUTHORIZATION_EXPIRED is not
  defined` x4 and `entry.SVC_CONSUMPTION_RECORD_EXISTS is not defined` x2. ImportError/NameError/AttributeError grep: `0`.
- Load-bearing legs (`SCRATCH/72-02-t2-1.txt`, `-s`). Each leg passed armed, raised AssertionError disarmed and passed again restored:
  - `RED test_the_close_marker_refusal_is_load_bearing AssertionError`
  - `RED test_the_record_refusal_is_load_bearing AssertionError`
  - `RED test_the_record_write_is_load_bearing AssertionError`

## Summary lines (verbatim)

Task 1:
- t1-1 `tests/test_v67_consumption_record.py`: `4 passed in 0.54s`
- t1-2 `tests/test_run_service_store_gates.py`: `128 passed in 34.00s`
- t1-3 `tests/test_suite_shard_partition.py`: `11 passed in 1.98s`
- t1-4 `tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record`: `1 passed in 27.64s`
- lint: `ruff check` on the three .py files `All checks passed!`; `tests/test_lint_line_length_regression.py` `8 passed in 6.18s`

Task 2:
- t2-1 `tests/test_v67_consumption_record.py` (`-s`): `17 passed in 3.56s`
- t2-2 `tests/test_run_service_entry_gates.py`: `19 passed in 2.96s`
- t2-3 `tests/test_run_service_entry.py`: `45 passed in 20.28s`
- t2-4 `tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record`: `1 passed in 26.16s`
- lint: `ruff check` entry + test file `All checks passed!`; line-length regression `8 passed in 3.23s`
- t2-rs (all 39 `tests/test_run_service_*.py`, HEAD-blob node deselected, before C72-ENTRY):
  `1492 passed, 1 deselected in 433.89s (0:07:13)`; `^(FAILED|ERROR) ` count `0`

Task 3 (after both commits):
- v1 all 39 `tests/test_run_service_*.py`, nothing deselected: `1493 passed in 432.99s (0:07:12)`;
  `PASSED tests/test_run_service_crash_matrix.py::test_every_swept_src_file_matches_its_head_blob` grep `1`
- v2 `tests/test_ems_v2_output_regen.py`: `52 passed in 218.84s (0:03:38)`
- v3 v6/v62 packets, v67 run package, riskmvp fetch: `1 failed, 150 passed in 366.63s (0:06:06)`.
  The only FAILED line is `FAILED tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs`
  (the R71-E1 expected red).
- v4 demo1b sweep, decision-reader purity, credential sweep, line-length, and the two v61 selfkey
  nodes: `80 passed in 122.25s (0:02:02)`
- v5 shard partition, shard completeness, new file: `32 passed in 19.42s`
- `find .planning -name "v6.7-RISKMVP-*"`: no output. Dispatch check: `PROBLEMS 0`; `--self-test`:
  `SELF-TEST 70/70`. Porcelain before this SUMMARY: `266` (= PORC0).

## Collect counts (`--collect-only -q`)

| File | Before (PLAN_BASE) | After (C72-ENTRY) |
|------|--------------------|-------------------|
| tests/test_run_service_store_gates.py | 128 | 128 |
| tests/test_run_service_entry_gates.py | 19 | 19 |
| tests/test_v67_consumption_record.py | absent (0) | 17 |

`suite_shards.json`: the new file sits in shard-6 `files` in sorted position (102 files). No number
was changed, so plan 72-09 re-records the counts.

## Plan-named outcome changes

None. This plan only adds code and tests. No existing test changed outcome. The R71-E1 node was red
before this plan and is still red.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] Store module-docstring sentence removed after it shifted line-pinned sites**
- **Found during:** Task 1 (t1-2, first run: `8 failed, 120 passed`).
- **Issue:** I had added the optional module-docstring sentence the plan allows ("if the docstring
  states otherwise"). It added 3 lines and moved the store's namespace/subscript sites, which
  `STORE_NAMESPACE_SHAPES` pins by line number (`325` became `328`). The pre-registered fact had
  warned that only an append after the last line moves none.
- **Fix:** I removed the sentence, so the store is again PLAN_BASE bytes plus a pure append. Re-run:
  `128 passed`. No pin or test was edited.
- **Commit:** folded into C72-STORE before it was made. No committed step was undone.

**2. [Rule 3 - Blocking] RED for the allowlist test taken against the PLAN_BASE gate bytes**
- **Issue:** the gate edit was already in the working tree. Without a reset, the synthetic-plant
  allowlist test would have passed during RED.
- **Fix:** I saved the edited gate to `SCRATCH/72-02-storegates.edited.bytes` and wrote
  `72-02-storegates.before.bytes` back with `pathlib.write_bytes`. After RED, I wrote the edited
  bytes back. No git verb was used.

Additions beyond the plan's minimum (no outcome change):
- `test_a_record_write_failure_...` also plants an `os.link` failure in memory, inside
  `pytest.MonkeyPatch.context()`, and asserts that no temporary file remains.
- The allowlist test also checks a duplicated allowlisted caller name (`call sites: 2`) and the real store.
- `test_a_start_refused_before_the_consumption_point_writes_no_record` covers two refusals. The
  first is a `_run_opened` input-check BLOCKED (SVC_FIXTURE_CORPUS_MISMATCH). The second is a pre-run
  SVC_FIXTURE_MANIFEST_UNREADABLE. A corrected start afterwards seals and writes the record.

`ruff format --check` flags only pre-existing lines of `tests/test_run_service_store_gates.py`, none
of them in this plan's edit. The plan requires `ruff check` only, which is clean, so the format
findings were left alone.

## Threat surface

The new surface is the one store write under `<repository_root>/.planning/`, and it is in the plan's
threat model (T-72-03/09/17/18/62/63/64). Every mitigating test it names exists and passed.

## Self-Check: PASSED

- FOUND: tests/test_v67_consumption_record.py, src/hayes_verify/run_service_store.py (functions),
  src/hayes_verify/run_service_entry.py (constant, refusal, guarded write)
- FOUND: 8694246ab8 (C72-STORE), e9be38e38e (C72-ENTRY) in `git log`
