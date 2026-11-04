# Phase 46 -- execution rulings

Rulings given by the developer during `/gsd-execute-phase 46`, at the orchestrator's own
AskUserQuestion in the main session. Each question and selection is recorded verbatim. Nothing here
is an agent's ruling.

## R46-04 -- ACCEPT_WHY condition versus the 46-02 tests (S12 stop in 46-03)

**Trigger:** the 46-03 executor stopped under S12 before any edit (HEAD 75427a7917, 0 commits). Task
1 enforces CONDITIONAL_ITEMS in `apply_answers` and `record_problems`; the 46-02 tests in
`tests/test_v6_closing_gate.py` (L494-546) apply ACCEPT_WHY alone and assert `record_problems == []`.
The orchestrator confirmed the lines before asking.

**Question as asked:** "Plan 46-03 stopped under S12 before making any edit. Its Task 1 says ACCEPT_WHY must be refused by apply_answers and flagged by record_problems unless ACCEPT is 'Do not accept'. But 46-02's committed tests (test_v6_closing_gate.py L494-546) apply ACCEPT_WHY on its own and assert record_problems == []. Five inputs conflict (I checked the lines). How should 46-03 proceed?"

**Options offered, in order:** "Amend 46-02 inputs (Recommended)"; "Enforce in gate_problems only"; "Stop the phase here"

**Option selected (verbatim):** "Amend 46-02 inputs (Recommended)"

**Provenance:** the orchestrator's own AskUserQuestion, 2026-11-01. The "(Recommended)" mark was the
orchestrator's.

## R46-05 -- ruled_value for the multi-select NEXT item

**Question as asked:** "NEXT can hold several answers, but ruled_value returns a single string. The 46-03 executor proposes: ruled_value(NEXT) is NOT_RULED when the NEXT/NEXT_NONE pair is contradictory or NEXT is unanswered; otherwise it is the mapped values joined by '; ', with a new ruled_multi_value returning them as a tuple. The plan does not specify this. Use that reading?"

**Options offered, in order:** "Use that reading"; "Tuple only"

**Option selected (verbatim):** "Use that reading"

**Provenance:** the orchestrator's own AskUserQuestion, 2026-11-01.

## R46-06 -- disposition of the round-1 Warnings (46-REVIEW.md, 2c64686256)

**Question as asked:** "Code review round 1 of Phase 46 (46-REVIEW.md, committed 2c64686256) found 2 Critical, 7 Warning and 6 Info. The 2 Criticals are fixed before the freeze commit K regardless (plan rule). CR46-01: a code-built or wrongly dated record passes gate_problems. CR46-02: lines before a ruled item's ruling heading are never checked. What should happen with the 7 Warnings (WR46-01..07: skeleton overwrite, SC3 vacuous if K = opening commit, gate-block texts not swept for assessment words, no whole-packet assessment sweep, 4 ways around the number sweep, gate/py recomputation not independent, agent-written quotes exempt from sweeps)?"

**Options offered, in order:** "Fix all 7 (Recommended)"; "Fix Criticals only"; "Let me pick per item"

**Option selected (verbatim):** "Fix all 7 (Recommended)"

**Provenance:** the orchestrator's own AskUserQuestion, 2026-11-01. The "(Recommended)" mark was the
orchestrator's.

## R46-07 -- disposition of the round-1 Info items

**Question as asked:** "What should happen with the 6 Info items (IN46-01..06)? IN46-01, the stale estimate rows, is refreshed by 46-07 in any case."

**Options offered, in order:** "Fix cheap ones too"; "Leave as disclosed"

**Option selected (verbatim):** "Fix cheap ones too"

**Provenance:** the orchestrator's own AskUserQuestion, 2026-11-01.

## R46-08 -- disposition of the round-2 Warnings (46-REVIEW-R2.md, cb088f279a)

**Question as asked:** "Review round 2 (46-REVIEW-R2.md, cb088f279a) confirmed every round-1 failure scenario closed. It found 1 Critical, which is fixed before K regardless. CR46R2-01: the packet binds to the last-touch commit of 51 paths, so every gate fix leaves the packet test red, and after K the packet test and the frozen-surface test cannot both pass. Suggested fix: cite blob ids, evaluated at K. It also found 4 Warnings. WR46R2-01: the FIG-command test runs command strings from the committed packet before checking them against the generator. WR46R2-02: four remaining ways around the number sweep. WR46R2-03: the record half of the K check has no negative control. WR46R2-04: the present-set regex accepts prose. What should happen with the 4 Warnings?"

**Options offered, in order:** "Fix all 4 (Recommended)"; "Fix Critical only"; "Let me pick per item"

**Option selected (verbatim):** "Fix all 4 (Recommended)"

**Provenance:** the orchestrator's own AskUserQuestion, 2026-11-01. The "(Recommended)" mark was the
orchestrator's.

## R46-09 -- disposition of the round-2 Info items

**Question as asked:** "What should happen with the 6 round-2 Info items? IN46R2-01: one date edit lets a rehearsed record pass. IN46R2-02: the ruling heading line and whitespace-only lines are not compared. IN46R2-03: write_skeleton raises the wrong error type on a non-UTF-8 file. IN46R2-04: the re-executed blob shares its g38 helper with the module it checks. IN46R2-05: the IN46-04 cost estimate is overstated. IN46R2-06: the estimate rows are stale; 46-07 refreshes them."

**Options offered, in order:** "Fix cheap ones too"; "Leave as disclosed"

**Option selected (verbatim):** "Fix cheap ones too"

**Provenance:** the orchestrator's own AskUserQuestion, 2026-11-01.

## R46-10 -- disposition of the round-3 Warnings (46-REVIEW-R3.md, 7b6a871ef7)

**Question as asked:** "Review round 3 (46-REVIEW-R3.md, 7b6a871ef7) found 1 Critical, which is fixed before K regardless. CR46R3-01: test_the_frozen_record_branch_is_load_bearing uses HEAD as K, so it fails as soon as your ruling R is committed (reproduced in a scratch clone: 1 failed after R). It also found 4 Warnings. WR46R3-01: 46-08 Task 1 step 2's `git diff --quiet -- src tests ...` exits 1 today, because tests/demo3_run_request_draft.py must stay ` M` under S13. The fix is a pathspec exclusion in 46-08-PLAN.md plus a separate ` M` check. WR46R3-02: after K, any byte change to the four run_service_* modules or v6_closing_gate.py turns the packet tests red permanently, so the next milestone's first src edit forces a Phase 46 test change. The fix is to evaluate from `git archive K` in a subprocess, or record it as debt. WR46R3-03: a `::` node-id suffix carries digits past the number sweep. WR46R3-04: the ruling-claim pattern misses 'has accepted', the passive 'accepted by the developer', and 'chose'. What should happen with the 4 Warnings?"

**Options offered, in order:** "Fix all 4 (Recommended)"; "Fix 3, carry WR46R3-02 as debt"; "Fix Critical only"; "Let me pick per item"

**Option selected (verbatim):** "Fix all 4 (Recommended)"

**Provenance:** the orchestrator's own AskUserQuestion, 2026-11-02. The "(Recommended)" mark was the
orchestrator's.

## R46-11 -- disposition of the round-3 Info items

**Question as asked:** "What should happen with the 5 round-3 Info items? IN46R3-01: the digit sweep misses fullwidth and spelled-out numbers. IN46R3-02: blob_at uses `git show rev:path` and fails under long paths; switch to cat-file. IN46R3-03: no test compares the packet and record on disk with their committed copies. IN46R3-04: before K, a directory id is built from the index, so a new unstaged file makes the commit red. IN46R3-05: an agent committing a record in the planned shape passes every test; only the blocking checkpoint controls who answered (disclosure, no code fix)."

**Options offered, in order:** "Fix cheap ones too"; "Leave as disclosed"

**Option selected (verbatim):** "Fix cheap ones too"

**Provenance:** the orchestrator's own AskUserQuestion, 2026-11-02.

## R46-12 -- disposition of the round-4 Warnings (46-REVIEW-R4.md, c49791f2d3)

**Question as asked:** "Review round 4 (46-REVIEW-R4.md, c49791f2d3) found 1 Critical, which is fixed before K regardless. CR46R4-01: if you decline to be asked at the 46-08 checkpoint, the new ruled-HEAD rehearsal test goes red at the first commit after the ledger commit and stays red (reproduced: 1 failed). Fix: plant R only on L, plus a decline-path rehearsal. It also found 2 Warnings. WR46R4-01: after K, a change to a value the packet cites (not just bytes, e.g. a new refusal code in run_service_*) still turns 3 packet tests red for good, because the tests' independent cross-checks read the live modules. Fix: read those from K's tree too, or carry it as stated debt in the packet. WR46R4-02: the ruling-claim sweep still misses "The developer's ruling is ...", a comma or 3 words between subject and verb, a missing "the", "signed off" and "opted for". A sentence-scoped pattern is proposed (0 matches on the packet and all 152 pinned texts). What should happen with the 2 Warnings?"

**Options offered, in order:** "Fix both (Recommended)"; "Fix 02, carry 01 as debt"; "Fix Critical only"

**Option selected (verbatim):** "Fix both (Recommended)"

**Provenance:** the orchestrator's own AskUserQuestion, 2026-11-02. The "(Recommended)" mark was the
orchestrator's.

## R46-13 -- disposition of the round-4 Info items

**Question as asked:** "What should happen with the 5 round-4 Info items? IN46R4-01: invented ids (FIXED-13, v13.14) and non-decimal numerals (circled, superscript, Roman) pass the number sweep. IN46R4-02: frozen_report and write_frozen_tree accept HEAD or a short id and cache it (no caller does this today). IN46R4-03: cwd=tree fails closed (WinError 267) on a long temp root. IN46R4-04: the frozen subprocess runs outside the netblock; measured, it loads no socket, ssl or http module. IN46R4-05: the IN46R3-04 staging order is only in a docstring; the 46-07-PLAN.md:53 fix-commit rule is not amended."

**Options offered, in order:** "Fix cheap ones too"; "Leave as disclosed"

**Option selected (verbatim):** "Fix cheap ones too"

**Provenance:** the orchestrator's own AskUserQuestion, 2026-11-02.

## R46-14 -- disposition of the round-5 Warnings (46-REVIEW-R5.md, 41ed50b38a)

**Question as asked:** "Review round 5 (46-REVIEW-R5.md, 41ed50b38a) found 0 Critical: no 46-07 or 46-08 step fails in any rehearsed state, decline included, and every bad record is still refused. It found 2 Warnings. WR46R5-01: the round-4 fix-up test still builds its value from the live code plus one, so after K a later commit that removes a refusal code turns test_the_k_route_is_load_bearing red permanently (reproduced: 1 failed). Fix: build it from K's value. WR46R5-02: the adapted ruling-claim pattern is narrower than round 3's (misses an all-capitals claim, a claim broken across a line, and a '.' inside the sentence); a candidate pattern catches all with 0 matches on the packet and 152 pinned texts. Any fix is new code, so the plan rule (last round before 46-07 has 0 Critical) means a short round 6 must follow it. What should happen with the 2 Warnings?"

**Options offered, in order:** "Fix both, then round 6 (Recommended)"; "Carry both as debt, go to 46-07"; "Fix WR46R5-01 only, then round 6"

**Option selected (verbatim):** "Fix both, then round 6 (Recommended)"

**Provenance:** the orchestrator's own AskUserQuestion, 2026-11-02. The "(Recommended)" mark was the
orchestrator's.

## R46-15 -- disposition of the round-5 Info items

**Question as asked:** "What should happen with the 4 round-5 Info items? IN46R5-01: one K-tree route fails on a non-ASCII temp path (fix: -X utf8). IN46R5-02: a packet test is red while a cited-module edit is uncommitted; clears on commit. IN46R5-03: 46-07 Task 1 step 2's -k selects 21 of 63 tests, skipping the two K/R rehearsals; step 3 runs the whole file anyway. IN46R5-04: CJK and ASCII Roman numerals pass the number sweep, and the words and invented-id limits are stated in tests but not in the packet. This only applies if a fix round runs."

**Options offered, in order:** "Fix cheap ones too"; "Leave as disclosed"

**Option selected (verbatim):** "Fix cheap ones too"

**Provenance:** the orchestrator's own AskUserQuestion, 2026-11-02.

## R46-16 -- disposition of the round-6 Warnings (46-REVIEW-R6.md, 20018684a0)

**Question as asked:** "Review round 6 (46-REVIEW-R6.md, 20018684a0) found 0 Critical again: every 46-07 and 46-08 state passes in a scratch clone (decline included), and every bad record is still refused. It found 2 Warnings, both the same class as WR46R5-01: after K, an ordinary later code change leaves one Phase 46 test red for good until that test is edited. WR46R6-01: renaming or removing any of 18 cited names (not just STOP_CODES) breaks test_a_later_code_edit_moves_no_k_value. The fix is a 3-line missing-name check in _py_value; measured in memory, 110 passed and the packet bytes are unchanged. WR46R6-02: renaming STATES breaks test_py_and_gate_values_are_bound_to_this_repository. The fix is a test-only plant. Neither affects the gate itself; they affect the next milestone's first rename. Fixing means another fix round plus review round 7 (about 3-4 h). What should happen with the 2 Warnings?"

**Options offered, in order:** "Fix both, then round 7 (Recommended)"; "Carry both as debt, go to 46-07"

**Option selected (verbatim):** "Fix both, then round 7 (Recommended)"

**Provenance:** the orchestrator's own AskUserQuestion, 2026-11-03. The "(Recommended)" mark was the
orchestrator's.

## R46-17 -- disposition of the round-6 Info items

**Question as asked:** "What should happen with the 2 round-6 Info items? IN46R6-01: the ruling-claim sweep still misses noun forms ('decision', 'choice', 'approval', 'sign-off'), the plural 'developers', a soft hyphen or U+02BC apostrophe, and a semicolon break, and the packet states no limits for this sweep. IN46R6-02: NUMBER_SWEEP_LIMITS mentions 'a token shaped like a listed id' but the packet lists no shapes; 7 shapes pass (a date, 'Phase 13', v13.14, hex, T-13-14, AB13-14, CR13R14-01). Only applies if a fix round runs."

**Options offered, in order:** "State the limits only"; "Fix cheap ones too"; "Leave as disclosed"

**Option selected (verbatim):** "State the limits only"

**Provenance:** the orchestrator's own AskUserQuestion, 2026-11-03.

## R46-18 -- disposition of the round-7 Warnings (46-REVIEW-R7.md, 728a5bc78f)

**Question as asked:** "Review round 7 (46-REVIEW-R7.md, 728a5bc78f) found 0 Critical for the third round in a row: every 46-07 and 46-08 state passes in a scratch clone (renames and decline included), and every bad record is still refused. Its 2 Warnings are only about the accuracy of the two limit statements added to the packet in round 6, not about any value, record or ruling. WR46R7-01: NUMBER_SWEEP_LIMITS uses 'N for a digit', which understates multi-digit shapes (Phase 13, v13.145, R13-14 ...); its review-id shape is wrong; and the heading shapes are not mentioned. WR46R7-02: CLAIM_SWEEP_LIMITS omits measured misses: another subject ('You accepted'), long gaps, the verb before the developer, a full stop between them, and other look-alike or invisible characters. Fixing means rewording two packet sentences (no matching code), which needs a fix round plus review round 8 (about 3-4 h). The alternative is to proceed and let the packet carry the limits as now worded, with R7 listing what they omit. What should happen with the 2 Warnings?"

**Options offered, in order:** "Reword both, then round 8 (Recommended)"; "Proceed to 46-07 now"

**Option selected (verbatim):** "Reword both, then round 8 (Recommended)"

**Provenance:** the orchestrator's own AskUserQuestion, 2026-11-03. The "(Recommended)" mark was the
orchestrator's.

## R46-19 -- disposition of the round-7 Info items

**Question as asked:** "What should happen with the 2 round-7 Info items? IN46R7-01: from K on, _bound_plant hides a shadowing lifecycle module (the T-1-28 case); no packet value is affected because values come from K's tree; the fix is a docstring statement. IN46R7-02: from K on, an uncommitted edit of tests/v6_closing_gate.py still turns the binding test red until committed (fails closed). Only applies if a fix round runs."

**Options offered, in order:** "State both as limits"; "Leave as disclosed"

**Option selected (verbatim):** "State both as limits"

**Provenance:** the orchestrator's own AskUserQuestion, 2026-11-03.

## R46-20 -- disposition of the round-8 Warning (46-REVIEW-R8.md, c4cf89e50a)

**Question as asked:** "Review round 8 (46-REVIEW-R8.md, c4cf89e50a) found 0 Critical, the fourth round in a row. Its full clone test ran all 22 rows with no host failures: every 46-07 and 46-08 state passes, and all 6 bad records are refused. It found 1 Warning. WR46R8-01: two clauses of the packet's ruling-claim limit sentence say the sweep misses things it actually catches: a full stop directly followed by a word, and a look-alike character in a word other than developer, the verb, ruling or by. So the packet understates the sweep; nothing it says is weaker than the code. The fix is to qualify both clauses and add a 'caught' control test beside each, all text and test changes. That needs a fix round plus a round 9. A text-only round 9 with no clone run takes about 1-2 h; a full one with the clone run takes about 5 h. What should happen with WR46R8-01?"

**Options offered, in order:** "Fix, light round 9 (Recommended)"; "Fix, full round 9"; "Proceed to 46-07 now"

**Option selected (verbatim):** "Fix, light round 9 (Recommended)"

**Provenance:** the orchestrator's own AskUserQuestion, 2026-11-03. The "(Recommended)" mark was the
orchestrator's.

## R46-21 -- disposition of the round-8 Info items

**Question as asked:** "What should happen with the 3 round-8 Info items? IN46R8-01: the width tests check numeric widths but not letter classes or case; 5 in-memory widenings of ID_SHAPES stay green (fix: add 6 past-the-bound probe tokens). IN46R8-02: the review-id clause holds only up to round nine; CR46R10-01 is already skipped by the regex, so the clause becomes false from round ten, and no test re-checks it. IN46R8-03: _width_problems runs git about 60 times per run for no reason, an extra way for host memory pressure to turn the test red (fix: pass an empty References). These apply only if a fix round runs."

**Options offered, in order:** "Fix all three"; "Fix IN46R8-03 only"; "Leave as disclosed"

**Option selected (verbatim):** "Fix all three"

**Provenance:** the orchestrator's own AskUserQuestion, 2026-11-03.

## R46-22 -- disposition of the round-9 Info items (46-REVIEW-R9.md, 7e7d57ffb9)

**Question as asked:** "Review round 9, a light review (46-REVIEW-R9.md, 7e7d57ffb9), found 0 Critical and 0 Warning. All four round-8 findings are closed, both v6 test files pass (50 + 63), and the K/R logic is untouched. It found 3 Info items, all about how complete the test probes are, none about a packet value, record or ruling. IN46R9-01: two claim-limit clauses leave out further safe-side cases, which 'among others' already covers. IN46R9-02: the look-alike caught controls put the character in 'service', after the matched span, so a mutant that limits the sentence gap to ASCII stays green; the fix is to move it into the gap and add that disarm leg. IN46R9-03: seven more letter-class or case widenings of ID_SHAPES stay green; the fix is seven more probe tokens. Fixing means another fix round plus a light round 10 (about 2-3 h). What should happen with the 3 Info items?"

**Options offered, in order:** "Leave as disclosed, go to 46-07 (Recommended)"; "Fix IN46R9-02 and -03, light round 10"; "Fix all three, light round 10"

**Option selected (verbatim):** "Leave as disclosed, go to 46-07 (Recommended)"

**Provenance:** the orchestrator's own AskUserQuestion, 2026-11-03. The "(Recommended)" mark was the
orchestrator's.
