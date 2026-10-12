---
phase: 38-closing-gate-run-request-blocking-ruling
plan: 09
subsystem: gate
tags: [GATE-01, GATE-02, file-hygiene, pinned-list]
requires: [38-08]
provides:
  - tests/test_demo3_run_request_hygiene.py (PHASE_38_FILES, RULING_FILES, five file checks, 15 tests)
key-files:
  created:
    - tests/test_demo3_run_request_hygiene.py
  modified:
    - tests/suite_shards.json
    - .planning/phases/38-closing-gate-run-request-blocking-ruling/38-RED-OBSERVATIONS.md
metrics:
  tasks: 2
---

# Phase 38 Plan 09: Pre-gate hygiene sweep Summary

One test file puts every Phase 38 file under a pinned list and five chained checks (list, Phase 37 glob
collision, banned token or value, file shape, network import), each with a plant-stub-undo leg. The
token check reads agent-authored text only: the packet without its quote blocks, the checkpoint record
without ruling bodies, question lines and options lines, and (when it exists) the ruling record without
the developer's notes, bound slot values and rendered draft lines. No ruling record exists and none was
created; every ruled form in the tests is an in-memory or `tmp_path` text from `apply_answers` dated
2026-01-01 with typed text beginning `TEST INPUT`. No agent answered, inferred or recorded any GATE-02 item.

## Commits

- d340c3ba13 feat(38-09): pinned file list, glob-collision and shape checks, 4 tests (also `tests/suite_shards.json`)
- 4b40696192 docs(38-09): task 1 ledger
- 5d107a3633 feat(38-09): token scope, import-closure check and load-bearing legs, 15 tests
- 445b4e6b8f docs(38-09): task 2 ledger

## Observed acceptance output

- Pinned tree measured with `git diff --name-status 19dcf96036 HEAD`: 21 Phase 38 files (20 existing plus
  this plan's test file) and 3 ruling files; the plan's count of 21 equals the measured tree. No file was
  added or dropped to fit. Acceptance command printed `21 3 True True`.
- Task 1: `4 passed in 3.58s`; Phase 37 `test_the_phase_37_file_list_is_complete` and
  `test_every_test_file_is_assigned_to_exactly_one_shard`: `2 passed in 2.19s`.
- Task 2: `15 passed in 27.20s` (`-rA`, every behavior-block node on a PASSED line; five legs each
  `True False True`). `file_problems_38(...)` on the real tree is `[]`; chain order is the plan's five codes.
- Pre-gate targeted run (nineteen files, background): `312 passed in 203.03s (0:03:23)`, 0 failed, 0 errors.
  Per-file PASSED counts: live_reachable_rule 5, run_request 17, run_request_draft 10, run_request_endpoints 14,
  run_request_gate 29, run_request_hygiene 15, run_request_packet 18, run_request_ruling_builder 17. The four named
  pin tests and 8 line-length-regression tests are on PASSED lines.
- `git diff --quiet -- src docs/demo1a docs/demo1b .gitignore pyproject.toml CLAUDE.md; echo EXIT=$?` -> `EXIT=0`.
- `test -e docs/demo3/RUN_REQUEST_RULING_RECORD.json; echo EXIT=$?` -> `EXIT=1`.
- `git diff --quiet HEAD -- <checkpoint record> <packet>` -> `EXIT=0`; sha256 prefixes `108b06ee0ba55eeb6e45`
  and `57d0cbe617a4a4056a6c`, unchanged.
- ruff on the file `All checks passed!`; `_reach_offenders` `{}`; 0 lines over 100 columns. Baselines after every
  commit: porcelain 267; `git diff --quiet -- pyproject.toml src schemas contracts .gitignore` EXIT=0;
  conftest/`tests/__init__.py` count 0. Ledger commits show 0 removed lines (7 and 18 added).
  Final porcelain count 268 (N0 267 + this SUMMARY). No test process left running.

## Deviations from Plan

1. **Discovery pattern gap, exact path added.** The plan's glob `tests/test_demo3_run_request_*.py` does not
   match `tests/test_demo3_run_request.py` (no underscore after `request`). The first run of
   `test_the_phase_38_file_list_is_complete` failed on exactly that file. The exact path was added to
   `DISCOVERY_PATTERNS_38` beside the other exact paths; this tightens discovery, the pinned list is unchanged,
   nothing was loosened.
2. **On-disk disarm denied; in-memory substitution (dispatch rule 3).** Task 2's RED disarm (`_check_text`
   returns the empty string for the packet) was denied verbatim: `Permission for this action was denied by the
   Claude Code auto mode classifier. Reason: [Security Test Removal].` Not applied, not retried. Replaced by
   `test_the_packet_text_selection_is_load_bearing`, which blinds the one helper `packet.scannable_text`
   through the `monkeypatch` def parameter and undoes it (`True False True`). Floor raised from 14 to 15.
   The scratchpad backup (`086da128...`) therefore differs from the final file only by that added test.
3. **Collision leg co-reports the list check.** A planted collider file is by construction outside the pinned
   list, so for `PHASE_37_GLOB_COLLISION` the leg asserts `[FILE_LIST_DIFFERS, PHASE_37_GLOB_COLLISION]`;
   the other four legs assert exactly their own code. No name can match both a Phase 37 and a Phase 38 glob.
4. **Counts.** Test counts read as floors per the dispatch: this file holds 15 (plan: 14), the gate file 29,
   packet 18, ruling builder 17, endpoints 14.
5. `_plant_*` helpers return the listed tuple so a leg can list a planted extra file; a small structural
   difference from the Phase 37 leg table, with the plan's plant-stub-undo shape unchanged.

## Threat Flags

None. The new file imports no network-capable module (it is itself swept by `_no_network_import_38`'s
direct-import rule), writes only under `tmp_path` and a `tempfile` scratch directory, and the network-import
plant is built from fragments. T-38-90 to T-38-98 each name their enforcing test in the plan; all those tests
exist and pass in the pre-gate run. T-38-99 is accepted per the plan.

## Known Stubs

None.

## Self-Check: PASSED

Files present: `tests/test_demo3_run_request_hygiene.py`. Commits d340c3ba13, 4b40696192, 5d107a3633,
445b4e6b8f present in `git log`. No ruling record or schema exists; checkpoint record and packet byte-unchanged;
no test process running.
