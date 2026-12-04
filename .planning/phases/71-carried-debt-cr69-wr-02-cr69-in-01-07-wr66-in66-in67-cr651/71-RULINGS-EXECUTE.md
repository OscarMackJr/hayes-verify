# Phase 71 -- Execute-time rulings

**Recorded:** 2026-12-04, during `/gsd-execute-phase 71`.
- **How each selection was made.** The developer answered through the orchestrator's own AskUserQuestion in the main
  session. No subagent stood between question and answer.
- **Scope of each ruling.** Each covers only what its question named.

## R71-E1 -- the ninth swap red (tests/test_v62_closing_packet.py)

**Raised by:** plan 71-01 Task 3, run 29 (STOP under the v6.7 dispatch rule's stop sentence: an existing test whose
outcome changed against the v6.6 final suite, named by no v6.7 plan and covered by no ruling).

**Orchestrator measurement (before asking):**
- The node `tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs`
  passed in the v6.6 final suite (`69-COMPARE.md`, row "FAILED -> PASSED").
- `tests/v62_closing_packet.py` `sc5_exit` runs `git diff --quiet <v6.1 opening> HEAD -- CLAUDE.md`, and the FIG
  line names the blob of `HEAD:CLAUDE.md`. Both depend only on the committed history of CLAUDE.md.
- `git rev-parse 1673c996d8:CLAUDE.md` = `9626182ab33e670505f1718323b568e2c736b043` (the blob the committed packet
  names). `git rev-parse e1d67fed21:CLAUDE.md` = `git rev-parse HEAD:CLAUDE.md` =
  `308938b7f30a59d23bbc69b3f82d2be5a24cff01`.
- So the node has been red since the developer's swap commit `e1d67fed21`, independent of every Phase 71 commit.
  Phase 70's list of eight swap reds (70-RESEARCH.md, D70-01) did not include it.

**Question (verbatim):** "STOP from 71-01's verify set: tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs is red. It PASSED in the v6.6 final suite (69-COMPARE). The cause is your CLAUDE.md swap e1d67fed21, not Phase 71: the committed v6.2 packet says CLAUDE.md@9626182ab3 with diff exit 0, while HEAD:CLAUDE.md is 308938b7f3, so the render gives exit 1. Phase 70's list of 8 swap reds missed it. Both tests/test_v62_closing_packet.py and tests/v62_closing_packet.py are frozen (R70-03), and the test is a regen byte-pin candidate, so no Phase 71 plan may edit it. How should it be handled?"

**Selected:** "Record as expected red (Recommended)".

**Option text:** "Record it now as a 9th known swap red with this cause, so Phase 72's full-suite comparison names it as expected. No file is edited, and Phase 71 continues. A fix (re-pin like D70-01) is left to a later ruling."

**Consequences (as the option states, nothing added):**
- The node is a known, expected red with the cause above. Phase 72's full-suite comparison names it as expected.
- No file is edited for it in Phase 71. A fix is left to a later ruling.
- A later Phase 71 verify run that shows this node red, and only this node, is not a STOP.
