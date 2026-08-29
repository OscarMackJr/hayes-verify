---
phase: 03-real-evidence-acquisition
plan: 02
subsystem: infra
tags: [jsonschema, draft-2020-12, authorization, provenance, pytest]

# Dependency graph
requires:
  - phase: 03-real-evidence-acquisition
    provides: 03-01's widened `checks[].check` enum (8 -> 13) in schemas/aa4_governed_result.schema.json
provides:
  - "AA4-BLUTO-ONE-RUN-002 as a committed, git-provenanced, schema-conformant JSON authorization record instead of only Markdown narrative"
  - "The one-run authorization schema: additionalProperties false, 12-key required array, granted_to/granted_by required-present-but-nullable, explicit status enum, record_kind discriminator"
  - "Six synthetic authorization fixtures under tests/fixtures/aa4_evidence/, reserved-id-prefixed, isolating active/expired/revoked/unattributable/missing-status/missing-granted_to conditions one at a time"
  - "D3-25's named enforcing check for the developer's explicit-null grantee ruling, with an inline non-vacuity control"
  - "D3-26's reserved-prefix guard in both directions (fixtures never real-grant-shaped; no committed artifact outside the fixture directory carries the reserved prefix)"
affects: [03-05-authorization-evaluator, 03-06-authorization-evaluator-tests, 04-run-orchestration]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Committed-artifact-plus-shape-only-schema, mirroring schemas/aa4_ctrl039_target_binding.{schema,}.json (D2-01/D2-02 style, applied per D3-05)"
    - "Required-present-but-nullable field pair (granted_to/granted_by) to make the absent-key-vs-explicit-null distinction structural rather than conventional (D3-07)"
    - "Reserved id prefix + record_kind discriminator, guarded in both directions by a derived (glob/rglob) sweep rather than a hand-written list (D3-26, T-2-43 avoidance)"

key-files:
  created:
    - schemas/aa4_one_run_authorization.schema.json
    - schemas/aa4_one_run_authorization.json
    - tests/fixtures/aa4_evidence/authorization_synthetic_active_NOT_A_REAL_GRANT.json
    - tests/fixtures/aa4_evidence/authorization_synthetic_expired_NOT_A_REAL_GRANT.json
    - tests/fixtures/aa4_evidence/authorization_synthetic_revoked_NOT_A_REAL_GRANT.json
    - tests/fixtures/aa4_evidence/authorization_synthetic_unattributable_NOT_A_REAL_GRANT.json
    - tests/fixtures/aa4_evidence/authorization_malformed_missing_status_NOT_A_REAL_GRANT.json
    - tests/fixtures/aa4_evidence/authorization_malformed_missing_granted_to_NOT_A_REAL_GRANT.json
    - tests/test_aa4_one_run_authorization_artifact.py
  modified: []

key-decisions:
  - "Note field on the record of record cites 03-CONTEXT.md section D3-07 for the grantee-vs-reviewer distinction instead of naming the reviewer role's name, keeping the note free of any personal identifier per D3-25's sweep"
  - "_fixture_is_offending and _contains_reserved_prefix implemented as reusable module-level helpers so both the real assertion and its inline synthetic control call the identical predicate (no duplicated logic that could drift)"

patterns-established:
  - "D3-25-style attribution sweep: sweep the whole raw file text, not just a single field, with a mandatory inline synthetic control proving detection fires on an adjacent-field name"

requirements-completed: [EVIDENCE-02]

# Metrics
duration: 15min
completed: 2026-08-29
---

# Phase 3 Plan 2: AA4-BLUTO-ONE-RUN-002 Authorization Artifact Summary

**Committed AA4-BLUTO-ONE-RUN-002 as a schema-pinned JSON record (expired, unconsumed, null attribution) plus six reserved-prefix synthetic fixtures and an 8-test conformance/attribution/prefix-guard suite, converting D3-07's developer ruling into a named enforcing check.**

## Performance

- **Duration:** ~15 min
- **Started:** 2026-08-29T13:00:57Z (session resume after 03-01)
- **Completed:** 2026-08-29T13:05:30Z
- **Tasks:** 3 completed
- **Files modified:** 9 (2 schema/record, 6 fixtures, 1 test file)

## Accomplishments
- `AA4-BLUTO-ONE-RUN-002` now exists as a committed, schema-conformant JSON record (`schemas/aa4_one_run_authorization.json`) rather than only as Markdown prose across 16 files — `status: "expired"`, `consumed: false`, `granted_to`/`granted_by` explicit `null`, window verbatim `Z`-suffixed from `handoff.md:23`.
- `schemas/aa4_one_run_authorization.schema.json` makes D3-06 (activity never inferred from window) and D3-07 (absent key vs. explicit null) structural: `additionalProperties: false`, a 12-key `required` array, `status` an explicit enum, `granted_to`/`granted_by` typed `["string","null"]` and required-present.
- Six fixtures under `tests/fixtures/aa4_evidence/`, each isolating exactly one governed-stop condition (active/expired/revoked/unattributable/missing-status/missing-granted_to), all under the `FIXTURE-NOT-A-GRANT-` reserved prefix and `FIXTURE_NOT_A_REAL_GRANT` record kind — never colliding with the real `AA4-BLUTO-ONE-RUN-` id shape.
- 8 new tests in `tests/test_aa4_one_run_authorization_artifact.py` pin schema self-validity, positive conformance, the verbatim expired-002 window, D3-25's null-attribution/personal-identifier sweep (with inline synthetic control), the absent-key/explicit-null discriminator, absent-status rejection, and D3-26's reserved-prefix guard in both directions (each with its own inline synthetic offender control).

## Task Commits

1. **Task 1: Author the authorization record schema and the committed AA4-BLUTO-ONE-RUN-002 record of record** - `03de5b6` (feat)
2. **Task 2: Commit the six synthetic authorization fixtures under the reserved id prefix** - `d1e7634836` (test)
3. **Task 3: Write the artifact conformance test, D3-25's attribution sweep, and D3-26's two-directional prefix guard** - `ec17473248` (test)

**Plan metadata:** commit pending (this SUMMARY + STATE/ROADMAP update)

## Files Created/Modified
- `schemas/aa4_one_run_authorization.schema.json` - Draft 2020-12 shape-only schema for the one-run authorization record
- `schemas/aa4_one_run_authorization.json` - the committed authorization of record for AA4-BLUTO-ONE-RUN-002
- `tests/fixtures/aa4_evidence/authorization_synthetic_active_NOT_A_REAL_GRANT.json` - the sole fixture reaching the record-producing path (D3-03)
- `tests/fixtures/aa4_evidence/authorization_synthetic_expired_NOT_A_REAL_GRANT.json` - isolates EVIDENCE_AUTHORIZATION_EXPIRED with attribution present
- `tests/fixtures/aa4_evidence/authorization_synthetic_revoked_NOT_A_REAL_GRANT.json` - isolates EVIDENCE_AUTHORIZATION_NOT_ACTIVE with an open window
- `tests/fixtures/aa4_evidence/authorization_synthetic_unattributable_NOT_A_REAL_GRANT.json` - isolates EVIDENCE_AUTHORIZATION_UNATTRIBUTABLE
- `tests/fixtures/aa4_evidence/authorization_malformed_missing_status_NOT_A_REAL_GRANT.json` - schema-invalid negative control for the absent `status` key
- `tests/fixtures/aa4_evidence/authorization_malformed_missing_granted_to_NOT_A_REAL_GRANT.json` - schema-invalid negative control for the absent `granted_to` key
- `tests/test_aa4_one_run_authorization_artifact.py` - 8 tests: schema self-validity, positive conformance, window pin, D3-25 sweep, D3-07 discriminator, D3-06 absent-status rejection, D3-26 guard both directions

## Decisions Made
- Kept the committed record's `note` field free of any personal identifier by citing `03-CONTEXT.md` section D3-07 rather than naming the CTRL-039 reviewer role's holder — satisfies both the plan's narrative requirement and D3-25's sweep in the same stroke.
- Wrote `_fixture_is_offending` and `_contains_reserved_prefix` as reusable module-level predicates in the test file so the real assertion and its mandatory inline synthetic control invoke literally the same code path, eliminating any chance of the assertion and its control drifting apart.

## Deviations from Plan

