# Phase 38 pre-gate review-fix round

Status: complete for CR38-W1, W4, W5, W7 and the W1 follow-up. CR38-W8 is not fixed, by orchestrator
decision; no W8 edit exists anywhere.

## Fixed

| Finding | Commit | RED observed | GREEN | Functions changed |
|---|---|---|---|---|
| CR38-W1 | 9ee05509f7 | `test_the_bound_draft_carries_each_typed_slot_text_as_typed` and `test_a_typed_slot_text_off_one_line_is_refused_not_bound` FAILED, `2 failed in 0.21s` | builder file `19 passed in 14.30s` | `_slot_row`, `_bind_one`, new constant `LINE_BREAKS` (ruling builder) |
| CR38-W4 | c3888d57dd | `test_a_damaged_record_reads_malformed_never_performed` FAILED on `assert 'PERFORMED' == 'MALFORMED'`, `1 failed in 0.75s` | two files `50 passed in 14.45s` | `checkpoint_state`, `record_problems`, new `MALFORMED`, `MALFORMED_PROBLEM` (gate); `build_ruling_record` (builder) |
| CR38-W5 | f41c4a88fb | `test_apply_answers_refuses_a_malformed_or_impossible_date_before_rendering` FAILED, `DID NOT RAISE AnswerRefusedError`, `1 failed in 0.37s` | two files `51 passed in 14.84s` | `_check_date`, `_DATE_RE` (ASCII digits, `fullmatch`), `import datetime` (gate) |
| CR38-W7 | 10db59d609 | `test_the_ruling_builder_runs_record_problems_before_building` FAILED at label `crlf line endings`, `1 failed in 0.32s` | two files `52 passed in 14.45s` | `build_ruling_record` (builder) |
| W1 follow-up | dfc2dd89b8 | `test_an_edge_whitespace_slot_value_is_refused_and_the_record_validates` FAILED at label `leading space`, `1 failed, 2 passed in 0.53s` | two files `54 passed in 15.29s` | `_bind_one` (builder) |

What changed:

- W1: `_slot_row` binds `g.decode_notes(entry["free_text_notes_verbatim"])`, the same value as
  `g.decoded_notes(text, item)`; the entry field keeps the escaped form. `_bind_one` returns
  UNBOUND_VALUE_REFUSED for a value holding a line feed, carriage return or tab (needed because an
  existing schema test builds a multi-line OWNER text). Tests cover OWNER, TARGET and SHA.
- W1 follow-up (orchestrator decision B): `_bind_one` also refuses a value whose first or last
  character satisfies `str.isspace()`. Nothing is trimmed; the stored notes field keeps the answer.
  The pinned `STRUCTURAL_PATTERN` and every schema assertion are untouched.
- W4: well-formed records keep NOT_PERFORMED and PERFORMED. MALFORMED only when an item heading is
  missing or duplicated; existing assertions that a misplaced ruling line or unparseable body reads
  PERFORMED are unchanged.
- W5: `fromisoformat` is reached only after the ASCII `fullmatch`.
- W7: `build_ruling_record` calls `g.record_problems` (it includes `asked_item_problems`);
  `write_outputs` reaches it through `build_from_commits`.

### This round revised its own W1 test

The W1 test from commit 9ee05509f7 used a leading space to prove exact binding. This round's own test
was revised in commit dfc2dd89b8 so the exact-binding cases use text with an interior double quote,
an interior backslash and interior spaces but no edge whitespace, because an edge space is now
refused by design. No test that existed before this round (before f8e92e9df8) was changed:
`git diff --numstat f8e92e9df8 HEAD` shows 0 removed lines in both test files.

### Schema probe classes (follow-up)

Probed through `test_other_plausible_typed_values_bind_and_validate_against_the_slot_schema` and
the edge test, in memory:

- Refused by the slot `value` pattern, now UNBOUND_VALUE_REFUSED with the record still building:
  edge whitespace of any `str.isspace()` character, and a line break or tab (the earlier W1 case).
- Not refused (bind and validate): accented letters, curly quotes, a very long text (about 10000
  characters), an interior no-break space. Empty text cannot reach the slot (`apply_answers` and the
  builder require non-blank typed text).
- Finding, not changed: a typed answer whose first or last character is a NON-ASCII space (for
  example U+00A0 or U+3000) is stored raw in `free_text_notes_verbatim` (`encode_notes` escapes only
  an ASCII edge space as `\s`). The pinned pattern on that stored field refuses it, so the record fails
  its schema at that field, not at the slot. The slot is refused and the record builds, but
  `write_outputs` would still stop at the schema step. The fix would be in the stored form
  (`encode_notes`), which this round was told not to change; the edge test asserts schema validity only
  for the two ASCII-space forms for this reason.

## Not fixed in this round

- CR38-W8: a fix would force a change to the assertion of
  test_the_ruling_builder_refuses_a_malformed_checkpoint, which is a developer stop (D38-17); carried
  by orchestrator decision; the orchestrator checks typed text against AMBIGUOUS_TYPED before
  recording an answer.
- CR38-W2, CR38-W3, CR38-W6 and the seven Info items (CR38-I1 to CR38-I7): carried by orchestrator
  decision.

## Deviations and RED-coverage gaps

- Denied command: one Bash call carried a stray bare `python3` line (my typing error). The guard
  denied the whole call, so the heredoc in it did not run. I did not retry that command in any form,
  re-ran the heredoc alone, and continued.
- RED gap 1 (W4): `test_the_ruling_builder_refuses_a_malformed_record_state` was added after the gate
  edit because of that denial, so its RED was not observed on its own. The gate-side RED
  (`checkpoint_state("")` read PERFORMED) was observed before the fix.
- RED gap 2 (W7): the form list is ordered, so the RED run stopped at the CRLF form; the
  edited-header and edited-unruled-block forms were first observed after the fix.
- Follow-up: the other-classes test and the revised W1 test were already green when the edge-test RED
  was observed (no defect for those classes).

## Invariant checks (after the last commit, dfc2dd89b8)

- sha256 prefixes: checkpoint record `108b06ee0ba55eeb6e45`, packet `57d0cbe617a4a4056a6c`;
  `git diff --quiet HEAD --` on both printed `EXIT=0`.
- Checkpoint record equals `g.render_checkpoint_skeleton()` (True), `g.checkpoint_state` is
  `NOT_PERFORMED`, `g.record_problems` is `[]`.
- None of `docs/demo3/RUN_REQUEST_RULING_RECORD.json`, `.schema.json`,
  `tests/test_demo3_run_request_ruling_record.py` exists (3 of 3 absent).
- `git diff --quiet f8e92e9df8 HEAD -- pyproject.toml src schemas contracts .gitignore` printed
  `EXIT=0`; files changed since f8e92e9df8 are the four Python files and the ledger only.
- QUESTIONS, labels, headers and item ids untouched; the pinned QUESTIONS_DIGEST assertion passes.
- Ledger commits each show 0 removed lines.
- Ruff on the four Python files: all checks passed. No physical line over 100 columns.
- Porcelain: 267 (N0) after every commit; 268 now (this report uncommitted).

Final run (one process, `-p tests.aa4_suite_netblock`, `-rA`, the eleven files):
`177 passed in 85.30s (0:01:25)`, 0 failed, 0 errors. PASSED per file: test_demo1b_consumption_record
25, test_demo3_live_reachable_rule 5, test_demo3_run_request 17, test_demo3_run_request_draft 10,
test_demo3_run_request_endpoints 14, test_demo3_run_request_gate 31, test_demo3_run_request_hygiene
15, test_demo3_run_request_packet 18, test_demo3_run_request_ruling_builder 23,
test_lint_line_length_regression 8, test_suite_shard_partition 11.

## Round 2 -- CR38R2-C1

Commit 5a0c75f32e (code, tests and ledger).

- Fix: `encode_notes` (gate) raises `NotesNotRepresentableError` when the first or last character is
  whitespace other than U+0020 (`str.isspace()`), exactly as an unstorable character does. It
  surfaces from `apply_answers` as `AnswerRefusedError` chained from `NotesNotRepresentableError`,
  as before; the orchestrator then records the item with `not_representable={item}` (the item stays
  not ruled). Nothing is trimmed, replaced or re-encoded. ASCII edge spaces are still escaped and
  round-trip exactly; interior non-ASCII spaces remain storable.
- RED (natural): `FAILED tests/test_demo3_run_request_ruling_builder.py::test_a_non_ascii_edge_space_is_refused_at_record_time_not_after_the_ruling`
  on `g.encode_notes(typed)`: `DID NOT RAISE NotesNotRepresentableError`; `1 failed, 25 passed in 14.80s`.
  The test covers U+00A0, U+1680, U+2000 to U+200A, U+202F, U+205F and U+3000, leading and trailing,
  for OWNER, TARGET and CARRIED_CODE; for each it also checks the `not_representable` path records
  OTHER_NOT_REPRESENTABLE, `record_problems == []`, the built record validates and the item is open.
- GREEN: `57 passed in 19.27s` (gate and ruling-builder test files).
- New tests: `test_an_interior_no_break_space_is_recorded_builds_and_validates` (positive control) and
  `test_every_recorded_typed_text_class_builds_and_validates_against_the_schema` (thirteen typed-text
  classes across six items: `record_problems == []`, builds, validates against `build_ruling_schema()`).
  Both were green before the fix; they state the invariant and were not expected to fail.
- This round revised its own test again: `test_an_edge_whitespace_slot_value_is_refused_and_the_record_validates`
  (from dfc2dd89b8, CR38R2-W2). The two ASCII-edge cases still assert the refused slot, exact decode
  and `_errors(record) == []`; the two non-ASCII-edge cases now assert refusal at record time. No case
  expects the defect. Its revision was made with the fix and its RED was not observed separately.
  No test that existed before f8e92e9df8 was changed: `git diff --numstat f8e92e9df8 HEAD` shows 0
  removed lines in both test files.
- Gate module diff against f8e92e9df8 now: 25 added, 7 removed lines in `demo3_run_request_gate.py`
  (the removed lines are the replaced `_check_date` body and the `checkpoint_state` docstring head,
  from the earlier fixes; this commit added 6 and removed 0).

### Not fixed in this round (carried by orchestrator decision)

CR38-W8; CR38R2-W1; CR38R2-I1 to CR38R2-I5; and, from round 1, CR38-W2, CR38-W3, CR38-W6 and
CR38-I1 to CR38-I7.

### Invariants (after 5a0c75f32e)

- sha256 prefixes `108b06ee0ba55eeb6e45` (checkpoint) and `57d0cbe617a4a4056a6c` (packet);
  `git diff --quiet f8e92e9df8 HEAD` over both, pyproject.toml, src, schemas, contracts and
  .gitignore printed `EXIT=0`. Checkpoint equals the renderer, state `NOT_PERFORMED`,
  `record_problems` `[]`. The pinned QUESTIONS_DIGEST assertion passes. None of the three
  ruling-record files exists. Ruff on the four Python files: all checks passed; no line over 100
  columns. Ledger commit shows 0 removed lines. Porcelain 267 at HEAD.
- Eleven-file run, one process, `-rA`: `180 passed in 91.97s (0:01:31)`, 0 failed, 0 errors. PASSED
  per file: test_demo1b_consumption_record 25, test_demo3_live_reachable_rule 5,
  test_demo3_run_request 17, test_demo3_run_request_draft 10, test_demo3_run_request_endpoints 14,
  test_demo3_run_request_gate 31, test_demo3_run_request_hygiene 15, test_demo3_run_request_packet 18,
  test_demo3_run_request_ruling_builder 26, test_lint_line_length_regression 8,
  test_suite_shard_partition 11.
