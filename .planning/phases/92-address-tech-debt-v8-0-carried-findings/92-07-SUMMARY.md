---
phase: 92-address-tech-debt-v8-0-carried-findings
plan: 07
subsystem: governed suite
tags: [tech-debt, D92-12, D86-06, shards, run-record]
requires: ["92-06"]
provides:
  - "governed evidence for the touched shards 3, 4 and 6 at FROZEN92 305ad58be9, classified FINDINGS 0 against 91-CLASS-END.txt"
  - "the crash-matrix node test_no_other_tracked_src_module_reaches_entry_or_stores_its_globals PASSED (R91-E03 superseded, D92-02)"
affects: []
tech-stack:
  added: []
  patterns: []
key-files:
  created:
    - .planning/phases/92-address-tech-debt-v8-0-carried-findings/92-RUN-RECORD.md
    - .planning/phases/92-address-tech-debt-v8-0-carried-findings/92-RUN-RULINGS.md
  modified: []
decisions:
  - "R92-E01 Accept (developer, AskUserQuestion): the shard-3 red of test_new_summaries_carry_a_requirements_completed_list stands as an accepted residual"
requirements-completed: []
---

# Phase 92 Plan 07: touched-shard run Summary

Run by the orchestrator in the main session (never dispatched).

## Result

- **FROZEN92:** 305ad58be972485c35540d53d7fc6b0bdefcaefb (HEAD after 92-06; no gap plan 92-09, review Critical 0).
- **Gates:** `GATES OK`. TOUCHED `3 4 6` (expected), derived from FROZEN92's manifest over the 9 test files changed
  since FROZEN1; NEW_TEST_FILES 0.
- **Collection:** `PROBLEMS 0`; whole 10448 (FROZEN1 10408; 40 new nodes, all PASSED).
- **Shards (all under 3600 s, every KP read `read ok events 0 0`):**
  - shard-3 `5 failed, 2287 passed in 1745.64s`: the 4 PRE rows R66-C09..C12, plus R92-E01.
  - shard-4 `1 failed, 2401 passed in 1951.85s`: PRE R66-C01. The crash node now PASSES.
  - shard-6 `2 failed, 2038 passed, 1 skipped in 1713.95s`: R91-E01/E02 RULED, and the same FROZEN1 skip.
- **Classification** (`$SR/92-07-class.txt`): RULED_RUN R92-E01, PRE 5, RULED 2, `SUPERSEDED R91-E03 PASSED`,
  NEW_PASSED 40, `FINDINGS 0`.
- **Prechecks:** `PRECHECK_OK 10 LAUNCHES 10`; hand precheck `PRECHECK_OK`. NOCOMMIT 0 during the run.
- **Keep-awake:** task bvlu8qpct, stopped by task id after the last shard, 155 log lines.

## Task 2 (blocking checkpoint): triggered once

Shard 3 produced one FINDING: `tests/test_planning_record_frontmatter.py::test_new_summaries_carry_a_requirements_completed_list`
FAILED, where FROZEN1 had it PASS_OK. The cause is two lines of the 92-05 SUMMARY frontmatter containing the word the
85-07 R-SUM rule refuses. Nothing was launched until the developer ruled through the orchestrator's own
AskUserQuestion. Selection (verbatim): "Accept". The record is `92-RUN-RULINGS.md`, committed alone as c7aee2f5d1.

## Deviations

- **Classifier revisions:** `92-classify.py` was revised twice, both times before shards 4 and 6 were classified.
  - First, to report one FINDING per node: shard 3 had counted the node twice.
  - Second, to take `--accepted`, which records the R92-E01 Accept.
  - After each revision it was re-checked against FROZEN1's own pass-1 outputs, which still give FINDINGS 1 for the
    old crash node. The three sha256 values are in `92-windows.txt` and the run record.
- **KP reads:** `events <a> <b>` is two strict reads: the shard window, and the shard start to the moment of the read.
- **Not done:** no re-walk of the console, and no full suite (D92-12). Both are disclosed in the run record.
