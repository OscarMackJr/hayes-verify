---
phase: 69-run-package-final-suite-gates-owner-approval-and-go-no-go
plan: 10
subsystem: governance-records
tags: [DREG-01, DRED-01, P69-A2, D69-03]
requires: [69-09]
provides: [69-WREG-EXPECTED.txt, 69-WREG-CLASSIFY.py.txt (CLASS69)]
affects: [69-11, 69-12]
key-files:
  created:
    - .planning/phases/69-run-package-final-suite-gates-owner-approval-and-go-no-go/69-WREG-EXPECTED.txt
    - .planning/phases/69-run-package-final-suite-gates-owner-approval-and-go-no-go/69-WREG-CLASSIFY.py.txt
  modified: []
decisions:
  - "Agent pick (not a ruling): a node absent from 64.1-WREG-BASELINE-F.txt is attributed to the first committed Phase 65-69 record naming its test function (SUMMARY, then COMPARE, then PLAN, then other; by phase and plan), and classed ACCEPTED"
  - "Agent pick (not a ruling): nodes in the five new test files are listed ACCEPTED too (not left as NO_BASELINE_PASS), so a red or absent one is a finding"
  - "Agent pick (not a ruling): the one baseline node no longer collected is recorded as a `# GONE` comment line; CLASS65's grammar has no class for it"
metrics:
  completed: 2026-12-02
  tasks: 2
  files: 3
---

# Phase 69 Plan 10: final-suite expected set and classifier pre-registered — Summary

The DREG-01 comparison is now fixed before any shard runs. The expected set (C69-X) was written by script from
committed records plus a measured per-shard collection, and committed alone. CLASS69 (C69-K) was committed alone after
it: a byte copy of CLASS65 with only the four allowed changes. Its `--self-test` passes 31/31. No shard ran.

## Fixed values

- P0 `dfa8c9f310c532a2a9a57a08f8d0cd2007057e61`; PLANS_COMMIT `31ebd7586039d989c4fc22150be1a9bc2d353d2d`
  (ancestry `git rev-list HEAD | grep -cx` printed 1).
- PLAN_BASE `6bd201d1b36063bcafe78db2ec2b75d2f9715a50`. The PLAN file's sha256 is
  `7978a7193afba390415d7d77f90ca5aec13c6bc1405e0aa09ff56447bd7f87e2`, which equals the dispatched value.
- CLASS65 sha256 is `82087cd4082c8f6021ca1fe607765726b3e7e4661e34aa6747647a31b448ea75`, which equals the dispatched
  value. The copy script asserts it, and the file is unchanged after the copy.
- `tests/suite_shards.json` sha256 `ac290829c086b78440376821b8c288c772d5297f34efa3631abb4cedb6b691ed` (not edited).

## Commits

| Id | Hash | Subject | Files |
|----|------|---------|-------|
| C69-X | `8f1422634498d1d61519e68d56e8240271612ca4` | docs(69-10): pre-register the final-suite expected set (DREG-01, P69-A2) | `A 69-WREG-EXPECTED.txt` |
| C69-K | `a132b9e4a697dd3f486d2f5f168e50bfef25c2da` | docs(69-10): final-suite classifier copy (P69-A2) | `A 69-WREG-CLASSIFY.py.txt` |

| File | sha256 | Bytes |
|------|--------|-------|
| `69-WREG-EXPECTED.txt` (LF, 0 CR) | `e0f0de5b923eeb27be4cb78cf700520860638b572332fea8ddf1ffa994de7df7` | 39098 |
| `69-WREG-CLASSIFY.py.txt` | `8417c01ef98f800f651c06cd48bdb7c52e33fcb84f570025c3b9825a24ca2c8a` | 44082 |

## Task 1: collection and the expected set

Six `--collect-only -q -p tests.aa4_suite_netblock` runs, one per shard over exactly that shard's files. They ran
serially in one background command, with 0 venv python processes before each. Every exit was `PYTEST_EXIT=0`, and every
count equals the manifest:

| Shard | Collected | Manifest |
|-------|-----------|----------|
| 1 | 57 | 57 |
| 2 | 1534 | 1534 |
| 3 | 1656 | 1656 |
| 4 | 1498 | 1498 |
| 5 | 1305 | 1305 |
| 6 | 3484 | 3484 |

The sum is 9534, which equals `unsharded_collected`. No node is in two shards. All 15 RULED-REDS nodes are collected.

`69-10-prereg.py` read every input with `git show <PLAN_BASE>:<path>`:
- `65-WREG-EXPECTED.txt`: its NAMED lines and WATCH line;
- `.planning/v6.6-RULED-REDS.json`;
- `tests/suite_shards.json`;
- `64.1-WREG-BASELINE-F.txt`;
- 174 Phase 65 / 65.1 / 66 / 67 / 68 / 69 `.md` records.

Its output (`69-10-prereg.txt`) is:

