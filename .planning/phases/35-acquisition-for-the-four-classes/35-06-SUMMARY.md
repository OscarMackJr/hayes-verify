---
phase: 35-acquisition-for-the-four-classes
plan: 06
subsystem: testing
tags: [gap-closure, structural-values, slot-binding, disclosure-contract, two-pass-uniqueness]
requires: [35-05]
provides: [orchestrator and seam refuse everything the closed D35-14 output contract rejects for CR35-01..08, 14 condition legs, two-pass record-id uniqueness]
key-files:
  created: []
  modified: [src/hayes_verify/demo2_supplied_artifact_seam.py, src/hayes_verify/demo2_evidence_acquisition.py, tests/test_demo2_supplied_artifact_seam.py, tests/test_demo2_evidence_acquisition.py, tests/test_demo2_chain_load_bearing.py, .planning/phases/35-acquisition-for-the-four-classes/35-RED-OBSERVATIONS.md]
requirements: [ACQ-01, ACQ-02, ACQ-03, ACQ-04, ACQ-05]
metrics:
  completed: 2026-10-05
---

# Phase 35 Plan 06: Gap closure CR35-01..08 (source half) Summary

The seam and the six-class orchestrator now refuse every input the closed output contract rejects
for CR35-01 through CR35-08 (slot binding, structural provenance and declared items, disclosure
caps and premise-code shape, recomputed agreement, supplied form and class, refusal-reason
coherence, empty-class provenance), and record-id uniqueness counts only classes that keep their
records, with no new refusal code and no new chain position.

## Commits

- e96339ec3c fix(35-06): structural values, empty-class provenance, refusal reasons (CR35-02,05,06,07)
- 778bdb1934 fix(35-06): slot binding, disclosure contract, agreement, supplied form (CR35-01,03,04,07)
- 36849dfd53 fix(35-06): uniqueness counts only record-keeping classes (CR35-08, R35-G2)

## Results (pytest final summary lines)

| After | three files | nine `tests/test_demo2_*.py` | line-length gate |
|-------|-------------|------------------------------|------------------|
| before | `137 passed` | `242 passed` (35-05) | |
| Task 1 | `176 passed in 0.45s` | `281 passed in 16.73s` | `8 passed in 2.28s` |
| Task 2 | `218 passed in 0.46s` | `323 passed in 7.28s` | `8 passed in 2.43s` |
| Task 3 | `227 passed in 0.47s` | `332 passed in 8.64s` | `8 passed in 1.81s` |

Chain file alone after Task 3: `39 passed in 0.24s`. All equal the pre-registered figures
(281/323/332). Per-file counts at Task 3: seam 87, evidence 101, chain 39.

## Removed-line audit

`git diff fa57181963 HEAD --numstat`: seam tests `56 0`, evidence tests `421 1`, chain tests
`244 0`, ledger `117 0`. The one removed line is R35-G1's authorised BASELINE change, the
`_supplied_envelope` default `"slot_id": "S_SYNTHETIC_SLOT",` (now
`_DESIGN_SLOT_BY_CLASS[cls]`); `git diff -U0 ... | grep '^-[^-]'` prints only that line. The schema
`docs/demo3/ACQUISITION_OUTPUT.schema.json` is untouched (sha256 `b72dce1d...c42083`). S5
(`git diff --quiet c5d7a56df4 HEAD -- ...`) printed `EXIT=0` after every commit; porcelain stayed
265 (= N0) after every commit.

## What changed

- Seam: `_value_is_structural`, `SLOT_ID_BY_CLASS`, `_slot_is_bound_to_the_class` (positions 5 and 7).
- Orchestrator: `_value_is_structural`, `_carried_item`, `_refusal_reasons_are_empty`,
  `_provenance_is_absent_or_sound`, `SUPPLIED_ARTIFACT_FORM`, `SUPPLIED_SLOT_ID_BY_CLASS`, the two
  length caps, `_slot_is_the_design_slot`, `_envelope_is_the_supplied_form`,
  `_envelope_names_its_own_class`, `_disclosure_values_are_in_contract`, `_premise_codes_are_codes`,
  `_agreement_matches_the_values`, `_keeps_records_apart_from_uniqueness`, `_walk_classes`
  (two passes through `globals()`; each predicate still called once per class). `_is_blank` removed.
- Tests: 16 + 29 + 8 new evidence/seam/chain tests per the plan, the 14-entry `CONDITION_LEGS`
  with `test_each_condition_inside_a_position_is_load_bearing`, and
  `test_every_condition_helper_is_legged_and_called_by_its_position`.

## REDs (35-RED-OBSERVATIONS.md, `## 35-06 Task 1..3`)

BASELINE RED recorded as pre-registered (four supplied classes
`EVIDENCE_SUPPLIED_METADATA_MALFORMED`, two plain classes `ACQUIRED`) before the one authorised edit.
Twelve file-disarm REDs R1-R12, each failing a named test on its own assertion, each with sha256
before equal to sha256 after (restored from original bytes in a `finally`). Every helper has a
`CONDITION_LEGS` leg.

## Correction to 35-04-SUMMARY "Known limitation"

35-04 stated that over-cap or edge-whitespace disclosure values and non-structural `unreadable_items`
were "not reachable from the recorded fixtures, the real providers or any chain-leg driver". That was
wrong for the real seam: `SuppliedArtifactSeam` passes `ems_facts` and `premise_codes` through
uncapped, so a real seam fed a 19-character scope or a lowercase premise code did reach the
orchestrator. They are now refused `EVIDENCE_SUPPLIED_METADATA_MALFORMED`, proven by
`test_the_disclosure_caps_are_the_contract_caps` (real seam, `refused is None`, orchestrator
refusal), and non-structural declared items are `SOURCE_UNAVAILABLE`
(`test_a_declared_item_that_is_not_structural_is_source_unavailable`).

## Deviations from Plan

None in code or figures.

Process notes (not plan deviations):
- First R2-R4 pass was discarded and re-run in full. R3 and R4 insert the same number of bytes and
  ran within one second, so R4 read R3's cached bytecode (`1 passed`); the harness then gave each
  disarmed file a unique mtime and ran with `-B`. Recorded in the ledger. Final REDs are all from
  the corrected harness.
- Two Bash calls failed with a Git-for-Windows `add_item` fatal error before running; each was
  re-run unchanged. A heredoc test append in that state did not execute; the test was appended with
  the Edit tool instead. A stray `cat >> /dev/null <<EOF` no-op was typed once (no file effect).
- A first draft of the structural-corpus test carried raw U+2028/U+00A0 characters; the sweep hook
  blocked it and it was rewritten to Python escapes before any run.
- A test-authoring slip (record id EV-0031 reused across classes) was fixed in the new test helper
  before commit; no existing test line changed.
- No guard or runtime denials. No stops, no pre-registered figure differed.

## Threat Flags

None. No new network, auth or file surface; both import closures are unchanged
(`test_the_seam_import_closure_is_hashlib_and_typing_only`,
`test_the_orchestrator_import_closure_is_allowlisted` pass in every nine-file run).

## Known Stubs

None.

## Self-Check: PASSED

Commits e96339ec3c, 778bdb1934 and 36849dfd53 exist; all named files exist; ledger additions only.
