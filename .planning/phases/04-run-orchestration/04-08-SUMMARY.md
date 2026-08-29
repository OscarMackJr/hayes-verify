---
phase: 04-run-orchestration
plan: 08
subsystem: testing
tags: [ast-analysis, purity-gate, threat-model-verification, aa4]

# Dependency graph
requires:
  - phase: 04-run-orchestration (plan 04-05)
    provides: src/hayes_verify/aa4_run_orchestration.py, the pure decision module
  - phase: 04-run-orchestration (plan 04-07)
    provides: the 50-test behavioural suite proving ORCH-04/05/06
provides:
  - "tests/test_aa4_run_orchestration_purity.py: every structural gate this phase's threat models cite -- analyser-identity pin, tree-derived file surface, Gates F-1/F-2, the provider non-import gate, the sole-writer sweep, Gate B-1, the wave2d-evaluation-result boundary, D4-14's reserved-prefix extension, and the plan-threat-model gate-name existence check"
  - "A corrected 04-04-PLAN.md threat-model row (T-4-22), fixing a real instance of the T-1-07 failure class found by this plan's own gate-name existence test"
affects: [04-09]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Gate F-1 for a module with a sanctioned first-party import: assert_pure's blanket tops <= ALLOWED_IMPORTS check cannot express a single-import exception, so the gate is built directly on import_closure with the exception set aside before the subset check, plus each capability-bearing module named and ruled out individually"
    - "Plan-threat-model gate-name existence check built as a live extraction (regex over every 04-*-PLAN.md's <threat_model> block) rather than a hand-typed tuple, so the check itself cannot silently drift out of sync with the plans it audits"
    - "Literal-arm exclusion scoped by file for an incidental, unrelated occurrence of a forbidden literal (\"PROMOTED\" as an arbitrary unlisted-key test value), never by symbol, mirroring the _D316_BEHAVIOURAL_PROOF_ENTRY precedent"

key-files:
  created:
    - tests/test_aa4_run_orchestration_purity.py
  modified:
    - .planning/phases/04-run-orchestration/04-04-PLAN.md

key-decisions:
  - "Gate F-1 (test_orchestration_import_closure_is_allowlisted) does not call assert_pure directly against aa4_run_orchestration.py -- empirically confirmed (via pytest.raises, asserted inline in the test itself) that assert_pure's blanket tops <= ALLOWED_IMPORTS rule has no exception for D4-08's one sanctioned first-party import and raises AssertionError: disallowed imports: ['hayes_verify']. Built the constructive equivalent instead: import_closure's tops with the hayes_verify exception set aside must be <= ALLOWED_IMPORTS, no dynamic call site may exist, and eight named capability modules must each be absent."
  - "Corrected 04-04-PLAN.md's T-4-22 threat-model row before writing the gate-name existence test that would otherwise fail against it: that row cited tests/test_aa4_run_record_sink.py::test_validator_returns_a_verdict_and_never_raises, a test 04-04's own Task 3 execution split into four named tests (04-04-SUMMARY.md Deviations, Rule 1) without updating the citing row -- a real instance of the T-1-07 class CLAUDE.md exists to police, found by this plan's own gate before its own commit, not synthetically."
  - "The plan-threat-model gate-name existence check excludes 04-09-PLAN.md from its scan (named explicitly as _DEFERRED_PLAN_AUDIT_ENTRIES with the reason): 04-09-PLAN.md's own threat model cites tests/test_aa4_run_orchestration_checkpoint_record.py, the seventeenth Phase 4 file that plan's own Task 1 creates in the same commit it enumerates. At this plan's execution time that file does not exist, so including it would fail the gate for a file that is scheduled, not abandoned. The phase's own T-1-07 threat-register row records that the full audit including 04-09 is that plan's own Task 2 step 8."
  - "test_no_phase_four_file_reaches_a_promotion_surface's literal arm excludes tests/test_aa4_run_record_sink.py and tests/test_aa4_sealed_run_record_schema.py by file (not tests/test_aa4_run_orchestration_purity.py's usual self-exclusion) -- both carry the raw string \"PROMOTED\" purely as an arbitrary value proving aa4_sealed_run_record.schema.json's additionalProperties:false rejects an unlisted key, unrelated to any Wave 2D promotion surface. Measured directly by inspection before writing the exclusion, not assumed."
  - "test_phase_four_emits_no_evaluation_result keys its dict-literal arm on the PAIR {result_state, evaluation_state} appearing together, not the bare result_state literal -- Phase 4's own sealed-record schema legitimately carries result_state alone (paired with execution_state, never evaluation_state), so a bare-literal check would fire on Phase 4's own correct code. Confirmed by inspection that no Phase 4 file ever uses evaluation_state at all."

requirements-completed: [ORCH-01, ORCH-04, ORCH-05, ORCH-06]

# Metrics
duration: 45min
completed: 2026-08-29
---

# Phase 04 Plan 08: Run-Orchestration Structural Gates Summary

**Built `tests/test_aa4_run_orchestration_purity.py` (12 tests, all of Phase 4's structural claims), and in the process found and corrected a real instance of the T-1-07 "mitigation naming an unwritten check" failure in 04-04-PLAN.md's own threat model.**

## Performance

- **Duration:** ~45 min
- **Completed:** 2026-08-29T22:29:58Z
- **Tasks:** 3/3 completed (plus one preparatory correction commit between Tasks 2 and 3)
- **Files modified:** 2 (1 created, 1 corrected)

## Accomplishments

- `tests/test_aa4_run_orchestration_purity.py` — twelve tests carrying every gate this phase's threat models cite:
  - **Task 1:** `test_purity_analyser_is_the_launcher_gates_analyser` (analyser-identity pin), `test_phase_four_file_surface_is_derived_from_the_tree` (T-2-43's real mitigation — the sixteen-file surface derived by name marker and fixture-directory membership, not enumerated against itself), `test_phase_four_files_exist_and_carry_no_key_material`.
  - **Task 2:** `test_orchestration_import_closure_is_allowlisted` (Gate F-1, rebuilt for the one sanctioned first-party import), `test_orchestration_does_not_import_its_providers` (the AST import-target gate permitting exactly `hayes_verify.aa4_real_evidence`), `test_normalize_utc_instant_is_imported_not_reimplemented`, `test_phase_four_network_capable_imports_are_confined` (Gate F-2), `test_sink_module_is_the_only_writer_in_phase_four` (the phase's new gate — write capability confined to exactly one file).
  - **Task 3:** `test_no_phase_four_file_reaches_a_promotion_surface` (Gate B-1, three independent arms), `test_phase_four_emits_no_evaluation_result`, `test_reserved_prefix_covers_run_ids_and_envelope_fixtures` (D4-14, extended to run records and envelope fixtures), `test_phase_four_gate_names_referenced_by_plan_threat_models_all_exist` (the standing correction for the `CLAUDE.md` failure — extracted 72 `tests/...::test_...` references from every non-deferred `04-*-PLAN.md`'s `<threat_model>` block and confirmed every one exists).
- A corrected `.planning/phases/04-run-orchestration/04-04-PLAN.md` (T-4-22 row), fixing a real citation of a test name that was never written under that name — the exact failure class this plan's own gate exists to catch, found before that gate's own commit.

## Task Commits

1. **Task 1: The analyser-identity pin, the tree-derived file surface, and the key-material sweep** - `dca7d47cf2` (test)
2. **Task 2: Gates F-1 and F-2, the provider non-import gate with its one sanctioned exception, and the sole-writer sweep** - `1afe3b5bef` (test)
3. **Preparatory correction (Rule 1 bug fix, discovered while building Task 3): T-4-22's mitigation cell in 04-04-PLAN.md** - `aaba487556` (docs)
4. **Task 3: Gate B-1, the reserved-prefix coverage for run records and envelope fixtures, and the threat-model gate-name existence check** - `e77a931382` (test)

**Plan metadata:** committed alongside this SUMMARY (see final commit).

## Files Created/Modified

- `tests/test_aa4_run_orchestration_purity.py` — every structural gate Phase 4's threat models cite, 12 tests
- `.planning/phases/04-run-orchestration/04-04-PLAN.md` — T-4-22's mitigation cell corrected to name the four tests actually written

## Decisions Made

See `key-decisions` in frontmatter. In summary: Gate F-1 could not literally call `assert_pure` (it raises on the one sanctioned first-party import D4-08 requires), so the gate was rebuilt directly on `import_closure` with the exception set aside; a genuine T-1-07 drift was found and fixed in 04-04-PLAN.md before Task 3's own gate could pass; 04-09-PLAN.md is explicitly excluded from the gate-name scan (its own seventeenth file does not exist yet); and two incidental, unrelated occurrences of the literal `"PROMOTED"` were excluded from Gate B-1's literal arm by file, with the reason recorded inline.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] `assert_pure` cannot be called directly against `aa4_run_orchestration.py`**
- **Found during:** Task 2, while implementing Gate F-1 per the plan's literal instruction ("Apply `assert_pure` to `src/hayes_verify/aa4_run_orchestration.py`")
- **Issue:** `assert_pure`'s blanket `tops <= ALLOWED_IMPORTS` rule treats any first-party import as disallowed, sanctioned or not. `aa4_run_orchestration.py` has exactly one sanctioned first-party import (`normalize_utc_instant` from `hayes_verify.aa4_real_evidence`, per D4-08), so calling `assert_pure` directly raises `AssertionError: hayes_verify.aa4_run_orchestration: disallowed imports: ['hayes_verify']` — confirmed empirically before writing any gate code.
- **Fix:** Built `test_orchestration_import_closure_is_allowlisted` on `import_closure` directly (the same proved function `assert_pure` itself uses): the closure's tops with the sanctioned `hayes_verify` exception set aside must be `<= ALLOWED_IMPORTS`; no dynamic/forbidden call site may exist; and eight named capability-bearing modules (`pathlib`, `io`, `os`, `json`, `hashlib`, `datetime`, `jsonschema`, `referencing`) must each be individually absent. The empirical `pytest.raises` proof that `assert_pure` cannot be called directly is asserted inline in the test itself, not merely described in prose.
- **Files modified:** `tests/test_aa4_run_orchestration_purity.py`
- **Verification:** `pytest tests/test_aa4_run_orchestration_purity.py::test_orchestration_import_closure_is_allowlisted -x -q` → 1 passed. Non-vacuity: adding `import hayes_verify.orchestration` to the pure module made this test (and the sole-writer sweep) fail for the wrong module, restoring to green after reverting.
- **Committed in:** `1afe3b5bef` (Task 2 commit)

**2. [Rule 1 - Bug] 04-04-PLAN.md's T-4-22 row named a test that was never written under that name**
- **Found during:** Building Task 3's `test_phase_four_gate_names_referenced_by_plan_threat_models_all_exist`, before writing that test's own commit
- **Issue:** 04-04-PLAN.md's threat register cited `tests/test_aa4_run_record_sink.py::test_validator_returns_a_verdict_and_never_raises` as the enforcing check for T-4-22. 04-04's own Task 3 execution split that single test into four single-assertion tests to meet the plan's 15-passed floor (`test_validator_accepts_a_valid_sealed_record`, `::test_validator_rejects_a_record_missing_a_required_field`, `::test_validator_rejects_a_record_with_an_unlisted_top_level_key`, `::test_validator_reports_unavailable_when_the_schema_cannot_be_loaded` — recorded as a deviation in `04-04-SUMMARY.md`), but the threat-model row was never updated to match. This is the exact T-1-07 failure class `CLAUDE.md` exists to police: a mitigation naming a check that was never written under that name.
- **Fix:** Corrected the T-4-22 row to name the four tests that actually establish the mitigation, with a note pointing to this finding, before building the gate that would otherwise legitimately fail against it.
- **Files modified:** `.planning/phases/04-run-orchestration/04-04-PLAN.md`
- **Verification:** Re-ran the extraction/existence check across all non-deferred plan files after the correction — zero missing references (previously one). `pytest tests/test_aa4_run_orchestration_purity.py::test_phase_four_gate_names_referenced_by_plan_threat_models_all_exist -x -q` → 1 passed.
- **Committed in:** `aaba487556` (preparatory docs commit, before Task 3's own commit)

---

**Total deviations:** 2 auto-fixed (2 Rule-1 bug fixes: one in this plan's own test code, one in a prior plan's threat-model documentation)
**Impact on plan:** Both fixes are corrections to make written claims match reality — no scope creep, no behavior change to any shipped module. The second is itself the strongest evidence this plan's gate-name existence check is non-vacuous: it caught a real, pre-existing documentation drift, not merely a synthetic control.

## Issues Encountered

None beyond the two deviations above, both resolved within this plan's own execution.

## Verification Evidence

**Task 1:**
- `pytest tests/test_aa4_run_orchestration_purity.py::test_phase_four_file_surface_is_derived_from_the_tree -x -q` → 1 passed.
- `pytest tests/test_aa4_run_orchestration_purity.py::test_purity_analyser_is_the_launcher_gates_analyser tests/test_aa4_run_orchestration_purity.py::test_phase_four_files_exist_and_carry_no_key_material -q` → 2 passed, 0 failed, 0 errors.
- `python -c "... print(len(g.PHASE_FOUR_FILES_OWNED)); print(all(...))"` → `16` / `True`.
- **Non-vacuity of the derivation, demonstrated:** temporarily dropped the golden-record entry from `PHASE_FOUR_FILES_OWNED` (16 → 15). Observed failure, verbatim: `AssertionError: phase 4 file surface disagrees with the tree -- missing from enumeration: ['tests/fixtures/aa4_runs/golden_sealed_run_002_FIXTURE_NOT_A_REAL_RUN.json']; enumerated but absent from tree: []`. Restored by direct re-edit; re-ran green (3 passed).
- **Non-vacuity of the key-material sweep:** the inline synthetic PEM-header control (`-----BEGIN RSA PRIVATE KEY-----\nMIIsyntheticControlOnly\n-----END RSA PRIVATE KEY-----`) is asserted present and detected within the test itself — present and passing.
- `ruff check tests/test_aa4_run_orchestration_purity.py` → all checks passed.
- `tests/__init__.py` and `tests/conftest.py` → neither exists.

**Task 2:**
- `pytest tests/test_aa4_run_orchestration_purity.py::test_orchestration_import_closure_is_allowlisted -x -q` → 1 passed.
- `pytest tests/test_aa4_run_orchestration_purity.py::test_phase_four_network_capable_imports_are_confined -x -q` and `::test_sink_module_is_the_only_writer_in_phase_four -x -q` → 1 passed each.
- `pytest tests/test_aa4_run_orchestration_purity.py::test_normalize_utc_instant_is_imported_not_reimplemented -x -q` → 1 passed.
- `python -c "... print(o.normalize_utc_instant is e.normalize_utc_instant)"` → `True`.
- **Non-vacuity of the sole-writer sweep, demonstrated:** added a synthetic `open()` call inside a new function in `src/hayes_verify/aa4_run_orchestration.py`. Both `test_sink_module_is_the_only_writer_in_phase_four` (`AssertionError: write capability found in unexpected file(s), or missing from the expected one: {'src/hayes_verify/aa4_run_orchestration.py', 'src/hayes_verify/aa4_run_record_sink.py'}`) and `test_orchestration_import_closure_is_allowlisted` (`AssertionError: orchestration module carries dynamic/IO call site(s): [('hayes_verify.aa4_run_orchestration', 'open')]`) fired — both gates independently detected the same perturbation. Restored by direct re-edit; `git diff --quiet -- src/hayes_verify/aa4_run_orchestration.py` confirmed byte-clean; re-ran green (8 passed).
- **Non-vacuity of the provider non-import gate:** the inline synthetic `import hayes_verify.aa4_run_record_sink` control is asserted present and detected within the test itself.
- `ruff check tests/test_aa4_run_orchestration_purity.py` → all checks passed (one `PIE810` fix applied: merged two `.endswith` calls into one tuple form, in Task 3).

**Task 3:**
- `pytest tests/test_aa4_run_orchestration_purity.py::test_no_phase_four_file_reaches_a_promotion_surface -x -q` → 1 passed.
- `pytest tests/test_aa4_run_orchestration_purity.py::test_reserved_prefix_covers_run_ids_and_envelope_fixtures -x -q` → 1 passed.
- `pytest tests/test_aa4_run_orchestration_purity.py::test_phase_four_gate_names_referenced_by_plan_threat_models_all_exist -x -q` → 1 passed. **Extraction found 72 `tests/...::test_...` references** across the eight non-deferred `04-*-PLAN.md` threat-model blocks (46 unique test targets), all resolved after the T-4-22 correction — well above the required floor of 20.
- `python -c "... print(g._fixture_is_offending.__module__, g._contains_reserved_prefix.__module__)"` → `test_aa4_one_run_authorization_artifact test_aa4_one_run_authorization_artifact`.
- **Non-vacuity of Gate B-1, demonstrated:** all three synthetic arm controls (import, call, literal) assert inline and pass. Additionally, temporarily added `import hayes_verify.orchestration  # TEMP_NONVACUITY_PROBE` to `src/hayes_verify/aa4_run_orchestration.py`. Observed failure, verbatim: `AssertionError: phase 4 file reaches a promotion surface: {'src/hayes_verify/aa4_run_orchestration.py': {'imports': ['hayes_verify.orchestration']}}`. Restored by direct re-edit; `git diff --quiet -- src/hayes_verify/aa4_run_orchestration.py` confirmed byte-clean; re-ran green.
- **Non-vacuity of the run-record arm:** the synthetic `{"aggregate_underlying_result": "PASS"}` control is asserted inline (`== "PASS"`, proving the real check's `!= "PASS"` condition would reject it) — present and passing.
- `pytest tests/test_aa4_run_orchestration_purity.py -q` → **12 passed**, 0 failed, 0 errors (floor of 12 met exactly).
- `ruff check tests/test_aa4_run_orchestration_purity.py` → all checks passed.
- `git diff --quiet -- src/hayes_verify/orchestration.py` → exit 0, CLEAN — the Wave 2D anti-analog is byte-unchanged.

**Overall:**
- `pytest -q` (full suite) → **544 passed**, 0 failed, 0 errors (baseline 532 → 544, +12, matching this file's own 12 tests exactly).
- `git diff --quiet -- src/hayes_verify/orchestration.py pyproject.toml src/hayes_verify/contracts.py` → exit 0, CLEAN.
- `git status --porcelain evidence/` → empty.
- `ls TEMP_NONVACUITY_PROBE.txt` → does not exist (the non-vacuity probe never actually wrote a file; the gate caught the perturbation before any write path could be exercised).

## Phase-Boundary Attestation

- **Ledger unchanged.** AA4 executions: `0`. `AA4-BLUTO-ONE-RUN-002`: expired, unused. No live run, live evidence acquisition, result persistence against the target repository, GitHub App use, workflow dispatch, push, merge, or binding activation occurred in this plan.
- `src/hayes_verify/orchestration.py` (the Wave 2D anti-analog) is byte-unchanged: `git diff --quiet` exits 0.
- `pyproject.toml` and `src/hayes_verify/contracts.py` are byte-unchanged: no dependency or contracts-layer edit.
- `evidence/` carries no uncommitted or new content: `git status --porcelain evidence/` is empty.
- Every non-vacuity demonstration (incomplete enumeration; `open` in the pure module; `import hayes_verify.orchestration` in the pure module) was restored by direct re-edit, never a destructive git verb, and confirmed byte-clean via `git diff --quiet` before its task's commit.
- Per this plan's orchestrator directive, `.planning/REQUIREMENTS.md` was **not** modified — requirement traceability reconciliation is deferred to the orchestrator at phase close.

## User Setup Required

None — no external service configuration required.

## Next Phase Readiness

- Every structural gate Phase 4's threat models cite now exists and is proved non-vacuous, including the standing correction for the `CLAUDE.md` failure class itself.
- Plan 04-09 must add its own seventeenth file, `tests/test_aa4_run_orchestration_checkpoint_record.py`, to `PHASE_FOUR_FILES_OWNED` in `tests/test_aa4_run_orchestration_purity.py` in the same commit that creates it — `test_phase_four_file_surface_is_derived_from_the_tree` will otherwise discover an unenumerated file and fail (the gate working as designed, per this plan's own module docstring).
- Plan 04-09's own Task 2 step 8 must run the **full** plan-threat-model gate-name audit including 04-09's own citations, once its Task 1 has landed — this plan's `_DEFERRED_PLAN_AUDIT_ENTRIES` exclusion is scoped to this plan's execution window only, not a permanent carve-out.
- T-1-09 (authority boundary) remains an accepted risk per the threat register, reviewed formally at Phase 6 (GATE-02). D4-15's blocking human checkpoint (plan 04-09) on whether the write capability stays inside the approved static-only scope has **not** been performed as of this plan's completion.
- No blockers.

---
*Phase: 04-run-orchestration*
*Completed: 2026-08-29*

## Self-Check: PASSED

- FOUND: `tests/test_aa4_run_orchestration_purity.py`
- FOUND: `.planning/phases/04-run-orchestration/04-08-SUMMARY.md`
- FOUND: `.planning/phases/04-run-orchestration/04-04-PLAN.md`
- FOUND commit: `dca7d47cf2`
- FOUND commit: `1afe3b5bef`
- FOUND commit: `aaba487556`
- FOUND commit: `e77a931382`
