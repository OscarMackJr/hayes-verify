---
phase: 35
slug: acquisition-for-the-four-classes
status: complete
nyquist_compliant: true
wave_0_complete: true
created: 2026-10-05
---

# Phase 35 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution. Source: `35-RESEARCH.md`
> § Validation Architecture. Test names there are proposals; the plans fix the spellings.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest 8.4.2 |
| **Config file** | repository pytest config; `tests/aa4_suite_netblock.py` loaded with `-p` |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo2_*.py` |
| **Full suite command** | three serial shards per `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md` |
| **Estimated runtime** | quick run under 120 s; each shard about 40 min |

---

## Sampling Rate

- **After every task commit:** the quick run, plus `tests/test_demo1a_profile_boundaries.py`,
  `tests/test_demo3_w1_reach.py`, `tests/test_suite_shard_partition.py` and
  `tests/test_lint_line_length_regression.py` after any task that adds a module or test file.
- **After every plan wave:** the quick run, `tests/test_demo0_*.py` (background) and all
  `tests/test_demo3_*.py`.
- **Before `/gsd-verify-work`:** all three shards green. Read pytest's own summary line, never a piped
  exit code.
- **Max feedback latency:** 120 seconds for the quick run.

---

## Per-Task Verification Map

All 29 tasks (35-01..35-12) carry an `<automated>` verify. All are green at HEAD `a9377baa4e`: the quick run reads `525 passed in 11.18s` (2026-10-07), and the phase-close shards read 11 failed, all of them the nine known ids plus the two S13 ids (`35-SUITE-RUN.md`).

| Task | Plan | Wave | Requirements | Behaviour | Automated test files | Status |
|------|------|------|--------------|-----------|----------------------|--------|
| 35-01-T1 | 35-01 | 1 | ACQ-01,ACQ-02,ACQ-03,ACQ-04,ACQ-05 | The supplied-artifact seam module and its tests (no commit; lands i... | `test_demo2_supplied_artifact_seam` | ✅ green |
| 35-01-T2 | 35-01 | 1 | ACQ-01,ACQ-02,ACQ-03,ACQ-04,ACQ-05 | The six-class orchestrator and its SC3 tests (no commit; lands in T... | `test_demo2_evidence_acquisition`, `test_demo2_supplied_artifact_seam` | ✅ green |
| 35-01-T3 | 35-01 | 1 | ACQ-01,ACQ-02,ACQ-03,ACQ-04,ACQ-05 | R35-P1 SEC-23-01 bump, shard rows, the single landing commit, gates... | `test_demo1a_profile_boundaries` | ✅ green |
| 35-02-T1 | 35-02 | 2 | ACQ-05,ACQ-01,ACQ-04 | One disarm-and-restore leg per chain position (20) plus chain-integ... | `test_demo2_chain_load_bearing` | ✅ green |
| 35-02-T2 | 35-02 | 2 | ACQ-05,ACQ-01,ACQ-04 | Zero-argument and no-import contracts with planted controls; real p... | `test_demo2_seam_contracts` | ✅ green |
| 35-03-T1 | 35-03 | 3 | ACQ-01,ACQ-02,ACQ-03,ACQ-04 | Four placeholder fixtures, the corpus helper, and ingestion/refusal... | `test_demo2_recorded_fixtures` | ✅ green |
| 35-03-T2 | 35-03 | 3 | ACQ-01,ACQ-02,ACQ-03,ACQ-04 | The SC2 fixture sweep over the whole fixture tree, with planted con... | `test_demo2_fixture_sweep` | ✅ green |
| 35-04-T1 | 35-04 | 4 | ACQ-05,ACQ-01,ACQ-02,ACQ-03,ACQ-04 | Schema builder, the committed schema, and its closed/cap/frozen-cop... | `test_demo2_acquisition_schema` | ✅ green |
| 35-04-T2 | 35-04 | 4 | ACQ-05,ACQ-01,ACQ-02,ACQ-03,ACQ-04 | Every reachable output validates; each named malformation is rejected | `test_demo2_acquisition_output` | ✅ green |
| 35-05-T1 | 35-05 | 5 | ACQ-05,ACQ-04 | The D35-15 network sweep, the SC4 byte-stability pins and the disco... | `test_demo2_layer_confinement` | ✅ green |
| 35-05-T2 | 35-05 | 5 | ACQ-05,ACQ-04 | Phase gate run (no source edits): demo2/demo3 files, governance sub... | `test_demo2_acquisition_output`, `test_demo2_acquisition_schema`, `test_demo2_chain_load_bearing`, `test_demo2_evidence_acquisition`, `test_demo2_fixture_sweep`, `test_demo2_layer_confinement`, `test_demo2_recorded_fixtures`, `test_demo2_seam_contracts`, `test_demo2_supplied_artifact_seam` | ✅ green |
| 35-06-T1 | 35-06 | 6 (gap) | ACQ-01,ACQ-02,ACQ-03,ACQ-04,ACQ-05 | Structural values (CR35-02, CR35-05, CR35-06) and refusal-reason co... | `test_demo2_chain_load_bearing`, `test_demo2_evidence_acquisition`, `test_demo2_supplied_artifact_seam` | ✅ green |
| 35-06-T2 | 35-06 | 6 (gap) | ACQ-01,ACQ-02,ACQ-03,ACQ-04,ACQ-05 | Slot binding (CR35-01), disclosure and premise contract (CR35-03), ... | `test_demo2_chain_load_bearing`, `test_demo2_evidence_acquisition`, `test_demo2_supplied_artifact_seam` | ✅ green |
| 35-06-T3 | 35-06 | 6 (gap) | ACQ-01,ACQ-02,ACQ-03,ACQ-04,ACQ-05 | Two-pass record-id uniqueness (CR35-08, R35-G2) and the condition-l... | `test_demo2_chain_load_bearing`, `test_demo2_evidence_acquisition`, `test_demo2_supplied_artifact_seam` | ✅ green |
| 35-07-T1 | 35-07 | 7 (gap) | ACQ-04,ACQ-05 | Control-character guard in the contract (CR35-09), the masking fixt... | `test_demo2_acquisition_output`, `test_demo2_acquisition_schema` | ✅ green |
| 35-07-T2 | 35-07 | 7 (gap) | ACQ-04,ACQ-05 | Artifact-byte AST scan (CR35-10) and the tightened fixture sweep (C... | `test_demo2_fixture_sweep`, `test_demo2_supplied_artifact_seam` | ✅ green |
| 35-07-T3 | 35-07 | 7 (gap) | ACQ-04,ACQ-05 | Phase gate after closure (no source edits): demo2 and demo3 files, ... | `test_demo2_acquisition_output`, `test_demo2_acquisition_schema`, `test_demo2_chain_load_bearing`, `test_demo2_evidence_acquisition`, `test_demo2_fixture_sweep`, `test_demo2_layer_confinement`, `test_demo2_recorded_fixtures`, `test_demo2_seam_contracts`, `test_demo2_supplied_artifact_seam` | ✅ green |
| 35-08-T1 | 35-08 | 8 (gap) | ACQ-05 | Intra-class uniqueness decided in pass A (CR35R2-W1, R35-G2, D35-09... | `test_demo2_chain_load_bearing`, `test_demo2_evidence_acquisition`, `test_demo2_supplied_artifact_seam` | ✅ green |
| 35-08-T2 | 35-08 | 8 (gap) | ACQ-05 | Seam answers copied at the boundary, never a raise (CR35R2-W2, D35-10) | `test_demo2_chain_load_bearing`, `test_demo2_evidence_acquisition`, `test_demo2_supplied_artifact_seam` | ✅ green |
| 35-09-T1 | 35-09 | 9 (gap) | ACQ-01,ACQ-02,ACQ-03,ACQ-04,ACQ-05 | The state/self reach scan for the artifact bytes (CR35R2-W3, D35-05) | `test_demo2_supplied_artifact_seam` | ✅ green |
| 35-09-T2 | 35-09 | 9 (gap) | ACQ-01,ACQ-02,ACQ-03,ACQ-04,ACQ-05 | Non-JSON class declarations, JSON-shaped issuers and record-like ke... | `test_demo2_fixture_sweep` | ✅ green |
| 35-09-T3 | 35-09 | 9 (gap) | ACQ-01,ACQ-02,ACQ-03,ACQ-04,ACQ-05 | Phase gate after round-2 closure (no source edits): demo2 and demo3... | `test_demo2_acquisition_output`, `test_demo2_acquisition_schema`, `test_demo2_chain_load_bearing`, `test_demo2_evidence_acquisition`, `test_demo2_fixture_sweep`, `test_demo2_layer_confinement`, `test_demo2_recorded_fixtures`, `test_demo2_seam_contracts`, `test_demo2_supplied_artifact_seam` | ✅ green |
| 35-10-T1 | 35-10 | 10 (gap) | ACQ-01,ACQ-02,ACQ-03,ACQ-04,ACQ-05 | Boundary copy bounded in work and inside the never-raise guard (CR3... | `test_demo2_chain_load_bearing`, `test_demo2_evidence_acquisition`, `test_demo2_supplied_artifact_seam` | ✅ green |
| 35-10-T2 | 35-10 | 10 (gap) | ACQ-01,ACQ-02,ACQ-03,ACQ-04,ACQ-05 | The shared state reaches only the registered predicates (CR35R3-W2,... | `test_demo2_supplied_artifact_seam` | ✅ green |
| 35-11-T1 | 35-11 | 11 (gap) | ACQ-01,ACQ-02,ACQ-03,ACQ-04,ACQ-05 | List-valued EMS issuer and class declarations in the sweep (CR35R3-... | `test_demo2_fixture_sweep` | ✅ green |
| 35-11-T2 | 35-11 | 11 (gap) | ACQ-01,ACQ-02,ACQ-03,ACQ-04,ACQ-05 | Phase gate after round-3 closure (no source edits): demo2 and demo3... | `test_demo2_acquisition_output`, `test_demo2_acquisition_schema`, `test_demo2_chain_load_bearing`, `test_demo2_evidence_acquisition`, `test_demo2_fixture_sweep`, `test_demo2_layer_confinement`, `test_demo2_recorded_fixtures`, `test_demo2_seam_contracts`, `test_demo2_supplied_artifact_seam` | ✅ green |
| 35-12-T1 | 35-12 | 12 (gap) | ACQ-01,ACQ-02,ACQ-03,ACQ-04,ACQ-05 | Memo keyed by identity and depth, so the copy never depends on key ... | `test_demo2_acquisition_output`, `test_demo2_evidence_acquisition` | ✅ green |
| 35-12-T2 | 35-12 | 12 (gap) | ACQ-01,ACQ-02,ACQ-03,ACQ-04,ACQ-05 | The seam never holds the artifact bytes (R35-G9, D35-05, CR35R4-W2,... | `test_demo2_chain_load_bearing`, `test_demo2_recorded_fixtures`, `test_demo2_seam_contracts`, `test_demo2_supplied_artifact_seam` | ✅ green |
| 35-12-T3 | 35-12 | 12 (gap) | ACQ-01,ACQ-02,ACQ-03,ACQ-04,ACQ-05 | Phase gate after round-4 closure (no source edits): demo2 and demo3... | `test_demo2_acquisition_output`, `test_demo2_acquisition_schema`, `test_demo2_chain_load_bearing`, `test_demo2_evidence_acquisition`, `test_demo2_fixture_sweep`, `test_demo2_layer_confinement`, `test_demo2_recorded_fixtures`, `test_demo2_seam_contracts`, `test_demo2_supplied_artifact_seam` | ✅ green |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

### Requirement coverage

| Requirement | Covering tests (examples) | Status |
|-------------|---------------------------|--------|
| ACQ-01 | `test_each_recorded_fixture_is_ingested_by_its_class_seam`, `test_a_digest_mismatch_is_refused_for_every_supplied_class`, `test_missing_or_empty_provenance_is_refused` | COVERED |
| ACQ-02 | `test_the_052_seam_never_remaps_the_evidence_class`, `test_the_authority_disclosure_reports_disagree_for_differing_values` | COVERED |
| ACQ-03 | `test_each_recorded_fixture_is_ingested_by_its_class_seam`, `test_a_tampered_recorded_fixture_is_refused_for_every_class` | COVERED |
| ACQ-04 | `test_the_supplied_form_is_the_ruled_design_03_value`, `test_no_fixture_carries_an_ems_issued_record`, `test_the_seam_holds_no_bytes_after_construction_or_call` | COVERED |
| ACQ-05 | `test_unavailable_incomplete_and_missing_are_pairwise_distinct`, `test_every_demo2_and_demo3_module_closure_is_network_free`, `test_the_demo1a_and_demo1b_orchestrators_are_byte_stable` | COVERED |

---

## Wave 0 Requirements

- [x] `src/hayes_verify/demo2_supplied_artifact_seam.py`, `src/hayes_verify/demo2_evidence_acquisition.py`
  (exactly two modules; R35-P1)
- [x] `tests/test_demo2_*.py` modules, assigned in `tests/suite_shards.json`
- [x] `tests/fixtures/demo2/{service,organizational,application,ems}/` inert placeholders
- [x] `docs/demo3/ACQUISITION_OUTPUT.schema.json`
- [x] SEC-23-01 bump 45→47 in the commit that creates the modules (R35-P1)

---

## Manual-Only Verifications

All phase behaviours have automated verification. There is no human-verify checkpoint in this phase.

---

## Validation Sign-Off

- [x] All tasks have `<automated>` verify or Wave 0 dependencies
- [x] Sampling continuity: no 3 consecutive tasks without automated verify
- [x] Wave 0 covers all MISSING references
- [x] No watch-mode flags
- [x] Feedback latency < 120s
- [x] `nyquist_compliant: true` set in frontmatter

**Approval:** approved 2026-10-07 (orchestrator audit; no gaps found)

---

## Validation Audit 2026-10-07

| Metric | Count |
|--------|-------|
| Gaps found | 0 |
| Resolved | 0 |
| Escalated | 0 |

All 29 tasks across 35-01..35-12 have automated verification, and ACQ-01..05 are covered by green
tests. No `gsd-nyquist-auditor` was spawned and no test file was generated. Deviation from the
sampling plan: the per-wave `tests/test_demo0_*.py` run was not made for every wave. DEMO-0 ran at
35-01 (orchestrator rerun), 35-05, 35-07, 35-09, 35-11 and 35-12, and in the phase-close shards.

---

## Validation Audit 2026-10-11

| Metric | Count |
|--------|-------|
| Gaps found | 0 |
| Resolved | 0 |
| Escalated | 0 |

Re-audit at HEAD `fc4a650ab4`. One run of the nine `tests/test_demo2_*.py` files, the SEC-23-01 node
and the shard partition test: `537 passed in 17.06s`, no skips (525 + 1 + 11), read from pytest's own
summary line. The 525 matches the 2026-10-07 quick run; no Phase 35 source or test file has changed
since `edddee0359` (35-12). The twelve tests named in § Requirement coverage each resolve to a `def` in
the file the map names, all nine test files have rows in `tests/suite_shards.json`, and the five Wave 0
artifacts are on disk. No `gsd-nyquist-auditor` was spawned, no test file was generated, and nothing
above this section was edited.
