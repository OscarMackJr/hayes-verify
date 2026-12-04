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

## R71-E2 -- 71-08 pre-registered line anchors

**Raised by:** plan 71-08, before its first edit (STOP under the plan's own rule: "Pre-registered facts
(planner-measured at a83ef42c8b; a difference is a STOP)"). No commit, no edit, no pytest run; HEAD 9faa906b50,
porcelain 266.

**Orchestrator measurement (before asking):**
- `git diff --stat a83ef42c8b HEAD -- tests/test_ems_v2_output_regen.py` is empty: the file is byte-identical to the
  commit the planner measured.
- `grep -n` at 9faa906b50: `class TableError` :411, `def _git` :428, `def _blob` :436, `def _ruled_lines_67` :2444.
  The plan states :409, :427, :435 and :2445.
- Every other pre-registered fact the executor re-measured holds (5320 lines, 46 nodes, `ADMISSION_CHAIN` :184 with
  the three rows, `admission_chain` :1380, `committed_reask_67` :2009, the other named anchors, the ruling headings,
  and the chain commits as ancestors of HEAD in row order). No task edits by these line numbers.

**Question (verbatim):** "Plan 71-08 stopped before its first edit. Four line numbers it says to check before starting in tests/test_ems_v2_output_regen.py are off by 1 or 2: TableError :409→411, _git :427→428, _blob :435→436, _ruled_lines_67 :2445→2444. The file is byte-identical to the commit the planner measured (a83ef42c8b), and every other pre-registered fact holds: 5320 lines, 46 tests, the three chain rows, the other anchors, and the ruling headings. No task edits by these line numbers. How should 71-08 proceed?"

**Selected:** "Accept corrected (Recommended)".

**Option text:** "Record the four measured lines (411/428/436/2444) as a ruling in 71-RULINGS-EXECUTE.md, commit it alone, and re-dispatch 71-08 unchanged (same plan sha) with the corrected values cited."

**Consequences (as the option states, nothing added):**
- For 71-08 the pre-registered anchors are `TableError` :411, `_git` :428, `_blob` :436, `_ruled_lines_67` :2444.
  These four values replace the plan's; every other pre-registered fact stands as written.
- 71-08-PLAN.md is not edited; its sha256 stays f151475e6ca169d38b1f3c41629d132f7d32dc915d52bd13a8572393a9d61017.
- No subagent stood between question and answer: the developer answered the orchestrator's own AskUserQuestion in
  the main session on 2026-12-04.
