---
phase: 86-end-suite-disposition-closure
plan: 12
subsystem: planning-records
tags: [CDEND-01, CHECK86, R2-WR-03, gap-closure, red-first]
requires: [86-11]
provides:
  - ".planning/phases/86-end-suite-disposition-closure/86-PREREG-CHECK.py.txt (CHECK86): --classify --baseline bound to the committed 83-WREG-END.txt blob at the record's add commit (BASELINE_REL, baseline_refusal, run_classify rd seam)"
affects: [86-REVIEW round 3]
tech-stack:
  added: []
  patterns:
    - "baseline_refusal(base_raw, at, gitf): REFUSED when BASELINE_REL is absent at the add commit or the bytes differ"
    - "run_classify(..., rd=None): the baseline binding runs after the prereg binding and before frozen_pins and any pass output"
key-files:
  created:
    - .planning/phases/86-end-suite-disposition-closure/86-12-SUMMARY.md
  modified:
    - .planning/phases/86-end-suite-disposition-closure/86-PREREG-CHECK.py.txt
key-decisions:
  - "BASELINE_REL = PH83/83-WREG-END.txt, per the developer's R86-R2-G01 selection"
  - "the read commit is the record's add commit adds[0], not rec base79 (planner pick, not a ruling)"
  - "run_classify gains an rd read seam (planner pick, not a ruling)"
requirements-completed: []
requirements-contributed: [CDEND-01]
duration: 12min
completed: 2026-12-14T18:02:00Z
---

# Phase 86 Plan 12: CHECK86 round-2 gap fix (R2-WR-03) Summary

`--classify --baseline` no longer reads a file of the caller's choosing. The bytes it is given must equal the committed
blob of `.planning/phases/83-end-suite-disposition-closure/83-WREG-END.txt` (the v7.1 end-suite node record), read
through the git seam at the record's add commit. Otherwise it prints `REFUSED ...` and exits 2. This happens before
the source pins, `INFO PINS` or any pass output is read. A baseline that is missing one gone node is refused, both
through the helper and end to end through `run_classify`. The fix was written RED first. All 115 cases from C86-G5
still print `ok` under the same names and wants.

## Commits and hashes

| Item | Value |
|------|-------|
| C86-G6 (CHECK86 alone) | `c40b3a2800163d9546f194a48d5ffec3a32e5a7d` |
| CHECK86 sha256 before (C86-G5) | `9c8aa7c111a4badea289ebd0b96f4f19be6bcdcb5568e6cc8431c98320b5cb4f` |
| CHECK86 sha256 after (C86-G6) | `35db81a075fe220033c46325d90e3e5e634258f74e8005b91b4391f506d70c74` |
| END72 sha256 (C86-G4, unchanged) | `31032086bb1a5df3a39eb13f2660210fd1cbe17d0d9275636c7283f35ee37e8f` |
| SIT86 sha256 (unchanged) | `147d6a5a1811f155cb600336580ead0a3e981fa3e01b7677ef864588b0c3c857` |
| Plan sha256 | `3ff160f089ae4c463d40387f6ac17bb033130d3e3fcaaf64075582602386e962` |

## Step 0

`$SP/86-12-start.txt`: PLAN_BASE `9268192c5a`, N0 266, CHECK86/END72/SIT86 `EQUAL`, `FROZEN 0`, `STATE 0`,
`PROCESS 0`, `NOREC 0`, `ANCHOR 1`, `RULING True` (one `## R86-R2-G01` heading, one selection line),
`BASE83 b60cf40bfd01a334ba7d57295b19edda047501e130cd0605eaef99391fb22f15 EQUAL`. Before the edit:
`SELF-TEST 115/115`.

## R86-R2-G01 (verbatim from 86-R2-GAP-RULINGS.md)

> Question: Which baseline should CHECK86 `--classify` be bound to?
>
> Selection: "v7.1 end-suite record (Recommended)"
>
> Effect: `--classify` is bound to `83-WREG-END.txt` at the record's add commit, and is REFUSED otherwise. 86-09's
> `expected_gone79` check keeps reading `79-WREG-BASELINE.txt`. That two-file difference is a disclosed limit, and both
> sides fail closed. 86-12 proceeds as planned.

## Fix table

| Finding | Fix | Cases |
|---------|-----|-------|
| R2-WR-03 | module constant `BASELINE_REL = PH83 + "/83-WREG-END.txt"` | B0 `classify: the bound baseline is the v7.1 end-suite node record` |
| R2-WR-03 | `baseline_refusal(base_raw, at, gitf)`: absent blob refused, byte difference refused | B1 `classify: a baseline missing one gone node is refused`, B2 `classify: the committed v7.1 end-suite record as baseline is bound`, B3 `classify: a baseline absent at the add commit is refused` |
| R2-WR-03 | `run_classify` wiring: `base_raw = rd(baseline)`, `baseline_refusal(base_raw, adds[0], gitf)` before `frozen_pins`; `final79` over `base_raw` | B4 `classify: run_classify refuses a baseline missing one gone node` |

## RED and GREEN

RED (`$SP/86-12-selftest-red.txt`, exit 1), equal to the planner's pre-registration:

```
FAIL classify: the bound baseline is the v7.1 end-suite node record: got ['absent'] want [...83-WREG-END.txt]
FAIL classify: a baseline missing one gone node is refused: got ['absent baseline_refusal'] want ['REFUSED']
FAIL classify: the committed v7.1 end-suite record as baseline is bound: got ['absent baseline_refusal'] want []
FAIL classify: a baseline absent at the add commit is refused: got ['absent baseline_refusal'] want ['REFUSED absent']
FAIL classify: run_classify refuses a baseline missing one gone node: got ['absent rd seam'] want ['REFUSED', 'rc 2']
SELF-TEST 115/120
```

Error count 0; `OLD 115 RED_MISSING []`; porcelain 267.

GREEN (`$SP/86-12-selftest.txt`, exit 0): `SELF-TEST 120/120`, 0 FAIL, `GREEN_MISSING []`.

Real values (`$SP/86-12-real.txt`, exit 0):

```
REAL_BASELINE .planning/phases/83-end-suite-disposition-closure/83-WREG-END.txt b60cf40bfd01a334ba7d57295b19edda047501e130cd0605eaef99391fb22f15 10050
REAL_BOUND None
REAL_MISSING_ONE REFUSED baseline bytes are not .planning
```

Usage leg (`--classify` without `--baseline`): exit 2, first line begins `usage:` (unchanged behaviour).

Disarm legs (`$SP/86-12-disarm.txt`, in memory only):

```
DISARM D1 KILLED ['classify: a baseline missing one gone node is refused', 'classify: run_classify refuses a baseline missing one gone node']
DISARM D2 KILLED ['classify: a baseline absent at the add commit is refused']
DISARM D3 KILLED ['classify: run_classify refuses a baseline missing one gone node']
DISARM D4 KILLED ['classify: the bound baseline is the v7.1 end-suite node record', 'classify: the committed v7.1 end-suite record as baseline is bound', 'classify: a baseline absent at the add commit is refused']
```

File hygiene: `LONG 0 TAB 0 CR 0 NONASCII 0`; the `outside = ...` anchor occurs once.

## Gate at C86-G6

| Command | Exit | Output |
|---------|------|--------|
| CHECK86 `--self-test` | 0 | `SELF-TEST 120/120` |
| CHECK86 `--check-record PH/86-PREREG.json` | 2 | `REFUSED ... 86-PREREG.json is added by 0 commits, ...` |
| END72 `--self-test` | 0 | `SELF-TEST 98/98` |
| END72 `--rehearse` | 0 | `REHEARSE_OK` |
| SIT86 `--self-test` | 0 | `SELF-TEST 80/80` |
| SIT86 `--check-record ... --rev 25d5251c83...` | 0 | `UNRULED 0`, `PROBLEMS 0` |

Credential sweep `test_no_real_credential_or_key_material_in_the_repository`: `EXIT=0`, `1 passed`.

## Planner picks (not rulings)

- The read commit is the record's add commit `adds[0]` (the FROZEN of the pins), not `rec["base79"]`. Measured reason
  (planner, at 0191b6cea4): an 83-shaped `base79` (`4d73c2a404`) holds neither `83-WREG-END.txt` nor
  `79-WREG-BASELINE.txt` (`git cat-file -e` exits 128 for both).
- The `rd` read seam of `run_classify`, so B4 runs the real `run_classify` with no disk read of a record.

## Disclosed limit

86-09's `derived_problems` checks `expected_gone79` membership against `79-WREG-BASELINE.txt`, while `--classify`
now computes gone and new nodes against `83-WREG-END.txt`. Both fail closed: an unregistrable gone node is
`P86.gone_unregistered`, and a registered node outside the bound baseline is a GONE79 `P86.node_count` mismatch. This
limit is accepted by the developer's R86-R2-G01 selection "v7.1 end-suite record (Recommended)", not by the planner
or the executor.

R86-G02 stands as ruled.

## Deviations

- None in code. One observation: disarm D4 kills B0 as required and also B2 and B3. The synthetic seam holds a
  `79-WREG-BASELINE.txt` blob whose bytes differ from `syn83`, so with D4 applied B2 sees a byte difference and B3
  finds a blob. The plan's criterion is that D4 is killed by B0, and it is.
- Orchestrator pick (not a ruling): the context stop applied at 85% on the monitor, against a baseline that starts
  near 65%. It was not reached.

## Round-2 finding-to-plan map

| Finding | Plan |
|---------|------|
| R2-CR-01 | 86-10 |
| R2-WR-01 | 86-10 |
| R2-WR-02 | 86-10 |
| R2-CR-02 | 86-11 |
| R2-IN-02 | 86-11 |
| R2-WR-03 | 86-12 |
| R2-IN-01 | carried (R86-R2-V04) |
| R2-IN-03 | carried (R86-R2-V04) |

Not touched: R2-IN-01, R2-IN-03, 86-REVIEW.md IN-01..IN-08, END72, SIT86.

## Self-Check: PASSED

- `86-PREREG-CHECK.py.txt` at C86-G6 `c40b3a2800` exists and has sha256 `35db81a0...`.
- `$SP/86-12-start.txt`, `86-12-selftest-red.txt`, `86-12-selftest.txt`, `86-12-real.txt`, `86-12-disarm.txt`,
  `86-12-usage.txt`, `86-12-gate-*.txt` and `86-12-keysweep.txt` exist.
