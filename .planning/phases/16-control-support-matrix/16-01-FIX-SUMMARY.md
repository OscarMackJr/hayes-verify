---
phase: 16-control-support-matrix
plan: "01-fix"
subsystem: reconciliation-tooling
tags: [demo0, control-support-matrix, component-discovery, regression-fix, applicability]

requires:
  - phase: 16-control-support-matrix
    plan: "01"
    provides: "src/hayes_verify/demo0_control_support_matrix.py, schemas/demo0_control_support_matrix.schema.json, generated/demo/demo_0_control_support_matrix.json (the artifacts this fix corrects a field name in)"
  - phase: 15-authority-resolution-discovery
    provides: "src/hayes_verify/demo0_component_discovery.py DECLARED_COMPONENTS, generated/demo/demo_0_authority_record.json component_inventory (read-only; never modified by this fix)"
provides:
  - "src/hayes_verify/demo0_control_support_matrix.py -- D16-15 applicability concept field renamed applicability_state -> applicability_classification"
  - "schemas/demo0_control_support_matrix.schema.json -- same rename, required list and property enum"
  - "generated/demo/demo_0_control_support_matrix.json -- regenerated via the module's own named entry point"
  - "tests/test_demo0_control_support_matrix.py -- new test_matrix_module_does_not_perturb_phase_fifteen_component_discovery regression guard"
affects: [16-02, 16-03, 16-04, 16-05, 16-06]

actuals:
  tokens: 24000
  tasks: 1
  commits: 2
  plan_head_before: "ac5bd0a9b2"

tech-stack:
  added: []
  patterns:
    - "Regression guard compares live demo0_component_discovery.discover_all_components output
       against the Phase 15 authority record's component_inventory field-by-field, so any future
       Phase 16+ module accidentally reusing a DECLARED_COMPONENTS signature token fails loudly
       here instead of silently corrupting a closed Phase 15 record"

key-files:
  created:
    - .planning/phases/16-control-support-matrix/16-RED-OBSERVATIONS.md
    - .planning/phases/16-control-support-matrix/16-01-FIX-SUMMARY.md
  modified:
    - src/hayes_verify/demo0_control_support_matrix.py
    - schemas/demo0_control_support_matrix.schema.json
    - generated/demo/demo_0_control_support_matrix.json
    - tests/test_demo0_control_support_matrix.py
    - .planning/phases/16-control-support-matrix/16-06-PLAN.md

key-decisions:
  - "Fixed on the Phase 16 side only, per orchestrator decision: renamed the colliding field
     rather than touching Phase 15's demo0_component_discovery.py, its tests, or the closed
     Phase 15 authority record -- Phase 15 is closed and verified and its component_inventory
     is the reference the fix is measured against, not a file to edit"
  - "Chose applicability_classification as the replacement name after checking it introduces no
     new collision against any of the 17 DECLARED_COMPONENTS signatures (see Signature Check
     below), rather than a shorter or more generic alternative"
  - "Did not edit 16-01-PLAN.md or 16-01-SUMMARY.md -- both are the historical record of what
     plan 16-01 actually specified and produced at the time; this fix's own record lives here
     and in 16-RED-OBSERVATIONS.md instead"
  - "RED-first: the regression test was written and run against the still-unrenamed field before
     any rename was applied, confirming it fails exactly on spec_item 3 with status moved before
     touching the fix, then re-run GREEN after the rename (16-RED-OBSERVATIONS.md has both
     verbatim runs)"

requirements-completed: []

coverage:
  - id: FIX-D1
    description: "The rename restores component 3's live discovery status to folded-into-sibling,
      matching the Phase 15 authority record, and a new regression test pins whole-inventory
      status/discovered_paths equality for all 17 declared components going forward"
    verification:
      - kind: unit
        ref: "tests/test_demo0_control_support_matrix.py::test_matrix_module_does_not_perturb_phase_fifteen_component_discovery"
        status: pass
      - kind: other
        ref: "./.venv/Scripts/python.exe -c \"...discover_all_components(...)['components'] spec_item==3\" -> folded-into-sibling"
        status: pass
    human_judgment: false

duration: ~45min
completed: 2026-09-11
status: complete
---

# Phase 16 Plan 01 Fix: Discovery Token Collision Summary

**Renamed the D16-15 `applicability_state` row field to `applicability_classification` in `demo0_control_support_matrix.py`, its schema and the regenerated artifact -- the old name collided with Phase 15's component-3 `source_token` discovery signature and had silently reclassified that component from `folded-into-sibling` to `moved`.**

## Regression

Measured by the orchestrator before this fix:

```
./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_*.py tests/test_portfolio_enforced_claim_gate.py tests/test_lint_line_length_regression.py --basetemp=.pytest-temp
-> 2 failed, 246 passed
```

Failing: `tests/test_demo0_component_discovery.py::test_an_unreadable_folded_sibling_is_unresolved_not_absent`
and `::test_a_folded_sibling_that_cannot_be_resolved_leaves_the_folded_component_unresolved`, both
`assert 'moved' == 'unresolved'`.

**Root cause.** Phase 15's `demo0_component_discovery.DECLARED_COMPONENTS` declares component 3
(`onboarding/current-policy applicability`) as a `source_token` search for the literal token
`applicability_state` over `src/hayes_verify/**/*.py`, excluding only `orchestration.py` and
`pilots/orchestration.py`, so a zero-match primary search falls through to the
folded-into-sibling check. Plan 16-01's new `demo0_control_support_matrix.py` used that exact
string as a row field name (four occurrences: the `LIFECYCLE_CONCEPT_FIELDS` tuple, the
`RECORDED_ROW_ADDITIONS` tuple, a local variable in the row builder, and the emitted row's own
key). Live `discover_all_components` therefore matched component 3's search inside the new
module and reported it `moved` -> `src/hayes_verify/demo0_control_support_matrix.py`, contradicting
the Phase 15 record (`generated/demo/demo_0_authority_record.json` `component_inventory` records
it `folded-into-sibling` -> `src/hayes_verify/orchestration.py`).

## Fix

1. **Renamed the field** `applicability_state` -> `applicability_classification` (values
   unchanged: `APPLICABILITY_RESOLVABLE` / `APPLICABILITY_UNRESOLVED`) in:
   - `src/hayes_verify/demo0_control_support_matrix.py` -- the `LIFECYCLE_CONCEPT_FIELDS` tuple
     entry, the `RECORDED_ROW_ADDITIONS` tuple entry, the local variable and dict key in the row
     builder.
   - `schemas/demo0_control_support_matrix.schema.json` -- the `required` list entry, the
     `properties` key (enum unchanged), and the `description` field's prose listing the five
     D16-15 concept fields.
   - `generated/demo/demo_0_control_support_matrix.json` -- regenerated through the module's own
     validated writer: `./.venv/Scripts/python.exe -m hayes_verify.demo0_control_support_matrix`
     (exit 0), never hand-edited.
   - `tests/test_demo0_control_support_matrix.py` carried no literal occurrence of the old field
     name (it reads `m.RECORDED_ROW_ADDITIONS` generically), so no rename was needed there beyond
     the new regression test's own prose, which was written to avoid repeating the collided
     literal string (so it does not itself trip the fix's own verification grep).

2. **Signature check.** Checked every one of the 17 `DECLARED_COMPONENTS` entries' signature
   (`module_symbol`, `schema_id`, `registry_key`, `directory_shape`, `file_content`, `filename`,
   `source_token`) against the new module's full text, the new schema file, and the regenerated
   generated artifact, before settling on `applicability_classification`:
   - Component 2 (`run_evaluation`, `defines_symbol` + `imported_by cli.py`): grepped the new
     module for `run_evaluation` -- zero occurrences.
   - Component 3 (`applicability_state`, `source_token`): the one collision this fix corrects.
   - Component 4 (`EvaluatorRegistry`, `defines_symbol`): zero occurrences in the new module.
   - Component 6 (`collect_repository_evidence`, `defines_symbol`): zero occurrences.
   - Components 7, 8, 10 (`aa4_real_evidence`, `aa4_live_runtime`, `aa4_run_orchestration`,
     `module_stem` match on filename): the new module's filename
     (`demo0_control_support_matrix.py`) does not match any of these stems.
   - Component 9 (`live_evaluat` content token swept over every `.py` file under
     `src/hayes_verify`, plus a `scoped_content_glob="aa4_*.py"` check the new filename does not
     match anyway): grepped the new module for `live_evaluat` -- zero occurrences.
   - Component 11 (schema `$id` containing `result` or `evidence`, over `schemas/` and
     `contracts/schemas/`): the new schema's `$id` is
     `https://hayes-verify.local/schemas/demo0_control_support_matrix.schema.json` -- contains
     neither substring.
   - Component 12 (registry-key JSON with top-level keys `result_states` and
     `evaluation_states`, over `contracts/`, `schemas/`, `generated/`): measured the generated
     artifact's top-level keys directly -- `schema_version, hayes_verify_commit, ems_commit,
     authority_record_path, published_source_ledger, published_rules_files,
     registry_header_findings, lifecycle_concept_fields, validation, derived_counts, rows` --
     neither key present; same check against the schema file's own JSON.
   - Component 13 (`consumer_manifest`, filename stem, `contracts/` only): new files are not
     under `contracts/`.
   - Component 14 (`record_kind == AUTHORIZATION_OF_RECORD`, over `schemas/`, `contracts/`,
     `generated/`): measured `record_kind` count in the generated artifact directly -- `0`.
   - Component 15 (`*.candidate.json` filename glob, `generated/` only): the generated filename
     is `demo_0_control_support_matrix.json`, does not match.
   - Components 16, 17 (exact `schema_id` string match against two specific certification/
     authorization schema URLs): the new schema's `$id` is neither string.
   - Components 1, 5 (entry-point script name, directory-shape over a specific named directory):
     neither applies to a single new module file.

   No collision other than component 3 was found. `applicability_classification` was then
   confirmed to contain no `DECLARED_COMPONENTS` token as a substring.

3. **Regression guard.** Added
   `test_matrix_module_does_not_perturb_phase_fifteen_component_discovery` to
   `tests/test_demo0_control_support_matrix.py`: runs
   `demo0_component_discovery.discover_all_components(repository_root=REPO_ROOT)` and asserts,
   for every one of the 17 `spec_item`s, that the live `status` and `discovered_paths` equal the
   corresponding entry in `generated/demo/demo_0_authority_record.json`'s `component_inventory`.
   Measured before writing the test that whole-inventory equality holds for all 16 other
   components even with the pre-fix regression present, so the assertion is the full equality
   check, not the narrower discovered-paths-only fallback the task allowed for pre-existing
   drift. Observed RED against the still-unrenamed field (`AssertionError: (3, 'moved',
   'folded-into-sibling')`), then GREEN after the rename. Both runs are recorded verbatim in
   `.planning/phases/16-control-support-matrix/16-RED-OBSERVATIONS.md` under "Deviation fix --
   16-01 discovery token collision".

4. **Plan text.** Updated `.planning/phases/16-control-support-matrix/16-06-PLAN.md` line 127
   (the one other occurrence of the old field name found by
   `git grep -rn applicability_state .planning/phases/16-control-support-matrix/`) so a
   downstream executor reads the corrected field name. Verified byte-for-byte that the edit
   introduced no line-ending change: CRLF count 0 -> 0, bare-LF count 320 -> 320 (unchanged line
   count), size 21884 -> 21893 bytes (+9, exactly the length difference between
   `applicability_state` and `applicability_classification`). `16-01-PLAN.md` and
   `16-01-SUMMARY.md` were left untouched, as the orchestrator directed -- they are the
   historical record of what plan 16-01 specified and produced.

## Verification

All run sequentially, one pytest process at a time, per repository invariant T-1-11 (protected
worktree, no full-suite run):

- `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_*.py
  tests/test_portfolio_enforced_claim_gate.py tests/test_lint_line_length_regression.py
  --basetemp=.pytest-temp` -> **249 passed, 0 failed** (was 246 passed / 2 failed before the
  fix; +1 net test from the new regression guard, +2 from the two component-discovery tests this
  fix's regression itself was breaking).
- `./.venv/Scripts/python.exe -c "from pathlib import Path; import
  hayes_verify.demo0_component_discovery as d; r=d.discover_all_components(repository_root=Path('.'));
  print(r['status_counts']); print([(c['spec_item'],c['status']) for c in r['components'] if
  c['spec_item']==3])"` -> `{'found': 15, 'folded-into-sibling': 1, 'absent': 1}` and
  `[(3, 'folded-into-sibling')]`.
- `./.venv/Scripts/python.exe -m ruff check src/hayes_verify/demo0_control_support_matrix.py
  tests/test_demo0_control_support_matrix.py` -> `All checks passed!`.
- `git grep -n "applicability_state" -- src/hayes_verify/demo0_control_support_matrix.py
  schemas/demo0_control_support_matrix.schema.json
  generated/demo/demo_0_control_support_matrix.json tests/test_demo0_control_support_matrix.py`
  -> no output (grep exit 1).
- `git ls-files -- registry/` unchanged; `git diff --quiet -- registry/` clean; no path under
  `../ems` written.

## Task Commits

1. **Fix: rename `applicability_state` to `applicability_classification` across the module,
   schema, generated artifact, regression test, and one plan reference** -
   `18336cc1c9` (fix)

_Note: this is a single-task deviation fix, not a `PLAN.md`-driven plan; one commit for the
code/test/artifact change, this SUMMARY as a separate `docs` commit._

## Files Created/Modified

- `src/hayes_verify/demo0_control_support_matrix.py` - field rename (4 sites)
- `schemas/demo0_control_support_matrix.schema.json` - field rename (required list, property key,
  description prose)
- `generated/demo/demo_0_control_support_matrix.json` - regenerated via the named entry point
- `tests/test_demo0_control_support_matrix.py` - new regression guard test, plus the
  `demo0_component_discovery` import
- `.planning/phases/16-control-support-matrix/16-06-PLAN.md` - one field-name reference corrected
- `.planning/phases/16-control-support-matrix/16-RED-OBSERVATIONS.md` - created; RED and GREEN
  runs for the new regression test recorded verbatim

## Decisions Made

See `key-decisions` in frontmatter.

## Deviations from Plan

Not applicable in the usual sense -- this entire unit of work is itself a Rule 1 deviation fix
for a regression plan 16-01 introduced in its own prior execution, dispatched directly by the
orchestrator rather than through a `PLAN.md`. No further deviations occurred while executing it:
the fix matched the orchestrator's prescribed scope exactly (rename only, no Phase 15 changes,
no widening).

## Issues Encountered

None. The rename was mechanical once the four module sites and the schema's three sites were
located, and the regression test's RED/GREEN cycle behaved exactly as predicted from the
root-cause analysis.

## User Setup Required

None.

## Next Phase Readiness

- Plans `16-02` through `16-06` read `applicability_classification` as the correct field name
  going forward; `16-06-PLAN.md`'s own reference is now consistent with the code.
- The new `test_matrix_module_does_not_perturb_phase_fifteen_component_discovery` regression
  guard now runs as part of `tests/test_demo0_control_support_matrix.py`'s suite on every future
  change to this module, so a future field or constant reusing a `DECLARED_COMPONENTS` token
  fails this test immediately rather than silently corrupting the Phase 15 record again.
- No blockers for `16-02`.

## Self-Check: PASSED

- `src/hayes_verify/demo0_control_support_matrix.py` - FOUND, field renamed
- `schemas/demo0_control_support_matrix.schema.json` - FOUND, field renamed, valid JSON
- `generated/demo/demo_0_control_support_matrix.json` - FOUND, regenerated, 81 occurrences of
  `applicability_classification`, 0 of `applicability_state`
- `tests/test_demo0_control_support_matrix.py` - FOUND, new test present and passing
- `.planning/phases/16-control-support-matrix/16-RED-OBSERVATIONS.md` - FOUND
- Commit `18336cc1c9` - FOUND in `git log --oneline --all`
- `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_*.py
  tests/test_portfolio_enforced_claim_gate.py tests/test_lint_line_length_regression.py
  --basetemp=.pytest-temp` - 249 passed, 0 failed
- `git status --porcelain -- registry/` shows only pre-existing untracked Wave 2D noise, no
  tracked-file modification

---
*Phase: 16-control-support-matrix*
*Completed: 2026-09-11*
