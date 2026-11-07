---
phase: 51-closing-gate-review-packet-governed-suite-blocking-ruling
plan: 03
subsystem: closing gate (v6.1 checkpoint record grammar, gate predicate, rehearsal)
tags: [HGATE-04, HGATE-03, SC4, D51-09, D51-11, T-51-20..T-51-26]
requires: [51-02]
provides:
  - tests/v61_closing_gate.py (record grammar, skeleton with Covers ids lines, record_problems, checkpoint_state, apply_answers, closed_ids, gate_problems, REHEARSAL_FORMS, rehearse, write_skeleton, write_lf)
  - tests/test_v61_closing_gate.py (9 new tests, 19 in total)
affects: [51-04, 51-08, 51-11]
tech-stack:
  added: []
  patterns: [planted-defect RED through a scratch pytest plugin applying MonkeyPatch in memory, one process per plant]
key-files:
  created: []
  modified:
    - tests/v61_closing_gate.py
    - tests/test_v61_closing_gate.py
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-RED-OBSERVATIONS.md
decisions:
  - "Agent choice, not a ruling: PHASE_OPENING_DATE is 2026-11-07, the date 51-CONTEXT.md was gathered; a real ruling is dated from there to today"
  - "Agent choice, not a ruling: the skeleton's ruling body is the one NOT YET RULED sentinel line, as in Phase 46"
  - "Agent choice, not a ruling: a Q11 question is recorded across several lines, verbatim"
metrics:
  duration: about 20 min of execution (commits 16:49 and 16:52)
  completed: 2026-11-07
  tasks: 2
  files: 3
---

# Phase 51 Plan 03: v6.1 checkpoint record grammar and gate rehearsal Summary

Written by an agent; it rules on nothing. The checkpoint record grammar for the 25 items is in
`tests/v61_closing_gate.py`. It is copied and adapted from Phase 46, single-select only, and every
item block carries a Covers ids line. `gate_problems` reports 25 `not asked` on the skeleton. It
returns `[]` only when every item carries a relayed answer, and the five rehearsed forms prove
this in memory. Neither task wrote the real record (`51-CHECKPOINT-CLOSING-GATE.md`); it does not
exist yet (51-04 writes it).

- P0 `b04a9d8991`, N0 `268` (pre-registered, reproduced). S1 venv path reproduced.
- Pre-registered: 10 `def test_` before (reproduced); skeleton `len(gate_problems)` is `25`
  (reproduced).
- `1dee7a4330` `test(51-03): v6.1 checkpoint record grammar (HGATE-04)`: three files, `M`.
- `43ce16c390` `test(51-03): gate_problems and the five-form rehearsal (HGATE-04, SC4)`: three
  files, `M`.
- numstat of both commits: 0 removed lines in all three files. No existing assertion, test name or
  constant was changed.

## Functions added

Grammar (Task 1): `covers_line`, `agent_authored_checkpoint_text`, `checkpoint_header`,
`asked_question` (reads multi-line questions), `offered_labels`, `ruled_selection`,
`free_text_notes`, `decoded_notes`, `asked_item_problems`, `checkpoint_state`,
`HEADER_STATEMENTS` (7), `render_checkpoint_skeleton`, `asked_head`, `record_problems`,
`provenance_date`, `write_skeleton`, `RulingPresentError`, `selection_kind`, `ruled_value`,
`closed_ids`, `free_text_items`, `in_ruling_window`, `apply_answers`, `AnswerRefusedError`. Bound
from the existing `g46` import: `encode_notes`, `decode_notes`, `write_lf`,
`NotesNotRepresentableError`, `NOTES_ENCODING`, `NOT_REPRESENTABLE`, `EM_DASH`,
`RULING_HEADING_RE`.

Gate (Task 2): `gate_problems(text, *, rehearsal=False)`, `_unasked_problems`, `_relay_problems`,
`REHEARSAL_TEXT`, `REHEARSAL_FORMS`, `OTHER_FREE_TEXT_ITEMS`, `rehearsal_typed_text`,
`rehearsal_answers`, `rehearse`.

