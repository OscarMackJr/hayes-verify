---
phase: 15-authority-resolution-discovery
plan: 15
subsystem: testing
tags: [json-schema, negative-controls, authority-record, gap-closure, draft-2020-12]

# Dependency graph
requires:
  - phase: 15-authority-resolution-discovery
    provides: "schemas/demo0_authority_record.schema.json (plan 15-07) and tests/test_demo0_authority_record.py (plan 15-08), both closed over in this gap-closure plan"
provides:
  - "schemas/demo0_authority_record.schema.json -- READY/BLOCKED if/then invariants on population_gate_result, provider_error const null on both identity objects, source_ledger minItems 11 with an admission if/then, VALIDATED_CONTROL_IDS/MISSING_CONTROL_IDS canonical ^EMS-CTRL-[0-9]{3}$ pattern, component_inventory positional spec_item consts via an allOf-wrapped prefixItems, ems.latest_tag nullable with minLength on the string branch only"
  - "tests/test_demo0_authority_record_schema.py -- eleven negative controls (WR-04/WR-05/WR-14), each observed RED (validating) against the unfixed schema before the fix, plus a committed-record positive control"
  - "tests/test_demo0_authority_record.py::_placeholder_offences -- the placeholder sweep extracted to a reusable function, tightened to check both provider_error fields and to restrict the notes exemption to exact-empty values whose own DECLARED_COMPONENTS declaration is also exact-empty (IN-06)"
affects: ["15-16"]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Schema tightening under an interim-data hazard: the schema is tightened and tested against a fresh negative-control fixture AND against the already-committed record, so a tightening that would silently invalidate the real artifact is caught before it ships (measured here, not assumed -- the committed record already satisfied every new invariant, so no interim-state deviation was needed)"
    - "RED-first schema negative controls require running against the exact unfixed file, not an in-memory partially-edited one -- this plan's own executor caught itself editing the schema before capturing RED, and recovered by saving the tightened schema to scratch, restoring the file to its exact last-committed byte state (git diff --quiet confirmed), capturing RED, then reapplying the tightening"
    - "Split single append-only tracking doc into per-task commits by truncating to the task-1 boundary, committing, then restoring the full file for task 2's commit -- git has no native partial-file-hunk staging without interactive git add -p, which this environment doesn't support"

key-files:
  created: []
  modified:
    - schemas/demo0_authority_record.schema.json
    - tests/test_demo0_authority_record_schema.py
    - tests/test_demo0_authority_record.py
    - .planning/phases/15-authority-resolution-discovery/15-GAP-RED-OBSERVATIONS.md

key-decisions:
  - "No interim-state deviation was needed: the committed generated/demo/demo_0_authority_record.json was measured against the tightened schema (test_the_committed_record_still_validates_under_the_tightened_schema, plus the pre-existing test_the_committed_record_validates_against_the_committed_schema) and both pass unchanged -- the record's 11 ledger rows, 80 canonical VALIDATED_CONTROL_IDS, null provider_errors, and 17-in-order component rows already satisfied every new invariant. Plan 15-16 still owns regenerating the record; this plan changed nothing about it."
  - "The notes exemption is keyed off DECLARED_COMPONENTS' own notes field, read by spec_item via a dict comprehension, never hard-coded to component 6 -- measurement found three declared components with an exact-empty notes (spec_item 6, 13, 15), not the one the pre-existing docstring named."
  - "VALIDATED_CONTROL_IDS and MISSING_CONTROL_IDS gained the canonical ^EMS-CTRL-[0-9]{3}$ pattern; DUPLICATE_CONTROL_IDS stays free text per the plan's own instruction, since a duplicate may be a non-canonical string."

requirements-completed: [AUTH-01, AUTH-02, AUTH-03, AUTH-04]

# Metrics
duration: ~50min
completed: 2026-09-10
---

# Phase 15 Plan 15: Authority Record Schema Invariants (WR-04/WR-05/WR-14/IN-06) Summary

**The authority record schema now rejects internally contradictory records structurally -- a READY status with a blocking reason, a BLOCKED status carrying validated IDs, an admitted CANDIDATE/UNRESOLVED ledger row, a populated provider_error, duplicated or reordered component rows, or an empty (as opposed to null) latest_tag -- with eleven negative controls each observed RED against the unfixed schema first, and the currently committed record re-confirmed to still validate.**

