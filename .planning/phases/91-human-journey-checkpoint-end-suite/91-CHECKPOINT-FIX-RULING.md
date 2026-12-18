# Phase 91 fix-plan ruling

The orchestrator asked this question on 2026-12-18, in the main session, through its own AskUserQuestion call
(multiSelect false), before dispatching the 91-01 executor. No subagent asked, relayed or answered it. The question
and the option labels and descriptions below are copied verbatim as asked. The selection is copied verbatim as the
tool returned it. It lifts the D91-11 STOP only for the one statement it names.

## R91-F01 -- CR90G-IN-01 (header "CR90G-IN-01")

**Question as asked:** R91-F01 (CR90G-IN-01): when Run Status refuses a non-fixture run, the refusal page links back to that same run page. Fixing it means changing one existing test line, tests/test_demo6_console_inspection.py:1040. That line calls _coded(body, CONSOLE_RUN_NOT_FIXTURE, run_id), and _coded (:233-240) asserts the self-link 'href="/runs/<run_id>"' is present. Rule D91-11 says removing or reversing an existing assertion is a STOP, so this needs your ruling. The reviewer's wider fix (no run id on any Run Status refusal) would also break the :523 STORE_LOG_NOT_INTACT copied-run case, so option (a) would change only the non-fixture branch. How should CR90G-IN-01 be handled? (I lean towards (a): it is narrow and you won't hit a dead end on the walk. Neither option is marked recommended, because the planner did not presume the answer.)

**Options offered, in order:**
- "Fix, replacing the :1040 self-link assertion with its negation" -- "The walk no longer shows a self-link on the non-fixture refusal. The fix touches only the CONSOLE_RUN_NOT_FIXTURE branch, and the default views output stays byte-identical. Cost: one existing assertion is replaced. This ruling lifts the D91-11 STOP for that one statement only."
- "Carry to the v8.0 close, disclosed" -- "No assertion changes, and the fix plan stays strictly additive. Cost: the walk still shows the self-link, so the packet (91-02) must say so and the Journey question isn't answered on a surprise."

**Selection (verbatim):** "Fix, replacing the :1040 self-link assertion with its negation"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent
