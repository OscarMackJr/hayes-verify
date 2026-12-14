---
phase: 86-end-suite-disposition-closure
plan: 14
subsystem: planning-records
tags: [CDEND-01, CHECK86, R4-WR-01, R4-WR-02, R4-IN-01, R4-IN-02, gap-closure, red-first]
requires: [86-13]
provides:
  - ".planning/phases/86-end-suite-disposition-closure/86-PREREG-CHECK.py.txt (CHECK86): derivation-source pins enforced at --check-record, --freeze --pass 2 and --classify; the default pins=None path pinned by self-test in all four consumers; the six derivation pin values pinned"
affects: [86-REVIEW round 5]
tech-stack:
  added: []
  patterns:
    - "run_freeze_pass2(frozen, gitf, pins=None): derive_pin_problems first; one REFUSED line per problem, exit 2"
    - "run_classify(..., pins=None, pin83=None): derive_pin_problems directly after baseline_pin_refusal; one REFUSED line per problem, exit 2"
key-files:
  created:
    - .planning/phases/86-end-suite-disposition-closure/86-14-SUMMARY.md
  modified:
    - .planning/phases/86-end-suite-disposition-closure/86-PREREG-CHECK.py.txt
key-decisions:
  - "run_classify gains a second seam pin83 besides pins; main passes neither (agent pick B1, not a ruling)"
  - "refusal shape is one REFUSED line per problem then exit 2; exit 2 at --freeze --pass 2 is new (agent pick B2, not a ruling)"
  - "the shared freeze2 helper gives run_freeze_pass2 a synthetic RR and a pin table equal to its own sources (agent pick B3, not a ruling)"
  - "case N10 added so the 83 pin stays discriminated end to end (agent pick B4, not a ruling)"
requirements-completed: []
requirements-contributed: [CDEND-01]
duration: 9min
completed: 2026-12-14T19:55:00Z
---

# Phase 86 Plan 14: round-4 gap fixes (R4-WR-01, R4-WR-02, R4-IN-01, R4-IN-02) Summary

CHECK86 now enforces the six derivation-source pins at `--freeze --pass 2` and `--classify` as well as at
`--check-record`, and refuses with `REFUSED <problem>` and exit 2 when a source is absent or off its pin. The default
`pins=None` production path is pinned by committed self-test cases in all four consumers. One case pins all six pin
values. The header is reworded per R4-IN-02 and discloses the R86-R4-V04 lock-in. The work was RED first, written to
the file: 7 assertion-level FAILs at `SELF-TEST 134/141`. All 131 old cases print ok at RED and at GREEN.

## Commits and hashes

| Commit | Hash | Content |
|--------|------|---------|
| C86-G9 | `018d384901` | CHECK86 alone. sha256 `24246159329a7158cb85cd4f359b86222286945bf53eb22a8b5d899fb38415be` -> `5f29661be29f25018d8182b2d90bd48b669ea56bb09c976e3d8a8708b28903e3`; `SELF-TEST 131/131` -> `SELF-TEST 141/141` |
| SUMMARY | (this commit) | `docs(86-14): summary` |

RED file sha256 (not committed, measured on disk): `a67ef138082129bdcd90127f09e66c20a7cc9b587895ea15ec7574902718252a`.

## Rulings applied (verbatim from 86-R4-ROUTE-RULINGS.md)

- `## R86-R4-V01 R4-WR-01 (CHECK86: the default-path SOURCE_PINS enforcement is pinned by no committed case)`
  Selection: "Gap plan (Recommended)"
- `## R86-R4-V02 R4-WR-02 (CHECK86: T-86-153 marked mitigate for a chosen limit; --classify skips the derivation pins)`
  Selection: "Gap plan: enforce (Recommended)"
- `## R86-R4-V03 R4-IN-01, R4-IN-02, R4-IN-03 and R4-IN-04`
  Selection: "IN-01/02 to gap, carry rest (Recommended)"
