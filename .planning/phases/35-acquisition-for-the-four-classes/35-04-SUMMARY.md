---
phase: 35-acquisition-for-the-four-classes
plan: 04
subsystem: evidence-acquisition
tags: [demo2, output-contract, json-schema, closed-schema, cap-pinning]
requires: [35-01, 35-02, 35-03]
provides:
  - docs/demo3/ACQUISITION_OUTPUT.schema.json (closed acquisition output contract for Phase 36)
  - tests/demo2_schema_builder.py (build_acquisition_schema, CAP_BASIS, STRUCTURAL_ONLY_FIELDS, FROZEN_COPY_DEFS)
  - tests/test_demo2_acquisition_schema.py (closed, cap-pinned, frozen-copy, enum-equality tests)
  - tests/test_demo2_acquisition_output.py (reachable-output validation and negative controls)
key-files:
  created:
    - docs/demo3/ACQUISITION_OUTPUT.schema.json
    - tests/demo2_schema_builder.py
    - tests/test_demo2_acquisition_schema.py
    - tests/test_demo2_acquisition_output.py
  modified:
    - tests/suite_shards.json
    - .planning/phases/35-acquisition-for-the-four-classes/35-RED-OBSERVATIONS.md
requirements: [ACQ-05, ACQ-01, ACQ-02, ACQ-03, ACQ-04]
---

# Phase 35 Plan 04: Acquisition output contract Summary

A closed, code-built JSON schema (draft 2020-12) for the six-class orchestrator output: every object
is closed, every enum is read from the modules, every string cap cites the frozen Phase 34
measurement or is structural only, and the embedded evidence record is the frozen one.

## Commits

- `29bddb6601` test(35-04): Task 1 (schema, builder, schema tests, shard row, ledger).
- `6817b20dd8` test(35-04): Task 2 (output tests, shard row, ledger).

## Schema

sha256 of `docs/demo3/ACQUISITION_OUTPUT.schema.json`:
`b72dce1d8fb7d3df48b4f942d5dcbd93dc12da199b09465c1a56c3e558c42083` (69741 bytes, LF only, 37
`"additionalProperties": false`, zero bare-word hits, `$id`
`https://hayes-verify.example/demo3/acquisition_output.schema.json`).

## CAP_BASIS (36 pointers; prefix `/properties/classes/properties/<CLASS>/properties/`)

| Pointer suffix | Basis | Classes |
| --- | --- | --- |
| `unreadable_items/items` | `NO_REAL_EXEMPLAR:OBSERVATION_READ_PATH` | all six |
| `observations/items/properties/content_sha256` | `MEASURED:ACCEPTANCE_RECORD:packet.sha256` | all six |
| `provenance/anyOf/1/properties/supplied_by` and `.../original_locator` | `NO_REAL_EXEMPLAR:<SERVICE\|ORGANIZATIONAL\|APPLICATION\|EMS>_CLASS_EVIDENCE` | four supplied |
| `disclosure/anyOf/1/properties/catalog_evidence_authority` | `MEASURED:EMS_CONTROL_CATALOG:controls[].evidence_authority` | four supplied |
| `disclosure/anyOf/1/properties/scope_registry_evidence_authority` | `MEASURED:EMS_SCOPE_REGISTRY:controls[].evidence_authority` | four supplied |
| `disclosure/anyOf/1/properties/catalog_scope` | `MEASURED:EMS_CONTROL_CATALOG:controls[].scope` | four supplied |
| `disclosure/anyOf/1/properties/scope_registry_scope` | `MEASURED:EMS_SCOPE_REGISTRY:controls[].scope` | four supplied |

`STRUCTURAL_ONLY_FIELDS` holds the 14 `NO_REAL_EXEMPLAR` pointers (6 unreadable_items + 8 provenance);
none has `maxLength`.

## Results (pytest final summary lines)

- `tests/test_demo2_acquisition_schema.py`: `13 passed in 0.22s`.
- `tests/test_demo2_acquisition_output.py`: `9 passed in 3.68s`.
- `tests/test_demo3_w1_reach.py` + `tests/test_suite_shard_partition.py` (Task 1): `16 passed in 65.40s (0:01:05)`.
- Partition gate after Task 2: `11 passed in 0.88s`. Line-length gate: `8 passed in 3.42s` (Task 1), `8 passed in 2.59s` (Task 2).
- S5 `EXIT=0` after both commits; porcelain 265 == N0 after both commits.

## RED evidence (verbatim in 35-RED-OBSERVATIONS.md, 0 removed lines)

- Task 1: deleted `additionalProperties` from the service `provenance` object; the closed-and-tightly-constrained test failed on `open_object_problems`; sha256 before and after restore equal (`b72dce1d...2083`).
- Task 2: added `VENDOR` to the service issuer enum; `test_an_issuer_outside_the_enum_is_rejected` failed (no error); sha256 equal after restore; builder-equality test passes again; `git diff --quiet` on the schema EXIT=0.

## Pre-registered figure

10 of 10 malformed-record variants refused by the orchestrator (none `ACQUIRED`) and rejected by the
frozen `$defs/evidence_record`, as pre-registered; it did not differ.

## Deviations from Plan

- Stub supplied envelopes in the shared test helpers carry a synthetic slot id (`S_SYNTHETIC_SLOT`),
  while the contract pins each class's design-record slot id. An autouse fixture in
  `tests/test_demo2_acquisition_output.py` wraps `_supplied_envelope` (in both helper modules) to
  default `slot_id` to the design slot; no helper file or assertion was edited, and an explicit
  override still wins.
- `test_the_schema_enums_equal_the_module_constants` reads the class order from the builder's output
  (the committed file is key-sorted by `canonical_text`, so file order is alphabetical).
- Added `test_each_class_entry_is_closed_with_the_fourteen_contract_keys` (additive, parametrized over six classes), so the schema test file reads 13 tests.
- Statuses covered: the plan's "11 class statuses" is ACQUIRED plus ten refusals; the test asserts the
  full set of 12 `CLASS_STATUSES` (adding `CLASS_NOT_WALKED_RUN_REFUSED`) and all three run codes.
- No `src` file changed. No developer stop, no denial except one stray bare `python3 -V` in an
  exploratory command, blocked by the guard and not retried.

## Known limitation (disclosed, not a stub)

The orchestrator accepts any string disclosure value (including an empty or edge-whitespace one) and
any string `unreadable_items` member on a malformed envelope; the schema's `STRUCTURAL_PATTERN` would
reject such a value. This is not reachable from the recorded fixtures, the real providers or any
chain-leg driver, and is not asserted either way.

## Known Stubs

None.

## Threat Flags

None. Test-only plan plus one documentation schema under `docs/demo3`; no network, no credentials,
nothing under `evidence/` or `generated/`.

## Self-Check: PASSED (both commits in git log; schema, builder and both test files present)
