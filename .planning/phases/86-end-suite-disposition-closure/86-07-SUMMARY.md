---
phase: 86-end-suite-disposition-closure
plan: 07
subsystem: planning-records
tags: [CDEND-03, D86-07, END72, CR-01, WR-04, gap-closure, red-first]
requires: [86-06]
provides:
  - ".planning/v7.2-END-DISPOSITION-CHECK.py.txt (END72): an all-six top pass K >= 2 alone decides (D86-07), and --check watches its four working-tree inputs against HEAD (END.input_stale)"
affects: [round-2 table plan, 86-REVIEW round 2]
tech-stack:
  added: []
  patterns:
    - "parse_nodes records ran[pass] = shard set from the run headers; ALL_SHARDS = frozenset(range(1, 7)); an all-six top pass K >= 2 keeps only the nodes it ran"
    - "env seam input_equal(path): head_equal in load_env, always True in synthetic_env; check_table adds END.input_stale per failing INPUT_PATHS entry"
key-files:
  created:
    - .planning/phases/86-end-suite-disposition-closure/86-07-SUMMARY.md
  modified:
    - .planning/v7.2-END-DISPOSITION-CHECK.py.txt
key-decisions:
  - "Watching the four inputs against HEAD, not reading them at HEAD, because SIT86's tally takes disk bytes and stays byte-unchanged (planner pick, not a ruling)"
  - "The all-six clause applies only to the highest pass and only when K >= 2 (planner pick, not a ruling)"
requirements-completed: []
requirements-contributed: [CDEND-03]
duration: 25min
completed: 2026-12-14T16:35:00Z
---

# Phase 86 Plan 07: END72 gap fixes CR-01 and WR-04 Summary

END72 now implements D86-07's second sentence: if pass 2 (or any highest pass K >= 2) re-ran all six shards, that
pass alone decides. A pass-1 PASSED can no longer stand for a node the all-six pass did not collect. `--check` now
also reports `END.input_stale` for each of its four working-tree inputs that is not committed or differs from HEAD.
Both fixes were written RED first. All 78 cases from 70c09f5510 still print `ok` under their unchanged names.

## Commits and hashes

| Name | Commit | Content |
|------|--------|---------|
| C86-G1 | 642e2730a6aa9830615426455f1c119ac892a47e | END72 alone (`M .planning/v7.2-END-DISPOSITION-CHECK.py.txt`) |

- END72 sha256 before: `5f7b5a27b5154337e02aa035a50c5d0a93d87e1c8e6fbdefd65c62aba1ea37ef` (70c09f5510, `SELF-TEST 78/78`).
- END72 sha256 at C86-G1: `b4c00c462262eb1c892e146f4d6288bacc0fd8552634e60a1897b80748cbf3a2`.
- SIT86 `147d6a5a...c3c857` and CHECK86 `29cb87e3...d4c31e` are unchanged. `FROZEN=0` (CHECK83 and ENDCHK equal 7a31b0fd21).

## Fix table

| Finding | Fix | Cases that pin it | Guards |
|---------|-----|-------------------|--------|
| CR-01 (R86-V01) | the all-six clause in `parse_nodes`: `ran` per pass, `ALL_SHARDS = frozenset(range(1, 7))`, `top = max(ran, default=0)`; if `top >= 2 and ALL_SHARDS <= ran[top]`, only nodes whose deciding pass is `top` are kept. A dropped node is absent, so its FIXED row gets `END.test_not_passed` and no NODEPASS line | C1 `latest pass: a node absent from an all-six pass 2 is not passed`; C3 `latest pass: no pass-1 NODEPASS when an all-six pass 2 decides`; C4 `latest pass: an all-six pass 2 keeps only the nodes it ran` | C2 `latest pass: a node absent from a partial pass 2 keeps its pass-1 outcome`; C5 `latest pass: five pass-2 shards are not all six`; C6 `latest pass: an all-six pass 1 alone drops nothing` |
| WR-04 (R86-V04) | `INPUT_PATHS = (R84_FILE, R86_FILE, PACKET86, NODES)`; sub-id `END.input_stale` appended last to `SUBIDS`; env seam `input_equal` (`head_equal` in `load_env`, `lambda path: True` in `synthetic_env`); `check_table` adds `END.input_stale - <rel> is not committed or differs from HEAD in the working tree` per failing path. `GOV_PATHS` and its message are unchanged | W1 `inputs: a sitting ruling file that differs from HEAD`; W2 `inputs: an uncommitted node record`; W3 `inputs: the watched inputs are the rulings, the packet and the node record` | - |

## RED (written into END72 and run before any rule code)

`C:/temp/v72-p86/86-07-selftest-red.txt`, exit 1. 7 `^FAIL` lines. The count of `ImportError|SyntaxError|NameError|Traceback` is 0, and `OLD 78 RED_MISSING []`:

