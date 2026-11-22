---
phase: 61-decision-reader-consumption-rules-decision-view
plan: 07
subsystem: ems_v2 decision reader
tags: [gap-closure, refusal-rules, tdd, EREAD-01]
requires: [61-06]
provides: [DR15 schema reference check, DR15 record shape, DR00 duplicate-key and constant refusal, DR00 32-level depth bound]
affects: [61-08, 61-09]
key-files:
  modified:
    - src/hayes_verify/ems_v2_decision_reader.py
    - tests/test_ems_v2_decision_reader.py
    - tests/test_ems_v2_decision_reader_purity.py
decisions:
  - "The record-shape problems are appended on every DR15 path, the reference refusal included, so P6a gives n=2 as pre-registered"
metrics:
  completed: 2026-11-21
  tasks: 3
  commits: 2
---

# Phase 61 Plan 07: no network for schema references, record shape, strict depth-bounded parsing (CR61-03, WR61-03, WR61-05, WR61-06) Summary

Dispatch rule: .planning/v6.4-DISPATCH-RULE.md

Closes: CR61-03, WR61-03, WR61-05, WR61-06 (R61E-01)

The reader no longer reaches the network for any schema bytes. A schema holding a `$ref`, `$dynamicRef` or
`$recursiveRef` that is not a string starting with `#`, or a `$id` other than the committed schema's, is refused as DR15
before any validator is built, so jsonschema's remote-retrieving default registry is never consulted. Whatever the
schema, a record whose facts are not an object of string states, or whose target lacks a string repository and commit,
is refused as DR15. A duplicate object key, a NaN or Infinity constant, an input too deep to parse, or one nested deeper
than 32 levels, is refused as DR00 with its reason. The table stays DR01..DR22 (22 legs).

## EV61-G

`28ef73d4105644036b660020ea283ed736126567` test(61-07): CR61-03 no network for schema references (DR15), WR61-03
record shape whatever the schema (DR15), WR61-05 duplicate keys and constants and WR61-06 nesting depth refused (DR00)
(EREAD-01). Parent = PLAN_BASE `9c153a023debbb6e795c425c479c8b011811926b`.

```
M	src/hayes_verify/ems_v2_decision_reader.py
M	tests/test_ems_v2_decision_reader.py
M	tests/test_ems_v2_decision_reader_purity.py
```

## What changed

- MOD: constants `MAX_DEPTH = 32`, `SCHEMA_ID`, `REFERENCE_KEYS`. DR00: `_no_duplicate_keys`, `_no_constant`, iterative
  `_depth`; `_parse_object` uses both hooks, catches RecursionError first (`nested too deeply to parse`), then ValueError
  as before, then the depth bound (`nested deeper than 32 levels`). DR15: iterative `_reference_problems` (sorted) called
  first in `_schema_problems`, which on any problem returns before building a validator; `_record_shape_problems`
  appended on all four return paths. Docstrings of `_schema_problems` and `_dr15_record_schema` name the three parts. No
  import added; existing problem strings unchanged.
- TR: three halves appended to `test_the_record_schema_rule_is_load_bearing` (P6a, P6b, changed root `$id`); new helper
  `_nested`; new tests `test_duplicate_keys_and_non_json_constants_are_refused` and `test_deeply_nested_inputs_are_refused`
  (2000-deep forms first, then 200000-deep, then the 32-object authority; the 31-object authority gives no DR00).
- TP: imports `json`, `urllib.request`, `pytest` at sorted places; one docstring paragraph added after A4 (CR61-03);
  new `test_the_schema_reference_check_is_load_bearing` (urlopen replaced by an in-memory recorder that raises OSError;
  control, armed x3 with `calls == []` asserted right after each `reader_problems`, disarmed in memory via
  `patch.setattr(reader, "_reference_problems", ...)` recording exactly `https://example.invalid/state.json`, restored).

## Task 1 (RED) evidence

Mutant script `$SCRATCH/61-07-mutants.py` against the committed module: `61-07-mutants-before.txt` equals the
pre-registered BEFORE lines (19 lines), including one recorded URL per remote-reference `reader_problems` call
(`https://example.invalid/state.json`, `https://hayes-verify.local/schemas/state.json`, `https://example.invalid/d.json`)
and `RAISES RecursionError` for the three 200000-deep inputs.

RED run (`61-07-red.txt`, MOD unchanged, nothing staged, pcount 0): `PYTEST_EXIT=1`, `4 failed, 47 passed in 3.83s`.

```
FAILED tests/test_ems_v2_decision_reader.py::test_duplicate_keys_and_non_json_constants_are_refused
FAILED tests/test_ems_v2_decision_reader.py::test_deeply_nested_inputs_are_refused
FAILED tests/test_ems_v2_decision_reader.py::test_the_record_schema_rule_is_load_bearing
FAILED tests/test_ems_v2_decision_reader_purity.py::test_the_schema_reference_check_is_load_bearing
E           AssertionError: []
E           AssertionError: ['DR01: not_applicable_semantics is not an object', ... the sidecar names e8637ed0...]
E       AssertionError: DR15
E           AssertionError: ['https://example.invalid/state.json']
```

The last line is the network call CR61-03 names, recorded (not made). No ERROR, ImportError, AttributeError or
collection error. Task 1 verify: `FORM_OK` twice, `TASK1_OK`.

## Task 2 (GREEN) evidence

