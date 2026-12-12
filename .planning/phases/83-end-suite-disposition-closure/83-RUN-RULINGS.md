# Phase 83 run-time rulings

This file holds the developer's run-time rulings for the Phase 83 end suite (83-07 Task 2). Each ruling was asked through the orchestrator's own AskUserQuestion in the main session, one trigger per question, and its selection is copied verbatim. It was written outside the repository during the pass and is copied into the phase directory and committed alone after the last shard of the last pass.

## R83-E01 -- Re-sharding rule fired (D83-05), shard-3 3897.89 s in pass 1

**Question as asked:** "R83-E01, Re-sharding rule (D83-05). In the v7.1 end suite (pass 1, frozen at aa49d2aa72), shard 3 ran 3897.89 s, over the 3600 s line. It did not stall: 0 Kernel-Power sleep/wake events, 0 TimeoutExpired, recorded NO_STALL. In Phase 79 the same shard took 3584.91 s. Everything else is clean: FINDINGS 0 (all 11 reds pre-registered), store legs 3 PASSED, union partition clean, and the other shards ran 611, 1205, 1542, 913 and 2416 s. No Phase 83 ruling covers a manifest edit or a second full pass. How should the rule apply?"

**Options offered, in order:**
1. "Apply the Re-sharding rule as written (Recommended)" -- "One `assign` re-assignment of tests/suite_shards.json from the six junit files, committed alone as FROZEN_R. Then all six shards re-run as pass 2 (about 3 h). If a shard is still at or over 3600 s, the milestone stops (D40-14). Seconds are recorded; there is no measure-record call."
2. "Record the figure, no re-shard" -- "The measured seconds (shard 3 at 3897.89 s) are recorded in the run record. tests/suite_shards.json is not edited and no pass 2 runs. 83-07 then closes with FINDINGS 0 from pass 1."

**Selection (verbatim):** "Apply the Re-sharding rule as written (Recommended)"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R83-E02 -- precheck STOP before pass 2: DANGLING 3 in .pytest-temp

**Question as asked:** "R83-E02, precheck STOP before pass 2. The `.pytest-temp` dangling-link walk prints DANGLING 3, and nothing in pass 2 has launched. All three links sit in `.pytest-temp/test_the_close_marker_and_reco0/` (an ignored path): `link0/.planning/v6.7-MILESTONE-AUDIT.md`, `link1/.planning/milestones/v6.7-MILESTONE-AUDIT.md` and `link2/.planning/v6.7-RISKMVP-CONSUMPTION.json`, each pointing to `.../nowhere`. `test_v67_consumption_record.py::test_the_close_marker_and_record_checks_see_files_and_dangling_links` planted them deliberately in pass-1 shard 6, at 12:54. Every pass-1 precheck ran earlier and read DANGLING 0, so pass 1 is unaffected. The procedure says to confirm there are no dangling links and not to delete leftovers while a gate runs; no gate is running now. How should I proceed?"

**Options offered, in order:**
1. "Unlink the three links, then re-check (Recommended)" -- "Venv Python os.unlink on exactly those three link paths: link entries only, no target, no directory, nothing else in .pytest-temp. Each is logged in the run record. Then the precheck runs again and must print PRECHECK_OK before pass 2 launches."
2. "Stop the run here" -- "Leave .pytest-temp untouched and launch nothing. Pass 2 does not run until a further ruling."

**Selection (verbatim):** "Unlink the three links, then re-check (Recommended)"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R83-E03 -- predicted recurrence of the R83-E02 dangling links in pass 2

**Question as asked:** "R83-E03, a predicted repeat of R83-E02. After re-sharding, `tests/test_v67_consumption_record.py` is in pass-2 shard 4 (it was shard 6 in pass 1). Its test plants the same three dangling links in `.pytest-temp/test_the_close_marker_and_reco*/`, so the precheck before pass-2 shard 5 will most likely print DANGLING 3 and block. R83-E02 covered only the three links that existed then. What should happen if the precheck before shard 5 or 6 finds dangling links?"

**Options offered, in order:**
1. "Same treatment if identical (Recommended)" -- "Only when every dangling link is one of the same three relative paths (link0/link1/link2 under a test_the_close_marker_and_reco* directory, target `nowhere`): unlink just those, log them, re-run the precheck, and launch only on PRECHECK_OK. Any other dangling link is a STOP and a new question."
2. "Ask me each time" -- "Any DANGLING above 0 blocks the launch and comes back to you as a new question. The run may wait idle until you answer."

**Selection (verbatim):** "Same treatment if identical (Recommended)"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R83-E04 -- pass-2 re-shard outcome: P83.pin, two unregistered reds, --check-effective PROBLEMS 6

**Question as asked:** "R83-E04, outcome of the pass-2 re-shard. Pass 2 at FROZEN_R 7268bfbe23 ran every shard under 3600 s (1606, 1774, 1732, 1802, 1788 and 1728 s), 0 KP events, store legs 3 PASSED, union clean, 11 pre-registered reds. But the re-assignment itself causes three FINDINGs and six checker problems. (1) P83.pin: tests/suite_shards.json no longer matches the frozen pin, and CHECK83 has no ruling hook for a pin. (2) test_suite_shard_six_measurement.py::test_the_record_names_the_measured_commits_and_is_absent_from_them fails because HEAD's manifest is now `measured: false` (assign writes it unmeasured, and D83-05 forbids measure-record). (3) test_suite_shard_six_tools.py::test_no_estimate_summary_line_carries_a_clock_suffix fails because the procedure's cut-down emptied tests/suite_estimates.json (every file is timed). (4) --check-effective prints PROBLEMS 6 because 83-RERUN-PASS2.json exists only for Fix re-runs. So 83-07's `FINDINGS 0` criterion cannot be met while the re-shard stands. Pass 1 at FROZEN1 ended FINDINGS 0 and EFFECTIVE_OK. How should this close?"

**Options offered, in order:**
1. "Revert the re-shard; pass 1 is the result (Recommended)" -- "One commit restores tests/suite_shards.json and tests/suite_estimates.json to their FROZEN1 bytes (83-ASSIGNMENT-WEIGHTS-PASS2.json stays as the record of the assignment that was tried). Pass 1 (FINDINGS 0, EFFECTIVE_OK at FROZEN1) is the classification of record. Pass 2 is recorded verbatim as evidence that a six-way re-assignment fits under 3600 s, with its FINDINGs and PROBLEMS listed and not counted. The two red tests and the partition tests are run once at the new HEAD to show they pass. Shard-3's 3897.89 s is recorded with no manifest write-back."
2. "Keep the re-shard; rule each red" -- "FROZEN_R stays. The pin FINDING and the 6 registration problems are recorded verbatim as consequences of R83-E01, not as failures. The two reds then come to you one at a time as Accept / Fix (D83-04). Accepted reds stay red in the repository's own suite until the next measurement."

**Selection (verbatim):** "Revert the re-shard; pass 1 is the result (Recommended)"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent
