---
phase: 91-human-journey-checkpoint-end-suite
plan: 07
subsystem: v8.0 end-suite committed evidence (node record and classification)
tags: [end-suite, RCEND-02, RCEND-01, D86-07, D91-16, node-record]
requires: [91-06, 91-09]
provides: [91-WREG-END.txt (the v8.0 end-suite node record, the next milestone's baseline), 91-CLASS-END.txt (CHECK91 classification FINDINGS 0)]
affects: [Phase 91 verifier and by-hand close, v8.0 close rulings]
key-files:
  created:
    - .planning/phases/91-human-journey-checkpoint-end-suite/91-WREG-END.txt
    - .planning/phases/91-human-journey-checkpoint-end-suite/91-CLASS-END.txt
    - .planning/phases/91-human-journey-checkpoint-end-suite/91-07-SUMMARY.md
  modified: []
requirements-completed: []
requirements-contributed: [RCEND-02, RCEND-01]
metrics:
  completed: 2026-12-18
---

# Phase 91 Plan 07: end-suite node record and CHECK91 classification FINDINGS 0 Summary

The run's six counted pass-1 outputs are now committed evidence. CHECK91 at C91C c8816794d7 re-classified
`$SR/effective` (`$SR` = `C:/temp/v80-p91/run`) against the v7.2 baseline `86-WREG-END.txt` and printed `FINDINGS 0`.
The result equals 91-06's last classification (`91-06-class-1-3.txt`) line for line after `INFO PINS`. The node record
was written by code through the sha-pinned CLASS72 `parse_output`. CHECK91's own `final79` read it back with 10408
nodes. Every FIXED-ledger TEST node, every store leg and every new node is PASSED in pass 1, which decides them all.

## C91-R

- Commit `704ea25314514c1a93c0885c421db305fd224d79`, `docs(91-07): end-suite node record and CHECK91 classification
  FINDINGS 0 (RCEND-02; D86-07)`. `--name-status` shows exactly two lines:
  - `A	.planning/phases/91-human-journey-checkpoint-end-suite/91-CLASS-END.txt`
  - `A	.planning/phases/91-human-journey-checkpoint-end-suite/91-WREG-END.txt`
- `91-WREG-END.txt` sha256 `2240421f0914d6d8c8bca4b9c93657559ca8b1189020a6b97e6ed75b03cebe5c`
- `91-CLASS-END.txt` sha256 `9e8bb7a053bdb6a8aa05b5636407ddf4fce344a65c40cbbad3ab3adfbeaf1157` (a CR-stripped LF copy of
  `$SP/91-07-class.txt`, 68 lines)

## Step 0 (`$SP/91-07-start.txt`, `$SP` = `C:/temp/v80-p91/plan`)

`PLAN_BASE a93abb7b5c18c8560b3081b855a9968ea92e47e1`, `N0 266`, `PROC 0`, `C91C c8816794d7c356aba89e1c156fcdf886dda2503b`,
`CHECK91_SAME 0`, `CHECK91_SHA256 f5e73f45915133a44c0be818775f8dac5b01e74cc3773b499188480f9a36ff50`, `RUNREC 1`,
`EFF_SAME 1` (six shards, each equal in `$SR/effective`, `91-windows.txt` and the run record), `NOREC 1`,
`RULINGS committed`, `FROZEN_AGREE 1` (FROZEN1 641da05b57f6fc36da60c5c73034fabc717e0fa2 in both; there is no FROZEN_R),
`PREREG PH/91-PREREG.json`, `STEP0 OK`.

## Classification tail (verbatim, `91-CLASS-END.txt`)

```
CLASS83 ABSENT_OK tests/test_v66_gate_records.py::test_the_owner_approval_record_is_absent_or_verbatim ABSENT ## renamed to tests/test_v66_gate_records.py::test_the_owner_approval_record_is_present_and_verbatim
CLASS83 KNOWN_SKIP tests/test_demo1a_run_entrypoint.py::test_the_byte_unchanged_pin_fires_on_a_revision_where_those_files_differed SKIPPED
CLASS83 WATCH_OK tests/test_ems_v2_pin_copy.py::test_the_copy_and_pin_record_were_added_after_the_verify_record_and_its_test PASSED
CLASS83 RULED tests/test_run_service_crash_matrix.py::test_no_other_tracked_src_module_reaches_entry_or_stores_its_globals FAILED ## R91-E03
INFO NEW79 291
INFO GONE79 0
COUNTS PRE 9 PRE_TIMEOUT 0 PASS_OK 40 ABSENT_OK 3 KNOWN_SKIP 1 WATCH_OK 1 RULED 3 nodes 10408
FINDINGS 0
```

The classification exited `EXIT=0`, and `CLASS_SAME True` holds against `91-06-class-1-3.txt`. The other two RULED lines are
R91-E01 and R91-E02 (lines 9 and 10).

## Task 1 lines (`$SP/91-07-verify.txt`, `91-07-record.py --check-only` over the committed files)

```
REGEN_SAME True
HEAD_SAME True
BLOCKS 6
NODES_WRITTEN 10408
READBACK_NODES 10408
FIXED_PASSED 35/35
STORE_PASSED 3/3
NEW_PASSED 291/291
RED_FAILED 11/11
LF_OK
CLASS_SAME True vs 91-06-class-1-3.txt
RECORD_OK
EXIT=0
```

The output has no `NOT_PASSED` line. `READBACK_NODES` 10408 equals the `COUNTS ... nodes 10408` figure. NEW_PASSED's
291 equals `INFO NEW79 291` (`predictions.new79`). `DIFF=0` holds for both records and STATE.md, and the porcelain
count is 266.

## Deciding pass per expected-pass node (D86-07)

There was one pass only, so pass 1 decides every node. `91-07-record.py` prints one `DECIDING <node> pass-1` line per
node: for the 35 FIXED-ledger TEST nodes and the three store legs (38 lines, all `pass-1`), and
`DECIDING_NEW pass-1 for all 291` for the new nodes. The 38 nodes are:

- `tests/test_demo5_read_model.py`: `test_a_deeply_nested_consumption_record_gives_case_b`; five params of
  `test_a_missing_run_record_key_refuses_with_a_code` (`accounting_row_no_control_id`,
  `package_control_no_control_id`, `terminal_no_manifest_sha256`, `terminal_no_package_sha256`,
  `terminal_no_terminal_state`); `test_the_missing_key_details_are_load_bearing`
- `tests/test_demo5_real_render_driver.py`: the six exit-code tests (`_exits_9`, `_after_render_exits_8`,
  `_before_render_exits_8`, `_exits_10`, the two `_exits_7_without_a_traceback`)
- `tests/test_planning_record_frontmatter.py`: 15 nodes (R-SUM, R-VAL, R-INST, floor and docstring tests)
- `tests/test_suite_precheck_scripts.py`: five nodes
- `tests/test_suite_shard_partition.py::test_every_measured_shard_is_under_the_sixty_minute_ceiling`
- `tests/test_v67_consumption_record.py::test_the_aud71_5_test_leaves_no_dangling_link`
- the store legs `tests/test_demo5_real_render.py`: `test_the_inputs_are_unchanged_by_the_render`,
  `test_the_real_render_matches_the_pinned_sha256`,
  `test_two_real_renders_are_byte_identical_and_every_check_is_clean`

## Gates (Task 2; each alone to `$SP/91-07-gate-<name>.txt`/`.exit`)

| Gate | Exit | Last line |
|---|---|---|
| CHECK91 `--self-test` | `EXIT=0` | `SELF-TEST 163/163` (CHECK91_GATE after 91-09; 0 `FAIL` lines) |
| JCHECK `--self-test` | `EXIT=0` | `SELF-TEST 51/51` |
| JCHECK `--check-record 91-CHECKPOINT-RULINGS.md --packet 91-JOURNEY-PACKET.md --require-closed` | `EXIT=0` | `PROBLEMS 0` (with `CLOSED 3/3` and `LATEST_WALKED d3507359ea97dc1441c6746238a17a4e227398c3`) |
| D91-16 recomputed | `EXIT=0` | `D91_16 641da05b57 0` (the walked commit d3507359ea; FROZEN1 is the only frozen commit) |

- Credential sweep `test_no_real_credential_or_key_material_in_the_repository`: `EXIT=0`, `1 passed in 1.15s`.
- The recurrence test `tests/test_planning_record_frontmatter.py` runs after this SUMMARY's commit. Its exit is
  in `$SP/91-07-post.exit` and is reported to the orchestrator.

## Agent picks (not rulings)

- The record header wording follows the plan's § Fixed values form: "written by code from pytest's own output via
  72-WREG-CLASSIFY.py.txt parse_output; rules on nothing". Agent pick (not a ruling).
- The CLASS file is a CR-stripped byte copy of `$SP/91-07-class.txt`, ending in a newline. Agent pick (not a ruling).
- The `# command:` line replaces `$(cat ".../files-<n>.txt")` with the file list and drops the leading `cd ... && date
  ...` prefix, as `86-20-record.py` does. Agent pick (not a ruling).
- The store legs are read from `91-PREREG.json` `store_legs`, not from a constant. `RED_FAILED` is over
  `91-PREREG.json` `expected_red` (11). `NEW` is the set of nodes outside CHECK91 `final79` over `86-WREG-END.txt`,
  the same set CHECK91 counts for NEW79. Agent pick (not a ruling).
- The D91-16 gate file prints `WALKED` and `FROZEN_COUNT` before the `D91_16` line, so the `D91_16` line is its last
  line. Agent pick (not a ruling).

## Carried items for the v8.0 close (roll-up; none is resolved here)

- **From 91-01 (D91-11, carried, not fixed):** CR90-IN-01, CR90-IN-02, CR90-IN-03, CR90-IN-04, CR90-IN-07,
  CR90G2-IN-02. Already ruled to the v8.0 close and not touched: CR89-IN-05, CR89-IN-06, CR89-IN-11, CR89G-IN-04.
  Accepted (R90-C3): CR90G-WR-02. Closed by the end suite (D91-12): CR89-IN-13 / CR90-IN-08 (shard-6 seconds
  1954.26).
- **From 91-03 (the walk):** no Accept-with-note notes were given, so the checkpoint adds no disclosed debt.
- **From 91-04 / 91-05 (91-REVIEW-CHECK91.md, Critical 0, carried):** CR91C-WR-01, CR91C-WR-02, CR91C-WR-03,
  CR91C-IN-01 .. CR91C-IN-05. 91-04 also observed that some inherited self-test labels still say "v7.1 end-suite
  record" (the CR91C-IN-01/IN-04 class).
- **From 91-06 / 91-09 (91-REVIEW-CHECK91-R2.md, Critical 0, carried):** CR91R-WR-01 (cannot fire, because there was
  no pass 2), CR91R-WR-02 (changes nothing here, because the reason in the outputs is the one R91-E01/E02 quote),
  CR91R-IN-01 .. CR91R-IN-05. CR91R-IN-02 means COUNTS `RULED 3` includes two registered reds.
- **Accepted run reds (D86-04):** R91-E01
  `tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected` (R66-C02, reason changed), R91-E02
  `tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value` (R66-C03, reason changed),
  R91-E03 `tests/test_run_service_crash_matrix.py::test_no_other_tracked_src_module_reaches_entry_or_stores_its_globals`
  (unregistered).
- **91-REVIEW.md (console review, Critical 0, Warning 2, Info 5):** CR91-WR-01, CR91-WR-02, CR91-IN-01 .. CR91-IN-05.
  No disposition for these appears in the 91-01..91-06 SUMMARIES. 91-02 records only that its rehearsal did not reach
  CR91-WR-01. They are listed here for the close rulings, and no disposition is inferred.
- **Disclosure:** CHECK91 changed after FROZEN1 under R91-E04 (91-09). CHECK91_SAME and CHECK91_GATE were checked
  against c8816794d7 and `SELF-TEST 163/163`, not against e1689213c8 and 157/157.

## Deviations from Plan

Two plan values were replaced by values the orchestrator measured, as the dispatch instructed. The records already
disclose both (91-06 SUMMARY, run record § Disclosures):
- CHECK91_GATE is `SELF-TEST 163/163`, not 157/157, and C91C is c8816794d7. This follows gap plan 91-09 under R91-E04.
- The expected NEW79 is 291 (`predictions.new79`), not the 269 the plan names for "no gap plan". `CLASS_SAME` compares
  against `91-06-class-1-3.txt`.

There were no other deviations. No STOP rule fired.

## Self-Check: PASSED

- `91-WREG-END.txt`, `91-CLASS-END.txt` and this SUMMARY exist. Commit 704ea25314 is in `git log`.