- `## R86-R4-V04 86-13 agent pick A1 (enforced pins lock the six derivation sources)`
  Selection: "Intended, disclose (Recommended)"

R86-G01, R86-G02 and R86-R2-G01 stand as ruled.

## Fix table

| Finding / ruling | Fix | Cases | Disarm legs (after) |
|------------------|-----|-------|---------------------|
| R4-WR-01 (R86-R4-V01) | self-test cases on the default `pins=None` path | N1 `derive: the default pins are the source pin table`, N2 `check-record: the default path reports every off-pin derivation source` (also N4, N7 on the default path) | M1, M2 KILLED |
| R4-WR-02 (R86-R4-V02) | E3..E6: `run_freeze_pass2` and `run_classify` call `derive_pin_problems` and refuse | N4..N9 | M3..M8 KILLED, M9 KILLED |
| R4-IN-01 (R86-R4-V03) | one value case for all six pins | N3 `derive: the six derivation pins are their committed sha256 values` | V1..V5 KILLED, K9 KILLED |
| R4-IN-02 (R86-R4-V03) | E7 header rewording ("not read through this table (CLASS72 by CLASS72_SHA256, suite_shards.json by the record's sources)") | none (header text; `grep -c` = 1) | n/a |
| R86-R4-V04 | E7 `Lock-in` lines in the CHECK86 header | none (`grep -c 'must re-pin this checker in'` = 1) | n/a |

## Step 0 (`C:/temp/v72-p86/86-14-start.txt`)

```
PLAN_BASE 40db7559d0c55c8452158099700ca24a109eefc6
N0 266
PLAN_SHA 5c62316edad42d24b0fc10ac444db78460697553286908d7ecd40450444cf870
CHECK86 24246159329a7158cb85cd4f359b86222286945bf53eb22a8b5d899fb38415be EQUAL
END72 ce4cfd065d873ed77258444ef5d5348815188665aac975b63752df3143da8e0e EQUAL
SIT86 147d6a5a1811f155cb600336580ead0a3e981fa3e01b7677ef864588b0c3c857 EQUAL
C90 24246159329a7158cb85cd4f359b86222286945bf53eb22a8b5d899fb38415be EQUAL
FROZEN 0
STATE 0
NOREC 0
ANCHORS 1 1 1 1 1 1 1 1
RULING True
RULING_DETAIL R86-R4-V01:1/1 R86-R4-V02:1/1 R86-R4-V03:1/1 R86-R4-V04:1/1
PINS6 EQUAL
PROCESS 0
RED_SHA a67ef138082129bdcd90127f09e66c20a7cc9b587895ea15ec7574902718252a
GREEN_SHA 5f29661be29f25018d8182b2d90bd48b669ea56bb09c976e3d8a8708b28903e3
C86G9 018d384901
```

Before self-test: exit 0, `SELF-TEST 131/131`; 131 old case names saved to `86-14-c86-old-cases.txt`.

## Before-matrix (`86-14-c86-disarm-before.txt`, recorded before E1/E2; the RED of N1..N3)

```
DISARM M1 SURVIVED ['SELF-TEST 131/131'] []
DISARM M2 SURVIVED ['SELF-TEST 131/131'] []
DISARM V1 SURVIVED ['SELF-TEST 131/131'] []
DISARM V2 SURVIVED ['SELF-TEST 131/131'] []
DISARM V3 SURVIVED ['SELF-TEST 131/131'] []
DISARM V4 SURVIVED ['SELF-TEST 131/131'] []
DISARM V5 SURVIVED ['SELF-TEST 131/131'] []
CHECK86_SHA_UNCHANGED True 24246159329a7158cb85cd4f359b86222286945bf53eb22a8b5d899fb38415be
```

## RED (E1 + E2 only, `86-14-c86-selftest-red.txt`)

