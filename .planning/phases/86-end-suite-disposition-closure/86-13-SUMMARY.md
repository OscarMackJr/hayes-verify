---
phase: 86-end-suite-disposition-closure
plan: 13
subsystem: planning-records
tags: [CDEND-01, CDEND-03, END72, CHECK86, R3-WR-01, R3-WR-02, R3-IN-04, gap-closure, red-first]
requires: [86-12]
provides:
  - ".planning/v7.2-END-DISPOSITION-CHECK.py.txt (END72): every LIVE_SEAMS entry pinned by an identity self-test case, the key set pinned, and load_env checked to apply every entry"
  - ".planning/phases/86-end-suite-disposition-closure/86-PREREG-CHECK.py.txt (CHECK86): BASELINE_SHA256 content pin on the bound 83-WREG-END.txt blob (baseline_pin_refusal), and DERIVE_SOURCES judged against their pins at AT by check_record (derive_pin_problems, P86.pin)"
affects: [86-REVIEW round 4]
tech-stack:
  added: []
  patterns:
    - "baseline_pin_refusal(at, gitf, pin=None): REFUSED when BASELINE_REL is absent at the add commit or its blob does not hash to BASELINE_SHA256"
    - "derive_pin_problems(at, gitf, pins=None): one text per DERIVE_SOURCES blob that is absent or does not hash to its pin; check_record appends each as P86.pin"
key-files:
  created:
    - .planning/phases/86-end-suite-disposition-closure/86-13-SUMMARY.md
  modified:
    - .planning/v7.2-END-DISPOSITION-CHECK.py.txt
    - .planning/phases/86-end-suite-disposition-closure/86-PREREG-CHECK.py.txt
key-decisions:
  - "R3-IN-04 is closed by enforcing the pins, not deleting the constant (agent pick A1, not a ruling)"
  - "the 83 content pin is a separate helper baseline_pin_refusal, not a branch of baseline_refusal (agent pick A2, not a ruling)"
  - "the extend-W5 step is the new case S8, W5 unchanged; S7 pins the key set (agent pick A3, not a ruling)"
requirements-completed: []
requirements-contributed: [CDEND-01, CDEND-03]
duration: 26min
completed: 2026-12-14T19:12:00Z
---

# Phase 86 Plan 13: round-3 gap fixes (R3-WR-01, R3-WR-02, R3-IN-04) Summary

This plan closes the three round-3 findings the developer routed to it:

- **R3-WR-01 (CHECK86).** `--classify` now refuses an `83-WREG-END.txt` blob at the add commit whose sha256 is not
  `BASELINE_SHA256`. The reviewer's S3b input (an edit committed before the add commit, with the same bytes given) is
  now REFUSED with exit 2.
- **R3-WR-02 (END72).** Each of the seven live seams has an executable self-test case that pins it, and each of the
  reviewer's six stubs is KILLED.
- **R3-IN-04 (CHECK86).** `--check-record` judges each of the six derivation sources at AT against its pin, and
  reports a moved or absent source as `P86.pin`.

CHECK86 was built RED first, written to the file: 11 FAIL at `SELF-TEST 120/131`. END72's change is test-only, so its
RED is the disarm before-matrix, recorded before any case was written. All 98 old END72 cases and all 120 old CHECK86
cases still print `ok` under the same names.

## Commits and hashes

| Commit | Hash | File | sha256 before | sha256 after | Self-test |
|--------|------|------|---------------|--------------|-----------|
| C86-G7 | `eccdda2f9662a78454387ced969c43c52e3ab60d` | `.planning/v7.2-END-DISPOSITION-CHECK.py.txt` (END72) | `31032086bb1a5df3a39eb13f2660210fd1cbe17d0d9275636c7283f35ee37e8f` | `ce4cfd065d873ed77258444ef5d5348815188665aac975b63752df3143da8e0e` | 98/98 to 106/106 |
| C86-G8 | `90d595909f76e2fc109734f39bea4eb92c9ba8ed` | `PH/86-PREREG-CHECK.py.txt` (CHECK86) | `35db81a075fe220033c46325d90e3e5e634258f74e8005b91b4391f506d70c74` | `24246159329a7158cb85cd4f359b86222286945bf53eb22a8b5d899fb38415be` | 120/120 to 131/131 |

Each commit holds its checker alone (agent pick A5). This SUMMARY has its own commit.

## Rulings applied (verbatim from 86-R3-ROUTE-RULINGS.md)

- `## R86-R3-V01 R3-WR-01 (CHECK86: the bound 83-WREG-END.txt blob has no content pin)`:
  `Selection: "Gap plan: add sha pin (Recommended)"`
- `## R86-R3-V02 R3-WR-02 (END72: only `input_equal` of the live seams is pinned by self-test)`:
  `Selection: "Gap plan: pin all seams (Recommended)"`
- `## R86-R3-V03 R3-IN-04 (SOURCE_PINS not enforced since 86-09, 080bc2f136)`:
  `Selection: "Gap plan (Recommended)"`

R86-G01, R86-G02 and R86-R2-G01 stand as ruled; T-86-139's two-file difference is unchanged.

## Fix table

| Finding | Fix | Self-test cases |
|---------|-----|-----------------|
| R3-WR-01 | `BASELINE_SHA256 = "b60cf40b...f22f15"` | P0 `classify: the v7.1 end-suite record pin is its committed sha256` |
| R3-WR-01 | `baseline_pin_refusal(at, gitf, pin=None)` | P2 `classify: the pin helper refuses an edited committed v7.1 end-suite record`, P3 `classify: a committed record that hashes to the pin is bound`, P4 `classify: a pinned record absent at the add commit is refused` |
| R3-WR-01 | `run_classify` calls `baseline_pin_refusal(adds[0], gitf)` directly after `baseline_refusal` | P1 `classify: an edited committed v7.1 end-suite record is refused` (the S3b input, end to end) |
| R3-WR-02 | identity cases for gov, resolves, touches, def_count, head_equal and selftest (input_equal by the 86-10 case W4) | S1..S6 `inputs: the live seam <k> is <function>` |
| R3-WR-02 | key set pinned | S7 `inputs: the live seams are exactly the seven named seams` |
| R3-WR-02 | load_env applies each entry | S8 `inputs: load_env applies every live seam` |
| R3-IN-04 | `DERIVE_SOURCES` (six files) | Q0 `derive: the pinned sources are the six derivation inputs` |
| R3-IN-04 | `79-PREREG.json` pin added to the source pin table | Q1 `derive: the 79-PREREG.json pin is its committed sha256` |
| R3-IN-04 | `derive_pin_problems(at, gitf, pins=None)` | Q2 `derive: a derivation source that moved is a pin problem`, Q3 `derive: derivation sources equal to their pins are clean`, Q4 `derive: a derivation source absent at the record commit is a pin problem` |
| R3-IN-04 | `check_record` appends `("P86.pin", t)` after `record_problems`, with a new `pins=None` seam | Q5 `check-record: a moved derivation source is a P86.pin problem line` |

## Step 0 (`C:/temp/v72-p86/86-13-start.txt`)

```
PLAN_BASE 17bc86da6ca8f7e75c9693432c8e555c26eac0c7
N0 266
PLAN_SHA 619148591c74a7eb7ae9956f45dee095c86c6b6ba4bbf65da07918b6000b67f8
END72 31032086bb1a5df3a39eb13f2660210fd1cbe17d0d9275636c7283f35ee37e8f EQUAL
CHECK86 35db81a075fe220033c46325d90e3e5e634258f74e8005b91b4391f506d70c74 EQUAL
SIT86 147d6a5a1811f155cb600336580ead0a3e981fa3e01b7677ef864588b0c3c857 EQUAL
FROZEN 0
STATE 0
NOREC 0
ANCHORS 1 1 1 1
RULING True
RULING_DETAIL R86-R3-V01:1/1 R86-R3-V02:1/1 R86-R3-V03:1/1
ADDS83 1 49616e7869d009a05ee3975e10cfaa2b1b8895b0
BASE83 b60cf40bfd01a334ba7d57295b19edda047501e130cd0605eaef99391fb22f15 EQUAL
PINS6 EQUAL
PROCESS 0
PRE_R3E_SAME True
PRE_R3C_SAME True
```

