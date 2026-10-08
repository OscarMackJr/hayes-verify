---
phase: 36-collectors-evaluators-21-controls
plan: 18
subsystem: collectors-evaluators
tags: [gap-closure, R36-E10, re-freeze, K3]
requires: [36-17]
provides: [K3 freeze commit, packet and unruled record rebuilt by code]
affects: [36-08, 36-09]
key-files:
  modified:
    - .planning/phases/36-collectors-evaluators-21-controls/36-RED-OBSERVATIONS.md
requirements-completed: [EVAL-01, EVAL-02, EVAL-03]
completed: 2026-10-08
---

# Phase 36 Plan 18: Re-freeze under R36-E10 Summary

The review packet and the unruled checkpoint record were rebuilt by the builder code and came out byte-identical to HEAD,
every pin held, the regression sample is green, and a ledger-only commit is K3.

## K3 and the reviewed pathspec

K3 = `1e27cfa3ee64f31d2134df396e3d5bd64db1ea63` (the last commit of this plan; nothing was committed after it. The
ledger cannot hold its own hash, so K3 is recorded here.)

PS = `src tests docs/demo3 .planning/phases/36-collectors-evaluators-21-controls/36-REVIEW-PACKET.md .planning/phases/36-collectors-evaluators-21-controls/36-CHECKPOINT-CRITERIA-GATE.md`

`git diff --quiet "$K3" HEAD -- $PS; echo EXIT=$?` prints `EXIT=0`. K2 (`470b60ad0bdbe79ea32f957066b3ea4436407db2`) is an
ancestor (`git rev-list HEAD | grep -cx` prints 1). `git diff --quiet e0ea67051a HEAD -- src tests docs/demo3` EXIT=0.

## Commits

N0 = 266; porcelain 266 after each commit (267 with this SUMMARY).

| Commit | Files |
|---|---|
| `f555a55d66d0294c7909cbc77b1ae32983b478be` Task 1 | `36-RED-OBSERVATIONS.md` (35 added, 0 removed) |
| `1e27cfa3ee64f31d2134df396e3d5bd64db1ea63` Task 2 = K3 | `36-RED-OBSERVATIONS.md` (32 added, 0 removed) |

The packet and the record did not change, so neither joined a commit.

## Rebuild and pins (observed by the executor)

- Guard before any write: `NOT_PERFORMED 25 25 []`.
- `packet_sync.py --write`: `[]`, then `written 67114 7e525da83542a01cc5bcd10280b22eacfb6a49003c7cebe61c01344488f69020 False`
  (byte-identical to HEAD; packet equals renderer).
- `record_rebuild.py`: `written 9754 348d77cf3de4a772dfe71c51e3ff7950ffbf4c93680ca01f2fad4697e9e47fe3`.
- Packet 67114 bytes sha256 `7e525da83542a01cc5bcd10280b22eacfb6a49003c7cebe61c01344488f69020`; record 9754 bytes sha256
  `348d77cf3de4a772dfe71c51e3ff7950ffbf4c93680ca01f2fad4697e9e47fe3`; schema 17976 bytes sha256
  `5320c2d82f2c2a431499d6b7a58a43e390435ad3a4ea5d4b417b5605e8f72776`.
- Questions digest `2c948647815a6758ba49a54e8f0f3360d70155ef041c2250d94978f6190edf5a`; design-record sha256 equality `True`.
- Verify tuple printed `(25, 'NOT_PERFORMED', True, True, [], True, '348d77cf3de4a772', 0, 0, '2c948647815a6758', True, True,
  '5320c2d82f2c2a43', 1, 0, True, 23)`, equal to the pre-registered one, exit 0. At K3 an abbreviated re-check (state,
  problems, skeleton equality, record prefix, `(Recommended)` count, digest, design record, schema equality, K-line count,
  test-function count) printed `(25, 'NOT_PERFORMED', [], True, '348d77cf3de4a772', 0, '2c948647815a6758', True, True, 1, 23)`.
- `git diff --stat K2 HEAD -- src`: exactly `demo3_control_collectors.py` and `demo3_control_evaluators.py` (106 insertions,
  20 deletions). The K2 pin diff over the other listed files EXIT=0. S5 EXIT=0; conftest check 0.

## Regression sample

Known-failure check negative controls (executor, and re-run by the orchestrator): planted-unknown
`failed=1 parsed=1 unknown=['tests/test_planted.py::test_not_known'] errors=0` EXIT=1; planted-known
`failed=2 parsed=2 unknown=[] errors=0` EXIT=0.

- Run 1 (13 Phase 36 files), executor: `664 passed in 498.61s (0:08:18)`.
- Run 2 (pin and src-walking sample), executor: `234 passed, 1 skipped in 959.11s (0:15:59)`; check
  `failed=0 parsed=0 unknown=[] errors=0` EXIT=0.
- Run 3 (31 `tests/test_demo0_*.py`), first attempt by the executor: CUT OFF at 77 percent, no final summary line. Not a
  result. Cause: the harness 600-second stall watchdog stopped the executor while it polled, and the process died with it.
- Run 3b, ORCHESTRATOR DEVIATION: the orchestrator launched the same command once as a harness background run, no other
  test process alive (precedent: Phase 27 plan 27-06). Final line, read by the executor from the file:
  `1119 passed in 3247.43s (0:54:07)`; check (also run by the executor) `failed=0 parsed=0 unknown=[] errors=0` EXIT=0. The two
  known `tests/test_demo0_terminal_determinism.py` timeout ids passed in this run; 1119 = 1117 + 2.

## Deviations from Plan

1. Run 3 was cut off by the watchdog and replaced by the orchestrator-launched run 3b (above).
2. Process notes: the guard in Task 1 step 1 and the 23-name set equality were run through a scratch script and the verify
   command; two independent non-test commands shared one tool block once. No finding, no stop, no pin differed.

The checkpoint stays NOT_PERFORMED, nothing asked or ruled, `(Recommended)` 0 times in the packet and the record.

## To tell the developer before the gate

- PG2-IN-07: the packet's S013 sentence "With no tag-target ruleset the member list is empty..." is inexact for a ruleset
  whose `target` is absent or not a string; that case is refused (READ_PATH_ABSENT), not empty. No shape row shows this case.
  (Fact from 36-REVIEW-PREGATE-2.md; the plan lists this item alone; no recommendation attached.)

## Reminders for the orchestrator

The short confirmation pass runs before 36-08. Nothing is written inside PS or to the three tracking files between K3 and R.
36-08 is a blocking human checkpoint that only the orchestrator's own AskUserQuestion may fill. This SUMMARY describes no ruling.

## Threat Flags

None. No new network, auth, file-access or schema surface.

## Known Stubs

None.

## Self-Check

Both commits present in `git log`; K3 is HEAD at the time of writing; freeze check EXIT=0; no test process alive; porcelain 267
with this untracked SUMMARY. PASSED.