## Performance

- **Duration:** ~50 min
- **Completed:** 2026-09-10
- **Tasks:** 2 / 2
- **Files modified:** 4 (`schemas/demo0_authority_record.schema.json`, `tests/test_demo0_authority_record_schema.py`, `tests/test_demo0_authority_record.py`, `15-GAP-RED-OBSERVATIONS.md`)

## Accomplishments

- **`schemas/demo0_authority_record.schema.json` now encodes AUTH-03's READY conditions and AUTH-02's admission rule as `allOf`/`if`/`then` invariants**, not only shape: `population_gate_result` gained a two-branch `allOf` (READY requires `BLOCKING_REASON` const null, exactly 80 unique canonical `VALIDATED_CONTROL_IDS`, empty `MISSING`/`DUPLICATE_CONTROL_IDS`, both counts and both `*_PRESENT` sentinels pinned; BLOCKED requires a real `BLOCKING_REASON` string and zero validated IDs); each `source_ledger` item gained a two-branch `allOf` (admitted rows must be `PUBLISHED`/`ACTIVATED` with a null refusal reason; refused rows must carry a non-empty refusal reason).
- **`hayes_verify.provider_error` and `ems.provider_error` are now `const: null`** (WR-05's schema backstop) -- a record built from a failed identity resolution can no longer validate.
- **`source_ledger` gained `minItems: 11`**, matching the ledger's own real minimum row count.
- **`VALIDATED_CONTROL_IDS` and `MISSING_CONTROL_IDS` items gained `^EMS-CTRL-[0-9]{3}$`**; `DUPLICATE_CONTROL_IDS` stays free text per the plan's explicit instruction.
- **`component_inventory` gained positional `spec_item` consts** via `allOf: [{"prefixItems": [...]}]` (17 entries, `const` 1..17) -- placed in its own schema object so the top-level `items` (not adjacent to this `prefixItems`) still applies shape/`additionalProperties` to every row, per JSON Schema 2020-12 semantics.
- **`ems.latest_tag` is now `["string","null"]` with `minLength: 1`** (WR-14) -- a genuinely tagless repository (D15-18's `None`) validates; an empty string still does not.
- **Eleven negative controls, each observed RED (validating) against the unfixed schema first**, pasted verbatim under `15-GAP-RED-OBSERVATIONS.md` § Plan 15-15 › Task 1, then confirmed rejecting after the fix. A twelfth control (`test_the_committed_record_still_validates_under_the_tightened_schema`) is a positive control, passing both before and after.
- **The placeholder sweep (`tests/test_demo0_authority_record.py`) was refactored into `_placeholder_offences(record) -> list[str]`** behaviour-preserving first (Step A, confirmed green unchanged), then a non-vacuity test was written and observed RED against the unfixed helper (Step B, pasted verbatim, plus a supplementary in-process probe confirming all four sub-cases -- both `provider_error` fields, a wrongly-emptied non-empty-declaration component, and a whitespace-only declared-empty component -- were unflagged on the old logic).
- **`_placeholder_offences` tightened (Step C):** both `provider_error` fields must be `None`; the `.notes` exemption applies only where the value is exactly `""` **and** the row's own `DECLARED_COMPONENTS` entry (looked up by `spec_item`, never hard-coded) also carries `notes == ""`; whitespace-only notes are never exempt (IN-06). Measurement found three declared components with an exact-empty notes -- spec_item 6, 13, and 15 -- not only the one the pre-existing docstring named.
- **The interim-state hazard named in this plan's own dispatch did not materialize.** `generated/demo/demo_0_authority_record.json` (regenerated only in plan 15-16) was checked against the tightened schema by both `test_the_committed_record_still_validates_under_the_tightened_schema` (new) and the pre-existing `test_the_committed_record_validates_against_the_committed_schema`, and both pass. No loosening, no regeneration, no interim-state workaround was needed -- measured, not assumed.
- **`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_authority_record_schema.py tests/test_demo0_authority_record.py --basetemp=.pytest-temp`: 42 passed, 0 failed** (32 in the schema file: 19 pre-existing + 13 new; 10 in the record file: 9 pre-existing + 1 new).
- **All seven `tests/test_demo0_*.py` files together: 131 passed, 0 failed.**
- **Post-commit gates, all green:** `test_lint_line_length_regression.py` (8 passed), `test_demo0_phase_governance.py` (6 passed), `test_portfolio_enforced_claim_gate.py` (14 passed); a manual sweep of both edited `.py` files found no line over 100 characters.
- **Wave 2D fingerprint unchanged** (`e3f9c8934335cc865d929552b411ff96fc5b343e`, same at plan start and plan end). **`../ems/.git/index` unchanged** (94516 bytes, mtime `2026-08-17 11:25:14.26 -0400`, sha256 prefix `49f71b301fef23b9`, all matching the recorded baseline). **Protected-worktree baseline restored to exactly 7 modified / 255 untracked** after both task commits.

## Task Commits

1. **Task 1: WR-04/WR-14/WR-05 -- encode the record's invariants in the schema, one negative control each (RED first)** -- `e5947b2f05` (test)
2. **Task 2: IN-06/WR-04 -- the placeholder sweep checks provider_error and exempts only exact-empty declared-empty notes (RED first)** -- `bb11815aba` (test)

No separate plan-metadata commit -- STATE.md/ROADMAP.md/REQUIREMENTS.md are orchestrator-owned per the repository overrides and are not touched by this executor.

## Files Created/Modified

- `schemas/demo0_authority_record.schema.json` -- READY/BLOCKED `allOf`/`if`/`then` on `population_gate_result`; ledger-row admission `allOf`/`if`/`then`; `provider_error` `const: null` (both objects); `source_ledger.minItems: 11`; canonical ID pattern on `VALIDATED_CONTROL_IDS`/`MISSING_CONTROL_IDS`; `component_inventory` positional `spec_item` consts via `allOf`-wrapped `prefixItems`; `ems.latest_tag` nullable.
- `tests/test_demo0_authority_record_schema.py` -- fixture widened to 11 ledger rows / 80 canonical validated IDs; eleven new negative-control test functions (one parametrized into two cases) plus one new positive control; imports `EXPECTED_CONTROL_IDS` from `hayes_verify.demo0_population_gate`.
- `tests/test_demo0_authority_record.py` -- `_placeholder_offences(record) -> list[str]` extracted and tightened; one new non-vacuity test; imports `DECLARED_COMPONENTS` alongside the existing `COMPONENT_STATUSES` import; `copy` added to imports.
- `.planning/phases/15-authority-resolution-discovery/15-GAP-RED-OBSERVATIONS.md` -- `## Plan 15-15` appended (`### Task 1`, `### Task 2`), append-only, no prior section touched.

## Decisions Made

See `key-decisions` in the frontmatter. The load-bearing one: this plan measured the committed record against the tightened schema rather than assuming it would still validate, and it does -- no interim-state workaround, no loosened constraint, and plan 15-16 still owns regenerating the artifact.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 3 -- procedural, self-caught before any RED was captured] Schema was edited before RED was observed, violating the plan's own RED-first sequencing**
- **Found during:** Task 1, immediately after writing all seven schema edits (Step C) in sequence, before running Step B's negative controls against the unfixed file.
- **Issue:** The plan's own `<action>` ordering is Step A (widen fixture) -> Step B (observe RED) -> Step C (tighten schema). This executor wrote Step C's schema edits first, then recognized the ordering violation before writing or running any negative-control test.
- **Fix:** Saved the fully-tightened schema to a scratch file, wrote the schema back to its exact last-committed byte state (confirmed via `git diff --quiet -- schemas/demo0_authority_record.schema.json`, which exited clean), then wrote and ran the eleven negative controls against the genuinely unfixed file, capturing RED verbatim. Only then reapplied the tightened schema from the scratch copy and re-ran to confirm green.
- **Files modified:** `schemas/demo0_authority_record.schema.json` (net effect identical to the intended tightening; the interim revert-and-reapply left no trace in the working tree).
- **Verification:** `git diff --quiet` confirmed the revert was byte-exact before RED was captured; the reapplied schema was diffed against the scratch copy (identical) and the full test suite re-run green afterward.
- **Committed in:** `e5947b2f05` (Task 1) -- only the correctly-sequenced RED-then-fix history is reflected in `15-GAP-RED-OBSERVATIONS.md`; the schema file's committed content is the tightened version either way.

**2. [Repository override 3, procedural -- git has no interactive per-hunk staging in this environment] `15-GAP-RED-OBSERVATIONS.md`'s append-only doc was split across two commits by truncating and restoring, not by hunk staging**
- **Found during:** Committing Task 1, once both tasks' RED observations were already appended to the same file in one continuous editing pass.
- **Issue:** Task-atomic commits require Task 1's commit to carry only the Task 1 section of the shared tracking doc, but `git add -p` (interactive hunk staging) is unsupported in this environment, and the doc's Task 1 and Task 2 sections were both already written to the working-tree file.
- **Fix:** Saved the full file (both sections) to scratch, truncated the tracked file to end exactly at the Task 1 section's last line, committed Task 1 with the truncated file, then restored the full file from scratch and committed Task 2. `git diff --stat` after the restore confirmed exactly the Task 2 section's line count as the only delta against the Task-1 commit.
- **Files modified:** `.planning/phases/15-authority-resolution-discovery/15-GAP-RED-OBSERVATIONS.md` (final committed content across both commits is identical to writing it in one pass; only the commit boundary was engineered).
- **Verification:** `git diff --stat` after each stage/commit matched the expected insertion count with zero deletions at every step.
- **Committed in:** `e5947b2f05` (Task 1 section) and `bb11815aba` (Task 2 section).

---

**Total deviations:** 2, both procedural and self-caught before any incorrect state was committed. Neither narrows any control this plan ships; both are disclosed because CLAUDE.md's own rule is that a deviation from stated sequencing is a finding even when self-corrected before commit.

## Issues Encountered

None beyond the two procedural items above, both resolved within this plan's own tasks before any commit.

## Measured baseline (repository overrides item 3)

- `git status --porcelain | grep -v '^??' | wc -l` -- **7** at plan start, **7** after both task commits (measured immediately before writing this SUMMARY).
- `git status --porcelain | grep -c '^??'` -- **255** throughout.
- Wave 2D fingerprint (`git diff -- <the seven named paths> | git hash-object --stdin`) -- `e3f9c8934335cc865d929552b411ff96fc5b343e` at plan start, unchanged at plan end.
- `../ems/.git/index` -- 94516 bytes, mtime `2026-08-17 11:25:14.26 -0400`, sha256 prefix `49f71b301fef23b9`, all matching the recorded baseline exactly. `../ems` was never read or written by any command this plan ran.
- `git diff --diff-filter=D --name-only HEAD~2 HEAD` -- empty; no unexpected deletions across either task commit.

## Self-Check

- `schemas/demo0_authority_record.schema.json` -- FOUND, contains `"const": null` for both `provider_error` fields, `minItems: 11` for `source_ledger`, 17 `prefixItems` entries for `component_inventory`
- `tests/test_demo0_authority_record_schema.py` -- FOUND, contains `def test_a_ready_record_with_a_blocking_reason_is_rejected`, 32 passed
- `tests/test_demo0_authority_record.py` -- FOUND, contains `def test_the_placeholder_sweep_rejects_a_populated_provider_error_and_whitespace_notes`, 10 passed
- `.planning/phases/15-authority-resolution-discovery/15-GAP-RED-OBSERVATIONS.md` -- FOUND, contains `## Plan 15-15`
- Commit `e5947b2f05` -- present in `git log --oneline --all`
- Commit `bb11815aba` -- present in `git log --oneline --all`

## User Setup Required

None -- no external service configuration required.

## Next Phase Readiness

WR-04 is closed with one observed-RED negative control per invariant; the schema halves of WR-05 and WR-14, and IN-06's placeholder-sweep widening, are closed alongside it. The currently committed `generated/demo/demo_0_authority_record.json` still validates under the tightened schema -- confirmed, not assumed -- so plan 15-16 (which regenerates the record and adds `write_authority_record` validation, IN-01) inherits a schema whose invariants are already proven firing rather than a schema it must re-derive them against. No blockers identified.

---
*Phase: 15-authority-resolution-discovery*
*Plan: 15*
*Completed: 2026-09-10*
