---
phase: 86-end-suite-disposition-closure
plan: 15
subsystem: planning-records
tags: [CDEND-01, CHECK86, R5-WR-01, R5-WR-02, R5-IN-01, gap-closure, red-first]
requires: [86-14]
provides:
  - ".planning/phases/86-end-suite-disposition-closure/86-PREREG-CHECK.py.txt (CHECK86): the revision each consumer judges the derivation pins at is pinned by revision-distinct cases; the default pin table is pinned by identity on all three default paths; the self-test reads no run-rulings file from disk (rr seam)"
affects: [86-REVIEW round 6]
tech-stack:
  added: []
  patterns:
    - "run_classify(..., pins=None, pin83=None, rr=None): the run rulings are read by (rr or run_rulings_text)(run_rulings); main passes no rr"
    - "run_rulings_text(p): the file's text, or None when absent (the pre-86-15 behaviour, byte for byte)"
key-files:
  created:
    - .planning/phases/86-end-suite-disposition-closure/86-15-SUMMARY.md
  modified:
    - .planning/phases/86-end-suite-disposition-closure/86-PREREG-CHECK.py.txt
key-decisions:
  - "R5-IN-01 is closed by an rr seam that keeps the self-test off the real path, not by rewording the header (agent pick C1, not a ruling)"
  - "R5-WR-02 is pinned by rebinding the module pin table inside self_test in try/finally, with a restore case (agent pick C2, not a ruling)"
  - "the moved source is the synthetic 76-03-SUMMARY.md plus one newline; the classify add commit is 'a' * 40 (agent pick C3, not a ruling)"
requirements-completed: []
requirements-contributed: [CDEND-01]
duration: 20min
completed: 2026-12-15T03:05:00Z
---

# Phase 86 Plan 15: round-5 gap fixes (R5-WR-01, R5-WR-02, R5-IN-01) Summary

CHECK86's self-test now pins which revision `--freeze --pass 2` (FROZEN_R) and `--classify` (the record's add commit)
judge the derivation pins at. It does this with seams whose derivation bytes differ between the judged revision and
every other revision, and keeps the `at <rev>` text of the REFUSED line. The self-test also pins that the default pin
table is the module's table on the default paths of `derive_pin_problems`, `--freeze --pass 2` and `--classify`.
`run_classify` now reads the run rulings through a new `rr` seam. Its default, `run_rulings_text`, keeps production
behaviour unchanged, and the self-test never reads `86-RUN-RULINGS.md` from disk. The work was RED first, written to
the file: 2 assertion-level FAILs at `SELF-TEST 149/151`. All 141 old cases print ok at RED and at GREEN.

## Commits and hashes

| Commit | Hash | Content |
|--------|------|---------|
| C86-G10 | `599d5b5880` | CHECK86 alone. sha256 `5f29661be29f25018d8182b2d90bd48b669ea56bb09c976e3d8a8708b28903e3` -> `be7cd22765d3baac04fd69e296d660cf66f73b3ca119c89d95362258f8754c82`; `SELF-TEST 141/141` -> `SELF-TEST 151/151`; 2480 lines |
| SUMMARY | (this commit) | `docs(86-15): summary` |

RED file sha256 (not committed, measured on disk): `0789a1dffd04abdeb35895f56bc2d4fb55e085e760a9cd233b0c7c02b95ea099`,
2463 lines.

## Rulings applied (verbatim from 86-R5-ROUTE-RULINGS.md)

- `## R86-R5-V01 R5-WR-01 (CHECK86: the revision at which --freeze --pass 2 and --classify judge the derivation pins is pinned by no case)`
  Selection: "Gap plan 86-15 (Recommended)"
- `## R86-R5-V02 R5-WR-02 (CHECK86: that the default pin table is SOURCE_PINS is pinned by no case)`
  Selection: "Same gap plan (Recommended)"
- `## R86-R5-V03 R5-IN-01, R5-IN-02, R5-IN-03 and R5-IN-04`
  Selection: "IN-01 to gap, carry rest (Recommended)"

R86-G01, R86-G02, R86-R2-G01 and R86-R4-V01..V04 stand as ruled.

## Fix table

