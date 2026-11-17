---
phase: 51-closing-gate-review-packet-governed-suite-blocking-ruling
plan: 10
subsystem: closing-gate-records
tags: [ems-record-2, measurement-record, packet, records-commit]
requires: [51-09]
provides: [EMS record 2, SUITE-MEASURE-PHASE-51.json, the packet's suite and EMS figures]
affects: [51-11]
key-files:
  created:
    - .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json
  modified:
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-EMS-RECORD.md
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-REVIEW-PACKET.md
requirements-completed: [HGATE-02]
duration: about 25 min (orchestrator only)
completed: 2026-11-16
---

# Phase 51 Plan 10: EMS record 2, the records commit (D51-04, D51-05, HGATE-02) Summary

Written after R (`6eb598361a99fb0c8f09444fdf56facdf5b0d6cd`).

## Task 1 -- EMS record 2 (checkpoint:human-action, blocking)

- Before asking: HEAD = F `efbbf7884cbdeb99ed4f24be032c0a6a9473a0bf`; no test process running.
- The developer ran the same prepared command with `!` in the main session. Printed lines, verbatim:

  ```
  08214d8d7c630f8cc87ddc94574d30a36d221528
  feature/ems-aa3-archive-applicability-authority
  118
  ```

- Written under `## Record 2` only (date 2026-11-16, this repository's HEAD F), LF (CR 0), committed
  alone: `26acc182e03511e6d4e98f1c65e280d1701d459d`, parent F.
- `51-EMS-CHECK.py.txt --require-taken 2`:

  ```
  RECORD 1 TAKEN
  RECORD 2 TAKEN
  RECORDS DIFFER
  DIFFERS HEAD '663abf7551b39966c62a11178f064d4e1156760e' -> '08214d8d7c630f8cc87ddc94574d30a36d221528'
  PROBLEMS 0
  ```

  The EMS HEAD moved between the two records; branch and porcelain count (118) did not. Orchestrator
  inference, labelled as such: this matches the other local session that was running EMS tests during
  the suite (51-09 SUMMARY). The packet discloses the difference (`FIG ems_verdict = RECORDS_DIFFER`,
  `FIG ems_differs_head`), as D51-05 requires.
- The developer was then told the power settings may be restored (`powercfg /change monitor-timeout-ac
  15`, `standby-timeout-ac 60`, `monitor-timeout-dc 3`, `standby-timeout-dc 3`); no agent ran them.

## Task 2 -- the records commit (`420bb2ffd1d187993723edde4e6a546ee2ef2adf`)

- `git show F:tests/suite_shards.json > $SP/manifest-pass-1.json`; `measure-record` run as the plan
  names it (without `--write-manifest`, `--measured-on 2026-11-15`, `--pass-number 1`, `--phase 51`):
  printed `RECORD pass 1 collected 8929`, exit 0, no CEILING line, no REFUSED line.
- Record check: `51 efbbf7884cbdeb99ed4f24be032c0a6a9473a0bf 13 []`.
- `write_packet()`; packet equals `render_packet()`.
- Before the commit, one process: `tests/test_v61_closing_packet.py tests/test_v61_closing_gate.py` --
  `79 passed in 228.92s (0:03:48)`, 0 failed (the three named packet tests are defined: grep count 3).
- Committed together with explicit paths: `A .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json`,
  `M 51-REVIEW-PACKET.md`.
- Post-commit verify: `6 passed in 14.57s`; then
  `efbbf7884cbdeb99ed4f24be032c0a6a9473a0bf (True, [], True)`, exit 0.
- `test_the_selfkey_outcome_also_needs_the_round_two_plants` alone (R51-126, R51-147): `1 passed in 9.00s`
  -- the first observation of it passing after a records commit.
- `git diff --quiet F HEAD -- tests scripts src CLAUDE.md` `EXIT=0`; `git log --format= --name-only F..HEAD |
  sort -u` printed exactly the EMS record, the packet and the measurement record; porcelain 268.

## Task 3 -- D51-06 stop

Not performed: the equal path (union-check `failed 13`, `PROBLEMS 0`); `51-SUITE-MISMATCH.md` does not
exist; no question was asked.

## Threat Flags

None.
