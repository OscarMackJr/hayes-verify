---
phase: 03-real-evidence-acquisition
plan: 04
subsystem: infra
tags: [pathlib, hashlib, datetime, jsonschema-indirect, pytest, provenance]

# Dependency graph
requires:
  - phase: 03-real-evidence-acquisition
    provides: 03-01's widened `checks[].check` enum (8 -> 13) in schemas/aa4_governed_result.schema.json
  - phase: 03-real-evidence-acquisition
    provides: 03-02's AA4-BLUTO-ONE-RUN-002 authorization artifact and fixture layout under tests/fixtures/aa4_evidence/
  - phase: 03-real-evidence-acquisition
    provides: 03-03's aa4_evidence_contract.py (evidence_record_errors, contracts_provenance_errors, CONTROL_ID_EMS_FORM, CONTRACT_VERSION, WAVE)
provides:
  - "src/hayes_verify/aa4_fixture_evidence_provider.py -- the single deliberately-impure Phase 3 module holding fixture reading, the clock, and both provenance shapes"
  - "Five zero-argument seams: UtcClock, CommittedAuthorizationSource, FixtureAuthorizationSource, FixtureEvidenceSource, GovernedProvenanceSource"
  - "normalize_utc_instant -- the Z/+00:00 canonical-form mapper closing D3-09's hazard"
  - "Two committed observation fixtures (evidence_workflow_ci.json, evidence_branch_protection.json)"
affects: [03-05-real-evidence-governance, 03-06-real-evidence-tests, 03-07-phase-gates, 04-run-orchestration]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Import block grown incrementally per task commit (Task 1: hashlib/json/Path/Final + aa4_evidence_contract minus evidence_record_errors; Task 2 adds collections.abc.Callable, datetime.UTC/datetime, and evidence_record_errors) so each atomic commit stays ruff F401-clean, matching 01-04's convention"
    - "Shared _read_authorization_contract(artifact_path) helper called by both CommittedAuthorizationSource and FixtureAuthorizationSource, so the absent-vs-unparsable classification logic (D-11) cannot drift between the two seams"
    - "Every seam __call__ takes only self; every configurable value bound in __init__, following aa4_git_object_provider.GitObjectSnapshotProvider's construction-time-binding idiom"

key-files:
  created:
    - src/hayes_verify/aa4_fixture_evidence_provider.py
    - tests/fixtures/aa4_evidence/evidence_workflow_ci.json
    - tests/fixtures/aa4_evidence/evidence_branch_protection.json
    - tests/test_aa4_fixture_evidence_provider.py
  modified: []

key-decisions:
  - "test_malformed_fixture_is_classified_not_raised uses monkeypatch.setattr(aa4_fixture_evidence_provider, 'EVIDENCE_FIXTURE_DIR', fixture_dir) to redirect the module's confinement boundary to the scratch tmp_path directory before writing the invalid-JSON fixture there -- otherwise _require_in_fixture_dir (which build_fixture_evidence_record calls unconditionally against the module-global EVIDENCE_FIXTURE_DIR, per the plan's own Task 1 action) would raise FixturePathOutsideEvidenceDirectoryError before the file is ever read, so the test would exercise path confinement rather than the JSON-parse classification its name promises. See Deviations."
  - "evidence_id is deterministic as f'{request_id}-{fixture_path.stem}' -- the plan left the exact derivation to discretion, only requiring it be 'a deterministic value derived from request_id and the fixture stem'"

patterns-established:
  - "Confinement-boundary redirection via monkeypatch.setattr on a module-level Path constant, for tests that need a scratch directory to exercise a downstream failure mode (JSON parsing) without first tripping the module's own boundary guard"

requirements-completed: [EVIDENCE-01, EVIDENCE-04, EVIDENCE-06]

# Metrics
duration: 40min
completed: 2026-08-29
---

# Phase 3 Plan 4: aa4_fixture_evidence_provider.py -- The Single Impure Capability Holder Summary

**A new, deliberately impure `src/hayes_verify/aa4_fixture_evidence_provider.py` assembles thirteen-key contracts-shaped evidence records from two committed observation fixtures through five zero-argument seams (`UtcClock`, `CommittedAuthorizationSource`, `FixtureAuthorizationSource`, `FixtureEvidenceSource`, `GovernedProvenanceSource`), closes the `Z`-vs-`+00:00` normalization hazard, and never raises on a governance-relevant condition -- proved by 13 new tests, both with mandatory non-vacuity demonstrations recorded below.**

## Performance

- **Duration:** ~40 min
- **Started:** 2026-08-29 (session resume after 03-03)
- **Completed:** 2026-08-29
- **Tasks:** 3 completed
- **Files modified:** 4 (all new)

## Accomplishments

- `src/hayes_verify/aa4_fixture_evidence_provider.py` -- the single filesystem-and-clock capability holder for Phase 3. Imports no network-capable module, no `hayes_verify.contracts`/`provenance`/`pilots.github_collectors`, and only `hayes_verify.aa4_evidence_contract` first-party. Confirmed by AST offender sweep: `OFFENDERS: []`.
- Two separate provenance builders per D3-11: `build_contracts_provenance` (seven keys, `repository_path_or_url` present) and `build_governed_provenance` (five keys, `repository_path_or_url` **absent**). Verified `True False` for key presence across the two shapes.
- `build_fixture_evidence_record` assembles a thirteen-key record that validates against the frozen `wave2d_evidence_record.schema.json` with zero errors (`evidence_record_errors(...) == []`), carries `control_id: "EMS-CTRL-039"`, a `fixture:`-prefixed `source` naming a path inside `tests/fixtures/aa4_evidence/`, and a `sha256` reproducible from the record's own `observation` string.
- `_require_in_fixture_dir` confines every fixture read to `EVIDENCE_FIXTURE_DIR`, raising the module-owned `FixturePathOutsideEvidenceDirectoryError` for any path outside it -- proved both as a refusal and against a positive reach.
- `normalize_utc_instant` maps both the 25-character `+00:00` form and the 20-character `Z` form of one instant to the identical canonical string, and returns `None` for a non-instant, an empty string, a whitespace-only string, and a truncated instant -- never a plausible-looking fallback (D-11).
- Five zero-argument seams -- `UtcClock`, `CommittedAuthorizationSource`, `FixtureAuthorizationSource`, `FixtureEvidenceSource`, `GovernedProvenanceSource` -- every `__call__` takes only `self`; every configurable value bound at construction time. `[1, 1, 1, 1, 1]` parameter counts confirmed.
- `_read_authorization_contract` (shared by both authorization seams) distinguishes an absent artifact (`authorization_present: False`, `parse_error: None`) from a present-but-unparsable one (`authorization_present: True`, `authorization: None`, `parse_error` = exception type name) -- classified, never raised (D-11/D-05).
- `FixtureEvidenceSource` derives its file list by globbing `EVIDENCE_FIXTURE_GLOB` (`evidence_*.json`) in sorted order over the fixture directory -- never a hard-coded filename list -- and keeps a non-conformant record alongside its `record_validation_errors` entry rather than dropping it (D-07).
- `tests/test_aa4_fixture_evidence_provider.py` -- 13 tests, one per capability, matching the plan's "Thirteen named tests" `<done>` count exactly.

## Task Commits

1. **Task 1: Commit the observation fixtures and write the provenance builders and record assembly** -- `49e60694b0` (feat)
2. **Task 2: Implement the four zero-argument seams, the clock normalizer, and error classification** -- `2c5e51c3d7` (feat)
3. **Task 3: Write the provider's own test suite, one test per capability** -- `ca8140949d` (test)

**Plan metadata:** commit pending (this SUMMARY + STATE/ROADMAP update)

## Files Created/Modified

- `tests/fixtures/aa4_evidence/evidence_workflow_ci.json` -- committed observation fixture, `evidence_type: "GITHUB_WORKFLOW_CI"`; contains no credential, key material, personal identifier, or `@` character
- `tests/fixtures/aa4_evidence/evidence_branch_protection.json` -- committed observation fixture, `evidence_type: "GITHUB_BRANCH_PROTECTION"`; same content-safety constraints
- `src/hayes_verify/aa4_fixture_evidence_provider.py` -- the single deliberately-impure Phase 3 module: `REPOSITORY_ROOT`, `EVIDENCE_FIXTURE_DIR`, `COMMITTED_AUTHORIZATION_PATH`, `FIXTURE_SOURCE_PREFIX`, `FixturePathOutsideEvidenceDirectoryError`, `_require_in_fixture_dir`, `_repository_relative`, `build_contracts_provenance`, `build_governed_provenance`, `build_fixture_evidence_record`, `normalize_utc_instant`, `_read_authorization_contract`, `UtcClock`, `CommittedAuthorizationSource`, `FixtureAuthorizationSource`, `FixtureEvidenceSource`, `GovernedProvenanceSource`
- `tests/test_aa4_fixture_evidence_provider.py` -- 13 tests covering every capability, each with its own inline non-vacuity control where the plan requires one

## Decisions Made

