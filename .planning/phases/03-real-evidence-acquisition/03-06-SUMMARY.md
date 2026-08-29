---
phase: 03-real-evidence-acquisition
plan: 06
subsystem: testing
tags: [pytest, jsonschema, governance, fixtures, non-vacuity]

# Dependency graph
requires:
  - phase: 03-real-evidence-acquisition
    provides: 03-05's src/hayes_verify/aa4_real_evidence.py -- acquire_governed_evidence, the sixteen EVIDENCE_ codes, PRIMARY_REASON_PRECEDENCE, ALL_REASON_CODES, CHECK_NAMES, normalize_utc_instant, and the four Protocol seams
  - phase: 03-real-evidence-acquisition
    provides: 03-04's aa4_fixture_evidence_provider.py real seam implementations (FixtureAuthorizationSource, CommittedAuthorizationSource, FixtureEvidenceSource, build_fixture_evidence_record, normalize_utc_instant) and the six authorization fixtures / two evidence fixtures
  - phase: 03-real-evidence-acquisition
    provides: 03-03's aa4_evidence_contract.py (evidence_record_errors, contracts_provenance_errors, CONTROL_ID_EMS_FORM)
  - phase: 03-real-evidence-acquisition
    provides: 03-01's widened checks[].check enum (8 -> 13) in schemas/aa4_governed_result.schema.json
provides:
  - "tests/test_aa4_real_evidence.py -- 43 behavioural tests, one dedicated test per D3-10 governed stop plus record-property and envelope-structure suites for EVIDENCE-01..04"
  - "The scenario harness (_run, _codes, _fixed_clock, _raising_seam, _counting_evidence_seam, _empty_evidence_seam, _governed_provenance, _contains_key, _contains_value) reusable by plan 03-07's structural gates if needed"
affects: [03-07-phase-gates, 04-run-orchestration]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "_ENVELOPE_SCENARIOS: a module-level dict of zero-argument scenario builders (label -> callable), parametrized over via pytest.mark.parametrize(sorted(dict)) rather than a hand-written list of envelopes, so test_every_governed_envelope_validates_against_the_shared_schema and test_no_envelope_carries_an_evaluation_result_shape share one derivation instead of drifting"
    - "Boundary-exact clock construction for the Z-vs-+00:00 hazard: the inside-window trial in test_timestamp_offset_form_does_not_change_the_verdict pins the clock digit-for-digit onto the window's own start instant, because a naive lexicographic comparison only diverges when the compared strings are identical except for the suffix -- any other clock value lets date-time digit differences (which sit before the suffix character) decide the outcome regardless of normalization"

key-files:
  created:
    - tests/test_aa4_real_evidence.py
  modified: []

key-decisions:
  - "_run()'s default provenance_provider is a small local _governed_provenance() fake rather than the real GovernedProvenanceSource seam -- the envelope's own provenance field only needs a schema-valid five-key dict, and decoupling it from a real clock/commit-sha pairing keeps every test's stated override minimal (only evidence_provider needs the real FixtureEvidenceSource, since only it produces the contracts-shaped per-record provenance the record-property tests inspect)"
  - "_empty_evidence_seam() is threaded explicitly through every authorization-governed-stop test in Task 1 and every blocked scenario in _ENVELOPE_SCENARIOS, since D3-04 means the fixture seam is never invoked once ANY authorization code fires (tier 1 or tier 2) -- not just the tier-1/absent case -- making real fixture-directory globbing on those paths both unnecessary and slightly misleading about what is actually exercised"
  - "test_promotion_marker_in_a_record_is_refused is a single function iterating the three marker keys plus the passing control, not a parametrized test, matching the plan's <action> prose ('For each, assert... Then assert the passing control') which describes one test performing all four assertions rather than three independent ones"

patterns-established:
  - "Scenario-dict-over-hand-written-list for shared schema/structure sweeps that need to run against every governed-stop path (derivation over enumeration, D3's own established convention, applied at the test-authoring level here rather than the file-surface level)"

requirements-completed: [EVIDENCE-01, EVIDENCE-02, EVIDENCE-03, EVIDENCE-04]

# Metrics
duration: 70min
completed: 2026-08-29
---

# Phase 3 Plan 6: Behavioural Suite for aa4_real_evidence Summary

**43 new tests in `tests/test_aa4_real_evidence.py` prove every D3-10 governed stop reports its own reason code (never collapsing into a neighbor), prove the committed `AA4-BLUTO-ONE-RUN-002` authorization yields `BLOCKED`/`EVIDENCE_AUTHORIZATION_EXPIRED` with `EVIDENCE_AUTHORIZATION_UNATTRIBUTABLE` also reported, and prove every produced record carries a seven-key contracts provenance stamp mutually incompatible with the five-key envelope shape in all four directions -- full suite 349 -> 392 passed, zero source files modified.**

## Performance

- **Duration:** ~70 min (including five non-vacuity demonstrations performed and reverted)
- **Started:** 2026-08-29
- **Completed:** 2026-08-29
- **Tasks:** 3 completed
- **Files modified:** 1 (new)

## Accomplishments

- **Task 1 (8 test functions, 11 collected cases):** one dedicated test per authorization governed stop -- absent, malformed (missing `status` / missing `granted_to`, parametrized), broken clock (raising / non-string / malformed-string, parametrized), unattributable, whitespace-only `granted_to` (CR-01 defect class), revoked-with-open-window, the committed record of record (ROADMAP criterion 2), and absent-vs-expired distinctness. Every test asserts its own code present and the codes it must not produce absent.
- **Task 2 (8 test functions, 15 collected cases):** contracts provenance stamp (seven-key, zero validation errors), the two provenance shapes proved mutually invalid in all four directions (D3-11), positive-path contracts-schema conformance (the `$ref` vacuity-trap-avoiding assertion, D3-14), three specific-message negative validations, `EMS-CTRL-039` control-id form, fixture-prefixed source with an inline offender control, the `Z`/`+00:00` timestamp-form equivalence with a boundary-exact hazard construction (D3-09), and the pure/provider normalizer pin across 8 parametrized inputs.
- **Task 3 (7 test functions, 17 collected cases):** the fixture seam proved never invoked when authorization blocks and proved invoked exactly once when it does not (D3-04); the derived-consequence code proved never to outrank its cause; every check's verdict recorded including passes across three scenarios; the promotion-boundary check proved to fire on three synthetic marker keys with a passing control; every one of ten scenario envelopes validated against the shared schema; the reason vocabulary's tier structure asserted with tiers enumerated explicitly rather than derived; the check-name enum subset relation; and no envelope on any of ten scenarios carrying an evaluation-result shape.
- **Full suite:** 349 (03-05 baseline) -> **392 passed**, 5.09s -- 43 new tests, zero regressions.
- **Zero source files modified** -- `git diff --quiet -- src/hayes_verify/ pyproject.toml tests/test_aa4_launcher_purity.py` exits 0.

## Task Commits

All three tasks were written and verified as one cohesive test module (the harness Task 1 builds is used unchanged by Tasks 2 and 3, and the file was authored in a single pass rather than incrementally), so they land in a single commit rather than three. Each task's content is delineated by an explicit `# ==== Task N ====` section comment in the file for reviewability.

1. **Tasks 1-3: The behavioural suite for `aa4_real_evidence.acquire_governed_evidence`** -- `ab2366c24c` (test)

**Plan metadata:** commit pending (this SUMMARY + STATE/ROADMAP update)

## Files Created/Modified

- `tests/test_aa4_real_evidence.py` (new, 859 lines) -- 43 tests (68 collected cases including parametrization) behaviourally proving EVIDENCE-01 through EVIDENCE-04.

## Decisions Made

See frontmatter `key-decisions`. In brief: the provenance-provider default is a local fake rather than the real seam (only the evidence provider's real seam is needed for record-property assertions); `_empty_evidence_seam()` is used explicitly on every authorization-blocked path per D3-04's "never invoked regardless of which code fired" scope; and `test_promotion_marker_in_a_record_is_refused` is one function rather than three parametrized ones, matching the plan's literal `<action>` prose.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] `test_timestamp_offset_form_does_not_change_the_verdict`'s first draft did not actually exercise the Z-vs-+00:00 hazard**
- **Found during:** Task 2's own non-vacuity demonstration (replacing `normalize_utc_instant` with a pass-through and observing which tests fail).
- **Issue:** The first draft picked a mid-window clock value (`2026-06-01T00:00:00+00:00`) for the "inside window" trial. Because ASCII string comparison decides on the first differing character, and the date-time digits (positions 0-18) sit *before* the suffix character (position 19), any clock value whose digits differ from the window bound's digits decides the raw comparison before the suffix is ever reached -- so a naive, unnormalized implementation would coincidentally pass this specific trial. Confirmed empirically: with the pure module's `normalize_utc_instant` replaced by a pass-through, this test still passed, while `test_pure_and_provider_normalizers_agree` (correctly) failed. A test that cannot fail under the bug it claims to guard against is not a mitigation, per `CLAUDE.md`'s threat-model rule.
- **Fix:** Redesigned the inside-window trial's clock to be pinned digit-for-digit onto the window's own start instant (`2026-01-01T00:00:00+00:00` against a window starting `2026-01-01T00:00:00{Z,+00:00}`) -- the one construction where the compared raw strings are identical except for the suffix, which is the only condition under which `'Z' > '+'` can actually decide a wrong verdict. Re-ran the same pass-through demonstration: the test now fails as required (see Verification Results below).
- **Files modified:** `tests/test_aa4_real_evidence.py` (before the single commit -- fixed and re-verified before committing).
- **Verification:** Re-ran the exact non-vacuity demonstration; `test_timestamp_offset_form_does_not_change_the_verdict` now fails alongside `test_pure_and_provider_normalizers_agree` under the pass-through, and both pass again after restoring `normalize_utc_instant`.
- **Committed in:** `ab2366c24c` (fixed before commit; the committed file never carried the vacuous version).

---

**Total deviations:** 1 auto-fixed, found and fixed during Task 2's own verification, before the commit -- never shipped in a defective committed state.
**Impact on plan:** No scope creep. The fix is internal to one test's clock-value construction and changes no interface or acceptance-criteria-visible behavior; it makes the test's own claim actually true rather than merely passing.

## Issues Encountered

None beyond the one deviation above, itself discovered by following the plan's own required non-vacuity procedure -- which is precisely what that procedure exists to catch.

## Verification Results

### Named test selections (VALIDATION.md rows this plan discharges)

All run individually with `-x`, all exit 0:

| VALIDATION.md row | Test function |
|---|---|
| Row 4 (EVIDENCE-02) | `test_absent_authorization_is_a_tier_one_governed_stop` |
| Row 5 (EVIDENCE-02) | `test_malformed_authorization_is_not_reported_as_expired` |
| Row 6 (EVIDENCE-02) | `test_broken_clock_never_reports_unexpired` |
| Row 7 (EVIDENCE-02) | `test_unattributable_authorization_is_named_distinctly` |
| Row 8 (EVIDENCE-03) | `test_expired_authorization_yields_blocked_never_a_verdict` |
| Row 9 (EVIDENCE-03) | `test_absent_and_expired_are_distinct_reason_codes` |
| Row 2 (EVIDENCE-01) | `test_every_record_carries_a_contracts_provenance_stamp` |
| Row 3 (EVIDENCE-01, EVIDENCE-04) | `test_evidence_provenance_and_envelope_provenance_are_distinct_shapes` |
| Row 10 (EVIDENCE-04) | `test_records_validate_against_the_contracts_evidence_schema` |
| Row 12 (EVIDENCE-04) | `test_contracts_validator_rejects_malformed_record` |
| Row 13 (EVIDENCE-04) | `test_control_id_uses_the_contracts_prefix` |
| Row 14 (EVIDENCE-03) | `test_timestamp_offset_form_does_not_change_the_verdict` |

Plus, from Task 3's acceptance criteria (not separately numbered VALIDATION.md rows but named explicitly): `test_fixture_provider_is_never_invoked_when_authorization_blocks`, `test_acquisition_not_attempted_never_outranks_its_cause`, `test_every_governed_envelope_validates_against_the_shared_schema` (10 parametrized cases) -- all exit 0.

### Non-vacuity demonstrations (five performed, all observed and reverted)

**1. Task 1's demonstration -- absent branch emitting `EVIDENCE_AUTHORIZATION_EXPIRED` instead of `EVIDENCE_AUTHORIZATION_ABSENT`.**
- Before (correct code): 43 passed.
- Mutation applied to `src/hayes_verify/aa4_real_evidence.py`'s `_check_authorization` absent-branch.
- After mutation: `2 failed, 41 passed` -- exactly `test_absent_authorization_is_a_tier_one_governed_stop` and `test_absent_and_expired_are_distinct_reason_codes` failed, matching the plan's required pair exactly (no incidental failures).
- Restored; re-ran: 43 passed; `git diff --quiet -- src/hayes_verify/aa4_real_evidence.py` exits 0.

**2. Task 2's third demonstration -- `normalize_utc_instant` replaced with a pass-through.**
- Before: 43 passed.
- Mutation applied to the pure module's `normalize_utc_instant`.
- After mutation (first draft of the timestamp test, before the Deviation #1 fix above): `8 failed` -- `test_pure_and_provider_normalizers_agree` (all 7 non-trivial parametrized cases) and, incidentally, one `test_broken_clock_never_reports_unexpired` case, but **not** `test_timestamp_offset_form_does_not_change_the_verdict` -- which is what surfaced Deviation #1.
- After the fix (redesigned clock construction) and re-running the same mutation: `9 failed` -- the same set plus `test_timestamp_offset_form_does_not_change_the_verdict`, now correctly included.
- Restored; re-ran: 43 passed; `git diff --quiet -- src/hayes_verify/aa4_real_evidence.py` exits 0.

**3. Task 2's fourth demonstration -- provider stamps the five-key governed provenance onto an evidence record instead of the seven-key contracts one.**
- Before: 43 passed.
- Mutation applied to `src/hayes_verify/aa4_fixture_evidence_provider.py`'s `build_fixture_evidence_record` (swapped `build_contracts_provenance` for `build_governed_provenance`).
- After mutation: `7 failed` -- `test_every_record_carries_a_contracts_provenance_stamp`, `test_evidence_provenance_and_envelope_provenance_are_distinct_shapes`, and `test_records_validate_against_the_contracts_evidence_schema` (the three named in the plan) failed, plus four incidental downstream failures (`test_contracts_validator_rejects_malformed_record`, `test_control_id_uses_the_contracts_prefix`, `test_every_record_source_carries_the_fixture_prefix`, `test_promotion_marker_in_a_record_is_refused`) because the mutation also makes `_ready_static_envelope()`'s own assertion fail (the malformed provenance trips `contract_conformance`, flipping the default scenario to `BLOCKED`) -- an acceptable, expected side effect since the mutation breaks record contract-conformance generally, not narrowly.
- Restored; re-ran: 43 passed; `git diff --quiet -- src/hayes_verify/` exits 0.

**4. Task 3's fifth demonstration -- `EVIDENCE_ACQUISITION_NOT_ATTEMPTED` moved to the front of `PRIMARY_REASON_PRECEDENCE`.**
- Before: 43 passed.
- Mutation applied to `src/hayes_verify/aa4_real_evidence.py`'s `PRIMARY_REASON_PRECEDENCE` tuple.
- After mutation: `4 failed` -- `test_acquisition_not_attempted_never_outranks_its_cause` and `test_expired_authorization_yields_blocked_never_a_verdict` (the two named in the plan) failed, plus two incidental (`test_absent_authorization_is_a_tier_one_governed_stop`, `test_absent_and_expired_are_distinct_reason_codes`) since every blocked-authorization scenario's `primary_reason` is now displaced by the derived code.
- Restored; re-ran: 43 passed; `git diff --quiet -- src/hayes_verify/` exits 0.

**5. Task 3's sixth demonstration -- module calls the evidence seam before evaluating authorization.**
- Before: 43 passed.
- Mutation applied to `acquire_governed_evidence`'s entry point (a call to `_call_fixture_evidence_provider(evidence_provider)` inserted before authorization evaluation).
- After mutation: `1 failed` -- exactly `test_fixture_provider_is_never_invoked_when_authorization_blocks` failed, with no incidental failures.
- Restored; re-ran: 43 passed; `git diff --quiet -- src/hayes_verify/ pyproject.toml tests/test_aa4_launcher_purity.py` exits 0.

### Standard verification

- `./.venv/Scripts/python.exe -m pytest tests/test_aa4_real_evidence.py -q` -> **43 passed**.
- `./.venv/Scripts/python.exe -m pytest -q` -> **392 passed** (349 baseline + 43 new; observed, not assumed, per D3-30).
- `./.venv/Scripts/python.exe -m ruff check tests/test_aa4_real_evidence.py` -> `All checks passed!` (one `PLR0133` finding during authoring -- a direct constant-to-constant comparison in the D3-09 counterexample -- fixed by binding both literals to named variables before comparing; no behavioral change).
- `./.venv/Scripts/python.exe scripts/validate_contract_bundle.py --root .` -> `{"status": "PASS", "contract_count": 5, "errors": []}`.
- `git diff --quiet -- src/hayes_verify/ pyproject.toml tests/test_aa4_launcher_purity.py` -> exit 0.

## Phase-Boundary Attestation

No live run, live evidence acquisition, result persistence, GitHub App use against `OscarMackJr/bluto`, workflow dispatch, push, merge, or binding activation occurred while executing this plan. This plan wrote exactly one new test file that exercises `aa4_real_evidence.acquire_governed_evidence` purely offline, against committed local fixtures (`tests/fixtures/aa4_evidence/`) and injected fakes; the only network- or filesystem-capable code paths reached are the already-shipped, already-tested `aa4_fixture_evidence_provider.py` seams reading files this repository already contains. Every `src/hayes_verify/` file, `pyproject.toml`, and `tests/test_aa4_launcher_purity.py` is byte-unchanged (`git diff --quiet` verified after every non-vacuity demonstration's restoration and again at plan end). Running `test_expired_authorization_yields_blocked_never_a_verdict` against the committed, already-expired `AA4-BLUTO-ONE-RUN-002` record of record reads that record; it does not issue, request, revive, or consume an authorization -- it remains expired and unused. The authorization ledger is unchanged: AA4 executions `0`; `AA4-BLUTO-ONE-RUN-002` expired, unused; Ruby controlled runs `2`; C++ bounded demonstration runs `1`.

## User Setup Required

None -- no external service configuration required.

## Next Phase Readiness

- The behavioural half of Phase 3's test surface is complete: EVIDENCE-01 through EVIDENCE-04 each have dedicated, non-vacuous coverage, and every governed stop D3-10 names reports its own code, proven distinct from its neighbors.
- Plan 03-07 still owns the structural half: Gate B-1 (promotion-surface AST sweep), Gate B-2 (already-passing contract-bundle validation, re-cited here), Gate F-1/F-2/F-3 (import closure, network-import confinement, declared-local-fixture sweep), the D3-29 criterion-3 human checkpoint, and `tests/test_aa4_real_evidence_purity.py` generally -- none of that is in this plan's scope and none of it was built here.
- The scenario harness in this file (`_run`, `_codes`, `_fixed_clock`, `_raising_seam`, `_counting_evidence_seam`, `_empty_evidence_seam`, `_governed_provenance`, `_contains_key`, `_contains_value`, `_ENVELOPE_SCENARIOS`) is available for 03-07 to import or mirror if its structural gates need scenario envelopes, though none of its own named gates currently require one.
- No blockers. Suite is green at 392 passed (349 baseline + 43 new), `contracts/`, `pyproject.toml`, `src/hayes_verify/`, and `tests/test_aa4_launcher_purity.py` are byte-unchanged, and the protected Wave 2D worktree's untracked/modified paths were not touched.

---
*Phase: 03-real-evidence-acquisition*
*Completed: 2026-08-29*

## Self-Check: PASSED

`tests/test_aa4_real_evidence.py` verified present on disk; commit hash `ab2366c24c` verified
present in `git log --oneline --all`.
