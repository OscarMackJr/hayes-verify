---
phase: 21-contracts-the-contracts-review-gate
plan: 08
subsystem: governance
tags: [contract-04, contract-05, blocking-checkpoint, review-packet, ruling-record, d21-09, d21-10, d21-11, d21-12]

# Dependency graph
requires:
  - phase: 21-contracts-the-contracts-review-gate
    plan: 07
    provides: "`21-DECISION-RECORD.md`'s seven unruled decision items, whose alternatives and
      measured facts the packet presents as items D1-D7"
  - phase: 21-contracts-the-contracts-review-gate
    plan: 06
    provides: "`demo1a_checkpoint_ancestry`, whose `RULING_RECORD_COMMIT` pin plan 21-09 binds to
      this plan's ruling-record commit"
  - phase: 20-read-only-reconciliation-of-origin-main
    plan: 05
    provides: "`docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json`, the 289 judgements the
      packet's J1-J4 tiers are generated from by `rows[].outcome.final_state`"
provides:
  - "21-REVIEW-PACKET.md: everything the developer reviews, item by item, with all 41 adapt and 12
    blocked-pending-authority judgements reproduced in full and the 225 reference-only and 11
    not-relevant rows listed one per line with an index"
  - "21-CHECKPOINT-CONTRACTS-REVIEW.md: the committed ruling record, written unruled by the
    executor and ruled only by the orchestrator from the developer's own answers"
  - "tests/test_demo1a_checkpoint_record.py: shape checks on the record that hold both before and
    after the ruling, and fidelity checks binding the packet's J tiers to the reconciliation record"
affects: [21-09, 22-*, 23-*, 24-*, 25-*, 26-*, 27-*]

# Actuals (#2632) -- pairs with the plan's `estimate` to calibrate future estimates.
actuals:
  tokens: 95000
  tasks: 3
  commits: 3
  plan_head_before: dec2279636

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "A two-document checkpoint: an unruled record skeleton whose every ruling field reads NOT YET
      RULED, committed before the question is ever asked, plus a separate packet carrying the
      material. The record is the only place a ruling may appear, and only the orchestrator writes
      one."
    - "Tier selection by `rows[].outcome.final_state` alone, verified by a tier-selection command
      that prints the per-tier (packet, record) pair counts -- so a packet built from
      `judgement.technical_state` (J1 of 53) or `outcome.authority_blocked` (J2 of 157) fails
      loudly rather than looking plausible."

key-files:
  created:
    - path: .planning/phases/21-contracts-the-contracts-review-gate/21-REVIEW-PACKET.md
      note: "The review packet; generated content for J1-J4, never retyped"
    - path: .planning/phases/21-contracts-the-contracts-review-gate/21-CHECKPOINT-CONTRACTS-REVIEW.md
      note: "The ruling record: skeleton by the executor, ruling fields by the orchestrator only"
    - path: tests/test_demo1a_checkpoint_record.py
      note: "State-independent record shape checks and packet fidelity checks"

status: complete
---

# Plan 21-08 Summary — the contracts review gate

**Who wrote this summary.** The orchestrator, not the plan's executor. The executor was dispatched
for Tasks 1 and 2 only and was instructed to halt at Task 3 without writing a summary, so that no
agent-authored document could describe a ruling. Plan 21-09's own output section does not assign
this file either, so it is written here, after the fact, from the committed artifacts.

## What was built

**Task 1 (`f67b5a170e`)** — the unruled twenty-item record skeleton
(`21-CHECKPOINT-CONTRACTS-REVIEW.md`) and `tests/test_demo1a_checkpoint_record.py`. Every item's
ruling field read `NOT YET RULED` at this commit. RED was observed first: the twenty-item pin
against a one-item record reported 4 failed, 3 passed; GREEN on the full skeleton reported 13
passed. The consumption gate read the committed skeleton as twenty `RULING_SECTION_NOT_YET_RULED`
problems, which is the honest state of a record whose checkpoint has not been performed.

**Task 2 (`97517e375a`)** — `21-REVIEW-PACKET.md` and the packet fidelity tests. The J tiers were
generated from `docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json` by a scratchpad script that
never wrote into the repository. The tier-selection verify printed exactly its pinned line,
`{'J1': (41, 41), 'J2': (12, 12), 'J3': (225, 225), 'J4': (11, 11)} 53`: each pair is (paths the
packet lists, paths whose `outcome.final_state` names that tier), equal path for path.

**Task 3** — the blocking human checkpoint. The executor halted and returned, as the plan requires.
It called no question tool, edited no record, and authored no ruling; a search of the record for
ruling text printed nothing at both of its commits.

## The checkpoint, as performed

The developer ruled on all twenty items on 2026-09-17, through the orchestrator's own
AskUserQuestion calls in the main session, asked in the pinned order in six rounds of at most four.
No question or answer passed through a subagent. The orchestrator wrote each item's selected option
and free-text notes verbatim, with a provenance line, and committed the record alone as
**`683372fbed4ded42150f82d294af25c9ad0c803a`**, touching that one file.

Dispositions, derived mechanically in the record against the approving options pinned in
`21-08-PLAN.md`: **twenty of twenty APPROVING**. C1-C3 and R1-R5 `Approve`; D1-D7 each the `A1`
option; J1 and J2 `Approve all as written`, covering all 41 adapt and all 12
blocked-pending-authority rows; J3 and J4 `Approve as summarized`, covering all 225 reference-only
and all 11 not-relevant rows; J5 `Leave it unchanged (Recommended)`, so
`judgement_review_state` stays `AGENT_AUTHORED_NOT_REVIEWED_BY_DEVELOPER`. No item routes to D21-11
gap closure.

Ruled in the same session but outside the twenty, and recorded as such in the record's disposition
section rather than as an item: the pre-existing line-length carve-out drift from Phase 20 commit
`a73344bc27`, on which the developer selected `Carry as disclosed debt`. It stays open in
`deferred-items.md` and `.planning/WINDOWS.md` entry 2.

## Orchestrator checks before the ruling commit

- The ancestry precondition printed `EXIT=0`: the last commit touching STATE.md, ROADMAP.md or
  REQUIREMENTS.md is an ancestor of the packet commit, so no tracking write preceded the ruling.
- `git diff --quiet` over STATE.md, ROADMAP.md, REQUIREMENTS.md and 20-UAT.md exited 0.
- `ruling_record_problems` over the ruled record returned `[]`, and its tests passed (38 passed).
- The record carries 0 CR bytes; the three remaining mentions of the unruled placeholders are
  explanatory prose, not item fields.
- The orchestrator re-derived the tier counts independently of the executor: 41 adapt, 12
  blocked-pending-authority, 225 reference-only, 11 not-relevant, 289 rows in total.

## Deviations

None in Tasks 1 and 2. One documented departure from the plan's `<output>` section: the executor
wrote no summary, by the orchestrator's dispatch instruction, and this file supplies it.

## Self-Check: PASSED
