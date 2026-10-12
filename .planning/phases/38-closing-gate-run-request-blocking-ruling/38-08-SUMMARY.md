---
phase: 38-closing-gate-run-request-blocking-ruling
plan: 08
subsystem: gate
tags: [GATE-02, ruling-record-builder, binding-check, closed-schema]
requires: [38-07]
provides:
  - tests/demo3_run_request_ruling_builder.py (build_ruling_record, build_from_commits, binding_problems, build_ruling_schema, write_outputs)
  - tests/test_demo3_run_request_ruling_builder.py (17 tests)
key-files:
  created:
    - tests/demo3_run_request_ruling_builder.py
    - tests/test_demo3_run_request_ruling_builder.py
  modified:
    - tests/suite_shards.json
    - .planning/phases/38-closing-gate-run-request-blocking-ruling/38-RED-OBSERVATIONS.md
metrics:
  tasks: 2
---

# Phase 38 Plan 08: Ruling-record builder, closed schema and binding check Summary

The code that will build the GATE-02 ruling record after the gate exists and is frozen: a builder that
refuses an unperformed or malformed checkpoint and transcribes a performed one verbatim, a closed
schema that rejects incoherent items by itself, and `binding_problems`, the structural check that ties a
record to a one-parent ruling commit holding only the checkpoint record. No ruling record and no ruling
schema file was written; every ruled form in the tests is an in-memory text built by `apply_answers` on
the skeleton, dated 2026-01-01, with typed text that begins `TEST INPUT`. No agent answered, inferred or
recorded any GATE-02 item.

## Commits

- c275b8ac85 feat(38-08): ruling-record builder, bound draft, 9 tests (Task 1; also `tests/suite_shards.json`)
- 0686a09dfd docs(38-08): task 1 ledger
- d221485b09 feat(38-08): closed ruling schema, binding check, 17 tests (Task 2)
- 95644aba74 docs(38-08): task 2 ledger

## Observed acceptance output

- Task 1 verify: `9 passed in 1.17s`. Task 2 verify: `17 passed in 12.55s`; the 12 planned nodes and the 5
  load-bearing nodes are each on a PASSED line (`-rA`).
- Acceptance command (real checkpoint, unperformed): `refused False`.
- `test -e docs/demo3/RUN_REQUEST_RULING_RECORD.json; echo EXIT=$?` -> `EXIT=1`; same for
  `RUN_REQUEST_RULING_RECORD.schema.json` -> `EXIT=1` (after both tasks).
- `git diff --quiet c1bf785909 HEAD -- src docs CLAUDE.md <Phase 34 dir> <Phase 36 dir> <checkpoint>
  <packet>` -> `EXIT=0`. Checkpoint sha256 begins `108b06ee0ba55eeb6e45`, packet `57d0cbe617a4a4056a6c`, unchanged.
- Background run (ruling builder, gate, criteria ruling record, design ruling record, shard partition,
  consumption record, line-length regression): `116 passed in 57.95s`, 0 failed, 0 errors;
  `test_criteria_record_binds_to_the_ruling_commit` PASSED.
- ruff on both files `All checks passed!`; `_reach_offenders` `{}` for each; 0 lines over 100 columns; no
  tab or non-ASCII character. Baselines after every commit: porcelain 267; `git diff --quiet -- pyproject.toml
  src schemas contracts .gitignore` EXIT=0; conftest/`tests/__init__.py` count 0. Ledger commits show 0
  removed lines (22 and 15 added). Final porcelain count 268 (N0 267 + this SUMMARY).

## Deviations from Plan

1. **On-disk disarms denied; in-memory substitution (dispatch rule 3).** Task 1 disarm (1) (refusal
   removed) and disarm (2) (OWNER bound from Decline) were each denied verbatim: `Permission for this action
   was denied by the Claude Code auto mode classifier. Reason: [Security Test Removal].` Neither was applied
   or retried; the file sha256 equals its backup (`e7607e89...`). Task 1 disarm (3) and both Task 2 disarms
   were not attempted (same class). Five tests added, named `test_<rule>_is_load_bearing` or equivalent, each
   blinding one helper or constant through the `monkeypatch` def parameter and undoing it:
   `test_the_unperformed_refusal_is_load_bearing` (helper `checkpoint_state`),
   `test_the_owner_binding_rule_is_load_bearing` (constant `TYPED_KINDS`),
   `test_the_free_text_mapping_rule_is_load_bearing` (constant `FREE_TEXT_RECORDED`),
   `test_the_changed_path_comparison_is_load_bearing` (helper `_other_paths`),
   `test_the_ruling_item_shapes_are_load_bearing` (helper `_shape`, narrowed to the kind constraint).
   Floors raised to 9 and 17; plan 38-10's floor of 12 is met. Details in `38-RED-OBSERVATIONS.md`.
2. **Two small constructs added to the builder so predicates are blindable:** the constant `TYPED_KINDS`
   and the helper `_other_paths` (the latter split out of `binding_problems`, behaviour unchanged). No
   assertion of a planned test changed.
3. **Typed text equal to `none` or `NOT REPRESENTABLE` is refused** by `build_ruling_record` with
   `CheckpointMalformedError` (`AMBIGUOUS_TYPED`). The plan's record fields hold the escaped text with no quotes,
   so such typed text would be indistinguishable from the no-notes and not-representable markers, and the
   plan's schema mutant "OTHER_FREE_TEXT with notes `none`" must be rejected. Consequence for the real gate: a
   developer answer under Other that is exactly one of those two strings cannot be built into a record; the
   orchestrator should be aware. This is a finding rather than a ruling; it was not decided silently, and
   the test `test_the_ruling_builder_refuses_a_malformed_checkpoint` covers both strings.
4. **Builder committed in two steps.** The module was written whole, then trimmed to the Task 1 sections
   for the Task 1 commit and completed for Task 2 (schema, `binding_problems`, `write_outputs`), so each
   commit is green and holds only its task's code.
5. **Test counts.** The file reads 17 passed, not 12: 12 planned plus the 5 load-bearing tests above.
6. **Ruling-commit controls** use `HEAD` (which holds the checkpoint blob) only for the one-character digest
   control; the Phase 34 and 36 ruling commits (read with `json.load` from their records) are the
   not-this-gate's-commit controls, as the plan directs. For a synthetic record the binding check also
   reports the unreadable checkpoint blob and the failed rebuild at those commits; no problem list is empty.
7. `write_outputs` imports `jsonschema` inside the function; it is never called in this plan.

## Threat Flags

None. No network-capable import (`import_problems` empty, with the planted-sibling control reporting
`urllib`), no endpoint, no network contact; the only reads of git are through the pure-Python reader
(`is_ancestor` uses the reader's own allowlisted verb). T-38-78 to T-38-89 each name their enforcing test
in the plan; all those tests exist and pass. T-38-88's command and `test_criteria_record_binds_to_the_ruling_commit`
both held.

## Known Stubs

None. `write_outputs` is complete but intentionally never called; it requires a performed checkpoint,
a schema-valid record and an empty `binding_problems` before it writes anything.

## Self-Check: PASSED

Files present: `tests/demo3_run_request_ruling_builder.py`, `tests/test_demo3_run_request_ruling_builder.py`.
Commits c275b8ac85, 0686a09dfd, d221485b09, 95644aba74 present in `git log`. No ruling record or schema
file exists; no test process left running.
