---
phase: 61-decision-reader-consumption-rules-decision-view
plan: 13
subsystem: ems-v2-decision-reader
tags: [re-review, ruling, gap-closure-round-4]
requirements: [EREAD-01, EVIEW-01]
key-files:
  created:
    - .planning/phases/61-decision-reader-consumption-rules-decision-view/61-REVIEW-R4.md
  modified:
    - .planning/phases/61-decision-reader-consumption-rules-decision-view/61-RULINGS-EXECUTE.md
completed: 2026-11-22
---

# Phase 61 Plan 13: re-review R4 and the R61E-04 ruling

Dispatch rule: .planning/v6.4-DISPATCH-RULE.md (orchestrator-run; one reviewer subagent, read-only over REVIEW_FILES)

## Commits

- **EV61-R4:** `32f0a726f4e0b4a3ae159e0b180396e206bd6022` adds `61-REVIEW-R4.md` and nothing else. Its subject was
  built with printf and its message holds no literal backslash-n. Task 1 verify printed `TASK1_OK`. PLAN_BASE was
  `9cb4ce4bb83c52cba32905f26cd1cb045dfc6070`.
- **EV61-Q4:** `b0a2ad06aed122c2f8dc0a373b3d7622b0f66f6d` appends `## R61E-04 -- The fourth-round review findings`
  (`PREFIX_KEPT 13086 17228`). The file holds four `## R61E-NN -- ` sections.
- Round-4 gap plans 61-14 and 61-15, with 61-05 re-waved to 15, were committed at
  `3e6958c47dd1562ecaacdb0250f689d8de98d21c` before this SUMMARY, as the gap-close path requires.

## Counts

critical 0, warning 1, info 1, total 2 (status issues_found). The heading counts equal the frontmatter counts.

## The ruled IDs of R61E-03 (verdicts quoted from 61-REVIEW-R4.md)

- CR61R3-01: closed by EV61-J 134967be60. The orchestrator repro is refused as DR00 at every limit 1-7, and the
  probe subclasses are refused as DR00 with 0 field reads.
- WR61R3-01: closed by EV61-J 134967be60. None, a plain 6-tuple and a SimpleNamespace are each refused as DR00 with
  exactly one problem.
- None of the nine round-1 IDs or the three round-2 IDs regressed.

## The ruling, as recorded

The orchestrator reproduced WR61R4-01 with its own in-memory probe (`61-13-orch-repro.py`):
- a metaclass whose `__name__` raises gives RuntimeError from both entry points;
- a raising `__name__` repr gives RuntimeError from both entry points;
- an LF repr puts a second line into the refusal text, which is still refused;
- 0 urlopen calls.

It then asked one AskUserQuestion, with multiSelect false.

**Option selected (verbatim):** "Gap-close all Warnings (Recommended)". **Free-text notes (verbatim):** none.

Gap plans 61-14 (WR61R4-01) and 61-15 (re-review to `61-REVIEW-R5.md`, R61E-05) follow, then 61-05. Plan 61-14
does not use the question's suggested one-liner `type.__dict__[...]`: `__dict__` is on the 61-01 § Common forbidden
whole-word list, and a str-subclass name would still run its repr. It reads the name without metaclass code instead:
an exact-str copy when the metaclass is exactly `type`, and `type.__repr__` otherwise. That is within the selected
option, and it is recorded as an agent recommendation in 61-14.

Gate: STOP_R4_GAP_CLOSURE -- new gap plans and a re-review to 61-REVIEW-R5.md before 61-05.
