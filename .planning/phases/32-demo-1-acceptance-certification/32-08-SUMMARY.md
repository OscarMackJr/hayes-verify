---
phase: 32-demo-1-acceptance-certification
plan: 08
subsystem: acceptance-gate
tags: [demo1b, acceptance, checkpoint, human-verify]
requires: [32-07, 32-10]
provides: [ruling-record-commit-R]
key-files:
  created: []
  modified:
    - .planning/phases/32-demo-1-acceptance-certification/32-RED-OBSERVATIONS.md
    - .planning/phases/32-demo-1-acceptance-certification/32-CHECKPOINT-ACCEPTANCE-GATE.md
metrics:
  tasks: 2
  completed: 2026-10-03
---

# Phase 32 Plan 08: The acceptance gate -- Summary

Task 1 confirmed the gate ready and unruled at K; Task 2, the blocking human checkpoint, was
performed by the developer through the orchestrator's own AskUserQuestion, and the record was
committed alone as R.

Written by the orchestrator. The Task 1 executor was told not to write this SUMMARY (its dispatch
reserved it, so that no subagent text sits beside the ruling); its section below is transcribed
from the executor's report and its ledger section, and is labelled as such.

## Task 1 -- Pre-gate confirmation (executor, transcribed by the orchestrator)

Ledger commit `ddd1811b76b01fd702b2d4bbd8aefb0be83a8768`, section
`## 32-08 Task 1 -- the gate is reached and not performed` (37 added, 0 removed, no CR byte).

- N0 `265`.
- Six runs, one at a time, against the orchestrator's pre-registered counts (changed from the
  plan's by the review fixes, as the plan allows):

  | File | Summary line | Pre-registered |
  |---|---|---|
  | gate record | `39 passed in 9.22s` | 39 (plan: 30) |
  | acceptance packet | `39 passed in 1.87s` | 39 |
  | live replay | `26 passed in 81.95s` | 26 (plan: 25) |
  | run-record sink | `23 passed in 0.43s` | 0 failed |
  | consumption record | `25 passed in 22.56s` | 25 |
  | line-length gate | `8 passed in 1.78s` | 0 failed |

- Verify one-liner: `(['RULING_SECTION_NOT_YET_RULED: 1', 'RULING_SECTION_NOT_YET_RULED: 2',
  'RULING_SECTION_NOT_YET_RULED: 3'], [('ACCEPTANCE', None), ('ACCOUNTED', None), ('TRACEABLE',
  None)], [None, None, None], False)`, exit 0.
- K `f1f80e9f772c48cfd78be3d21208c4ea4ec1c2d4` (review packet only; 0 sentinels left); its first
  parent `eede204b9c22a7e4538f62ae6de1863e17aa6f12` is where the orchestrator's two runs ran.
  T `28669940c08111d171fd8d0cbfe025c8974bc362`; `K..T` count `0`.
- Step 4 `EXIT=0` (nothing reviewed changed since K); step 5 `EXIT=1` (no acceptance record).
- P32-H9: 265, 0, `EXIT=0`. No forbidden command; nothing under src, tests, schemas or docs touched.

## Task 2 -- Checkpoint Status

**Performed.** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-03,
three separate calls in the order ACCOUNTED, TRACEABLE, ACCEPTANCE, each with the header, question,
labels and descriptions exactly as `tests/test_demo1b_acceptance_gate_record.py` pins them
(`ITEM_HEADERS`, `QUESTIONS`, `OFFERED_OPTIONS`, `OPTION_DESCRIPTIONS`), no option marked as
recommended, nothing relayed through any subagent.

The developer's selections, verbatim from the tool results:

| Item | Selection | Free-text notes |
|---|---|---|
| ACCOUNTED | "Meets" | none |
| TRACEABLE | "Meets" | none |
| ACCEPTANCE | "Meets" | none |

Before the questions the orchestrator told the developer where the review packet and the
packet's `.md` are, that the items are independent and each may be left unruled, that ACCEPTANCE
is asked whatever the other answers and nothing is inferred, that Other records a condition
verbatim, that the ruling is on the run package and not a conclusion about the target, and that
exit 0, the replay and the seal are not acceptance. It also named, for the developer to weigh,
WR-10 (the packet's count lines read as a tally against D32-10), the review debt carried as
disclosed (WR-03..06, WR-08, WR-09, R2-WR-01/02/03/05, R4-WR-01, Info), and the three earlier
developer rulings and one orchestrator correction made during execution.

- Ruling-record commit **R `fc2ac0c888`** (full SHA in git): `git show --name-status` lists exactly
  `M .planning/phases/32-demo-1-acceptance-certification/32-CHECKPOINT-ACCEPTANCE-GATE.md`;
  `git log --format=%H K..T | wc -l` printed `0` immediately before it; the record has 0 CR bytes;
  `test -e docs/demo1b/DEMO_1_ACCEPTANCE_RECORD.json` printed `EXIT=1` at R.
- The gate file over the ruled record: `39 passed in 10.69s` (the plan's `30` predates the review
  fixes).

**Orchestrator inferences, labelled as such.** By the code, not by any judgement of the
orchestrator: `acceptance_state_of("Meets")` is `ACCEPTED` and `phase_may_close("ACCEPTED")` is
`True`, so per step 8 the phase may close after 32-09 builds the acceptance record from the record
at R. The orchestrator draws no conclusion about the target repository and attributes no
rationale to the developer. From R on the record is not edited (CLAUDE.md § Never re-open a
genuinely-performed checkpoint).

## Deviations

- The plan's counts `30` (gate) and `25` (replay) were superseded by the review fixes; the
  orchestrator's pre-registered `39` and `26` held.
- The review packet names the orchestrator's run commit as "the first parent" of K rather than by
  hash, because its figure-fidelity test refuses a 40-hex token absent from the committed records;
  the full hash is in the ledger section above.
- This SUMMARY was written by the orchestrator, not the executor (see the note at the top).

## Threat Flags

None new. T-32-58..T-32-65 were exercised as named; T-32-66 and T-32-67 remain accepted.

## Self-Check: PASSED
