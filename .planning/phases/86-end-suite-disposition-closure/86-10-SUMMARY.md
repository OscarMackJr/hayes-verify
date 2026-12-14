---
phase: 86-end-suite-disposition-closure
plan: 10
subsystem: planning-records
tags: [CDEND-03, END72, R2-CR-01, R2-WR-01, R2-WR-02, gap-closure, red-first]
requires: [86-09]
provides:
  - ".planning/v7.2-END-DISPOSITION-CHECK.py.txt (END72): the highest all-six pass K >= 2 floors the deciding pass; strict run-header grammar; live seams in LIVE_SEAMS, pinned by self-test"
affects: [86-11, 86-12, 86-REVIEW round 3]
tech-stack:
  added: []
  patterns:
    - "parse_nodes: full = all-six passes K >= 2; floor = max(full); keep nodes whose deciding pass >= floor"
    - "load_env(read=read_text) applies the module constant LIVE_SEAMS"
key-files:
  created:
    - .planning/phases/86-end-suite-disposition-closure/86-10-SUMMARY.md
  modified:
    - .planning/v7.2-END-DISPOSITION-CHECK.py.txt
key-decisions:
  - "load_env takes a read parameter so case W5 runs the real load_env without the absent node record (planner pick, not a ruling)"
  - "RUN_RE is pass-([1-9]\\d*) shard-([1-6]); every other run header falls to the existing malformed run header problem (planner pick, not a ruling)"
requirements-completed: []
requirements-contributed: [CDEND-03]
duration: 25min
completed: 2026-12-14T17:53:00Z
---

# Phase 86 Plan 10: END72 round-2 gap fixes (R2-CR-01, R2-WR-01, R2-WR-02) Summary

END72 now applies D86-07's all-six clause from the highest pass K >= 2 that has headers for all six shards. That
pass is the floor, not only the top pass. A partial pass 3 after an all-six pass 2 can no longer bring back a pass-1
PASSED. Run headers must be `# run: pass-<k> shard-<n>`, where k is a positive integer with no leading zero and n is
1..6. `load_env`'s live seams are the module constant `LIVE_SEAMS`, and two executable self-test cases pin them.
The fix was written RED first. All 87 cases from C86-G1 still print `ok` under the same names and wants.

## Commits and hashes

| Name | Commit | Content |
|------|--------|---------|
| C86-G4 | 265f541c7c72b36284131fa5716963a57f8d745f | END72 only (`M .planning/v7.2-END-DISPOSITION-CHECK.py.txt`) |
| SUMMARY | this commit | this file only |

- END72 sha256 before (C86-G1 642e2730a6): `b4c00c462262eb1c892e146f4d6288bacc0fd8552634e60a1897b80748cbf3a2`
- END72 sha256 after (C86-G4): `31032086bb1a5df3a39eb13f2660210fd1cbe17d0d9275636c7283f35ee37e8f`
- Plan base 8d30bd08a0; PLAN_SHA `ade0fb3d3c300d4d00ba948d5c6af8af78c9158b18a3b55b642564d1916e7836` (equal to dispatch).

## Fix table

| Finding | Fix | Cases (RED -> GREEN) | Guards | Disarm |
|---------|-----|----------------------|--------|--------|
| R2-CR-01 (R86-R2-V01) | `parse_nodes`: `full = [k for k, s in ran.items() if k >= 2 and ALL_SHARDS <= s]`; when `full` exists, `floor = max(full)` and only nodes whose deciding pass is >= floor are kept | N1 `latest pass: a partial pass 3 does not revive a pass-1 PASSED over an all-six pass 2`; N4 `latest pass: an all-six pass 2 under a partial pass 3 keeps the nodes of passes 2 and 3` | N2 `latest pass: a pass-2 FAILED that a partial pass 3 did not re-run is not passed`; N3 `latest pass: a partial pass 3 PASSED after an all-six pass 2 FAILED is passed` | D1 KILLED, D2 KILLED |
| R2-WR-01 (R86-R2-V03) | `RUN_RE = re.compile(r"^# run: pass-([1-9]\d*) shard-([1-6])$")` | H1 `run header: pass-0 is END.node_record`; H2 `run header: shard-0 is END.node_record`; H3 `run header: shard-7 is END.node_record`; H4 `run header: a zero-padded pass number is END.node_record` | H5 `run header: a multi-digit pass number is accepted` | D5 KILLED, D6 KILLED |
| R2-WR-02 (R86-R2-V03) | module constant `LIVE_SEAMS` (the seven seams `load_env` passed before; `input_equal` is `head_equal`); `load_env(read=read_text)` applies it with `env.update(LIVE_SEAMS)` | W4 `inputs: the live seams bind input_equal to head_equal`; W5 `inputs: load_env applies the live input seam` | - | D7 KILLED, D8 KILLED |

The header comment gained a Plan 86-10 block. The 86-07 sentence now names the highest *all-six* pass K >= 2. The
R86-G01 limit sentence is kept verbatim. The stale 86-07 comment above the rule was replaced. It now names the floor
and keeps "a partial later pass drops nothing" only for a record with no all-six pass K >= 2. A one-line D3 role
comment sits directly above `full`. Each disarm anchor occurs exactly once in the file.

## RED and GREEN

- Step 0 (`C:/temp/v72-p86/86-10-start.txt`): N0 266; END72, CHECK86 and SIT86 all EQUAL; FROZEN 0; STATE 0;
  NOREC 0; PROCESS 0; PRE_R2_SAME True. Before the edit, `--self-test` printed `SELF-TEST 87/87`, and those 87 names
  are saved in `86-10-old-cases.txt`.
- RED (`86-10-selftest-red.txt`, the cases written into END72 before any rule code): exactly 8 FAIL lines, all at
  assertion level (count of ImportError/SyntaxError/NameError/Traceback is 0). `OLD 87 RED_MISSING []`. Last line
  `SELF-TEST 90/98`. Porcelain 267. The failing cases were:
  - `FAIL latest pass: a partial pass 3 does not revive a pass-1 PASSED over an all-six pass 2: got [] want ['END.test_not_passed']`
  - `FAIL latest pass: an all-six pass 2 under a partial pass 3 keeps the nodes of passes 2 and 3: got tests/a.py::t1=1:PASSED tests/b.py::t2=2:PASSED tests/c.py::t3=3:PASSED want ...`
  - `FAIL run header: pass-0 is END.node_record: got [] want ['END.node_record']`
  - `FAIL run header: shard-0 is END.node_record: got [] want ['END.node_record']`
  - `FAIL run header: shard-7 is END.node_record: got [] want ['END.node_record']`
  - `FAIL run header: a zero-padded pass number is END.node_record: got [] want ['END.node_record']`
  - `FAIL inputs: the live seams bind input_equal to head_equal: got False want True`
  - `FAIL inputs: load_env applies the live input seam: got absent read seam want True`
- GREEN (`86-10-selftest.txt`): exit 0, `SELF-TEST 98/98`, 0 FAIL lines, `GREEN_MISSING []`. `--rehearse` printed
  `REHEARSE_OK`. File checks: `LONG 0 TAB 0 CR 0 NONASCII 0`.

## Reviewer probes

- Before the fix, `review86r2/r2_end72.py` was run unchanged. Its output was byte-equal to `r2_end72.out`
  (`PRE_R2_SAME True`).
- After the fix, the retargeted copy `86-10-r2probe.py` wrote `86-10-post-r2.txt` and printed `PROBE_LINES_OK 15`.
  The `E5b INPUT_PATHS shrunk: KILLED` prefix count was 1. Its output, verbatim:

```
E0 control (all-six pass 2, no pass 3) ['END.test_not_passed'] []
E1 all-six pass 2 + partial pass 3 ['END.test_not_passed'] []
E1b all-six pass 2 + empty partial pass 3 header only ['END.test_not_passed'] []
E1c FAILED in all-six pass 2 + partial pass 3 ['END.test_not_passed'] ['NODEPASS AUD71-5 tests/test_end72_synthetic.py::test_row_00 PASS 2 FAILED']
E1d FAILED in all-six pass 2, PASSED in partial pass 3 [] ['NODEPASS AUD71-5 tests/test_end72_synthetic.py::test_row_00 PASS 3 PASSED']
E2 pass-0 header then all-six pass 1 without node ['END.node_record'] ['NODEPASS AUD71-5 tests/test_end72_synthetic.py::test_row_00 PASS 0 PASSED']
E2-D3new same input with `k >= 2 and ` removed (informational) ['END.node_record', 'END.test_not_passed'] []
E2b pass-0 only record ['END.node_record'] ['NODEPASS AUD71-5 tests/test_end72_synthetic.py::test_row_00 PASS 0 PASSED']
E3 '# run: pass-0 shard-1' problems 2 nodes {'tests/a.py::t': (0, 'PASSED')}
E3 '# run: pass-2 shard-0' problems 2 nodes {'tests/a.py::t': (0, 'PASSED')}
E3 '# run: pass-2 shard-7' problems 2 nodes {'tests/a.py::t': (0, 'PASSED')}
E3 '# run: pass-02 shard-01' problems 2 nodes {'tests/a.py::t': (0, 'PASSED')}
E3 '# run: pass-1 shard-1 uncounted' problems 2 nodes {'tests/a.py::t': (0, 'PASSED')}
E3 '# run: pass-10 shard-6' problems 0 nodes {'tests/a.py::t': (10, 'PASSED')}
E5 LIVE_SEAMS input_equal disarm: KILLED 1 SELF-TEST 96/98
E5c load_env override disarm: KILLED 1 SELF-TEST 97/98
E5b INPUT_PATHS shrunk: KILLED ['FAIL inputs: the watched inputs are the rulings, the packet and the node record: got .planning/phases/86-end-suite-dispo']
E6 all-six pass 2 with empty blocks ['END.test_not_passed'] ...
```

- `A6_SAME` True: `86-07-probeA6.py` output equals `86-07-post-probeA6.txt`.
- After C86-G4: `P2_SAME` True (`review86/p2_end72_edges.py`). `SEAM_SAME` True
  (`review86r2/r2_wr04_seam.py C:/temp/v72-p86/86-10-seamrepo`). The second is the real-git proof that the
  LIVE_SEAMS refactor still wires the real `head_equal`.

## Disarm legs (in memory only, `86-10-disarm.txt`)

```
DISARM D1 KILLED latest pass: a node absent from an all-six pass 2 is not passed | latest pass: no pass-1 NODEPASS when an all-six pass 2 decides | latest pass: an all-six pass 2 keeps only the nodes it ran | latest pass: a partial pass 3 does not revive a pass-1 PASSED over an all-six pass 2 | latest pass: an all-six pass 2 under a partial pass 3 keeps the nodes of passes 2 and 3 [SELF-TEST 93/98]
DISARM D2 KILLED latest pass: a partial pass 3 PASSED after an all-six pass 2 FAILED is passed | latest pass: an all-six pass 2 under a partial pass 3 keeps the nodes of passes 2 and 3 [SELF-TEST 96/98]
DISARM D3 SURVIVED [SELF-TEST 98/98]
DISARM D4 KILLED latest pass: five pass-2 shards are not all six [SELF-TEST 97/98]
DISARM D5 KILLED run header: pass-0 is END.node_record | run header: shard-0 is END.node_record | run header: shard-7 is END.node_record | run header: a zero-padded pass number is END.node_record [SELF-TEST 94/98]
DISARM D6 KILLED run header: a multi-digit pass number is accepted [SELF-TEST 97/98]
DISARM D7 KILLED inputs: the live seams bind input_equal to head_equal | inputs: load_env applies the live input seam [SELF-TEST 96/98]
DISARM D8 KILLED inputs: load_env applies the live input seam [SELF-TEST 97/98]
```

**D3 status (informational, as the plan states; recorded as it fell):** D3 removes `k >= 2 and ` and SURVIVES the
self-test (98/98). It is observable only through the probe leg E2-D3new. There, an all-six pass 1 becomes a floor
and drops the pass-0 node, so the result changes from `['END.node_record']` + `PASS 0 PASSED` to
`['END.node_record', 'END.test_not_passed']` + `[]`. No self-test case pins the `k >= 2` bound against an all-six
pass 1 that sits over a pass-0 outcome. The existing case `latest pass: an all-six pass 1 alone drops nothing` does
not kill D3, because under D3 the floor of 1 drops nothing when every node is in pass 1. This is reported as found.
It is not fixed here, because the plan names D3 informational only.

## Gate at C86-G4 (`86-10-gate-*.txt` / `.exit`)

| Command | Exit | Line |
|---------|------|------|
| END72 `--self-test` | 0 | `SELF-TEST 98/98` |
| END72 `--rehearse` | 0 | `REHEARSE_OK` |
| CHECK86 `--self-test` | 0 | `SELF-TEST 107/107` |
| CHECK86 `--check-record PH/86-PREREG.json` | 2 | `REFUSED .planning/phases/86-end-suite-disposition-closure/86-PREREG.json is added by 0 commits, needs exactly 1` |
| SIT86 `--self-test` | 0 | `SELF-TEST 80/80` |
| SIT86 `--check-record ... --rev 25d5251c83ef3b8f4fce0fdaf38b250fc1d8a36b` | 0 | `UNRULED 0`, `PROBLEMS 0` |

- Credential sweep `test_no_real_credential_or_key_material_in_the_repository`: `EXIT=0`, `1 passed`.
- SIT86 and CHECK86 sha256 equal § Fixed values. `FROZEN=0`. Porcelain was 267 from the first RED edit until
  C86-G4, and 266 after it.

## Notes

- **Disclosed note, not a ruling and not changed:** a node whose only outcome line comes before any valid header
  still gets deciding pass 0 and a NODEPASS `PASS 0` line, as before 86-10. The record now also carries
  END.node_record for the malformed header, so `--check` cannot print `PROBLEMS 0` over it (E2/E2b above).
- The `read` parameter of `load_env` is a planner pick (not a ruling).
- R86-G01 stands as ruled (unchanged). With R86-R2-V01's fix, a node absent from a partial later pass keeps its
  outcome from the highest all-six pass K >= 2, or its earlier outcome when no pass K >= 2 ran all six.
- Orchestrator pick (not a ruling): the context stop was applied at 85% on the monitor, against a baseline that
  starts near 65%. It was not reached.

## Deviations from Plan

None. The plan was executed as written.

Not touched: R2-IN-01, R2-IN-03 (carried, R86-R2-V04), 86-REVIEW.md IN-01..IN-08 (open), CHECK86, SIT86.
