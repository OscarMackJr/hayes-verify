---
phase: 4
slug: run-orchestration
status: draft
nyquist_compliant: false
wave_0_complete: false
created: 2026-08-29
---

# Phase 4 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution.
> Derived from `04-RESEARCH.md` § Validation Architecture. Task IDs are filled in by the
> planner; every row below must be claimed by at least one task before execution begins.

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
| **Baseline** | **421 tests passing in 8.95s** at HEAD `5dfba8217b` [VERIFIED 2026-08-29 by the Phase 4 researcher]. Re-measure immediately before Wave 0 — the worktree drifts |
| **Estimated runtime** | ~9 seconds full suite |

---

## Sampling Rate

- **After every task commit:** `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration.py tests/test_aa4_run_orchestration_purity.py -q`
- **After every plan wave:** `./.venv/Scripts/python.exe -m pytest -q` **plus** the scoped ruff
  command for the files that wave edited **plus** `git diff --quiet -- pyproject.toml` **plus**
  `git status --porcelain -- evidence/` (D4-16 — the suite must have created nothing there)
- **Before `/gsd:verify-work`:** full suite green (421 + N), `./.venv/Scripts/python.exe scripts/validate_contract_bundle.py --root .`
  exit 0, scoped lint clean, D4-16's evidence-root check clean, and the mitigation-enforcement
  audit (every `mitigate` row's named check confirmed to exist and to be non-vacuous —
  CLAUDE.md § Threat models)
- **Max feedback latency:** 15 seconds

---

## Per-Task Verification Map