| Finding | Edits | Cases | Legs KILLED |
|---------|-------|-------|-------------|
| R5-WR-01 | E1 (`cll` `raw_` switch), E2 | U1 `freeze --pass 2: derivation sources are judged at FROZEN_R, not HEAD`; U2 `freeze --pass 2: a source moved at FROZEN_R is refused with its revision`; U3 `classify: derivation sources are judged at the add commit, not HEAD`; U4 `classify: a source moved at the add commit is refused with its revision` | R1, R2, R9 |
| R5-WR-02 | E2 | U5 `derive: the default pins accept sources on the pin table`; U6 `classify: the default pins accept sources on the pin table`; U7 `freeze --pass 2: the default pins accept sources on the pin table`; U10 `derive: the pin table is restored after the default-path cases` | R4, R5, R6 (U5..U7); S3 (U10) |
| R5-IN-01 | E1 (`rr` default in `cll`), E3, E4, E5, E6 | U8 `classify: the run rulings are read through the rr seam, not from disk`; U9 `classify: the default run-rulings reader gives a file's text, or None if absent` | S1 (U8), S2 (U9) |

## Step 0 (`C:/temp/v72-p86/86-15-start.txt`)

```
PLAN_BASE 7df52119e7995ada12e1fce5996ac2c8003eab4d
N0 266
PLAN_SHA 339431d47d183331be37613aa01a09b2f0443c6195599969f36f79fa2d554b59
CHECK86 5f29661be29f25018d8182b2d90bd48b669ea56bb09c976e3d8a8708b28903e3 EQUAL
END72 ce4cfd065d873ed77258444ef5d5348815188665aac975b63752df3143da8e0e EQUAL
SIT86 147d6a5a1811f155cb600336580ead0a3e981fa3e01b7677ef864588b0c3c857 EQUAL
CG9 5f29661be29f25018d8182b2d90bd48b669ea56bb09c976e3d8a8708b28903e3 EQUAL
FROZEN 0
STATE 0
NOREC 0
ANCHORS 1 1 1 1 1 1
RULING True
RULING_DETAIL R86-R5-V01:1/1 R86-R5-V02:1/1 R86-R5-V03:1/1
PINS6 EQUAL
PROCESS 0
RED_SHA 0789a1dffd04abdeb35895f56bc2d4fb55e085e760a9cd233b0c7c02b95ea099
GREEN_SHA be7cd22765d3baac04fd69e296d660cf66f73b3ca119c89d95362258f8754c82
C86G10 599d5b5880
```

Before edits, `--self-test` printed `SELF-TEST 141/141` (exit 0). 141 old case names are in
`C:/temp/v72-p86/86-15-c86-old-cases.txt`.

## Before-matrix (written before any case existed; the RED for U1..U7)

```
DISARM R1 SURVIVED ['SELF-TEST 141/141'] []
DISARM R2 SURVIVED ['SELF-TEST 141/141'] []
DISARM R4 SURVIVED ['SELF-TEST 141/141'] []
DISARM R5 SURVIVED ['SELF-TEST 141/141'] []
DISARM R6 SURVIVED ['SELF-TEST 141/141'] []
DISARM R9 SURVIVED ['SELF-TEST 141/141'] []
CHECK86_SHA_UNCHANGED True 5f29661be29f25018d8182b2d90bd48b669ea56bb09c976e3d8a8708b28903e3
BEFORE_EQ True 6 6
```

## RED (E1 + E2, no production code)

Exit 1. Error count (`ImportError|SyntaxError|NameError|TypeError|Traceback`) 0. `OLD 141 RED_MISSING []`.

```
FAIL classify: the run rulings are read through the rr seam, not from disk: got ['absent rr seam'] want ['classified', 'read .planning/phases/86-end-suite-disposition-closure/86-RUN-RULINGS.md']
FAIL classify: the default run-rulings reader gives a file's text, or None if absent: got ['absent run_rulings_text'] want ['None', 'text']
SELF-TEST 149/151
RED_SHA 0789a1dffd04abdeb35895f56bc2d4fb55e085e760a9cd233b0c7c02b95ea099
```

## GREEN (E1..E6)

Exit 0, `SELF-TEST 151/151`, 0 `^FAIL` lines, `OLD 141 GREEN_MISSING []`, sha256
`be7cd22765d3baac04fd69e296d660cf66f73b3ca119c89d95362258f8754c82`, 2480 lines. The file is byte-identical to the
planner's `C:/temp/v72-p86/plan86-15/green.txt`. That file was used for comparison only; every edit was made with the
Edit tool.

## Real values (`C:/temp/v72-p86/86-15-real.txt`, read-only)

```
REAL_PIN83_HEAD None
REAL_PIN83_ADD None
REAL_DERIVE_PINS []
REAL_RR_ABSENT None
REAL_FREEZE_HEAD rc 1 REFUSED 0 FREEZE_OK False
```

