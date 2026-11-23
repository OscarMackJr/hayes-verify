---
phase: 63-binding-switch-run-service-bound-to-2-0-3-profile-split-not-wired-gate
plan: 02
subsystem: ems-v2-run-records builder gate (tests)
tags: [D63-04, CR62R3-WR-01, CR62R3-WR-02, CR62R3-WR-03, WREC-01, purity-gate]
requires: [63-01]
provides: [construct gate _construct_problems, NODE_TYPES_ALLOWED, WRITER_ONLY pin, ROUND3_PLANTS]
affects: [63-04 (the records file the builder gate protects)]
tech-stack:
  added: []
  patterns: [node-type allowlist over ast.walk, per-node predicate looked up on the module for in-memory disarm]
key-files:
  created: []
  modified: [tests/test_ems_v2_run_records_purity.py]
decisions:
  - "Construct gate sits beside _scope_problems; no existing line changed (229 insertions, 0 deletions)"
metrics:
  completed: 2026-11-23
  tasks: 2
  files: 1
---

# Phase 63 Plan 02: Builder construct gate (D63-04) Summary

The builder's scope gate now has a second gate, `_construct_problems`. It holds a 47-name AST node-type allowlist,
judges MatchClass `kwd_attrs` names against the existing scope allowlist, and refuses every attribute store except
`self.problems`. It also pins the nine writer-only names. These changes close CR62R3-WR-01..03 without touching the
builder or the staged 2.0.3 records.

Dispatch: worked under `.planning/v6.5-DISPATCH-RULE.md`. Permitted paths were
`tests/test_ems_v2_run_records_purity.py` and this SUMMARY, and only those were touched. CHECK63
(`63-DISPATCH-CHECK.py.txt --end HEAD`, run at C63-2) printed `PLANS 14` / `PROBLEMS 0`, exit 0.

## Commits

| Commit | Hash | Files |
|--------|------|-------|
| C63-2 | 3c920fe52f299b5200ca3ba52d9fd97d92ca3812 | M tests/test_ems_v2_run_records_purity.py (parent = PLAN_BASE 9d3bdabc2a) |

## What was added (pure insertion)

- `NODE_TYPES_ALLOWED` (the 47 measured types), `WRITER_ONLY` (9), `IO_NAMES_NEVER_OUTSIDE` (4), `WRITE_LINE`.
- `_refusal_exempt_ids`, `_is_exempt_store`, `_construct_refusal` (the per-node predicate), and `_construct_problems`,
  which calls `sys.modules[__name__]._construct_refusal`.
- `ROUND3_PLANTS` holds the seven plants and their pre-registered expected sets. The tests are
  `test_the_builder_uses_only_allowlisted_constructs`, `test_the_round2_gate_misses_each_round3_plant[7]`,
  `test_each_round3_plant_is_refused[7]` (exact equality), `test_the_construct_gate_is_load_bearing`,
  `_disjointness_problems` and `test_the_writer_only_disjointness_is_load_bearing`.
- `test_no_scope_allowlist_admits_a_forbidden_name` has two assertions appended:
  `WRITER_ALLOWED - OUTSIDE_ALLOWED == WRITER_ONLY` and the empty intersection with
  `WRITER_ONLY | IO_NAMES_NEVER_OUTSIDE`.

Every pre-registered figure matched with no adjustment. The builder has exactly 47 node types. The old gate returns
`[]` for all seven plants, the new gate's named sets equal the pre-registered sets exactly, and the builder returns `[]`.

## Test results (pytest summary lines)

- `tests/test_ems_v2_run_records_purity.py`: `36 passed in 0.77s` (19 before), PYTEST_EXIT=0. All seven round-3 ids
  PASSED in both parametrized tests, and the five named tests PASSED. Task 1 one-liner printed `TASK1_OK`.
- Sweep `tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record`: `1 passed in 23.25s`, exit 0.
- `tests/test_lint_line_length_regression.py`: `8 passed in 2.84s`, exit 0. `ruff check` on the file: `All checks passed!`.
- `tests/test_ems_v2_run_records.py` (unchanged): `18 passed in 0.41s`, exit 0.

## RED proof (in memory, scratch runner `p63/63-02-red.py`; no on-disk disarm)

Each test was called directly under `pytest.MonkeyPatch.context()`. Every failure counted below is an
AssertionError; there were no ImportError or collection errors.

| Mutation (in memory) | Failing ids / tests |
|---|---|
| none (armed) | refused: none fail |
| `NODE_TYPES_ALLOWED` widened by `Match` | refused: match_home_in_translate, match_write_in_translate, match_os_environ_in_translate, match_os_system_in_translate, match_home_in_writer (the five match plants); builder-constructs test also fails |
| widened by `Global` | refused: smuggle_global |
| `_is_exempt_store` -> always True | refused: smuggle_attr_store |
| `_refusal_exempt_ids` -> empty | builder-constructs test fails (the `self.problems` store is refused) |
| `_allowed` -> always True (kwd_attrs leg) | refused: the five match plants |
| `_construct_refusal` -> `[]` | refused: all seven; construct load-bearing test fails |
| `OUTSIDE_ALLOWED` + `write_bytes` | `test_no_scope_allowlist_admits_a_forbidden_name` and the disjointness test fail |
| `OUTSIDE_ALLOWED` + `rename` | `test_no_scope_allowlist_admits_a_forbidden_name` fails |
| `_disjointness_problems` -> `[]` | disjointness load-bearing test fails |
| restored | refused, construct load-bearing and disjointness tests all pass again |

## Invariants

- `src/hayes_verify/ems_v2_run_records.py`, `docs/ems_v2/ems_v2_run_records_2_0_3.json` (sha256 `f1570977...ccc6`) and
  `tests/test_ems_v2_decision_reader_purity.py` are byte-unchanged against PLAN_BASE.
- The worktree snapshots (full `-uall` porcelain 292, porcelain count 268, `git diff` sha256 d84eeab9...) were taken
  before Task 1 and are compared after the SUMMARY commit.

## Carried (not addressed, per D63-04)

CR62-IN-01..07, CR62R2-IN-01..04 and CR62R3-IN-01 stay carried. The same blind spot in
`tests/test_ems_v2_decision_reader_purity.py` `environment_reach` is outside D63-04 and was not touched.

## Deviations from Plan

None. The plan was executed exactly as written. One small addition: a `REFUSAL_CLASS` constant, plus
`MATCH_ROUND3` / `GLOBALS_CASE` helpers to keep lines under 100 characters. All three are inside the inserted block.

## Self-Check: PASSED

- tests/test_ems_v2_run_records_purity.py FOUND; commit 3c920fe52f FOUND (name-status exactly the one file).