Task IDs are assigned by the planner. Threat refs are assigned by each plan's `<threat_model>`.
A row whose Task ID is still `TBD` at execution time is an uncovered requirement.

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---------|------|------|-------------|------------|-----------------|-----------|-------------------|-------------|--------|
| TBD | TBD | TBD | (D3-17 precedent) | TBD | Check enum widened 13 → N **before** any Phase 4 module emits a record | schema | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_governed_result_schema.py::test_phase_four_check_names_validate -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | (D3-17 precedent) | TBD | The exactly-13 equality assertion is **rewritten in the same commit** as the widening — it is a pre-existing green test that the widening otherwise breaks (04-RESEARCH.md §E, `tests/test_aa4_governed_result_schema.py:201-218`) | schema | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_governed_result_schema.py -q` | ⚠️ exists, must be edited | ⬜ pending |
| TBD | TBD | TBD | (D3-17 precedent) | TBD | Widening is provably non-regressing — the subset (`<=`) assertion still holds | schema | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_governed_result_schema.py -q` (the `:146` subset assertion) | ✅ exists | ⬜ pending |
| TBD | TBD | TBD | ORCH-01 | TBD | Sealing a complete `EXECUTION_BLOCKED` run persists a schema-conformant record rather than failing to persist | unit | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration.py::test_seal_blocked_run_persists_a_schema_conformant_record -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | ORCH-01 | TBD | A sink write failure is a named tier-1 governed stop; the complete record is still returned in-memory (D4-04) | unit | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration.py::test_sink_failure_is_a_governed_stop_not_a_raise -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | ORCH-01 | TBD | A schema-invalid record is a named tier-1 stop and is **not** written (D4-12) | unit | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration.py::test_schema_invalid_record_is_a_governed_stop_and_is_not_written -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | ORCH-01 | TBD | D4-03's golden sealed record byte-compares against the committed fixture (the claim becomes an artifact plus a command) | unit | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration.py::test_sealed_record_matches_the_golden_fixture_byte_for_byte -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | ORCH-01 | TBD | D4-02's path-containment guard refuses traversal payloads (parametrized negative controls, mirroring `_require_in_fixture_dir`) | unit, parametrized | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_record_sink.py::test_sink_refuses_paths_outside_its_root -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | ORCH-01 | TBD | D4-12's freeze-pin: the loaded sealed-record schema is the committed one, not a local copy | structural | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_sealed_run_record_schema.py::test_validator_loads_the_committed_schema -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | ORCH-01 | TBD | D4-16: a full suite run creates nothing under the real `evidence/` root | structural | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_record_sink.py::test_full_suite_never_writes_the_real_evidence_root -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | ORCH-02 | TBD | Sealed record's execution-state and result-status enums are disjoint by construction (zero overlap, non-vacuous: a shared member fails it) | schema | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_sealed_run_record_schema.py::test_execution_state_and_result_state_enums_are_disjoint -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | ORCH-02 | TBD | In-module representation cannot substitute one state for the other — D4-10's second layer, 02-03's field-disjoint frozen types | unit | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration.py::test_execution_state_and_result_state_are_not_interchangeable -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | ORCH-03 | TBD | Sealed record carries `authorization_id`, window, `consumed` — the schema requires all three | schema | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_sealed_run_record_schema.py::test_authorization_metadata_fields_are_required -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | ORCH-03 | TBD | The record's authorization sub-object matches the committed `AA4-BLUTO-ONE-RUN-002` fields exactly | unit | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration.py::test_authorization_metadata_matches_the_committed_record -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | ORCH-04 | TBD | **The positive control.** Aggregation returns `PASS` on an all-clean synthetic fixture set — this is what makes the suppression matrix non-vacuous (D4-13(1); without it ORCH-04 passes trivially against a vocabulary with no `PASS`) | unit | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration.py::test_aggregation_returns_pass_on_an_all_clean_input -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | ORCH-04 | TBD | Flipping any one of the three underlying results to `UNRESOLVED`/`EXECUTION_BLOCKED`/`FAIL` removes `PASS` | unit, parametrized | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration.py::test_pass_is_suppressed_when_any_underlying_result_is_not_clean -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | ORCH-04 | TBD | Structural backstop: a `PASS` result-status value is refused by the sealed-record schema, with the rejection control proving it fires (D4-13(2), the `const NOT_PROMOTED` pattern) | schema | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_sealed_run_record_schema.py::test_result_state_rejects_pass -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | ORCH-04 | TBD | A computed `PASS` aggregate is refused at sealing under its **own** named reason code, never silently downgraded to `EXECUTION_BLOCKED` | unit | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration.py::test_pass_aggregate_is_refused_at_sealing_under_its_own_code -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | ORCH-04 | TBD | D4-06's mapping: a tier-1 could-not-verify reason yields `UNRESOLVED`, tier-2-only yields `FAIL` — the two are never conflated (D-11) | unit, parametrized | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration.py::test_tier_one_maps_to_unresolved_and_tier_two_maps_to_fail -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | ORCH-04 | TBD | D4-07: the required set is exactly three and is not caller-settable — pinned so it cannot be narrowed | unit | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration.py::test_required_underlying_result_set_is_frozen_at_three -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | ORCH-04 | TBD | A malformed or missing upstream envelope is itself a tier-1 stop | unit | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration.py::test_malformed_upstream_envelope_is_a_tier_one_stop -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | ORCH-05 | TBD | Reuse of the expired `AA4-BLUTO-ONE-RUN-002` is refused, naming **expiry** as the block reason (ROADMAP criterion 5's exact wording) | unit | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration.py::test_expired_committed_authorization_is_refused_by_name -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | ORCH-05 | TBD | Reuse of an already-consumed **synthetic** authorization is refused under a distinct code — the committed 002 record is `consumed: false` and cannot exercise this path (D4-08's planner note) | unit | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration.py::test_consumed_authorization_is_refused_distinctly_from_expired -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | ORCH-05 | TBD | `normalize_utc_instant` is **imported** from `aa4_real_evidence`, never reimplemented (D4-08, the D3-24/F-1 rule) | structural | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration_purity.py::test_normalize_utc_instant_is_imported_not_reimplemented -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | ORCH-06 | TBD | Every gate-stop scenario leaves a `gate_trail` entry naming the gate **and** the unmet prerequisite | unit, parametrized | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration.py::test_gate_trail_names_the_gate_and_the_unmet_prerequisite -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | ORCH-06 | TBD | `gate_trail` always contains one entry per gate, including `NOT_REACHED` gates (D4-11, completeness over brevity per D-07/D-17) | unit | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration.py::test_gate_trail_is_complete_including_not_reached_gates -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | (D4-05) | TBD | Every AA4 run state maps onto a value that actually exists in the frozen Wave 2D vocabulary — read from `contracts/registry/evaluation_status_vocabulary.json`, membership asserted | unit | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration.py::test_every_run_state_maps_onto_the_frozen_vocabulary -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | (D3-16, carried) | TBD | No Phase 4 file enters `contracts/schemas/wave2d_evaluation_result.schema.json` or reaches a promotion surface (Gate B-1) | structural | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration_purity.py::test_no_phase_four_file_reaches_a_promotion_surface -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | (D4-05) | TBD | Contract freeze unbroken — the frozen vocabulary and all four schemas still match their sha256 pins (Gate B-2) | command | `./.venv/Scripts/python.exe scripts/validate_contract_bundle.py --root .` | ✅ exists | ⬜ pending |
| TBD | TBD | TBD | (all) | TBD | Pure module import closure is allowlisted — exactly `{__future__, typing}` (Gate F-1) | structural | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration_purity.py::test_orchestration_import_closure_is_allowlisted -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | (all) | TBD | No network-capable import anywhere in the phase surface — the stronger Gate F-2 claim Phase 3 took, over the same ten modules | structural | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration_purity.py::test_phase_four_network_capable_imports_are_confined -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | (all) | TBD | The sink module is the **sole** file with write-capable calls in the phase surface (D4-01's capability-by-absence claim, discriminated by the existing `violator_file_write.py` control) | structural | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration_purity.py::test_sink_module_is_the_only_writer_in_phase_four -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | (all) | TBD | Analyser is the proved launcher analyser, not a copy (the identity pin at `test_aa4_live_runtime_purity.py:51-59`) | structural | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration_purity.py::test_purity_analyser_is_the_launcher_gates_analyser -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | (all) | TBD | File surface derived from the tree, not enumerated; derivation asserted non-empty; `.pytest-temp/` and `__pycache__/` excluded (T-2-43) | structural | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration_purity.py::test_phase_four_file_surface_is_derived_from_the_tree -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | (D4-14) | TBD | Reserved `FIXTURE-NOT-A-GRANT-` prefix extended to `run_id`s and upstream-envelope fixture ids, **both** guard directions plus the non-vacuity control | structural | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration_purity.py::test_reserved_prefix_covers_run_ids_and_envelope_fixtures -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | (D4-14) | TBD | Every sealed record carries a self-describing `record_kind`, so a record separated from its directory still says what it is (D3-26's anticipated failure mode) | schema | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_sealed_run_record_schema.py::test_record_kind_is_required_and_const_pinned -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | (D4-15) | TBD | Checkpoint SUMMARY is in a permissible state — the **Phase-4 sibling** of D3-29's gate, with its own non-vacuity guard (`test_phase_contains_at_least_one_checkpoint_plan`) | structural | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration_checkpoint_record.py::test_every_phase_four_checkpoint_summary_is_in_a_permissible_state -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | (TEST-03, carried) | TBD | No key material in any Phase 4 file | structural | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration_purity.py::test_phase_four_files_exist_and_carry_no_key_material -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | (D-01, carried) | TBD | Zero new dependencies — `pyproject.toml` byte-unchanged; D3-28's named command extended to every file this phase must prove unchanged | command | `git diff --quiet -- pyproject.toml` (exit 0) | ✅ exists | ⬜ pending |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

