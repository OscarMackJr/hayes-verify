---
phase: 15-authority-resolution-discovery
plan: 16
subsystem: demo0-authority-record
tags: [gap-closure, population-gate, authority-record, jsonschema, blob-authority]

# Dependency graph
requires:
  - phase: 15-authority-resolution-discovery
    provides: "15-15's tightened Draft 2020-12 schema (WR-04/WR-05/WR-14/IN-06); 15-12/15-13's population gate refusal arms and blob/working-tree dual read; 15-10's PATH_IS_DIRECTORY refusal and DIRTY_PATH_COUNT_UNIT; 15-08's original build_authority_record/write_authority_record and committed record"
provides:
  - "evaluate_authoritative_population -- the CR-05 authority gate above evaluate_population: BLOCKED with POPULATION_AUTHORITY_UNRESOLVED unless the EMS commit resolved AND the sources were read from the blob"
  - "READ_MODE_BLOB / READ_MODE_WORKING_TREE -- the one read_mode vocabulary (IN-02), replacing the loader's BLOB/CANDIDATE and the record's hard-coded working_tree literal"
  - "AuthorityRecordInvalidError and a validating write_authority_record (IN-01) -- a schema-invalid record can never reach disk"
  - "main() entry point (IN-01) -- generated/demo/demo_0_authority_record.json is reproducible via the venv interpreter's -m hayes_verify.demo0_authority_record invocation"
  - "discovered_path_classifications on every component_inventory row (IN-04/WR-07) -- a discovered directory is classified file by file, never as one tracked unit"
  - "ems.dirty_path_count_unit (WR-06) -- the record names the counted unit"
  - "the regenerated, schema-valid generated/demo/demo_0_authority_record.json"
affects: [16-authority-matrix-and-eligibility, 19-demo0-summary-composition]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Blocked-shape reuse: evaluate_authoritative_population's every refusal branch copies evaluate_population(None, None)'s own field values rather than inventing a measured-looking count or list"
    - "Structural field, then semantic constraint (two-phase schema edit): a new required field is added to the schema and fixture first with a permissive type, confirmed non-breaking, THEN the negative-control test is written and observed genuinely RED against the permissive schema, THEN the field is tightened to its real enum/const -- avoids the additionalProperties:false chicken-and-egg vacuous-RED trap"
    - "Neutralized-schema RED (repository override 7's sanctioned fallback): when the two-phase approach isn't available because the new field and its constraint land in the same edit, deep-copy the already-fixed schema, delete/relax exactly the one constraint under test, and show the mutated record wrongly validates -- proves the control fires without ever reverting a tracked file"

key-files:
  created: []
  modified:
    - src/hayes_verify/demo0_population_gate.py
    - src/hayes_verify/demo0_authority_record.py
    - schemas/demo0_authority_record.schema.json
    - tests/test_demo0_authority_record.py
    - tests/test_demo0_population_gate.py
    - tests/test_demo0_authority_record_schema.py
    - tests/test_demo0_population_gate_mutation_kills.py
    - generated/demo/demo_0_authority_record.json
    - .planning/phases/15-authority-resolution-discovery/15-GAP-RED-OBSERVATIONS.md

key-decisions:
  - "CR-05 closed by honoring D15-01 unchanged, per the plan's own decision-status note: no resolved EMS commit means no blob, so AUTH-03 requires BLOCKED, not a working-tree read promoted to READY."
  - "evaluate_authoritative_population never invents a measured-looking value on refusal -- every blocked shape reuses evaluate_population(None, None)'s own 11 field values, overriding only BLOCKING_REASON plus the two new read_mode/load_error keys."
  - "The schema's population_gate_result.read_mode is an unconditional const 'blob' (not gated behind a READY if/then) -- deliberate, because in the only real path that ever calls write_authority_record (build_authority_record with a resolved commit), read_mode is always 'blob' by construction; a record that would carry a non-blob read_mode is exactly the CR-05 defect this schema exists to catch before it reaches disk."

requirements-completed: [AUTH-01, AUTH-02, AUTH-03, AUTH-04]

# Metrics
duration: ~2h30m
completed: 2026-09-10
---

# Phase 15 Plan 16: Blob-only population authority, validating writer, structured path classifications Summary