## After-matrix (`C:/temp/v72-p86/86-15-c86-disarm-after.txt`, verbatim)

```
DISARM R1 KILLED ['SELF-TEST 149/151'] ['classify: derivation sources are judged at the add commit, not HEAD', 'classify: a source moved at the add commit is refused with its revision']
DISARM R2 KILLED ['SELF-TEST 149/151'] ['freeze --pass 2: derivation sources are judged at FROZEN_R, not HEAD', 'freeze --pass 2: a source moved at FROZEN_R is refused with its revision']
DISARM R4 KILLED ['SELF-TEST 148/151'] ['derive: the default pins accept sources on the pin table', 'classify: the default pins accept sources on the pin table', 'freeze --pass 2: the default pins accept sources on the pin table']
DISARM R5 KILLED ['SELF-TEST 150/151'] ['freeze --pass 2: the default pins accept sources on the pin table']
DISARM R6 KILLED ['SELF-TEST 150/151'] ['classify: the default pins accept sources on the pin table']
DISARM R9 KILLED ['SELF-TEST 149/151'] ['classify: derivation sources are judged at the add commit, not HEAD', 'classify: a source moved at the add commit is refused with its revision']
DISARM S1 KILLED ['SELF-TEST 150/151'] ['classify: the run rulings are read through the rr seam, not from disk']
DISARM S2 KILLED ['SELF-TEST 150/151'] ["classify: the default run-rulings reader gives a file's text, or None if absent"]
DISARM S3 KILLED ['SELF-TEST 150/151'] ['derive: the pin table is restored after the default-path cases']
DISARM M1 KILLED ['SELF-TEST 147/151'] ['derive: the default pins are the source pin table', 'check-record: the default path reports every off-pin derivation source', 'freeze --pass 2: the default pins refuse off-pin derivation sources', 'classify: the default pins refuse off-pin derivation sources']
DISARM M2 KILLED ['SELF-TEST 150/151'] ['check-record: the default path reports every off-pin derivation source']
DISARM M3 KILLED ['SELF-TEST 148/151'] ['freeze --pass 2: the default pins refuse off-pin derivation sources', 'freeze --pass 2: an off-pin derivation source is refused', 'freeze --pass 2: a source moved at FROZEN_R is refused with its revision']
DISARM M4 KILLED ['SELF-TEST 148/151'] ['classify: the default pins refuse off-pin derivation sources', 'classify: an off-pin derivation source is refused', 'classify: a source moved at the add commit is refused with its revision']
DISARM M5 KILLED ['SELF-TEST 150/151'] ['freeze --pass 2: the default pins refuse off-pin derivation sources']
DISARM M6 KILLED ['SELF-TEST 150/151'] ['classify: the default pins refuse off-pin derivation sources']
DISARM M7 KILLED ['SELF-TEST 147/151'] ['freeze --pass 2: FREEZE_OK on the allowed four', 'freeze --pass 2: derivation sources on their pins reach FREEZE_OK', 'freeze --pass 2: derivation sources are judged at FROZEN_R, not HEAD', 'freeze --pass 2: the default pins accept sources on the pin table']
DISARM M8 KILLED ['SELF-TEST 147/151'] ['classify: derivation sources on their pins are classified', 'classify: derivation sources are judged at the add commit, not HEAD', 'classify: the default pins accept sources on the pin table', 'classify: the run rulings are read through the rr seam, not from disk']
DISARM M9 KILLED ['SELF-TEST 144/151'] ['classify: the default pins refuse off-pin derivation sources', 'classify: an off-pin derivation source is refused', 'classify: derivation sources on their pins are classified', 'classify: derivation sources are judged at the add commit, not HEAD', 'classify: a source moved at the add commit is refused with its revision', 'classify: the default pins accept sources on the pin table', 'classify: the run rulings are read through the rr seam, not from disk']
DISARM V1 KILLED ['SELF-TEST 150/151'] ['derive: the six derivation pins are their committed sha256 values']
DISARM V2 KILLED ['SELF-TEST 150/151'] ['derive: the six derivation pins are their committed sha256 values']
DISARM V3 KILLED ['SELF-TEST 150/151'] ['derive: the six derivation pins are their committed sha256 values']
DISARM V4 KILLED ['SELF-TEST 150/151'] ['derive: the six derivation pins are their committed sha256 values']
DISARM V5 KILLED ['SELF-TEST 150/151'] ['derive: the six derivation pins are their committed sha256 values']
DISARM K1 KILLED ['SELF-TEST 150/151'] ['classify: the v7.1 end-suite record pin is its committed sha256']
DISARM K2 KILLED ['SELF-TEST 149/151'] ['classify: the pin helper refuses an edited committed v7.1 end-suite record', 'classify: an edited committed v7.1 end-suite record is refused with on-pin sources']
DISARM K3 KILLED ['SELF-TEST 150/151'] ['classify: a pinned record absent at the add commit is refused']
DISARM K4 KILLED ['SELF-TEST 150/151'] ['classify: an edited committed v7.1 end-suite record is refused with on-pin sources']
DISARM K5 KILLED ['SELF-TEST 144/151'] ['derive: the pinned sources are the six derivation inputs', 'derive: a derivation source that moved is a pin problem', 'check-record: a moved derivation source is a P86.pin problem line', 'freeze --pass 2: an off-pin derivation source is refused', 'classify: an off-pin derivation source is refused', 'freeze --pass 2: a source moved at FROZEN_R is refused with its revision', 'classify: a source moved at the add commit is refused with its revision']
DISARM K6 KILLED ['SELF-TEST 141/151'] ['derive: a derivation source that moved is a pin problem', 'check-record: a moved derivation source is a P86.pin problem line', 'derive: the default pins are the source pin table', 'check-record: the default path reports every off-pin derivation source', 'freeze --pass 2: the default pins refuse off-pin derivation sources', 'freeze --pass 2: an off-pin derivation source is refused', 'classify: the default pins refuse off-pin derivation sources', 'classify: an off-pin derivation source is refused', 'freeze --pass 2: a source moved at FROZEN_R is refused with its revision', 'classify: a source moved at the add commit is refused with its revision']
DISARM K7 KILLED ['SELF-TEST 150/151'] ['derive: a derivation source absent at the record commit is a pin problem']
DISARM K8 KILLED ['SELF-TEST 149/151'] ['check-record: a moved derivation source is a P86.pin problem line', 'check-record: the default path reports every off-pin derivation source']
DISARM K9 KILLED ['SELF-TEST 149/151'] ['derive: the 79-PREREG.json pin is its committed sha256', 'derive: the six derivation pins are their committed sha256 values']
CHECK86_SHA_UNCHANGED True be7cd22765d3baac04fd69e296d660cf66f73b3ca119c89d95362258f8754c82
```

