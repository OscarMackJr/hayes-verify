---
phase: 86-end-suite-disposition-closure
plan: 18
subsystem: end-suite pre-registration (round 2)
tags: [prereg, freeze, CHECK86, CDEND-02]
requires: ["86-17 (C86-L 3075ca1a0a, 86-FIXED-LEDGER.json)"]
provides: ["PH/86-PREREG.json at FROZEN1 732965c3afdf7ef5d08f6a3df83a494459c9d03c"]
affects: ["86-19 (governed run starts at FROZEN1)", "86-20", "86-21"]
key-files:
  created:
    - .planning/phases/86-end-suite-disposition-closure/86-PREREG.json
  modified: []
requirements-completed: []
requirements-contributed: [CDEND-02, CDEND-01]
decisions:
  - "agent pick (not a ruling): base79 and reference_79 inherited unchanged from 83-PREREG.json"
  - "agent pick (not a ruling): expected_pass entry shape {ids, node, shard, source}, one per ledger TEST node plus the three store legs (ids [D79-03])"
  - "agent pick (not a ruling): the sources list (10 HEAD blobs: CLASS72, tests/suite_shards.json, six DERIVE_SOURCES, 83-WREG-END.txt, the ledger)"
  - "agent pick (not a ruling): this SUMMARY is held in $SP and committed by 86-19 Part B"
metrics:
  completed: 2026-12-15
  tasks: 2
  files: 1
---

# Phase 86 Plan 18: Round-2 pre-registration and the frozen commit Summary

The round-2 pre-registration record `86-PREREG.json` (record_kind `V72_P86_PREREGISTRATION`) was built in
scratch from measured and CHECK86-derived values only. A seam dry run through CHECK86 `check_record`
printed `PROBLEMS 0`, and both negative controls fired. The record was then committed alone as
**FROZEN1 `732965c3afdf7ef5d08f6a3df83a494459c9d03c`**. CHECK86 `--check-record` printed `PROBLEMS 0`, and
`scripts/suite_precheck.py <FROZEN1> 266` printed `PRECHECK_OK`.

This is the re-dispatch after R86-P2-12 ("Amend plans, re-dispatch (Recommended)", 86-WHOLE-RULING.md,
d76be9da04). The plan was amended at 0138226fbc, plan sha256
`788805bcb665acfceaa33b78cd7c079231a4bb9703b0e64a13bb77fe248efb70`.

## Record

- Path: `.planning/phases/86-end-suite-disposition-closure/86-PREREG.json`
- sha256 `dd3d0408fe5dd4caee4e59f6b438587782428c9e387ce837dd4fdf46d2564f07`, 22106 bytes, canonical JSON
  (`json.dumps(sort_keys=True, indent=2, ensure_ascii=True) + "\n"`); `cmp` equal to `$SP/86-18-PREREG.json`.
- plan_base `0138226fbcf77afe6b734146851c917c8e6195d1`; lastfix `25839e429f9f310037838affbc1516c876ee6b87`.

## Step 0 (`$SP/86-18-start.txt`)

PLAN_BASE 0138226fbc…, N0 266, PLAN_SHA 788805bc…, CHECK86 be7cd227…8754c82, END72 ce4cfd06…, SIT86
147d6a5a…, CHECK83 298380e2…, ENDCHK a2c78e20…, FROZEN 0, PROC 0, LASTFIX 25839e42…, C86L
3075ca1a0acd346181dd893c862a160f50dd39e1, NOREC 1, STORE 3, MANIFEST 6ade4e78…dd1956, `STEP0 OK`.
HEAD 0138226fbc is the orchestrator's later tracking/plan commit after the 86-17 SUMMARY. Step 0 allows it,
and LASTFIX is unchanged.

## Build lines (`$SP/86-18-build.txt`)

```
WHOLE 10117
BASELINE 10050
NEW 67
GONE 0
PASS 38
PARAM 8
REASONS_OK
DERIVED_OK
RED_OK
KEYS_OK
BUILD_OK
```

