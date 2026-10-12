# Hand-off CR38R3-W3: the test that will go red at the next milestone's opening

## What this is

A hand-off to whoever opens the next milestone, written in Phase 39 (decision D39-10). It
authorizes nothing and applies nothing. It does not append the Scope amendment to `CLAUDE.md`,
does not change a test, and does not authorize a run. It records what was read in the tree at the
time of writing; no test process was run to write it.

## The test that will go red

The node id is
`tests/test_demo3_run_request_ruling_record.py::test_the_record_authorizes_nothing_and_the_draft_is_not_applied`.

The assertion in it that an appended adopted amendment can break, quoted from the test body:

`assert draft.applied_problems(claude.read_bytes().decode("utf-8")) == []`

`applied_problems` (in `tests/demo3_run_request_draft.py`) returns one problem for each draft
marker found in the text of `CLAUDE.md`, with whitespace removed so a re-wrapped paste still
matches. The markers are `APPLIED_MARKERS`: the draft's sentinel heading, its not-adopted mark, its
draft id (`DEMO3-SCOPE-DRAFT-001`) and its distinctive sentence. The test goes red if an appended
section carries any of those strings. Read from source: an amendment appended as drafted keeps the
draft id and the sentinel heading, so it would trip this assertion. Whether a differently worded
adopted section would trip it depends on whether it repeats a marker; that was read, not run.

The same test also holds a planted control on the other side, which stays green by construction:
`appended = claude.read_bytes().decode("utf-8") + draft.DRAFT_PATH.read_bytes().decode("utf-8")`
followed by `assert draft.applied_problems(appended) != []`.

Another existing test found by reading that asserts `CLAUDE.md` does not hold the draft's text:

- `tests/test_demo3_run_request_draft.py::test_the_draft_amendment_is_not_applied_to_claude_md`,
  whose first assertion is `assert d.applied_problems(CLAUDE_TEXT) == []`.

Two tests pin the existing bytes of `CLAUDE.md` rather than the absence of the draft, and are
written to pass when bytes are appended after the pinned prefix:

- `tests/test_demo3_run_request_draft.py::test_claude_md_is_unedited_in_place` (it asserts that
  `CLAUDE.md` plus an appended unrelated section still gives an empty `claude_prefix_problems`).
- The second assertion of the node id above, `draft.claude_prefix_problems(claude.read_bytes()) == []`.

## Why the red is expected

CR38R3-W3 in `38-REVIEW-R3.md` records it: the test reads the working-tree `CLAUDE.md` and asserts
`applied_problems == []`; the draft text says applying an adopted amendment belongs to "a later
milestone's opening, append-only"; and when that append is made this test and the sibling draft
tests fail. The review calls it a known future red with no note in the test saying which edit is
legitimate.

T-38-44 in `38-SECURITY.md` is an Accept row for the same event, and AR-38-03 there says that
adoption is a later milestone's act and that milestone "retires or re-keys the test under its own
ruling".

The SCOPE answer at GATE-02 is quoted from the gate record at commit
`d667f67bdae58ed821e0758f7c6423d7d730e7a7`, file
`.planning/phases/38-closing-gate-run-request-blocking-ruling/38-CHECKPOINT-RUN-REQUEST-GATE.md`:

`**Option selected (verbatim):** "Adopt as drafted"`

The same block's question says no answer applies the draft to `CLAUDE.md` and that applying an
adopted amendment belongs to a later milestone's opening. This hand-off does not re-rule that
answer and does not restate it beyond the quoted line.

## What the opening must do

1. Append the amendment to `CLAUDE.md`, append-only, under the developer's own ruling at that
   milestone. Nothing is inserted into the existing bytes.
2. Change each test named above, by a planned task of that milestone under a developer ruling,
   because each change is a change to an existing assertion: the node id in "The test that will go
   red", and `test_the_draft_amendment_is_not_applied_to_claude_md`. A change to an existing
   assertion is a developer stop, not an executor's call.
3. Treat the red between the append and that task as expected. It is not a regression, and it is
   not to be fixed by reverting the append or by weakening a test without a ruling.

## What stays green

The section pin of plan 39-06,
`tests/test_demo3_debt_pins.py::test_the_section_pin_survives_an_appended_section`, is written to
pass when a new `## ` section is appended; it is read in the tree and was not run for this
hand-off. The whole-file prefix pin (`claude_prefix_problems`, `CLAUDE_PREFIX_LENGTH` of 9477
bytes) checks the sha256 of the first 9477 bytes only, so appended bytes pass it; that is stated
after reading `claude_prefix_problems` in `tests/demo3_run_request_draft.py` and its test.
A line-ending change inside the prefix fails it.

## What this hand-off does not do

It does not apply the amendment. It does not edit `CLAUDE.md`. It does not change a test. It does
not authorize a run, and it is not a ruling. It is prose and cannot be enforced by a test beyond
the plan 39-08 check that the file exists and names the node id above.