The six `PIN` lines each equal § Fixed values of the plan. Before the edits, the END72 self-test printed
`SELF-TEST 98/98` and the CHECK86 self-test printed `SELF-TEST 120/120`. The old-case files hold 98 and 120 names.

## END72 (R3-WR-02)

END72's change is test-only: no rule code changed. Its RED is therefore the before-matrix, which was recorded before
any case was written (`86-13-end72-disarm-before.txt`):

```
DISARM L1 SURVIVED ['SELF-TEST 98/98'] []
DISARM L2 SURVIVED ['SELF-TEST 98/98'] []
DISARM L3 SURVIVED ['SELF-TEST 98/98'] []
DISARM L4 SURVIVED ['SELF-TEST 98/98'] []
DISARM L5 SURVIVED ['SELF-TEST 98/98'] []
DISARM L6 SURVIVED ['SELF-TEST 98/98'] []
DISARM L7 KILLED ['SELF-TEST 96/98'] ['inputs: the live seams bind input_equal to head_equal', 'inputs: load_env applies the live input seam']
DISARM L8 SURVIVED ['SELF-TEST 98/98'] []
DISARM L9 SURVIVED ['SELF-TEST 98/98'] []
DISARM L10 SURVIVED ['SELF-TEST 98/98'] []
END72_SHA_UNCHANGED True 31032086bb1a5df3a39eb13f2660210fd1cbe17d0d9275636c7283f35ee37e8f
```

After the cases were added, the self-test exited 0 with `SELF-TEST 106/106` and 0 `^FAIL` lines. The comparison
printed `OLD 98 GREEN_MISSING []`, and `--rehearse` printed `REHEARSE_OK`. The after-matrix
(`86-13-end72-disarm-after.txt`):

```
DISARM L1 KILLED ['SELF-TEST 105/106'] ['inputs: the live seam gov is gov_changed']
DISARM L2 KILLED ['SELF-TEST 105/106'] ['inputs: the live seam resolves is git_resolves']
DISARM L3 KILLED ['SELF-TEST 105/106'] ['inputs: the live seam touches is commit_touches']
DISARM L4 KILLED ['SELF-TEST 105/106'] ['inputs: the live seam def_count is def_count']
DISARM L5 KILLED ['SELF-TEST 105/106'] ['inputs: the live seam head_equal is head_equal']
DISARM L6 KILLED ['SELF-TEST 105/106'] ['inputs: the live seam selftest is run_selftest']
DISARM L7 KILLED ['SELF-TEST 104/106'] ['inputs: the live seams bind input_equal to head_equal', 'inputs: load_env applies the live input seam']
DISARM L8 KILLED ['SELF-TEST 105/106'] ['inputs: the live seams are exactly the seven named seams']
DISARM L9 KILLED ['SELF-TEST 105/106'] ['inputs: load_env applies every live seam']
DISARM L10 KILLED ['SELF-TEST 105/106'] ['inputs: load_env applies every live seam']
END72_SHA_UNCHANGED True ce4cfd065d873ed77258444ef5d5348815188665aac975b63752df3143da8e0e
```

The reviewer probe `r3_end72.py` was run unchanged. Before the edits its output was byte-equal to `r3_end72.out`.
After the edits it printed `F_SAME True` (lines 1-6 byte-equal), followed by:

```
D3 self-test SURVIVED ['SELF-TEST 106/106']
SEAM gov KILLED ['SELF-TEST 105/106']
SEAM resolves KILLED ['SELF-TEST 105/106']
SEAM touches KILLED ['SELF-TEST 105/106']
SEAM def_count KILLED ['SELF-TEST 105/106']
SEAM head_equal KILLED ['SELF-TEST 105/106']
SEAM selftest KILLED ['SELF-TEST 105/106']
```

The file check printed `LONG 0 TAB 0 CR 0 NONASCII 0`, and no comment line contains a disarm anchor.

END72's header sentence 'applied by load_env and pinned by self-test' and 86-10-SUMMARY.md's sentence 'load_env's live seams are the module constant LIVE_SEAMS, and two executable self-test cases pin them.' overclaimed until C86-G7: only input_equal was pinned (R3-WR-02). After C86-G7 every seam is pinned by ten cases (W4, W5, S1..S8), so 'pinned' is now true; the count 'two' stays the 86-10 count. 86-10-SUMMARY.md is not edited.

## CHECK86 (R3-WR-01, R3-IN-04)

**RED** (`86-13-c86-selftest-red.txt`, the cases written into the file with no fix code; exit 1, error count 0):

```
FAIL classify: the v7.1 end-suite record pin is its committed sha256: got ['absent'] want ['b60cf40b...f22f15']
FAIL classify: an edited committed v7.1 end-suite record is refused: got ['CLASS83', 'COUNTS', 'FINDING', 'FINDINGS', 'INFO', 'rc 1'] want ['REFUSED', 'rc 2']
FAIL classify: the pin helper refuses an edited committed v7.1 end-suite record: got ['absent baseline_pin_refusal'] want ['REFUSED']
FAIL classify: a committed record that hashes to the pin is bound: got ['absent baseline_pin_refusal'] want []
FAIL classify: a pinned record absent at the add commit is refused: got ['absent baseline_pin_refusal'] want ['REFUSED absent']
FAIL derive: the pinned sources are the six derivation inputs: got [] want [...six paths...]
FAIL derive: the 79-PREREG.json pin is its committed sha256: got ['absent'] want ['43fb8e3a...31f57b']
FAIL derive: a derivation source that moved is a pin problem: got ['absent derive_pin_problems'] want ['<S76> moved']
FAIL derive: derivation sources equal to their pins are clean: got ['absent derive_pin_problems'] want []
FAIL derive: a derivation source absent at the record commit is a pin problem: got ['absent derive_pin_problems'] want ['<RR> absent']
FAIL check-record: a moved derivation source is a P86.pin problem line: got ['absent pins seam'] want ['PROBLEM P86.pin <S76> at <SYN_FROZEN> does not hash to its pin']
SELF-TEST 120/131
```

Above, the full pins are shortened to `b60cf40b...f22f15` and `43fb8e3a...31f57b`, and paths are shown as their
constant names; the file holds them in full.

**GREEN** (`86-13-c86-selftest.txt`): exit 0, `SELF-TEST 131/131`, 0 `^FAIL` lines, and
`OLD 120 RED_MISSING [] GREEN_MISSING []`.

**Real values** (`86-13-real.txt`):

```
REAL_PIN83_HEAD None
REAL_PIN83_ADD None
REAL_DERIVE_PINS []
ANCHOR8612 diff 1
ANCHOR8612 blobnone 1
ANCHOR8612 call 1
ANCHOR8612 const 1
```

`REAL12_SAME`: the unchanged `86-12-real.py` output is byte-equal to `86-12-real.txt`.

**Reviewer probe `r3_check86.py`**, run unchanged. Before the edits its output was byte-equal to `r3_check86.out`:

```
FAIL S3a honest 83 blob, honest baseline (control): got ['FINDING tests/t_syn_old.py::test_gone_in_79 in the 79 record, not collected, not registere', 'INFO GONE79 2', 'rc 1'] want []
FAIL S3b 83 blob edited before the add commit, same bytes given: got ['INFO GONE79 1', 'rc 1'] want []
FAIL S3c baseline_refusal over an edited committed blob: got ['None'] want []
SELF-TEST 123/129
SHA_PIN_83_IN_SOURCE 0
SOURCE_PINS_USES 2
```

