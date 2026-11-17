# Phase 53: Code Debt -- Compare Default, Seal Checks, Comment & Expected Failures - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md -- this log preserves the alternatives considered.

**Date:** 2026-11-17
**Phase:** 53-code-debt-compare-default-seal-checks-comment-expected-failures
**Relay path:** six questions asked through the orchestrator's own `AskUserQuestion` in the main session,
in two calls (four, then two), `multiSelect` false; no subagent sat between any question and its answer.
Under start ruling Q8 only sub-forks were asked. An option marked "(Recommended)" was the orchestrator's
recommendation. Free-text notes: none for all six.

---

## D53-01 -- C1 #1-#3

**Question as asked:** KXF-01, cluster C1 (#1-#3, DEMO-1A certification tests): they fail because `evidence/` now exists (the one consumed DEMO-1B run package, v4.1). The tests assert its absence and are certification-digested (31-RED-OBSERVATIONS.md:1402 says changing them means re-certification); `evidence/` itself is forbidden by CLAUDE.md § Scope. What does v6.2 do?

- `Keep, re-ruled (Recommended)` -- "No code change; the three stay in the expected failed set, re-ruled for v6.2 with this cause recorded (the gate's expected set keeps them)."
- `Re-certify the tests` -- "Authorizes changing the absence assertions in the two test files to accept exactly the consumed DEMO-1B package, plus the re-certification records and digests that names; expected set loses #1-#3 (count change authorized)."

**Option selected (verbatim):** "Keep, re-ruled (Recommended)"

## D53-02 -- C2 #4-#7

**Question as asked:** KXF-01, cluster C2 (#4-#7, DEMO-1A read-only proof and reconciliation): they fail because the origin/main reflog is 0 bytes; DI-28-SUITE-01 says it cannot be recreated without fabrication. The other repair is changing the tests' assertions or rebuilding a docs/demo1a reconciliation record under a supersession record. What does v6.2 do?

- `Keep, re-ruled (Recommended)` -- "No change; the four stay expected, re-ruled with the cause recorded (no reflog fabrication)."
- `Supersede and re-pin` -- "Authorizes a supersession record plus changed assertions in tests/test_demo1a_readonly_proof.py and a rebuilt docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json; expected set loses #4-#7 (count change authorized)."

**Option selected (verbatim):** "Keep, re-ruled (Recommended)"

## D53-03 -- C3 #8-#9

**Question as asked:** KXF-01, cluster C3 (#8, #9, governance fence-mask): fenced headings at 14-14-SUMMARY.md:118 and :124 trip the Phase 14 checkpoint mask test, and #9 (the mutation harness) fails only because it names #8. The fix sits in tests/ (the mask or check in tests/test_governance_coverage_phase_fourteen_checkpoint.py); the completed phase's SUMMARY stays byte-unchanged. What does v6.2 do?

- `Fix the mask test (Recommended)` -- "Authorizes changing the mask/check in that test file so those two fenced headings are handled, with a RED/GREEN proof that a real hidden heading is still caught; expected set loses #8 and #9 (count change authorized)."
- `Keep, re-ruled` -- "No change; #8 and #9 stay expected, re-ruled with the cause recorded."

**Option selected (verbatim):** "Fix the mask test (Recommended)"

## D53-04 -- C4 #10-#11

**Question as asked:** KXF-01, cluster C4 (#10, #11, DEMO-0 terminal determinism): two seeded subprocess builds exceed the test's 180 s timeout (tests/test_demo0_terminal_determinism.py:33); the measured build took 333.37 s. Fixes: raise the timeout (adds minutes to the shard holding it) or reduce the build cost in src/hayes_verify/demo0_summary.py. What does v6.2 do?

- `Raise the timeout (Recommended)` -- "Authorizes changing only the timeout constant at :33 to a value measured in the phase (about 1.5x the measured build), with the shard runtime re-measured; expected set loses #10 and #11 (count change authorized)."
- `Reduce the build cost` -- "Authorizes a src/ change to demo0_summary.py to speed the build, behaviour unchanged and proven; expected set loses #10 and #11 if it lands under 180 s."
- `Keep, re-ruled` -- "No change; #10 and #11 stay expected."

**Option selected (verbatim):** "Raise the timeout (Recommended)"

## D53-05 -- C5 #12-#13

**Question as asked:** KXF-01, cluster C5 (#12, #13, DEMO-0 summary provenance): they compare the committed generated/demo/demo_0_summary.json with the LIVE sibling EMS checkout's identity (ems_commit), which moves whenever the other EMS session commits (it moved again during the v6.1 suite). Fix paths: the EMS tree or generated/ (both always forbidden), or the test itself (e.g. compare against the recorded provenance rather than live EMS). What does v6.2 do?

- `Keep, re-ruled (Recommended)` -- "No change; #12 and #13 stay expected, re-ruled with the live-EMS cause recorded."
- `Decouple from live EMS` -- "Authorizes changing tests/test_demo0_summary.py so it checks the committed summary's internal provenance consistency without reading the live EMS HEAD, with a RED/GREEN proof that a stale value is still detected; expected set loses #12 and #13 (count change authorized)."

**Option selected (verbatim):** "Keep, re-ruled (Recommended)"

## D53-06 -- WR2 helper

**Question as asked:** KWR-02 sub-fork (Q10 'Keep both, prove each'): proving each seal check load-bearing in memory may need lifting a small helper in src/hayes_verify/run_service_entry.py (e.g. so one check can be disarmed in a test), which can add a module-level name the crash-matrix call-site/module-name lists track. What is authorized?

- `Tests only first (Recommended)` -- "Prove both checks with in-memory monkeypatching in tests/ and no src/ change; if that proves impossible, stop and ask before any src/ edit."
- `Allow one src helper` -- "Authorizes lifting exactly one private helper in run_service_entry.py, behaviour-preserving, and updating the crash-matrix name lists to include it."

**Option selected (verbatim):** "Tests only first (Recommended)"

**Provenance (all six):** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-11-17; not relayed through any subagent.

## Claude's Discretion

- Plan count/order; how the 9-id expected set is represented in code; the measured timeout value.

## Deferred Ideas

- Fixing #1-#7, #12, #13.
