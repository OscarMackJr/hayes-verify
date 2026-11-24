# Phase 63 -- WREG-01 phase-end findings: developer rulings

Written by script by the orchestrator (plan 63-06 Task 4). It rules on nothing.

Relay path: each question below was put to the developer on 2026-11-23 through the orchestrator's own
AskUserQuestion in the main session, one finding per call, in the order of 63-WREG-RESULT.md § Findings for the
developer; no subagent ran between a question and its answer. Questions, options and selections are copied verbatim.
A ruling covers only the finding its question named. A separate question on the classifier input (N1) was asked
before F1 and is recorded after the six findings.

## F1 -- EXIT B (run B pytest exit)

**Question as asked:** "F1 of 6, run B: `EXIT B ['0'] -> ['1'] [EXIT] [CLASS.exit]`. Run B's pytest exit went from 0 at baseline to 1 at phase end. It has 3 reds: the known R63-04 packet node, the P1 node you ruled carried, and one unexplained node (F2, the shard-6 count test). The classifier flags the exit line only because run B contains F2. How should F1 be handled?"

**Options offered, in order:**

- `Follows F2's ruling (Recommended)` -- "F1 has no cause of its own: whatever you rule for F2 applies to run B's exit line too."
- `Carry to Ph 64` -- "Carry run B's exit 1 to Phase 64 as a red, whatever F2's ruling."
- `Stop the phase` -- "Halt here for replanning."

**Option selected (verbatim):** "Follows F2's ruling (Recommended)"

**Free-text notes (verbatim):** none

## F2 -- tests/test_suite_shard_partition.py::test_the_recorded_collected_counts_sum_and_clear_the_ast_floor

**Question as asked:** "F2 of 6, run B: `tests/test_suite_shard_partition.py::test_the_recorded_collected_counts_sum_and_clear_the_ast_floor` went PASSED (baseline) -> FAILED (phase end): 'shard-6 records 1735 below floor 1747'. The tests Phase 63 added (63-04/63-05, in shard-6 files) raised shard 6's AST-counted floor by 12 above the collected count recorded in tests/suite_shards.json. No Phase 63 plan may edit that file, and the governed full suite is Phase 64's (start ruling Q12). How should F2 be handled?"

**Options offered, in order:**

- `Carry red to Ph 64 (Recommended)` -- "Carry this node red by name. Phase 64 re-records the shard counts when it runs the governed full suite. No Phase 63 edit."
- `Fix in Phase 63` -- "Permit a ruled corrective commit updating shard-6's recorded count in tests/suite_shards.json, which is a never-edited file for Phase 63, then re-measure this node."
- `Stop the phase` -- "Halt here for replanning."

**Option selected (verbatim):** "Carry red to Ph 64 (Recommended)"

**Free-text notes (verbatim):** none

## F3 -- tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist

**Question as asked:** "F3 of 6, run C: `tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist` went PASSED (baseline) -> FAILED (phase end) with subprocess.TimeoutExpired on a `python -m hayes_verify.demo0_summary` build. Run C's window logged Kernel-Power 506/507 sleep/wake events (00:12, 00:20 x3, 00:45 UTC), and the run took 40:49 against 30:49 at baseline. That fits the known Modern Standby stall, but it is not proven. demo0 code is not in the Phase 63 surface. Per the plan, nothing is re-run silently. How should F3 be handled?"

**Options offered, in order:**

- `Carry, re-measure Ph 64 (Recommended)` -- "Record it as a probable standby stall and carry it by name to Phase 64, whose governed full suite re-measures it. No Phase 63 change."
- `Re-run this node now` -- "Authorise one re-run of this node (and F4's) now, recorded as an addendum. The phase-end record stays as committed."
- `Stop the phase` -- "Halt here for investigation."

**Option selected (verbatim):** "Carry, re-measure Ph 64 (Recommended)"

**Free-text notes (verbatim):** none

## F4 -- tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected

**Question as asked:** "F4 of 6, run C: `tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected` went PASSED (baseline) -> FAILED (phase end). The cause is the same subprocess.TimeoutExpired on a `python -m hayes_verify.demo0_summary` build, inside the same run C window as F3 (Kernel-Power 506/507 events; 40:49 vs 30:49 at baseline). demo0 code is not in the Phase 63 surface. Your F3 ruling covers only F3. How should F4 be handled?"

**Options offered, in order:**

- `Carry, re-measure Ph 64 (Recommended)` -- "Record it as a probable standby stall and carry it by name to Phase 64, whose governed full suite re-measures it. No Phase 63 change."
- `Re-run this node now` -- "Authorise one re-run of this node now, recorded as an addendum. The phase-end record stays as committed."
- `Stop the phase` -- "Halt here for investigation."

**Option selected (verbatim):** "Carry, re-measure Ph 64 (Recommended)"

**Free-text notes (verbatim):** none

## F5 -- FINAL B (run B summary line)

**Question as asked:** "F5 of 6, run B: `FINAL B '425 passed' -> '3 failed, 422 passed' [FINAL] [CLASS.final]`. Run B's summary line changed. Its 3 reds are the known R63-04 packet node, the P1 node you ruled carried, and F2 (shard-6 count, ruled carried to Ph 64). The classifier flags the line only because run B contains F2. How should F5 be handled?"

**Options offered, in order:**

- `Follows F2's ruling (Recommended)` -- "F5 has no cause of its own: F2's ruling (carried red to Phase 64) applies to run B's summary line too."
- `Carry to Ph 64` -- "Carry run B's changed summary line to Phase 64 in its own right."
- `Stop the phase` -- "Halt here for replanning."

**Option selected (verbatim):** "Follows F2's ruling (Recommended)"

**Free-text notes (verbatim):** none

## F6 -- FINAL C (run C summary line)

**Question as asked:** "F6 of 6, run C: `FINAL C '3 failed, 1148 passed' -> '5 failed, 1146 passed' [FINAL] [CLASS.final]`. Run C's summary line changed. 3 reds are the R62-B1 demo0 reds, which also failed at baseline and are ruled. The 2 new ones are F3 and F4, both TimeoutExpired, which you ruled carried and re-measured in Phase 64. Run C's exit was 1 at baseline and is 1 now, so there is no EXIT line. The classifier flags the summary line only because run C contains F3 and F4. How should F6 be handled?"

**Options offered, in order:**

- `Follows F3/F4 rulings (Recommended)` -- "F6 has no cause of its own: the F3 and F4 rulings (carried, re-measured in Phase 64) apply to run C's summary line too."
- `Carry to Ph 64` -- "Carry run C's changed summary line to Phase 64 in its own right."
- `Stop the phase` -- "Halt here for investigation."

**Option selected (verbatim):** "Follows F3/F4 rulings (Recommended)"

**Free-text notes (verbatim):** none

## N1 -- classifier input normalisation (not a classifier finding)

**Question as asked (N1):** "Phase 63 phase end, classifier input (N1): the Phase 62 comparison script writes CRLF on Windows (129 of 129 lines). The pre-registered classifier (EV63-K 7250e6b126) splits on LF only, so on the raw output every line kept a trailing CR and was flagged; it printed about 126 findings. I changed no committed byte. Instead I ran the same classifier on the same output with the CRs removed (tr -d '\r'): FINDINGS 6. That is what 63-WREG-RESULT.md (1b67a17ea3) records and discloses. Accept the CR-stripped classification as the phase-end classification?"

**Options offered, in order (N1):**

- `Accept CR-stripped (Recommended)` -- "The 6 findings classified from CR-stripped input stand as the WREG-01 classification. The classifier stays as committed, and Phase 64 carries the CR handling forward as debt."
- `Fix classifier, re-classify` -- "Commit a corrective classifier that normalises CRLF itself, then re-run only the classification. The record's run_commit stays EV63-K, so the plan's verify chain needs a disclosed exception."
- `Stop the phase` -- "Halt here for replanning."

**Option selected (verbatim, N1):** "Accept CR-stripped (Recommended)"

**Free-text notes (verbatim, N1):** none

## Disclosure

In F2 the question attributed the 12-node floor rise to the tests Phase 63 added in shard-6 files; the 12 is the
measured difference (1747 - 1735), and the attribution is the orchestrator's reading, not a separate measurement.
