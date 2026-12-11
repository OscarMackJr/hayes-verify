# Phase 83 fix-time rulings

Questions raised while executing the Phase 83 fix plans, asked of the developer by the orchestrator in the main
session through its own question tool. A "(Recommended)" label marks the orchestrator's recommendation, an agent
pick, not a ruling. A partial ruling closes only what it names.

## R83-F01 -- R83-17 rule 7 (header "R83-17 rule7")

**Question as asked:** Phase 83 fix plan 83-05, R83-17: rule 7 (a demo3 build in a top-level function) cannot fire without rule 8 (any build_document call), since every demo3-build call is a build_document call. How should the "fires alone" test treat rule 7?

**Options offered, in order:**
- `Co-fire stated (Recommended)` -- "Test-only, checker unchanged: rules 1-6 and 8 each fire alone; the demo3-build plant asserts exactly the two lines of rules 7 and 8, with a comment giving the reason."
- `Report a build once` -- "The checker in tests/test_run_service_retained_gates.py stops rule 8 re-reporting a call rule 7 already reports, so each of the eight rules fires alone; every build call is still reported once."

**Selection (verbatim):** "Co-fire stated (Recommended)"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent
