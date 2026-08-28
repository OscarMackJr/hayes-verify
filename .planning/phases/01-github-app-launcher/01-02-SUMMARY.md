---
phase: 01-github-app-launcher
plan: 02
subsystem: testing
tags: [json-schema, draft-2020-12, jsonschema, contract-validation, aa4]

# Dependency graph
requires: []
provides:
  - "schemas/aa4_governed_result.schema.json — the one envelope shape all four AA4 modules return (D-15)"
  - "Draft 2020-12 $defs/$ref for reason/check/provenance, and allOf/if/then coupling state to reasons"
  - "tests/test_aa4_governed_result_schema.py — schema self-validity, two positive record samples, five negative controls plus a provenance-allowlist control"
affects: [01-03-launcher-module, 01-04-launcher-behavioural-tests, 01-05-launcher-purity-assertions]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Draft 2020-12 $defs/$ref for repeated shapes (reason, check, provenance), first use of $defs in this repo's schemas"
    - "allOf/if/then state-to-reasons coupling makes a silent-default governed record invalid by construction, not merely unasserted"
    - "additionalProperties: false at every object level, mirroring schemas/aa4_release_approver_authority.schema.json"
    - "provenance modeled as a five-key additionalProperties:false allowlist rather than a pass-through of build_provenance()'s seven keys"

key-files:
  created:
    - schemas/aa4_governed_result.schema.json
    - tests/test_aa4_governed_result_schema.py
  modified: []

key-decisions:
  - "mode is a schema const (\"STATIC\"), not a function parameter — a caller-settable mode implies the shape of a live code path even if unimplemented"
  - "provenance is a five-key allowlist (collector, collector_version, repository_commit_sha, collected_at_utc, command_or_method), deliberately excluding build_provenance()'s repository_path_or_url (machine-specific) and tool_versions (no Phase-1 consumer)"
  - "Negative control 4's stray key uses value \"STRAY-TOKEN-SHOULD-NOT-BE-HERE\" rather than a ghs_-prefixed literal, so the test file itself never contains a string matching the project's credential-material sweep pattern"

requirements-completed: [LAUNCH-05, LAUNCH-06]

# Metrics
duration: 15min
completed: 2026-08-28
---

# Phase 01 Plan 02: AA4 Governed-Result Envelope Schema Summary

**Draft 2020-12 JSON Schema for the shared AA4 governed-result envelope (D-15), with `additionalProperties: false` at every level and an `allOf`/`if`/`then` coupling that makes a BLOCKED-with-no-reason or READY_STATIC-with-a-reason record invalid by construction, proven by 9 tests (3 positive, 5 malformation negatives, 1 provenance-allowlist negative).**

## Performance

- **Duration:** ~15 min
- **Started:** 2026-08-28T03:5X (approx)
- **Completed:** 2026-08-28T04:07:44Z
- **Tasks:** 2 completed
- **Files modified:** 2 (both new)

## Accomplishments
- Authored `schemas/aa4_governed_result.schema.json`: 9 required root fields, `mode` pinned to `{"const": "STATIC"}`, `state` closed to `{"enum": ["READY_STATIC", "BLOCKED"]}`, three `$defs` (`reason`, `check`, `provenance`) each with `additionalProperties: false`, and two `allOf`/`if`/`then` conditionals coupling `state` to the `reasons`/`primary_reason` shape.
- Schema passes `Draft202012Validator.check_schema` and mirrors every convention of the only existing AA4 schema (`schemas/aa4_release_approver_authority.schema.json`) — draft 2020-12 `$schema`, `$id` host, sentence-case title, two-space indent, `snake_case` properties — while documenting the two deliberate divergences (`$defs`/`$ref`, `allOf`/`if`/`then`) in a root `description`.
- Built `tests/test_aa4_governed_result_schema.py` with 9 tests: schema self-validity, two positive record samples (`READY_STATIC`, `BLOCKED` DPAPI-failure shape), five parametrized negative controls (reason-on-READY_STATIC, no-reason-on-BLOCKED, `mode: LIVE`, stray root `token` key, invalid `state` value), and a sixth control proving the five-key provenance allowlist rejects an unlisted key (`repository_path_or_url`).
- Verified no Phase-2 target material (`OscarMackJr/bluto`, the immutable revision SHA) and no credential vocabulary (`token`/`jwt`/`client` as JSON keys, `ghs_`/`ghp_`/`github_pat_`/private-key markers) appears in either file.

