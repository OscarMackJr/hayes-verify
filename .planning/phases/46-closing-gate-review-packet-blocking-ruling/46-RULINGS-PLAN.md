---
phase: 46-closing-gate-review-packet-blocking-ruling
date: 2026-11-01
source: the orchestrator's own AskUserQuestion in the /gsd-plan-phase 46 session; one call with three questions, after 46-RESEARCH.md was written and before the planner was dispatched
covers: R46-01 (the D46-01 split), R46-02 (the SC2 reading), R46-03 (the D46-05 debt list); nothing else
---

# Phase 46: developer rulings during planning

Each selection was the first option, marked "(Recommended)". The orchestrator relayed it. Selecting it
is the developer's ruling. No free-text note was given. The question and option texts below are the
text shown to the developer.

The choice to research before planning was not asked. It was an agent selection of the workflow's
recommended option, made under D46-12 (unattended up to the gate), and it is not a ruling.

## R46-01, header "D46-01 split" (verbatim)

**Question:** D46-01 (locked) is a single multi-select with 5 options: new run authorization later, the
Scope amendment later, open DEMO-5 next, fix the debt first, and close v6.0 only. AskUserQuestion allows
at most 4 options per question. How should the Phase 46 gate carry it?

**Options offered:**
- "Two items (Recommended)": Keep all 5 labels word for word. Item NEXT is a multi-select of the 4 next
  steps. Item NEXT_NONE asks "None now -- close v6.0 only" / "Not ruling now". If 'None' is picked
  alongside a step, the record keeps the answer word for word and marks that item NOT YET RULED.
- "Fold 'none' into Other": One multi-select with the 4 next steps. 'None' is typed through the
  built-in Other field and recorded as free text.
- "Merge two steps": Merge 'run authorization later' and 'Scope amendment later' into one label so 4
  options fit in one question. This rewords the locked labels.

**Selected:** "Two items (Recommended)"

## R46-02, header "SC2 reading" (verbatim)

**Question:** SC2 says 'a gate test fails while the checkpoint is unperformed'. How literally should
Phase 46 build that?

**Options offered:**
- "Predicate (Recommended)": A pure gate_problems() check returns problems on the unanswered skeleton
  and [] only on an answered record relayed from your AskUserQuestion. A named test asserts both in
  memory, and the committed suite stays green while the gate is unperformed or partly answered
  (D46-04 honest close).
- "Red committed test": A committed test stays red until your answers are recorded. The suite is red
  from the freeze commit to the ruling, and it stays red if the phase closes with the gate unperformed.

**Selected:** "Predicate (Recommended)"

## R46-03, header "Debt list" (verbatim)

**Question:** D46-05: the researcher picked 9 unruled fail-open or measurement-caveat debt items to ask
one by one: CR45-W2/T-45-31/T-45-61, T-45-62, T-43-63/GC43-IN-06, T-43-64, CR43-07, T-44-119 (R44-102,
also covering R44-104), T-44-120 (R44-101), T-44-118 (R44-98), T-44-136 (R44-118). The cut is the
researcher's judgement. Is that list right?

**Options offered:**
- "Use the 9 (Recommended)": Ask each of the 9 as its own question (let stand / fix next milestone /
  Not ruling now). Every other item goes under the one overall debt question. The gate becomes about
  12-13 questions across 4 calls.
- "Planner may merge": Same 9 items, but the planner may group same-class items (e.g. the two Phase 43
  SEALED-package rows) into one question. A grouped question names every id it covers, and each id is
  recorded separately.

**Selected:** "Use the 9 (Recommended)"
