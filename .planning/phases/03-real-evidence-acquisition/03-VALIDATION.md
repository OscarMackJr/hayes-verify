---
phase: 3
slug: real-evidence-acquisition
status: draft
nyquist_compliant: true
wave_0_complete: true
created: 2026-08-28
---

# Phase 3 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution.
> Derived from `03-RESEARCH.md` § Validation Architecture. Task IDs are filled in by the
> planner; every row below must be claimed by at least one task before execution begins.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest 8.4.2 [VERIFIED: `pytest --version`] |
| **Config file** | `pyproject.toml:25-28` — `testpaths = ["tests"]`, `addopts = "--basetemp=.pytest-temp"` |
| **Import mode** | default `prepend`; no `tests/__init__.py`, no `conftest.py` |
| **Interpreter** | `./.venv/Scripts/python.exe` — **never** bare `python` (CLAUDE.md environment invariant, threat T-1-28) |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_real_evidence.py tests/test_aa4_real_evidence_purity.py -q` |
| **Full suite command** | `./.venv/Scripts/python.exe -m pytest -q` |
| **Baseline** | 312 tests collected at HEAD `9e0cdc45e6` [VERIFIED: `--collect-only -q`]; all-pass status **UNVERIFIED** — Wave 0 must measure it |
| **Estimated runtime** | ~15 seconds full suite |

---

## Sampling Rate

- **After every task commit:** `./.venv/Scripts/python.exe -m pytest tests/test_aa4_real_evidence.py tests/test_aa4_real_evidence_purity.py -q`
- **After every plan wave:** `./.venv/Scripts/python.exe -m pytest -q` **plus** the scoped ruff
  command for files that wave edited **plus** `git diff --quiet -- pyproject.toml`
- **Before `/gsd:verify-work`:** full suite green, `./.venv/Scripts/python.exe scripts/validate_contract_bundle.py --root .`
  exit 0, scoped lint clean, and the mitigation-enforcement audit (every `mitigate` row's named
  check confirmed to exist and to be non-vacuous — CLAUDE.md § Threat models)
- **Max feedback latency:** 20 seconds

---

## Per-Task Verification Map

Task IDs are assigned by the planner. Threat refs are assigned by each plan's `<threat_model>`.
A row whose Task ID is still `TBD` at execution time is an uncovered requirement.

**Filled in by 03-08 (the phase-close plan), 2026-08-29.** Task ID format is `PP-P-TT` (plan-taskordinal),
matching `02-VALIDATION.md`'s convention. Every command below was re-run individually by 03-08 Task 2
(24 collected items across the 21 rows below, some parametrized) — `24 passed`, `0 failed`, `0 errors`.
Threat Ref cites the STRIDE row (in the implementing plan where one exists, else the earliest plan
that names the test) that names each check as its enforcing mechanism; see 03-08-SUMMARY.md's
mitigation-enforcement audit table for the full 95-row cross-check.

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---------|------|------|-------------|------------|-----------------|-----------|-------------------|-------------|--------|
| 03-01-02 | 03-01 | 1 | — | T-3-01, T-3-02 | Widened check enum accepts Phase 3 check names before any module emits a record | schema | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_governed_result_schema.py::test_phase_three_check_names_validate -x` | ✅ exists, passes | ✅ green |
| 03-06-02 | 03-06 | 4 | EVIDENCE-01 | T-3-41 | Every record carries a contracts-shaped provenance stamp | unit | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_real_evidence.py::test_every_record_carries_a_contracts_provenance_stamp -x` | ✅ exists, passes | ✅ green |
| 03-06-02 | 03-06 | 4 | EVIDENCE-01, EVIDENCE-04 | T-3-41 | Record provenance and envelope provenance are distinct, mutually-invalid shapes | unit | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_real_evidence.py::test_evidence_provenance_and_envelope_provenance_are_distinct_shapes -x` | ✅ exists, passes | ✅ green |
| 03-06-01 | 03-06 | 4 | EVIDENCE-02 | T-3-28 | Absent authorization → tier-1 `EVIDENCE_AUTHORIZATION_ABSENT` | unit | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_real_evidence.py::test_absent_authorization_is_a_tier_one_governed_stop -x` | ✅ exists, passes | ✅ green |
| 03-06-01 | 03-06 | 4 | EVIDENCE-02 | T-3-39 | Malformed authorization never collapses into expired (D-11 conflation class) | unit | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_real_evidence.py::test_malformed_authorization_is_not_reported_as_expired -x` | ✅ exists, passes | ✅ green |
| 03-06-01 | 03-06 | 4 | EVIDENCE-02 | T-3-39 | Unavailable/malformed clock never yields "unexpired" | unit | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_real_evidence.py::test_broken_clock_never_reports_unexpired -x` | ✅ exists, passes | ✅ green |
| 03-06-01 | 03-06 | 4 | EVIDENCE-02 | T-3-31 | Attribution absent → its own named stop | unit | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_real_evidence.py::test_unattributable_authorization_is_named_distinctly -x` | ✅ exists, passes | ✅ green |
| 03-06-01 | 03-06 | 4 | EVIDENCE-03 | T-3-28 | Expired `AA4-BLUTO-ONE-RUN-002` → `BLOCKED`, never PASS/FAIL | unit | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_real_evidence.py::test_expired_authorization_yields_blocked_never_a_verdict -x` | ✅ exists, passes | ✅ green |
| 03-06-01 | 03-06 | 4 | EVIDENCE-03 | T-3-38 | Absent and expired are distinctly named stops | unit | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_real_evidence.py::test_absent_and_expired_are_distinct_reason_codes -x` | ✅ exists, passes | ✅ green |
| 03-06-02 | 03-06 | 4 | EVIDENCE-03 | T-3-43 | `Z` and `+00:00` for one instant give one verdict | unit | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_real_evidence.py::test_timestamp_offset_form_does_not_change_the_verdict -x` | ✅ exists, passes | ✅ green |
| 03-07-03 | 03-07 | 5 | EVIDENCE-03, EVIDENCE-05 | T-3-55 | No Phase 3 file constructs a `wave2d_evaluation_result` | structural | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_real_evidence_purity.py::test_phase_three_emits_no_evaluation_result -x` | ✅ exists, passes | ✅ green |
| 03-06-02 | 03-06 | 4 | EVIDENCE-04 | T-3-42 | Records validate against the contracts evidence schema (positive path, zero errors) | unit | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_real_evidence.py::test_records_validate_against_the_contracts_evidence_schema -x` | ✅ exists, passes | ✅ green |
| 03-06-02 | 03-06 | 4 | EVIDENCE-04 | T-3-42 | Validator rejects a malformed record with the specific message | unit | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_real_evidence.py::test_contracts_validator_rejects_malformed_record -x` | ✅ exists, passes | ✅ green |
| 03-06-02 | 03-06 | 4 | EVIDENCE-04 | D3-12 | `control_id` is `EMS-CTRL-039`, not `CTRL-039` | unit | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_real_evidence.py::test_control_id_uses_the_contracts_prefix -x` | ✅ exists, passes | ✅ green |
| 03-07-03 | 03-07 | 5 | EVIDENCE-05 | T-3-54 | No promotion surface reached (Gate B-1) | structural | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_real_evidence_purity.py::test_no_phase_three_file_reaches_a_promotion_surface -x` | ✅ exists, passes | ✅ green |
| 03-08-02 | 03-08 | 6 | EVIDENCE-05 | D3-23(3) | Contract freeze unbroken (Gate B-2) | command | `./.venv/Scripts/python.exe scripts/validate_contract_bundle.py --root .` | ✅ exists, passes | ✅ green |
| 03-07-02 | 03-07 | 5 | EVIDENCE-06 | T-3-52 | Pure module import closure is allowlisted (Gate F-1) | structural | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_real_evidence_purity.py::test_real_evidence_import_closure_is_allowlisted -x` | ✅ exists, passes | ✅ green |
| 03-07-02 | 03-07 | 5 | EVIDENCE-06 | T-3-52 | No network-capable import anywhere in the phase surface (Gate F-2) | structural | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_real_evidence_purity.py::test_phase_three_network_capable_imports_are_confined -x` | ✅ exists, passes | ✅ green |
| 03-07-02 | 03-07 | 5 | EVIDENCE-06 | T-3-53 | Every record's source is a declared local fixture (Gate F-3) | structural | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_real_evidence_purity.py::test_every_record_source_is_a_declared_local_fixture -x` | ✅ exists, passes | ✅ green |
| 03-07-01 | 03-07 | 5 | (all) | T-3-51 | Analyser is the proved launcher analyser, not a copy | structural | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_real_evidence_purity.py::test_purity_analyser_is_the_launcher_gates_analyser -x` | ✅ exists, passes | ✅ green |
| 03-07-01 | 03-07 | 5 | (all) | T-3-50 | File surface derived from the tree, not enumerated | structural | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_real_evidence_purity.py::test_phase_three_file_surface_is_derived_from_the_tree -x` | ✅ exists, passes | ✅ green |
| 03-07-01 | 03-07 | 5 | TEST-03 | T-3-57 | No key material in any Phase 3 file | structural | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_real_evidence_purity.py::test_phase_three_files_exist_and_carry_no_key_material -x` | ✅ exists, passes | ✅ green |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

**Non-vacuity requirement.** Every structural gate above must carry an inline synthetic
non-vacuity control, in the form established at `tests/test_aa4_live_runtime_purity.py:129-131`,
`:162-163`, `:367-377`. A gate without one does not satisfy `CLAUDE.md` § Threat models and must
not be cited as a mitigation.

---

## Wave 0 Requirements

- [ ] `schemas/aa4_governed_result.schema.json` — widen the check enum **before** any module emits a record
- [ ] `tests/test_aa4_real_evidence.py` — behaviour + governed stops (EVIDENCE-01…04)
- [ ] `tests/test_aa4_real_evidence_purity.py` — Gates B-1, F-1, F-2, F-3, surface derivation, key-material sweep
- [ ] `tests/test_aa4_fixture_evidence_provider.py` — the impure module's own tests
- [ ] `tests/fixtures/aa4_evidence/` — authorization fixtures (expired = the real `AA4-BLUTO-ONE-RUN-002` window; active; malformed; unattributable) + evidence fixtures
- [ ] Measure the true baseline: `./.venv/Scripts/python.exe -m pytest -q` all-pass status at HEAD (currently UNVERIFIED)

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| No call path promotes evidence into the EMS authoritative set, per the `AUTHORITY.md` boundary | EVIDENCE-05 | ROADMAP success criterion 3 is stated as *code inspection*. Gate B-1 (`test_no_phase_three_file_reaches_a_promotion_surface`) automates the import/call-graph half; the reviewer still confirms the `AUTHORITY.md` boundary was read the way the gate encodes it | Read every Phase 3 file added/modified; confirm each promotion surface named in `AUTHORITY.md` is in Gate B-1's forbidden set; confirm Gate B-1 fails when a synthetic promotion call is introduced |
| Mitigation-enforcement audit | (all) | `CLAUDE.md` requires every `mitigate` row to name an executable check; whether the named check *actually enforces* the claim is a judgement | For each `mitigate` row in each plan's `<threat_model>`: locate the named test, run it, then neutralise the control it guards and confirm the test fails |

*Live-run verifications are out of scope: no live run, live evidence acquisition, result
persistence, or binding activation is authorized in this milestone (`AA4-BLUTO-ONE-RUN-002`
expired unused). Every criterion above is checkable by fixture test, code inspection, or written
record.*

---

## Validation Sign-Off

- [x] All tasks have `<automated>` verify or Wave 0 dependencies
- [x] Every row's Task ID is filled in (no `TBD` remaining) — filled 2026-08-29 by 03-08 Task 2
- [x] Sampling continuity: no 3 consecutive tasks without automated verify
- [x] Wave 0 covers all MISSING references
- [x] Every structural gate carries an inline synthetic non-vacuity control
- [x] No watch-mode flags
- [x] Feedback latency < 20s
- [x] `nyquist_compliant: true` set in frontmatter

**Approval:** All 21 Per-Task Verification Map rows re-run individually 2026-08-29 (24 collected
items, some parametrized) — 24 passed, 0 failed, 0 errors. The two Manual-Only Verifications
(criterion-3 code inspection and the phase-wide mitigation-enforcement audit) are carried by
03-08-PLAN.md Task 3 (checkpoint, recorded separately in 03-08-SUMMARY.md) and Task 2 step 8
(the 95-row mitigation-enforcement audit table in 03-08-SUMMARY.md) respectively.