The freeze-candidate collect-only was re-run with `-B` (rules block): `10117 tests collected`, `EXIT=0`.
PASS 38 = 35 ledger TEST nodes + 3 store legs. PARAM 8 = `test_r_inst_is_load_bearing[a|b|c]` + the five
`test_a_missing_run_record_key_refuses_with_a_code[...]` ids. No entry's shard differed between the
83-PREREG value and the HEAD manifest.

## Dry run and negative controls (`$SP/86-18-dry.txt`)

```
PROBLEMS 0
# main rc 0
# neg-red: PROBLEM P86.record expected_red differs from the RR + R71-E1 derivation
# neg-red: PROBLEMS 1
NEG_RED_FIRES
# neg-ledger dropped: AUD71-5 tests/test_v67_consumption_record.py::test_the_aud71_5_test_leaves_no_dangling_link
# neg-ledger: PROBLEM P86.pin .planning/phases/86-end-suite-disposition-closure/86-FIXED-LEDGER.json at SYNTH does not hash to its pin
# neg-ledger: PROBLEM P86.ledger tests/test_v67_consumption_record.py::test_the_aud71_5_test_leaves_no_dangling_link is in expected_pass but no ledger entry names it
# neg-ledger: PROBLEMS 2
NEG_LEDGER_FIRES
EXIT=0
```

## Post-commit results (verbatim; `$SP/86-18-post-*.txt`/`.exit`)

1. name-status (EXIT=0): `A	.planning/phases/86-end-suite-disposition-closure/86-PREREG.json`
2. `--check-record` (EXIT=0): `PROBLEMS 0`
3. `git diff --quiet 25839e429f9f310037838affbc1516c876ee6b87 FROZEN1 -- src tests scripts`: EXIT=0
4. store dirs (EXIT=0):
   `STORE_OK C:/temp/v67-run/store`
   `STORE_OK C:/temp/v67-run/retained-parent/retained-riskmvp-42aa362c`
   `STORE_OK C:/temp/v70-render`
5. precheck (EXIT=0):
   ```
   CHECK head 732965c3afdf7ef5d08f6a3df83a494459c9d03c
   CHECK venv 0
   CHECK porcelain 266
   CHECK diff 0
   CHECK conftest 0
   CHECK dangling DANGLING 0
   PRECHECK_OK
   ```

## Registered reasons (computed by CHECK86 section_of/first_eline/reason_of over C:/temp/v71-p83/pass-2)

| id | pass-2 file | exc_class | eline_sha256 | vs plan table |
|----|-------------|-----------|--------------|---------------|
| R66-C01 | shard-6.txt | AssertionError | bbd27f2bf2eeb7fd67b88d64bb9dcc5fb4a94e12b8fb929563f4210a3520a70a | EQ |
| R66-C02 | shard-4.txt | AssertionError | d301f692e2fa911ffc9e246c9b57826332c572decc1898672167264e5d289ba9 | EQ |
| R66-C03 | shard-4.txt | AssertionError | d301f692e2fa911ffc9e246c9b57826332c572decc1898672167264e5d289ba9 | EQ |
| R66-C04 | shard-5.txt | AssertionError | 919854ccdbda2aa27e26a88d40ba70aa85115953c2f8bd6dfc9184c73b35fbda | EQ |
| R66-C05 | shard-3.txt | AssertionError | d77958b89fff2c34eb3a07b4db34947198cf4796ddbbd5973b52c50c7d5a3133 | EQ |
| R66-C06 | shard-3.txt | AssertionError | d77958b89fff2c34eb3a07b4db34947198cf4796ddbbd5973b52c50c7d5a3133 | EQ |
| R66-C09 | shard-4.txt | AssertionError | 46d7811646fea2101867e914f2a432798560bfb64aa2a1a921c223e811e4cf10 | EQ |
| R66-C10 | shard-4.txt | `assert False is True` | 73b5e9020dc6335f5a8d156167cb739a86e1945f1d31c1095d944e7d0bb35b2e | EQ |
| R66-C11 | shard-4.txt | `assert None is not None` | 003b9205e853b45150ccbebf6f4c6990aec53250da6e3c55fcda39829cd91fe5 | EQ |
| R66-C12 | shard-4.txt | `assert b'{\n  "schem...  }\n  ]\n}\n' == b'{\n  "schem...  }\n  ]\n}\n'` | aa062e704c8854413be55efbed4dd69852b32ebef8e59ce9454d8b1158e30639 | EQ |
| R71-E1 | shard-5.txt | AssertionError | 02853b4b8b15061b55560237d966d1d1a54f638ee2034d9a4f5659b6eea4a3b8 | EQ |

(The pass-2 file names are the v7.1 pass-2 assignment. The record's `shard` field is read from the HEAD
manifest.)

## Predictions (frozen)

`gone79` 0, `new79` 67, `param_ids` 8, `whole_collected` 10117, `measure_record` "after the last pass only
(SUITE-SHARD-PROCEDURE section Record); the call's union check refuses on the failed set (planner-measured),
see 86-19 Part B", `union_check` "union-check prints one 'failed set differs: ...' line and PROBLEMS 1 (its
V61/V62 expected lists do not equal the end suite's 11 reds)", `shard_ceiling` "every shard under 3600 s".

## Agent picks and rulings

- agent pick (not a ruling): `base79` `4d73c2a404876dcf0973127a10f29fe8ac8df0c3` and `reference_79` inherited
  unchanged from the v7.1 record 83-PREREG.json.
- agent pick (not a ruling): the expected_pass entry shape is `{ids, node, shard, source}`. There is one
  entry per ledger TEST node, with ids = every ledger id naming it and source = the ledger path. There is one
  entry per store leg, with ids `["D79-03"]` and source `tests/test_demo5_real_render.py`.
- agent pick (not a ruling): the source list is 10 `{path, sha256}` entries of HEAD blobs (CLASS72,
  `tests/suite_shards.json`, the six CHECK86 DERIVE_SOURCES, 83-WREG-END.txt, the ledger), sorted by path.
- agent pick (not a ruling): the exemption-list entries (timeout, absent, skips, watch, gone79 `[]`) were
  copied from 83-PREREG.json. Their `shard` field was re-read from the HEAD manifest, and no value changed.
  DERIVED_OK confirmed them against CHECK86 `derive_lists` and `derived_problems` at HEAD.
- agent pick (not a ruling): this SUMMARY is held in `$SP` and is not committed by this plan. 86-19 Part B
  commits it.
- Ruling, not an agent pick: CHECK86 `--freeze` (pass 1) was not run, per R86-P2-05 "Carry, disclose
  (Recommended)" (`PH/86-R2P-RULINGS.md`, 18f5c4bb1f; finding R2P-01, carried to § E by 86-21). Post-commit
  steps 1-3 stand in for it.

## Disclosure (carried, not ruled)

`PH/86-R2C-RULINGS.md` § Not ruled, checker info I-d: the frozen `predictions.measure_record` text ("... see
86-19 Part B") is stale under R86-P2-Q2A (A1). After a D86-05 pass 2, the manifest closes by C86-M and
`measure-record` is never called.

## Deviations from Plan

None. The plan was executed as amended. The collect-only ran with `-B`, as the rules block requires. The
first run's collect did not use `-B`, which 86-WHOLE-RULING.md records. The re-run measured the same 10117.

## Self-Check: PASSED

- FOUND `.planning/phases/86-end-suite-disposition-closure/86-PREREG.json` (cmp equal to scratch)
- FOUND commit 732965c3afdf7ef5d08f6a3df83a494459c9d03c (HEAD, one `A` line)

- R86-P2-13 (86-REQCOV-RULING.md): the frontmatter line reads `requirements-contributed: [CDEND-02, CDEND-01]`,
  not the plan's pinned `[CDEND-02]`, so the CDREC-01 frontmatter gate sees no `uncovered` id; nothing is ticked.