SURVIVED/ANCHOR_COUNT count 0. `AFTER_EQ True 32 32` against the planner's `prereg.out`.

## Tokens and file check (GREEN)

```
TOKENS 10 2 10 CMTBAD 0
COUNTS 0 1 1 1 1 1 1 6 2 5 0 3 1
WHOLE 1 1 1
LONG 0 TAB 0 CR 0 NONASCII 0
```

END72 `ce4cfd065d873ed77258444ef5d5348815188665aac975b63752df3143da8e0e` and SIT86
`147d6a5a1811f155cb600336580ead0a3e981fa3e01b7677ef864588b0c3c857` are unchanged. `FROZEN=0`, `STATE=0`. HEAD
name-status at C86-G10 is exactly `M .planning/phases/86-end-suite-disposition-closure/86-PREREG-CHECK.py.txt`.
Porcelain was 267 while CHECK86 was edited and uncommitted, and 266 after C86-G10.

## Gate at C86-G10

| Command | Exit | Line |
|---------|------|------|
| END72 `--self-test` | 0 | `SELF-TEST 106/106` |
| END72 `--rehearse` | 0 | `REHEARSE_OK` |
| CHECK86 `--self-test` | 0 | `SELF-TEST 151/151` |
| CHECK86 `--check-record PH/86-PREREG.json` | 2 | `REFUSED .planning/phases/86-end-suite-disposition-closure/86-PREREG.json is added by 0 commits, needs exactly 1` |
| SIT86 `--self-test` | 0 | `SELF-TEST 80/80` |
| SIT86 `--check-record ... --rev 25d5251c83ef3b8f4fce0fdaf38b250fc1d8a36b` | 0 | `UNRULED 0`, `PROBLEMS 0` |

Credential sweep `test_no_real_credential_or_key_material_in_the_repository`: `EXIT=0`, `1 passed`.

## Threat rows of 86-14

