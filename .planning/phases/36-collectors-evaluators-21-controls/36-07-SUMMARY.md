---
phase: 36-collectors-evaluators-21-controls
plan: 07
subsystem: evaluators
tags: [d36-01, d36-05, review-packet, checkpoint-skeleton, pinned-questions]
requires:
  - phase: 36-06
    provides: the evaluator output contract and the seam isolation proof
provides:
  - tests/demo3_criteria_gate.py (25 pinned questions, row transform, packet renderer, skeleton, parser)
  - 36-REVIEW-PACKET.md (code-built) and 36-CHECKPOINT-CRITERIA-GATE.md (unruled)
  - the freeze commit K
affects: [36-08, 36-09, 36-10, 36-11]
key-files:
  created:
    - tests/demo3_criteria_gate.py
    - tests/test_demo3_criteria_gate.py
    - .planning/phases/36-collectors-evaluators-21-controls/36-REVIEW-PACKET.md
    - .planning/phases/36-collectors-evaluators-21-controls/36-CHECKPOINT-CRITERIA-GATE.md
  modified:
    - tests/suite_shards.json
    - .planning/phases/36-collectors-evaluators-21-controls/36-RED-OBSERVATIONS.md
completed: 2026-10-07
---

# Phase 36 Plan 07: Freeze, code-built review packet and unruled checkpoint record Summary

The gate helper pins the 25 D36-01 questions in code, the review packet is rendered from the evaluators'
own constants, `criterion_availability_code`, `post_criteria_rows` and `derive` over the frozen design
record, the DESIGN-03 ruling and the 21 real applicability records, and the checkpoint record is committed
with all 25 items NOT YET ASKED and NOT YET RULED (gate status `NOT_PERFORMED`). Nothing was asked and no
ruling was recorded.

## K and the reviewed pathspec

- **K** (this plan's last commit, the Task 2 ledger commit): `b75c7036e8bd8bd96aedc9259a4b30613b75fca9`
- **PS** (exactly as the plan defines it): `src tests docs/demo3 .planning/phases/36-collectors-evaluators-21-controls/36-REVIEW-PACKET.md .planning/phases/36-collectors-evaluators-21-controls/36-CHECKPOINT-CRITERIA-GATE.md`
- `git diff --quiet "$K" HEAD -- $PS; echo EXIT=$?` printed `EXIT=0` with K equal to HEAD; no commit was made
  after K.
- `git diff --quiet c8f82276c4 HEAD -- src docs/demo3` printed `EXIT=0`.

## Commits

- `98f8539780` feat(36-07): `A` tests/demo3_criteria_gate.py, `A` 36-REVIEW-PACKET.md, `A`
  36-CHECKPOINT-CRITERIA-GATE.md
- `6f75f6adf3` test(36-07): `A` tests/test_demo3_criteria_gate.py, `M` tests/suite_shards.json, `M`
  36-RED-OBSERVATIONS.md
- `b75c7036e8` docs(36-07) = K: `M` 36-RED-OBSERVATIONS.md only (19 added lines, 0 removed)

## Artifacts

- Task 1 verify tuple, as printed: `(25, 'NOT_PERFORMED', 25, 25, [4, 4, 4, 4, 4, 4, 1], 11)`, exit 0.
- Packet: 58236 bytes, sha256 `b401252200fda7a64861523aa5c88a9ca193dc1fd97637c4268778299b8dcbd8`.
- Record: 9754 bytes, sha256 `348d77cf3de4a772dfe71c51e3ff7950ffbf4c93680ca01f2fad4697e9e47fe3`.
- `(Recommended)` occurs 0 times in each; neither file carries a carriage return; the design record's sha256
  `275c8f5c6bc46accb520a036e7145a3381853841756a79343dcf76928d8d8d60` occurs in both.
- Questions digest (pinned in `test_questions_are_pinned_neutral_and_within_tool_limits`):
  `2c948647815a6758ba49a54e8f0f3360d70155ef041c2250d94978f6190edf5a`.
- Computed in the packet, not pre-registered by the plan: every criterion item admitted gives fixture-evaluable
  16 of 21 and live-reachable 0 of 21; no criterion item admitted gives 0 and 0; the counts are identical for
  every offered value (tested). These agree with CONTEXT.md's statement that fixture-evaluable can move from 0
  up to 16 and live-reachable stays 0/21.
- `tests/test_demo3_criteria_gate.py`: 16 test functions by AST, the 16 the plan lists.

## Test results (verbatim final summary lines)

- Gate file alone: `16 passed in 85.76s (0:01:25)`; with the shard partition `27 passed in 84.91s`.
- Pre-gate sample (1), the twelve Phase 36 test files together: `474 passed in 358.60s (0:05:58)`; known-failure
  check `failed=0 parsed=0 unknown=[] errors=0`.
- Pre-gate sample (2), design gate, design ruling record, expected counts, support derivation, profile
  boundaries, shard partition, line-length gate: `95 passed in 451.03s (0:07:31)`; known-failure check
  `failed=0 parsed=0 unknown=[] errors=0`, so the failed ids (none) are a subset of the known set.

## REDs

Seventeen REDs, all in-memory through a scratchpad plugin (`-p red_plugin`, `RED_CASE`), each one node id and
`1 failed` for its own reason; all are in the ledger section `## 36-07 Task 2` with the GREEN. They cover the
plan's list (packet planted figure, planted conclusion sentence and its excluded twin, the digest, one changed
character in a value question, the two asked-item variants) and one more for each remaining check (views,
readings from constants, row transform, neutral and pinned questions, label mapping, targets, questions shown
as asked, record shape, never auto-approvable, not performed). No tracked file was weakened.

## Deviations from Plan

- The plan words the digest RED and the changed-character RED as disarm-and-restore of tracked content. Both
  were done in memory (plugin rebind), per the dispatch's ban on an on-disk disarm; recorded in the ledger. No
  existing file was edited beyond the allowed additive manifest row and the append-only ledger. No src edit, no
  S4 repair, no stop.
- Two RED processes (`conclusion_sentence`/`twin_excluded` and `digest`) were started in one tool block rather
  than strictly one after the other; each wrote its own output file with its own `1 failed`, and every later
  test process was launched alone. Disclosed in the ledger.
- `tests/suite_shards.json` at HEAD is not byte-equal to `json.dumps(indent=2, sort_keys=True) + "\n"` before
  or after this plan (pre-existing); the edit adds exactly one line.

## Known Stubs

None.

## Threat Flags

None. The helper reads `../ems` only through `demo1a_applicability_resolution` from Python, as the Phase 34
gate helper does, and adds no network surface, endpoint, auth path or schema.

## For the orchestrator

- Make no write to `.planning/STATE.md`, `.planning/ROADMAP.md` or `.planning/REQUIREMENTS.md` between K and
  the ruling-record commit R; the only commits allowed between K and R are 36-08 Task 1's ledger commit and
  SUMMARY commits, all outside PS.
- 36-08 is a blocking human checkpoint. The record is unruled and says it has not been performed; only the
  orchestrator's own AskUserQuestion may fill it, and it is never auto-approvable.
- 36-07-SUMMARY.md is untracked and uncommitted by design.

## Self-Check: PASSED

Created files exist (helper, test file, packet, record, this summary); commits `98f8539780`, `6f75f6adf3` and
`b75c7036e8` are in `git log`.
