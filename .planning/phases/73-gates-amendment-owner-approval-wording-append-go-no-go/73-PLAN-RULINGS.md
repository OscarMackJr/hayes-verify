# Phase 73 -- Plan-time rulings

**Recorded:** 2026-12-06, during `/gsd-plan-phase 73`, after the planner wrote 73-01 and 73-02 (uncommitted) and
before the plan-checker ran. Under D73-02, D73-03 and R70-01.

- **How the selections were made.** The developer made them through the orchestrator's own AskUserQuestion in the
  main session. No subagent stood between question and answer.
- **What was selected.** Both selections were the option marked "(Recommended)". No free-text notes were given.
- **Scope of each ruling.** Each ruling covers only what its question named. Neither is a gate ruling:
  RGATE-01..03 remain unperformed.
- **Orchestrator check before asking.** `tests/test_demo3_debt_pins.py` pins `HEADING_PREFIX = "## Scope amendment"`,
  `tests/demo3_run_request_builder.py` defines `APPROVAL_RE` on `owner approval evidenced by "(...)"`, and
  CLAUDE.md held exactly one `Scope amendment` heading at the time of asking.

## R73-P1 -- Amendment wording collides with exactly-once pins

**Question (verbatim):** "R73-P1 (Phase 73 planning). The amendment text you chose in D73-02 would turn 4 existing tests red once appended to CLAUDE.md. Each of those tests expects its pattern exactly once. The patterns are the heading prefix "## Scope amendment" (test_demo3_debt_pins) and the clause `owner approval evidenced by "..."` (APPROVAL_RE, used by 3 demo3 run-request tests). How should the proposed text handle this?"

**Options offered, in order:**
- `Reword 2 places (Recommended)` -- "Heading becomes \"## v6.7 scope amendment -- one-run acceptance of RiskMVP
  at 42aa362c\". The clause becomes `owner approval evidenced by the statement \"...\"`. The planner checked in
  memory that all 4 tests then pass and no test outside the Phase 73 seam needs editing. The plans are already
  written for this."
- `Keep heading, re-scope tests` -- "Keep the D73-02 heading and clause as written, and widen the Phase 73 seam to
  edit the demo3 tests and the builder. 73-01 has to be re-planned."
- `Let them go red` -- "Append the text as written and rule on each of the 4 red tests afterwards."

**Selection (verbatim):** `Reword 2 places (Recommended)`

**Notes:** none.

**Effect.** The text proposed at RGATE-02 uses the heading `## v6.7 scope amendment -- one-run acceptance of
RiskMVP at 42aa362c` and the clause `owner approval evidenced by the statement "..."`. This rules the proposal only;
the appended text binds only through the RGATE-02 ruling.

## R73-P2 -- Phase 73 seam

**Question (verbatim):** "R73-P2 (Phase 73 planning). Under R70-01, the Phase 73 seam must be appended verbatim to .planning/v6.7-DISPATCH-RULE.md, by ruling, before the first plan is dispatched. The proposed seam is: "## Seam -- Phase 73" / "- existing: `CLAUDE.md`" / "- new: `tests/test_v67_gate_records.py`, `tests/test_v67_run_package.py`". With it, the seam check reports nothing for 73-01. For 73-02 it always reports one D.union problem for CLAUDE.md, because the Permitted-paths format has no line for a root file. That one problem would be recorded as expected. Append this seam?"

**Options offered, in order:**
- `Append as drafted (Recommended)` -- "Append the 3-line seam verbatim. Record the one 73-02 D.union for CLAUDE.md
  as expected."
- `Do not append` -- "No seam for Phase 73. Neither plan may edit CLAUDE.md or the two test files, so the phase
  cannot proceed as planned."

**Selection (verbatim):** `Append as drafted (Recommended)`

**Notes:** none.

**Effect.** `## Seam -- Phase 73` is appended verbatim to `.planning/v6.7-DISPATCH-RULE.md` in the same commit as
this record. The seam check's one D.union problem for `CLAUDE.md` on 73-02 is expected, and is no other problem.
