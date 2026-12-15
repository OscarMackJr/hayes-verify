---
phase: 86-end-suite-disposition-closure
ruled: 2026-12-15
---

# Phase 86 round-2 plan-check rulings R86-P2-03..05 (86-R2P-RULINGS.md; named outside the REVIEW* and RUN-RULINGS record families)

The developer gave these rulings through AskUserQuestion on 2026-12-15. They answer the three items that
86-QR2A-RULING.md § Not ruled left open, which the round-2 plan check raised (blockers B2 and B3, warning W2). Each
selection is copied verbatim. The orchestrator wrote only the questions and the options, and it did not rule. No
round-2 plan is committed or dispatched yet. This file uses no `## R86-E..` heading.

## R86-P2-03 SHARD3-CEILING evidence if pass 2 runs

Question as asked: "SHARD3-CEILING evidence if pass 2 runs: the in-suite ceiling test passes vacuously at the pass-2
freeze, because the manifest there is measured: false and the test judges nothing. What should the row cite as its
FIXED evidence in that case?"

Options offered: "A1 confirm run (Recommended)": "Cite the A1 commit's confirmation: a script asserts measured is true
and all 6 seconds are in (0, 3600), then the ceiling test runs on the committed measured manifest, with .exit files.
If no pass 2 runs, the pass-1 in-suite test stands as planned."; "Run record only".

Selection: "A1 confirm run (Recommended)"

## R86-P2-04 The D86-04 question for a red first seen in pass 2

Question as asked: "A red first seen in pass 2 (for example the 2 predicted ones) has no re-run path: CHECK86 registers
only a pass 2, and there is no third pass. What should its D86-04 question offer?"

Options offered: "Accept or escalate (Recommended)": "Offer Accept, or Stop for your free-text decision. The question
states plainly that there is no re-run path for a Fix. Under A1 the 2 predicted reds are expected to clear once the
manifest is restored, and the question says so."; "Fix after the run".

Selection: "Accept or escalate (Recommended)"

## R86-P2-05 R2P-01 (CHECK86 pass-1 --freeze cannot succeed in v7.2)

Question as asked: "R2P-01 (found by the planner, not by a review): CHECK86 pass-1 --freeze can never succeed in v7.2.
It requires the record and CHECK86 to be added in one commit, but CHECK86 was added at f8f946b872 and D79-04 requires
the record committed alone. It fails closed. 86-18 instead checks the same freeze facts directly. How should it be
handled?"

Options offered: "Carry, disclose (Recommended)": "Treat it like R86-STOP-01: not Critical and fails closed, so carry
it in § E. 86-18's direct freeze checks stand in for --freeze, citing CHECK86 :215 and :1068-1077."; "Gap plan first".

Selection: "Carry, disclose (Recommended)"
