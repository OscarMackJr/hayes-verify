# Phase 59 -- execution rulings (2026-11-21)

## What this record is

After the six Phase 59 plans ran, the code review `59-REVIEW.md` (committed alone at 0f69800767) reported 0 Critical, 9
Warning (WR59-01..09) and 10 Info (IN59-01..10). Before asking, the orchestrator reproduced WR59-02, WR59-03 and WR59-06
with the reviewer's in-memory probe, `scratchpad/rev59/probe_dispatch.py`:

- **WR59-02:** a seventh permission line is ignored (`P1 seventh line: []`).
- **WR59-03:** a `docs/ems_v2/../../src/...` path passes D4 (`P2 dot-dot path ... D4: []`).
- **WR59-06:** with sub-rules removed from D2, D4, D5 and D7, the self-test still prints `SELF-TEST 18/18`.

**Relay path.** The question was asked through the orchestrator's own `AskUserQuestion` in the main session on
2026-11-21, alone, `multiSelect` false. No subagent sat between the question and its answer. The option marked
"(Recommended)" was the orchestrator's recommendation. This file records it verbatim and is committed alone.

---

## R59E-01 -- The review findings

**Question as asked:** R59E-01: the Phase 59 code review (59-REVIEW.md, 0f69800767) found 0 Critical, 9 Warning and 10 Info. Nothing passes wrongly on today's committed state; these are gaps in what the checks would catch later. Warnings WR59-01..05 and 08..09 are fail-open paths. The worst, WR59-03: a plan listing `docs/ems_v2/../../src/...` passes D4, which I reproduced. WR59-06 and 07 are self-tests that prove less than they claim: the dispatch self-test still reads 18/18 with parts of D2, D4, D5 and D7 removed, which I also reproduced. Phases 60 and 61 rely on these checks. How should the findings be handled?

**Options offered, in order:**

- `Gap-close all 9 warnings (Recommended)` -- "A gap plan, 59-07, fixes WR59-01..09 additively in the three .py.txt checks and the two test files, using the same in-memory legs. It adds sub-rule mutants so that each sub-check is shown to matter. Then one re-review, to a new file 59-REVIEW-R2.md. The Info items stay as information."
- `Fail-open only, no re-review` -- "Fix WR59-01..05, 08 and 09 in 59-07. Carry the self-test strength gaps (WR59-06/07) and every Info item as known debt. No second review."
- `Carry everything` -- "Close Phase 59 as is. All 19 findings go to the milestone audit as known gaps."

**Option selected (verbatim):** "Gap-close all 9 warnings (Recommended)"

**Free-text notes (verbatim):** none

## Scope as read by the orchestrator, stated so it can be corrected

- **The gap plan.** 59-07 has `gap_closure: true` and fixes WR59-01..09 additively. It edits only:
  - the three committed checks (`59-DISPATCH-CHECK.py.txt`, `59-COPY-PRECHECK.py.txt`, `59-EREG-COMPARE.py.txt`);
  - the two v6.4 tests (`tests/test_ems_v2_verify_record.py`, `tests/test_ems_v2_pin_copy.py`).

  Both test paths are Q9 paths. No manifest row changes, because no new test file is added.
- **What the fixes add.** Sub-rule mutants are added so each sub-check is shown to matter. They stay in memory, armed
  then disarmed then restored.
- **After the fixes.** There is one re-review, written to a new file `59-REVIEW-R2.md` with a distinct ID prefix, so
  59-REVIEW.md is never overwritten. IN59-01..10 stay as information unless a fix touches them.
- **What does not change.** No existing assertion that a finding does not name is changed. Any forced change to one goes
  to the developer.

---

## R59E-02 -- P4a in the 59-07 RED evidence

Asked through the orchestrator's own `AskUserQuestion` in the main session on 2026-11-21, alone, `multiSelect` false. Before asking, the orchestrator re-read `$SCRATCH/59-07-red-dispatch.txt` (BEFORE P4a CAUGHT; every other BEFORE line NOT_CAUGHT; every AFTER line CAUGHT) and re-ran the C1 self-test (`SELF-TEST 89/89`).

**Question as asked:** R59E-02: segment E1 of gap plan 59-07 is committed (C1 629263298b; dispatch self-test 89/89, PROBLEMS 0 at HEAD and at all five historical ends). But the Task 2 verify stops at RED_P4a. The plan pre-registered that the reviewer's probe P4a (Q9 matching forced true) would be NOT_CAUGHT before the fix. Measured, the old check already caught it: mutant m11 fails, SELF-TEST 17/18. The reviewer's own probe output said the same: 'P4a q9_match->True: (1, SELF-TEST 17/18)'. So the expectation was the planner's error, not a gap in the check. The other ten probes went from NOT_CAUGHT before to CAUGHT after. As information, the executor split P4a: its D4 half alone was NOT_CAUGHT before and is CAUGHT after (by s30). How should this be recorded?