After the edits (`86-13-r3c-post.txt`):

```
FAIL S3a honest 83 blob, honest baseline (control): got ['REFUSED .planning/phases/83-end-suite-disposition-closure/83-WREG-END.txt at ffffffffffffffffffffffffffffffffffffffff does not hash to its pin', 'rc 2'] want []
FAIL S3b 83 blob edited before the add commit, same bytes given: got ['REFUSED .planning/phases/83-end-suite-disposition-closure/83-WREG-END.txt at ffffffffffffffffffffffffffffffffffffffff does not hash to its pin', 'rc 2'] want []
FAIL S3c baseline_refusal over an edited committed blob: got ['None'] want []
SELF-TEST 134/140
SHA_PIN_83_IN_SOURCE 2
SOURCE_PINS_USES 4
```

`REST_SAME True`: every other line equals `r3_check86.out`. S3a is the probe's synthetic control. Its synthetic bytes
cannot hash to the real pin, so it is now REFUSED as well, as pre-registered. S3c still prints `None` (agent pick A2).

**Usage leg.** `--classify` without `--baseline` exits 2, and its first line begins `usage:`.

**Disarm legs** (`86-13-c86-disarm.txt`, in memory only; CHECK86's sha256 was unchanged after the run):

```
DISARM K1 KILLED ['SELF-TEST 130/131'] ['classify: the v7.1 end-suite record pin is its committed sha256']
DISARM K2 KILLED ['SELF-TEST 129/131'] ['classify: an edited committed v7.1 end-suite record is refused', 'classify: the pin helper refuses an edited committed v7.1 end-suite record']
DISARM K3 KILLED ['SELF-TEST 130/131'] ['classify: a pinned record absent at the add commit is refused']
DISARM K4 KILLED ['SELF-TEST 130/131'] ['classify: an edited committed v7.1 end-suite record is refused']
DISARM K5 KILLED ['SELF-TEST 128/131'] ['derive: the pinned sources are the six derivation inputs', 'derive: a derivation source that moved is a pin problem', 'check-record: a moved derivation source is a P86.pin problem line']
DISARM K6 KILLED ['SELF-TEST 129/131'] ['derive: a derivation source that moved is a pin problem', 'check-record: a moved derivation source is a P86.pin problem line']
DISARM K7 KILLED ['SELF-TEST 130/131'] ['derive: a derivation source absent at the record commit is a pin problem']
DISARM K8 KILLED ['SELF-TEST 130/131'] ['check-record: a moved derivation source is a P86.pin problem line']
DISARM K9 KILLED ['SELF-TEST 130/131'] ['derive: the 79-PREREG.json pin is its committed sha256']
CHECK86_SHA_UNCHANGED True 24246159329a7158cb85cd4f359b86222286945bf53eb22a8b5d899fb38415be
```

**File checks.** `TOKENS 4 2 10 CMTBAD 0`. `check_effective`'s call count is 1. The file check printed
`LONG 0 TAB 0 CR 0 NONASCII 0`, and no comment line contains a disarm anchor.

## Gate at C86-G8

| Command | Exit | Output |
|---------|------|--------|
| END72 `--self-test` | 0 | `SELF-TEST 106/106` |
| END72 `--rehearse` | 0 | `REHEARSE_OK` |
| CHECK86 `--self-test` | 0 | `SELF-TEST 131/131` |
| CHECK86 `--check-record PH/86-PREREG.json` | 2 | `REFUSED .planning/phases/86-end-suite-disposition-closure/86-PREREG.json is added by 0 commits, needs exactly 1` (no committed record; the fail-closed path) |
| SIT86 `--self-test` | 0 | `SELF-TEST 80/80` |
| SIT86 `--check-record ... --rev 25d5251c83ef3b8f4fce0fdaf38b250fc1d8a36b` | 0 | `UNRULED 0`, `PROBLEMS 0` |

Credential sweep `test_no_real_credential_or_key_material_in_the_repository`: `EXIT=0`, `1 passed`.

Porcelain was 267 while each checker was edited and uncommitted, and 266 after each commit. `FROZEN=0`. SIT86's sha256
is `147d6a5a1811f155cb600336580ead0a3e981fa3e01b7677ef864588b0c3c857`, unchanged.

## Agent picks

- **A1. R3-IN-04: enforce, not delete (agent pick (not a ruling)).** The developer ruled only "Gap plan
  (Recommended)". Enforcement closes the same gap class that R86-R3-V01 closed with a pin. All six derivation sources
  hash to their pins at HEAD, and deleting the constant would leave the derivations unpinned. The check runs in
  `check_record`. Consequences:
  - `--freeze --pass 2` does not run the pin check. This is a chosen limit, agent pick (not a ruling). It is
    compensated only downstream: the pass-2 record's `--check-record`, and `check_effective`'s call to it, run the
    check.
  - The other ten source pin table entries pin files that no CHECK86 code path reads, and they are not enforced. Two
    of them (`.planning/REQUIREMENTS.md` and `tests/suite_shards.json`) no longer equal HEAD.
  - The sub-id `P86.pin` is an agent pick (not a ruling).
  - Pinning `79-PREREG.json` is an agent pick (not a ruling).
  - A later legitimate change to any of the six derivation sources fails closed. It needs a plan that updates the pin.
- **A2. The 83 content pin is a separate helper, `baseline_pin_refusal`, not a branch inside `baseline_refusal`
  (agent pick (not a ruling)).** As a branch, it would turn the 86-12 case over synthetic bytes red.
  Consequence: the reviewer's S3c probe, which calls `baseline_refusal` alone, still prints `None`. The end-to-end S3b
  probe is REFUSED.
- **A3. The "extend W5" step is a new case, S8, directly after W5 (agent pick (not a ruling)).** W5 is unchanged. W4
  is the identity case for `input_equal`. S7 pins the key set (L8 proves it is load-bearing).
- **A4. Requirements are `[CDEND-01, CDEND-03]` (agent pick (not a ruling)).** END72 is CDEND-03's checker. Neither
  requirement is ticked.
- **A5. One checker per commit (agent pick (not a ruling)).** C86-G7 holds END72 alone, and C86-G8 holds CHECK86
  alone.
- **Context threshold (orchestrator pick, not a ruling).** The executor was told to stop before the next commit at 85%
  context on the monitor, measured against the monitor's starting baseline of about 65%. The threshold was not reached.

## Deviations

None. Every pre-registered value of § Fixed values matched on the first run: the Step 0 values, the RED counts, the
GREEN counts, the disarm matrices, the reviewer-probe lines, the real values, the tokens and the porcelain counts. No
STOP rule fired. The disarm scripts also print a trailing `*_SHA_UNCHANGED` line. This is an addition to the specified
output, not a change to it.

## Round-3 finding-to-plan map

| Finding | Route |
|---------|-------|
| R3-WR-01 | 86-13 (C86-G8) |
| R3-WR-02 | 86-13 (C86-G7) |
| R3-IN-04 | 86-13 (C86-G8) |
| R3-IN-01, R3-IN-02, R3-IN-03, R3-IN-05 | carried (R86-R3-V04 "Carry all four (Recommended)") |

Not touched: R3-IN-01, R3-IN-02, R3-IN-03, R3-IN-05, R2-IN-01, R2-IN-03, 86-REVIEW.md IN-01..IN-08, SIT86,
86-10-SUMMARY.md

STATE.md, ROADMAP.md and REQUIREMENTS.md are not edited by this plan. The orchestrator writes tracking by hand.

## Self-Check: PASSED

- END72 and CHECK86 exist at their new sha256 values (`ce4cfd06...` and `24246159...`).
- Commits `eccdda2f96` and `90d595909f` are in the log.
- Every `$SP/86-13-*` output cited above exists.