- `test_malformed_fixture_is_classified_not_raised` redirects the module's confinement boundary via `monkeypatch.setattr(aa4_fixture_evidence_provider, "EVIDENCE_FIXTURE_DIR", fixture_dir)` before writing the invalid-JSON scratch fixture under `tmp_path`. Without this, `build_fixture_evidence_record`'s unconditional call to `_require_in_fixture_dir` (checked against the module-global `EVIDENCE_FIXTURE_DIR`, exactly as Task 1's action specifies) would raise `FixturePathOutsideEvidenceDirectoryError` before the file bytes are ever read -- meaning the test would demonstrate path-confinement refusal, not the JSON-parse classification its name promises. Since `_require_in_fixture_dir` performs a fresh module-namespace lookup of `EVIDENCE_FIXTURE_DIR` on every call (not a bound default argument), the monkeypatch redirects the boundary for the scope of the test only, and the observed `read_error` is confirmed to be exactly `"JSONDecodeError"`.
- `evidence_id` is derived as `f"{request_id}-{fixture_path.stem}"`. The plan left the exact derivation to Claude's discretion, requiring only that it be "a deterministic value derived from request_id and the fixture stem."
- `_read_authorization_contract` is a private module-level helper shared by both `CommittedAuthorizationSource.__call__` and `FixtureAuthorizationSource.__call__`, so the absent-vs-unparsable classification logic cannot drift between the two seams even though the plan describes them as two separate classes.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] `_source_is_offending` test helper's confinement check was inverted on first write**
- **Found during:** Task 3 verification (`./.venv/Scripts/python.exe -m pytest tests/test_aa4_fixture_evidence_provider.py -q`)
- **Issue:** The helper's final line read `return candidate == fixture_dir or fixture_dir in candidate.parents`, which evaluates to `True` when the path *is* inside the fixture directory -- backwards for a function whose contract is "return `True` when the source is offending." Every legitimate `fixture:`-prefixed record was reported as an offender.
- **Fix:** Inverted the final expression to `return not (candidate == fixture_dir or fixture_dir in candidate.parents)`.
- **Files modified:** `tests/test_aa4_fixture_evidence_provider.py`
- **Verification:** `./.venv/Scripts/python.exe -m pytest tests/test_aa4_fixture_evidence_provider.py -q` now reports 13 passed; the fix was made and verified before the Task 3 commit, so the committed state never carried the inverted form.
- **Committed in:** `ca8140949d` (Task 3 commit -- fixed before commit)

**2. [Rule 1 - Bug] `ord("Z") > ord("+")` used instead of a bare string comparison**
- **Found during:** Task 3 verification (`./.venv/Scripts/python.exe -m ruff check tests/test_aa4_fixture_evidence_provider.py`)
- **Issue:** Ruff's `PLR0133` flags a direct two-constant comparison (`"Z" > "+"`) as a lint error.
- **Fix:** Rewrote the assertion as `ord("Z") > ord("+")`, preserving the exact character-code claim D3-09 documents while satisfying the lint rule.
- **Files modified:** `tests/test_aa4_fixture_evidence_provider.py`
- **Verification:** `./.venv/Scripts/python.exe -m ruff check ...` exits 0; the test's assertion still proves the same point.
- **Committed in:** `ca8140949d` (Task 3 commit -- fixed before commit)

---

**Total deviations:** 2 auto-fixed (both bugs found and fixed during Task 3's own verification, before that task's commit; neither shipped in a defective committed state)
**Impact on plan:** No scope creep. Both fixes are internal to the new test file and do not change the plan's module surface, interfaces, or acceptance criteria.

## Issues Encountered

None beyond the two deviations above.

## Non-Vacuity Demonstrations (Task 3 acceptance criteria)

**Demonstration 1 -- `test_every_seam_call_signature_is_zero_argument` (D3-18/T-3-19).** `FixtureAuthorizationSource.__call__` was temporarily changed from `def __call__(self) -> dict:` to `def __call__(self, path=None) -> dict:`. Re-running the named test:

```
FAILED tests/test_aa4_fixture_evidence_provider.py::test_every_seam_call_signature_is_zero_argument
AssertionError: FixtureAuthorizationSource
assert False
 +  where False = _call_signature_is_zero_argument(<class 'hayes_verify.aa4_fixture_evidence_provider.FixtureAuthorizationSource'>)
```

confirmed the failure. The signature was restored to `def __call__(self) -> dict:` and the test re-run:

```
./.venv/Scripts/python.exe -m pytest tests/test_aa4_fixture_evidence_provider.py::test_every_seam_call_signature_is_zero_argument -x -q
1 passed in 0.12s
```

confirming the restore. No committed state carried the widened signature at any point.

**Demonstration 2 -- `test_normalize_utc_instant_maps_both_suffix_forms_to_one_value` (D3-09).** `normalize_utc_instant` was temporarily made a pass-through by inserting `return value` as the function's first executable line. Re-running the named test:

```
FAILED tests/test_aa4_fixture_evidence_provider.py::test_normalize_utc_instant_maps_both_suffix_forms_to_one_value
AssertionError: assert '2026-08-27T17:29:37Z' == '2026-08-27T17:29:37+00:00'
- 2026-08-27T17:29:37+00:00
+ 2026-08-27T17:29:37Z
```

confirmed the failure -- the naive pass-through leaves the two raw forms unequal, exactly the hazard D3-09 names. The `return value` line was removed and the test re-run:

```
./.venv/Scripts/python.exe -m pytest tests/test_aa4_fixture_evidence_provider.py -q
13 passed in 0.23s
```

confirming the full 13-test file is green again. No committed state carried the pass-through form at any point.

## Verification Results

- `./.venv/Scripts/python.exe -c "...__file__..."` -> `C:\temp\standars\hayes-verify\src\hayes_verify\aa4_fixture_evidence_provider.py` (resolves under this checkout, not the shadowing sibling worktree, T-1-28).
- `./.venv/Scripts/python.exe -m pytest tests/test_aa4_fixture_evidence_provider.py -q` -> **13 passed**, 0 failed, 0 errors.
- `./.venv/Scripts/python.exe -m pytest -q` -> **349 passed** (observed; baseline 336 from 03-03 + 13 new, per D3-30's floor-not-ceiling policy -- no regressions, no pre-existing test disturbed).
- `./.venv/Scripts/python.exe -m ruff check src/hayes_verify/aa4_fixture_evidence_provider.py tests/test_aa4_fixture_evidence_provider.py` -> `All checks passed!`.
- `./.venv/Scripts/python.exe scripts/validate_contract_bundle.py --root .` -> `{"status": "PASS", "contract_count": 5, "errors": []}`.
- `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py tests/test_aa4_launcher_purity.py` -> **exit 0** (all three byte-unchanged, D3-19/D3-28/D-01).
- `git status --porcelain contracts/` -> no output (contracts/ byte-unchanged).
- AST offender sweep over `aa4_fixture_evidence_provider.py`: `OFFENDERS: []` -- no network-capable module, no `hayes_verify.contracts`/`provenance`/`pilots.github_collectors`.

## Phase-Boundary Attestation

No live run, live evidence acquisition, result persistence, GitHub App use against `OscarMackJr/bluto`, workflow dispatch, push, merge, or binding activation occurred while executing this plan. This plan wrote two committed observation-fixture JSON files, one new impure Python module, and one new pytest test file -- nothing in the module imports `subprocess`, `socket`, `http`, `urllib`, `requests`, `httpx`, `ftplib`, `telnetlib`, `smtplib`, `asyncio`, `hayes_verify.contracts`, `hayes_verify.provenance`, or `hayes_verify.pilots.github_collectors`, and neither committed file touches `contracts/` or `pyproject.toml`. The observation fixtures describe illustrative CI/branch-protection states with no credential, key material, personal identifier, or `@` character. The authorization ledger is unchanged: AA4 executions `0`; `AA4-BLUTO-ONE-RUN-002` expired, unused; Ruby controlled runs `2`; C++ bounded demonstration runs `1`. Reading the committed, already-expired `AA4-BLUTO-ONE-RUN-002` record of record through `CommittedAuthorizationSource` (as this plan's own test suite does) is not issuing, requesting, reviving, or consuming an authorization -- it remains expired and unused.

## User Setup Required

None -- no external service configuration required.

## Next Phase Readiness

- `aa4_fixture_evidence_provider.py`'s five seams (`UtcClock`, `CommittedAuthorizationSource`, `FixtureAuthorizationSource`, `FixtureEvidenceSource`, `GovernedProvenanceSource`) are ready for plan 03-05's pure `aa4_real_evidence.py` to consume through matching `Protocol` definitions -- the pure module must never import this file directly (Gate F-1/F-2, plan 03-07).
- `normalize_utc_instant` is available for plan 03-05/03-06 to apply the same character-predicate discipline `aa4_live_runtime.py:363-402` established, closing D3-09's hazard at the boundary where the pure module validates a supplied instant's shape.
- `FIXTURE_SOURCE_PREFIX` (`"fixture:"`) and `EVIDENCE_FIXTURE_DIR` are the two constants plan 03-07's Gate F-3 (`test_every_record_source_is_a_declared_local_fixture`) will re-derive independently from the fixture directory.
- No blockers. Suite is green at 349 passed, `contracts/` and `pyproject.toml` are byte-unchanged, and the protected Wave 2D worktree's untracked/modified paths were not touched.

---
*Phase: 03-real-evidence-acquisition*
*Completed: 2026-08-29*

## Self-Check: PASSED

All 4 created files verified present on disk; all 3 task commit hashes (`49e60694b0`, `2c5e51c3d7`, `ca8140949d`) verified present in `git log --oneline --all`.
