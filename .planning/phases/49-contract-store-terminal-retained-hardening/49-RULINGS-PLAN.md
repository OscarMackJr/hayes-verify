# Phase 49 -- developer rulings before planning

The read-only research (`49-RESEARCH.md`, agent-prepared, ruling on nothing) found two Q8 stops (the
forced assertion changes F1-F7 and the D49-08 B-01 reading) and one gate-criterion question. The
orchestrator asked all three in a single `AskUserQuestion` call in the main session on 2026-11-05. No
subagent sat between any question and its answer. An option marked "(Recommended)" was the
orchestrator's recommendation; a selection of it is the developer's ruling. The developer's standing
instruction for this session was "run unattended as far as you can"; that instruction rules nothing
here, and these three answers are the developer's own selections. These rulings refine D49-01..12 in
`49-CONTEXT.md`; where they differ, these govern.

## R49-01, header "F1-F7"

**Question as asked:** Phase 49 research (49-RESEARCH.md § Forced Assertion Changes) ran every ruled change in memory over 1490 run-service + v6 tests and found 7 assertion/set-up changes your D49 rulings force but do not name. F1 (D49-03): resume helper _unmatched publishes the other-bytes package before the SEALED record (set-up only, 3 tests). F2 (D49-06): replay_test:215, a swapped SEALED package replays REPLAY_SEAL_INCONSISTENT instead of REPLAY_PACKAGE_DIFFERS. F3 (D49-06): resume:1322 disarmed pre_fix stand-in drops the new finding so the leg still proves the D44-08 check (set-up only). F4 (D49-06): terminal:451 count 11+6+13 -> 11+6+14. F5 (D49-06): terminal:715 SEAL_FINDING_CODES[-1] becomes the new code, presence code at [-2]. F6 (D49-07): terminal:231-243 22_rows case also sets the extra row's condition control_id (set-up only). F7 (D49-07): terminal:418-419 mutation count 46 -> 47 with one new label. Under Q8 each is a stop. How should they be handled?

**Options offered, in order:**

- `Authorize all seven as listed (Recommended)` -- "Each change authorized exactly as the research table states it; no test needs renaming. Any change beyond these seven is still a stop."
- `Authorize, but F2 reviewed separately` -- "Authorize F1, F3-F7; F2 (a replay code change, not set-up or count) is listed for the Phase 51 packet as an assertion change and reviewed there."
- `Ask me item by item` -- "Put each of F1-F7 to you as its own question before any plan is dispatched."

**Option selected (verbatim):** "Authorize all seven as listed (Recommended)"

**Free-text notes (verbatim):** none

## R49-02, header "B-01 read"

**Question as asked:** D49-08 B-01 extends the entry location gate (tests/test_run_service_entry_gates.py) to scan ImportFrom aliases and getattr/__import__ calls with string arguments, and says a new hit at HEAD is a developer stop. Read 'by name' (the string names a LOCATION_NAMES member), there are 0 new hits at HEAD. Read as 'any string argument', there are 3 (st_reparse_tag twice, winerror once), which would make it a stop. The review's example names a location call. Which reading governs?

**Options offered, in order:**

- `By name, 0 hits (Recommended)` -- "The gate flags a getattr/__import__ string only when it names a location call; docstring qualified 'by name'. Plans pre-register 0 new hits at HEAD. No stop."
- `Any string, allowlist the 3` -- "The gate flags every string argument; the 3 measured hits (st_reparse_tag x2, winerror) are named in an explicit allowlist in the test, and any further hit fails."
- `Any string, and stop` -- "Any-string reading; the 3 hits are a stop to be ruled individually before 49-03 is dispatched."

**Option selected (verbatim):** "By name, 0 hits (Recommended)"

**Free-text notes (verbatim):** none

## R49-03, header "Gate fails"

**Question as asked:** The D49-12 gate (run-service + v6 + every test_demo0_*.py, est. 1.5-2.5 h, single background run) will very likely show 2 failures already present before Phase 49: test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value and ::test_a_stale_provenance_value_is_detected (the recurring 'DEMO-0 provenance reads live EMS HEAD' pair; research saw them under the mutants too). What should the gate's pass criterion be?

**Options offered, in order:**

- `Pass if only those 2 fail (Recommended)` -- "Gate passes when every failure is exactly those two named nodes, recorded verbatim with the EMS HEAD observed; any other failure fails the gate. No fix in Phase 49; carried to the Phase 51 gate."
- `Any failure stops for me` -- "The gate records the result and stops for your ruling if anything fails, including those two."
- `Fix them in Phase 49` -- "Add a plan to make the provenance tests stable against EMS HEAD movement. This widens Phase 49 scope beyond the carried debt."

**Option selected (verbatim):** "Pass if only those 2 fail (Recommended)"

**Free-text notes (verbatim):** none

## What these rulings do not cover

- Research's non-stop open questions 3-8 (B-02 "eight pinned modules" read as the 8 `(module, name)`
  pairs; `.GIT` upper case stays accepted; the alias refusal's two entry points; the D-02 residuals
  measured first by the executor; `_sealed_consistent` left in place; demo0 confirmation run) are
  orchestrator/planner readings, not rulings. Each is surfaced at the plan check; a measured result
  that differs from the research's reading is a stop.
- Any code, count or assertion change outside D49-01..12, R49-01 and R49-02 is a stop under Q8.
