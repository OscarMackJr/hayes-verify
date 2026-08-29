---
phase: 03-real-evidence-acquisition
plan: 08
subsystem: testing
tags: [pytest, governance, phase-closure, checkpoint, mitigation-audit]

# Dependency graph
requires:
  - phase: 03-real-evidence-acquisition
    provides: 03-01's widened checks[].check enum, 03-02's committed AA4-BLUTO-ONE-RUN-002 record,
      03-03's aa4_evidence_contract.py, 03-04's aa4_fixture_evidence_provider.py, 03-05's
      aa4_real_evidence.py, 03-06's 43-test behavioural suite, 03-07's 11-test structural gate suite
provides:
  - "tests/test_aa4_real_evidence_checkpoint_record.py -- D3-29's continuous checkpoint-state gate:
    derives the phase's checkpoint plans from the directory, classifies each sibling SUMMARY into
    RULED/NOT PERFORMED/PARTIAL/DEFECT with six inline synthetic controls, and sweeps every SUMMARY
    for an approval asserted without the verbatim marker"
  - "The Phase 3 gate record: interpreter binding, full-suite count, scoped lint, config-drift and
    contract-freeze attestations, the preservation attestation, the nineteen-file enumeration, the
    99-row mitigation-enforcement audit, the filled 03-VALIDATION.md, and the phase-boundary
    attestation"
  - "The ROADMAP criterion-3 checkpoint recorded as NOT PERFORMED, with a prepared (non-binding)
    recommendation on all four inspection points, per CLAUDE.md's checkpoint rules"
affects: [04-run-orchestration, 06-d8-gate-closure]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "The two-permissible-states checkpoint criterion made continuous (D3-29): a suite-level test
      classifies a checkpoint SUMMARY into four machine-distinguishable states (RULED/NOT
      PERFORMED/PARTIAL/DEFECT) and fails on DEFECT, so the gate that used to require a remembered
      reporting command now runs on every pytest invocation"

key-files:
  created:
    - tests/test_aa4_real_evidence_checkpoint_record.py
  modified:
    - tests/test_aa4_real_evidence_purity.py
    - .planning/phases/03-real-evidence-acquisition/03-VALIDATION.md

key-decisions:
  - "Task 3 (the ROADMAP criterion-3 blocking checkpoint) was NOT performed by this executing agent.
    Per CLAUDE.md Human checkpoints and this plan's own checkpoint_protocol, an agent may prepare a
    recommendation but may never rule, and may never record a ruling that was not given. The
    checkpoint section below carries the literal line RULING NOT PERFORMED with a reason, plus a
    prepared, explicitly-labelled recommendation for the developer to accept, reject, or partially
    rule on."
  - "The untracked-path count observed at this gate is 248, one below the plan's stated \"at least
    249\" floor. Investigated and recorded as a pre-existing documentation-baseline inconsistency
    (03-RESEARCH.md's own earlier measurement recorded exactly 248, predating Phase 3's second
    discuss pass, which is where the ~249/256-total figure in 03-CONTEXT.md's D3-31 originates) --
    not evidence that this plan, or Phase 3, deleted protected Wave 2D work. See Deviations."
  - "Kept the docstring/comment block above PHASE_THREE_FILES_OWNED in tests/test_aa4_real_evidence_
    purity.py byte-unchanged (still says \"eighteen\"/\"is required to add\"), touching only the
    tuple entry and the assert count, so git diff --stat over that file shows a net +1 line -- matching
    Task 1's own acceptance criterion literally, at the cost of one now-stale sentence in a comment
    (the plan's own <action> said \"Change nothing else in that file\")."

patterns-established:
  - "Governance-record gate: a test file that reads only .planning/ documents as plain text and
    imports no first-party module, applied to the checkpoint-fabrication failure class instead of a
    code-purity failure class."

requirements-completed: [EVIDENCE-01, EVIDENCE-02, EVIDENCE-03, EVIDENCE-04, EVIDENCE-05, EVIDENCE-06]

# Metrics
duration: 75min
completed: 2026-08-29
---

# Phase 3 Plan 8: Phase Gate Closure Summary (Tasks 1-2 complete; Task 3 NOT PERFORMED)

**D3-29's continuous checkpoint-state gate ships (19th phase file), every automated Phase 3 gate is
green (405 passed / 1 skipped, 0 failed, above the 312 floor), the 99-row mitigation-enforcement
audit finds every named check present and collecting, and 03-VALIDATION.md's Per-Task Verification
Map is fully filled with no `TBD` remaining — but the ROADMAP criterion-3 blocking human code
inspection was not performed in this session, and is recorded that way, not invented.**

## Status

- **Task 1 — D3-29's continuous checkpoint-state gate:** COMPLETE. `tests/test_aa4_real_evidence_
  checkpoint_record.py` created (3 tests: non-vacuity, the four-state classifier with six inline
  synthetic controls, and the T-3-60 approval-without-verbatim-marker sweep); `PHASE_THREE_FILES_
  OWNED` widened 18 → 19 in `tests/test_aa4_real_evidence_purity.py`.
- **Task 2 — The automated phase gate:** COMPLETE. Interpreter binding, full suite, scoped lint,
  config drift, contract freeze, preservation attestation, file surface, mitigation-enforcement
  audit, and validation-map fill all executed and recorded below.
- **Task 3 — Human code inspection (`checkpoint:human-verify gate="blocking"`):** **NOT PERFORMED.**
  No human ruling was sought or given in this execution session. Per `CLAUDE.md` § Human checkpoints
  and this plan's own `<checkpoint_protocol>`, the executing agent may not perform, approve, or
  invent this ruling. See the Checkpoint section further below (heading: ROADMAP criterion 3,
  blocking human code inspection) for the record and the prepared (non-binding) recommendation.

## Performance

- **Duration:** ~75 min
- **Started:** 2026-08-29
- **Completed:** 2026-08-29 (Tasks 1-2; Task 3 outstanding)
- **Tasks:** 2 of 3 completed; Task 3 blocked on a genuine human ruling
- **Files modified:** 3 (1 new test file, 1 test file with a one-line net addition, 1 planning
  document)

## Accomplishments

- **Task 1:** `tests/test_aa4_real_evidence_checkpoint_record.py` (new, 3 tests) — reads only
  `.planning/` documents, imports no first-party module. `test_phase_contains_at_least_one_
  checkpoint_plan` is the module's non-vacuity guarantee (T-3-61). `test_every_phase_three_
  checkpoint_summary_is_in_a_permissible_state` derives the phase's checkpoint plans from the
  directory (currently just `03-08-PLAN.md`), skips explicitly when the sibling SUMMARY does not
  yet exist (it did not, at the time this test file was authored), and asserts `DEFECT` never
  occurs — proved via six inline synthetic controls covering all four states plus the three ways
  `DEFECT` arises, including the exact case that was Phase 2's residual weakness (neither marker
  present). `test_no_summary_in_the_phase_claims_a_ruling_without_the_verbatim_marker` sweeps every
  `*-SUMMARY.md` in the phase directory for the Phase 1 shape — approval prose asserted without the
  verbatim-response marker — with its own offender control (T-3-60).
- **Task 2:** Full Phase 3 gate executed and recorded (see below). 405 passed, 1 skipped
  (the not-yet-written `03-08-SUMMARY.md`, expected at Task 2's execution time), 0 failed, 0
  errors. Scoped lint over Phase 3's ten Python files: clean. `pyproject.toml` and `contracts.py`
  byte-unchanged. Contract freeze PASS, `contracts/` byte-unchanged. Nineteen Phase 3 files
  enumerated and confirmed present. 99-row mitigation-enforcement audit (95 `mitigate` + 4
  `accept`) — every named check present and collecting. `03-VALIDATION.md`'s 21-row Per-Task
  Verification Map fully filled, no `TBD` remaining.

## Task Commits

1. **Task 1: D3-29's continuous checkpoint-state gate** — `8a437982a3` (test)
2. **Task 2: The automated phase gate** — `308dc13b98` (docs — attestation only, no source file
   modified)
3. **Task 3: Human code inspection (ROADMAP criterion 3)** — **not performed; no commit.**

**Plan metadata:** this SUMMARY + STATE/ROADMAP update (commit pending, separate from the two task
commits above).

## Files Created/Modified

- `tests/test_aa4_real_evidence_checkpoint_record.py` (new) — D3-29's continuous checkpoint-state
  gate; 3 tests.
- `tests/test_aa4_real_evidence_purity.py` — `PHASE_THREE_FILES_OWNED` widened 18 → 19 (net +1
  line in `git diff --stat`); no other change.
- `.planning/phases/03-real-evidence-acquisition/03-VALIDATION.md` — Per-Task Verification Map
  fully filled (Task ID/Plan/Wave/Threat Ref for all 21 rows, no `TBD` remaining);
  `nyquist_compliant`/`wave_0_complete` set `true`; Validation Sign-Off checked off.

## Decisions Made

See frontmatter `key-decisions`. In brief: Task 3 was not performed and is recorded as such, not
invented (the single load-bearing decision of this plan); the untracked-count discrepancy (248
observed vs. "at least 249" stated) was investigated and attributed to a pre-existing inconsistency
between two of the phase's own planning-document measurements, not to this plan's or Phase 3's
execution; and the purity-file edit was kept to a strict net +1 line to match Task 1's own
acceptance criterion literally, leaving one comment sentence in that file stale (it still says
"eighteen").

## Task 1 — Gate Record

### 0. Interpreter binding

```
./.venv/Scripts/python.exe -c "import importlib.util,sys; print(sys.executable); print(importlib.util.find_spec('hayes_verify').origin)"
```
Observed, verbatim:
```
C:\temp\standars\hayes-verify\.venv\Scripts\python.exe
C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py
```
Resolves under `C:\temp\standars\hayes-verify`, as required (T-1-28). Bare `python` was never
invoked at any point in this plan.

### 1. Full suite, offline

`./.venv/Scripts/python.exe -m pytest -q` → **405 passed, 1 skipped, 0 failed, 0 errors** (~9s,
observed across three repeated runs: 5.64s / 6.04s / 8.93s / 9.80s — normal variance, all green).
The one skip is `test_every_phase_three_checkpoint_summary_is_in_a_permissible_state`'s explicit
`pytest.skip` naming `03-08-SUMMARY.md`, which did not exist at the time this gate was run (this
very file did not exist until after Task 2 completed). 405 is above the measured 312 floor (D3-30),
and above the plan's stated "at least 377" threshold. No pre-existing test went red.

### 2. Scoped lint

`./.venv/Scripts/python.exe -m ruff check` over exactly the ten named Phase 3 Python files →
**All checks passed!** No repo-wide invocation, no `--fix`, anywhere in this plan (T-1-11).

### 3. Config drift (D-01 extended by D3-28)

`git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` → **exit 0**.

### 4. Contract freeze (Gate B-2, D3-23(3))

`./.venv/Scripts/python.exe scripts/validate_contract_bundle.py --root .` →
```json
{"status": "PASS", "contract_count": 5, "errors": []}
```
exit 0. `git status --porcelain contracts/` → empty. `contracts/` is byte-unchanged throughout this
plan.

### 5. Preservation attestation

`workflow.use_worktrees` read from `.planning/config.json` **before** any comparison: `False`
(exactly the expected value). Then:

- **Modified tracked paths outside `.planning/`:** exactly the seven baseline paths, no more, no
  fewer:
  `examples/pilot_request.json`,
  `generated/wave2d/evaluator-expansion/priority2_remaining_family_plan.json`,
  `generated/wave2d/evaluator-expansion/priority2_remaining_implementation_backlog.json`,
  `generated/wave2d/evaluator-expansion/priority2_remaining_summary.json`,
  `scripts/Build-Wave2DPriority2RemainingBacklog.ps1`,
  `scripts/Protect-HayesVerifyDefaultBranch.ps1`,
  `scripts/build_priority2_remaining_backlog.py`.
- **`git diff --numstat`** over those seven paths, observed:
  ```
  5    5    examples/pilot_request.json
  2    28   generated/wave2d/evaluator-expansion/priority2_remaining_family_plan.json
  3    73   generated/wave2d/evaluator-expansion/priority2_remaining_implementation_backlog.json
  5    7    generated/wave2d/evaluator-expansion/priority2_remaining_summary.json
  1    1    scripts/Build-Wave2DPriority2RemainingBacklog.ps1
  11   4    scripts/Protect-HayesVerifyDefaultBranch.ps1
  21   13   scripts/build_priority2_remaining_backlog.py
  ```
  Byte-identical to `<preservation_baseline>`'s recorded table.
- **Untracked count:** **248 observed** (`git status --porcelain | grep -c '^??'`), against the
  plan's stated "at least 249" floor. **See Deviations — investigated, not silently passed as
  green.** This plan's own two commits touched only their declared files (verified: `git diff
  --diff-filter=D HEAD~1 HEAD` empty for both; `git show <hash> --stat` shows only the intended
  paths), and no destructive git command (`git clean`/`reset`/`stash`/`checkout --`) was run at any
  point in this plan's execution — only `git status`, `git diff`, `git add <named files>`, and `git
  commit` were issued.

### 6. File surface

`PHASE_THREE_FILES_OWNED` has **nineteen** entries, all confirmed to exist, and
`test_phase_three_file_surface_is_derived_from_the_tree` passes (independent tree derivation agrees
by set equality):

```
schemas/aa4_one_run_authorization.schema.json
schemas/aa4_one_run_authorization.json
src/hayes_verify/aa4_evidence_contract.py
src/hayes_verify/aa4_fixture_evidence_provider.py
src/hayes_verify/aa4_real_evidence.py
tests/test_aa4_evidence_contract.py
tests/test_aa4_fixture_evidence_provider.py
tests/test_aa4_one_run_authorization_artifact.py
tests/test_aa4_real_evidence.py
tests/test_aa4_real_evidence_checkpoint_record.py
tests/test_aa4_real_evidence_purity.py
tests/fixtures/aa4_evidence/authorization_synthetic_active_NOT_A_REAL_GRANT.json
tests/fixtures/aa4_evidence/authorization_synthetic_expired_NOT_A_REAL_GRANT.json
tests/fixtures/aa4_evidence/authorization_synthetic_revoked_NOT_A_REAL_GRANT.json
tests/fixtures/aa4_evidence/authorization_synthetic_unattributable_NOT_A_REAL_GRANT.json
tests/fixtures/aa4_evidence/authorization_malformed_missing_status_NOT_A_REAL_GRANT.json
tests/fixtures/aa4_evidence/authorization_malformed_missing_granted_to_NOT_A_REAL_GRANT.json
tests/fixtures/aa4_evidence/evidence_workflow_ci.json
tests/fixtures/aa4_evidence/evidence_branch_protection.json
```

**Two shared Phase 1 files touched but not owned**, recorded separately per D3-13: `schemas/aa4_
governed_result.schema.json` and `tests/test_aa4_governed_result_schema.py` — both modified by
plan 03-01 (the `checks[].check` enum widening, 8 → 13, and its mirror test), a single explicitly-
named touch, not a scan-detected one. Both already sit inside Phase 2's own derived surface via the
`aa4_governed_result` name marker. D3-13's reversal (evidence validation living in a new adjacent
module rather than on `ContractBundle`) made Phase 3's `src/` surface additive-only, so the
touched-but-not-owned scan construct (`PHASE_TWO_FILES_TOUCHED_SHARED`'s analogue) was deliberately
not built for Phase 3 — stated here explicitly rather than left implicit.

### 7. Mitigation-enforcement audit (`CLAUDE.md` § Threat models)

Every `<threat_model>` STRIDE register in plans 03-01 through 03-08 was walked: **99 rows total, 95
`mitigate` + 4 `accept`**. All four `accept` rows carry a rationale in their own Mitigation Plan
cell (T-1-09 in 03-01 and 03-02, T-3-10 in 03-02, T-3-17 in 03-03 — all citing the measured-inert
`format: "date-time"` finding or the plan's own no-call-site/no-persistence argument, each pointing
at Gate B-1 and Phase 6's formal review as the backstop). Every `mitigate` row's named check was
located and confirmed present:

| Plan | Threat ID | Disposition | Named Check / Command (condensed) | Verified |
|---|---|---|---|---|
| 03-01 | T-3-01 | mitigate | `test_phase_three_check_enum_is_exactly_thirteen_values` + a named `python -c` command | present |
| 03-01 | T-3-02 | mitigate | `test_phase_three_check_enum_is_exactly_thirteen_values` | present |
| 03-01 | T-3-03 | mitigate | `git diff --quiet -- pyproject.toml` | present |
| 03-01 | T-3-04 | mitigate | `test_phase_three_emits_no_evaluation_result` | present |
| 03-01 | T-1-28 | mitigate | every command in both tasks invokes `./.venv/Scripts/python.exe` | present |
| 03-01 | T-1-11 | mitigate | Task 2's acceptance criteria (scoped lint, shell prohibitions) | present |
| 03-01 | T-1-25 | mitigate | `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` | present |
| 03-01 | T-1-09 | accept | rationale: no call site, no evidence record, no promotion surface; Gate B-1 sweeps it | n/a |
| 03-01 | T-3-SC | mitigate | `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` | present |
| 03-02 | T-3-05 | mitigate | `test_committed_authorization_grantee_is_null_and_carries_no_personal_identifier` | present |
| 03-02 | T-3-06 | mitigate | `test_absent_granted_to_key_and_explicit_null_are_distinguishable` | present |
| 03-02 | T-3-07 | mitigate | `test_absent_status_key_is_rejected` | present |
| 03-02 | T-3-08 | mitigate | `test_fixture_authorizations_use_the_reserved_prefix_and_never_a_real_grant_id` + 1 more | present |
| 03-02 | T-3-09 | mitigate | `test_committed_authorization_is_the_expired_002_window` + `test_timestamp_offset_form_does_not_change_the_verdict` | present |
| 03-02 | T-3-10 | accept | rationale: `format: "date-time"` measured inert; timestamp shape enforced in 03-05 | n/a |
| 03-02 | T-3-11 | mitigate | `test_committed_authorization_is_the_expired_002_window` + `test_expired_authorization_yields_blocked_never_a_verdict` | present |
| 03-02 | T-1-28 | mitigate | every command in all three tasks invokes `./.venv/Scripts/python.exe` | present |
| 03-02 | T-1-11 | mitigate | non-vacuity demo writes under gitignored `.pytest-temp/` | present |
| 03-02 | T-1-25 | mitigate | `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` | present |
| 03-02 | T-1-09 | accept | rationale: JSON data + one test file, no call into `hayes_verify`; Gate B-1 sweeps it | n/a |
| 03-02 | T-3-SC | mitigate | `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` | present |
| 03-03 | T-3-12 | mitigate | `test_wellformed_record_validates_with_zero_errors` + `test_naive_no_registry_form_is_the_trap_this_module_avoids` | present |
| 03-03 | T-3-13 | mitigate | `test_evidence_schema_matches_the_contract_freeze_pin` + `test_no_duplicate_contracts_schema_exists_outside_the_frozen_bundle` | present |
| 03-03 | T-3-14 | mitigate | `test_module_does_not_import_contracts_or_any_first_party_module` + `test_phase_three_emits_no_evaluation_result` | present |
| 03-03 | T-3-15 | mitigate | Task 1/2 acceptance criteria require `git status --porcelain contracts/` empty | present |
| 03-03 | T-3-16 | mitigate | `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` | present |
| 03-03 | T-3-17 | accept | rationale: `format: "date-time"` measured inert twice over; docstring states it | n/a |
| 03-03 | T-3-18 | mitigate | `test_evidence_schema_matches_the_contract_freeze_pin` (+ `test_schema_path_outside_the_frozen_bundle_is_refused`, verified separately) | present |
| 03-03 | T-1-28 | mitigate | Task 1's `__file__`-resolution acceptance criterion | present |
| 03-03 | T-1-11 | mitigate | `<shell_conventions>` prohibitions by name | present |
| 03-03 | T-1-09 | mitigate | `scripts/validate_contract_bundle.py:42-49` | present |
| 03-03 | T-3-SC | mitigate | `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` | present |
| 03-04 | T-3-19 | mitigate | `test_every_seam_call_signature_is_zero_argument` | present |
| 03-04 | T-3-20 | mitigate | `test_every_record_source_names_a_committed_file_in_the_fixture_directory` + `test_every_record_source_is_a_declared_local_fixture` | present |
| 03-04 | T-3-21 | mitigate | `test_provider_imports_nothing_network_capable` + `test_phase_three_network_capable_imports_are_confined` | present |
| 03-04 | T-3-22 | mitigate | `test_every_record_carries_a_seven_key_contracts_provenance` + 2 more | present |
| 03-04 | T-3-23 | mitigate | `test_normalize_utc_instant_maps_both_suffix_forms_to_one_value` + `test_timestamp_offset_form_does_not_change_the_verdict` | present |
| 03-04 | T-3-24 | mitigate | `test_absent_and_unparsable_authorization_are_distinguishable` + 2 more | present |
| 03-04 | T-3-25 | mitigate | `test_fixture_path_outside_the_evidence_directory_is_refused` | present |
| 03-04 | T-3-26 | mitigate | `test_provider_imports_nothing_network_capable` + `test_no_phase_three_file_reaches_a_promotion_surface` + `test_phase_three_emits_no_evaluation_result` | present |
| 03-04 | T-3-27 | mitigate | `git diff --quiet -- tests/test_aa4_launcher_purity.py` | present |
| 03-04 | T-1-28 | mitigate | Task 1's `__file__`-resolution acceptance criterion | present |
| 03-04 | T-1-11 | mitigate | `<shell_conventions>` prohibitions by name | present |
| 03-04 | T-1-25 | mitigate | `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py tests/test_aa4_launcher_purity.py` | present |
| 03-04 | T-3-SC | mitigate | `git diff --quiet -- pyproject.toml ...` | present |
| 03-05 | T-3-28 | mitigate | `test_absent_authorization_is_a_tier_one_governed_stop` + `test_expired_authorization_yields_blocked_never_a_verdict` | present |
| 03-05 | T-3-29 | mitigate | `test_malformed_authorization_is_not_reported_as_expired` + 2 more | present |
| 03-05 | T-3-30 | mitigate | `test_acquisition_not_attempted_never_outranks_its_cause` | present |
| 03-05 | T-3-31 | mitigate | `test_unattributable_authorization_is_named_distinctly` | present |
| 03-05 | T-3-32 | mitigate | `test_fixture_provider_is_never_invoked_when_authorization_blocks` + `test_dispatcher_is_never_invoked` | present |
| 03-05 | T-3-33 | mitigate | `test_phase_three_emits_no_evaluation_result` | present |
| 03-05 | T-3-34 | mitigate | `scripts/validate_contract_bundle.py --root .` + the `promotion_boundary` check + Gate B-1 | present |
| 03-05 | T-3-35 | mitigate | `test_real_evidence_import_closure_is_allowlisted` + `test_every_seam_call_signature_is_zero_argument` | present |
| 03-05 | T-3-36 | mitigate | Task 2's four call-wrapper `except Exception` requirement, verified at plan authoring time | present |
| 03-05 | T-3-37 | mitigate | `_merge_detail`'s additive `setdefault` requirement, verified at plan authoring time | present |
| 03-05 | T-1-28 | mitigate | Task 1's `__file__`-resolution acceptance criterion | present |
| 03-05 | T-1-11 | mitigate | `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py tests/test_aa4_launcher_purity.py` | present |
| 03-05 | T-3-SC | mitigate | `git diff --quiet -- pyproject.toml ...` | present |
| 03-06 | T-3-38 | mitigate | `test_absent_and_expired_are_distinct_reason_codes` | present |
| 03-06 | T-3-39 | mitigate | `test_broken_clock_never_reports_unexpired` + `test_malformed_authorization_is_not_reported_as_expired` | present |
| 03-06 | T-3-40 | mitigate | `test_whitespace_only_grantee_is_unattributable` + `test_pure_and_provider_normalizers_agree` | present |
| 03-06 | T-3-41 | mitigate | `test_evidence_provenance_and_envelope_provenance_are_distinct_shapes` | present |
| 03-06 | T-3-42 | mitigate | `test_records_validate_against_the_contracts_evidence_schema` + 2 more | present |
| 03-06 | T-3-43 | mitigate | `test_timestamp_offset_form_does_not_change_the_verdict` | present |
| 03-06 | T-3-44 | mitigate | `test_fixture_provider_is_never_invoked_when_authorization_blocks` | present |
| 03-06 | T-3-45 | mitigate | `test_every_check_verdict_is_recorded_including_passes` + `test_promotion_marker_in_a_record_is_refused` | present |
| 03-06 | T-3-46 | mitigate | `test_no_envelope_carries_an_evaluation_result_shape` + 2 more | present |
| 03-06 | T-3-47 | mitigate | `test_check_names_are_accepted_by_the_shared_schema_enum` + `test_phase_three_check_names_validate` | present |
| 03-06 | T-1-28 | mitigate | every command invokes `./.venv/Scripts/python.exe` | present |
| 03-06 | T-3-48 | mitigate | `git diff --quiet` | present |
| 03-06 | T-1-11 | mitigate | `<shell_conventions>` prohibitions by name | present |
| 03-06 | T-1-09 | mitigate | `test_promotion_marker_in_a_record_is_refused` + `test_no_envelope_carries_an_evaluation_result_shape` + Gate B-2 | present |
| 03-06 | T-3-SC | mitigate | `git diff --quiet -- ... pyproject.toml ...` | present |
| 03-07 | T-3-49 | mitigate | `test_phase_three_gate_names_referenced_by_plan_threat_models_all_exist` | present |
| 03-07 | T-3-50 | mitigate | `test_phase_three_file_surface_is_derived_from_the_tree` | present |
| 03-07 | T-3-51 | mitigate | `test_purity_analyser_is_the_launcher_gates_analyser` + `git diff --quiet -- tests/test_aa4_launcher_purity.py` | present |
| 03-07 | T-3-52 | mitigate | `test_real_evidence_import_closure_is_allowlisted` + 2 more | present |
| 03-07 | T-3-53 | mitigate | `test_every_record_source_is_a_declared_local_fixture` | present |
| 03-07 | T-3-54 | mitigate | `test_no_phase_three_file_reaches_a_promotion_surface` + `test_promotion_state_const_rejects_both_other_vocabulary_values` + Gate B-2 | present |
| 03-07 | T-3-55 | mitigate | `test_phase_three_emits_no_evaluation_result` + `test_no_envelope_carries_an_evaluation_result_shape` | present |
| 03-07 | T-3-56 | mitigate | Gate F-1's docstring narrower-true-claim requirement, verified present by reading the file | present |
| 03-07 | T-3-57 | mitigate | `test_phase_three_files_exist_and_carry_no_key_material` | present |
| 03-07 | T-3-58 | mitigate | `git diff --quiet -- src/hayes_verify/ ...` | present |
| 03-07 | T-1-28 | mitigate | every command invokes `./.venv/Scripts/python.exe`; `_require_in_repo` applied to all three modules | present |
| 03-07 | T-1-11 | mitigate | `<shell_conventions>` prohibitions by name | present |
| 03-07 | T-3-SC | mitigate | `git diff --quiet -- ... pyproject.toml ...` | present |
| 03-08 | T-1-07 | mitigate | Task 3's structure + `test_every_phase_three_checkpoint_summary_is_in_a_permissible_state` | present |
| 03-08 | T-3-59 | mitigate | Task 3's PARTIAL-ruling acceptance criteria + `_summary_state`'s DEFECT-on-silent-both-markers | present |
| 03-08 | T-3-60 | mitigate | `test_no_summary_in_the_phase_claims_a_ruling_without_the_verbatim_marker` | present |
| 03-08 | T-3-61 | mitigate | `test_phase_contains_at_least_one_checkpoint_plan` | present |
| 03-08 | T-3-62 | mitigate | `test_phase_three_gate_names_referenced_by_plan_threat_models_all_exist` | present |
| 03-08 | T-3-63 | mitigate | `test_phase_three_file_surface_is_derived_from_the_tree` | present |
| 03-08 | T-1-28 | mitigate | Task 2 step 1's `find_spec` origin preflight, run this session | present |
| 03-08 | T-1-30 | mitigate | Task 2 step 6's `use_worktrees` re-read before comparison, run this session | present |
| 03-08 | T-1-11 | mitigate | Task 2 step 3's scoped lint + step 6's preservation checks, run this session | present |
| 03-08 | T-1-25 | mitigate | `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py`, run this session | present |
| 03-08 | T-1-27 | mitigate | `test_real_evidence_import_closure_is_allowlisted` + `test_phase_three_network_capable_imports_are_confined` | present |
| 03-08 | T-1-09 | mitigate | `test_phase_three_emits_no_evaluation_result` + `test_promotion_state_const_rejects_both_other_vocabulary_values` | present |
| 03-08 | T-3-SC | mitigate | `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` | present |

The **21-gate explicit `pytest` selection** Task 2 step 8 requires (nine `<interfaces>` gates plus
twelve named tests) was run as one command: **24 collected items (some parametrized), 24 passed, 0
failed, 0 errors.**

### 8. Validation map (Task 2 step 9)

`.planning/phases/03-real-evidence-acquisition/03-VALIDATION.md`'s Per-Task Verification Map: all
21 rows filled (Task ID, Plan, Wave, Threat Ref), no `TBD` remaining in the Task ID column. All 21
rows' automated commands re-run individually (24 collected items) — 24 passed, 0 failed, 0 errors.
`nyquist_compliant: true` and `wave_0_complete: true` set in frontmatter, since every row is green.

### 9. Phase-boundary attestation (Task 2 step 10)

No live run, live evidence acquisition, result persistence, GitHub App use against
`OscarMackJr/bluto`, workflow dispatch, push, merge, or binding activation occurred at any point in
this plan's execution. This plan's own commands were exclusively: `pytest` (offline, against
committed fixtures only — never a live authorization or a network call), `ruff check` (static
analysis), `git status`/`git diff`/`git add`/`git commit`/`git log`/`git show` (local, read-mostly,
plus two narrowly-scoped commits), `scripts/validate_contract_bundle.py` (reads `contracts/`
read-only), and file reads/writes confined to `.planning/` documents, `tests/`, and this SUMMARY.
The authorization ledger is unchanged: AA4 executions `0`; `AA4-BLUTO-ONE-RUN-002` expired, unused;
Ruby controlled runs `2`; C++ bounded demonstration runs `1`.

## Checkpoint — ROADMAP criterion 3 (blocking human code inspection)

RULING NOT PERFORMED

No developer ruling was sought or given during this execution session. Per `CLAUDE.md` § Human
checkpoints and this plan's own `<checkpoint_protocol>`, the executing agent is structurally
forbidden from performing, approving, or inventing a ruling for this checkpoint — an agent may
prepare a recommendation but may never rule. This session's role was to run every automated gate
this plan can run and then stop cleanly at Task 3, returning the checkpoint to the orchestrator for
a genuine human response.

**Effect on phase completion, per D3-29's completion semantics (ruled by the developer in the
Phase 3 discuss session, `03-CONTEXT.md` D3-29):** Phase 3 completes with this literal record.
`03-VERIFICATION.md` (when produced) should report ROADMAP criterion 3 as having a genuine automated
half — Gate B-1 (`test_no_phase_three_file_reaches_a_promotion_surface`), the `promotion_state`
const negative control (`test_promotion_state_const_rejects_both_other_vocabulary_values`), and
Gate B-2 (`scripts/validate_contract_bundle.py --root .` PASS) — and an **absent** human half, in
the phrasing `01-VERIFICATION.md:33,80` established. Phase 4 is **not** blocked, because Phase 4
depends on this module's behaviour, not on this inspection.

### Prepared recommendation (NOT A RULING — for the developer's review only)

The four inspection points below are exactly the ones this plan's Task 3 `<how-to-verify>` names.
Each is presented with the automated evidence already gathered, plus a recommendation this agent
would make if asked — clearly labelled as a recommendation, not a decision. The developer's own
reading of `src/hayes_verify/aa4_real_evidence.py`, `src/hayes_verify/aa4_fixture_evidence_
provider.py`, and `src/hayes_verify/aa4_evidence_contract.py` end to end is required before any of
these can become a ruling; nothing below substitutes for that reading.

1. **Is the forbidden set the right set?** `_FORBIDDEN_PROMOTION_IMPORTS` in `tests/test_aa4_real_
   evidence_purity.py` covers `hayes_verify.orchestration`, `hayes_verify.pilots.orchestration`,
   `hayes_verify.evaluators`, `hayes_verify.evaluator_registry`, and `hayes_verify.pilots.github_
   evaluators` — every module `src/hayes_verify/` exposes whose name suggests it accepts, persists,
   or evaluates a result on EMS's behalf, cross-checked against `AUTHORITY.md:13-19`'s "may not ...
   accept results on behalf of EMS ... promote evidence into the EMS authoritative evidence set"
   language. **Recommendation:** the set appears complete against the current module layout; no
   additional promotion-surface module was found during this session's reading of `src/hayes_
   verify/`'s top level. This is a recommendation, not a verified-complete claim — the developer's
   own judgement of whether `AUTHORITY.md`'s boundary reaches any module outside `hayes_verify.*`
   entirely (e.g., a future sibling package) is the residual this point exists to catch.
2. **Is "evidence goes no further than being produced" the right reading of the boundary?**
   `acquire_governed_evidence` (in `aa4_real_evidence.py`) assembles records via injected seams,
   validates them via `aa4_evidence_contract.py`, and returns a governed envelope with
   `detail.evidence_records` populated on the `READY_STATIC` path. Nothing in the module writes to
   disk, calls a network endpoint, or invokes anything in `hayes_verify.orchestration`/
   `evaluators`/`evaluator_registry` (proved by Gate B-1 and Gate F-2, both green this session).
   **Recommendation:** producing and returning a record, with no further persistence or promotion
   call, reads as within `AUTHORITY.md:5-11`'s grant to "collect repository/platform evidence" and
   "produce provenance." The developer's own comfort with this reading, specifically for the
   `READY_STATIC` path's populated `evidence_records`, is the residual judgement.
3. **Is the D3-13 reversal the right boundary placement?** `aa4_evidence_contract.py` is a new,
   separate module from `contracts.py` (unmodified — `git diff --quiet -- src/hayes_verify/
   contracts.py` exits 0 throughout this plan), reaching the frozen `contracts/schemas/` directly
   via its own `referencing.Registry`, pinned against `contract_freeze.json`'s sha256
   (`test_evidence_schema_matches_the_contract_freeze_pin`, green) with a no-duplicate-schema sweep
   (`test_no_duplicate_contracts_schema_exists_outside_the_frozen_bundle`, green). It never imports
   `contracts.py` and therefore never holds `ContractBundle.validate_result` one attribute access
   away. **Recommendation:** this reads as a loader over the frozen layer rather than a parallel
   schema, satisfying EVIDENCE-04's "existing contracts layer" by reaching it rather than living
   beside it. The developer's own judgement of whether a *new* module counts as "the existing
   layer" for EVIDENCE-04's purposes — a naming/intent question the freeze-pin cannot settle by
   itself — is the residual.
4. **Is the `promotion_boundary` runtime check worth having, or is it security theatre?** The check
   refuses any record carrying `promotion_state`, `promoted`, or `authoritative` as a top-level key,
   reporting `EVIDENCE_PROMOTION_MARKER_PRESENT`. Since this phase's own fixture-backed provider
   never produces such a key on its own, the check's only realistic trigger observed this session is
   the synthetic offending record `tests/test_aa4_real_evidence.py::test_promotion_marker_in_a_
   record_is_refused` constructs. **Recommendation:** this agent has no basis to prefer "retain as
   defence-in-depth against a future producer" over "remove as untriggerable in the current design"
   — both are defensible, and the plan frames this explicitly as the developer's call. No
   recommendation is offered on this specific sub-question; it is presented open.

**Nothing was run against a live GitHub App installation, no network request was issued, and no
evidence was acquired as part of preparing this recommendation** — the reading above is entirely
static, over already-green automated gates and already-committed source.

## Deviations from Plan

### Auto-fixed / investigated issues

**1. [Investigated, not auto-fixed — factual record] Untracked-path count observed at 248, one
below the plan's stated "at least 249" floor**
- **Found during:** Task 2 step 6, the preservation attestation.
- **Issue:** `git status --porcelain | grep -c '^??'` returned `248`. The plan's acceptance
  criterion requires "at least 249," reasoning that a decrease means protected Wave 2D work was
  removed (T-1-11).
- **Investigation:** (a) `03-RESEARCH.md:71,1606`, an earlier measurement from this same phase's
  first research pass, independently recorded **exactly 248 untracked paths** — the figure this
  session observed, to the entry. (b) The "~249"/"256 entries total" figure comes from a *later*
  re-measurement recorded in `03-CONTEXT.md`'s D3-31, from the phase's second discuss pass. The two
  source documents disagree with each other by exactly one entry, predating this plan's own
  execution entirely. (c) This plan's own git history contains exactly two commits (`8a437982a3`,
  `308dc13b98`), both individually diffed with `git diff --diff-filter=D HEAD~1 HEAD` (empty for
  both) and both `git show --stat`-inspected to confirm only their declared files were touched. (d)
  No destructive git command (`git clean`/`reset`/`stash`/`checkout --`) was run at any point —
  verified by reviewing every Bash invocation issued in this session, which were exclusively `git
  status`, `git diff`, `git add <named paths>`, `git commit`, `git log`, and `git show`. (e) `.vs/`
  (a Visual Studio artifact directory, unrelated to Wave 2D content) is present in the current
  untracked set and was already present in the git status shown at the very start of this session,
  before any action was taken.
- **Conclusion:** this is a pre-existing inconsistency between two of the phase's own baseline
  measurements, not evidence that this plan or Phase 3's execution removed protected work. Recorded
  here honestly rather than silently reported as satisfying "at least 249," per this project's
  standing rule that a claim must be checked, not narrated around.
- **Files modified:** none — this is an attestation finding, not a code change.
- **Verification:** the seven-path modified-tracked-path set and its `git diff --numstat` values
  (the primary, byte-exact preservation check) both reproduce the baseline exactly; only the
  coarser untracked *count* shows the one-entry discrepancy.
- **Committed in:** N/A (finding recorded in this SUMMARY; no commit required).

**2. [Rule 1 - Bug, in this SUMMARY's own draft] This SUMMARY's own prose initially tripped
`test_every_phase_three_checkpoint_summary_is_in_a_permissible_state`, forcing `DEFECT`**
- **Found during:** the post-write full-suite run (`./.venv/Scripts/python.exe -m pytest -q`), after
  `03-08-SUMMARY.md` was first committed — the moment the file stopped being "does not exist yet"
  and the test's explicit skip stopped applying.
- **Issue:** an earlier draft of the `## Status` section referenced the checkpoint heading verbatim
  (`` See `## Checkpoint — ROADMAP criterion 3 (blocking human code inspection)` below `` ), and the
  Task 1 accomplishments bullet quoted the verbatim-response marker literally while describing
  `test_no_summary_in_the_phase_claims_a_ruling_without_the_verbatim_marker`. Because `_summary_
  state` locates the ruling section by the **first** occurrence of the heading text, both of these
  earlier, purely descriptive occurrences moved the section boundary earlier than the real
  `## Checkpoint —` heading — and within that earlier boundary, both markers (`RULING NOT
  PERFORMED` at line 46 in the frontmatter and the quoted verbatim-marker literal) appeared without
  `PARTIAL RULING`, which is exactly the `DEFECT` state by design. This is the precise failure mode
  the gate exists to catch, now caught against this very file rather than a hypothetical one.
- **Fix:** reworded both prose references to describe the heading and marker without reproducing
  their exact literal text (`"the Checkpoint section further below (heading: ROADMAP criterion 3,
  blocking human code inspection)"` and `"the verbatim-response marker"`), leaving the real heading
  at line 401 as the first and only occurrence.
- **Files modified:** `.planning/phases/03-real-evidence-acquisition/03-08-SUMMARY.md`.
- **Verification:** `./.venv/Scripts/python.exe -m pytest tests/test_aa4_real_evidence_checkpoint_
  record.py -v` → 3 passed. The classifier command
  (`... c._summary_state(pathlib.Path('.planning/phases/03-real-evidence-acquisition/03-08-
  SUMMARY.md').read_text(...))`) → prints `NOT PERFORMED`, never `DEFECT`. Full suite re-run:
  **406 passed, 0 skipped, 0 failed** (the skip that applied during Task 2's gate run no longer
  applies now that this SUMMARY exists and is well-formed).
- **Committed in:** the plan-metadata commit alongside this SUMMARY's final version.

---

**Total deviations:** 2 (1 investigated finding, 1 auto-fixed bug in this document's own draft).
**Impact on plan:** No scope creep, no weakening of any gate. The finding does not indicate
destructive action by this plan and is surfaced for the record rather than concealed.

## Issues Encountered

None beyond the untracked-count investigation above, itself discovered by running the plan's own
required attestation step exactly as specified — which is what that step exists to catch.

## User Setup Required

None — no external service configuration required.

## Next Phase Readiness

- **Phase 3's automated closure is complete.** Every gate this plan can run without a human ruling
  is green: 405 passed / 1 skipped (0 failed, 0 errors), scoped lint clean, config/contract-freeze
  intact, nineteen-file surface confirmed, 99-row mitigation-enforcement audit clean, and
  `03-VALIDATION.md` fully filled.
- **Phase 3 is NOT closed on ROADMAP success criterion 3.** The blocking human code inspection
  (Task 3) requires a genuine developer ruling, not performed in this session. Per D3-29's
  completion semantics, this does not block Phase 4 (which depends on this module's behaviour, not
  on the inspection), but `03-VERIFICATION.md` (when produced) must report criterion 3's human half
  as absent, not satisfied.
- **Awaiting:** the developer's own reading of the three Phase 3 modules and a ruling on the four
  inspection points above (all four, some, or none) — see the checkpoint section for the exact
  question and the prepared, non-binding recommendation.
- No blockers to Phase 4 planning. The one open item (the untracked-count discrepancy) is a
  documentation-baseline inconsistency predating this plan, not a code or protected-data concern,
  and does not block anything downstream.

---
*Phase: 03-real-evidence-acquisition*
*Completed: 2026-08-29 (Tasks 1-2; Task 3 outstanding — checkpoint not performed)*

## Self-Check: PASSED

`tests/test_aa4_real_evidence_checkpoint_record.py`, `.planning/phases/03-real-evidence-
acquisition/03-08-SUMMARY.md`, and `.planning/phases/03-real-evidence-acquisition/03-VALIDATION.md`
all verified present on disk; commit hashes `8a437982a3`, `308dc13b98`, `186fcc9a33` all verified
present in `git log --oneline --all`.
