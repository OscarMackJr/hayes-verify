---
phase: 32-demo-1-acceptance-certification
plan: 07
subsystem: acceptance-gate-record
tags: [accept-03, accept-01, accept-02, schema, structural-test, regression]
requires: [32-06, 32-10]
provides:
  - closed acceptance-record schema (docs/demo1b/DEMO_1_ACCEPTANCE_RECORD.schema.json)
  - acceptance_state_of, phase_may_close, ruled_provenance, build_acceptance_record in the gate test file
affects: [32-08, 32-09]
key-files:
  created:
    - docs/demo1b/DEMO_1_ACCEPTANCE_RECORD.schema.json
  modified:
    - tests/test_demo1b_acceptance_gate_record.py
    - .planning/phases/32-demo-1-acceptance-certification/32-RED-OBSERVATIONS.md
metrics:
  tasks: 3
  completed: 2026-10-03
---

# Phase 32 Plan 07: Acceptance record schema, derivation and phase-end regression Summary

A closed acceptance-record schema plus a one-argument acceptance derivation make an ACCEPTED record
without the developer's verbatim ruling unrecordable; no acceptance record exists and no ruling is
recorded here.

N0 = 265 at the start and after every commit.

## Commits

- `207448fc86` Task 1: schema and the four schema tests (gate file 26 tests).
- `ffd7a86aac` Task 2: derivation, builder, close predicate and four tests (gate file 30 tests).
- `58fcc9d5ec` Task 3: phase-end regression ledger section.

Schema sha256: `0f9534d3494ef8384de7f3aca6d304939498f3bc9995303b7989e975eb251ffe`.

## Results

P32-S1: Task 1 `68 passed in 30.68s`; Task 2 `72 passed in 26.52s`.

| Run | Final summary line | Pre-registered |
|-----|--------------------|----------------|
| 1 DEMO-0 | `1119 passed in 3459.73s (0:57:39)` | 0 failed |
| 2 DEMO-1A certification | `17 passed in 5.73s` | 0 failed |
| 3 DEMO-1A governance, manifest, boundaries | `66 passed in 52.90s` | 0 failed |
| 4 aa4 gates, sweep, sink | `92 passed in 3.72s` | 0 failed |
| 5 every demo1b file | `589 passed in 735.64s (0:12:15)` | `589 passed` |
| 6 three Phase 32 files | `94 passed in 85.61s (0:01:25)` | `94 passed` |
| 7 line-length gate | `8 passed in 2.38s` | 0 failed |

Step 8: N0 `265`, evidence `0`, `EXIT=0`, then `9`, `23`, `0`. `docs/demo1b/DEMO_1_ACCEPTANCE_RECORD.json`
does not exist (`EXIT=1`).

## Deviations from Plan

**1. [Permission denial, Task 2 REDs] Executor did not perform the Task 2 REDs.**
- The auto-mode classifier denied the executor's first Task 2 disarm edit with reason
  "Security Test Removal", and a command running the pytest for that RED was also denied. The
  executor stopped and reported, as instructed.
- The developer then ruled through the orchestrator's own AskUserQuestion; the selection, verbatim,
  was "I run them, you see each prompt".
- The orchestrator performed the four Task 2 REDs (i) to (iv) itself in the main session and wrote
  the ledger section `## 32-07 Task 2 -- derivation`. The executor did not re-run, re-mutate or
  edit them; it verified the test file's sha256 equalled
  `a6a02e654b04a25deae03648823572fcb86875f338188a6ab5af63c023510bdc`, linted, and committed the
  test file and that ledger together in `ffd7a86aac`. The executor makes no claim about those REDs
  beyond what the orchestrator's ledger section records.
- The executor appended only the Task 2 P32-S1 paragraph after that section, and the Task 3 section.

**2. [Rule 3] RED (ii) for Task 1** renamed the `oneOf` key rather than deleting the block; the
effect (keyword disarmed) is the same. Besides the named test, two tests that exercise the same
pairing also failed (3 failed in total), as recorded.

No forbidden git command was attempted. No git stash, clean, reset or checkout was used.

## Known Stubs

None.

## Threat Flags

None. The schema adds no network, auth or file-access surface; no file under `evidence/` or
`schemas/` was touched.

## Self-Check: PASSED

Schema, test file, ledger and this file exist; commits `207448fc86`, `ffd7a86aac`, `58fcc9d5ec` exist.

## Orchestrator steps remaining

(1) Code review scoped by explicit `--files` and fix rounds; (2) hand tracking for 32-01..32-07,
32-10 and 32-11; (3) the orchestrator's own run of `CERTIFYING_COMMAND` and of the acceptance-packet
test, the two review-packet sentinels filled, and the review packet committed alone as K.
