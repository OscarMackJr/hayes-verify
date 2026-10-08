---
phase: 36-collectors-evaluators-21-controls
plan: 17
subsystem: testing
tags: [gap-closure, collectors, evaluators, record-ids, sample, surrogates, checkpoint-parser]
requires:
  - phase: 36-collectors-evaluators-21-controls (36-12..36-16, K2 470b60ad0b)
    provides: the re-frozen tree the confirmation review PG2 read
provides:
  - PG2-WR-01 .. PG2-WR-04 closed, each by a named test with an in-memory disarm RED
  - the packet's K line naming 36-18-SUMMARY.md (K3, R36-E10)
affects: [36-18 re-freeze at K3, Phase 37]
key-files:
  modified:
    - src/hayes_verify/demo3_control_collectors.py
    - src/hayes_verify/demo3_control_evaluators.py
    - tests/demo3_criteria_gate.py
    - tests/test_demo3_pregate_refusals.py
    - tests/test_demo3_control_evaluators.py
    - .planning/phases/36-collectors-evaluators-21-controls/36-REVIEW-PACKET.md
    - .planning/phases/36-collectors-evaluators-21-controls/36-RED-OBSERVATIONS.md
requirements-completed: [EVAL-01, EVAL-02]
duration: about 2h
completed: 2026-10-08
---

# Phase 36 Plan 17: Confirmation-review gap closure Summary

Closes PG2-WR-01 (record ids validated, never echoed), PG2-WR-02 (control 014 reads and shows only the
ruled sample), PG2-WR-03 (surrogates escaped, every wrapper encodes as UTF-8) and PG2-WR-04 (a ruling
line outside its ruling body is reported), under R36-E10. The checkpoint stays NOT_PERFORMED: nothing
was asked, ruled or recorded; the 25 pinned questions are unchanged.

## Commits

| Task | Hash | Files |
|------|------|-------|
| 1 src | 5720d89789 | collectors, evaluators |
| 1 tests | e6197086e3 | tests/test_demo3_pregate_refusals.py, packet, ledger |
| 2 fix (one commit) | afefc70609 | collectors, evaluators, tests/test_demo3_control_evaluators.py, tests/test_demo3_pregate_refusals.py, packet |
| 2 ledger | 57cdb2bad3 | ledger |
| 3 src | 843b5a8a27 | evaluators |
| 3 tests | dc23931981 | tests/test_demo3_pregate_refusals.py, packet, ledger |
| 4 | 1b503c0a5a | tests/demo3_criteria_gate.py, tests/test_demo3_pregate_refusals.py, packet, ledger |
| 4 ledger | d9b800e4ff | ledger |

## What changed

- **PG2-WR-01.** `collectors._record_id_is_well_formed` (string methods, length 7, `EV-` and four ASCII
  digits), `collectors._record_ids_malformed` (a non-object member or a non-conforming id in a class
  entry's records or observations adds the existing class-level ACQUISITION_OUTPUT_MALFORMED; no new
  token), the bundle's `evidence_record_ids` filtered to well-formed ids; `evaluators._evidence_ids_malformed`
  at the malformed position and `_evidence_ids_of` citing well-formed ids only.
- **PG2-WR-02.** `collectors._link_counts_of`: one member per recorded node, a genuine non-negative int
  (never a bool) else None; no per-node refusal. `evaluators._sample_of` is the single cut (the inline cut of
  `_verdict_of` removed; `_evaluate_past_applicability` takes the detail's observed through it);
  `evaluators._sample_node_unreadable` is called from `_malformed_evidence`. No chain position added (17
  legs, six codes), `COLLECTOR_PROBLEMS` 15, `VERIFICATION_PROBLEMS` 7.
- **PG2-WR-03.** `evaluators._needs_escape` also applies to U+D800..U+DFFF; `_single_line` then yields the
  ASCII `json.dumps` form.
- **PG2-WR-04.** `tests/demo3_criteria_gate.py`: `_misplaced_ruling_problems(lines)` (P5 once, then P4 per
  item in ITEM_IDS order), appended by `asked_item_problems`; `checkpoint_state` is NOT_PERFORMED only when
  it is empty. The packet's K line now reads K3 / R36-E10 / 36-18-SUMMARY.md.

## RED / GREEN (all pre-registered values reproduced)

| Fix | RED-A (unfixed code) | GREEN | RED-B legs |
|-----|----------------------|-------|-----------|
| WR-01 | `test_a_record_id_outside_the_frozen_shape_is_refused_never_cited`: row `short_id` (EV-1), control 009, wrapper not schema-valid, `1 failed in 0.65s`. `test_the_evaluators_refuse_a_bundle_citing_a_malformed_record_id`: EMS-CTRL-009 `('PASS', ('CRITERION_MATCHED',))`, `1 failed in 0.31s` | `2 passed in 0.38s` | `record_ids`: same first row and assertion, `1 failed in 0.31s`; `evidence_ids`: EMS-CTRL-009 PASS, `1 failed in 0.42s` |
| WR-02 | `test_control_014_reads_and_shows_only_the_ruled_sample`: pass one, `field_absent_beyond`, `('UNSUPPORTED', ('EVIDENCE_MALFORMED',))` where PASS expected, `1 failed in 0.78s` | `1 passed in 0.34s`, all 22 rows as pre-registered | `link_counts`: `field_absent_beyond` EVIDENCE_MALFORMED, `1 failed in 0.40s`; `sample_cut`: `zero_beyond` FAIL / FIELD_VALUE_MISMATCH, `1 failed in 0.68s`; `sample_unreadable`: `null_in_sample` COMPARISON_NOT_COMPARABLE, `1 failed in 0.35s` |
| WR-03 | `test_every_emitted_wrapper_can_be_encoded_as_utf8`: first row 018 lone U+D83D, encodability, `UnicodeEncodeError`, outcome held, `1 failed in 0.67s` | `2 passed in 94.51s (0:01:34)` (with the PG-WR-04 detail test) | `needs_escape_k2`: same row and assertion, `1 failed in 0.25s`; GREEN `2 passed in 89.13s (0:01:29)` |
| WR-04 | `test_a_ruling_line_outside_its_ruling_body_is_reported`: row `body_before_ruling_heading`, problems `[]`, `1 failed in 0.77s` | `2 passed in 0.33s` (with the packet test); `tests/test_demo3_criteria_gate.py` `16 passed in 92.41s (0:01:32)` | `misplaced`: same row, `[]`, `1 failed in 0.41s`; GREEN `1 passed in 0.45s` |

Phase 36 set (thirteen files) after each fix, verbatim final lines: Task 1 `661 passed in 503.31s (0:08:23)`;
Task 2 `662 passed in 471.07s (0:07:51)`; Task 3 `663 passed in 454.08s (0:07:34)`; Task 4 `664 passed in
463.13s (0:07:43)`. Boundaries: `23 passed in 3.66s`, `23 passed in 3.23s`, `23 passed in 2.38s`. Line-length gate:
`8 passed in 3.87s`, `8 passed in 3.06s`, `8 passed in 3.00s`, `8 passed in 2.44s`, `8 passed in 3.38s`, `8 passed in
2.17s`. Ruff clean on every edited file. The ledger holds every RED, RED-B and GREEN verbatim.

## Measured 014 table

All 22 rows equal the pre-registered table (outcome and codes, exact detail `{"read": <014 read>, "expected": "1",
"observed": "[0,1,1]"}` for the two FAIL rows and None elsewhere, the leak string in no detail or summary, bundle
facts integers and None only, `nodes_not_a_list` slot problem READ_PATH_ABSENT). The test asserts them, so none
differed. No "Before" cell difference was recorded.

## Existing assertions touched (the three pre-registered, nothing else)

- `tests/test_demo3_control_evaluators.py`: `-    "EMS-CTRL-014": (sc.TEST_LINK_MINIMUM, [0] + [1] * 24),` /
  `+    "EMS-CTRL-014": (sc.TEST_LINK_MINIMUM, [0] + [1] * (sc.TEST_SAMPLE_SIZE - 1)),`
- `tests/test_demo3_pregate_refusals.py`: `-_PACKED_14 = "[0," + ",".join(["1"] * 24) + "]"` /
  `+_PACKED_14 = "[0," + ",".join(["1"] * (sc.TEST_SAMPLE_SIZE - 1)) + "]"`
- `tests/test_demo3_pregate_refusals.py`: `-    assert "36-16-SUMMARY.md" in packet and "36-07-SUMMARY.md" not in packet` /
  `+    assert "36-18-SUMMARY.md" in packet and "36-16-SUMMARY.md" not in packet`

## Pins at the end

Packet 67114 bytes, sha256 `7e525da83542a01cc5bcd10280b22eacfb6a49003c7cebe61c01344488f69020` (renderer output;
`packet_sync.py` prints `[]`; no carriage return; `(Recommended)` 0 times in packet and record). Record
`36-CHECKPOINT-CRITERIA-GATE.md` sha256 `348d77cf3de4a772dfe71c51e3ff7950ffbf4c93680ca01f2fad4697e9e47fe3`, unchanged,
state tuple `NOT_PERFORMED`, problems `[]`, 25 selections None, 25 questions unasked. Questions digest
`2c948647815a6758ba49a54e8f0f3360d70155ef041c2250d94978f6190edf5a`. `tests/test_demo3_criteria_gate.py`,
`tests/test_demo3_module_surface.py`, `docs/demo3/`, the schema and its builder, `demo3_comparison_kinds.py` byte-unchanged
against K2. `git diff --stat K2 HEAD -- src` lists exactly the two src modules. AST test-function count of
`tests/test_demo3_pregate_refusals.py`: 23. Final sha256: collectors `40f4c063...361e`
(`40f4c063730370014c0d2cf8923c66ac943ce9c244ce36a3973e3719900c361e`), evaluators
`465509324e39fa79b08399c5b622195ec07f4e93330b7e2c3530effa100da072`, gate helper
`c1d2c019ceed43b9abc7a3d29cebab0f10761beb197fdb617c36235b3638805f`.

## Planner decisions implemented as written (not developer rulings)

- WR-01: class-level ACQUISITION_OUTPUT_MALFORMED (no new token), code EVIDENCE_MALFORMED, ids dropped from
  citations, a second layer in the evaluators.
- WR-02: per-node validation moves to the evaluators' malformed position; the bundle holds integers and None for
  every node; `_sample_of` is the single cut; a null, non-integer, bool or negative count inside the sample is an
  unreadable node; with SAMPLE_SIZE not ruled every node is in scope (T-36-150: a null count now refuses where K2
  stopped at the threshold code).
- WR-04: problem texts P4 and P5, their order and the line-start rule.
- Task 2 is one fix commit; the packet is regenerated in each tests commit; the K line is re-pointed here.

## For Phase 37

The collector still walks every recorded node of control 014, so the in-memory bundle's `observed` (and
`slots[].record_ids` for a bad record id) can hold out-of-sample or non-conforming values that reach no outcome,
detail, summary or citation. This is relevant if bundles are ever persisted.

## Deviations from Plan

None to the fixes or to any pre-registered value. Process notes:

1. **Test-authoring slip (Task 1).** My `non_string_member` row appended to a tuple; the RED-A run stopped before
   that row, and I repaired the test line before GREEN. No expectation was changed.
2. **Launch discipline.** Twice I put two launches in one tool block: the Task 1 `evidence_ids` RED-B with its GREEN
   (two pytest launches; recorded in the ledger), and the Task 4 GREEN with the verify `-c` expression (the second
   was not a test process). Each printed its own complete result.
3. **Order of G7 (1).** For Tasks 1 to 3 the Phase 36 set ran on the working tree immediately before the src commit
   (identical tree state to the commit, new tests included), not after it; the boundaries and line-length gates ran
   after the commit.
4. **Task 2 verify command.** The four-file command was not run separately; the Phase 36 set contains those files.
5. **Task 3 pool.** The planted-row test also covers the unruled and real-authority wrappers (193 in all), a superset
   of the plan's clean, mismatch and degraded text. The 193 count held.
6. Waiting on background runs used a `ping` delay instead of `sleep`.

## Known Stubs

None.

## Threat Flags

None. No new network endpoint, auth path, file access or schema change; `_misplaced_ruling_problems` reads an
in-memory text and the committed record only for reading.

## Findings carried (out of scope, R36-E10)

PG2-IN-01 (013 target compared exactly), PG2-IN-02 (detail length after escaping), PG2-IN-03 (slot binding through
`source` is a fixture convention), PG2-IN-04 (a non-list `problems` on a hand-built bundle), PG2-IN-05 (a note
containing a double quote), PG2-IN-06 (U+FEFF and ECMA `\s`), PG2-IN-07 (the packet's S013 sentence is inexact for a
ruleset whose target is absent or not a string), PG2-IN-08 (the escaped form is ambiguous with a quoted literal).
None was touched.

## Stops

None.
