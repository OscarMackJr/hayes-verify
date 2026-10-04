---
phase: 29
slug: live-contracts-schema-widening
status: approved
nyquist_compliant: true
wave_0_complete: true
created: 2026-09-28
audited: 2026-10-03
audit_authority: "v4.1 close ruling C4 (.planning/v4.1-CLOSE-RULINGS.md) -- retroactive Nyquist audit"
---

# Phase 29 -- Validation Strategy

> Per-phase validation contract. Seeded as a draft on 2026-09-28; this is a **retroactive** audit
> written 2026-10-03 after the phase closed, under developer ruling C4 ("Close process gaps first
> (Recommended)"). It maps each requirement and ROADMAP success criterion to the automated test or
> recorded human ruling that covers it. It re-rules nothing: the checkpoint ruling is cited from
> `29-CHECKPOINT-CONTRACTS-GATE.md`, not re-opened.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest 8.x (`pyproject.toml`: `pytest>=8,<9`), jsonschema 4.26.0, referencing 0.37.0 |
| **Config file** | `pyproject.toml` `[tool.pytest.ini_options]` |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_contracts.py tests/test_demo1b_contracts_hardening.py tests/test_demo1b_live_target_contract_schema.py tests/test_demo1b_live_assessment_package_schema.py tests/test_demo1b_review_gate_record.py` |
| **Full suite command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests` (background; 1-8 h; not run by this audit) |
| **Measured (audit)** | 147 passed in 2.68 s, one process, 2026-10-03 |

---

## Requirement Coverage

| Requirement | Verdict | Covering test(s) / record |
|-------------|---------|---------------------------|
| LCONTRACT-01 | COVERED | `tests/test_demo1b_live_assessment_package_schema.py`: `test_cross_marker_a_fixture_marked_record_in_a_live_package_is_refused`, `test_cross_marker_against_demo1a_a_live_marked_record_in_a_fixture_package_is_refused`, `test_cross_marker_refusal_is_load_bearing_in_both_directions` (non-vacuity), `test_every_object_schema_declares_additional_properties_false`. |
| LCONTRACT-02 | COVERED | `tests/test_demo1b_live_target_contract_schema.py`: `test_demo1a_refuses_live_target_tuple_by_its_own_unmodified_constants`, `test_demo1a_refuses_live_constants_one_at_a_time`, `test_demo1a_refuses_live_constants_because_of_its_consts`, `test_the_live_contract_refuses_the_demo1a_fixture_contract`, `test_a_branch_or_ref_beside_or_instead_of_the_sha_is_rejected`, `test_every_object_schema_declares_additional_properties_false` + `test_the_additional_properties_sweep_fires_on_a_planted_open_object`. |

## ROADMAP Success Criteria Coverage

| # | Criterion (short) | Verdict | Evidence |
|---|-------------------|---------|----------|
| 1 | Closed live marker beside `fixture:`; cross-marker refusal both directions | COVERED | LCONTRACT-01 row |
| 2 | Live target tuple admitted, `additionalProperties: false`; fixture constants refuse a live tuple | COVERED | LCONTRACT-02 row |
| 3 | Each widened schema/const reviewed as Phase 21 was; every admitted shape backed by a named test | COVERED (automated) + recorded human ruling | Automated: `tests/test_demo1b_review_gate_record.py::test_checkpoint_packet_constraint_tables_name_exactly_the_phase_29_schema_tests`, `::test_the_approved_contract_bytes_are_unchanged_since_the_approval_commit`, `::test_checkpoint_record_shape_check_fires_on_a_malformed_ruled_record`. Manual: LIVE_TARGET and LIVE_PACKAGE both ruled "Approve" by the developer, 2026-09-28, record committed alone at `9674daa5e1`. Cited, never re-ruled. |

---

## Per-Task Verification Map

| Task | Wave | Req / Decision | Behavior | Automated Command | Status |
|------|------|----------------|----------|-------------------|--------|
| 29-01 T1 | 1 | D29-01 | Loader guards; import allowlist | `... tests/test_demo1b_contracts.py tests/test_demo1b_contracts_hardening.py` | green (17 + 15) |
| 29-01 T2 | 1 | LCONTRACT-02 | Live target contract, cross-refusal | `... tests/test_demo1b_live_target_contract_schema.py` | green (59) |
| 29-01 T3 / 29-02 T2 | 1-2 | D29-01 | demo1a byte-identical | `git diff --quiet 7971cd70aa -- 'schemas/demo1a_*' 'src/hayes_verify/demo1a_*'` (recorded in 29-VERIFICATION.md; not re-run here) | green (recorded) |
| 29-02 T1 | 2 | LCONTRACT-01 | Live package, cross-marker both ways | `... tests/test_demo1b_live_assessment_package_schema.py` | green (33) |
| 29-03 T1-T2 | 3 | D29-11, criterion 3 | Gate constants, packet tables = AST test set | `... tests/test_demo1b_review_gate_record.py` | green (23) |
| 29-04 T1-T2 | 4 | D29-11 (manual) | Blocking checkpoint, ruled by the developer | `... tests/test_demo1b_review_gate_record.py` + ruling record | green + human ruling recorded |

`...` = `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock`.

---

## Wave 0 Requirements

Existing infrastructure covers all phase requirements. All five test files, the two schemas, the
fixtures under `tests/fixtures/demo1b/contracts/` and `src/hayes_verify/demo1b_contracts.py` exist
and ran green. This audit added no test.

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Record |
|----------|-------------|------------|--------|
| Developer review of each live contract (one item per contract) | LCONTRACT-01, LCONTRACT-02, criterion 3 | A human judgement no test can settle (D29-11) | `29-CHECKPOINT-CONTRACTS-GATE.md`, committed alone at `9674daa5e1`; both items "Approve". Performed 2026-09-28; cited, never re-ruled. |

---

## Validation Audit 2026-10-03

| Metric | Count |
|--------|-------|
| Requirements mapped | 2 (LCONTRACT-01, LCONTRACT-02) |
| ROADMAP criteria mapped | 3 |
| COVERED | 5 |
| PARTIAL | 0 |
| MISSING | 0 |
| Tests added | 0 |

Re-run (one process, `-p tests.aa4_suite_netblock`): five phase test files, `147 passed in 2.68s`
(17 + 15 + 59 + 33 + 23). The demo1a byte-identity diff is cited from `29-VERIFICATION.md`, not re-run.

## Validation Sign-Off

- [x] All tasks have automated verify, or a recorded human ruling for the checkpoint task
- [x] Sampling continuity: no 3 consecutive tasks without automated verify
- [x] Wave 0 covers all MISSING references (none)
- [x] No watch-mode flags
- [x] `nyquist_compliant: true` set in frontmatter

**Approval:** audited 2026-10-03 (retroactive, under ruling C4). Agent audit; not a developer ruling.