```text
COLLECT_OK 57,1534,1656,1498,1305,3484 WHOLE 9534
RECORDS 174
COUNT PRIOR 10
COUNT NAMED 8
COUNT ACCEPTED 145
COUNT CARRIED 0
COUNT KEEPOLD 0
COUNT ASK_IF_RED 0
COUNT ACCEPTED_FIXED 5
COUNT ACCEPTED_NEW_IN_BASELINE_FILES 60
COUNT ACCEPTED_NEW_FILES 80
COUNT GONE 1
# GONE tests/test_run_service_entry_sources.py::test_each_pin_is_checked_in_its_own_place ## baseline PASSED, not collected; .planning/phases/67-full-2-0-3-re-pin-request-profile-ruled-outputs/67-07-SUMMARY.md
LINES 163 BYTES 39098
PREREG_OK
```

### Class counts (163 node lines)

| Kind | Count | Source |
|------|-------|--------|
| PRIOR | 10 | RULED-REDS REBASELINED: R66-C01..C06 and C09..C12, note `R66-Cnn REBASELINED` |
| ACCEPTED | 5 | RULED-REDS FIXED rows 7, 8, 13, 14 and 15 (F7a, F8a, F13a, F14a), note `R66 FIXED row <n>` |
| ACCEPTED | 60 | new since the baseline, in files the baseline already runs (output_regen 29, applicability_pin 30, request 1) |
| ACCEPTED | 80 | new files: riskmvp_fetch 37, v66_ruled_reds 15, v67_repin 13, v66_run_package 9, v66_gate_records 6 |
| NAMED | 8 | the 64.1 NAMED lines of 65-WREG-EXPECTED.txt, verbatim |
| CARRIED / KEEPOLD / ASK_IF_RED | 0 / 0 / 0 | |

- Every new node's note cites the record that names it. In total 24 records are cited, from 65-04 to 69-14:
  - Phase 69: 69-04 (2), 69-05 (7) and 69-14 (2) SUMMARYs; 69-08-PLAN (8) and 69-08-SUMMARY (1); 69-09-SUMMARY (6);
  - Phase 68: 68-03 (21) and 68-05 (16) SUMMARYs;
  - Phase 67: 67-06 to 67-14 SUMMARYs, plus 67-06-PLAN (2);
  - Phase 66: 66-06, 66-07 and 66-09 SUMMARYs;
  - Phase 65: 65-04 (3) and 65-05 (13) SUMMARYs, and 65.1-02/03/04 SUMMARYs.
- The re-collected Phase 69 additions are output_regen +11 (69-04 +2, 69-05 +7, 69-14 +2), 69-08 +9 and 69-09 +6. They
  equal the dispatched sums.
- Header lines: BASELINE, PRIOR, ACCEPTED, NAMED, ASK_IF_RED, `CARRIED: none`, GONE, the WATCH line of
  65-WREG-EXPECTED.txt verbatim, `# COLLECTED 57,1534,1656,1498,1305,3484` and `# WHOLE 9534`.
- CLASS65's `parse_expected`, loaded in memory, found 0 bad lines and 163 nodes, and the CARRIED hash equals
  CARRIED_SHA256.

Task 1 verify printed:
- `PREREG_OK`;
- `10`, `5` and `8` for the PRIOR R66-C, ACCEPTED R66 FIXED and NAMED counts;
- the COLLECTED and WHOLE lines as above;
- CR count `0`;
- `A	...69-WREG-EXPECTED.txt`.

## Task 2: CLASS69

`69-10-copy.py` copied CLASS65's bytes. It asserted the source sha256 and exactly one match for each replacement.
`diff 65-WREG-CLASSIFY.py.txt 69-WREG-CLASSIFY.py.txt` shows **9 changed lines** (`grep -c '^[<>]'`). All 9 belong to
the four allowed changes:

```text
23a24,26
> # Plan 69-10 (P69-A2): copied from 65-WREG-CLASSIFY.py.txt, which is not edited; only EXPECTED_SHA256, the
> # self-test's real-input paths, the usage text and this paragraph differ.
> #
25c28
< #   ... --baseline <64.1-WREG-BASELINE-F.txt> --expected <65-WREG-EXPECTED.txt>
---
> #   ... --baseline <64.1-WREG-BASELINE-F.txt> --expected <69-WREG-EXPECTED.txt>
83c86
< EXPECTED_SHA256 = "8e1893509545942da7385905a1bf4a9fdd95f6fa589420465ec59874d0c1fabf"
---
> EXPECTED_SHA256 = "e0f0de5b923eeb27be4cb78cf700520860638b572332fea8ddf1ffa994de7df7"
706c709
<     real_exp = here / "65-WREG-EXPECTED.txt"
---
>     real_exp = here / "69-WREG-EXPECTED.txt"
```

- The provenance paragraph is appended after the Plan 65-02 paragraph, as 65-02 did. It shows as three added lines: the
  `#` separator plus the two-line sentence.
