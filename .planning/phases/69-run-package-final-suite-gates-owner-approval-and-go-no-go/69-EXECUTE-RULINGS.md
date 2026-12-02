# Phase 69 -- execution-time rulings (developer, via the orchestrator's own AskUserQuestion)

Recorded by the orchestrator during /gsd-execute-phase 69 on 2026-12-02. Each entry gives the question
as asked, the options offered in order, and the selection verbatim. Agent text rules nothing here.

## R69-03 -- two HAND sites in tests/test_run_service_terminal.py (asked after the 69-02 STOP, C69-W 1ee398278c, before C69-R)

**Question (verbatim):** "Plan 69-02 has stopped: STOP, HAND site, before C69-R. Only C69-W, the schema producer, was committed. The in-memory probe found that the terminal label moves 59 digest/length sites in 10 files, all on the Phase 69 seam. That part matches the prediction. It also found two literals in tests/test_run_service_terminal.py that no harness producer regenerates. Under the plan, each of them is a STOP that needs its own ruling: (a) line 86 SEALED_RECORD_LENGTH 9862 → 10137, and (b) lines 427-428, `== 47` → 48 in two places, because the record now has 14 fields, so the mutation count grows by one. I checked both lines myself in the file. That file already moves (1 site), so it already gets a per-file DOUT-01 ruling in 69-06. How should these two edits be admitted?"

**Options offered, in order:** `Admit as ruled hand edits (Recommended)`; `Add harness sites in 69-05`; `Pause for replan`.

**Selected (verbatim):** "Admit as ruled hand edits (Recommended)" -- "Record R69-03: both are admitted as HAND lines. 69-PREREG.md lists them with old/new values and expected reds. 69-07 applies them to test_run_service_terminal.py under that file's own per-file 69-06 ruling. No plan text is edited and no harness site is added. The 69-02 executor resumes and writes C69-R from its probe output."

**Scope (only what the question named):** the two sites `tests/test_run_service_terminal.py:86`
(`SEALED_RECORD_LENGTH` 9862 -> 10137) and `tests/test_run_service_terminal.py:427-428` (the two `== 47` literals
-> 48). Any other HAND site or UNCOVERED literal is still a STOP. 69-PREREG.md's `HAND` lines for these two sites
cite R69-03; every other 69-02 check is unchanged.
