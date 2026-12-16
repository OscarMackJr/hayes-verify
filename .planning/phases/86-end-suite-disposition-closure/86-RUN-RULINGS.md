# Phase 86 run-time rulings

Rulings given by the developer during the 86-19 end-suite run, each through the orchestrator's own AskUserQuestion in the main session, recorded verbatim in the order asked.

## R86-E01 -- precheck failure before pass-2 shard-1

**Question as asked:** Phase 86 end-suite run, pass 2, stopped before launching pass-2 shard-1: its precheck printed `CHECK venv 1` / `PRECHECK_FAIL venv` (HEAD = FROZEN_R 3186ef00ca, porcelain 266; nothing was launched; process count now 0). Agent's diagnosis (a recommendation, not a ruling): the extra venv python was the guard hook (`~/.claude/settings.json` runs `.venv/Scripts/python.exe scripts/claude_hooks/guard.py` on every Bash call), fired by a status-check Bash call the orchestrator made in parallel with the launch. Pass 1 (FINDINGS 0) and the pass-2 collect check (PROBLEMS 0) are unaffected. What is to happen?

**Options offered, in order:**
- "Relaunch shard-1 (Recommended)" -- "Run a fresh precheck and, on PRECHECK_OK, launch pass-2 shard-1 as normal, then continue pass 2. The orchestrator makes no other tool call while a launch's precheck runs. The failed precheck stays in 86-prechecks.txt and is disclosed in the run record under this ruling."
- "Stop the run" -- "Nothing further runs. Pass 2 stays incomplete at its collect check; you decide later what follows."

**Selection (verbatim):** "Relaunch shard-1 (Recommended)"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R86-E02 -- D86-04 pass-2 red

**Node:** tests/test_suite_shard_six_tools.py::test_no_estimate_summary_line_carries_a_clock_suffix

**Question as asked:** D86-04 pass-2 red 1 of 2 (Phase 86 end suite, pass 2 at FROZEN_R 3186ef00ca). FINDING: `tests/test_suite_shard_six_tools.py::test_no_estimate_summary_line_carries_a_clock_suffix FAILED, red in no list [P86.red_unregistered]` (shard-6; 83-WREG-END outcome PASSED; E line `AssertionError: vacuous: the estimates file has no entries`). Cause: the pass-2 estimates cut left tests/suite_estimates.json with no entries. Under R86-P2-Q2A (A1) this red is expected to clear once C86-M restores the manifest and tests/suite_estimates.json; the R86-P2-03 confirmation runs its test file on the committed manifest. Not pre-registered, per R86-P2-02. There is no re-run path for a Fix: CHECK86 registers only a pass 2 and there is no third pass. Which ruling?

**Options offered, in order:**
- "Accept" -- "The red stands; it is recorded as accepted by ruling in the run record, and the classification is re-run with the committed rulings."
- "Stop for your free-text decision" -- "Nothing further runs until you state in free text what is to happen; your text is recorded verbatim."

**No re-run path:** There is no re-run path for a Fix: CHECK86 registers only a pass 2 and there is no third pass.

**Selection (verbatim):** "Accept"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R86-E03 -- D86-04 pass-2 red

**Node:** tests/test_suite_shard_six_measurement.py::test_the_record_names_the_measured_commits_and_is_absent_from_them

**Question as asked:** D86-04 pass-2 red 2 of 2 (Phase 86 end suite, pass 2 at FROZEN_R 3186ef00ca). FINDING: `tests/test_suite_shard_six_measurement.py::test_the_record_names_the_measured_commits_and_is_absent_from_them FAILED, red in no list [P86.red_unregistered]` (shard-4; 83-WREG-END outcome PASSED; E line begins `assert 'pass 1: the manifest at 3186ef00ca... is not unmeasured' in [...]`). Cause: `assign` left tests/suite_shards.json `measured: false` at FROZEN_R. Under R86-P2-Q2A (A1) this red is expected to clear once C86-M restores the manifest and tests/suite_estimates.json; the R86-P2-03 confirmation runs its test file on the committed manifest. Not pre-registered, per R86-P2-02. There is no re-run path for a Fix: CHECK86 registers only a pass 2 and there is no third pass. Which ruling?

**Options offered, in order:**
- "Accept" -- "The red stands; it is recorded as accepted by ruling in the run record, and the classification is re-run with the committed rulings."
- "Stop for your free-text decision" -- "Nothing further runs until you state in free text what is to happen; your text is recorded verbatim."

**No re-run path:** There is no re-run path for a Fix: CHECK86 registers only a pass 2 and there is no third pass.

**Selection (verbatim):** "Accept"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent
