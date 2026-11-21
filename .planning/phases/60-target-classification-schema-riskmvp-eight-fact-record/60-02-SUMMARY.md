---
phase: 60-target-classification-schema-riskmvp-eight-fact-record
plan: 02
subsystem: ems-v2-target-classification
tags: [efact-01, sc1, schema, identity]
requires: [60-01]
provides: [schemas/ems_v2_target_classification.schema.json, tests/test_ems_v2_target_classification.py]
key-files:
  created:
    - schemas/ems_v2_target_classification.schema.json
    - tests/test_ems_v2_target_classification.py
  modified:
    - tests/suite_shards.json (one added shard-3 row)
requirements: [EFACT-01]
---

Dispatch rule: .planning/v6.4-DISPATCH-RULE.md

# Phase 60 Plan 02: Closed three-state schema and identity tests Summary

A Draft 2020-12 schema requires all eight facts, each exactly KNOWN_TRUE, KNOWN_FALSE or UNKNOWN, closed
(`additionalProperties` false) at the root, on target and on facts; the test module shows it rejecting every
omission, every out-of-vocabulary value and every extra key, with five in-memory schema mutants, and pins the
RiskMVP identity once with an `ast` cross-check against the demo3 builder (read as text, never imported).

## Commits

- EV60-B `f28e3aceecc7d8ff173bb6d35bd9779975c2ca2c`: test(60-02): EFACT-01 closed three-state schema for the
  eight facts, accept/reject legs, identity ast cross-check; R59-01 shard-3 row. Name-status: A schema, A TC,
  M `tests/suite_shards.json` (one inserted line between `test_ems_v2_pin_copy.py` and
  `test_ems_v2_target_questions.py`; 1 insertion, 0 deletions).
- This SUMMARY is committed alone afterwards.

## RED evidence

Run in memory (scratch script, no file touched): `load_schema` replaced by a copy with `required` and
`additionalProperties` removed, and `identity_problems` replaced by a function returning `[]`.
- `test_the_schema_constraints_are_load_bearing`: AssertionError on `assert errors(load_schema(), record), label`
  with label "facts.required loses one name" (the armed assertion).
- `test_the_identity_cross_check_is_load_bearing`: AssertionError on
  `assert any(p.startswith("I1:") for p in identity_problems(changed))` (the unmutated control passed first).
Neither is an ImportError or collection error. With the real schema and function both legs PASSED.

## Runs

- Task 1: shape one-liner `SHAPE_OK`; 13 passed, 1 deselected (the committed-blob test), exit 0; ruff clean.
- Pre-commit run (TC, TQ, shard partition, committed-blob deselected): `PYTEST_EXIT=0`, `42 passed, 1
  deselected`; no FAILED/ERROR/SKIPPED.
- POST_ROW plus SWEEP union plus TC (15 files): `PYTEST_EXIT=0`, `335 passed in 364.41s`; no red node, so
  STOP_NEW_RED_FINDING does not arise; 14 TC nodes PASSED including
  `test_the_schema_on_disk_is_the_committed_blob`; 13 `test_demo0_component_discovery.py` and 40
  `test_demo1b_acceptance_gate_record.py` nodes PASSED.
- Dispatch check `--end f28e3aceec`: `PLANS 16`, `PROBLEMS 0`.
- SC4 MDRT command from the v6.4 base prints exactly `M	tests/suite_shards.json`.
- Porcelain count 268 before and after; before/after `-uall` snapshots and `git diff | sha256sum` equal.

## Deviations from Plan

None - plan executed as written. Notes: ruff isort wanted `test_ems_v2_target_questions` ahead of
`jsonschema` in the import block; fixed by hand (no `--fix`). The row sorts before `target_questions` (60-01's
row), not before `verify_record`.

## Known Stubs

None.

## Self-Check: PASSED

Schema and TC exist; EV60-B exists and lists exactly the three paths.