**Options offered, in order:**

- `Record as measured, go on (Recommended)` -- "The 59-07 SUMMARY records P4a as 'BEFORE CAUGHT (m11), AFTER CAUGHT', states that the pre-registered expectation was wrong, and notes the D4-only split. Segment E2 then continues from C1. The plan, the probe and the verify are not edited."
- `Add a D4-only P4a, then go on` -- "Also add the D4-only half of P4a to the committed RED evidence as P4a-d4 (NOT_CAUGHT before, CAUGHT after), recorded in the SUMMARY, then continue with E2."
- `Stop here` -- "Stop 59-07 after C1 and decide later."

**Option selected (verbatim):** "Record as measured, go on (Recommended)"

**Free-text notes (verbatim):** none

**Scope as read by the orchestrator.** The Task 2 verify's RED_P4a stop is closed by this ruling only for P4a. Every other part of the Task 2 verify must still pass as written. The orchestrator runs the Task 2 verify with the P4a check alone set aside, and records that run in the 59-07 SUMMARY.

---

## R59E-03 -- The multi-line comparison clause under CRLF stdout

Asked through the orchestrator's own `AskUserQuestion` in the main session on 2026-11-21, alone, `multiSelect` false.
Before asking, the orchestrator measured `$SCRATCH/59-07-e-real.txt` with `od -c`: it holds
`UNCOMPARED C PASSED=33\r\nRUNS A B\r\nCHANGES 0\r\n`. `tr -d '\r'` makes it equal the expected three lines
(`EQUAL_MODULO_CR`). The 59-06 phase-end output `59-06-cmp-final.txt` has the same CRLF bytes, and both C2 and C3
self-tests re-ran clean, at 25/25 and 24/24.

**When this was committed.** This section was committed alone after the 59-07 SUMMARY, not at the moment of the ruling.
A commit between C3 and C4 would have broken the E3 verify's `C4^ = C3` check.

**Question as asked:** R59E-03: segment E2 of 59-07 is committed. C2 8054ae9718 is the copy precheck, self-test 25/25. C3 e84c75c5b5 is the comparison script, self-test 24/24. The copy precheck prints PROBLEMS 0 on the copy, and the comparison gives CHANGES 0 against the baseline. The RED probes all went from NOT_CAUGHT before to CAUGHT after. But the Task 3 verify stops at one clause, which compares the comparison script's three output lines with a multi-line printf. Python on Windows writes CRLF to stdout, so the CRs inside the lines never match. I measured it with od: with the CRs stripped, the output equals the expected lines exactly. The pre-fix script and the 59-06 phase-end output have the same CRLF bytes. Every other clause passes, both those before the stop and those after it. Task 6's verify has the identical clause. How should this be handled?

**Options offered, in order:**

- `Compare with CRs stripped (Recommended)` -- "Run that one clause in Task 3 and in Task 6 as `tr -d '\r' < <file>`, then compare it with the same printf text. Nothing else in either verify changes. Both substitutions are saved and diffed in SCRATCH and recorded in the 59-07 SUMMARY. E3 then continues from C3."
- `Record as measured only` -- "Do not run a substituted clause. The SUMMARY records the stop and the CR-stripped equality as measured, and E3 continues."
- `Stop here` -- "Stop 59-07 after C3 and decide later."

**Option selected (verbatim):** "Compare with CRs stripped (Recommended)"

**Free-text notes (verbatim):** none

**As applied.** For Task 3, `59-07-t3-verify-r59e03.sh` is the R59E-02 one-liner with that single clause substituted.

- The diff is in `59-07-t3-verify-r59e03-diff.txt`.
- It printed `TASK3_OK`.
- A first substitution attempt wrote a raw CR byte instead of the two-character escape `\r`. Git Bash ignores CR bytes in a script, so the clause ran as `tr -d ''` and still failed. It was regenerated with the escape.

Correction, by the orchestrator after the answer: the question said Task 6's verify had the identical clause. It does not. Task 6's one multi-line printf builds the sorted path list from git's own LF output, not from Python's stdout. Task 6's verify therefore ran without any R59E-03 substitution. Its only substitution was the R59E-02-caused seventh expected path, `59-RULINGS-EXECUTE.md`, and it printed `TASK6_OK` (59-07-SUMMARY.md, C6 4fbe1634ee).

---

## R59E-04 -- The round-2 review findings

Asked through the orchestrator's own `AskUserQuestion` in the main session on 2026-11-21, alone, `multiSelect` false. Before asking, the orchestrator reproduced WR59R2-04 with the reviewer's `scratchpad/rev59r2/probe_d1rev_r2.py`. It printed `mutant (rulings read at HEAD) self-test: 0 SELF-TEST 89/89` and `mutant --end 4bb17d43 D1 problems: []`.

**Question as asked:** R59E-04: the round-2 review (59-REVIEW-R2.md, 6c360c1c9d) found 0 Critical, 5 Warning and 6 Info. Of round 1's nine warnings, 7 are closed and WR59-04 and WR59-08 are partly closed. Every real-tree gate holds. None of the new warnings lets today's committed state pass wrongly; each needs a future file or record to exploit it. They are: WR59R2-01, a 60-RULINGS-PLAN.md holding '## Task 1' or '<TASK>' escapes the permitted-paths check; WR59R2-02, a path can be listed in a plan after it was added; WR59R2-03, the comparison script doesn't enforce which runs are compared; WR59R2-04, the D1.rev check can never fire, so two threat rows name an inert check, which CLAUDE.md forbids (I reproduced it: 89/89 still with the rulings read at HEAD); WR59R2-05, near-variant duplicate keys pass. Phases 60 and 61 rely on these checks. What next?

**Options offered, in order:**

- `Gap-close all 5, no further review (Recommended)` -- "A second gap plan, 59-08, fixes WR59R2-01..05 additively with sub-rule mutants. It is verified by the same gates and the historical-end checks, with no round-3 review: R59E-01 granted one re-review, and this is the R57E-02 precedent. The Info items stay as information."
- `Fix WR59R2-04 only` -- "59-08 fixes only the inert D1.rev check, so no threat row names a check that cannot fire. WR59R2-01..03 and 05 and the Info items are carried to the milestone audit as known gaps."
- `Carry all, close Phase 59` -- "No 59-08. All 11 findings are carried to the milestone audit. The threat rows naming D1.rev are recorded as relying on D1.pin."

**Option selected (verbatim):** "Gap-close all 5, no further review (Recommended)"

**Free-text notes (verbatim):** none

**Scope as read by the orchestrator.** 59-08 is the second gap plan, executor-run, with `gap_closure: true`. It fixes WR59R2-01..05 additively, in the same five files as 59-07. Its gates are 59-07's, plus the dispatch check at 59-07's end commit (fc5c2441bd and 6c360c1c9d). There is no round-3 review. IN59R2-01..06 stay as information.

---

## R59E-05 -- Self-test cases that name real future paths

Asked through the orchestrator's own `AskUserQuestion` in the main session on 2026-11-21, alone, `multiSelect` false. Before asking, the orchestrator ran the committed dispatch self-test in working-tree mode with the untracked 59-08-PLAN.md present. It printed `s66 FAIL armed sids [], expected ['D3.census']` and `SELF-TEST 88/89`. It also listed the census cases s23, s41, s65 and s66-s71 at `59-DISPATCH-CHECK.py.txt:1094-1172`.

**Question as asked:** R59E-05: an existing dispatch self-test case, s66 from 59-07, hard-codes the file name `59-08-PLAN.md` as a plan that does not exist. Ruling R59E-04 names the new gap plan exactly that, so with 59-08 in the tree s66 fails, which I reproduced: SELF-TEST 88/89. The plan freezes every existing case byte-for-byte, so it cannot fix this alone. The same risk lies ahead for s65 and s68-s71, which use a `60-RULINGS-PLAN.md` path that Phase 60 is likely to create, and for s41, which uses a fixed `60.1-inserted/60.1-01-PLAN.md`. How should this be handled?

**Options offered, in order:**

- `Re-target to absent names (Recommended)` -- "59-08 changes only the target path of s66, s41, s65 and s68-s71. Each name is derived at run time so it is guaranteed absent: the first `59-NN` not in `plans`, and phase dirs or rulings files that do not exist at --end. Each case still has the same rule and the same expected problem. Exactly those entries are exempted from the frozen-table check and recorded as a ruled change. 99/99 is re-measured with 59-08 in the tree."
- `Re-target s66 only` -- "Change only s66, the one broken now. s41, s65 and s68-s71 stay, with the risk carried to Phase 60."
- `Stop; rethink 59-08` -- "Do not dispatch 59-08. Decide later."

**Option selected (verbatim):** "Re-target to absent names (Recommended)"

**Free-text notes (verbatim):** none

---

## R59E-06 and R59E-07 -- Q4's before value, and the guard mask

Asked through the orchestrator's own `AskUserQuestion` in the main session on 2026-11-21, in one call with two questions, `multiSelect` false. They were asked after the 59-08 E1 executor stopped before C1. Its RED output `$SCRATCH/59-08-red-dispatch.txt` read `BEFORE Q4 CAUGHT`, with `INFO Q4 BEFORE self_test(None) rc=1 last='SELF-TEST 88/89'` and `INFO Q4 BEFORE load(4bb17d4313) D1 []`.

