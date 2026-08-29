---
phase: 04-run-orchestration
plan: 02
subsystem: testing
tags: [jsonschema, draft-2020-12, pytest, aa4, schema-validation]

# Dependency graph
requires:
  - phase: 04-run-orchestration
    provides: "04-01 widened the shared governed-result envelope's check enum from 13 to 18 values, appending the five Phase 4 check names"
provides:
  - "schemas/aa4_sealed_run_record.schema.json — the standalone Phase 4 sealed-run-record artifact schema (D4-09), own root, own additionalProperties:false"
  - "tests/test_aa4_sealed_run_record_schema.py — 37 structural tests asserting ORCH-02's disjointness, ORCH-04's structural PASS refusal (both layers), ORCH-03's required-nullable authorization fields, ORCH-06's five-gate trail with NOT_REACHED, D4-07's exactly-three underlying results, and D4-14's record_kind pin"
affects: ["04-04 (validator loads this schema)", "04-05 (module emits records against this schema)", "04-08 (purity sweep covers both files this plan created)"]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Standalone artifact schema pattern (own $id, own additionalProperties:false root) rather than nesting a record inside an unconstrained envelope detail object"
    - "Disjoint single-value enums used instead of a shared string field, to make two conceptually distinct states structurally unmixable"
    - "Required-present-but-nullable sub-object fields ({\"type\": [\"string\", \"null\"]}) so an absent key is malformed while an explicit null is verified-unknown"
    - "Non-vacuity demonstrated against a deliberately broken scratch schema copy under gitignored .pytest-temp/, never written into schemas/"

key-files:
  created:
    - schemas/aa4_sealed_run_record.schema.json
    - tests/test_aa4_sealed_run_record_schema.py
  modified: []

key-decisions:
  - "Single-value enum (not const) used for execution_state and result_state so test_execution_state_and_result_state_enums_are_disjoint can read schema[\"properties\"][field][\"enum\"] uniformly on both, per the plan's interfaces block"
  - "Parametrized pytest tests confirmed safe against the plan's exact bare node-id acceptance-criteria invocations (e.g. ...::test_result_state_rejects_pass -x -q) — verified experimentally that a bare function-name node id selects and runs all parametrized instances"
  - "Reach-control assertions for parametrized rejection tests placed in separate, non-parametrized sibling test functions (e.g. test_result_state_accepts_unresolved) rather than folded into the parametrized function, since a reach control asserting the opposite outcome cannot share a parametrize decorator with its rejection cases"

requirements-completed: [ORCH-01, ORCH-02, ORCH-03, ORCH-04, ORCH-06]

# Metrics
duration: 8min
completed: 2026-08-29
---

# Phase 04 Plan 02: Sealed Run Record Schema Summary

**Standalone Draft-2020-12 schema for the AA4 sealed run record with three disjoint-by-construction state vocabularies (execution_state, result_state, aggregate_underlying_result), backed by 37 structural tests including two non-vacuity demonstrations against deliberately broken scratch copies.**

## Performance

- **Duration:** 8 min (measured from prior plan's completion commit f0d9c72c4b at 15:51:12 to this plan's final task commit 59d27d4841 at 15:55:59, both local time)
- **Started:** 2026-08-29T19:51:00Z (approx, prior plan close)
- **Completed:** 2026-08-29T19:55:59Z
- **Tasks:** 2
- **Files modified:** 2 (both created, none modified)

## Accomplishments

