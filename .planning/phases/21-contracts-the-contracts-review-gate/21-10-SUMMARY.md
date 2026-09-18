---
phase: 21-contracts-the-contracts-review-gate
plan: 10
subsystem: contracts
tags: [cr-01, wr-03, trailing-newline, json-schema, contract-defs, gap-closure]

# Dependency graph
requires:
  - phase: 21-contracts-the-contracts-review-gate
    plan: 9
    provides: "the committed contract schemas and their three test modules this plan extends
      (21-09 was the last plan to touch this phase before the CR-01/WR-03 gap-closure review)"
provides:
  - "schemas/demo1a_contract_defs.schema.json: $defs.no_control_characters, the shared
    trailing-newline guard every later Phase 22-26 field can reference through allOf"
  - "All nine measured CR-01 fields (target_id, semantic_version, evidence_source_class,
    condition_code, binding_id, repository_relative_path, target_contract's
    repository.repository_name, the profile's profile_id, the package's evidence_record.source)
    structurally rejecting a trailing newline, each with its own named negative control and
    load-bearing leg"
  - "tests/test_demo1a_target_contract_schema.py::test_every_pattern_bearing_string_definition_is_protected
    and its planted-node non-vacuity leg -- a sweep a Phase 22+ field cannot silently bypass"
  - "WR-03 closed: evidence_source_class and condition_code carry minLength 3 / maxLength 64"
affects: [22-*, 23-*, 24-*, 25-*, 26-*, 27-*]

# Actuals (#2632) -- pairs with the plan's estimate to calibrate future estimates.
actuals:
  tokens: 10540
  tasks: 2
  commits: 2
  plan_head_before: 1f23175bb38f9b622506439d0c55355497fe6c26

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "A shared JSON Schema guard ($defs.no_control_characters: a `not` over `{type: string,
      pattern: [C0 range + DEL]}`) referenced through `allOf` from every field whose length is
      genuinely variable, beside an untouched pre-existing `pattern`/`minLength`/`maxLength` --
      the mechanism this plan establishes for every later phase's own pattern-bearing string
      field."
    - "A JSON-Pointer-keyed cross-schema sweep (`_pattern_bearing_string_nodes`, `_is_protected`,
      `_PATTERN_SAMPLES`) that generalises `demo1a_contracts.definition_errors` to an arbitrary
      pointer (not only an immediate `$defs` entry), needed because two of the sixteen
      pattern-bearing nodes are inline `properties` nodes rather than `$defs` entries."
    - "additive-only JSON Schema editing: every new key is inserted immediately after an
      existing key that already carries a trailing comma (so no pre-existing line's punctuation
      needs touching), verified by `git diff --numstat -- schemas/` reporting a deleted-lines
      column of 0 for all four files across both commits."
    - "Load-bearing RED without an unprotected committed schema (Task 2): with the guard already
      committed by Task 1, the load-bearing leg's own PASS (document accepted once the guard is
      popped from an in-memory schema copy) stands in for a failing pytest run, following
      21-04-PLAN.md's own precedent for RESULT-01/RESULT-05."

key-files:
  created: []
  modified:
    - "schemas/demo1a_contract_defs.schema.json"
    - "schemas/demo1a_target_contract.schema.json"
    - "schemas/demo1a_supported_control_profile.schema.json"
    - "schemas/demo1a_assessment_package.schema.json"
    - "tests/test_demo1a_target_contract_schema.py"
    - "tests/test_demo1a_supported_control_profile_schema.py"
    - "tests/test_demo1a_assessment_package_schema.py"
    - ".planning/phases/21-contracts-the-contracts-review-gate/21-RED-OBSERVATIONS.md"

decisions:
  - "The measured population is nine, not the seven 21-REVIEW.md's CR-01 names or the five the
    dispatch brief names -- both undercounts share the same defect but miss the two inline
    `properties` nodes (target_contract's `repository.repository_name`, the package's
    `evidence_record.source`) plus `binding_id`. Re-measured against the committed schemas before
    any edit; RED named exactly these nine."
  - "WR-03's minLength/maxLength on evidence_source_class/condition_code are documented via a new
    $comment key, not by editing the existing description string -- editing description in place
    would show as one deleted + one added line in git's diff, violating the plan's own
    zero-deleted-lines acceptance gate for schemas/. $comment is a standard JSON Schema
    annotation keyword; the pre-existing description text is untouched."
  - "The guard's own inner subschema (`$defs.no_control_characters.not`) is excluded from the
    pattern-bearing-node sweep by pointer, not swept as a tenth unprotected field of its own
    making -- discovered empirically (a naive sweep found 17 nodes, not 16, immediately after
    adding the guard) and fixed before the fix schemas were reintroduced for the GREEN run."

metrics:
  duration: "~50 minutes wall-clock (dominated by two ~27-minute DEMO-0 regressions and one
    ~10.5-minute plan-end tests/test_demo1a_*.py sweep, all required by override 6)"
  completed: "2026-09-17"

status: complete
---

# Phase 21 Plan 10: CR-01 Trailing-Newline Guard, Generalised (Gap Closure) Summary

CR-01 closed with one shared `$defs.no_control_characters` guard wired through `allOf` into all
nine measured unprotected pattern-bearing string fields across the four DEMO-1A contract schemas,
plus WR-03's explicit length bound on `evidence_source_class`/`condition_code` -- every edit
additive (zero deleted lines across all four schema files, both commits), backed by a cross-schema
protection sweep that fails on a planted unprotected field so a Phase 22+ regression cannot repeat
CR-01 silently.

## What this plan closed

**CR-01** (`21-REVIEW.md`): a pattern-only string field accepts a value with a trailing newline
appended, because Python `re`'s `$` anchor matches immediately before a trailing newline even when
the pattern itself never matches one. `$defs.commit_sha`'s own description already named this
defect and closed it for itself with an exact `minLength == maxLength` pin; that fix was never
generalised to the fields whose matched length is genuinely variable.

**WR-03** (`21-REVIEW.md`): `evidence_source_class` and `condition_code` carried no length bound
at all. Folded into the same task, on the same two lines CR-01 already edits, per the plan's own
"Where this plan disagrees with the review" note.

## The measured population, and how it differs from both the review and the dispatch brief

Measured 2026-09-17, over all four `schemas/demo1a_*.schema.json` contract schemas, by the
`_pattern_bearing_string_nodes()` sweep appended to `tests/test_demo1a_target_contract_schema.py`:
**sixteen** nodes declare both `type: string` and a `pattern`. Seven pin `minLength` equal to
`maxLength` and already reject a trailing newline (`commit_sha`, `sha256_hex`, `calendar_date`,
`control_id`, `utc_timestamp`, `run_id`, `evidence_record_id`). The other **nine** did not, before
this plan's fix:

```
demo1a_contract_defs.schema.json#/$defs/target_id
demo1a_contract_defs.schema.json#/$defs/semantic_version
demo1a_contract_defs.schema.json#/$defs/evidence_source_class
demo1a_contract_defs.schema.json#/$defs/condition_code
demo1a_contract_defs.schema.json#/$defs/binding_id
demo1a_contract_defs.schema.json#/$defs/repository_relative_path
demo1a_target_contract.schema.json#/properties/repository/properties/repository_name
demo1a_supported_control_profile.schema.json#/properties/profile_id
demo1a_assessment_package.schema.json#/$defs/evidence_record/properties/source
```

This is the plan's own pre-registered count, confirmed exactly by the RED run below.
`21-REVIEW.md` § CR-01 names seven fields; the dispatch brief names five. Both are undercounts of
the same defect -- the two the review and brief between them miss are the two inline `properties`
nodes (`repository.repository_name`, `evidence_record.source`) rather than shared `$defs` entries,
plus `binding_id`, which the brief's own stated rule ("the protected fields are exactly those whose
`minLength` equals `maxLength`") implies but its list omits.

## What was built

**Task 1** (commit `903fb06078`): the shared guard and all schema wiring.

- `$defs.no_control_characters` added to `demo1a_contract_defs.schema.json`: `{"not": {"type":
  "string", "pattern": "[\u0000-\u001F\u007F]"}}`, rejecting any C0 control character or DEL
  anywhere in a string. The inner `type: string` is load-bearing (documented in the guard's own
  description) so a non-string instance is never double-flagged.
- Six shared `$defs` wired through `allOf`: `target_id`, `semantic_version`,
  `evidence_source_class`, `condition_code`, `binding_id`, `repository_relative_path` (which keeps
  its own pre-existing `not` untouched, guard arriving beside it).
- WR-03: `evidence_source_class` and `condition_code` gain `minLength: 3`, `maxLength: 64`,
  matching their own pattern's `{2,63}` bound, plus a `$comment` explaining the rationale (see
  Deviations -- `description` itself is untouched to preserve the zero-deletion diff).
- Three inline nodes wired through a cross-file `$ref`: `demo1a_target_contract.schema.json`'s
  `repository.repository_name`, `demo1a_supported_control_profile.schema.json`'s `profile_id`,
  `demo1a_assessment_package.schema.json`'s `$defs.evidence_record.properties.source`.
- `tests/test_demo1a_target_contract_schema.py` gained: `_pattern_bearing_string_nodes`,
  `_is_protected`, `_PATTERN_SAMPLES`, `_errors_for_pointer`,
  `test_the_pattern_sample_map_covers_every_pattern_bearing_definition`,
  `test_every_pattern_bearing_string_definition_is_protected`,
  `test_the_protection_sweep_fires_on_a_planted_unprotected_definition`,
  `test_every_pattern_bearing_string_definition_rejects_a_trailing_newline_value`,
  `test_the_control_character_guard_admits_clean_strings_and_every_non_string_instance`,
  `test_a_trailing_newline_in_a_pattern_only_target_field_is_rejected` (2 paths),
  `test_the_trailing_newline_guard_is_load_bearing`,
  `test_no_contract_schema_pattern_uses_a_non_portable_anchor`.

**Task 2** (commit `0c2757fcad`): the profile-side and package-side controls.

- `tests/test_demo1a_supported_control_profile_schema.py` gained
  `test_a_trailing_newline_in_a_pattern_only_profile_field_is_rejected` (6 parametrized paths:
  `profile_id`, `profile_version`, `evidence_source_classes[0]`, `controls[0].collector_id`,
  `controls[0].control_version`, `controls[3].human_review_triggers[0]`),
  `test_the_profile_trailing_newline_guard_is_load_bearing` and
  `test_the_unmutated_profile_fixture_still_validates_with_zero_errors`.
- `tests/test_demo1a_assessment_package_schema.py` gained
  `test_a_trailing_newline_in_a_pattern_only_package_field_is_rejected` (7 parametrized paths:
  `target_binding.target_id`, `evidence_records[0].source`,
  `evidence_records[0].evidence_source_class`, `unresolved_conditions[0].condition_code`,
  `control_results[5].applicability_rule_citations[0].path`,
  `control_results[0].provenance.collector_id`, `control_results[0].control_version`),
  `test_the_package_trailing_newline_guard_is_load_bearing` and
  `test_the_unmutated_package_fixture_still_validates_with_zero_errors`.
- `.planning/phases/21-contracts-the-contracts-review-gate/21-RED-OBSERVATIONS.md` gained two
  appended sections, `## 21-10 Task 1` and `## 21-10 Task 2` (0 deleted lines, 0 CR bytes).

## Verbatim summary lines

**Task 1 RED**, run against the committed (unmodified) schemas, before any schema edit:

```
5 failed, 28 passed in 0.73s
```

failing exactly `test_every_pattern_bearing_string_definition_is_protected`,
`test_every_pattern_bearing_string_definition_rejects_a_trailing_newline_value`,
`test_the_control_character_guard_admits_clean_strings_and_every_non_string_instance`, and the two
parametrized cases of `test_a_trailing_newline_in_a_pattern_only_target_field_is_rejected`
(`target_id`, `repository_repository_name`) -- naming exactly the nine pointers above.

**Task 1 GREEN**, after the fix (zero deleted lines confirmed by `git diff --numstat -- schemas/`
before and `git show --numstat` after commit):

```
33 passed in 0.56s
```

**Task 1 verify one-liner** (`target_id` and `repository.repository_name` mutations both rejected,
clean fixture still zero errors): `1 1 0` / `EXIT=0`.

**Schema-validity + all-three-fixtures one-liner:** `0 0 0` / `EXIT=0`.

**Namespace check** (override 16): no path in either commit outside
`demo1a_checkpoint_ancestry.PHASE_TWENTY_AND_TWENTY_ONE_DEMO1A_PATHS` -- `offending: []` both
times.

**Task 2 profile-side load-bearing leg** (run alone, 2026-09-17):

```
6 passed in 0.35s
```

**Task 2 package-side load-bearing leg** (run alone, 2026-09-17):

```
7 passed in 0.40s
```

**Combined verify** (target + profile + package modules):

```
150 passed in 2.37s
```

**Governance sweep** (`tests/test_demo1a_phase21_governance.py`, which now also sweeps
`21-10-PLAN.md` and both new RED-OBSERVATIONS sections):

```
6 passed in 0.19s
```

**DEMO-0 regression** (override 6, `tests/test_demo0_*.py` + `tests/test_portfolio_enforced_claim_gate.py`),
run once after Task 1's schema change and once more after Task 2:

```
1133 passed in 1596.39s (0:26:36)     # Task 1
1133 passed in 1647.13s (0:27:27)     # Task 2
```

**Plan-end sweep** over all twenty `tests/test_demo1a_*.py` files:

```
657 passed in 632.88s (0:10:32)
```

This differs from both pre-registered baselines (`620 passed` measured at HEAD before this plan;
`1 failed, 619 passed` from 21-09's own sweep) because this plan added new tests to three of the
twenty files (8 new test declarations in the target-contract module, 3 in the profile module, 3 in
the package module -- several parametrized, expanding the collected total well past 620). Zero
failures were observed; per override 13 the observed figure is recorded as measured rather than
reconciled to either baseline.

**Lint / line-length regression**, unchanged from the disclosed pre-existing baseline:

```
1 failed, 7 passed
```

naming only `demo1a_reconciliation.py` (Phase 20 commit `a73344bc27`, ruled "Carry as disclosed
debt" 2026-09-17) -- not this plan's to fix, re-log or chase, and not touched.

## Two disclosed pre-existing failures, as observed

1. `tests/test_lint_line_length_regression.py`: `1 failed, 7 passed`, matching the disclosed
   baseline exactly. Not chased.
2. `tests/test_demo1a_adoption_manifest.py` order-dependent cross-test-isolation failure
   (`.planning/WINDOWS.md` entry id 3, `status: open`): not independently re-measured by this
   plan's own runs, since every `test_demo1a_*.py` sweep this plan ran (both the combined
   three-module verify and the full twenty-file plan-end sweep) reported **zero** failures --
   consistent with the orchestrator's own diagnosis that the failure is a concurrent-pytest
   basetemp collision, not a defect, and this plan ran exactly one pytest process at a time.

## Two Warnings deliberately left open

- **WR-01** (`NOT YET RULED` bare-substring match, `demo1a_profile_consumption_gate.py:150`):
  untouched by this plan's tasks; fails closed.
- **WR-02** (`sorted(duplicated)` without `key=repr` in `profile_semantic_problems`,
  `demo1a_contracts.py:208`): untouched by this plan's tasks; unreachable under the current calling
  contract.

## Deviations from Plan

### Auto-fixed / resolved issues

**1. [Rule 3 - resolved plan self-conflict, override 13] `$comment` instead of editing
`description` for WR-03**
- **Found during:** Task 1, drafting the `evidence_source_class`/`condition_code` edits.
- **Issue:** The plan's action text instructs "Note in each description that these are the
  pattern's own bounds made explicit" -- but editing an existing single-line JSON string value in
  place shows as one deleted line + one added line in `git diff`, which would fail the same task's
  own acceptance criterion requiring a deleted-lines column of `0` for every schema file.
- **Fix:** Added a new `$comment` key (a standard JSON Schema annotation keyword) carrying the
  same substantive explanation, leaving the pre-existing `description` string completely untouched.
  Confirmed additive: `git diff --numstat -- schemas/` reported `0` deleted lines for all four
  files, both before and after commit.
- **Files modified:** `schemas/demo1a_contract_defs.schema.json`.
- **Commit:** `903fb06078`.

**2. [Rule 1 - bug found and fixed before commit] the guard's own inner subschema was briefly a
17th "unprotected" node**
- **Found during:** Task 1, first GREEN run after adding the guard and its nine wirings.
- **Issue:** `$defs.no_control_characters.not` itself declares `type: string` beside a `pattern`
  (the C0/DEL character class), which is exactly what `_pattern_bearing_string_nodes()` searches
  for -- the guard's own enforcement mechanism was being swept as an unprotected field of its own
  making, producing a spurious 17th finding and a `KeyError` in the sample-map test (no sample was
  pinned for the guard's own pattern literal, and none should be).
- **Fix:** `_pattern_bearing_string_nodes` never recurses into the guard's own definition pointer
  (`#/$defs/no_control_characters`), documented inline as a deliberate exclusion. Re-ran: sweep
  reports exactly sixteen nodes again, all tests pass.
- **Files modified:** `tests/test_demo1a_target_contract_schema.py`.
- **Commit:** `903fb06078`.

No other deviations. Every existing `pattern`, `minLength` and `maxLength` literal is unchanged;
no schema line was rewritten, only added.

## Known Stubs

None.

## Self-Check: PASSED

- `schemas/demo1a_contract_defs.schema.json` contains `no_control_characters`: FOUND
- `schemas/demo1a_target_contract.schema.json` `repository_name` carries the cross-file `allOf`
  guard reference: FOUND
- `schemas/demo1a_supported_control_profile.schema.json` `profile_id` carries the cross-file
  `allOf` guard reference: FOUND
- `schemas/demo1a_assessment_package.schema.json` `evidence_record.source` carries the cross-file
  `allOf` guard reference: FOUND
- Commit `903fb06078` (feat, Task 1): FOUND in `git log --oneline --all`
- Commit `0c2757fcad` (test, Task 2): FOUND in `git log --oneline --all`
- `git rev-list --count 1f23175bb38f9b622506439d0c55355497fe6c26..HEAD` = `2`, matching
  `actuals.commits`