**As applied.** In E1, the RED script gained a `BEFORE Q4-D1 NOT_CAUGHT` / `AFTER Q4-D1 CAUGHT` scenario; the original Q4 and INFO lines are kept. The Task 2 verify ran with the one token `Q4` changed to `Q4-D1` in its RED loop (`59-08-t2-verify-r59e06.sh`), and printed `TASK2_OK`. C1 is 64eaa56b6a5a33ad07b6c886703a6b56c157bd72.

**When this was committed.** It was committed alone at the C1->C2 segment boundary, not at the moment of the ruling. A commit before C1 would have broken E1's strict chain check, which requires C1's parent to be PLAN_BASE.

### R59E-06

**Question as asked:** R59E-06: segment E1 of 59-08 stopped before committing; nothing changed, and the tree is back at the plan base. Every measured value matches the plan except one, the 'before the fix' value of RED probe Q4 (D1.rev). The plan counts Q4 as caught before the fix if either the old self-test fails or D1 raises a problem at 4bb17d43. The D1 part shows not caught (D1 []), which matches the reviewer's finding. The old self-test does fail, but only for two unrelated reasons. First, s66 breaks with 59-08 in the tree, which is what R59E-05 fixes. Second, its coverage line reads the edited file in the working tree. So the defined result reads CAUGHT. After the fix, Q4 is caught by D1.rev itself. How should Q4's 'before' be judged?

**Options offered, in order:**

- `Judge Q4 on its D1 part only (Recommended)` -- "Q4's before value is the D1 result at 4bb17d43: D1 [], so NOT_CAUGHT. The SUMMARY records the full measured lines, including the self-test failures and why they are unrelated. The Task 2 verify runs with Q4 judged that way, saved and diffed in SCRATCH. E1 then commits C1."
- `Re-run Q4 at an older commit` -- "Run Q4's 'before' self-test at a commit without 59-08-PLAN.md, with the module file bound to the plan-base bytes. This adds a new measurement procedure, recorded in the SUMMARY."
- `Stop here` -- "Stop 59-08 and decide later."

**Option selected (verbatim):** "Judge Q4 on its D1 part only (Recommended)"

**Free-text notes (verbatim):** none

### R59E-07

**Question as asked:** R59E-07: the E1 executor also masked the seven R59E-05 entries' target paths in the existing-code guard's string-literal survival check. The plan named only the AST-shape comparison. Without the mask, the ruled re-targets always show as lost literals. With it, the guard still catches a changed s66 text, a changed s65 expected set, a changed s23 target and a changed m5, all tested in memory. Is this inside R59E-05's 'exactly those entries are exempted'?

**Options offered, in order:**

- `Yes, within R59E-05 (Recommended)` -- "Accept the mask for literal survival on exactly those seven entries' target argument, recorded in the SUMMARY with the four in-memory controls."
- `No, find another way` -- "Do not mask literal survival. The plan must handle the lost literals another way, which needs a plan change."

**Option selected (verbatim):** "Yes, within R59E-05 (Recommended)"

**Free-text notes (verbatim):** none

---

## R59E-08 -- SC5 gap: the phase-end run of the ten files predates 59-07 and 59-08

Asked through the orchestrator's own `AskUserQuestion` in the main session on 2026-11-21, one question, `multiSelect` false, after the Phase 59 verifier returned gaps_found (4/5, SC5 partial; report uncommitted at the time of asking). Before asking, the orchestrator measured `git diff --name-only 8afa7803ff HEAD` outside `.planning/`: only `tests/test_ems_v2_pin_copy.py` and `tests/test_ems_v2_verify_record.py`.

### R59E-08

**Question as asked:** Phase 59's verifier passed 4 of 5 success criteria. The gap is SC5: the end-of-phase run of the ten EREG-01 regression test files was taken at 8afa7803ff, during 59-06. Plans 59-07 and 59-08 came after that run. Outside .planning/, those two plans changed only tests/test_ems_v2_pin_copy.py and tests/test_ems_v2_verify_record.py. The verifier found that none of the ten files reads either of them, and no ruling covers the stale run. How should SC5 be closed?

**Options offered, in order:**

- `Re-run the ten files (Recommended)` -- "The orchestrator re-runs run A (the ten files) at HEAD in the background, using the 59-06 method, and compares it with the baseline using the 59-EREG-COMPARE script. Any change in outcome comes back to you test by test and is not repaired. The verifier then runs again."
- `Accept the 8afa7803ff run` -- "Record your ruling verbatim: the 59-06 phase-end run stands as SC5's evidence, because what changed after it is not read by the ten files. The verifier then runs again with the ruling cited, and nothing is re-run."

**Option selected (verbatim):** "Re-run the ten files (Recommended)"

**Free-text notes (verbatim):** none
