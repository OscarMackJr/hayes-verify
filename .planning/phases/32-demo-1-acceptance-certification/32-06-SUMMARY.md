---
phase: 32-demo-1-acceptance-certification
plan: 06
subsystem: testing
tags: [acceptance-gate, checkpoint-record, governance, ACCEPT-03]
requires:
  - phase: 32-05
    provides: the committed acceptance packet
provides:
  - the pinned acceptance-gate constants and 12 record tests
  - the unruled checkpoint record 32-CHECKPOINT-ACCEPTANCE-GATE.md
affects: [32-07, 32-08, 32-10]
key-files:
  created:
    - tests/test_demo1b_acceptance_gate_record.py
    - .planning/phases/32-demo-1-acceptance-certification/32-CHECKPOINT-ACCEPTANCE-GATE.md
  modified:
    - tests/test_demo1b_phase30_governance.py
    - .planning/phases/32-demo-1-acceptance-certification/32-RED-OBSERVATIONS.md
requirements-completed: []
metrics:
  tasks: 2
  files: 4
  completed: 2026-10-03
---

# Phase 32 Plan 06: Acceptance gate record machinery Summary

The acceptance gate's constants, 12 record-shape and asked-item tests that hold over both the
unruled and the ruled record, and an honestly unruled checkpoint record (all three items
`NOT YET ASKED` / `NOT YET RULED`).

N0 (`git status --porcelain | wc -l`) was 265 before the plan and 265 after every commit.

## Commits

- `11ad6669f9` Task 1: constants, unruled record, 7 shape tests, governance row (22 to 23), ledger.
- `4373d11e9b` Task 2: 5 asked-item and wording tests, ledger.
- `27eca0e14f` ledger: S1 and S2 sampling lines.

## Test results (verbatim summary lines)

- Task 1 verify (gate file, governance, consumption record, line-length gate): `49 passed in 27.91s`
- Task 2 gate file alone: `12 passed in 0.28s`
- Task 2 P32-S1 / verify: `54 passed in 26.10s`
- P32-S2 invocation 1: `92 passed in 9.06s`
- P32-S2 invocation 2 (`tests/test_demo0_*.py`): `1119 passed in 3373.60s (0:56:13)`

RED observations (8 per-check disarm-and-restore entries, none an import or missing-file error,
every restore sha256-equal) are in `32-RED-OBSERVATIONS.md` under `## 32-06 Task 1 -- gate record`
and `## 32-06 Task 2 -- asked items`. The Task 1 acceptance one-liner printed all three items as
`RULING_SECTION_NOT_YET_RULED` with selections `None`; the governance dict has 23 entries.

## Deviations from Plan

**1. [Rule 3 - lint] Imports narrowed.** The plan lists nine helpers imported from
`test_demo1a_certification_gate_record`. `_option_lines` and `_question_item_sections` serve only
the packet checks, which are 32-10's, so importing them would be unused (F401). Only the seven used
helpers are imported (`_item_sections`, `_record_asked_question`, `_record_offered_options_line`,
`_ruling_body_problems`, `_synthetic_ruling_body`, `ruled_notes`, `ruled_selection`); the governance
row names exactly `test_demo1a_certification_gate_record`, which is unaffected.

**2. Tooling note.** One heredoc-based patch script failed to parse (known hazard); the edits were
redone with the Edit tool. No forbidden git command or hook-denied edit was attempted.

## No ruling recorded

Nothing in this plan asks, infers or pre-fills a ruling on ACCOUNTED, TRACEABLE or ACCEPTANCE. The
record states the gate is unruled and never auto-approvable; 32-08's orchestrator asks the developer.

## Threat Flags

None. The test file reads one planning file and writes nothing.

## Self-Check: PASSED

Created files exist; commits `11ad6669f9`, `4373d11e9b`, `27eca0e14f` exist; STATE.md, ROADMAP.md,
REQUIREMENTS.md and .gitignore untouched.