- BASELINE_SHA256, CARRIED_SHA256, the baseline path (`here.parent / "64.1-..." / "64.1-WREG-BASELINE-F.txt"`) and all
  logic are unchanged.

`--self-test` exited 0 and printed no `FAIL` line. Its last lines are:

```text
REAL-BASELINE files 302 node-files 302 nodes 9387 lines 9387 runs shard-1=57 shard-2=1534 shard-3=1622 shard-4=1498 shard-5=1305 shard-6=3371
REAL-EXPECTED CARRIED=0 KEEPOLD=0 ACCEPTED=145 NAMED=8 PRIOR=10 ASK_IF_RED=0 P55_FAILED=0 P55_FILE=0
REAL-PINS OK (expected, CARRIED and baseline sha256 equal the pins; 0 CR in the expected file)
COVERAGE OK sub-rules=20 mutated=20
SELF-TEST 31/31
```

## P69-A2 (agent pick, quoted from 69-PLAN-RULINGS.md)

> **P69-A2 (Open Question 3):** the final-suite classifier is a copy of `65-WREG-CLASSIFY.py.txt` with its own
> pre-registered expected file, committed alone before shard 1 (65-02 precedent); `--baseline` stays
> `64.1-WREG-BASELINE-F.txt`, and `69-COMPARE.md` cites `65-WREG-BASELINE.txt` as BASE65, the Phase 65 baseline
> of SC3.

## Forward note for 69-11 / 69-12: one finding by construction

`tests/test_run_service_entry_sources.py::test_each_pin_is_checked_in_its_own_place` is in the baseline (PASSED) but
is no longer collected. 67-07-SUMMARY.md records it as deleted (GONE), and 67-COMPARE.md deselected it.

CLASS65 has no expected-file class for a removed node:
- with no line, it is `FINDING BASELINED ... baseline PASSED -> run ABSENT [CLASS.baselined]`;
- with a line, it is `CLASS.absent`.

So CLASS69 over the final run will print at least `FINDINGS 1` even if everything else matches. The expected file
pre-registers it as a `# GONE` comment line that cites its record. 69-11 / 69-COMPARE.md must judge that one finding
against this line. It is not a reason to change the classifier, which is the copy P69-A2 fixes.

## Delta checks (69 § Common)

- The commit window prints `0` at start and at close.
- `PORC_SAME` (268 lines), `REFS_SAME` (`ee9aa255…`) and `SCRIPTS_SAME` (the 3 pinned `scripts/` sha256).
- `git diff --name-only HEAD -- src tests schemas docs` prints only `tests/demo3_run_request_draft.py`.
- `git diff --quiet PLAN_BASE HEAD` over `src tests schemas docs scripts pyproject.toml .gitignore`, RULED-REDS and the
  Phase 65 directory exits 0.
- The P0 pins hold: the authorization and request schemas, `RUN_REQUEST_RULING_RECORD.json` and the two v4.1 records.
- Every SCRATCH script (`69-10-prereg.py`, `69-10-copy.py`, `69-10-explore.py`, `69-10-attrib.py`) has a `../ems`
  count of 0.
- No STATE.md, ROADMAP.md or REQUIREMENTS.md write, and no gsd-sdk / gsd-tools helper call.
- No shard ran. The only pytest invocations were the six collect-only runs.

## Scratch artefacts (sha256)

| File | sha256 |
|------|--------|
| `69-10-prereg.py` | `1b4b0f78ec346fd7eb3059a9a850374579a5bc24bcb909c4b03417a1092f25ae` |
| `69-10-prereg.txt` | `903cfcfd2766c3fbd3b149a4f481234baee4361c897da6e07e666718f45822dd` |
| `69-10-copy.py` | `8016e6b301de381f81a02875f2b048ed5938c79bca5643f786c78749ac71390b` |
| `69-10-selftest.txt` | `64b2db756366adda58b4165f37b8ac08cb18c46f1ded6ad1f1264880ae95d84c` |
| `69-10-diff.txt` | `be81b95f6a5961e5394fa4894d111437978a3fb0347379478deccf757abbed67` |
| `69-10-collect-1.txt` .. `-6.txt` | `55f2bdc6…`, `edcd89a9…`, `d7fce543…`, `a8a792d6…`, `e4c733de…`, `a9c4a344…` |

## Deviations from Plan

There were no auto-fixes. Two places go beyond the plan's literal text, and both are disclosed above:
- the `# GONE` comment line and its forward note;
- the 140 new-since-baseline ACCEPTED lines.

The plan's rules imply the ACCEPTED lines: without them, every new node in a baselined file would be a
`CLASS.baselined` finding, exactly as the eight 64.1 nodes would have been at Phase 65 without their NAMED lines.
No ASK_IF_RED node was needed, because every new node is named by a committed v6.6 record.

## Self-Check: PASSED

- Both files exist, and C69-X and C69-K are in `git log`, each listing exactly one `A` path.
- C69-X precedes C69-K.
