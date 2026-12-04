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

## R71-E3 -- 71-09 gate selection 6: the consumption sweep refuses 71-07's `sys.modules`

**Raised by:** plan 71-09 Task 3, gate selection 6 (STOP: "any gate selection fails"). Tasks 1 and 2 were committed
(f71c35e436, 4af94092d8); nothing was edited after the STOP.

**Orchestrator measurement (before asking):**
- `tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record` fails with
  `AssertionError: {'test_demo1a_profile_boundaries.py': ['(l) line 62: sys.modules beside the run module']}`
  (`1 failed, 61 passed`).
- Line 62 of `tests/test_demo1a_profile_boundaries.py` is `THIS_MODULE = sys.modules[__name__]`, added by 71-07
  (a75b2b31d7). 71-07-PLAN.md Task 1 itself prescribed that binding; the planner and the checker did not select the
  consumption sweep, and 71-07 never ran it. The sweep's rule (l) refuses `sys.modules` in a source that carries the
  run module's name in a string constant, and the boundaries file does.
- `THIS_MODULE` is used only as the `patch.setattr` target of the three in-memory legs (routing population, reader
  outcome pin, reader import check).

**Question 1 (verbatim):** "STOP at 71-09's phase gate: tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record is now red. Plan 71-07 (a75b2b31d7) added `THIS_MODULE = sys.modules[__name__]` at tests/test_demo1a_profile_boundaries.py:62, and the sweep's rule (l) forbids sys.modules in a file that names demo1b_run. Everything else in 71-09 is green: the shard counts (+7/+5/+101, unsharded 9669) match every plan's report, 47/47 disposition rows verified, and gate selections 1-5 and 7 passed. Nothing has been edited since the STOP. How should it be fixed?"

**Selected:** "Gap plan 71-10 (Recommended)".

**Option text:** "A gap plan edits only the boundaries file. It drops `import sys` and THIS_MODULE, and the three _assert_* helpers take the scanner as a parameter, so the legs pass a stub instead of patching the module. Each leg still goes green, then disarmed AssertionError, then green. It re-runs the consumption sweep, the boundaries file, the purity file and lint, then re-runs gate selection 6. The sweep file is not touched."

**Question 2 (verbatim):** "71-09's SUMMARY is written but not committed. It records Tasks 1-2 (f71c35e436, 4af94092d8) and the STOP. What should happen to it now?"

**Selected:** "Commit it now as is (Recommended)".

**Option text:** "It is an accurate record of the STOP. The fix and the green gate get their own record (the gap plan's SUMMARY or a deviation note)."

**Consequences (as the options state, nothing added):**
- Gap plan 71-10 edits only `tests/test_demo1a_profile_boundaries.py`: no `import sys`, no `THIS_MODULE`; the legs
  pass a stub scanner as a parameter instead of patching the module; each leg stays armed green, disarmed
  AssertionError, restored green. `tests/test_demo1b_consumption_record.py` is not edited.
- 71-10 re-runs the consumption sweep, the boundaries file, the purity file and lint, then gate selection 6.
- 71-09-SUMMARY.md is committed as written, recording the STOP; the fix and the green gate are recorded by 71-10.
- No subagent stood between question and answer: the developer answered the orchestrator's own AskUserQuestion in
  the main session on 2026-12-04.

## R71-E4 -- disposition of the Phase 71 code review (71-REVIEW.md, bddc774519)

**Raised by:** the execute-phase code-review gate, scoped by `--files` to the 18 Phase 71 seam paths (diff base
c416443f0d): 0 critical, 7 warnings (CR71-WR-01..07), 8 info (CR71-IN-01..08).

**Orchestrator measurement (before asking):** CR71-WR-01 reproduced with `./.venv/Scripts/python.exe` on
`run_service_entry.paths_overlap` against `//host/share/r/retained`: the store root `\\.\UNC\host\share\r` gives
False, `\\?\UNC\host\share\r` gives True, `\\host\share\r` gives True. The other findings were read, not
reproduced.

**Question (verbatim):** "Phase 71's code review (71-REVIEW.md, bddc774519) found 0 critical, 7 warnings and 8 info. Two warnings are fail-open paths in code later phases depend on, and I reproduced the first myself. CR71-WR-01: run_service_entry's store/retained overlap refusal misses the `\\.\UNC\host\share` spelling (False, while `\\?\UNC\` gives True), although the docs say `\\.\` is handled; Phase 74's run depends on this check. CR71-WR-02: the v66/v67 gate-record Go-ordering rules fire only on the exact label "Go", but free-text selections are accepted, so a free-text Go next to a declining owner record passes; Phase 73 binds these helpers. The other five are partial-fix and test-quality issues: WR-03/04 the reader self-checks miss computed and aliased imports, WR-05 the routing sweep can't see an uncommitted module, WR-06 a leg prints RED with no AssertionError, WR-07 a chain row's ruling isn't bound to its commit. How should the warnings be handled?"

**Selected:** "Gap-fix WR-01/02/06, carry rest".

**Option text:** "(Recommended) Gap plan 71-11 fixes the two fail-open paths (with tests covering the `\\.\UNC` spelling and a free-text Go) and the false RED print, before Phase 71 closes. WR-03/04/05/07 and IN-01..08 are carried to Phase 72 as CR71 debt, as CR70 was carried to Phase 71."

**Consequences (as the option states, nothing added):**
- Gap plan 71-11 fixes CR71-WR-01 (with a test covering the `\\.\UNC` spelling), CR71-WR-02 (with a test covering a
  free-text Go) and CR71-WR-06 (the false RED print), before Phase 71 closes.
- CR71-WR-03, WR-04, WR-05, WR-07 and CR71-IN-01..08 are carried to Phase 72 as CR71 debt.
- No subagent stood between question and answer: the developer answered the orchestrator's own AskUserQuestion in
  the main session on 2026-12-04.