GREEN run (`61-07-green.txt`, pcount 0, background): `PYTEST_EXIT=0`, `210 passed in 78.69s`; TR 39, TP 12, TV 8
PASSED; 0 FAILED/ERROR/SKIPPED.

Mutant measure AFTER (`61-07-mutants.txt`) beside the pre-registered lines (equal, `cmp` clean; every line `calls=[]`):

| label | measured | pre-registered |
|---|---|---|
| real | tags=[] n=0 | tags=[] n=0 |
| CR61-03 remote $ref / relative $ref / remote $dynamicRef / changed $id | ['DR15'] n=1 each | ['DR15'] n=1 each |
| WR61-03 P6a schema {} record {} | ['DR15'] n=2 | ['DR15'] n=2 |
| WR61-03 P6b schema {} facts list | ['DR15'] n=1 | ['DR15'] n=1 |
| WR61-03 schema {} real record | tags=[] n=0 | tags=[] n=0 |
| WR61-05 duplicate key / NaN / record duplicate key | ['DR00'] n=1 each | ['DR00'] n=1 each |
| WR61-06 deep 200000 (authority, record, schema) | ['DR00'] n=1 each | ['DR00'] n=1 each |
| WR61-06 deep 2000 (authority, record, schema) | ['DR00'] n=1 each | ['DR00'] n=1 each |
| WR61-06 depth 33 authority | ['DR00'] n=1 | ['DR00'] n=1 |
| WR61-06 depth 32 authority | ['DR01', 'DR04', 'DR18'] n=6 | ['DR01', 'DR04', 'DR18'] n=6 |

Task 2 verify output: `ADDITIVE_OK 94 97 3` (TR), `ADDITIVE_OK 40 44 4` (TP), `RESULT_LITERALS_ONLY_IN_DR13_PIN`,
`MOD_OK`, `TASK2_OK`. The VIEW sha256 is unchanged at
`f0b1ec9c09f54521495304d10434fc925dd659eed8f5f83bf306b24cf73f118d`; RiskMVP reads 21 / 0 / 59
(`test_the_pre_registered_figures_hold` PASSED).

Dispatch check `--end 28ef73d410` (`61-07-check.txt`): `PLANS 30` / `PROBLEMS 0`.

Reading stated: a permissive schema with a well-shaped record is accepted (`WR61-03 schema {} real record: tags=[] n=0`).
The loader always reads the committed schema (D61-04); the shape check exists so a permissive schema cannot make the
reader raise, not to re-pin the schema's content.

## Task 3 post-commit runs (STOP_NEW_RED_FINDING against 59-EREG-BASELINE-RUN.txt)

| run | pcount | exit | final line | red nodes | new red |
|---|---|---|---|---|---|
| post (POST_ROW_FILES) | 0 | PYTEST_EXIT=0 | 385 passed in 641.70s (0:10:41) | 0 | 0 |
| swa (SRC_SWEEP_A) | 0 | PYTEST_EXIT=0 | 13 passed, 683 deselected in 5.48s | 0 | 0 |
| swb (SRC_SWEEP_B) | 0 | PYTEST_EXIT=0 | 112 passed in 119.43s (0:01:59) | 0 | 0 |

`test_every_swept_src_file_matches_its_head_blob` PASSED with the changed MOD committed.

## Deviations from Plan

1. **[Rule 3 - Blocking, tooling] Verify one-liners run from script files.** Following the 61-06 precedent stated in the
   dispatch, the Task 1 and Task 2 one-liners were written, identical with their variable prefix, to
   `$SCRATCH/61-07-task1-verify.sh` and `$SCRATCH/61-07-task2-verify.sh` and run with `bash`. No clause was changed.
   Both printed their final token (`TASK1_OK`, `TASK2_OK`).
2. **One line-length fix before any run of the modified module.** The first draft of the reference problem line was
   101 characters (ruff E501); it was wrapped. Not a behaviour change.

There was no denied or forbidden command, no STOP, and no `git checkout --`, reset, stash, restore or clean.

## Agent recommendations (not rulings)

- **The `$id` pin.** Every `$id` in the schema, not only the root one, must equal `SCHEMA_ID`; an absent `$id` (schema
  `{}`) is not refused. This blocks a schema passing itself off as the committed one, and an embedded resource whose base
  URI would change how a `#` reference resolves. `$schema` is not checked. The validator class is fixed to 2020-12.
  Whether a foreign `$schema` value can trigger any retrieval was not measured in this plan; the re-review 61-09 may
  want to confirm it.
- **The 32-level depth bound.** The committed inputs reach depth 7 (authority, schema) and 3 (record), so 32 leaves
  wide room. The bound counts the leaf value as a level (the root at level 1), so 31 nested objects pass and 32 are
  refused. An input too deep for the parser itself raises RecursionError, which is caught and refused as DR00 before
  the bound is reached.
- **Accepting a permissive schema with a well-shaped record.** `schema {}` with the real record gives no problem. The
  reader does not pin schema content beyond the references and `$id`, because the loader always reads the committed
  schema (D61-04). Pinning the schema bytes by hash would close this fully, but that is a scope decision for the
  developer.

## Snapshots

Before Task 1: porcelain 268 (`-uall` 292), diff sha256 `d84eeab9...8e62` (`61-07-porc-before.txt`,
`61-07-diff-before.txt`). After the SUMMARY commit, the Task 3 verify compares the after pair with these.
