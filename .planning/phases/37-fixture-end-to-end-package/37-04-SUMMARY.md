---
phase: 37-fixture-end-to-end-package
plan: 04
subsystem: testing
tags: [demo3, fixture-run, entry-module, refusal-chain]
requires: ["37-03"]
provides: ["src/hayes_verify/demo3_fixture_run.py assembly half", "ASSEMBLY_LEGS"]
affects: ["37-05", "37-06", "37-07", "37-08"]
key-files:
  created:
    - src/hayes_verify/demo3_fixture_run.py
    - tests/test_demo3_fixture_run_entry.py
  modified:
    - tests/test_demo1a_profile_boundaries.py
    - tests/suite_shards.json
    - .planning/phases/37-fixture-end-to-end-package/37-RED-OBSERVATIONS.md
requirements: [EVAL-04]
completed: 2026-10-09
---

# Phase 37 Plan 04: Fixture entry module, assembly half Summary

One new `src` module, `demo3_fixture_run.py`, takes a fixture directory, applicability records and a
repository root and returns a schema-valid document for all 21 controls; the kind follows the stamps,
seven named refusals guard the chain, and the outside-glob count went 50 to 51 in the module's commit.

## Commits

- ed99d44479 Task 1: `A src/hayes_verify/demo3_fixture_run.py`, `M tests/test_demo1a_profile_boundaries.py`,
  `A tests/test_demo3_fixture_run_entry.py`, `M tests/suite_shards.json`, `M ...37-RED-OBSERVATIONS.md`
- c1923c8088 Task 2 tests: `M tests/test_demo3_fixture_run_entry.py` (+397... cumulative), `M` ledger
- 034b5fabc5 Task 2 figures: `M` ledger only (+59, 0 removed)

## Boundaries edit

Three changes only: a docstring paragraph for Phase 37, `"demo3_fixture_run.py"` added to
`new_since_phase_23`, and `assert len(outside) == 50` to `== 51`. `== 35` and
`_OUTSIDE_GLOB_ROUTING_EXEMPTIONS` untouched. Note: the commit's diff shows 2 removed lines, not the
1 the plan's acceptance wording expects: the second is the docstring's last line, which carried the
closing triple quote and moved down when the paragraph was appended (text otherwise identical). No
assertion other than the bump changed.

## Test runs

- RED by planted violation in the src module (backed up, restored by hand, `cmp` equal, sha256
  925312b8...9252): closure/tops, seam walk, marker, outcome token, bare assert and the three equality
  tests each failed for their own reason (quoted in the ledger).
- Seven-file run before commit: `84 passed in 239.08s (0:03:59)`.
- `tests/test_lint_line_length_regression.py` after each src/test commit: `8 passed in 5.89s`, `8 passed in 2.23s`.
- Whole new file, `-rA -s`: `33 passed in 216.39s (0:03:36)`.
- Hygiene helper over module and test file: `[]`.

## Load-bearing legs (committed, observed passing; before / follow-on / after)

SOURCE_NAMES_NO_SINGLE_SLOT (both the dedicated slot leg and the table leg): refused / completed
(collector bundle for EMS-CTRL-009 lists SLOT_RECORD_MISMATCH) / refused. FIXTURE_MANIFEST_UNUSABLE:
refused / completed / refused. BOUND_INPUT_UNREADABLE: refused / raised FileNotFoundError / refused.
APPLICABILITY_STAMPS_NOT_UNIFORM: refused / refused DOCUMENT_SCHEMA_INVALID / refused.
OBSERVATION_BINDING_BROKEN: refused / completed / refused. RESULT_COUNT_UNEXPECTED: refused / refused
DOCUMENT_SCHEMA_INVALID / refused. DOCUMENT_SCHEMA_INVALID: refused / completed / refused.
For these checks the disarm is in memory (monkeypatch in the test); no pytest run was made against an
on-disk disarm of a refusal predicate, so "failing run observed" means the leg's disarmed state in the
test, not a red pytest line. For the closure/spelling/equality tests, genuine failing pytest runs were
observed against planted src violations.

## First observed figures (D37-14)

`DIFFERENCES 0`. Real-authority run: 21 of 21 UNSUPPORTED, codes EVALUATOR_NOT_INVOKED then
EMS_NOT_APPLICABLE_RULE_ABSENT, source EMS_AUTHORITY, 0 citations, equal to the pre-registration.
Seam run: 10 PASS, 6 HUMAN_REVIEW_REQUIRED, 0 FAIL, 5 UNSUPPORTED; 21 of 21 controls agree with
37-ORCHESTRATOR-PREREGISTRATION.md on outcome, condition code and citation count, and with
`EXPECTED_COUNTS_POST_CRITERIA.json` on fixture_evaluable and live_reachable (16/5/0/21). The known
Phase 34 difference printed (16 observed, 0 recorded). Full output is in the ledger. Nothing was
adjusted; `git diff --quiet HEAD -- src tests/demo3_run_fixtures docs/demo3` EXIT=0.

## What was NOT run

The Task 1 `tests/test_demo0_*.py` run was cut off by the stream watchdog at about 77% with no final
summary line. It is not a result and is not quoted as one. By the orchestrator's change of ownership,
the orchestrator re-runs the full pass before 37-05 is dispatched. T-37-31 stays open until then. No
three-shard run was started.

## Deviations from Plan

- The demo0 run ownership change above (orchestrator instruction, not an executor decision).
- Docstring closing-line removal in the boundaries diff (above).
- A stray empty heredoc launched an empty interactive interpreter once; it exited at once, touched
  nothing. One placeholder test path typed into a command was rejected by pytest ("not found"); no effect.
- No P14 stop, no denial, no forbidden git verb attempted, no on-disk disarm left behind.

## Known Stubs

None.

## Threat Flags

None. The module reads files under a caller-supplied root and writes nothing; no network or auth surface.

## Final readings

HEAD 034b5fabc5; porcelain 266 after each commit (267 with this SUMMARY); E0 = 1, G0 = 3;
`EVIDENCE_UNCHANGED 28 a87635ac...78ba`; P5 pinned-file diff EXIT=0; conftest/`__init__` count 0; no
interpreter running. `$SP` = C:/Users/OMack/AppData/Local/Temp/hayes-verify-37-04.

## Self-Check: PASSED

Module, test file and the three commits exist on the branch; the SUMMARY is uncommitted by design.
