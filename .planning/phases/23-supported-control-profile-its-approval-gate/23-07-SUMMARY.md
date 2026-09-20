---
phase: 23-supported-control-profile-its-approval-gate
plan: 07
status: complete
subsystem: demo1a-profile
tags: [profile, checkpoint, human-gate, review-packet, PROFILE-02, PROFILE-03, D23-15, T-23-60]
requires:
  - src/hayes_verify/demo1a_profile_approval_gate.py (23-04/23-05: RULING_ITEM_IDS, RULING_ITEM_TITLES, OFFERED_OPTIONS, APPROVING_OPTIONS, ruled_options, question_as_asked, profile_branch)
  - src/hayes_verify/demo1a_profile_consumption_gate.py (Phase 21: ruling_record_problems, RULING_SECTION_HEADING_PATTERN; byte-unchanged)
  - docs/demo1a/DEMO_1A_PROFILE_CANDIDATE.json, DEMO_1A_PROFILE_CONDITION_MAP.json, DEMO_1A_PROFILE_DEMO0_CROSSCHECK.md, DEMO_1A_EMS_AUTHORITY_REQUESTS.md (23-03)
provides:
  - .planning/phases/23-supported-control-profile-its-approval-gate/23-CHECKPOINT-PROFILE-REVIEW.md - the committed ruling record, skeleton by the executor and ruling fields by the orchestrator alone
  - .planning/phases/23-supported-control-profile-its-approval-gate/23-REVIEW-PACKET.md - everything the developer reviewed
  - tests/test_demo1a_profile_checkpoint_record.py items 1-13 (13 collected at this plan's end)
affects: [23-08, 24, 25, 26, 27]
tech-stack:
  added: []
  patterns:
    - "a ruling record ships as a skeleton whose every field reads NOT YET RULED, and only the orchestrator's own AskUserQuestion may replace one"
    - "the packet's data sections are generated from the committed records by a scratch script and checked verbatim by test, so the developer rules on the records and not on an agent's retelling of them"
key-files:
  created:
    - .planning/phases/23-supported-control-profile-its-approval-gate/23-CHECKPOINT-PROFILE-REVIEW.md
    - .planning/phases/23-supported-control-profile-its-approval-gate/23-REVIEW-PACKET.md
    - tests/test_demo1a_profile_checkpoint_record.py
  modified:
    - .planning/phases/23-supported-control-profile-its-approval-gate/23-RED-OBSERVATIONS.md
decisions:
  - "Orchestrator decision 1 (an agent decision, not a developer ruling): the six measured membership rules are split across two questions, M1 offering the two empty rules and 'a non-empty rule', M2 the four non-empty ones, because AskUserQuestion offers at most four options."
  - "The one agent recommendation lives on M2, in the packet and in the option's description, labelled as the agent's. No option label carries a recommendation."
  - "This SUMMARY was deliberately deferred past the checkpoint and written by plan 23-08's dispatch, so that Task 3's outcome could be recorded as it stands rather than left open."
metrics:
  started: 2026-09-19
  completed: 2026-09-19
  tasks: 3
  files: 4
plan_head_before: 77e862b498
commits: 3
---

# Phase 23 Plan 07: The profile review packet, the ruling record and the blocking checkpoint Summary

The phase's only human checkpoint. Tasks 1 and 2 prepared a ruling record whose every field read
`NOT YET RULED` and a review packet whose every figure is generated from the committed records;
Task 3 was the blocking gate itself, and **it has been performed**. The developer's seven verbatim
selections are recorded in `23-CHECKPOINT-PROFILE-REVIEW.md` and committed alone at
`3c8e899f0cc489028e50396e6c0dd38f7355289a`.

**When this SUMMARY was written, and why that matters.** It is written by plan 23-08's dispatch,
after the ruling commit, not by 23-07's own executor. `23-07-PLAN.md`'s output section asks its
executor for a SUMMARY covering Tasks 1 and 2 only, with the orchestrator appending the checkpoint
status afterwards. The checkpoint executor correctly halted at Task 3 and wrote nothing, and the
orchestrator held the SUMMARY back rather than publish one that would have had to describe Task 3
as open. § Task 3 below therefore records the outcome as it stands.

## Commits

| # | Commit | Files (`git show --name-status --format=`) |
|---|--------|--------------------------------------------|
| Task 1 | `2e3b25972e` feat(23-07): the unruled ruling-record skeleton and its shape checks | A `23-CHECKPOINT-PROFILE-REVIEW.md`, M `23-RED-OBSERVATIONS.md`, A `tests/test_demo1a_profile_checkpoint_record.py` |
| Task 2 | `cac9dfe77f` test(23-07): the review packet and its fidelity checks | M `23-RED-OBSERVATIONS.md`, A `23-REVIEW-PACKET.md`, M `tests/test_demo1a_profile_checkpoint_record.py` |
| Task 3 | `3c8e899f0c` docs(23-07): record the developer's verbatim ruling on the supported-control profile | M `23-CHECKPOINT-PROFILE-REVIEW.md` |

- **Numstat.** Task 1: record `156 0`, RED record `36 0`, test file `351 0`. Task 2: RED record
  `63 0`, packet `835 0`, test file `292 0`. The RED record's removed-lines column reads `0` both
  times. The ruling commit reads `70 22` on the record alone: the orchestrator replaced the
  `NOT YET ASKED` and `NOT YET RULED` placeholder lines with the questions as asked, the options
  offered and the verbatim rulings, and filled the disposition-derivation section.
- **The ruling commit touches exactly one file**, as D23-15 and T-23-65 require.

## Verification, verbatim (runner's own summary lines)

| Run | Pre-registered | Measured |
|-----|----------------|----------|
| Task 1 RED (test file only, no record) | `7 failed` | `7 failed in 0.43s` |
| Task 1 green (checkpoint + governance) | `17 passed` (7 + 10) | `17 passed in 0.26s` |
| Task 1 second verify, over the committed skeleton | `(7, ['RULING_SECTION_NOT_YET_RULED'], [], 'PROFILE_NOT_APPROVED')` | the same tuple, `EXIT=0` |
| Task 2 RED (six packet items, no packet) | `6 failed, 7 passed` | `6 failed, 7 passed in 0.36s` |
| `p2307_packet_neutral.py`, `-k test_the_packet_fidelity_check_fires_on_a_dropped_or_altered_row` | `1 failed, 12 deselected` | `1 failed, 12 deselected in 0.21s` |
| Task 2 green (checkpoint + governance) | `23 passed` (13 + 10) | `23 passed in 0.39s` |

Every line above is quoted from `23-RED-OBSERVATIONS.md` § 23-07 Task 1 and § 23-07 Task 2, which
the 23-07 executor wrote from the runner's own output. The install line
`[p23-07] installed neutral _packet_fidelity_problems in test_demo1a_profile_checkpoint_record` is
recorded there with its run.

**Not recorded, and not asserted here (agent statement).** `23-07-PLAN.md`'s second Task 2 verify
is the plan-end `tests/test_demo1a_*.py` glob at `1107 passed` across 30 files. No such measured
line appears in `23-RED-OBSERVATIONS.md`, in the 23-07 commit messages or in `.planning/STATE.md`.
What `STATE.md`'s pause record does carry is a **collect-only** figure of `1109` across 30 files at
23-07, explicitly labelled there as a baseline "to measure, not assume". This SUMMARY records the
gap rather than filling it: whether the glob was run to completion during plan 23-07 is not
evidenced in this repository, and no figure for it is claimed.

## Task 3 -- Checkpoint Status

**PERFORMED.** This section records what the committed record says. It does not re-ask, re-rule,
re-interpret, soften or extend anything, and the record itself is byte-unchanged by this plan's
successor (`git diff --quiet` over it printed `EXIT=0` at every task boundary of plan 23-08).
Under CLAUDE.md § Never re-open a genuinely-performed checkpoint, a resuming agent that re-rules a
performed checkpoint, or discards its record as suspect, corrupts a genuine governance record.

**The seven selections, verbatim from `23-CHECKPOINT-PROFILE-REVIEW.md`:**

| Item | `**Option selected (verbatim):**` | `**Free-text notes (verbatim):**` |
|------|-----------------------------------|-----------------------------------|
| O6 | `"Accept: Phase 27 owns it"` | `none` |
| M1 | `"A non-empty rule"` | `none` |
| M2 | `"R1: 21 controls"` | `none` |
| V1 | `"Hayes-local 1.0.0"` | `none` |
| E1 | `"Approve"` | `none` |
| F1 | `"Approve"` | `none` |
| B1 | `"Approve"` | `none` |

Each of the seven sections carries the same provenance line, verbatim:

> **Provenance:** asked and answered on 2026-09-19 through the orchestrator's own AskUserQuestion
> call in the main session; not relayed through any subagent; recorded verbatim, with no
> paraphrase, normalisation or translation.

The record's own `## Disposition derivation (orchestrator, mechanical)` section states that all
seven items were asked, that none was left unasked, and that no stop rule fired.

**The commit.** The ruling landed in `3c8e899f0cc489028e50396e6c0dd38f7355289a`,
`docs(23-07): record the developer's verbatim ruling on the supported-control profile`, which
touches only the record. Plan 23-08 Task 1 pins that commit as `PROFILE_RULING_RECORD_COMMIT` and
proves it the first ruled version of the record: at its first parent `cac9dfe77f` every item reads
unruled and the Phase 21 parser reports seven `RULING_SECTION_NOT_YET_RULED` sections.

**What is an agent statement here, and what is not.** The seven labels, the notes, the provenance
wording and the commit id above are quoted or measured. The following are **agent inferences**,
marked as such:

- *(agent inference)* Every selection equals its item's pinned approving option, so the mechanical
  branch is `PROFILE_APPROVED`. This is a derivation, computed by
  `demo1a_profile_approval_gate.profile_branch` over the committed record and recorded in
  `23-RULING-OUTCOME.md`; it is not a ruling and adds nothing to what was selected.
- *(agent inference)* Because M2 selected `"R1: 21 controls"`, the membership rule is `R1`, whose
  candidate carries 21 controls and the digest
  `sha256:fc4ba0cc30bd509127f917e77bc855f39874b0a4ab529d2ac8ed8a83aa6f51ff`. That mapping is
  `RULE_BY_M2_OPTION`, a pinned constant, applied to the verbatim label.
- *(agent inference)* No agent witnessed the AskUserQuestion exchange itself. What is evidenced in
  this repository is the record, its provenance lines, its commit, and `.planning/STATE.md`'s
  position record, which names the same seven selections and the same commit. That the exchange
  occurred as the provenance lines state is the human checkpoint's own warrant, not a test's --
  no test can prove a ruling authentic, and `tests/test_demo1a_profile_checkpoint_record.py`'s own
  module docstring says so.

**Nothing was auto-approved.** The checkpoint carried `gate="blocking"`. The 23-07 executor halted
at Task 3 and wrote no ruling field; the skeleton it committed was proven unruled by Task 1's
second verify, which printed `'PROFILE_NOT_APPROVED'` and an empty list of ruled items.

## The known red at the ruling commit, and its repair

Disclosed in the ruling commit message and in `.planning/STATE.md`, and repaired by plan 23-08
before its Task 1: `23-07-PLAN.md` line 27 claims every check in
`tests/test_demo1a_profile_checkpoint_record.py` holds before and after the ruling. **Two did
not.** Measured per file at HEAD `d92fe0d41f`:

    2 failed, 11 passed in 0.25s

failing exactly `::test_the_consumption_gate_reads_exactly_the_unruled_items_as_not_yet_ruled` and
`::test_the_gate_parser_and_the_record_parser_agree_on_every_item`, and no others.

Both defects were in the test code:

1. `_ruled_variant`'s `unrule` argument *skipped* the named item instead of writing the unruled
   sentinel into it. Against the unruled skeleton, skipping happened to leave the item unruled;
   against the ruled record it left the item **ruled**, so `_unruled_item_ids` returned `()` where
   `('M2',)` was asserted.
2. `::test_the_gate_parser_and_the_record_parser_agree_on_every_item` asserted the branch constant
   `PROFILE_NOT_APPROVED` -- a property of the record's state at the time it was written, not of
   the two parsers' agreement.

The repair is commit `29a4a807e8`, `fix(23-08): derive the checkpoint tests' expectations from the
committed record`, which touches only the test file. `unrule` now writes the sentinel;
`_selected_options` and `_branch_from_record` derive the label and the branch from the record, and
four in-memory legs prove the derivation reaches all three branches. After it the file reads
`13 passed in 0.50s`. **The record was not reshaped to suit a test**, and `git diff --quiet` over
it printed `EXIT=0` before and after the repair.

## Deviations from Plan

**1. [Disclosure] This SUMMARY was written after the checkpoint, by plan 23-08's dispatch.**
- `23-07-PLAN.md` asks its own executor for a Tasks 1-2 SUMMARY with the checkpoint status appended
  later. Writing it before the ruling would have published a document describing the phase's only
  human gate as open, which it no longer is; writing it now lets § Task 3 record the outcome as it
  stands. Tasks 1 and 2 are reported from their commits and from the RED record, not re-executed.

**2. [Disclosure] The plan's claim that every check holds before and after the ruling was false
for two checks.** See § The known red above. Reported as measured, and repaired in the test code.

**3. [Disclosure, carried from the 23-07 executor] `applicability_statement` ->
`applicability_fact`.** `23-07-PLAN.md` line 303 names a candidate-record field that plan 23-03 had
already renamed. The packet quotes the committed field name `applicability_fact` and says so in its
§ The condition map at the pin. The banned token `applicability_state` (override 36) appears in
neither written file.

## TDD Gate Compliance

- **Task 1:** RED `7 failed` (every item reads a record that did not exist) -> green `17 passed`.
- **Task 2:** RED `6 failed, 7 passed` -> green `23 passed`, with the neutral-plugin leg at
  `1 failed, 12 deselected` and its install line.
- **Task 3:** a blocking human checkpoint. There is no RED/GREEN cycle for a human gate, and none
  is claimed.
- No TAP was synthesized and no pass/fail was read from a piped exit code.

## Known Stubs

None. `docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json` did not exist at this plan's
end, which is what the plan requires: no profile may exist until the ruling is committed, and
writing it is plan 23-08's work on the approved branch.

## Threat Flags

| Flag | File | Description |
|------|------|-------------|
| (none) | - | No security-relevant surface beyond the plan's `<threat_model>`. The two documents open no endpoint and are read-only inputs; the test file reads the record and the packet and writes neither. |

T-23-60, T-23-61, T-23-62, T-23-63, T-23-64, T-23-66, T-23-68 and T-23-69 are enforced by the
items and named commands the register cites, all present in the tree. T-23-65 (a tracking write
before the ruling commit) was checked at the ruling commit and holds: `3c8e899f0c` touches only
the record, and the tracking writes that follow it (`0c74e3b4bc`, `287f61fb9d`, `d92fe0d41f`) are
its descendants. T-23-67 is an accepted row: no test can verify that recorded words match what the
developer selected.

## Self-Check

- `23-CHECKPOINT-PROFILE-REVIEW.md`, `23-REVIEW-PACKET.md`,
  `tests/test_demo1a_profile_checkpoint_record.py`: FOUND.
- Commits `2e3b25972e`, `cac9dfe77f`, `3c8e899f0c`: FOUND in `git log`.
- `docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json` at this plan's end: ABSENT, as
  required. It exists now only because plan 23-08 Task 2 wrote it on the approved branch.
