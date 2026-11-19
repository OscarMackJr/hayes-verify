# Phase 55 -- Pre-registration of the governed run (KGATE-02, R55-06)

Status: written by the 55-06 executor from tool output, copied verbatim, before F. It rules on
nothing; every ruling of the phase is the developer's and lives in its own record.

**PLAN_BASE:** 6f679c6cc0467b7e9c3b526098a7bcd62b8a2733

**N0:** 268

**Whole-tree collected:** 8989

**Per-shard collected:** shard-1 57, shard-2 1534, shard-3 1239, shard-4 1498, shard-5 1305, shard-6 3356

**Run order:** shard-1,shard-2,shard-3,shard-4,shard-5,shard-6

## Collections

Taken at the tree of this commit (tests/, scripts/ and src/ unchanged by it apart from the two
v62 estimate rows), each with
`./.venv/Scripts/python.exe -m pytest -q --collect-only -p tests.aa4_suite_netblock [<files>]`,
the files of each shard read from `tests/suite_shards.json`:

```
8989 tests collected in 11.98s
shard-1 57 tests collected in 0.34s
shard-2 1534 tests collected in 10.83s
shard-3 1239 tests collected in 4.35s
shard-4 1498 tests collected in 4.29s
shard-5 1305 tests collected in 4.57s
shard-6 3356 tests collected in 9.81s
```

`./.venv/Scripts/python.exe scripts/suite_shard_tools.py collect-check --whole ... --shard ...` (six):

```
whole 8989 shards [57, 1534, 1239, 1498, 1305, 3356]
PROBLEMS 0
```

## Floor probe

`./.venv/Scripts/python.exe -B .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-SHARD-FLOOR-PROBE.py.txt`:

```
shard-1 recorded 46 floor 19 margin 27
shard-2 recorded 1493 floor 786 margin 707
shard-3 recorded 1151 floor 839 margin 312
shard-4 recorded 1497 floor 897 margin 600
shard-5 recorded 1305 floor 806 margin 499
shard-6 recorded 1735 floor 1733 margin 2
['shard-6']
```

## Expected failed set at F

The nine ids of `V62_EXPECTED_FAILED_IDS` in `scripts/suite_shard_tools.py`, in the tool's own
order, each with its shard by manifest lookup in `tests/suite_shards.json`:

```
shard-3 tests/test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest
shard-6 tests/test_demo1a_certification_replay.py::test_each_golden_replays_through_the_entry_point_and_reproduces
shard-6 tests/test_demo1a_certification_replay.py::test_main_exits_non_zero_under_a_shadowed_hayes_verify
shard-3 tests/test_demo1a_readonly_proof.py::test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch
shard-3 tests/test_demo1a_readonly_proof.py::test_the_layers_hold_together_and_cover_what_they_claim
shard-3 tests/test_demo1a_readonly_proof.py::test_no_reflog_identity_enters_the_record
shard-5 tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build
shard-2 tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected
shard-2 tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value
```

By shard: shard-1 0, shard-2 2, shard-3 4, shard-4 0, shard-5 1, shard-6 2. The four ids the
v6.1 set holds and this set does not (#8, #9 in shard-4; #10, #11 in shard-3) are expected to
pass.

## Readiness battery

Each run `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock <files>`, one at a
time, the last line of each output as pytest printed it:

- B1 `tests/test_v62_closing_gate.py`: `23 passed in 16.24s`
- B2 `tests/test_v62_closing_packet.py`: `24 passed in 96.35s (0:01:36)`
- B3 the v6.1 gate and packet test files: `79 passed in 252.42s (0:04:12)`
- B4 `tests/test_suite_shard_six_tools.py tests/test_run_service_store_gates.py`: `173 passed in 46.64s`
- B5 the shard partition, completeness, signed-list and six-measurement tests, the line-length
  gate and the credential sweep, run after the estimate rows were refreshed: `79 passed in 45.61s`
- B6 the fourteen whole-repo walker files: `951 passed in 371.87s (0:06:11)`

B1 and B2 give the two refreshed estimate rows: `tests/test_v62_closing_gate.py` seconds 16.24,
summary line `23 passed in 16.24s`; `tests/test_v62_closing_packet.py` seconds 96.35, summary
line `24 passed in 96.35s`. No other estimate or manifest row changes.

## Gate check before the record

`./.venv/Scripts/python.exe -B .planning/phases/55-closing-gate-review-packet-governed-suite-blocking-ruling/55-GATE-CHECK.py.txt`
at HEAD, exit 1: `STATE NOT_PERFORMED`; 40 lines `ITEM <item> NOT_ASKED`; `CLOSED 0`;
`OPEN_AFTER_RULING 0`; 40 lines `PROBLEM <item>: not asked`; then

```
PROBLEM freeze: no measurement or mismatch record at HEAD
PROBLEMS 41
```

`--self-test` prints `SELF-TEST 12/12`; `--rehearse` prints `REHEARSE 5/5`.

## The freeze

F is the next commit: the developer's EMS Record 1, committed alone (R55-06). No tests/, scripts/
or src/ commit is planned before it.
