# Phase 92 run-time rulings

## R92-E01 -- shard-3 FINDING: test_new_summaries_carry_a_requirements_completed_list FAILED

**Node:** `tests/test_planning_record_frontmatter.py::test_new_summaries_carry_a_requirements_completed_list`

**Question as asked:** "Phase 92, 92-07 run-time trigger (shard 3 at FROZEN92 305ad58be9, 1745.64 s, exit 1, KP read ok events 0 0, summary "5 failed, 2287 passed"). FINDING: tests/test_planning_record_frontmatter.py::test_new_summaries_carry_a_requirements_completed_list FAILED. At FROZEN1 it was PASSED (BASE row CLASS83 PASS_OK, D80-09). The test's 85-07 rule refuses any SUMMARY frontmatter line matching `(?i)not complete|partial`. 92-05-SUMMARY.md frontmatter has two such lines (line 9: '...CR89-IN-06 (partial, R92-S4)'; line 30: '...disclosed as a partial fix of CR89-IN-06'). These are the only two problems the test reports. The other 4 failures are the FROZEN1 PRE rows R66-C09..C12, as expected. Orchestrator evidence, not a ruling: under Fix, the change would reword the two frontmatter lines, a planning-record edit with no code change, and re-run only shard 3 at a new frozen commit. How do you rule on this finding?"

**Options offered, in order:**
1. "Accept" -- "The red stands as an accepted residual, recorded in the run record."
2. "Fix" -- "A gap plan fixes it RED first; only the shards holding the touched files re-run at a new frozen commit (D86-06)."

**Selection (verbatim):** "Accept"

**Free-text notes (verbatim):** (none)

**Relay path:** orchestrator AskUserQuestion, main session, no subagent
