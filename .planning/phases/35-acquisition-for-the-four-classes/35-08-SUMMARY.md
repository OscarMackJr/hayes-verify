---
phase: 35-acquisition-for-the-four-classes
plan: 08
subsystem: acquisition
tags: [gap-closure, R35-G4, CR35R2-W1, CR35R2-W2, orchestrator]
requires: ["35-07"]
provides: ["intra-class uniqueness in pass A", "boundary copy of every seam answer"]
affects: [src/hayes_verify/demo2_evidence_acquisition.py]
key-files:
  modified:
    - src/hayes_verify/demo2_evidence_acquisition.py
    - tests/test_demo2_evidence_acquisition.py
    - tests/test_demo2_chain_load_bearing.py
    - tests/test_demo2_acquisition_output.py
    - .planning/phases/35-acquisition-for-the-four-classes/35-RED-OBSERVATIONS.md
requirements: [ACQ-05]
metrics:
  tasks: 2
  completed: 2026-10-06
---

# Phase 35 Plan 08: Gap closure for CR35R2-W1 and CR35R2-W2 Summary

A class whose only defect is an internal duplicate record id no longer changes another class's
status, and no seam answer can make `acquire_six_class_evidence` raise, because every answer is
copied into plain values at `_call_seam`.

## Commits

- `c5838bf8fa` `fix(35-08): intra-class uniqueness decided in pass A (CR35R2-W1, R35-G2)`
- `5e797e252c` `fix(35-08): seam answers copied at the boundary, never a raise (CR35R2-W2)`

## What changed

**Task 1 (W1).** New helper `_record_ids_are_unique_within`, called by `_every_class_record_id_is_unique`
and, by bare name, in pass A of `_walk_classes`, where an intra-class repeat sets `first_failing` to
the uniqueness code so the class is not a keeper. Cross-class uniqueness stays in pass B, the
predicate is still called once per class, and the two-keeper collision test and the
`incomplete-keeper` case are unchanged. New tests: the `internal-duplicate` case in `_dropping_cases`,
`test_an_internal_duplicate_never_refuses_another_class` (6 classes), `CONDITION_LEGS_35_08`
(2 legs) with `test_each_35_08_condition_is_load_bearing`, and the AST-based
`test_every_35_08_condition_helper_is_legged_and_called_by_its_position`.

**Task 2 (W2).** New `_PLAIN_DEPTH_LIMIT` (64), `_Unrepresentable`, `_type_name_of`, `_plain_key`
and `_plain`; `_call_seam` returns `_plain(result, 0)` for a dict answer and uses `issubclass(type(...))`
and `_type_name_of`; `_carried_item` never renders a raw seam value (`<type name>` for a non-string).
The module imports are unchanged. New tests: 6 hostile declared items, 9 hostile seam answers,
`test_the_orchestrator_never_calls_a_method_of_a_raw_seam_answer` (AST scan with an in-test planted
`repr` control) and `test_a_hostile_seam_answer_yields_a_contract_valid_output` (15 results).

## Summary lines

- Collected before Task 1: three files `240 passed`.
- Task 1: three files `250 passed`; nine files `395 passed in 20.03s`; line-length `8 passed`.
- Task 2: three files `266 passed`; output file alone `35 passed in 3.96s`; nine files
  `412 passed in 8.19s`; line-length `8 passed in 2.65s`.
- All pre-registered figures were met. Post-commit: porcelain 265 (N0) after both commits, S5
  `EXIT=0`, conftest check `0`.

## RED and disarm record (35-RED-OBSERVATIONS.md, `## 35-08 Task 1` and `## 35-08 Task 2`)

Task 1: two test-first REDs (repository read `EVIDENCE_RECORD_ID_NOT_UNIQUE`); R-W1a, R-W1b (the
twin collision test passes on that disarm, so the pass-A clause is what closes W1), R-K1.
Task 2: three test-first REDs (`RuntimeError` from `_carried_item`, `RecursionError`, `RuntimeError`
from `_class_seam_answered`); R-W2a..R-W2e and R-K2. Every disarm ran with `-B` and a distinct
mtime, failed for its own reason, and was restored with sha256 equal to the post-GREEN backup
(Task 1 `95e1ee2a...dc2b`, Task 2 `b85c9469...5707`).

## Removed-line audit

`git diff d945bebbca HEAD --numstat`: evidence test file `269 0`, chain file `87 0`, output file
`9 0`, ledger `103 0`. The orchestrator is `100 16` over Task 2 (the rewritten helpers). The schema
sha256 `fbd90ebe...babc` and the seam module sha256 `5c5670c5...85bd` are unchanged.

## Observation, CR35R2-I2 (debt, not claimed)

With the boundary copy, the review's probes 3 and 3b (an always-true `__eq__` object as the
agreement, and as both `acquisition_form` and the envelope class) read the service status
`EVIDENCE_SUPPLIED_METADATA_MALFORMED` in both cases. No I2 test was added; I2 is not reported
closed and the round-3 review decides.

## Threat Flags

None new. T-35-95 (`minimum_counts` is the caller's own `Mapping`, not copied) stays an accepted
threat, stated in the `acquire_six_class_evidence` docstring.

## Deviations

- Task 2 source was written before its test-first REDs were run. The REDs were still taken against
  the committed Task 1 module (put back from a `$SP` copy, then the Task 2 module restored with
  sha256 equal), so each RED is against the committed defect.
- Lint: two ruff findings in the new test code (an unused `noqa`, a nested `if`) were fixed in the
  new code only; one over-length docstring line in the new source was reworded.
- `_dropping_cases` and the chain-file import block were extended additively as S4-G2 allows; no
  existing line was removed or changed.

## Denials and stops

None. No guard or runtime denial; no developer stop.

## Self-Check: PASSED

Both commits exist in `git log`; the four edited files and the ledger are committed; porcelain equals
N0 (265).
