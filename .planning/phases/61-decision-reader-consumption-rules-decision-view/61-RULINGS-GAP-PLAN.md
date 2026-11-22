# Phase 61 -- gap-planning rulings

Written by script by the orchestrator during `/gsd-plan-phase 61 --gaps` from the developer's answer as the tool
returned it. These are planning rulings for the R61E-01 gap closure. They are kept out of `61-RULINGS-EXECUTE.md`,
whose `## R61E-NN -- ` sections are counted per review round by the 61-05 and 61-09 gates.

Relay path: asked on 2026-11-21 through the orchestrator's own AskUserQuestion in the main session, alone
(one question, multiSelect false), with no subagent between question and answer. The option marked
"(Recommended)" was the orchestrator's recommendation. The question was raised by the plan-checker as a blocker
on the uncommitted gap plans 61-06..09. Before asking, the orchestrator reproduced it in memory with the planned
DR13 half applied (scratch `61-gp-orch-residual.py`, output `61-gp-orch-residual.txt`):
- `reproduced(ALWAYS+ANY_UNKNOWN->NA) REFUSED ['DR13'] 3`
- `relabel3 ACCEPTED {'APPLICABLE': 0, 'NOT_APPLICABLE': 21, 'APPLICABILITY_UNRESOLVED': 59} CTRL-009 NO_RULE_WILL_BE_PUBLISHED NOT_APPLICABLE`
- `not_yet->APPLICABLE ACCEPTED {'APPLICABLE': 80, 'NOT_APPLICABLE': 0, 'APPLICABILITY_UNRESOLVED': 0}`

## R61G-01 -- How CR61-02 is closed

**Question as asked:** R61E-01 follow-up on CR61-02 (planning; the plan-checker raised it as a blocker, and I reproduced it in memory with the planned fix applied). The planned DR13 fix refuses any other required row that shares the ALL_MET row's result. Your reproduced input (ALWAYS + ANY_NAMED_FIELD_UNKNOWN rows sent to NOT_APPLICABLE) is then refused: DR13, 3 problems. Two other row edits are still accepted. (1) A three-row relabel (ALL_MET->APPLICABLE; NOT_ALL_MET and NO_RULE->NOT_APPLICABLE) reads 0 APPLICABLE / 21 NOT_APPLICABLE / 59 unresolved, with EMS-CTRL-009 NO_RULE_WILL_BE_PUBLISHED -> NOT_APPLICABLE. (2) NOT_YET_DECIDED->APPLICABLE reads 80 APPLICABLE. No check without literals can catch a coordinated relabel: only pinning the five rows' results can. That needs two things outside R61E-01's scope. First, the agent-made gate 'no result string is a literal in the module' (61-01 verify) is narrowed to allow the expected strings inside DR13's check table only; results are still read from the copy's rows (D61-01). Second, test_the_result_follows_the_copy_resolution_rows stops rotating results and instead asserts each rotation is refused, which is an assertion change beyond the rotation edit you allowed. How should CR61-02 be closed?

**Options offered, in order:**

- `Pin the five rows in DR13 (Recommended)` -- "DR13 also refuses a copy whose five resolution rows do not give the resolved results of the 2.0.3 semantics (ALWAYS for NO_RULE -> APPLICABLE, ALWAYS for NOT_YET -> APPLICABILITY_UNRESOLVED, ALL_MET -> NOT_APPLICABLE, NOT_ALL_MET -> APPLICABLE, ANY_UNKNOWN -> APPLICABILITY_UNRESOLVED). The literal gate is narrowed to DR13's check table, and the follows-the-copy test becomes a refused-rotation test. This closes both residual inputs."
- `Keep the planned fix; record residual` -- "DR13 refuses only rows that share the ALL_MET result. The 61-06 Closes line says 'CR61-02 (reproduced inputs)', and the two residual inputs are named to the R2 reviewer. If R2 grades them Critical, they are gap-closed in a further round."

**Option selected (verbatim):** "Pin the five rows in DR13 (Recommended)"

**Free-text notes (verbatim):** none

## Scope as read by the orchestrator, stated so it can be corrected

- DR13 gains a check table, and that table is the only place in the module that holds the five expected
  `(decision_state, condition) -> result` values. It refuses a copy whose rows differ from it. Every result is still
  read from the copy's resolution rows (D61-01), and the table is never used to build a result.
- The 61-01 Task 2 `NO_RESULT_LITERAL` check is narrowed in the gap plans' own verifies to allow result literals only
  inside that DR13 table. 61-01's committed text is not edited.
- `test_the_result_follows_the_copy_resolution_rows` may change from asserting that the reader follows rotated rows
  to asserting that each rotation is refused. That is the one test whose assertions may change, and this ruling
  widens R61E-01's permitted change to cover it. Every other change stays additive.
- The planned "no other row shares the ALL_MET result" half may stay as an extra half of DR13, with its own mutant.