## Task Commits

Each task was committed atomically:

1. **Task 1: Author the shared AA4 governed-result envelope schema** - `d81c3ea` (feat)
2. **Task 2: Schema conformance test with five negative controls** - `d3f486c` (test)

**Plan metadata:** commit pending (this SUMMARY + STATE/ROADMAP update)

## Files Created/Modified
- `schemas/aa4_governed_result.schema.json` - the shared AA4 envelope schema (D-15): root fields, `$defs.reason`/`$defs.check`/`$defs.provenance`, and the `allOf`/`if`/`then` state-reasons coupling
- `tests/test_aa4_governed_result_schema.py` - `test_schema_is_itself_valid`, `test_ready_static_record_validates`, `test_blocked_dpapi_record_validates`, parametrized `test_schema_rejects_malformed_record` (5 cases), `test_schema_rejects_unlisted_provenance_key`

## Decisions Made
- `mode` encoded as a schema `const` rather than a function parameter (settles the CONTEXT.md discretion item recorded in the plan's `<decisions_settled_here>`).
- `provenance` modeled as a five-key `additionalProperties: false` allowlist rather than a pass-through of all of `build_provenance()`'s keys, so the `SECRET-` provenance canary planned for `01-05` has a structural backstop.
- Negative control 4 (stray root key) uses the literal `token` as the key name and a non-`ghs_`-prefixed placeholder value (`"STRAY-TOKEN-SHOULD-NOT-BE-HERE"`), keeping the test file itself clear of the credential-material regex the plan's own acceptance criteria sweep for.

## Deviations from Plan

None - plan executed exactly as written. One self-correction occurred before any commit was made (see Issues Encountered).

## Issues Encountered
- First draft of the stray-token negative control used the value `"ghs_should_not_be_here"`. Task 2's own acceptance-criteria sweep (`BEGIN (RSA )?PRIVATE KEY|ghs_|ghp_|github_pat_`) correctly flagged it as credential-shaped material, even though it was a synthetic string with no real secret entropy. Replaced with `"STRAY-TOKEN-SHOULD-NOT-BE-HERE"` before the Task 2 commit; re-ran the sweep (0 matches), the full test file (9 passed), and ruff (clean) to confirm the fix didn't change which schema rule is exercised — the mutation still adds a `token` key at the envelope root, which is what `additionalProperties: false` rejects.

## User Setup Required
None - no external service configuration required.

## Next Phase Readiness
- `schemas/aa4_governed_result.schema.json` exists and is proven valid and discriminating; plan `01-03` (the launcher module) can now emit records against a settled envelope shape.
- Plan `01-04`'s behavioural suite can validate real launcher output against this schema using the same `Draft202012Validator` / `utf-8-sig` idiom established here, per the plan's note that literal-sample conformance (this plan) and behavioural conformance (01-04) are deliberately kept separate.
- `pyproject.toml` and `.github/workflows/ci.yml` are byte-unchanged (`git diff --quiet` confirmed). No pre-existing modified/untracked file changed state — only the two planned new paths were touched.

---
*Phase: 01-github-app-launcher*
*Completed: 2026-08-28*

## Self-Check: PASSED

All 2 created files verified present on disk (`schemas/aa4_governed_result.schema.json`, `tests/test_aa4_governed_result_schema.py`).
Both commits (`d81c3ea`, `d3f486c`) verified present in `git log --oneline --all`.
