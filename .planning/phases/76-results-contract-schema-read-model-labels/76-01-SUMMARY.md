---
phase: 76-results-contract-schema-read-model-labels
plan: 01
subsystem: demo5-governance-tests
tags: [D5SEM-03, D5LABEL-02, review-debt, additive, closure-gate]
requires: []
provides:
  - "ruled_rows_in_order: the order-aware closure that 76-03 / D76-06 consumes"
  - "amendment_problems, committed_sittings_at_head, free_text_problems"
  - "derive_origins refuses a control with no slots (D76-04, IN-01)"
affects: [76-03, 76-06]
tech-stack:
  added: []
  patterns: ["RED via a stub that returns the old or empty answer, then implementation"]
key-files:
  created: []
  modified:
    - tests/test_demo5_semantics_checkpoint.py
    - tests/test_demo5_disclosure_record.py
    - tests/test_demo5_semantics_draft.py
    - tests/suite_shards.json
decisions:
  - "IN-08 refused at _refuse_answers with a named reason, M1 not masked (agent pick (not a ruling), as planned)"
  - "WR-08 closed by the collect-only recount, not measured:false (agent pick (not a ruling), as planned)"
  - "WR-02 map pinned to RESEARCH.md section 1.2 and the rulings outcome line (agent pick (not a ruling), as planned)"
metrics:
  completed: 2026-12-07
  tasks: 3
  files: 4
---

# Phase 76 Plan 01: Phase 75 review debt closed additively Summary

This plan closes every Phase 75 review item except WR-07, using new tests, new plants and helpers that only refuse
more. The core piece is `ruled_rows_in_order`, the order-aware closure that 76-03 / D76-06 builds on. It lets the
latest answer per base cluster win and re-derives the status, so a later amendment or "Leave unruled" now revokes
an earlier adoption. On the review's four-step sequence it reports R002..R007 unruled, while the order-blind
`ruled_rows` still reports them ruled.

BASE `3785a76ff1bdec7c642a64e1e64b87497e1f5815`. Plan sha256 `25a1a7c1…137e3` matched at start. 75-REVIEW.md
sha256 `166ac102…f196` matched before reading.

## Commits

| Task | Commit | Content |
|------|--------|---------|
| 1-3 | `f021c7183c` | `test(76-01): close Phase 75 review debt CR-01 WR-01..06 WR-08 IN-01..10 additively (D76-01..04)`, exactly four `M` paths |
| -- | this commit | `docs(76-01): summary`, this file alone |

The plan commits all three tasks together in Task 3 step 4, and that is what was done.

## Review item -> closing test or fix

| Item | Closed by |
|------|-----------|
| CR-01 | `tests/test_demo5_semantics_checkpoint.py::test_a_later_answer_revokes_an_earlier_adoption` (four-step sequence with both `All six as blocked` and `Leave unruled`, reversed order, `amendment_problems`) and `::test_the_order_aware_closure_is_load_bearing` (in-memory contrast: `ruled_rows` reports `[]` unruled, `ruled_rows_in_order` reports R002..R007); `::test_every_draft_row_is_ruled_in_order_in_the_committed_sittings` (committed S1: unruled `[]`, all 68 rows ruled, `amendment_problems == []`) |
| WR-01 | `::test_the_committed_sittings_list_matches_head` (`committed_sittings_at_head()` equals `COMMITTED_SITTINGS`; S1+S3 and S2-only plants raise "not contiguous") |
| WR-02 | `tests/test_demo5_disclosure_record.py::test_the_non_synthetic_outcomes_are_pinned_to_an_in_repo_source` (`EXPECTED_NON_SYNTHETIC_OUTCOMES`; 039/042 swap passes `disclosure_problems` but is reported twice; research text without `ARTIFACT_NOT_OBSERVED (042)` is reported) |
| WR-03 | `::test_the_disclosure_record_has_no_malformed_control_row` (no-hyphen and extra-column plants) |
| WR-04 | `::test_every_close_marker_tracked_at_the_v67_close_is_still_checked` (`close_marker_problems(_git) == []`; stub runner listing only the archived marker is reported; names from `store.V67_CLOSE_MARKER_RELATIVE_PATHS` only) |
| WR-05 | `tests/test_demo5_semantics_draft.py::test_the_gate4_pairs_equal_the_verdict_map` (`derived_gate4_pairs()` calls `_outcome_for_verdict` over MATCH/MISMATCH/NOT_COMPARABLE x first presence-only and first ordinary control; equals `GATE4_PAIRS` via `getattr`; a changed verdict map is reported) |
| WR-06 | `::test_the_disclosure_tests_have_no_skip_like_leg` (`SKIP_LIKE_NAMES = SKIP_NAMES \| {xfail, exit}` over the three demo5 Phase 75 files; planted xfail and exit reported) |
| WR-07 | 76-02 (developer ruling). Not touched here. |
| WR-08 | `tests/suite_shards.json` recount: shard-1 `collected` 57 -> 131, `unsharded_collected` 9713 -> 9787. Checked by `tests/test_suite_shard_partition.py` in the verify set and the Task 3 one-liner. |
| IN-01 | `derive_origins` guard plus `::test_a_control_with_no_slots_is_refused` (planted `EMS-CTRL-999: ()`) |
| IN-02 | `V67_DERIVATION_INPUT_PATHSPECS` plus `::test_the_derivation_inputs_are_byte_unchanged_since_v67` |
| IN-03 | `uncarriable` and `_rule_g1` refuse Cc/Zl/Zp at or above U+0020 (`_separator_or_c1`); `tests/test_demo5_semantics_checkpoint.py::test_unicode_line_separators_and_c1_controls_are_refused` (U+2028, U+2029, U+0085, DEL, U+009F) |
| IN-04 | `ruled_rows_in_order` re-derives status (forged-status leg of `::test_the_order_aware_closure_is_load_bearing`); `free_text_problems` with `::test_the_record_free_text_is_whitelisted` (committed S1 and all six FORMS give `[]`; head-prose and tail `## C9 -- x` plants each reported) |
| IN-05 | `_refuse_answers` refuses `answer_type` not in `ANSWER_TYPES`; `::test_an_unknown_answer_type_and_a_marker_word_are_refused_before_building` |
| IN-06 | record rules: `::test_each_record_rule_branch_is_load_bearing[...]`, 8 branches (H1 relay, H1 unmarked, D1 render sha, D1 version, D1 render equality, Q1 heading, V1 unknown cluster, N1 amendment line), each with a blinded-rule leg; disclosure: `tests/test_demo5_disclosure_record.py::test_each_disclosure_branch_is_load_bearing` (Q7 phrase, outcome count, rulings outcome line, RECORDED_REASONS, duplicate row) |
| IN-07 | `axis_emission_problems` and `tests/test_demo5_semantics_draft.py::test_each_row_axis_and_emission_follow_its_field`. The committed draft gives `[]`, so the STOP did not fire. |
| IN-08 | `_refuse_answers` refuses a selection or note holding a marker word, with the reason `<cluster> <field> holds a marker word; the record cannot carry it verbatim`. Agent pick (not a ruling). |
| IN-09 | `cell_problems` and `::test_no_draft_cell_breaks_the_markdown_table`. The committed draft gives `[]`, so the STOP did not fire. |
| IN-10 | `drive_root_problems` and `tests/test_demo5_disclosure_record.py::test_the_foreign_read_sweep_covers_backslash_and_drive_roots` (backslash drive, lower-case drive and `..` plants, built from fragments; own source `[]`) |

## RED lines (each an assertion failure against a stub)

**Task 1** (`ruled_rows_in_order` delegating to `ruled_rows`; the other three new functions returning `[]` or
`COMMITTED_SITTINGS`; helper refusals not yet added). Raw output: `76-01-t1-red.txt` in SCRATCH, 6 failed, 36
passed.
- The CR-01 contrast, `test_the_order_aware_closure_is_load_bearing`, at line 1692
  `assert ruled_rows_in_order(final, [one, two], draft_at)[1] == c2_ids`:
  `E       AssertionError: assert [] == ['R002', 'R00...R006', 'R007']`
- `test_a_later_answer_revokes_an_earlier_adoption`: `E           AssertionError: All six as blocked` / `E           assert [] == ['R002', 'R00...R006', 'R007']`
- `test_the_committed_sittings_list_matches_head`: `E       Failed: DID NOT RAISE <class 'ValueError'>`
- `test_the_record_free_text_is_whitelisted`: `E           AssertionError: []` / `E           assert 0 == 1`
- `test_unicode_line_separators_and_c1_controls_are_refused`: `E           AssertionError: 'a\u2028b'` / `E           assert []` / `E            +  where [] = uncarriable('a\u2028b')`
- `test_an_unknown_answer_type_and_a_marker_word_are_refused_before_building`: `E       Failed: DID NOT RAISE <class 'test_demo5_semantics_checkpoint.RecordRefused'>`

**Task 2** (each new function returning `[]` or `set()`, `V67_DERIVATION_INPUT_PATHSPECS = ()`, no `derive_origins`
guard). Raw output: `76-01-t2-red.txt` in SCRATCH, 10 failed, 19 passed.
- WR-02: `E       AssertionError: []` / `E       assert 0 == 2`
- WR-03: `E           AssertionError: []` / `E           assert (0 == 1)`
- WR-04: `E       assert 0 == 1` / `E        +  and   1 = len(['.planning/milestones/v6.7-MILESTONE-AUDIT.md'])`
- WR-06: `E           AssertionError: []` / `E           assert (0 == 1)`
- IN-01: `E           AssertionError: a control with no slots derived an origin`
- IN-02: `E       AssertionError: assert set() == {'src/hayes_v...anifest.json'}`
- IN-10: `E           AssertionError: ('backslash drive', [])` / `E           assert 0 == 1`
- WR-05: `E       AssertionError: assert set() == {('FAIL', 'AR..._COMPARABLE')}`
- IN-07: `E           AssertionError: ('terminal_as_outcome', [])` / `E           assert (0 == 1)`
- IN-09: `E           AssertionError: ('newline_in_reason', [])` / `E           assert (0 == 1)`
- IN-06: no RED applies. Both IN-06 tests plant branches of existing rules, so they passed on their first run, and
  each plant is asserted to change the text and to be reported. In the record-rule test the blinded-rule leg also
  shows each one is load-bearing.

## D76-03 proof

- `PREEXISTING_SAME 45`, with no difference. All 45 pre-existing node ids across the three files (before-run at BASE,
  `76-01-before.txt`, 45 passed, run first, before any edit) have the same outcome in the after-run
  (`76-01-after.txt`, 71 passed, 26 new).
- `git diff -U0` of the three test files removes no lines at all. Every hunk is an insertion. The only helper
  edits are insertions in `uncarriable`, `_rule_g1`, `_refuse_answers` and `derive_origins`, and each one refuses
  strictly more.
- No `test_*` body and no `PLANTS`, `FORMS`, `RECORD_RULES`, `COMMITTED_SITTINGS`, `GATE4_PAIRS`, `SKIP_NAMES`,
  `V67_*` or `EXPECTED_OUTCOME_COUNTS` entry was edited.

## Counts and verify

- Byte-pin grep of 64-WOUT-EDITS.json: `0`.
- Shard-1 collect-only N:
  - Before any edit, N = **105**, which reproduces the pre-registered 105. Disclosure: this was not a separate
    collect-only run at BASE. It is reconstructed from the BASE before-run's per-file counts (27 + 7 + 11) plus the
    two shard-1 files this plan did not touch (57 + 3) in the one collect-only run. That run is the only place
    `tests/test_v67_outcome_record.py` is named, as R75-01b requires.
  - After the edits, N = **131** (57 + 15 + 42 + 14 + 3). This adds 26 new items: 15 checkpoint, 8 disclosure and
    3 draft.
  - Manifest: `shard-1 131 9787 True`. `git diff --stat tests/suite_shards.json` showed 2 insertions and 2
    deletions, which are the two values.