```
FAIL latest pass: a node absent from an all-six pass 2 is not passed: got [] want ['END.test_not_passed']
FAIL latest pass: no pass-1 NODEPASS when an all-six pass 2 decides: got NODEPASS AUD71-5 tests/test_end72_synthetic.py::test_row_00 PASS 1 PASSED want none
FAIL latest pass: an all-six pass 2 keeps only the nodes it ran: got tests/a.py::t1=1:PASSED tests/b.py::t2=2:PASSED want tests/b.py::t2=2:PASSED
FAIL inputs: a sitting ruling file that differs from HEAD: got [] want ['END.input_stale']
FAIL inputs: an uncommitted node record: got [] want ['END.input_stale']
FAIL inputs: the watched inputs are the rulings, the packet and the node record: got  want ...
FAIL no case fires END.input_stale
SELF-TEST 81/88
```

C2, C5 and C6 printed `ok` at RED. Porcelain was 267 (N0 266 plus the modified END72).

## GREEN

`C:/temp/v72-p86/86-07-selftest.txt`: `EXIT=0`, `SELF-TEST 87/87`, 0 `^FAIL` lines, `GREEN_MISSING []`.
`--rehearse`: `REHEARSE_OK`. The file is `LONG 0 TAB 0 CR 0`, ASCII only. Ruff shows the same 7 findings it shows on the
HEAD^ bytes, and no new ones.

## Probe A1/A6 (`C:/temp/v72-p86/86-07-probeA6.py`)

| Line | Before (86-07-pre-probeA6.txt) | After (86-07-post-probeA6.txt) |
|------|--------------------------------|--------------------------------|
| A1 (reviewer case A, partial pass 2) | `[] ['NODEPASS AUD71-5 tests/test_end72_synthetic.py::test_row_00 PASS 1 PASSED']` | unchanged |
| A6 (six pass-1 and six pass-2 headers) | `[] ['NODEPASS AUD71-5 tests/test_end72_synthetic.py::test_row_00 PASS 1 PASSED']` | `['END.test_not_passed'] []` |

The reviewer probe `p2_end72_edges.py` is byte-equal to its saved output both before the fix and after it (`P2_SAME`).

Inputs (`86-07-inputs.txt`): `INPUT ...84-SITTING-RULINGS.md True`, `INPUT ...86-SITTING-RULINGS.md True`,
`INPUT ...86-SITTING-PACKET.md True`, `INPUT ...86-WREG-END.txt False`, `LOAD_ENV_SEAM head_equal`.

## Disarm legs (in memory only, `86-07-disarm.txt`)

```
DISARM D1 KILLED ['latest pass: a node absent from an all-six pass 2 is not passed', 'latest pass: no pass-1 NODEPASS when an all-six pass 2 decides', 'latest pass: an all-six pass 2 keeps only the nodes it ran']
DISARM D2 KILLED ['latest pass: five pass-2 shards are not all six']
DISARM D3 SURVIVED
DISARM D4 KILLED ['inputs: a sitting ruling file that differs from HEAD', 'inputs: an uncommitted node record', 'no case fires END.input_stale']
```

D3 (the `top >= 2` condition dropped) is informational, as planned. It survives because no case has an all-six top
pass 1 with nodes outside pass 1, so C6 cannot distinguish it.

## Gate at C86-G1

Every exit is 0. The gate printed `SELF-TEST 87/87` and `REHEARSE_OK` for END72, `SELF-TEST 83/83` for CHECK86 and
`SELF-TEST 80/80` for SIT86. SIT86 `--check-record ... --rev 25d5251c83...` printed `UNRULED 0` and `PROBLEMS 0`.
The credential sweep `test_no_real_credential_or_key_material_in_the_repository` printed `EXIT=0` and `1 passed`.

## Disclosed limit (ruled: R86-G01 "All-six only, carry rest (Recommended)", `PH/86-GAP-RULINGS.md`)

Verbatim from the plan's § Design decisions:

> **Not done, and disclosed in the SUMMARY:** a node that is absent from a *partial* later pass keeps its earlier
> outcome. D86-06's touched-shards re-run is an example. A file-level or shard-level rule would turn three existing
> 86-06 cases red: `latest pass: FAILED then PASSED is passed`, `latest pass: PASSED then FAILED is not passed` and
> `latest pass: a pass-2 FAILED printed before pass 1's PASSED is not passed`, which model a pass 2 that holds one
> node. CR-01 and R86-V01 route only the all-six clause. The developer ruled this scope: R86-G01 "All-six only, carry rest (Recommended)" (`PH/86-GAP-RULINGS.md`). It is a ruled, disclosed limit, and the round-2 review routes it again.

Case C2 pins the current behaviour.

## Deviations

1. **Order of the post-fix reviewer probe (executor pick).** The plan lists the `p2_end72_edges.py` re-run among
   the Task 2 runs before the commit. Its case D runs the real `head_equal` against END72 itself, so with END72
   modified and not yet committed it would report `END.check_stale` rather than the saved "no problem". To keep
   that comparison meaningful, I ran it immediately after the C86-G1 commit. It printed `P2_SAME`. No want changed
   and no rule was relaxed.

There were no other deviations. There was no STOP.

## Not touched

Not touched: WR-05, IN-01..IN-08, 86-REVIEW-SIT IN-01..06, SIT86. STATE.md, ROADMAP.md and REQUIREMENTS.md are
unedited, and no requirement is ticked.

## Self-Check: PASSED

C86-G1 642e2730a6 exists, and END72 at HEAD hashes to `b4c00c46...cbf3a2`. All `$SP` outputs named above exist.
