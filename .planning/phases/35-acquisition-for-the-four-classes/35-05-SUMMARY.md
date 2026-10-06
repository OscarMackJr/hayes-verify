---
phase: 35-acquisition-for-the-four-classes
plan: 05
subsystem: testing
tags: [import-closure, network-confinement, byte-stability, sc4]
requires: [35-04]
provides: [D35-15 network sweep over demo2/demo3 layer, SC4 byte-stability pins, S10 token sweep]
key-files:
  created: [tests/test_demo2_layer_confinement.py]
  modified: [tests/suite_shards.json, .planning/phases/35-acquisition-for-the-four-classes/35-RED-OBSERVATIONS.md]
requirements: [ACQ-05, ACQ-04]
metrics:
  completed: 2026-10-05
---

# Phase 35 Plan 05: Layer confinement sweep and phase gate Summary

One sweep proves every `demo2_*`/`demo3_*` module is transitively network-free using the launcher's own
`import_closure` (closing CR34-05), the demo1a/demo1b orchestrators are pinned byte-stable by sha256 and
`git diff --quiet`, and the phase gate subset reads green within the known failure.

## Commits

- 29337cc574 test(35-05): sweep, pins, token sweep (new test file, shard row, ledger)
- bd93ba532b test(35-05): phase gate record (ledger only)

## Results (pytest final summary lines)

- `tests/test_demo2_layer_confinement.py`: `13 passed in 0.40s`
- (a) nine `tests/test_demo2_*.py`: `242 passed in 8.23s`
- (b) `tests/test_demo3_*.py`: `100 passed in 413.97s (0:06:53)`
- (c) governance subset: `1 failed, 249 passed in 360.36s`; failed id
  `tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build` (pre-registered)
- (d) `tests/test_demo0_*.py`: `1119 passed in 3700.82s (1:01:40)`
- partition gate `11 passed`; line-length gate `8 passed`
- SC4: `git diff --quiet c5d7a56df4 HEAD -- <demo1a/demo1b/schemas/...>` EXIT=0; `git diff --quiet -- src`
  after restore EXIT=0; `git ls-files src/hayes_verify | grep -c demo2_` = 2
- Measured sha256 pins and closure tops equal the pre-registered figures.

## REDs (35-RED-OBSERVATIONS.md, `## 35-05 Task 1`)

Transitive arm (own-imports-only disarm) failed `assert []`; planted function-local `import socket` in
`demo2_evidence_acquisition.py` failed naming `socket`. Both restored with equal sha256.

## Deviations from Plan

None in code. Process notes: one Bash call was denied by the guard for a stray bare `python` token in my
own command (typed by mistake; no effect); I re-ran the intended command without it. A gate script was
first drafted by heredoc then rewritten with the Write tool before use.

## Threat Flags

None. The test layer calls `git` via `subprocess` (permitted: the swept layer may not); the aa4
suite-wide confinement gate scans only aa4 paths, so no sanctioned-map change was needed.

## Known Stubs

None.

## Self-Check: PASSED

Created file exists; both commits are in `git log`; porcelain count 265 = N0.
