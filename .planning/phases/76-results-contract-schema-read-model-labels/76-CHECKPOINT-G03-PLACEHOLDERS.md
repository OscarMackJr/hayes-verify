# Phase 76 checkpoint: G76-03 non-SEALED placeholder disagreement (plan 76-09, Task 1)

- **Asked by:** the orchestrator, with its own `AskUserQuestion`. No subagent sat between the question and the answer.
- **Asked on:** 2026-12-07, while plan 76-08 was executing and before 76-09 was dispatched.
- **Gate:** `checkpoint:decision`, `gate="blocking"`. It is never auto-approved. The agent prepared a recommendation
  (option-b) and did not rule.
- **Recording:** the question, options and selection are copied verbatim. The developer added no free-text note.
- **Scope:** this ruling covers only what the question named: the consequence of a placeholder disagreement in a
  BLOCKED or FAILED run. SEALED behaviour is unchanged under every option.

## Question (verbatim)

"Phase 76, plan 76-09, blocking checkpoint (G76-03, WR-03 part). Under G76-03 the read model cross-checks placeholders in every terminal state. The legal FAILED fixture run (its corpus is missing EMS-CTRL-030's placeholder, but the fixed terminal label names 030) disagrees with its own label. Which consequence applies to a disagreement in a BLOCKED or FAILED run? Facts: this is not a fixture defect, because the label is a ruled run-service constant. Refusing makes this FAILED run unreadable and drops the only non-null cause_code from the round-trip evidence (D5READ-02). SEALED behaviour (refuse in both directions) is unchanged under every option. Picking option-a-plus ends this plan after Task 1 and starts a replan. The agent's recommendation is option-b; you rule."

## Options offered (verbatim, in the order shown)

- **option-b (Recommended):** Refuse an undisclosed placeholder in every state; carry over-disclosure when nothing was evaluated (agent recommendation). Pros: refuses the misleading direction everywhere, a synthetic placeholder the label does not name. A run that evaluated nothing and whose label names an extra control misleads no one, so the legal FAILED run stays readable and all existing assertions stand. Cons: narrower than the literal wording for non-SEALED runs. The FAILED run's results carry placeholders [052, 062, 075] beside a label that also names 030, and Phase 77 renders both.
- **option-a:** Refuse every disagreement in every state. Pros: the literal reading of "cross-check for every terminal state", the same rule as SEALED; no run's results ever show placeholders that contradict their label. Cons: the FAILED fixture run is refused READ_PLACEHOLDERS_DISAGREE, so no fixture covers a FAILED output; the named failed-run legs are re-pointed to assert the refusal; D5READ-02's round trip loses its only non-null cause_code (disclosed as a coverage gap). A legal unusable-corpus FAILED run cannot be reported.
- **option-a-plus:** Refuse every disagreement, and add a FAILED fixture over the clean corpus. Pros: as option A, but FAILED-state output and a non-null cause_code stay covered by a new fixture run. Cons: needs a FAILED cause reachable over the clean corpus without editing run_service_*; choosing that cause is a further pick, so this plan stops after Task 1 and a further gap plan is written.

## Selection (verbatim)

option-b (Recommended)

**Option id:** option-b