**Non-vacuity requirement.** Every structural gate above must carry an inline synthetic
non-vacuity control, in the form established at `tests/test_aa4_live_runtime_purity.py:129-131`,
`:162-163`, `:367-377`. A gate without one does not satisfy `CLAUDE.md` § Threat models and must
not be cited as a mitigation.

**The sharpest vacuity trap in this phase.** ORCH-04 ("never emits an aggregate PASS") passes
trivially against a module whose vocabulary has no `PASS`. The positive-control row above is the
whole defence: **`PASS` must be reachable for its absence to mean anything.** This is the
WR-04 / T-1-19 shape for the fourth time in this repository — a schema whose constraints no runtime
path exercises is the root cause that produced CR-01.

---

## Wave 0 Requirements

- [ ] `schemas/aa4_governed_result.schema.json` — widen the `checks[].check` enum 13 → N **before** any Phase 4 module emits a record (D3-17)
- [ ] `tests/test_aa4_governed_result_schema.py` — add the Phase 4 check-name test **and edit** the exactly-13 equality assertion at `:201-218` in the same commit (04-RESEARCH.md §E — otherwise the widening breaks a pre-existing green test)
- [ ] `schemas/aa4_sealed_run_record.schema.json` — the new sealed-record schema, additive-only, `additionalProperties: false` at **its own** root
- [ ] `tests/test_aa4_sealed_run_record_schema.py` — schema self-validity, enum disjointness, const-pin negative controls, freeze-pin
- [ ] `tests/test_aa4_run_orchestration.py` — behaviour + governed stops (all six ORCH requirements)
- [ ] `tests/test_aa4_run_orchestration_purity.py` — import closure, network confinement, sole-writer sweep, tree-derived surface, reserved-prefix guards, key-material sweep
- [ ] `tests/test_aa4_run_record_sink.py` — the impure sink's own tests, `tmp_path`-injected, plus D4-16's real-root-untouched assertion
- [ ] `tests/test_aa4_run_orchestration_checkpoint_record.py` — D4-15's Phase-4 sibling of the Phase-3 checkpoint gate
- [ ] `tests/fixtures/aa4_run_orchestration/` — the three upstream governed-envelope fixtures (launcher / runtime / evidence), each in a clean variant **and** at least one blocked/unresolved/fail variant. **None of these exist today** — `tests/fixtures/` holds only `aa4_evidence/` and `aa4_purity/`. This is real work, not a reuse
- [ ] `tests/fixtures/aa4_runs/` — the one committed golden sealed record (D4-03)
- [ ] `tests/fixtures/aa4_evidence/` — a new synthetic **consumed** authorization under the `FIXTURE-NOT-A-GRANT-` prefix; the committed 002 record is `consumed: false` and cannot exercise the consumed-reuse path
- [ ] Re-measure the true baseline immediately before Wave 0 begins: `./.venv/Scripts/python.exe -m pytest -q` (421 recorded 2026-08-29 at HEAD `5dfba8217b`; drift is possible before execution starts)

