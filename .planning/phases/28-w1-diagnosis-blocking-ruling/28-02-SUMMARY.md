---
phase: 28-w1-diagnosis-blocking-ruling
plan: 02
subsystem: testing
tags: [pre-registration, canonical-json, demo1b, ems, prediction]

# Dependency graph
requires:
  - phase: 28-w1-diagnosis-blocking-ruling
    provides: "28-01: tests/test_demo1a_w1_diagnosis.py proving the 21-control reach and
      per-control refusal chain at the real EMS pin (measured_by target for this prediction)"
provides:
  - "docs/demo1b/DEMO_1B_W1_PREDICTION.json: the pre-registered, digest-pinned per-control and
    run-level prediction for the one DEMO-1B live run against RiskMVP@42aa362c, committed
    before any transport/live code exists"
  - "docs/demo1b/DEMO_1B_W1_PREDICTION.md: the dated prose record of the same prediction,
    naming the JSON path and its sha256"
affects: [29-live-read-only-transport, 31-go-no-go-checkpoint, 32-demo-1-acceptance-certification]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Pre-registration commit: content and digest fixed by the planner before dispatch (in
      the PLAN.md <pre_registered_prediction> block), the executor transcribes via a
      scratchpad builder script and halts on any digest mismatch rather than adjusting the pin
      or the document."
    - "docs/demo1b/ as a path outside both DEMO1A_ARTIFACT_PATH_PATTERNS and the
      TRANSPORT_LIVE_PATH_PATTERNS set, so the prediction commit is neither a DEMO-1A artifact
      nor a transport commit (28-03 pins the same pattern set as a constant)."

key-files:
  created:
    - docs/demo1b/DEMO_1B_W1_PREDICTION.json
    - docs/demo1b/DEMO_1B_W1_PREDICTION.md
  modified: []

key-decisions:
  - "No deviations from the plan's pre-registered content: the digest verify command printed
    the exact pinned value on the first build, so no transcription-difference search was
    needed."

patterns-established:
  - "Scratchpad builder script (never committed) constructs the prediction dict in Python and
    writes contracts.canonical_json_bytes(document) via Path.write_bytes; future
    pre-registration plans (if any) can reuse this shape."

requirements-completed: [DIAG-03]

# Metrics
duration: ~20min (approximate; PLAN_START_TIME not captured at session start)
completed: 2026-09-27
---

# Phase 28 Plan 02: DEMO-1B W1 Pre-Registered Prediction Summary

**Pre-registered, digest-pinned prediction (all 21 approved controls refuse
`EMS_NOT_APPLICABLE_RULE_ABSENT` at position 4, falling back to `UNSUPPORTED`, with `run_status
NO_CONTROL_RESOLVED` and `exit_code 0` together) committed alone before any transport/live code
exists.**

## Performance

- **Duration:** ~20 min (approximate)
- **Tasks:** 2 completed
- **Files modified:** 2 (both created)

## Accomplishments

- `docs/demo1b/DEMO_1B_W1_PREDICTION.json` — byte-identical to the plan's pre-registered document
  (sha256 `33228caa4162a74da05ef4d58274402c8af30963fcfbe0dad7cf771bfa293704`, 13199 bytes, 0 CR
  bytes), built via a scratchpad Python script calling
  `hayes_verify.demo1a_contracts.canonical_json_bytes`. Digest reproduced exactly on the first
  build; no transcription difference to resolve.
- `docs/demo1b/DEMO_1B_W1_PREDICTION.md` — dated prose record (Registered 2026-09-27, Measured
  2026-09-27) with the 21-row per-control table, the run-level prediction paragraph (stating
  `exit_code` and `NO_CONTROL_RESOLVED` together in every paragraph that mentions the exit code),
  the seven falsifiers verbatim, and the never-edited/D28-10 sentence.
- **Prediction commit `bb3c009e3a385d1e6a369ffb99964934f5a84704`** — `docs(28): pre-register the
  DEMO-1B W1 prediction (DIAG-03)` — adds exactly the two files above (`git show --name-status`:
  two `A` lines, nothing else). Verified before staging that no tracked path matches the
  transport/live pattern set beyond the two widenable schemas
  (`schemas/demo1a_assessment_package.schema.json`,
  `schemas/demo1a_target_contract.schema.json`).

## Task Commits

1. **Task 1: Write the prediction JSON exactly as pre-registered and prove its digest (no
   commit)** — no commit made in this task, per its own instruction (D28-09: JSON committed
   together with the prose in Task 2). Verified `git log -1 --format=%H` unchanged
   (`8a48bf5a6c726fc7664d21a32355b411c02f3c31`) after the task.
2. **Task 2: Write the dated prose record, check no transport path exists, and commit the
   prediction alone** — `bb3c009e3a385d1e6a369ffb99964934f5a84704` (docs) —
   `docs/demo1b/DEMO_1B_W1_PREDICTION.json`, `docs/demo1b/DEMO_1B_W1_PREDICTION.md` (both `A`).

**Plan metadata:** this SUMMARY's own commit (see Self-Check below).

## Verify Outputs (verbatim)

**Task 1 digest verify:**
```
33228caa4162a74da05ef4d58274402c8af30963fcfbe0dad7cf771bfa293704 13199 0
```
(exit 0 — matches the pre-registered pin exactly)

**Task 1 acceptance criterion (control count / codes / run block):**
```
21 ['EMS_NOT_APPLICABLE_RULE_ABSENT'] {'exit_code': 0, 'per_state_counts': {'AUTHORITY_GAP': 0, 'FAIL': 0, 'HUMAN_REVIEW_REQUIRED': 0, 'NOT_APPLICABLE': 0, 'PASS': 0, 'UNSUPPORTED': 21}, 'run_status': 'NO_CONTROL_RESOLVED'}
```

**Task 2 transport-path check (pre-staging):**
```
['schemas/demo1a_assessment_package.schema.json', 'schemas/demo1a_target_contract.schema.json']
```
(exit 0)

**Task 2 exit-code-paragraph rule (pre-staging):**
```
[]
```
(exit 0)

**Task 2 post-commit acceptance:**
- `git show --name-status --format= bb3c009e3a385d1e6a369ffb99964934f5a84704` prints exactly:
  ```
  A	docs/demo1b/DEMO_1B_W1_PREDICTION.json
  A	docs/demo1b/DEMO_1B_W1_PREDICTION.md
  ```
- `git show bb3c009e3a385d1e6a369ffb99964934f5a84704:docs/demo1b/DEMO_1B_W1_PREDICTION.json |
  sha256`: `33228caa4162a74da05ef4d58274402c8af30963fcfbe0dad7cf771bfa293704`
- `git status --porcelain | wc -l` before staging: 266 (baseline 265 plus the new `??
  docs/demo1b/` entry); after commit: 265 (baseline restored, the `?? docs/demo1b/` entry gone,
  no entry added).
- `grep -c NO_CONTROL_RESOLVED docs/demo1b/DEMO_1B_W1_PREDICTION.md`: 3. `grep -c
  33228caa... docs/demo1b/DEMO_1B_W1_PREDICTION.md`: 1.
- CR byte count in the prose file: 0.

## Files Created/Modified

- `docs/demo1b/DEMO_1B_W1_PREDICTION.json` — the machine-readable pre-registered prediction
  (`DEMO_1B_W1_PREREGISTERED_PREDICTION`), 13199 bytes, sha256
  `33228caa4162a74da05ef4d58274402c8af30963fcfbe0dad7cf771bfa293704`
- `docs/demo1b/DEMO_1B_W1_PREDICTION.md` — the dated prose record of the same prediction

## Decisions Made

- None beyond the plan's own content — the pre-registered document reproduced its pinned digest
  on the first build, so no transcription-difference correction was needed.

## Deviations from Plan

None — plan executed exactly as written. Task 1 made no commit (as its own instruction requires);
Task 2's commit contains exactly the two files the plan names, in the order and with the message
the plan specifies.

## Issues Encountered

None. The scratchpad builder script
(`build_demo1b_w1_prediction.py`, left in the session scratchpad, never the repository, per H8)
reproduced the pre-registered digest on its first run — no halt-and-report path was triggered.

## User Setup Required

None — no external service configuration required.

## Next Phase Readiness

- The prediction commit `bb3c009e3a385d1e6a369ffb99964934f5a84704` is available for 28-03 to pin
  as the durable digest reference, and for its committed-alone and commit-order tests to assert
  against.
- No transport/live path exists in the tree beyond the two widenable schemas, confirmed
  immediately before this commit.
- `docs/demo1b/DEMO_1B_W1_PREDICTION.md` and `.json` are both LF-only with 0 CR bytes, matching
  the plan's D28-10 never-edited constraint going forward.
- No blockers.

---
*Phase: 28-w1-diagnosis-blocking-ruling*
*Completed: 2026-09-27*

## Self-Check: PASSED

- FOUND: `docs/demo1b/DEMO_1B_W1_PREDICTION.json`
- FOUND: `docs/demo1b/DEMO_1B_W1_PREDICTION.md`
- FOUND: `.planning/phases/28-w1-diagnosis-blocking-ruling/28-02-SUMMARY.md`
- FOUND: commit `bb3c009e3a385d1e6a369ffb99964934f5a84704` (prediction commit, Task 2)