Exit 1, 7 `^FAIL` lines, error count 0, `SELF-TEST 134/141`, `OLD 131 RED_MISSING []`,
`RED_SHA a67ef138082129bdcd90127f09e66c20a7cc9b587895ea15ec7574902718252a` (byte-equal to the planner's `red.txt`).

```
FAIL freeze --pass 2: the default pins refuse off-pin derivation sources: got ['FREEZE_OK', 'rc 0'] ...
FAIL freeze --pass 2: an off-pin derivation source is refused: got ['absent pins seam'] ...
FAIL freeze --pass 2: derivation sources on their pins reach FREEZE_OK: got ['absent pins seam'] ...
FAIL classify: the default pins refuse off-pin derivation sources: got ['absent pins seam'] ...
FAIL classify: an off-pin derivation source is refused: got ['absent pins seam'] ...
FAIL classify: derivation sources on their pins are classified: got ['absent pins seam'] ...
FAIL classify: an edited committed v7.1 end-suite record is refused with on-pin sources: got ['absent pins seam'] ...
```

## GREEN (E1..E8, `86-14-c86-selftest.txt`)

sha256 `5f29661be29f25018d8182b2d90bd48b669ea56bb09c976e3d8a8708b28903e3` (byte-equal to the planner's `green.txt`),
2392 lines. Exit 0, `SELF-TEST 141/141`, 0 `^FAIL`, `OLD 131 GREEN_MISSING []`.

Real values (`86-14-real.txt`, exit 0):

```
REAL_PIN83_HEAD None
REAL_PIN83_ADD None
REAL_DERIVE_PINS []
```

File checks: `TOKENS 5 2 10 CMTBAD 0`; `chosen limit` 0; `not read through this table (CLASS72 by` 1;
`presumes an earlier --check-record` 1; `must re-pin this checker in` 1; `pin83=` 3;
`        return run_freeze_pass2(argv[1])` 1; `                            o["--run-rulings"])` 1;
`LONG 0 TAB 0 CR 0 NONASCII 0`.

## After-matrix (`86-14-c86-disarm-after.txt`, verbatim)

```
DISARM M1 KILLED ['SELF-TEST 137/141'] ['derive: the default pins are the source pin table', 'check-record: the default path reports every off-pin derivation source', 'freeze --pass 2: the default pins refuse off-pin derivation sources', 'classify: the default pins refuse off-pin derivation sources']
DISARM M2 KILLED ['SELF-TEST 140/141'] ['check-record: the default path reports every off-pin derivation source']
DISARM M3 KILLED ['SELF-TEST 139/141'] ['freeze --pass 2: the default pins refuse off-pin derivation sources', 'freeze --pass 2: an off-pin derivation source is refused']
DISARM M4 KILLED ['SELF-TEST 139/141'] ['classify: the default pins refuse off-pin derivation sources', 'classify: an off-pin derivation source is refused']
DISARM M5 KILLED ['SELF-TEST 140/141'] ['freeze --pass 2: the default pins refuse off-pin derivation sources']
DISARM M6 KILLED ['SELF-TEST 140/141'] ['classify: the default pins refuse off-pin derivation sources']
DISARM M7 KILLED ['SELF-TEST 139/141'] ['freeze --pass 2: FREEZE_OK on the allowed four', 'freeze --pass 2: derivation sources on their pins reach FREEZE_OK']
DISARM M8 KILLED ['SELF-TEST 140/141'] ['classify: derivation sources on their pins are classified']
DISARM M9 KILLED ['SELF-TEST 138/141'] ['classify: the default pins refuse off-pin derivation sources', 'classify: an off-pin derivation source is refused', 'classify: derivation sources on their pins are classified']
DISARM V1 KILLED ['SELF-TEST 140/141'] ['derive: the six derivation pins are their committed sha256 values']
DISARM V2 KILLED ['SELF-TEST 140/141'] ['derive: the six derivation pins are their committed sha256 values']
DISARM V3 KILLED ['SELF-TEST 140/141'] ['derive: the six derivation pins are their committed sha256 values']
DISARM V4 KILLED ['SELF-TEST 140/141'] ['derive: the six derivation pins are their committed sha256 values']
DISARM V5 KILLED ['SELF-TEST 140/141'] ['derive: the six derivation pins are their committed sha256 values']
DISARM K1 KILLED ['SELF-TEST 140/141'] ['classify: the v7.1 end-suite record pin is its committed sha256']
DISARM K2 KILLED ['SELF-TEST 139/141'] ['classify: the pin helper refuses an edited committed v7.1 end-suite record', 'classify: an edited committed v7.1 end-suite record is refused with on-pin sources']
DISARM K3 KILLED ['SELF-TEST 140/141'] ['classify: a pinned record absent at the add commit is refused']
DISARM K4 KILLED ['SELF-TEST 140/141'] ['classify: an edited committed v7.1 end-suite record is refused with on-pin sources']
DISARM K5 KILLED ['SELF-TEST 136/141'] ['derive: the pinned sources are the six derivation inputs', 'derive: a derivation source that moved is a pin problem', 'check-record: a moved derivation source is a P86.pin problem line', 'freeze --pass 2: an off-pin derivation source is refused', 'classify: an off-pin derivation source is refused']
DISARM K6 KILLED ['SELF-TEST 133/141'] ['derive: a derivation source that moved is a pin problem', 'check-record: a moved derivation source is a P86.pin problem line', 'derive: the default pins are the source pin table', 'check-record: the default path reports every off-pin derivation source', 'freeze --pass 2: the default pins refuse off-pin derivation sources', 'freeze --pass 2: an off-pin derivation source is refused', 'classify: the default pins refuse off-pin derivation sources', 'classify: an off-pin derivation source is refused']
DISARM K7 KILLED ['SELF-TEST 140/141'] ['derive: a derivation source absent at the record commit is a pin problem']
DISARM K8 KILLED ['SELF-TEST 139/141'] ['check-record: a moved derivation source is a P86.pin problem line', 'check-record: the default path reports every off-pin derivation source']
DISARM K9 KILLED ['SELF-TEST 139/141'] ['derive: the 79-PREREG.json pin is its committed sha256', 'derive: the six derivation pins are their committed sha256 values']
CHECK86_SHA_UNCHANGED True 5f29661be29f25018d8182b2d90bd48b669ea56bb09c976e3d8a8708b28903e3
```

Every leg is KILLED with exactly the SELF-TEST line and FAIL names pre-registered in the plan's § Disarm legs.
SURVIVED/ANCHOR_COUNT count 0.

## Gate at C86-G9

| Command | Exit | Output |
|---------|------|--------|
| END72 `--self-test` | 0 | `SELF-TEST 106/106` |
| END72 `--rehearse` | 0 | `REHEARSE_OK` |
| CHECK86 `--self-test` | 0 | `SELF-TEST 141/141` |
| CHECK86 `--check-record PH/86-PREREG.json` | 2 | `REFUSED .planning/phases/86-end-suite-disposition-closure/86-PREREG.json is added by 0 commits, needs exactly 1` |
| SIT86 `--self-test` | 0 | `SELF-TEST 80/80` |
| SIT86 `--check-record ... --rev 25d5251c83ef3b8f4fce0fdaf38b250fc1d8a36b` | 0 | `UNRULED 0`, `PROBLEMS 0` |

Credential sweep `test_no_real_credential_or_key_material_in_the_repository`: `EXIT=0`, `1 passed`.
After C86-G9: HEAD name-status `M .planning/phases/86-end-suite-disposition-closure/86-PREREG-CHECK.py.txt`; END72 and
SIT86 sha256 unchanged; `FROZEN=0`, `STATE=0`, porcelain 266.

## Disclosures

T-86-153 (86-13) carried `mitigate` for a chosen limit until C86-G9. Since C86-G9 `--freeze --pass 2` and
`--classify` run the derivation pin check themselves, so the row is true. 86-13-PLAN.md is not edited.

The 86-13 case `classify: an edited committed v7.1 end-suite record is refused` still prints ok, but since C86-G9
its input is also refused by the derivation pins, so it alone no longer discriminates the 83 pin; N10 does (K2,
K4).

The default 83-pin positive control over the real blob is the real-value run (`REAL_PIN83_HEAD None`,
`REAL_PIN83_ADD None`), not a committed case: the self-test makes no git call by design.

Lock-in (R86-R4-V04, intended): a later edit of RR, 72-WREG-EXPECTED.txt, 76-03-SUMMARY.md,
scripts/suite_shard_tools.py, 79-PREREG.json or 79-WREG-BASELINE.txt fails closed at --check-record, --freeze
--pass 2 and --classify until the plan that makes the edit re-pins CHECK86 in the same plan.

## Agent picks

- **B1** (agent pick (not a ruling)). `run_classify` gains a second seam, `pin83`, besides `pins`, so synthetic
  classify cases reach the derivation check past `baseline_pin_refusal`. `main` passes neither seam. M9 shows the
  classify cases depend on `pin83`.
- **B2** (agent pick (not a ruling)). Refusal shape: one `REFUSED <problem text>` line per problem, then exit 2. At
  `--freeze --pass 2` the check is the first statement. Exit 2 at `--freeze --pass 2` is new; the header's exit-code
  line says so. The `P86.pin` sub-id is untouched (R4-IN-04 carried).
- **B3** (agent pick (not a ruling)). The shared `freeze2` helper now gives `run_freeze_pass2` a synthetic RR
  (`with_rr`) and a pin table equal to the seam's own sources (`pins_at`) when the function has a `pins` parameter.
  This changes the construction of three old cases (`freeze --pass 2: FREEZE_OK on the allowed four`, `... refused
  with a fifth path`, `... refused over a rename out of tests/`); their names and wants are unchanged.
- **B4** (agent pick (not a ruling)). Case N10 `classify: an edited committed v7.1 end-suite record is refused with
  on-pin sources` was added although no routed finding names it: without it, K4 SURVIVED in the planner's in-memory
  run. With it, K2 and K4 are KILLED by N10. P1 is unchanged.
- **B5** (agent pick (not a ruling)). The 79-PREREG.json value leg reuses K9 (its quoted hex occurs twice, so it
  cannot be a V leg). K9 now kills Q1 and N3.
- **B6** (agent pick (not a ruling)). Commits: C86-G9 holds CHECK86 alone; the SUMMARY has its own commit.
- **Context threshold** (orchestrator pick, not a ruling): stop before the next commit at 85% context on the monitor.
  Not reached.

## Deviations

None. Every pre-registered value (Step 0, before-matrix, RED, GREEN, real values, after-matrix, tokens, gates)
matched on the first run; no STOP occurred.

## Round-4 finding-to-plan map

| Finding | Route |
|---------|-------|
| R4-WR-01 | 86-14 (closed) |
| R4-WR-02 | 86-14 (closed) |
| R4-IN-01 | 86-14 (closed) |
| R4-IN-02 | 86-14 (closed) |
| R4-IN-03 | carried (R86-R4-V03) |
| R4-IN-04 | carried (R86-R4-V03) |

The 86-13 agent picks named under "Not ruled" in 86-R4-ROUTE-RULINGS.md stay open: A1 sub-id, A1 new pin, A2 and A4.

Not touched: R4-IN-03, R4-IN-04, R3-IN-01, R3-IN-02, R3-IN-03, R3-IN-05, R2-IN-01, R2-IN-03, 86-REVIEW.md
IN-01..IN-08, END72, SIT86, 86-13-PLAN.md, 86-13-SUMMARY.md

## Self-Check: PASSED

- CHECK86 at HEAD (C86-G9 `018d384901`) has sha256 `5f29661be29f25018d8182b2d90bd48b669ea56bb09c976e3d8a8708b28903e3`.
- All `$SP/86-14-*` outputs named above exist.
