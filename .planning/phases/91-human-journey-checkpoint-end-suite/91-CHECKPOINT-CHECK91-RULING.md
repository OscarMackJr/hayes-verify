# Phase 91 CHECK91 fixture ruling

The orchestrator asked this question on 2026-12-18, in the main session, through its own AskUserQuestion call
(multiSelect false), after the 91-04 executor stopped in Task 2 at GREEN (SELF-TEST 126/157, nothing committed, HEAD
6898a77c22). No subagent asked, relayed or answered it. The question and the option labels and descriptions below are
copied verbatim as asked. The selection is copied verbatim as the tool returned it. It covers only the five
self-test fixture lines it names and the sixth diff-audit category for them; it changes no rule body and no other
STOP rule of 91-04.

## R91-C04 -- 91-04 self-test fixture lines (header "CHECK91")

**Question as asked:** R91-C04 (91-04 STOP): CHECK91 was built from CHECK86 with every § Fixed values change applied, but its self-test reads SELF-TEST 126/157 instead of 157/157. The cause is five self-test fixture lines that still hold v7.2 values and are not in the plan's list: :1706 (the "phase": "86" replace), :1907/:1908 (the pass-2 fixture paths, which must equal P2_REL and PASS2_ALLOWED; the plan wrongly called them synthetic paths to keep), :2154 (the 83-WREG-END baseline path), and :2209 (the old baseline sha). Re-pointing just those five lines in memory gave 157/157 with no rule body changed. Writing them to the file makes the diff audit report DIFF_OTHER 5, which is a dispatch STOP. How should 91-04 proceed? (I lean towards the first option: these are test fixtures that mirror the constants that were changed, and every other gate already passes: RED 151/157, DERIVE_OK, CHECK86 untouched. Neither option is marked recommended, because this is a STOP the plan didn't foresee.)

**Options offered, in order:**
- "Re-point the five fixture lines" -- "A fresh executor applies exactly those five edits (:1706 -> "phase": "91", p2_rel -> P2_REL, w_rel -> PH91 + /91-ASSIGNMENT-WEIGHTS-PASS2.json, bl_rel -> BASELINE_REL, sha literal -> WREG_SHA). It adds a sixth diff-audit category, selftest_fixture, that names only those five lines, so DIFF_OTHER must still be 0. Then it re-runs the self-test (157/157), diff and derive, commits CHECK91 alone, and writes a SUMMARY that discloses the deviation. The CHECK91 review round follows."
- "Revise plan 91-04 first" -- "Amend 91-04 § Fixed values to name the five lines, and correct the :1901/:1902 statement. Re-check the plan, then re-dispatch. Slower, but the plan record matches what was done before anything is committed. The untracked CHECK91 stays in place until then."

**Selection (verbatim):** "Re-point the five fixture lines"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent
