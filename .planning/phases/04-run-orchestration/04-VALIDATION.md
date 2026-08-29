---
phase: 4
slug: run-orchestration
status: complete
nyquist_compliant: true
wave_0_complete: true
created: 2026-08-29
task_ids_assigned: 2026-08-29
gate_closed: 2026-08-29
---

# Phase 4 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution.
> Derived from `04-RESEARCH.md` § Validation Architecture. Task IDs were filled in by the planner on
> 2026-08-29; every row below is claimed by at least one task. **Every row's Status was set from an
> observed run of that row's own command by plan 04-09 Task 2 step 10 on 2026-08-29 -- all 44 rows
> green, no row `TBD` in Task ID/Plan/Wave/Threat Ref, `nyquist_compliant` and `wave_0_complete` both
> set true.**

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest 8.4.2 [VERIFIED: `pytest --version`, unchanged since Phase 3] |
| **Config file** | `pyproject.toml` — `testpaths = ["tests"]`, `addopts = "--basetemp=.pytest-temp"` |
| **Import mode** | default `prepend`; **no** `tests/__init__.py`, **no** `conftest.py` (G-2 carried from Phase 3, re-verified: neither exists today). Do not add either — prepend mode is load-bearing for the cross-file `assert_pure` import |
| **Interpreter** | `./.venv/Scripts/python.exe` — **never** bare `python` (CLAUDE.md environment invariant, threat T-1-28) |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration.py tests/test_aa4_run_orchestration_purity.py -q` |
| **Full suite command** | `./.venv/Scripts/python.exe -m pytest -q` |
| **Baseline** | **421 tests passing in 8.95s** at HEAD `5dfba8217b` [VERIFIED 2026-08-29 by the Phase 4 researcher]. Re-measure immediately before Wave 0 — the worktree drifts. Plan 04-01 Task 1 records the observed number and every later plan compares against the previous plan's recorded figure, never against 421 directly |
| **Estimated runtime** | ~9 seconds full suite |

---

## Sampling Rate

- **After every task commit:** `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration.py tests/test_aa4_run_orchestration_purity.py -q`
- **After every plan wave:** `./.venv/Scripts/python.exe -m pytest -q` **plus** the scoped ruff
  command for the files that wave edited **plus** `git diff --quiet -- pyproject.toml` **plus**
  `git status --porcelain -- evidence/` (D4-16 — the suite must have created nothing there)
- **Before `/gsd:verify-work`:** full suite green, `./.venv/Scripts/python.exe scripts/validate_contract_bundle.py --root .`
  exit 0, scoped lint clean, D4-16's evidence-root check clean, and the mitigation-enforcement
  audit (every `mitigate` row's named check confirmed to exist and to be non-vacuous —
  CLAUDE.md § Threat models). Plan 04-09 Task 2 runs all of these as the phase gate
- **Max feedback latency:** 15 seconds

---

## Per-Task Verification Map

Task ID format is `PP-P-TT` (phase-plan-taskordinal), matching `02-VALIDATION.md`'s and
`03-VALIDATION.md`'s convention. Threat Ref cites the STRIDE row, in the plan that creates the check,
naming that check as its enforcing mechanism.

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---------|------|------|-------------|------------|-----------------|-----------|-------------------|-------------|--------|
| 04-01-02 | 04-01 | 1 | (D3-17 precedent) | T-4-01, T-4-03 | Check enum widened 13 → 18 **before** any Phase 4 module emits a record | schema | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_governed_result_schema.py::test_phase_four_check_names_validate -x` | ❌ W0 | ✅ green |
| 04-01-01 | 04-01 | 1 | (D3-17 precedent) | T-4-02 | The exactly-13 equality assertion is **rewritten in the same commit** as the widening — it is a pre-existing green test that the widening otherwise breaks (04-RESEARCH.md §E, `tests/test_aa4_governed_result_schema.py:201-218`) | schema | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_governed_result_schema.py -q` | ⚠️ exists, must be edited | ✅ green |
| 04-01-01 | 04-01 | 1 | (D3-17 precedent) | T-4-03 | Widening is provably non-regressing — the subset (`<=`) assertion still holds for all three prior phases | schema | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_governed_result_schema.py -q` (the `:146` subset assertion) | ✅ exists | ✅ green |
| 04-03-01 | 04-03 | 1 | (D4-06) | T-4-12 | The three upstream envelope fixtures are what the real modules produced, not hand-typed approximations — the module is re-run against the same pinned seam inputs and compared | unit | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration_fixtures.py::test_committed_envelope_fixtures_match_module_output -x` | ❌ W0 | ✅ green |
| 04-03-02 | 04-03 | 1 | (D4-14) | T-4-13, T-4-14 | Every Phase 4 fixture is double-marked and mentions no real grant id, and the extended direction-two reserved-prefix sweep still finds planted offenders | structural | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration_fixtures.py::test_every_phase_four_fixture_is_double_marked tests/test_aa4_one_run_authorization_artifact.py -q` | ❌ W0 | ✅ green |
| 04-06-01 | 04-06 | 4 | ORCH-01 | T-4-38 | Sealing a complete `EXECUTION_BLOCKED` run persists a schema-conformant record rather than failing to persist — asserted by bytes on disk, not by the returned dict | unit | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration.py::test_seal_blocked_run_persists_a_schema_conformant_record -x` | ❌ W0 | ✅ green |
| 04-06-01 | 04-06 | 4 | ORCH-01 | T-4-40, T-4-20 | A sink write failure is a named tier-1 governed stop; the complete record is still returned in-memory (D4-04) | unit | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration.py::test_sink_failure_is_a_governed_stop_not_a_raise -x` | ❌ W0 | ✅ green |
| 04-06-01 | 04-06 | 4 | ORCH-01 | T-4-39, T-4-41 | A schema-invalid record is a named tier-1 stop and is **not** written, distinctly from an unavailable validator (D4-12) | unit | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration.py::test_schema_invalid_record_is_a_governed_stop_and_is_not_written -x` | ❌ W0 | ✅ green |
| 04-06-03 | 04-06 | 4 | ORCH-01 | T-4-44, T-4-36 | D4-03's golden sealed record byte-compares against the committed fixture (the claim becomes an artifact plus a command) | unit | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration.py::test_sealed_record_matches_the_golden_fixture_byte_for_byte -x` | ❌ W0 | ✅ green |
| 04-04-03 | 04-04 | 2 | ORCH-01 | T-4-19, T-4-10 | D4-02's path-containment guard refuses traversal payloads and creates no file, with the mandatory reach control (parametrized, mirroring `_require_in_fixture_dir`) | unit, parametrized | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_record_sink.py::test_sink_refuses_paths_outside_its_root -x` | ❌ W0 | ✅ green |
| 04-04-03 | 04-04 | 2 | ORCH-01 | T-4-23 | D4-12's freeze-pin equivalent: the loaded sealed-record schema is the one committed copy, and no parallel copy exists in the tree | structural | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_sealed_run_record_schema.py::test_validator_loads_the_committed_schema -x` | ❌ W0 | ✅ green |
| 04-04-03 | 04-04 | 2 | ORCH-01 | T-4-24, T-4-25 | D4-16: a full suite run creates nothing under the real `evidence/` root, and no test constructs a sink over it | structural | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_record_sink.py::test_full_suite_never_writes_the_real_evidence_root -x` | ❌ W0 | ✅ green |
| 04-02-02 | 04-02 | 1 | ORCH-02 | T-4-06 | Sealed record's execution-state and result-status enums are disjoint by construction (zero overlap, non-vacuous: a shared member fails it) | schema | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_sealed_run_record_schema.py::test_execution_state_and_result_state_enums_are_disjoint -x` | ❌ W0 | ✅ green |
| 04-06-02 | 04-06 | 4 | ORCH-02 | T-4-42, T-4-33 | In-module representation cannot substitute one state for the other — D4-10's second layer, 02-03's field-disjoint frozen types with exact-identity guards | unit | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration.py::test_execution_state_and_result_state_are_not_interchangeable -x` | ❌ W0 | ✅ green |
| 04-02-02 | 04-02 | 1 | ORCH-03 | T-4-07 | Sealed record carries `authorization_id`, window, `consumed` — the schema requires all three, and absent stays distinguishable from explicit null | schema | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_sealed_run_record_schema.py::test_authorization_metadata_fields_are_required -x` | ❌ W0 | ✅ green |
| 04-06-02 | 04-06 | 4 | ORCH-03 | T-4-43 | The record's authorization sub-object matches the committed `AA4-BLUTO-ONE-RUN-002` fields exactly | unit | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration.py::test_authorization_metadata_matches_the_committed_record -x` | ❌ W0 | ✅ green |
| 04-07-01 | 04-07 | 5 | ORCH-04 | T-4-48, T-4-29 | **The positive control.** Aggregation returns `PASS` on an all-clean synthetic fixture set — this is what makes the suppression matrix non-vacuous (D4-13(1); without it ORCH-04 passes trivially against a vocabulary with no `PASS`) | unit | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration.py::test_aggregation_returns_pass_on_an_all_clean_input -x` | ❌ W0 | ✅ green |
| 04-07-01 | 04-07 | 5 | ORCH-04 | T-4-48 | Flipping any one of the three underlying results to `UNRESOLVED`/`EXECUTION_BLOCKED`/`FAIL` removes `PASS` | unit, parametrized | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration.py::test_pass_is_suppressed_when_any_underlying_result_is_not_clean -x` | ❌ W0 | ✅ green |
| 04-02-02 | 04-02 | 1 | ORCH-04 | T-4-08 | Structural backstop: a `PASS` result-status value is refused by the sealed-record schema, with the rejection control proving it fires (D4-13(2), the `const NOT_PROMOTED` pattern) | schema | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_sealed_run_record_schema.py::test_result_state_rejects_pass -x` | ❌ W0 | ✅ green |
| 04-07-01 | 04-07 | 5 | ORCH-04 | T-4-49, T-4-30 | A computed `PASS` aggregate is refused at sealing under its **own** named reason code, never silently downgraded to `EXECUTION_BLOCKED` | unit | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration.py::test_pass_aggregate_is_refused_at_sealing_under_its_own_code -x` | ❌ W0 | ✅ green |
| 04-07-01 | 04-07 | 5 | ORCH-04 | T-4-51, T-4-28 | D4-06's mapping: a tier-1 could-not-verify reason yields `UNRESOLVED`, tier-2-only yields `FAIL`, and a mixed set yields `UNRESOLVED` — the two are never conflated (D-11) | unit, parametrized | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration.py::test_tier_one_maps_to_unresolved_and_tier_two_maps_to_fail -x` | ❌ W0 | ✅ green |
| 04-07-01 | 04-07 | 5 | ORCH-04 | T-4-52 | D4-07: the required set is exactly three and is not caller-settable — pinned so it cannot be narrowed, with no requiredness parameter in the signature | unit | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration.py::test_required_underlying_result_set_is_frozen_at_three -x` | ❌ W0 | ✅ green |
| 04-07-01 | 04-07 | 5 | ORCH-04 | T-4-51, T-4-37 | A malformed or missing upstream envelope is itself a tier-1 stop, and an unrecognised upstream code is a could-not-verify rather than a guess | unit | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration.py::test_malformed_upstream_envelope_is_a_tier_one_stop -x` | ❌ W0 | ✅ green |
| 04-07-01 | 04-07 | 5 | ORCH-04 | T-4-50 | Orchestration's upstream tier sets classify **every** reason code all three upstream modules declare, with the two sets disjoint — an omission is a named failure, not a silent misclassification | unit | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration.py::test_upstream_tier_sets_classify_every_code_each_module_declares -x` | ❌ W0 | ✅ green |
| 04-07-02 | 04-07 | 5 | ORCH-05 | T-4-53, T-4-31 | Reuse of the expired `AA4-BLUTO-ONE-RUN-002` is refused, naming **expiry** as the envelope's primary reason (ROADMAP criterion 5's exact wording) | unit | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration.py::test_expired_committed_authorization_is_refused_by_name -x` | ❌ W0 | ✅ green |
| 04-07-02 | 04-07 | 5 | ORCH-05 | T-4-54, T-4-15 | Reuse of an already-consumed **synthetic** authorization is refused under a distinct code — the committed 002 record is `consumed: false` and cannot exercise this path (D4-08's planner note) | unit | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration.py::test_consumed_authorization_is_refused_distinctly_from_expired -x` | ❌ W0 | ✅ green |
| 04-08-02 | 04-08 | 6 | ORCH-05 | T-4-62 | `normalize_utc_instant` is **imported** from `aa4_real_evidence`, never reimplemented (D4-08, the D3-24/F-1 rule) — proved by identity, by source, and by AST | structural | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration_purity.py::test_normalize_utc_instant_is_imported_not_reimplemented -x` | ❌ W0 | ✅ green |
| 04-07-03 | 04-07 | 5 | ORCH-06 | T-4-57, T-4-35 | Every gate-stop scenario leaves a `gate_trail` entry naming the gate **and** a non-empty unmet prerequisite | unit, parametrized | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration.py::test_gate_trail_names_the_gate_and_the_unmet_prerequisite -x` | ❌ W0 | ✅ green |
| 04-07-03 | 04-07 | 5 | ORCH-06 | T-4-57, T-4-58 | `gate_trail` always contains one entry per gate, including `NOT_REACHED` gates (D4-11, completeness over brevity per D-07/D-17) | unit | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration.py::test_gate_trail_is_complete_including_not_reached_gates -x` | ❌ W0 | ✅ green |
| 04-06-03 | 04-06 | 4 | (D4-05) | T-4-46 | Every AA4 run state maps onto a value that actually exists in the frozen Wave 2D vocabulary — read from `contracts/registry/evaluation_status_vocabulary.json`, membership asserted, nothing frozen touched | unit | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration.py::test_every_run_state_maps_onto_the_frozen_vocabulary -x` | ❌ W0 | ✅ green |
| 04-08-03 | 04-08 | 6 | (D3-16, carried) | T-3-16 | No Phase 4 file enters `contracts/schemas/wave2d_evaluation_result.schema.json`, imports the Wave 2D `orchestration` module, or reaches a promotion surface (Gate B-1, three arms with a control each) | structural | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration_purity.py::test_no_phase_four_file_reaches_a_promotion_surface -x` | ❌ W0 | ✅ green |
| 04-09-02 | 04-09 | 7 | (D4-05) | T-1-09, T-1-25 | Contract freeze unbroken — the frozen vocabulary and all four schemas still match their sha256 pins, and `contracts/` is untouched (Gate B-2) | command | `./.venv/Scripts/python.exe scripts/validate_contract_bundle.py --root .` | ✅ exists | ✅ green |
| 04-08-02 | 04-08 | 6 | (all) | T-4-60, T-4-27 | Pure module import closure is allowlisted — `{__future__, typing}` plus the one sanctioned `normalize_utc_instant` import, with `pathlib`/`io`/`os`/`json`/`hashlib`/`datetime`/`jsonschema`/`referencing` each named and ruled out (Gate F-1) | structural | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration_purity.py::test_orchestration_import_closure_is_allowlisted -x` | ❌ W0 | ✅ green |
| 04-08-02 | 04-08 | 6 | (all) | T-4-61 | The pure module imports none of its providers; the only `hayes_verify` target is `aa4_real_evidence` and the only name taken from it is `normalize_utc_instant` | structural | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration_purity.py::test_orchestration_does_not_import_its_providers -x` | ❌ W0 | ✅ green |
| 04-08-02 | 04-08 | 6 | (all) | T-4-63 | No network-capable import anywhere in the phase surface — the stronger Gate F-2 claim Phase 3 took, over the same ten modules | structural | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration_purity.py::test_phase_four_network_capable_imports_are_confined -x` | ❌ W0 | ✅ green |
| 04-08-02 | 04-08 | 6 | (all) | T-4-64 | The sink module is the **sole** file with write-capable calls in the phase surface (D4-01's capability-by-absence claim, discriminated by the existing `violator_file_write.py` control) | structural | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration_purity.py::test_sink_module_is_the_only_writer_in_phase_four -x` | ❌ W0 | ✅ green |
| 04-08-01 | 04-08 | 6 | (all) | T-4-59 | Analyser is the proved launcher analyser, not a copy (the identity pin at `test_aa4_live_runtime_purity.py:51-59`) | structural | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration_purity.py::test_purity_analyser_is_the_launcher_gates_analyser -x` | ❌ W0 | ✅ green |
| 04-08-01 | 04-08 | 6 | (all) | T-2-43 | File surface derived from the tree by two independent clauses, not enumerated; derivation asserted non-empty; `.pytest-temp/` and `__pycache__/` excluded (T-2-43) | structural | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration_purity.py::test_phase_four_file_surface_is_derived_from_the_tree -x` | ❌ W0 | ✅ green |
| 04-08-03 | 04-08 | 6 | (D4-14) | T-4-65, T-4-13 | Reserved `FIXTURE-NOT-A-GRANT-` prefix and the self-describing record kind cover `run_id`s, sealed records, and upstream-envelope fixture ids, **both** guard directions plus the non-vacuity controls, with the predicates imported and identity-pinned | structural | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration_purity.py::test_reserved_prefix_covers_run_ids_and_envelope_fixtures -x` | ❌ W0 | ✅ green |
| 04-02-02 | 04-02 | 1 | (D4-14) | T-4-09 | Every sealed record carries a self-describing `record_kind`, so a record separated from its directory still says what it is (D3-26's anticipated failure mode) | schema | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_sealed_run_record_schema.py::test_record_kind_is_required_and_const_pinned -x` | ❌ W0 | ✅ green |
| 04-08-03 | 04-08 | 6 | (CLAUDE.md § Threat models) | T-1-07 | Every gate name this phase's plan threat models cite exists as a callable — a mitigation naming a check that was never written is the Phase 1 failure that produced `CLAUDE.md` | structural | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration_purity.py::test_phase_four_gate_names_referenced_by_plan_threat_models_all_exist -x` | ❌ W0 | ✅ green |
| 04-09-01 | 04-09 | 7 | (D4-15) | T-1-07, T-4-67 | Checkpoint SUMMARY is in a permissible state — the **Phase-4 sibling** of D3-29's gate, with its own non-vacuity guard (`test_phase_contains_at_least_one_checkpoint_plan`, hard-coded to `04-09-PLAN.md`) | structural | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration_checkpoint_record.py::test_every_phase_four_checkpoint_summary_is_in_a_permissible_state -x` | ❌ W0 | ✅ green |
| 04-08-01 | 04-08 | 6 | (TEST-03, carried) | carried Phase 1 control — created by 04-08-01; no Phase 4 STRIDE row, the sweep is a carried control rather than a new mitigation | No key material in any Phase 4 file, with the `_THIS_FILE_ENTRY` exclusion scoped to the byte-content arm only | structural | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration_purity.py::test_phase_four_files_exist_and_carry_no_key_material -x` | ❌ W0 | ✅ green |
| 04-01-01 | 04-01 | 1 | (D-01, carried) | T-1-25, T-4-SC | Zero new dependencies — `pyproject.toml` byte-unchanged; D3-28's named command extended by 04-09-02 to `contracts.py`, `aa4_evidence_contract.py`, and `orchestration.py` | command | `git diff --quiet -- pyproject.toml` (exit 0) | ✅ exists | ✅ green |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

**Non-vacuity requirement.** Every structural gate above must carry an inline synthetic
non-vacuity control, in the form established at `tests/test_aa4_live_runtime_purity.py:129-131`,
`:162-163`, `:367-377`. A gate without one does not satisfy `CLAUDE.md` § Threat models and must
not be cited as a mitigation. In addition, ten of this phase's controls must be **observed failing**
against a deliberately perturbed tree and then observed green again, with both outputs recorded in
their plan's SUMMARY: the disjointness and `PASS`-rejection schema controls (04-02-02), the extended
reserved-prefix sweep (04-03-02), D4-16's two arms (04-04-03), the build-before-write ordering
(04-06-01), the exact-identity state guard (04-06-02), the golden byte comparison (04-06-03), the
ORCH-04 vacuity demonstration and the tier-completeness proof (04-07-01), the offset-form normalizer
(04-07-02), the trail-completeness assertion (04-07-03), the file-surface derivation (04-08-01), the
sole-writer sweep (04-08-02), and Gate B-1 (04-08-03).

**The sharpest vacuity trap in this phase.** ORCH-04 ("never emits an aggregate PASS") passes
trivially against a module whose vocabulary has no `PASS`. The positive-control row above is the
whole defence: **`PASS` must be reachable for its absence to mean anything.** This is the
WR-04 / T-1-19 shape for the fourth time in this repository — a schema whose constraints no runtime
path exercises is the root cause that produced CR-01. Plan 04-07 Task 1 does not merely assert the
positive control; it requires the vacuity itself to be **demonstrated** by removing `"PASS"` from
`AGGREGATE_PRECEDENCE` and recording that the suppression matrix still passes while the positive
control fails.

---

## Wave 0 Requirements

- [ ] `schemas/aa4_governed_result.schema.json` — widen the `checks[].check` enum 13 → 18 **before** any Phase 4 module emits a record (D3-17) — **plan 04-01, wave 1**
- [ ] `tests/test_aa4_governed_result_schema.py` — add the Phase 4 check-name test **and edit** the exactly-13 equality assertion at `:201-218` in the same commit (04-RESEARCH.md §E) — **plan 04-01, wave 1**
- [ ] `schemas/aa4_sealed_run_record.schema.json` — the new sealed-record schema, additive-only, `additionalProperties: false` at **its own** root — **plan 04-02, wave 1**
- [ ] `tests/test_aa4_sealed_run_record_schema.py` — schema self-validity, enum disjointness, const-pin negative controls; the freeze-pin test is appended by plan 04-04 — **plans 04-02 and 04-04, waves 1 and 2**
- [ ] `tests/fixtures/aa4_run_orchestration/` — the three upstream governed-envelope fixtures in clean and blocked variants, generated by running the real modules, plus the synthetic **consumed** authorization the committed 002 record cannot express — **plan 04-03, wave 1**
- [ ] `src/hayes_verify/aa4_run_record_sink.py` — the single impure module: write capability, validator, serializer, digest, and three zero-argument sources — **plan 04-04, wave 2**
- [ ] `tests/test_aa4_run_record_sink.py` — traversal refusals with their reach control, the never-raises write path, serializer determinism, and D4-16's real-root-untouched assertion — **plan 04-04, wave 2**
- [ ] `src/hayes_verify/aa4_run_orchestration.py` — the pure decision module — **plan 04-05, wave 3**
- [ ] `tests/test_aa4_run_orchestration.py` — behaviour and governed stops for all six ORCH requirements — **plans 04-06 and 04-07, waves 4 and 5**
- [ ] `tests/fixtures/aa4_runs/` — the one committed golden sealed record (D4-03) — **plan 04-06, wave 4**
- [ ] `tests/test_aa4_run_orchestration_purity.py` — import closure, provider non-import, network confinement, sole-writer sweep, tree-derived surface, reserved-prefix guards, key-material sweep, Gate B-1, and the threat-model gate-name existence check — **plan 04-08, wave 6**
- [ ] `tests/test_aa4_run_orchestration_checkpoint_record.py` — D4-15's Phase-4 sibling of the Phase-3 checkpoint gate — **plan 04-09, wave 7**
- [ ] Re-measure the true baseline immediately before Wave 0 begins: `./.venv/Scripts/python.exe -m pytest -q` (421 recorded 2026-08-29 at HEAD `5dfba8217b`; drift is possible before execution starts) — **plan 04-01 Task 1**

Framework install: **none required** — pytest 8.4.2, jsonschema 4.26.0, referencing, and ruff 0.16.3 are all present. D-01 forbids adding any.

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| D4-15's scope judgement — whether writing files to disk (D4-01/D4-02) and being able to express `PASS` (D4-13) stay within the approved static-only scope | (phase-wide; feeds Phase 6 GATE-02) — **plan 04-09 Task 3** | This is a judgement about new capability, the class `CLAUDE.md` says no test can settle. **Never satisfied by agent-authored text; never auto-approvable regardless of `workflow.auto_advance`; a partial ruling closes only the part ruled on.** An agent may prepare a recommendation; it may not rule, and it may not record a ruling that was not given | Developer reads the four-point inspection prepared under the "RECOMMENDATION ONLY — NOT A RULING" framing (`01-INSPECTION-RECOMMENDATION.md`'s shape) and responds. The SUMMARY may contain exactly two things: the developer's verbatim response under `DEVELOPER RESPONSE (VERBATIM):`, or the literal line `RULING NOT PERFORMED` with a reason, under the exact heading `## Checkpoint — Phase 4 scope (blocking human ruling on two new capabilities)`. **As of plan time this checkpoint has NOT been performed.** If it is never given, D3-29's completion semantics apply: Phase 4 completes with the `RULING NOT PERFORMED` record, `04-VERIFICATION.md` reports the scope judgement as absent, and Phase 5 is not blocked |
| Mitigation-enforcement audit | (all) — **plan 04-09 Task 2 step 9** | `CLAUDE.md` requires every `mitigate` row to name an executable check; whether the named check *actually enforces* the claim is a judgement | For each `mitigate` row in each plan's `<threat_model>`: locate the named test, run it, then neutralise the control it guards and confirm the test fails. The continuous half — that every cited gate name exists at all — is `tests/test_aa4_run_orchestration_purity.py::test_phase_four_gate_names_referenced_by_plan_threat_models_all_exist` |

*Live-run verifications are out of scope: no live run, live evidence acquisition, result
persistence beyond sealed-blocked records, GitHub App use against the target repository, workflow
dispatch, push, merge, or binding activation is authorized in this milestone
(`AA4-BLUTO-ONE-RUN-002` expired unused). Every criterion above is checkable by fixture test, code
inspection, or written record.*

---

## Validation Sign-Off

- [x] All tasks have `<automated>` verify or Wave 0 dependencies
- [x] Every row's Task ID is filled in (no `TBD` remaining)
- [x] Sampling continuity: no 3 consecutive tasks without automated verify
- [x] Wave 0 covers all MISSING references
- [x] Every structural gate carries an inline synthetic non-vacuity control *(asserted at execution; audited by 04-09 Task 2 step 9 -- confirmed present across all 12 structural gates in `tests/test_aa4_run_orchestration_purity.py` plus the checkpoint-record gate)*
- [x] ORCH-04's positive control (`PASS` is reachable) exists and passes — without it the suppression matrix is vacuous *(04-07 Task 1; re-observed green at 04-09's gate)*
- [x] No watch-mode flags
- [x] Feedback latency < 15s
- [x] `nyquist_compliant: true` set in frontmatter *(set by 04-09 Task 2 step 10 -- all 44 rows observed green)*

**Approval:** Task IDs assigned 2026-08-29 by the phase planner. Status column filled from an
observed run of every row's own command by plan 04-09 Task 2 step 10 on 2026-08-29 -- all 44 rows
green, `nyquist_compliant: true`, `wave_0_complete: true`. Phase 4's machine-checkable gate is
closed; the outstanding item is D4-15's blocking human checkpoint (plan 04-09 Task 3), which as of
this gate has not yet been presented.
