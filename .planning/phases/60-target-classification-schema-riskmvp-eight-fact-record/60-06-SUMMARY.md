---
phase: 60-target-classification-schema-riskmvp-eight-fact-record
plan: 06
subsystem: checkpoint
tags: [checkpoint, human-verify, ruling, EFACT-02]
requires: [60-05, 60-09, 60-10, 60-11, 60-12, 60-13]
provides: [60-EFACT02-RULING.md COMPLETE]
affects: [60-07]
key-files:
  created: []
  modified:
    - .planning/phases/60-target-classification-schema-riskmvp-eight-fact-record/60-EFACT02-RULING.md
requirements: [EFACT-02]
completed: 2026-11-21
---

# Phase 60 Plan 06: The eight-fact checkpoint

Dispatch rule: .planning/v6.4-DISPATCH-RULE.md (orchestrator-run; blocking human checkpoint; no executor dispatched)

## Task 1: gate

Task 1 was re-run at PLAN_BASE `e3483af64ea17cbc9877c5cb23aac6ca13460235`, after the developer's instruction "ask the
eight facts". It printed `GATE UNASKED 8` and `TASK1_OK`:
- the review chain R1-R3 was closed under R60E-01..05;
- the quick run passed 127 tests, with 20 + 11 rehearsal nodes;
- the ruling was UNASKED, so all eight facts were to be asked;
- the ask files were measured equal to 60-09-SUMMARY § Measured lengths (`MEASURE_OK`).

## Task 2: the checkpoint (performed by the developer)

Before the first question, the orchestrator told the developer in plain text:
- eight questions follow, one fact each, three options each, none recommended;
- free text is recorded as a finding and sets no state;
- typed text that equals a label is returned exactly like a click.

Before fact 5 it showed the path of the D60-01 finding. It proposed no value.

The orchestrator made eight separate `AskUserQuestion` calls in the main session, one fact each, with `multiSelect`
false. Each call passed the header, question and three options of `$SCRATCH/60-06-ask-F60-0N.json` unchanged. After
each answer it wrote the selected, notes and answer files and ran `apply_answer`.

| Ask file | Fact | Selected (recorded) | Notes (recorded) |
|---|---|---|---|
| 60-06-ask-F60-01.json | production | "KNOWN_TRUE" | none |
| 60-06-ask-F60-02.json | internet_exposed | "KNOWN_TRUE" | none |
| 60-06-ask-F60-03.json | contains_customer_data | "KNOWN_TRUE" | none |
| 60-06-ask-F60-04.json | ai_enabled | "KNOWN_TRUE" | none |
| 60-06-ask-F60-05.json | owner | "KNOWN_TRUE" | none |
| 60-06-ask-F60-06.json | tier | "KNOWN_TRUE" | none |
| 60-06-ask-F60-07.json | service_criticality | "KNOWN_TRUE" | none |
| 60-06-ask-F60-08.json | data_classification | "KNOWN_TRUE" | none |

- Each answer the tool returned was a label, and none was reported as typed. There are no findings, and no fact was
  asked a second time.
- `apply_answer` printed `ANSWERED <fact> KNOWN_TRUE` eight times. The state went PARTIAL seven times, then COMPLETE.
- The Task 2 verify printed `STATE COMPLETE ANSWERED 8` and `TASK2_OK`. The only worktree change was the ruling record.

## Task 3: EV60-F

`26c03b482f72e25713f31641b7369a70068b94d0` modifies the ruling record alone, directly on PLAN_BASE. No pytest was run.
The Task 3 verify printed `STATE COMPLETE` and `TASK3_OK`.

From this commit until plan 60-07 commits the record (EV60-G), these tests are red by construction:
`test_the_committed_record_matches_the_ruling` and `test_the_record_presence_matches_head`.

State: COMPLETE. Plan 60-07 runs next. No RiskMVP record has been written in this plan.
