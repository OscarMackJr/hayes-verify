---
phase: 32-demo-1-acceptance-certification
plan: 04
subsystem: testing
tags: [demo1b, acceptance-packet, closed-schema, disclosures, leak-scope]

requires:
  - phase: 32-03
    provides: comparison_rows, request_ledger, evidence_record_list, ruled_path_listing
provides:
  - docs/demo1b/DEMO_1_ACCEPTANCE_DISCLOSURES.json, thirteen pinned, cited, quote-verified disclosures
  - docs/demo1b/DEMO_1_ACCEPTANCE_PACKET.schema.json, closed at every level, every code an exact enumeration
  - not_predicted_section, build_packet, PACKET_ENUMS, CODE_BEARING_POINTERS in the tests-resident builder
  - eleven added tests (file total 23)
affects: [32-05, 32-11]

key-files:
  created:
    - docs/demo1b/DEMO_1_ACCEPTANCE_DISCLOSURES.json
    - docs/demo1b/DEMO_1_ACCEPTANCE_PACKET.schema.json
  modified:
    - tests/demo1b_acceptance_builder.py
    - tests/test_demo1b_acceptance_packet.py
    - .planning/phases/32-demo-1-acceptance-certification/32-RED-OBSERVATIONS.md

requirements-completed: []  # ACCEPT-02's evidence continues here; the orchestrator ticks by hand

completed: 2026-10-03
---

# Phase 32 Plan 04: Disclosures, not-predicted section, closed schema and assembly Summary

**A pure `build_packet` assembles the acceptance packet from values already read; a closed Draft 2020-12 schema admits only enumerated codes, only 11 integer pointers, no score-shaped name and no free string outside the pinned disclosure list; the disclosure list quotes every ruling verbatim from its cited source.**

## Baseline

N0 (`git status --porcelain | wc -l`) at start: **265** (required 265). After every commit: 265,
`evidence` untracked count 0, protected-path diff `EXIT=0`. Each ledger commit shows 0 removed lines
(`44 0`, `45 0`, `41 0`).

## Tasks and commits

| Task | Commit | Files |
| ---- | ------ | ----- |
| 1. Disclosure file, `not_predicted_section`, `discovery_token_problems` (4 tests, total 16) | `5483025ff5` | disclosure JSON, builder, packet test, ledger |
| 2. `build_packet`, `PACKET_ENUMS`, the closed schema (3 tests, total 19) | `b41f6ea23c` | schema JSON, builder, packet test, ledger |
| 3. String, enumeration, property-name and integer pins (4 tests, total 23) | `87a0c8016e` | builder, packet test, ledger (schema needed no correction) |

Eleven per-check REDs are in the ledger (4 + 3 + 4); none is an import or missing-file error; each
restore's sha256 equals its backup.

## Pytest summary lines (verbatim)

- Task 1 verify: `58 passed in 27.49s` (packet alone `16 passed in 0.37s`)
- Task 2 verify: `61 passed in 26.09s` (packet alone `19 passed in 1.01s`)
- Task 3 verify (P32-S1): `65 passed in 25.91s` (packet alone `23 passed in 1.17s`)
- P32-S2 invocation 1: `92 passed in 11.65s`
- P32-S2 invocation 2 (`tests/test_demo0_*.py`): `1119 passed in 3388.00s (0:56:27)`

## Hashes

- `docs/demo1b/DEMO_1_ACCEPTANCE_PACKET.schema.json` sha256 `48c3dad2752f33c0d81dd3c20868efe5542c593c38f3434d33f4dd33e66c0dba`
- `docs/demo1b/DEMO_1_ACCEPTANCE_DISCLOSURES.json` sha256 `ea0d2575a3a750d7602c236bfbbcd913d9bbfa4f4db5fb17413d246e305bf942`

## Deviations from Plan

**1. [Plan inconsistency, test wording] `observed_source` and `://`.** The plan says exactly one of the
ten `OBSERVED_SOURCES` contains `://` and that it is the composed-address descriptor. The descriptor
as 32-03 emits and pins it (`target_binding.target_contract.repository.{repository_host,...}`)
contains braces and no `://`, and the plan also says the strings are not changed. The test therefore
pins what is true: no member other than the composed descriptor may contain `://`, and the composed
descriptor is the only member containing braces; only the `target.repository` row carries it. No
existing assertion changed. (Recorded in the ledger under Tasks 2 and 3.)

**2. [Rule 1 - test design] Node-count check counts structural braces.** That same descriptor puts
`{` characters inside a string, so `test_every_object_level_rejects_an_undeclared_key` compares the
dict-node count with the canonical text's `{` count minus the `{` characters inside string values.
The skip-list-items RED still fails on it (`assert 11 == 95`).

**3. [Minor] Commit field.** `WORKFLOW_FILE_WORDING` has two quotes from one ruling; the commit
`1e53ee1c3bc50bf31d068c367f5132058fc09bd4` is on the first source only, so the acceptance count of 1
holds. The 6f4c commit appears on two sources (D32-20 and D32-21), count 2 as pinned.

**4. [Minor] `PREDICTED_OBSERVED_PATTERN`** admits an empty code list and an empty control list
(`[]`), which the plan's "up to 8" and "up to 64" do not exclude; a package with no condition codes
would otherwise fail on an honest row.

No pinned spelling differed from tracked source. No quote failed to be found verbatim. No forbidden
command (`git clean`, `reset`, `stash`, `checkout --`, `restore`, `ruff --fix`, repo-wide ruff,
`--basetemp`, bare `python`) was attempted. One heredoc append failed to parse in the shell and
changed nothing; scripts and text blocks were then written with the Write tool. Pinned sweeps were not
routed around: the consumption-record path is built from fragments as P32-H14 prescribes, the run
entry module is not imported, and no new helper import was added (the governance row for the builder
stays `frozenset()`).

## Decisions

- Every code-bearing schema node is an `enum` or `const` of `PACKET_ENUMS` values; the schema file is
  generated from the builder constants by a scratch script, not committed.
- `disclosures` strings are the only unconstrained strings; 32-05 must pin the entries equal to the
  disclosure file.
- Integers are pinned by packet-document pointer (`*` for array items): 6 states, `control_count`,
  `request_total`, `stages/*/request_count`, `evidence_record_count`, `entry_count`.

## Known Stubs

None.

## Threat Flags

None. The builder reads no file and opens no connection; the new files are a JSON schema and a JSON
disclosure list under `docs/demo1b/`, neither with a `result`/`evidence` `$id` nor the banned record
kind (`test_no_new_schema_id_or_record_kind_carries_a_discovery_token`; DEMO-0 sampling 1119 passed).

## Self-Check: PASSED

Created files exist (`docs/demo1b/DEMO_1_ACCEPTANCE_DISCLOSURES.json`,
`docs/demo1b/DEMO_1_ACCEPTANCE_PACKET.schema.json`); commits `5483025ff5`, `b41f6ea23c`, `87a0c8016e`
exist; final porcelain count 265 before this summary's own commit.
