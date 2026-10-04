---
phase: 34-per-control-evidence-design-w1-request-blocking-design-rulin
plan: 01
subsystem: design-measurement
tags: [DESIGN-04, field-length, cap-gate, schema]
requires: []
provides:
  - tests/demo3_schema_checks.py cap_problems (the one cap gate for Phase 34-37 schemas)
  - docs/demo3/FIELD_LENGTH_MEASUREMENT.json (field-length table, lengths only)
  - tests/demo3_field_measurement.py (ems_documents_at_pin, approved_profile readers)
affects: [34-02, 34-03, 35, 36, 37]
key-files:
  created:
    - tests/demo3_schema_checks.py
    - tests/demo3_field_measurement.py
    - docs/demo3/FIELD_LENGTH_MEASUREMENT.json
    - docs/demo3/FIELD_LENGTH_MEASUREMENT.schema.json
    - tests/test_demo3_field_measurement.py
    - .planning/phases/34-per-control-evidence-design-w1-request-blocking-design-rulin/34-RED-OBSERVATIONS.md
  modified:
    - tests/suite_shards.json
requirements: [DESIGN-04]
completed: 2026-10-04
---

# Phase 34 Plan 01: Field-length measurement and cap gate Summary

Committed per-source, per-field length/class/count measurement of ten sources (including the sealed
v4.1 package, read for lengths only), a closed schema for it, and `cap_problems`, the cap gate that
rejects a cap below a measured real length (the Phase 32 31-versus-33..36 failure shape).

## Commits

- d032478a2579c07d012b8ae17eb8819a83038642 test(34-01): helpers (Task 1)
- 77cc1e6e61a542c3c45179b6f6500d817936ac51 test(34-01): measurement, schema, tests, shard row, ledger (Task 2)

## Per-source field counts (counts only)

APPROVED_PROFILE 16; EMS_APPLICABILITY_AUTHORITY 31; EMS_CONTROL_CATALOG 10; EMS_SCOPE_REGISTRY 8;
DEMO0_REPORT_NARRATIVE 2; W1_PREDICTION 21; ACCEPTANCE_PACKET 72; ACCEPTANCE_RECORD 19;
TRANSPORT_CORPUS 21 (synthetic, never a cap basis); DEMO1B_SEALED_PACKAGE 64.
Measured maximum of the Phase 32 field `evidence_records[].acquisition_method` is 36 (minimum 30).

## Verification

- `tests/test_demo3_field_measurement.py`: 11 passed in 6.17s (and 11 passed in 4.97s first run).
- `tests/test_suite_shard_partition.py` 11 passed; `tests/test_aa4_suite_credential_sweep.py` 29
  passed; `tests/test_aa4_run_record_sink.py` 23 passed; `tests/test_lint_line_length_regression.py`
  8 passed (after commit).
- Four REDs recorded in `34-RED-OBSERVATIONS.md`, each a disarm with sha256 before/after equal.
- Porcelain count: N0 265 at start, 265 after each commit. S5 command EXIT=0 after each commit.

## Deviations from Plan

**1. [Rule 3 - Blocking] `write_measurement` takes `sealed_run_directory`.** The plan signature is
`write_measurement(*, repository_root, ems_root)`. Leak rule L2a admits `SEALED_RUN_DIRECTORY` only
as a comparison operand or a direct argument of a named sealed reader; passing it to
`build_sealed_source_measurement` inside the module would be reported by
`leak_scope_problems`, and the helper `tests/demo1b_sealed_package.py` is pinned. So the directory is
a required keyword argument supplied by the caller (`-c` command), and the writer still refuses when
`sealed.package_is_absent(sealed_run_directory)`.

**2. Interpretation of `cap_problems`.** A string node whose pattern is in `GRAMMAR_PATTERNS` and
carries no `maxLength`/`minLength` is exempt from needing a cap basis (an unbounded grammar is never a
cap); otherwise every non-const, non-enum string node requires a basis, as specified.

**3. Slip, not a deviation of artifacts.** One exploratory Bash call named the sibling EMS directory
and was denied by the guard hook (S5); I removed that part and re-ran the rest. A stray placeholder
file written to the repo root by mistake was removed by `rm` of that one untracked path (porcelain
back to 265).

## Auth gates

None.

## Known Stubs

None.

## Threat Flags

None. No network, auth path or file-access surface beyond the plan's threat model. The measurement
holds only paths, counts, lengths, class names and digests (T-34-01, enforced by
`test_measurement_script_is_leak_scope_clean` and the closed-schema tests). T-34-02/03/27 are
enforced by `test_the_cap_check_fires_on_a_planted_31_character_cap` and
`test_no_real_exemplar_list_is_exactly_the_pinned_set`; T-34-04 and T-34-22..24 by the existing gates
listed above, all 0 failed.

## Self-Check: PASSED
