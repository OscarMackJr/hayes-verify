---
phase: 68-fetch-command-offline-end-to-end
plan: 04
subsystem: phase-end compare (SC3, SC5, DOUT-01)
tags: [compare, BASE65, SC3, SC5, DOUT-01, R68-07, R68-08]
requires: [68-01, 68-02, 68-03]
provides: [68-COMPARE.md]
affects: []
tech-stack:
  added: []
  patterns: [67-12 grouped serial run, merge, 66-04 judge against BASE65]
key-files:
  created:
    - .planning/phases/68-fetch-command-offline-end-to-end/68-COMPARE.md
    - .planning/phases/68-fetch-command-offline-end-to-end/68-04-SUMMARY.md
  modified: []
decisions:
  - "None ruled here; agent picks are labelled below"
metrics:
  duration: "about 1 h 25 min (runner 72 min)"
  completed: 2026-12-02
---

# Phase 68 Plan 04: phase-end targeted compare against BASE65 Summary

The 77-file Phase 68 set ran once in 23 capped serial groups (3032 nodes, 4244.77 s of pytest time), merged
`MERGE_OK` and judged `REAL_OK` against BASE65 with 0 `DIFF` lines. The only reds are the three pre-registered
R66-C01..C03 DEMO-0 nodes (`FAILURES_OK`). SC3's 27 named nodes all PASSED and no SC3 file, transport, run_service
module or golden changed since P0. That leaves DOUT-01 with nothing to rule for Phase 68.

Dispatch rule: `.planning/v6.6-DISPATCH-RULE.md`. Rules: 68 § Common (68-01-PLAN.md). This is a re-dispatch. The
earlier 68-04 attempt was stopped before any commit, and its scratch directory was not read, reused or deleted. This
run used a fresh SCRATCH `.../scratchpad/p68r`.

Fixed values: P0 `c2ff829173032e6a317cd25e7fd4d03c9b30b9c7`; PLANS_COMMIT `6697f52546a14e325c611aaa42d02cbe7a622c83`;
PLAN_BASE `ac3220865febb54d6282c33fa529ce7c305ba9c1`; PLAN sha256
`b7fd4ebbd063534ea30d4870e9434f1d61ed1ab7b7bf164ecf4f2f53298ad154`.

## Phase 68 commit map

| Id | Hash | Subject |
|---|---|---|
| C68-S | `d8431ab4fe7ae6a6710a21520d5b763dc1c0ff52` | docs(68-01): append the Phase 68 seam (R68-05) |
| 68-01 SUMMARY | `8e78f2142bc0190b24768f3f69de28d243c580f2` | docs(68-01): summary |
| C68-M | `75e438a280b14509a96258ea273648be023eadd7` | feat(68-02): add the RiskMVP fetch command and bump the module-scope tripwire 61 -> 62 |
| 68-02 SUMMARY | `9b4ec3de51b314f486712ecf65a1c52b384850eb` | docs(68-02): summary |
| C68-T | `15835566078f57d56256517c1e6488438c4f8309` | test(68-03): the 21 named fetch and offline end-to-end tests, shard-6 row and re-recorded counts |
| 68-03 SUMMARY | `ac3220865febb54d6282c33fa529ce7c305ba9c1` | docs(68-03): summary |
| C68-C | `2714645cc0567f2f3d4565c3d8780f730fe7164b` | docs(68-04): phase-end targeted compare against BASE65, SC3 and DOUT-01 record (SC3, SC5) |
| 68-04 SUMMARY | this commit | docs(68-04): summary |

C68-C name-status: `A	.planning/phases/68-fetch-command-offline-end-to-end/68-COMPARE.md`. Commit window after
PLANS_COMMIT: 6 at start, 7 after C68-C, 8 after this commit.

## Requirement-to-evidence map

- **DFETCH-01**: the fetch command is C68-M. Its SC1/SC2 tests are in C68-T (`tests/test_riskmvp_fetch.py`, 21 nodes,
  G04-fetch `21 passed`, all NEW under `--new-file`). The SC3 record is in 68-COMPARE.md § SC3 (27/27 PASSED,
  `SC3_FILES_SAME`).
- **DE2E-01**: `tests/test_riskmvp_fetch.py::test_the_fetch_output_seals_offline_through_the_run_service` PASSED in the
  merged run. The R68-02 chain (the existing indirect chain plus the "It is not a live assessment." sentence) is
  asserted by C68-T, with no src change outside the new module (`PHASE_SURFACE_EXACT`).
- **DOUT-01**: the vacuity record in 68-COMPARE.md § DOUT-01. Both goldens are unchanged P0..HEAD and HEAD..worktree, and
  `test_every_admitted_output_equals_a_fresh_regeneration` PASSED (`DOUT01_VACUOUS`).

The orchestrator ticks requirement boxes by hand after verification. None is ticked here (`REQUIREMENTS_UNTOUCHED`).

## Compare result

```text
SUMMARY 3 failed, 3029 passed in 4244.77s
NODES BASE65 2993 RUN 3032 NEW 39 FLIPS 3 DESELECTED 0
REAL_OK
```

`JUDGE_EXIT=0`; DIFF lines 0; spec `GROUPS 23 FILES 77 NODES 3032` / `SPEC_OK`; done file `DONE`; merge `MERGE_OK`;
CAP_EXCEEDED 0; RERUN_3600 0. G23-det ran in 1408 s of its 3,600 s cap, and G20-mk in 509 s of its 900 s cap.
Failure check:

```text
LOC tests/test_demo0_source_classifier.py:1309: AssertionError SECTIONS 1 FRAGMENT ok
LOC tests/test_demo0_summary.py:404: AssertionError SECTIONS 1 FRAGMENT ok
LOC tests/test_demo0_summary.py:409: AssertionError SECTIONS 1 FRAGMENT ok
GROUPS_READ 23
FAILURES_OK
```

## Scratch scripts and their sha256

All under `/c/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/968c40f7-8ce9-4e66-89be-8533b18a223e/scratchpad/p68r`.

| File | sha256 | Origin |
|---|---|---|
| 68-04-judge.py | `21a96e1e1880c6fa911f7a9c50a4e6284cbe5e6d2879ca36d9562e4d2c290b84` | extracted (66-04 `#### EXACT judge`) |
| 68-04-merge.py | `a15493a683e2aa101a9bcd3a7e6c37bb375dec3ce9d576de64a45126b2ab7de7` | extracted (67-12-SUMMARY `### 67-12-merge.py`) |
| 68-04-spec.py | `a862bccbba09f1d86f87dab0eac42642d65627e782596a32f6bca5ad1b9df438` | extracted |
| 68-04-run.sh | `2150e6d482885e16217c71a76244dd220578a8fa81acead17030939ad06116d3` | extracted |
| 68-04-options.txt | `2b635920bc0a07a8ffdf3e4ab8e24c9164ad24a45a0a789dd8e0c38e8ae55234` | extracted |
| 68-04-fileset.txt | `fc9105507a0c780426a0d01be43ad2e5f22a94a09f41f4ad8cbc748c2d78338b` | extracted |
| 68-04-groups.txt | `6c87274cb604453384f3d6317e3dd7fcb2bd74f16651d1832e08803510f1a7a1` | extracted |
| 68-04-failures.py | `c12474e0f7985a3e49243c4013f2c5d645e4523165fd4595157636371a85eda1` | extracted |
| 68-04-sc3.py | `7a964c55b758360f184d83c38936719d53227038f99be009fd25ecfc53f6c9f2` | agent-written (SC3 node table) |
| 68-04-diff.sh | `066a01bfecc1d6dbeff1fff45d2f24b1fb8ccb05474aa643af977d7507a9c0cc` | agent-written (diff checks) |
| 68-04-judge.sh | `e3a8860f8573ea59cb18496a73eb57c75f8af152f618a6d14d78654174e0e15b` | agent-written (merge, judge, failures wrapper) |
| 68-04-collect.sh | `d726ee5dec508894178c84b7924a1ad07487f5b8a18a205b8762fdd2d7afb637` | agent-written (collect wrapper) |
| 68-04-setup.sh | `753012e9edb5729cc2fe5a771fa3ec0f4c08a5edd14836ca5e771fe5fcb5ccc2` | agent-written (snapshots, EXTRACT calls) |
| 68-04-env.sh | `7199158cad3b809b44611367aa6f5e00a54121edf15f8a05bcd5f85cd2c1e95c` | agent-written (variables) |

Every extracted file came from the 68 § Common EXTRACT command and was never retyped. The `../ems` grep over every
68-04 script prints 0.

## Delta checks

- `PORC_SAME`: the porcelain is 268 lines before and after, compared with `cmp`.
- `REFS_SAME`: `refs/remotes/origin/main` is `ee9aa255451591e1e64c611b2ffbcb6e60e43ede`.
- `SCRIPTS_SAME`: the 3 pre-existing `scripts/` paths have the same sha256 at the start and the end.
- The working-tree diff under src/tests/schemas/docs prints only `tests/demo3_run_request_draft.py`, which is the
  pre-existing, exempt modification.
- CHECK66 prints `PLANS 40` / `PROBLEMS 0`.
- `PHASE_SURFACE_EXACT`, `PROTECTED_SAME`, `SC3_FILES_SAME`, `DOUT01_VACUOUS`, `GOLDENS_AND_SC3_SAME`.
- No file outside `.planning/` was written. No STATE.md, ROADMAP.md or REQUIREMENTS.md edit was made, and no
  gsd-sdk tracking helper was used.

## Agent picks (not rulings)

- Agent pick (not a ruling): the SC3 table reads node outcomes from the merged run's `-rA` short-summary lines
  (`PASSED <nodeid>`). It takes all LIVE-04 nodes as every node of `tests/test_run_service_retained_gates.py` in the
  run, which is 14 and includes the three named ones.
- Agent pick (not a ruling): small wrapper scripts (env, setup, collect, judge, diff) ran the plan's own commands
  so that no long command ran in the foreground. Each is listed above with its sha256.
- Agent pick (not a ruling): 68-COMPARE.md writes the file set in summary form, citing the extracted file and its
  sha256, and does not repeat the 77 lines.

## Deviations from Plan

None. The plan was executed as written, with no STOP and no checkpoint.

## Self-Check: PASSED

68-COMPARE.md exists and is committed at `2714645cc0567f2f3d4565c3d8780f730fe7164b`. Every scratch file named
above exists.
