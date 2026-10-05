---
phase: 34-per-control-evidence-design-w1-request-blocking-design-rulin
plan: 04
subsystem: demo3 W1 request and reach proof
tags: [W1-01, W1-02, not_applicable_rule, fixture-only]
requires: [34-03]
provides:
  - docs/demo3/W1_NOT_APPLICABLE_RULE_REQUEST.json (filed, NOT_TRANSMITTED), schema and view
  - tests/demo3_w1_builder.py, tests/test_demo3_w1_request.py (13 tests), tests/test_demo3_w1_reach.py (5 tests)
key-files:
  created:
    - tests/demo3_w1_builder.py
    - docs/demo3/W1_NOT_APPLICABLE_RULE_REQUEST.json
    - docs/demo3/W1_NOT_APPLICABLE_RULE_REQUEST.schema.json
    - docs/demo3/W1_NOT_APPLICABLE_RULE_REQUEST.md
    - tests/test_demo3_w1_request.py
    - tests/test_demo3_w1_reach.py
  modified:
    - tests/suite_shards.json (two shard-2 rows, appended sorted)
    - 34-RED-OBSERVATIONS.md (append-only)
requirements: [W1-01, W1-02]
---

# Phase 34 Plan 04: W1 request and live-reach proof Summary

The W1 request to EMS governance for `not_applicable_rule` is filed for the 21 profile controls
and bound to the v4.1 measurement by recomputed digests. It is not transmitted, and transmitting
it is the developer's act. A named test proves all 21 controls still refuse with
`EMS_NOT_APPLICABLE_RULE_ABSENT` through the real resolver at the confirmed pin.

## Commits

- e4f9c323722a661d556ba18f165adaac102214fc  feat(34-04): file the untransmitted W1 request (Task 1, 7 files)
- d687974ca24e4b0c132b6e1bcc0b6c1c5a3c9b78  test(34-04): prove 21 of 21 refuse under real authority (Task 2, 4 files)

## Results

- `tests/test_demo3_w1_request.py`: 13 passed (Task 1 run: `13 passed in 2.47s`).
- `tests/test_demo3_w1_reach.py`: 5 passed. Combined with the shard-partition, credential-sweep and
  unchanged `tests/test_demo1a_w1_diagnosis.py`: `71 passed in 224.53s (0:03:44)`.
- `tests/test_lint_line_length_regression.py`: `8 passed in 3.35s` after Task 1 and
  `8 passed in 2.23s` after Task 2.
- W1-02 measured figure: 21 of 21 controls refuse with `EMS_NOT_APPLICABLE_RULE_ABSENT` and
  `APPLICABILITY_UNRESOLVED`, fallback `UNSUPPORTED`; `live_reachable_count` 0 under both the
  all-NOT_RULED and the permissive ruling. It matches the pre-registered figure. A copy of the real
  records with one control set `APPLICABLE` moves that control live (count 1), so 0 is a measurement.
- Cited digests: prediction 33228caa4162a74da05ef4d58274402c8af30963fcfbe0dad7cf771bfa293704
  (matches the plan), register 8a04b1fa..., EMS pin 62a8955dc28d9458cd1167fad314926e057c31fc.

## RED / GREEN

All recorded verbatim in 34-RED-OBSERVATIONS.md (sections 34-04 Task 1 and Task 2): status disarm
to TRANSMITTED, cited-digest disarm, 13 planted answer terms, `hayes_ems_value_problems` disarm,
`LIVE_PATH_GLOBS` disarm. Every disarm was restored and compared byte-equal (sha256 / cmp).

## Deviations from Plan

**1. [Rule 1 - Bug] Null-rule false positive in the live-path sweep patterns**
- Found during: Task 2, first run of `test_the_live_path_sweep_fires_on_planted_files`.
- Issue: `"not_applicable_rule"\s*:\s*(?!null)` flags `: null`, because `\s*` backtracks.
- Fix: possessive `\s*+` for both rule and authority patterns in `tests/demo3_w1_builder.py`,
  a Task 1 file of this same plan (S4 permits it; it is in the plan's files_modified).
- Consequence: the Task 2 commit lists four files (builder, reach test, shards, ledger) rather than
  three, and `git diff --quiet HEAD -- tests/demo3_w1_builder.py` is 0 only after that commit.
- Commit: d687974ca2.

**2. Foreground run over 60 s.** The first full run of the reach test file took 69.50 s in the
foreground (timeout 110); no cut-off. All later runs of that file were in the background.

## Disclosures

- No test file names a sweep-hook token; no split literal was needed in this plan.
- `.pytest-temp` (gitignored) holds leftover tmp dirs from the repo's configured basetemp.
- The request is a committed file only. `tests/demo3_w1_builder.py` imports no network-capable
  module (`test_the_request_builder_imports_no_network_capable_module`). No network, credential,
  email, GitHub or EMS write; `demo1b_run` never invoked; no DESIGN-03 fork answered.

## Threat Flags

None. The request names no answer and no EMS value; the register `DEMO_1A_EMS_AUTHORITY_REQUESTS.md`
is byte-stable (`git diff --quiet` EXIT=0, test_the_authority_register_is_byte_stable).

## Self-Check

Both commits exist; porcelain count 265 = N0 after each; S5 pinned-file diff EXIT=0; no
conftest/`tests/__init__.py`; no background python alive.
