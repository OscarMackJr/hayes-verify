---
phase: 79-baseline-suite-shard-measurement
plan: 01
subsystem: suite-runtime / baseline pre-registration
tags: [CLBASE-01, D79-04, D79-03, pre-registration, frozen-commit]
requirements: [CLBASE-01]
key-files:
  created:
    - .planning/phases/79-baseline-suite-shard-measurement/79-PREREG.json
    - .planning/phases/79-baseline-suite-shard-measurement/79-PREREG-CHECK.py.txt
metrics:
  completed: 2026-12-09
  tasks: 3/3
  commits: 1 (C79-P)
---

# Phase 79 Plan 01: Baseline pre-registration and CHECK79 Summary

The v7.1 baseline expected-red record (79-PREREG.json) was derived by script from the committed sources. It is
committed alone with its checker CHECK79 as the frozen commit C79-P = 4d73c2a404876dcf0973127a10f29fe8ac8df0c3.
CHECK79 provides --self-test, --check-record, --classify and --freeze. It loads CLASS72 by runpy, pinned by sha256.
CHECK79 rules on nothing.

## Fixed points

- PLAN_BASE 57697703633c250b94e771363f7a1a401b5e3466; N0 266; PLAN sha256 ff1dd54a...b283 (matched).
- RULINGS_SHA256 228c6114257cad9276e1893549e3fcb3bb2fe71cd6d331a4b1ac58a067710a61: RULINGS_SHA256_FILLED, RULINGS_TRACKED.
- BASE diff `git diff --quiet 45ea4b20c0 HEAD -- src tests scripts`: exit 0 (before the build and again in the precheck).
- C79-P = FROZEN = 4d73c2a404876dcf0973127a10f29fe8ac8df0c3. Its name-status is exactly two `A` lines.
- sha256 79-PREREG.json: 43fb8e3acfa3a04ac151657526d6cc5b49e15bf9683130a9d48236fd3131f57b
- sha256 79-PREREG-CHECK.py.txt: 4094a874b83976035fb6a6a5e24cc696ce6ff72b0d05983088e473d62b5bcfa8

## Task 1: build

The builder is `C:/temp/v71-p79/79-01-build.py`; it checked all 8 source pins before writing. The counts are sources 8,
expected_red 11, expected_red_timeout_only 2, expected_pass 8, expected_absent 3, known_skips 1, watch 1 and rulings 3.
The build ended with `BUILD_OK`. The Task 1 verify printed `11 2 8 3 1 8 3`, and the expected_red ids are R66-C01..C06,
R66-C09..C12 and R71-E1. The rulings were parsed from the file as R79-01 "Rebind in memory (Recommended)", R79-02
"Accept, record it (Recommended)" and R79-01a "Stands as ruled (Recommended)". `CR 0 NONASCII 0`.

## Task 2: CHECK79

- Self-test: `SELF-TEST 26/26` (exit 0). It covers the control, all 12 sub-ids, the extra cases (watch red, ERROR
  unlisted, ERROR on DEMO0, three timeout_not_timeout forms, expected_pass SKIPPED and ABSENT, XPASS, the CLASS72 pin),
  the interpreter guard in all four modes, and the three rulings-parser cases. It also asserts that every sub-id is
  fired by some case.
- `--check-record`: `PROBLEMS 0` (exit 0).
- Rehearsal over the six counted 72-WREG-FINAL blocks (9713 nodes, `C:/temp/v71-p79/79-01-rehearsal/`) gave
  `EXIT=1`, `FINDINGS 3` (the three store legs, ABSENT, [P79.expected_pass]) and `INFO CHANGES 0`. This matches the
  figure pre-registered in the plan. COUNTS: PRE 11, PRE_TIMEOUT 0, PASS_OK 7, ABSENT_OK 3, KNOWN_SKIP 1, WATCH_OK 1,
  nodes 9713.
- `LONG 0 TAB 0 CR 0 NONASCII 0`; ruff on the file: all checks passed.

## Task 3: preconditions, commit, freeze, sweep

- Precheck (`79-01-precheck.txt`): PS_COUNT 0; PORCELAIN 268 (N0+2); EXIT=0; CONFTEST 0; DANGLING 0 (`.pytest-temp`
  exists); BASEDIFF_EXIT=0; STORE_OK.
- Unreadable pre-check: EXIT=0; surface 4394, skipped 9, pinned 9; offender files 0; `UNREADABLE_SAME`.
- After the commit: porcelain 266 = N0; `EXIT=0` for the pyproject/src/schemas/contracts/.gitignore diff; conftest count 0.
- `--freeze 4d73c2a4...`: DIFF_EXIT 0, ANC 1, NAMESTATUS = the two A lines, BLOB_EQUAL True, `FREEZE_OK` (EXIT=0).
- Key sweep `test_no_real_credential_or_key_material_in_the_repository` (background): EXIT=0, `1 passed in 1.24s`.
- HEAD_IS_FROZEN.

## Agent picks (not rulings)

- `$SP` = C:/temp/v71-p79: agent pick (not a ruling).
- run_order shard-1..shard-6 in manifest order: agent pick (not a ruling).
- C79-P holds exactly the two files: agent pick (not a ruling).
- In CHECK79, nodes in a list are judged by their list's rule only. The generic rules skip_unknown, other_outcome and
  red_unregistered apply to unlisted nodes, so each plant fires exactly one sub-id. A DEMO0 id ABSENT is P79.absent.
  An expected_red node in XFAIL/XPASS/SKIPPED is P79.other_outcome. A DEMO0 id PASSED is PASS_OK. Agent pick (not a
  ruling).
- The unreadable pre-check script also puts `<repo>/src` on sys.path (in addition to the planned `tests/`) so that
  `hayes_verify` resolves to this repository (T-1-28): agent pick (not a ruling).

## Deviations from Plan

- [Rule 1 - lint] Two ruff findings in CHECK79 (ISC004 implicit concatenation, PLW1510 missing `check=`) were fixed
  before the commit. Three header lines over 100 columns were rewrapped. No behaviour change; the self-test,
  check-record and rehearsal were re-run on the final bytes.

## Self-Check: PASSED
