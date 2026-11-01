# Phase 46 -- execution rulings

Rulings given by the developer during `/gsd-execute-phase 46`, at the orchestrator's own
AskUserQuestion in the main session. Each question and selection is recorded verbatim. Nothing here
is an agent's ruling.

## R46-04 -- ACCEPT_WHY condition versus the 46-02 tests (S12 stop in 46-03)

**Trigger:** the 46-03 executor stopped under S12 before any edit (HEAD 75427a7917, 0 commits). Task
1 enforces CONDITIONAL_ITEMS in `apply_answers` and `record_problems`; the 46-02 tests in
`tests/test_v6_closing_gate.py` (L494-546) apply ACCEPT_WHY alone and assert `record_problems == []`.
The orchestrator confirmed the lines before asking.

**Question as asked:** "Plan 46-03 stopped under S12 before making any edit. Its Task 1 says ACCEPT_WHY must be refused by apply_answers and flagged by record_problems unless ACCEPT is 'Do not accept'. But 46-02's committed tests (test_v6_closing_gate.py L494-546) apply ACCEPT_WHY on its own and assert record_problems == []. Five inputs conflict (I checked the lines). How should 46-03 proceed?"

**Options offered, in order:** "Amend 46-02 inputs (Recommended)"; "Enforce in gate_problems only"; "Stop the phase here"

**Option selected (verbatim):** "Amend 46-02 inputs (Recommended)"

**Provenance:** the orchestrator's own AskUserQuestion, 2026-11-01. The "(Recommended)" mark was the
orchestrator's.

## R46-05 -- ruled_value for the multi-select NEXT item

**Question as asked:** "NEXT can hold several answers, but ruled_value returns a single string. The 46-03 executor proposes: ruled_value(NEXT) is NOT_RULED when the NEXT/NEXT_NONE pair is contradictory or NEXT is unanswered; otherwise it is the mapped values joined by '; ', with a new ruled_multi_value returning them as a tuple. The plan does not specify this. Use that reading?"

**Options offered, in order:** "Use that reading"; "Tuple only"

**Option selected (verbatim):** "Use that reading"

**Provenance:** the orchestrator's own AskUserQuestion, 2026-11-01.