Framework install: **none required** — pytest 8.4.2, jsonschema 4.26.0, referencing, and ruff 0.16.3 are all present. D-01 forbids adding any.

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| D4-15's scope judgement — whether writing files to disk (D4-01/D4-02) and being able to express `PASS` (D4-13) stay within the approved static-only scope | (phase-wide; feeds Phase 6 GATE-02) | This is a judgement about new capability, the class `CLAUDE.md` says no test can settle. **Never satisfied by agent-authored text; never auto-approvable regardless of `workflow.auto_advance`; a partial ruling closes only the part ruled on.** An agent may prepare a recommendation; it may not rule, and it may not record a ruling that was not given | Developer reads the recommendation prepared under the "RECOMMENDATION ONLY — NOT A RULING" framing (`01-INSPECTION-RECOMMENDATION.md`'s shape) and responds. The SUMMARY may contain exactly two things: the developer's verbatim response under `DEVELOPER RESPONSE (VERBATIM):`, or the literal line `RULING NOT PERFORMED` with a reason. **As of plan time this checkpoint has NOT been performed.** If it is never given, D3-29's completion semantics apply: Phase 4 completes with the `RULING NOT PERFORMED` record, `04-VERIFICATION.md` reports the criterion honestly, and Phase 5 is not blocked |
| Mitigation-enforcement audit | (all) | `CLAUDE.md` requires every `mitigate` row to name an executable check; whether the named check *actually enforces* the claim is a judgement | For each `mitigate` row in each plan's `<threat_model>`: locate the named test, run it, then neutralise the control it guards and confirm the test fails |

*Live-run verifications are out of scope: no live run, live evidence acquisition, result
persistence beyond sealed-blocked records, GitHub App use against the target repository, workflow
dispatch, push, merge, or binding activation is authorized in this milestone
(`AA4-BLUTO-ONE-RUN-002` expired unused). Every criterion above is checkable by fixture test, code
inspection, or written record.*

---

## Validation Sign-Off

- [ ] All tasks have `<automated>` verify or Wave 0 dependencies
- [ ] Every row's Task ID is filled in (no `TBD` remaining)
- [ ] Sampling continuity: no 3 consecutive tasks without automated verify
- [ ] Wave 0 covers all MISSING references
- [ ] Every structural gate carries an inline synthetic non-vacuity control
- [ ] ORCH-04's positive control (`PASS` is reachable) exists and passes — without it the suppression matrix is vacuous
- [ ] No watch-mode flags
- [ ] Feedback latency < 15s
- [ ] `nyquist_compliant: true` set in frontmatter

**Approval:** pending
