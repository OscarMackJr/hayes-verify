# Phase 67 -- execution-time rulings (developer, via the orchestrator's own AskUserQuestion)

Recorded by the orchestrator during /gsd-execute-phase 67 on 2026-11-29. Each entry gives the question
as asked, the options offered in order, and the selection verbatim. Agent text rules nothing here.

## X67-01 -- tracking commit between PLANS_COMMIT and C67-S (asked before the 67-01 dispatch)

**Question (verbatim):** "67-01's STOP rule says its seam commit (C67-S) must be the first commit after PLANS_COMMIT 89b2ffca2d, and its pre-check expects `git log PLANS_COMMIT..HEAD` to print 0. But the planning session's tracking commit a90b71c574 (STATE.md + ROADMAP.md only, written by hand) already sits after it, so the check prints 1 and the post-commit count would be 2, not 1. Every other pre-registered fact matches. How should 67-01 proceed?"

**Options offered, in order:** `Proceed, disclose (Recommended)`; `Stop the phase`.

**Selected (verbatim):** "Proceed, disclose (Recommended)" -- "Dispatch 67-01 stating a90b71c574 as the one known tracking-only commit between PLANS_COMMIT and C67-S (expected counts 1 before, 2 after; the executor asserts a90b71c574 touches only STATE.md/ROADMAP.md). Disclosed as a deviation in 67-01-SUMMARY. No plan edit."

## X67-02 -- pre-existing modified path in the end-of-plan delta check (asked after 67-01 Task 1, C67-S fad346c69f)

**Question (verbatim):** "One rule in 67 § Common says `git diff --name-only HEAD -- src tests schemas docs` must be empty at the end of every plan. Right now it prints `tests/demo3_run_request_draft.py`. That file was already modified in your worktree before Phase 67 started: it's in the conversation-start git status and on line 9 of 67-01's porcelain-before snapshot, and its last commit is 1ff4c65722. 67-01 never touched it (porcelain before and after are identical). 67-01 stopped after its seam commit fad346c69f, with the SUMMARY drafted but not committed. How should this check be read for 67-01 and every later Phase 67 plan?"

**Options offered, in order:** `Exempt this path, all plans (Recommended)`; `Exempt for 67-01 only`; `Stop the phase`.

**Selected (verbatim):** "Exempt this path, all plans (Recommended)" -- "For 67-01..67-12, the check passes if its only output is the pre-existing ` M tests/demo3_run_request_draft.py`, and only while that file's porcelain line is unchanged (PORC_SAME). Any other path is still a STOP. Each SUMMARY records this as a disclosed deviation. 67-01's SUMMARY gets committed and the phase continues."

## X67-03 -- the 900 s run limit in 67-02 (asked after the 67-02 STOP: G4 moved run 971 s, on battery)

**Question (verbatim):** "67-02 stopped. The crash-matrix run with the constants moved (G4) took 971 s, and the plan's STOP limit is 900 s. Its control run took 896 s. The suite estimate for that file is 264 s, so both runs were about 3.4x slower. The laptop is on battery right now (PowerOnline False). Nothing is committed yet. G1-G3 and both G4 runs are already measured in scratch. Still to run: G4's third run (run-id plugin), G5, and the harness. How should 67-02 continue?"

**Options offered, in order:** `Plug in, resume (Recommended)`; `Raise limit for G4 only`; `Re-run G4 from scratch`; `Stop the phase`.

**Selected (verbatim):** "Plug in, resume (Recommended)" -- "Keep the 900 s limit. You connect mains power. The same executor resumes and keeps the measurements it has (the 971 s run is disclosed, and its outcomes stand as measured). It finishes G4-runid, G5 and the harness, each still held to 900 s."

## X67-04 -- classification of 12 resume red nodes outside the RESEARCH § 6.3 named families (67-02)

**Question (verbatim):** "This is a classification call in 67-02. In `tests/test_run_service_resume.py`, 12 red nodes with the constants moved fall outside the five function families that RESEARCH § 6.3 names for that file. One is `test_a_blocked_resume_is_final_and_its_duplicate_returns_30`. Overall, 39 nodes in the file were measured red against research's 36. § 6.3's resume entry describes the file as a whole ("red mainly from the RUN_ID literal at :79"). The executor classed these 12 as DERIVED on that file-level reading. A strict reading makes them UNLISTED, and any UNLISTED node is a STOP before 67-03. Which reading applies?"

**Options offered, in order:** `DERIVED, file-level (Recommended)`; `UNLISTED, stop`.

**Selected (verbatim):** "DERIVED, file-level (Recommended)" -- "Accept the executor's reading. The 12 nodes are recorded with `basis=6.3-resume-file-level-outside-the-named-families`. The count gap is recorded as `DIVERGES_FROM_RESEARCH resume research 36 measured 39`. No STOP."
