---
phase: 36-collectors-evaluators-21-controls
plan: 16
subsystem: collectors-evaluators
tags: [gap-closure, R36-E8, re-freeze, K2]
requires: [36-15]
provides: [K2 freeze commit, packet and unruled record rebuilt by code]
affects: [36-08, 36-09]
key-files:
  modified:
    - .planning/phases/36-collectors-evaluators-21-controls/36-RED-OBSERVATIONS.md
requirements-completed: [EVAL-01, EVAL-02, EVAL-03]
completed: 2026-10-08
---

# Phase 36 Plan 16: Re-freeze under R36-E8 Summary

The review packet and the unruled checkpoint record were rebuilt by the builder code, came out byte-identical to HEAD,
every pin held, the pre-gate regression sample is green or within the known-failure set, and a ledger-only commit is K2.

## K2 and the reviewed pathspec

K2 = `470b60ad0bdbe79ea32f957066b3ea4436407db2` (the last commit of this plan; nothing was committed after it).

PS = `src tests docs/demo3 .planning/phases/36-collectors-evaluators-21-controls/36-REVIEW-PACKET.md .planning/phases/36-collectors-evaluators-21-controls/36-CHECKPOINT-CRITERIA-GATE.md`

`git diff --quiet "$K2" HEAD -- $PS; echo EXIT=$?` prints `EXIT=0`. K (`b75c7036e8bd8bd96aedc9259a4b30613b75fca9`) is an
ancestor (`git rev-list HEAD | grep -cx` prints 1). The ledger cannot hold its own commit hash, so K2 is recorded here.
The orchestrator's confirmation review runs after K2 and before 36-08; nothing is written inside PS or to the three
tracking files between K2 and R; 36-08 is a blocking human checkpoint that only the orchestrator's own AskUserQuestion
may fill.

## Commits

N0 = 266; porcelain 266 after each commit (267 with this SUMMARY).

| Commit | Files |
|---|---|
| `450603edfc0a69e700f5725dcce9c7de0b7fa7ab` Task 1 | `36-RED-OBSERVATIONS.md` (49 added, 0 removed) |
| `470b60ad0bdbe79ea32f957066b3ea4436407db2` Task 2 = K2 | `36-RED-OBSERVATIONS.md` (31 added, 0 removed) |

The packet and the record did not change, so neither joined a commit.

## Rebuild and pins

- Guard before any write: `NOT_PERFORMED 25 25`.
- `packet_sync.py --write`: `[]`, then `written 66609 812707a076474c5ccc0b5323f3a1e1446b0d7960248a3cd21f4b78a230c6ec40 False`.
- `record_rebuild.py`: `written 9754 348d77cf3de4a772dfe71c51e3ff7950ffbf4c93680ca01f2fad4697e9e47fe3`.
- Packet 66609 bytes sha256 `812707a076474c5ccc0b5323f3a1e1446b0d7960248a3cd21f4b78a230c6ec40`; record 9754 bytes sha256
  `348d77cf3de4a772dfe71c51e3ff7950ffbf4c93680ca01f2fad4697e9e47fe3`; schema 17976 bytes sha256
  `5320c2d82f2c2a431499d6b7a58a43e390435ad3a4ea5d4b417b5605e8f72776`.
- Questions digest `2c948647815a6758ba49a54e8f0f3360d70155ef041c2250d94978f6190edf5a`; design-record sha256
  `275c8f5c6bc46accb520a036e7145a3381853841756a79343dcf76928d8d8d60`.
- Verify tuple printed `(25, 'NOT_PERFORMED', True, True, [], True, 0, 0, '2c948647815a6758', True, True, 1, 0, True)`,
  equal to the pre-registered one; re-run at K2, the same.
- The 18 test names of `tests/test_demo3_pregate_refusals.py` equal the pre-registered set. `git diff --stat K HEAD -- src`:
  exactly `demo3_control_collectors.py` and `demo3_control_evaluators.py` (303 insertions, 55 deletions).
- Finding to test: PG-CR-01 (3 tests), PG-WR-10, PG-CR-02, PG-WR-01, PG-WR-02, PG-WR-03, PG-WR-07, PG-WR-06 (3 tests),
  PG-WR-04, PG-WR-05, PG-WR-08 (2 tests), PG-WR-09 (2 tests): all eighteen names on disk.

## Regression sample

Known-failure check negative controls: planted-unknown `failed=1 parsed=1 unknown=['tests/test_planted.py::test_not_known'] errors=0` EXIT=1; planted-known `failed=2 parsed=2 unknown=[] errors=0` EXIT=0.

- Run 1 (13 Phase 36 files): `659 passed in 470.77s (0:07:50)`.
- Run 2 (boundaries, shard partition, line length, confinement, W1 reach, credential sweep, phase 30 governance, run-record sink, run entrypoint, four demo3 design files): `234 passed, 1 skipped in 943.16s (0:15:43)`; check `failed=0 parsed=0 unknown=[] errors=0` EXIT=0. The skip is the one already in the ledger for `tests/test_demo1a_run_entrypoint.py`.
- Run 3 (31 `tests/test_demo0_*.py`): `2 failed, 1117 passed in 5220.40s (1:27:00)`; check `failed=2 parsed=2 unknown=[] errors=0` EXIT=0. The failures are `tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist` and `tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected` (known, Phase 34 debt).

## Deviations from Plan

None. No stop; every pre-registered value reproduced. The checkpoint stays NOT_PERFORMED, nothing asked or ruled, `(Recommended)` 0 times in the packet and the record. `git diff --quiet d6b91ec4b5 HEAD -- src tests docs/demo3` EXIT=0; S5 EXIT=0; conftest check 0.

## Threat Flags

None. No new network, auth, file-access or schema surface.

## Known Stubs

None.

## Self-Check

Commit hashes present in `git log`; K2 is HEAD at the time of writing; freeze check EXIT=0; no test process alive; porcelain
267 with this untracked SUMMARY. PASSED.