**1. [Rule 1 - Bug] Fixed a ruff SIM103 lint failure in the D3-26 direction-one helper**
- **Found during:** Task 3 verification (`./.venv/Scripts/python.exe -m ruff check tests/test_aa4_one_run_authorization_artifact.py`)
- **Issue:** `_fixture_is_offending` used an `if ...: return True` / `return False` pattern ruff's SIM103 flags as collapsible into a direct `return` of the boolean condition.
- **Fix:** Collapsed the final `if REAL_GRANT_ID_PREFIX in raw_text: return True` / `return False` pair into `return REAL_GRANT_ID_PREFIX in raw_text`.
- **Files modified:** `tests/test_aa4_one_run_authorization_artifact.py`
- **Verification:** `./.venv/Scripts/python.exe -m ruff check tests/test_aa4_one_run_authorization_artifact.py` now exits 0; `./.venv/Scripts/python.exe -m pytest tests/test_aa4_one_run_authorization_artifact.py -q` still reports 8 passed.
- **Committed in:** `ec17473248` (Task 3 commit — fixed before commit, so the commit itself is already clean)

---

**Total deviations:** 1 auto-fixed (1 bug, lint-only, no behavior change)
**Impact on plan:** No scope creep. Purely a style fix required by the project's existing ruff configuration.

## Issues Encountered
None.

## Non-Vacuity Demonstration (Task 3 acceptance criterion)

Per the plan's instruction, the sweep helper's non-vacuity was independently demonstrated outside any committed file. A scratch copy of the committed record with an added `grantee_note` field naming a person was written under gitignored `.pytest-temp/`, swept with the same `_contains_personal_identifier` helper the committed test uses, and deleted immediately after:

```
offenders: ['Meara', 'James O']
```

No committed file was modified to perform this check. This is in addition to (not a replacement for) the inline synthetic control that ships inside `test_committed_authorization_grantee_is_null_and_carries_no_personal_identifier` itself.

## Verification Results

- `./.venv/Scripts/python.exe -m pytest tests/test_aa4_one_run_authorization_artifact.py -q` → **8 passed**, 0 failed, 0 errors.
- `./.venv/Scripts/python.exe -m pytest -q` → **322 passed** (baseline 314 from 03-01 + 8 new, per D3-30's floor-not-ceiling policy — no regressions, no pre-existing test disturbed).
- `./.venv/Scripts/python.exe -m ruff check tests/test_aa4_one_run_authorization_artifact.py` → exits 0.
- `./.venv/Scripts/python.exe scripts/validate_contract_bundle.py --root .` → `{"status": "PASS", "contract_count": 5, "errors": []}`.
- `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` → **exit 0** (both byte-unchanged, D3-28/D-01).
- `git check-ignore -v schemas/aa4_one_run_authorization.json tests/fixtures/aa4_evidence/` → **exit 1**, no output — nothing this plan committed is gitignored.

## Phase-Boundary Attestation

No live run, live evidence acquisition, result persistence, GitHub App use against `OscarMackJr/bluto`, workflow dispatch, push, merge, or binding activation occurred while executing this plan. This plan wrote two JSON schema/data files, six JSON fixture files, and one pytest test file — nothing in it imports `hayes_verify`, calls a network-capable module, or touches `contracts/` or `pyproject.toml`. The authorization ledger is unchanged: AA4 executions `0`; `AA4-BLUTO-ONE-RUN-002` expired, unused; Ruby controlled runs `2`; C++ bounded demonstration runs `1`. Committing a record *describing* an expired, unconsumed authorization (`status: "expired"`, `consumed: false`) is not issuing, requesting, reviving, or consuming one — the one-run authorization `AA4-BLUTO-ONE-RUN-002` remains expired and unused.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- `schemas/aa4_one_run_authorization.json`/`.schema.json` are ready for plan 03-05's `AuthorizationProvider` seam to read through — the pure evaluator module reads this record only via an injected Protocol, never a direct file read.
- The six fixtures under `tests/fixtures/aa4_evidence/` give plan 03-06 one isolated condition per test, so each `EVIDENCE_AUTHORIZATION_*` reason code can be asserted independently.
- No blockers. Suite is green at 322 passed, `contracts/` and `pyproject.toml` are byte-unchanged, and the protected Wave 2D worktree's untracked/modified paths were not touched.

---
*Phase: 03-real-evidence-acquisition*
*Completed: 2026-08-29*

## Self-Check: PASSED

All 9 created files verified present on disk; all 3 task commit hashes (`03de5b6`, `d1e7634836`, `ec17473248`) verified present in `git log --oneline --all`.