**Closed CR-05 (a working-tree read could silently promote to population authority when the EMS commit never resolved), WR-15 (a load failure was reported as the wrong reason code), IN-01/IN-02/IN-04, the record half of WR-06, and the directory half of WR-07 -- then regenerated the committed record through a new named entry point, measuring both repositories' `.git/index` unchanged across the build.**

## Performance

- **Duration:** ~2h30m
- **Started:** 2026-09-10T14:14 UTC (approx, from the pre-regeneration committed record's `generated_at_utc`)
- **Completed:** 2026-09-10T18:39 UTC (the regenerated record's `generated_at_utc`)
- **Tasks:** 3 completed
- **Files modified:** 9 (8 tracked source/test/schema files + 1 committed generated artifact)

## Accomplishments

- `evaluate_authoritative_population` added to `demo0_population_gate.py`: the population gate has no authority at all unless the EMS commit resolved AND the sources it was handed carry `read_mode == READ_MODE_BLOB` -- closing the CR-05 fail-open where an unresolved commit silently fell back to a working-tree (CANDIDATE) read that could still return READY.
- IN-02's one `read_mode` vocabulary (`"blob"` / `"working_tree"`) declared once and used by the loader, the record's source ledger, and the schema -- replacing three incompatible spellings (`"BLOB"`/`"CANDIDATE"` in the loader, a hard-coded `"working_tree"` literal in the record, `"blob"`/`"working_tree"` in the schema).
- WR-15: a load failure (e.g. `LOAD_CATALOG_PARSE_FAILED`) is now recorded under its own `load_error`, both as `BLOCKING_REASON` and as its own field -- never collapsed into the generic `POPULATION_CATALOG_MALFORMED`.
- IN-01: `write_authority_record` validates against the schema before it ever opens the output path (`AuthorityRecordInvalidError` on failure, naming the first error's `json_path`), and a new `main()` entry point makes the committed record reproducible: `./.venv/Scripts/python.exe -m hayes_verify.demo0_authority_record`.
- IN-04 / WR-07 (directory half): every `component_inventory` row now carries `discovered_path_classifications` -- a structured, file-by-file classification list. A discovered directory (component 5's `src/hayes_verify/evaluator_families`) is expanded to one entry per file beneath it (10 files, `__pycache__` excluded), never read as a single tracked/untracked unit. `_component_git_tracking_note`'s free-text prose now derives from this same list, so the two can never diverge.
- WR-06: `ems.dirty_path_count_unit` now names the counted unit (`status_porcelain_entry_untracked_normal`), sourced from `demo0_git_reader.DIRTY_PATH_COUNT_UNIT` and pinned in the schema by a matching `const`.
- The committed record was regenerated through the new entry point. Both repositories' `.git/index` files were measured byte-identical (SHA-256, size, `st_mtime_ns`) immediately before and immediately after the build -- CR-01's fix (plan 15-10) observed on the real `../ems` sibling worktree for the first time since that fix landed, not merely on a scratch fixture.

## Task Commits

1. **Task 1: CR-05 / WR-15 / IN-02 -- blob-only population authority** - `c2ee2b62a5` (feat)
2. **Task 2: IN-01 / IN-04 / WR-06 / WR-07 -- validating writer, entry point, structured path classifications, named count unit** - `f2a9d1a684` (feat)
3. **Task 3: Regenerate the committed record through the entry point** - `2037743c8c` (feat)

**Plan metadata:** (this commit, following this SUMMARY)

## Files Created/Modified

- `src/hayes_verify/demo0_population_gate.py` - `READ_MODE_BLOB`/`READ_MODE_WORKING_TREE`/`POPULATION_AUTHORITY_UNRESOLVED` constants; `evaluate_authoritative_population`; `load_population_sources` emits the new vocabulary
- `src/hayes_verify/demo0_authority_record.py` - `build_authority_record` loads sources only when the EMS commit resolved and calls `evaluate_authoritative_population`; `_source_ledger` uses `READ_MODE_WORKING_TREE`; `AuthorityRecordInvalidError`, `SCHEMA_PATH`, `DEFAULT_OUTPUT_PATH`, validating `write_authority_record`, `main()`; `_discovered_path_classifications`; `_component_git_tracking_note` derives from the classification list; `ems.dirty_path_count_unit` composed
- `schemas/demo0_authority_record.schema.json` - `population_gate_result.read_mode`/`load_error` (required; READY implies `load_error` const null); `ems.dirty_path_count_unit` (const, required); `component_inventory[].discovered_path_classifications` (required array, four-state classification enum, eight-reason enum)
- `tests/test_demo0_authority_record.py` - six new tests (CR-05 x2, WR-15, IN-01 x2, IN-04/WR-07, WR-06)
- `tests/test_demo0_population_gate.py` - one new test (`test_a_non_blob_population_read_is_never_authority`); two existing tests updated to reference the renamed constants
- `tests/test_demo0_authority_record_schema.py` - `_ems()`/`_component_inventory_item()`/`_population_gate_result()` fixtures gained the new required keys; three new tests (CR-05/WR-15 negative control, WR-06 const-match, IN-04/WR-07 negative control)
- `tests/test_demo0_population_gate_mutation_kills.py` - out-of-plan, module-scope literal updated to the renamed constant (see Deviations)
- `generated/demo/demo_0_authority_record.json` - regenerated through `main()`; force-added (`generated/` is gitignored, this one path is tracked per plan 15-08)
- `.planning/phases/15-authority-resolution-discovery/15-GAP-RED-OBSERVATIONS.md` - appended `## Plan 15-16` (Task 1 and Task 2 RED captures; append-only, no other plan's section touched)

## Decisions Made

- CR-05's fix honors D15-01 unchanged (per the plan's own decision-status note): with no resolved EMS commit there is no blob, so AUTH-03 requires `BLOCKED`. This does not conflict with D15-04 (which governs a *resolved* commit that drifts from the pin) or D15-02 (per-row blob/tree divergence, not whole-run population authority). No `checkpoint:decision` was needed, matching the plan.
- Every blocked shape `evaluate_authoritative_population` returns reuses `evaluate_population(None, None)`'s own field values rather than inventing a measured-looking count or list -- so a blocked record's `MISSING_CONTROL_IDS`, `DISCOVERED_CONTROL_COUNT`, etc. are honestly "never measured", not synthesized.
- `population_gate_result.read_mode`'s schema constraint is an unconditional `const: "blob"` (not gated behind the READY `if`/`then`), because the only real path that reaches `write_authority_record` (`build_authority_record` with a resolved commit) always produces `read_mode == "blob"` by construction -- a record carrying anything else is exactly the CR-05 defect the schema exists to catch before it ever reaches disk, whether the gate result is READY or BLOCKED.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug, out-of-plan file] `test_demo0_population_gate_mutation_kills.py`'s module-scope literal**
- **Found during:** Task 1, immediately after renaming the read-mode vocabulary
- **Issue:** `tests/test_demo0_population_gate_mutation_kills.py` (not in this plan's `files_modified`) carries a module-scope assertion, `assert _REAL_SOURCES["read_mode"] == "BLOB"`, that executes at collection time. Once `load_population_sources` stopped emitting the literal `"BLOB"` in favor of `READ_MODE_BLOB` (`"blob"`), every test in that file would fail to collect -- a direct, mechanical consequence of the IN-02 rename, not a new behaviour, and squarely in scope per the deviation rules' "directly caused by the current task's changes" test.
- **Fix:** Updated the one line to `assert _REAL_SOURCES["read_mode"] == g.READ_MODE_BLOB`. No other line in that file changed.
- **Files modified:** `tests/test_demo0_population_gate_mutation_kills.py`
- **Verification:** `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_population_gate_mutation_kills.py --basetemp=.pytest-temp` -- 18 passed
- **Committed in:** `c2ee2b62a5` (part of Task 1's commit)

**2. [Rule 1 - process refinement, disclosed for honesty] Task 1's schema negative control needed a neutralized-schema RED, not a genuine pre-fix RED**
- **Found during:** Task 1, Step D (schema edit)
- **Issue:** `test_a_ready_record_with_a_load_error_or_a_non_blob_read_is_rejected` mutates `population_gate_result.load_error`/`read_mode`, both new fields this task adds to the schema *and* to `_minimal_valid_record()`'s own fixture in the same step. A genuine pre-fix RED against the tracked schema was impossible without also reverting the fixture, which would make the mutation fail for the unrelated "unknown key rejected by `additionalProperties: false`" reason instead of the semantic reason under test.
- **Fix:** Applied repository override 7's sanctioned fallback: a throwaway scratch script (never committed, under the session scratchpad) deep-copies the already-fixed schema, neutralizes exactly the one constraint each leg guards, and shows the mutated record wrongly validates against the neutralized copy -- then a sanity check confirms the same mutations are correctly rejected by the real, unneutralized, tracked schema. Full transcript in `15-GAP-RED-OBSERVATIONS.md` § Plan 15-16 › Task 1.
- **Files modified:** none (scratch script only; `git diff --quiet` on the two tracked files was unaffected by running it)
- **Verification:** neutralized-schema run showed 0 errors on both legs (vacuous without the fix); the same three mutations against the real schema showed `REJECTED (correct)` for all three
- **Committed in:** n/a (RED capture, not code)

**3. [Process improvement, applied for Task 2] The classification/reason enum negative control used a genuine two-phase RED instead of neutralization**
- **Found during:** Task 2, Step E (schema edit)
- **Issue:** Having hit the chicken-and-egg fixture problem once in Task 1, Task 2's `discovered_path_classifications.classification`/`.reason` fields were added to the schema and fixture as a **permissive** structural addition first (`{"type": "string"}`, no `enum`) -- confirmed the full schema test file still passed at that intermediate state -- and only then was `test_a_component_path_classification_outside_the_vocabulary_is_rejected` written and run, genuinely RED against the permissive schema (no neutralization needed). The field was tightened to its real enums afterward.
- **Fix:** n/a -- this is the intended, cleaner RED-capture method; disclosed because it differs from Task 1's approach to the analogous problem.
- **Files modified:** `schemas/demo0_authority_record.schema.json`, `tests/test_demo0_authority_record_schema.py`
- **Verification:** genuine RED (`Failed: DID NOT RAISE <class 'jsonschema.exceptions.ValidationError'>`), then `2 passed` after tightening
- **Committed in:** `f2a9d1a684` (part of Task 2's commit)

## Index Measurements (Task 3, CR-01 observed on the real repositories)

Resolved via `git -C <repo> rev-parse --git-path index`, then measured with a venv-interpreter `-c` one-liner (SHA-256, size, `st_mtime_ns`). No pytest process was running (`tasklist` confirmed) and no `git add`/commit ran between the before/after measurements.

**Before (immediately before running the venv interpreter's `-m hayes_verify.demo0_authority_record` invocation):**

| Repository | Index path | SHA-256 | Size | `st_mtime_ns` |
|---|---|---|---|---|
| hayes-verify | `C:\temp\standars\hayes-verify\.git\index` | `fbbbbc361c750453e198c4f1b6425b4417491bc2f2b02f2f0d3843cdaec024f` | 140360 | 1789065508543684100 |
| ems | `C:\temp\standars\ems\.git\index` | `49f71b301fef23b91ad061820f5c2f9580bd8f8d8aab43876cb57b6e59e9449` | 94516 | 1786980314260298200 |

**After (immediately after the build):**

| Repository | Index path | SHA-256 | Size | `st_mtime_ns` |
|---|---|---|---|---|
| hayes-verify | `C:\temp\standars\hayes-verify\.git\index` | `fbbbbc361c750453e198c4f1b6425b4417491bc2f2b02f2f0d3843cdaec024f` | 140360 | 1789065508543684100 |
| ems | `C:\temp\standars\ems\.git\index` | `49f71b301fef23b91ad061820f5c2f9580bd8f8d8aab43876cb57b6e59e9449` | 94516 | 1786980314260298200 |

Both pairs are byte-identical -- the regeneration wrote to neither repository's index. The `ems` measurement also matches the orchestrator's own dispatch-time baseline exactly (`mtime 2026-08-17 11:25:14.26 -0400`, 94516 bytes, sha256 prefix `49f71b301fef23b9`), confirming `../ems`'s index has not been touched by any activity since the orchestrator's own baseline, not merely across this build.

## Regenerated Record: Key Values and What Changed

**Key values reported (per acceptance criteria):**

```
$ ./.venv/Scripts/python.exe -c "import json; r=json.load(open('generated/demo/demo_0_authority_record.json',encoding='utf-8')); g=r['population_gate_result']; print(g['read_mode'], g['load_error'], r['ems']['dirty_path_count_unit'], all('discovered_path_classifications' in c for c in r['component_inventory']))"
blob None status_porcelain_entry_untracked_normal True
```

- **`ems.resolved_commit`:** `62a8955dc28d9458cd1167fad314926e057c31fc` -- **unchanged** from the pre-regeneration record. `../ems` HEAD has not moved since plan 15-08 first wrote the record.
- **`ems.commit_drift_from_pin`:** `false` -- unchanged (resolved commit still equals `RECORDED_EMS_PIN`).
- **`population_gate_result.DEMO_0_STATUS`:** `READY_FOR_SPECIFICATION` -- unchanged.
- **`population_gate_result.BLOCKING_REASON`:** `null` -- unchanged.
- **`source_ledger` classification tally:** unchanged, 5 `PUBLISHED` / 6 `CANDIDATE` (4 `SOURCE_TRACKED_BUT_MODIFIED`/`SOURCE_UNTRACKED`, 2 `SOURCE_DRAFT_NAMED`) across the 11 cited rows -- the diff touches no `source_ledger` row.
- **`component_inventory` status tally:** unchanged -- all 17 rows' `status` values are identical before and after (14 `found`, 1 `folded-into-sibling`, 1 `absent`; the diff never touches a `status` line).
- **`population_gate_result.read_mode`:** newly added, `"blob"` -- the population gate ran against the pinned commit's blob, not a working-tree read (CR-05).
- **`population_gate_result.load_error`:** newly added, `null` -- the blob read succeeded with no load failure (WR-15).
- **`ems.dirty_path_count_unit`:** newly added, `"status_porcelain_entry_untracked_normal"` -- names the counted unit (WR-06).
- **`ems.filtered_path_patterns`:** changed from `[".pytest"]` to `[".pytest*"]` -- reflects plan 15-10's leading-segment glob fix (IN-03), not a fresh measurement drift.
- **`ems.dirty_path_count_raw`/`dirty_path_count_filtered`:** `116`/`108` -- unchanged (the live `../ems` worktree's dirty-path count happened to be identical at both read times).
- **Every `component_inventory` row:** gained `discovered_path_classifications` (IN-04/WR-07). Component 5 (`evaluator_families`) is now represented by 10 per-file entries (all `CANDIDATE`/`SOURCE_UNTRACKED`) instead of one directory-level tracking note; its `notes` prose is unchanged in substance (now derived from the same 10-entry list rather than independently, but reports the identical set of files). Component 9 (`aa4_live_evaluator`, `absent`) carries an empty `discovered_path_classifications: []`, consistent with its empty `discovered_paths`.
- **`hayes_verify.commit`:** changed across the diff (from `bf1491e47f...` to `f2a9d1a684...`) -- expected: this repository's own HEAD moved forward by this plan's own Task 1/Task 2 commits between the two builds, which is exactly what the field measures.
- **`generated_at_utc`:** changed (timestamp of the new build) -- expected.

## Self-Check: PASSED

- `src/hayes_verify/demo0_population_gate.py` exists, contains `evaluate_authoritative_population`, `READ_MODE_BLOB`, `READ_MODE_WORKING_TREE`, `POPULATION_AUTHORITY_UNRESOLVED` -- FOUND
- `src/hayes_verify/demo0_authority_record.py` exists, contains `AuthorityRecordInvalidError`, `DEFAULT_OUTPUT_PATH`, `Draft202012Validator`, `def main`, `_discovered_path_classifications` -- FOUND
- `generated/demo/demo_0_authority_record.json` regenerated, validates, key values match acceptance criteria -- FOUND
- Commit `c2ee2b62a5` -- FOUND in `git log --oneline`
- Commit `f2a9d1a684` -- FOUND in `git log --oneline`
- Commit `2037743c8c` -- FOUND in `git log --oneline`