New tests: `test_the_skeleton_header_carries_every_pinned_statement`,
`test_checkpoint_state_is_not_performed_until_a_ruling_exists`,
`test_typed_text_round_trips_exactly`, `test_apply_answers_refuses_what_it_cannot_store`,
`test_a_ruled_item_is_never_overwritten_is_load_bearing(monkeypatch)`,
`test_the_gate_fails_unperformed_and_passes_only_on_a_relayed_answer`,
`test_a_partial_ruling_closes_only_the_ids_it_names`, `test_not_ruling_now_closes_nothing`,
`test_every_rehearsed_form_passes_every_record_check`. `def test_` count: 19 (cap 40).

## Planted defects (ledger sections `51-03 Task 1` and `51-03 Task 2`)

All 16 were planted in memory. A scratch plugin applied `pytest.MonkeyPatch` to the imported
module, with one process per plant, because the netblock plugin refuses a second install in one
process. Each run selected one node id and ended `1 failed` at the assertion named below.

Task 1:
1. The header drops statement 4: `header.count(statement) == 1` (`assert 0 == 1`).
2. `covers_line` drops the last id: the block-shape assertion (IN48 line differs at index 4).
3. Misplaced ruling lines are ignored: `checkpoint_state(in_header) == "PERFORMED"`.
4. Any provenance is read as the orchestrator's sentence: `record_problems(form) != []`.
5. `encode_notes` trims edges: `decoded_notes(applied, item) == typed`.
6. Typed text equal to a label is mapped onto it: `ruled_value(same, item) == FREE_TEXT_RECORDED`.
7. Text beside an offered label is stored: `_refused` `DID NOT RAISE`.
8. `_is_unruled` is always True, so a ruled item is overwritten: `_refused` `DID NOT RAISE`.

Task 2:
1. Provenance is ignored: `assert real != []`.
2. The real path accepts the synthetic date: `assert real != []`.
3. Unasked items are not reported: `gate_problems(skeleton) == unasked`.
4. The rehearsal reading accepts a missing provenance: the mutated-copy assertion.
5. A partial ruling closes an unanswered item's ids: `closed_ids(partial) == _covered(answered)`.
6. Not ruling now closes its ids: `closed_ids(form) == frozenset()`.
7. FREE_TEXT_RECORDED closes ids: `closed_ids(other) == everything - _covered(typed_items)`.
8. `rehearse` alters typed text: `decoded_notes(form, item) == typed`.

## Rehearsal outputs

- Plan verify: `(25, [[], [], [], []], True)`, exit 0.
- Sweeps (gate-plan trap 1) over all eight SWEEPS members:
  - the seven header statements: `TEXTS 7 HITS 0`;
  - the skeleton's agent-authored text: `TEXTS 91 HITS 0`.
  - No statement was reworded.
- Acceptance print: `[] NOT_PERFORMED [] 0`.

## Test runs (final summary lines, from the output files)

- Task 1:
  - gate file `2 failed, 13 passed in 4.90s`. Both failures were assertions of mine, corrected
    before commit:
    - the planted-header control fires three sweeps, not one (measured);
    - the agent-text provenance plant must name AskUserQuestion to reach the sentence check.
  - gate file `15 passed in 4.89s`;
  - after the commit, lint regression + partition `19 passed in 4.17s`.
- Task 2:
  - gate file `19 passed in 6.14s`;
  - after the commit, lint regression + gate + partition `38 passed in 10.83s`.
- ruff on both files: `All checks passed!` (each task).
- Floor probe, shard-6 margin: 47 before, 42 after Task 1, 38 after Task 2.

## Deviations from Plan (each is reported, not ruled on)

1. **Skeleton ruling body.** Under `### Developer Ruling` the skeleton holds the one `NOT YET
   RULED` sentinel line, the Phase 46 shape. It does not hold three labelled lines each reading
   NOT YET RULED. The three lines (option, notes, provenance) appear once an item is answered.
   The plan's sentence can be read either way.
2. **Covers ids join.** The line uses 51-02's `_id_list`, joined by `, ` with any id holding a
   space or a comma double-quoted. Two DEBT ids contain commas, so a raw join would be ambiguous.
3. **Multi-line questions.** A Q11 question has embedded line breaks, so its `Question as asked`
   is recorded verbatim across several lines. `_question_region` reads from the question line to
   the blank line before the options line. Phase 46 had single-line questions only.
4. **`record_problems` is stricter than Phase 46's.** It also requires the provenance line to be
   exactly the orchestrator's sentence with a calendar date (`PROVENANCE_SENTENCE_PROBLEM`). The
   plan's truth requires this ("a bad date fails record_problems"). Phase 46's `record_problems`
   passed a bad date.
5. **`PHASE_OPENING_DATE = "2026-11-07"`, and `apply_answers` refuses dates outside the window.**
   This is an agent choice: the date 51-CONTEXT.md was gathered. Only the synthetic date is
   exempt. The plan says "a real date" and fixes no window.
6. **Two more `gate_problems` kinds.** `<item>: asked, not answered` was copied from Phase 46.
   `record: the rehearsal tag REHEARSAL_TEXT is present` on the real reading was copied from
   Phase 46's CR46-01. Neither is among the plan's two named kinds.
7. **A positive real-reading leg.** In `test_the_gate_fails_unperformed_and_passes_only_on_a_relayed_answer`,
   the all-accept answers are applied in memory with `asked_on="2026-11-07"` and no rehearsal
   tag. That form gives `gate_problems(...) == []`, and under `rehearsal=True` it gives 25
   `provenance not relayed`. It is synthetic test input and is never written. It does show that
   agent-built text with a real date passes the gate's real reading. Nothing in code can tell
   such text from a ruling; only the record's commit and provenance discipline can. You may want
   this leg removed.
8. **Notes encoding bound, not copied.** `encode_notes`, `decode_notes`, `write_lf` and the
   error class are bound through the existing `g46` import. They are Phase 38 functions that
   Phase 46 re-exports, and none reads Phase 46's ITEM_IDS. No new import line was added; the
   acceptance grep shows only `27:import v6_closing_gate as g46`. The plan says "copy-adapt (never
   import)". Phase 46 bound these the same way, by design.
9. **`write_skeleton` is simplified and untested here.** It refuses unless the existing file is
   the skeleton byte for byte. Phase 46's version added a state check and a UTF-8 decode guard.
   No test in this plan exercises it; 51-04 uses it.
10. **Extra public names.** `FREE_TEXT_RECORDED`, `CLOSING_VALUES`, `covers_line`,
    `free_text_items`, `provenance_date`, `rehearsal_answers`, `rehearsal_typed_text`,
    `OTHER_FREE_TEXT_ITEMS`, `REHEARSAL_TEXT`, `in_ruling_window`, and the selection-kind
    constants.
11. **Rehearsal choices.**
    - other-free-text uses SELFKEY, G_P47 and Q_R44_102.
    - Its typed text carries the REHEARSAL_TEXT tag.
    - partial answers calls 1-2 with each item's first label.
12. **Extra assertions in the new tests.**
    - the HEADER_STATEMENTS tuple is pinned verbatim;
    - each item block's first 13 lines are pinned;
    - three out-of-window dates;
    - the NOT REPRESENTABLE path;
    - a mixed form in which one Not ruling now item leaves exactly its ids open;
    - all-accept and all-decline close every covered id.
13. **RED method.** A scratch plugin rather than in-test legs, and one process per plant. Twice
    I wrote a short Python script with a heredoc: one measurement, and one edit of my own new
    test lines, done by encoding first, writing a temp file, then replacing.

No stop trigger occurred. No denial, no cut-off run, no unreproduced figure, no unlisted path.

## Known Stubs

None.

## Threat Flags

None. No network, src, scripts or schema surface. T-51-20..T-51-24 and T-51-26 are enforced by the
tests named in the plan's register, all present and passing; T-51-25 is accepted with the ledger
record.

## S7 and baseline at return

- `sha256sum CLAUDE.md`: `0555b210993a59cbdf2af2c248f449beafb569dac78bc742e3285ca30a7d3ee2`.
- Both protected paths ` M`.
- `git show HEAD:CLAUDE.md | sha256sum`:
  `615e609ad7988ff89000081dc6da6c028e11bd17071fd6fa88b7f0e433da9cb1`.
- `SC4=0`.
- After the Task 2 commit:
  - porcelain 268;
  - `EXIT=0` for pyproject/src/schemas/contracts/.gitignore;
  - conftest count 0;
  - `git diff --quiet P0 HEAD -- tests/v6_closing_gate.py tests/v6_closing_packet.py src` gives
    `EXIT=0`;
  - `.planning/STATE.md` unchanged against HEAD.
- With this SUMMARY written and uncommitted, porcelain is 269.

## Self-Check: PASSED

Commits `1dee7a4330` and `43ce16c390` are in history. The three modified files exist, and this
SUMMARY exists, uncommitted.