- Verify set, one background process: `76-01-verify.exit` = `0`, `180 passed in 221.36s`. The set was the three
  demo5 files, `test_suite_shard_partition.py`, `test_suite_shard_six_tools.py`, `test_v67_consumption_record.py`,
  `test_demo1b_consumption_record.py` and `test_lint_line_length_regression.py`.
- ruff check: `All checks passed!` on the three files. ruff format was run on the disclosure and draft files only;
  it reflowed only new lines.
- Porcelain count after the test commit: 266, equal to PORC0.

## Deviations from Plan

### Auto-fixed issues

**1. [Rule 3 - Blocking] The Edit tool wrote raw U+2028/U+2029 for escape text**
- **Found during:** Task 1, while writing the tests.
- **Issue:** the Edit tool turned the source escapes `\u2028` and `\u2029` in two lines into raw characters. The
  PostToolUse sweep hook (`scripts/claude_hooks/sweep.py`) reported "raw U+2028 inserted".
- **Fix:** the raw characters were replaced by their escape text with a byte-level `write_bytes` in the venv
  interpreter. The Task 1 RED was then re-run on the fixed text and gave the same 6 failures.
- **Files modified:** tests/test_demo5_semantics_checkpoint.py (before the commit).

**2. Order of the collect-only measurement.** The dispatch asked for N to be measured in Task 3 before any edit.
The collect-only ran after the Task 1-2 edits. The before value 105 is reconstructed as described under Counts. It
is not a direct measurement.

**3. [Rule 1 - Bug] The SUMMARY itself carried raw line-separator characters**
- **Found during:** the SUMMARY commit (`828d631a4f`, `docs(76-01): summary`).
- **Issue:** the Write tool again turned the escape text in two SUMMARY lines (87 and 142) into raw U+2028/U+2029
  characters, and the sweep hook reported it. This was seen only after the SUMMARY had been committed.
- **Fix:** a byte-level replacement by escape text, committed forward as a separate
  `docs(76-01): summary -- escape raw line separators` commit holding only this file. No git verb undid
  `828d631a4f`.

### Denied commands

None. No command was denied by the runtime or the guard.

### Additions beyond the plan's minimum (additive)

- `amendment_problems` also reports `sitting k: the draft is unreadable at the cited commit` and
  `sitting k: <cluster> answer unreadable`. Both fail closed.
- `committed_sittings_at_head` also raises on a sitting listed twice.
- `non_synthetic_outcome_problems` also reports a mapped control with no row.

## Agent picks (not rulings)

- IN-08 is fixed at `_refuse_answers` with a named reason, not by masking M1. Agent pick (not a ruling), as the plan
  states.
- WR-08 is fixed by the collect-only recount, not by `measured: false`. Agent pick (not a ruling), as the plan
  states.
- The WR-02 map is pinned to RESEARCH.md section 1.2 and the rulings outcome line. Agent pick (not a ruling), as
  the plan states.
- Implementation shapes are also agent picks (not rulings): the problem-message wording, the `F_COMMIT` fake commit
  for the D1 render-equality plant, and the choice of plant rows (R014 terminal row, R059 PASS row, R001 cells).

No developer ruling is recorded in this plan.

## Known Stubs

None. Every RED stub was replaced by its implementation before the commit.

## Self-Check: PASSED

- The four modified files exist and are in `f021c7183c`. `git show --name-status` lists exactly four `M` paths.
- `76-01-verify.exit` = 0, and pytest's own summary line reads `180 passed`.
- STATE.md, ROADMAP.md and REQUIREMENTS.md were not written, and no state/roadmap/requirements/phase SDK call was
  made.