- Created `schemas/aa4_sealed_run_record.schema.json` — a self-contained, self-valid Draft 2020-12 schema with `additionalProperties: false` at its own root and at every nested object (`authorization`, `$defs.underlying_result`, `$defs.gate_trail_entry`), twelve required top-level fields, and no cross-file `$ref` (no `referencing.Registry` needed downstream).
- Encoded the three-vocabulary design the plan's `<interfaces>` block specifies: `execution_state` (`["EXECUTION_BLOCKED"]`), `result_state` (`["UNRESOLVED"]`), and `aggregate_underlying_result` (`["UNRESOLVED", "EXECUTION_BLOCKED", "FAIL"]` — no `PASS` member), each backed by a matching structural test.
- Wrote 37 tests in `tests/test_aa4_sealed_run_record_schema.py`, all named to match the plan's key_links exactly (`test_execution_state_and_result_state_enums_are_disjoint`, `test_result_state_rejects_pass`), each rejection test paired with a reach-control test proving the schema does not simply reject everything.
- Performed both required non-vacuity demonstrations against scratch schema copies under gitignored `.pytest-temp/` (never written into `schemas/`), confirming each load-bearing assertion is capable of failing before trusting that it currently passes.

## Task Commits

1. **Task 1: Author schemas/aa4_sealed_run_record.schema.json** - `4292d4f91f` (feat)
2. **Task 2: Structural tests — disjointness, PASS rejection, ORCH-03's required fields, and the record_kind pin, each with its control** - `59d27d4841` (test)

**Plan metadata:** pending (this commit)

## Files Created/Modified

- `schemas/aa4_sealed_run_record.schema.json` - The standalone Phase 4 sealed run record schema: own `$id`, own `additionalProperties: false` root, twelve required fields, three disjoint state vocabularies, a required-nullable `authorization` sub-object carrying ORCH-03's four concerns plus `status`/`record_kind`, a three-pinned `underlying_results` array, and a five-minimum `gate_trail` array.
- `tests/test_aa4_sealed_run_record_schema.py` - 37 tests: self-validity, positive-reach control, unlisted-key rejection, the ORCH-02 disjointness assertion with synthetic control, the ORCH-04 PASS-rejection parametrization (both the aggregate field and the result-state field, each with its own positive counterpart proving `PASS` remains reachable on the underlying-result classification), the ORCH-03 required/nullable authorization fields, the D4-14 `record_kind` const pin, the ORCH-06 gate-trail shape (five-minimum, `NOT_REACHED`-capable, required `unmet_prerequisite`), the D4-07 exactly-three underlying-results pin, and the `run_id` path-separator-refusal pattern.

## Decisions Made

- Single-value `enum` (not `const`) for `execution_state` and `result_state`, matching the plan's explicit interfaces-block instruction, so the disjointness test reads both fields' `enum` arrays uniformly.
- Verified experimentally (scratch probe under the scratchpad directory, not committed) that `pytest path::test_func` with no parameter suffix collects and runs all parametrized instances of `test_func`, before committing to `pytest.mark.parametrize` for `test_result_state_rejects_pass`, `test_authorization_metadata_fields_are_required`, `test_run_id_pattern_refuses_path_separators`, and similar — this confirmed the plan's acceptance-criteria invocations (e.g. `...::test_result_state_rejects_pass -x -q`) exit 0 as written.
- Reach-control assertions live in separate, non-parametrized test functions rather than sharing a `parametrize` decorator with their corresponding rejection tests, since accept and reject cases assert opposite outcomes.

## Deviations from Plan

None - plan executed exactly as written. No Rule 1-4 auto-fixes were needed; both tasks passed verification on the first attempt.

## Issues Encountered

None.

## Non-Vacuity Demonstrations (recorded verbatim per plan's `<output>` requirement)

**Disjointness control** — appended `"UNRESOLVED"` to a scratch copy's `execution_state` enum under `.pytest-temp/broken_disjointness.schema.json` (not committed, deleted after the demonstration):

```
execution_enum: ['EXECUTION_BLOCKED', 'UNRESOLVED']
result_enum: ['UNRESOLVED']
intersection: {'UNRESOLVED'}
non_empty: True
```

Confirms the disjointness assertion (`execution_enum & result_enum == set()`) would fail against this broken schema, proving it is capable of catching the defect it exists to catch.

**PASS-admission control** — appended `"PASS"` to a scratch copy's `result_state` enum under `.pytest-temp/broken_pass_admitted.schema.json` (not committed, deleted after the demonstration), then validated a record with `result_state: "PASS"` against it:

