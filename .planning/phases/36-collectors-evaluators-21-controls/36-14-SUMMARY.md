---
phase: 36-collectors-evaluators-21-controls
plan: 14
subsystem: collectors-evaluators
tags: [gap-closure, R36-E8, PG-WR-03, PG-WR-07, PG-WR-06]
requires: [36-13]
provides: [slot ownership bound to Phase 35 data, repeated record ids refused, applicability record bound to its control]
affects: [36-15, 36-16, Phase 37 acquisition input contract]
key-files:
  modified:
    - src/hayes_verify/demo3_control_collectors.py
    - src/hayes_verify/demo3_control_evaluators.py
    - tests/test_demo3_pregate_refusals.py
    - tests/test_demo3_module_surface.py
    - .planning/phases/36-collectors-evaluators-21-controls/36-RED-OBSERVATIONS.md
requirements-completed: [EVAL-01, EVAL-03]
completed: 2026-10-08
---

# Phase 36 Plan 14: Identity taken on trust, closed Summary

Slot ownership (PG-WR-03), record identity (PG-WR-07) and the applicability record's control and shape (PG-WR-06) are
now each taken from verified Phase 35 data, each by a named test that fails if the defect returns.

## Commits

| Commit | Kind | Files |
|---|---|---|
| `5f76598a4a` | fix, PG-WR-03 | `demo3_control_collectors.py`, `demo3_control_evaluators.py`, `tests/test_demo3_module_surface.py` |
| `9a7b5ac6eb` | tests, Task 1 | `tests/test_demo3_pregate_refusals.py`, ledger |
| `d9e92b53d6` | fix, PG-WR-07 | the two modules, `tests/test_demo3_module_surface.py` |
| `49c03eeecf` | tests, Task 2 | `tests/test_demo3_pregate_refusals.py`, ledger |
| `0a9cb9fd71` | fix, PG-WR-06 | `demo3_control_evaluators.py`, `tests/test_demo3_module_surface.py` |
| `d09081aa3f` | tests, Task 3 | `tests/test_demo3_pregate_refusals.py`, ledger |
| `b852330428` | ledger only | ledger (hashes, line-length lines) |

N0 = 266; porcelain 266 after every commit and 267 (plus this SUMMARY: N0 + 1) at return.

## What changed

- **PG-WR-03.** `SLOT_RECORD_MISMATCH` (equal to its name) joins `COLLECTOR_PROBLEMS` (13 to 14) and
  `VERIFICATION_PROBLEMS` (6 to 7) and the evaluators' `_CONFLICT_PROBLEMS`. `_slot_is_bound(slot_id, record, entry,
  supplied)`: a supplied class is bound only when the class entry's own `slot_id` equals the control's slot; any other
  class only when the record's `source` (text after `fixture:`, split on `/`, compared in lower case) names exactly the
  one design slot. `_entry_problems` applies it to every injected entry whose record is found; a slot carrying the
  token is hashed only, never parsed or decoded.
- **PG-WR-07.** `RECORD_ID_NOT_UNIQUE` (14 to 15, not a verification problem), `_repeated_record_id(items)`, added by
  `_collect` when `records` or `observations` repeats an id; class-level, so all controls of the class refuse as
  EVIDENCE_CONFLICTING.
- **PG-WR-06.** `_APPLICABILITY_RECORD_KEYS` (resolver's seven keys plus the stamp), `_code_is_well_formed`,
  `_citation_is_well_formed` (string methods, ASCII sets, no `re`), `_applicability_malformed` extended,
  `_applicability_misbound(record, control_id)` called by `_evaluate` through `globals()` after the bundle checks and
  before the applicability chain. No chain position added: `APPLICABILITY_CODES` 4, `CHAIN_LEGS` 17 (printed `4 17`);
  import-time counts print `15 7`.

## RED and GREEN (verbatim final lines; full text in `36-RED-OBSERVATIONS.md`)

| Fix | RED-A (unfixed tree) | GREEN | RED-B |
|---|---|---|---|
| PG-WR-03 | `...bound_to_the_slot_its_phase_35_record_names`: `1 failed in 0.15s` at `('rekey_published_shape', 'json.loads got the bytes')` (first assertion) | `45 passed in 4.26s` | `slot_binding`: `1 failed in 0.15s`, same assertion |
| PG-WR-07 | `...repeated_record_id_in_a_class_entry_is_refused`: `1 failed in 0.15s`, `('repeated_record_other_digest', 'EMS-CTRL-009', ('PASS', ('CRITERION_MATCHED',)), ...)` | `289 passed in 6.03s` | `repeated_id`: `1 failed in 0.13s`, same row |
| PG-WR-06 | `...bound_to_its_control`: `1 failed in 0.26s` at `misbound_unknown` showing PASS; `...validated_before_it_is_echoed`: `1 failed in 0.40s` at `free_text_code` showing the echoed text; `...real_resolver_records...`: `1 passed in 87.01s` (green before and after, as registered) | `191 passed in 85.53s (0:01:25)` | `misbound`: `1 failed in 0.23s` at `misbound_unknown`; `record_keys`: `1 failed in 85.80s` (real 009 record refused as malformed); `code_shape`: `1 failed in 0.87s` at `free_text_code` |

G7 runs (Phase 36 set with the new file): `649 passed in 360.87s (0:06:00)` before the first src commit,
`650 passed in 373.12s (0:06:13)` before the second, `653 passed in 445.42s (0:07:25)` before the third. Boundaries
`23 passed in 3.00s`, `23 passed in 2.55s`, `23 passed in 3.36s`. Line-length gate after each src commit and each tests
commit: `8 passed` (2.03 to 2.48 s). Final: new file `179 passed in 88.51s (0:01:28)`;
`tests/test_suite_shard_partition.py` `11 passed in 1.02s`. The new file defines twelve test functions (AST).

Every pre-registered After outcome (all PG-WR-03, PG-WR-07 and PG-WR-06 table rows, including the corpus
equivalence with the frozen `condition_code` and `applicability_rule_citation` definitions) was reproduced at the first
GREEN run; no tuning, no stop.

## Existing assertions changed (only the four pre-registered lines in `tests/test_demo3_module_surface.py`)

- `== 13` to `== 14` and `== 6` to `== 7` (commit `5f76598a4a`); `== 14` to `== 15` (commit `d9e92b53d6`);
  `records = dict.fromkeys(fx.CONTROL_IDS, unresolved)` to `records = {c: dict(unresolved, control_id=c) for c in
  fx.CONTROL_IDS}` (commit `0a9cb9fd71`). Removed-line counts 2, 1, 1 as pre-registered.

## Decisions (PLANNER/ORCHESTRATOR decisions, not developer rulings)

- Slot binding through the record `source` segment (repository and platform) and the class entry's `slot_id`
  (supplied classes); any repeated record id refuses the class; an `EMS_AUTHORITY`-stamped record must carry its own
  `control_id`.
- **Input contract for Phase 37.** The repository and platform collectors can bind a record to a slot only through
  `source`, so the real acquisition must write a `source` that names exactly its design slot (one slot-id segment, case
  insensitive, after `fixture:`). Phase 35's schema does not promise this; the Phase 36 fixtures already write
  `fixture:synthetic/<slot id lower case>/<record id>`. T-36-115 (accept) records the residual risk: whoever controls the
  acquisition output controls `source` as well as the digests.
- Implementation notes: the never-parsed assertion checks `json.loads` receipt by identity first, then `decode`
  (`json.loads` itself decodes bytes, so decode-first fired for the wrong reason); `_entry_problems` takes the slot,
  entry and supplied flag as one `binding` tuple.

## Deviations from Plan

None. No stop, no ledger-only Before-cell difference.

## Threat Flags

| Flag | File | Description |
|------|------|-------------|
| threat_flag: input-contract | `src/hayes_verify/demo3_control_collectors.py` | Slot ownership for the repository and platform classes depends on `source` naming exactly one design slot; Phase 37 must meet it (T-36-115, accepted) |

No new network, auth, file-access or schema surface.

## Known Stubs

None.

## Self-Check

Commit hashes present in `git log`; modified files exist; `git diff --stat d84332456a HEAD -- src` lists only the two
modules and no import line changed; `docs/demo3`, the review packet, `tests/demo3_criteria_gate.py` and
`tests/demo3_applicability_seam.py` byte-identical to K; S5 `EXIT=0`, conftest check `0`; ledger commits show 0 removed
lines; no test process alive. PASSED.
