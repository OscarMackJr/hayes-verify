---
phase: 34-per-control-evidence-design-w1-request-blocking-design-rulin
plan: 02
subsystem: design-record
tags: [DESIGN-01, DESIGN-04, hayes-proposal, closed-schema]
requires: [34-01]
provides:
  - docs/demo3/PER_CONTROL_DESIGN_RECORD.json (21 Hayes-proposal rows)
  - docs/demo3/PER_CONTROL_DESIGN_RECORD.schema.json (closed schema)
  - docs/demo3/PER_CONTROL_DESIGN_RECORD.md (the one rendered view)
  - tests/demo3_design_builder.py (build_design_record, required_fork_tags, proposal_kind_for_class, shape_basis_for_source, render_design_record_markdown, markdown_problems)
affects: [34-03, 34-05, 34-06]
key-files:
  created:
    - tests/demo3_design_row_specs.py
    - tests/demo3_design_builder.py
    - docs/demo3/PER_CONTROL_DESIGN_RECORD.json
    - docs/demo3/PER_CONTROL_DESIGN_RECORD.schema.json
    - docs/demo3/PER_CONTROL_DESIGN_RECORD.md
    - tests/test_demo3_design_record.py
  modified:
    - tests/suite_shards.json
    - .planning/phases/34-per-control-evidence-design-w1-request-blocking-design-rulin/34-RED-OBSERVATIONS.md
requirements: [DESIGN-01, DESIGN-04]
completed: 2026-10-04
---

# Phase 34 Plan 02: Per-control design record Summary

A 21-row per-control evidence design record, every row a Hayes proposal by schema constant, built
by code from the approved profile, the authored row specs and the EMS registries at the pin, with a
closed schema, one renderer and the two defined terms pinned verbatim.

## Commits

- d2179a86f0c78db6fb4824bb66f8b32db1d4b00d test(34-02): add the 21 Hayes-proposal row specs and
  closed vocabularies (Task 1)
- 44010ba4c73b37163552c21c5e0fe33cc34a84c9 feat(34-02): add the 21-row Hayes-proposal design
  record, closed schema and view (Task 2)
- 51e19e8dbdf4ac977aaade28710c845d176f3999 test(34-02): add DESIGN-01 design record tests, shard
  row and RED ledger (Task 3)

## Results

- Rows: 21, ids equal the profile in order; class equals the profile class. Unsupported rows are
  030, 052 (OWNER_ISSUED_RECORD_ONLY), 062 (SHAPE_UNKNOWN) and 075 (EMS_ISSUED_RECORD_ONLY); the
  other 17 propose a criterion.
- Presence-comparison rows (carry PRESENCE_ONLY): seven (011, 017, 020, 021, 033, 042, 079).
- EMS-CTRL-075 fork tags exactly `NO_CRITERION_OUTCOME`, `EMS_ACQUISITION`; EMS-CTRL-033 alone
  carries `CTRL_033`.
- `tests/test_demo3_design_record.py`: `18 passed in 3.35s`.
- `tests/test_suite_shard_partition.py` 11 passed; `tests/test_aa4_suite_credential_sweep.py`
  29 passed; `tests/test_lint_line_length_regression.py` 8 passed (after the commit);
  `tests/test_demo3_field_measurement.py` 11 passed.
- Porcelain count N0 265; 265 after every commit and at the end. S5 `EXIT=0` after every commit.
- Four REDs (five checks, counting the in-test planted fork-tag control) in
  `34-RED-OBSERVATIONS.md`, each with sha256 before and after equal.

## CTRL-052 flag for the developer

CTRL-052's evidence-authority disagreement premise was NOT reproduced at the pin. At pin
`62a8955dc28d9458cd1167fad314926e057c31fc` the control catalog and the scope registry both carry
scope ORGANIZATION and evidence authority "Organizational evidence" (`AGREE`, computed). The class is
recorded as profiled and not remapped; the row carries one disclosure
`EVIDENCE_AUTHORITY_DISAGREEMENT_NOT_REPRODUCED_AT_PIN`. Phase 35 ACQ-02 inherits this finding.

## Deviations from Plan

**1. [Rule 1 - Bug in plan check] Wording scan must exclude control names.** The plan's acceptance
grep `grep -ciE "recommend|suggest|advis"` over the `.md` is stated to print 0, but the real catalog
control name of EMS-CTRL-022 is "Security Advisory Monitoring", so it prints 1 (the heading line
only, verified with `grep -o`). `test_no_bare_supported_word_and_no_preference_wording` therefore
removes the 21 catalog control-name values from the scanned text before applying the preference
regex, with a planted control showing the regex still fires on `recommendation`. No record text was
changed. This is a measured value differing from a pre-registered figure; reported for the
orchestrator.

**2. [Minor] `ems_facts_for(control_id, parsed)` takes documents parsed once.** The plan names
`ems_facts_for(control_id, documents)`. Parsing the 36 KB YAML registries per control was avoided by
adding `parse_ems_documents(documents)`; `ems_facts_for` takes its result. The record bytes are
unaffected, and the test recomputes every fact independently from the raw documents.

**3. [Additive] Builder also provides `build_design_schema(record)` and `write_design_files()`.**
They generate the committed schema (enums list exactly the values the rows carry) and write the
three files, so the record, schema and view are re-runnable from code. Not in the plan's provides
list; no test depends on them beyond the committed outputs.

**4. [RED disarm form] RED 4 disarmed the committed schema, not a scratch copy.** The test also
carries the same `maxLength: 5` on an in-memory copy as its own control. Recorded in the ledger.

No stop trigger other than item 1 occurred; no command was denied.

## Auth gates

None.

## Known Stubs

None. `UNRULED` expected values and unsupported rows are deliberate, labelled and test-pinned.

## Threat Flags

None. No network, auth path or new file-access surface. T-34-05/06/02/30/31/32/33/34 are enforced by
the named tests in `tests/test_demo3_design_record.py`; T-34-22/23/24 by the existing credential
sweep, shard partition and line-length gates, all 0 failed. T-34-35 is accepted (design quality is
put to the developer at the DESIGN-03 checkpoint).

## Self-Check: PASSED