```
result_state enum now: ['UNRESOLVED', 'PASS']
validates_with_PASS: True
```

Confirms `test_result_state_rejects_pass` would fail (the record would wrongly validate) against a schema that admits `PASS`, proving that assertion is non-vacuous against the committed schema.

Both scratch files were deleted immediately after the demonstration; `.pytest-temp/` is already listed in `.gitignore` (line 9) and `git status --short` confirms no trace remains.

## Verification Results

- `./.venv/Scripts/python.exe -m pytest tests/test_aa4_sealed_run_record_schema.py -q` → **37 passed**, 0 failed, 0 errors (floor was "at least 25 passed").
- `./.venv/Scripts/python.exe -m pytest tests/test_aa4_sealed_run_record_schema.py::test_execution_state_and_result_state_enums_are_disjoint -x -q` → 1 passed.
- `./.venv/Scripts/python.exe -m pytest tests/test_aa4_sealed_run_record_schema.py::test_result_state_rejects_pass -x -q` → 4 passed (parametrized).
- `./.venv/Scripts/python.exe -m pytest tests/test_aa4_sealed_run_record_schema.py::test_authorization_metadata_fields_are_required -x -q` → 4 passed (parametrized).
- `./.venv/Scripts/python.exe -m pytest tests/test_aa4_sealed_run_record_schema.py::test_record_kind_is_required_and_const_pinned -x -q` → 1 passed.
- `./.venv/Scripts/python.exe -m ruff check tests/test_aa4_sealed_run_record_schema.py` → **All checks passed!** (exit 0).
- `./.venv/Scripts/python.exe -m pytest -q` (full suite) → **460 passed**, 0 failed, 0 errors — up from the 423 baseline measured at the start of this plan (matching plan 04-01's cited close), a gain of 37 (this plan's new test file, exactly).
- `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` → exit 0 (unchanged).
- `./.venv/Scripts/python.exe scripts/validate_contract_bundle.py --root .` → `{"status": "PASS", "contract_count": 5, "errors": []}`, exit 0.
- `git status --porcelain contracts/` → empty. No file under `contracts/` was read, referenced, or modified by either task.

## Phase-Boundary Attestation

- Ledger unchanged: AA4 executions `0`; `AA4-BLUTO-ONE-RUN-002` expired and unused. Nothing in this plan performed a live run, live evidence acquisition, result persistence, assessment, GitHub App use against Bluto, workflow dispatch, push, merge, or binding activation. Both created files are a schema and a test file that reads it — no call site, no evidence record, no promotion surface.
- Neither `git clean`, `git reset`, `git stash`, nor `git checkout --` was run at any point. `ruff check` was scoped to the single file this plan's Task 2 created; no repo-wide ruff invocation occurred.
- All shell commands invoked `./.venv/Scripts/python.exe` explicitly; no bare `python` or bare `pytest` was used at any point (T-1-28).
- Neither file's raw text contains `wave2d` or `contracts/` (measured, not assumed) — `contracts/schemas/wave2d_evaluation_result.schema.json` (D3-16) was never entered, `$ref`'d, imported, or loaded.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- `schemas/aa4_sealed_run_record.schema.json` is ready for plan 04-04 (the validator that loads it) and plan 04-05 (the module that emits records against it).
- Plan 04-04 will append one test to `tests/test_aa4_sealed_run_record_schema.py`, per this plan's objective note.
- No blockers. Full suite green at 460 passed.

---
*Phase: 04-run-orchestration*
*Completed: 2026-08-29*

## Self-Check: PASSED

- FOUND: schemas/aa4_sealed_run_record.schema.json
- FOUND: tests/test_aa4_sealed_run_record_schema.py
- FOUND: .planning/phases/04-run-orchestration/04-02-SUMMARY.md
- FOUND commit: 4292d4f91f (Task 1)
- FOUND commit: 59d27d4841 (Task 2)
- FOUND commit: e9d0759e7e (Summary)