T-86-153, T-86-159, T-86-161 and T-86-162 (86-14) were overstated, per 86-REVIEW-R5, until C86-G10. Since C86-G10 they are true: T-86-153 by `freeze --pass 2: derivation sources are judged at FROZEN_R, not HEAD` and `freeze --pass 2: a source moved at FROZEN_R is refused with its revision` (R2 KILLED); T-86-161 by `classify: derivation sources are judged at the add commit, not HEAD` and `classify: a source moved at the add commit is refused with its revision` (R1 and R9 KILLED); T-86-159 and T-86-162 by `derive: the default pins accept sources on the pin table`, `classify: the default pins accept sources on the pin table` and `freeze --pass 2: the default pins accept sources on the pin table` (R4, R5 and R6 KILLED). 86-14-PLAN.md is not edited.

N1 (`derive: the default pins are the source pin table`) keeps its name. Since C86-G10 the name is true: the default path refuses sources off the table (N1) and accepts sources on it (U5).

The CHECK86 header line 'no git call and reads no v7.2 record from disk' is unchanged and stays true once 86-RUN-RULINGS.md exists: every self-test --classify call that gets past the refusals reads the run rulings through the rr seam (U8, S1).

Mutant R7 (the default 83 pin moved) still SURVIVES the self-test (planner run, `SELF-TEST 151/151`). As before, it is shown by the real-value run (`REAL_PIN83_HEAD None`), as disclosed in 86-14 and left unruled in 86-R5-ROUTE-RULINGS.md.

## Agent picks

- **C1** - agent pick (not a ruling). R5-IN-01 is closed by keeping the self-test off the real path, not by rewording
  the header. `run_classify` gains a third seam, `rr`, whose default `run_rulings_text` keeps the production behaviour
  byte for byte. `main` passes no `rr`; `cll` passes `lambda p: None` whenever the seam exists. Rejected alternative:
  rewording the header.
- **C2** - agent pick (not a ruling). R5-WR-02 is pinned by rebinding the module table inside `self_test` (the
  reviewer's suggested shape) in `try`/`finally`, not by a production accessor. U10 pins the restore (S3). CHECK86 is
  under `.planning/`, so the consumption-record sweep's rebinding rules do not read it.
- **C3** - agent pick (not a ruling). The moved bytes are the synthetic `76-03-SUMMARY.md` plus one trailing newline.
  The judged revision holds one version and every other revision holds the other, in both directions. The classify add
  commit is `"a" * 40`, not `SYN_FROZEN`, so R9 sees the other bytes. The revision cases pass an explicit `pins` table.
- **C4** - agent pick (not a ruling). The `cll` helper gains the `rr` default and a `raw_` switch that keeps each
  REFUSED line whole. N7..N10 are built differently, with unchanged names and wants. New helpers `fzr` and `clr`.
- **C5** - agent pick (not a ruling). N1 is not renamed. With U5 its name is true; R4 is KILLED by U5, U6 and U7.
- **C6** - agent pick (not a ruling). The new seam guards keep the `co_varnames` form that R5-IN-03 describes
  (R5-IN-03 is carried).
- **C7** - agent pick (not a ruling). C86-G10 holds CHECK86 alone, and the SUMMARY has its own commit.
- **Context threshold** - orchestrator pick (not a ruling): stop before the next commit at 85% context on the monitor.
  It was not reached.

## Deviations

None. Every pre-registered value (Step 0, before-matrix, RED, GREEN, real values, after-matrix, tokens, gates) matched.
No STOP rule fired. No case want changed. No edit beyond E1..E6.

## Round-5 finding-to-plan map

| Finding | Route |
|---------|-------|
| R5-WR-01 | 86-15 (closed, C86-G10) |
| R5-WR-02 | 86-15 (closed, C86-G10) |
| R5-IN-01 | 86-15 (closed, C86-G10) |
| R5-IN-02 | carried (R86-R5-V03) |
| R5-IN-03 | carried (R86-R5-V03) |
| R5-IN-04 | carried (R86-R5-V03) |

Not touched: R5-IN-02, R5-IN-03, R5-IN-04, R4-IN-03, R4-IN-04, R3-IN-01, R3-IN-02, R3-IN-03, R3-IN-05, R2-IN-01, R2-IN-03, 86-REVIEW.md IN-01..IN-08, END72, SIT86, 86-14-PLAN.md, 86-14-SUMMARY.md

## Self-Check: PASSED

- `.planning/phases/86-end-suite-disposition-closure/86-PREREG-CHECK.py.txt` at `be7cd227...4c82`: FOUND.
- Commit `599d5b5880` (C86-G10): FOUND.
